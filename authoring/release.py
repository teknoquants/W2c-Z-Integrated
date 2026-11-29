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

"""Build the combined release with source-level coverage and byte-level archive checks."""
import argparse
from pathlib import Path
import json
import re
import sys
from zipfile import ZipFile,ZIP_DEFLATED

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"integration"))
import verify

def linked_source(e,first,last):
    return f"[{first}–{last}]({e['file']}#L{first}-L{last})"

def write_indexes(es,pages):
    rows=["# Index of statements and proofs","",
          "The ID selects a result in the PDF bookmarks. The two source intervals are inclusive. "
          "The 69 main declarations use the WilsonPaper namespace. The 17 companion declarations use W2cZ.","",
          "| Result | PDF page | Lean declaration | Statement lines | Proof lines |",
          "|---|---:|---|---|---|"]
    for k,e in es.items():
        rows.append(f"| {k} | {pages[k]} | {e['name']} | {linked_source(e,e['first'],e['statement_last'])} | {linked_source(e,e['proof_first'],e['last'])} |")
    (ROOT/"INDEX.md").write_text("\n".join(rows)+"\n")
    exercise=verify.companion
    notes=exercise.scope_rows()
    prose=exercise.proof_text()
    source=exercise.companion_sections()
    cross=["# Mathematical crosswalk","",
        "Each of the 44 original targets has a section in the integrated paper. The first result column refers to the main paper and the second to the locked exercise. The index at the project root gives both Lean citations and a PDF page for each named result. The scope column records which premises or evidence the exercise adds.","",
        "| Exercise target | Development | Main results | Companion results | Scope |","|---|---|---|---|---|"]
    for k,row in notes.items():
        unit=k[0]; title=source[k][0]
        src=ROOT/"exercise/manuscript"/(unit+".md")
        lineno=next(i for i,s in enumerate(src.read_text().splitlines(),1) if s.startswith("## "+k+"  "))
        a=[key for key in es if re.sub(r"[a-z]$","",key)==k]
        s=[key for key,name in [(key,v["name"].split(".")[-1]) for key,v in es.items() if key.startswith("S.")] if prose[name][3]==k]
        cross.append(f"| [{k}](../exercise/manuscript/{unit}.md#L{lineno}) | {title} | {', '.join(a)} | {', '.join(s) or '—'} | {row['Scope in the integrated paper']} |")
    (ROOT/"integration/MATHEMATICAL-CROSSWALK.md").write_text("\n".join(cross)+"\n")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output",type=Path)
    args=ap.parse_args()
    output=args.output.resolve()
    if output.is_relative_to(ROOT):
        raise SystemExit("Place the ZIP outside the source tree.")
    es,pages,stats=verify.publication()
    verify.paper.replay(verify.paper.PAPER)
    write_indexes(es,pages)
    proof_record=[{k:v for k,v in e.items() if k!="listing"} for e in es.values() if e["target"].startswith("S.")]
    (ROOT/"integration/records/companion-proofs.json").write_text(json.dumps(proof_record,indent=2,ensure_ascii=False)+"\n")
    (ROOT/"records/publication-checks.json").write_text(json.dumps(stats,indent=2)+"\n")
    inventory=verify.originals()
    # The manifest itself is rewritten after the report, so include it in this path-only inventory.
    inventory["edited_paper_members"] = sorted(set(inventory["edited_paper_members"]) | {"SHA256SUMS"})
    (ROOT/"integration/records/source-comparison.json").write_text(json.dumps(inventory,indent=2)+"\n")
    files=verify.project_files()
    sums=ROOT/"SHA256SUMS"
    sums.write_text("".join(f"{verify.sha(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in files))
    verify.manifest()
    output.parent.mkdir(exist_ok=True,parents=True)
    prefix="W2c-Z-Integrated/"
    files.append(sums)
    notice=" ".join(line for line in (ROOT/"LICENSE").read_text().splitlines() if line).encode("utf-8")
    with ZipFile(output,"w",compression=ZIP_DEFLATED,compresslevel=6) as z:
        z.comment=notice
        for f in sorted(files):
            name=prefix+f.relative_to(ROOT).as_posix()
            z.write(f,name)
            z.getinfo(name).comment=notice
    with ZipFile(output) as z:
        verify.expect(z.comment==notice and all(i.comment==notice for i in z.infolist()),"ZIP member licence")
        verify.expect(z.testzip() is None,"ZIP CRC mismatch")
        verify.expect(len(z.namelist())==len(files) and len(set(z.namelist()))==len(files),"ZIP member inventory")
        for f in files:
            verify.expect(z.read(prefix+f.relative_to(ROOT).as_posix())==f.read_bytes(),"ZIP differs: "+str(f))
    print(f"{len(files)} members verified byte for byte. Both revised source editions included.")
    print(f"{stats['pdf_pages']} black PDF pages, {len(es)} exact Lean listings, {2*len(es)} linked statement and proof references.")
    print("SHA-256",verify.sha(output))

if __name__=="__main__":
    main()

