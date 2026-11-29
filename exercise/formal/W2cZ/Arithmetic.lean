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
theorem plateauEndpointError (a b y e : ℝ)
    (ha : |a-y| ≤ e) (hb : |b-y| ≤ e) : b-a ≤ 2*e := -- proof begin
by
  obtain ⟨ha₁, ha₂⟩ := abs_le.mp ha
  obtain ⟨hb₁, hb₂⟩ := abs_le.mp hb
  linarith
-- proof end

theorem smallCorrectionIff (w scale : ℝ → ℝ)
    (hw : w =O[atTop] scale) :
    (fun x => Chebyshev.psi x - (x + w x)) =O[atTop] scale ↔
    (fun x => Chebyshev.psi x - x) =O[atTop] scale := -- proof begin
by
  constructor
  · intro h
    convert h.add hw using 1
    ext x
    ring
  · intro h
    convert h.sub hw using 1
    ext x
    ring
-- proof end

theorem sqrtScaleCorrection (w : ℝ → ℝ) (ε : ℝ) (hε : 0 ≤ ε)
    (hw : w =O[atTop] (fun x : ℝ => x ^ (1/2 : ℝ))) :
    (fun x => Chebyshev.psi x - (x + w x)) =O[atTop] (fun x : ℝ => x ^ (1/2+ε : ℝ)) ↔
    (fun x => Chebyshev.psi x - x) =O[atTop] (fun x : ℝ => x ^ (1/2+ε : ℝ)) := -- proof begin
by
  apply smallCorrectionIff
  apply hw.trans
  apply IsBigO.of_bound'
  filter_upwards [eventually_ge_atTop (1 : ℝ)] with x hx
  have hp : 0 ≤ x := by linarith
  simp only [Real.norm_eq_abs, abs_of_nonneg (Real.rpow_nonneg hp _)]
  apply Real.rpow_le_rpow_of_exponent_le hx
  linarith
-- proof end
end W2cZ
