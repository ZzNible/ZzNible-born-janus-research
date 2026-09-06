import Mathlib

namespace BornJanus

/-- The displayed Janus-2024 TT kinetic block, abstracted to two positive magnitudes. -/
def K0 (A B : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![A, 0;
     0, -B]

/-- The rank-one relative-mode target kinetic block. -/
def Krel (lam : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![lam, -lam;
     -lam, lam]

/-- Common and relative sheet vectors. -/
def vCommon : Fin 2 → ℝ := ![1, 1]
def vRelative : Fin 2 → ℝ := ![1, -1]
def vPlus : Fin 2 → ℝ := ![1, 0]
def vMinus : Fin 2 → ℝ := ![0, 1]

theorem det_K0 (A B : ℝ) : Matrix.det (K0 A B) = -(A * B) := by
  rw [Matrix.det_fin_two]
  simp [K0]

theorem det_K0_ne_zero {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    Matrix.det (K0 A B) ≠ 0 := by
  rw [det_K0]
  exact neg_ne_zero.mpr (mul_ne_zero (ne_of_gt hA) (ne_of_gt hB))

theorem K0_mulVec_plus (A B : ℝ) :
    (K0 A B).mulVec vPlus = ![A, 0] := by
  ext i
  fin_cases i <;> simp [K0, vPlus, Matrix.mulVec]

theorem K0_mulVec_minus (A B : ℝ) :
    (K0 A B).mulVec vMinus = ![0, -B] := by
  ext i
  fin_cases i <;> simp [K0, vMinus, Matrix.mulVec]

theorem K0_positive_on_plus {A B : ℝ} (hA : 0 < A) :
    dotProduct vPlus ((K0 A B).mulVec vPlus) = A ∧ 0 < A := by
  constructor
  · rw [K0_mulVec_plus]
    simp [vPlus, dotProduct]
  · exact hA

theorem K0_negative_on_minus {A B : ℝ} (hB : 0 < B) :
    dotProduct vMinus ((K0 A B).mulVec vMinus) = -B ∧ -B < 0 := by
  constructor
  · rw [K0_mulVec_minus]
    simp [vMinus, dotProduct]
  · linarith

/-- Having both positive and negative directions is preserved under any
surjective change of variables.  In particular an invertible reparametrization
cannot remove indefiniteness of a quadratic form. -/
theorem indefinite_preserved_by_surjective
    {α β : Type*} (q : α → ℝ) (f : β → α)
    (hf : Function.Surjective f)
    (hpos : ∃ x, 0 < q x) (hneg : ∃ x, q x < 0) :
    (∃ y, 0 < q (f y)) ∧ ∃ y, q (f y) < 0 := by
  constructor
  · rcases hpos with ⟨x, hx⟩
    rcases hf x with ⟨y, rfl⟩
    exact ⟨y, hx⟩
  · rcases hneg with ⟨x, hx⟩
    rcases hf x with ⟨y, rfl⟩
    exact ⟨y, hx⟩

theorem det_Krel (lam : ℝ) : Matrix.det (Krel lam) = 0 := by
  rw [Matrix.det_fin_two]
  simp [Krel]

theorem Krel_common_kernel (lam : ℝ) :
    (Krel lam).mulVec vCommon = (0 : Fin 2 → ℝ) := by
  ext i
  fin_cases i <;> simp [Krel, vCommon, Matrix.mulVec]

theorem Krel_relative_eigen (lam : ℝ) :
    (Krel lam).mulVec vRelative = (2 * lam) • vRelative := by
  ext i
  fin_cases i <;> simp [Krel, vRelative, Matrix.mulVec] <;> ring

theorem Krel_relative_positive {lam : ℝ} (hlam : 0 < lam) :
    dotProduct vRelative ((Krel lam).mulVec vRelative) = 4 * lam ∧ 0 < 4 * lam := by
  constructor
  · rw [Krel_relative_eigen]
    simp [vRelative, dotProduct]
    ring
  · linarith

/-- Purely algebraic source decomposition into common and relative pieces. -/
theorem source_decomposition (hplus hminus Tplus Tminus : ℝ) :
    hplus * Tplus + hminus * Tminus
      = ((hplus + hminus) / 2) * (Tplus + Tminus)
      + ((hplus - hminus) / 2) * (Tplus - Tminus) := by
  ring

/-- If the common mode appears only linearly, stationarity with respect to it enforces sum-source zero. -/
theorem bare_common_mode_constraint (Tplus Tminus : ℝ) :
    (∀ hC : ℝ, hC * (Tplus + Tminus) = 0) → Tplus + Tminus = 0 := by
  intro h
  simpa using h 1

end BornJanus
