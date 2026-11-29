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

"""Build the editable research paper and its black-page PDF from canonical Lean sources."""
from __future__ import annotations
import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
import fitz

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from validate import extract, reference
import equation_fallback
import contents
import companion
import cover
import plots
SRC=ROOT/"authoring"
TITLE="Wilson Cycles and the Riemann Hypothesis"
STEM="Wilson-Cycles-and-the-Riemann-Hypothesis"
UNITS={
"A":("The conditional law on an eliminated fibre",
     "Two-link blocking supplies coordinates for the retained field and for the links that remain free. The first results identify the product Haar measure and the normalized conditional weight. The later propositions specify which compactness, mixing and approximation estimates an infinite-volume argument would have to supply."),
"B":("The weighted non-backtracking spectrum",
     "A Wilson cycle carries a matrix. To count its repetitions one needs the trace of the appropriate matrix power. The edge-to-vertex determinant, its real and nonreal roots, and an exactly soluble open box show how much of the problem can be decided by finite linear algebra."),
"C":("Exterior spectral mass and the cycle error",
     "After all exterior eigenvalues have been accounted for, the remaining trace and repeated cycles both have square-root scale. The unresolved information is the exterior conditional mean. Patch estimates describe a mechanism for producing exterior mass; a two-state example isolates what a spectral gap can tell us about its expectation."),
"D":("The logarithmic transform and length grids",
     "The logarithm of a determinant packages traces of all lengths into one variable. Local convergence, differentiation and analytic continuation have distinct hypotheses. The regular reciprocal variable and the periods of geometric grids help identify where an arithmetic analogue would require additional structure."),
"E":("Obstructions to an arithmetic identification",
     "What information must a proposed conversion to ordinary primes preserve? A single geometric staircase fails a direct test against the prime number theorem. A transfer can succeed if it controls the cumulative mismatch with the von Mangoldt weights. The other results test positivity, limits and the loss of higher character data."),
"F":("Evidence from finite computations and proof records",
     "A finite table can certify a deterministic interval, an algebraic identity or consistency of recorded files. Each proposition here states the exact reach of its evidence. The independent calculations in this edition are listed after Unit G."),
"G":("From a local graph limit to arithmetic zero exclusion",
     "Sparse local cycles can make a normalized graph logarithm vanish throughout its initial disk. To see what an arithmetic transfer would still require, we pass to the ordinary zeta function. The final sequence of results starts from the Chebyshev error, continues its Mellin transform and excludes zeros by a holomorphic differential equation.")}
PALETTE={"182432":"E9EDF1","122539":"ECF3F8","174868":"88CFF7",
         "264C51":"ADDBD0","385368":"AED1EB","425963":"BBD1D9","243648":"D3E1EC",
         "D6E5EA":"263844","EAF0F2":"15232C","CBD8DF":"384953","FFFFFF":"000000",
         "000000":"F0F2F1","808080":"91A0AD","4F81BD":"8BCFFF","0563C1":"8BCFFF"}
PALETTE.update(cover.COLORS)

def tag(name,**attrs):
    x=OxmlElement(name)
    for k,v in attrs.items():x.set(qn(k),str(v))
    return x

def paper_entries():
    data={}
    for path in sorted(SRC.glob("results-*.md")):
        raw=path.read_text()
        for item in raw.split("@@ ")[1:]:
            title,statement,proof=item.strip().splitlines()
            key,kind,name=title.split("|")
            if key in data: raise ValueError(key)
            data[key]=(kind,name,statement,proof)
    return data

