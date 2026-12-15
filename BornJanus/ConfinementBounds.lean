import Mathlib

namespace BornJanus

/-!
# Negative mass cannot replace dark matter: algebraic kernels

Pass of 2026-12-15 (second part).  These are only the algebraic kernels of
`research/derivations/2026-12-15_negative_mass_cannot_replace_dark_matter.md`.
The integral statements (divergence theorem, virial theorem, orbit integration, ring potential,
comparison with data) are checked by `research/scripts/janus_confinement_bounds.py`, not here.
-/

/-! ## Flux theorem and its exact static version -/

/-- Gauss in the Janus Newtonian law: the mass seen through a closed surface is `M₊ - M₋`,
which never exceeds the plus mass inside when the felt minus mass is non-negative. -/
theorem flux_mass_le_plus (Mp Mn : ℝ) (h : 0 ≤ Mn) : Mp - Mn ≤ Mp := by
  linarith

/-- Komar integrand of the plus sheet `g₊ = -e^{2ψ} dt² + e^{-2ψ} ĝ`:
`n^i ∂_i N dA_h = ∂_n ψ dA_ĝ` with `N = e^ψ`, unit normal `e^ψ n̂`, area element `e^{-2ψ} dA_ĝ`. -/
theorem komar_integrand_plus (ψ dψ dA : ℝ) :
    Real.exp ψ * (Real.exp ψ * dψ) * (Real.exp (-2 * ψ) * dA) = dψ * dA := by
  have h : Real.exp ψ * Real.exp ψ * Real.exp (-2 * ψ) = Real.exp (ψ + ψ + -2 * ψ) := by
    rw [Real.exp_add, Real.exp_add]
  rw [show ψ + ψ + -2 * ψ = 0 by ring, Real.exp_zero] at h
  calc Real.exp ψ * (Real.exp ψ * dψ) * (Real.exp (-2 * ψ) * dA)
      = (Real.exp ψ * Real.exp ψ * Real.exp (-2 * ψ)) * (dψ * dA) := by ring
    _ = dψ * dA := by rw [h, one_mul]

/-- Komar integrand of the reciprocal sheet `g₋ = -e^{-2ψ} dt² + e^{2ψ} ĝ`: the same flux with the
opposite sign, so `M_K[g₋](S) = -M_K[g₊](S)` for every closed surface. -/
theorem komar_integrand_minus (ψ dψ dA : ℝ) :
    Real.exp (-ψ) * (-(Real.exp (-ψ) * dψ)) * (Real.exp (2 * ψ) * dA) = -(dψ * dA) := by
  have h : Real.exp (-ψ) * Real.exp (-ψ) * Real.exp (2 * ψ) = Real.exp (-ψ + -ψ + 2 * ψ) := by
    rw [Real.exp_add, Real.exp_add]
  rw [show -ψ + -ψ + 2 * ψ = 0 by ring, Real.exp_zero] at h
  calc Real.exp (-ψ) * (-(Real.exp (-ψ) * dψ)) * (Real.exp (2 * ψ) * dA)
      = -((Real.exp (-ψ) * Real.exp (-ψ) * Real.exp (2 * ψ)) * (dψ * dA)) := by ring
    _ = -(dψ * dA) := by rw [h, one_mul]

/-- Tolman weight of the plus sheet: `N dV_h = e^ψ e^{-3ψ} dV_ĝ = e^{-2ψ} dV_ĝ`. -/
theorem tolman_weight_plus (ψ : ℝ) : Real.exp ψ * Real.exp (-3 * ψ) = Real.exp (-2 * ψ) := by
  rw [← Real.exp_add]
  congr 1
  ring

/-- Tolman weight of the minus sheet: `N dV_h = e^{-ψ} e^{3ψ} dV_ĝ = e^{2ψ} dV_ĝ`. -/
theorem tolman_weight_minus (ψ : ℝ) : Real.exp (-ψ) * Real.exp (3 * ψ) = Real.exp (2 * ψ) := by
  rw [← Real.exp_add]
  congr 1
  ring

/-- Exact static flux theorem: `M_K = M_T⁺ - M_T⁻` and the other sheet's Tolman mass is
non-negative (strong energy condition in its own metric), hence `M_K ≤ M_T⁺`. -/
theorem komar_le_plus_tolman (MK Tp Tm : ℝ) (hK : MK = Tp - Tm) (hTm : 0 ≤ Tm) : MK ≤ Tp := by
  linarith

/-! ## Tidal virial bound -/

