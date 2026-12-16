import Mathlib

namespace BornJanus

/-!
# What a Janus expansion would need: algebraic kernels

Pass of 2026-12-16.  Kernels of `research/derivations/2026-12-16_what_janus_expansion_would_need.md`.
The fits are done by `research/scripts/janus_expansion_requirements.py`, not here.

Friedmann form used: `H²/H₀² = Ω_M (1+z)³ + Ω_k (1+z)² - Ω̃(z)`, where `Ω̃ ≥ 0` is the felt density of
the other sheet (it repels our matter).  Comoving speed: `ȧ²/H₀² = Ω_M (1+z) + Ω_k - g(z)`,
`g = Ω̃/(1+z)²`.  Radiation is left out of these kernels (it moves the numbers by less than 0.001).
-/

/-! ## 1. The published equation locks the sign of the acceleration -/

/-- In Petit's published system the equation of our sheet, `a² ä = -(4πG/c²) E`, contains only the
constant `E = ρ c² a³ + ρ̄ c̄² ā³`: two histories of the other sheet with the same `E` give the same
`a² ä`, whatever the ratio `ā/a` or `c̄` does. -/
theorem our_sheet_sees_only_E (G c E1 E2 lhs1 lhs2 : ℝ) (h1 : lhs1 = -(4 * Real.pi * G / c ^ 2) * E1)
    (h2 : lhs2 = -(4 * Real.pi * G / c ^ 2) * E2) (hE : E1 = E2) : lhs1 = lhs2 := by
  rw [h1, h2, hE]

/-- Sign lock: at two epochs with any positive values `k₁ = 4πG₁/c₁²`, `k₂ = 4πG₂/c₂²` (so `G` and `c`
may vary) and the same nonzero `E`, the two values of `a² ä = -k E` have the same sign.  The expansion
either accelerates forever or decelerates forever: no transition. -/
theorem acceleration_sign_locked (k1 k2 E : ℝ) (hk1 : 0 < k1) (hk2 : 0 < k2) (hE : E ≠ 0) :
    0 < (-(k1 * E)) * (-(k2 * E)) := by
  have hE2 : 0 < E ^ 2 := by
    rcases lt_or_gt_of_ne hE with h | h <;> nlinarith
  calc (0 : ℝ) < k1 * k2 * E ^ 2 := mul_pos (mul_pos hk1 hk2) hE2
    _ = (-(k1 * E)) * (-(k2 * E)) := by ring

/-! ## 2. Sum rule and the kinematic ceiling -/

/-- Sum rule: without a component of positive energy besides matter, the curvature term is at least
`1 - Ω_M - Ω_r`, i.e. about 0.95 when the only attractive matter is the baryons. -/
theorem sum_rule_curvature (Om Or Ok Ox : ℝ) (hsum : Ok = 1 - Om - Or + Ox) (hOx : 0 ≤ Ox) :
    1 - Om - Or ≤ Ok := by
  linarith

/-- Drop that `g` must make between two epochs, from the comoving speeds `ȧ₁² = X` and `ȧ₂² = R² X`
(curvature cancels). -/
theorem g_drop_identity (Ob Ok g1 g2 X R2 z1 z2 : ℝ) (h1 : X = Ob * (1 + z1) + Ok - g1)
    (h2 : R2 * X = Ob * (1 + z2) + Ok - g2) :
    g1 - g2 = (R2 - 1) * X - Ob * (z2 - z1) := by
  linarith

/-- With DESI's ratio at 2 sigma (`R² ≥ 1.318`), baryons `Ω_b = 0.0493` and `ȧ(0.934) ≥ 0.47 ȧ₀`
(`X ≥ 0.22`), the drop is positive. -/
theorem g_drop_positive : (0 : ℝ) < (1318 / 1000 - 1) * (22 / 100) - (493 / 10000) * (1396 / 1000) := by
  norm_num

/-- A felt component with `w ≥ -1/3` has `g ∝ (1+z)^(3w+1)` with a non-negative exponent: it can only
grow toward the past. -/
theorem component_g_nondecreasing (c x1 x2 m : ℝ) (hc : 0 ≤ c) (hx : 0 ≤ x1) (h12 : x1 ≤ x2) (hm : 0 ≤ m) :
    c * x1 ^ m ≤ c * x2 ^ m :=
  mul_le_mul_of_nonneg_left (Real.rpow_le_rpow hx h12 hm) hc

