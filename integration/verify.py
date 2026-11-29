# MIT License
#
# Copyright (c) 2026 W2c-Z exercise contributors
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

"""Verify the combined publication, original archives, two proof projects and numerical replay."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import fitz

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/"authoring"), str(ROOT/"scripts")]
import companion
import validate as paper
ORCIDS = {"https://orcid.org/0009-0009-5011-2135","https://orcid.org/0009-0002-4595-736X"}
SOURCE_EDITIONS = {
    "originals/W2c-Z-Complete-Exercise.zip":"4ff3392e2611b8b81c65c2953240f4c004d999350b2ad614fce75af2b9b86e57",
    "originals/W2c-Z-White-Paper-and-Lean.zip":"f4125b0061ea94adedb86a49c1d0633448838175e1d1cb936f36921f60efaaee"}
# These are precisely the paper-edition files replaced for the integrated publication.
PUBLICATION_CHANGES = {"README.md","INDEX.md","SHA256SUMS","requirements-authoring.txt",
    "authoring/front.md","authoring/back.md","authoring/build_paper.py","authoring/release.py",
    "records/publication-checks.json", "publication/"+paper.PAPER.name,
    "publication/"+paper.PAPER.with_suffix(".pdf").name}

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def expect(condition,msg):
    if not condition:
        raise ValueError(msg)

def project_files():
    ignore = {".lake",".git",".venv","venv","__pycache__"}
    top = ("authoring","scripts","records","publication","WilsonPaper","integration","exercise","originals")
    files = [p for p in ROOT.iterdir() if p.is_file() and not p.name.startswith(".") and p.name!="SHA256SUMS"]
    for name in top:
        for parent, dirs, names in os.walk(ROOT/name):
            dirs[:] = [d for d in dirs if d not in ignore and not d.startswith(".")]
            files += [Path(parent)/n for n in names if not n.startswith(".") and not n.endswith((".pyc",".pyo"))]
    return sorted(files)

def originals():
    changed=[]
    checked={}
    for name,digest in SOURCE_EDITIONS.items():
        source=ROOT/name
        expect(sha(source)==digest,"Original archive changed: "+name)
        is_ex="Complete-Exercise" in name
        base=ROOT/"exercise" if is_ex else ROOT
        with ZipFile(source) as z:
            expect(z.testzip() is None,"Damaged source ZIP: "+name)
            members=[i for i in z.infolist() if not i.is_dir()]
            for item in members:
                parts=PurePosixPath(item.filename).parts
                expect(len(parts)>1 and ".." not in parts and not item.filename.startswith("/"),"Invalid source member")
                rel=Path(*parts[1:])
                active=base/rel
                expect(active.is_file(),"Missing original member: "+str(rel))
                if active.read_bytes()!=z.read(item):
                    expect(not is_ex and rel.as_posix() in PUBLICATION_CHANGES,"Unexpected edit to "+str(rel))
                    changed.append(rel.as_posix())
            checked[name]=len(members)
    return {"original_members":checked,"edited_paper_members":sorted(changed)}

def manifest():
    rows=(ROOT/"SHA256SUMS").read_text().splitlines()
    recorded={row[66:]:row[:64] for row in rows}
    expect(len(recorded)==len(rows),"Duplicate manifest entry")
    current={p.relative_to(ROOT).as_posix():p for p in project_files()}
    missing=recorded.keys() - current.keys()
    expect(not missing,"Missing manifest entries: "+str(sorted(missing)))
    for name,digest in recorded.items():
        expect(sha(current[name])==digest,"Checksum mismatch: "+name)
    return len(recorded)

def publication():
    word=paper.PAPER
    main,more=paper.extract(),companion.exercise_entries()
    es={**main,**more}
    with ZipFile(word) as z:
        xml=ET.fromstring(z.read("word/document.xml"))
        rel=ET.fromstring(z.read("word/_rels/document.xml.rels"))
    W=paper.WORD
    expect(xml.find(W+"background").get(W+"color")=="000000","Word page background")
    expect(ORCIDS <= {r.get("Target") for r in rel},"Missing Word author link")
    paras=list(xml.iter(W+"p"))
    vals=[paper.paragraph_text(p) for p in paras]
    bookmarks={x.get(W+"name") for x in xml.iter(W+"bookmarkStart")}
    for k,e in es.items():
        refs=[paper.reference(e,kind) for kind in ("Statement","Proof")]
        listing=e["listing"]
        for f in [*refs,listing]:
            expect(vals.count(f)==1,"Inexact or duplicated Word listing/citation: "+k)
        i,j,t=[vals.index(f) for f in [*refs,listing]]
        expect(0<i<j<t and vals[i-1].strip() and vals[j-1].startswith("Proof."),"Statement/proof association: "+k)
        anchor="lean_"+k.replace(".","_")
        expect(anchor in bookmarks,"Missing Word listing anchor: "+k)
        for pos in (i,j):
            expect(any(a.get(W+"anchor")==anchor for a in paras[pos].iter(W+"hyperlink")),"Word citation destination: "+k)
    expect(set(companion.scope_rows())==set(companion.companion_sections()),"Exercise crosswalk")
    pages={}
    with fitz.open(word.with_suffix(".pdf")) as pdf:
        first=pdf[0].get_text()
        expect("XISOSIS" in "".join(first.split()),"Institutional imprint missing")
        for key in ("WILSON CYCLES AND THE","RIEMANN HYPOTHESIS","Roger Cooperman","Petrunina",
                    "Vienna","[GITHUB PLACEHOLDER]","[DOI PLACEHOLDER]"):
            expect(key in first,"Missing cover text: "+key)
        expect(ORCIDS <= {l.get("uri") for l in pdf[0].get_links()},"Missing PDF author link")
        for level,title,page in pdf.get_toc():
            hit=re.match(r"^(?:Lemma|Proposition|Theorem|Corollary) ([A-GS]\.\d+[a-z]?)\. ",title)
            if level==2 and hit:
                expect(hit[1] not in pages,"Duplicate formal bookmark: "+hit[1])
                pages[hit[1]]=page
        expect(pages.keys()==es.keys(),"PDF declaration bookmarks")
        internal=0
        for p in pdf:
            pix=p.get_pixmap(matrix=fitz.Matrix(.35,.35),alpha=False)
            for x,y in [(2,2),(pix.width-3,2),(2,pix.height-3),(pix.width-3,pix.height-3)]:
                expect(pix.pixel(x,y)==(0,0,0),f"PDF background page {p.number+1}")
            expect(len(p.get_text().strip())>65,f"Unexpected empty page {p.number+1}")
            internal+=sum(l["kind"]==fitz.LINK_GOTO for l in p.get_links())
        expect(internal>=2*len(es),"Missing PDF proof links")
        summary={"exercise_targets":44,"main_declarations":len(main),"companion_declarations":len(more),
            "declarations":len(es),"statement_and_proof_references":2*len(es),"word_verbatim_listings":len(es),
            "pdf_pages":len(pdf),"pdf_result_bookmarks":len(pages),"pdf_internal_links":internal,
            "word_black_background":True,"black_background_verified_on_every_page":True,
            "four_figures":len({im[0] for p in pdf for im in p.get_images()} )==4,
            "word_sha256":sha(word),"pdf_sha256":sha(word.with_suffix(".pdf"))}
        expect(summary["four_figures"],"Four numerical plots expected")
    return es,pages,summary

def run(path,args,**kwargs):
    env=dict(os.environ,OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(args,cwd=path,check=True,env=env,**kwargs)

def copy_lean_sources(dest):
    for name in ("Audit.lean","WilsonPaper.lean","lakefile.toml","lake-manifest.json","lean-toolchain","LICENSE"):
        shutil.copy2(ROOT/name,dest/name)
    for name in ("WilsonPaper","scripts","records"):
        shutil.copytree(ROOT/name,dest/name,ignore=shutil.ignore_patterns("__pycache__"))

def deps(project,source,provided):
    link=(source/".lake/packages").resolve() if not provided else provided.resolve()
    if (link/"mathlib").is_dir():
        (project/".lake").mkdir(exist_ok=True)
        (project/".lake/packages").symlink_to(link,target_is_directory=True)
    else:
        run(project,["lake","exe","cache","get"])

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lean",action="store_true",help="also rebuild and kernel-audit both Lean projects in temporary working copies")
    ap.add_argument("--packages",type=Path,help="existing compatible .lake/packages cache for --lean")
    args=ap.parse_args()
    count=manifest()
    originals()
    print(f"{count} hashes verified. Both original archives and their source trees checked.",flush=True)
    paper.replay(paper.PAPER)
    _,_,stats=publication()
    print(f"{stats['declarations']} exact Word listings, {stats['statement_and_proof_references']} linked source citations and {stats['pdf_pages']} black PDF pages verified.",flush=True)
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        ex=folder/"exercise"
        shutil.copytree(ROOT/"exercise",ex,ignore=shutil.ignore_patterns(".lake","__pycache__"))
        run(ex,[sys.executable,"scripts/reproduce.py","verify"])
        with (ex/"records/validation.csv").open() as f:
            tests=list(csv.DictReader(f))
        expect(len(tests)==451 and {r["target"] for r in tests}==set(companion.scope_rows()) and
               all(r["status"]=="pass" for r in tests),"Incomplete target-tagged numerical replay")
        f=run(ROOT,[sys.executable,"scripts/finite_checks.py"],capture_output=True,text=True)
        expect(json.loads(f.stdout)==json.loads((ROOT/"records/finite-checks.json").read_text()),"Paper finite-check outputs differ")
        print("Paper finite computations reproduced, including the prime-power sieve through 100,000,000.",flush=True)
        if args.lean:
            p=folder/"paper"
            p.mkdir()
            copy_lean_sources(p)
            deps(p,ROOT,args.packages)
            deps(ex/"formal",ROOT/"exercise/formal",args.packages)
            run(p,[sys.executable,"scripts/validate.py","build"])
            run(ex,[sys.executable,"scripts/formal_audit.py","--run"])
            run(ex,[sys.executable,"scripts/check_return.py","records/final.local.out"])
            for freshly,shipped in [(p,ROOT),(ex,ROOT/"exercise")]:
                expect((freshly/"records/final.local.out").read_bytes()==(shipped/"records/final.local.out").read_bytes(),"Fresh Lean return differs from the supplied build with the pinned toolchain")
            print("Both fresh kernel returns match the retained transcripts byte for byte.",flush=True)

if __name__=="__main__":
    main()

