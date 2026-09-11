import Mathlib

namespace BornJanus

/-- Algebraic core of the anchored radiation endpoint transport equation.
If `bdot = slope * adot` and the two squared velocities obey the Janus
radiation first-integral forms, then the endpoint slope obeys the relational
transport equation. -/
theorem radiation_relational_transport
    (K a b adot bdot slope : ℝ)
    (hchain : bdot = slope * adot)
    (ha : adot ^ 2 = 1 - K / a ^ 2)
    (hb : bdot ^ 2 = 1 + K / b ^ 2) :
    slope ^ 2 * (1 - K / a ^ 2) = 1 + K / b ^ 2 := by
  calc
    slope ^ 2 * (1 - K / a ^ 2)
        = slope ^ 2 * adot ^ 2 := by rw [ha]
    _ = (slope * adot) ^ 2 := by ring
    _ = bdot ^ 2 := by rw [hchain]
    _ = 1 + K / b ^ 2 := hb

/-- A differentiable one-variable involution at a fixed point has, at the
purely algebraic derivative level, a slope whose square is one.  Combining
that condition with the Janus radiation relational equation at `a=b` forces
`K=0`.  The calculus statement producing `slope^2=1` is kept separate. -/
theorem radiation_fixed_point_involution_forces_K_zero
    (K a slope : ℝ) (ha : a ≠ 0)
    (hinvol : slope ^ 2 = 1)
    (hrad : slope ^ 2 * (1 - K / a ^ 2) = 1 + K / a ^ 2) :
    K = 0 := by
  rw [hinvol] at hrad
  have hdiv : K / a ^ 2 = 0 := by linarith
  exact (div_eq_zero_iff).mp hdiv |>.resolve_right (pow_ne_zero 2 ha)

/-- Contrapositive form used as the finite algebraic no-go witness: with
nonzero radiation parameter `K`, the involution-slope condition and the
radiation fixed-point transport relation cannot both hold. -/
theorem radiation_nonzero_K_rules_out_fixed_point_involution
    (K a slope : ℝ) (ha : a ≠ 0) (hK : K ≠ 0)
    (hinvol : slope ^ 2 = 1) :
    ¬ (slope ^ 2 * (1 - K / a ^ 2) = 1 + K / a ^ 2) := by
  intro hrad
  exact hK (radiation_fixed_point_involution_forces_K_zero K a slope ha hinvol hrad)

/-- Once the plus squared velocity is nonzero, the relational equation fixes
the square of the endpoint slope as the ratio of the two Janus factors. -/
theorem radiation_slope_square_ratio
    (K a b slope : ℝ)
    (hden : 1 - K / a ^ 2 ≠ 0)
    (hrel : slope ^ 2 * (1 - K / a ^ 2) = 1 + K / b ^ 2) :
    slope ^ 2 = (1 + K / b ^ 2) / (1 - K / a ^ 2) := by
  apply (eq_div_iff hden).2
  exact hrel

/-- At a common endpoint `a=b`, the radiation slope square is the asymmetric
ratio `(1+u)/(1-u)`. -/
theorem radiation_common_point_slope_ratio
    (K a slope : ℝ)
    (hden : 1 - K / a ^ 2 ≠ 0)
    (hrel : slope ^ 2 * (1 - K / a ^ 2) = 1 + K / a ^ 2) :
    slope ^ 2 = (1 + K / a ^ 2) / (1 - K / a ^ 2) := by
  exact radiation_slope_square_ratio K a a slope hden hrel

end BornJanus
