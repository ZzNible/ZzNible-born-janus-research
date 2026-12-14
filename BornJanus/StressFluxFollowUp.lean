import Mathlib

namespace BornJanus

/-!
# Stress-flux no-go, rotation and cross-Moller deck: algebraic kernels

Second pass of 2026-12-09.  These are only the algebraic kernels of
`research/derivations/2026-12-09_followup_stress_flux_no_go_rotation_and_cross_moller.md`.
The differential statements (stationary reduction, Weyl quadrature, flux integral, Ernst
potential of Kerr) are checked by `research/scripts/followup_checks.py`, not here.
-/

/-- Second-order source of the other sheet (convention `E_+ = -T`):
`E_-^(2) = T_2 + 2 V + K J_2`. -/
theorem other_sheet_second_order_source (Kh2 V T2 KJ2 : ℝ) (hplus : Kh2 + V = -T2) :
    -Kh2 + KJ2 + V = T2 + 2 * V + KJ2 := by
  linear_combination -hplus

/-- Canonical weight `-2/3` acting on a non-conserved field stress: `d = (P_T - 1) V` is the
gauge remnant that was missing in the first version of BJ-C337. -/
theorem canonical_cross_source_with_remnant (V d : ℝ) :
    2 * V + (-(2 / 3)) * (V + d) = (4 / 3) * V - (2 / 3) * d := by
  ring

/-- Stress-flux balance.  Through a closed surface around one body the other sheet needs the
flux `-F`; matter stress enters with the tangent `c`, so the field stress carries `(c - 1) F`. -/
theorem stress_flux_balance (c F Wflux : ℝ) (hbal : c * (-F) + Wflux = -F) :
    Wflux = (c - 1) * F := by
  linear_combination hbal

/-- Vacuum mirrored exteriors for separated supports force the reciprocity sign `c = +1`. -/
theorem vacuum_exterior_forces_reciprocity_sign (c F : ℝ) (hF : F ≠ 0)
    (hvac : (c - 1) * F = 0) : c = 1 := by
  rcases mul_eq_zero.mp hvac with h0 | h0
  · linarith
  · exact absurd h0 hF

/-- The linear antipode (`c = -1`) leaves twice the force to the field stress. -/
theorem antipode_leaves_twice_the_force (F : ℝ) : ((-1 : ℝ) - 1) * F = -2 * F := by
  ring

/-- Virial bookkeeping for the constant-density ball (`rho0 = 1`, `R = 1`, units of `pi^2`):
`P = 16/45`, `|Omega| = 16/15`, remnant amplitude `8 P = (8/3) |Omega|`. -/
theorem constant_density_virial : (3 : ℝ) * (16 / 45) = 16 / 15 := by
  norm_num

theorem constant_density_remnant : (8 : ℝ) * (16 / 45) = (8 / 3) * (16 / 15) := by
  norm_num

/-- An ultralocal linear map of the shift potential that is covariant under time shifts
`w -> w + d` is the identity. -/
theorem time_shift_covariance_forces_identity (c : ℝ)
    (h : ∀ w d : ℝ, c * (w + d) = c * w + d) : c = 1 := by
  have h1 := h 0 1
  norm_num at h1
  linarith

/-- In particular the antipode of the shift potential is not time-shift covariant. -/
theorem antipode_not_time_shift_covariant :
    ¬ (∀ w d : ℝ, (-1 : ℝ) * (w + d) = (-1) * w + d) := by
  intro h
  have h1 := h 0 1
  norm_num at h1

/-- Kerr pair under the Ernst inversion: `Sigma * Sigma' = N^2 + 4 M^2 A`, `A = a^2 cos^2`. -/
theorem kerr_ernst_modulus (r M A : ℝ) :
    (r ^ 2 + A) * ((r - 2 * M) ^ 2 + A) = (r ^ 2 - 2 * M * r + A) ^ 2 + 4 * M ^ 2 * A := by
  ring

