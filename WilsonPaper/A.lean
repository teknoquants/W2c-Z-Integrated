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

-- result A.1a
theorem haarBlocking {G : Type*} [Group G] [MeasurableSpace G] [MeasurableMul₂ G]
    (μ : Measure G) [SFinite μ] [μ.IsMulLeftInvariant] :
    MeasurePreserving (fun z : G × G => (z.1, z.1 * z.2)) (μ.prod μ) (μ.prod μ) :=
  measurePreserving_prod_mul μ μ
-- end

-- result A.1b
theorem conditionalDisintegration {V W : Type*} [MeasurableSpace V] [MeasurableSpace W]
    (μ : Measure V) (ν : Measure W) [SFinite μ] [SFinite ν] (f h : V × W → ℝ)
    (hi : Integrable (fun z => h z * f z) (μ.prod ν))
    (hz : ∀ v, (∫ w, f (v,w) ∂ν) ≠ 0) :
    (∫ v, ((∫ w, h (v,w) * f (v,w) ∂ν) / (∫ w, f (v,w) ∂ν)) *
      (∫ w, f (v,w) ∂ν) ∂μ) = ∫ z, h z * f z ∂(μ.prod ν) := by
  simp only [div_mul_cancel₀ _ (hz _)]
  exact (integral_prod _ hi).symm
-- end

-- result A.2
theorem compactDLRLimit {S I : Type*} [TopologicalSpace S] [SeqCompactSpace S]
    (laws : ℕ → S) (defect : I → S → ℝ) (hc : ∀ i, Continuous (defect i))
    (hloc : ∀ i, ∀ᶠ n in atTop, defect i (laws n) = 0) :
    ∃ s : S, (∃ k : ℕ → ℕ, StrictMono k ∧ Tendsto (laws ∘ k) atTop (𝓝 s)) ∧
      ∀ i, defect i s = 0 := by
  obtain ⟨s,k,hk,hs⟩ := SeqCompactSpace.tendsto_subseq laws
  refine ⟨s, ⟨k,hk,hs⟩, fun i => ?_⟩
  apply tendsto_nhds_unique ((hc i).continuousAt.tendsto.comp hs)
  apply tendsto_const_nhds.congr'
  exact (hk.tendsto_atTop.eventually (hloc i)).mono (fun n hn => hn.symm)
-- end

-- result A.3
theorem patchProbability {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (w : X → ℝ) (hw : Integrable w μ) (s : Set X)
    (l : ℝ) (hl : 0 < l) (hlo : ∀ x, l ≤ w x) (hhi : ∀ x, w x ≤ 1) :
    l * μ.real s ≤ (∫ x in s, w x ∂μ) / (∫ x, w x ∂μ) := by
  have lower : l ≤ ∫ x, w x ∂μ := by
    simpa using integral_mono (integrable_const l) hw hlo
  have upper : (∫ x, w x ∂μ) ≤ 1 := by
    simpa using integral_mono hw (integrable_const (1 : ℝ)) hhi
  have localb := integral_mono (μ := μ.restrict s) (integrable_const l)
    hw.integrableOn hlo
  rw [le_div_iff₀ (hl.trans_le lower)]
  calc
    l * μ.real s * (∫ x, w x ∂μ) ≤ l * μ.real s * 1 :=
      mul_le_mul_of_nonneg_left upper (mul_nonneg hl.le (by positivity))
    _ ≤ _ := by simpa [mul_comm] using localb
-- end

-- result A.4
theorem dobrushinDecay (d β : ℝ) (ell : ℕ) (ha : 0 ≤ 24*(d-1)*β)
    (hsmall : 24*(d-1)*β < 1) (influence : ℕ → ℝ)
    (hpath : ∀ j, 0 ≤ influence j ∧ influence j ≤ (24*(d-1)*β)^(ell+j)) :
    (∑' j, influence j) ≤ (24*(d-1)*β)^ell / (1-24*(d-1)*β) := by
  let a := 24*(d-1)*β
  have hs := summable_geometric_of_lt_one ha hsmall
  have hm : Summable (fun j : ℕ => a^(ell+j)) := by
    simpa only [pow_add] using hs.mul_left (a^ell)
  have hi := Summable.of_nonneg_of_le (fun j => (hpath j).1) (fun j => (hpath j).2) hm
  calc
    _ ≤ ∑' j : ℕ, a^(ell+j) := hi.tsum_le_tsum (fun j => (hpath j).2) hm
    _ = _ := by simp [pow_add,tsum_mul_left,tsum_geometric_of_lt_one ha hsmall,a,div_eq_mul_inv]
-- end

-- result A.5
theorem heatBathBalance {X : Type*} (weight : X → ℝ) (Z : ℝ) (x y : X) :
    weight x * (weight y / Z) = weight y * (weight x / Z) := by ring
-- end

-- result A.6
theorem densityOfStatesTest (value : ℕ → ℝ) (limit : ℝ)
    (approx : ∀ ε : ℝ, 0 < ε → ∃ (v : ℕ → ℝ) (b : ℝ),
      Tendsto v atTop (𝓝 b) ∧ (∀ n, |value n-v n| ≤ ε) ∧ |b-limit| ≤ ε) :
    Tendsto value atTop (𝓝 limit) := by
  apply Metric.tendsto_nhds.mpr
  intro ε hε
  obtain ⟨v,b,hv,h₁,h₂⟩ := approx (ε/4) (by positivity)
  filter_upwards [Metric.tendsto_nhds.mp hv (ε/4) (by positivity)] with n hn
  rw [Real.dist_eq] at hn ⊢
  calc
    |value n-limit| ≤ |value n-v n| + |v n-b| + |b-limit| := by
      have h := abs_add_le (value n-v n + (v n-b)) (b-limit)
      have k := abs_add_le (value n-v n) (v n-b)
      simp only [sub_add_sub_cancel] at h k
      linarith
    _ < ε := by linarith [h₁ n]
-- end
end WilsonPaper

