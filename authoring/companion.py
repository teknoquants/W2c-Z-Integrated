# Licence. MIT License.
#
# Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.
#
# Permission is herebygranted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the “Software”), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or sub‐tantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
# INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
# AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
# DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.
#
# Previously released W2 materials retain their own attribution.

"""Read the two source editions and assemble their mathematical companion."""
import csv
import re
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "authoring"
EX = ROOT / "exercise"
LABELS = dict(zip("ABCDEFG", (6, 6, 7, 5, 7, 5, 8)))
CHAPTERS = {
    "A": "Wilson measures and local estimates",
    "B": "Cycle weights and graph determinants",
    "C": "Exterior mass and fibre fluctuations",
    "D": "Analytic domains and reciprocity",
    "E": "Tests for an arithmetic transfer",
    "F": "Finite computations and their scope",
    "G": "The prime-indexed local limit",
}

def proof_text():
    data = {}
    for section in (SRC / "companion-proofs.md").read_text().split("@@ ")[1:]:
        header, statement, proof = section.strip().splitlines()
        key, kind, title, target, name = header.split("|")
        if name in data:
            raise ValueError(name)
        data[name] = (key, kind, title, target, statement, proof)
    return data

def exercise_entries():
    prose = proof_text()
    records = {}
    for file in sorted((EX / "formal" / "W2cZ").glob("*.lean")):
        data = file.read_bytes()
        lines = data.decode().splitlines()
        for i, line in enumerate(lines):
            m = re.match(r"^theorem (\w+)\b", line)
            if not m:
                continue
            name = m[1]
            key = prose[name][0]
            mid = next(j for j in range(i, len(lines)) if "-- proof begin" in lines[j])
            end = lines.index("-- proof end", mid + 1)
            snippet = "\n".join(lines[i:end])
            if key in records:
                raise ValueError(key)
            records[key] = dict(target=key, file=file.relative_to(ROOT).as_posix(),
                name="W2cZ." + name, first=i+1, statement_last=mid+1,
                proof_first=mid+2, last=end, listing=snippet,
                file_sha256=sha256(data).hexdigest(),listing_sha256=sha256(snippet.encode()).hexdigest())
    if set(prose) != {v["name"].split(".")[-1] for v in records.values()} or len(records) != 17:
        raise ValueError("Incomplete exercise proof inventory")
    return dict(sorted(records.items(), key=lambda item: int(item[0].split(".")[1])))

def companion_sections():
    all_sections = {}
    for unit, count in LABELS.items():
        text = (EX / "manuscript" / (unit + ".md")).read_text()
        hits = list(re.finditer(r"^## ([A-G]\.\d+)  (.+)$", text, re.M))
        for i, hit in enumerate(hits):
            end = hits[i+1].start() if i+1 < len(hits) else len(text)
            all_sections[hit[1]] = (hit[2], text[hit.end():end].strip())
        if len(hits) != count:
            raise ValueError(unit)
    return all_sections

def scope_rows():
    with (ROOT / "integration/coverage.tsv").open() as f:
        return {row["Target"]:row for row in csv.DictReader(f,delimiter="\t")}

def bibliography():
    raw = (EX / "manuscript/references.md").read_text()
    return re.sub(r"(?m)^\[(\d+)\] ", r"**Ex. \1.** ", raw.split("\n",1)[1]).strip()

def article_text(target, raw):
    # The exercise and paper use different reference numbers and working directories.
    raw = re.sub(r"^\*\*(?:Question|Research question|Experiment|Exercise|Formal exercise|Release exercise)\.\*\* [^\n]*? \*\*[^*]+\*\* ", "", raw, count=1)
    raw = re.sub(r"^\*\*(?:Experiment and limit|Theorem)\.\*\* ", "", raw, count=1)
    raw = raw.replace("**Proof.**", "**Derivation.**")
    raw = re.sub(r"\[(\d+(?:,\d+)*)\]", lambda m:"(Ex. " + m[1].replace(",", ", ") + ")", raw)
    raw = raw.replace("in the appendix", "in the numerical evidence section")
    raw = raw.replace("The appendix gives", "The numerical evidence section gives").replace("The appendix prints", "The numerical evidence section prints")
    if target == "C.1":
        raw = raw.replace("M_n", r"\widetilde M_n").replace(r"\eta",r"\widetilde\eta")
        raw += r" In the notation of the main paper $\widetilde\eta=\eta_W/D$ for the conditional law and $\widetilde M_n=M_n(G,W)/D$. Both conventions therefore give the same unnormalized estimate."
    if target == "C.2":
        raw = raw.replace(r"$\eta$",r"$\widetilde\eta$")
    if target == "A.1":
        raw = raw.replace("by spectral decomposition.", "by spectral decomposition, assuming a trace-class power of the finite-volume transfer matrix.")
    if target == "E.7":
        raw = raw[raw.index("\n\n") + 2:]
        raw = "The four criteria are dependence on gauge data, independence from the desired arithmetic result, specification of the map, and control of the cumulative error.\n\n" + raw
    if target == "F.1":
        raw = raw.replace(r"$99\,998\,242.79662679$",r"approximately $99\,998\,242.7966268$").replace("Each bracket and each cross-check is included.", "The released table contains the mesh endpoints and the computed ordinates. Its floating-point values do not enclose the endpoint signs rigorously.")
    if target == "F.3":
        raw = raw.split("\n\n")[0] + "\n\nThe direct packet and printed-type check are in the exercise project under **exercise/formal/** and **exercise/scripts/**. The paper has a separate root Lean project. The exact listings of all 17 companion theorems appear in the companion proof section."
    if target == "F.4":
        raw = raw.replace("From the root run", "From the exercise directory run").replace("The document's claim index", "The exercise claim index")
    if target == "F.5":
        raw = "Both source editions are included in **originals/** with the release licence and identifiers. The exercise, its source code, simulations and independent packet are expanded under **exercise/**. The integrated verification command is **python3 integration/verify.py**. It checks the manifest, both proof records, source listings and numerical evidence. The project repository is <https://github.com/teknoquants/W2c-Z-Integrated>. The archival record is <https://doi.org/10.5281/zenodo.24647933>."
    if target == "G.8":
        raw = raw.replace("No instance of that structure for the arithmetic half-plane is asserted unconditionally.", "Constructing that instance independently on the arithmetic half-plane remains open.")
    return raw