/-- The frame-dragging denominators of the pair coincide. -/
theorem kerr_pair_denominator (r M A : ℝ) :
    (r - 2 * M) ^ 2 + A - 2 * (-M) * (r - 2 * M) = r ^ 2 + A - 2 * M * r := by
  ring

/-- Numerators of `omega' = -(1 - 2M/r) omega`, cleared of denominators. -/
theorem kerr_pair_numerator (r M a s : ℝ) :
    r * (2 * (-M) * a * (r - 2 * M) * s) = -(r - 2 * M) * (2 * M * a * r * s) := by
  ring

/-- Cross-Moller deck at second order: `-h - 2 G_S V` sends the solution with in-field `f`
(`h = f - G_R V`) to the solution with out-field `-f` (`-f - G_A V`). -/
theorem cross_moller_second_order (f R A : ℝ) :
    -(f - R) - 2 * ((R + A) / 2) = -f - A := by
  ring

/-- At second order the deck is an involution. -/
theorem cross_moller_involution (h R A : ℝ) :
    -(-h - 2 * ((R + A) / 2)) - 2 * ((R + A) / 2) = h := by
  ring

/-- Weight sum rule for a cubic vertex `b a^2`: the cubic variation of the action under
`a -> -a - 2 la g G_a(ab)`, `b -> -b - lb g G_b(a^2)` is `(2 la + lb - 2) v`. -/
theorem vertex_weight_sum_rule (la lb v : ℝ) (h : 2 * la + lb = 2) :
    2 * la * v + lb * v - 2 * v = 0 := by
  linear_combination v * h

theorem vertex_weight_sum_rule_converse (la lb v : ℝ) (hv : v ≠ 0)
    (h : 2 * la * v + lb * v - 2 * v = 0) : 2 * la + lb = 2 := by
  have h' : (2 * la + lb - 2) * v = 0 := by linear_combination h
  rcases mul_eq_zero.mp h' with h0 | h0
  · linarith
  · exact absurd h0 hv

/-- If the action is quadratic in `b`, putting the whole weight on the `b` leg is an exact
symmetry: reflection of `b` about its saddle point (`k * G = 1`, `q = a^2`). -/
theorem quadratic_leg_reflection_exact (k G b g q : ℝ) (hk : k * G = 1) :
    (1 / 2) * k * (-b - 2 * g * G * q) ^ 2 + g * (-b - 2 * g * G * q) * q
      = (1 / 2) * k * b ^ 2 + g * b * q := by
  linear_combination (2 * b * g * q + 2 * g ^ 2 * G * q ^ 2) * hk

/-!
## Third part (2026-12-09): published ansatz, free fall, Hohmann-Wohlfarth

Kernels of `research/derivations/2026-12-09_published_ansatz_free_fall_no_go_and_hohmann_wohlfarth.md`.
-/

/-- Free fall of dust: continuity of the image needs `a = -1`, momentum balance needs `a = +1`. -/
theorem free_fall_no_sign_assignment (a : ℝ) (hc : 1 + a = 0) (hm : 1 - a = 0) : False := by
  linarith

/-- With `a = b = -1` the missing stress has divergence `-2 rho grad Phi` (here `F = rho grad Phi`). -/
theorem free_fall_missing_stress (a b K F : ℝ) (ha : a = -1) (hb : b = -1) :
    (b - a) * K + (1 - a) * F = 2 * F := by
  rw [ha, hb]
  ring

/-- Reciprocal image of a star: mass `-M = -C R / 2` at the surface areal radius `R (1 - C)`
(`sinv` is the inverse of `1 - C`). -/
theorem reciprocal_image_mass (C R sinv : ℝ) (h : sinv * (1 - C) = 1) :
    (1 - C) * R * (1 - sinv) = -(C * R) := by
  linear_combination (-R) * h

/-- Determinant factor of the reciprocal closure at the redshift `1 + z = 3`. -/
theorem determinant_factor_at_redshift_three : (3 : ℝ) ^ 4 = 81 := by
  norm_num

