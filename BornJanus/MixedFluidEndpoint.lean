import Mathlib

namespace BornJanus

noncomputable section

/-- Plus-receiving mixed dust+radiation cross source in the projective isotropic
benchmark.  `M` and `R` are the minus-sheet conserved dust and radiation
charges, while `a,b` are the plus/minus scale factors. -/
def projectiveMixedCrossPlus (a b M R : ℝ) : ℝ :=
  (b / a)^3 * (M / b^3 + (b / a) * (R / b^4))

/-- Exact charge collapse: the source expressed through the projective
Jacobian and the emitting scale `b` becomes a sum involving only the receiving
scale `a`. -/
theorem projective_mixed_cross_plus_collapse
    {a b M R : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    projectiveMixedCrossPlus a b M R = M / a^3 + R / a^4 := by
  unfold projectiveMixedCrossPlus
  field_simp [ha, hb]
  ring

/-- Reverse-sheet analogue of the projective mixed cross source. -/
def projectiveMixedCrossMinus (a b M R : ℝ) : ℝ :=
  (a / b)^3 * (M / a^3 + (a / b) * (R / a^4))

/-- Exact reverse charge collapse. -/
theorem projective_mixed_cross_minus_collapse
    {a b M R : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    projectiveMixedCrossMinus a b M R = M / b^3 + R / b^4 := by
  unfold projectiveMixedCrossMinus
  field_simp [ha, hb]
  ring

/-- Normalized mixed first-integral candidate on the plus branch.  This is a
Born--Janus completion benchmark, not asserted here as a published Janus law. -/
def mixedPlusSq (a L K : ℝ) : ℝ := 1 - L / a - K / a^2

/-- Normalized mixed first-integral candidate on the minus branch. -/
def mixedMinusSq (b L K : ℝ) : ℝ := 1 + L / b + K / b^2

/-- The candidate reduces to the normalized dust benchmark when `K = 0`. -/
theorem mixed_plus_dust_limit (a L : ℝ) :
    mixedPlusSq a L 0 = 1 - L / a := by
  simp [mixedPlusSq]

/-- Minus-sheet dust limit. -/
theorem mixed_minus_dust_limit (b L : ℝ) :
    mixedMinusSq b L 0 = 1 + L / b := by
  simp [mixedMinusSq]

/-- The candidate reduces to the normalized radiation benchmark when `L = 0`. -/
theorem mixed_plus_radiation_limit (a K : ℝ) :
    mixedPlusSq a 0 K = 1 - K / a^2 := by
  simp [mixedPlusSq]

/-- Minus-sheet radiation limit. -/
theorem mixed_minus_radiation_limit (b K : ℝ) :
    mixedMinusSq b 0 K = 1 + K / b^2 := by
  simp [mixedMinusSq]

/-- Algebraic kernel of the relational endpoint equation.  If the two squared
velocities satisfy the mixed first integrals and the common-time chain rule
`vb = B' * va`, then `(B')^2 mixedPlusSq = mixedMinusSq`. -/
theorem mixed_relational_endpoint
    {a b L K va vb dB : ℝ}
    (hplus : va^2 = mixedPlusSq a L K)
    (hminus : vb^2 = mixedMinusSq b L K)
    (hchain : vb = dB * va) :
    dB^2 * mixedPlusSq a L K = mixedMinusSq b L K := by
  rw [← hplus, ← hminus, hchain]
  ring

/-- Algebraic shadow of the quadrature relative-phase argument: if both branch
quadratures advance with the same common-time rate, their difference has zero
rate.  The analytic theorem that the displayed quadratures have rate one is a
separate calculus statement. -/
theorem equal_quadrature_rates_give_constant_relative_rate
    {dThetaPlus dThetaMinus : ℝ}
    (hp : dThetaPlus = 1) (hm : dThetaMinus = 1) :
    dThetaMinus - dThetaPlus = 0 := by
  rw [hp, hm]
  norm_num

end

end BornJanus
