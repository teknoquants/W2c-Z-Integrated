# Wilson cycle statistics on cubic lattices and locally tree-like graphs

**Research paper accompanying W2c-Z · Draft of 28 November 2026**

Weak-Coupling Series · GitHub <https://github.com/teknoquants/W2c-Z-Integrated> · DOI <https://doi.org/10.5281/zenodo.24647933>

**Abstract.** We study Wilson-holonomy weights on primitive non-backtracking cycles. First we isolate the exterior eigenvalue measure that supplies the main term of a finite-graph prime-cycle theorem, with a volume-normalized square-root remainder. For the spatial marginal of a finite-coupling Euclidean Wilson law on the cubic lattice, a finite-energy estimate and localized trial functions imply positive spectral mass arbitrarily near the free spectral edge. In a different limit, in which one regular graph family is assigned to each ordinary prime and its rooted neighborhoods converge to a tree, the normalized Wilson log zeta vanishes, uniformly over the link transports on compact subsets of its original disk. A proposed factorization of the regularized Riemann zeta function then forces its nonvanishing correction factor to equal that regularized function. We identify the precise arithmetic implication, test a finite five-prime version, and give a locally checked Lean formalization of the algebraic and limiting steps.

## 1  The two graph limits

A plaquette in a spatial cubic lattice is a short closed path. Its ordered link product measures curvature. A primitive reduced closed path in a graph plays the role of a prime in the graph's Ihara product [4]. This paper examines which information survives counting these paths with Wilson weights. The answer depends on whether a typical vertex continues to lie near short cycles as the volume grows.

