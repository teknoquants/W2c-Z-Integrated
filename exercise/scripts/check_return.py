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

"""Compare a returned check-only transcript and packet to frozen local types."""
import argparse
from pathlib import Path
import json
import re
from formal_audit import ROOT,FORMAL,declarations,make_packet,check_transcript


def type_blocks(text,names):
    out={}
    for name in names:
        label='W2cZ.'+name
        pattern=r'^'+re.escape(label)+r'(?=\s|:)(.*?)(?=^\x27'+re.escape(label)+r'\x27 )'
        found=list(re.finditer(pattern,text,flags=re.M|re.S))
        if len(found)!=1:raise ValueError(f'Expected one printed type for {label}')
        out[name]=found[0].group().rstrip()
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('transcript',type=Path)
    ap.add_argument('--packet',type=Path,default=FORMAL/'CheckOnly.lean')
    args=ap.parse_args()
    names,parts=declarations()
    if args.packet.read_bytes()!=make_packet(names,parts).encode():
        raise ValueError('The supplied packet differs from the locked packet')
    text=args.transcript.read_text()
    check_transcript(text,names)
    expected=json.loads((ROOT/'records/printed-types.json').read_text())
    got=type_blocks(text,names)
    if expected!=got:
        raise ValueError('Printed types differ: '+', '.join(n for n in names if got.get(n)!=expected.get(n)))
    print(f'Exact packet, {len(names)} printed theorem types, and {len(names)} permitted-axiom reports match.')
if __name__=='__main__':main()
