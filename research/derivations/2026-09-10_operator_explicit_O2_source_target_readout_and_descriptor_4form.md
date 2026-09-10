# Operator-explicit `O_2` source--target readout and descriptor 4-form

**Date:** 2026-09-10

## Executive result

This pass turns the surviving one-parent architecture into an explicit **gauge-fixed source--target `O_2` master form at the operator level**.

The central construction is:

\[
\boxed{
\mathscr G_\sigma
=
\exp(\mathcal L_y)
\left(
\bar g+\sigma H+c_2
\right)
+O(\varepsilon^3),
\qquad \sigma=\pm1,
}
\]

where

- `bar g` is the common reference metric on the source patch;
- `y^A` is the local FP/York section coordinate;
- `H` is the horizontal/physical perturbation on the selected section;
- `c_2` is the **common** second-order normal correction, with no independent homogeneous TT component.

The section coordinate is fixed by

\[
\boxed{
\chi_A\!\left(e^{-\mathcal L_y}\widehat g\right)=0,
}
\]

with the nonlinear York--CMC functions already constructed.  The common correction is localized by the local normal equation

\[
\boxed{
A_N c_2+J_2(H,H)=0,
\qquad
J_2:=\frac12 P_{\mathrm{Ran}A}\,F_{gg}^{(2)}[H,H],
}
\]

or, eliminating any homogeneous tangent ambiguity explicitly, by

\[
\boxed{
c_2=A_N^\dagger u,
\qquad
A_NA_N^\dagger u+J_2(H,H)=0.
}
\]

All inverse operators appear only after auxiliary elimination.  At fixed `O_2` the unreduced system is finite-jet local on the source patch.

The readout formula has the correct grading automatically.  Expanding,

\[
\boxed{
\mathscr G_\sigma
=
\bar g
+\mathcal L_y\bar g
+\sigma H
+c_2
+\sigma\mathcal L_yH
+\frac12\mathcal L_y^2\bar g
+O(\varepsilon^3).
}
\]

Thus:

- pure vertical/gauge terms are **common/even**;
- the physical linear tangent is **odd**;
- the forced `2PM` correction `c_2` is **common/even**;
- the mixed `yH` term has the sign required by equivariant lifting rather than representing a new horizontal datum.

At the common point,

\[
\boxed{
D\mathscr G_+[H]=+H,
\qquad
D\mathscr G_-[H]=-H,
\qquad
D\mathscr G_\pm[R\xi]=R\xi.
}
\]

Status: `PROVED_HERE`.

A second result removes an ambiguity that had previously been packaged into an abstract descriptor pull-over.  Given a source time function `tau` and a **single source evolution vector** `t^A` satisfying `t^A tau_A=1`, every readout metric determines its own lapse and shift algebraically:

\[
\boxed{
Y_\sigma:=\mathscr G_\sigma^{AB}\tau_A\tau_B<0,
\qquad
N_\sigma=(-Y_\sigma)^{-1/2},
}
\]

\[
\boxed{
n_{\sigma A}=-N_\sigma\tau_A,
\qquad
\beta_\sigma^A
=t^A+N_\sigma^2\mathscr G_\sigma^{AB}\tau_B.
}
\]

Then

\[
\boxed{t^A=N_\sigma n_\sigma^A+\beta_\sigma^A}
\]

for **both** sheets.  Hence the two own-sheet matter sectors do not require two independent deformation descriptors.  Their lapse/shift pairs are two decompositions of the **same** source evolution direction in two induced metrics.

Status: `PROVED_HERE` exactly at the kinematic level.

This identifies the geometric meaning of the previously derived `Phi_sigma` descriptor map.

The corresponding gauge-fixed local source action skeleton through `O_2` is

\[
\boxed{
\begin{aligned}
S_{O_2}={}&S_H[e,\omega]
+S_m^+[\mathscr G_+,\psi_+]
+S_m^-[\mathscr G_-,\psi_-]\\
&+S_{FP}[\widehat g,y,\lambda]
+S_{2PM}[H,u,\mu]
+S_{graph/comp},
\end{aligned}
}
\]