def full_markdown(entries):
    records=paper_entries()
    if set(entries)!=set(records): raise ValueError(f"unmatched source/prose: {set(entries)^set(records)}")
    groups=[(SRC/"front.md").read_text()]
    for u,(title,intro) in UNITS.items():
        groups+=["PAGECUT",f"# Unit {u}. {title} {{#unit{u}}}",intro]
        for key,e in entries.items():
            if key[0]!=u:continue
            kind,name,statement,proof=records[key]
            anchor="r"+key.replace(".","")
            groups+=[f"## {kind} {key}. {name} {{#{anchor}}}",statement,
                     f"STMTMARK{key}",f"**Proof.** {proof}",f"PROOFMARK{key}",f"CODEMARK{key}"]
    more = companion.exercise_entries()
    groups += companion.markdown(entries, more)
    back = (SRC/"back.md").read_text().replace("EVIDENCEMARK",companion.evidence()).replace("EXBIBMARK",companion.bibliography())
    groups += ["PAGECUT",back]
    notice = (ROOT/"LICENSE").read_text().strip()
    source_notice = "\n\n".join(" ".join(p.splitlines()) for p in notice.split("\n\n"))
    groups[-1] = groups[-1].replace(source_notice, "LICENSEMARK")
    return "\n\n".join(groups).replace("99{,}998{,}242.79662679","99{,}998{,}242.79662678")

def fonts(style,name,size,color=None):
    style.font.name=name;style.font.size=Pt(size)
    if color: style.font.color.rgb=RGBColor.from_string(color)
    rpr=style.element.get_or_add_rPr(); rf=rpr.find(qn("w:rFonts"))
    if rf is None:rf=tag("w:rFonts");rpr.insert(0,rf)
    for k in ("ascii","hAnsi","eastAsia","cs"):
        rf.set(qn("w:"+k),name)
    for key in ("asciiTheme","hAnsiTheme","eastAsiaTheme","cstheme"):
        rf.attrib.pop(qn("w:"+key),None)

def body_style(doc,name,family,size,color,before,after,spacing,keep=False):
    if name not in doc.styles: doc.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
    s=doc.styles[name];fonts(s,family,size,color)
    form=s.paragraph_format;form.space_before=Pt(before);form.space_after=Pt(after)
    form.line_spacing=spacing;form.keep_with_next=keep;form.widow_control=True
    return s

def styles(doc):
    body_style(doc,"Normal","Liberation Serif",11.4,"182432",0,6.5,1.13)
    for nm in ("Body Text","First Paragraph","Compact"):
        s=body_style(doc,nm,"Liberation Serif",11.4,"182432",0,6.5,1.13)
        s.paragraph_format.first_line_indent=Pt(0)
    for nm,size,clr in [("Heading 1",23,"122539"),("Heading 2",15,"174868")]:
        s=body_style(doc,nm,"Liberation Sans",size,clr,14 if size==15 else 3,6,1.04,True)
        s.font.bold=True
    title_style=body_style(doc,"Cover Title","Liberation Serif",34,"122539",28,10,1.02,True)
    title_style.font.bold=True
    sub=body_style(doc,"Cover Subtitle","Liberation Sans",16,"174868",0,18,1.13,True)
    body_style(doc,"Cover Meta","Liberation Sans",10,"385368",14,3,1.24)
    s=body_style(doc,"Proof Reference","Liberation Sans",8.65,"385368",0,5,1.04)
    s.paragraph_format.keep_together=True
    s=body_style(doc,"Lean Source","DejaVu Sans Mono",8.65,"264C51",2,12,1.07)
    s.paragraph_format.keep_together=False;s.paragraph_format.widow_control=False
    s.paragraph_format.left_indent=Inches(.08)
    body_style(doc,"Running Text","Liberation Sans",8,"425963",0,0,1)
    body_style(doc,"Table Text","Liberation Sans",9.2,"243648",1.7,2.3,1.04)
    body_style(doc,"License Text","Liberation Serif",10.5,"182432",0,6,1.1)
    if "Hyperlink" in doc.styles: doc.styles["Hyperlink"].font.color.rgb=RGBColor.from_string("174868")
    sec=doc.sections[0];sec.page_height=Inches(11.69);sec.page_width=Inches(8.27)
    sec.left_margin=Inches(.78);sec.right_margin=Inches(.75)
    sec.top_margin=Inches(.73);sec.bottom_margin=Inches(.70)
    sec.header_distance=Inches(.31);sec.footer_distance=Inches(.31)
    sec.different_first_page_header_footer=True
    p=sec.header.paragraphs[0];p.style=doc.styles["Running Text"]
    p.add_run("WILSON CYCLES AND THE RIEMANN HYPOTHESIS")
    p=sec.footer.paragraphs[0];p.style=doc.styles["Running Text"];p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    p.add_run("W2c-Z   /   ")._r.addnext(tag("w:fldSimple",**{"w:instr":"PAGE"}))
    doc.core_properties.title=TITLE;doc.core_properties.subject="Conditional Wilson measures and arithmetic zero exclusion"
    doc.core_properties.author=cover.AUTHORS;doc.core_properties.keywords="Lean 4, Chebyshev, Wilson cycles"
    for t in doc.tables:
        for i,row in enumerate(t.rows):
            for cell in row.cells:
                if i==0:cell._tc.get_or_add_tcPr().append(tag("w:shd",**{"w:fill":"D6E5EA"}))
                for p in cell.paragraphs:
                    p.style=doc.styles["Table Text"]
                    if i==0:
                        for r in p.runs:r.bold=True
            row._tr.get_or_add_trPr().append(tag("w:cantSplit"))
            if i==0:row._tr.get_or_add_trPr().append(tag("w:tblHeader"))

