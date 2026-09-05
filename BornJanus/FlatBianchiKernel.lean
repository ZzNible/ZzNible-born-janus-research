import Mathlib

namespace BornJanus

/-- Fourier momentum restricted to the `t-z` plane. -/
def kTZ (kt kz : ℝ) : Fin 4 → ℝ := ![kt, 0, 0, kz]

/-- A symmetric transverse tracefree-like witness supported in the `x-y` block.
For nonzero `a` this tensor is nonzero. -/
def XTT (a : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 0, 0, 0;
     0, a, 0, 0;
     0, 0, -a, 0;
     0, 0, 0, 0]

/-- Flat Fourier divergence `k_mu X^{mu nu}`.  The metric signature is irrelevant
for this witness because only the vanishing transverse momentum components enter. -/
def fourierDiv (k : Fin 4 → ℝ) (X : Matrix (Fin 4) (Fin 4) ℝ) : Fin 4 → ℝ :=
  Matrix.vecMul k X

theorem XTT_symmetric (a : ℝ) :
    (XTT a).transpose = XTT a := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [XTT]

theorem XTT_ne_zero {a : ℝ} (ha : a ≠ 0) :
    XTT a ≠ 0 := by
  intro h
  have h11 : a = 0 := by
    simpa [XTT] using
      congrArg (fun M : Matrix (Fin 4) (Fin 4) ℝ => M 1 1) h
  exact ha h11

/-- The explicit symmetric witness has zero flat Fourier divergence for every
momentum in the `t-z` plane. -/
theorem fourierDiv_XTT_zero (kt kz a : ℝ) :
    fourierDiv (kTZ kt kz) (XTT a) = 0 := by
  funext nu
  fin_cases nu <;> simp [fourierDiv, kTZ, XTT, Matrix.vecMul]

/-- Fourier divergence is additive in the tensor argument. -/
theorem fourierDiv_add
    (k : Fin 4 → ℝ) (X Y : Matrix (Fin 4) (Fin 4) ℝ) :
    fourierDiv k (X + Y) = fourierDiv k X + fourierDiv k Y := by
  funext nu
  simp [fourierDiv, Matrix.vecMul, Finset.sum_add_distrib, mul_add]

/-- Adding the explicit transverse witness leaves the divergence unchanged. -/
theorem add_XTT_preserves_divergence
    (kt kz a : ℝ) (X : Matrix (Fin 4) (Fin 4) ℝ) :
    fourierDiv (kTZ kt kz) (X + XTT a) = fourierDiv (kTZ kt kz) X := by
  rw [fourierDiv_add, fourierDiv_XTT_zero]
  simp

/-- Explicit nonuniqueness theorem for the flat Fourier divergence equation.
If `X` is one solution and `a ≠ 0`, then `X + XTT a` is a distinct solution
with exactly the same divergence. -/
theorem flat_divergence_equation_not_unique
    (kt kz : ℝ) (X : Matrix (Fin 4) (Fin 4) ℝ) {a : ℝ} (ha : a ≠ 0) :
    X + XTT a ≠ X ∧
      fourierDiv (kTZ kt kz) (X + XTT a) = fourierDiv (kTZ kt kz) X := by
  constructor
  · intro h
    have hzero : XTT a = 0 := by
      exact add_left_cancel (by simpa using h)
    exact XTT_ne_zero ha hzero
  · exact add_XTT_preserves_divergence kt kz a X

end BornJanus
