import Mathlib

namespace BornJanus

noncomputable section

/-- Isotropic projective interpolation of the minus scale factor.
`a` is the plus scale, `b` the physical minus scale, and `v` the normalized
normal/embedding parameter. -/
def projectiveB (a b v : ℝ) : ℝ :=
  a / (1 - v * (1 - a / b))

/-- At the physical slice `v = 1`, the projective interpolation returns `b`. -/
theorem projectiveB_at_one {a b : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    projectiveB a b 1 = b := by
  unfold projectiveB
  field_simp [ha, hb]
  ring

/-- At the common slice `v = 0`, the interpolation returns `a`. -/
theorem projectiveB_at_zero (a b : ℝ) :
    projectiveB a b 0 = a := by
  simp [projectiveB]

/-- Algebraic form of the normalized clock-velocity logarithmic derivative
at the physical slice: `(∂_v b)/b = b/a - 1`.
We encode only the rational identity needed by the analytic derivative proof. -/
theorem projective_normal_ratio_identity {a b : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    (1 - a / b) / (a / b) = b / a - 1 := by
  field_simp [ha, hb]

/-- The parent-lapse derivative has the opposite sign to the normalized
clock-velocity derivative. -/
theorem lapse_ratio_from_normal_ratio (omega : ℝ) :
    -(omega - 1) = 1 - omega := by
  ring

/-- Dimensionless FLRW stress pullback density factor after the volume ratio
is stripped off.  `A` and `B` are the temporal and lapse-to-spatial Jacobian
entries. -/
def densityFactor (A B rho p : ℝ) : ℝ :=
  A * rho - 3 * B * p

/-- Dimensionless FLRW stress pullback pressure factor after the volume ratio
is stripped off. -/
def pressureFactor (C D rho p : ℝ) : ℝ :=
  D * p - C * rho / 3

/-- The projective Jacobian leaves dust unchanged after the determinant factor. -/
theorem projective_dust_density (omega rho : ℝ) :
    densityFactor 1 (1 - omega) rho 0 = rho := by
  simp [densityFactor]

/-- The projective Jacobian preserves zero dust pressure. -/
theorem projective_dust_pressure (omega rho : ℝ) :
    pressureFactor 0 omega rho 0 = 0 := by
  simp [pressureFactor]

/-- For radiation `p = rho/3`, the projective Jacobian supplies exactly the
extra factor `omega = b/a` in the density channel. -/
theorem projective_radiation_density (omega rho : ℝ) :
    densityFactor 1 (1 - omega) rho (rho / 3) = omega * rho := by
  unfold densityFactor
  ring

/-- For radiation `p = rho/3`, the projective Jacobian supplies the same
`omega` factor in the pressure channel. -/
theorem projective_radiation_pressure (omega rho : ℝ) :
    pressureFactor 0 omega rho (rho / 3) = omega * (rho / 3) := by
  unfold pressureFactor
  ring

/-- For a noninteracting dust+radiation mixture, the universal projective
stress Jacobian weights the dust density by one and the radiation density by
`omega`, without an EOS label in the gravitational map. -/
theorem projective_dust_radiation_mixture_density
    (omega rhoM rhoR : ℝ) :
    densityFactor 1 (1 - omega) (rhoM + rhoR) (rhoR / 3)
      = rhoM + omega * rhoR := by
  unfold densityFactor
  ring

/-- The pressure channel of the same mixture receives only the radiation
pressure and carries the projective `omega` factor. -/
theorem projective_dust_radiation_mixture_pressure
    (omega rhoM rhoR : ℝ) :
    pressureFactor 0 omega (rhoM + rhoR) (rhoR / 3)
      = omega * (rhoR / 3) := by
  unfold pressureFactor
  ring

/-- Universal isotropic metric-chain-rule source factor for `p = w rho`. -/
theorem projective_constant_w_density (omega w rho : ℝ) :
    densityFactor 1 (1 - omega) rho (w * rho)
      = (1 + 3 * w * (omega - 1)) * rho := by
  unfold densityFactor
  ring

/-- Dust and radiation endpoints of the universal stress-linear factor. -/
theorem affine_w_factor_hits_endpoints (omega : ℝ) :
    (1 + 3 * (0 : ℝ) * (omega - 1) = 1) ∧
    (1 + 3 * ((1 : ℝ) / 3) * (omega - 1) = omega) := by
  constructor <;> ring

/-- The previously attractive exponential interpolation and the universal
stress-linear interpolation agree automatically at the dust endpoint. -/
theorem dust_endpoint_exponential_equals_affine (omega : ℝ) :
    omega ^ (0 : ℕ) = 1 + 3 * (0 : ℝ) * (omega - 1) := by
  norm_num

/-- Matrix-free scalar form of the inverse-coframe projective relation:
if `k = 1/a - 1/b`, then `1 / (1/a - k) = b`. -/
theorem inverse_coframe_scalar_reciprocity {a b : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    1 / (1 / a - (1 / a - 1 / b)) = b := by
  field_simp [ha, hb]
  ring

/-- The inverse-coframe separation changes sign under sheet exchange. -/
theorem inverse_coframe_sheet_exchange (aInv bInv : ℝ) :
    bInv - aInv = -(aInv - bInv) := by
  ring

end

end BornJanus
