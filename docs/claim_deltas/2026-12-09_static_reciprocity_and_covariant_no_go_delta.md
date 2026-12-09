# Claim delta - static reciprocity, covariant no-go, SGR structure

**Date:** 2026-12-09
**Branch:** `research/static-reciprocity` (not merged).
**Derivation:** `research/derivations/2026-12-09_static_reciprocal_deck_exact_closure_and_covariant_no_go.md`
**Reproduce:** `python3 research/scripts/static_reciprocity_checks.py`, `python3 research/scripts/covariant_no_go_checks.py`,
`python3 research/scripts/sgr_toy_selector.py`; Lean module `BornJanus/StaticReciprocity.lean`.

## New claims

| ID | Status | Statement |
|---|---|---|
| BJ-C322 | KNOWN_THEOREM | Static reduction: `sqrt(-g) R = sqrt(ghat)(Rhat - 2|grad psi|^2 + 2 Lap psi)`; static GR is 3D gravity plus a scalar, even in `psi`. |
| BJ-C323 | KNOWN_THEOREM | Buchdahl reciprocity `P: (psi, ghat) -> (-psi, ghat)` maps static vacuum solutions to static vacuum solutions. |
| BJ-C324 | PROVED_HERE | Sourced identity: `G[Pg]^t_t = e^{-4psi}(-G^t_t + 2 G^k_k)`, `G[Pg]^i_j = e^{-4psi} G^i_j`, for every static metric. |
| BJ-C325 | PROVED_HERE | `P` is the unique non-trivial ultralocal static deck whose Einstein tensor is an ultralocal function of the first sheet's. |
| BJ-C326 | PROVED_HERE | Exact one-graviton static Janus system and exact interaction tensor `diag(rho c^2 + 2 sigma, stresses unflipped) * sqrt(|g|/|gbar|)`. |
| BJ-C327 | PROVED_HERE | Schwarzschild `+M/-M` pair, soldering `s = (-1, ghat)` for all static metrics, bilinear spherical chart, exact hydrostatic transfer. |
| BJ-C328 | SOURCE_JANUS | arXiv:2412.04644: pressure-flipped interaction tensor (eq. 125), determinant ratio about 1 (eq. 126), asymptotic second TOV (eq. 127), exact tensor left open (sec. 14). Re-check verbatim. |
| BJ-C329 | PROVED_HERE | The published flip is the leading-order shadow of `P`; exact corrections: `rho c^2 + 6p`, factor `e^{-4psi}`, identification along `ghat`. |
| BJ-C330 | PROVED_HERE (Kerr) | Ernst inversion sends Kerr `(M, a; r)` to `(-M, a; r - 2M)` with `ghat` fixed; with conjugation it is the `(M,J) -> (-M,+J)` benchmark. |
| BJ-C331 | PROVED_HERE | `P_xi` is not the restriction of a Diff-equivariant differentiable map (boost-invariant static witness). |
| BJ-C332 | PROVED_HERE | No Poincare-covariant algebraic cross source for `g_-` is conserved at second order (static dust ball). |
| BJ-C333 | PROVED_HERE | SGR is equivalent to `S o J = S`; second-order pointwise form `K J_2 + 2 J_2(h,.)^dagger K h + 2V = 0`. |
| BJ-C334 | PROVED_HERE | Canonical second jet with radiation: weights `(-2/3, -2, -2)` on (sourced-sourced, sourced-free, free-free). |
| BJ-C335 | PROVED_HERE | Hook class: every compensated local shift `B(h,h) - G[B(h,.)^dagger K h]` is allowed by SGR. |
| BJ-C336 | PROVED_HERE given KNOWN_THEOREM | SGR is incompatible with a finite-jet readout (non-vanishing on-shell three-graviton vertex). |
| BJ-C337 | PROVED_HERE + NUMERICAL_EVIDENCE | Under SGR the other sheet is sourced by `+T + (4/3) V(s,s) + 2 V(s,f) - (2/3)(P_T - 1) V(s,s)` plus hook terms: field stress is a cross source. (Last term added in the second pass, BJ-C340.) |
| BJ-C338 | PROVED_HERE | Spherical strictly odd deck `R`: exact opposite-mass exterior, non-local interior term `-4 (psi+chi)'/(r psi_-^5 chi_-)`. |
| BJ-C339 | CONJECTURE | Programme reading: options A (covariant + SGR), B (static `P`), C (finite-jet), D (two gravitons); architecture is A. |

## New no-go entries

| ID | Refuted object | Reason |
|---|---|---|
| NG-112 | Poincare-covariant algebraic cross source for the other sheet | second-order conservation fails on a static dust ball unless the linear coupling vanishes |
| NG-113 | SGR with a finite-jet readout | would cancel the complex on-shell three-graviton vertex |
| NG-114 | Reciprocity `P` as the static restriction of a covariant one-parent readout | `DP` is not Lorentz covariant; `P(g)` breaks the boost symmetry of a boost-invariant static seed |
| NG-115 | "SGR selects the `mu` coefficient" (BJ-C317) | compensated local shifts belong to the hook class |

## Status changes to 2026-12-08 claims

| ID | Old | New | Reason |
|---|---|---|---|
| BJ-C316 | PROVED_HERE | PROVED_HERE, completed | valid for fields without free part; general form is BJ-C334 |
| BJ-C317 | PROVED_HERE | REFUTED as stated | only the bare shift is excluded (NG-115) |
| BJ-C319 | CONJECTURE | CONJECTURE, sharpened | to be tested against the `(-2/3, -2, -2)` jet |
| BJ-C320 | NUMERICAL_EVIDENCE / CONJECTURE | superseded | exterior second order is hook dependent; `R` gives the exact exterior in the spherical sector |

## Open questions added

- OQ-A: strictly odd static deck beyond spherical symmetry; can a hook choice give vacuum exteriors at second order?
- OQ-B: is the `(-2/3, -2, -2)` jet, restricted to solutions, the cross-Moller deck of BJ-C134/135?
- OQ-C: sourced stationary identity for the Ernst inversion.
- OQ-D: architecture decision between options A and B.

Second pass (same day): OQ-A, OQ-B, OQ-C are treated in
`docs/claim_deltas/2026-12-09_followup_stress_flux_rotation_cross_moller_delta.md`.
