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

open Filter Topology
open scoped BigOperators Matrix
namespace WilsonPaper

noncomputable def walkSum {E : Type*} [Fintype E] [DecidableEq E]
    (B : Matrix E E ℂ) : ℕ → E → E → ℂ
  | 0, i, j => if i = j then 1 else 0
  | n+1, i, j => ∑ k, walkSum B n i k * B k j

-- result B.1a
theorem hashimotoWalks {E : Type*} [Fintype E] [DecidableEq E]
    (B : Matrix E E ℂ) (n : ℕ) :
    (B^n).trace = ∑ e, walkSum B n e e := by
  have h (k : ℕ) : ∀ i j, (B^k) i j = walkSum B k i j := by
    induction k with
    | zero => intro i j; simp [walkSum, Matrix.one_apply]
    | succ k ih =>
      intro i j
      simp [pow_succ, Matrix.mul_apply, walkSum, ih]
  simp [Matrix.trace,h]
-- end

-- result B.1b
theorem primitiveRootMultiplicity {P X : Type*} [Fintype P] [Fintype X]
    (d : P → ℕ) (root : X ≃ (p : P) × Fin (d p)) (w : P → ℂ) :
    (∑ x, w (root x).1) = ∑ p, (d p : ℂ)*w p := by
  calc
    _ = ∑ a : (p : P) × Fin (d p), w a.1 := root.sum_comp (fun a => w a.1)
    _ = _ := by rw [Fintype.sum_sigma]; simp
-- end

-- result B.2a
theorem bassElimination {E V : Type*} [Fintype E] [Fintype V]
    [DecidableEq E] [DecidableEq V] (P Q : Matrix E E ℂ)
    (X : Matrix E V ℂ) (Y : Matrix V E ℂ) (c : ℂ) (hc : c ≠ 0)
    (h : P*Q = c • (1 : Matrix E E ℂ)) :
    c^(Fintype.card V) * (P-X*Y).det =
      P.det * (c • (1 : Matrix V V ℂ) - Y*(Q*X)).det := by
  let T := c⁻¹ • (Q*X)
  have inv : P*T = X := by
    dsimp [T]; rw [Matrix.mul_smul, ← Matrix.mul_assoc,h,Matrix.smul_mul,
      Matrix.one_mul,smul_smul,inv_mul_cancel₀ hc,one_smul]
  have fact : P*(1-T*Y) = P-X*Y := by rw [Matrix.mul_sub,Matrix.mul_one,
    ← Matrix.mul_assoc,inv]
  have vert : c • (1-Y*T) = c • (1 : Matrix V V ℂ) - Y*(Q*X) := by
    dsimp [T]; rw [smul_sub,Matrix.mul_smul,smul_smul,mul_inv_cancel₀ hc,one_smul]
  rw [← fact,Matrix.det_mul,Matrix.det_one_sub_mul_comm,← vert,Matrix.det_smul]
  ring
-- end

-- result B.2b
theorem reversalProduct {E : Type*} [Fintype E] [DecidableEq E]
    (J : Matrix E E ℂ) (u : ℂ) (hJ : J*J = 1) :
    (1+u • J)*(1-u • J) = (1-u^2) • (1 : Matrix E E ℂ) := by
  rw [add_mul,one_mul,mul_sub,mul_one,Matrix.smul_mul,Matrix.mul_smul,
    hJ,smul_smul,sub_smul,one_smul,pow_two]
  abel
-- end

-- result B.3a
theorem nonrealBassRoots (z : ℂ) (a q : ℝ)
    (h : z*z-(a:ℂ)*z+q=0) (hi : z.im ≠ 0) : Complex.normSq z = q := by
  have hre := congrArg Complex.re h
  have him := congrArg Complex.im h
  simp [Complex.mul_re,Complex.mul_im] at hre him
  have f : (2*z.re-a)*z.im=0 := by linarith
  have ha := (mul_eq_zero.mp f).resolve_right hi
  rw [Complex.normSq_apply]
  nlinarith [congrArg (fun t : ℝ => t*z.re) ha]
-- end

-- result B.3b
theorem exteriorBand (R a : ℝ) (hR : 0 < R) :
    2*R < a ↔ ∃ b : ℝ, R < b ∧ b^2-a*b+R^2=0 := by
  constructor
  · intro h
    have hp : 0 < a-2*R := by linarith
    have hq : 0 < a+2*R := by linarith
    have hd : 0 ≤ a^2-4*R^2 := by nlinarith [mul_pos hp hq]
    refine ⟨(a+Real.sqrt (a^2-4*R^2))/2, ?_, ?_⟩
    · linarith [Real.sqrt_nonneg (a^2-4*R^2)]
    · nlinarith [Real.sq_sqrt hd]
  · rintro ⟨b,hb,he⟩
    have hpos := sq_pos_of_pos (sub_pos.mpr hb)
    by_contra! hle
    have t := mul_nonneg (show 0 ≤ b by linarith) (sub_nonneg.mpr hle)
    nlinarith
