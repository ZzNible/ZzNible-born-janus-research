import Mathlib

namespace BornJanus

/-- The displayed Janus-2024 TT kinetic block, abstracted to two positive magnitudes. -/
def K0 (A B : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![A, 0;
     0, -B]

/-- The rank-one relative-mode target kinetic block. -/
def Krel (λ : ℝ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![λ, -λ;
     -λ, λ]

/-- Common and relative sheet vectors. -/
def vCommon : Fin 2 → ℝ := ![1, 1]
def vRelative : Fin 2 → ℝ := ![1, -1]

theorem det_K0 (A B : ℝ) : Matrix.det (K0 A B) = -(A * B) := by
  simp [K0]
  ring

theorem det_K0_ne_zero {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    Matrix.det (K0 A B) ≠ 0 := by
  rw [det_K0]
  positivity

theorem K0_positive_on_plus {A B : ℝ} (hA : 0 < A) :
    dotProduct (![1, 0] : Fin 2 → ℝ) (K0 A B *ᵥ (![1, 0] : Fin 2 → ℝ)) = A ∧ 0 < A := by
  constructor
  · simp [K0, dotProduct]
  · exact hA

theorem K0_negative_on_minus {A B : ℝ} (hB : 0 < B) :
    dotProduct (![0, 1] : Fin 2 → ℝ) (K0 A B *ᵥ (![0, 1] : Fin 2 → ℝ)) = -B ∧ -B < 0 := by
  constructor
  · simp [K0, dotProduct]
  · linarith

theorem det_Krel (λ : ℝ) : Matrix.det (Krel λ) = 0 := by
  simp [Krel]
  ring

theorem Krel_common_kernel (λ : ℝ) :
    Krel λ *ᵥ vCommon = (0 : Fin 2 → ℝ) := by
  ext i
  fin_cases i <;> simp [Krel, vCommon]

theorem Krel_relative_eigen (λ : ℝ) :
    Krel λ *ᵥ vRelative = (2 * λ) • vRelative := by
  ext i
  fin_cases i <;> simp [Krel, vRelative] <;> ring

theorem Krel_relative_positive {λ : ℝ} (hλ : 0 < λ) :
    dotProduct vRelative (Krel λ *ᵥ vRelative) = 4 * λ ∧ 0 < 4 * λ := by
  constructor
  · simp [Krel, vRelative, dotProduct]
    ring
  · positivity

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