/-- Same value at the surface of a star at the Buchdahl limit `C = 8/9`. -/
theorem buchdahl_surface_factor : ((1 : ℝ) - 8 / 9) ^ 2 * 81 = 1 := by
  norm_num

/-- First-order mass deficit when the determinant factor is kept with the published entries. -/
theorem image_mass_deficit_first_order : (-(3 : ℝ) / 2) + (3 / 2) * (3 / 5) = -(3 / 5) := by
  norm_num

/-- Central pressures of the two descriptions agree at Newtonian order only. -/
theorem central_values_agree_at_newtonian_order (C : ℝ) :
    (C / 4 + C ^ 2 / 4) - (C / 4 - C ^ 2 / 4) = C ^ 2 / 2 := by
  ring

/-- Hohmann-Wohlfarth: the mixing matrix of exactly opposite forces is singular. -/
theorem hw_target_mixing_singular : (1 : ℝ) * 1 - (-1) * (-1) = 0 := by
  norm_num

/-- The linear source matrix `[[1, 1], [-1, -1]]` of the published system is singular. -/
theorem published_linear_source_singular : (1 : ℝ) * (-1) - 1 * (-1) = 0 := by
  norm_num

/-!
## Fourth part (2026-12-09): exact static solutions with both kinds of mass

Kernels of `research/derivations/2026-12-09_exact_static_solutions_with_both_masses.md`.
`A`, `B`, `C` stand for `1/d_12^2`, `1/d_23^2`, `1/d_13^2`.
-/

/-- Two bodies: the conical defect `-4 q1 q2 / d^2` never vanishes. -/
theorem two_body_axis_never_regular (q1 q2 dinv2 : ℝ) (h1 : q1 ≠ 0) (h2 : q2 ≠ 0)
    (hd : dinv2 ≠ 0) : -4 * q1 * q2 * dinv2 ≠ 0 := by
  have hne : q1 * q2 * dinv2 ≠ 0 := mul_ne_zero (mul_ne_zero h1 h2) hd
  intro h
  apply hne
  linear_combination (-1 / 4 : ℝ) * h

/-- Three collinear bodies: with `q2 A = -q3 C` and `q1 A = q3 B` both inner segments are regular. -/
theorem three_body_axis_regular (q1 q2 q3 A B C : ℝ) (h2 : q2 * A = -(q3 * C))
    (h1 : q1 * A = q3 * B) :
    q1 * q2 * A + q1 * q3 * C = 0 ∧ (q2 * q3 * B + q1 * q3 * C) * A = 0 := by
  constructor
  · linear_combination q1 * h2
  · linear_combination (q3 * B) * h2 + (q3 * C) * h1

/-- Symmetric case `(m, -m/4, m)` at `(-L/2, 0, L/2)`, with `Linv = 1/L`. -/
theorem three_body_symmetric_regular (m Linv : ℝ) :
    m * (-(m / 4)) * (2 * Linv) ^ 2 + m * m * Linv ^ 2 = 0 := by
  ring

/-- Mass seen at infinity by the plus sheet, in units of `m`. -/
theorem three_body_far_mass : (1 : ℝ) - 1 / 4 + 1 = 7 / 4 := by
  norm_num

/-!
## Fifth part (2026-12-14): spherical bodies and small oscillations

Kernels of section 8 of
`research/derivations/2026-12-09_exact_static_solutions_with_both_masses.md`.
-/

/-- Exact balance of three Schwarzschild-type bodies `(m, mu, m)`: with `w = 2 m mu` and
`s = sqrt(L^2 - 3 m^2)`, the closed form `w = 2 m^2 - L^2 + L s` solves the balance equation
`m mu^2 + (L^2 - 2 m^2) mu + m^3 - m L^2 / 4 = 0` (multiplied by `4 m`). -/
theorem rod_balance_closed_form (m L s w : ℝ) (hs : s ^ 2 = L ^ 2 - 3 * m ^ 2)
    (hw : w = 2 * m ^ 2 - L ^ 2 + L * s) :
    w ^ 2 + 2 * (L ^ 2 - 2 * m ^ 2) * w + 4 * m ^ 4 - m ^ 2 * L ^ 2 = 0 := by
  rw [hw]
  linear_combination L ^ 2 * hs