def set_paragraph(p,style,text):
    p.clear();p.style=style;p.add_run(text)

def definition_list():
    sources = sorted((ROOT/"WilsonPaper").glob("*.lean")) + sorted((ROOT/"exercise/formal/W2cZ").glob("*.lean"))
    for file in sources:
        lines=file.read_text().splitlines()
        for i,line in enumerate(lines):
            if re.match(r"^(noncomputable )?(def|structure) ",line):
                j=i+1
                while j<len(lines) and lines[j].strip() and not lines[j].startswith(("--","end ")):
                    j+=1
                yield f"{file.relative_to(ROOT)}   lines {i+1}–{j}", "\n".join(lines[i:j])

def fix_document(doc,entries):
    styles(doc)
    for p in list(doc.paragraphs):
        if p.style.name=="Heading 1" and p.text.strip().lower()!=TITLE.lower():
            p.paragraph_format.page_break_before = p.text.strip() not in {"The two counting problems","Companion A. Wilson measures and local estimates"}
        t=p.text.strip()
        if t=="INSTITUTIONALCOVER":
            cover.add_page(p)
        elif t==TITLE or t=="Wilson cycles and the Riemann hypothesis":
            p.style="Cover Title"
        elif t=="SUBTITLEMARK":
            set_paragraph(p,"Cover Subtitle","The eliminated-fibre gap, the exterior spectral measure, and the arithmetic error term")
        elif t=="COVERMETA":
            set_paragraph(p,"Cover Meta","Weak-Coupling Series   ·   W2c-Z research paper\n28 November 2026   ·   44 exercise targets   ·   69 Lean 4.36.0 results\n\nGitHub   https://github.com/teknoquants/W2c-Z-Integrated\nDOI   https://doi.org/10.5281/zenodo.24647933")
        elif t=="PAGECUT":
            # A page-break property on the following paragraph avoids empty trailing pages.
            nxt=p._p.getnext()
            while nxt is not None and nxt.tag!=qn("w:p"):
                nxt=nxt.getnext()
            if nxt is not None and nxt.tag==qn("w:p"):
                nxt.get_or_add_pPr().append(tag("w:pageBreakBefore"))
            p._p.getparent().remove(p._p)
        elif t.startswith(("STMTMARK","PROOFMARK","CODEMARK")):
            prefix=re.match(r"[A-Z]+MARK",t)[0];key=t[len(prefix):];e=entries[key]
            if prefix=="CODEMARK":
                set_paragraph(p,"Lean Source",e["listing"])
                mark=str(10000+list(entries).index(key))
                p._p.insert(1,tag("w:bookmarkStart",**{"w:id":mark,"w:name":"lean_"+key.replace(".","_")}))
                p._p.append(tag("w:bookmarkEnd",**{"w:id":mark}))
            else:
                kind="Statement" if prefix=="STMTMARK" else "Proof"
                set_paragraph(p,"Proof Reference",reference(e,kind))
                link=tag("w:hyperlink",**{"w:anchor":"lean_"+key.replace(".","_"),"w:history":"1"})
                run=p.runs[0]._r
                p._p.append(link);link.append(run)
                p.paragraph_format.keep_with_next=(kind=="Proof")
                # The mathematical paragraph and its citation stay together.
                prev=p._p.getprevious()
                if prev is not None and prev.tag==qn("w:p"):
                    prev.get_or_add_pPr().append(tag("w:keepNext"))
        elif t=="DEFINITIONMARK":
            for ref,src in definition_list():
                p.insert_paragraph_before(ref,style="Proof Reference")
                p.insert_paragraph_before(src,style="Lean Source")
            p._p.getparent().remove(p._p)
        elif t=="LICENSEMARK":
            license=(ROOT/"LICENSE").read_text().strip()
            for par in license.split("\n\n"):
                p.insert_paragraph_before(" ".join(par.splitlines()),style="License Text")
            p._p.getparent().remove(p._p)
        elif t in ("Reproducing the proofs","Definitions used by the listings","References and repository","Licence"):
            p.paragraph_format.page_break_before=True
    contents.insert(doc)
    # Word and LibreOffice both have access to a mathematical font supporting the OMML glyphs.
    settings=doc.settings.element
    for elem in settings.iter(qn("m:mathFont")):elem.set(qn("m:val"),"DejaVu Math TeX Gyre")

