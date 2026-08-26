# Covariant linear projector no-go — 2026-08-26

## Goal

Test whether the newly constructed linear grading operator

\[
J_1=I-2P_-
\]

can be promoted from a reduced ADM/SVT projector to a **spacetime Diff/Lorentz-covariant linear reconstruction** acting on the metric perturbation alone.

The answer is negative for the radiative massless spin-2 sector:

\[
\boxed{
\text{there is no regular Lorentz-covariant on-shell projector onto the physical graviton polarizations built only from }\eta_{\mu\nu}\text{ and }k_\mu.
}
\]

Therefore the preferred fiber-`Z2` architecture necessarily requires additional relational structure for radiative reconstruction: a foliation/reference vector, null-infinity/Bondi data, a gauge section, or another boundary/global construction. This is a new precise no-go on the strongest covariant realization of `P_-`.

---

## 1. Linear requirements

Around Minkowski let

\[
g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}.
\]

A diagonal infinitesimal diffeomorphism acts in Fourier space as

\[
\delta_\xi h_{\mu\nu}=i(k_\mu\xi_\nu+k_\nu\xi_\mu).
\]

The relative first-order reconstruction `r1` has zero background and is therefore gauge invariant under the single parent Diff:

\[
\boxed{\delta_\xi r_{1\mu\nu}=0.}
\]

Suppose one tries

\[
r_{1\mu\nu}(k)=P_{\mu\nu}{}^{\rho\sigma}(k)h_{\rho\sigma}(k),
\]

where `P(k)` is Lorentz covariant and built only from `eta`, `k` and scalar functions of `k^2`.

Gauge invariance requires

\[
\boxed{
P_{\mu\nu}{}^{\rho\sigma}(k)k_\rho=0
}
\]

(symmetrically in `rho,sigma`). On physical radiative modes one wants `P` to act nontrivially, in the chosen Born-Janus grading essentially as the identity on the TT equivalence class before applying the sheet sign.

---

## 2. Why the standard transverse projector fails on the null cone

For `k^2 != 0`, the unique Lorentz-covariant transverse rank-two building block is

\[
\theta_{\mu\nu}=\eta_{\mu\nu}-\frac{k_\mu k_\nu}{k^2},
\]

from which the familiar spin-2 projector can be constructed,

\[
P^{(2)}_{\mu\nu,\rho\sigma}
=\frac12(\theta_{\mu\rho}\theta_{\nu\sigma}+\theta_{\mu\sigma}\theta_{\nu\rho})
-\frac{1}{d-1}\theta_{\mu\nu}\theta_{\rho\sigma}.
\]

But a graviton satisfies

\[
\boxed{k^2=0.}
\]

Hence `theta` and `P^(2)` are singular exactly on the physical radiative shell.

Status: `KNOWN_THEOREM` / standard spin-projector fact.

---

## 3. Algebraic no-go with only `eta` and a null `k`

A Lorentz-covariant tensor `P_{munu}{}^{rhosigma}` built from `eta` and one momentum `k` is a linear combination of structures made from

- Kronecker/metric tensors;
- one or more factors of `k_mu`;
- scalar coefficient functions of `k^2`.

To annihilate every pure-gauge perturbation

\[
k_{(rho}\xi_{sigma)},
\]

the identity-type pieces must be cancelled by terms longitudinal in `k`.

For `k^2 != 0` this cancellation necessarily uses coefficients proportional to `1/k^2`, exactly as in `theta_{mu nu}` above. If all coefficients are regular at `k^2=0`, contraction with `k_rho` leaves uncancelled identity terms, while retaining only terms containing explicit `k` annihilates or fails to reproduce the transverse physical tensor space.

Therefore no projector satisfying simultaneously

\[
P\cdot k_{(rho}\xi_{sigma)}=0
\]

and

\[
P[h_{phys}]=h_{phys}\neq0
\]

can be regular on the null cone when built only from `eta` and `k`.

Status: `PROVED_HERE`.

---

## 4. Representation-theoretic interpretation

For a null momentum, physical helicity states are representations of the little group modulo gauge equivalence. There is no canonical Lorentz-equivariant splitting

\[
\{\text{symmetric tensors satisfying field equations}\}
=
\{\text{physical helicity}\}\oplus\{\text{pure gauge}\}
\]

using only the null vector `k`.

Choosing explicit polarization tensors requires an additional reference vector/spinor or a gauge condition. Different choices differ by gauge transformations.

Status: `KNOWN_THEOREM` (massless gauge-field/little-group structure).

---

## 5. Adding a reference vector solves the projector — but adds structure

Given a non-null or auxiliary reference vector `n_mu` with

\[
k\cdot n\neq0,
\]

one can construct a null transverse projector, schematically