/-- Centre of mass at rest: outer bodies displaced by `u`, middle body (mass `m/4`) by `-8 u`. -/
theorem centre_of_mass_condition (u : ℝ) : 2 * u + (1 / 4 : ℝ) * (-8 * u) = 0 := by
  ring

/-- Axial mode: restoring force `-36 u` on an outer body, so `omega^2 = 36 G m / L^3`. -/
theorem axial_mode_frequency (u : ℝ) : -2 * (u - u) + 4 * (-8 * u - u) = -36 * u := by
  ring

/-- Bending mode: transverse force `+18 u` on an outer body, so `omega^2 = -18 G m / L^3`. -/
theorem bending_mode_growth (u : ℝ) : -2 * (-8 * u - u) = 18 * u := by
  ring

/-- The dilation (outer bodies displaced by `-s` and `+s`) is neutral. -/
theorem dilation_is_neutral (s : ℝ) : -2 * (s - (-s)) + 4 * (0 - (-s)) = 0 := by
  ring

/-!
## Sixth part (2026-12-14): two-sheet cover in the Kerr family

Kernels of `research/derivations/2026-12-14_two_sheet_cover_kerr_family.md`.
-/

/-- `Delta` is invariant under the reflection `r -> 2M - r`. -/
theorem kerr_reflection_delta (r M a : ℝ) :
    (2 * M - r) ^ 2 - 2 * M * (2 * M - r) + a ^ 2 = r ^ 2 - 2 * M * r + a ^ 2 := by
  ring

/-- The Weyl coordinate `z = (r - M) cos theta` is invariant (`c = cos theta -> -c`). -/
theorem kerr_reflection_weyl_z (r M c : ℝ) : (2 * M - r - M) * (-c) = (r - M) * c := by
  ring

/-- Real part of `xi -> -xi`. -/
theorem kerr_reflection_xi (r M : ℝ) : (2 * M - r) - M = -(r - M) := by
  ring

/-- `Sigma` of the Janus partner equals `Sigma` at the mirror point (`A = a^2 cos^2 theta`). -/
theorem kerr_sigma_partner (r M A : ℝ) : (r - 2 * M) ^ 2 + A = (2 * M - r) ^ 2 + A := by
  ring

/-- Isotropic Schwarzschild, `u = 1/rho`: the reflection `u -> -u` swaps `psi` and `chi`. -/
theorem isotropic_reflection_swaps (M u : ℝ) : 1 + M / 2 * (-u) = 1 - M / 2 * u := by
  ring

/-!
## Seventh part (2026-12-14): a particle through the Kerr disk

Kernels of `research/derivations/2026-12-14_particle_through_the_kerr_disk.md`.
-/

/-- Top of the hill: `2 M r / (r^2 + a^2) = -M/a` at `r = -a`, cleared of denominators. -/
theorem axis_hill_height (M a : ℝ) : 2 * M * (-a) * a = -M * ((-a) ^ 2 + a ^ 2) := by
  ring

/-- Threshold speed: with `E2 = 1 + M/a` (`ainv = 1/a`), `v^2 = 1 - 1/E2 = M/(M + a)`,
cleared of denominators: `(E2 - 1)(M + a) = M E2`. -/
theorem crossing_speed (M a ainv : ℝ) (h : ainv * a = 1) :
    ((1 + M * ainv) - 1) * (M + a) = M * (1 + M * ainv) := by
  linear_combination M * h

/-- Static limit of the mirror potential: `(1 + 2M/(r - 2M)) (1 - 2M/r) = 1`, cleared. -/
theorem mirror_reciprocity_static (r M : ℝ) : (r - 2 * M + 2 * M) * (r - 2 * M) = r * (r - 2 * M) := by
  ring

/-!
## Eighth part (2026-12-14): the Kerr door and real bodies