def ident(key):
    return "r" + key.replace(".", "")

def linked(key):
    return f"[{key}](#{ident(key)})"

def markdown(main, supplement):
    parts = ["PAGECUT", "# Mathematical developments from the exercise {#companion}",
        "The following seven units connect the 44 exercise targets to the results in the main paper. Each entry gives the mathematical scope and links to the checked statements. Model-specific arguments cite the numbered exercise references (Ex.). Experiments identify their finite inputs. The 17 original companion declarations and their written proofs follow Unit G.",
        r"The spatial graph has $m$ undirected links and $D=2m$ oriented links. A finite field has colour rank $N$. The main text uses $1/N$ for holonomy traces. Companion C.1 uses an additional factor $1/D$ throughout its exterior measure and cycle sum. In C.6, the rooted observable instead uses $1/m$. The two limits discussed here are the fixed-coupling cubic thermodynamic limit and the fixed-prime locally tree-like limit."]
    parts.append(
        "| Earlier exercise-paper result | Corresponding statements in this paper | Scope |\n"
        "|---|---|---|\n"
        "| Theorem 1, finite-graph cycle bound | [C.1a](#rC1a)–[C.1d](#rC1d) and [S.3](#rS3) | Full fine-law main term, per-link remainder |\n"
        "| Theorem 2, cubic spectral edge | [A.3](#rA3), [C.3](#rC3), [C.4a](#rC4a)–[C.4b](#rC4b) | Euclidean patch construction in Companion C, with the trial and packing premises explicit in Lean |\n"
        "| Theorem 3, local tree limit | [G.1a](#rG1a)–[G.1b](#rG1b) and [S.10](#rS10) | Fixed prime and fixed length before taking the volume limit |\n"
        "| Corollary 4, collapsed factorization | [G.6a](#rG6a)–[G.6b](#rG6b), [G.8a](#rG8a)–[G.8b](#rG8b), [S.16](#rS16)–[S.17](#rS17) | Conditional zero exclusion and the arithmetic converse |")
    sections = companion_sections()
    rows = scope_rows()
    if set(sections) != set(rows):
        raise ValueError("Missing mathematical scope review")
    by_name = proof_text()
    for u, chapter in CHAPTERS.items():
        if u != "A":
            parts.append("PAGECUT")
        parts.append(f"# Companion {u}. {chapter} {{#companion{u}}}")
        for i in range(1,LABELS[u]+1):
            target = f"{u}.{i}"
            title, raw = sections[target]
            keys = [k for k in main if re.sub("[a-z]+$", "", k)==target]
            keys.extend(k for k,e in supplement.items() if by_name[e["name"].split(".")[-1]][3]==target)
            title = {"G.3":"Analytic continuation under a factorization","G.6":"Sufficient conditions for arithmetic zero exclusion",
                     "B.4":"Fibre and covariant gaps","D.3":"Exterior mass and the positive real singularity"}.get(target,title)
            row = rows[target]
            parts.extend([f"## {target} · {title} {{#app{target.replace('.','')}}}",
                f"**{row['Treatment']}.** {row['Scope in the integrated paper']}",
                "**Related formal results**  " + ", ".join(map(linked,keys)) + ".",
                article_text(target,raw)])
    parts.extend(["PAGECUT","# Companion Lean proofs {#supproof}",
        "These 17 results retain the exercise namespace W2cZ and its four frozen modules. Each statement and proof has its own source citation. The proof text between the original markers is printed verbatim."])
    for k,e in supplement.items():
        _,kind,title,target,statement,proof = by_name[e["name"].split(".")[-1]]
        parts.extend([f"## {kind} {k}. {title} {{#{ident(k)}}}",
                      f"Companion to [exercise {target}](#app{target.replace('.','')}).", statement,
                      "STMTMARK"+k, "**Proof.** "+proof, "PROOFMARK"+k, "CODEMARK"+k])
    return parts

def evidence():
    raw = (EX / "manuscript/evidence.md").read_text()
    raw = raw.replace("# Numerical evidence and reproducibility", "# Numerical evidence from the exercise {#data}")
    raw = re.sub(r"\]\(figures/([a-z_]+)\.png\)",r"](integration/figures/\1.png){width=5.8in}",raw)
    return raw

