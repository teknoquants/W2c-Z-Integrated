# E  Tests for a transfer to ordinary primes

The arithmetic observable is $\psi(x)=\sum_{p^k\le x}\log p$. Integer primes have many incompatible logarithmic spacings. An attempted transfer must explain where these spacings enter and which gauge measurement determines their weights.

## E.1  Failure of a geometric staircase

**Question.** Can a function of $\lfloor\log_q x\rfloor$ alone approximate $\psi(x)$ with sublinear error for all real $x$? **Refuted.** Fix $1<t<q$ and put $a=q^k$, $b=tq^k$. Both endpoints have the same staircase value $y_k$. The larger of the two absolute errors is at least $|\psi(b)-\psi(a)|/2$ by the triangle inequality. The prime number theorem gives $\psi(b)-\psi(a)=(t-1)a+o(a)$. Therefore at least one error is a positive fraction of the scale on infinitely many plateaux. This rules out a uniform square-root error and even an $o(x)$ error. Taking $q=5$ and $t=3$ makes the minimax error divided by $a$ tend to one. The data test this on every such plateau with $b\le10^8$ [7].

## E.2  Adding a square-root correction to the main term

**Question.** Suppose a gauge calculation produces $w(x)=O(\sqrt x)$. Does approximating $\psi(x)$ by $x+w(x)$ give a weaker arithmetic problem? **Equivalence proved.** For each $\epsilon>0$, $w(x)=O(x^{1/2+\epsilon})$. The identities
$$\psi-x=(\psi-x-w)+w,\qquad \psi-x-w=(\psi-x)-w$$
show that either square-root-plus-$\epsilon$ estimate implies the other. The criterion for every $\epsilon>0$ is classically equivalent to arithmetic RH [7]. Replacing $x$ by $\lfloor x\rfloor$ adds an error bounded by one. The theorem applies to any correction of the indicated size, irrespective of how informative its empirical values appear.

For the converse arithmetic implication, for $\Re s>1$ partial summation gives $-\zeta'(s)/\zeta(s)=s\int_1^\infty\psi(x)x^{-s-1}\,dx$. The main term is $s/(s-1)$. If the error estimate holds for every $\epsilon$, the error integral converges locally uniformly on $\Re s>1/2$ by choosing $\epsilon$ smaller than the distance to the boundary. A zero there would give a pole of the logarithmic derivative away from $s=1$. The functional equation reflects nontrivial zeros across the critical line. The forward implication from RH is the classical explicit-formula estimate. The Lean module verifies the two error-class implications for Mathlib's actual Chebyshev function.

## E.3  Reflection positivity and the Weil form

**Research question.** Can the arithmetic Weil form be realized as a positive Wilson form? **Open.** For a smooth compactly supported function $f$ on $\mathbb R_{>0}$, set $\widehat f(s)=\int_0^\infty f(x)x^s\,dx/x$ and $f^\star(x)=x^{-1}\overline{f(1/x)}$. Then $\widehat{f^\star}(s)=\overline{\widehat f(1-\bar s)}$. The quadratic spectral side of the explicit formula on $f*f^\star$ is $\sum_\rho\widehat f(\rho)\overline{\widehat f(1-\bar\rho)}$ with the usual symmetric ordering. On the critical line the summands are squares. Weil's criterion gives the converse for a sufficiently rich class of tests [8].

Wilson reflection positivity gives $\mathbb E[\overline{\Theta F}F]\ge0$ for positive-time observables with the reflected field convention. To apply it here requires an explicit map $f\mapsto F_f$ and an identity, or a controlled approximation, equating the two forms on a class large enough for the criterion. It must reproduce both the prime terms and the archimedean terms of the explicit formula. Neither the fibre gap nor positivity of a Wilson transfer matrix constructs this map.

## E.4  Prime-indexed trees and Hecke operators

**Research question.** Does assigning the degree $p+1$ to each prime produce its Euler factor? **Open for an arithmetic gauge construction.** The Bruhat–Tits tree of $\mathrm{PGL}_2(\mathbb Q_p)$ supplies exactly that degree. In arithmetic quotients of suitable groups, Hecke actions supply eigenvalues with number-theoretic meaning. The Ramanujan bound for suitable explicit graphs is a theorem using this extra structure [9]. Arbitrary graphs of the same degree do not inherit that identification.

A Wilson action additionally requires a set of oriented plaquettes or two-cells and a choice of coupling. A bare tree has no elementary loops. A proposed embedding must specify this geometry, identify the representation yielding each Euler factor, and control both the local-to-global product and its normalization. Unit G evaluates the per-link local limit even when any such finite-graph law has been supplied.

## E.5  Lee–Yang zeros and heat deformation

**Research question.** Could zeros of a Wilson partition function approach those of the completed zeta function? **Open under a new scaling model.** The Lee–Yang circle mechanism uses special positivity and symmetry of a particular field variable. The de Bruijn–Newman family instead deforms the Fourier kernel defining the arithmetic $\Xi$ function; its constant satisfies $\Lambda\ge0$ [10]. Real zeros of the undeformed $\Xi$ are equivalent to RH. These statements refer to different variables and different functions.

A testable proposal would give entire normalized functions $F_k(z,t)$ from gauge data, a real-zero preservation theorem at each $k$, and locally uniform convergence of the deformed functions to the arithmetic family, including the value $t=0$. Hurwitz's theorem would then allow zero exclusions to pass on zero-free domains if the limit is nonzero as a function. A visual alignment of finitely many zeros supplies none of these analytic conditions.

## E.6  Holonomy distribution and an arithmetic interpretation

**Research question.** Can one infer equidistribution of prime holonomies from a bound on their fundamental traces? **Refuted for that inference; the arithmetic correspondence is open.** On $SU(2)$ the conjugacy-class law of $\operatorname{diag}(i,-i)$ has fundamental trace zero. Haar measure also has mean fundamental trace zero. In the adjoint representation the character is $|\operatorname{Tr}U|^2-1$. Its class-law average is $-1$, whereas its Haar average is zero by character orthogonality. The fundamental measurement cannot distinguish the two distributions. Testing the full set of nontrivial irreducible characters determines a central distribution by Peter–Weyl. Even such an equidistribution theorem for graph primes would require an independent correspondence to Frobenius classes with the correct ordinary-prime weights.

## E.7  Decision table for prospective transfers

**Exercise.** Apply four tests to each proposal. T1 asks which gauge data the answer depends on. T2 asks whether the arithmetic input can be specified independently of the desired conclusion. T3 asks for an identified gauge-to-arithmetic map. T4 asks for the analytic control required to recover the prime-counting estimate. Use this table when changing the observable or the limiting procedure.

| Proposal | T1 and T2 | T3 and T4 | Verdict |
|---|---|---|---|
| One geometric staircase | Has one gauge number per length and an independent definition | Misses variation within each interval | Impossible for $o(x)$ error |
| $x$ plus a small Wilson term | Term can depend on the field; its size is insufficient | Residual estimate is the classical RH criterion | Equivalent in difficulty |
| Reflection to Weil positivity | Would use reflected observables | Map, full test class and equality of forms missing | Open |
| Hecke and tree model | Degree records $p$ | Requires an arithmetic action and retained nonzero local factors | Open; G tests one version |
| Lee–Yang deformation | Partition function can use gauge data | Kernel identification, scaling and zero control missing | Open |
| Holonomy to Frobenius | Fundamental character gives one measurement | Requires all relevant characters and a prime correspondence | Open |
| G.1 normalized tree construction | All limiting local cycle data vanish | Free factor is forced to carry the regularized zeta | Degenerates |