Kernels of `research/derivations/2026-12-14_kerr_door_and_real_bodies.md`.
-/

/-- Real part of `w^2 + (z - i a)^2 = (r - i a c)^2` with `w^2 = (r^2 + a^2)(1 - c^2)`, `z = r c`. -/
theorem appell_branch_identity (r a c : ℝ) :
    (r ^ 2 + a ^ 2) * (1 - c ^ 2) + (r * c) ^ 2 - a ^ 2 = r ^ 2 - a ^ 2 * c ^ 2 := by
  ring

/-- The disk lies inside the body: with `I <= M R^2` and `w R <= c`, `J = I w <= M c R`,
i.e. `a = J/(M c) <= R`. -/
theorem ring_inside_body (M R I w c : ℝ) (hM : 0 ≤ M) (hR : 0 ≤ R) (hw : 0 ≤ w)
    (hI : I ≤ M * R ^ 2) (hv : w * R ≤ c) : I * w ≤ M * c * R := by
  have h1 : I * w ≤ M * R ^ 2 * w := mul_le_mul_of_nonneg_right hI hw
  have h2 : M * R * (w * R) ≤ M * R * c := mul_le_mul_of_nonneg_left hv (mul_nonneg hM hR)
  calc I * w ≤ M * R ^ 2 * w := h1
    _ = M * R * (w * R) := by ring
    _ ≤ M * R * c := h2
    _ = M * c * R := by ring

/-!
## Ninth part (2026-12-14): the Janus void

Kernels of `research/derivations/2026-12-14_janus_void_exact_equilibrium_and_lensing.md`.
-/

/-- The squared dust condition factorises: `(1-x)^2 (1-2y) - (1-y)^2 (1-2x) = (x-y)(x+y-2xy)`. -/
theorem dust_shell_factorisation (x y : ℝ) :
    (1 - x) ^ 2 * (1 - 2 * y) - (1 - y) ^ 2 * (1 - 2 * x) = (x - y) * (x + y - 2 * x * y) := by
  ring

/-- `m_in = -mu`, `m_out = mu R/(R + 2 mu)` solves `x + y = 2xy` (cleared of denominators,
`y (R + 2 mu) = mu`, `x R = -mu` in units where the shell radius is `R`). -/
theorem dust_shell_solution (mu R : ℝ) :
    -mu * (R + 2 * mu) + mu * R = 2 * (-mu) * mu := by
  ring

/-- `m_out^2 = mu * mu_own` with `m_out (R + 2 mu) = mu R` and `mu_own (R + 2 mu)^2 = mu R^2`. -/
theorem own_mass_relation (mu R mout muown : ℝ) (h1 : mout * (R + 2 * mu) = mu * R)
    (h2 : muown * (R + 2 * mu) ^ 2 = mu * R ^ 2) :
    (mout ^ 2 - mu * muown) * (R + 2 * mu) ^ 2 = 0 := by
  linear_combination (mout * (R + 2 * mu) + mu * R) * h1 - mu * h2

/-- Shell motion: `E + s u + k u^2 = E (1 - R u)^2` with `u = 1/R_t`, `s = -2 E R`, `k = E R^2`. -/
theorem shell_motion_closed_form (E R u : ℝ) :
    E + (-2 * E * R) * u + (E * R ^ 2) * u ^ 2 = E * (1 - R * u) ^ 2 := by
  ring

/-- Negative point lens, `beta = theta + 1/theta`: `theta (beta - 2) = (theta - 1)^2 >= 0`,
so no image with `0 < theta` has `beta < 2` (the umbra). -/
theorem negative_point_lens_umbra (t : ℝ) (ht : 0 < t) : 2 ≤ t + 1 / t := by
  have h1 : t * (1 / t) = 1 := mul_one_div_cancel ht.ne'
  by_contra hlt
  push_neg at hlt
  have h2 : t * (t + 1 / t) < t * 2 := mul_lt_mul_of_pos_left hlt ht
  nlinarith [sq_nonneg (t - 1), h1, h2]

end BornJanus
