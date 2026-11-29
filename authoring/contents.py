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

"""Create a one-page linked contents list from the manuscript's actual section headings."""
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

TITLE = "Contents"
CATEGORIES = {
    "Abstract": "Introduction",
    "Unit A. The conditional law on an eliminated fibre": "Main results",
    "Mathematical developments from the exercise": "Mathematical companion",
    "Finite examples and the proof record": "Evidence and references",
}

def element(tag, **attributes):
    node = OxmlElement("w:"+tag)
    for key,value in attributes.items():
        node.set(qn("w:"+key),str(value))
    return node

def format_line(p, height, before=0):
    f = p.paragraph_format
    f.space_before = Pt(before)
    f.space_after = Pt(0)
    f.line_spacing = Pt(height)
    f.first_line_indent = Pt(0)
    f.keep_with_next = False
    f.keep_together = True

def face(run, family, size, color, bold=False):
    run.font.name = family
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold

def insert(doc):
    anchor = next(p for p in doc.paragraphs if p.text == "PAPERCONTENTS")
    headings = [p for p in doc.paragraphs if p.style.name == "Heading 1"]
    title = anchor.insert_paragraph_before(TITLE, style="Heading 1")
    title.paragraph_format.page_break_before = True
    title.paragraph_format.space_after = Pt(10)
    for i,heading in enumerate(headings,1):
        name = "W2CSection"+str(i).zfill(2)
        ident = str(26000+i)
        start = element("bookmarkStart",id=ident,name=name)
        h = heading._p
        h.insert(h.index(h.get_or_add_pPr())+1,start)
        h.append(element("bookmarkEnd",id=ident))
        label = heading.text.strip()
        if label in CATEGORIES:
            group = anchor.insert_paragraph_before(style="Normal")
            format_line(group,18,9 if i>1 else 1)
            face(group.add_run(CATEGORIES[label]),"Liberation Sans",11,"385368",True)
        row = anchor.insert_paragraph_before(style="Normal")
        format_line(row,16)
        row.paragraph_format.tab_stops.add_tab_stop(Inches(6.63),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
        link = element("hyperlink",anchor=name,history="1")
        run = row.add_run(label)
        face(run,"Liberation Serif",11,"174868")
        link.append(run._r)
        row._p.append(link)
        tab = row.add_run("\t")
        face(tab,"Liberation Serif",9,"385368")
        field = element("fldSimple",instr=" PAGEREF "+name+" \\h ")
        number = row.add_run("0")
        face(number,"Liberation Serif",11,"182432")
        field.append(number._r)
        row._p.append(field)
    note = anchor.insert_paragraph_before(style="Normal")
    format_line(note,14,14)
    face(note.add_run("The PDF bookmarks also list each of the 86 formal results."),"Liberation Serif",10,"425963")
    anchor._p.getparent().remove(anchor._p)
    flag = doc.settings.element.find(qn("w:updateFields"))
    if flag is None:
        doc.settings.element.append(element("updateFields",val="true"))
    else:
        flag.set(qn("w:val"),"true")

def cache_numbers(doc,pdf):
    """Store initial page numbers for Word readers that defer field updates."""
    import fitz
    with fitz.open(pdf) as d:
        dest={title:page for depth,title,page in d.get_toc() if depth==1}
    for p in doc.paragraphs:
        for f in p._p.findall(qn("w:fldSimple")):
            if " PAGEREF W2CSection" not in f.get(qn("w:instr"),""):
                continue
            h=p._p.find(qn("w:hyperlink"))
            label="".join(t.text or "" for t in h.iter(qn("w:t")))
            f.find(".//"+qn("w:t")).text=str(dest[label])

