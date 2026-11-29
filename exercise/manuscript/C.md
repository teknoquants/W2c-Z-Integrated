# C  The mean and the fluctuations of Wilson cycles

Here a single rare patch matters. Even if most of a large lattice is disordered, a nearly flat patch permits a vector with very low covariant energy. The average number of loops remembers such patches.

## C.1  A Landau estimate with its exterior main term

**Question.** Which part of the Wilson spectrum can grow faster than the square-root scale? **Proved.** On a regular box put $r=q$; on an irregular finite box with $r=\rho(B_0)>1$ use the same argument. Let $R=\sqrt r$ and $\mu$ be any law, including a canonical law conditional on a retained field. Define
$$\eta=\frac1{ND}\,\mathbb E_\mu\sum_{|\gamma|>R}\delta_\gamma,\qquad
M_n=\frac1n\int z^n\,d\eta(z).$$
Eigenvalues are counted with algebraic multiplicity. At most $ND$ terms lie in the complementary disk, each bounded by $R^n$ in absolute value. B.1 bounds the repeated primitives by $\sum_{d\le n/2}\operatorname{Tr}B_0^d$: their normalized holonomies have modulus at most one and each is counted among the scalar rooted cycles. Since $|\operatorname{Tr}B_0^d|\le Dr^d$, summing the geometric series yields
$$\left|\frac{\mathbb E_\mu S_n}{D}-M_n\right|
 \le \left(1+\frac r{r-1}\right)\frac{r^{n/2}}n.$$
For open rectangular three-dimensional boxes with all sides at least two vertices, each directed edge has at least two permitted successors, hence $r\ge2$ and the displayed prefactor is at most three. This theorem identifies an exact main term for a given measure. Predicting $\eta$ from retained variables by an independent coarse model remains an inverse problem. Defining $\eta$ by the fine spectrum alone does not solve it.

## C.2  A two-link expression on an even torus

**Question.** Which measurement on two-link paths determines the exterior spectrum? **Proved.** Write $A_U$ in even–odd blocks with off-diagonal $T$. Then $C=TT^*$ sums the transports along every two-step path between even vertices. A nonzero eigenvalue $t$ of $C$ gives a pair $\lambda=\pm\sqrt t$ of adjacency eigenvalues. The Bass relation puts one root outside the circle for each sign exactly when $t>4q$. Specifically they are $\pm b_q(t)$ with
$$b_q(t)=\frac{\sqrt t+\sqrt{t-4q}}2.$$
With multiplicities, $\eta$ is the sum of these two pushforwards of $(ND)^{-1}\mathbb E_\mu\sum_{t>4q}\delta_t$. The maximum $t=(q+1)^2$ must be included if it has an atom. For $q=5$ the window is $20<t\le36$. The conditional tail $\mathbb E_\mu\operatorname{Tr}\mathbf{1}_{(s,\infty)}(C)$, $20<s<36$, with its endpoint limit, determines it. Turning paths through opposite plaquette corners involve transports not fixed by the straight coarse links. Bipartiteness makes all odd cycle sums zero.

## C.3  The energy of a nearly flat cube

**Question.** How flat, and how large, must a patch be to produce a low-energy state? **Proved.** Use $R^3$ sites and functions continued by zero outside. With identity links the top Dirichlet adjacency eigenvector is the product of the three first sine modes. Its eigenvalue is $6\cos(\pi/(R+1))$, already larger than $2\sqrt5$ at $R=4$. The Dirichlet Laplacian energy is $6[1-\cos(\pi/(R+1))]\le3\pi^2/(R+1)^2$.

Suppose each internal plaquette is within $\epsilon$ of $I$ in operator norm. Gauge-fix along ordered coordinate paths from a corner. Comparing a path extended by one link with the ordered path to its endpoint uses at most $2(R-1)$ adjacent interchanges. Each introduces a conjugate of one plaquette and costs at most $\epsilon$ by telescoping and unitarity. Internal gauge-fixed links are thus within $\delta=2R\epsilon$ of $I$. For the sine test vector times a fixed unit colour, the edge energy is bounded by twice the scalar difference squared plus $2\delta^2$ times the squared value at the destination. The crossing edges involve a zero endpoint and contribute their scalar boundary energy. Summing the three positive directions gives the upper bound
$$\lambda_{\min}(\Delta_U)\le 6\pi^2/(R+1)^2+6(2R\epsilon)^2.$$
Choosing $R=\lceil\epsilon^{-1/2}\rceil$ gives $O(\epsilon)$ when the box contains that cube. Taking the square in the energy estimate is what gives this power. The formula with both terms also covers a prescribed smaller patch.

## C.4  Rare patches force spectral mass near the edge

