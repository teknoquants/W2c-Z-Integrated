@@ S.1|Lemma|Positivity of the local Wilson weight|A.3|finiteEnergyPositive
Let $\beta\in\mathbb R$, let $P,m$ be nonnegative integers and let $b>0$. Then $e^{-2\beta P} b^m>0$.
The exponential of every real number is strictly positive. Every nonnegative integer power of $b$ is positive, including the zeroth power. Their product is positive. In the patch estimate $b$ is the Haar mass of the chosen ball.
@@ S.2|Lemma|A square discriminant for a positive Bass root|B.3|exteriorQuadratic
Let $r,q,\lambda\in\mathbb R$, with $r>0$ and $r^2-\lambda r+q=0$. Then $\lambda^2-4q=(r-q/r)^2$.
Divide $\lambda r=r^2+q$ by $r$ to get $\lambda=r+q/r$. Expanding its square and subtracting $4q$ gives $r^2-2q+q^2/r^2$, the claimed square.
@@ S.3|Lemma|Combining the bulk and repetition errors|C.1|primitiveError
Let $n$ be a positive integer and $S,M,T\in\mathbb C$. Suppose $|T-nM|\le a$ and $|nS-T|\le b$. Then $|S-M|\le(a+b)/n$.
The difference $n(S-M)$ is the sum of $nS-T$ and $T-nM$. The triangle inequality gives $n|S-M|\le b+a$. Division by positive $n$ proves the estimate.
@@ S.4|Lemma|Splitting the trial energy|C.3|patchEnergy
For real $s,t$, one has $(s+t)^2\le 2s^2+2t^2$.
Subtract $(s+t)^2$ from the right-hand side. The difference is $(s-t)^2$, which is nonnegative.
@@ S.5|Lemma|Normalization of a conditional variance bound|C.6|normalizedVariance
Let $v,x,c,L,K\in\mathbb R$ with $c,L>0$. If $cLv\le8xK$, then $v\le8xK/(cL)$.
The product $cL$ is strictly positive. Divide the hypothesized inequality by this product. In the fibre application the Dirichlet estimate supplies the numerator and the volume supplies the factor $L$.
@@ S.6|Lemma|Reciprocity of one Bass factor|D.4|bassReciprocity
For complex $q,\lambda,u$ with $q\ne0$ and $u\ne0$, put $P(v)=1-\lambda v+qv^2$. Then $P(u)=qu^2P(1/(qu))$.
In the expression on the right, the constant term of $P$ contributes $qu^2$, its linear term contributes $-\lambda u$, and its quadratic term contributes $1$. Their sum is $P(u)$. The two nonzero assumptions justify the cancellations.
@@ S.7|Lemma|A finite obstruction on a plateau|E.1|plateauEndpointError
If $a,b,y,e\in\mathbb R$ satisfy $|a-y|\le e$ and $|b-y|\le e$, then $b-a\le2e$.
The assumptions give $b-y\le e$ and $y-a\le e$. Add the two inequalities. The value $y$ cancels and yields the bound at the two ends of the plateau.
@@ S.8|Proposition|Stability of the Chebyshev error at a prescribed scale|E.2|smallCorrectionIff
Let $w,h$ be real functions and suppose $w=O(h)$ at $+\infty$. Then $\psi(x)-x-w(x)=O(h(x))$ if and only if $\psi(x)-x=O(h(x))$.
Add $w$ to the first error to obtain the second. Conversely subtract $w$ from the second to recover the first. Sums and differences of functions bounded at the same order remain of that order.
@@ S.9|Corollary|An exponent envelope for a square-root correction|E.2|sqrtScaleCorrection
Let $\varepsilon\ge0$ and $w(x)=O(x^{1/2})$ at $+\infty$. Then $\psi(x)-x-w(x)=O(x^{1/2+\varepsilon})$ if and only if $\psi(x)-x=O(x^{1/2+\varepsilon})$.
For $x\ge1$, raising the exponent from $1/2$ to $1/2+\varepsilon$ can only increase the value. Thus $w=O(x^{1/2+\varepsilon})$. Apply S.8 with this scale.
@@ S.10|Lemma|A vanishing trace from the exceptional-root fraction|G.1|treeTraceLimit
Fix nonnegative integers $p,n$. Suppose $a_k\in\mathbb C$, $b_k\in\mathbb R$, $|a_k|\le p^n b_k$ for every $k$, and $b_k\to0$. Then $a_k\to0$.
The upper bound $p^n b_k$ tends to zero because $p,n$ are fixed. Squeezing $|a_k|$ between zero and this bound gives $|a_k|\to0$, which is equivalent to $a_k\to0$ in the complex plane.
@@ S.11|Lemma|Identification of the prefactor after local collapse|G.1|collapsedFactor
On a set $D\subset\mathbb C$, let a factorization specified by $\mathrm{PostulateZ}$ give $R(s)=H(s)f(s)$. If $f=1$ everywhere on $D$, then $R=H$ there.
Fix any $s\in D$. Substitute $f(s)=1$ in the given identity and use $H(s)\cdot1=H(s)$. The conclusion holds at every point of $D$.
@@ S.12|Corollary|Nonvanishing after local collapse|G.6|collapsedZeroFree
Suppose the same factorization holds on $D$, with $H$ nowhere zero as required by $\mathrm{PostulateZ}$ and $f=1$ there. Then $R(s)\ne0$ for every $s\in D$.
By S.11 the regularized function agrees on $D$ with $H$. At each point its value is therefore the given nonzero value of $H$.
@@ S.13|Proposition|Construction of the constant local factor|G.6|canonicalPostulate
Let $R$ be complex differentiable on a set $D$ in the sense of Lean's $\mathrm{DifferentiableOn}$ and assume $R$ is nowhere zero there. There exists a $\mathrm{PostulateZ}$ factorization of $R$ with local factor identically one.
Set $H=R$. The two assumptions supply the differentiability and nonvanishing fields of the structure. Its remaining field is the pointwise equality $R=R\cdot1$, which holds identically.
@@ S.14|Lemma|A finite weighted sum of collapsed coefficients|G.4|zeroWeightedSum
For every finite set $T$ of natural numbers and every complex weight function $w$, $\sum_{p\in T}w(p)\,0=0$.
For every $p$ the summand is zero by multiplication by zero. The finite sum of the zero function is zero, including when $T$ is empty.
@@ S.15|Theorem|An asymptotic obstruction on one plateau|E.1|noPlateauApproximation
Let $a_k,b_k,y_k,L_k$ be real sequences. Suppose $(b_k-a_k)/L_k\to d\ne0$ and $(a_k-y_k)/L_k\to0$. Then $(b_k-y_k)/L_k$ cannot tend to zero.
If both normalized errors tended to zero, their difference would also tend to zero. It equals $(b_k-a_k)/L_k$ term by term. Uniqueness of the limit would force $d=0$, contradicting the hypothesis. The formal statement uses Lean's total real division. In the staircase application $L_k$ is positive.
@@ S.16|Theorem|Zeta exclusion under the collapsed factorization|G.6|actualZetaExclusion
On $D=\{s:\Re s>1/2\}$ suppose $\mathrm{PostulateZ}$ holds for the pole-removed zeta function and $f=1$ on $D$. Then $\zeta(s)\ne0$ for each $s\in D$ with $s\ne1$.
S.12 makes the regularized function nonzero on $D$. At $s\ne1$ it equals $(s-1)\zeta(s)$. A zero of $\zeta$ there would force this product to vanish, contrary to S.12.
@@ S.17|Theorem|Existence of the collapsed factorization|G.8|canonicalEmbeddingIff
Assume the pole-removed zeta function $R$ is complex differentiable on $D=\{s:\Re s>1/2\}$. A $\mathrm{PostulateZ}$ factorization with $f=1$ on $D$ exists if and only if $R$ is nowhere zero on $D$.
A factorization gives nonvanishing by S.12 applied to the constant local factor. Conversely, differentiability and nonvanishing permit the choice $H=R$ in S.13. This constructs the specified factorization in the reverse direction.
