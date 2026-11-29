# A  The probability law of the gauge field

A retained link is the product of two consecutive fine links. Knowing the product leaves many assignments of the fine links possible. This unit specifies a probability distribution on those assignments and gives a lower bound on the chance of seeing a nearly flat patch.

## A.1  The Wilson law and a time slice

**Question.** Which probability measure gives greater weight to a flat elementary square? How does it give a conditional distribution after blocking? **Proved with the following time convention.** For each elementary square $p$, let $U_p$ be the ordered boundary product and $s_p=1-\Re\tau U_p$. Then $0\le s_p\le2$ and a flat square has $s_p=0$. At $\beta=2N/g^2$ the density relative to independent normalized Haar measures is
$$Z_\Lambda^{-1}\exp\!\left(-\beta\sum_{p\subset\Lambda}s_p\right).$$
The minus sign is essential. It gives a ratio $e^{-\beta a}$ when the action increases by $\beta a$. With fixed outside links include every plaquette meeting the updated links. This defines the finite-volume specification.

At fixed spatial volume a reflection-positive Wilson transfer matrix $T$ has a positive leading vacuum vector on the physical subspace [1]. For periodic Euclidean time of length $t$, a multiplication observable $F$ has expectation $\operatorname{Tr}(FT^t)/\operatorname{Tr}(T^t)$. An isolated simple largest eigenvalue gives the large-$t$ limit $\langle\psi,F\psi\rangle/\|\psi\|^2$ by spectral decomposition. Thus a spatial slice has density $|\psi|^2$. At finite isotropic time spacing this vector belongs to the Wilson transfer matrix. Identifying it with the vacuum of the Kogut–Susskind Hamiltonian requires the Hamiltonian, anisotropic continuous-time limit [2].

On each designated path put $(U_1,U_2)=(V,V^{-1}W)$. Haar invariance gives $dU_1dU_2=dVdW$. Include unused fine links in $Y$. If the slice density is the continuous positive function $f$, the canonical conditional expectation at *each* $W$ is the integral of $Ff$ over $(V,Y)$ divided by the integral of $f$ there. This choice fixes versions on coarse fields of marginal probability zero.

## A.2  Infinite-volume states

**Question.** Does a Wilson law exist on the infinite lattice at each finite $\beta$? **Proved.** The link set is countable and $SU(N)$ is compact metrizable. Laws of periodic fields extended to the infinite lattice have weakly convergent subsequences. For a fixed finite link set $S$, the Wilson conditional integral $\gamma_S F$ of a continuous cylinder function is continuous in its finitely many exterior links. Its denominator is positive. For sufficiently large tori the local resampling identity holds, including after multiplying by any exterior cylinder function. Pass both sides to the limit. A monotone-class argument gives the Dobrushin–Lanford–Ruelle (DLR) conditional identity.

Translations preserve a periodic starting ensemble, hence each limit is stationary. Translation ergodic decomposition gives stationary ergodic components satisfying the same local identities almost surely: exterior approximations of invariant events can be translated away from a fixed region. The conclusions allowing arbitrary coupling use only stationarity and the DLR bounds. Uniqueness at all couplings is an additional problem.

## A.3  Positive probability for a nearly flat patch

**Question.** Can an arbitrary exterior field forbid a finite near-identity configuration? **Proved.** For $m_S$ specified links let $P_S$ count the plaquettes that meet at least one of them. The unnormalized conditional density on these links lies in $[e^{-2\beta P_S},1]$. After normalization it is bounded below by $e^{-2\beta P_S}$. For the Hilbert–Schmidt ball of radius $r$ about the identity, write $b_N(r)$ for its Haar probability. Uniformly in the exterior,
$$\Pr(\|I-U_e\|_{\mathrm{HS}}<r\ \text{for every }e\in S\mid S^c)
\ \ge\ e^{-2\beta P_S}b_N(r)^{m_S}.$$
One explicit bound is $b_N(r)\ge(1+4\sqrt N/r)^{-2N^2}$. Indeed choose a maximal $r/2$-separated set in the group. Balls of radius $r/4$ about its centres are disjoint in the ambient Euclidean space of real dimension $2N^2$ and fit in a ball of radius $\sqrt N+r/4$. Its $r/2$-balls cover the group. Translation invariance then bounds the Haar probability of the larger open $r$-ball from below. A telescoping product of four unitary matrices shows that link tolerance $r<\epsilon/4$ gives plaquette tolerance $\epsilon$. For the spatial marginal of the finite-$\beta$ Euclidean law, include space-time plaquettes incident to the specified spatial links in $P_S$. Conditioning further on an arbitrary fixed coarse product can exclude a patch and requires a separate estimate.

