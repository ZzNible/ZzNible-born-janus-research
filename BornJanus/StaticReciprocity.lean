import Mathlib

namespace BornJanus

/-!
# Static reciprocity (Buchdahl deck) and the covariant no-go: algebraic kernels

Pass of 2026-12-09.  These are only the algebraic kernels of
`research/derivations/2026-12-09_static_reciprocal_deck_exact_closure_and_covariant_no_go.md`.
The differential-geometric statements (static reduction of the Einstein tensor, the
three-graviton vertex) are checked by the exact scripts in `research/scripts/`, not here.

Inverses are encoded by an explicit partner variable with product `1`, so every proof is a
polynomial identity.
-/

/-- The reciprocal deck `g_tt -> 1/g_tt`, `g_ij -> g_tt^2 g_ij` is an involution on the
spatial factor: with `r = 1/g`, applying it twice returns `q`. -/
theorem recip_spatial_involution (g r q : ℝ) (hr : r * g = 1) :
    r ^ 2 * (g ^ 2 * q) = q := by
  linear_combination (q * (r * g + 1)) * hr

/-- Isotropic Schwarzschild, `N = (1-u)/(1+u)` and spatial factor `(1+u)^4`:
the reciprocal spatial factor `N^4 (1+u)^4` is the factor `(1-u)^4` of the opposite mass. -/
theorem schwarzschild_reciprocal_spatial (N u : ℝ) (h : N * (1 + u) = 1 - u) :
    N ^ 4 * (1 + u) ^ 4 = (1 - u) ^ 4 := by
  linear_combination
    ((N * (1 + u)) ^ 3 + (N * (1 + u)) ^ 2 * (1 - u) + (N * (1 + u)) * (1 - u) ^ 2
      + (1 - u) ^ 3) * h

/-- The conformal 3-metric factor `N^2 (1+u)^4` equals `(1-u^2)^2`: the dynamic soldering
calibrated on 2026-09-10 is the conformal 3-metric of the static reduction. -/
theorem schwarzschild_soldering (N u : ℝ) (h : N * (1 + u) = 1 - u) :
    N ^ 2 * (1 + u) ^ 4 = (1 - u ^ 2) ^ 2 := by
  linear_combination ((1 + u) ^ 2 * (N * (1 + u) + (1 - u))) * h

/-- Time-time Einstein identity for the reciprocal metric in reduced variables.
`E = e^{2 psi}`, `a = Lap psi`, `R = Rhat`, `n = |grad psi|^2`:
`G^t_t = -E (2a + R/2 - n)`, `G^k_k = E (-R/2 + n)`, and the reciprocal metric has
`G^t_t = -E⁻¹ (-2a + R/2 - n)`. -/
theorem reciprocal_einstein_tt (E Einv a R n : ℝ) (hE : E * Einv = 1) :
    -Einv * (-2 * a + R / 2 - n)
      = Einv ^ 2 * (-(-E * (2 * a + R / 2 - n)) + 2 * (E * (-R / 2 + n))) := by
  linear_combination (-(Einv * (2 * a - R / 2 + n))) * hE

/-- Spatial Einstein identity: the bracket `X` is even in `psi`, only the prefactor flips. -/
theorem reciprocal_einstein_spatial (E Einv X : ℝ) (hE : E * Einv = 1) :
    Einv * X = Einv ^ 2 * (E * X) := by
  linear_combination (-(Einv * X)) * hE

/-- Exact hydrostatic transfer: if the plus fluid obeys `p' = -(rho + p) psi'`, the effective
partner source `e^{-4 psi} (-(rho + 6 p), + p)` obeys the hydrostatic equation of the
reciprocal metric (lapse `e^{-psi}`), with the common factor `e^{-4 psi}` removed. -/
theorem hydrostatic_transfer (rho p dp dpsi : ℝ) (h : dp = -(rho + p) * dpsi) :
    dp - 4 * dpsi * p = (-(rho + 6 * p) + p) * dpsi := by
  linear_combination h

