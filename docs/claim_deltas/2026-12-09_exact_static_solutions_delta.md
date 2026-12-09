# Claim delta - 2026-12-09 (fourth part): exact static solutions with both kinds of mass

Source note: `research/derivations/2026-12-09_exact_static_solutions_with_both_masses.md`.
Checks: `research/scripts/exact_static_janus_solutions.py`. Lean: `BornJanus/StressFluxFollowUp.lean` (fourth part).

| ID | Status | Statement |
|---|---|---|
| BJ-C354 | PROVED_HERE | The exact static two-sheet system has the Weyl class as vacuum solutions with signed sources (`-m/r` for a plus body, `+m/r` for a minus body in the common potential); `g_-` is the Weyl metric of `(-U, k)`. |
| BJ-C355 | PROVED_HERE | Axis rule: `k = -4 sum q_i q_j / d_ij^2` over the pairs separated by the segment. Like masses need a strut, unlike masses a string; the Newtonian signed balance is exact in this class. |
| BJ-C356 | PROVED_HERE | Unsupported equilibria: none with two bodies; with three collinear bodies iff signs alternate, `q_2 = -q_3 d_12^2/d_13^2`, `q_1 = q_3 d_12^2/d_23^2`. Symmetric case `(m, m/4, m)`; regular axis; far mass `7m/4` and `-7m/4`. |
| BJ-C357 | PROVED_HERE (second order) | For unsupported equilibria NG-116 is empty and the minimal antipodal readout of architecture A coincides with the reciprocal image: benchmark independent of A versus B. |

Open: stability and formation (need dynamics); extended bodies; non-collinear configurations.
