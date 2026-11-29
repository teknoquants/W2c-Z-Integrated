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

"""Keep editable Office Math and supply a light-ink inline image for fallback readers."""
from copy import deepcopy
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
import fitz
from lxml import etree
from PIL import Image, ImageChops, ImageOps

MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
SCALE = 4
MARKER = "BASE"

def formula_id(eq):
    return sha256(etree.tostring(eq,method="c14n",exclusive=True)).hexdigest()

def build_atlas(groups,work):
    atlas=Document()
    s=atlas.sections[0]
    s.page_width=Inches(21)
    s.page_height=Inches(3.5)
    s.top_margin=s.bottom_margin=Inches(.35)
    s.left_margin=s.right_margin=Inches(.4)
    normal=atlas.styles["Normal"]
    normal.font.name="Liberation Serif"
    normal.font.size=Pt(11.4)
    for setting in atlas.settings.element.iter(qn("m:mathFont")):
        setting.set(qn("m:val"),"DejaVu Math TeX Gyre")
    for i,eq in enumerate(groups.values()):
        p=atlas.add_paragraph()
        p.paragraph_format.page_break_before=i>0
        p.paragraph_format.space_after=Pt(0)
        marker=p.add_run(MARKER)
        marker.font.color.rgb=RGBColor.from_string("FF0000")
        p.add_run("    ")
        copy=deepcopy(eq)
        for color in copy.iter(qn("w:color")):
            color.set(qn("w:val"),"000000")
        p._p.append(copy)
    path=work/"atlas.docx"
    atlas.save(path)
    subprocess.run(["soffice","-env:UserInstallation="+(work/"lo").as_uri(),"--headless",
                    "--convert-to","pdf","--outdir",str(work),str(path)],check=True)
    sizes={}
    with fitz.open(work/"atlas.pdf") as pdf:
        if len(pdf)!=len(groups):
            raise ValueError("An Office Math expression overflowed its atlas page")
        for key,page in zip(groups,pdf):
            spans=[sp for block in page.get_text("dict")["blocks"] for line in block.get("lines",[]) for sp in line["spans"]]
            marker=next(sp for sp in spans if sp["text"].strip()==MARKER and sp["color"]==0xff0000)
            left=page.search_for(MARKER)[0].x1+1
            boxes=[fitz.Rect(r) for kind,r in page.get_bboxlog() if r[2]>left+2 and r[2]-r[0]<page.rect.width-10]
            if not boxes:
                raise ValueError("Missing ink in equation "+key)
            bounds=fitz.Rect(boxes[0])
            for r in boxes[1:]:
                bounds|=r
            clip=fitz.Rect(max(left,bounds.x0-3),max(0,bounds.y0-3),
                           min(page.rect.width,bounds.x1+3),min(page.rect.height,bounds.y1+3))
            pix=page.get_pixmap(matrix=fitz.Matrix(SCALE,SCALE),clip=clip,alpha=False)
            rendered=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
            # Use red-channel ink: a red baseline marker, even if touched by the crop, has zero coverage.
            ink=ImageChops.invert(rendered.getchannel("R"))
            bbox=ink.getbbox()
            if not bbox:
                raise ValueError("Empty light-ink fallback for "+key)
            margin=2
            a=ImageOps.expand(ink.crop(bbox),border=margin,fill=0)
            fg=Image.new("RGBA",a.size,(233,237,241,255))
            fg.putalpha(a)
            fg.save(work/(key+".png"),optimize=True)
            bottom=(pix.y+bbox[3]+margin)/SCALE
            sizes[key]=[a.width/SCALE,a.height/SCALE,round(2*(marker["origin"][1]-bottom))]
    return sizes

def add(doc,work):
    work.mkdir(parents=True,exist_ok=True)
    eqs=list(doc.element.iter(qn("m:oMath")))
    groups={formula_id(eq):eq for eq in eqs}
    ledger=work/"sizes.json"
    sizes=json.loads(ledger.read_text()) if ledger.exists() else {}
    if set(sizes)!=set(groups) or not all((work/(k+".png")).is_file() for k in groups):
        sizes=build_atlas(groups,work)
        ledger.write_text(json.dumps(sizes))
    from docx.text.paragraph import Paragraph
    for eq in eqs:
        key=formula_id(eq)
        parent=eq.getparent()
        display=parent.tag==qn("m:oMathPara")
        child=parent if display else eq
        location=child.getparent()
        if location.tag!=qn("w:p"):
            raise ValueError("Unexpected Office Math parent")
        p=Paragraph(location,doc)
        if display:
            p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        alt=etree.Element("{"+MC+"}AlternateContent",nsmap={"mc":MC,"m":M})
        choice=etree.SubElement(alt,"{"+MC+"}Choice",Requires="m")
        fallback=etree.SubElement(alt,"{"+MC+"}Fallback")
        at=location.index(child)
        choice.append(child)
        run=p.add_run()
        width,height,offset=sizes[key]
        if not display:
            shift=OxmlElement("w:position")
            shift.set(qn("w:val"),str(offset))
            run._r.get_or_add_rPr().append(shift)
        shape=run.add_picture(BytesIO((work/(key+".png")).read_bytes()),width=Pt(width),height=Pt(height))
        for attr in ("distT","distB","distL","distR"):
            shape._inline.set(attr,"0")
        shape._inline.docPr.set("descr","".join(a.text or "" for a in eq.iter(qn("m:t"))))
        fallback.append(run._r)
        location.insert(at,alt)

