# `O_3` source--target 4-form, exact equivariant graph and direct Legendre theorem — 40-iteration pass

**Date:** 2026-09-11

## Executive result

The preceding passes established, on the regular local one-parent patch:

- explicit HDA closure through `O_2`;
- a local formal `O_3` Maurer--Cartan extension `C_3^{forced}=KS_3`;
- full interior classical `Psi^0` control of normalized FP transport;
- `S_3^{red},C_3^{forced} in Psi^0` under the stored `f_2 in Psi^0` hypothesis;
- finite elliptic localization of all FP-generated cubic inverse operators with zero auxiliary physical canonical pairs.

This pass attacks the next stated frontier: an actual source--target Cartan/Holst 4-form whose gauge lift generates the vertical/full-FP cubic companion and whose direct `3+1` Legendre analysis does not create a second gravitational kinetic sector.

The main construction uses an **exact finite section map** rather than a truncated Lie-series ansatz.  Let `S_0` be a local reference source copy carrying the chosen York/CMC section data, let `S` be the physical source patch, and let

\[
Y:S_0\to S
\]

be a local diffeomorphism/Stueckelberg section map.  After pulling the one parent Cartan variables to `S`, denote them by `\widehat e,\widehat\omega`.  Define the sectioned parent fields

\[
\widetilde z:=Y^*\widehat z.
\]

For any physical-slice readout `F_\sigma[\widetilde z]` defined on the regular section, define its exact equivariant extension

\[
\boxed{
\mathscr E_\sigma[\widehat z,Y]
=(Y^{-1})^*F_\sigma[Y^*\widehat z].
}
\]

Under a source diffeomorphism `f:S->S`, with

\[
\widehat z\mapsto f^*\widehat z,
\qquad
Y\mapsto f^{-1}\circ Y,
\]

one has exactly

\[
\boxed{
Y^*\widehat z\ \text{invariant},
\qquad
\mathscr E_\sigma\mapsto f^*\mathscr E_\sigma.
}
\]

Thus **arbitrary smooth physical-slice readout data admit a locally Diff-equivariant lift** on a regular section.  The finite map `Y` is the geometric object whose local exponential coordinate is the stored FP/York gauge coordinate `y^A`.

The two physical readout metrics on the section may be kept as the cubic family

\[
\boxed{
F^g_\sigma
=\bar g+\sigma H
+\frac12\mathcal B_2(H,H)
+\frac\sigma6\mathcal B_3(H,H,H)
+O(H^4).
}
\]

`B_2` is the already constrained common quadratic jet; `B_3` is the still-unselected physical odd cubic jet.  HDA does not fix `B_3`.

A one-parent Lorentz-covariant coframe representative exists locally without introducing a second Lorentz frame.  If

\[
A_\sigma:=\widetilde g^{-1}F^g_\sigma
\]

is sufficiently close to the identity, take the analytic principal square root

\[
S_\sigma=A_\sigma^{1/2}
\]

and define

\[
\boxed{
F_\sigma^I{}_{\mu}
=\widetilde e^I{}_{\nu}(S_\sigma)^\nu{}_{\mu}.
}
\]

Then `F_sigma` induces exactly `F^g_sigma` and transforms under the **same** parent local Lorentz transformation as `widetilde e`.  There is no independent Lorentz gauge group.

The resulting local master family is

\[
\boxed{
\begin{aligned}
S_{BJ}^{(3)}={}&S_H[\widehat e,\widehat\omega]
+\sum_{\sigma=\pm}S_m^\sigma[e_\sigma,\psi_\sigma]\\
&+\sum_{\sigma=\pm}\int_S
\Lambda_{\sigma I}\wedge
\bigl(e_\sigma^I-\mathscr E_\sigma^I[\widehat z,Y,a]\bigr)\\
&+S_{sec}[Y^*\widehat z,a,\lambda]
+\sum_r S_{ell,r}[Y^*\widehat z,a_r,\mu_r]
+S_{comp}[e_-,\varpi_-,B]
+O(4).
\end{aligned}
}
\]

Here:

- `S_H` is the **only** Holst/curvature kinetic term;
- `e_±` are auxiliary readout coframes, not independent gravity sectors;
- `Lambda_sigma` are 3-form graph multipliers;
- `S_sec` is the Stueckelberg/York--CMC section graph;
- `S_ell,r` localize the finite elliptic inverse operations needed through cubic order;
- `S_comp` is the already-tested torsion compatibility block, optional for connection-blind KG matter;
- `a` denotes only zero-DOF reconstruction/localizer variables.

The field-dependent lapse/shift descriptor pull-over does **not** need to be inserted as an extra term in this 4D action.  It is produced automatically when the two covariant readout metrics `mathscr E_sigma` are decomposed with respect to the same source foliation/evolution vector.  This is exactly the previously proved same-vector decomposition theorem.

The direct Legendre result is positive in the connection-blind matter class.  In the regular unitary section gauge `Y=id`, the physical spatial readouts are configuration-only, the elliptic localizers contain spatial derivatives only, and the CMC/extrinsic-curvature coefficients are algebraic in the independent first-order Cartan connection.  The readout graph has no curvature kinetic term.  The compatibility block has the already-proved `B=0` final solution for KG matter, and all section/elliptic multipliers vanish on their regular auxiliary graph.  Therefore

\[
\boxed{
\iota^*\Omega_{BJ}^{(3)}=\Omega_{Holst,parent}
+\Omega_{m,+}+\Omega_{m,-}
}
\]

and the gravitational physical canonical count remains the one-parent Holst/GR count.

The exact finite equivariant lift also resolves the apparent mismatch between the radial primitive `KS_3` and a spacetime 4-form.  In a local exponential coordinate `Y=exp(-y)`,

\[
\mathscr E_\sigma=e^{\mathcal L_y}F_\sigma.
\]

Its Maurer--Cartan connection is the previously derived series

\[
K_y[\epsilon]
=\sum_{n\ge0}\frac1{(n+1)!}
\operatorname{ad}_{C[y]}^nC[\epsilon].
\]

Hence the vertical cubic companion is generated by the ordinary finite Diff lift.  In Abelianized radial gauge it is `KS_3`; in another local gauge-coordinate chart it may differ by a `d_T`-exact homogeneous connection redefinition vanishing on the physical slice.  No new physical cubic readout datum is involved.

This yields a stronger conditional theorem:

\[
\boxed{
\begin{minipage}{0.86\linewidth}
Given a regular local parent Diff/Lorentz gauge bundle, two smooth physical-slice readouts, an exact equivariant section lift, and zero-DOF regular auxiliary localization, the graph master action has one diagonal parent gauge group and local formal first-class closure to all orders.  HDA closure is then a consistency property of the lift, not a selector of the physical slice readout.
\end{minipage}
}
\]

**Status:** `PROVED_HERE` as an abstract local theorem under the displayed regularity/localization assumptions.  Actual all-order finite/tame localization, convergence, global section transitions and the physical choice of `F_±` remain `CONJECTURE`/`OPEN`.

A precise no-go is also obtained:

\[
\boxed{
\texttt{REFUTED: a finite-jet local reduced action in only }(e,\omega,\psi_+,\psi_-)
\texttt{ can realize the exact FP reflection without auxiliaries/nonlocality.}
}
\]

The reason is the unavoidable `|k|^{-2}` pole / direction-dependent rational symbol of the elliptic FP projector, whereas a finite-jet local differential readout has polynomial Fourier symbol.  The minimal escape is exactly the one already adopted: spatial nonlocality after reduction or equivalent zero-DOF elliptic auxiliaries before elimination.

---

## Iteration 1 — Absorb the already-proved source--target embedding into pulled parent fields

Let

\[
X:S\to M
\]

be the zero-DOF source--target embedding of the previous construction.  Define

\[
\widehat e=X^*e,
\qquad
\widehat\omega=X^*\omega.
\]

The embedding sector has already been shown to have exact/formal Maurer--Cartan flatness and zero physical DOF locally.

For the present 4-form construction we work entirely with the pulled fields on `S`; `X` can be reinserted by the displayed formula.

**Status:** previous `PROVED_HERE` + notation choice.

---

## Iteration 2 — Replace the infinitesimal section coordinate by a finite map

Introduce a fixed local reference copy `S_0` and a local diffeomorphism

