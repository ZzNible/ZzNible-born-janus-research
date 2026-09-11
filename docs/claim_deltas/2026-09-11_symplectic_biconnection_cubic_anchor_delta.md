# Claim / no-go / derivation delta — symplectic Born selector, Møller bi-connection, cubic anchoring

**Date:** 2026-09-11

This delta is canonical until the flat ledgers are compacted.

## New claims

| Proposed ID | Status | Claim |
|---|---|---|
| BJ-C220 | PROVED_HERE | An invertible augmented chart `mathfrak E` defines a flat torsion-free affine connection `Gamma^E=(DE)^-1D2E`, but it is symplectic iff `nabla^E Omega=0`, equivalently the transported symplectic form has constant components in the affine data coordinates. |
| BJ-C221 | PROVED_HERE | For `J=E^-1 A E`, exact anti-symplecticity is equivalent to `A^*Omega_E=-Omega_E`; a constant sign grading in arbitrary data coordinates is not sufficient. |
| BJ-C222 | REFUTED | Any complete residual+boundary coordinate chart with constant grading automatically provides a canonical anti-symplectic Born selector. |
| BJ-C223 | PROVED_HERE | Two symplectic Møller charts induce flat torsion-free symplectic connections `nabla_in,nabla_out` on the same interacting hard phase space. |
| BJ-C224 | PROVED_HERE | `nabla_in=nabla_out` iff the scattering map is affine in the chosen free Darboux coordinates. |
| BJ-C225 | REFUTED | Hard Born geometry requires one common flat affine connection for both in and out Møller charts. |
| BJ-C226 | PROVED_HERE | Directed cross-decks `J_+-=W_out R0 W_in^-1`, `J_-+=W_in R0 W_out^-1` are anti-symplectic mutual inverses and satisfy `J_+-^*nabla_out=nabla_in`, `J_-+^*nabla_in=nabla_out`. |
| BJ-C227 | PROVED_HERE | The in/out connection difference is a genuine tensor determined by nonlinear scattering; in out coordinates its base value is `-S2` in the documented convention. |
| BJ-C228 | PROVED_HERE | In mixed in→out affine coordinates the directed Møller deck is exactly the linear free grading `R0`; nonlinear same-chart deck jets are induced by the scattering transition. |
| BJ-C229 | PROVED_HERE | For `S=id+S2/2+S3/6+...`, `S^-1=id-S2/2+[Sym(S2∘S2)-S3]/6+...`; same-chart deck and connection-difference jets are algebraic functions of `S2,S3`. |
| BJ-C230 | REFUTED | Bare equality of raw cubic HDA and Møller deck coefficients is a coordinate-invariant hard/local matching condition. |
| BJ-C231 | PROVED_HERE | The coordinate-free hard/local overlap condition is vanishing of the directed affine defect `H_J=nabla_out(dJ,dJ)-dJ nabla_in` after an admissible chart transfer, modulo gauge/conormal directions. |
| BJ-C232 | PROVED_HERE | A local symplectomorphism preserving the configuration polarization `Q'=f(Q)` is a cotangent lift plus a locally exact momentum translation; preserving the whole zero-momentum section removes the translation. |
| BJ-C233 | PROVED_HERE | A cubic base reparametrization with `A2=0` changes the cubic readout jet as `B3'=B3-L A3` while leaving `L,B2` unchanged. |
| BJ-C234 | PROVED_HERE | In the unanchored canonical category, the unique O(3)-equivariant ultralocal `TTT→T` cubic coefficient can be shifted arbitrarily and is therefore not a canonical-coordinate invariant. |
| BJ-C235 | REFUTED | Directed Møller matching alone fixes the raw numerical `TTT→T` coefficient before a geometric parent-metric anchor is chosen. |
| BJ-C236 | PROVED_HERE | In the parent-metric anchored category, two completions differing only by `Delta g3=c U3(H,H,H)` differ in third-order Weyl by `c C1[U3(H,H,H)]`. |
| BJ-C237 | PROVED_HERE | The TT witness `H=diag(1,-1,0) f(z)` has `H^3` TT and generically nonzero linearized curvature, proving the anchored cubic modulus can be curvature-visible. |
| BJ-C238 | PROVED_HERE | A nonblind invariant cubic Weyl/scattering probe determines the anchored scalar linearly; multiple probes overdetermine one scalar and inconsistent values give a precise anchored-completion no-go. |
| BJ-C239 | CONJECTURE | After Stage-A HDA closure, hard non-collinear Møller/Weyl data select a unique anchored cubic scalar compatible with all probes. |

