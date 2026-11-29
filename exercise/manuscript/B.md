# B  Holonomy on non-backtracking walks

A walk that may turn straight back counts many trips that immediately undo themselves. Forbidding that turn makes a primitive loop behave like a prime factor. The link matrices retain the order in which the walk was taken.

## B.1  The weighted trace and Euler product

**Question.** Which operator counts a repeated loop with its correct matrix weight? **Proved.** On colour vectors indexed by oriented links define
$$(B_U f)(e)=U_e\sum_{o(f')=t(e),\ f'\ne\bar e} f(f').$$
A term in its $n$th diagonal power is a closed walk making a permitted transition even across its closing join. If it is the $k$th power of a primitive oriented cycle $c$ of length $d$, it has exactly $d$ distinct rooted representatives and holonomy conjugate to $H_c^k$. With $S_n(U)=\sum_{|c|=n}\tau H_c$,
$$N^{-1}\operatorname{Tr}B_U^n
 =\sum_{d\mid n}d\sum_{|c|=d}\tau(H_c^{\,n/d}).$$
Gauge transformations conjugate each closed holonomy. The coefficient is unchanged. In general $\tau(H^k)$ differs from $(\tau H)^k$. Multiply by $u^n/n$ and sum in the disk of absolute convergence. The matrix identity $-\log\det(I-X)=\sum_{k\ge1}\operatorname{Tr}(X^k)/k$ gives
$$\det(I-uB_U)^{-1}=\prod_c\det(I-u^{|c|}H_c)^{-1}.$$
The normalization by $N$ in cycle sums corresponds to dividing the log of this product by $N$.

## B.2  The unitary Bass determinant

**Question.** Can the large directed-edge determinant be computed on vertices? **Proved.** Let $L_{e,x}=U_e\,1_{t(e)=x}$, $K_{x,f}=1_{o(f)=x}I_N$ and $J_{e,f}=U_e\,1_{f=\bar e}$. Thus $J^2=I$, $B_U=LK-J$, $KL=A_U$ and $KJL=D_V$, the diagonal degree matrix tensored with $I_N$. Each pair of reverse edges contributes $(1-u^2)^N$ to $\det(I+uJ)$.

Factor $I-uB_U=(I+uJ)[I-u(I+uJ)^{-1}LK]$. Transfer the second determinant to vertices using $\det(I-XY)=\det(I-YX)$ and insert $(I+uJ)^{-1}=(I-uJ)/(1-u^2)$. This gives
$$\det(I-uB_U)=(1-u^2)^{N(m-v)}
 \det(I-uA_U+u^2(D_V-I)).$$
The calculation first excludes $u=\pm1$, then extends by the polynomial identity after canceling any removable factors. This also proves the formula for continuous unitary twists, independent of any Gibbs law [4].

## B.3  The finite-graph square-root criterion

**Question.** When can the primitive sum have a square-root bound without an exterior main term? **Proved for a fixed regular graph, $q>1$.** Each adjacency eigenvalue $\lambda$ supplies two roots of $z^2-\lambda z+q=0$. For $|\lambda|\le2\sqrt q$ both roots have modulus $\sqrt q$. For $|\lambda|>2\sqrt q$ precisely one has modulus larger than $\sqrt q$. The other Bass roots $\pm1$ lie inside. Equivalently the spectrum of $\Delta_U=(q+1)I-A_U$ lies in $[q+1-2\sqrt q,q+1+2\sqrt q]$ exactly when there are no exterior roots.

For the reverse counting implication, suppose $S_n=O(q^{n/2})$ for all $n$. The repeated-cycle contribution to $N^{-1}\operatorname{Tr}B_U^n$ is bounded by $\sum_{d\le n/2}Dq^d=O(Dq^{n/2})$ since $|\tau H|\le1$. Hence the series $\sum_{n\ge1}\operatorname{Tr}(B_U^n)u^{n-1}$ is analytic on $|u|<q^{-1/2}$. The finite-dimensional identity $\sum_j z_j/(1-uz_j)$ gives a pole of residue minus the multiplicity at each reciprocal of a nonzero eigenvalue. Distinct eigenvalues cannot cancel this pole. Conversely, absence of exterior roots bounds every power trace by $NDq^{n/2}$, and B.1 gives even $S_n=O(Dq^{n/2}/n)$. If the representation includes known trivial modes, subtract their multiplicity-weighted powers from $nS_n$ before applying the criterion to the remaining spectrum. Keeping the scalar constant mode on an untwisted regular graph gives the familiar $q^n/n$ term.

## B.4  Two different meanings of gap

**Question.** Does a fibre Poincaré lower bound force a lower bound on the covariant graph Laplacian? **Refuted as a general inference.** Fix the same blocked field $W=I$. On a spatial box with an unused edge lying on a cycle, set all other links to the identity and put $\operatorname{diag}(e^{i\theta},e^{-i\theta})$ on that edge. Choose intervals of the same small length $h$, one centred at $0$ and one at $\pi/2$. The reflecting interval generator $-d^2/d\theta^2$ with uniform measure has first nonzero eigenvalue $\pi^2/h^2$ on both.

On the first family the infimum of the covariant Laplacian bottom is zero by continuity at $\theta=0$. On the second it is strictly positive: a null vector must be parallel on every link, hence constant off the chosen edge since its deletion leaves the graph connected. The remaining holonomy has no fixed vector for any angle in that closed interval. Compactness then gives the strict lower bound. Conversely rescaling the interval Dirichlet form changes its gap while leaving the graph spectra for every field unchanged. These examples use an explicitly chosen fibre law. A relationship special to the Wilson law would require a new theorem about that law.

## B.5  Haar links and the large-colour limit

**Experiment and limit.** On each even periodic cube draw independent Haar links for $L=4,6,8,10$ and $N=2,3,6,10$. Record the largest adjacency eigenvalue, its residual, and its position relative to $2\sqrt5$. Bipartite symmetry makes the largest equal to the operator norm. Three draws per cell provide finite samples. The rank/volume table in the appendix counts every draw.

At *fixed* base graph the matrix-valued adjacency is a fixed polynomial with finite matrix coefficients in independent Haar unitaries and their adjoints. Strong asymptotic freeness [5] identifies its limiting norm with its free-Haar realization. In that realization a closed word acting on the identity has a return exactly when its edge word reduces to the identity. On each lifted connected component the resulting labelled graph is the universal covering tree. Its adjacency norm is $2\sqrt q$. One way to see the upper bound is to orient the regular tree toward a chosen end and apply $2ab\le q^{-1/2}a^2+q^{1/2}b^2$ to each parent–child pairing. Truncated radial functions $q^{-d(o,x)/2}$ attain the limit. Passing from Haar $U(N)$ to $SU(N)$ by multiplying all eigenvalues of an individual matrix by the inverse principal $N$th root of its determinant changes that matrix by at most $\pi/N$ in norm and produces Haar $SU(N)$. This proves a $2\sqrt q+\epsilon$ conclusion in probability. The probability of falling strictly below the limiting edge requires a separate edge-fluctuation theorem.

## B.6  The boundary of an open box

**Question.** What replaces the regular quadratic at a boundary? **Proved and tested.** Define $r=\rho(B_0)$ for the scalar operator on the same finite graph and set $R=\sqrt r$. The open cubic graph is bipartite. In the variable $z=1/u$, the diagonal parity blocks are $D_j(z)=\operatorname{diag}_{x\in V_j}(z^2+\deg x-1)\otimes I_N$. If $T$ is the even-to-odd block of $A_U$, the vertex determinant is
$$\det D_1(z)\,\det\!\left(D_0(z)-z^2 T D_1(z)^{-1} T^*\right).$$
Extend the product across apparent poles as a polynomial. For $|z|>R>1$ its zeros, with multiplicity, are the exterior non-backtracking eigenvalues. For the scalar open $3^3$ box, a directed edge switches from one coordinate value to the next; the equitable types can instead be enumerated directly. The included matrix calculation returns $r=\sqrt{10}$ to floating-point precision; the audited finite-matrix certificate in the appendix derives this value algebraically. At three complex values of $u$, both the full determinant and its parity Schur reduction agree to floating-point roundoff.
