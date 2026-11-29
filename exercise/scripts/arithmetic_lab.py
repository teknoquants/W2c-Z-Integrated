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

"""Prime powers to 100 million and the truncated explicit formula at half-integers."""
import csv
from pathlib import Path
import numpy as np
import mpmath as mp


def main():
    root=Path('data')
    zero=np.genfromtxt(root/'zero_ordinates.csv',delimiter=',',names=True)
    gamma=zero['ordinate']
    mp.mp.dps=28
    with (root/'zero_crosscheck.csv').open('w',newline='') as f:
        out=csv.writer(f);out.writerow(['index','computed','mpmath_ordinate','abs_error'])
        for n in [1,2,10,50,100,1000,5000,10000]:
            ref=float(mp.zetazero(n).imag)
            out.writerow([n,gamma[n-1],ref,abs(ref-gamma[n-1])])
    with (root/'zero_count.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['height','mpmath_nzeros','distinct_brackets'])
        for t in [100.,1000.,5000.,9878.]:
            w.writerow([t,int(mp.nzeros(t)),np.count_nonzero(gamma<t)])
    limit=100_000_000
    sieve=np.ones(limit//2,dtype=bool)
    for p in range(3,int(limit**.5)+1,2):
        if sieve[p//2]:
            sieve[p*p//2::p]=False
    sieve[0]=False
    primes=np.r_[2,2*np.flatnonzero(sieve)+1]
    logs=np.log(primes.astype(float))
    prefix=np.r_[0,np.cumsum(logs,dtype=np.longdouble)]
    power=[]; weight=[]
    for p in primes[primes<=int(limit**.5)]:
        k=int(p)*int(p)
        while k<=limit:
            power.append(k);weight.append(np.log(float(p))); k*=int(p)
    order=np.argsort(power);power=np.array(power)[order]
    acc=np.r_[0,np.cumsum(np.array(weight)[order],dtype=np.longdouble)]
    def psi(x):
        return float(prefix[np.searchsorted(primes,x,'right')]+acc[np.searchsorted(power,x,'right')])
    xs=np.unique(np.minimum(limit-1,np.r_[np.logspace(1,8,120).astype(int),[10,100,1000,10000,100000,1000000,10000000,99999999]]))
    with (root/'arithmetic.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['x','psi','psi_minus_x','explicit_100','explicit_1000','explicit_10000'])
        rho=.5+1j*gamma
        for xi in xs:
            x=min(limit-.5,xi+.5)
            terms=np.cumsum(2*np.real(np.exp(rho*np.log(x))/rho))
            smooth=x-np.log(2*np.pi)-.5*np.log1p(-x**-2)
            w.writerow([x,psi(x),psi(x)-x,*[smooth-terms[n-1] for n in [100,1000,10000]]])
    with (root/'plateaus.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['k','a','b','psi_a','psi_b','minimax_error','error_over_a'])
        for k in range(1,12):
            a=5**k
            if 3*a>limit:break
            b=3*a
            diff=(psi(b)-psi(a))/2
            w.writerow([k,a,b,psi(a),psi(b),diff,diff/a])
    print(f'{len(gamma)} ordinate brackets, {len(primes)} primes, psi(10^8)={psi(limit):.9f}')
if __name__=='__main__':
    main()
