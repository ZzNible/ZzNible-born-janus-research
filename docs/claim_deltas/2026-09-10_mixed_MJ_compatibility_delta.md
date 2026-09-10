# Claim delta — mixed odd-mass / even-spin Cartan compatibility

**Date:** 2026-09-10

This delta is canonical for the 22-iteration pass and should be merged into the flat ledgers at the next ledger compaction.

## Claims

| Proposed ID | Statut | Claim |
|---|---|---|
| BJ-C176 | PROVED_HERE | For a regular folded family `e_sigma=ebar+sigma M u+J v+sigma MJ w+...`, naturality of the torsion-free spin connection gives an odd mixed coefficient `varpi_sigma^(MJ)=sigma[Domega[w]+D2omega[u,v]]`. |
| BJ-C177 | PROVED_HERE | In the connection-blind matter class, the curvature-free compatibility action `S_comp=∫ B_I∧T_-^I` has equations `T_-=0` and `e_[J∧B_I]=0`; on a nondegenerate coframe patch the latter implies `B=0`, hence `varpi_-=omega[e_-]`. |
| BJ-C178 | PROVED_HERE | After eliminating the compatibility auxiliaries in the above class, `iota^*Theta_comp=0`, `iota^*Omega_comp=0`, and `S_comp^red=0`; no new horizontal canonical pair is generated. |
| BJ-C179 | PROVED_HERE | The Lorentz/Gauss moment-map contribution of the compatibility block is proportional to its algebraic `varpi_-` equation and vanishes on the reduced graph; one parent Lorentz/Gauss group remains. |
| BJ-C180 | PROVED_HERE | With the regular York/FP localizer active, `L_e(B)+J_lambda=0` and the already established final constraint `lambda=0` imply `B=0`; the compatibility block still leaves the reduced symplectic form unchanged. |
| BJ-C181 | PROVED_HERE | Invertibility of the local compatibility algebraic map and the nonzero-mode FP block persists in an open neighborhood of the flat/common point; sufficiently small mixed `MJ` does not cause a constraint-rank jump. |
| BJ-C182 | PROVED_HERE | The compatibility block contains no `R[varpi_-)` and therefore no independent Holst/Palatini kinetic pair or second Immirzi sector. |
| BJ-C183 | PROVED_HERE | Under the minimal no-edge-mode condition `B|_boundary=0`, the compatibility sector adds no asymptotic Poincare charge. |
| BJ-C184 | PROVED_HERE | The exact compatibility-elimination argument is perturbatively all-order under: nondegenerate `e_-`, connection-blind matter, no `R[varpi_-)`, regular graph/localizer, and no independent boundary `B` edge mode. |
| BJ-C185 | REFUTED | The leading relation `p_-^par=+p_+^par` in the pure spin channel extends pointwise unchanged to every mixed mass-spin coefficient; subleading local mixed fields may be odd while the integrated `J_ADM` remains even. |
| BJ-C186 | REFUTED | A second kinetic Lorentz connection is forced merely because `e_-!=e_+`; the curvature-free compatibility connection is auxiliary in the current KG class. |
| BJ-C187 | REFUTED | The mixed odd-mass/even-spin compatibility sector necessarily generates a new reduced scalar/Gauss/HDA anomaly in the current connection-blind matter class. |
| BJ-C188 | CONJECTURE | The complete geometric one-parent scalar/HDA closes at the first genuinely untested coefficient `O_3` once all readout and descriptor jets are included. |
| BJ-C189 | CONJECTURE | A zero-DOF compatibility construction can be extended to matter with direct Lorentz spin current without inducing an unacceptable reduced symplectic correction. |

## No-go additions

### NG-071 — Second kinetic connection forced by `e_- != e_+`
**Statut : REFUTED** — In the KG / connection-blind matter class, `S_comp=∫B∧T_-` reconstructs `varpi_-=omega[e_-]` with `B=0` and no reduced symplectic pair; no second curvature kinetic term is required.

### NG-072 — Pure-spin parent-oriented momentum parity valid pointwise to all mixed orders
**Statut : REFUTED** — The leading `J` channel can be parent-oriented even while the local `MJ` connection/momentum coefficient is odd. Charge parity and local nonlinear field parity are distinct.

### NG-073 — Mixed Cartan compatibility is the current KG P0 obstruction
**Statut : REFUTED** — The compatibility contribution itself eliminates exactly and produces no reduced Gauss/Diff/scalar term under the stated regular assumptions. The local P0 moves to the complete `O_3` parent scalar/HDA coefficient.

## Derivation-log additions

### D-083 — Mixed connection jet

`e_sigma=ebar+sigma M u+Jv+sigma MJw+...` implies

`varpi_sigma=omegabar+sigma M Domega[u]+J Domega[v]+sigma MJ(Domega[w]+D2omega[u,v])+...`.

### D-084 — Exact curvature-free compatibility elimination

`S_comp=∫B_I∧(de_-^I+varpi_-^I{}_J∧e_-^J)`,

`delta_B S_comp: T_-^I=0`,

`delta_varpi S_comp: e_[J∧B_I]=0`.

On a nondegenerate coframe patch `L_e` is invertible, so `B=0` and `varpi_-=omega[e_-]`.

### D-085 — Reduced presymplectic form

`theta_comp=B_I∧delta e_-^I`, hence on the auxiliary graph `iota^*theta_comp=0` and `iota^*Omega_comp=0`.

### D-086 — Compatibility Gauss contribution

Single parent Lorentz covariance gives an auxiliary Gauss/moment-map term proportional to `e_[J∧B_I]`; it vanishes with the compatibility constraints.

### D-087 — New frontier

The compatibility block is not the first remaining local obstruction in the KG class. The next hard local equation is the full geometric parent scalar/HDA coefficient at `O_3`; Dirac/spin-current matter is a separate future branch because it directly sources `varpi_-`.
