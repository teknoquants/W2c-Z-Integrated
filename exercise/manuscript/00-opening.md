# Wilson cycles and arithmetic primes

**W2c-Z · Worked research exercise · Units A–G**

Weak-Coupling Series | 28 November 2026  
GitHub <https://github.com/teknoquants/W2c-Z-Integrated> · DOI <https://doi.org/10.5281/zenodo.24647933>

**Question.** Can a lower bound on the cost of fluctuations of a lattice gauge field give a square-root error for counting ordinary primes? Work through two distinct prime-counting problems. In the first, a prime is a closed lattice walk that goes around its route once. In the second, it is an ordinary integer prime. The exercise identifies exactly where information is lost when one tries to pass from the first problem to the second.

**Result.** On each finite regular graph, the eigenvalues of the gauge-weighted non-backtracking operator outside its square-root circle supply the main term in the primitive-cycle sum. A conditional Poincaré inequality bounds fluctuations around a conditional mean. The prime-indexed proposal encounters a separate obstruction. On graphs converging locally to a tree, the per-link trace of every fixed positive power tends to zero for every choice of unitary link matrices. The proposed local log zeta therefore vanishes. Its free holomorphic factor would have to supply the entire regularized arithmetic zeta function.

| Unit | In everyday language | What you will produce |
|---|---|---|
| A | Specify what a random gauge field is and which measurements survive a large box. | A probability law, support estimate, and simulation record. |
| B | Walk along links without immediately turning back. Track the matrix accumulated on a loop. | A determinant formula and a finite-graph spectral test. |
| C | Count loops after averaging, and see how nearly flat patches affect the answer. | A square-root remainder with its main term, plus a variance bound under a stated hypothesis. |
| D | Encode all lengths in one complex function. | Its domain, symmetry and obstruction to a graph RH for the full-support cubic law. |
| E | Ask which proposed comparisons with ordinary primes can survive simple tests. | Two obstructions and explicit requirements for four research routes. |
| F | Repeat the arithmetic, lattice and proof checks independently. | Scripts, raw measurements, frozen statements, and kernel records. |
| G | Give each ordinary prime its own family of graphs. Ask what information survives division by volume. | A vanishing theorem and its consequence for a proposed arithmetic embedding. |

**How to use the solutions.** Attempt each bold question before reading its argument. “Proved” refers to the model and hypotheses stated at that target. “Conditional” names an additional mathematical input. “Numerical” reports a finite computation. “Open” identifies a missing estimate or map. The evidence appendix distinguishes written proofs, kernel-checked steps and numerical diagnostics. The editable Word copy uses light pages for equation editing. The PDF uses black pages throughout.

# Conventions and order of limits

A finite spatial graph has $v$ vertices, $m$ undirected links and $D=2m$ oriented links. An oriented link $e$ has origin $o(e)$, end $t(e)$ and reverse $\bar e$. Write $N\ge2$ for the matrix rank. The link matrix $U_e\in SU(N)$ maps the fibre at $t(e)$ into the fibre at $o(e)$ and $U_{\bar e}=U_e^*$. Under a gauge transformation its new value is $g_{o(e)}U_e g_{t(e)}^*$. Products follow the walking order. Write $\tau H=N^{-1}\operatorname{Tr}H$. Traces of graph matrices use the entire vertex-colour or edge-colour space.

In a $(q+1)$-regular graph a walk has $q$ choices after its first step. The spatial periodic cubic lattice has $q=5$. A primitive oriented cycle is a cyclically reduced closed walk, modulo cyclic rotation, which is not a proper power. Reversal is a different orientation. In a bipartite graph all closed walks have even length. An even spatial torus avoids odd winding cycles; open boxes have boundary vertices of lower degree.

We use two limits. In the cubic model, take the spatial volume to infinity at fixed Euclidean coupling and fixed walk length before studying large lengths. In the prime-indexed construction, first fix the ordinary prime $p$ and the length, and take a locally tree-like graph limit. These exhaustions have different local geometry. A cubic plaquette through a typical lattice site survives the first limit. A cycle of any fixed length through a typical root disappears in the second.

The W2c-R constant $1/64$ enters only when a preceding result supplies it for its specified free eliminated generator, metric and normalization. A lower spectral bound $\kappa$ gives inverse norm at most $1/\kappa$ on the orthogonal complement of constants. No interacting Wilson constant is substituted for $\kappa$ here. All calculations below that use an interacting fibre inequality display it as a hypothesis.