-- end

-- result B.4
theorem oppositeHolonomies :
    (∃ a b : ℝ, a^2+b^2=1 ∧ (a-b)^2+(a-b)^2=0) ∧
    (∀ a b : ℝ, a^2+b^2=1 → (a-b)^2+(a+b)^2=2) := by
  constructor
  · refine ⟨Real.sqrt (1/2),Real.sqrt (1/2),?_,by ring⟩
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 1/2)]
  · intro a b h; nlinarith
-- end

-- result B.5
theorem strictEdgeNotForced (edge : ℝ) :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop,
      edge + 1 / ((n:ℝ)+1) < edge+ε) ∧
    (∀ n : ℕ, edge < edge + 1 / ((n:ℝ)+1)) := by
  constructor
  · intro ε hε
    have h : Tendsto (fun n : ℕ => 1/((n:ℝ)+1)) atTop (𝓝 0) :=
      tendsto_one_div_add_atTop_nhds_zero_nat
    filter_upwards [h.eventually_lt_const hε] with n hn
    linarith
  · intro n; have : (0:ℝ) < 1/((n:ℝ)+1) := by positivity
    linarith
-- end

-- result B.6
theorem boundarySchur {E O : Type*} [Fintype E] [Fintype O]
    [DecidableEq E] [DecidableEq O] (D : Matrix E E ℂ) (T : Matrix E O ℂ)
    (S : Matrix O E ℂ) (H : Matrix O O ℂ) [Invertible H] :
    (Matrix.fromBlocks D T S H).det = H.det * (D-T*⅟H*S).det :=
  Matrix.det_fromBlocks₂₂ D T S H
-- end
-- result B.6b
theorem openCubeEigenvector :
    let t := Real.sqrt 10
    0<t ∧
    t*(5*t/16)=2*(5/4:ℝ)+5/8 ∧ t*(5/4)=t/2+3*(t/4) ∧ t*(t/2)=5 ∧
    t*(5/8)=2*(5*t/16) ∧ t*(t/4)=5/4+2*(5/8) ∧ t=4*(t/4) := by
  dsimp
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 10)
  exact ⟨by positivity,by nlinarith,by ring,by nlinarith,by ring,by nlinarith,by ring⟩
-- end

-- result B.6c
theorem positiveRowBound {I : Type*} [Fintype I] [Nonempty I]
    (A : I → I → ℝ) (v : I → ℝ) (w : I → ℂ) (t : ℝ) (z : ℂ)
    (pos : ∀ i, 0<v i) (nonneg : ∀ i j, 0≤A i j) (nz : ∃ i, w i≠0)
    (rows : ∀ i, ∑ j, A i j*v j=t*v i)
    (eig : ∀ i, z*w i=∑ j, (A i j:ℂ)*w j) : ‖z‖ ≤ t := by
  classical
  obtain ⟨i,_,big⟩ := Finset.exists_max_image Finset.univ (fun i => ‖w i‖/v i)
    Finset.univ_nonempty
  let c := ‖w i‖/v i
  have bound (j : I) : ‖w j‖ ≤ c*v j :=
    (div_le_iff₀ (pos j)).mp (big j (Finset.mem_univ j))
  obtain ⟨k,hk⟩ := nz
  have hc : 0<c := by
    have h := (norm_pos_iff.mpr hk).trans_le (bound k)
    exact pos_of_mul_pos_left h (pos k).le
  have hi : c*v i=‖w i‖ := div_mul_cancel₀ _ (pos i).ne'
  have b : ‖z‖*‖w i‖ ≤ c*(t*v i) := calc
    _ = ‖z*w i‖ := (norm_mul _ _).symm
    _ ≤ ∑ j, ‖(A i j:ℂ)*w j‖ := by rw [eig]; exact norm_sum_le _ _
    _ ≤ ∑ j, c*(A i j*v j) := by
      apply Finset.sum_le_sum
      intro j _
      rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (nonneg i j)]
      simpa [mul_left_comm,mul_assoc] using mul_le_mul_of_nonneg_left (bound j) (nonneg i j)
    _ = _ := by rw [← Finset.mul_sum, rows]
  have hp : 0<‖w i‖ := hi ▸ mul_pos hc (pos i)
  apply (le_of_mul_le_mul_right (a:=‖w i‖) _ hp)
  calc
    _ ≤ _ := b
    _ = t*‖w i‖ := by rw [← hi]; ring
-- end
end WilsonPaper

