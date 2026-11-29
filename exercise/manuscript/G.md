# G  A prime-indexed embedding and its obstruction

Give the ordinary prime $p$ a graph of degree $p+1$. This inserts the right frequency $\log p$. The decisive question is whether the observable multiplying that frequency still carries a nonzero signal after the graph is made large.

## G.1  The normalized local factor on a tree limit

**Theorem.** Fix a prime $p$. Let the finite $(p+1)$-regular graphs $G_{p,k}$ converge locally, at a uniformly chosen root, to the $(p+1)$-regular tree. Give their links arbitrary unitary transports of fixed rank $N$ and any probability laws. Write $D_k$ for the number of oriented links. Then for each $n\ge1$,
$$\lim_{k\to\infty}\frac{\mathbb E\operatorname{Tr}(B_{p,k}^{\,n})}{ND_k}=0.$$
The corresponding normalized log zetas converge to zero locally uniformly on $|u|<1/p$. The conclusion is uniform in the finite-graph law at every fixed $p,n$.

**Proof.** Let $b_{n,k}$ be the fraction of vertices whose radius-$n$ ball contains a cycle. At an oriented edge based at a good vertex, no length-$n$ cyclically non-backtracking walk can close. One that did would lie entirely inside a tree ball. At any remaining edge there are at most $p^n$ candidate words and each has normalized trace of modulus at most one. Regularity makes the bad fraction of oriented origins equal to $b_{n,k}$. Thus the normalized trace has modulus at most $p^n b_{n,k}$ for every field. Local convergence means $b_{n,k}\to0$. The same bound applies to the expectation. For $|u|\le r<1/p$, the log coefficients times $u^n$ are dominated by $(pr)^n/n$. Sum first over a finite prefix, take the graph limit, and then take the tail to zero. This proves the theorem without exchanging an uncontrolled prime sum and a volume limit [11].

In the multiplicative formulation of Postulate Z write $R(s)=(s-1)\zeta(s)$ with its removable value $R(1)=1$. A candidate construction takes gauge-independent-of-zeta weights $w_p$ and
$$R(s)=H(s)\exp L(s),\qquad
L(s)=\sum_p w_p\,\mathcal L_p(p^{-s})\quad(\Re s>1),$$
where each $\mathcal L_p$ is precisely the preceding per-link local limit. Require $H$ holomorphic and nowhere zero on $\Re s>1/2$. The theorem gives $L(s)=0$ on $\Re s>1$ for any finite individual weights. Hence $H=R$ there, and on the entire half-plane by the identity theorem. Conversely, if $R$ has no zeros on the half-plane, choosing $H=R$ yields the factorization with every local factor equal to one. Thus *existence* of an otherwise unrestricted such $H$ is equivalent to the usual right-half-plane zero exclusion. The functional equation relates this to classical RH. Prescribing $H$ independently imposes the still stronger requirement that it equal this specific $R$.

## G.2  Spectral and single-lattice variants

**Question.** Can either variant bypass G.1? **Obstructions with stated scope.** A spectral version Z′ seeking the arithmetic zero ordinates as singularities of the limiting normalized tree log has an identically zero germ. Every continuation of that germ is zero on its connected domain. The germ supplies no such singularities. The tree can have a rich *adjacency* spectral measure. Cancellations between Bass factors explain how it coexists with vanishing non-backtracking moments.

For a one-degree version Z″, the Wilson factor is periodic in $\Im s$ on its domain. D.5 rules out a direct identity with a Dirichlet series containing the other prime frequencies. Periodicity alone cannot rule out a product with an arbitrary nonperiodic $H$. For the full-support infinite cubic law there is a sharper obstruction when $H$ is required to be regular and nonvanishing through $s=1$. D.3 gives a singularity of $\mathcal L(q^{-s})$ there, while $R(1)=1$. The quotient $R/H$ would have a local analytic logarithm, forcing the continued Wilson log to be regular there. This contradiction is specific to the full cubic observable and the stated domain for $H$.

## G.3  What continuation would follow from an embedding

**Question.** Under Postulate Z and RH, what can be continued? **Conditional and exact.** The right half-plane $\Re s>1/2$ is simply connected. A holomorphic nonvanishing $R/H$ has a holomorphic logarithm there. Fix its branch to match the defining logarithm on $\Re s>1$. It gives continuation of the *sum* $L$. A continuation of a function does not establish normal convergence of its original prime series on an enlarged domain. For G.1 itself each term vanishes on the original domain, and uniqueness makes the continuation identically zero. A version based on different local observables would need its own convergence estimates.

## G.4  The prime-power coefficients and the missing main term

**Question.** Differentiate the proposed identity. Which arithmetic main term would its cycle side actually have? **Proved on the domain of the identity.** Write $a_{p,n}=\lim_k(ND_k)^{-1}\mathbb E\operatorname{Tr}B_{p,k}^n$. Wherever the series and its derivative converge normally,
$$-L'(s)=\sum_{p,n}w_p(\log p)a_{p,n}p^{-ns}
 =-\frac{\zeta'}{\zeta}(s)-\frac1{s-1}+\frac{H'}H(s).$$
