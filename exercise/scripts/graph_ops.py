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

"""Covariant adjacency, twisted non-backtracking operators, and finite Wilson graphs."""
import itertools
import numpy as np
from scipy.sparse import coo_matrix
from wilson import haar, adj


def space_edges(L, periodic=True):
    sites=np.arange(L**3).reshape((L,)*3)
    edges=[]
    for mu in range(3):
        mask=np.ones_like(sites,dtype=bool)
        if not periodic:
            ix=[slice(None)]*3
            ix[mu]=-1
            mask[tuple(ix)]=False
        edges.extend(zip(sites[mask],np.roll(sites,-1,mu)[mask]))
    return np.array(edges,dtype=int)


def block_sparse(row,col,blocks,size):
    n=blocks.shape[-1]
    rr=n*np.asarray(row)[:,None,None]+np.arange(n)[None,:,None]
    cc=n*np.asarray(col)[:,None,None]+np.arange(n)[None,None,:]
    return coo_matrix((blocks.ravel(),(np.broadcast_to(rr,blocks.shape).ravel(),
                       np.broadcast_to(cc,blocks.shape).ravel())),shape=(n*size,n*size)).tocsr()


def adjacency(edges,u,v):
    x,y=edges.T
    return block_sparse(np.r_[x,y],np.r_[y,x],np.concatenate([u,adj(u)]),v)


def hashimoto(edges,u,v):
    a,b=edges.T
    m=len(a)
    start=np.r_[a,b]
    end=np.r_[b,a]
    value=np.concatenate([u,adj(u)])
    leaving=[np.flatnonzero(start==i) for i in range(v)]
    rows=[]; cols=[]
    for e in range(2*m):
        for f in leaving[end[e]]:
            if f != (e+m)%(2*m):
                rows.append(e);cols.append(f)
    # Matrix transports on the row edge, so traces have chronological order.
    return block_sparse(rows,cols,value[rows],2*m)


def regular_log(eigen,v,m,n,q,s):
    u=q**(-np.asarray(s))
    spectrum=np.asarray(eigen)
    return -((m-v)*n*np.log1p(-u*u)+np.log(1-u[...,None]*spectrum+q*u[...,None]**2).sum(-1))/(2*m*n)


def bipartite_graph(rng,d,h):
    # A simple regular starting graph. Two-switches preserve its degree sequence.
    rows=[set((i+k)%h for k in range(d)) for i in range(h)]
    edges=[(i,j) for i in range(h) for j in sorted(rows[i])]
    for _ in range(25*h*d):
        k,l=rng.integers(len(edges),size=2)
        a,b=edges[k]; c,e=edges[l]
        if a==c or e in rows[a] or b in rows[c]:
            continue
        rows[a].remove(b); rows[c].remove(e)
        rows[a].add(e); rows[c].add(b)
        edges[k]=(a,e);edges[l]=(c,b)
    return np.array([(a,b+h) for a,b in sorted(edges)])


def disjoint_faces(edges,h):
    idx={(a,b):k for k,(a,b) in enumerate(edges)}
    nb=[set(edges[edges[:,0]==a,1]) for a in range(h)]
    used=set()
    out=[]
    for a,c in itertools.combinations(range(h),2):
        for b,d in itertools.combinations(sorted(nb[a]&nb[c]),2):
            face=[idx[a,b],idx[c,b],idx[c,d],idx[a,d]]
            if not used.intersection(face):
                out.append(face)
                used.update(face)
    return out


def face_field(rng,edges,faces,n,beta):
    u=haar(rng,(len(edges),),n)
    for i,j,k,l in faces:
        while True:
            H=haar(rng,(),n)
            if np.log(rng.random())<beta*(np.trace(H).real/n-1):
                break
        u[l]=H.conj().T @ u[i] @ u[j].conj().T @ u[k]
    return u
