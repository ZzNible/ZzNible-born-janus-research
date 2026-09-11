# `O_3` radial homotopy = deformed FP extension — local formal PASS and selector no-go

**Date:** 2026-09-11

## Executive result

The immediately preceding passes corrected the cubic problem twice:

1. the new physical cubic slice jet `f_3` is a homogeneous reference cocycle once its exact full-FP/descriptor companion is included;
2. the deformed FP projector is exactly the identity on the fixed gauge-slice tangent and only reacts on gauge/off-slice directions;
3. the remaining pre-`C_3` quantity was repackaged as a horizontal anchor-curvature `mathfrak K_{3,H}` built from lower data.

This pass makes the next correction.  A nonzero **pre-`C_3`** anchor curvature is not yet a no-go.  In the regular local Abelianized/FP normal form already used in the project, the Maurer--Cartan equation has an explicit forced cubic primitive which vanishes on the physical slice:

\[
\boxed{
C_{3,A}^{forced}(T)
=\int_0^1 ds\;s\,T^B S_{3,BA}(sT),
\qquad
S_3=-[C_1,C_2]_{def}.
}
\]

Because `d_T S_3=0` by Jacobi and the lower-order equations,

\[
\boxed{d_T C_3^{forced}=S_3.}
\]

Therefore the final cubic curvature vanishes after adding this uniquely forced radial-gauge/full-FP connection term, while the physical boundary coefficient remains arbitrary:

\[
\boxed{C_3|_{T=0}=\bar C_3.}
\]

The new physical readout jet `f_3` lives in `bar C_3`; the forced homotopy term vanishes on the physical slice.  Thus local formal HDA closure does not select `f_3`.

The important new identification is geometric.  In Abelianized gauge coordinates `(T^A,P_A;x)`, constraints

\[
C_A=P_A+h_A(T,x)
\]

define a Hamiltonian Ehresmann connection on the bundle of physical phase spaces over the FP gauge coordinates `T^A`.  Its flatness equation is exactly

\[
\boxed{d_T h-\frac12[h,h]_{phys}=0}
\]

(up to the fixed sign convention).  The radial Poincare homotopy is therefore not an arbitrary clock counterterm: it is the canonical perturbative flat-connection extension of prescribed slice data.  The `T^A` are precisely the local normalized FP/gauge coordinates.  The forced `C_3` term above is the order-three coefficient of the deformed full-FP parallel transport.

Hence, in the **regular local formal Abelianized/FP normal form**, the current one-parent gauge-connection problem has a cubic PASS without tuning the physical cubic readout:

\[
\boxed{
\texttt{PROVED_HERE: local formal gauge-connection }O_3\texttt{ PASS.}
}
\]

This is **not** yet a coefficient-complete ADM/Holst field-theory PASS and not an exact 4D action.  Transforming the radial normal form back to the infinite-dimensional ADM/HDA system while preserving the declared `Psi^0`/elliptic class, fixed spatial-Diff representative, boundary prescription, and a healthy Legendre--Dirac structure remains open.  The full field-theory all-order statement is therefore still `CONJECTURE`.

A second major consequence is methodological:

\[
\boxed{
\texttt{REFUTED in the regular local formal class: local HDA closure by itself selects higher physical readout jets.}
}
\]

The local gauge algebra can be repaired off-slice while preserving arbitrary physical slice jets.  Predictivity must come from extra conditions: an actual 4D Cartan/Holst realization, symplectic/Legendre rank, source-law matching, parent-metric anchoring, hard Moller/Weyl data, zero/boundary modes, or global BMS/corner consistency.

---

## Iteration 1 — Use the local Abelianized normal form already admitted in the project

On a regular first-class patch introduce canonical coordinates

\[
(T^A,P_A;x^a),
\]

where `x^a` denotes all reduced physical canonical variables and

\[
\boxed{C_A^{(0)}=P_A.}
\]

**Status:** `KNOWN_THEOREM` in finite-dimensional regular coisotropic normal form; formal local model for the field-theory FP patch used throughout the project.

---

## Iteration 2 — General deformed connection form

Write

\[
\boxed{C_A=P_A+h_A(T,x;\epsilon)}
\]

with

\[
h_A=\epsilon h_A^{(1)}+\epsilon^2h_A^{(2)}+\epsilon^3h_A^{(3)}+\cdots.
\]

