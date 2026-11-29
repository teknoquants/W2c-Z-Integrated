# Data dictionary

| Files | Key and meaning |
|---|---|
| chain_*.csv | One row per chain. N, L, beta, hot/cold start, deterministic seed, burn and retained counts, mean plaquette, integrated autocorrelation diagnostic, within-chain standard error and a column for every sweep |
| slices/*.npz | Final spatial links at fourth coordinate zero in the corresponding 4D chain. Shape (3,L^3,N,N); positive directions then vertex order with final spatial index fastest. Compressed complex64; L, N, beta and seed included |
| haar_spectra.csv | 48 independent Haar-link fields on even spatial tori. Largest adjacency eigenvalue, Euclidean residual and indicator for the tree edge |
| open_bass.csv | Open 3^3 scalar radius and twisted SU(2) relative determinant and parity-Schur errors at three complex u |
| wilson_tail.csv, tail_fits.csv | Twelve lowest covariant Laplacian eigenvalues per saved field, sorted with matching residuals. Two descriptive rank-window fits for each slice |
| pinned_F4.csv | 40 independent Haar-fibre draws per (L,N), retained products identity, F4 normalized per unoriented link |
| prime_local.csv, prime_fit.csv | For each p,N and graph/field seed: graph size, face count, s and log determinant per oriented link and colour. Weights, test/train split and absolute errors on fitted mean data |
| zero_ordinates.csv | 10,000 numbered positive zeros on the critical line: computed ordinate and sign-change mesh bracket |
| zero_crosscheck.csv, zero_count.csv | Independent mpmath comparisons at eight indices and total zero count at four heights |
| arithmetic.csv, plateaus.csv | Prime-power log sums at half-integers, truncations using 100 / 1,000 / 10,000 positive zeros, and geometric plateau minimax errors |

All pseudorandom seeds are in the tables or the named scripts. The finite cubic lattices in the gauge simulations have four Euclidean dimensions. Separate spatial spectral computations have three. Finite-graph prime probes use explicitly supplied edge-disjoint square faces and beta=1. Release code, numerical records and accompanying documentation carry the MIT license in the root LICENSE.

## Licence

Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
