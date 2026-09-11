# Claim delta — projective source layer, radiation endpoint transport, explicit quadrature, Lean

**Date:** 2026-09-11

This delta starts at `BJ-C280` / `NG100` to avoid the known earlier ID collisions.

## Claims

### BJ-C280 — Projective inverse-coframe normal source Jacobian

**Status:** `PROVED_HERE`

For

\[
e(v)^{-1}=e_+^{-1}-v(e_+^{-1}-e_-^{-1})
\]

in the isotropic sector and at the physical `v=1` slice, the induced homogeneous metric Jacobian gives

\[
(A,B,C,D)=(1,1-\Omega,0,\Omega),\qquad \Omega=b/a,
\]

under the fixed inverse-coframe-separation variation convention documented in the derivation.

### BJ-C281 — Universal dust/radiation stress-linear factor

**Status:** `PROVED_HERE`

The corresponding isotropic chain-rule source is

\[
\rho+3(\Omega-1)p.
\]

It gives factor `1` for dust and `Omega` for radiation after the volume Jacobian is separated.

### BJ-C282 — Projective normalized-velocity/lapse sign relation

**Status:** `PROVED_HERE`

At `v=1`,

\[
\partial_v\log b=\Omega-1,
\qquad
N\partial_N\log b=1-\Omega
\]

because `v=dot T/N` implies `N partial_N v=-v` at fixed coordinate clock velocity.

### BJ-C283 — Complete Poisson-automorphic transport preserves closure

**Status:** `KNOWN_THEOREM`

If `U` preserves the Poisson bracket,

\[
\{UA,UB\}=U\{A,B\},
\]

then a complete constraint/structure representative transported by `U` inherits the base closure relation.

The abstract algebraic core is encoded in `BornJanus/CanonicalTransport.lean` and compiled successfully in CI.

### BJ-C284 — Projective transvection inherits the current local base `O_3` PASS

**Status:** `PROVED_HERE`

Conditional on admissibility/regularity of the generator, applying the complete canonical transvection to the current full-FP base parent preserves its tested local closure/rank order. This does not establish physical inequivalence from the base theory.

### BJ-C285 — Source-normal matching and endpoint-evolution matching are independent

**Status:** `PROVED_HERE`

The projective `v` interpolation fixes an off-slice normal/source derivative once the two endpoint readouts are supplied; it does not determine the physical endpoint map `e_-[z]` from the one parent phase space.

### BJ-C286 — Radiation relational endpoint equation

**Status:** `PROVED_HERE`

From the source-audited radiation first integrals

\[
\dot a^2=1-K/a^2,
\qquad
\dot b^2=1+K/b^2,
\]

and an anchored relation `b=B(a)` on a non-turning branch,