The physical Poisson bracket on `x` is denoted `{ , }_phys`.

**Status:** definition.

---

## Iteration 3 — Strong closure is Hamiltonian connection flatness

Using `{T^A,P_B}=delta^A_B`,

\[
\{C_A,C_B\}
=-\partial_Ah_B+\partial_Bh_A+\{h_A,h_B\}_{phys}.
\]

Hence strong Abelian closure is

\[
\boxed{
\partial_Ah_B-\partial_Bh_A
=\{h_A,h_B\}_{phys}.
}
\]

**Status:** previous/current `PROVED_HERE` by direct canonical calculation.

---

## Iteration 4 — Maurer--Cartan notation

Treat `h=h_A dT^A` as a Hamiltonian-valued one-form on the gauge-coordinate space.  Then

\[
\boxed{
d_T h=\frac12[h,h]_{phys}}
\]

in the convention of Iteration 3.

**Status:** `PROVED_HERE` rewriting.

---

## Iteration 5 — First-order equation

At `O(epsilon)`,

\[
\boxed{d_T h^{(1)}=0.}
\]

A prescribed physical-slice coefficient

\[
\bar h^{(1)}(x)=h^{(1)}(0,x)
\]

may therefore be extended `T`-independently.

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Second-order source

At `O(epsilon^2)`,

\[
\boxed{
d_T h^{(2)}=S_2,}
\]

where componentwise

