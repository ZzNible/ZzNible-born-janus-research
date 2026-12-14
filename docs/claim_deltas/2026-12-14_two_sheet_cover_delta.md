# Claim delta - 2026-12-14: two-sheet cover in the Kerr family

Source note: `research/derivations/2026-12-14_two_sheet_cover_kerr_family.md`.
Checks: `research/scripts/kerr_two_sheet_cover.py`. Lean: `BornJanus/StressFluxFollowUp.lean` (sixth part).

| ID | Status | Statement |
|---|---|---|
| BJ-C361 | PROVED_HERE + KNOWN_THEOREM | On Kerr the Janus deck (Ernst inversion) is `xi -> -xi`: `r -> 2M - r`, `theta -> pi - theta`. Weyl coordinates are unchanged; the extended manifold covers the Weyl half-plane twice. |
| BJ-C362 | PROVED_HERE | `Kerr(-M,a)(r - 2M, theta) = Kerr(M,a)(2M - r, pi - theta)`: the partner metric is the same solution at the mirror point; the mirror of `r > 2M` is the sheet `r < 0` of mass `-M`. |
| BJ-C363 | PROVED_HERE | Schwarzschild, isotropic radius: `R: rho -> -rho` (mass sign) and `I: rho -> M^2/(4 rho)` (lapse sign) commute; four regions `(+-M, +-lapse)`. Reversing the lapse does not change the gravitational mass. |
| BJ-C364 | CONJECTURE | For analytic static or stationary vacuum exteriors the Janus partner is the other branch of the analytic continuation of the same solution. |

## Third part: a particle through the disk

Source note: `research/derivations/2026-12-14_particle_through_the_kerr_disk.md`.
Checks: `research/scripts/kerr_disk_crossing.py`. Lean: seventh part of `BornJanus/StressFluxFollowUp.lean`.

| ID | Status | Statement |
|---|---|---|
| BJ-C365 | PROVED_HERE | Axial geodesics of Kerr: `rdot^2 = E^2 - 1 - 2V`, `V = -M r/(r^2 + a^2)`, odd in `r`; well and hill of size `M/(2a)` at `r = +-a`; `V(0) = 0`. |
| BJ-C366 | PROVED_HERE | Crossing iff `E^2 >= 1 + M/a`, i.e. speed at infinity `>= sqrt(M/(M+a))`; same speed at both infinities and on the disk; from rest the particle just reaches the disk. |
| BJ-C367 | PROVED_HERE given BJ-C362 | The continued worldline is the worldline of a particle of the other sheet at the mirror point, with `V_- = M(r-2M)/((r-2M)^2+a^2)`; energy stays positive. |
| BJ-C368 | CONJECTURE | Reading: exact counterpart of "matter passes to the other sheet and is expelled", with the stated limits. |

## Fourth part: real rotating bodies

Source note: `research/derivations/2026-12-14_kerr_door_and_real_bodies.md`.
Checks: `research/scripts/kerr_door_and_real_bodies.py`. Lean: eighth part of `BornJanus/StressFluxFollowUp.lean`.

| ID | Status | Statement |
|---|---|---|
| BJ-C369 | PROVED_HERE + KNOWN_THEOREM | Kerr: `E = 1 + 2 Phi_c`, `Phi_c = -M/sqrt(w^2 + (z - i a)^2)`; `g_tt = -(1 + 2 Re Phi_c)` exactly; the two sheets are the two branches of the square root. |
| BJ-C370 | PROVED_HERE (potential level) | One-sheet reading: the disk is a layer of surface density `-M a/(2 pi (a^2 - w^2)^(3/2))`; axis potential even instead of odd. |
| BJ-C371 | CONJECTURE | Reading: the passage is equivalent to negative mass seen from one side; ordinary matter does not create it. |

| ID | Status | Statement |
|---|---|---|
| NG-119 | PROVED_HERE (Newtonian kinematics) | `a = J/(Mc) = k (v_eq/c) R <= R`: for a body rotating slower than light the disk lies inside the matter, so there is no passage; the sheet of a particle is conserved. |

Open: off-axis crossings; double-Kerr; rigorous relativistic size bound; relation to the PT-symmetric
wormhole papers of the programme.

## Fifth part: the Janus void

Source note: `research/derivations/2026-12-14_janus_void_exact_equilibrium_and_lensing.md`.
Checks: `research/scripts/janus_void.py`. Lean: ninth part of `BornJanus/StressFluxFollowUp.lean`.

| ID | Status | Statement |
|---|---|---|
| BJ-C372 | PROVED_HERE | Thin dust shell of our matter around a body of the other sheet, exact static equilibrium: `m_out = mu R/(R + 2mu)`, `M_p = 2mu sqrt(R/(R+2mu))`; Newtonian ratio 2 to 1; minus body's own mass `mu R^2/(R+2mu)^2`. |
| BJ-C373 | PROVED_HERE | Exact shell motion `Rdot^2 = E(1 - R/R_t)^2`, `E = mu^2/(R(R+2mu))`; unstable, rate `M_p/(2R^2)` (about `g/c`), negligible for voids. |
| BJ-C374 | PROVED_HERE (thin lens) | Seen from our sheet: umbra of radius `beta_u` (about `2 theta_E`) behind a compact negative centre; `Delta Sigma = -mu/(pi xi^2)` inside, `+mu/(pi xi^2)` outside the wall. |
| BJ-C375 | PROVED_HERE (weak field) | Lensing degeneracy: negative mass of the other sheet = deficit of our matter. Stacked void lensing locates the negative mass (compact: `1/xi^2` cusp; spread: cored, maximum at its edge) but cannot confirm or refute the picture by sign or amplitude. |
| BJ-C376 | CONJECTURE (order of magnitude) | With baryons only and the usual reading of void lensing, the walls are 4 to 8 times too light for static equilibrium: Janus voids must expand. |

Open: fit of measured void-lensing profiles; expanding Janus void; umbra statistics.

