# BMS soft/corner grading extension: standard BMS PASS

**Date:** 2026-09-04

## Executive result

The previous zero-mode/corner analysis proved that the published JSG Poincare grading

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}
\]

is compatible with the standard Poincare moment-map algebra only on a **symplectic** charge block.

This note tests whether that grading can extend from Poincare to the standard four-dimensional BMS algebra without contradiction.

For the standard BMS semidirect product

\[
\boxed{\mathrm{BMS}_4=\mathrm{Lorentz}\ltimes\mathrm{Supertranslations},}
\]

assign

\[
\boxed{\epsilon_Y=+1}
\]

to Lorentz/superrotation generators `Y`, and

\[
\boxed{\epsilon_f=-1}
\]

to all supertranslation generators `f`.

With a symplectic sheet action

\[
\boxed{\sigma=+1,}
\]

the parity law

\[
\epsilon_C=\sigma\epsilon_A\epsilon_B
\]

is satisfied by every standard BMS bracket:

\[
[Y_1,Y_2]\sim Y,
\]

\[
[Y,f]\sim f,
\]

\[
[f_1,f_2]=0.
\]

Therefore:

\[
\boxed{
\texttt{PASS: the JSG Poincare grading extends algebraically to the standard BMS soft/corner algebra as }Y\texttt{ even},\ f\texttt{ odd on a symplectic corner block.}
}
\]

At the local Darboux level, if `Q_f` is a supertranslation charge and `C_f` a conjugate memory/frame variable with

\[
\Omega_{soft}=\int dQ_f\wedge dC_f,
\]

then symplecticity and `Q_f` odd force

\[
\boxed{C_f\mapsto-C_f.}
\]

Thus soft memory and soft translation charge are naturally odd together.

This is compatible with the sector-graded architecture:

\[
\boxed{
\text{proper gauge even}
\oplus
\text{hard bulk anti-symplectic}
\oplus
\text{soft/corner symplectic with }(Q_f,C_f)\text{ both odd}.
}
\]

No extra bulk graviton is introduced.

The result applies to the **standard** BMS algebra. Extended/local superrotation algebras with field-dependent cocycles or nontrivial central extensions require a separate audit.

---

## 1. Standard BMS algebra

Let `Y^A` denote a Lorentz conformal Killing vector on the celestial sphere and `f` a supertranslation function.

The standard BMS brackets are schematically

\[
\boxed{[(Y_1,f_1),(Y_2,f_2)]
=([Y_1,Y_2],\ Y_1\cdot f_2-Y_2\cdot f_1)}
\]

with the usual conformal-weight term in the Lorentz action on `f`.

Equivalently,

\[
\boxed{[Y_1,Y_2]\sim Y,}
\]

\[
\boxed{[Y,f]\sim f,}
\]

\[
\boxed{[f_1,f_2]=0.}
\]

Status: `KNOWN_THEOREM` for the standard BMS4 algebra.

The `l=0,1` harmonics of `f` reproduce ordinary translations.

Status: `KNOWN_THEOREM`.

Hence extending the JSG translation parity to all supertranslations means

\[
\boxed{f\text{ odd}.}
\]

Status: candidate grading.

---

## 2. Symplectic-sign parity rule

For a sheet map with

\[
\mathfrak J^*\Omega=\sigma\Omega,
\qquad
\sigma=\pm1,
\]

and charge functions with

\[
\mathfrak J^*Q_A=\epsilon_AQ_A,
\]

Poisson-algebra preservation implies

\[
\boxed{\epsilon_C=\sigma\epsilon_A\epsilon_B}
\]

for every nonzero structure coefficient in

\[
\{Q_A,Q_B\}=f_{AB}{}^CQ_C.
\]

Status: prior `PROVED_HERE`.

For the JSG Poincare block, the Lorentz bracket already forced

\[
\boxed{\sigma=+1.}
\]

Status: prior `PROVED_HERE`.

---

## 3. Extend the grading to all supertranslations

