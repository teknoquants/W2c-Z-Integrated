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

"""Wilson plaquette simulations on periodic four-dimensional boxes.
Run from the release root. See README for production settings and diagnostics.
"""
import argparse
import csv
from pathlib import Path
import numpy as np


def adj(a):
    return a.swapaxes(-1, -2).conj()


def haar(rng, shape, n):
    z = rng.normal(size=(*shape, n, n)) + 1j*rng.normal(size=(*shape, n, n))
    q, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=-2, axis2=-1)
    q = q * (d/np.abs(d))[..., None, :]
    q[..., :, -1] *= np.linalg.det(q).conj()[..., None]
    return q


def quaternion_draw(rng, coeff, beta_over_n, micro):
    size = len(coeff)
    norm = np.linalg.norm(coeff, axis=1)
    a = coeff / np.maximum(norm[:, None], 1e-280)
    a[norm == 0] = [1, 0, 0, 0]
    if micro:
        result = 2*a*a[:, :1]
        result[:, 0] -= 1
        return result
    k = beta_over_n*norm
    b = 3/(2*k + np.hypot(2*k, 3))
    x0 = (1-b)/(1+b)
    wc = np.empty(size)
    todo = np.arange(size)
    while len(todo):
        z = rng.beta(1.5, 1.5, len(todo))
        x = x0[todo]
        y = (1-(1+b[todo])*z)/(1-(1-b[todo])*z)
        log_accept = k[todo]*(y-x)+3*(np.log1p(-x*y)-np.log1p(-x*x))
        good = np.log(rng.random(len(todo))) <= log_accept
        wc[todo[good]] = y[good]
        todo = todo[~good]
    v = rng.normal(size=(size, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    sample = np.column_stack([wc, v*np.sqrt(np.maximum(0, 1-wc*wc))[:, None]])
    h = -a.copy()
    h[:, 0] += 1
    h2 = (h*h).sum(axis=1)
    return sample-2*h*((sample*h).sum(axis=1)/np.where(h2 > 1e-25, h2, np.inf))[:, None]


def update(rng, link, staple, beta, micro):
    n = link.shape[-1]
    for i in range(n):
        for j in range(i+1, n):
            a = link @ staple
            coeff = np.stack([(a[:,i,i]+a[:,j,j]).real, -(a[:,j,i]+a[:,i,j]).imag,
                              (a[:,j,i]-a[:,i,j]).real, -(a[:,i,i]-a[:,j,j]).imag],axis=1)
            w,x,y,z = quaternion_draw(rng, coeff, beta/n, micro).T
            v0, v1 = link[:, i].copy(), link[:, j].copy()
            link[:, i] = (w+1j*z)[:,None]*v0 + (y+1j*x)[:,None]*v1
            link[:, j] = (-y+1j*x)[:,None]*v0 + (w-1j*z)[:,None]*v1
    return link


def geometry(L, d):
    grid = np.arange(L**d).reshape((L,)*d)
    plus = np.array([np.roll(grid,-1,i).ravel() for i in range(d)])
    minus = np.array([np.roll(grid,1,i).ravel() for i in range(d)])
    parity = np.indices(grid.shape).sum(axis=0).ravel() % 2
    return plus, minus, parity


def staples(u, plus, minus, ix, mu):
    k = np.zeros_like(u[mu, ix])
    for nu in range(len(u)):
        if nu == mu:
            continue
        prev = minus[nu, ix]
        k += u[nu, plus[mu, ix]] @ adj(u[mu, plus[nu, ix]]) @ adj(u[nu,ix])
        k += adj(u[nu,plus[mu,prev]]) @ adj(u[mu,prev]) @ u[nu,prev]
    return k


def plaquette(u, plus):
    values = []
    for i in range(len(u)):
        for j in range(i):
            loop = u[i] @ u[j,plus[i]] @ adj(u[i,plus[j]]) @ adj(u[j])
            values.append(np.trace(loop, axis1=-2, axis2=-1).real.mean()/u.shape[-1])
    return np.mean(values)


def tau_diagnostic(a):
    x = np.array(a)-np.mean(a)
    v = x@x
    if len(x)<4 or v == 0:
        return float('nan')
    total = .5
    for k in range(1, len(x)//2):
        rho = (x[k:]@x[:-k])/v
        if rho <= 0:
            break
        total += rho
    return total


def simulate(n, L, beta, seed, start, burn, keep, out):
    if L%2:
        raise ValueError('checkerboard updates require even L')
    rng = np.random.default_rng(seed)
    plus, minus, parity = geometry(L,4)
    shape=(4,L**4,n,n)
    u = haar(rng, shape[:2], n) if start == 'hot' else np.broadcast_to(np.eye(n,dtype=complex),shape).copy()
    ix_by_parity = [np.flatnonzero(parity==j) for j in range(2)]
    trace = []
    for sweep in range(burn+keep):
        for micro in [False,True]:
            for mu in rng.permutation(4):
                for ix in ix_by_parity:
                    u[mu,ix] = update(rng,u[mu,ix],staples(u,plus,minus,ix,mu),beta,micro)
        trace.append(plaquette(u,plus))
    name = f'su{n}_L{L}_b{beta:g}_{start}'
    np.savez_compressed(out/'slices'/(name+'.npz'),links=u[:3,::L].astype(np.complex64),
                        L=L,N=n,beta=beta,seed=seed)
    t = tau_diagnostic(trace[burn:])
    err = np.std(trace[burn:],ddof=1)*np.sqrt(2*t/keep)
    return [n,L,beta,start,seed,burn,keep,np.mean(trace[burn:]),t,err,*trace]


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--sizes',nargs='+',type=int,default=[8,12,16])
    p.add_argument('--groups',nargs='+',type=int,default=[2,3])
    p.add_argument('--betas',nargs='+',type=float,default=[.01,6.0])
    p.add_argument('--starts',nargs='+',default=['hot','cold'])
    p.add_argument('--burn',type=int,default=3)
    p.add_argument('--keep',type=int,default=6)
    p.add_argument('--out',type=Path,default=Path('data'))
    a=p.parse_args()
    (a.out/'slices').mkdir(parents=True,exist_ok=True)
    for n in a.groups:
        for L in a.sizes:
            for beta in a.betas:
                for start in a.starts:
                    seed=20261128+n*100000+L*1000+round(10*beta)+(start=='hot')
                    row=simulate(n,L,beta,seed,start,a.burn,a.keep,a.out)
                    target=a.out/f'chain_su{n}_L{L}_b{beta:g}_{start}.csv'
                    with target.open('w',newline='') as f:
                        w=csv.writer(f)
                        w.writerow(['N','L','beta','start','seed','burn','keep','mean','tau','diagnostic_se',
                                    *[f'sweep_{j+1}' for j in range(a.burn+a.keep)]])
                        w.writerow(row)
                    print(target,round(row[7],6),flush=True)

if __name__=='__main__':
    main()
