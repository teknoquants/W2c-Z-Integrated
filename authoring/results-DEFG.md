@@ D.1|Proposition|Convergence of the quenched logarithmic series
Let $a_k\in\mathbb C$, $q\geq0$, and $|a_k|\leq q^{k+1}$. For $q|u|<1$, $\sum_{k\geq0}a_k u^{k+1}/(k+1)$ converges absolutely.
Each summand has modulus at most $(q|u|)^{k+1}/(k+1)\leq(q|u|)^{k+1}$. The latter is a shifted summable geometric sequence. The same bound at a disk radius $r$ works for all $|u|\leq r$ with $qr<1$. Normalized trace powers can serve as the coefficients.
@@ D.2|Theorem|Resolvent differentiation of an averaged logarithm
Let $\mu$ be a measure in the spectral plane. On a neighborhood $V$ of $u$, let $F(w,z)$ have complex derivative $z/(1-wz)$ in $w$ for almost every $z$ at every $w\in V$. Assume local strong measurability, integrability of $F(u,\cdot)$, and a single integrable majorant of the derivative on $V$. Then the derivative of $\int F(w,z)\,d\mu(z)$ at $u$ equals $\int z/(1-uz)\,d\mu(z)$.
The derivative as a function of $z$ is measurable by the field operations. The asserted neighborhood bound is independent of the difference quotient parameter. The theorem on differentiation under an integral with a locally dominated derivative now applies with the given integrable value and majorant. For $F=-\log(1-wz)$ the branch and its neighborhood must meet these hypotheses.
@@ D.3|Proposition|Divergence in the presence of exterior positive mass
Let $s,u,m>0$ with $su>1$. If $a_n\geq m s^n$ for every natural $n$, the series with terms $a_nu^n/n$ for $n\geq1$ is not summable.
Convergence would force its terms to tend to zero. Meanwhile $n/(su)^n\to0$. For a large positive $n$ we would simultaneously have $n<m(su)^n$ and $a_nu^n<n$. This contradicts $m(su)^n\leq a_nu^n$. A finite initial term does not affect the conclusion; Lean sets division by zero to zero in its field convention.
@@ D.4|Theorem|Reciprocity of the regular determinant polynomial
For a $v$ by $v$ complex matrix $A$ and $q,u\ne0$, set $P(u)=\det(I-uA+qu^2I)$. Then $P(u)=(qu^2)^vP(1/(qu))$.
Multiply the matrix at $1/(qu)$ by $qu^2$. Its three terms become $qu^2I$, $-uA$, and $I$. Reorder the two scalar terms to recover the matrix at $u$. Determinant homogeneity supplies the power $v$. The hypothesis of a scalar $q$ matters when applying the identity to graph degrees.
@@ D.5|Lemma|Distinct prime length grids
For distinct ordinary primes $p,q$ and integers $a>0$, $b\geq0$, one has $p^a\ne q^b$.
If the powers agreed then $p$ would divide $q^b$, since it divides $p^a$. A prime dividing a power divides its base, so $p\mid q$. Primality forces $p=q$, a contradiction. This is the arithmetic obstruction to identifying two distinct prime-power grids term by term.
@@ E.1|Theorem|A single geometric staircase cannot approximate Chebyshev's function
Fix $1<t<q$. No real sequence $y_n$ makes both $(\psi(q^n)-y_n)/q^n$ and $(\psi(tq^n)-y_n)/q^n$ tend to zero.
By the prime number theorem, $\psi(q^n)/q^n\to1$ and $\psi(tq^n)/q^n=t\,\psi(tq^n)/(tq^n)\to t$. Their difference tends to $t-1>0$. If both asserted errors tended to zero, their difference, in which $y_n$ cancels, would tend to zero. Real limits are unique. A staircase constant on the interval from $q^n$ to $tq^n$ thus fails even at the scale $o(q^n)$.
@@ E.2|Proposition|Stability of the arithmetic error under a square-root correction
If $w(x)=O(x^{1/2})$ and $\varepsilon\geq0$, then $\psi(x)-(x+w(x))=O(x^{1/2+\varepsilon})$ if and only if $\psi(x)-x=O(x^{1/2+\varepsilon})$, in both cases as $x\to\infty$.
For $x\geq1$, $x^{1/2}\leq x^{1/2+\varepsilon}$, so $w$ obeys the larger bound. Adding or subtracting $w$ converts one remainder into the other. Each implication now follows from closure of the big-O class under addition and subtraction.
@@ E.2b|Theorem|Transfer of cycle coefficients to the ordinary prime sum
Let $a_n\in\mathbb R$ be proposed arithmetic coefficients extracted from Wilson-cycle data. At a real $x$ assume $|\sum_{1\leq n\leq x}a_n-x|\leq A$ and $|\sum_{1\leq n\leq x}(\Lambda(n)-a_n)|\leq B$. Then $|\psi(x)-x|\leq A+B$. Here $\Lambda(p^k)=\log p$ for ordinary primes and $\Lambda(n)=0$ otherwise.
Expand the second sum by linearity and substitute $\psi(x)=\sum_{1\leq n\leq x}\Lambda(n)$. Add and subtract $\sum a_n$ in $\psi(x)-x$. The triangle inequality yields the two assumed terms with coefficient one. A graph estimate on $A$ and an independently proved arithmetic estimate on $B$ at order $x^{1/2+\varepsilon}$ would therefore give that order for $\psi(x)-x$.
@@ E.3|Proposition|A conditional transfer through Weil positivity
Let $Q$ be a real form on a specified test family and suppose its arithmetic positivity criterion says $(\forall f,\ Q(f)\geq0)\Rightarrow\mathrm{RH}$. If there is an identification $Q(f)=\int |Tf|^2\,d\mu$ for every admissible $f$, then RH follows.
The integrand is everywhere nonnegative. Monotonicity of the integral gives $Q(f)\geq0$ for each test. Apply the stated arithmetic criterion. Both the criterion on this precise test family and the identity for every test are hypotheses of the Lean declaration. Checking finitely many forms supplies neither.
@@ E.4|Lemma|Prescribing the transport around a square
In any group fix $a,b,c$ and prescribe $h$. There is exactly one $d$ with $ab^{-1}cd^{-1}=h$.
Set $k=ab^{-1}c$. The equation $kd^{-1}=h$ gives $d=h^{-1}k$ by inversion and multiplication. That element satisfies the equation by direct cancellation and every solution has this form. Thus the same four-cycle geometry supports arbitrary plaquette holonomy when the final edge is free.
@@ E.5|Proposition|A sufficient nonvanishing condition in a spectral limit
Let $f_j(z)\to F(z)$ at every point of $D$. Suppose that for each $z$ some $\delta_z>0$ satisfies $|f_j(z)|\geq\delta_z$ for all sufficiently large $j$. Then $F$ has no zeros on $D$.
Continuity of norm gives $|f_j(z)|\to |F(z)|$. The closed ray $[\delta_z,\infty)$ contains the tail and hence its limit. Thus $|F(z)|\geq\delta_z>0$. This sufficient hypothesis requires a bound at each specified point of the limiting domain.
@@ E.6|Proposition|The fundamental trace misses an adjoint observable
Let $A=\operatorname{diag}(i,-i)$ and $I$ be the two-dimensional identity. Then $A$ is unitary of determinant one. Its trace equals the mean of the traces of $I$ and $-I$, but $|\operatorname{Tr}A|^2-1$ differs from the mean of $|\operatorname{Tr}(\pm I)|^2-1$.
The two diagonal entries have modulus one and their product is one. The first trace is zero, as is $(2-2)/2$. The squared-trace observable is $-1$ at $A$ and $3$ at both central matrices. The difference of four is exact. This exposes the loss incurred by retaining only the mean fundamental character.
@@ E.7|Proposition|A lower bound for any estimator using retained data
Suppose $x,y$ give the same observation under $T$. For any real target $F$ and decoder $d$, at least one of $|F(x)-d(Tx)|$ and $|F(y)-d(Ty)|$ is at least $|F(x)-F(y)|/2$.
Write the common prediction as $v$. The triangle inequality gives $|F(x)-F(y)|\leq |F(x)-v|+|F(y)-v|$. The sum is at most twice the larger of the two errors. This lower bound quantifies the information loss witnessed by a pair such as E.6.
@@ F.1a|Proposition|Distinct zeros from disjoint sign brackets
Let $Z$ be a continuous real function, and let the closed intervals $[l_i,h_i]$ be pairwise disjoint, with $l_i\leq h_i$. If zero lies between $Z(l_i)$ and $Z(h_i)$ for each $i$, there is an injective choice of zeros $r_i\in[l_i,h_i]$.
The intermediate value theorem gives a zero in each interval, allowing either order of endpoint signs. Choose one such point in each. If two chosen zeros coincide, their intervals intersect, which contradicts pairwise disjointness unless their indices coincide. This certifies a lower count from certified signs; it gives no upper count between the brackets.
@@ F.1b|Proposition|Exact arithmetic reference values
One has $\psi(10)=\log2520$ and $\psi(10^8)=\log\operatorname{lcm}(1,\ldots,10^8)$.
In the least common multiple up to $m$, the exponent of a prime $p$ equals the count of positive powers of $p$ at most $m$. Taking logarithms gives $\psi(m)$, a theorem of Mathlib used in the listing. At $m=10$ direct integer computation gives $2^3 3^2 5\cdot7=2520$. The larger identity is symbolic and demands no floating-point roundoff assumption.
@@ F.2|Lemma|A finite hot–cold discrepancy with rounding errors
Suppose the hot and cold values lie within $0.00005$ of $0.5408$ and $0.5976$, respectively. Then $0.0567\leq \mathrm{cold}-\mathrm{hot}\leq0.0569$.
The nominal difference is $0.0568$. Subtracting the two enclosure intervals gives a maximal displacement of $0.0001$ in either direction. These are deterministic rounding bounds on reported values. No sampling or equilibration error has been included.
@@ F.3|Lemma|An exact match of statement and proof
For two records consisting of a statement and a proof body, equality of records is equivalent to equality of both components, for any chosen types of statement and body.
Equality implies equality of the projections. Conversely, componentwise equality gives equality of ordered pairs. The accompanying validator implements this criterion on source listings with their declaration names and exact line intervals.
@@ F.4|Proposition|What a target-tagged replay certifies
Suppose a family of 451 checks has a target map onto $T$ and every indexed check passes. Then each target has a check, and every check tagged with that target passes.
For $t\in T$, surjectivity supplies a check with tag $t$. The universal success assumption specializes to any other check with that tag. The number 451 describes the earlier exercise inventory. A count alone establishes neither surjectivity nor the truth of an analytic statement.
@@ F.5|Lemma|Equality of file contents from a verified manifest
Take source and copied content indexed by filenames. If the two digests agree at each filename and the digest function is injective on the pair of candidate contents for that filename, the two archives agree there pointwise.
Both candidate byte strings belong to their two-element comparison set. Injectivity on that set and equality of digests force equality of the two strings. Function extensionality gives equality of the filename-indexed families. The included validation also directly compares embedded source text; the lemma makes no assumption of global injectivity for SHA-256.
@@ G.1a|Lemma|Local tree structure bounds a normalized trace
Let $\mathcal B$ be the set of exceptional oriented roots. A good root has no closed walk of the specified length; each exceptional root has at most $P$ such walks, and each complex weight has modulus at most one. Then the modulus of the total rooted sum is at most $|\mathcal B|P$.
Remove the rows of good roots, whose sums are empty. Use the triangle inequality first over roots, then over the walks from each root. Bounding each term by one gives at most $P$ per exceptional root. After division by the number of oriented roots the resulting factor is the exceptional-root fraction. A non-backtracking walk cannot close inside a tree.
@@ G.1b|Theorem|Vanishing of the local logarithm within its convergent disk
Fix $0\leq v<1$. Let $b_{jn}\leq1$ with $b_{jn}\to0$ at each fixed $n$, and suppose $|f_{jn}|\leq v^{n+1}b_{jn}$. Then $\sum_{n\geq0} f_{jn}\to0$ as $j\to\infty$.
For each $n$, squeeze the modulus between zero and $v^{n+1}b_{jn}$. The term therefore tends to zero. The summable geometric sequence $v^{n+1}$ dominates for all $j$. Dominated convergence for series proves the assertion. For a disk $|u|\leq r$ take $v=pr<1$: G.1a bounds a normalized length-$n+1$ logarithm term by $v^{n+1}b_{j,n+1}/(n+1)$. The argument applies to any sequence $u_j$ in the disk and therefore gives uniform convergence there.
@@ G.2|Theorem|Analytic continuation of a vanishing local germ
Let $D$ be preconnected, $s\in D$, and $L$ analytic on a neighborhood of each point of $D$. If $L$ vanishes on a neighborhood of $s$, then $L$ vanishes on all of $D$.
Apply the identity theorem to $L$ and the constant zero function. They agree on a neighborhood of $s$ and are analytic throughout the same connected continuation region. Thus a zero local germ cannot generate a nonzero arithmetic correction by analytic continuation alone.
@@ G.3|Theorem|Uniqueness of analytic continuation of a series sum
Let $L,K$ be analytic on neighborhoods of all points of a preconnected $D$. Suppose near some $s\in D$ the same series $\sum_n f_n(z)$ has sum $L(z)$ and sum $K(z)$. Then $L=K$ throughout $D$.
Intersect the two neighborhoods of summability. Uniqueness of the sum gives equality at every point of this intersection. The holomorphic identity theorem propagates the equality to $D$. No convergence of the original series outside the initial neighborhood is needed.
@@ G.4|Proposition|The logarithmic derivative required for transfer
Near $s\ne1$, suppose $(z-1)\zeta(z)=H(z)e^{L(z)}$, with $H,L$ differentiable at $s$, $H(s)\ne0$, and $\zeta(s)\ne0$. Then $-L'(s)=-\zeta'(s)/\zeta(s)-1/(s-1)+H'(s)/H(s)$.
The logarithmic derivative of a product of nonvanishing differentiable factors is the sum of their logarithmic derivatives. On the left it gives $1/(s-1)+\zeta'/\zeta$ and on the right $H'/H+L'$. Rearrangement yields the displayed identity. In $\Re s>1$, the ordinary Dirichlet series for $\Lambda$ is $-\zeta'/\zeta$, which fixes the sign of the arithmetic term.
@@ G.5|Lemma|The boundary cost of a finite regular tree patch
If a finite connected subtree has $v$ vertices in a $d$-regular graph and $b$ edges leading out, its degree count $dv=2(v-1)+b$ implies $b=(d-2)v+2$.
Sum the degrees of the vertices. Each internal edge is counted twice and each outgoing edge once. The subtree has $v-1$ internal edges. Solving the displayed identity gives the formula. In particular a boundary-to-volume term persists at large $v$ when $d>2$; unnormalized boundary contributions require an explicit estimate.
@@ G.6a|Lemma|Removing the pole of the ordinary zeta function
Define $F(s)=(s-1)\zeta(s)$ for $s\ne1$ and $F(1)=1$. This defines an entire function.
Away from $1$, multiply the two holomorphic factors. At $1$ the residue theorem for the ordinary Riemann zeta function gives $\lim_{s\to1}(s-1)\zeta(s)=1$. The assigned value makes $F$ continuous there. Holomorphy in a punctured neighborhood and this continuity give a removable singularity.
@@ G.6b|Theorem|A nonvanishing analytic factor excludes arithmetic zeros
Put $D=\{\Re s>1/2\}$. Let $H,L$ be holomorphic on $D$ and let $H$ be nonzero everywhere there. Suppose $F(s)=H(s)e^{L(s)}$ for every $\Re s>1$, with $F$ as in G.6a. Then $F$ is nonzero throughout $D$.
The proposed product and $F$ are holomorphic on the connected half-plane $D$. They agree on a neighborhood of $2$, so the identity theorem gives equality on $D$. Both factors of the product are nonzero there. For a useful prediction, the construction of the factors must come from independent gauge-field information.
@@ G.7|Lemma|A six-decimal enclosure for the proposed arithmetic fit
Suppose the arithmetic target and a finite Wilson fit lie within $0.0000005$ of $1.177722$ and $0.000004$, respectively. Then the target minus the fit lies in $[1.177717,1.177719]$.
The difference of the displayed centers is $1.177718$. Independent endpoint rounding can move the difference by at most $0.000001$. The positive interval gives an exact incompatibility for the two rounded observations under these enclosure premises.
@@ G.8a|Theorem|Right-half-plane exclusion is equivalent to the Riemann hypothesis
For the entire pole-removed zeta function $F$, the assertion $F(s)\ne0$ for every $\Re s>1/2$ is equivalent to the ordinary Riemann hypothesis.
Assume exclusion and let $s$ be any nontrivial zero. It differs from zero because $\zeta(0)=-1/2$. The real gamma factor has zeros only at nonpositive even integers, and the negative even integers are excluded by nontriviality. Thus the completed zeta function vanishes at $s$. Its functional equation gives a completed zero at $1-s$, hence an ordinary zero there, since $s\ne1$. A zero strictly to the right violates exclusion directly; a zero strictly to the left gives such a violation by reflection. Hence $\Re s=1/2$. Conversely, RH rules out an ordinary zero with $\Re s>1/2$ away from $1$: such a point cannot be a negative even integer. At $1$ the assigned value of $F$ is one.
@@ G.8b|Corollary|The existential factorization has exactly the strength of RH
The existence of holomorphic $H,L$ on $\Re s>1/2$, with $H$ nowhere zero there and $F=H e^L$ on $\Re s>1$, is equivalent to RH.
A factorization yields zero exclusion by G.6b and hence RH by G.8a. Conversely, given RH, G.8a makes $F$ nonvanishing throughout the right half-plane. Choose $H=F$ and $L=0$; G.6a supplies holomorphy, and the required equality follows. This reverse construction uses the arithmetic target itself. A Wilson-to-arithmetic theorem must construct its factors without that choice.
