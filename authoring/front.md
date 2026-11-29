INSTITUTIONALCOVER

PAPERCONTENTS

PAGECUT

# Abstract

A spectral gap on an eliminated lattice fibre bounds the inverse of its generator on centered functions. Which part of a prime-cycle count can such a bound determine? We give a finite-volume formula for the exterior spectral measure of the interacting conditional Wilson law and a square-root estimate for cycles after its moments are subtracted. A two-state example with gap $1/64$ shows exactly which conditional mean is still undetermined. On the arithmetic side we prove, for the ordinary Chebyshev function, that an error $O(\sqrt{x}(\log x)^2)$ forces the Riemann hypothesis. The proof passes through a Mellin transform, a holomorphic differential equation and the functional equation of zeta. It identifies an explicit discrepancy between Wilson-derived coefficients and the von Mangoldt weights that an unconditional transfer must bound.

**Keywords.** Lattice gauge theory, conditional Wilson law, Ihara zeta function, non-backtracking operator, prime geodesics, Chebyshev function, Riemann hypothesis, Lean 4.


# The two counting problems

Fix a finite undirected graph $G=(V,E)$ without loops, with both orientations of each edge. Write $\vec E$ for its directed edges and $D_G=|\vec E|$. A gauge field assigns $U_e\in SU(N)$ with $U_{\bar e}=U_e^{-1}$. A prime cycle is an oriented, cyclically non-backtracking closed word of least period equal to its length, considered up to rotation. Reversal is counted as a separate orientation. Write $H_p$ for its ordered holonomy. Our cycle sum and weighted edge operator are

$$
S_n(U)=\sum_{\ell(p)=n}\frac{\operatorname{Tr}H_p(U)}{N},\qquad
(B_U)_{ef}=\mathbf1_{h(e)=t(f),\ f\ne\bar e}\,U_e .
$$

The trace of a matrix power counts rooted walks. If a rooted walk of length $n$ repeats a primitive word of length $d\mid n$, its weight is $\operatorname{Tr}(H_p^{n/d})$, and that word has exactly $d$ distinct rootings. Consequently the primitive term is $n S_n$. The proper divisors have $d\leq n/2$. Unit modulus of the normalized holonomy trace then reduces the error from repetitions to a scalar path count. Unit B supplies the matrix, reindexing and gauge-covariance identities. The usual Euler product, in its disk of convergence, is

$$
\det(I-uB_U)^{-1}=\prod_{[p]}\det(I-u^{\ell(p)}H_p(U))^{-1}.
$$

The ordinary arithmetic function counts integer prime powers,

$$
\psi(x)=\sum_{1\leq m\leq x}\Lambda(m),\qquad
\Lambda(p^k)=\log p \quad(k\geq1).
$$

A repeated graph cycle contributes a trace of a *power of a matrix*. An arithmetic prime power contributes the *same logarithm* at every power of that prime. The passage between these two rules requires a map of observables and control of its cumulative error. Theorems E.2b and G.8h express these requirements for any proposed coefficients $a_m$. The analytic necessity proof appears in G.8c–G.8g.

PAGECUT

# The conditional Wilson measure and its exterior modes

Choose coordinates $(W,V)$ on a factor-two block, where $W$ records designated straight two-link products and $V$ collects the remaining links. A.1a justifies replacing $U_1,U_2$ by $U_1,W=U_1U_2$. For a finite Euclidean Wilson law let $w_W(V)=\exp[-S_\beta(U(W,V))]$; one common normalization is $S_\beta=\beta\sum_\square(1-\Re\operatorname{Tr}U_\square/N)$. The formula also applies to a ground-state formulation if its conditional density is supplied in place of $w_W$. The two densities need not coincide. With product Haar probability $dV$ the conditional law is

$$
Z(W)=\int w_W(V)\,dV,\qquad d\mu_W(V)=\frac{w_W(V)}{Z(W)}\,dV .
$$

Let $B_0$ denote the scalar unweighted edge matrix, $r_G=\rho(B_0)>1$ and $R=\sqrt{r_G}$. Enumerate the $ND_G$ eigenvalues $\lambda_i(W,V)$ of $B_U$ measurably, with algebraic multiplicity. The final measure is invariant under relabeling. For every Borel $A\subset\mathbb C$, its exact fine-field expression is

$$
\eta_W(A)=\frac{1}{N Z(W)}\int
    \sum_{i=1}^{ND_G}\mathbf1_{A\cap\{|z|>R\}}(\lambda_i(W,V))\,w_W(V)\,dV .
$$

This formula includes any atoms and the interacting density. Proposition C.1c proves its test-function identity. It still requires the fine-field integral. An independently predictive coarse action would have to give the same measure from retained transport data and coupling parameters without evaluating the original spectral observable. The resulting main term is $M_n=n^{-1}\int z^n\,d\eta_W(z)$.

For an unweighted finite edge matrix, $|\operatorname{Tr} B_0^d|\leq D_G r_G^d$ follows from its eigenvalues counted with multiplicity. Its nonnegative trace counts rooted words, and hence bounds the contribution of repeats of period $d$ after colour normalization. For interior eigenvalues, $N^{-1}\sum_{|\lambda_i|\leq R}|\lambda_i|^n\leq D_G R^n$. In C.1b take the unnormalized multiplicity bound $D=ND_G$, apply the trace identity, then divide the full estimate by $N$. Averaging as in C.1d gives