## No-go additions

### NG-080 — Arbitrary augmented residual chart as canonical Born connection
**Status: REFUTED.** Invertibility yields a flat torsion-free affine connection, not automatically a symplectic one. Canonicality requires control of the transported symplectic form.

### NG-081 — One common in/out Møller affine connection
**Status: REFUTED.** Equality would force the nonlinear scattering map to be affine.

### NG-082 — Raw cubic HDA/Møller coefficient matching
**Status: REFUTED.** Raw jets are chart dependent. Directed affine-defect matching is the invariant condition.

### NG-083 — HDA-invisible `TTT→T` scalar is canonical-coordinate invariant
**Status: REFUTED.** A fiber-preserving cotangent-lift cubic base reparametrization shifts it arbitrarily in the unanchored category.

### NG-084 — Møller affine matching alone selects the anchored scalar
**Status: REFUTED.** A geometric parent-metric anchor and invariant metric observable are required.

## Derivation additions

### D-100 — Symplectic augmented connection
`Gamma^E=(DE)^-1D2E`; `K^E=nabla^E Omega`. `K^E=0` iff the transported symplectic form is constant in E-affine coordinates.

### D-101 — Exact deck symplectic criterion
For `J=E^-1 A E`, `J^*Omega=-Omega` iff `A^*Omega_E=-Omega_E`.

### D-102 — Directed Møller bi-connection
`nabla_in=W_in* d`, `nabla_out=W_out* d`; `nabla_in=nabla_out` iff `S=W_out^-1W_in` is affine.

### D-103 — Affine cross-deck
`J_+-^*nabla_out=nabla_in` and reverse. The hard object is a two-object affine/symplectic groupoid on one underlying phase space.

### D-104 — Scattering inverse jets
`T2=-S2`; `T3(x,y,z)=S2(x,S2(y,z))+S2(y,S2(x,z))+S2(z,S2(x,y))-S3(x,y,z)`.

### D-105 — Connection-difference jets
In out coordinates `Gamma_in(0)=-S2`; `D Gamma_in[h](u,v)=S2(u,S2(h,v))+S2(v,S2(h,u))-S3(h,u,v)`.

### D-106 — Fiber-preserving canonical group
`Q'=f(Q)`, `P'=(Df^-1)^T(P+dF)`; preserving the zero-momentum section gives `dF=0`.

### D-107 — Cubic chart action
With `f(Q)=Q+A3(Q,Q,Q)/6+...`, `B3'=B3-LA3`; hence the unanchored `TTT→T` scalar is removable.

### D-108 — Anchored cubic Weyl sensitivity
For completions agreeing through O2, `Delta C_Weyl^(3)=C_Weyl^(1)[Delta g3]`. For the TT witness `H=diag(1,-1,0)f(z)`, `Delta g3∝H^3` has nonzero linearized curvature when `(f^3)''` is nonzero.

### D-109 — Two-stage cubic falsifier
Stage A: `R_known^(3)` must lie in the symmetric `Psi^0` HDA range. Stage B: after parent-metric anchoring, one scalar cubic modulus must match all nonblind invariant Weyl/scattering probes.

## Updated frontier

P0-A remains explicit coefficient evaluation of `R_known^(3)|_{Q1Q2P3}`.

P0-B is now more precise: use the directed symplectic Møller bi-connection only as affine organization; compare the anchored HDA readout to hard data through invariant metric/Weyl observables, not raw coordinate jets.

P0-C remains the exact restricted Maurer-Cartan existence problem.

P0-D remains BMS/Wald-Zoupas hard-soft-corner matching.
