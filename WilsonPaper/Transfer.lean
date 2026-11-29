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
module
public import Mathlib

@[expose] public section

open Filter Topology Set Complex
namespace WilsonPaper

noncomputable def regularizedZeta : ℂ → ℂ :=
  Function.update (fun z => (z-1)*riemannZeta z) 1 1

def rightHalf : Set ℂ := {z | 1/2 < z.re}

-- result G.6a
theorem regularizedEntire : Differentiable ℂ regularizedZeta := by
  have off (s : ℂ) (hs : s ≠ 1) : DifferentiableAt ℂ regularizedZeta s := by
    have near : regularizedZeta =ᶠ[𝓝 s] (fun z => (z-1)*riemannZeta z) := by
      filter_upwards [eventually_ne_nhds hs] with z hz
      exact Function.update_of_ne hz _ _
    exact (((differentiableAt_id.sub_const 1).mul
      (differentiableAt_riemannZeta hs))).congr_of_eventuallyEq near
  intro s
  rcases eq_or_ne s 1 with rfl | hs
  · apply (Complex.analyticAt_of_differentiable_on_punctured_nhds_of_continuousAt
      (f:=regularizedZeta) ?_ ?_).differentiableAt
    · filter_upwards [self_mem_nhdsWithin] with z hz
      exact off z hz
    · simpa only [regularizedZeta,continuousAt_update_same] using riemannZeta_residue_one
  · exact off s hs
-- end

-- result G.6b
theorem independentFactor (H L : ℂ → ℂ)
    (hH : AnalyticOnNhd ℂ H rightHalf) (hL : AnalyticOnNhd ℂ L rightHalf)
    (hn : ∀ z ∈ rightHalf, H z≠0)
    (matchAtRight : ∀ z : ℂ, 1<z.re → regularizedZeta z=H z*Complex.exp (L z)) :
    ∀ z ∈ rightHalf, regularizedZeta z≠0 := by
  have analytic : AnalyticOnNhd ℂ (fun z => H z*Complex.exp (L z)) rightHalf :=
    fun z hz => (hH z hz).mul (hL z hz).cexp'
  have h2 : (2:ℂ) ∈ rightHalf := by norm_num [rightHalf]
  have ball : ∀ᶠ z : ℂ in 𝓝 2, 1<z.re :=
    (isOpen_lt continuous_const Complex.continuous_re).mem_nhds (by norm_num)
  have agree := (regularizedEntire.differentiableOn.analyticOnNhd (isOpen_lt continuous_const Complex.continuous_re) : AnalyticOnNhd ℂ regularizedZeta rightHalf).eqOn_of_preconnected_of_eventuallyEq
    analytic (convex_halfSpace_re_gt (1/2)).isPreconnected h2
    (ball.mono (fun z hz => matchAtRight z hz))
  intro z hz
  rw [agree hz]
  exact mul_ne_zero (hn z hz) (Complex.exp_ne_zero _)
-- end

-- result G.8a
theorem zeroExclusionIffRH :
    (∀ s ∈ rightHalf, regularizedZeta s≠0) ↔ RiemannHypothesis := by
  constructor
  · intro exclude s hz htriv h1
    have h0 : s≠0 := by
      rintro rfl
      rw [riemannZeta_zero] at hz
      norm_num at hz
    have hΓ : Complex.Gammaℝ s ≠ 0 := by
      intro he
      obtain ⟨n,hn⟩ := Complex.Gammaℝ_eq_zero_iff.mp he
      cases n with
      | zero => exact h0 (by simpa using hn)
      | succ n => exact htriv ⟨n, by rw [hn,Nat.cast_succ]; ring⟩
    have completeZero : completedRiemannZeta s=0 := by
      rw [riemannZeta_def_of_ne_zero h0,div_eq_zero_iff] at hz
      exact hz.resolve_right hΓ
    have reflected : riemannZeta (1-s)=0 := by
      rw [riemannZeta_def_of_ne_zero (sub_ne_zero.mpr h1.symm),
        completedRiemannZeta_one_sub,completeZero,zero_div]
    apply le_antisymm
    · by_contra! high
      apply exclude s high
      simp [regularizedZeta,Function.update_of_ne h1,hz]
    · by_contra! low
      have high : 1-s ∈ rightHalf := by
        change 1/2 < (1-s).re
        rw [Complex.sub_re,Complex.one_re]; linarith
      have hr : 1-s ≠ 1 := by intro he; apply h0; linear_combination -he
      exact exclude (1-s) high (by simp [regularizedZeta,Function.update_of_ne hr,reflected])
  · intro rh s hs
    rcases eq_or_ne s 1 with rfl | h1
    · simp [regularizedZeta]
    · rw [regularizedZeta,Function.update_of_ne h1]
      apply mul_ne_zero (sub_ne_zero.mpr h1)
      intro hz
      have hn : ¬∃ n : ℕ, s = -2*(n+1) := by
        rintro ⟨n,rfl⟩
        change 1/2 < ((-2 : ℂ)*(n+1)).re at hs
        simp [Complex.mul_re] at hs
        linarith [Nat.cast_nonneg (α:=ℝ) n]
      exact (show 1/2<s.re from hs).ne' (rh s hz hn h1)
-- end

-- result G.8b
theorem factorTransferIffRH :
    (∃ H L : ℂ → ℂ, AnalyticOnNhd ℂ H rightHalf ∧ AnalyticOnNhd ℂ L rightHalf ∧
      (∀ z ∈ rightHalf, H z≠0) ∧
      ∀ z : ℂ, 1<z.re → regularizedZeta z=H z*Complex.exp (L z)) ↔ RiemannHypothesis := by
  constructor
  · rintro ⟨H,L,hH,hL,hn,hm⟩
    exact zeroExclusionIffRH.mp (independentFactor H L hH hL hn hm)
  · intro rh
    refine ⟨regularizedZeta,fun _ => 0,regularizedEntire.differentiableOn.analyticOnNhd (isOpen_lt continuous_const Complex.continuous_re),
      analyticOnNhd_const,zeroExclusionIffRH.mpr rh,?_⟩
    intro z _
    simp
-- end
end WilsonPaper

