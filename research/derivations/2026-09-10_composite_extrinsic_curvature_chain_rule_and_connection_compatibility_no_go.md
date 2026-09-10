# Composite extrinsic-curvature chain rule and minus-connection compatibility no-go

**Date:** 2026-09-10

## Executive result

The previous York--CMC / auxiliary-rank passes used a statement that needs a scope correction before a manifest 4D action is claimed:

> in first-order Cartan/Holst variables the extrinsic curvature is an algebraic connection variable.

This is standard for the **single parent metric/coframe** after the usual torsion/simplicity reduction.  It is **not automatically true off shell for a second composite readout metric** `g_-[z]` because there is no independent torsion-free connection `omega_-`.

This pass establishes three precise results.

First, a configuration-only spatial readout nevertheless has an exact **canonical extrinsic-curvature chain rule**.  If

\[
q_\sigma=F_\sigma[q]
\]

is spatial-Diff equivariant and the sheet descriptor is `(N_sigma,beta_sigma)`, then on the torsion-reduced canonical branch

\[
\boxed{
K_{\sigma}
=\frac{N}{N_\sigma}\,DF_\sigma[K]
+\frac1{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma.
}
\]

This is exact in the nonlinear readout `F_sigma` (for no explicit time dependence) and shows that the own-sheet extrinsic curvature is determined by the **same parent canonical momentum** plus the descriptor pull-over.  It is not a new canonical datum.

Second, there is a sharp local no-go for an **algebraic compatible minus spin connection**.  If

\[
e_-^I=M^I{}_J e^J
\]

with nontrivial spacetime-dependent invertible `M`, and the parent connection is torsion free, then any connection compatible with `e_-` must generically contain derivatives `dM`.  No universal map

\[
\omega_- = \Omega_-(e,\omega,M)
\]

that is algebraic in `(e,omega,M)` and contains no `dM` can satisfy

\[
de_-^I+\omega_-^I{}_J\wedge e_-^J=0
\]

for arbitrary first jets of `M`.

Thus

\[
\boxed{
\texttt{REFUTED: a genuinely different composite metric readout automatically inherits an algebraic torsion-free spin connection from the one parent Holst connection.}
}
\]

Third, this does **not** refute the canonical zero-DOF construction.  It separates two levels:

\[
\boxed{
\begin{array}{ll}
\text{canonical level:}&K_-^{can}[q,K]\text{ exists by the chain rule and is local after auxiliary localization;}\\
\text{manifest 4D geometric level:}&K_-^{geom}[g_-]\text{ involves derivatives of the composite readout and needs a compatibility proof.}
\end{array}}
\]

At the common perturbative point the two agree after imposing the parent torsion/kinematic relations and the already-proved descriptor pull-over.  Off shell, equality is still `OPEN` for a complete 4D Born--Janus action.

This creates a new hard test for the sought 4D representative:

\[
\boxed{
K_-^{geom}\stackrel{?}{=}K_-^{can}
\quad\text{modulo only zero-DOF compatibility constraints and parent gauge constraints.}
}
\]

If enforcing this equality requires an independent propagating `omega_-` or another regular spin-2 canonical pair, the manifest 4D route is `REFUTED` in that class.

---

## 1. Parent ADM/Holst kinematics

Work on the standard torsion-reduced canonical patch of the single parent gravitational sector.  In ADM notation,

\[
\boxed{
\dot q_{ij}
=2N K_{ij}+\mathcal L_\beta q_{ij}
}
\]

up to the overall sign convention for `K`.

Status: `KNOWN_THEOREM` / standard ADM kinematics.  All formulas below use this sign convention.

In Ashtekar--Barbero variables,

\[
\boxed{
K_a{}^i
=\frac{A_a{}^i-\Gamma_a{}^i[E]}{\gamma}.
}
\]

Status: `KNOWN_THEOREM` on the standard torsion/simplicity-reduced Holst phase space.

Thus the one parent `K` is a function of the one existing canonical pair.

---

## 2. Configuration-only physical spatial readouts

Assume the physical spatial metrics are configuration-only on the reduced slice:

\[
\boxed{
q_\sigma=F_\sigma[q],
\qquad \sigma=+,-.
}
\]

This is the surviving class already tested by the mixed-source and O2 HDA calculations.

Status: completion assumption / previously tested class.

Assume also spatial-Diff equivariance:

\[
\boxed{
F_\sigma[\varphi^*q]=\varphi^*F_\sigma[q].
}
\]

Differentiating at the identity gives

\[
\boxed{
DF_\sigma[\mathcal L_vq]
=\mathcal L_vq_\sigma.
}
\]

Status: `PROVED_HERE` from equivariance.

---

## 3. Exact canonical extrinsic-curvature chain rule

Differentiate the readout along the parent trajectory:

\[
\dot q_\sigma
=DF_\sigma[\dot q].
\]

Using parent kinematics,

\[
\begin{aligned}
\dot q_\sigma
&=DF_\sigma[2NK+\mathcal L_\beta q]\\
&=2N\,DF_\sigma[K]+\mathcal L_\beta q_\sigma.
\end{aligned}
\]

Status: `PROVED_HERE`.

By definition, the extrinsic curvature of the same source slice when read with the sheet lapse/shift `(N_sigma,beta_sigma)` is

\[
\boxed{
K_{\sigma,ij}^{geom}
=\frac1{2N_\sigma}
\left(
\dot q_{\sigma,ij}
-\mathcal L_{\beta_\sigma}q_{\sigma,ij}
\right).
}
\]

Substitution gives

\[
\boxed{
K_\sigma^{geom}
=\frac{N}{N_\sigma}\,DF_\sigma[K]
+\frac1{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma.
}
\]

Status: `PROVED_HERE` on the torsion-reduced canonical/kinematic branch.

This formula is exact in `F_sigma`; no perturbative expansion of `F_sigma` was used.

---

## 4. Descriptor-linear form

If the sheet descriptor map is linear in the unique parent lapse/shift,

\[
N_\sigma=\ell_\sigma[z;N,\beta],
\qquad
\beta_\sigma=\beta+b_\sigma[z;N,\beta],
\]

then

\[
\boxed{
K_\sigma
=\frac{N}{N_\sigma}DF_\sigma[K]
-\frac1{2N_\sigma}\mathcal L_{b_\sigma}q_\sigma.
}
\]

Status: `PROVED_HERE`.

For the common reference representative of the plus sheet,

\[
F_+=I,
\qquad
N_+=N,
\qquad
\beta_+=\beta,
\]

one recovers

\[
\boxed{K_+=K.}
\]

Status: `PROVED_HERE`.

For the minus sheet, both the opposite physical tangent `DF_-` and the state-dependent descriptor correction contribute.  Therefore the own-sheet CMC scalar is not determined by the metric tangent alone.

This is the extrinsic-curvature analogue of the already-established statement that the correct object is `(g_-,Phi_-)`, not `g_-` alone.

---

## 5. No new momentum datum

The right-hand side of

\[
K_\sigma
=\frac{N}{N_\sigma}DF_\sigma[K]
+\frac1{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma
\]

contains:

- the existing parent `q,K`;
- the readout Jacobian `DF_sigma`;
- the already-required sheet descriptor map.

No independent `K_sigma` datum is introduced.

Hence

\[
\boxed{
K_-^{can}\text{ is a reconstructed/forced quantity, not a second momentum pair.}
}
\]

Status: `PROVED_HERE` in the declared configuration-only readout class.

This cleanly distinguishes allowed momentum dependence of a **derived extrinsic-curvature readout** from forbidden new horizontal momentum dependence of the physical spatial metric readout itself.

---

## 6. Auxiliary-dependent readout correction

If the local extended readout has additional zero-DOF auxiliary dependence,

\[
q_\sigma=F_\sigma[q,a],
\]

then off the auxiliary constraint graph

\[
\boxed{
\dot q_\sigma
=DF_{\sigma,q}[\dot q]
+DF_{\sigma,a}[\dot a].
}
\]

Therefore

\[
\boxed{
K_\sigma^{geom}
=K_\sigma^{can}
+\frac1{2N_\sigma}DF_{\sigma,a}[\dot a]
}
\]

before the auxiliary graph/descriptor compensation is used.

Status: `PROVED_HERE`.

On the reduced graph `a=a_*(z)`, the extra term becomes the ordinary chain-rule derivative `DF_{a}Da_*[\dot z]`; it is not independent data.

Status: `PROVED_HERE`.

But in a manifest local Lagrangian where `a` is temporarily independent, this term can modify the **intermediate symplectic/primary-constraint structure**.  The previous simple auxiliary determinant `|det M|^4` therefore does not, by itself, prove the rank of a geometric CMC term containing `dot a`.

Status: `PROVED_HERE` as a scope correction.

This does not invalidate the previous canonical rank PASS; it narrows it to the canonical section-localizer representative in which the section functions are instantaneous phase-space functions.

---

## 7. Time-dependent pure-gauge section coordinates

Suppose a readout representative is related by a time-dependent spatial gauge transport

\[
q'_\sigma=\varphi_\tau^*q_\sigma.
\]

Let `v` be the velocity of `varphi_tau` in the convention

\[
\frac d{d\tau}\varphi_\tau^*q
=\varphi_\tau^*(\dot q+\mathcal L_vq).
\]

Then choose the transformed shift

\[
\boxed{
\beta'_\sigma
=\varphi_\tau^*(\beta_\sigma+v).
}
\]

With

\[
N'_\sigma=\varphi_\tau^*N_\sigma,
\]

one gets exactly

\[
\boxed{
K'[q'_\sigma,N'_\sigma,\beta'_\sigma]
=\varphi_\tau^*K[q_\sigma,N_\sigma,\beta_\sigma].
}
\]

Status: `PROVED_HERE`.

Thus `dot y` generated by a **pure section Diff** cancels against the corresponding shift connection.  Pure gauge section velocity does not create physical extrinsic-curvature data.

For normal refoliations the analogous cancellation is encoded by the HDA/Maurer--Cartan connection already derived.

Status: previous `PROVED_HERE` locally/formally.

---

## 8. Algebraic compatible-minus-connection no-go

Let `e^I` be an invertible parent coframe satisfying the torsion-free condition

\[
\boxed{
de^I+\omega^I{}_J\wedge e^J=0.}
\]

Let a second coframe readout be

\[
\boxed{e_-^I=M^I{}_Je^J}
\]

with an invertible spacetime-dependent matrix field `M`.

Seek a connection

\[
\omega_-^I{}_J=\Omega_-^I{}_J(e,\omega,M)
\]

that is **algebraic** in `(e,omega,M)` and contains no derivative `dM`.

The torsion of `e_-` is

\[
\begin{aligned}
T_-^I
&=de_-^I+\omega_-^I{}_J\wedge e_-^J\\
&=dM^I{}_J\wedge e^J
+M^I{}_Jde^J
+\omega_-^I{}_JM^J{}_K\wedge e^K\\
&=dM^I{}_J\wedge e^J
+\bigl(\omega_-M-M\omega\bigr)^I{}_K\wedge e^K.
\end{aligned}
\]

Hence

\[
\boxed{
T_-^I
=dM^I{}_J\wedge e^J
+\bigl(\omega_-M-M\omega\bigr)^I{}_K\wedge e^K.
}
\]

Status: `PROVED_HERE`.

At fixed values of `(e,omega,M)` at a point, vary the first jet `dM`.  The second term is unchanged for an algebraic `Omega_-`, while the first term changes independently.

Therefore no universal algebraic `Omega_-` can make `T_-=0` for arbitrary allowed first jets of a nontrivial `M`.

\[
\boxed{
\texttt{No universal derivative-free algebraic compatible }\omega_-[e,\omega,M]
\texttt{ exists for generic spacetime-dependent nontrivial }M.
}
\]

Status: `PROVED_HERE` in the stated local algebraic class.

---

## 9. The GL transport is not a Lorentz compatible connection in general

One may formally define the `GL(4)` transformed connection

\[
\boxed{
\widetilde\omega_-
=M\omega M^{-1}-dM\,M^{-1}.
}
\]

Then

\[
de_-+\widetilde\omega_-\wedge e_-=M(de+\omega\wedge e)=0.
\]

Status: `PROVED_HERE`.

But when `M` is not Lorentz-valued,

\[
\widetilde\omega_-\notin\mathfrak{so}(1,3)
\]

generically and it is not the metric-compatible Lorentz spin connection of `g_-=e_-^T\eta e_-`.

Status: `PROVED_HERE`.

Thus a simple frame-conjugation of the one parent spin connection does not solve the composite-metric compatibility problem unless the transformation is Lorentz/isometric, in which case it does not generate a genuinely new metric readout.

---

## 10. Consequence for the nonlinear York--CMC 4D localizer

The nonlinear scalar section functional was proposed as

\[
\chi^S=-\frac12(K_--K_+).
\]

There are now two distinct meanings:

### Canonical meaning

Use

\[
\boxed{
K_-^{can}
=\frac{N}{N_-}DF_-[K]
+\frac1{2N_-}\mathcal L_{\beta-\beta_-}q_-.
}
\]

This is an instantaneous function of the one parent canonical state after the zero-DOF readout auxiliaries are reduced/localized in their canonical representative.

Status: `PROVED_HERE` locally.

### Manifest geometric meaning

Use the Levi-Civita extrinsic curvature of the complete composite spacetime metric `g_-`.

This depends on normal derivatives of the composite readout and, in the local extended formulation, can contain velocities of auxiliary fields before their constraint graph is imposed.

Status: `PROVED_HERE`.

Equality of these two **off shell** is not automatic.

\[
\boxed{
K_-^{geom}=K_-^{can}
}

for the complete local 4D Born--Janus action is therefore `OPEN`.

---

## 11. Scope correction to the previous rank PASS

The previous pass proved the sixteen-rank auxiliary block for the **canonical section-transport representative** with instantaneous York--CMC phase-space functions and correctly co-dressed Holst/KG sectors.

That result remains valid.

What it did **not** prove is that replacing `K_-^{can}` by the off-shell Levi-Civita `K_-^{geom}` of a fully localized composite metric leaves the same Dirac matrix when the physical readout auxiliaries themselves are independent.

Therefore:

\[
\boxed{
\texttt{previous auxiliary rank PASS = retained, but scoped to the canonical first-order representative.}
}
\]

Status: `PROVED_HERE` scope correction.

Any wording suggesting that an arbitrary composite `K_-` is algebraic in the one parent Holst connection should be read with this correction.

---

## 12. Minimal compatibility routes still open

The no-go does not force a second physical connection.  It leaves three logically distinct routes.

### Route A — canonical section localizer

Take `chi^S` to use `K_-^{can}` directly.  The action is a first-order source-foliated canonical representative; section independence must carry the covariance burden.

Status: currently viable / `CONJECTURE` as complete 4D presentation.

### Route B — derived compatible connection

Construct the unique Levi-Civita spin connection `omega[e_-]` as a local derivative composite of the readout coframe.  No independent connection DOF is added, but the resulting velocity dependence must pass a fresh Legendre--Dirac rank audit.

Status: viable in principle / `OPEN`.

### Route C — zero-DOF compatibility auxiliary

Introduce an auxiliary `omega_-` together with sufficient torsion/metricity constraints to eliminate it algebraically/second-class, and prove that it contributes no homogeneous canonical pair.

Status: `CONJECTURE`; must be rejected if the constraint matrix leaves a propagating connection or second spin-2 mode.

No route is promoted yet as the final completion.

---

## 13. A useful weak equality on the reduced graph

On the reduced physical graph, assume:

1. parent torsion compatibility;
2. the readout is configuration-only and Diff-equivariant;
3. the parent Hamiltonian flow supplies `dot q=2NK+L_beta q`;
4. sheet lapse/shift are the geometric descriptor pull-over;
5. auxiliary fields satisfy their defining graph equations.

Then the chain-rule derivation gives

\[
\boxed{
K_-^{geom}\big|_{red}
=K_-^{can}\big|_{red}.
}
\]

Status: `PROVED_HERE` under assumptions 1--5.

Thus the current reduced/canonical Born--Janus construction is internally consistent with the geometric own-sheet extrinsic curvature on shell/reduced graph.

The remaining problem is an **off-shell local action realization**, not a mismatch of the reduced geometry already tested.

---

## 14. New hard falsifier

For any proposed manifest 4D local action, derive its full primary constraint matrix before eliminating readout/section auxiliaries.

The action must satisfy either:

\[
\boxed{
K_-^{geom}-K_-^{can}
\in\mathcal I_{SC}+\mathcal I_{FC}
}
\]

where `I_SC` and `I_FC` are respectively the zero-DOF second-class auxiliary ideal and the one-parent first-class gauge ideal,

or an equivalent canonical field redefinition whose reduced symplectic form is the same one-pair form.

If instead compatibility requires an independent unconstrained `omega_-` kinetic direction, then

\[
\boxed{
\text{manifest 4D candidate is REFUTED as a one-graviton completion.}
}
\]

This is the next useful finite-rank test.

---

## 15. Status ledger for this pass

### `PROVED_HERE`

1. For a configuration-only Diff-equivariant spatial readout, `DF_sigma[L_beta q]=L_beta q_sigma`.
2. The exact canonical extrinsic-curvature chain rule is
   `K_sigma=(N/N_sigma)DF_sigma[K]+(2N_sigma)^-1 L_{beta-beta_sigma}q_sigma`.
3. `K_-^{can}` uses only the one parent momentum/extrinsic curvature and the descriptor/readout maps; it is not a second canonical datum.
4. If the local readout depends on independent zero-DOF auxiliaries `a`, the off-shell geometric `K_sigma` contains `DF_a[dot a]/(2N_sigma)` before reduction.
5. Pure time-dependent spatial section velocity cancels against the corresponding transformed shift in the geometric extrinsic curvature.
6. For `e_-=Me`, the torsion identity is `T_-=dM wedge e+(omega_- M-M omega) wedge e`.
7. Hence no universal derivative-free algebraic compatible minus connection exists for generic spacetime-dependent nontrivial `M`.
8. The formal GL connection `M omega M^-1-dM M^-1` is torsion-compatible but generically not Lorentz/metric-compatible when `M` is not Lorentz-valued.
9. On the reduced graph under the declared torsion/kinematic/descriptor assumptions, `K_-^{geom}=K_-^{can}`.
10. The previous auxiliary rank PASS remains valid for the canonical instantaneous section-localizer representative but does not yet prove the off-shell rank of a fully geometric composite-CMC 4D action.

### `KNOWN_THEOREM`

1. ADM kinematic relation between `dot q`, lapse, shift and extrinsic curvature.
2. `A=Gamma[E]+gamma K` on the standard Holst torsion-reduced canonical phase space.
3. Uniqueness/local derivative character of the Levi-Civita connection of a nondegenerate metric/coframe.

### `REFUTED`

1. A genuinely different composite metric readout automatically inherits a derivative-free algebraic torsion-free Lorentz connection from the single parent Holst connection.
2. The phrase “`K_±` are algebraic in the appropriate connection components” can be used without qualification for a composite minus metric that has no independently established compatible connection.

### `CONJECTURE`

1. A first-order source-foliated action using `K_-^{can}` can serve as the correct local gauge-fixed 4D representative and recover manifest geometric equality after reduction.
2. Alternatively, a zero-DOF compatibility auxiliary for `omega_-` may exist without adding a second spin-2 pair.

### `OPEN`

1. Off-shell equality `K_-^{geom}=K_-^{can}` modulo zero-DOF/parent constraints in a complete local 4D action.
2. Legendre--Dirac rank if the derived Levi-Civita `omega[e_-]` is inserted before auxiliary elimination.
3. Whether a minimal torsion/metricity auxiliary connection can be made entirely second-class with no extra homogeneous data.