\[
S_{2,AB}=\{h_A^{(1)},h_B^{(1)}\}_{phys}.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 7 — Jacobi/Bianchi closes `S_2`

Since `d_T h^(1)=0`, Hamiltonian Jacobi gives

\[
\boxed{d_T S_2=0.}
\]

**Status:** `PROVED_HERE` / standard Maurer--Cartan Bianchi identity.

---

## Iteration 8 — Radial Poincare homotopy

For a two-form `S`, define

\[
\boxed{
(KS)_A(T)
=\int_0^1 ds\;s\,T^B S_{BA}(sT).
}
\]

For closed positive-degree forms on a star-shaped gauge-coordinate patch,

\[
\boxed{d_TKS=S.}
\]

**Status:** `KNOWN_THEOREM` / Poincare homotopy formula.

---

## Iteration 9 — Forced second-order extension preserves arbitrary slice data

Thus

\[
\boxed{
h_A^{(2)}(T,x)=\bar h_A^{(2)}(x)+(KS_2)_A(T,x)}
\]

solves the order-two equation and

\[
(KS_2)|_{T=0}=0.
\]

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 10 — This is precisely the old unrestricted surjectivity theorem

The project had already proved that arbitrary physical-slice jets admit formal local extensions in this normal form.  The significance here is not the algebraic existence itself, but its identification below with the deformed full-FP connection rather than an arbitrary fitting term.

**Status:** previous theorem + current scope clarification.

---

## Iteration 11 — Cubic source

At `O(epsilon^3)`,

\[
\boxed{d_T h^{(3)}=S_3,}
\]

with

\[
\boxed{
S_3=-[C_1,C_2]_{def}
}
\]

in the repository deformation convention.

Equivalently, in the Abelianized component convention it is the antisymmetrized cross bracket of `h^(1)` and `h^(2)`.

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 12 — `S_3` is closed

The lower equations and graded Jacobi imply

\[
\boxed{d_T S_3=0.}
\]

**Status:** previous `PROVED_HERE`.

This is the coefficient-level Bianchi identity.

---

## Iteration 13 — Explicit forced cubic primitive

Apply the same radial homotopy:

\[
\boxed{
h_{A,forced}^{(3)}(T,x)
=\int_0^1 ds\;s\,T^B S_{3,BA}(sT,x).}
\]

Then

\[
\boxed{d_T h_{forced}^{(3)}=S_3.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 14 — The forced primitive vanishes on the physical slice

At `T=0`,

\[
\boxed{h_{forced}^{(3)}(0,x)=0.}
\]

Therefore the general radial-gauge solution can be written

\[
\boxed{
h^{(3)}=\bar h^{(3)}+h_{forced}^{(3)}}
\]

with arbitrary prescribed slice coefficient `bar h^(3)`.

**Status:** `PROVED_HERE`.

---

## Iteration 15 — Identification with the corrected `C_3` split

The preceding full-FP audit introduced

\[
C_3=C_{3,new}+C_{3,forced}.
\]

In the Abelianized normal form,

\[
\boxed{C_{3,new}=\bar h^{(3)},}
\]

while

\[
\boxed{C_{3,forced}=KS_3.}
\]

Hence

\[
\delta_0C_{3,new}=0,
\qquad
\delta_0C_{3,forced}=S_3.
\]

**Status:** `PROVED_HERE`.

This is the explicit missing formula from the preceding pass.

---

## Iteration 16 — The cubic readout jet is boundary data for the gauge connection

The physical readout jet `f_3` enters only through the physical slice value `bar h^(3)` and its own exact descriptor companion.

Since the forced homotopy term vanishes at `T=0`, local flatness imposes no equation on that slice coefficient.

Thus

\[
\boxed{\text{local formal HDA closure does not determine }f_3.}
\]

**Status:** `PROVED_HERE` in the regular Abelianized/FP normal form.

---

## Iteration 17 — Pre-`C_3` anchor curvature is the source, not the final obstruction

If one truncates the connection after `C_2`, the cubic anchor curvature is proportional to the Hamiltonian vector field of the source `-S_3`.

Adding `C_{3,forced}=KS_3` contributes exactly the opposite Maurer--Cartan differential.

Therefore a nonzero pre-extension

\[
H_0\mathfrak K_{3}^{pre}
\]

is not by itself a no-go.

**Status:** `PROVED_HERE`.

---

## Iteration 18 — Correction to the previous falsifier

The previous pass stated that a nonzero lower-data horizontal anchor curvature would be decisive because `f_3` cannot repair it.

The first half remains true: `f_3` cannot repair it.

The second half was too strong: the forced off-slice full-FP connection coefficient `KS_3` can and does repair it in local normal form while leaving `f_3` unchanged.

\[
\boxed{
\texttt{REFUTED: nonzero pre-}C_3\texttt{ horizontal anchor curvature is already a final local no-go.}
}
\]

**Status:** `REFUTED` in the regular local formal class.

---

## Iteration 19 — Hamiltonian Ehresmann interpretation

For each gauge coordinate direction `A`, the physical part of the gauge lift is the Hamiltonian vector field

\[
X_{h_A}.
\]

Thus `h_A dT^A` is a Hamiltonian Ehresmann connection on the local bundle

\[
\mathcal P_{phys}\to\mathcal P\to\mathcal T_{gauge}.
\]

Its curvature is exactly the flatness residual in Iteration 3.

**Status:** `PROVED_HERE` geometric interpretation.

---

## Iteration 20 — Radial homotopy is not an arbitrary counterterm

The Poincare primitive `KS_n` is the standard radial-gauge solution of the connection-flatness equation with prescribed boundary value at `T=0`.

Therefore it is naturally interpreted as the off-slice connection required to parallel-transport the physical slice data along the local gauge coordinates.

**Status:** `PROVED_HERE` in the Abelianized normal form.

It is not a new physical Hamiltonian density on the slice because it vanishes there.

---

## Iteration 21 — Identify `T^A` with normalized FP gauge coordinates

The project uses

\[
Y^A=M^{-1}\chi
\]

with

\[
Y|_S=0,
\qquad
\{Y^A,C_B\}|_S=\delta^A_B.
\]

These are precisely the local normalized gauge coordinates that play the role of `T^A` in the Abelianized/FP normal form.

**Status:** previous/current `PROVED_HERE` locally on the regular patch.

---

## Iteration 22 — Deformed FP projector formulas are the differential shadow of the same connection

The preceding pass proved

\[
Q_\epsilon=M_\epsilon^{-1}D\chi,
\qquad
H_\epsilon=I-R_\epsilon Q_\epsilon,
\]

and

\[
H_\epsilon h=h
\]

for every tangent `h` to the fixed gauge slice.

Thus changing the deformed connection only changes the vertical/off-slice transport and leaves the physical slice value untouched.

This is exactly the geometric content of

\[
h_n=\bar h_n+KS_n.
\]

**Status:** `PROVED_HERE` structural identification.

---

## Iteration 23 — Why the forced term belongs to the strict FP geometric class

The strict class previously allowed off-slice dependence generated by:

- normalized FP coordinates;
- equivariant gauge-leaf extension;
- geometric descriptor pull-over;
- lower already-fixed parent constraint data;

while excluding independent clock-polynomial fitting functions.

The term

\[
KS_3
\]

uses only the normalized gauge coordinate `T=Y` and the lower source `S_3` fixed by `C_1,C_2`.  It has no independent coefficient.

Therefore it belongs to the **phase-space full-FP geometric extension class**, rather than the excluded arbitrary-counterterm class.

**Status:** `PROVED_HERE` at the local gauge-bundle/normal-form level.

---

## Iteration 24 — No new canonical pair

`KS_3` is a function of the existing phase-space variables and normalized gauge coordinates.  It introduces no new momentum or homogeneous Cauchy datum.

Hence the repair does not add a second graviton or another gravitational canonical pair.

**Status:** `PROVED_HERE` in the normal-form construction.

---

## Iteration 25 — Existing exact sectors remain compatible

The project already proved, under their documented assumptions:

- own-sheet KG HDA is exact to all Taylor orders;
- fixed-descriptor cross-sheet reduced brackets vanish in the configuration-only physical-slice class;
- FP-generated momentum dependence is vertical/Noether-trivial;
- the embedding connection obeys exact Maurer--Cartan flatness;
- KG Cartan compatibility auxiliaries eliminate with zero reduced symplectic/scalar contribution;
- the nonlinear York--CMC geometric section family has `P_H delta_tau E=0` on regular compact-support section changes.

These results are consistent with interpreting `KS_3` as the remaining off-slice flat-connection coefficient rather than a new physical interaction.

**Status:** previous `PROVED_HERE`; current compatibility inference `PROVED_HERE`.

---

## Iteration 26 — Local formal `O_3` PASS

Combining Iterations 11–25 gives

\[
\boxed{
\delta_0(C_{3,new}+C_{3,forced})
=-[C_1,C_2]_{def},
}
\]

with

\[
C_{3,forced}|_S=0.
\]

Therefore the regular local Abelianized/FP gauge-connection problem closes at cubic order without constraining the physical cubic slice readout.

\[
\boxed{
\texttt{local formal gauge-connection }O_3\texttt{ PASS}.}
\]

**Status:** `PROVED_HERE` in the explicitly stated normal-form class.

---

## Iteration 27 — This is not yet the coefficient-complete ADM/Holst PASS

The proof uses a local Abelianized/FP normal form and the phase-space gauge-bundle interpretation.  It does not yet exhibit every coefficient after transforming back to the original infinite-dimensional ADM/Holst variables.

In particular it does not by itself prove preservation of:

- the chosen classical `Psi^0`/elliptic symbol class;
- the exact fixed spatial-Diff representative without field-dependent rebasing;
- global boundary/zero-mode prescriptions;
- the coefficient-complete 4D Legendre--Dirac structure.

**Status:** scope control `PROVED_HERE`; those items remain `OPEN`/`CONJECTURE`.

---

## Iteration 28 — All-order formal recursion

At arbitrary order `n`, once orders `<n` solve Maurer--Cartan, the source `S_n` built from lower coefficients is `d_T`-closed by the Bianchi/Jacobi identity.

Therefore

\[
\boxed{
h_n=\bar h_n+KS_n}
\]

solves the next equation and preserves arbitrary slice data.

This is the all-order local formal surjectivity theorem already proved in the project, now interpreted as the recursive full-FP connection construction.

**Status:** `PROVED_HERE` in the finite-dimensional/formal Abelianized normal form.

---

## Iteration 29 — Local HDA is therefore consistency, not nonlinear predictivity

Within that regular formal class, HDA closure can always determine the necessary **off-slice connection coefficients** while leaving the physical slice jets `bar h_n` free.

Thus

\[
\boxed{
\texttt{REFUTED as a local-normal-form strategy: use HDA closure alone to select the nonlinear physical readout.}
}
\]

**Status:** `REFUTED` in the stated class.

This does not make HDA irrelevant: a proposed 4D/canonical realization must still reproduce this flat connection without forbidden extra DOF or derivative pathologies.

---

## Iteration 30 — The real local obstruction moves to geometric realization

The discriminating question is no longer whether an abstract local `C_3` primitive exists.  It is whether the radial/full-FP primitive is the Taylor coefficient of an admissible **actual Born--Janus master construction** with:

- one Cartan/Holst pair;
- two physical readouts;
- two own-sheet matters;
- one parent Diff/Lorentz;
- no extra physical clock/connection pair;
- acceptable pseudodifferential/localized symbol order;
- healthy Legendre--Dirac rank.

**Status:** `PROVED_HERE` as corrected research target; existence remains `CONJECTURE`.

---

## Iteration 31 — Predictivity must come from additional physical structure

Since the local flat connection does not determine `f_3`, nonlinear predictivity must come from independent data such as:

\[
\boxed{
\text{parent-metric anchoring}
+\text{hard Moller/Weyl matching}
+\text{source-law benchmarks}
+\text{global boundary/BMS structure}.
}
\]

The dynamic-soldering factorization already independently proved the same non-predictivity of parity/inverse-soldering alone.

**Status:** `PROVED_HERE` as logical consequence; uniqueness of any physical selector remains `CONJECTURE`.

---

## Iteration 32 — Janus source matching remains an independent hard test

The local gauge-connection PASS does not repair the previously identified mismatch between direct canonical matter substitution and the published Janus dust/radiation source factors.  Exact reference-leaf gauge transport cannot change the reduced physical matter source law by a pure gauge effect.

Therefore source-law matching remains independent of HDA flatness.

**Status:** previous/current `PROVED_HERE` scope statement.

---

# Status ledger

## `PROVED_HERE`

1. In the regular Abelianized/FP normal form, the cubic Maurer--Cartan source has the explicit radial primitive `C_3^forced=KS_3`.
2. `C_3^forced` vanishes on the physical gauge slice and therefore leaves the physical cubic readout jet arbitrary.
3. The corrected split is `C_3=C_3,new+C_3,forced`, with `delta_0 C_3,new=0` and `delta_0 C_3,forced=-[C_1,C_2]_def`.
4. The pre-`C_3` anchor curvature is canceled by the forced off-slice connection coefficient and is not the final obstruction.
5. The radial homotopy is the Hamiltonian-Ehresmann/full-FP flat-connection extension in local normalized gauge coordinates, not an independent physical clock counterterm.
6. The local formal gauge-connection problem therefore passes at `O_3` without selecting `f_3`.
7. The same normal-form recursion extends formally to arbitrary order while preserving arbitrary physical slice jets.

## `REFUTED`

1. A nonzero pre-`C_3` horizontal anchor curvature is already a decisive local no-go in the regular full-FP normal form.
2. Local HDA closure alone selects the non-ultralocal or ultralocal physical cubic readout coefficient in this normal-form class.
3. The forced radial homotopy primitive should be classified as an arbitrary forbidden fitting function; it is fixed by lower data and normalized FP geometry.

## `CONJECTURE`

1. The finite/formal normal-form all-order construction lifts to the actual infinite-dimensional ADM/Holst nonzero-mode field theory with controlled pseudodifferential class and boundary prescription.
2. The corresponding full 4D Cartan/Holst graph/localizer/compatibility action has healthy Legendre--Dirac rank and realizes the same flat connection.
3. Additional anchored hard/source/global conditions select a physically useful nonlinear readout.

## `OPEN`

1. Explicit transformation of `KS_3` back to coefficient-complete ADM/Holst variables and verification of its symbol order.
2. Exact 4D master-action/Legendre realization.
3. Published Janus dust/radiation source-law matching in the one-parent completion.
4. Zero modes, boundaries, Gribov transitions and BMS/Wald--Zoupas matching.
5. QFT/vacuum/unitarity/soft-graviton consistency after the classical construction is genuinely fixed.

---

# Updated immediate target

The next local calculation should no longer ask whether an abstract cubic primitive exists.  It should take

\[
\boxed{
C_3^{forced}=KS_3
}
\]

and push it back through the actual York/full-FP/ADM/Holst chart.  The decisive questions are:

\[
\boxed{
\text{Does it remain in the allowed geometric/pseudodifferential class?}
}
\]

and

\[
\boxed{
\text{Does its 4D localized realization preserve one-pair Legendre--Dirac rank?}
}
\]

Failure of either is a precise no-go.  Passing both would move the principal classical frontier away from local HDA closure and toward physical readout/source/global selection.