/-- For a traceless tide with smallest eigenvalue `c`:
`6 c² - (a² + b² + c²) = 2 (a - c)(b - c) ≥ 0`, so `|T|² ≤ 6 λ_min²`. -/
theorem traceless_frobenius_le (a b c : ℝ) (hsum : a + b + c = 0) (hca : c ≤ a) (hcb : c ≤ b) :
    a ^ 2 + b ^ 2 + c ^ 2 ≤ 6 * c ^ 2 := by
  have key : 6 * c ^ 2 - (a ^ 2 + b ^ 2 + c ^ 2)
      = 2 * ((a - c) * (b - c)) + (3 * c - a - b) * (a + b + c) := by ring
  have hprod : 0 ≤ (a - c) * (b - c) := mul_nonneg (sub_nonneg.2 hca) (sub_nonneg.2 hcb)
  rw [hsum, mul_zero, add_zero] at key
  linarith

/-- Trace-free part of one tracer's inertia tensor: `|x xᵀ - (r²/3) I|² = (2/3) r⁴`. -/
theorem tracefree_inertia_norm (x y z : ℝ) :
    (x * x - (x ^ 2 + y ^ 2 + z ^ 2) / 3) ^ 2 + (y * y - (x ^ 2 + y ^ 2 + z ^ 2) / 3) ^ 2
      + (z * z - (x ^ 2 + y ^ 2 + z ^ 2) / 3) ^ 2 + 2 * (x * y) ^ 2 + 2 * (x * z) ^ 2
      + 2 * (y * z) ^ 2 = 2 / 3 * (x ^ 2 + y ^ 2 + z ^ 2) ^ 2 := by
  ring

/-- The chain of the tidal virial bound: Cauchy-Schwarz, `|T| ≤ √6 λ`, `|Ĩ| ≤ ε S`, the tidal-radius
condition `λ ≤ κ = G M(<r_max)/r_max³` and `|W_self| ≥ κ S` give `|W_ext| ≤ √6 ε |W_self|`. -/
theorem tidal_virial_bound (TI NT NI lam S W κ ε : ℝ) (hNI0 : 0 ≤ NI) (hlam0 : 0 ≤ lam)
    (hS : 0 ≤ S) (hε : 0 ≤ ε) (hCS : |TI| ≤ NT * NI) (hT : NT ≤ Real.sqrt 6 * lam)
    (hI : NI ≤ ε * S) (hbound : lam ≤ κ) (hW : κ * S ≤ W) :
    |TI| ≤ Real.sqrt 6 * ε * W := by
  have h6 : 0 ≤ Real.sqrt 6 := Real.sqrt_nonneg 6
  have h1 : NT * NI ≤ (Real.sqrt 6 * lam) * NI := mul_le_mul_of_nonneg_right hT hNI0
  have h2 : (Real.sqrt 6 * lam) * NI ≤ (Real.sqrt 6 * lam) * (ε * S) :=
    mul_le_mul_of_nonneg_left hI (mul_nonneg h6 hlam0)
  have h3 : (Real.sqrt 6 * lam) * (ε * S) ≤ (Real.sqrt 6 * κ) * (ε * S) :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hbound h6) (mul_nonneg hε hS)
  have h4 : Real.sqrt 6 * ε * (κ * S) ≤ Real.sqrt 6 * ε * W :=
    mul_le_mul_of_nonneg_left hW (mul_nonneg h6 hε)
  have h5 : (Real.sqrt 6 * κ) * (ε * S) = Real.sqrt 6 * ε * (κ * S) := by ring
  linarith

/-- The largest anisotropy `ε' = √(2/3)` turns `√6 ε'` into `2`: the virial mass is at most `3 M₊`. -/
theorem sqrt6_mul_sqrt_two_thirds : Real.sqrt 6 * Real.sqrt (2 / 3) = 2 := by
  rw [← Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 6)]
  rw [show (6 : ℝ) * (2 / 3) = 2 ^ 2 by norm_num]
  exact Real.sqrt_sq (by norm_num)

/-- Point-like plus mass: on the zero-velocity surface along a compression axis of strength `m ≤ 2`
(in units of `|λ_min|`) the inflation `m ρ³ = 2 - 3ρ` is at most `2 - 3ρ*`, `2ρ*³ + 3ρ* - 2 = 0`. -/
theorem point_mass_inflation_le (m ρ ρs : ℝ) (hm : m ≤ 2) (hρ : 0 < ρ) (hρs : 0 < ρs)
    (h : m * ρ ^ 3 + 3 * ρ - 2 = 0) (hs : 2 * ρs ^ 3 + 3 * ρs - 2 = 0) :
    m * ρ ^ 3 ≤ 2 - 3 * ρs := by
  have h1 : 0 ≤ 2 * ρ ^ 3 + 3 * ρ - 2 := by
    have : 0 ≤ (2 - m) * ρ ^ 3 := mul_nonneg (by linarith) (le_of_lt (pow_pos hρ 3))
    nlinarith
  have h2 : ρs ≤ ρ := by
    by_contra hlt
    push_neg at hlt
    have hpos : 0 < ρs ^ 2 + ρs * ρ + ρ ^ 2 :=
      add_pos (add_pos (pow_pos hρs 2) (mul_pos hρs hρ)) (pow_pos hρ 2)
    have : 0 < (ρs - ρ) * (ρs ^ 2 + ρs * ρ + ρ ^ 2) := mul_pos (sub_pos.2 hlt) hpos
    nlinarith
  linarith

