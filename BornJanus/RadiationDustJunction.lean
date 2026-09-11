import Mathlib

namespace BornJanus

/-- Cleared-denominator form of the plus-sheet C1 junction condition.
For the radiation and dust first integrals this is `K = L * a`. -/
theorem plus_junction_scale
    {K L a : ℝ} (h : K = L * a) : K = L * a := h

/-- Cleared-denominator form of the minus-sheet C1 junction condition. -/
theorem minus_junction_scale
    {K L b : ℝ} (h : K = L * b) : K = L * b := h

/-- If both sheets share the same nonzero dust scale `L` and both C1 junction
conditions hold, their scale factors coincide at the junction. -/
theorem c1_junction_forces_common_scale
    {K L a b : ℝ} (hL : L ≠ 0)
    (ha : K = L * a) (hb : K = L * b) : a = b := by
  have hab : L * (a - b) = 0 := by
    calc
      L * (a - b) = L * a - L * b := by ring
      _ = 0 := by rw [← ha, ← hb]; ring
  rcases mul_eq_zero.mp hab with hzero | hdiff
  · exact (hL hzero).elim
  · linarith

/-- A nontrivial sharp transition cannot satisfy simultaneously the C1
velocity relation `K = L*a` and the stronger C2 acceleration relation
`2*K = L*a`.  Together they force `K=0`. -/
theorem c1_c2_matching_forces_trivial_radiation
    {K L a : ℝ} (hc1 : K = L * a) (hc2 : 2 * K = L * a) : K = 0 := by
  linarith

/-- At a common-scale C1 junction, the radiation and dust endpoint-slope
ratios are algebraically identical.  The hypotheses exclude the turning
surface where the displayed ratios are undefined. -/
theorem endpoint_slope_square_matches
    {K L a : ℝ} (ha : a ≠ 0)
    (hrad : 1 - K / a^2 ≠ 0)
    (hdust : 1 - L / a ≠ 0)
    (hKL : K = L * a) :
    (1 + K / a^2) / (1 - K / a^2)
      = (1 + L / a) / (1 - L / a) := by
  rw [hKL]
  field_simp [ha] at hrad hdust ⊢
  ring

/-- Algebraic common-point relation for the radiation quadrature.
It is the cleared version of equality of the two squared scale factors. -/
theorem radiation_common_point_quadratic
    {tau delta K : ℝ}
    (h : tau^2 + K = (tau + delta)^2 - K) :
    2 * delta * tau + delta^2 = 2 * K := by
  nlinarith

/-- Conversely, the quadratic modulus relation reconstructs equality of the
radiation squared scale factors at the common point. -/
theorem radiation_common_point_quadratic_converse
    {tau delta K : ℝ}
    (h : 2 * delta * tau + delta^2 = 2 * K) :
    tau^2 + K = (tau + delta)^2 - K := by
  nlinarith

/-- If radiation/matter equality on each sheet is encoded by conserved
charges `Rσ = Mσ aσ`, then a common-scale transition forces equality of the
charge ratios. -/
theorem common_transition_forces_charge_ratio_match
    {Rp Mp Rm Mm a b : ℝ}
    (hMp : Mp ≠ 0) (hMm : Mm ≠ 0)
    (hp : Rp = Mp * a) (hm : Rm = Mm * b) (hab : a = b) :
    Rp / Mp = Rm / Mm := by
  rw [hp, hm, hab]
  field_simp [hMp, hMm]
  ring

/-- Conversely, equal nonzero radiation-to-matter charge ratios define the
same candidate equality scale on both sheets. -/
theorem charge_ratio_match_gives_common_transition_scale
    {Rp Mp Rm Mm : ℝ}
    (hMp : Mp ≠ 0) (hMm : Mm ≠ 0)
    (h : Rp / Mp = Rm / Mm) :
    ∃ a : ℝ, Rp = Mp * a ∧ Rm = Mm * a := by
  refine ⟨Rp / Mp, ?_, ?_⟩
  · field_simp [hMp]
  · rw [h]
    field_simp [hMm]

end BornJanus
