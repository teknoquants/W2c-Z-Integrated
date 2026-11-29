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

open Filter Topology Asymptotics MeasureTheory
open scoped BigOperators Matrix
namespace WilsonPaper

-- result E.1
theorem arithmeticPlateau (q t : ℝ) (hq : 1<q) (ht : 1<t) (htq : t<q)
    (y : ℕ → ℝ) :
    ¬ (Tendsto (fun n => (Chebyshev.psi (q^n)-y n)/q^n) atTop (𝓝 0) ∧
       Tendsto (fun n => (Chebyshev.psi (t*q^n)-y n)/q^n) atTop (𝓝 0)) := by
  have hq0 : 0<q := by linarith
  have ht0 : 0<t := by linarith
  have grow := tendsto_pow_atTop_atTop_of_one_lt hq
  have ha := Chebyshev.tendsto_psi_div_atTop.comp grow
  have hb := Chebyshev.tendsto_psi_div_atTop.comp (grow.const_mul_atTop ht0)
  have jump : Tendsto (fun n : ℕ => (Chebyshev.psi (t*q^n)-Chebyshev.psi (q^n))/q^n)
      atTop (𝓝 (t-1)) := by
    convert ((tendsto_const_nhds (x:=t)).mul hb).sub ha using 1
    · ext n; dsimp; field_simp [ht0.ne',hq0.ne']
    · simp
  rintro ⟨h₁,h₂⟩
  have hz : Tendsto (fun n : ℕ => (Chebyshev.psi (t*q^n)-Chebyshev.psi (q^n))/q^n)
      atTop (𝓝 0) := by
    convert h₂.sub h₁ using 1
    · ext n; ring
    · simp
  have := tendsto_nhds_unique jump hz
  linarith
-- end

-- result E.2
theorem arithmeticCorrection (w : ℝ → ℝ) (ε : ℝ) (hε : 0 ≤ ε)
    (hw : w =O[atTop] (fun x : ℝ => x^(1/2 : ℝ))) :
    (fun x => Chebyshev.psi x - (x+w x)) =O[atTop] (fun x : ℝ => x^(1/2+ε : ℝ)) ↔
    (fun x => Chebyshev.psi x - x) =O[atTop] (fun x : ℝ => x^(1/2+ε : ℝ)) := by
  have hc : w =O[atTop] (fun x : ℝ => x^(1/2+ε : ℝ)) := by
    apply hw.trans
    apply IsBigO.of_bound'
    filter_upwards [eventually_ge_atTop (1:ℝ)] with x hx
    have hp : 0≤x := by linarith
    simp only [Real.norm_eq_abs,abs_of_nonneg (Real.rpow_nonneg hp _)]
    exact Real.rpow_le_rpow_of_exponent_le hx (by linarith)
  constructor
  · intro h; convert h.add hc using 1; ext x; ring
  · intro h; convert h.sub hc using 1; ext x; ring
-- end

-- result E.3
theorem weilFormTransfer {T Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (Q : T → ℝ) (image : T → Ω → ℂ)
    (identify : ∀ f, Q f = ∫ x, ‖image f x‖^2 ∂μ)
    (criterion : (∀ f, 0 ≤ Q f) → RiemannHypothesis) : RiemannHypothesis := by
  apply criterion
  intro f
  rw [identify f]
  exact integral_nonneg (fun x => sq_nonneg _)
-- end

-- result E.4
theorem arbitrarySquareTransport {G : Type*} [Group G] (a b c h : G) :
    ∃! d : G, a*b⁻¹*c*d⁻¹ = h := by
  refine ⟨h⁻¹*(a*b⁻¹*c), by group, ?_⟩
  intro d hd
  calc
    d = (a*b⁻¹*c*d⁻¹)⁻¹*(a*b⁻¹*c) := by group
    _ = _ := by rw [hd]
-- end

-- result E.5
theorem zeroExclusionLimit {D : Set ℂ} (f : ℕ → ℂ → ℂ) (F : ℂ → ℂ)
    (hlim : ∀ z ∈ D, Tendsto (fun n => f n z) atTop (𝓝 (F z)))
    (floor : ∀ z ∈ D, ∃ δ : ℝ, 0<δ ∧ ∀ᶠ n in atTop, δ ≤ ‖f n z‖) :
    ∀ z ∈ D, F z ≠ 0 := by
  intro z hz
  obtain ⟨δ,hδ,hn⟩ := floor z hz
  have h := ge_of_tendsto ((hlim z hz).norm) hn
  exact norm_pos_iff.mp (hδ.trans_le h)
-- end

-- result E.6
theorem characterSeparation :
    let a : Matrix (Fin 2) (Fin 2) ℂ := !![Complex.I,0;0,-Complex.I]
    let e : Matrix (Fin 2) (Fin 2) ℂ := 1
    a.det=1 ∧ a.conjTranspose*a=1 ∧
      a.trace=(e.trace+(-e).trace)/2 ∧
      Complex.normSq a.trace-1 ≠
       ((Complex.normSq e.trace-1)+(Complex.normSq (-e).trace-1))/2 := by
  dsimp only
  constructor
  · simp [Matrix.det_fin_two]
  constructor
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply,Fin.sum_univ_two,Matrix.conjTranspose_apply]
  · norm_num [Matrix.trace,Matrix.diag,Fin.sum_univ_two,Matrix.one_apply,
      Complex.normSq_apply,Complex.add_re,Complex.add_im]
-- end

-- result E.7
theorem decoderLowerBound {X Y : Type*} (observable : X → Y) (target : X → ℝ)
    (decode : Y → ℝ) (x y : X) (hsame : observable x = observable y) :
    |target x-target y| / 2 ≤ max |target x-decode (observable x)|
      |target y-decode (observable y)| := by
  rw [hsame]
  have h := abs_add_le (target x-decode (observable y)) (decode (observable y)-target y)
  rw [sub_add_sub_cancel,abs_sub_comm (decode (observable y))] at h
  linarith [le_max_left |target x-decode (observable y)| |target y-decode (observable y)|,
    le_max_right |target x-decode (observable y)| |target y-decode (observable y)|]
-- end
end WilsonPaper

