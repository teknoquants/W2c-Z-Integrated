# D  The analytic Wilson zeta function

Cycle lengths are the coefficients of a complex power series. A radius of convergence measures their exponential growth. This lets us ask a graph version of the Riemann-hypothesis question directly.

## D.1  The quenched log zeta

**Question.** In which order do we take logarithms and expectations? **Definition and proof of convergence.** In finite volume define $\mathcal L_G(u)=-(ND)^{-1}\mathbb E\log\det(I-uB_U)$, using the analytic branch with value zero at the origin. Its Taylor coefficients are the averaged power traces $\mathbb E\operatorname{Tr}B_U^n/(NDn)$. Their absolute values are bounded by $q^n/n$ on a regular graph by walk counting. Thus the series converges normally on every compact subset of $|u|<1/q$. A.6 permits termwise passage to the regular cubic thermodynamic limit there. Exponentiating gives a normalized zeta when a multiplicative object is desired. Averaging the determinant itself gives a different object because logarithms are nonlinear.

## D.2  Resolvents and continuation

**Question.** What additional information permits analytic continuation? **Proved on the resolvent domain.** If $\sigma$ is the full limiting edge-colour eigenvalue measure on regular tori, then
$$\mathcal L'(u)=\int\frac{z}{1-uz}\,d\sigma(z).$$
The integrand and its derivatives are uniformly bounded on compact sets separated from the reciprocals of the nonzero support. It gives a single-valued analytic continuation of the derivative to that complement. Along paths one can integrate it from zero. A global logarithm on a multiply connected domain also requires vanishing periods. This argument gives a guaranteed domain and does not identify every support point as a singularity of every continued branch.

## D.3  Testing the graph Riemann hypothesis

**Question.** Does the full-support cubic Wilson law admit a holomorphic log zeta throughout $|u|<1/\sqrt5$? **Refuted at finite Euclidean coupling.** Split the spectral integral into the closed square-root disk and its exterior. The interior log series is analytic on $|u|<1/\sqrt q$. Exterior roots are real on regular cubic tori and come in opposite pairs. Their odd moments vanish and their even moments are nonnegative. C.4 gives positive mass arbitrarily near $q$, so the exterior series has radius exactly $1/q$. Pringsheim's theorem for power series with nonnegative real coefficients gives a singularity at the positive real point $1/q$ [6]. An analytic interior summand cannot remove it. The same obstruction applies if finitely many scalar trivial modes of vanishing per-link weight are deleted. For a single regular finite graph the appropriate mode-subtracted pole criterion is exactly B.3.

## D.4  Reciprocity on a regular graph

**Question.** Is there any genuine functional symmetry here? **Proved.** Let $P_U(u)=\det(I-uA_U+qu^2I)$. Factor $qu^2$ out of every vertex-colour row to obtain
$$P_U(u)=(qu^2)^{Nv}P_U(1/(qu)).$$
For $u\ne0$, $P_U(u)/(\sqrt q\,u)^{Nv}$ is invariant under the involution. B.2 tells exactly which further factor $(1-u^2)^{N(m-v)}$ the full determinant carries. Under $u=q^{-s}$ the involution is $s\mapsto1-s$. Finite normalized log identities hold on compatible branches, up to branch constants. Passing to a limiting identity requires a common domain of analytic continuation or an equality of real logarithmic potentials there. Variable boundary degrees obstruct this scalar factorization on an open graph.

## D.5  A frequency test

**Question.** Which frequencies can be seen at a single degree $q+1$? **Proved.** The value of $q^{-s}$ repeats after $2\pi i/\log q$. A power series in $q^{-s}$ uses only $n\log q$ as frequencies. Ordinary primes contribute $\log p$ and their integer multiples in $-\zeta'/\zeta$. If $q$ and $p$ are distinct primes, equality $n\log q=k\log p$ contradicts unique factorization. By uniqueness of absolutely convergent Dirichlet series, a one-grid series cannot reproduce these missing nonzero coefficients on $\Re s>1$. This test applies to a one-grid observable by itself. An unrestricted nonperiodic auxiliary factor can carry the missing frequencies.
