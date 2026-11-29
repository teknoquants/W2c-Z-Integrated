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

"""Build the Word research documents with editable Office mathematics.
PDF export uses LibreOffice. Run from any directory after evidence.py.
"""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches,Pt,RGBColor

ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'manuscript'
def read(name):return (SRC/(name+'.md')).read_text()
def field(p,code):
    f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),code);p._p.append(f)
def set_color(element,tag,val):
    child=element.find(qn(tag))
    if child is None:
        child=OxmlElement(tag);element.append(child)
    child.set(qn('w:val'),val)
    for key in ['w:themeColor','w:themeShade','w:themeTint']:
        child.attrib.pop(qn(key),None)
    return child

def material(kind):
    license_md='# Licence\n\nRELEASELICENCEBODY'
    if kind=='White-Paper':
        return '\n\n'.join([read('paper'),read('references'),license_md])
    appendix=['# Full Lean developments','The following listings reproduce every declaration and proof body in the four canonical modules. The full release notice appears at the end of the exercise. The check-only packet adds type and axiom queries to these sources.']
    for module in ['Geometry','Arithmetic','Embedding','Transfer']:
        code=(ROOT/'formal/W2cZ'/(module+'.lean')).read_text().split('-/\n',1)[1]
        appendix+=['## '+module,'\n'+'\x60\x60\x60\n'+code.rstrip()+'\n\x60\x60\x60']
    return '\n\n'.join([read('00-opening'),*[read(x) for x in 'ABCDEFG'],read('evidence'),read('index'),
                             '\n\n'.join(appendix),read('references'),license_md])
def style_doc(path,kind,dark):
    doc=Document(path)
    for p in list(doc.paragraphs):
        if p.text == "RELEASELICENCEBODY":
            for section in (ROOT/"LICENSE").read_text().strip().split("\n\n"):
                p.insert_paragraph_before(" ".join(section.splitlines()))
            p._p.getparent().remove(p._p)
    sec=doc.sections[0]
    for key,val in [('page_width',8.27),('page_height',11.69),('top_margin',.75),('bottom_margin',.72),
                    ('left_margin',.86),('right_margin',.82),('header_distance',.34),('footer_distance',.32)]:
        setattr(sec,key, Inches(val))
    # Keep the dark page and all text colours explicit for Word and PDF export.
    bg=OxmlElement('w:background');bg.set(qn('w:color'),'111820' if dark else 'FFFFFF');doc.element.insert(0,bg)
    flag=OxmlElement('w:displayBackgroundShape');doc.settings.element.append(flag)
    styles=doc.styles
    body,accent,muted=('ECEEEB','9ED3E4','BCC7CE') if dark else ('17242D','1C566B','485867')
    for s in styles:
        if s.type not in [WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER]:continue
        s.font.color.rgb=RGBColor.from_string(body)
        if s.type==WD_STYLE_TYPE.PARAGRAPH:
            s.font.name='Liberation Serif'
            s.font.size=Pt(11)
    normal=styles['Normal']
    normal.paragraph_format.space_after=Pt(5.5);normal.paragraph_format.line_spacing=1.12
    for name in ['Body Text','First Paragraph','Compact']:
        if name in styles:
            s=styles[name];s.paragraph_format.space_after=Pt(5);s.paragraph_format.line_spacing=1.12
    for name,size in [('Heading 1',22),('Heading 2',15),('Heading 3',12),('Title',29)]:
        s=next(st for st in styles if st.name==name);s.font.name='Liberation Sans';s.font.size=Pt(size);s.font.bold=True
        s.font.color.rgb=RGBColor.from_string(accent if name!='Title' else ('FAFCFA' if dark else '101820'))
        s.paragraph_format.space_before=Pt(11 if name!='Title' else 4)
        s.paragraph_format.space_after=Pt(7);s.paragraph_format.keep_with_next=True
        s.paragraph_format.page_break_before=(name=='Heading 1')
        pp=s.element.get_or_add_pPr()
        border=pp.find(qn('w:pBdr'))
        if border is not None:pp.remove(border)
    for sn in ['Verbatim Char','Source Code']:
        if sn in styles:
            st=styles[sn];st.font.name='DejaVu Sans Mono';st.font.size=Pt(7.9)
            st.font.color.rgb=RGBColor.from_string('CFE3D3' if dark else '234736')
            if sn=='Source Code':
                st.paragraph_format.line_spacing=1.02;st.paragraph_format.space_after=Pt(0)
                st.paragraph_format.keep_together=False
    if 'Hyperlink' in styles:
        styles['Hyperlink'].font.color.rgb=RGBColor.from_string('ADD9FA' if dark else '075477')
    doc.paragraphs[0].style='Title'
    for p in doc.paragraphs:
        if p.style.name in ['Caption','Image Caption']:
            p.paragraph_format.space_before=Pt(4);p.paragraph_format.space_after=Pt(8)
            p.style.font.size=Pt(9);p.style.font.color.rgb=RGBColor.from_string(muted)
        if p._p.xpath('.//wp:inline'):
            p.paragraph_format.keep_with_next=True
    # Colour office equations and text defaults explicitly, including the equation control runs.
    for r in doc.element.xpath('.//m:r'):
        rp=r.find(qn('w:rPr'))
        if rp is None:
            rp=OxmlElement('w:rPr')
            idx=1 if r.find(qn('m:rPr')) is not None else 0
            r.insert(idx,rp)
        set_color(rp,'w:color',body)
    for p in doc.element.xpath('.//m:ctrlPr'):
        rp=p.find(qn('w:rPr'))
        if rp is None:rp=OxmlElement('w:rPr');p.append(rp)
        set_color(rp,'w:color',body)
    for el in doc.element.xpath('.//w:rPr/w:color'):
        val=el.get(qn('w:val'),'').upper()
        if val in ['000000','AUTO','1F497D','44546A']:el.set(qn('w:val'),body)
    for t in doc.tables:
        hd=t.rows[0]._tr.get_or_add_trPr();hd.append(OxmlElement('w:tblHeader'))
        n=len(t.columns)
        widths={2:[.26,.74],3:[.13,.43,.44],4:[.16,.28,.30,.26]}.get(n,[1/n]*n)
        if t.cell(0,0).text=='Proposal':widths=[.15,.28,.36,.21]
        if t.cell(0,0).text=='Target':widths=[.10,.40,.50]
        if t.cell(0,0).text=='Unit':widths=[.10,.45,.45]
        t.autofit=False
        for c,w in zip(t.columns,widths):c.width=Inches(6.55*w)
        for i,row in enumerate(t.rows):
            pr=row._tr.get_or_add_trPr();pr.append(OxmlElement('w:cantSplit'))
            for j,c in enumerate(row.cells):
                c.width=Inches(6.55*widths[j]);tc=c._tc.get_or_add_tcPr()
                shade=OxmlElement('w:shd');shade.set(qn('w:fill'),('284351' if i==0 else ('1B2933' if i%2 else '16212A')) if dark else ('D3E5EA' if i==0 else ('F0F4F5' if i%2 else 'FFFFFF')));tc.append(shade)
                for p in c.paragraphs:
                    p.paragraph_format.space_before=Pt(2);p.paragraph_format.space_after=Pt(2)
                    p.paragraph_format.line_spacing=1.02
                    for rr in p.runs:
                        rr.font.name='Liberation Sans';rr.font.size=Pt(8.8)
                        rr.font.color.rgb=RGBColor.from_string(body)
                        if i==0:rr.bold=True
    head=sec.header.paragraphs[0];head.alignment=WD_ALIGN_PARAGRAPH.LEFT
    rr=head.add_run('WEAK-COUPLING SERIES     /     W2c-Z');rr.font.name='Liberation Sans';rr.font.size=Pt(8);rr.font.color.rgb=RGBColor.from_string(muted)
    foot=sec.footer.paragraphs[0];foot.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    rr=foot.add_run(('Worked exercise' if kind=='Exercise' else 'Research paper')+'     ·     ');rr.font.name='Liberation Sans';rr.font.size=Pt(8);rr.font.color.rgb=RGBColor.from_string(muted)
    field(foot,'PAGE')
    doc.core_properties.title=doc.paragraphs[0].text
    doc.core_properties.author='Roger Cooperman and A.E. Petrunina V.V.'
    doc.core_properties.subject='Wilson holonomy, graph zeta and arithmetic prime counting'
    doc.save(path)