## A.4  A quantitative strong-coupling interval

**Question.** Give a coupling for which changing a distant boundary barely changes a local observable. **Proved with a conservative threshold.** If changing exterior link $f$ affects $k_{ef}$ plaquettes at link $e$, the difference of the two local log weights has oscillation at most $4\beta k_{ef}$. Along the exponential interpolation between the two conditional laws, the derivative of an event probability is its covariance with this difference. Its absolute value is at most that oscillation. Thus the single-site total variation influence is at most $4\beta k_{ef}$. Each link belongs to $2(d-1)$ plaquettes and sees three other links per plaquette. The row sum of the influence matrix is at most $a=24(d-1)\beta$.

When $a<1$, the Dobrushin comparison theorem [3] bounds boundary influence between supports at link-graph distance $\ell$ by the corresponding entries of $\sum_{j\ge\ell}C^j$. Row sums are at most $a^\ell/(1-a)$. Multiplying by the sum of single-link oscillations of a local observable gives exponential decay. Sending the boundary to infinity proves uniqueness. Conditioning on a distant local observable, or applying the covariance form of the comparison theorem, gives exponential clustering. In four dimensions this proof allows $\beta<1/72$. The first simulated coupling, $0.01$, is inside it.

## A.5  A reproducible Wilson sampler

**Experiment.** Simulate $SU(2)$ and $SU(3)$ on periodic $8^4,12^4,16^4$ boxes. **Numerical.** At each direction and parity, update one checkerboard at a time from the oriented staples. For $SU(2)$ the conditional on the unit quaternion is proportional to $\exp(k\,a\cdot r)$ on $S^3$. The sampler draws its axial coordinate by beta rejection and its perpendicular direction uniformly. For $SU(3)$ it cycles through the three embedded coordinate $SU(2)$ subgroups. Each such conditional update preserves the target; together the subgroups generate $SU(3)$. A microcanonical reflection of the identity quaternion about the staple direction supplies one over-relaxation pass. The local conditional is evaluated afresh for each subgroup.

Each parameter pair has a hot Haar start and a cold identity start. Record every plaquette mean, a positive-lag estimate of the integrated autocorrelation time, its implied within-chain standard error, the seed and the last spatial slice. The appendix gives hot–cold discrepancies. Persistent separation makes a pooled equilibrium error bar unjustified. The saved four-dimensional finite-time simulation supplies finite-volume evidence for the stated Euclidean action.

## A.6  The integrated density of states

**Question.** Which spectral measure has an unambiguous infinite-volume normalization? **Proved on regular cubic exhaustions.** For the self-adjoint covariant adjacency $A_U$, $\|A_U\|\le6$. A polynomial of degree $k$ has diagonal trace determined within distance $k$ of a vertex. In a stationary ergodic field, the spatial average converges by the ergodic theorem to $\mathbb E\,\tau[P(A_U)_{00}]$. Boundary sites have vanishing density. Polynomials are dense on $[-6,6]$, so these limits determine a probability measure $\nu_A$. An ensemble expectation uses the corresponding mixture over ergodic components. The Laplacian IDS is the pushforward by $\lambda\mapsto6-\lambda$.

For the regular periodic approximants, the two roots of the Bass quadratic at each adjacency eigenvalue, with the known $\pm1$ atoms, give the limiting eigenvalue measure of $B_U$ by continuous symmetric root sums. On irregular open approximants polynomial traces of $B_U$ still have local limits. Complex moments alone do not identify a general planar measure. A claim about its full distribution on such approximants requires control of logarithmic potentials or small singular values.
