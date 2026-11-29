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

"""Freeze/replay declaration headers, assemble a stand-alone Lean packet, and audit its return."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parents[1]
FORMAL=ROOT/'formal'
MODULES=['Geometry','Arithmetic','Embedding','Transfer']
ALLOWED={'propext','Classical.choice','Quot.sound'}


def declarations():
    locked={}
    for line in (FORMAL/'statements/SHA256SUMS').read_text().splitlines():
        digest,name=line.split()
        if sha256((FORMAL/name).read_bytes()).hexdigest()!=digest:
            raise ValueError(f'Frozen statement file changed: {name}')
        locked[Path(name).stem]=digest
    if set(locked)!=set(MODULES):
        raise ValueError('Unexpected lock inventory')
    names=[];parts=[]
    for name in MODULES:
        src=(FORMAL/'W2cZ'/(name+'.lean')).read_text()
        header=re.sub(r'-- proof begin\n.*?\n-- proof end','@@',src,flags=re.S)
        if header!=(FORMAL/'statements'/(name+'.template')).read_text():
            raise ValueError(f'Changed declaration, definition, or unlocked text: {name}')
        if re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b',src):
            raise ValueError(f'Unexpected proof escape: {name}')
        names.extend(re.findall(r'^theorem (\w+)',src,re.M))
        parts.append(src[src.index('namespace W2cZ'):])
    if len(names)!=len(set(names)):
        raise ValueError('Duplicate names')
    return names,parts


def make_packet(names,parts):
    imports=(FORMAL/'W2cZ/Geometry.lean').read_text().split('namespace W2cZ')[0]
    packet=imports+'\n'+'\n'.join(parts)
    for n in names:
        packet+=f'\n#check W2cZ.{n}\n#print axioms W2cZ.{n}\n'
    return packet


def check_transcript(txt,names):
    if re.search(r'(^|\n).*?error:',txt):
        raise ValueError('Lean error reported')
    audits=re.findall(r"'W2cZ\.(\w+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",txt)
    if [n for n,_ in audits]!=names:
        raise ValueError('Missing, duplicate or extra axiom report')
    for n,ax in audits:
        used={x.strip() for x in ax.split(',') if x.strip()}
        if not used<=ALLOWED:
            raise ValueError(f'{n}: {used-ALLOWED}')
    return len(audits)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--run',action='store_true',help='rebuild, run Lean, and save the local return')
    a=ap.parse_args()
    names,parts=declarations()
    expected=make_packet(names,parts)
    packet=FORMAL/'CheckOnly.lean';record=ROOT/'records/final.local.out'
    if a.run:
        packet.write_text(expected)
        build=subprocess.run(['lake','build'],cwd=FORMAL,stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT,text=True)
        (ROOT/'records/lake-build.log').write_text(build.stdout)
        build.check_returncode()
        p=subprocess.run(['lake','env','lean',packet.name],cwd=FORMAL,stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT,text=True)
        p.check_returncode()
        check_transcript(p.stdout,names)
        record.write_text(p.stdout)
    else:
        if packet.read_text()!=expected:
            raise ValueError('Canonical packet differs from locked source')
        check_transcript(record.read_text(),names)
    print(f'{len(names)} theorem headers and axiom records verified; {len(parts)} locked modules')
if __name__=='__main__':
    main()
