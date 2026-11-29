/-
Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
-/
import W2cZ.Arithmetic
import W2cZ.Embedding

open Filter Topology
namespace W2cZ

noncomputable def regularizedZeta (s : ℂ) : ℂ :=
  if s = 1 then 1 else (s - 1) * riemannZeta s

def rightHalf : Set ℂ := {s | (1/2 : ℝ) < s.re}

theorem noPlateauApproximation (a b y scale : ℕ → ℝ) (d : ℝ) (hd : d ≠ 0)
    (hj : Tendsto (fun k => (b k-a k)/scale k) atTop (𝓝 d))
    (ha : Tendsto (fun k => (a k-y k)/scale k) atTop (𝓝 0)) :
    ¬ Tendsto (fun k => (b k-y k)/scale k) atTop (𝓝 0) := -- proof begin
by
  intro hb
  have hzero : Tendsto (fun k => (b k-a k)/scale k) atTop (𝓝 0) := by
    convert hb.sub ha using 1
    · ext k
      ring
    · simp
  exact hd (tendsto_nhds_unique hj hzero)
-- proof end

theorem actualZetaExclusion (fac : ℂ → ℂ)
    (Z : PostulateZ rightHalf regularizedZeta fac)
    (htree : ∀ s ∈ rightHalf, fac s = 1) (s : ℂ)
    (hs : (1/2 : ℝ) < s.re) (h1 : s ≠ 1) : riemannZeta s ≠ 0 := -- proof begin
by
  have h := collapsedZeroFree rightHalf regularizedZeta fac Z htree s hs
  intro hz
  apply h
  simp [regularizedZeta, h1, hz]
-- proof end

theorem canonicalEmbeddingIff
    (ha : DifferentiableOn ℂ regularizedZeta rightHalf) :
    Nonempty (PostulateZ rightHalf regularizedZeta (fun _ => 1)) ↔
      ∀ s ∈ rightHalf, regularizedZeta s ≠ 0 := -- proof begin
by
  constructor
  · rintro ⟨Z⟩
    exact collapsedZeroFree rightHalf regularizedZeta (fun _ => 1) Z (fun _ _ => rfl)
  · exact canonicalPostulate rightHalf regularizedZeta ha
-- proof end
end W2cZ