def finish_pdf(pdf):
    # LibreOffice draws native equations in explicit black regardless of OOXML
    # control-run colours. Change those vector paints and retain selectable text.
    import fitz
    with fitz.open(pdf) as doc:
        for pg in doc:
            for ref in pg.get_contents():
                content=doc.xref_stream(ref)
                content=re.sub(rb'(?<![.\d])0 0 0 (rg|RG)(?=\s)',rb'0.94 0.95 0.93 \1',content)
                content=content.replace(b'0.0666666667 0.0941176471 0.1254901961 rg',b'0 0 0 rg')
                doc.update_stream(ref,content)
        dest=pdf.with_suffix('.recolored.pdf')
        doc.save(dest,deflate=True,garbage=4)
    dest.replace(pdf)


def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT/'documents');p.add_argument('--pdf',action='store_true')
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    for kind in ['Exercise','White-Paper']:
        dst=(a.out/f'W2c-Z-{kind}.docx').resolve()
        src=material(kind).replace('\\operatorname{Tr}','\\mathrm{Tr}')
        src=re.sub(r'(!\[[^\n]*\]\(figures/[^\n]+?\))',r'\1{width=5.5in}',src)
        proc=subprocess.run(['pandoc','--from=markdown+tex_math_dollars','--to=docx','--no-highlight',
                             '--resource-path',str(ROOT),'-o',str(dst)],input=src.encode(),cwd=ROOT)
        proc.check_returncode()
        source=dst.read_bytes()
        style_doc(dst,kind,dark=False)
        if a.pdf:
            exe=shutil.which('soffice') or shutil.which('libreoffice')
            if not exe:raise RuntimeError('LibreOffice is required for PDF export')
            with tempfile.TemporaryDirectory() as temp:
                dark=Path(temp)/dst.name
                dark.write_bytes(source)
                style_doc(dark,kind,dark=True)
                subprocess.run([exe,'-env:UserInstallation='+Path(temp).resolve().as_uri(),'--headless','--convert-to','pdf',
                                '--outdir',str(a.out.resolve()),str(dark)],check=True)
                finish_pdf(dst.with_suffix('.pdf'))
if __name__=='__main__':main()