/-- The published `(rho, +p)` interaction tensor with unit determinant factor leaves the
residual `-2 p psi'` in the same equation: consistent only in the Newtonian limit. -/
theorem published_law_residual (rho p dp dpsi : ℝ) (h : dp = -(rho + p) * dpsi) :
    dp - (-rho + p) * dpsi = -2 * p * dpsi := by
  linear_combination h

/-- Cubic-order cancellation for the canonical SGR second jet `J_2 = -(2/3) G V`
with `<K h, G V(h,h)> = 3 S_3(h)`:  `-<K h, J_2> - 2 S_3 = 0`. -/
theorem sgr_cubic_cancellation (S3 : ℝ) : -(-(2 / 3) * (3 * S3)) - 2 * S3 = 0 := by
  ring

/-- Canonical second-order cross source: `K h⁻_2 + V = (1/3) V + V = (4/3) V`. -/
theorem canonical_cross_source_weight (V : ℝ) : (1 / 3) * V + V = (4 / 3) * V := by
  ring

/-- A local second-jet shift with its source-supported compensator lies in the hook class:
`<K phi, lam (phi^2 - G(phi K phi))> = lam (A - B)` with `B = A` by symmetry of `G`. -/
theorem compensated_shift_in_hook_class (lam A B : ℝ) (hB : B = A) : lam * (A - B) = 0 := by
  rw [hB]
  ring

/-- Arithmetic of the on-shell argument.  `j_i` are the three cyclic pairings
`<K h_a, J_2(h_b, h_c)>`, `v` the cubic vertex.  SGR gives `j_1 + j_2 + j_3 = -2 v`.
A finite-jet readout makes every `j_i` vanish on shell, hence `v = 0`. -/
theorem local_readout_and_sgr_kill_vertex (j1 j2 j3 v : ℝ)
    (hsgr : j1 + j2 + j3 = -2 * v) (h1 : j1 = 0) (h2 : j2 = 0) (h3 : j3 = 0) : v = 0 := by
  linarith

/-- Same arithmetic for a local cross source of the other sheet: `j_i + 2 v = m_i` with
`m_i` proportional to linearized equations of motion gives `4 v = m_1 + m_2 + m_3`. -/
theorem local_cross_source_and_sgr (j1 j2 j3 v m1 m2 m3 : ℝ)
    (hsgr : j1 + j2 + j3 = -2 * v)
    (h1 : j1 + 2 * v = m1) (h2 : j2 + 2 * v = m2) (h3 : j3 + 2 * v = m3) :
    4 * v = m1 + m2 + m3 := by
  linarith

/-- Dust-ball witness.  The second-order conservation residual of a covariant algebraic
cross source is `c * (Phi d rho) + (c - 2 a) * (rho d Phi)`.  If it vanishes for independent
values of the two monomials, both the completion `c` and the linear coupling `a` vanish. -/
theorem no_covariant_algebraic_cross_source {c a : ℝ}
    (h : ∀ x y : ℝ, c * x + (c - 2 * a) * y = 0) : c = 0 ∧ a = 0 := by
  have h1 := h 1 0
  have h2 := h 0 1
  norm_num at h1 h2
  constructor <;> linarith

/-- The linearized reciprocal deck sends `alpha (-tt + xx)` to `alpha tt + 3 alpha xx`.
Boost invariance in the `(t,x)` plane would need `alpha = -(3 alpha)`. -/
theorem reciprocal_tangent_not_boost_invariant (alpha : ℝ) (h : alpha = -(3 * alpha)) :
    alpha = 0 := by
  linarith

/-- Kerr: `Delta = r^2 - 2 M r + a^2` is invariant under `(M, r) -> (-M, r - 2M)`, so the
conformal 3-metric is fixed by the Ernst inversion. -/
theorem kerr_delta_invariant (r M a : ℝ) :
    (r - 2 * M) ^ 2 - 2 * (-M) * (r - 2 * M) + a ^ 2 = r ^ 2 - 2 * M * r + a ^ 2 := by
  ring

end BornJanus