def palette(hexstr):
    s=hexstr.upper()
    if s in PALETTE: return PALETTE[s]
    if not re.fullmatch(r"[0-9A-F]{6}",s):return "F0F2F1"
    rgb=[int(s[i:i+2],16)/255 for i in (0,2,4)]
    l=.21*rgb[0]+.72*rgb[1]+.07*rgb[2]
    v=max(0,min(255,round(240*(1-l))))
    return "".join(f"{v:02X}" for _ in range(3))

def dark_word(doc,path,work):
    root=doc.element
    root.insert(0,tag("w:background",**{"w:color":"000000"}))
    doc.settings.element.append(tag("w:displayBackgroundShape"))
    nodes=[root,doc.styles.element,doc.sections[0].header._element,doc.sections[0].footer._element]
    for node in nodes:
        for c in node.iter(qn("w:color")):
            old=c.get(qn("w:val"),"000000")
            for x in list(c.attrib):
                if x!=qn("w:val"):c.attrib.pop(x)
            c.set(qn("w:val"),palette(old))
        for sh in node.iter(qn("w:shd")):
            old=sh.get(qn("w:fill"))
            if old and old!="auto":sh.set(qn("w:fill"),palette(old))
    for r in root.iter(qn("m:r")):
        rp=r.find(qn("w:rPr"))
        if rp is None:
            rp=tag("w:rPr")
            first=r.find(qn("m:rPr"));r.insert(0 if first is None else 1,rp)
        col=rp.find(qn("w:color"))
        if col is None:rp.append(tag("w:color",**{"w:val":"E9EDF1"}))
    equation_fallback.add(doc,work/"math-fallbacks")
    doc.save(path)

def recolour_stream(stream):
    num=rb"(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)"
    pattern=rb"(?<![a-zA-Z0-9.])("+num+rb")[ \t]+("+num+rb")[ \t]+("+num+rb")[ \t]+(rg|RG)\b|(?<![a-zA-Z0-9.])("+num+rb")[ \t]+(g|G)\b"
    def repl(m):
        vals=[float(x) for x in (m.group(1,2,3) if m[1] else [m[5]]*3)]
        old="".join(f"{max(0,min(255,round(v*255))):02X}" for v in vals)
        new=palette(old);op=m[4] or (b"RG" if m[6]==b"G" else b"rg")
        return (" ".join(f"{int(new[i:i+2],16)/255:.5f}" for i in (0,2,4))+" ").encode()+op
    return re.sub(pattern,repl,stream)

