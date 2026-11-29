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

"""One entry point for saved-evidence replay and regeneration."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
ROOT=Path(__file__).resolve().parents[1]
BLOCK=1024*1024

def digest(f):
    h=hashlib.sha256()
    with f.open('rb') as stream:
        for b in iter(lambda:stream.read(BLOCK),b''):h.update(b)
    return h.hexdigest()

def files():
    return sorted(p for p in ROOT.rglob('*') if p.is_file() and
                  not any(x in {'.lake','__pycache__','.git','.venv','venv'} for x in p.relative_to(ROOT).parts)
                  and p.name not in {'SHA256SUMS.release','.DS_Store'})

def manifest(write=False):
    f=ROOT/'SHA256SUMS.release'
    if write:
        values={str(p.relative_to(ROOT)):digest(p) for p in files()}
        f.write_text(''.join(f'{h}  {p}\n' for p,h in values.items()))
    else:
        saved={line[66:]:line[:64] for line in f.read_text().splitlines()}
        mismatch=sorted(x for x,h in saved.items() if not (ROOT/x).is_file() or digest(ROOT/x)!=h)
        if mismatch:raise ValueError('Changed or missing files: '+', '.join(mismatch))
        print(f'{len(saved)} released files match their SHA-256 digests.',flush=True)

def run(*command):
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
    subprocess.run(command,cwd=ROOT,env=env,check=True)

def py(script,*args):run(sys.executable,'scripts/'+script+'.py',*args)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['verify','all','lean','documents','manifest'])
    m=p.parse_args().mode
    if m=='manifest':manifest(True);return
    if m=='verify':
        manifest();py('formal_audit');py('check_return',str(ROOT/'records/final.local.out'));py('validate');return
    if m=='lean':py('formal_audit','--run');return
    if m=='documents':py('evidence');py('documents','--pdf');return
    py('wilson')
    for n in [2,3]:py('wilson','--groups',str(n),'--betas',str(12*n),'--burn','12','--keep','24')
    py('spectral_lab')
    with tempfile.TemporaryDirectory() as d:
        binary=str(Path(d)/'critical_zeros')
        run(os.environ.get('CXX','c++'),'-O3','-std=c++17','scripts/critical_zeros.cpp','-o',binary)
        with (ROOT/'data/zero_ordinates.csv').open('w') as out:
            subprocess.run([binary,'10000'],cwd=ROOT,stdout=out,check=True)
    py('arithmetic_lab');py('evidence');py('validate')
if __name__=='__main__':main()
