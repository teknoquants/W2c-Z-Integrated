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

"""Compose the institutional front page using the paper's own title and identifiers."""
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

AUTHORS = "Roger Cooperman and A.E. Petrunina V.V."
COLORS = {"172130": "F2F1ED", "324F78": "B3D1EE", "234F89": "8EBFF9"}

def face(run, size, color="172130", bold=False, italic=False):
    f = run.font
    f.name = "Liberation Serif"
    f.size = Pt(size)
    f.bold, f.italic = bold, italic
    f.color.rgb = RGBColor.from_string(color)
    return run

def add_page(anchor):
    def par(before, leading):
        p = anchor.insert_paragraph_before(style="Normal")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fmt = p.paragraph_format
        fmt.space_before = Pt(before)
        fmt.space_after = Pt(0)
        fmt.line_spacing = Pt(leading)
        fmt.keep_with_next = False
        fmt.keep_together = True
        fmt.first_line_indent = Pt(0)
        return p
    def centered(text, size, before, leading, **options):
        p = par(before,leading)
        return face(p.add_run(text),size,**options)
    def external(p,url,size,bold=False):
        run=face(p.add_run(url),size,"234F89",bold=bold)
        run.underline=True
        link=OxmlElement("w:hyperlink")
        link.set(qn("r:id"),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
        link.append(run._r)
        p._p.append(link)
    def orcid(identifier):
        external(par(4,18),"https://orcid.org/"+identifier,13.7,True)
    def release_link(label,url,before):
        p=par(before,15)
        face(p.add_run(label+"  "),11.3,"324F78")
        external(p,url,11.3)
    centered("",1,0,65)
    label=centered("XISOSIS · Institutional Research Paper",12,0,16,color="324F78")
    spacing=OxmlElement("w:spacing")
    spacing.set(qn("w:val"),"38")
    label._r.get_or_add_rPr().append(spacing)
    centered("WILSON CYCLES AND THE\nRIEMANN HYPOTHESIS",32,59,36,bold=True)
    p=par(70,19)
    def summary(text, super_=False):
        r=face(p.add_run(text),13.1,italic=True)
        if super_: r.font.superscript=True
    summary("The conditional exterior spectral measure gives the main term in the Wilson-cycle count. At length n the error per oriented link is O(r")
    summary("n/2",True)
    summary("/n), where r > 1 is the scalar non-backtracking spectral radius. Two fibres with gap 1/64 can have different conditional means. A transfer to the ordinary prime sum with error O(√x (log x)")
    summary("2",True)
    summary(") would imply the Riemann hypothesis. The required bound on the discrepancy with the von Mangoldt weights remains open.")
    centered("Roger Cooperman",14.5,90,19,bold=True)
    orcid("0009-0009-5011-2135")
    centered("and A.E. Petrunina V.V.",14.5,5,19,bold=True)
    orcid("0009-0002-4595-736X")
    centered("Vienna · 28 November 2026",14,58,20)
    release_link("GitHub","https://github.com/teknoquants/W2c-Z-Integrated",28)
    release_link("DOI","https://doi.org/10.5281/zenodo.24647933",7)
    anchor._p.getparent().remove(anchor._p)

