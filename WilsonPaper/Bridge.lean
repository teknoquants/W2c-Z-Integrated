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
open scoped BigOperators ENNReal
namespace WilsonPaper

def hashimotoBlock {V E M : Type*} [DecidableEq V] [DecidableEq E] [Zero M]
    (tail head : E → V) (rev : E → E) (U : E → M) (e f : E) : M :=
  if head e=tail f ∧ f≠rev e then U e else 0

-- result B.1c
theorem gaugeCovariance {V E M : Type*} [DecidableEq V] [DecidableEq E] [MonoidWithZero M]
    (tail head : E → V) (rev : E → E) (U : E → M) (g : V → Mˣ) (e f : E) :
    hashimotoBlock tail head rev
      (fun x => (g (tail x) : M)*U x*((g (head x))⁻¹ : Mˣ)) e f =
    (g (tail e) : M)*hashimotoBlock tail head rev U e f*((g (tail f))⁻¹ : Mˣ) := by
  unfold hashimotoBlock
  split_ifs with h
  · simp only [h.1]
  · simp
-- end

-- result A.5b
theorem finiteHeatBath {X : Type*} [Fintype X] (w f : X → ℝ) (z : ℝ)
    (hz : z≠0) (norm : ∑ x, w x=z) :
    (∑ x, (w x / z) * (∑ y, (w y/z)*f y)) = ∑ y, (w y/z)*f y := by
  rw [← Finset.sum_mul,← Finset.sum_div,norm,div_self hz,one_mul]
-- end

-- result C.1c
theorem conditionalExteriorLaw {X I : Type*} [MeasurableSpace X] [Fintype I]
    (μ : Measure X) (eig : I → X → ℂ) (hm : ∀ i, Measurable (eig i))
    (O : Set ℂ) (hO : MeasurableSet O) (α : ℝ≥0∞)
    (φ : ℂ → ℝ≥0∞) (hφ : Measurable φ) :
    (∫⁻ z, φ z ∂(α • (∑ i, (μ.map (eig i)).restrict O))) =
      α * ∑ i, ∫⁻ x, O.indicator φ (eig i x) ∂μ := by
  rw [lintegral_smul_measure,lintegral_finsetSum_measure]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  rw [← lintegral_indicator hO,lintegral_map (hφ.indicator hO) (hm i)]
-- end

-- result C.1d
theorem conditionalCycleAverage {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (S M : X → ℂ) (hS : Integrable S μ) (hM : Integrable M μ)
    (c : ℝ) (bound : ∀ᵐ x ∂μ, ‖S x-M x‖ ≤ c) :
    ‖(∫ x, S x ∂μ) - (∫ x, M x ∂μ)‖ ≤ c := by
  rw [← integral_sub hS hM]
  calc
    _ ≤ ∫ x, ‖S x-M x‖ ∂μ := norm_integral_le_integral_norm _
    _ ≤ ∫ _x, c ∂μ := integral_mono_ae (hS.sub hM).norm (integrable_const _) bound
    _ = c := by simp
-- end

-- result E.2b
theorem weightedTransferToPsi (a : ℕ → ℝ) (x boundA boundB : ℝ)
    (cycles : |(∑ n ∈ Finset.Ioc 0 ⌊x⌋₊, a n)-x| ≤ boundA)
    (matching : |∑ n ∈ Finset.Ioc 0 ⌊x⌋₊, (ArithmeticFunction.vonMangoldt n - a n)| ≤ boundB) :
    |Chebyshev.psi x-x| ≤ boundA+boundB := by
  rw [Finset.sum_sub_distrib,← Chebyshev.psi] at matching
  have t := abs_add_le (Chebyshev.psi x-∑ n ∈ Finset.Ioc 0 ⌊x⌋₊, a n)
    ((∑ n ∈ Finset.Ioc 0 ⌊x⌋₊, a n)-x)
  rw [sub_add_sub_cancel] at t
  linarith
-- end
def twoPointMean (p a b : ℝ) : ℝ := (1-p)*a+p*b

-- result C.6b
theorem sameGapDifferentMeans (p a b κ : ℝ) :
    let m := twoPointMean p a b
    let u := κ*(a-m)
    let v := κ*(b-m)
    twoPointMean p u v=0 ∧
    twoPointMean p (a*u) (b*v)=κ*(p*(1-p)*(a-b)^2) ∧
    twoPointMean p ((a-m)^2) ((b-m)^2)=p*(1-p)*(a-b)^2 ∧
    twoPointMean p 0 1=p := by
  dsimp [twoPointMean]
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring
-- end
end WilsonPaper

