@@ A.1a|Lemma|Haar measure under two-link blocking
Let $G$ be a measurable group with jointly measurable multiplication and let $\nu$ be a left-invariant, $\sigma$-finite or, more generally, s-finite measure. The map $(a,b)\mapsto(a,ab)$ preserves $\nu\otimes\nu$.
For fixed $a$, left translation $b\mapsto ab$ preserves $\nu$. Apply this identity to the inner integral of a nonnegative measurable test function and then integrate in $a$. Equality of the two integrals for every indicator of a measurable set gives equality of the product measures. This is the product-Haar identity invoked in the listing.
@@ A.1b|Proposition|Disintegration in blocking coordinates
Let $\mu$ and $\nu$ be s-finite measures on the retained and fibre coordinates. Let $f,h$ be real functions with $hf$ integrable, and put $Z(v)=\int f(v,w)\,d\nu(w)$. Suppose $Z(v)\ne0$ everywhere. Then $\int [\int h(v,w)f(v,w)\,d\nu(w)/Z(v)]Z(v)\,d\mu(v)=\int hf\,d(\mu\otimes\nu)$.
At each $v$ the nonzero denominator cancels. Fubini's theorem for the integrable function $hf$ gives the remaining equality. For a continuous positive finite-volume Wilson density on a compact fibre with Haar probability, $Z(v)>0$. Taking $h$ to be a test function gives the canonical conditional expectation in this coordinate system.
@@ A.2|Proposition|Persistence of local Gibbs identities
Let $(\mu_n)$ lie in a sequentially compact state space. For each index $i$, let $d_i$ be a continuous real defect and assume $d_i(\mu_n)=0$ for all sufficiently large $n$, with the starting index allowed to depend on $i$. Some subsequential limit $\mu$ satisfies every identity $d_i(\mu)=0$.
Choose a convergent subsequence by sequential compactness. For each fixed $i$, continuity takes that same subsequence to $d_i(\mu)$, while the eventual identity takes it to zero. Uniqueness of real limits gives $d_i(\mu)=0$. The subsequence was chosen before $i$, so this works for the entire index set. In a Dobrushin–Lanford–Ruelle application the hypotheses concern the topology of the law space and the continuity of its local specifications.
@@ A.3|Lemma|A lower bound for the probability of a patch
Let $\nu$ be a probability measure and let the integrable weight $w$ satisfy $0<l\leq w\leq1$. For a measurable patch $S$, its normalized weighted probability is at least $l\,\nu(S)$.
The denominator $Z=\int w\,d\nu$ lies in $[l,1]$. On $S$, the integral of $w$ is at least the integral of the constant $l$, namely $l\nu(S)$. Dividing by the positive number $Z\leq1$ preserves this lower bound.
@@ A.4|Proposition|Decay from a Dobrushin path estimate
Set $a=24(d-1)\beta$ and suppose $0\leq a<1$. For an integer distance $\ell\geq0$, suppose the contribution $I_j$ at excess path length $j$ satisfies $0\leq I_j\leq a^{\ell+j}$. Then $\sum_{j\geq0}I_j\leq a^\ell/(1-a)$.
The geometric majorant factors into $a^\ell a^j$ and is summable. Comparison proves convergence of the nonnegative series of influences. Sum the geometric majorant. The local influence estimate with the stated coefficient is a premise for applying this result to a particular Wilson specification.
@@ A.5|Lemma|Balance for a heat-bath resampling
For any real weight $w$, scalar $Z$ and states $x,y$, one has $w(x)w(y)/Z=w(y)w(x)/Z$. In a heat bath with $Z>0$ this is detailed balance for one conditional resampling step.
Both sides are the same product after commutation of the two real factors. In the probabilistic application each side is the unnormalized equilibrium weight of the forward or reverse ordered pair, and the same normalizer is used for both.
@@ A.5b|Corollary|Invariance of finite conditional resampling
On a finite state space take weights $w_x$ with $\sum_x w_x=Z\ne0$. For any real observable $f$, averaging the heat-bath expectation $\sum_y(w_y/Z)f(y)$ against the weights $w_x/Z$ leaves it unchanged.
The inner expectation is independent of $x$. Take it outside the outer sum and use $\sum_x w_x/Z=Z/Z=1$. Nonnegative weights give the probability interpretation.
@@ A.6|Lemma|Extending convergence from moment tests
Let $u_n$ be real observations with proposed limit $L$. Suppose every $\delta>0$ admits a sequence $v_n\to b$ with $|u_n-v_n|\leq\delta$ for all $n$ and $|b-L|\leq\delta$. Then $u_n\to L$.
Given a target tolerance $\varepsilon>0$, use the assumption with $\delta=\varepsilon/4$. Eventually $|v_n-b|<\delta$. The three differences along $u_n,v_n,b,L$ then give $|u_n-L|\leq|u_n-v_n|+|v_n-b|+|b-L|<\varepsilon$. With compactly supported spectra, polynomial approximation supplies such tests once convergence of their moments is known.
@@ B.1a|Lemma|The Hashimoto trace as a closed-walk sum
For a complex matrix $B$ on a finite index set let $W_0(i,j)=\mathbf1_{i=j}$ and $W_{n+1}(i,j)=\sum_k W_n(i,k)B_{kj}$. Then $\operatorname{Tr}(B^n)=\sum_i W_n(i,i)$. With the non-backtracking block matrix the forbidden transitions have weight zero.
Induct on $n$ to get $(B^n)_{ij}=W_n(i,j)$. The identity matrix gives the base case. Multiplication by $B$ appends the last transition and gives the stated recurrence. Summation of the diagonal proves the formula. Expanding colour indices in the block version performs the matrix multiplications of edge transports.
@@ B.1b|Lemma|Multiplicity of a primitive cyclic word
Let a finite set $X$ of rooted words be identified bijectively with pairs $(p,k)$ where $p$ ranges over primitive classes of period $d_p$ and $0\leq k<d_p$. If the weight $w_p$ is constant over those rootings, then $\sum_{x\in X}w_{p(x)}=\sum_p d_p w_p$.
Reindex the finite sum by the stated bijection. In the fibre over $p$ the same summand appears $d_p$ times. For a word that repeats a primitive cycle, shifting the root by its primitive period returns to the same word; earlier positive shifts do not, by the definition of least period. Cyclic invariance of trace makes the holonomy weight independent of that root.
@@ B.1c|Proposition|Gauge covariance of the weighted non-backtracking operator
Give an oriented edge $e$ its tail, head and reverse. Put $B_U(e,f)=U_e$ when the head of $e$ is the tail of $f$ and $f\ne\bar e$, and zero otherwise. For invertible vertex gauges $g$, put $U'_e=g_{t(e)}U_e g_{h(e)}^{-1}$. Then $B_{U'}(e,f)=g_{t(e)}B_U(e,f)g_{t(f)}^{-1}$.
On an allowed transition the two intermediate vertex labels are equal. Substituting this equality into $U'_e$ gives the result. On every other transition both blocks vanish. For matrix transports this is block diagonal similarity, so it gives an intrinsic meaning to the spectrum used in Section C.
@@ B.2a|Theorem|Determinant elimination from edges to vertices
Let $P,Q$ be square edge matrices with $PQ=cI$, $c\ne0$. Let $X$ map vertex coordinates to edge coordinates, let $Y$ map in the opposite direction, and let $v$ be the vertex-space dimension. Then $c^v\det(P-XY)=\det(P)\det(cI-YQX)$.
Put $T=c^{-1}QX$, so $PT=X$. Factor $P-XY=P(I-TY)$. Sylvester's determinant identity gives $\det(I-TY)=\det(I-YT)$, also for unequal edge and vertex dimensions. Multiply the latter determinant by $c^v$ and bring the scalar $c$ inside the vertex matrix. This proves the identity including its exponent.
@@ B.2b|Lemma|The scalar reversal factor
For a matrix $J$ satisfying $J^2=I$ and any complex $u$, $(I+uJ)(I-uJ)=(1-u^2)I$.
Distribute the product. The two terms linear in $J$ cancel and the quadratic term is $-u^2J^2$. Substitution of $I$ yields the formula. For unitary link weights the two transports along $e$ and its reverse multiply to the identity.
@@ B.3a|Proposition|The radius of a nonreal Bass root
If $a,q$ are real and a nonreal $z$ satisfies $z^2-az+q=0$, then $|z|^2=q$.
Write $z=x+iy$. The imaginary part is $(2x-a)y=0$ and $y\ne0$, so $a=2x$. Substitution in the real part $x^2-y^2-ax+q=0$ gives $x^2+y^2=q$.
@@ B.3b|Proposition|The real exterior band
For $R>0$ and $a\in\mathbb R$, a real root $b>R$ of $b^2-ab+R^2=0$ exists exactly when $a>2R$.
If $a>2R$, the discriminant is positive and $b=(a+\sqrt{a^2-4R^2})/2>R$ solves the quadratic. Conversely, for a root $b>R$ the equation gives $b(a-2R)=(b-R)^2>0$, so $a>2R$. Applying this statement to $-a$ covers the lower real band.
@@ B.4|Proposition|Two transports with different lowest energies
On $a^2+b^2=1$, two parallel edges with positive transport have energy $2(a-b)^2$ and attain zero. Reversing the sign of one transport gives $(a-b)^2+(a+b)^2=2$ at every point.
For the first case choose $a=b=\sqrt{1/2}$. For the second, expansion leaves $2(a^2+b^2)=2$. The central transports $I$ and $-I$ are admissible in $SU(2)$. The example directly exhibits the information that a scalar gap constant cannot encode about holonomy.
@@ B.5|Proposition|Convergence to a spectral edge allows exterior eigenvalues
For any real edge $E$, the sequence $E+1/(n+1)$ lies strictly above $E$ for every $n$, yet eventually lies below $E+\varepsilon$ for every $\varepsilon>0$.
The difference $1/(n+1)$ is positive and tends to zero. Positivity gives the strict assertion, and convergence gives the assertion for every prescribed tolerance. An asymptotic strong-convergence result therefore needs additional information to certify an exact finite-rank edge.
@@ B.6|Proposition|Schur reduction with open boundaries
Let $D,T,S,H$ be the four blocks of a finite square matrix in that order and assume $H$ is invertible. Its determinant equals $\det H\det(D-TH^{-1}S)$.
Multiply the block matrix on the left by the unit upper triangular block matrix with upper right entry $-TH^{-1}$. The result is lower block triangular and has diagonal blocks $D-TH^{-1}S$ and $H$. The left factor has determinant one. This argument keeps the degree at each boundary vertex inside the diagonal blocks.
@@ C.1a|Lemma|A square-root bound for repetitions
For $R>1$ and integer $n\geq0$, $\sum_{1\leq j\leq\lfloor n/2\rfloor}(R^2)^j\leq [R^2/(R^2-1)]R^n$.
With $m=\lfloor n/2\rfloor$, the sum is $R^2((R^2)^m-1)/(R^2-1)$. Drop the negative term in the numerator and use $2m\leq n$ and $R>1$. The empty sum for $n=0$ also obeys the bound.
@@ C.1b|Theorem|A conditional Landau bound for Wilson cycles
Fix $n\geq1$ and $R>1$. Suppose $n(S-M)=\sum_{i\in I} z_i^n-P$, with $|I|\leq D$, $D\geq0$, $|z_i|\leq R$, and $|P|\leq D\sum_{j=1}^{\lfloor n/2\rfloor}(R^2)^j$. Then $|S-M|\leq [1+R^2/(R^2-1)]DR^n/n$.
The triangle inequality bounds the trace of the interior modes by $DR^n$, counting multiplicity. Apply Lemma C.1a to the repetition term and add the two estimates. Divide by $n>0$. Here $M$ contains every exterior eigenvalue, including its multiplicity; the estimate does not identify $M$ from retained links.
@@ C.1c|Proposition|The conditional exterior measure of an interacting law
Let $\mu$ be a fine-field law on a measurable space, let $\lambda_i$ be a finite measurable enumeration of eigenvalues, let $O$ be a measurable exterior set, and $\alpha\geq0$. For every nonnegative measurable $\phi$, the measure $\eta=\alpha\sum_i((\lambda_i)_*\mu)|_O$ satisfies $\int\phi\,d\eta=\alpha\sum_i\int\mathbf1_O(\lambda_i(U))\phi(\lambda_i(U))\,d\mu(U)$. Nonnegative integrals admit infinite values.
Move $\alpha$ and the finite sum outside the integral. Restriction to $O$ inserts its indicator. Integrating against a pushforward composes the integrand with $\lambda_i$. These three operations give the formula term by term. For a finite Wilson box take $\mu$ to be A.1b's normalized interacting law, $O=\{|z|>R\}$ and $\alpha=1/N$.
@@ C.1d|Corollary|Conditional expectation preserves the counting error
On a probability space let $S,M$ be integrable complex random variables with $|S-M|\leq c$ almost everywhere. Then $|\mathbb E S-\mathbb E M|\leq c$.
Use linearity of integration, the triangle inequality for the integral and monotonicity. Since the law has total mass one, the integral of the constant $c$ is exactly $c$. Applied to C.1b this keeps the same finite-volume coefficient under conditional Wilson expectation.
@@ C.2|Proposition|The two-link exterior root
For $q>0$ and $t>4q$, put $b=(\sqrt t+\sqrt{t-4q})/2$. Then $b>\sqrt q$ and $b^2-\sqrt t\,b+q=0$.
Both radicals are real, and $\sqrt t>2\sqrt q$ follows by squaring nonnegative quantities. This proves the strict bound. Expand the polynomial and use $(\sqrt{t-4q})^2=t-4q$ to get zero. In the three-dimensional regular benchmark $q=5$, so the strict threshold is $t=20$ and the regular degree bound gives $t\leq36$.
@@ C.3|Proposition|Optimizing a near-flat patch trial bound
Suppose $R,\varepsilon>0$, $\varepsilon(R+1)^2\geq1$, $\varepsilon R^2\leq4$, and a trial energy estimate gives $e\leq6\pi^2/(R+1)^2+6(2R\varepsilon)^2$. Then $e\leq(6\pi^2+96)\varepsilon$.
The first scale inequality bounds the first term by $6\pi^2\varepsilon$. Multiplying the second scale inequality by $24\varepsilon$ bounds the second term by $96\varepsilon$. Add the two bounds. A specific patch construction must establish the displayed trial estimate.
@@ C.4a|Proposition|Positive spectral mass from packed patches
Let $C(U)$ and $K(U)$ be integrable counts on a probability space with $C(U)\leq K(U)$, $\mathbb E C\geq p>0$ and normalizing dimension $M>0$. Then $0<p/M\leq\mathbb E K/M$.
Monotonicity of integration gives $\mathbb E C\leq\mathbb E K$. Divide by the positive dimension and use $p>0$. In a spectral application $C$ counts disjoint trial states and $K$ the eigenvalues above a specified threshold; a geometric packing and a min–max argument must justify the pointwise inequality.
@@ C.4b|Corollary|An exterior population obstructs a smaller moment bound
Suppose $0<a<b$ and $c>0$. If $m_n\geq c b^n-Ka^n$ for all $n$, then $m_n/a^n\to+\infty$.
Division gives $m_n/a^n\geq c(b/a)^n-K$. The ratio $b/a$ exceeds one, so the right side tends to positive infinity. This applies to even moments when their exterior contribution has a fixed positive sign and the subtracted contribution obeys the stated bound.
@@ C.5|Lemma|Logarithmic form of a rare-patch lower bound
If $m\geq e^{-c}/e^v$ with $c,v$ real, then $m>0$ and $\log m\geq-(c+v)$.
The right side in the premise is $e^{-c-v}>0$. Apply the increasing logarithm on the positive half-line and use $\log e^x=x$. Here $c$ can absorb a patch probability cost while $v$ accounts for normalization. Their dependence on patch size remains part of the model input.
@@ C.6|Proposition|Conditional variance at finite volume
Let $m,n$ be natural numbers with $m>0$, let $x\geq0$ and $c>0$. Suppose $V\leq(x/c)\sum_{i=1}^m E_i$ and each $E_i\leq8n^2q^{2n-1}/m^2$. Then $V\leq(8x/c)n^2q^{2n-1}/m$. The exponent is natural subtraction in the formal statement.
Sum the per-edge bound over $m$ indices and multiply by $x/c\geq0$. Cancel one power of the positive volume $m$. When $V$ is a fibre variance, the first bound is the Poincaré input. It controls fluctuations about the conditional mean and leaves the value of that mean to C.1c.
@@ C.7|Lemma|Exponential volume slack gives concentration
Let $h>1$ and suppose $0\leq e_n\leq K n^2/h^n$ for all $n$. Then $e_n\to0$.
A fixed quadratic divided by $h^n$ tends to zero when $h>1$. Multiplication by the fixed constant preserves the zero limit; the nonnegative sequence is squeezed between zero and this majorant. In a Chebyshev bound based on C.6, the choice of box volumes must supply the stated exponential slack.
