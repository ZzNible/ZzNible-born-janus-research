# Claim delta — relative `O_3` cohomology, `Psi^0` Hodge reconstruction, anchored Weyl audit

**Date:** 2026-09-11

This delta records the newest results after the directed Møller / anchored-selector passes. IDs are proposed for later ledger compaction.

## Proposed claims

| ID | Statut | Claim |
|---|---|---|
| BJ-C205 | PROVED_HERE | In the reduced translation module, a descriptor-dependent CE one-cochain `c(n;k)=nk^2` produces the exact two-cocycle `R(n,m;k)=(m-n)(k^2-nm)`. |
| BJ-C206 | PROVED_HERE | The cocycle of BJ-C205 is CE/Jacobi closed but has same-base triangle defect `-(ell-m)(ell-n)(m-n)`, generically nonzero. |
| BJ-C207 | PROVED_HERE | The same cocycle violates base-shift covariance by `-r(m-n)(2k+m+n+2r)`, generically nonzero. |
| BJ-C208 | PROVED_HERE | Therefore CE/Jacobi closedness does not imply membership in the descriptor-independent cubic readout-potential image, already in the scalar translation module. |
| BJ-C209 | PROVED_HERE | For an antisymmetric residual on a connected translation orbit, same-base triangle plus base-shift covariance are necessary and sufficient for a representation `R(n,m;k)=b(k+m)-b(k+n)`. |
| BJ-C210 | PROVED_HERE | One may reconstruct `b(x)=b(0)+R(0,x;0)`; the additive constant is the one-slot HDA-invisible ultralocal modulus. |
| BJ-C211 | PROVED_HERE | The correct cubic obstruction is relative: `H^2_geom = Z^2_CE/(dD_desc+dD_read+I_vert)` for the declared completion class. |
| BJ-C212 | PROVED_HERE | Arbitrary unfixed descriptor-dependent cubic repair would destroy predictivity by enlarging the restricted geometric problem back toward unrestricted CE/homotopy solvability. |
| BJ-C213 | PROVED_HERE | After independently fixed descriptor/vertical subtraction, the remaining cubic residual must pass one-slot range, cross-slot Fréchet symmetry, and `Psi^0` symbol-class tests. |
| BJ-C214 | PROVED_HERE | For a classical homogeneous order-zero cubic readout principal symbol, the leading lapse-commutator coefficient is homogeneous of degree `-1` and tangent to the momentum sphere. |
| BJ-C215 | PROVED_HERE | On `S^2`, the one-slot principal `Psi^0` reconstruction exists iff the tangent one-form `beta` is surface-curl-free; `H^1_dR(S^2)=0` removes harmonic one-form obstructions. |
| BJ-C216 | PROVED_HERE | The Hodge coexact part `*d psi` of the principal momentum-sphere one-form is a direct nonrepairable `Psi^0` cubic-readout witness. |
| BJ-C217 | PROVED_HERE | The angular constant left after principal Hodge reconstruction is exactly the principal-symbol shadow of the HDA-invisible ultralocal modulus. |
| BJ-C218 | PROVED_HERE | For two parent-metric-anchored readout candidates agreeing through `O_2`, the cubic curvature difference is the linearized curvature of their cubic metric difference. |
| BJ-C219 | PROVED_HERE | On a flat background, the cubic Weyl difference of BJ-C218 is invariant under cubic-order diffeomorphisms preserving the matched lower jets. |
| BJ-C220 | PROVED_HERE | The explicit `TTT->T` witness `H=diag(1,-1,0)f(z)`, `U_3=H^3`, has nonzero linearized Weyl for generic `f`, so the anchored one-dimensional ultralocal TT cubic modulus is physically observable by suitable Weyl/radiative probes. |

## Proposed no-gos / refutations

| ID | Statut | No-go / refutation |
|---|---|---|
| NG077 | REFUTED | “The same-base Fourier triangle may be automatically implied by CE/Jacobi in the reduced scalar translation module.” Explicit CE-exact counterexample disproves this. |
| NG078 | REFUTED | “Ordinary CE exactness is sufficient for an admissible configuration-only cubic readout repair.” Descriptor-dependent exact cochains are strictly more general. |
| NG079 | REFUTED | “Descriptor jets may remain arbitrary fitting functions at `O_3` without losing predictive content.” They must be independently fixed by the FP/source-target geometry before the readout range test. |
| NG080 | REFUTED | “The anchored `TTT->T` cubic scalar is necessarily a pure coordinate artifact.” It becomes curvature-visible once the parent geometric anchor and lower jets are fixed. |

## Proposed derivation entries

| ID | Description |
|---|---|
| D093 | Explicit CE-exact/non-readout witness `c(n;k)=nk^2`, `R=(m-n)(k^2-nm)`, triangle and base-shift defects. |
| D094 | Necessary-and-sufficient one-slot translation potential theorem: triangle + base-shift iff `R=b(k+m)-b(k+n)`. |
| D095 | Relative geometric cubic obstruction quotient and fixed-descriptor subtraction ladder. |
| D096 | `Psi^0` momentum-sphere Hodge reconstruction and anchored cubic Weyl gauge-invariance audit. |

## Important scope controls

- BJ-C205–C217 concern the reduced/frozen translation/symbol module after the known HDA/Diff representative is removed; they are not a coefficient-complete computation of the ADM/Holst residual.
- BJ-C218–C220 require the same parent geometric anchor and equality of lower-order metric jets. They do not make raw cubic coefficients coordinate invariant under arbitrary canonical reparametrization.
- No `O_3` PASS is claimed until the actual tensor-valued `R_known^(3)|_{Q1Q2P3}` is computed and the fixed descriptor contribution is subtracted.
