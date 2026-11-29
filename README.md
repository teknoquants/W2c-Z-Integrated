# Wilson Cycles and the Riemann Hypothesis

**W2c-Z · Integrated research paper and complete exercise · Vienna, 28 November 2026**

Read the [white paper (PDF)](publication/Wilson-Cycles-and-the-Riemann-Hypothesis.pdf) or open the [editable Word edition](publication/Wilson-Cycles-and-the-Riemann-Hypothesis.docx). Both have black pages. The linked table of contents follows the cover in the integrated edition. The [result index](INDEX.md) gives the PDF page and separate statement and proof line ranges for every Lean declaration. The [mathematical crosswalk](integration/MATHEMATICAL-CROSSWALK.md) traces the 44 exercise targets to the paper and records the scope of each addition.

## Mathematics

The conditional fine-field exterior measure determines the main term in the finite graph prime-cycle count. After subtraction, the error per oriented link has order \(r^{n/2}/n\) for scalar non-backtracking radius \(r>1\). Companion C.1 reconciles the two source normalizations. Two fibres may have the same gap \(1/64\) and different conditional means. An independent coarse prediction of the Wilson exterior law remains open.

The paper proves that the stated square-root error for the ordinary Chebyshev function implies the Riemann hypothesis. The application to Wilson-derived coefficients requires a bound for their cumulative discrepancy with the von Mangoldt weights. The exercise contributes the finite-volume experiments, large-volume arguments and prime-indexed model that test what such a bound would require.

## Find the code

| Path | Contents |
|---|---|
| [scripts](scripts/) | The paper's Python source-and-proof validator, numerical examples and prime-power sieve |
| [exercise/scripts](exercise/scripts/) | All 11 exercise Python scripts, including validation, packet and returned-transcript checks, numerical sampling, and the C++ zero scanner alongside them |
| [WilsonPaper](WilsonPaper/) | Ten Lean modules for the paper's 69 named results |
| [exercise/formal/W2cZ](exercise/formal/W2cZ/) | The four original locked exercise modules containing 17 additional named theorems |
| [exercise/formal](exercise/formal/) | The exercise Lake project, frozen statement templates and stand-alone check-only packet |
| [integration/verify.py](integration/verify.py) | One command for both projects, the document, the numerical checks and the archive inventory |
| [exercise/data](exercise/data/) | Raw chain records, 36 spatial slices, spectra, arithmetic tables and zero brackets |
| [exercise/manuscript](exercise/manuscript/) | Source exercise derivations, seven units, evidence, references and claim index |
| [exercise/documents](exercise/documents/) | Original exercise and historical research draft in Word and PDF |
| [originals](originals/) | Both source editions with the revised licence and release links. The provenance record gives the checksums of the uploads and of these redistributed copies. |
| [integration/records](integration/records/) | Source hashes and comparisons, fresh local kernel records and verification evidence |
| [authoring](authoring/) | Editable publication sources and generators, including its cover, equations, four figures and release builder |

There are 86 Lean declarations in two namespaces. The complete code for each, a mathematical statement, a written proof and two exact source references appear in the active paper. The formal claims have the scope of their displayed hypotheses. The 451 tagged exercise checks replay finite calculations, examples and recorded evidence across all 44 targets.

## Verify the download

Use Python 3.12 and the versions in **exercise/requirements.txt**. From the extracted **W2c-Z-Integrated/** directory run:

~~~sh
python3 -m pip install -r exercise/requirements.txt
python3 integration/verify.py
~~~

The command verifies the combined SHA-256 manifest, checks the two redistributed source ZIPs, replays both sets of formal records, matches the printed statements and proof listings, checks the black PDF pages, runs all 451 exercise checks in a temporary copy, and independently recalculates the paper's finite examples including the sieve through 100,000,000. The records for the paper and exercise have different namespaces.

For a fresh local Lean check, install the exact toolchain in **lean-toolchain**, Lean **4.36.0**, and run:

~~~sh
python3 integration/verify.py --lean
~~~

The script builds both Lake projects in temporary working copies and compares their fresh local returns with the two archived transcripts. It can reuse an installed Mathlib v4.36.0 package cache with **--packages /absolute/path/to/.lake/packages**. A first build without a cache needs access to the pinned dependencies. The original targets, calculation-specific regeneration commands and optional full simulations are documented in [the exercise README](exercise/README.md). A hosted Lean transcript has not been supplied.

## Rebuild the active publication

Install Pandoc, LibreOffice and the authoring dependencies. Run from the project root:

~~~sh
python3 -m pip install -r requirements-authoring.txt
python3 authoring/build_paper.py
python3 authoring/release.py ../W2c-Z-Integrated-White-Paper-and-Exercise.zip
~~~

The combined Word edition retains native Office Math and provides light-ink formula images for readers that use its compatibility representation. The PDF contains selectable mathematical text and result bookmarks. The earlier documents and archives retain their historical presentation. Original sources and all new publication scripts are supplied under the [MIT License](LICENSE).

GitHub  <https://github.com/teknoquants/W2c-Z-Integrated>  
DOI  <https://doi.org/10.5281/zenodo.24647933>

## Licence

Each file in the release and both enclosed ZIPs also carries the full licence in its ZIP member comment. This preserves the contents of the numerical data, build records and other machine-readable files.

Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
