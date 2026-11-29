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
namespace WilsonPaper

-- result F.1a
theorem bracketCertificate {I : Type*} (Z : ℝ → ℝ) (hZ : Continuous Z)
    (lo hi : I → ℝ) (order : ∀ i, lo i ≤ hi i)
    (signs : ∀ i, min (Z (lo i)) (Z (hi i)) ≤ 0 ∧
      0 ≤ max (Z (lo i)) (Z (hi i)))
    (disjoint : ∀ i j, i ≠ j → Disjoint (Icc (lo i) (hi i)) (Icc (lo j) (hi j))) :
    ∃ root : I → ℝ, Function.Injective root ∧
      ∀ i, root i ∈ Icc (lo i) (hi i) ∧ Z (root i) = 0 := by
  have pick (i : I) : ∃ x ∈ Icc (lo i) (hi i), Z x = 0 := by
    have hh := intermediate_value_uIcc (f:=Z) (a:=lo i) (b:=hi i) hZ.continuousOn
    have hmem : (0:ℝ) ∈ uIcc (Z (lo i)) (Z (hi i)) := signs i
    simpa [uIcc_of_le (order i)] using hh hmem
  choose r hr hz using pick
  refine ⟨r, ?_, fun i => ⟨hr i,hz i⟩⟩
  intro i j h
  by_contra ne
  exact Set.disjoint_left.mp (disjoint i j ne) (hr i) (h ▸ hr j)
-- end

-- result F.1b
theorem exactChebyshevCheck :
    Chebyshev.psi (10 : ℝ) = Real.log 2520 ∧
    Chebyshev.psi (10^8 : ℝ) = Real.log (Nat.lcmUpto (10^8)) := by
  constructor
  · have h : Nat.lcmUpto 10 = 2520 := by decide
    simpa [h] using Chebyshev.psi_eq_log_lcmUpto 10
  · convert Chebyshev.psi_eq_log_lcmUpto (10^8) using 2; norm_cast
-- end

-- result F.2
theorem hotColdDiscrepancy (hot cold : ℝ)
    (hh : |hot-0.5408| ≤ 0.00005) (hc : |cold-0.5976| ≤ 0.00005) :
    0.0567 ≤ cold-hot ∧ cold-hot ≤ 0.0569 := by
  rcases abs_le.mp hh with ⟨h₁,h₂⟩
  rcases abs_le.mp hc with ⟨h₃,h₄⟩
  constructor <;> linarith
-- end

-- result F.3
theorem declarationAndProofExact {T P : Type*} {a b : T × P} :
    a=b ↔ a.1=b.1 ∧ a.2=b.2 := by
  constructor
  · rintro rfl; exact ⟨rfl,rfl⟩
  · rintro ⟨ht,hp⟩; exact Prod.ext ht hp
-- end

-- result F.4
theorem completeTaggedReplay {T : Type*} (tag : Fin 451 → T) (ok : Fin 451 → Prop)
    (covers : Function.Surjective tag) (passes : ∀ i, ok i) :
    ∀ t, (∃ i, tag i=t) ∧ ∀ i, tag i=t → ok i := by
  intro t
  exact ⟨covers t, fun i _ => passes i⟩
-- end

-- result F.5
theorem archiveIntegrity {K B H : Type*} (source copy : K → B) (hash : B → H)
    (manifest : ∀ k, hash (source k)=hash (copy k))
    (uniqueOnPair : ∀ k, Set.InjOn hash ({source k,copy k} : Set B)) :
    source=copy := by
  funext k
  apply uniqueOnPair k (by simp) (by simp) (manifest k)
-- end
end WilsonPaper

