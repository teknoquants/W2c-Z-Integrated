# Finite examples and the proof record

The finite computations here accompany the proofs. The directed-edge enumeration uses integer coordinates, the orbit eigenvector uses rational pairs in $\mathbb Q(\sqrt{10})$, and the zeta benchmark uses a positive convergent series with an explicit integral tail estimate. A reproducible floating-point entry is identified as such.

| Result | Input | Reproduced result |
|:--|:--|:--|
| B.1a–B.1c | Oriented triangle, one edge with $SU(2)$ transport $\operatorname{diag}(i,-i)$ | The normalized rooted trace is zero at length 3, $-6$ at 6 and $6$ at 12. |
| B.6b–B.6c | Open box $\{0,1,2\}^3$ | 27 vertices and 108 directed edges; six counting rows; spectral radius $\sqrt{10}$. |
| C.6b | Two-point fibres, $p=1/4$ and $3/4$ | Both have gap $1/64$; the indicator means differ by $1/2$. |
| F.1b | Integer least common multiple and prime powers | $\psi(10)=\log2520$; a floating-point prime-power sieve gives $\psi(10^8)\simeq99{,}998{,}242.79662678$. |
| F.2 | Reported values rounded to $0.5408$ and $0.5976$ | The rounding-only interval for the difference is $[0.0567,0.0569]$. |
| G.7 | Initial 3,000 terms of $\zeta(4)=\sum_{n\geq1}n^{-4}$ | $\log(3\zeta(4))$ rounds to $1.177722$ at six decimals. |

The target in the last line is computed independently. The comparison fit $0.000004$ is an input from the exercise. Its rounding discrepancy has a proof in G.7. The 36 chain records and spatial slices, the numerical zero brackets, and the 451 tagged checks are included under **exercise/**. The zero scanner records floating-point bracket endpoints. Any certified sign at an endpoint needs an independent enclosure.

EVIDENCEMARK

# Reproducing the proofs

The proof project imports Mathlib v4.36.0 and pins it to commit **fc4f59e577feb1a4956671bc04ac18aaaf8cd842**. The recorded environment is Lean 4.36.0. The files in **WilsonPaper/** contain the declarations printed above, and **Audit.lean** requests a type and axiom report for each one. **records/final.local.out** preserves the output of the local Lean run.

The build command is **python3 scripts/validate.py build**. A first build in a fresh checkout requires the pinned toolchain and Mathlib dependencies; the README gives the setup command. The replay command **python3 scripts/validate.py replay** checks both citations for each result and compares each Word listing with the exact source text. **python3 scripts/finite_checks.py** independently computes the examples in the table. A quick mode skips the $10^8$ sieve.

The 69 main declarations cover all 44 numbered exercise targets. The 17 companion declarations retain their separate namespace and frozen statements. **python3 integration/verify.py** verifies the 86 listings, their 172 references, both local transcripts and the tagged Python suite. Each published implication is checked with every premise shown. The axiom reports use only Lean's standard propositional extensionality, classical choice and quotient soundness, in the combination printed for each declaration. The extent of formalization is defined by the statement itself. In particular, the bound on the prime-coefficient mismatch in G.8h remains an input to the Wilson application.

# Definitions used by the listings

The following source excerpts give the project-specific definitions referenced in the proofs. Imported standard notions, including **Chebyshev.psi**, **ArithmeticFunction.vonMangoldt**, **riemannZeta** and **RiemannHypothesis**, have their Mathlib meanings. Matrix and measure symbols throughout use the same pinned library.

DEFINITIONMARK

# References and repository

1. **W2c-Z exercise.** Supplied exercise, Units A–G. The source edition is preserved at **exercise/documents/W2c-Z-Exercise.pdf**. The inherited 44 target identifiers index the results in this edition. The rebuilt W2c-R prompt supplies the earlier Gaussian certificate and normalization discussed in the introduction.
2. **A. Terras.** *Zeta Functions and Chaos*. MSRI lecture notes, 2009. Graph zeta functions, determinant formulas and the graph Riemann hypothesis. <https://mathweb.ucsd.edu/~aterras/msripaper.pdf>
3. **P. Rebeschini and R. van Handel.** *Comparison Theorems for Gibbs Measures*. Local specifications and the Dobrushin comparison method. <https://web.math.princeton.edu/~rvan/dobrushin130819.pdf>
4. **NIST Digital Library of Mathematical Functions.** Chapter 25, §25.16(i), especially equation 25.16.4. The equivalence with the Chebyshev error for every positive $\varepsilon$ is stated there. <https://dlmf.nist.gov/25.16>
5. **Clay Mathematics Institute.** *Riemann Hypothesis*. Statement and mathematical context for the ordinary zeta problem. <https://www.claymath.org/millennium/riemann-hypothesis/>
6. **The Mathlib Community.** *Mathlib for Lean 4*, pinned release v4.36.0. The sources used here include the Riemann zeta function and its functional equation, the von Mangoldt Dirichlet series, the prime number theorem, and the Mellin transform. <https://github.com/leanprover-community/mathlib4>

**Project repository**   <https://github.com/teknoquants/W2c-Z-Integrated>

**Archival identifier**   <https://doi.org/10.5281/zenodo.24647933>

# Exercise references

EXBIBMARK

# Licence

Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