$$
\left|\mathbb E_{\mu_W} S_n-M_n\right|
 \leq \left(1+\frac{r_G}{r_G-1}\right)\frac{D_G r_G^{n/2}}{n}.
$$

The constant is explicit per oriented edge. Computing the conditional mean from a gap on centered functions is the point where the proof would need new information.

PAGECUT

# The missing step in blocking

On a regular bipartite graph of degree $q+1$ the covariant adjacency has off-diagonal block $T_U$. Put $C_U=T_UT_U^*$. Its matrix elements sum the two-link transports between retained parity vertices. At opposite corners of a plaquette the two turning paths enter this sum with a relative holonomy. A blocked field specifying the straight chains leaves these terms under the conditional law.

A positive eigenvalue $t$ of $C_U$ gives adjacency eigenvalues $\pm\sqrt t$. In the regular Bass polynomial their roots solve $z^2-\lambda z+q=0$. The exterior begins at $t>4q$ and the two exterior eigenvalues there are $\pm(\sqrt t+\sqrt{t-4q})/2$. Thus predicting $N^{-1}\mathbb E_{\mu_W}\operatorname{Tr}\mathbf1_{(s,\infty)}(C_U)$ for $20<s<36$ determines the exterior tail in the three-dimensional regular benchmark, including the upper endpoint via the one-sided limit. B.3 and C.2 give the relevant root calculations.

On an open box the degrees vary with the vertex. Write $D_i(z)$ for the diagonal blocks $(z^2+\deg(v)-1)I_N$ on the two parities. Where $D_1(z)$ is invertible, the Schur matrix is $K_U(z)=D_0(z)-z^2T_UD_1(z)^{-1}T_U^*$. Proposition B.6 gives the determinant identity retaining these degree terms. At a singular $D_1(z)$ use the determinant of the original block polynomial. A coarse logarithmic potential must have the same distributional Laplacian as the normalized expected fine log determinant on $|z|>R$; the identity $\Delta\log|z-\lambda|=2\pi\delta_\lambda$ explains this requirement. No prediction of that coarse potential is assumed in the definition of the fine measure.

For an exterior test $\phi$, write $F_\phi(U)=N^{-1}\sum_{|\lambda_i|>R}\phi(\lambda_i)$. If the conditional stationary generator satisfies $\mathcal L_W h=F_\phi-c_\phi(W)$, integration forces $c_\phi(W)=\mathbb E_{\mu_W}F_\phi$. A gap $\kappa$ gives the inverse bound $1/\kappa$ on the centered subspace. C.6b exhibits the same value $\kappa=1/64$ with two distinct means. The earlier rebuilt W2c-R prompt also quotes $1/27648$ for a specific free physical joint-gap certificate. The constants refer to their stated operators and normalizations; none of the transfer proofs substitutes a Gaussian certificate for the missing interacting estimate.

PAGECUT

# Reading the results

Each result gives a mathematical statement, its source location, a written proof, its proof location, and the complete Lean declaration. File paths are relative to the proof bundle. Both source references link to the verbatim listing in the electronic editions. Source intervals are inclusive. A shared line may contain the end of a statement and the beginning of its proof. The shorter alphabetic suffixes split the 44 exercise targets when one question contains several different assertions.

| Unit | Exercise targets | Mathematical content |
|:--|:--|:--|
| A | [A.1–A.6](#unitA) | Blocking coordinates, conditional laws and local convergence |
| B | [B.1–B.6](#unitB) | Twisted edge matrices, determinant reduction and spectral edges |
| C | [C.1–C.7](#unitC) | The exterior law, square-root cycle errors and limits of a gap |
| D | [D.1–D.5](#unitD) | Log determinants, their derivatives and length grids |
| E | [E.1–E.7](#unitE) | Obstructions and the arithmetic matching estimate |
| F | [F.1–F.5](#unitF) | What finite calculations and source checks establish |
| G | [G.1–G.8](#unitG) | Local limits, analytic continuation and the arithmetic theorem |

**Which premises still need a Wilson proof.** A.2 and A.4 require a specified infinite-volume law space and local influence bounds. C.3–C.5 require a trial energy, a packing bound and a quantitative cost for nearly flat patches. C.6 consumes the fibre Poincaré and derivative estimates for the chosen observable. C.1c defines the interacting exterior law exactly; a coarse evaluation independent of the fine spectrum remains open. E.3 makes positivity conditional on a test-by-test arithmetic identification. G.8h isolates the remaining arithmetic mismatch. The numbering tracks these research questions even where the result is a reduction or an obstruction.

The [mathematical companion](#companion) integrates the exercise derivations under their original target numbers. The [companion Lean proofs](#supproof) give a further 17 statements, proofs and complete source listings. The [numerical evidence](#data) includes all four exercise figures and the measured tables.

**How to find the central proofs.** Read [C.1b–C.1d](#rC1b) for graph prime cycles, [C.6b](#rC6b) for the $1/64$ obstruction, [E.2b](#rE2b) for the finite transfer inequality, and [G.8c–G.8h](#rG8c) for the ordinary $\psi$ argument. The signed error is always $\psi(x)-x$, and implicit constants in $O_\varepsilon$ may depend on $\varepsilon$.

