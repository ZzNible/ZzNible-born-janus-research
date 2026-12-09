# Claim delta - 2026-12-09 (third part): published ansatz, free-fall no-go, Hohmann-Wohlfarth

Source note: `research/derivations/2026-12-09_published_ansatz_free_fall_no_go_and_hohmann_wohlfarth.md`.
Checks: `research/scripts/published_ansatz_checks.py`. Lean: `BornJanus/StressFluxFollowUp.lean` (third part).
Literature: `docs/sources/2026-12-09_publications_petit_2025_2026_revue.md`.

## New claims

| ID | Status | Statement |
|---|---|---|
| BJ-C348 | SOURCE_JANUS | J. Mod. Phys. 17 (2026) 1530, as read: star interaction tensor `diag(rho, q, q, q)` with `q(r)` to be determined; the two hydrostatic equations coincide only in the Newtonian approximation; the general non-linear interaction tensor is called an open problem; cosmological coefficients `(abar/a)^(3+beta)`; action a variant of Damour-Kogan. |
| BJ-C349 | PROVED_HERE | The published static ansatz closes exactly: the other sheet is the interior Schwarzschild solution of density `-rho0`, `q` its pressure, `q < rho0/3`; `q = p` at Newtonian order only. The static star is underdetermined, not inconsistent, in the published framework. |
| BJ-C350 | PROVED_HERE | Published-ansatz image and reciprocal image: same mass `-M`, compactness `C` versus `C/(1-C)`: different geometries. With the determinant factor kept and the published entries, the image mass is `-M(1 - 3C/5 + O(C^2))`. |
| BJ-C351 | PROVED_HERE | Reciprocal factor `f^-4 = (1+z)^4`: 81 at `1+z = 3`, divergent at `C = 8/9` at the centre; the reciprocal image is singular there, the published-ansatz image regular. |
| BJ-C352 | PROVED_HERE given KNOWN_THEOREM | Hohmann-Wohlfarth: opposite forces need a singular mixing matrix. Architecture A drops "two field equations"; the published system drops "invertible, own-metric source matrix" (`J ~ [[1,1],[-1,-1]]`). |
| BJ-C353 | CONJECTURE | Programme reading: statics needs a selection principle; dynamics needs a field stress, which the one-graviton architecture supplies. |

## New no-go

| ID | Status | Statement |
|---|---|---|
| NG-118 | PROVED_HERE (Newtonian order) | Dust in free fall: no cross source located on matter satisfies the conservation law of the second sheet (continuity needs `a = -1`, momentum `a = +1`). The missing stress has divergence `-2 rho grad Phi`: flux `2F` around each body, non-zero in vacuum. |

## Status changes

| ID | Change |
|---|---|
| BJ-C326, BJ-C329 | Wording: the reciprocal tensor is the unique *ultralocal* exact static tensor, not the only exact one (BJ-C349). |
| BJ-C328, BJ-C346 | Superseded as source statements by BJ-C348 for the 2026 text; the 2024 statements stand. |
| BJ-C347 | Sharpened by BJ-C353. |

## Open questions

- OQ-G (new): selection principle between the reciprocal closure and the equal-areal-radius ansatz.
- OQ-F: explicit field stress for two bodies, now also in free fall.
- OQ-E: BJ-C344.
- OQ-D: architecture decision.