/-- Ceiling: if `g` does not decrease toward the past, the comoving speed can grow toward the past by
at most the baryon term: `R² X ≤ X + Ω_b (z₂ - z₁)`. -/
theorem adot_ratio_ceiling (Ob Ok g1 g2 X R2 z1 z2 : ℝ) (h1 : X = Ob * (1 + z1) + Ok - g1)
    (h2 : R2 * X = Ob * (1 + z2) + Ok - g2) (hmono : g1 ≤ g2) :
    R2 * X ≤ X + Ob * (z2 - z1) := by
  linarith

/-- With `ȧ(0.934) = 0.88 ȧ₀` (`X = 0.78`) the ceiling on `R²` is about 1.088, below DESI's 2-sigma
lower value `1.149² = 1.320`. -/
theorem ceiling_below_desi :
    (1 : ℝ) + (493 / 10000) * (1396 / 1000) / (78 / 100) < (1149 / 1000) ^ 2 := by
  norm_num

/-- Hence no sum of such components can make the drop: a positive drop and a non-decreasing `g` are
incompatible. -/
theorem no_drop_from_slow_components (g1 g2 drop : ℝ) (hdrop : g1 - g2 = drop) (hpos : 0 < drop)
    (hmono : g1 ≤ g2) : False := by
  linarith

/-! ## 3. Separately conserved fluids cannot rise then fall -/

/-- Lagrange identity for two fluids with `g = c₁ A + c₂ B`, `A = e^{n₁ s}`, `B = e^{n₂ s}`
(`s = ln(1+z)`): `g g'' - g'² = c₁ c₂ (n₁ - n₂)² A B`. -/
theorem two_fluid_lagrange (c1 c2 n1 n2 A B : ℝ) :
    (c1 * A + c2 * B) * (c1 * n1 ^ 2 * A + c2 * n2 ^ 2 * B) - (c1 * n1 * A + c2 * n2 * B) ^ 2
      = c1 * c2 * (n1 - n2) ^ 2 * A * B := by
  ring

/-- The same for three fluids: the sum of the pair terms. -/
theorem three_fluid_lagrange (c1 c2 c3 n1 n2 n3 A B C : ℝ) :
    (c1 * A + c2 * B + c3 * C) * (c1 * n1 ^ 2 * A + c2 * n2 ^ 2 * B + c3 * n3 ^ 2 * C)
      - (c1 * n1 * A + c2 * n2 * B + c3 * n3 * C) ^ 2
      = c1 * c2 * (n1 - n2) ^ 2 * A * B + c1 * c3 * (n1 - n3) ^ 2 * A * C
        + c2 * c3 * (n2 - n3) ^ 2 * B * C := by
  ring

/-- With non-negative densities the pair terms are non-negative, so `(ln g)'' ≥ 0`: `g` is log-convex. -/
theorem three_fluid_log_convex (c1 c2 c3 n1 n2 n3 A B C : ℝ) (h1 : 0 ≤ c1) (h2 : 0 ≤ c2) (h3 : 0 ≤ c3)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hC : 0 ≤ C) :
    0 ≤ (c1 * A + c2 * B + c3 * C) * (c1 * n1 ^ 2 * A + c2 * n2 ^ 2 * B + c3 * n3 ^ 2 * C)
      - (c1 * n1 * A + c2 * n2 * B + c3 * n3 * C) ^ 2 := by
  rw [three_fluid_lagrange]
  positivity

/-- A convex function on an interval never exceeds the larger of its two end values. -/
theorem convex_no_interior_peak (f : ℝ → ℝ) (a b m : ℝ) (hf : ConvexOn ℝ (Set.Icc a b) f) (ham : a ≤ m)
    (hmb : m ≤ b) : f m ≤ max (f a) (f b) := by
  have hab : a ≤ b := le_trans ham hmb
  apply hf.le_on_segment (Set.left_mem_Icc.mpr hab) (Set.right_mem_Icc.mpr hab)
  rw [segment_eq_Icc hab]
  exact ⟨ham, hmb⟩

/-- So `ln g` cannot rise from today to `z₁` and then fall to `z₂`: the observed sequence
(acceleration since `z ≈ 0.93`, deceleration before) is out of reach of any mixture of separately
conserved negative fluids when the baryons are the only attractive matter. -/
theorem no_rise_then_fall (f : ℝ → ℝ) (a b m : ℝ) (hf : ConvexOn ℝ (Set.Icc a b) f) (ham : a ≤ m)
    (hmb : m ≤ b) (hrise : f a < f m) (hfall : f b < f m) : False :=
  absurd (convex_no_interior_peak f a b m hf ham hmb) (not_le.mpr (max_lt hrise hfall))

end BornJanus
