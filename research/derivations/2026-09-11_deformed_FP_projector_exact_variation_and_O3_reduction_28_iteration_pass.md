# Deformed FP projector exact variation and further `O_3` reduction — 28-iteration pass

**Date:** 2026-09-11

## Executive result

The preceding audit corrected the cubic P0: the genuinely new physical slice jet `f_3` is a homogeneous reference cocycle once its exact full-FP/descriptor companion is included.  Therefore the remaining `O_3` problem is the **forced lower-jet projectability block**.

This pass derives exact variation formulas for the deformed FP projector and removes another large apparent source of complexity.

Fix one gauge condition map `chi` and let the gauge anchor of the deformed parent constraints be

\[
R_\epsilon=R_0+\epsilon R_1+\epsilon^2R_2+O(\epsilon^3),
\]

with no hidden factorials.  Set

\[
M_\epsilon=D\chi\,R_\epsilon,
\qquad
Q_\epsilon=M_\epsilon^{-1}D\chi,
\qquad
H_\epsilon=I-R_\epsilon Q_\epsilon.
\]

Then

\[
Q_1=-M_0^{-1}(D\chi R_1)Q_0,
\]

\[
Q_2=M_0^{-1}(D\chi R_1)M_0^{-1}(D\chi R_1)Q_0
-M_0^{-1}(D\chi R_2)Q_0,
\]

and the horizontal projector coefficients collapse to

\[
\boxed{H_1=-H_0R_1Q_0,}
\]

\[
\boxed{
H_2=-H_0R_2Q_0
+H_0R_1M_0^{-1}D\chi R_1Q_0.
}
\]

More strongly, for **every** tangent `h` to the fixed gauge slice,

\[
D\chi\,h=0,
\]

one has exactly, for all epsilon for which the FP inverse exists,

\[
\boxed{Q_\epsilon h=0,\qquad H_\epsilon h=h.}
\]

Therefore

\[
\boxed{\partial_\epsilon^nH_\epsilon\,h=0\quad\forall n\ge1.}
\]

This is not perturbative.  It means that deformations of the FP inverse/projector **cannot generate an independent horizontal correction when all external field slots are already tangent to the same fixed reference gauge slice**.  The deformed projector contributes only when it acts on off-slice/gauge directions or when the gauge anchor itself is differentiated.

Consequently the remaining `Q_1Q_2P_3` forced `O_3` calculation does **not** require treating `M_1,M_2` as arbitrary tensor operators on the two horizontal `Q` slots.  Their role is confined to the vertical return of the normal gauge velocity and to state-dependent descriptor/anchor terms.

This removes the naive candidate terms

\[
(DH_1)[Q_1]Q_2,
\qquad
H_1Q_a,
\qquad
H_2Q_a
\]

for fixed-slice horizontal external `Q_a`: they vanish identically in the precise sense documented below.

The corrected P0 is now narrower:

\[
\boxed{
\text{compute only the lower-jet variation of the gauge anchor/descriptor along the normal }P_3\text{ direction, plus the already-fixed matter/gravity lower-jet products.}
}
\]

The `O_3` problem is therefore a **second variation of the gauge anchor / descriptor morphism**, not a generic second variation of the FP projector on physical directions.

---

## Iteration 1 — Fix the exact FP data

Use a fixed gauge-condition map

\[
\chi:\mathcal P\to\mathcal G^*
\]

and a one-parameter family of regular gauge anchors

\[
R_\epsilon:\mathcal G\to T\mathcal P.
\]

Define

\[
M_\epsilon=D\chi R_\epsilon.
\]

Assume `M_epsilon` invertible on the same nonzero-mode/boundary-controlled patch.

**Status:** setup / regularity assumption.

---

## Iteration 2 — Exact normalized gauge coordinate differential

Define

\[
\boxed{Q_\epsilon=M_\epsilon^{-1}D\chi.}
\]

Then

\[
\boxed{Q_\epsilon R_\epsilon=I.}
\]

**Status:** `PROVED_HERE` by definition.

---