where `S_graph/comp` denotes the already-proved zero-DOF readout-graph and optional torsion-compatibility auxiliaries.

This is **not yet** a component-complete all-order 4D action.  The remaining missing datum is now very specific: the explicit Cartan/Holst component realization of the operator `A_N` and source `J_2` away from the fixed benchmark, and the coefficient-by-coefficient `3+1` comparison with the canonical `C_loc` already known to close through `O_2`.

Therefore:

\[
\boxed{
\texttt{P0 is no longer “find a 4D architecture”; it is “match the explicit normal }A_N,J_2\texttt{ coefficients.”}
}
\]

---

## 1. Source--target fields

Let

\[
X:\mathcal S\to\mathcal M
\]

be the zero-DOF source--target embedding sector already constructed.

Pull back the one parent gravitational metric/coframe to the source:

\[
\boxed{\widehat g:=X^*g.}
\]

Status: definition / previous embedding `PROVED_HERE`.

Choose a regular local reference section with metric

\[
\boxed{\bar g.}
\]

No global background structure is asserted; this is a local perturbative chart/section datum.

Status: local gauge-patch choice.

---

## 2. Section coordinate and horizontal representative

Let `y^A=O(epsilon)` be the local parent-Diff section coordinate.  Define the sectioned metric

\[
\boxed{
g_H
:=e^{-\mathcal L_y}\widehat g
}
\]

as a formal Lie series through the perturbative order retained.

At `O_2`,

\[
\boxed{
g_H
=\widehat g
-\mathcal L_y\widehat g
+\frac12\mathcal L_y^2\bar g
+O(\varepsilon^3).
}
\]

Status: `PROVED_HERE` / Taylor expansion of the pullback.

Define

\[
\boxed{H:=g_H-\bar g.}
\]

The York--CMC section equation is

\[
\boxed{\chi_A(g_H;\tau)=0.}
\]

On the regular nonzero-mode patch it determines `y` uniquely modulo the fixed boundary/zero-mode prescription.

Status: previous `PROVED_HERE` locally.

---

## 3. Local 4-form for the FP/York section equation

Let `vol_S` be any nonvanishing source 4-form on the local patch constructed from the common source-foliated geometry.  Introduce multiplier fields `lambda^A` in the dual section representation and define

\[
\boxed{
S_{FP}
=\int_{\mathcal S}
\lambda^A\chi_A(g_H;\tau)\,\mathrm{vol}_S.
}
\]

Status: `CONJECTURE` as a convenient gauge-fixed 4D representative; its local constraint content/rank is previous `PROVED_HERE` on the regular patch.

Changing the nonzero density multiplying `chi_A` changes only an invertible local rescaling of the multiplier equation and not the section surface.

Status: `PROVED_HERE`.

---

## 4. Second-order common correction

The reduced readout embedding has the local Taylor form

\[
\boxed{
\mathcal E_\sigma(H)
=\bar g+\sigma H+\frac12\mathcal B_2(H,H)+O(\varepsilon^3).
}
\]

Status: previous perturbative readout expansion.

Define

\[
\boxed{c_2:=\frac12\mathcal B_2(H,H).}
\]

Only the normal/forced component is relevant to the no-new-DOF construction.  The previous second-fundamental-form equation gives

\[
\boxed{
A_N c_2
=-\frac12P_{\mathrm{Ran}A}F_{gg}^{(2)}[H,H].
}
\]

Status: previous `PROVED_HERE` in the regular perturbative constraint geometry.

Define

\[
\boxed{J_2(H,H)
:=\frac12P_{\mathrm{Ran}A}F_{gg}^{(2)}[H,H].}
\]

Then

\[
\boxed{A_Nc_2+J_2=0.}
\]

---

## 5. Eliminating homogeneous TT ambiguity locally

A direct equation for `c_2` may leave a kernel corresponding to tangent/horizontal directions unless the normal subspace is imposed separately.

