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

"""Build tables and figures solely from published CSV samples."""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base=Path(__file__).resolve().parents[1]
def rows(path):return list(csv.DictReader(path.open()))
def td(header,data):
    return '\n'.join(['| '+' | '.join(header)+' |','|'+'|'.join(['---']*len(header))+'|']+
                     ['| '+' | '.join(map(str,r))+' |' for r in data])+'\n'


def main():
    d=base/'data';fig=base/'figures';fig.mkdir(exist_ok=True)
    r=[rows(f)[0] for f in sorted(d.glob('chain_*.csv'))]
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                         'figure.facecolor':'#f5f6f5','axes.facecolor':'#f5f6f5',
                         'axes.edgecolor':'#405265','text.color':'#172637','axes.labelcolor':'#172637',
                         'savefig.pad_inches':.12})
    txt=['# Numerical evidence and reproducibility','## Wilson action by volume and start',
         'Each entry is the mean normalized plaquette after burn-in. Columns within a size give hot then cold starts. Coupling is the bare Euclidean Wilson parameter.']
    arows=[];g,axs=plt.subplots(1,2,figsize=(7.25,3.0),sharey=True)
    for ax,n in zip(axs,[2,3]):
        for beta,col in zip([.01,6,12*n],['#275c84','#a04e20','#117460']):
            vals=[next(x for x in r if int(x['N'])==n and int(x['L'])==L and float(x['beta'])==beta and x['start']==s)
                  for L in [8,12,16] for s in ['hot','cold']]
            arows.append([n,f'{beta:g}',*[f"{float(x['mean']):.4f}" for x in vals]])
            for off,s,line in [(0,'hot','-'),(1,'cold','--')]:
                ax.plot([8,12,16],[float(x['mean']) for x in vals[off::2]],line,marker='o' if off==0 else 'x',
                        ms=4,color=col,label=f'β={beta:g}' if off==0 else None)
        ax.set(xlabel='Linear size L',title=f'SU({n})',xticks=[8,12,16]);ax.legend(frameon=False,fontsize=8)
    axs[0].set_ylabel('Mean plaquette');g.tight_layout();g.savefig(fig/'wilson.png',dpi=155);plt.close(g)
    txt+= [td(['N','β','8 hot','8 cold','12 hot','12 cold','16 hot','16 cold'],arows),
           '![Mean Wilson plaquette on each lattice. Solid lines show hot starts and dashed lines cold starts.](figures/wilson.png)',
           '## Haar spectral edge and pinned fluctuations',
           'Entries count draws at or below the edge out of three. Residuals and all individual eigenvalues are supplied in the data.']
    h=rows(d/'haar_spectra.csv')
    hh=[[L,*[sum(int(x['below_edge']) for x in h if int(x['L'])==L and int(x['N'])==n) for n in [2,3,6,10]]] for L in [4,6,8,10]]
    txt.append(td(['L','N = 2','N = 3','N = 6','N = 10'],hh))
    g,ax=plt.subplots(figsize=(6.8,3.0))
    for L,c in zip([4,6,8,10],['#336f9a','#bd6631','#147c60','#754d84']):
        mu=[];lo=[];hi=[]
        for n in [2,3,6,10]:
            y=[float(x['top']) for x in h if int(x['L'])==L and int(x['N'])==n]
            mu.append(np.mean(y));lo.append(min(y));hi.append(max(y))
        ax.errorbar([2,3,6,10],mu,yerr=[np.subtract(mu,lo),np.subtract(hi,mu)],marker='o',ms=3,label=f'L={L}',color=c)
    ax.axhline(2*np.sqrt(5),c='#222222',ls='--',lw=1,label='Tree edge');ax.legend(ncol=3,frameon=False,fontsize=8)
    ax.set(xlabel='Colour rank N',ylabel='Largest adjacency eigenvalue',xticks=[2,3,6,10])
    g.tight_layout();g.savefig(fig/'haar.png',dpi=155);plt.close(g)
    txt+=['![Haar-link spectral edge. Bars span the actual draws, with the dashed line at the tree norm.](figures/haar.png)']
    pinned=rows(d/'pinned_F4.csv');rr=[]
    for L in [4,6,8]:
        vals=[]
        for n in [2,3]:
            a=[float(x['F4_per_undirected_link']) for x in pinned if int(x['N'])==n and int(x['L'])==L]
            vals.extend([f'{np.mean(a):.5f}',f'{np.var(a,ddof=1):.5f}'])
        rr.append([L,*vals])
    txt+=['Each conditional Haar cell has 40 independent fields at fixed blocked products.',td(['L','SU(2) mean','SU(2) variance','SU(3) mean','SU(3) variance'],rr)]
    txt+=['## Finite spectral tail','For each slice set the empirical cumulative mass at rank $j$ to $j/(NL^3)$. A least-squares slope for $\\log[-\\log(j/(NL^3))]$ against $\\log \\lambda_j$ estimates a descriptive negative exponent over a chosen rank window. Both windows use only the twelve computed modes. Nearly repeated eigenvalues and left censoring make the fits unstable.']
    tt=rows(d/'wilson_tail.csv');out=[];slopes=[]
    for key in sorted(set(x['slice'] for x in tt)):
        gr=sorted([x for x in tt if x['slice']==key],key=lambda x:int(x['rank']))
        n=int(gr[0]['N']);L=int(gr[0]['L']);b=float(gr[0]['beta'])
        x=np.array([float(y['laplace_eigenvalue']) for y in gr]);y=np.log(-np.log(np.arange(1,13)/(n*L**3)))
        vals=[-np.polyfit(np.log(x[j:k]),y[j:k],1)[0] for j,k in [(0,6),(3,12)]]
        slopes.append([key,L,n,b,*vals])
        if L==16 and b==12*n:out.append([key.split('_')[-1],n,f'{x[0]:.5f}',*[f'{v:.3f}' for v in vals]])
    with (d/'tail_fits.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['slice','L','N','beta','alpha_rank_1_6','alpha_rank_4_12']);w.writerows(slopes)
    txt+=['The following illustrative rows use the weak-endpoint coupling on the largest volume.',td(['Start','N','Lowest λ','Ranks 1–6','Ranks 4–12'],out)]
    a=rows(d/'arithmetic.csv');x=np.array([float(i['x']) for i in a]);true=np.array([float(i['psi']) for i in a]);g,ax=plt.subplots(figsize=(6.9,3))
    for k,c in [(100,'#b15138'),(10000,'#286d8a')]:
        err=(np.array([float(i['explicit_'+str(k)]) for i in a])-true)/np.sqrt(x)
        ax.semilogx(x,err,marker='.',ms=2,lw=.9,c=c,label=f'{k:,} zeros')
    ax.set(xlabel='Half-integer x',ylabel='Truncation error / √x');ax.legend(frameon=False);g.tight_layout()
    g.savefig(fig/'arithmetic.png',dpi=155);plt.close(g)
    txt+=['## Prime-counting checks',
          '![Signed error of the truncated explicit formula. Each marker is a sampled half-integer.](figures/arithmetic.png)',
          td(['x','Sieved ψ','100 zeros','1,000 zeros','10,000 zeros'],[[f"{float(z['x']):,.1f}",*[f"{float(z[k]):,.2f}" for k in ['psi','explicit_100','explicit_1000','explicit_10000']]] for z in a if float(z['x']) in [100.5,10000.5,1000000.5,99999999.5]])]
    fits=rows(d/'prime_fit.csv');p=[];g,ax=plt.subplots(figsize=(6.9,3))
    for n,c in [(2,'#a75626'),(3,'#226d8b')]:
        z=[v for v in fits if int(v['N'])==n];sx=[float(v['s']) for v in z]
        ax.plot(sx,[float(v['fit']) for v in z],marker='o',ms=3,c=c,label=f'SU({n}) fit')
        if n==2:ax.plot(sx,[float(v['log_reg_zeta']) for v in z],ls='--',c='#222c38',label='Arithmetic target')
        for v in z:
            if v['split']=='held_out':p.append([n,v['s'],*[f"{float(v[k]):.6f}" for k in ['log_reg_zeta','fit','abs_error']]])
    ax.axvline(2.5,ls=':',c='#444');ax.set(xlabel='Real parameter s',ylabel='Normalized log factor');ax.legend(frameon=False);g.tight_layout()
    g.savefig(fig/'prime_fit.png',dpi=155);plt.close(g)
    txt+=['## Held-out test for the five-prime model',
          td(['N','s','Arithmetic target','Gauge fit','Absolute error'],p),
          '![Fit with H fixed to one. The vertical line separates training values on the left from the held-out values.](figures/prime_fit.png)',
          '## An exact open-box radius',
          'Classify positive or negative directed steps by whether they end at the middle coordinate (in) or an outside coordinate (out). Let $j=0,1,2$ count the middle coordinates perpendicular to the step. Order the types as in(0,1,2), out(0,1,2). From in($j$) there are $2j+1$ out($j$) successors and $2-j$ in($j+1$). From out($j$) there are $2j$ out($j-1$) and $2-j$ in($j$). Omit terms with zero coefficient. With $t=\\sqrt{10}$ the resulting six-by-six nonnegative matrix sends $(5t/16,5/4,t/2,5/8,t/4,1)$ to $t$ times itself. Lifting the strictly positive vector to all oriented links proves the spectral radius is $t$ by the row-sum bound after diagonal similarity. The symbolic check in Python uses exact arithmetic.']
    (base/'manuscript/evidence.md').write_text('\n\n'.join(txt)+'\n')
if __name__=='__main__':main()
