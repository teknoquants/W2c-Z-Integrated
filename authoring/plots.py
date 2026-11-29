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

"""Draw the four publication figures directly from the preserved exercise CSVs."""
import csv
from pathlib import Path
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BLUE, GOLD, GREEN, PINK = "#89c7ff", "#ffc582", "#85d8c1", "#e7a6d0"
WHITE, TICK = "#edf0f3", "#bfcbd5"

def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))

def build():
    data = ROOT/"exercise/data"
    dest = ROOT/"integration/figures"
    dest.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,
        "figure.facecolor":"#000000","savefig.facecolor":"#000000","axes.facecolor":"#000000",
        "axes.labelcolor":WHITE,"text.color":WHITE,"axes.edgecolor":TICK,
        "xtick.color":TICK,"ytick.color":TICK,"axes.spines.top":False,
        "axes.spines.right":False,"legend.frameon":False,"legend.fontsize":8})
    def save(fig,stem):
        fig.tight_layout(pad=.8)
        fig.savefig(dest/(stem+".png"),dpi=168)
        plt.close(fig)
    chains = [read(f)[0] for f in sorted(data.glob("chain_*.csv"))]
    fig, axes = plt.subplots(1,2,figsize=(6.6,2.75),sharey=True)
    for ax,n in zip(axes,(2,3)):
        for beta,col in zip((.01,6,12*n),(BLUE,GOLD,GREEN)):
            for start,style,marker in [("hot","-","o"),("cold","--","x")]:
                points=sorted((int(x["L"]),float(x["mean"])) for x in chains if int(x["N"])==n and float(x["beta"])==beta and x["start"]==start)
                ax.plot(*zip(*points),style,marker=marker,ms=4,color=col,label=f"β = {beta:g}" if start=="hot" else None)
        ax.set(xlabel="Linear size L",title=f"SU({n})",xticks=[8,12,16])
        ax.legend(loc="center left")
    axes[0].set_ylabel("Mean plaquette")
    save(fig,"wilson")
    fields=read(data/"haar_spectra.csv")
    fig,ax=plt.subplots(figsize=(6.6,2.85))
    for L,col in zip((4,6,8,10),(BLUE,GOLD,GREEN,PINK)):
        xs=[2,3,6,10]
        groups=[[float(r["top"]) for r in fields if int(r["L"])==L and int(r["N"])==n] for n in xs]
        mids=[mean(g) for g in groups]
        ax.errorbar(xs,mids,yerr=[[m-min(g) for m,g in zip(mids,groups)],[max(g)-m for m,g in zip(mids,groups)]],marker="o",ms=3,color=col,label=f"L = {L}")
    ax.axhline(2*5**.5,linestyle="--",color=WHITE,linewidth=1,label="Tree edge")
    ax.set(xlabel="Colour rank N",ylabel="Top adjacency eigenvalue",xticks=xs)
    ax.legend(ncol=3,loc="lower right")
    save(fig,"haar")
    ar=read(data/"arithmetic.csv")
    xs=[float(v["x"]) for v in ar]
    fig,ax=plt.subplots(figsize=(6.6,2.65))
    for k,col in [(100,GOLD),(10000,BLUE)]:
        err=[(float(v[f"explicit_{k}"])-float(v["psi"]))/x**.5 for x,v in zip(xs,ar)]
        ax.semilogx(xs,err,marker=".",ms=2.5,linewidth=.9,color=col,label=f"{k:,} zeros")
    ax.set(xlabel="Half-integer x",ylabel="Truncation error / √x")
    ax.legend()
    save(fig,"arithmetic")
    trials=read(data/"prime_fit.csv")
    fig,ax=plt.subplots(figsize=(6.6,2.65))
    for n,col in [(2,GOLD),(3,BLUE)]:
        rows=[r for r in trials if int(r["N"])==n]
        xs=[float(r["s"]) for r in rows]
        ax.plot(xs,[float(r["fit"]) for r in rows],color=col,marker="o",ms=3,label=f"SU({n}) fit")
        if n==2:
            ax.plot(xs,[float(r["log_reg_zeta"]) for r in rows],"--",color=WHITE,label="Arithmetic target")
    ax.axvline(2.5,linestyle=":",color=TICK)
    ax.set(xlabel="Real parameter s",ylabel="Normalized log factor")
    ax.legend()
    save(fig,"prime_fit")

if __name__=="__main__":
    build()