\[
\Pi_{\mu\nu}(k,n)
=\eta_{\mu\nu}
-\frac{k_\mu n_\nu+n_\mu k_\nu}{k\cdot n}
+\frac{n^2 k_\mu k_\nu}{(k\cdot n)^2},
\]

and from it a helicity-2 projector.

But then the reconstruction depends on `n`.

Possible meanings of `n` in this project are:

1. the normal to a chosen ADM foliation;
2. an observer/tetrad field;
3. a Bondi/null-infinity frame;
4. a boundary/deck/global structure;
5. a relationally defined normal derived nonlocally from the parent state.

Status: `KNOWN_THEOREM` for the projector construction; the physical choice of `n` in Born-Janus is `OPEN`.

---

## 6. Relation to the spatial TT projector

The previously used ADM radiative seed

\[
P^{TT}_{ij,kl}(\mathbf k)
=\frac12(\theta_{ik}\theta_{jl}+\theta_{il}\theta_{jk}-\theta_{ij}\theta_{kl}),
\]

\[
\theta_{ij}=\delta_{ij}-\frac{k_i k_j}{|\mathbf k|^2},
\]

is perfectly regular for nonzero spatial momentum, but it has already selected a time direction/foliation.

Thus it is a projector on the **reduced canonical phase space**, not a manifestly spacetime-Lorentz-covariant tensor operator.

Status: `PROVED_HERE`.

This explains why the reduced fiber grading can be well defined even though a covariant metric-only projector is impossible.

---

## 7. Stronger consequence: curvature does not by itself reconstruct the radiative metric locally

One might try to avoid gauge splitting by constructing `r1` from the linearized Riemann/Weyl tensor, which is gauge invariant.

But curvature carries two derivatives of `h`. Recovering a metric perturbation requires an inverse differential operation plus integration/gauge/boundary data.

For vacuum radiation, the linearized Einstein tensor vanishes,

\[
G^{(1)}[h]=0,
\]

so a formula such as

\[
r_1\sim \Box^{-1}G^{(1)}[h]
\]

cannot recover the physical wave. Inverting the Weyl tensor to a potential likewise requires a choice of Green operator and gauge/boundary data.

Status: `PROVED_HERE` structurally.

Hence the radiative relative metric cannot be a local covariant observable of the metric field alone.

---

## 8. No-go statement for the Born-Janus completion

The following conjunction is impossible for nonzero radiative massless modes:

1. `r1` is a nontrivial gauge-invariant relative metric perturbation;
2. `r1` is obtained linearly from `h` by a Lorentz-covariant translation-invariant operator depending only on `eta` and `partial`;
3. that operator is regular on the graviton null shell;
4. no additional reference/boundary/global structure is used.

Status: `REFUTED`.

Equivalently:

\[
\boxed{
\text{the radiative grading operator }P_-\text{ cannot be a canonical covariant metric-only projector.}
}
\]

---

## 9. What survives

The one-phase-space / two-readout architecture remains viable if the reconstruction is defined at one of the following levels:

### A. Reduced canonical phase space

Use ADM/York/Bardeen/TT observables after choosing a foliation and solving constraints. The readout is pseudodifferential/nonlocal on each slice.

### B. Covariant solution space with boundary frame

Use null-infinity/scattering data, Bondi frame and JSG charge grading to reconstruct bulk metrics inward.

### C. Relational covariant construction

Derive the needed reference frame/normal from additional relational data that carry no independent spin-2 Cauchy pair.

### D. Global two-sheet/deck geometry

The sheet structure supplies the additional geometric datum needed to compare polarizations/readouts.

Status: `CONJECTURE` for viability of each route.

---

## 10. Impact on the HDA programme

A purely spatial TT/Bardeen projector cannot by itself prove single-HDA/refoliation covariance, because changing the foliation changes the projector/reference normal.

Therefore the next scalar-constraint test should not assume `P_-` is fixed under refoliation. One must include the transformation of the reference structure `n[z]` or of the gauge dressing itself.

The state-dependent lapse/shift morphism

\[
\Phi_{\pm,z}
\]

must therefore contain not only the branch metric dependence but also the variation of the **projector-defining relational frame**.

Status: `PROVED_HERE` as a necessary condition.

---

## 11. Revised highest-value fork

The project now faces a clean architectural fork:

### Route 1 — reduced/ADM completion

Accept a preferred or relational foliation at the reconstruction level. Build `P_-` and `c2,r2` there, then ask whether physical predictions can be made foliation-independent.

### Route 2 — asymptotic/boundary completion

Take Bondi/scattering/JSG data as primary reconstruction data and solve inward. This is more naturally compatible with the absence of a covariant on-shell helicity projector and with the already established role of charges/memory.

Before introducing any new dynamical field, these two routes should be exhausted.