A local way to encode the normal character is to introduce a constraint-covector auxiliary `u` and set

\[
\boxed{c_2=A_N^\dagger u.}
\]

Then `u` obeys

\[
\boxed{
\mathcal L_Nu+J_2=0,
\qquad
\mathcal L_N:=A_NA_N^\dagger.
}
\]

On a regular gauge-fixed patch where `A_N` is an isomorphism between the chosen normal and constraint ranges, `mathcal L_N` is elliptic/invertible with the same fixed boundary prescription.

Status: `PROVED_HERE` as a local operator factorization under the stated normal-isomorphism assumption.

The unique solution is

\[
\boxed{u=-\mathcal L_N^{-1}J_2,}
\]

hence

\[
\boxed{c_2=-A_N^\dagger\mathcal L_N^{-1}J_2.}
\]

No TT homogeneous datum is present because `c_2` is restricted to `Ran A_N^dagger`.

Status: `PROVED_HERE` on the regular patch.

---

## 6. Local 4-form for the common correction

Introduce a dual multiplier `mu` and define schematically

\[
\boxed{
S_{2PM}
=\int_{\mathcal S}
\mu\cdot\left(\mathcal L_Nu+J_2(H,H)\right)
\,\mathrm{vol}_S.
}
\]

Status: our local auxiliary construction / `CONJECTURE` as the final covariant coefficient realization, `PROVED_HERE` as an operator-level localization.

At the time-symmetric reference patch `mathcal L_N` contains only spatial elliptic derivatives in the declared canonical representative, so `u,mu` add no propagating pair after the corresponding primary/secondary constraints are imposed.

Status: previous/local `PROVED_HERE` through the tested order.

---

## 7. Physical readouts before lifting

On the selected section define

\[
\boxed{
g^{red}_\sigma
=\bar g+\sigma H+c_2.
}
\]

Status: definition through `O_2`.

The common `c_2` is even under the sheet deck and the physical `H` is odd:

\[
\boxed{
H\mapsto-H,
\qquad
c_2(H,H)\mapsto c_2(H,H).
}
\]

Status: `PROVED_HERE`.

---

## 8. Equivariant lift back off the section

Define

\[
\boxed{
\mathscr G_\sigma
:=e^{\mathcal L_y}g^{red}_\sigma
+O(\varepsilon^3).
}
\]

This is the required full-FP equivariant extension through second order.

Status: `PROVED_HERE` as a perturbative local gauge lift.

Expanding,

\[
\begin{aligned}
\mathscr G_\sigma
={}&\bar g
+\mathcal L_y\bar g
+\sigma H
+c_2\\
&+\sigma\mathcal L_yH
+\frac12\mathcal L_y^2\bar g
+O(\varepsilon^3).
\end{aligned}
\]

Status: `PROVED_HERE`.

No term `L_y c_2` occurs before `O_3` because `c_2=O(epsilon^2)`.

---

## 9. Linear grading check

At the fixed point `H=0,y=0`, a horizontal physical variation `delta H` gives

\[
\boxed{
D\mathscr G_\sigma[\delta H]
=\sigma\delta H.
}
\]

Thus

\[
\boxed{
D\mathscr G_-|_{phys}
=-D\mathscr G_+|_{phys}.
}
\]

Status: `PROVED_HERE`.

A vertical variation `delta y=xi` gives

\[
\boxed{
D\mathscr G_\sigma[\xi]
=\mathcal L_\xi\bar g
}
\]

for both signs.

Therefore

\[
\boxed{
D\mathscr G_-|_{vert}
=D\mathscr G_+|_{vert}.
}
\]

Status: `PROVED_HERE`.

This is exactly the gauge-even / physical-odd split that no direct finite-jet metric-only operator could realize without the local section auxiliary.

---

## 10. Second-order parity check

The `O_2` terms split as

\[
\boxed{
\text{common/even: }c_2+\frac12\mathcal L_y^2\bar g,
}
\]

