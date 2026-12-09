# Claim delta - 2026-12-09 (second pass): stress-flux no-go, rotation, cross-Moller deck

Source note: `research/derivations/2026-12-09_followup_stress_flux_no_go_rotation_and_cross_moller.md`.
Checks: `research/scripts/followup_checks.py`. Lean: `BornJanus/StressFluxFollowUp.lean`.

## New claims

| ID | Status | Statement |
|---|---|---|
| BJ-C340 | PROVED_HERE | The quadratic field stress is not conserved inside matter (`d^j G2_ij = -2 Lap(U) d_i U`; static: `d^j(2 tau_ij) = 8 pi rho d_i psi`). A gauge-fixed Green operator returns `P_T X = X + Gamma^dagger zeta`; the defect reaches outside matter. For the harmonic-gauge reflection deck and a constant-density star the exterior remnant is `-(8/3)|Omega| d_i d_j (1/r)`. |
| BJ-C341 | PROVED_HERE (Kerr) + KNOWN_THEOREM | Stationary reduction `R = f Rhat + Lap f - (3/2)|grad f|^2/f + (1/4) f^3 |F|^2`. Kerr pair `(M,a;r) -> (-M,a;r-2M)` is the Ernst inversion: `f' = f/(f^2+chi^2)`, `chi' = -chi/(f^2+chi^2)`, `ghat` fixed, `omega'_phi = -(1 - 2M/r) omega_phi`. |
| BJ-C342 | PROVED_HERE (second order) | Static readouts `psi -> -psi`, `hhat -> c hhat + Y(psi,psi)`: the other sheet sees `8 pi c T_ij + W_c`, `d^j W_c,ij = 8 pi (c-1) rho d_i psi`, flux `-8 pi (c-1) F` around each body. Vacuum mirrored exteriors for all supports force `c = +1` (reciprocity sign, published pressure sign). |
| BJ-C343 | PROVED_HERE (formal, second order) | With `G_S` the canonical jet restricted to vacuum solutions is `W_out R_0 W_in^{-1}` (cross-Moller arrow `J_{+-}`); `G_R`, `G_A` give `W_in R_0 W_in^{-1}`, `W_out R_0 W_out^{-1}`. At this order the deck is an involution. |
| BJ-C344 | OPEN | Causality of the second-order readout with radiating minus matter: transposition exchanges `G_R` and `G_A`. |
| BJ-C345 | PROVED_HERE + NUMERICAL_EVIDENCE | A cubic vertex `b a^2` carries total weight 2 (`2 l_a + l_b = 2`). If the action is quadratic in `b`, the choice `(0, 2)` is an exact symmetry (reflection about the saddle). |
| BJ-C346 | SOURCE_JANUS + PROVED_HERE | Second read of arXiv:2412.04644 (eqs. 117, 120, 125, 126, 127, sec. 14) confirms BJ-C328 within the limits of the extraction. Ratio (127)/(120): `(1-C)/(1+C)` at the surface; 0.999992 (Sun), 0.43 surface and 0.23 centre (`C = 0.4`). |
| BJ-C347 | CONJECTURE | Programme reading: the published model is closest to option B on its static sector; a covariant completion keeps mirrored monopoles but not vacuum exteriors. |

## New no-gos

| ID | Status | Statement |
|---|---|---|
| NG-116 | PROVED_HERE (second order) | For `c != 1`, in particular the linear antipode, no second jet (no hook choice) gives vacuum mirrored exteriors for all static equilibrium configurations: the field stress must carry the flux `(c-1) F`. |
| NG-117 | PROVED_HERE | No exact local closure for rotating sources: ultralocal time-shift-covariant maps have `omega_- = omega`; `F_- = beta F` needs constant `beta` and `beta = -1` is not vacuum-preserving; an algebraic cross current forces `grad f = 0`. |

## Status changes

| ID | Change |
|---|---|
| BJ-C337 | Formula corrected: `E[g_-] = T + (4/3) V(s,s) + 2 V(s,f) - (2/3)(P_T - 1) V(s,s)`. Necessity of the field-stress term now proved (NG-116). |
| BJ-C335 | Text corrected: in GR `Y_B` has a gradient tail outside matter (BJ-C340). Membership in the hook class unchanged. |
| BJ-C328 | Verbatim re-check done (BJ-C346); radial identification of the two published metrics not confirmable. |
| BJ-C330 | Sourced stationary identity: closed negatively for local maps (NG-117). |
| BJ-C319 | Former conjecture (canonical jet = cross-Moller deck): PROVED_HERE at second order (BJ-C343). |

## Open questions

- OQ-A: **closed** (negative, NG-116; special sectors excepted).
- OQ-B: **closed** at second order (BJ-C343); higher orders and soft data open.
- OQ-C: **closed** for local maps (NG-117); first-derivative maps of the shift potential not classified.
- OQ-D: architecture decision between options A and B - still open, now a choice between covariance and
  vacuum exteriors.
- OQ-E (new): BJ-C344, retarded versus symmetric readout.
- OQ-F (new): explicit `W` for two bodies in option A and its effect on a minus test particle.
