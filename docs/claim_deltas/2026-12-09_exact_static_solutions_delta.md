# Claim delta - 2026-12-09 (fourth part): exact static solutions with both kinds of mass

Source note: `research/derivations/2026-12-09_exact_static_solutions_with_both_masses.md`.
Checks: `research/scripts/exact_static_janus_solutions.py`. Lean: `BornJanus/StressFluxFollowUp.lean` (fourth part).

| ID | Status | Statement |
|---|---|---|
| BJ-C354 | PROVED_HERE | The exact static two-sheet system has the Weyl class as vacuum solutions with signed sources (`-m/r` for a plus body, `+m/r` for a minus body in the common potential); `g_-` is the Weyl metric of `(-U, k)`. |
| BJ-C355 | PROVED_HERE | Axis rule: `k = -4 sum q_i q_j / d_ij^2` over the pairs separated by the segment. Like masses need a strut, unlike masses a string; the Newtonian signed balance is exact in this class. |
| BJ-C356 | PROVED_HERE | Unsupported equilibria: none with two bodies; with three collinear bodies iff signs alternate, `q_2 = -q_3 d_12^2/d_13^2`, `q_1 = q_3 d_12^2/d_23^2`. Symmetric case `(m, m/4, m)`; regular axis; far mass `7m/4` and `-7m/4`. |
| BJ-C357 | PROVED_HERE (second order) | For unsupported equilibria NG-116 is empty and the minimal antipodal readout of architecture A coincides with the reciprocal image: benchmark independent of A versus B. |

## Addendum 2026-12-14

Checks: `research/scripts/equilibrium_extensions.py`. Lean: fifth part of `BornJanus/StressFluxFollowUp.lean`.

| ID | Status | Statement |
|---|---|---|
| BJ-C358 | PROVED_HERE | Signed rods: axis value `4 s_i s_j ln[...]` per separated pair. Exact symmetric balance of three Schwarzschild-type bodies: `mu = [2m^2 - L^2 + L sqrt(L^2 - 3m^2)]/(2m) = m/4 - (9/16) m^3/L^2 - ...`. |
| BJ-C359 | PROVED_HERE (Newtonian order) | Small oscillations of `(m, m/4, m)`: `omega^2 = +36` (axial, stable), `-18` (bending, twice, unstable), 0 six times, in units `G m/L^3`. Sun, 1 AU: period 60.9 d, e-folding 13.7 d. |
| BJ-C360 | PROVED_HERE (Newtonian order) | Polygon family: `mu/m = sum_{k=1}^{N-1} 1/(4 sin(pi k/N))`. |

Open: bending instability beyond Newtonian order (needs dynamics); exact ring solutions; formation.
