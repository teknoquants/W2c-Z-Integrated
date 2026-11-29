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

open Filter Topology MeasureTheory Finset
open scoped BigOperators
namespace WilsonPaper

-- result C.1a
theorem shorterCycleBound (R : ℝ) (hR : 1 < R) (n : ℕ) :
    (∑ j ∈ range (n/2), (R^2)^(j+1)) ≤ (R^2/(R^2-1))*R^n := by
  have hr : 1 < R^2 := by nlinarith [sq_nonneg (R-1)]
  have hv : (R^2)^(n/2) ≤ R^n := by
    rw [← pow_mul]
    exact pow_le_pow_right₀ hR.le (by omega)
  simp_rw [pow_succ (R^2)]
  rw [← sum_mul,geom_sum_eq (ne_of_gt hr)]
  have hnon : 0 ≤ R^2 := sq_nonneg _
  have hmul := mul_le_mul_of_nonneg_right hv hnon
  field_simp [ne_of_gt (sub_pos.mpr hr)]
  nlinarith
-- end

-- result C.1b
theorem exteriorCycleEstimate {I : Type*} (bulk : Finset I) (z : I → ℂ)
    (R : ℝ) (hR : 1 < R) (n : ℕ) (hn : 0 < n) (S M rep : ℂ)
    (D : ℝ) (hD : 0 ≤ D) (hc : (bulk.card : ℝ) ≤ D)
    (hb : ∀ i ∈ bulk, ‖z i‖ ≤ R)
    (htrace : (n:ℂ)*(S-M) = (∑ i ∈ bulk, z i^n)-rep)
    (hreps : ‖rep‖ ≤ D * ∑ j ∈ range (n/2), (R^2)^(j+1)) :
    ‖S-M‖ ≤ (1+R^2/(R^2-1))*D*R^n/n := by
  have hp : (0:ℝ) < n := by exact_mod_cast hn
  have hB : ‖∑ i ∈ bulk, z i^n‖ ≤ D*R^n := calc
    _ ≤ ∑ i ∈ bulk, ‖z i^n‖ := norm_sum_le _ _
    _ ≤ ∑ _i ∈ bulk, R^n := sum_le_sum (fun i hi => by
      rw [norm_pow]; exact pow_le_pow_left₀ (norm_nonneg _) (hb i hi) _)
    _ ≤ _ := by simpa using mul_le_mul_of_nonneg_right hc (pow_nonneg (le_trans zero_le_one hR.le) n)
  have hP := hreps.trans (mul_le_mul_of_nonneg_left (shorterCycleBound R hR n) hD)
  apply (le_div_iff₀ hp).2
  calc
    ‖S-M‖*(n:ℝ) = ‖(n:ℂ)*(S-M)‖ := by simp [mul_comm]
    _ ≤ ‖∑ i ∈ bulk, z i^n‖ + ‖rep‖ := by rw [htrace]; exact norm_sub_le _ _
    _ ≤ _ := by linarith only [hB,hP]
-- end

-- result C.2
theorem twoLinkRoot (t q : ℝ) (hq : 0 < q) (ht : 4*q < t) :
    let b := (Real.sqrt t + Real.sqrt (t-4*q))/2
    Real.sqrt q < b ∧ b^2-Real.sqrt t*b+q=0 := by
  dsimp
  have ht0 : 0 ≤ t := by linarith
  have h₁ := Real.sq_sqrt ht0
  have h₂ := Real.sq_sqrt (show 0 ≤ t-4*q by linarith)
  have h₃ := Real.sq_sqrt hq.le
  have h₄ : 2*Real.sqrt q < Real.sqrt t := by
    by_contra! h
    have hh := mul_self_le_mul_self (Real.sqrt_nonneg t) h
    nlinarith
  constructor
  · linarith [Real.sqrt_nonneg (t-4*q)]
  · nlinarith
-- end