and

\[
\boxed{
\text{sheet-odd: }\sigma\mathcal L_yH.
}
\]

The latter is not a new physical common/relative mode; it is the finite gauge transport of the physical odd tangent.

Status: `PROVED_HERE`.

Thus the common `2PM` correction and the gauge-lift correction are cleanly separated.

---

## 11. Exact geometric lapse/shift theorem from one source evolution

Let

\[
\tau_A:=\partial_A\tau
\]

and choose one source evolution vector `t^A` satisfying

\[
\boxed{t^A\tau_A=1.}
\]

For each readout metric `mathscr G_sigma` define

\[
\boxed{
Y_\sigma
:=\mathscr G_\sigma^{AB}\tau_A\tau_B.
}
\]

Assume the common-time condition

\[
\boxed{Y_\sigma<0.}
\]

for both sheets.

Define

\[
\boxed{N_\sigma:=(-Y_\sigma)^{-1/2}.}
\]

Then

\[
\boxed{n_{\sigma A}:=-N_\sigma\tau_A}
\]

has unit norm

\[
\mathscr G_\sigma^{AB}n_{\sigma A}n_{\sigma B}=-1.
\]

Status: `PROVED_HERE`.

Raise the index:

\[
\boxed{n_\sigma^A=-N_\sigma\mathscr G_\sigma^{AB}\tau_B.}
\]

Define

\[
\boxed{
\beta_\sigma^A
:=t^A-N_\sigma n_\sigma^A
=t^A+N_\sigma^2\mathscr G_\sigma^{AB}\tau_B.
}
\]

Then

\[
\tau_A\beta_\sigma^A
=1+N_\sigma^2Y_\sigma=0.
\]

Therefore `beta_sigma` is tangent to the source slice and

\[
\boxed{
t^A=N_\sigma n_\sigma^A+\beta_\sigma^A.}
\]

Status: `PROVED_HERE` exactly.

---

## 12. Consequence: no independent sheet descriptors

The pairs

\[
(N_+,\beta_+),
\qquad
(N_-,\beta_-)
\]

are both determined by

\[
\boxed{(t^A,\tau,\mathscr G_+,\mathscr G_-).}
\]

There is only one source evolution vector `t^A`.

Therefore the two matter Hamiltonians may have different own-sheet lapse/shift coefficients without introducing two independent HDA descriptors.

Status: `PROVED_HERE` kinematically.

This gives a geometric realization of the previously abstract pull-over

\[
\boxed{\Phi_\sigma:(N,\beta)\mapsto(N_\sigma,\beta_\sigma).}
\]

The map is induced by the two readout metrics and the same source deformation, rather than added as a second gauge algebra.

---

## 13. First variation of the sheet lapse

Let `delta g_sigma` be a readout variation at fixed `tau`.  Since

\[
Y_\sigma=g_\sigma^{AB}\tau_A\tau_B,
\]

\[
\boxed{
\delta Y_\sigma
=-g_\sigma^{AC}g_\sigma^{BD}
\delta g_{\sigma CD}\tau_A\tau_B.
}
\]

Therefore

\[
\boxed{
\delta N_\sigma
=\frac12(-Y_\sigma)^{-3/2}\delta Y_\sigma.
}
\]

Status: `PROVED_HERE`.

This is the exact geometric source of the state-dependent lapse reaction previously denoted `ell_1,ell_2,...`.

---

## 14. First variation of the sheet shift

Using

\[
\beta_\sigma^A=t^A+N_\sigma^2g_\sigma^{AB}\tau_B,
\]

one gets

\[
\boxed{
\delta\beta_\sigma^A
=2N_\sigma\delta N_\sigma\,g_\sigma^{AB}\tau_B
+N_\sigma^2\delta g_\sigma^{AB}\tau_B.
}
\]

Status: `PROVED_HERE`.

For a tilted source clock `tau=t+T(x)` this contains spatial terms proportional to gradients of `T`; these are the geometric origin of the normal-to-spatial descriptor reaction already found from the HDA/FP expansion.

