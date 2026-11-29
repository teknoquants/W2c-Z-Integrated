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

open Filter Topology MeasureTheory
open scoped BigOperators
namespace WilsonPaper

-- result D.1
theorem quenchedLogSummable (a : ℕ → ℂ) (q : ℝ) (hq : 0 ≤ q) (u : ℂ)
    (h : q*‖u‖ < 1) (ha : ∀ k, ‖a k‖ ≤ q^(k+1)) :
    Summable (fun k : ℕ => a k*u^(k+1)/((k:ℂ)+1)) := by
  have hs := summable_geometric_of_lt_one (mul_nonneg hq (norm_nonneg u)) h
  apply (hs.mul_right (q*‖u‖)).of_norm_bounded
  intro k
  have hd : ‖(k:ℂ)+1‖ = (k:ℝ)+1 := by
    rw [← Nat.cast_succ,Complex.norm_natCast,Nat.cast_succ]
  rw [norm_div,norm_mul,norm_pow,hd]
  have h1 : ‖a k‖*‖u‖^(k+1)/((k:ℝ)+1) ≤ ‖a k‖*‖u‖^(k+1) :=
    div_le_self (by positivity) (by have : (0:ℝ) ≤ k := Nat.cast_nonneg k; linarith)
  refine h1.trans ?_
  calc
    _ ≤ q^(k+1)*‖u‖^(k+1) := mul_le_mul_of_nonneg_right (ha k) (by positivity)
    _ = _ := by rw [← mul_pow,pow_succ]
-- end

-- result D.2
theorem integratedResolvent (μ : Measure ℂ) (u : ℂ) (V : Set ℂ) (hV : V ∈ 𝓝 u)
    (F : ℂ → ℂ → ℂ) (bound : ℂ → ℝ)
    (hm : ∀ᶠ w in 𝓝 u, AEStronglyMeasurable (F w) μ) (hi : Integrable (F u) μ)
    (hd : ∀ᵐ z ∂μ, ∀ w ∈ V, HasDerivAt (fun t => F t z) (z/(1-w*z)) w)
    (hb : ∀ᵐ z ∂μ, ∀ w ∈ V, ‖z/(1-w*z)‖ ≤ bound z) (hbi : Integrable bound μ) :
    HasDerivAt (fun w => ∫ z, F w z ∂μ) (∫ z, z/(1-u*z) ∂μ) u := by
  have hmeas : AEStronglyMeasurable (fun z : ℂ => z/(1-u*z)) μ :=
    (show Measurable (fun z : ℂ => z/(1-u*z)) by fun_prop).aestronglyMeasurable
  exact (hasDerivAt_integral_of_dominated_loc_of_deriv_le
    (F' := fun w z => z/(1-w*z)) hV hm hi hmeas hb hbi hd).2
-- end

-- result D.3
theorem exteriorSeriesDiverges (a : ℕ → ℝ) (s u mass : ℝ) (hs : 0<s)
    (hu : 0<u) (hm : 0 < mass) (h : 1<s*u) (hl : ∀ n, mass*s^n ≤ a n) :
    ¬ Summable (fun n : ℕ => a n*u^n/(n:ℝ)) := by
  intro hsum
  have hzero := hsum.tendsto_atTop_zero
  have hr : Tendsto (fun n : ℕ => (n:ℝ)/(s*u)^n) atTop (𝓝 0) := by
    simpa using tendsto_pow_const_div_const_pow_of_one_lt 1 h
  obtain ⟨n, hn, he, hn1⟩ := ((hr.eventually_lt_const hm).and
    ((hzero.eventually_lt_const (by norm_num : (0:ℝ)<1)).and
      (eventually_ge_atTop (1:ℕ)))).exists
  have pos : (0:ℝ)<n := by exact_mod_cast (show 0<n by omega)
  have hnp := (div_lt_iff₀ (pow_pos (mul_pos hs hu) n)).mp hn
  have he' := (div_lt_iff₀ pos).mp he
  have hl' := mul_le_mul_of_nonneg_right (hl n) (pow_nonneg hu.le n)
  rw [mul_pow] at hnp
  nlinarith only [hnp,he',hl']
-- end

-- result D.4
theorem regularReciprocity {V : Type*} [Fintype V] [DecidableEq V]
    (A : Matrix V V ℂ) (q u : ℂ) (hq : q≠0) (hu : u≠0) :
    (1-u • A+(q*u^2) • (1 : Matrix V V ℂ)).det =
      (q*u^2)^(Fintype.card V) *
        (1-(1/(q*u)) • A+(q*(1/(q*u))^2) • (1 : Matrix V V ℂ)).det := by
  rw [← Matrix.det_smul]
  congr 1
  rw [smul_add,smul_sub,smul_smul,smul_smul]
  have h₁ : q*u^2*(1/(q*u))=u := by field_simp
  have h₂ : q*u^2*(q*(1/(q*u))^2)=1 := by field_simp
  rw [h₁,h₂,one_smul]
  abel
-- end

-- result D.5
theorem separatePrimeGrids (p q : ℕ) (hp : p.Prime) (hq : q.Prime) (hne : p≠q)
    (a b : ℕ) (ha : 0<a) : p^a ≠ q^b := by
  intro he
  have hd : p ∣ p^a := dvd_pow_self p ha.ne'
  rw [he] at hd
  exact hne ((Nat.prime_dvd_prime_iff_eq hp hq).mp (hp.dvd_of_dvd_pow hd))
-- end
-- result D.5b
theorem geometricGridPeriod (q : ℝ) (hq : 1<q) (s : ℂ) :
    Complex.exp (-(s-2*(Real.pi:ℂ)*Complex.I/(Real.log q:ℂ))*(Real.log q:ℂ)) =
      Complex.exp (-s*(Real.log q:ℂ)) := by
  have hn : (Real.log q : ℂ)≠0 := by exact_mod_cast (Real.log_pos hq).ne'
  rw [show -(s-2*(Real.pi:ℂ)*Complex.I/(Real.log q:ℂ))*(Real.log q:ℂ) =
    -s*(Real.log q:ℂ)+2*(Real.pi:ℂ)*Complex.I by field_simp; ring]
  rw [Complex.exp_add,Complex.exp_two_pi_mul_I,mul_one]
-- end
end WilsonPaper

