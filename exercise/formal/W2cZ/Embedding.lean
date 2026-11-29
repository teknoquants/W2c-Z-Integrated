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
import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.NumberTheory.Chebyshev
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.Tactic
open Filter Topology Asymptotics
namespace W2cZ
structure PostulateZ (D : Set ℂ) (regularized localFactor : ℂ → ℂ) where
  H : ℂ → ℂ
  analytic : DifferentiableOn ℂ H D
  nonvanishing : ∀ s ∈ D, H s ≠ 0
  factorization : ∀ s ∈ D, regularized s = H s * localFactor s

theorem treeTraceLimit (moment : ℕ → ℂ) (bad : ℕ → ℝ) (p n : ℕ)
    (hbound : ∀ k, ‖moment k‖ ≤ (p : ℝ)^n * bad k)
    (hbad : Tendsto bad atTop (𝓝 0)) : Tendsto moment atTop (𝓝 0) := -- proof begin
by
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero (fun k => norm_nonneg _) hbound
  simpa using (tendsto_const_nhds (x := (p : ℝ)^n)).mul hbad
-- proof end

theorem collapsedFactor (D : Set ℂ) (reg fac : ℂ → ℂ)
    (Z : PostulateZ D reg fac) (htree : ∀ s ∈ D, fac s = 1) :
    ∀ s ∈ D, reg s = Z.H s := -- proof begin
by
  intro s hs
  simpa [htree s hs] using Z.factorization s hs
-- proof end

theorem collapsedZeroFree (D : Set ℂ) (reg fac : ℂ → ℂ)
    (Z : PostulateZ D reg fac) (htree : ∀ s ∈ D, fac s = 1) :
    ∀ s ∈ D, reg s ≠ 0 := -- proof begin
by
  intro s hs
  rw [collapsedFactor D reg fac Z htree s hs]
  exact Z.nonvanishing s hs
-- proof end

theorem canonicalPostulate (D : Set ℂ) (reg : ℂ → ℂ)
    (ha : DifferentiableOn ℂ reg D) (hn : ∀ s ∈ D, reg s ≠ 0) :
    Nonempty (PostulateZ D reg (fun _ => 1)) := -- proof begin
by
  exact ⟨⟨reg, ha, hn, fun s _ => (mul_one (reg s)).symm⟩⟩
-- proof end

theorem zeroWeightedSum (s : Finset ℕ) (w : ℕ → ℂ) :
    (∑ p ∈ s, w p * (0 : ℂ)) = 0 := -- proof begin
by simp
-- proof end
end W2cZ