Let $U_e\in SU(N)$ be parallel transport from $t(e)$ to $o(e)$, with $U_{\bar e}=U_e^*$. A finite graph has $m$ unoriented links, $D=2m$ orientations and $v$ vertices. The normalized character of a closed holonomy is $\tau H=N^{-1}\operatorname{Tr}H$. Define $S_n=\sum_{|c|=n}\tau H_c$, where primitive oriented cycles are identified under cyclic rotation. For a connection on a $(q+1)$-regular graph, write $A_U$ for the covariant adjacency and
$$(B_U f)(e)=U_e\sum_{o(f')=t(e),\, f'\ne\bar e}f(f').$$
The cubic limit below uses even periodic boxes. The prime-indexed limit uses a family of degree $p+1$ at fixed $p$. The two uses of a large volume give different answers.

## 2  A finite-graph theorem with a square-root remainder

**Theorem 1.** Let $r=\rho(B_0)>1$ for the scalar non-backtracking matrix of a finite graph. For any law of unitary link fields, define $\eta=(ND)^{-1}\mathbb E\sum_{|\gamma|>\sqrt r}\delta_\gamma$, using algebraic multiplicities of $B_U$. Then
$$\left|\frac{\mathbb E S_n}{D}-\frac1n\int z^n\,d\eta(z)\right|
 \le \left(1+\frac r{r-1}\right)\frac{r^{n/2}}n,\qquad n\ge1.$$

**Proof.** The power trace is the rooted closed-walk sum. A primitive cycle of length $d\mid n$ contributes $d$ rooted representatives of its $(n/d)$th power; its normalized weight is $\tau(H_c^{n/d})$. Subtract the exterior power sum from the total trace. The remaining at most $ND$ eigenvalues have modulus at most $\sqrt r$. To pass from the total trace to $nS_n$ remove repeated primitives. Their normalized weights have modulus at most one, and the number of their possible rooted base cycles, summed over $d\le n/2$, is at most $\sum_{d\le n/2}\operatorname{Tr} B_0^d$. Bounding each by $Dr^d$ and summing the geometric series proves the stated constant. Taking conditional expectation given a retained field is allowed without changing the proof.

For regular bipartite graphs put $A_U=\left(\begin{smallmatrix}0&T\\ T^*&0\end{smallmatrix}\right)$. The twisted Bass formula gives $z^2-\lambda z+q=0$ for roots associated with an adjacency eigenvalue $\lambda$. If $t$ is an eigenvalue of $TT^*$, the exterior roots are exactly $\pm(\sqrt t+\sqrt{t-4q})/2$ for $t>4q$, with multiplicities. For the regular cubic lattice the threshold is 20 and the upper endpoint is 36. An independently computable conditional spectral tail of $TT^*$ on that interval would give the exterior main term. Theorem 1 itself gives the identity under the fine law.

A Poincaré lower bound for a generator of fluctuations at fixed retained links addresses a different quantity. If the fibre law has constant $x/c$ in the induced metric, differentiating $\Re\operatorname{Tr}B^n/(Nm)$ gives conditional variance at most $(8x/c)n^2q^{2n-1}/m$. Indeed the derivative has $n$ equal cyclic trace terms. Each forward or reverse diagonal block has Hilbert–Schmidt norm at most $\sqrt{Nq}\,q^{n-1}$. Summing over an orthonormal basis at each link and projecting onto the fibre yields the bound. The exercise specifies the metric and gives an explicit example separating the two gap notions. A $1/64$ free-sector lower bound controls the inverse on centred observables in its own normalization. The distribution of the conditional mean is an additional input.

## 3  Nearly flat patches in the cubic Wilson law

**Theorem 2.** For a stationary spatial marginal of the Euclidean Wilson DLR law at finite $\beta$, the regular cubic adjacency density of states assigns positive mass to $(6-\delta,6]$ for every $\delta>0$. Consequently the limiting per-oriented-link primitive sum has even-length exponential rate 5.

**Proof.** The action of each plaquette, before multiplication by $\beta$, lies in $[0,2]$. On any fixed $m_S$ links the conditional density relative to Haar is bounded below by $\exp(-2\beta P_S)$, with $P_S$ the number of incident Euclidean plaquettes. All links in a chosen patch therefore have a positive, boundary-independent probability of lying within a given radius of identity. With identity links the product of the first Dirichlet sine modes on an $R^3$ cube has adjacency quotient $6\cos(\pi/(R+1))$. First choose $R$ large and then the radius small, so this quotient on the near-identity event exceeds $6-\delta/2$. Place cubes on a grid of spacing $R+1$. Successful cubes provide an orthogonal trial subspace with no interaction across supports. Min–max and expectation give a positive lower bound on the normalized eigenvalue count above $6-\delta$. Polynomial test functions, or continuous approximants to a threshold with slack, pass the bound to the limiting density of states.

Bipartiteness reflects the upper edge to the lower one. The outer Bass root tends to $5$ as $\lambda\uparrow6$. On even powers both signs contribute positively. Thus any fixed interval near $5$ with positive mass gives an exponential lower bound on the corresponding exterior moment. Theorem 1 has exponentially smaller error there. An upper bound follows from $\|B_U\|\le5$ and the scalar walk count. Taking the volume limit first and then successive even roots proves the rate.

The same finite-energy calculation yields $\log\nu_\Delta([0,\lambda])\ge-C_{\beta,N}\lambda^{-3/2}(1+|\log\lambda|)$ for small $\lambda$. Take a cube of side of order $\lambda^{-1/2}$ and require internal link tolerance of order $\sqrt\lambda$. The energy of the sine vector is the sum of a boundary kinetic term of order $R^{-2}$ and a term quadratic in the link tolerance. A matched Lifshitz asymptotic is open. This cubic result places no positive-density cycle requirement on the tree construction below.

## 4  Vanishing of the normalized prime-indexed factors

**Theorem 3.** Fix an ordinary prime $p$. Let $G_k$ be $(p+1)$-regular and assume the proportion $b_{n,k}$ of vertices whose radius-$n$ neighborhood contains a cycle tends to zero for every fixed $n$. For arbitrary unitary transports and any probability law,
$$\left|\frac{\mathbb E\operatorname{Tr}B_k^n}{ND_k}\right|\le p^n b_{n,k}.$$
In particular the limiting normalized log determinant, with the inverse-determinant sign, is zero on $|u|<1/p$.

**Proof.** In a tree neighborhood no cyclically reduced positive-length closed walk exists. Its normalized trace contribution is zero. Each other oriented origin has at most $p^n$ permitted words, of individual normalized trace modulus at most one. Regularity converts the vertex proportion into the oriented-link proportion. For $|u|\le r<1/p$, the normalized logarithmic series is dominated by $\sum_{n\ge1}(pr)^n/n$. A finite-prefix and tail argument gives compact-uniform convergence to zero. This estimate is independent of the law and its coupling.

**Corollary 4.** Put $R(s)=(s-1)\zeta(s)$, continued with $R(1)=1$. Suppose $R=H\exp(\sum_p w_p\mathcal L_p(p^{-s}))$ for $\Re s>1$, with the $\mathcal L_p$ of Theorem 3 and finite individual weights. If $H$ is holomorphic and nowhere zero on $\Re s>1/2$, then $R$ has no zeros there. Conversely, if $R$ has no zeros there, the choice $H=R$ supplies this factorization.

**Proof.** Every local summand is zero in the defining half-plane. Thus $R=H$ there and, by analytic identity, on the larger half-plane. The converse uses the same vanishing. The functional equation makes the right-half-plane exclusion equivalent to arithmetic RH. Hence a proof of this factorization with a nonvanishing correction would already supply the missing exclusion. Independently fixing the correction places an additional constraint on the model [7].

The logarithmic derivative makes the obstruction visible at the coefficient level. The coefficients multiplying $w_p\log p$ at $p^n$ are those of Theorem 3 and hence all vanish. Formally and analytically on the defining domain one has $-L'=-\zeta'/\zeta-1/(s-1)+H'/H$. The regularizing pole subtraction corresponds to the continuous cumulative term $x-1$. A Wilson counting function with these zero coefficients cannot have a linear main term and a sublinear error.

## 5  Arithmetic and numerical checks

For any $w(x)=O(\sqrt x)$, the assertions $\psi(x)-(x+w(x))=O_\epsilon(x^{1/2+\epsilon})$ and $\psi(x)-x=O_\epsilon(x^{1/2+\epsilon})$ are equivalent by addition or subtraction of $w$. Holding for every positive $\epsilon$ is the classical arithmetic criterion [7]. A function constant on each interval $[q^k,q^{k+1})$ has an even simpler obstruction. At $q^k$ and $tq^k$ with $1<t<q$, its maximum error against $\psi$ is at least $(t-1)q^k/2+o(q^k)$ by the prime number theorem.

We simulated the Euclidean Wilson action on 36 periodic parameter/start cells and retained one spatial time slice per chain. Independent Haar edge tests used 48 fields. Separate exact samples on disjoint-face Wilson graphs used five primes, two ranks and six graphs per cell. With $H=1$ fixed before fitting nonnegative weights at six real arguments, the held-out $s=4$ predictions are near zero at both ranks while the arithmetic target is $1.177722$. This finite test is consistent with the poor extrapolation of this particular fit. Theorem 3 holds for all twists regardless of how a finite fit behaves.

![Finite five-prime comparison with the correction factor fixed in advance. The dashed curve is the arithmetic target.](figures/prime_fit.png)

Independent arithmetic computations locate 10,000 positive critical-line sign changes, cross-check selected ordinates and zero counts using mpmath, and sieve $\psi$ through $10^8$. The local Lean kernel verifies 17 theorems, including the correction equivalence for the actual Chebyshev function and conditional zero exclusion for the actual zeta function. The numerical slice fits do not establish infinite-volume rates or equilibration. The written graph arguments and assumptions of each declaration are indexed in the accompanying exercise.

## 6  What a different construction must supply

A surviving prime-indexed statistic would need a normalization with a demonstrably nonzero local limit or an identified subleading term. It must prescribe the arithmetic correction independently, account for all prime powers with their weights, and give analytic estimates strong enough to invert the transform. An unnormalized cycle count, a limit retaining a positive density of the relevant finite cycles, or an identified Hecke eigenvalue changes the question in a concrete way. None of those objects is computed by the vanishing per-link limit.

**Reproducibility.** The companion archive contains the exercise, linked target index, numerical source and raw records, full Lean project, stand-alone check packet, local kernel transcript, fixtures and checksums. The author-run hosted transcript is pending. GitHub <https://github.com/teknoquants/W2c-Z-Integrated> · DOI <https://doi.org/10.5281/zenodo.24647933>.
