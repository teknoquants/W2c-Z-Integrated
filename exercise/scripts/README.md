# Python and numerical source

| Script | Role and entry point |
|---|---|
| reproduce.py | Single command for hash and validation replay, full numerical regeneration, Lean, or document builds |
| wilson.py | Four-dimensional checkerboard heat-bath updates and over-relaxation; SU(2) and SU(3); all sweeps and final spatial slices |
| graph_ops.py | Sparse covariant adjacency and Hashimoto matrices, switched regular graphs and exact sampling on edge-disjoint Wilson faces |
| spectral_lab.py | Parts `box`, `haar`, `pinned`, `prime` and `slices`, run together or individually |
| critical_zeros.cpp | C++17 Hardy-Z zero scanner with Euler–Maclaurin, bracket and refinement output |
| arithmetic_lab.py | Arithmetic sieve, prime-power sums, zero counts, mpmath checks and explicit-formula reconstructions |
| validate.py | Independent tagged assertions across A–G; writes records/validation.csv |
| make_packet.py | Assemble and export the stand-alone check-only packet from the locked source |
| check_return.py | Check a local or hosted returned transcript against the exact packet and all saved printed theorem types |
| formal_audit.py | Byte-for-byte header and packet comparison, full theorem inventory and permitted-axiom audit |
| evidence.py | Regression-window calculations, four plots and publication tables from raw CSVs |
| documents.py | Word and PDF generation from manuscript, tables and full Lean sources |

The full MIT license is included in each source. Run numerical modules from the release root. Use `python scripts/reproduce.py verify` for the default check. Validation of open targets concerns their model, assumptions, diagnostic or example and reports no proof of the conjecture.

## Licence

Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
