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
theorem finiteEnergyPositive (β : ℝ) (P m : ℕ) (ball : ℝ) (hb : 0 < ball) :
    0 < Real.exp (-2 * β * P) * ball ^ m := -- proof begin
by positivity
-- proof end

theorem exteriorQuadratic (r q lam : ℝ) (hr : 0 < r)
    (eqn : r^2 - lam*r + q = 0) :
    lam^2 - 4*q = (r - q/r)^2 := -- proof begin
by
  field_simp
  nlinarith [congrArg (fun v : ℝ => v*v) (show lam*r = r^2+q by linarith)]
-- proof end

theorem primitiveError (n : ℕ) (hn : 0 < n) (S M T : ℂ) (a b : ℝ)
    (hbulk : ‖T - (n : ℂ)*M‖ ≤ a) (hreps : ‖(n : ℂ)*S - T‖ ≤ b) :
    ‖S - M‖ ≤ (a+b)/(n : ℝ) := -- proof begin
by
  have hp : (0 : ℝ) < n := by exact_mod_cast hn
  apply (le_div_iff₀ hp).2
  calc
    ‖S-M‖ * (n : ℝ) = ‖(n : ℂ)*(S-M)‖ := by simp [mul_comm]
    _ = ‖((n : ℂ)*S-T) + (T-(n : ℂ)*M)‖ := by congr 1; ring
    _ ≤ ‖(n : ℂ)*S-T‖ + ‖T-(n : ℂ)*M‖ := norm_add_le _ _
    _ ≤ a+b := by linarith
-- proof end

theorem patchEnergy (s t : ℝ) : (s+t)^2 ≤ 2*s^2+2*t^2 := -- proof begin
by nlinarith [sq_nonneg (s-t)]
-- proof end

theorem normalizedVariance (variance x c L K : ℝ) (hc : 0<c) (hL : 0<L)
    (h : c*L*variance ≤ 8*x*K) : variance ≤ 8*x*K/(c*L) := -- proof begin
by
  apply (le_div_iff₀ (mul_pos hc hL)).2
  nlinarith only [h]
-- proof end

theorem bassReciprocity (q lam u : ℂ) (hq : q ≠ 0) (hu : u ≠ 0) :
    1-lam*u+q*u^2 = q*u^2*(1-lam/(q*u)+q*(1/(q*u))^2) := -- proof begin
by field_simp; ring
-- proof end
end W2cZ
