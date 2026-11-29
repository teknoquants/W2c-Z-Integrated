# F  Independent numerical and formal evidence

A recorded calculation can answer a finite question precisely. A proof must also cover the parameters beyond the recorded range. This unit gives independent routes to check the finite evidence and identifies the pieces of the mathematical arguments checked by Lean.

## F.1  Chebyshev's function and the first ten thousand zeta zeros

**Experiment.** Compute $\psi$ through $10^8$, then test how a finite explicit formula behaves. **Numerical.** An odd-only sieve produces 5,761,455 primes up to $10^8$. Sum $\log p$ once for each prime, and again for each higher power $p^j\le x$. The resulting value at $10^8$ is $99\,998\,242.79662679$. A half-integer comparison avoids the half-jump convention at prime powers. At $x=99\,999\,999.5$, the 10,000-zero truncation gives $99\,998\,374.63030024$; the discrepancy is about $131.83$. At individual $x$, increasing the truncation need not decrease the error monotonically.

The C++ routine evaluates Hardy's real $Z(t)$ by Euler–Maclaurin summation for $\zeta(1/2+it)$ and a Stirling expansion for the phase. A mesh of spacing $0.07$ supplies sign-change brackets. A safeguarded secant iteration refines the roots. The 10,000th ordinate is $9877.78265400550$. Independent mpmath evaluations cross-check eight indices and counts of all zeros through four heights, including 10,000 zeros up to height 9878. Each bracket and each cross-check is included. These are floating-point calculations. The classical comparison data are independently available from Odlyzko [12].

For $x>1$ away from a prime-power jump, the symmetric explicit formula has main term $x-\log(2\pi)-\frac12\log(1-x^{-2})$. Subtract $2\Re\sum_{0<\gamma\le T}x^{1/2+i\gamma}/(1/2+i\gamma)$ for the computed, finite critical-line ordinates. The output table uses 100, 1,000 and 10,000 positive zeros at each of 120 half-integers. The limiting explicit formula sums over all nontrivial zeros with symmetric truncation. Bounds for the omitted tail are indispensable for an all-$x$ theorem [7].

## F.2  Gauge and finite-graph evidence

**Experiment.** Reproduce the plaquette means, adjacency edges, conditional trace samples and five-prime test. **Numerical.** The archive includes every sweep mean, the 36 last time slices in compressed complex single precision, 48 independent Haar-field top eigenpairs, twelve small covariant Laplacian eigenvalues and residuals per saved Wilson slice, and 240 independent pinned-Haar samples. Full-precision simulation states are used to compute plaquettes; spectral analysis reloads the published slices. Open-box determinant and Schur tests use complex double precision. The near-edge fits use finite-rank empirical IDS values and are explicitly labelled as diagnostics.

Two starts at the same coupling are separate chains. The integrated autocorrelation estimate starts at $1/2$ and adds positive sample autocorrelations up to the first nonpositive lag, before half the sample length. With six retained draws at $\beta=0.01,6$ or 24 at $\beta=12N$, this is only a short-chain diagnostic. Finite Euclidean time, finite volume, sparse eigenvalue residuals and equilibration are separate sources of uncertainty. For example, at $N=3$, $L=16$, $\beta=6$, the measured plaquettes are 0.5408 (hot) and 0.5976 (cold). This separation is directly visible at every tested size. Eigenpair residuals control the reported Ritz pairs; completeness at a multiple eigenvalue would need separate certification. The limiting edge probability and Lifshitz exponent remain unresolved.

## F.3  The Lean development

**Formal exercise.** Verify the premises of each declaration before looking at its proof. **Locally kernel-checked.** Four locked modules use Lean 4.36.0 and Mathlib v4.36.0. Their 17 theorems include the finite exterior-error inequality, the plateau obstruction, the square-root correction equivalence for the actual arithmetic function, the bad-ball limit step and the consequence of the factorization for the actual zeta function. Each module also records which facts enter as hypotheses. The stand-alone packet contains every proof and a type and axiom query for each theorem. It requires the pinned Mathlib environment.

The audit compares every source outside marked proof bodies byte for byte with its locked template. It checks the SHA-256 digests, the full packet and the order and content of all 17 axiom reports. The permitted kernel axioms are `propext`, `Classical.choice` and `Quot.sound`. The canonical local run is `records/final.local.out`. An author-run hosted transcript is pending. The appendix reproduces all four Lean developments in editable form.

## F.4  Python validation and scope

**Exercise.** Reproduce the record and try a deliberate perturbation in a working copy. **Reproducible.** From the root run `python scripts/validate.py` with the declared dependencies. The suite independently enumerates primitive oriented cycles on a small twisted graph, tests the power trace through length eight, evaluates Bass and Schur determinants in two matrix representations, checks an exact symbolic Perron vector, replays the numerical tables, and checks frozen Lean evidence without calling Lean. The release records 451 checks across all 44 targets. Each check has a target tag, description and outcome in `records/validation.csv`.

For a quick negative control, change one entry of `explicit_10000` in the first row of a copy of `data/arithmetic.csv`. The validation fails at that half-integer if the perturbation exceeds its tolerance. Independently changing a theorem header in a working copy of the formal sources causes declaration replay to fail. The document's claim index assigns written proofs and open questions their own status; replaying numbers cannot discharge a universally quantified research hypothesis.

## F.5  Release and citation

**Release exercise.** Extract the ZIP and start with its root README. From that directory run `python scripts/reproduce.py verify` to check hashes, the locked packet and tagged numerical checks. Run `python scripts/reproduce.py all` to regenerate the simulations, arithmetic and figures in an extracted working copy. To rebuild Lean independently, enter `formal`, fetch the Mathlib cache if needed, and run `lake build`. The packet and the raw return are included so replay can run without a network connection once the Python dependencies are installed.

The archive includes an editable exercise, a research paper distilled from it, PDFs, mathematical source, the complete local Lean code and Python validators, seeds, measurements, figures, and a SHA-256 manifest. MIT terms appear in the source files and at the end of both documents. GitHub <https://github.com/teknoquants/W2c-Z-Integrated> and DOI <https://doi.org/10.5281/zenodo.24647933> are the release identifiers.

## Licence

Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
