import Mathlib

namespace BornJanus

/-!
# The Janus expansion law: algebraic kernels

Pass of 2026-12-15 (third part).  Kernels of
`research/derivations/2026-12-15_janus_cosmology_against_modern_data.md`.  Petit's exact solution for our
sheet is a `Λ = 0` dust Friedmann model with `Ω_eff = 2 q₀ < 0` and `k = -1`.  The fits to supernova and
BAO data are done by `research/scripts/janus_cosmology_modern_data.py`, not here.
-/

/-- Hubble rate of the Janus solution: `E² = 2q₀(1+z)³ + (1 - 2q₀)(1+z)² = (1+z)² (1 + 2q₀ z)`. -/
theorem janus_hubble_rate (q z : ℝ) :
    2 * q * (1 + z) ^ 3 + (1 - 2 * q) * (1 + z) ^ 2 = (1 + z) ^ 2 * (1 + 2 * q * z) := by
  ring

/-- Mattig's luminosity distance in Terrell's form, cleared of its denominator:
`q z + (q - 1)(s - 1) = q² [z + z²(1 - q)/(1 + q z + s)]` with `s² = 1 + 2 q z`. -/
theorem mattig_terrell (q z s : ℝ) (hs : s ^ 2 = 1 + 2 * q * z) :
    (q * z + (q - 1) * (s - 1)) * (1 + q * z + s)
      = q ^ 2 * (z * (1 + q * z + s) + z ^ 2 * (1 - q)) := by
  linear_combination (q - 1) * hs

/-- Deceleration history of dust without `Λ`: `q(z) = Ω_m(z)/2 = q₀ (1+z)/(1 + 2 q₀ z)`. -/
theorem janus_deceleration_history (q z : ℝ) (h1 : 1 + z ≠ 0) (h2 : 1 + 2 * q * z ≠ 0) :
    (2 * q * (1 + z) ^ 3 / ((1 + z) ^ 2 * (1 + 2 * q * z))) / 2 = q * (1 + z) / (1 + 2 * q * z) := by
  field_simp [h1, h2] <;> ring

/-- With `q₀ < 0` the Janus expansion accelerates at every epoch where the solution exists. -/
theorem janus_always_accelerating (q z : ℝ) (hq : q < 0) (h1 : 0 < 1 + z) (h2 : 0 < 1 + 2 * q * z) :
    q * (1 + z) / (1 + 2 * q * z) < 0 :=
  div_neg_of_neg_of_pos (mul_neg_of_neg_of_pos hq h1) h2

/-- ...and the acceleration is stronger in the past (cross-multiplied form of `q(z₂) < q(z₁)` for
`z₁ < z₂`): this is the prediction that the April 2025 manuscript says DESI confirms. -/
theorem janus_acceleration_stronger_in_past (q z1 z2 : ℝ) (hq : q < 0) (hz : z1 < z2) :
    q * (1 + z2) * (1 + 2 * q * z1) < q * (1 + z1) * (1 + 2 * q * z2) := by
  have hpos : 0 < (z2 - z1) * (1 - 2 * q) := mul_pos (sub_pos.2 hz) (by linarith)
  nlinarith [mul_neg_of_neg_of_pos hq hpos]

/-- Comoving expansion speed `ȧ(z)/ȧ₀ = √(1 + 2 q₀ z)`: for `q₀ < 0` it was smaller in the past.  DESI
measures the opposite between `z = 0.934` and `z = 2.33` (`ȧ` larger by 19 %). -/
theorem janus_adot_smaller_in_past (q z1 z2 : ℝ) (hq : q < 0) (hz : z1 < z2) (h2 : 0 ≤ 1 + 2 * q * z2) :
    Real.sqrt (1 + 2 * q * z2) < Real.sqrt (1 + 2 * q * z1) := by
  apply Real.sqrt_lt_sqrt h2
  nlinarith [mul_neg_of_neg_of_pos hq (sub_pos.2 hz)]

/-- The solution ends at `z_max = -1/(2 q₀)`: for `q₀ = -0.087`, `1 + 2 q₀ z = 0` at `z = 500/87 ≈ 5.75`. -/
theorem janus_zmax_petit : (1 : ℝ) + 2 * (-87 / 1000) * (500 / 87) = 0 := by
  norm_num

/-- DESI DR2 radial BAO: `ȧ(2.33)/ȧ(0.934) = (1.934 · 17.641)/(3.33 · 8.632) > 1.18`, whereas every Janus
solution gives a value below 1 (`janus_adot_smaller_in_past`). -/
theorem desi_adot_ratio_exceeds_one :
    (118 / 100 : ℝ) < (1934 / 1000 * (17641 / 1000)) / (333 / 100 * (8632 / 1000)) := by
  norm_num

end BornJanus
