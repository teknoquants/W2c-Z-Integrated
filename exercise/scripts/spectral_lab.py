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

"""Haar volume/rank grid, open-box Bass checks, conditional Haar concentration, and prime-index probes."""
import argparse
import csv
import itertools
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import eigsh
from scipy.optimize import nnls
from scipy.special import zeta
from graph_ops import (space_edges,adjacency,hashimoto,regular_log,bipartite_graph,
                       disjoint_faces,face_field)
from wilson import haar,adj,geometry


def table(path,header,rows):
    with path.open('w',newline='') as f:
        out=csv.writer(f)
        out.writerow(header)
        out.writerows(rows)


def largest(A,rng,k=1):
    start=rng.normal(size=A.shape[0])+1j*rng.normal(size=A.shape[0])
    ev,vec=eigsh(A,k=k,which='LA',tol=2e-8,v0=start)
    err=np.linalg.norm(A@vec-vec*ev,axis=0)
    order=np.argsort(ev)
    return ev[order],err[order]


def haar_grid(out,trials):
    rows=[]
    for L,n in itertools.product([4,6,8,10],[2,3,6,10]):
        e=space_edges(L)
        for t in range(trials):
            seed=130991+L*10000+n*100+t
            rng=np.random.default_rng(seed)
            A=adjacency(e,haar(rng,(len(e),),n),L**3)
            ev,err=largest(A,rng)
            rows.append([L,n,t,seed,ev[-1],err[-1],int(ev[-1]<=2*np.sqrt(5))])
        table(out/'haar_spectra.csv',['L','N','rep','seed','top','residual','below_edge'],rows)


def box(out):
    rng=np.random.default_rng(4182)
    e=space_edges(3,False)
    n=2;v=27;m=len(e)
    edges=np.r_[np.bincount(e.ravel(),minlength=v)]
    B0=hashimoto(e,np.ones((m,1,1)),v).toarray()
    radius=np.max(np.abs(np.linalg.eigvals(B0)))
    u=haar(rng,(m,),n)
    A=adjacency(e,u,v).toarray()
    B=hashimoto(e,u,v).toarray()
    rows=[]
    par=np.indices((3,)*3).sum(0).ravel()%2
    ev=np.repeat(par==0,n); od=~ev
    for z in [.14+.06j,.21-.1j,.33+.07j]:
        block=np.eye(n*v)-z*A+z*z*np.diag(np.repeat(edges-1,n))
        odd=block[np.ix_(od,od)]
        K=block[np.ix_(ev,ev)]-block[np.ix_(ev,od)]@np.linalg.solve(odd,block[np.ix_(od,ev)])
        direct=np.linalg.det(np.eye(len(B))-z*B)
        other=(1-z*z)**(n*(m-v))*np.linalg.det(block)
        rows.append([z.real,z.imag,radius,abs(direct-other)/abs(direct),
                     abs(np.linalg.det(odd)*np.linalg.det(K)/np.linalg.det(block)-1)])
    table(out/'open_bass.csv',['u_re','u_im','scalar_radius','bass_relative','schur_relative'],rows)


def slices(out):
    rows=[]
    for f in sorted((out/'slices').glob('*.npz')):
        with np.load(f) as d:
            L=int(d['L']);n=int(d['N']);beta=float(d['beta'])
            e=space_edges(L)
            U=d['links'].astype(np.complex128).reshape(-1,n,n)
            A=adjacency(e,U,L**3)
            ev,rs=largest(A,np.random.default_rng(11),k=12)
        for j,(val,err) in enumerate(zip(ev[::-1],rs[::-1])):
            rows.append([f.stem,L,n,beta,j+1,6-val,err])
        table(out/'wilson_tail.csv',['slice','L','N','beta','rank','laplace_eigenvalue','residual'],rows)


def pinned(out,trials):
    rows=[]
    for L,n in itertools.product([4,6,8],[2,3]):
        plus,_,_=geometry(L,3)
        coords=np.indices((L,)*3).reshape(3,-1)
        for t in range(trials):
            seed=29000+1000*L+n*70+t
            rng=np.random.default_rng(seed)
            u=haar(rng,(3,L**3),n)
            for mu in range(3):
                x=np.flatnonzero((coords%2==0).all(0))
                u[mu,plus[mu,x]]=adj(u[mu,x])
            total=0.
            for mu in range(3):
                for nu in range(mu):
                    h=u[mu]@u[nu,plus[mu]]@adj(u[mu,plus[nu]])@adj(u[nu])
                    total+=8*np.trace(h,axis1=-1,axis2=-2).real.sum()
                if L==4:
                    x=np.flatnonzero(coords[mu]==0)
                    tsite=x.copy(); h=u[mu,x].copy()
                    for j in range(3):
                        tsite=plus[mu,tsite]
                        h=h@u[mu,tsite]
                    total+=8*np.trace(h,axis1=-1,axis2=-2).real.sum()
            rows.append([L,n,seed,total/(n*3*L**3)])
    table(out/'pinned_F4.csv',['L','N','seed','F4_per_undirected_link'],rows)


def prime_lab(out,trials):
    train=np.array([1.4,1.6,1.8,2.,2.2,2.4])
    test=np.array([2.6,3.,4.]);grid=np.r_[train,test]
    ps=[2,3,5,7,11]
    rows=[]; fits=[]
    for n in [2,3]:
        mat=[]
        for p in ps:
            obs=[]
            for t in range(trials):
                seed=76231+p*100+n*10+t
                rng=np.random.default_rng(seed)
                h=32
                e=bipartite_graph(rng,p+1,h)
                faces=disjoint_faces(e,h)
                u=face_field(rng,e,faces,n,1.)
                eig=np.linalg.eigvalsh(adjacency(e,u,2*h).toarray())
                y=regular_log(eig,2*h,len(e),n,p,grid)
                obs.append(y)
                for s,v in zip(grid,y):
                    rows.append([p,n,seed,2*h,len(faces),s,v])
            mat.append(np.mean(obs,axis=0))
        M=np.array(mat).T
        target=np.log((grid-1)*zeta(grid,1.))
        weights,_=nnls(M[:len(train)],target[:len(train)],maxiter=150)
        for s,actual,pred in zip(grid,target,M@weights):
            fits.append([n,s,'train' if s in train else 'held_out',actual,pred,
                         abs(pred-actual),*weights])
    table(out/'prime_local.csv',['p','N','seed','vertices','faces','s','local_log'],rows)
    table(out/'prime_fit.csv',['N','s','split','log_reg_zeta','fit','abs_error',*['w'+str(p) for p in ps]],fits)


if __name__=='__main__':
    pa=argparse.ArgumentParser()
    pa.add_argument('parts',nargs='*',default=['box','haar','pinned','prime','slices'])
    pa.add_argument('--haar-trials',type=int,default=3)
    pa.add_argument('--prime-trials',type=int,default=6)
    pa.add_argument('--pinned-trials',type=int,default=40)
    args=pa.parse_args()
    for part in args.parts:
        print(part,flush=True)
        {'box':lambda:box(Path('data')),'haar':lambda:haar_grid(Path('data'),args.haar_trials),
         'pinned':lambda:pinned(Path('data'),args.pinned_trials),
         'prime':lambda:prime_lab(Path('data'),args.prime_trials),
         'slices':lambda:slices(Path('data'))}[part]()
