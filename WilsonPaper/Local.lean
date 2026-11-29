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

open Filter Topology Set
open scoped BigOperators
namespace WilsonPaper

-- result G.1a
theorem treeTraceBound {E W : Type*} [Fintype E] (bad : Finset E)
    (walks : E → Finset W) (weight : E → W → ℂ) (P : ℕ)
    (tree : ∀ e ∉ bad, walks e = ∅)
    (count : ∀ e ∈ bad, (walks e).card ≤ P)
    (unitary : ∀ e, ∀ w ∈ walks e, ‖weight e w‖ ≤ 1) :
    ‖∑ e, ∑ w ∈ walks e, weight e w‖ ≤ bad.card * (P : ℝ) := by
  classical
  have red : (∑ e, ∑ w ∈ walks e, weight e w) =
      ∑ e ∈ bad, ∑ w ∈ walks e, weight e w := by
    symm
    apply Finset.sum_subset (Finset.subset_univ _)
    intro e _ he
    simp [tree e he]
  rw [red]
  refine (norm_sum_le _ _).trans ?_
  calc
    _ ≤ ∑ e ∈ bad, (P : ℝ) := by
      apply Finset.sum_le_sum
      intro e he
      refine (norm_sum_le _ _).trans ?_
      calc
        _ ≤ ∑ _w ∈ walks e, (1:ℝ) := Finset.sum_le_sum (unitary e)
        _ = ((walks e).card : ℝ) := by simp
        _ ≤ P := by exact_mod_cast count e he
    _ = _ := by simp
-- end

-- result G.1b
theorem vanishingLocalLog (f : ℕ → ℕ → ℂ) (b : ℕ → ℕ → ℝ)
    (v : ℝ) (hv : 0 ≤ v) (hv' : v < 1) (bmax : ∀ j n, b j n ≤ 1)
    (blim : ∀ n, Tendsto (fun j => b j n) atTop (𝓝 0))
    (bound : ∀ j n, ‖f j n‖ ≤ v^(n+1) * b j n) :
    Tendsto (fun j => ∑' n, f j n) atTop (𝓝 0) := by
  have hs : Summable (fun n : ℕ => v^(n+1)) := by
    simpa [pow_succ] using (summable_geometric_of_lt_one hv hv').mul_right v
  have hlim (n : ℕ) : Tendsto (fun j => f j n) atTop (𝓝 (0 : ℂ)) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    apply squeeze_zero (fun _ => norm_nonneg _) (fun j => bound j n)
    simpa using (blim n).const_mul (v^(n+1))
  have hdom (j n : ℕ) : ‖f j n‖ ≤ v^(n+1) :=
    (bound j n).trans (mul_le_of_le_one_right (pow_nonneg hv _) (bmax j n))
  simpa using (tendsto_tsum_of_dominated_convergence hs hlim (Eventually.of_forall hdom))
-- end

-- result G.2
theorem vanishedGerm {U : Set ℂ} (hU : IsPreconnected U) (s : ℂ) (hs : s ∈ U)
    (L : ℂ → ℂ) (hL : AnalyticOnNhd ℂ L U)
    (germ : L =ᶠ[𝓝 s] fun _ => 0) : ∀ z ∈ U, L z=0 :=
  fun _z hz => hL.eqOn_of_preconnected_of_eventuallyEq analyticOnNhd_const hU hs germ hz
-- end

-- result G.3
theorem continuationOfSum {U : Set ℂ} (hU : IsPreconnected U) (s : ℂ) (hs : s ∈ U)
    (f : ℕ → ℂ → ℂ) (L K : ℂ → ℂ)
    (hL : AnalyticOnNhd ℂ L U) (hK : AnalyticOnNhd ℂ K U)
    (sumL : ∀ᶠ z in 𝓝 s, HasSum (fun n => f n z) (L z))
    (sumK : ∀ᶠ z in 𝓝 s, HasSum (fun n => f n z) (K z)) :
    Set.EqOn L K U := by
  apply hL.eqOn_of_preconnected_of_eventuallyEq hK hU hs
  filter_upwards [sumL,sumK] with z hl hk
  exact hl.unique hk
-- end

-- result G.4
theorem logarithmicTransfer (H L : ℂ → ℂ) (s : ℂ) (hs : s≠1)
    (hz : riemannZeta s≠0) (hn : H s≠0)
    (hd : DifferentiableAt ℂ H s) (hl : DifferentiableAt ℂ L s)
    (matchGerm : (fun z => (z-1)*riemannZeta z) =ᶠ[𝓝 s]
      (fun z => H z * Complex.exp (L z))) :
    -deriv L s = -deriv riemannZeta s / riemannZeta s - 1/(s-1) + deriv H s/H s := by
  have p := (logDeriv_congr_nhds matchGerm).eq_of_nhds
  change logDeriv ((fun z : ℂ => z-1) * riemannZeta) s =
    logDeriv (H * (fun z => Complex.exp (L z))) s at p
  have hlin : HasDerivAt (fun z : ℂ => z-1) 1 s := by simpa using (hasDerivAt_id s).sub_const 1
  have hexp := hl.hasDerivAt.cexp
  rw [logDeriv_mul (f:=fun z : ℂ => z-1) (g:=riemannZeta) s (sub_ne_zero.mpr hs) hz hlin.differentiableAt
    (differentiableAt_riemannZeta hs),logDeriv_mul (f:=H) (g:=fun z => Complex.exp (L z)) s hn (Complex.exp_ne_zero _)
    hd hexp.differentiableAt] at p
  simp only [logDeriv_apply,hlin.deriv,hexp.deriv] at p
  field_simp [sub_ne_zero.mpr hs, hz, hn, Complex.exp_ne_zero] at p ⊢
  linear_combination p
-- end

-- result G.5
theorem treeBoundary (d v b : ℤ) (count : d*v=2*(v-1)+b) :
    b=(d-2)*v+2 := by
  linarith only [count,show (d-2)*v=d*v-2*v by ring]
-- end

-- result G.7
theorem finiteFitResidual (target fit : ℝ) (ht : |target-1.177722| ≤ 0.0000005)
    (hf : |fit-0.000004| ≤ 0.0000005) :
    1.177717 ≤ target-fit ∧ target-fit ≤ 1.177719 := by
  rcases abs_le.mp ht with ⟨h₁,h₂⟩
  rcases abs_le.mp hf with ⟨h₃,h₄⟩
  constructor <;> linarith
-- end
end WilsonPaper

