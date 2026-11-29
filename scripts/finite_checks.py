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

"""Independent finite calculations used in the paper. Run from any directory."""
import argparse
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def open_cube():
    vertices=list(product(range(3),repeat=3))
    neigh={v:[w for w in vertices if sum(abs(a-b) for a,b in zip(v,w))==1] for v in vertices}
    types=[(0,1),(1,2),(2,3),(1,0),(2,1),(3,2)]
    k=lambda v:v.count(1)
    rows={}
    nroots=0
    for v,ends in neigh.items():
        for w in ends:
            x=types.index((k(v),k(w)))
            counts=Counter(types.index((k(w),k(z))) for z in neigh[w] if z!=v)
            row=tuple(counts[j] for j in range(6))
            if x in rows and rows[x]!=row:
                raise AssertionError("inconsistent edge-orbit quotient")
            rows[x]=row
            nroots+=1
    mat=[rows[i] for i in range(6)]
    assert nroots==108
    # Each pair encodes a rational number a+b*sqrt(10).
    v=[(Q(0),Q(5,16)),(Q(5,4),Q(0)),(Q(0),Q(1,2)),(Q(5,8),Q(0)),(Q(0),Q(1,4)),(Q(1),Q(0))]
    for (a,b),row in zip(v,mat):
        assert a>=0 and b>=0 and a+b>0
        assert tuple(sum(row[j]*v[j][c] for j in range(6)) for c in range(2))==(10*b,a)
    return {"vertices":len(vertices),"oriented_edges":nroots,"quotient":mat,"radius":"sqrt(10)"}

def sum_prime_powers(n):
    if n<2:
        return 0.
    # Sieve only the odd integers. Composite slices use C-level bytearray writes.
    sieve=bytearray(b"\x01")*((n+1)//2)
    sieve[0]=0
    for p in range(3,math.isqrt(n)+1,2):
        if sieve[p//2]:
            start=p*p//2
            sieve[start::p]=b"\x00"*((len(sieve)-1-start)//p+1)
    def weights():
        for p in [2]:
            power=p
            while power<=n:
                yield math.log(p)
                power*=p
        i=sieve.find(1,1)
        while i!=-1:
            p=2*i+1
            logp=math.log(p)
            power=p
            while power<=n:
                yield logp
                power*=p
            i=sieve.find(1,i+1)
    return math.fsum(weights())

def finite_zeta_fit():
    with localcontext() as ctx:
        ctx.prec=45
        m=3000
        small=D("1e-38")
        partial=sum((D(1)/D(n**4) for n in range(1,m+1)),D(0))
        # The decreasing tail is between the integrals from m+1 and m.
        lo=(3*(partial-small+1/(D(3)*(m+1)**3))).ln()-small
        hi=(3*(partial+small+1/(D(3)*m**3))).ln()+small
        assert D("1.1777215")<lo<hi<D("1.1777225")
        return {"log_3_zeta4_interval":[str(lo),str(hi)],"terms":m}

def finite_cycle_example():
    # A triangle admits exactly two primitive orientations of length three.
    # SU(2) diagonal links diag(i,-i), I and I give a traceless prime,
    # but its squared holonomy is -I and has normalized trace -1.
    sites=range(3)
    edges=[(i,j) for i in sites for j in sites if i!=j]
    phase={(0,1):1,(1,0):3}
    counts={}
    for n in range(1,13):
        total=0
        for edge in edges:
            e=edge
            a=0
            for _ in range(n):
                u,v=e
                a+=phase.get(e,0)
                nxt=next(z for z in sites if z not in e)
                e=(v,nxt)
            if e==edge:
                total+=(1,0,-1,0)[a%4]
        expected=6*(1,0,-1,0)[(n//3)%4] if n%3==0 else 0
        assert total==expected
        counts[n]=total
    return {"normalized_rooted_trace_n1_to12":list(counts.values())}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--quick",action="store_true")
    args=ap.parse_args()
    data={"B.6b–B.6c":open_cube(),"B.1a–B.1c":finite_cycle_example(),"G.7":finite_zeta_fit()}
    gap=[]
    for p in (Q(1,4),Q(3,4)):
        k=Q(1,64)
        v=p*(1-p)
        energy=(1-p)*0*(-p)*k+p*(1-p)*k
        assert energy==k*v
        gap.append({"gap":str(k),"mean_indicator":str(p)})
    data["C.6b"]=gap
    a,b,c=Q(5408,10000),Q(5976,10000),Q(5,100000)
    assert [b-a-2*c,b-a+2*c]==[Q(567,10000),Q(569,10000)]
    data["F.2"]={"rounded_difference_interval":["0.0567","0.0569"]}
    small=sum_prime_powers(10)
    assert abs(small-math.log(math.lcm(*range(1,11))))<1e-14
    data["F.1b"]={"lcm_10":2520,"psi_10":small}
    if not args.quick:
        val=sum_prime_powers(10**8)
        assert abs(val-99998242.79662679)<1e-6
        data["F.1b"]["psi_100000000"]=val
    print(json.dumps(data,indent=2,ensure_ascii=False))
if __name__=="__main__":
    main()