-- result C.3
theorem patchRayleigh (R ε ev : ℝ) (hR : 0 < R) (he : 0 < ε)
    (hsize : 1 ≤ ε*(R+1)^2) (hflat : ε*R^2 ≤ 4)
    (htrial : ev ≤ 6*Real.pi^2/(R+1)^2 + 6*(2*R*ε)^2) :
    ev ≤ (6*Real.pi^2+96)*ε := by
  have a : 6*Real.pi^2/(R+1)^2 ≤ 6*Real.pi^2*ε := by
    apply (div_le_iff₀ (by positivity)).2
    nlinarith [mul_le_mul_of_nonneg_left hsize (sq_nonneg Real.pi)]
  have b := mul_le_mul_of_nonneg_right hflat he.le
  nlinarith
-- end

-- result C.4a
theorem patchMass {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (count modes : X → ℝ) (hci : Integrable count μ)
    (hmi : Integrable modes μ) (M : ℝ) (hM : 0 < M) (p : ℝ) (hp : 0 < p)
    (hcount : p ≤ ∫ x, count x ∂μ) (hpack : ∀ x, count x ≤ modes x) :
    0 < p/M ∧ p/M ≤ (∫ x, modes x ∂μ)/M := by
  exact ⟨div_pos hp hM, div_le_div_of_nonneg_right
    (hcount.trans (integral_mono hci hmi hpack)) hM.le⟩
-- end

-- result C.4b
theorem evenMomentObstruction (signal : ℕ → ℝ) (a b c K : ℝ)
    (ha : 0<a) (hab : a<b) (hc : 0<c)
    (h : ∀ n, c*b^n-K*a^n ≤ signal n) :
    Tendsto (fun n => signal n/a^n) atTop atTop := by
  have grow := tendsto_pow_atTop_atTop_of_one_lt ((one_lt_div ha).2 hab)
  have lower : Tendsto (fun n : ℕ => c*(b/a)^n-K) atTop atTop :=
    (tendsto_atTop.2 (fun B => ((grow.const_mul_atTop hc).eventually_ge_atTop (B+K)).mono
      (fun n hn => by linarith)))
  apply tendsto_atTop_mono _ lower
  intro n
  rw [le_div_iff₀ (pow_pos ha n),div_pow]
  have e : (c*(b^n/a^n)-K)*a^n = c*b^n-K*a^n := by field_simp
  rw [e]; exact h n
-- end

-- result C.5
theorem rareRegionLogBound (mass cost volumeCost : ℝ)
    (h : Real.exp (-cost) / Real.exp volumeCost ≤ mass) :
    -(cost+volumeCost) ≤ Real.log mass := by
  rw [← Real.exp_sub] at h
  have hp := (Real.exp_pos (-cost-volumeCost)).trans_le h
  have z := Real.log_le_log (Real.exp_pos _) h
  rw [Real.log_exp] at z; linarith
-- end

-- result C.6
theorem fibreVariance (m n : ℕ) (hm : 0 < m) (q x c : ℝ)
    (hx : 0 ≤ x) (hc : 0 < c) (v : ℝ) (energy : Fin m → ℝ)
    (hp : v ≤ (x/c) * ∑ i, energy i)
    (hb : ∀ i, energy i ≤ 8*(n:ℝ)^2*q^(2*n-1)/(m:ℝ)^2) :
    v ≤ (8*x/c)*(n:ℝ)^2*q^(2*n-1)/m := by
  have h := sum_le_sum (s := (univ : Finset (Fin m))) (fun i _ => hb i)
  have hh := hp.trans (mul_le_mul_of_nonneg_left h (div_nonneg hx hc.le))
  simp only [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul] at hh
  have hn : (m:ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  convert hh using 1
  field_simp
-- end

-- result C.7
theorem concentrationWindow (err : ℕ → ℝ) (K h : ℝ) (hh : 1<h)
    (hb : ∀ n : ℕ, 0 ≤ err n ∧ err n ≤ K*((n:ℝ)^2/h^n)) :
    Tendsto err atTop (𝓝 0) := by
  apply squeeze_zero (fun n => (hb n).1) (fun n => (hb n).2)
  simpa using (tendsto_const_nhds (x := K)).mul
    (tendsto_pow_const_div_const_pow_of_one_lt 2 hh)
-- end
end WilsonPaper

