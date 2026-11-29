# W2c-Z · Wilson cycles and arithmetic primes

Start with **documents/W2c-Z-Exercise.docx** or its PDF. The exercise contains 44 worked targets in Units A–G, four figures, numerical tables, a claim index, the complete Lean developments, references and the MIT license. The shorter **documents/W2c-Z-White-Paper.pdf** presents the main theorems and proofs. Both Word documents use a light editing page and native editable equations. The PDFs use black pages and selectable light equations. Repository: <https://github.com/teknoquants/W2c-Z-Integrated>. DOI: <https://doi.org/10.5281/zenodo.24647933>.

The prime-indexed construction uses per-oriented-link normalization followed by a locally tree-like limit at each fixed prime. All its fixed-length Wilson coefficients vanish. It therefore forces the holomorphic correction to equal the regularized arithmetic zeta function. The interacting conditional variance estimate has an explicit Poincaré premise. The sharp Wilson Lifshitz tail, an independent arithmetic transfer, and a hosted Lean run are open or pending as indicated in the target index.

## Quick verification

Extract the complete ZIP. Run commands **inside the W2c-Z directory**. The numerical scripts were run with CPython 3.12 on Linux and the pinned versions in `requirements.txt`. Install these in a virtual environment on a new machine.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/reproduce.py verify
```

The command checks released SHA-256 hashes, all locked Lean declaration texts and the saved local transcript, then reruns 451 tests tagged to the 44 targets. Replay uses no network or Lean process. Results include checks of finite analogues, examples and assumptions; the target index describes the written proof for each analytic claim.

## Independent recomputation

```sh
python scripts/reproduce.py all
python scripts/reproduce.py lean
python scripts/reproduce.py documents
```

The first command regenerates the finite simulations, spectra, arithmetic, validations, figures and generated evidence tables. Use a separate extracted copy: regeneration writes the data paths. Install a C++17 compiler for the Hardy-Z scanner. For the second command first install the Lean toolchain and Mathlib dependencies in `formal/README.md`. For the third command install Pandoc and LibreOffice with common Unicode text and math fonts. Floating-point eigenspaces and Monte Carlo diagnostics can vary by BLAS, platform and package version.

## Archive map

| Directory | Contents |
|---|---|
| documents | Editable exercise and shorter research paper, plus matching PDFs |
| manuscript | Authoring sources for all seven units, result index, paper and references |
| formal | Four locked Lean modules, stand-alone check-only packet, Lake project and pinned manifest |
| scripts | Python numerical drivers, validation and document reproducibility; C++ zero scanner |
| records | Unedited local Lean return, build and run logs, tagged Python results |
| data | 36 raw chain records, replayable spatial slices, arithmetic and graph outputs |
| figures | Four publication figures regenerated from the data |

`SHA256SUMS.release` lists the released files. `LICENSE` contains the full MIT license. The local return is `records/final.local.out`. The local transcript is included. An author-run hosted transcript is pending.

## Licence

Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
