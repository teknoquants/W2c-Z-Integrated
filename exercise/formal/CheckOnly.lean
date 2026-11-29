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

#check W2cZ.finiteEnergyPositive
#print axioms W2cZ.finiteEnergyPositive

#check W2cZ.exteriorQuadratic
#print axioms W2cZ.exteriorQuadratic

#check W2cZ.primitiveError
#print axioms W2cZ.primitiveError

#check W2cZ.patchEnergy
#print axioms W2cZ.patchEnergy

#check W2cZ.normalizedVariance
#print axioms W2cZ.normalizedVariance

#check W2cZ.bassReciprocity
#print axioms W2cZ.bassReciprocity

#check W2cZ.plateauEndpointError
#print axioms W2cZ.plateauEndpointError

#check W2cZ.smallCorrectionIff
#print axioms W2cZ.smallCorrectionIff

#check W2cZ.sqrtScaleCorrection
#print axioms W2cZ.sqrtScaleCorrection

#check W2cZ.treeTraceLimit
#print axioms W2cZ.treeTraceLimit

#check W2cZ.collapsedFactor
#print axioms W2cZ.collapsedFactor

#check W2cZ.collapsedZeroFree
#print axioms W2cZ.collapsedZeroFree

#check W2cZ.canonicalPostulate
#print axioms W2cZ.canonicalPostulate

#check W2cZ.zeroWeightedSum
#print axioms W2cZ.zeroWeightedSum

#check W2cZ.noPlateauApproximation
#print axioms W2cZ.noPlateauApproximation

#check W2cZ.actualZetaExclusion
#print axioms W2cZ.actualZetaExclusion

#check W2cZ.canonicalEmbeddingIff
#print axioms W2cZ.canonicalEmbeddingIff