\[
\boxed{Y:S_0\to S.}
\]

This is the finite Stueckelberg representative of the normalized FP/York section coordinate.

Define

\[
\boxed{\widetilde z=Y^*\widehat z.}
\]

**Status:** definition.

---

## Iteration 3 — Source Diff transformation law

Let `f:S->S` be a source relabeling representing the one parent spacetime Diff on the pulled formulation.  Set

\[
\widehat z' = f^*\widehat z,
\qquad
Y'=f^{-1}\circ Y.
\]

Then

\[
(Y')^*\widehat z'
=(f^{-1}\circ Y)^*f^*\widehat z
=Y^*(f^{-1})^*f^*\widehat z
=Y^*\widehat z.
\]

Hence

\[
\boxed{\widetilde z'=\widetilde z.}
\]

**Status:** `PROVED_HERE` exactly.

---

## Iteration 4 — Arbitrary physical-slice readout data

Let

\[
F_\sigma:\mathcal S_{gauge}\to\mathrm{Coframe}(S_0)
\]

be a smooth readout defined on the selected regular gauge section.  At this stage `F_sigma` is **not** assumed to be selected uniquely by HDA.

**Status:** input datum / completion ansatz.

---

## Iteration 5 — Exact equivariant extension theorem

Define on `S`

\[
\boxed{
\mathscr E_\sigma[\widehat z,Y]
=(Y^{-1})^*F_\sigma[Y^*\widehat z].
}
\]

Under Iteration 3, `F_sigma[Y^*zhat]` is unchanged, while

\[
(Y'^{-1})^*
=(Y^{-1}\circ f)^*
=f^*(Y^{-1})^*.
\]

Therefore

\[
\boxed{
\mathscr E_\sigma[\widehat z',Y']
=f^*\mathscr E_\sigma[\widehat z,Y].}
\]

**Status:** `PROVED_HERE` exactly.

This is the finite-map version of the stored reference-leaf extension theorem.

---

## Iteration 6 — One Diff, not `Diff_+ x Diff_-`

Both `mathscr E_+` and `mathscr E_-` transform under the **same** `f`.

No independent sheet diffeomorphism has been introduced.

\[
\boxed{G_{gauge}=\mathrm{Diff}_{parent}}
\]

locally in the pulled description.

**Status:** `PROVED_HERE` by construction.

---

## Iteration 7 — Cubic physical metric family on the section

Use the coefficient convention

\[
\boxed{
F_\sigma^g
=\bar g+\sigma H
+\frac12\mathcal B_2(H,H)
+\frac\sigma6\mathcal B_3(H,H,H)
+O(H^4).}
\]

The deck/common grading is explicit:

- `H` odd;
- `B_2` even/common;
- `B_3` odd/relative.

`B_2` is constrained by the stored second-fundamental-form/one-parent geometry.  `B_3` remains a physical-slice modulus after local HDA consistency.

**Status:** previous/current `PROVED_HERE` for grading and `B_2` structure; `B_3` selection `OPEN`.

---

## Iteration 8 — Local Lorentz-covariant coframe lift from the metric readout

Let

\[
\widetilde g=\eta_{IJ}\widetilde e^I\otimes\widetilde e^J.
\]

Define the `(1,1)` endomorphism

\[
A_\sigma=\widetilde g^{-1}F_\sigma^g.
\]

Near the common point `A_sigma=I`, its principal analytic square root exists:

\[
\boxed{S_\sigma=A_\sigma^{1/2}.}
\]

**Status:** `KNOWN_THEOREM` / analytic matrix square root in a neighborhood of the identity.

---

## Iteration 9 — `g`-self-adjointness of the square root

Because `F_sigma^g` is symmetric,

\[
\widetilde g A_\sigma=A_\sigma^T\widetilde g.
\]

The analytic functional calculus preserves this self-adjointness near the identity, hence

\[
\boxed{\widetilde gS_\sigma=S_\sigma^T\widetilde g.}
\]

**Status:** `KNOWN_THEOREM` + local application.

---

## Iteration 10 — Explicit coframe

Set

\[
\boxed{
F_\sigma^I{}_{\mu}
=\widetilde e^I{}_{\nu}(S_\sigma)^\nu{}_{\mu}.}
\]

Then

\[
\begin{aligned}
\eta_{IJ}F_\sigma^I{}_{\mu}F_\sigma^J{}_{\nu}
&=(S_\sigma^T\widetilde gS_\sigma)_{\mu\nu}\\
&=(\widetilde gS_\sigma^2)_{\mu\nu}\\
&=(\widetilde gA_\sigma)_{\mu\nu}\\
&=(F_\sigma^g)_{\mu\nu}.
\end{aligned}
\]

Thus

\[
\boxed{g[F_\sigma]=F_\sigma^g.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 11 — One Lorentz group

Under a parent Lorentz rotation

\[
\widetilde e\mapsto\Lambda\widetilde e,
\]

`widetilde g`, `A_sigma`, `S_sigma` are unchanged, hence

\[
\boxed{F_\sigma\mapsto\Lambda F_\sigma.}
\]

Both readouts use the same `Lambda`.

**Status:** `PROVED_HERE`.

No second Lorentz gauge sector is required for the readout coframes.

---

## Iteration 12 — Strong-field branch limitation

The real analytic square-root construction is guaranteed only while the spectrum of `A_sigma` remains in the chosen square-root domain and both coframes remain nondegenerate.

This is automatic sufficiently near the common point, not globally.

**Status:** `PROVED_HERE` scope statement; strong-field branch crossing `OPEN`.

---

## Iteration 13 — Exact lift in exponential coordinates

Locally parameterize

\[
Y=\exp(-y).
\]

Then

\[
Y^*=e^{-\mathcal L_y},
\qquad
(Y^{-1})^*=e^{\mathcal L_y}.
\]

Therefore

\[
\boxed{\mathscr E_\sigma=e^{\mathcal L_y}F_\sigma[e^{-\mathcal L_y}\widehat z].}
\]

**Status:** `PROVED_HERE` as the local Lie-series representation of Iteration 5.

---

## Iteration 14 — Cubic vertical companion in the simplest fixed-slice Taylor chart

Suppressing the state-dependence of `H,B_2,B_3` only for the purpose of displaying the Lie-lift combinatorics, one gets

\[
\begin{aligned}
\mathscr G_\sigma
={}&\bar g
+\mathcal L_y\bar g
+\sigma H\\
&+\frac12\mathcal B_2(H,H)
+\sigma\mathcal L_yH
+\frac12\mathcal L_y^2\bar g\\
&+\frac\sigma6\mathcal B_3(H,H,H)
+\frac12\mathcal L_y\mathcal B_2(H,H)\\
&+\frac\sigma2\mathcal L_y^2H
+\frac16\mathcal L_y^3\bar g
+O(4).
\end{aligned}
\]

The omitted chain-rule terms from the state dependence of the slice functionals are fixed by the same exact composition and do not introduce independent coefficients.

**Status:** `PROVED_HERE` for the displayed Lie-series terms; full state-dependent coefficient is generated exactly by Iteration 5.

---

## Iteration 15 — Physical versus vertical cubic data

In Iteration 14 only

\[
\boxed{\mathcal B_3(H,H,H)}
\]

is a new cubic physical-slice readout jet.

The `L_y B_2`, `L_y^2H`, `L_y^3 gbar` and state-chain-rule companions are fixed by lower data and the finite gauge lift.

**Status:** `PROVED_HERE`.

---

## Iteration 16 — Maurer--Cartan connection of the finite lift

Differentiating a finite gauge exponential gives the standard dexp/Maurer--Cartan series.  In the project Hamiltonian notation this is the already-derived

\[
\boxed{
K_y[\epsilon]
=\sum_{n\ge0}\frac1{(n+1)!}
\operatorname{ad}_{C[y]}^nC[\epsilon].}
\]

**Status:** previous `PROVED_HERE` / standard Maurer--Cartan differential of an exponential map.

---

## Iteration 17 — Exact flatness of the vertical lift

The Maurer--Cartan form satisfies

\[
dK+\frac12[K,K]=0.
\]

Thus the vertical/source-Diff connection generated by the finite lift is flat identically wherever the local group chart exists.

**Status:** `KNOWN_THEOREM` + application `PROVED_HERE`.

---

## Iteration 18 — Relation to the radial primitive `KS_3`

The preceding normal-form pass used the radial Poincare primitive

\[
C_3^{forced}=KS_3.
\]

The finite-Diff lift of Iteration 16 provides another local flat-connection representative with the same lower data and the same physical-slice boundary value.

At cubic order their difference `Delta C_3` obeys

\[
\boxed{d_T\Delta C_3=0,\qquad \Delta C_3|_{T=0}=0.}
\]

On a star-shaped regular gauge-coordinate patch,

\[
\boxed{\Delta C_3=d_T\Xi_3}
\]

for a gauge-coordinate potential `Xi_3` vanishing to the required lower order.

**Status:** `PROVED_HERE` by the Poincare lemma.

Thus the two forced primitives differ only by an off-slice gauge-coordinate/constraint-basis redefinition, not by a physical cubic readout.

---

## Iteration 19 — `KS_3` is therefore realized geometrically

The existence of the exact finite equivariant lift shows that the cubic forced connection required by local MC/HDA is not an ad hoc canonical counterterm.  It is the normal-form representative of the ordinary Diff parallel transport of the slice readout.

**Status:** `PROVED_HERE` locally modulo the exact `d_T`-redefinition of Iteration 18.

---

## Iteration 20 — The descriptor pull-over disappears as an independent 4D ingredient

Let `t^A` be one source evolution vector and `tau` one source time function.  Each covariant readout metric `mathscr G_sigma` determines its own normal, lapse and shift algebraically:

\[
t^A=N_\sigma n_\sigma^A+\beta_\sigma^A.
\]

This is the previously proved same-source-vector decomposition theorem.

Therefore the field-dependent `Phi_sigma` used in the canonical HDA calculations is just the relation between two decompositions of the **same** `t^A`.

**Status:** previous/current `PROVED_HERE`.

No independent descriptor field is needed in the 4D action.

---

## Iteration 21 — Exact algebroid morphism is kinematic

Because both lapse/shift pairs come from the same spacetime vector field, their state-dependent bracket relation follows from

\[
[f_*u,f_*v]=f_*[u,v]
\]

and from the Lie bracket of spacetime vector fields.

Thus the descriptor algebroid morphism is automatic in the 4D readout formulation.

**Status:** previous/current `PROVED_HERE`.

This explains why coefficientwise descriptor repairs repeatedly canceled the apparent frozen HDA defects.

---

## Iteration 22 — Write the one-parent Holst term

Use

\[
\boxed{
S_H[\widehat e,\widehat\omega]
=\frac1{4\kappa}\int_S
P_{IJKL}\,\widehat e^I\wedge\widehat e^J\wedge R^{KL}[\widehat\omega].}
\]

This is the only curvature kinetic term in the master action.

**Status:** `KNOWN_THEOREM` / construction requirement.

---

## Iteration 23 — Own-sheet matter

For the connection-blind benchmark use standard minimally coupled KG actions

\[
S_m^\sigma[e_\sigma,\phi_\sigma].
\]

The sectors are independent and each sees only its own readout coframe.

**Status:** `KNOWN_THEOREM` / construction.

---

## Iteration 24 — Readout graph 4-form

Introduce 3-form multipliers `Lambda_{sigma I}` and set

\[
\boxed{
S_{graph}
=\sum_\sigma\int_S
\Lambda_{\sigma I}\wedge
(e_\sigma^I-\mathscr E_\sigma^I).}
\]

Variation of `Lambda_sigma` imposes the readout graph.  Variation of `e_sigma` sets `Lambda_sigma` equal to minus the own-sheet stress 3-form on the physical auxiliary surface.

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 25 — Section/localizer term as a genuine 4-form

Let `L_sec` be the nonlinear York/CMC scalar-vector section functions built from the sectioned fields on `S_0`.  Use the sectioned volume form `epsilon_tilde` and multipliers `lambda^A`:

\[
\boxed{
S_{sec}
=\int_{S_0}\lambda^A\chi_A[\widetilde z]\,\widetilde\epsilon.}
\]

Equivalently, because `Y` is a diffeomorphism,

\[
S_{sec}
=\int_S (Y^{-1})^*
(\lambda^A\chi_A\widetilde\epsilon).
\]

**Status:** `PROVED_HERE` as a well-defined local 4-form representative; regular zero-DOF rank is previous `PROVED_HERE`.

The reference foliation lives on the gauge/section copy `S_0`; under source Diff it is not an independent physical foliation because `Y` transforms Stueckelberg-wise.

---

## Iteration 26 — Elliptic graph localizers through `O_3`

Every finite FP inverse occurrence needed through cubic order is represented on `S_0` by a local leafwise equation

\[
\boxed{M a_r-F_r=0}
\]

with multiplier `mu_r`:

\[
\boxed{
S_{ell,r}
=\int_{S_0}\mu_r\cdot(Ma_r-F_r)\,\widetilde\epsilon.}
\]

`M` is the same regular York/CMC elliptic operator or one of the already-controlled normal graph operators.

**Status:** previous/current `PROVED_HERE` at finite perturbative order.

---

## Iteration 27 — First-order Cartan representation prevents hidden auxiliary time derivatives

On the chosen source foliation, the coefficients entering `M`, the CMC section and the normal reconstruction may depend on the extrinsic curvature.

In first-order Cartan/Holst variables the extrinsic-curvature components are algebraic components of the independent connection `widehat omega`; they are not second time derivatives of the metric/coframe.

The elliptic operators act only along the spatial leaves on the auxiliary fields `a_r`.

**Status:** `KNOWN_THEOREM` / standard first-order hypersurface decomposition + current application `PROVED_HERE`.

---

## Iteration 28 — Optional torsion compatibility block

For a minus readout connection introduce, when needed,

\[
\boxed{S_{comp}=\int_S B_I\wedge T^I(e_-,\varpi_-).}
\]

There is no `R[varpi_-]` curvature term.

For KG matter the stored compatibility analysis gives `B=0` and `varpi_-` algebraically reconstructed, with zero reduced symplectic contribution.

**Status:** previous `PROVED_HERE`.

---

## Iteration 29 — Full cubic master family

Collecting the pieces gives

\[
\boxed{
\begin{aligned}
S_{BJ}^{(3)}={}&S_H
+S_m^++S_m^-+S_{graph}\\
&+S_{sec}+\sum_rS_{ell,r}+S_{comp}+O(4).
\end{aligned}}
\]

The only new physical cubic information is contained in the chosen slice jet `B_3` (and any physical normal/readout coefficient not already fixed by the lower architecture).  The vertical cubic connection is fixed by the exact `Y` lift.

**Status:** `PROVED_HERE` as a parameterized local 4-form family; selection of the physical cubic readout remains `OPEN`.

---

## Iteration 30 — Exact source-Diff covariance of the graph action

Under

\[
\widehat z\mapsto f^*\widehat z,
\quad
Y\mapsto f^{-1}\circ Y,
\quad
e_\sigma\mapsto f^*e_\sigma,
\quad
\Lambda_\sigma\mapsto f^*\Lambda_\sigma,
\]

Iteration 5 gives `mathscr E_sigma -> f^*mathscr E_sigma`.  Therefore the graph 4-form transforms by pullback and its integral is invariant.

The matter and Holst pieces are ordinary covariant 4-forms; the section/localizer terms are built from the invariant sectioned fields on `S_0`.

Hence the master family has one diagonal source/parent Diff.

**Status:** `PROVED_HERE` locally exactly.

---

## Iteration 31 — Exact Lorentz covariance

The square-root coframe construction uses only the one parent coframe and metric endomorphisms.  With `Lambda_sigma` and `B` transforming in the dual/vector Lorentz representations, every graph/compatibility term is invariant under the same parent local Lorentz transformation.

\[
\boxed{G_{internal}=SO(1,3)_{parent}}
\]

locally.

**Status:** `PROVED_HERE`.

---

## Iteration 32 — Unitary section gauge for the Legendre audit

Because `Y` is a regular Stueckelberg/gauge variable, use the local gauge

\[
\boxed{Y=id}
\]

on the selected section.

Then

\[
\mathscr E_\sigma=F_\sigma[\widehat z]
\]

and all pure vertical Lie-lift pieces vanish from the physical representative.

**Status:** `PROVED_HERE` on the regular section.

---

## Iteration 33 — Physical readout gives no new gravitational kinetic term

By the surviving completion assumption, the physical spatial readouts on this reduced section are configuration-only.  The readout graph contains no curvature term for `e_sigma`.

For KG matter, standard minimal coupling to `e_sigma` contains no time derivative of the gravitational coframe/readout metric.

Therefore neither `S_m` nor `S_graph` adds a new independent gravitational velocity square/Holst kinetic block in unitary gauge.

**Status:** `PROVED_HERE` in the connection-blind/configuration-only class.

---

## Iteration 34 — Section and elliptic multipliers vanish on the regular graph

The previous Dirac analyses give, for each regular elliptic graph and the section gauge block,

\[
\boxed{\mu_r=0,\qquad \lambda^A=0}
\]

on the final auxiliary surface, with the auxiliaries themselves uniquely reconstructed.

**Status:** previous/current `PROVED_HERE`.

Thus any intermediate presymplectic shift proportional to these multipliers pulls back to zero.

---

## Iteration 35 — Compatibility momentum also vanishes for KG

The torsion compatibility block can temporarily produce a term

\[
\widetilde B_I{}^a\dot e_{-a}^I.
\]

But the algebraic compatibility equation gives

\[
\boxed{B=0}
\]

on the KG physical auxiliary surface.

Therefore its pullback contributes no readout canonical pair.

**Status:** previous `PROVED_HERE`.

---

## Iteration 36 — Direct reduced symplectic form

Combining Iterations 32–35,

\[
\boxed{
\iota^*\Omega_{master}^{(3)}
=\Omega_{Holst,parent}
+\Omega_{KG,+}+\Omega_{KG,-}.}
\]

There is no second gravitational symplectic block.

**Status:** `PROVED_HERE` on the regular local KG patch.

---

## Iteration 37 — Gravitational DOF count

The only nondegenerate gravitational kinetic sector is the parent Holst one.  After its usual Lorentz/simplicity/Diff/scalar reduction, the local propagating graviton content is the GR parent content: two tensor polarizations.

All readout, section, embedding, elliptic and compatibility auxiliaries are gauge or second-class reconstructed variables with zero additional physical canonical pairs in the tested class.

\[
\boxed{N_{grav,phys}=2}
\]

locally per spatial point, under the same regularity assumptions as the parent Holst theory.

**Status:** `KNOWN_THEOREM` for Holst GR count + `PROVED_HERE` auxiliary reduction.

---

## Iteration 38 — Conditional all-order local gauge-closure theorem

Assume to all formal orders:

1. a regular local parent Diff/Lorentz gauge bundle and section exist;
2. physical-slice readouts `F_±` are smooth;
3. the exact extension of Iteration 5 is used;
4. every required nonlocal reconstruction is represented by a regular zero-DOF auxiliary graph (or left as a controlled spatial pseudodifferential operator);
5. the first-order Legendre map remains in the same regular-rank class.

Then the complete graph action is invariant under one parent Diff/Lorentz group.  In the corresponding local embedding/Abelianized canonical chart, the gauge connection satisfies Maurer--Cartan identically.  Therefore its formal constraint deformation closes order by order.

\[
\boxed{\text{local formal gauge closure is automatic under exact equivariant reconstruction.}}
\]

**Status:** `PROVED_HERE` as an abstract conditional theorem.

This is **not** a proof of global HDA, convergence, boundary closure or all-order finite localization.

---

## Iteration 39 — Precise reduced-locality no-go

The linear physical reflection already contains an elliptic projector with Fourier factors of the form

\[
\frac{k_i k_j}{|k|^2}
\]

and inverse Laplacian factors `|k|^{-2}`.

The linearization of a finite-jet local differential functional has a polynomial symbol in `k`.

Therefore no finite-jet local reduced readout depending only on `(e,omega,psi_+,psi_-)` can reproduce the exact FP reflection on all nonzero momenta without introducing either:

- spatial nonlocality/pseudodifferential operators; or
- additional local auxiliary fields whose elimination generates the inverse elliptic operator.

\[
\boxed{\texttt{REFUTED: exact FP reflection from a finite-jet reduced action with no auxiliary/nonlocal sector.}}
\]

**Status:** `KNOWN_THEOREM` about differential symbols + `PROVED_HERE` application.

This makes the current zero-DOF elliptic localizers not decorative but mathematically necessary.

---

## Iteration 40 — Updated frontier

The local classical problem is now separated into three layers:

### A. Gauge consistency

With exact equivariant lift and regular graph localization, local formal Diff/Lorentz closure is structurally solved; `O_3` is not a new physical selector.

### B. Local canonical realization

Through `O_3` in the connection-blind KG class, the direct master-family Legendre pullback leaves only the parent Holst gravitational symplectic sector.

### C. Physical completion

Still open and genuinely discriminating:

\[
\boxed{
\text{select the physical readout }F_\pm
\text{ (especially normal/source and cubic jets)}
}
\]

from independent Janus/Kerr/source-law/hard/global conditions, then test strong-field rank, boundaries and QFT.

A failure of the square-root branch, elliptic rank, source-law benchmark or global matching is now a meaningful no-go.  Merely finding another local HDA coefficient mismatch before the exact equivariant companions are included is not.

---

# Status summary

## `PROVED_HERE`

1. Exact finite-map equivariant extension `mathscr E_sigma=(Y^{-1})^*F_sigma[Y^* zhat]` and its source-Diff covariance.
2. Local Lorentz-covariant coframe lift by the analytic square root relative to the one parent coframe.
3. Both readouts use one parent Diff and one parent Lorentz group.
4. The finite Diff lift generates a flat Maurer--Cartan connection; its cubic forced representative is gauge-coordinate equivalent to the radial `KS_3` primitive.
5. The field-dependent canonical descriptor pull-over is automatically generated by decomposing the same source vector in the two 4D readout metrics.
6. A parameterized local source--target/graph 4-form family exists through `O_3`, with the only new physical cubic information residing in the physical-slice readout jet `B_3` rather than the vertical companion.
7. In unitary section gauge and the connection-blind/configuration-only class, the direct auxiliary pullback leaves the parent Holst gravitational symplectic form unchanged through `O_3`.
8. Conditional abstract theorem: exact equivariant reconstruction + regular zero-DOF graph localization implies local formal one-parent gauge closure to all orders.
9. Exact FP reflection cannot be represented by a finite-jet reduced action with neither spatial nonlocality nor auxiliary localizers.

## `KNOWN_THEOREM`

1. Analytic principal matrix square root near the identity.
2. Maurer--Cartan identity for a finite Lie-group/Diff exponential.
3. Poincare lemma on a star-shaped local gauge-coordinate patch.
4. Standard Holst/GR local gravitational DOF count.
5. Polynomial Fourier symbols of finite-order differential operators.

## `REFUTED`

1. A separate physical cubic counterterm is required to realize `C_3^{forced}` in a spacetime master action.  The finite Diff lift provides the forced vertical connection up to a pure gauge-coordinate redefinition.
2. The 4D action needs an independent sheet descriptor field to reproduce the canonical lapse/shift pull-over.  It follows from decomposing one source vector in each induced readout metric.
3. A finite-jet reduced local action with only the parent physical fields can realize the exact FP reflection without nonlocality/auxiliaries.

## `CONJECTURE`

1. The parameterized `O_3` master family extends to a globally meaningful/all-order finite or tame source--target action.
2. A physical principle/Janus source-law condition selects the remaining full readout jets uniquely enough to make the theory predictive.
3. The Lorentzian coframe square-root branch remains regular on the physically relevant strong-field domain.

## `OPEN`

1. Independent selection of the physical full readout, especially the cubic odd jet and homogeneous/radiative source factor.
2. Component-by-component comparison of the `3+1` constraints of this exact finite-map master family with the stored canonical `C_1,C_2,C_3` representatives; equality is expected only modulo the proved gauge-coordinate equivalence.
3. Strong-field coframe/FP rank and branch crossings.
4. Boundaries, zero modes, Gribov transitions, BMS/Wald--Zoupas matching.
5. Fermionic full Dirac-bracket HDA.
6. QFT/vacuum/unitarity/soft-graviton consistency after the physical readout is fixed.