\[
\boxed{(B')^2(1-K/a^2)=1+K/B^2.}
\]

### BJ-C287 — Local one-parent representability of the radiation pair

**Status:** `PROVED_HERE`

On `a>sqrt K`, `B>0`, the oriented endpoint ODE has a smooth local right-hand side, so standard ODE existence/uniqueness yields a local endpoint observable through each initial endpoint value. This is a representability statement, not a full field-theory DOF theorem.

### BJ-C288 — Fixed-point derivative obstruction

**Status:** `PROVED_HERE`

If a differentiable one-variable endpoint map is an involution and has a regular fixed point, then `(B')^2=1` there. The radiation endpoint equation at the same common point instead requires

\[
(B')^2=(1+K/a^2)/(1-K/a^2).
\]

Hence nonzero `K` is incompatible with those simultaneous hypotheses.

### BJ-C289 — Explicit common-time radiation quadrature

**Status:** `PROVED_HERE`

On expanding branches,

\[
a^2=\tau^2+K,
\qquad
b^2=(\tau+\delta)^2-K.
\]

### BJ-C290 — Explicit radiation endpoint family

**Status:** `PROVED_HERE`

Eliminating the common time gives

\[
B_\delta(a)
=\sqrt{(\sqrt{a^2-K}+\delta)^2-K}
\]

on the real positive-scale branch.

### BJ-C291 — Radiation branch label

**Status:** `PROVED_HERE`

On the selected expanding orientation,

\[
\delta=\sqrt{b^2+K}-\sqrt{a^2-K}
\]

is constant and is not fixed by the two first integrals.

### BJ-C292 — Common-point condition

**Status:** `PROVED_HERE`

A common point `a=b` in the explicit radiation family requires

\[
2\delta\tau+\delta^2=2K.
\]

For `delta=0`, `K>0`, no common point exists; for fixed nonzero `delta`, at most one `tau` solves the equation on a monotone branch.

### BJ-C293 — Sheet exchange reverses the relative integration-origin label

**Status:** `PROVED_HERE`

At the level of the common-time integration constants,

\[
\delta=t_+-t_-\quad\mapsto\quad-\delta
\]

under label exchange. Identification of this label with a fundamental JSG/Born charge is **not** claimed.

### BJ-C294 — Physical endpoint transport requires a boundary selector

**Status:** `PROVED_HERE`

The radiation first integrals determine transport along the parent flow but do not determine the transverse/initial endpoint datum. A one-parent completion must fix that datum without promoting it to a second gravitational Cauchy pair.

### BJ-C295 — Lean status discipline

**Status:** `PROVED_HERE`

`BornJanus/CanonicalTransport.lean` compiled successfully in the CI job that subsequently failed in another module. `ProjectiveRadiation.lean` initially failed for Lean-code reasons and has been corrected; its new CI plus `RelationalRadiation.lean` and `RadiationQuadrature.lean` remain pending at the time of this delta. Only green encoded statements may be called kernel-checked.

## No-go / refutations

### NG100 — Strict homogeneous configuration-only reference leaf reproduces radiation source factor

**Status:** `REFUTED`

In that strict subclass the source factor after the determinant ratio is `1`, not `b/a`, for nontrivial radiation.

### NG101 — Naked preferred-clock/lapse normal jet is an acceptable covariant minimal repair

**Status:** `REFUTED`

Its generic source-foliation variation has a horizontal conformal component unless further compensating structure is supplied.

### NG102 — Naked global multiplicative York coefficient is the complete repair

**Status:** `REFUTED`

Its mixed zero/nonzero-mode scalar bracket contains a source-visible term not equal to the standard Diff representative on the documented KG witness.

### NG103 — The naked mixed-mode coefficient no-go refutes a complete canonical transvection

**Status:** `REFUTED`

A bracket automorphism transports the entire constraint/structure system and hence its mixed bracket; the naked coefficient calculation omits the mandatory companion transformations.

### NG104 — Matching `V=b/a` in a canonically transformed scalar representative proves physical Janus matching

**Status:** `REFUTED`

A complete canonical transformation of constraints and observables is an isomorphism. Physical matching requires anchored relational observables.

### NG105 — A differentiable one-variable configuration involution through a common regular fixed point reproduces nontrivial Janus radiation

**Status:** `REFUTED`

The involution derivative condition and radiation relational endpoint equation force `K=0`.

### NG106 — Radiation first integrals uniquely select the one-parent endpoint map

**Status:** `REFUTED`

The explicit solution family contains the relative integration-origin modulus `delta`.

## Formalization files

- `BornJanus/ProjectiveRadiation.lean`
- `BornJanus/CanonicalTransport.lean`
- `BornJanus/RelationalRadiation.lean`
- `BornJanus/RadiationQuadrature.lean`

## Derivations

- `research/derivations/2026-09-11_projective_inverse_coframe_revived_O3_transvection_and_physical_equivalence_audit_38_iteration_pass.md`
- `research/derivations/2026-09-11_anchored_relational_radiation_endpoint_transport_and_involution_no_go_32_iteration_pass.md`
- `research/derivations/2026-09-11_radiation_common_time_quadrature_explicit_endpoint_family_28_iteration_pass.md`