Assign

\[
\boxed{\epsilon_Y=+1,}
\]

\[
\boxed{\epsilon_f=-1.}
\]

Status: candidate.

### Lorentz-Lorentz bracket

Since

\[
[Y_1,Y_2]\sim Y,
\]

the parity rule gives

\[
\epsilon_Y
=\sigma\epsilon_Y^2
=(+1)(+1)(+1)
=+1.
\]

Status: `PROVED_HERE`.

### Lorentz-supertranslation bracket

Since

\[
[Y,f]\sim f,
\]

one gets

\[
\epsilon_f
=\sigma\epsilon_Y\epsilon_f
=(+1)(+1)(-1)
=-1.
\]

Status: `PROVED_HERE`.

### Supertranslation-supertranslation bracket

Since

\[
[f_1,f_2]=0,
\]

there is no parity constraint.

Status: `PROVED_HERE`.

Therefore the grading closes on the complete standard BMS algebra.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 4. Standard-BMS extension theorem

Under the assumptions:

1. standard BMS4 semidirect-product algebra;
2. same structure constants/functions before and after the sheet map;
3. the Poincare subgroup carries the published JSG parity `P odd / J even`;
4. the corner sheet action is symplectic;

there exists a consistent algebraic extension to all supertranslations:

\[
\boxed{
Y\mapsto+Y,
\qquad
f\mapsto-f.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus:

\[
\boxed{
\texttt{PASS: no standard-BMS algebraic obstruction arises from extending the JSG grading to the soft translation sector.}
}
\]

---

## 5. Soft charge and memory canonical pair

On a local reduced soft/corner chart, write schematically

\[
\boxed{\Omega_{soft}=\int dQ_f\wedge dC_f.}
\]

Here `Q_f` is the supertranslation moment map/charge and `C_f` is a conjugate soft frame or memory coordinate.

Status: local Darboux model; `KNOWN_THEOREM` that a nondegenerate symplectic soft sector admits such local coordinates.

The grading requires

\[
\boxed{Q_f\mapsto-Q_f.}
\]

Status: `PROVED_HERE` from the supertranslation parity.

Let

\[
C_f\mapsto\epsilon_C C_f.
\]

Then

\[
dQ_f\wedge dC_f
\mapsto
(-1)\epsilon_C\,dQ_f\wedge dC_f.
\]

Because the corner map is symplectic,

\[
(-1)\epsilon_C=+1.
\]

Therefore

\[
\boxed{\epsilon_C=-1.}
\]

and

\[
\boxed{C_f\mapsto-C_f.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Hence the soft charge and its conjugate memory/frame coordinate have the **same odd parity** on the symplectic corner block.

---

## 6. Why this does not contradict the hard anti-symplectic block

For a hard radiative canonical pair

\[
(Q_h,P_h),
\]

the anti-symplectic sheet action requires opposite canonical parities, e.g.

\[
\boxed{Q_h\mapsto-Q_h,
\qquad
P_h\mapsto+P_h.}
\]

Status: prior `PROVED_HERE`.

For the soft/corner pair

\[
(Q_f,C_f),
\]

the symplectic action instead gives

\[
\boxed{Q_f\mapsto-Q_f,
\qquad
C_f\mapsto-C_f.}
\]

Status: `PROVED_HERE`.

Thus hard and soft odd variables need not have the same canonical partner parity because they belong to blocks with different symplectic sign.

Status: `PROVED_HERE`.

This is exactly why a uniform global anti-symplectic sign is impossible but a graded/fibered construction can remain consistent.

---

## 7. Memory interpretation

In asymptotically flat gravity, ordinary displacement memory is encoded in the change of the asymptotic shear/soft variable between early and late cuts.

Status: `KNOWN_THEOREM`.

If the relevant soft shear/memory coordinate is represented locally by `C_f`, the grading above predicts

\[
\boxed{\Delta C_f\mapsto-\Delta C_f.}
\]

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

until the precise normalization and identification of `C_f` with the chosen Wald-Zoupas/BMS soft coordinate are fixed.

The parity is nevertheless the unique local symplectic assignment once `Q_f` is identified as odd.

Status: `PROVED_HERE` conditionally on the canonical identification.

---

## 8. Poincare restriction reproduces the JSG benchmark

Restrict `f` to its `l=0,1` harmonics.

Then `Q_f` becomes the four-momentum charges

\[
P^\mu.
\]

The grading gives

\[
\boxed{P^\mu\mapsto-P^\mu,}
\]

while Lorentz generators remain even.

Status: `SOURCE_JANUS` for the Poincare/JSG grading and `PROVED_HERE` that the BMS extension restricts correctly.

Thus the standard-BMS extension is compatible with the published JSG subgroup.

---

## 9. Edge-pair interpretation

If the soft coordinate `C_f` is promoted to a genuine boundary-frame/edge variable, the pair

\[
(Q_f,C_f)
\]

is a real boundary symplectic pair.

Status: `KNOWN_THEOREM` in extended phase-space formulations.

It is not a second bulk spin-2 propagating pair.

Status: `PROVED_HERE` as a distinction.

Therefore the existence of a nondegenerate soft pair does not by itself violate the one-bulk-graviton architecture.

What would be problematic is if the same soft pair were forced simultaneously to obey the hard anti-symplectic partner parity and the corner symplectic parity without a block decomposition.

Status: `OPEN` global gluing issue.

---

## 10. Extended/superrotation caveat

The result above uses the standard BMS semidirect-product algebra.

Generalized/extended BMS constructions can involve:

- local conformal superrotations;
- singular generators;
- field-dependent brackets;
- nontrivial cocycles or boundary extensions;
- flux-dependent charge algebras.

Status: `KNOWN_THEOREM` / literature caveat.

In such cases the simple parity relation

\[
\epsilon_C=\sigma\epsilon_A\epsilon_B
\]

must be modified if the algebra contains a nontrivial central/cocycle term whose own parity is not trivial.

Status: `PROVED_HERE` as an algebraic observation.

Therefore:

\[
\boxed{
\texttt{OPEN: full extended-BMS/Wald-Zoupas grading audit.}
}
\]

No claim is made here beyond standard BMS.

---

## 11. Current sector-graded architecture

The minimal tested asymptotic decomposition is now

\[
\boxed{
\mathcal P_{red}
\sim
\mathcal P_{hard}
\times
\mathcal P_{soft/corner}
\times
\mathcal B_{charges/backgrounds}
}
\]

locally on a regular stratum.

Status: `CONJECTURE` globally; local block logic `PROVED_HERE`.

The sheet action has tested signs

\[
\boxed{
J_{hard}^*\Omega_{hard}=-\Omega_{hard},
}
\]

\[
\boxed{
J_{soft}^*\Omega_{soft}=+\Omega_{soft}.
}
\]

Status: hard prior `PROVED_HERE`; soft standard-BMS sign `PROVED_HERE` from the charge algebra.

And parities

\[
\boxed{
P^\mu,Q_f,C_f\ \text{odd},
}
\]

\[
\boxed{
J^{\mu\nu},Y\ \text{even}.
}
\]

Status: P/J `SOURCE_JANUS`; BMS extension `PROVED_HERE`.

---

## 12. Result

The standard BMS algebra does **not** produce the hoped-for contradiction against the graded Born-Janus reduced geometry.

Instead it supports the sector split:

\[
\boxed{
\text{hard anti-symplectic fibre}
\oplus
\text{soft/corner symplectic fibre}.
}
\]

Therefore:

\[
\boxed{
\texttt{PASS: standard BMS soft/corner grading can extend the published JSG Poincare grading without adding a bulk graviton or violating the standard BMS algebra.}
}
\]

The next falsification target is the **gluing/flux problem**: determine whether the hard-news symplectic flux and the soft memory pair can be split globally without a mixed term that forces incompatible symplectic signs.