The associated cumulative Wilson statistic is $\Psi_W(x)=\sum_{p^n\le x}w_p(\log p)a_{p,n}$. In the tree construction every coefficient is zero. On the arithmetic side $-\zeta'/\zeta$ is the Mellin–Stieltjes transform of $d\psi$, and $1/(s-1)=\int_1^\infty y^{-s}dy$ is the transform of the continuous mass with cumulative function $x-1$. Thus regularization already subtracts the usual linear main term. At $H=R$ the right side is identically zero, as it must be. A proposed $\Psi_W(x)=x+O_\epsilon(x^{1/2+\epsilon})$ for this normalization is false, for example with $\epsilon=1/4$. Any explicit formula for another model must track the poles and growth of its prescribed $H'/H$ before drawing a counting conclusion.

## G.5  Rare regions on two different graph limits

**Question.** Does C.4 force nonzero prime-indexed local factors? **Refuted for the given limit.** C.4 packs Euclidean cubic patches of positive density with small boundary relative to their volume. Regular trees of degree at least three have a boundary of order their volume for finite connected sets. More directly, G.1 bounds every fixed cycle coefficient by the density of bad balls, regardless of the probability assigned to nearly identity transports. Thus even a law concentrated entirely at the identity has zero limiting normalized local log on a tree exhaustion. The cubic rare-region estimate remains a statement about the Euclidean cubic IDS.

## G.6  A reverse implication and a research question

**Exercise.** Separate an abstract sufficient condition for zero exclusion from a construction of that condition. **Conditional lemma.** If independent gauge data give a holomorphic $L$ and a nowhere-zero holomorphic $H$ on $\Re s>1/2$, and their product $H e^L$ agrees with $R$ on $\Re s>1$, the identity theorem gives $R=He^L$ throughout the half-plane. Both factors have no zeros there. This proves the implication once its hypotheses have been obtained. For G.1 the first factor becomes $R$ itself, so proving its required nonvanishing is precisely the missing arithmetic work.

A revised problem can retain an *unnormalized* finite-cycle trace, a centred subleading order in volume, a limit with a positive density of the desired cycles, or a specified Hecke eigenvalue. To make one of these a theorem one must prescribe the normalization before seeing zeta data, construct a nonzero contribution for at least one $p$ and one $n$, and identify the arithmetic coefficients, auxiliary factor and analytic bounds independently. These conditions specify what a proposed estimate $E_Z$ would need to control. There is no independent reverse deduction for the normalized tree observable as posed.

## G.7  A five-prime finite experiment

**Experiment.** Use $p=2,3,5,7,11$ and both $SU(2)$ and $SU(3)$. **Numerical, finite graph model.** For each cell generate six simple regular bipartite graphs on 64 vertices by degree-preserving switches from a circulant graph. Declare a deterministic maximal edge-disjoint selection of squares to be the faces. This explicit choice makes a Wilson action well-defined on these noncubic graphs. At $\beta=1$, draw three links of each chosen face independently Haar and its holonomy by rejection from Haar with density proportional to $\exp(\beta\Re\tau H)$. Solve for the fourth link and leave unused links Haar. Edge-disjointness and Haar invariance make this sampling exact for the face law on each given graph. The finite graph generator itself is a specified sampling procedure without an assumption of uniformity over all graphs.

Evaluate D.1 by the vertex determinant at nine real $s$ values. Fix $H=1$ in advance. Fit nonnegative prime weights on six values $1.4\le s\le2.4$ and retain the other three as a test set. The target is $\log((s-1)\zeta(s))$. The appendix prints the held-out errors for each rank; the CSVs include each individual local value and every weight. This tests a fixed finite ansatz. Choosing $H$ after the fit would make the comparison unidentifiable. The tree-limit theorem remains an exact result, even if an alternative finite fit happens to be excellent.

## G.8  Formal status of the embedding

**Exercise.** Encode Postulate Z as data that must be supplied by its caller. **Verified formal core.** In the Lean development, `PostulateZ` contains the function $H$, its differentiability, its nonvanishing and its factorization on a specified domain. `treeTraceLimit` proves the limit from the counting bound and convergence of the bad-ball fractions. `canonicalEmbeddingIff` proves the equivalence between a collapsed factorization and nonvanishing of the regularized function, with regularized holomorphy explicit as a premise. `actualZetaExclusion` derives zero exclusion for Mathlib's actual Riemann zeta under the collapsed postulate. The function at the removable point is defined separately in Lean.

The combinatorial counting argument for the bad-ball bound and the analytic identity theorem application taking equality from $\Re s>1$ to the larger half-plane are the written steps of G.1. The Lean structure records the product identity on its supplied domain. No instance of that structure for the arithmetic half-plane is asserted unconditionally. The exact declarations, premises and local axiom transcript accompany the release.