**Question.** Can the thermodynamic exterior main term disappear for the full-support cubic Wilson law? **Proved at each finite Euclidean coupling.** For any $\delta>0$ choose $R$ so that the free sine vector has adjacency quotient above $6-\delta/2$. Requiring its internal links sufficiently near identity raises the Dirichlet energy by at most $\delta/2$. A.3 supplies a strictly positive probability $\pi_{R,\delta}$, independent of box size and exterior. Place patches on an $(R+1)$-spaced grid. Their test vectors have disjoint supports with no edges between them. The span of the vectors on all successful patches therefore has Rayleigh quotient at least $6-\delta$. Min–max and averaging give, with a harmless smaller tolerance to avoid endpoint atoms,
$$\nu_A((6-\delta,6])\ \ge\ \pi_{R,\delta/2}/[N(R+1)^3]>0.$$
No independence between patches is used. By symmetry there is corresponding mass near $-6$. B.2 and C.2 then put exterior mass arbitrarily near $q$ and $-q$. Let $\overline S_n$ be the infinite-volume expectation of $S_n/D$, obtained at each fixed $n$ by local traces or direct enumeration. For even lengths C.1 gives a positive moment main term and a smaller exponential remainder. Any interval of positive mass near $q$ bounds the $2k$th root from below by its left endpoint in the limit; all roots have modulus at most $q$. Consequently $\lim_{k\to\infty}|\overline S_{2k}|^{1/(2k)}=q$. Uniform conditional variance control can coexist with this large mean.

## C.5  The proposed Lifshitz tail

**Question.** Does the small-energy IDS obey $\log \nu_\Delta([0,\lambda])\asymp-\lambda^{-3/2}$? **Open for the stated Wilson law.** Here is a one-sided estimate. Choose $R$ of order $\lambda^{-1/2}$ and directly ask that internal links be within a sufficiently small constant times $\sqrt\lambda$ of identity. The C.3 quadratic estimate, now with that link tolerance, puts a test eigenvalue below $\lambda$. A.3 costs at most $C_{\beta,N}R^3(1+|\log\lambda|)$ in negative log probability. C.4 gives
$$\log\nu_\Delta([0,\lambda])\ \ge\
 -C_{\beta,N}\lambda^{-3/2}(1+|\log\lambda|)$$
for sufficiently small positive $\lambda$. A matching upper bound would require a converse statement about how a low-energy vector constrains a random gauge field, with probabilities at the same scale. The measured twelve lowest modes per saved slice give finite, left-censored tail data. The exploratory slope fits in the appendix report their sensitivity to rank and starting state.

## C.6  Conditional Poincaré control of a rooted trace

**Question.** What does an eliminated-sector inequality actually bound? **Conditional.** Write $F_n=\Re\operatorname{Tr}B_U^n/(Nm)$ with *undirected* link normalization, and assume $\operatorname{Var}(F\mid W)\le(x/c)\mathbb E[\|\nabla_{\mathrm{fibre}}F\|^2\mid W]$ in the induced product metric $h(X,Y)=-\operatorname{Tr}(XY)/2$. Put $B=MS$, where $M$ is diagonal unitary and $S$ is the scalar successor matrix tensored with $I_N$. The row and column sums give $\|B\|\le q$. A single block row of $S$ has norm $\sqrt q$. Hence a diagonal block of $B^n$ has Hilbert–Schmidt norm at most $\sqrt{Nq}\,q^{n-1}$.

Differentiate the trace, moving the differentiated factor to the front cyclically. Varying one undirected link differentiates the forward diagonal multiplier and its inverse in the reverse orientation. In an $h$-orthonormal basis the squared norm of $X\mapsto\Re\operatorname{Tr}(XC)$ is at most $2\|C\|_{\mathrm{HS}}^2$ by orthogonal projection. Conjugating the reverse block preserves its norm. Squaring the sum of the two contributions, multiplying by $n^2$, dividing by $(Nm)^2$, and summing over the $m$ links bounds the ambient gradient squared by $8n^2q^{2n-1}/(Nm)$. Orthogonal projection onto the fibre can only decrease it. In particular
$$\operatorname{Var}(F_n\mid W)\le\frac{8x}{c}\frac{n^2q^{2n-1}}m.$$
A metric or generator rescaling changes $c$. This application requires the inequality on the interacting law under discussion. A free Gaussian certificate alone supplies no such premise.

## C.7  Length windows and a pinned-fibre test

**Exercise.** Find a growing length range in which one field represents its conditional mean. **Conditional and numerical.** Chebyshev's inequality bounds the failure probability at tolerance $t$ by the C.6 right side divided by $t^2$. For fixed $x/c$, taking $n\le(1/2-\alpha)\log_q m$ makes the absolute deviation tend to zero in probability for every fixed $\alpha>0$. For error measured in units of $q^{n/2}$, the corresponding sufficient range is $n\le(1-\alpha)\log_q m$. Integer floors do not change either conclusion.

The independent conditional benchmark sets $\beta=0$ and $W=I$ on designated two-link paths. Sample a Haar midpoint and take its inverse as the second link, leaving unused links independent Haar. At $n=4$ enumerate both orientations of every plaquette and, on the $L=4$ torus only, each straight winding cycle. The data include 40 independent draws in each of six cells. This tests the finite statistic and its normalization. The interacting value of $c$ remains a hypothesis.

At $L=4$ a straight winding cycle has identity transport whenever its two transverse coordinates are even. There are $3L^2/4$ such cycles, each with eight rooted oriented representatives. Dividing by $3L^3$ gives a deterministic contribution $2/L=1/2$ at this size. This explains the conspicuous shift in the first row of the pinned table.
