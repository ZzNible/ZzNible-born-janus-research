# Claim delta - 2026-12-14: two-sheet cover in the Kerr family

Source note: `research/derivations/2026-12-14_two_sheet_cover_kerr_family.md`.
Checks: `research/scripts/kerr_two_sheet_cover.py`. Lean: `BornJanus/StressFluxFollowUp.lean` (sixth part).

| ID | Status | Statement |
|---|---|---|
| BJ-C361 | PROVED_HERE + KNOWN_THEOREM | On Kerr the Janus deck (Ernst inversion) is `xi -> -xi`: `r -> 2M - r`, `theta -> pi - theta`. Weyl coordinates are unchanged; the extended manifold covers the Weyl half-plane twice. |
| BJ-C362 | PROVED_HERE | `Kerr(-M,a)(r - 2M, theta) = Kerr(M,a)(2M - r, pi - theta)`: the partner metric is the same solution at the mirror point; the mirror of `r > 2M` is the sheet `r < 0` of mass `-M`. |
| BJ-C363 | PROVED_HERE | Schwarzschild, isotropic radius: `R: rho -> -rho` (mass sign) and `I: rho -> M^2/(4 rho)` (lapse sign) commute; four regions `(+-M, +-lapse)`. Reversing the lapse does not change the gravitational mass. |
| BJ-C364 | CONJECTURE | For analytic static or stationary vacuum exteriors the Janus partner is the other branch of the analytic continuation of the same solution. |

Open: motion through the Kerr disk versus the Janus force law; double-Kerr; relation to the PT-symmetric
wormhole papers of the programme.
