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

"""Build the Lean evidence or replay the checked statements against the Word paper."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "records"
MANIFEST = RECORDS / "results.json"
PUB = ROOT / "publication"
PAPER = PUB / "Wilson-Cycles-and-the-Riemann-Hypothesis.docx"
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ALLOWED = {"propext", "Quot.sound", "Classical.choice"}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def result_key(label):
    m = re.fullmatch(r"([A-G])\.(\d+)([a-z]?)", label)
    if not m:
        raise ValueError(label)
    return m[1], int(m[2]), m[3]

def extract():
    entries = {}
    for path in sorted((ROOT / "WilsonPaper").glob("*.lean")):
        data = path.read_bytes()
        lines = data.decode("utf-8").splitlines()
        if not data.startswith(("/-\n" + (ROOT / "LICENSE").read_text() + "-/\n").encode()):
            raise ValueError(f"missing license in {path.name}")
        program = data.decode("utf-8").split("-/\n", 1)[1]
        if re.search(r"\b(sorry|admit|axiom|native_decide|unsafe)\b", program):
            raise ValueError(f"forbidden declaration or placeholder in {path.name}")
        for i, line in enumerate(lines):
            if not line.startswith("-- result "):
                continue
            label = line.removeprefix("-- result ")
            end = lines.index("-- end", i + 1)
            start = i + 1
            match = re.fullmatch(r"theorem\s+(\w+).*", lines[start])
            if not match or label in entries:
                raise ValueError(f"missing or duplicate declaration {label}")
            body = next(j for j in range(start, end) if re.search(r"\s:=(?:\s*by\b.*|\s*)$", lines[j]))
            # The := delimiter is part of the statement's final source line.
            # Term-style proofs that follow := on a fresh line start on that line.
            proof = body if not lines[body].rstrip().endswith(":=") else body+1
            snippet = "\n".join(lines[start:end])
            entries[label] = {"target":label, "file":path.relative_to(ROOT).as_posix(),
                "name":"WilsonPaper."+match[1], "first":start+1, "statement_last":body+1,
                "proof_first":proof+1, "last":end, "file_sha256":sha(data),
                "listing_sha256":sha(snippet.encode("utf-8")), "listing":snippet}
    ranges = dict(zip("ABCDEFG", (6,6,7,5,7,5,8)))
    expected = {f"{u}.{i}" for u,n in ranges.items() for i in range(1,n+1)}
    if {re.sub(r"[a-z]+$", "", k) for k in entries} != expected:
        raise ValueError("target coverage differs from the 44-target A–G index")
    if len({e["name"] for e in entries.values()}) != len(entries):
        raise ValueError("reused declaration name")
    return {k:entries[k] for k in sorted(entries, key=result_key)}

def reference(e, kind):
    a,b = ((e["first"],e["statement_last"]) if kind=="Statement" else
           (e["proof_first"],e["last"]))
    return f"{kind} source   {e['file']}   lines {a}–{b}   {e['name']}"

def serialise(entries):
    return [{k:v for k,v in e.items() if k!="listing"} for e in entries.values()]

def prepare():
    es = extract()
    RECORDS.mkdir(exist_ok=True)
    MANIFEST.write_text(json.dumps(serialise(es), indent=2, ensure_ascii=False)+"\n")
    license = (ROOT / "LICENSE").read_text().strip()
    cmds = [f"#check {e['name']}\n#print axioms {e['name']}" for e in es.values()]
    (ROOT / "Audit.lean").write_text("/-\n"+license+"\n-/\nimport WilsonPaper\n\n"+"\n\n".join(cmds)+"\n")
    return es

def audit_record(es, transcript):
    text = transcript.read_text()
    if re.search(r"(?m)(?:^|: )error:|sorryAx|Lean\.trustCompiler",text):
        raise ValueError("error or unexpected axiom in Lean output")
    found={}
    for name, raw in re.findall(r"'(WilsonPaper\.\w+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",text):
        if name in found:
            raise ValueError(f"duplicate axiom report for {name}")
        found[name] = sorted(x.strip() for x in raw.split(",") if x.strip())
    if set(found)!={e["name"] for e in es.values()}:
        raise ValueError("axiom transcript has missing or extra names")
    for name,axioms in found.items():
        if not set(axioms)<=ALLOWED:
            raise ValueError(f"undeclared axiom in {name}: {axioms}")
    return found

def build():
    es=prepare()
    for args,file in [(["lean","--version"],"toolchain.txt"),(["lake","build"],"build.log"),
                      (["lake","env","lean","Audit.lean"],"final.local.out")]:
        with (RECORDS/file).open("w") as log:
            subprocess.run(args,check=True,cwd=ROOT,stdout=log,stderr=subprocess.STDOUT)
    records=audit_record(es, RECORDS/"final.local.out")
    (RECORDS/"axioms.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
    print(f"Kernel check and axiom audit passed for {len(es)} declarations.")

def paragraph_text(p):
    return "".join(t.text or "" if t.tag==WORD+"t" else "\n" for t in p.iter()
                   if t.tag in {WORD+"t",WORD+"br"})

def replay(paper):
    es=extract()
    if serialise(es)!=json.loads(MANIFEST.read_text()):
        raise ValueError("source no longer matches frozen declarations")
    reported=audit_record(es, RECORDS/"final.local.out")
    if reported!=json.loads((RECORDS/"axioms.json").read_text()):
        raise ValueError("axiom record and transcript disagree")
    with ZipFile(paper) as z:
        root=ET.fromstring(z.read("word/document.xml"))
    paras=[paragraph_text(p) for p in root.iter(WORD+"p")]
    for e in es.values():
        fields=[reference(e,"Statement"),reference(e,"Proof"),e["listing"]]
        if any(paras.count(f)!=1 for f in fields):
            raise ValueError(f"inexact or duplicated source reference or printed listing for {e['target']}")
        i,j,k=map(paras.index,fields)
        if not i<j<k or not paras[i-1].strip() or not paras[j-1].startswith("Proof."):
            raise ValueError(f"statement/proof/listing order for {e['target']}")
    print(f"Verified 44 target IDs, {len(es)} declarations, {2*len(es)} exact references, "
          f"{len(es)} verbatim listings, and {len(reported)} axiom reports.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=["prepare","build","replay"])
    parser.add_argument("--paper",type=Path,default=PAPER)
    args=parser.parse_args()
    if args.command=="prepare":
        print(f"Recorded {len(prepare())} declarations.")
    elif args.command=="build":
        build()
    else:
        replay(args.paper)

