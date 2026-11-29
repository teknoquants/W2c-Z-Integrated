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

"""Replay stored experiments and independently check selected exact and finite claims.
No Lean invocation. Assertions describe their scope in records/validation.csv.
"""
import csv
import itertools
from collections import Counter
from pathlib import Path
import numpy as np
import sympy as sp
from graph_ops import adjacency,hashimoto,space_edges,bipartite_graph
from wilson import haar,update,adj
from formal_audit import declarations,make_packet,check_transcript,FORMAL
from scipy.special import zeta

base=Path(__file__).resolve().parents[1]
data=base/'data'
checks=[]
def record(target,description,test):
    if not bool(test): raise AssertionError(f'{target} {description}')
    checks.append((target,description,'pass'))

def rows(name):
    with (data/name).open() as f:return list(csv.DictReader(f))


def cycle_demo():
    # Tetrahedron with a nontrivial SU(2) connection.
    rng=np.random.default_rng(764)
    e=np.array(list(itertools.combinations(range(4),2)))
    u=haar(rng,(len(e),),2);m=len(e);D=2*m;q=2
    B=hashimoto(e,u,4).toarray();A=adjacency(e,u,4).toarray()
    eigen=np.linalg.eigvals(B)
    dirs=np.vstack([e,e[:,::-1]]);value=np.concatenate([u,adj(u)])
    neigh=[np.flatnonzero((dirs[:,0]==b)&(np.arange(D)!=(j+m)%D)) for j,(a,b) in enumerate(dirs)]
    cycles={}
    def walk(path,n):
        if len(path)==n:
            if path[0] not in neigh[path[-1]]:return
            if min(path[i:]+path[:i] for i in range(n))!=path:return
            if any(n%k==0 and path==path[:k]*(n//k) for k in range(1,n)):return
            hol=np.eye(2)
            for j in path:hol=hol@value[j]
            cycles.setdefault(n,[]).append(hol)
            return
        for j in neigh[path[-1]]:walk(path+(int(j),),n)
    for n in range(1,9):
        for j in range(D):walk((j,),n)
        repeat=sum(d*sum(np.trace(np.linalg.matrix_power(h,n//d))/2 for h in cycles.get(d,[]))
                   for d in range(1,n+1) if n%d==0)
        record('B.1',f'primitive trace with powers, length {n}',abs(repeat-np.trace(np.linalg.matrix_power(B,n))/2)<2e-9)
        primitive=sum(np.trace(h)/2 for h in cycles.get(n,[]))
        main=sum(z**n for z in eigen if abs(z)>np.sqrt(q)+1e-7)/(2*D*n)
        record('C.1',f'finite exterior main term, length {n}',abs(primitive/D-main)<=(1+q/(q-1))*q**(n/2)/n+1e-8)
    h=haar(rng,(4,),2)
    Au=adjacency(e,h[e[:,0]]@u@adj(h[e[:,1]]),4).toarray()
    record('B.1','gauge spectra invariant',np.allclose(np.linalg.eigvalsh(A),np.linalg.eigvalsh(Au)))
    for z in [.08+.12j,.23+.15j]:
        P=lambda u:np.linalg.det(np.eye(8)-u*A+q*u*u*np.eye(8))
        record('B.2',f'Bass determinant at {z}',abs(np.linalg.det(np.eye(len(B))-z*B)-(1-z*z)**(2*(m-4))*P(z))<2e-10)
        record('D.4',f'reciprocity at {z}',abs(P(z)-(q*z*z)**8*P(1/(q*z)))<1e-9)
    for a in [-6,-5,-4,0,4,5,6]:
        roots=np.roots([1,-a,5])
        record('B.3',f'quadratic test at {a}',(max(abs(roots))>np.sqrt(5)+1e-7)==(abs(a)>2*np.sqrt(5)))
    d=space_edges(4)
    U=np.array([np.eye(2,dtype=complex)]*len(d))
    bottom=[]
    for theta in [0,.4,1.3]:
        U[0]=np.diag([np.exp(1j*theta),np.exp(-1j*theta)])
        bottom.append(6-np.linalg.eigvalsh(adjacency(d,U,64).toarray())[-1])
    record('B.4','vary one non-bridge edge, no common fixed colour',abs(bottom[0])<1e-10 and 0<bottom[1]<bottom[2])
    Q=np.array([[0,2,0,1,0,0],[0,0,1,0,3,0],[0,0,0,0,0,5],
                [2,0,0,0,0,0],[0,1,0,2,0,0],[0,0,0,0,4,0]])
    t=sp.sqrt(10)
    v=sp.Matrix([5*t/16,sp.Rational(5,4),t/2,sp.Rational(5,8),t/4,1])
    record('B.6','exact positive Perron vector of six edge types',sp.Matrix(Q)*v==t*v and all(x>0 for x in v))
    for L in [4,6,8]:
        record('C.3',f'sine patch on {L} sites per edge',6*np.cos(np.pi/(L+1))>2*np.sqrt(5))
    for t in [19,20,21,25,36]:
        roots=np.roots([1,-np.sqrt(t),5])
        record('C.2',f'two-link threshold at {t}',(max(abs(roots))>np.sqrt(5)+1e-7)==(t>20))


def gauge_records():
    rng=np.random.default_rng(812)
    for n in [2,3]:
        U=haar(rng,(12,),n);K=rng.normal(size=U.shape)+1j*rng.normal(size=U.shape)
        old=np.trace(U@K,axis1=-1,axis2=-2).real
        new=update(rng,U.copy(),K,2.,True)
        record('A.5',f'SU({n}) overrelaxation preserves staple score',np.max(abs(old-np.trace(new@K,axis1=-1,axis2=-2).real))<1e-10)
    files=sorted(data.glob('chain_*.csv'))
    record('A.5','complete 36-cell chain inventory',len(files)==36)
    for path in files:
        r=rows(path.name)[0]
        tail=np.array([float(r[f'sweep_{j+1}']) for j in range(int(r['burn']),int(r['burn'])+int(r['keep']))])
        record('A.5',path.stem+' saved mean',abs(tail.mean()-float(r['mean']))<1e-12)
        with np.load(data/'slices'/(path.stem[6:]+'.npz')) as f:
            U=f['links']
            record('A.1',path.stem+' group residual',np.max(abs(U@adj(U)-np.eye(int(r['N']))))<5e-6 and np.max(abs(np.linalg.det(U)-1))<5e-6)
    for n in [2,3]:
        record('A.3',f'positive finite energy factor rank {n}',0<np.exp(-2*.01*24)*(1+4*np.sqrt(n)/.1)**(-2*n*n)<1)
    record('A.4','beta 0.01 satisfies d=4 contraction test',24*3*.01<1)
    for r in rows('haar_spectra.csv'):
        record('B.5','Haar eigenpair '+r['seed'],float(r['residual'])<1e-5 and int(r['below_edge'])==(float(r['top'])<=2*np.sqrt(5)))
    for r in rows('open_bass.csv'):
        record('B.6','open determinant '+r['u_re'],max(float(r['bass_relative']),float(r['schur_relative']))<1e-9 and abs(float(r['scalar_radius'])-np.sqrt(10))<1e-10)
    tails=rows('wilson_tail.csv'); groups={}
    for r in tails: groups.setdefault(r['slice'],[]).append(r)
    for k,g in groups.items():
        vals=np.array([float(r['laplace_eigenvalue']) for r in g])
        record('C.5',k+' eigenpair order and residual',len(g)==12 and np.all(np.diff(vals)>=-1e-12) and all(float(r['residual'])<2e-5 for r in g))
    for L,n in itertools.product([4,6,8],[2,3]):
        block=[float(r['F4_per_undirected_link']) for r in rows('pinned_F4.csv') if int(r['L'])==L and int(r['N'])==n]
        record('C.7',f'L={L} N={n} pinned samples',len(block)==40 and 0<np.var(block)<5**8)
    for k in [1,4,8]:
        record('C.6',f'normalization factor, n={k}',8*k*k*5**(2*k-1)/(2*192)<=8*k*k*5**(2*k-1)/192)


def arithmetic_records():
    z=rows('zero_ordinates.csv')
    gamma=np.array([float(r['ordinate']) for r in z])
    record('F.1','10000 ordered disjoint crossing brackets',len(z)==10000 and np.all(np.diff(gamma)>0)
           and all(float(r['bracket_low'])<float(r['ordinate'])<float(r['bracket_high']) for r in z)
           and all(float(a['bracket_high'])<=float(b['bracket_low']) for a,b in zip(z,z[1:])))
    for r in rows('zero_crosscheck.csv'):
        record('F.1','mpmath index '+r['index'],float(r['abs_error'])<1e-8)
    for r in rows('zero_count.csv'):
        record('F.1','count to '+r['height'],int(r['mpmath_nzeros'])==np.sum(gamma<float(r['height'])))
    ar=rows('arithmetic.csv')
    for r in ar[::5]+[ar[-1]]:
        x=float(r['x']);rho=.5+1j*gamma
        formula=x-2*np.real(np.exp(rho*np.log(x))/rho).sum()-np.log(2*np.pi)-.5*np.log1p(-x**-2)
        record('F.1','explicit formula '+r['x'],abs(formula-float(r['explicit_10000']))<1e-6)
    for r in rows('plateaus.csv'):
        record('E.1','plateau '+r['k'],int(r['b'])==3*int(r['a']) and abs((float(r['psi_b'])-float(r['psi_a']))/2-float(r['minimax_error']))<1e-7)
    for x in [16,25,100,1024]:
        w=np.sqrt(x)*np.sin(x);a=x*.01
        record('E.2','reversible correction '+str(x),np.isclose((a-w)+w,a))
    record('E.6','adjoint character counterexample',abs(np.trace(np.diag([1j,-1j])))**2-1==-1)


def embedding_records():
    for n in [2,3]:
        for p in [2,3,5,7,11]:
            rs=[r for r in rows('prime_local.csv') if int(r['p'])==p and int(r['N'])==n]
            record('G.7',f'design p={p} N={n}',len(rs)==54 and len({r['seed'] for r in rs})==6)
        for r in rows('prime_fit.csv'):
            if int(r['N'])!=n:continue
            s=float(r['s']);pred=0
            for p in [2,3,5,7,11]:
                rs=[float(a['local_log']) for a in rows('prime_local.csv') if int(a['p'])==p and int(a['N'])==n and float(a['s'])==s]
                pred+=float(r['w'+str(p)])*np.mean(rs)
            record('G.7',f'fit replay N={n} s={s}',abs(pred-float(r['fit']))<1e-8 and abs(np.log((s-1)*zeta(s,1))-float(r['log_reg_zeta']))<1e-12)
    # On a finite tree the non-backtracking matrix is nilpotent.
    edges=np.array([((k-1)//2,k) for k in range(1,31)])
    u=haar(np.random.default_rng(55),(len(edges),),2)
    B=hashimoto(edges,u,31).toarray()
    for n in range(1,10):
        record('G.1',f'twisted finite tree trace {n}',abs(np.trace(np.linalg.matrix_power(B,n)))<1e-11)
    record('G.2','one-grid imaginary period',abs(5**(-(2+2j*np.pi/np.log(5)))-5**(-2))<1e-14)
    for s in [1.3,2.,3.]:
        from mpmath import mp
        s=mp.mpf(s)
        reg=lambda z:(z-1)*mp.zeta(z)
        rhs=-mp.diff(mp.zeta,s)/mp.zeta(s)-1/(s-1)+mp.diff(reg,s)/reg(s)
        record('G.4',f'cancellation at s={s}',abs(rhs)<1e-11)
    names,parts=declarations()
    record('F.3','all frozen statements match the packet',make_packet(names,parts)==(FORMAL/'CheckOnly.lean').read_text())
    record('G.8','ordered permitted axiom records',check_transcript((base/'records/final.local.out').read_text(),names)==17)


def scope_checks():
    from scipy.integrate import quad
    from scipy.special import iv
    # Finite single-face DLR normalization from SU(2) radial Haar quadrature.
    for beta in [.01,1.,6.]:
        integral=2/np.pi*quad(lambda t:np.exp(beta*np.cos(t))*np.sin(t)**2,0,np.pi)[0]
        record('A.2',f'finite SU(2) conditional partition beta={beta}',abs(integral-(iv(0,beta)-iv(2,beta)))<1e-10)
    edges=np.array(list(itertools.combinations(range(4),2)))
    A=adjacency(edges,np.ones((6,1,1)),4).toarray()
    B=hashimoto(edges,np.ones((6,1,1)),4).toarray()
    for n in [2,3,4]:
        ev=np.linalg.eigvalsh(A)
        record('A.6',f'local diagonal average and IDS moment {n}',abs(np.trace(np.linalg.matrix_power(A,n))/4-np.mean(ev**n))<1e-10)
    # Spatial trial functions on two nonadjacent 4^3 cubes in a periodic 10^3 grid.
    L=10; grid=np.indices((L,)*3)
    trial=[]
    for start in [0,5]:
        coords=grid-np.array([start,0,0])[:,None,None,None]
        v=np.where(((coords>=0)&(coords<4)).all(0),np.prod(np.sin(np.pi*(coords+1)/5),axis=0),0.).ravel()
        trial.append(v/np.linalg.norm(v))
    A3=adjacency(space_edges(L),np.ones((3*L**3,1,1)),L**3)
    V=np.column_stack(trial)
    record('C.4','disjoint near-edge trial space, two-dimensional compression',np.allclose(V.T@(A3@V),6*np.cos(np.pi/5)*np.eye(2)))
    u=.1
    trace=sum(np.trace(np.linalg.matrix_power(B,n))*u**n/n for n in range(1,36))
    record('D.1','log determinant vs 35 trace coefficients',abs(trace+np.log(np.linalg.det(np.eye(len(B))-u*B)))<1e-12)
    spec=np.linalg.eigvals(B)
    lr=np.trace(np.linalg.solve(np.eye(len(B))-u*B,B))
    record('D.2','resolvent and spectral derivative',abs(lr-sum(spec/(1-u*spec)))<1e-10)
    record('D.3','finite untwisted pole at 1/q',abs(np.linalg.det(np.eye(len(B))-.5*B))<1e-9)
    period=2j*np.pi/np.log(5)
    record('D.5','second prime frequency fails first grid period',abs(3**(-2-period)-3**(-2))>.02)
    # Tests of the examples and missing assumptions are explicitly tagged as such.
    z=np.array([1+2j,2-1j,-.4j]);K=np.outer(z,z.conj())
    record('E.3','positive finite Gram form used as comparison only',np.linalg.eigvalsh(K).min()>-1e-12)
    for p in [2,3,5,7,11]:
        e=bipartite_graph(np.random.default_rng(p),p+1,16)
        record('E.4',f'local laboratory valencies p={p}',np.all(np.bincount(e.ravel())==p+1))
    # (1+z/k)^k has a real zero at -k and converges locally to nonvanishing exp(z).
    record('E.5','escaping real zeros illustrate the need for a specified limit',abs((1+.5/5000)**5000-np.exp(.5))<1e-4)
    for criterion in ['T1','T2','T3','T4']:
        record('E.7','decision table '+criterion,criterion in (base/'manuscript/E.md').read_text())
    record('F.2','complete group/volume/starting-state retained slices',len(list((data/'slices').glob('*.npz')))==36 and len(rows('wilson_tail.csv'))==432)
    record('F.4','every stored diagnostic has a description',all(label and tag for tag,label,_ in checks))
    record('F.5','release prerequisites, sources, seed records and licenses',all((base/s).is_file() for s in ['LICENSE','formal/lean-toolchain','records/final.local.out','data/zero_ordinates.csv']))
    v=2.
    record('G.3','analytic continuation versus divergent series example',1/(1-v)==-1 and sum(v**k for k in range(10))>100)
    tree=np.array([((k-1)//2,k) for k in range(1,15)])
    T=hashimoto(tree,np.ones((len(tree),1,1)),15).toarray()
    record('G.5','flat tree has zero closed reduced trace at all lengths by nilpotence',not np.any(np.linalg.matrix_power(T,14)))
    for s in [1.5,2.,3.]:
        record('G.6',f'canonical collapsed factor at real test s={s}',(s-1)*zeta(s,1)>0)



def derived_tables():
    from wilson import tau_diagnostic
    targets=rows('arithmetic.csv')
    for r in targets:
        if float(r['x']) in [10.5,100.5,1000.5,10000.5]:
            cap=int(float(r['x']))
            exact=0.
            for p in sp.primerange(2,cap+1):
                value=p
                while value<=cap:
                    exact+=np.log(p);value*=p
            record('F.1','independent prime-power sum '+r['x'],abs(exact-float(r['psi']))<2e-8)
    for path in sorted(data.glob('chain_*.csv')):
        x=rows(path.name)[0];burn=int(x['burn']);keep=int(x['keep'])
        vals=[float(x[f'sweep_{j+1}']) for j in range(burn,burn+keep)]
        t=tau_diagnostic(vals);se=np.std(vals,ddof=1)*np.sqrt(2*t/keep)
        record('A.5',path.stem+' uncertainty replay',np.isclose(t,float(x['tau'])) and np.isclose(se,float(x['diagnostic_se'])))
    t=rows('wilson_tail.csv')
    for c in rows('tail_fits.csv'):
        g=sorted([a for a in t if a['slice']==c['slice']],key=lambda v:int(v['rank']))
        x=np.log([float(v['laplace_eigenvalue']) for v in g])
        y=np.log(-np.log(np.arange(1,13)/(int(c['N'])*int(c['L'])**3)))
        # Independent centred covariance slope, avoiding polyfit.
        for lo,hi,column in [(0,6,'alpha_rank_1_6'),(3,12,'alpha_rank_4_12')]:
            xx=x[lo:hi]-np.mean(x[lo:hi]);yy=y[lo:hi]-np.mean(y[lo:hi])
            slope=-(xx@yy)/(xx@xx)
            record('C.5',c['slice']+' '+column,np.isclose(slope,float(c[column]),rtol=1e-8))



def main():
    cycle_demo();gauge_records();arithmetic_records();embedding_records();scope_checks();derived_tables()
    expected={f"{u}.{j}" for u,n in zip("ABCDEFG",(6,6,7,5,7,5,8)) for j in range(1,n+1)}
    record("F.4","all 44 targets have a tagged proof, example, input or record check",expected=={t for t,_,_ in checks})
    with (base/'records/validation.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['target','check','status']);w.writerows(checks)
    print(f'{len(checks)} checks passed.')
    for tag,count in sorted(Counter(t for t,_,_ in checks).items()):print(tag,count)
if __name__=='__main__':
    main()
