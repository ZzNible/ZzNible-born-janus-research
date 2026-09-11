import Mathlib

namespace BornJanus

/-- Plus-branch squared scale factor in the explicit radiation quadrature. -/
def radiationA2 (τ K : ℝ) : ℝ := τ ^ 2 + K

/-- Minus-branch squared scale factor in the explicit radiation quadrature. -/
def radiationB2 (τ δ K : ℝ) : ℝ := (τ + δ) ^ 2 - K

/-- Algebraic plus first-integral identity behind `a² = τ² + K`. -/
theorem radiation_plus_quadrature_core
    (a τ K : ℝ) (ha : a ≠ 0) (hquad : a ^ 2 = τ ^ 2 + K) :
    (τ / a) ^ 2 = 1 - K / a ^ 2 := by
  field_simp [ha]
  nlinarith [hquad]

/-- Algebraic minus first-integral identity behind
`b² = (τ+δ)² - K`. -/
theorem radiation_minus_quadrature_core
    (b τ δ K : ℝ) (hb : b ≠ 0)
    (hquad : b ^ 2 = (τ + δ) ^ 2 - K) :
    ((τ + δ) / b) ^ 2 = 1 + K / b ^ 2 := by
  field_simp [hb]
  nlinarith [hquad]

/-- The relative time-origin label is recovered algebraically from the two
oriented square-root variables.  Here `σ` represents `sqrt (b²+K)` and `τ`
represents `sqrt (a²-K)`. -/
theorem radiation_relative_origin (τ σ δ : ℝ) (hσ : σ = τ + δ) :
    σ - τ = δ := by
  linarith

/-- If the two squared scale factors coincide in the explicit quadrature,
the common-point condition is `2 δ τ + δ² = 2K`. -/
theorem radiation_common_point_condition
    (τ δ K : ℝ)
    (hcommon : τ ^ 2 + K = (τ + δ) ^ 2 - K) :
    2 * δ * τ + δ ^ 2 = 2 * K := by
  nlinarith

/-- With nonzero radiation parameter, the zero-relative-origin branch has no
common point. -/
theorem radiation_zero_delta_no_common_point
    (τ K : ℝ) (hK : K ≠ 0) :
    ¬ (τ ^ 2 + K = (τ + 0) ^ 2 - K) := by
  intro h
  have hk0 : K = 0 := by nlinarith
  exact hK hk0

/-- For nonzero `δ`, the common-point condition fixes the common-time
parameter uniquely. -/
theorem radiation_common_point_unique_tau
    (τ δ K : ℝ) (hδ : δ ≠ 0)
    (hcond : 2 * δ * τ + δ ^ 2 = 2 * K) :
    τ = (2 * K - δ ^ 2) / (2 * δ) := by
  field_simp [hδ]
  nlinarith

/-- Swapping the two integration origins reverses their difference. -/
theorem radiation_origin_swap (tPlus tMinus : ℝ) :
    tMinus - tPlus = -(tPlus - tMinus) := by
  ring

end BornJanus