/-! ## Disks -/

/-- Midplane identity: with `Lap Φ = Φ_RR + Φ_R/R + Φ_zz` and `v² = R Φ_R`,
`Φ_zz = Lap Φ - (1/R) d(v²)/dR`, where `d(v²)/dR = Φ_R + R Φ_RR`. -/
theorem midplane_vertical_curvature (ΦRR ΦR Φzz R lap : ℝ) (hR : R ≠ 0)
    (hlap : lap = ΦRR + ΦR / R + Φzz) :
    Φzz = lap - (ΦR + R * ΦRR) / R := by
  rw [hlap]
  field_simp [hR] <;> ring

/-- Flat curve from point-like baryons plus a harmonic external field: `Δv² = v_f² - G M_b/R`, so
`Φ_ext,zz = -(1/R) d(Δv²)/dR = -G M_b/R³`, which cancels the baryons' own `+G M_b/R³`. -/
theorem flat_curve_vertical_cancellation (GM R : ℝ) (hR : R ≠ 0) :
    -(1 / R) * (GM / R ^ 2) + GM / R ^ 3 = 0 := by
  field_simp [hR] <;> ring

/-! ## Petit's exact solution and the amount of negative mass -/

/-- Deceleration parameter of `a = α² ch² u`, `ȧ = c th u`, `ä = c²/(2 α² ch⁴ u)`:
`q = -a ä/ȧ² = -1/(2 sh² u)`. -/
theorem petit_deceleration (α c ch sh : ℝ) (hα : α ≠ 0) (hc : c ≠ 0) (hch : ch ≠ 0) (hsh : sh ≠ 0) :
    -((c ^ 2 / (2 * α ^ 2 * ch ^ 4)) * (α ^ 2 * ch ^ 2)) / (c * (sh / ch)) ^ 2
      = -1 / (2 * sh ^ 2) := by
  field_simp [hα, hc, hch, hsh] <;> ring

/-- Friedmann equation of the same solution: `ȧ² = c² - c² α²/a`, i.e. `k = -1` and a negative
effective density. -/
theorem petit_friedmann_open (α c ch sh : ℝ) (hα : α ≠ 0) (hch : ch ≠ 0)
    (h : ch ^ 2 - sh ^ 2 = 1) :
    (c * (sh / ch)) ^ 2 = c ^ 2 - c ^ 2 * α ^ 2 / (α ^ 2 * ch ^ 2) := by
  have hs : sh ^ 2 = ch ^ 2 - 1 := by linarith
  rw [mul_pow, div_pow, hs]
  field_simp [hα, hch] <;> ring

/-- Felt negative density with `q₀ = -0.087` and `Ω_b = 0.0493`: `Ω₋ = Ω_b - 2 q₀ = 0.2233`. -/
theorem felt_negative_density : (493 / 10000 : ℝ) - 2 * (-87 / 1000) = 2233 / 10000 := by
  norm_num

/-- A depletion of the negative sea mimics at most the mean felt negative density. -/
theorem depletion_contrast_le (ρbar ρ : ℝ) (h : 0 ≤ ρ) : ρbar - ρ ≤ ρbar := by
  linarith

/-- Uniform ball of density `ρ` and radius `R_c`, seen in projection at `R = R_c`:
`ΔΣ = M/(π R_c²) - 0 = (4/3) ρ R_c`. -/
theorem ball_cavity_delta_sigma (ρ Rc : ℝ) (hRc : Rc ≠ 0) :
    (4 * Real.pi / 3 * ρ * Rc ^ 3) / (Real.pi * Rc ^ 2) - 0 = 4 / 3 * ρ * Rc := by
  have hπ : Real.pi ≠ 0 := Real.pi_ne_zero
  field_simp [hπ, hRc] <;> ring

/-! ## Data against the ceilings -/

/-- Milky Way with every assumption in favour of Janus (all baryons at +1σ, whole corona inside
40 kpc, mass at -1σ): the needed ratio `0.36e12 / 1.075e11` exceeds the absolute ceiling 3. -/
theorem milky_way_exceeds_absolute_ceiling : (3 : ℝ) < 360000000000 / 107500000000 := by
  norm_num

/-- Massive clusters: `1/f_b` with `f_b = 0.93 Ω_b/Ω_m` (Planck 2018 densities) exceeds 3. -/
theorem clusters_exceed_absolute_ceiling :
    (3 : ℝ) < 1 / ((93 / 100) * (2237 / (2237 + 12000 + 64))) := by
  norm_num

end BornJanus