## Iteration 3 — Exact horizontal projector

Define

\[
\boxed{H_\epsilon=I-R_\epsilon Q_\epsilon.}
\]

Then

\[
H_\epsilon^2=H_\epsilon,
\qquad
H_\epsilon R_\epsilon=0,
\qquad
Q_\epsilon H_\epsilon=0.
\]

**Status:** `PROVED_HERE` from `Q_epsilon R_epsilon=I`.

---

## Iteration 4 — Expand the anchor

Write

\[
R_\epsilon=R_0+\epsilon R_1+\epsilon^2R_2+O(\epsilon^3).
\]

Because `chi` is held fixed,

\[
\boxed{M_1=D\chi R_1,\qquad M_2=D\chi R_2.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 5 — Expand the inverse FP matrix

Let `G_0=M_0^{-1}`.  Standard inverse expansion gives

\[
M_\epsilon^{-1}
=G_0-\epsilon G_0M_1G_0
+\epsilon^2(G_0M_1G_0M_1G_0-G_0M_2G_0)+O(\epsilon^3).
\]

**Status:** `PROVED_HERE`.

---

## Iteration 6 — First variation of `Q`

Multiplying by `Dchi`,

\[
\boxed{Q_1=-G_0M_1Q_0=-G_0D\chi R_1Q_0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 7 — Second variation of `Q`

Likewise,

\[
\boxed{
Q_2=G_0D\chi R_1G_0D\chi R_1Q_0-G_0D\chi R_2Q_0.
}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 8 — First variation of the horizontal projector

From

\[
H_\epsilon=I-R_\epsilon Q_\epsilon
\]

one has

\[
H_1=-R_1Q_0-R_0Q_1.
\]

Substituting `Q_1`,

\[
H_1=-R_1Q_0+R_0G_0D\chi R_1Q_0.
\]

Since

\[
H_0=I-R_0G_0D\chi,
\]

\[
\boxed{H_1=-H_0R_1Q_0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Second variation of the horizontal projector

The coefficient is

\[
H_2=-R_2Q_0-R_1Q_1-R_0Q_2.
\]

Substitute Iterations 6–7 and group the terms:

\[
\boxed{
H_2=-H_0R_2Q_0
+H_0R_1G_0D\chi R_1Q_0.
}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 10 — Every displayed correction has a rightmost `Q_0`

Both

\[
H_1
\]

and

\[
H_2
\]

factor through `Q_0` on their input.

Therefore for every reference-horizontal tangent `h` with `Q_0h=0`,

\[
\boxed{H_1h=0,\qquad H_2h=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 11 — Stronger exact theorem on the fixed slice tangent

Let `h` satisfy

\[
D\chi h=0.
\]

Then directly from the exact definition,

\[
Q_\epsilon h=M_\epsilon^{-1}D\chi h=0.
\]

Hence

\[
\boxed{H_\epsilon h=h}
\]

for every regular `epsilon`.

**Status:** `PROVED_HERE` exact.

---

## Iteration 12 — All epsilon derivatives vanish on fixed-slice tangents

Differentiate the exact identity of Iteration 11:

\[
\boxed{\partial_\epsilon^nH_\epsilon h=0\qquad(n\ge1).}
\]

**Status:** `PROVED_HERE`.

This extends Iteration 10 to all orders.

---

## Iteration 13 — Interpretation

Changing the constraint anchor changes which off-slice directions are regarded as vertical, but it does not change the fact that the fixed gauge slice tangent space is

\[
\ker D\chi.
\]

The normalized projector is the identity on that kernel for every deformed anchor.

**Status:** `PROVED_HERE` geometric interpretation.

---

## Iteration 14 — Consequence for the two physical `Q` slots

The corrected cubic benchmark uses two physical configuration tangents `Q_1,Q_2` chosen tangent to the normalized reference slice.

Therefore

\[
\boxed{H_\epsilon Q_a=Q_a\qquad(a=1,2)}
\]

exactly.

No `M_1` or `M_2` insertion can appear merely by varying the projector acting on these slots.

**Status:** `PROVED_HERE`.

---

## Iteration 15 — Eliminate a naive family of forced terms

Terms schematically of the form

\[
H_1Q_a,
\qquad H_2Q_a
\]

vanish.

Likewise, if `Q_a` is held as a fixed tangent vector in the affine reference chart,

\[
\partial_\epsilon(H_\epsilon Q_a)=0,
\]

so no derivative of `H_epsilon` acting on that fixed horizontal slot survives.

**Status:** `PROVED_HERE`.

---

## Iteration 16 — What still survives: the normal gauge velocity is not horizontal

The momentum slot `P_3` enters the `Q^2P` benchmark through the parent normal gauge velocity

\[
R_\epsilon[N]
\]

or its spatial-metric component.

This vector is vertical, not in `ker Dchi`.

Hence the exact identity is instead

\[
\boxed{H_\epsilon R_\epsilon[N]=0.}
\]

**Status:** `PROVED_HERE`.

The nontrivial perturbative information is in how `R_epsilon[N]` itself varies.

---

## Iteration 17 — First derivative of the vertical identity

Differentiate

\[
H_\epsilon R_\epsilon[N]=0
\]

once:

\[
H_1R_0[N]+H_0R_1[N]=0.
\]

Thus

\[
\boxed{H_1R_0[N]=-H_0R_1[N].}
\]

**Status:** `PROVED_HERE`.

This is the precise first-order vertical-return identity.

---

## Iteration 18 — Second derivative of the vertical identity

At second coefficient order,

\[
H_2R_0[N]+H_1R_1[N]+H_0R_2[N]=0
\]

with the no-hidden-factorial convention used throughout this note.

Therefore

\[
\boxed{H_2R_0[N]=-H_1R_1[N]-H_0R_2[N].}
\]

**Status:** `PROVED_HERE`.

The apparent second variation of the projector on the reference gauge vector is fixed entirely by the lower anchor variations.

---

## Iteration 19 — The FP inverse is not an independent fitting function

Equations for `Q_1,Q_2,H_1,H_2` show that once `R_1,R_2` and the fixed gauge map `chi` are known, all deformed FP inverse/projector coefficients are determined.

Therefore `M_1,M_2` must not be counted as independent `O_3` repair functions.

**Status:** `PROVED_HERE`.

---

## Iteration 20 — Identify `R_1,R_2`

For the parent constraint deformation

\[
C_\epsilon=C_0+\epsilon C_1+\epsilon^2C_2+\cdots,
\]

the anchor coefficients are the Hamiltonian vector fields

\[
\boxed{R_1[u]=X_{C_1[u]},\qquad R_2[u]=X_{C_2[u]}}
\]

modulo the already-fixed field-dependent descriptor basis convention.

**Status:** `PROVED_HERE` as Hamiltonian definition of the gauge anchor.

---

## Iteration 21 — `O_1` and `O_2` data therefore determine the needed FP deformation

`C_1` is explicit in the repo, and `C_2` has already passed the local reference-leaf test in the declared class.

Thus, in principle, all `R_1,R_2` terms required by Iterations 17–20 are lower-order data, not new `O_3` unknowns.

**Status:** `PROVED_HERE` bookkeeping consequence.

Coefficient-complete evaluation remains `OPEN`.

---

## Iteration 22 — Fixed physical slice removes projector curvature from purely horizontal pairs

For any two fixed tangents `h_1,h_2 in ker Dchi`, the epsilon dependence of the algebraic projector itself cannot generate a bilinear horizontal correction because each `H_epsilon h_a=h_a` exactly.

This does not say the **geometric slice** is flat as a submanifold of phase space; it says the chosen linear tangent vectors remain in the kernel of the fixed gauge differential.

**Status:** `PROVED_HERE` with this scope.

---

## Iteration 23 — Relation to differentiated Ward identities

The old full-FP cancellation of the frozen metric commutator can now be seen algebraically as the combination of

\[
H_\epsilon R_\epsilon=0
\]

and

\[
D\widehat S_m[R_\epsilon]=0.
\]

Differentiating these identities transfers every physical-slice derivative evaluated on a vertical gauge velocity into anchor/source/descriptor derivatives.

**Status:** `PROVED_HERE` as synthesis of previous exact identities.

---

## Iteration 24 — Correct surviving forced structure

After the preceding cancellations, the source-visible forced cubic coefficient can depend on:

1. first/second physical derivatives of lower readout jets `f_1,f_2`;
2. first/second variations of the gauge anchor `R_1,R_2` along the physical directions;
3. induced descriptor-map variations;
4. standard lower-order parent GR/Holst and own-sheet matter Taylor vertices.

It cannot depend on a freely chosen deformation of `H_epsilon` on the two fixed physical `Q` slots.

**Status:** `PROVED_HERE` as reduced bookkeeping.

---

## Iteration 25 — New compact target tensor

Define the horizontal second variation of the deformed anchor at the reference point by

\[
\boxed{
\mathfrak A_2(h_1,h_2;u)
:=H_0\,D^2R_\epsilon[u]|_{0}[h_1,h_2]
+\text{known lower connection-composition terms}.
}
\]

The exact coefficient convention for the second term depends on whether one differentiates the Hamiltonian anchor or its field-dependent descriptor basis; it must be fixed from `C_1,C_2` rather than guessed.

**Status:** `CONJECTURE` notation for the remaining computable tensor, not yet a derived closed formula.

---

## Iteration 26 — Why this is a better P0 than full `R_known`

The previous formulation asked for a large residual containing projector, descriptor and matter pieces simultaneously.

The exact projector identities show that many of these pieces are not independent and cancel before any Fourier analysis.

The genuinely informative object is the horizontal part of the **anchor/descriptor curvature generated by lower-order deformations**.

**Status:** `PROVED_HERE` as consequence of Iterations 11–24.

---

## Iteration 27 — Minimal no-go statement

If the fully determined lower-order anchor/descriptor prolongation produces a compact-support horizontal scalar-bracket remainder that is not Diff/Gauss/vertical and cannot be removed by the already-existing forced `C_{3,forced}`, then the exact reference-leaf one-parent class fails at `O_3`.

Because `f_3` is homogeneous at this order, that failure cannot be repaired by choosing a new cubic spatial readout jet.

**Status:** `PROVED_HERE` conditional no-go criterion.

---

## Iteration 28 — Net reduction

The active cubic problem is now

\[
\boxed{
\text{second horizontal variation of }R_\epsilon/\Phi_\epsilon
\text{ generated by }C_1,C_2
}
\]

rather than

\[
\boxed{\text{generic variation of the FP projector + unknown }B_3.}
\]

This is a genuine reduction in the number of unknown coefficient families.

**Status:** `PROVED_HERE` within the fixed-gauge regular reference-leaf architecture.

---

## Status ledger

### `PROVED_HERE`

- Exact `Q_epsilon,H_epsilon` construction and the displayed first/second variation formulas.
- `H_epsilon h=h` exactly for every tangent `h` satisfying `Dchi h=0`.
- Therefore all epsilon derivatives of `H_epsilon` vanish on fixed physical slice tangents.
- `H_1R_0=-H_0R_1` and `H_2R_0=-H_1R_1-H_0R_2` follow from exact verticality.
- `M_1,M_2,Q_1,Q_2,H_1,H_2` are determined by lower anchor data and fixed gauge conditions, not independent fitting functions.
- The remaining forced `O_3` target is anchor/descriptor variation plus lower readout/GR/matter vertices, not an arbitrary projector correction on physical `Q` slots.

### `CONJECTURE`

- The compact tensor `mathfrak A_2` introduced above is the most efficient final packaging of the surviving source-visible forced coefficient; its exact field-dependent-basis formula remains to be derived.

### `OPEN`

- Explicit coefficient evaluation of `R_1=X_{C_1}` and `R_2=X_{C_2}` on the nonparallel source-rich benchmark.
- The final horizontal forced `O_3` remainder after descriptor/anchor composition.