Status: `PROVED_HERE` at first variation; detailed coefficient comparison with the previous `d_1^{ij}` convention is `OPEN` pending a common index/sign convention pass.

---

## 15. Own-sheet KG 3+1 decomposition

Given the exact sheet lapse/shift above, each KG action decomposes as

\[
\boxed{
S_{KG,\sigma}
=\int d\tau d^3x
\left[
\Pi_\sigma\dot\phi_\sigma
-N_\sigma\mathcal H_\sigma(q_\sigma)
-\beta_\sigma^i\mathcal H_{i\sigma}
\right].
}
\]

Status: `KNOWN_THEOREM`.

Since `N_sigma,beta_sigma` are induced by the same source evolution `t`, this is compatible with the one-descriptor architecture.

Status: `PROVED_HERE` kinematically.

---

## 16. Operator-explicit local source action through `O_2`

Collect the pieces:

\[
\boxed{
\begin{aligned}
S_{O_2}={}&S_H[e,\omega]
+\sum_{\sigma=\pm}S_{KG,\sigma}[\mathscr G_\sigma,\phi_\sigma]\\
&+\int\lambda^A\chi_A(e^{-\mathcal L_y}\widehat g;\tau)\,\mathrm{vol}_S\\
&+\int\mu\cdot\bigl(\mathcal L_Nu+J_2(H,H)\bigr)\,\mathrm{vol}_S\\
&+S_{graph/comp}.
\end{aligned}
}
\]

with

\[
\boxed{
\mathscr G_\sigma
=e^{\mathcal L_y}\left(
\bar g+\sigma H+A_N^\dagger u
\right)+O(\varepsilon^3).
}
\]

Status: `CONJECTURE` as the final coefficient-complete 4D action; `PROVED_HERE` as an operator-explicit local realization of every already-known reduced ingredient through `O_2`.

No inverse FP or normal operator is present before eliminating `y,u`.

---

## 17. Elimination reproduces the reduced readout

The `lambda` equation gives

\[
\chi_A(g_H)=0,
\]

hence

\[
y=y_*(\widehat g)
\]

on the regular patch.

The `mu` equation gives

\[
\mathcal L_Nu=-J_2,
\]

hence

\[
\boxed{u=-\mathcal L_N^{-1}J_2.}
\]

Therefore

\[
\boxed{
c_2=-A_N^\dagger\mathcal L_N^{-1}J_2.}
\]

Substitution into `mathscr G_sigma` gives exactly the reduced elliptic/pseudodifferential physical readout with its forced common second-order normal correction.

Status: `PROVED_HERE` relative to the previously defined `A_N,J_2` second-fundamental-form data.

---

## 18. Chain-rule source

Use the readout multiplier master theorem from the previous pass.  Once the graph constraints impose

\[
g_\sigma=\mathscr G_\sigma[z,y,u,X],
\]

variation of the one parent state gives

\[
\boxed{
E_H
+(D\mathscr G_+)^\dagger T_+
+(D\mathscr G_-)^\dagger T_-
=0
}
\]

after zero-DOF auxiliary elimination.

Status: previous/current `PROVED_HERE`.

At the fixed point,

\[
D\mathscr G_+|_{phys}=+I,
\qquad
D\mathscr G_-|_{phys}=-I,
\]

so the linear physical source is

\[
\boxed{T_+-T_-.}
\]

Status: `PROVED_HERE` for the completion.

---

## 19. Why the present action is genuinely local before reduction

At fixed `O_2`:

- `exp(L_y)` is truncated to a finite Lie polynomial;
- `chi_A` is a finite-order local York--CMC differential operator;
- `A_N`, `A_N^dagger`, and `J_2` are local differential jets of the parent constraint/readout geometry;
- `u,y` are independent auxiliary fields;
- no `M^{-1}`, `A_N^{-1}` or `Delta^{-1}` is written in the action.

Therefore