def dark_pdf(light,out):
    pdf=fitz.open(light)
    for page in pdf:
        page.clean_contents()
        ref=page.get_contents()[0]
        bounds=page.mediabox
        bg=f"q 0 0 0 rg 0 0 {bounds.width:.3f} {bounds.height:.3f} re f Q\n".encode()
        pdf.update_stream(ref,bg+b"0.94 0.95 0.95 rg 0.94 0.95 0.95 RG\n"+recolour_stream(pdf.xref_stream(ref)))
    for x in range(1,pdf.xref_length()):
        if pdf.xref_is_stream(x) and pdf.xref_get_key(x,"Subtype")[1]=="/Form":
            pdf.update_stream(x,recolour_stream(pdf.xref_stream(x)))
    # Make every result navigable in PDF readers, including targets spanning two pages.
    es = {**extract(), **companion.exercise_entries()}
    prose = paper_entries()
    for key,kind,title,_,statement,proof in companion.proof_text().values():
        prose[key] = (kind,title,statement,proof)
    names={f"{k}.":(kind+" "+k+". "+title) for k,(kind,title,_,_) in prose.items()}
    mains=["The two counting problems","The conditional Wilson measure and its exterior modes",
           "The missing step in blocking","Reading the results",
           *[f"Unit {u}. {title}" for u,(title,_) in UNITS.items()],
           "Finite examples and the proof record","Reproducing the proofs",
           "Definitions used by the listings","References and repository","Licence"]
    mains.extend([contents.TITLE, "Abstract", "Mathematical developments from the exercise","Companion Lean proofs",
                  "Numerical evidence from the exercise","Exercise references",
                  *[f"Companion {k}. {v}" for k,v in companion.CHAPTERS.items()]])
    toc=[[1,TITLE,1]];seen=set()
    for i,page in enumerate(pdf):
        for b in page.get_text("dict")["blocks"]:
            for line in b.get("lines",[]):
                spans=line["spans"];text="".join(sp["text"] for sp in spans).strip()
                if not spans or max(sp["size"] for sp in spans)<12.1:continue
                match=re.match(r"^(?:Theorem|Proposition|Lemma|Corollary) ([A-GS]\.[0-9]+[a-z]?\.) ",text)
                found=names.get(match[1]) if match else next((m for m in mains if m.startswith(text) and len(text)>5),None)
                if not found or found in seen:continue
                seen.add(found);level=2 if match else 1
                dest={"kind":fitz.LINK_GOTO,"page":i,"to":fitz.Point(50,max(0,line["bbox"][1]-18)),"zoom":0.0}
                toc.append([level,found,i+1,dest])
    if sum(e[0]==2 for e in toc)!=len(es):
        raise ValueError("missing PDF result bookmarks: "+str(set(names.values())-seen))
    pdf.set_toc(toc,collapse=1)
    pdf.set_metadata({**pdf.metadata,"title":TITLE,"author":cover.AUTHORS})
    pdf.save(out,garbage=4,deflate=True)
    pdf.close()

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--work",type=Path)
    args=parser.parse_args()
    temp=tempfile.TemporaryDirectory() if not args.work else None
    directory=(args.work or Path(temp.name)).resolve();directory.mkdir(parents=True,exist_ok=True)
    out=ROOT/"publication";out.mkdir(exist_ok=True)
    plots.build()
    es=extract();md=directory/"paper.md";md.write_text(full_markdown(es))
    combined = {**es, **companion.exercise_entries()}
    base=directory/"source.docx"
    subprocess.run(["pandoc","-f","markdown+tex_math_dollars","-t","docx","--resource-path",str(ROOT),str(md),"-o",str(base)],check=True)
    doc=Document(base);fix_document(doc,combined)
    light=directory/"print.docx";doc.save(light)
    subprocess.run(["soffice","-env:UserInstallation="+(directory/"lo-profile").as_uri(),
                    "--headless","--convert-to","pdf","--outdir",str(directory),str(light)],check=True)
    dark_pdf(directory/"print.pdf",out/(STEM+".pdf"))
    contents.cache_numbers(doc,out/(STEM+".pdf"))
    dark_word(doc,out/(STEM+".docx"),directory)
    print(f"Generated Word and PDF editions for {len(combined)} declarations.")
if __name__=="__main__":main()