\[
\boxed{S_{O_2}\text{ is finite-jet local at the operator level before auxiliary elimination}.}
\]

Status: `PROVED_HERE` under the declared local operator realization.

The reduced nonlocality appears only after solving elliptic second-class equations.

---

## 20. What is still not explicit enough

The symbols

\[
A_N,
\qquad
J_2(H,H)
\]

are not arbitrary.  They have already been geometrically defined, and benchmark components have been calculated, but the complete Cartan/Holst tensor coefficients for a generic source-rich perturbation have not yet been written in one common convention.

Therefore this pass does **not** claim the final all-component `O_2` 4-form.

The remaining exact task is:

\[
\boxed{
\text{expand }A_N\text{ and }J_2\text{ in the same Holst/York source variables and compare the resulting }C_2\text{ coefficient-by-coefficient}.}
\]

Status: `OPEN`.

---

## 21. New falsifier

Once the component forms of `A_N,J_2` are inserted, perform the `3+1` Legendre--Dirac reduction.

The construction fails if any of the following occurs:

1. `A_NA_N^dagger` loses ellipticity on the declared weak regular nonzero-mode patch;
2. `u` gains an independent homogeneous TT component;
3. the geometrically induced `(N_sigma,beta_sigma)` disagrees with the already-required full-FP/HDA descriptor map by a **horizontal** term;
4. elimination produces a `C_2` different from the canonical `O_2` scalar already proved first-class;
5. a new horizontal symplectic pair survives.

A vertical/gauge difference in item 3 is not a failure.

---

## 22. Status ledger for this pass

### `PROVED_HERE`

1. The operator-explicit `O_2` readout `G_sigma=e^{L_y}(bar g+sigma H+c_2)` has common/even gauge directions, odd physical linear tangent and common/even forced `2PM` correction.
2. Its explicit expansion is `bar g+L_y bar g+sigma H+c_2+sigma L_yH+1/2 L_y^2bar g+O_3`.
3. The normal common correction can be localized without TT homogeneous data by `c_2=A_N^dagger u`, `(A_NA_N^dagger)u+J_2=0` on the regular normal-isomorphism patch.
4. At fixed `O_2` all inverse operators occur only after auxiliary elimination.
5. A single source evolution vector and each readout metric determine exact sheet lapse/shift pairs by `N_sigma=(-g_sigma^{-1}(d tau,d tau))^-1/2` and `beta_sigma=t-N_sigma n_sigma`.
6. Hence distinct sheet lapse/shift coefficients do not imply two independent HDA descriptors.
7. First variations of these exact formulas generate the state-dependent lapse and shift reactions used in the full-FP descriptor expansion.
8. Auxiliary elimination reproduces the existing reduced elliptic/common `O_2` readout, relative to the previously defined normal operator/source data.
9. The graph-master variation then yields the adjoint chain-rule source and its linear `T_+-T_-` limit.

### `KNOWN_THEOREM`

1. ADM decomposition of a Lorentzian metric relative to a regular time function and evolution vector.
2. Lie-series expansion of finite diffeomorphism pullback.
3. Standard KG `3+1` decomposition in an induced metric.

### `REFUTED`

1. Two different own-sheet lapse/shift pairs necessarily require `Diff_+ x Diff_-` or two independent deformation descriptors.
2. The second-order common normal correction must be introduced as an independent TT-capable tensor field; it can instead be restricted to `Ran A_N^dagger` and solved elliptically.

### `CONJECTURE`

1. The displayed operator-explicit skeleton can be completed into a single all-component source--target Cartan/Holst 4-form with the same local rank and exact canonical `O_2` reduction.

### `OPEN`

1. Full component expression of `A_N` and `J_2` in one Holst/York convention.
2. Coefficient-by-coefficient equality of the resulting `C_2` with the already-proved canonical local scalar.
3. Exact comparison of the geometric descriptor variation with the previous `ell_1,d_1,phi_2` convention beyond first kinematics.
4. All-order/local-global extension and QFT remain downstream.
