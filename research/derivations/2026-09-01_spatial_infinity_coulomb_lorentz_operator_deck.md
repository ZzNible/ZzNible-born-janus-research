# Spatial infinity Coulomb/Lorentz operator deck

**Date:** 2026-09-01

## Purpose

The hard Moller branch and the null-infinity Wald-Zoupas flux analysis leave one global classical question: can the Janus/JSG grading

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}
\]

be realized at spatial infinity without imposing an inconsistent uniform sign on all asymptotic fields?

This note tests that question in the Ashtekar-Hansen / Prabhu-Shehzad spatial-infinity framework. The answer is positive but only with an **operator-valued parity grading** on the subleading Lorentz field `beta_ab`:

- the electric/Coulomb field changes sign between the two Janus sheets;
- the sourced reflection-even part of `beta_ab` must remain even between sheets;
- the homogeneous reflection-odd, Lorentz-charge-carrying part of `beta_ab` changes sign;
- these signs produce `P` odd and `J` even at the spatial-infinity charge level.

A naive rule in which the full `beta_ab` is odd is generically incompatible with the nonlinear spatial-infinity Einstein equation.

This is a result for the Born-Janus completion candidate. It is not `SOURCE_JANUS`, except for the target JSG charge grading itself.

---

## 1. Primary GR input and domain

We work in the 4D asymptotically-flat Ashtekar-Hansen class used in:

- K. Prabhu, *Conservation of asymptotic charges from past to future null infinity: Supermomentum in general relativity*, JHEP 03 (2019) 148, arXiv:1902.08200.
- K. Prabhu and I. Shehzad, *Conservation of asymptotic charges from past to future null infinity: Lorentz charges in general relativity*, JHEP 08 (2022) 029, arXiv:2110.04900.

The space of spatial directions at `i^0` is the timelike unit hyperboloid `H` with metric `h_ab`, derivative `D_a`, and reflection

\[
\boxed{\Upsilon:(\tau,\Omega)\mapsto(-\tau,-\Omega).}
\]

**Status:** `KNOWN_THEOREM` / standard Ashtekar-Hansen construction in the cited papers.

We impose the same restricted conformal/Ashtekar-Hansen gauge used for the Lorentz matching calculation, including `K_ab=0`, the leading magnetic field `B_ab=0`, the stated null-regularity assumptions, and existence of the subleading field `beta_ab`.

**Status:** setup / scope assumption.

The reflection is an isometry of `H`. In the conventions of Prabhu-Shehzad it preserves the three-dimensional hyperboloid volume form while reversing the oriented two-sphere cross-section factor in the combination entering the charge:

\[
\boxed{\Upsilon^\circ(\epsilon_2u^a)=-\epsilon_2u^a.}
\]

**Status:** `KNOWN_THEOREM` in the conventions of the cited spatial-infinity charge construction.

This sign is important: there is no hidden three-volume orientation sign available to repair a wrong parity in the field equation.

---

## 2. Electric Weyl field and translations

In the gauge above the electric Weyl field is represented by a scalar potential `E` as

\[
\boxed{
E_{ab}=-\frac14(D_aD_bE+h_{ab}E).
}
\]

**Status:** `KNOWN_THEOREM` (Prabhu-Shehzad, Eq. 2.17 in the cited conventions).

For the null-regular class, the electric field is reflection-even; logarithmic-translation freedom can be fixed so that the scalar potential is reflection-even as well:

\[
\boxed{\Upsilon^*E=E,\qquad \Upsilon^*E_{ab}=E_{ab}.}
\]

**Status:** `KNOWN_THEOREM` under the stated null-regular/gauge assumptions.

A Spi translation `f` satisfies

\[
\boxed{D_aD_bf+h_{ab}f=0}
\]

and determines a direction-independent translation vector at `i^0`. The corresponding supermomentum is

\[
\boxed{
Q[f;S]=\int_S\epsilon_2\,E_{ab}u^aD^bf
}
\]

up to the fixed normalization conventions of the cited paper.

**Status:** `KNOWN_THEOREM` (Prabhu 2019, Eqs. 3.15--3.20).

For a fixed direction-independent translation vector, the translation function is reflection-odd:

\[
\boxed{\Upsilon^*f=-f.}
\]

**Status:** `KNOWN_THEOREM`; it follows explicitly from the `l=0,1` translation solutions in Prabhu 2019.

---

## 3. Cross-sheet electric deck and `P` odd

Let `H_+` and `H_-` be the two spatial-infinity hyperboloids, and let the cross-sheet base reflection be

\[
\Upsilon:H_+\to H_-.
\]

For any minus field, pull it back to `H_+` before comparing it to the plus field.

The minimal Coulomb/electric Janus rule is

\[
\boxed{\Upsilon^*E_-=-E_+,}
\qquad
\boxed{\Upsilon^*E_{ab,-}=-E_{ab,+}.}
\]

**Status:** `CONJECTURE` as a choice of the Born-Janus asymptotic deck; the consequences below are derived exactly from it.

This rule is compatible with the linear homogeneous electric equations because `E_ab` depends linearly on `E`.

**Status:** `PROVED_HERE`.

For the same parent translation vector `v^a`, use the corresponding reflected translation functions

\[
\boxed{\Upsilon^*f_-=-f_+.}
\]

Together with

\[
\Upsilon^*(\epsilon_{2,-}u_-^a)=-\epsilon_{2,+}u_+^a,
\]

and

\[
\Upsilon^*E_{ab,-}=-E_{ab,+},
\]

the translation charge contains three minus signs. Hence

\[
\boxed{Q_-[f_-;S_-]=-Q_+[f_+;S_+].}
\]

**Status:** `PROVED_HERE` under the stated cross-sheet electric rule and Ashtekar-Hansen conventions.

Therefore the ADM four-momentum obeys

\[
\boxed{P^-_a=-P^+_a.}
\]

**Status:** `PROVED_HERE` under the same assumptions.

This exactly realizes the translational part of the Janus Symplectic Group coadjoint grading.

**Status:** `SOURCE_JANUS` for the target grading; compatibility with the Ashtekar-Hansen charge is `PROVED_HERE`.

---

## 4. Nonlinear Lorentz field equation

In the same Ashtekar-Hansen gauge, the subleading tensor `beta_ab` satisfies

\[
\boxed{D^b\beta_{ab}=0,}
\]

and

\[
\boxed{
(D^2-2)\beta_{ab}
=-\epsilon_{cd(a}E^c{}_{b)}D^dE.
}
\]

**Status:** `KNOWN_THEOREM` (Prabhu-Shehzad 2022, Eqs. 2.19a,b).

Write

\[
\boxed{L:=D^2-2,}
\qquad
\boxed{S_{ab}[E]:=-\epsilon_{cd(a}E^c{}_{b)}D^dE.}
\]

The source is quadratic in the electric field/potential.

**Status:** `PROVED_HERE` by inspection of the `KNOWN_THEOREM` equation.

Because the reflection is an isometry, preserves the hyperboloid three-volume form in these conventions, and `E,E_ab` are reflection-even inside each null-regular sheet,

\[
\boxed{\Upsilon^*S[E]=+S[E].}
\]

**Status:** `PROVED_HERE`.

Thus the nonlinear source lies in the reflection-even tensor sector.

---

## 5. No-go for a uniformly odd full `beta_ab`

A tempting Janus extension would be

\[
\boxed{\Upsilon^*\beta_-=-\beta_+.}
\]

Under the electric sign rule

\[
\Upsilon^*E_-=-E_+,
\]

the quadratic source does **not** change sign:

\[
\boxed{S[-E]=S[E].}
\]

But the left-hand side of the beta equation would change sign:

\[
\boxed{L(-\beta)=-L\beta.}
\]

Therefore, whenever

\[
S[E]\neq0,
\]

the transformed equation would require simultaneously

\[
-L\beta=S[E]
\]

and

\[
L\beta=S[E],
\]

which is impossible unless the source vanishes.

Hence the completion rule

\[
\boxed{\text{full }\beta_{ab}\text{ uniformly odd between sheets}}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

for generic nonzero quadratic electric source in the stated Ashtekar-Hansen class.

**Status:** `REFUTED`.

This is a field-equation no-go, not merely a charge-convention mismatch.

---

## 6. Reflection decomposition solves the obstruction

Let `R^*` denote the intrinsic reflection pullback acting on tensors on one hyperboloid. Define

\[
\boxed{
\Pi_{ev}=\frac12(I+R^*),
\qquad
\Pi_{odd}=\frac12(I-R^*),
}
\]

and

\[
\boxed{\beta=\beta^{ev}+\beta^{odd}.}
\]

Since `L` and the divergence operator commute with the reflection isometry, while the source is even, projection of the Einstein equation gives

\[
\boxed{L\beta^{ev}=S[E],}
\]

\[
\boxed{L\beta^{odd}=0,}
\]

with the corresponding projected divergence conditions.

**Status:** `PROVED_HERE` from the `KNOWN_THEOREM` field equation and reflection parity.

The important structural separation is therefore

\[
\boxed{
\text{sourced nonlinear }\beta\text{ block}:\ \mathrm{even},
\qquad
\text{homogeneous Lorentz-charge block}:\ \mathrm{odd}.
}
\]

**Status:** `PROVED_HERE` under the stated spatial-infinity assumptions.

Prabhu-Shehzad's Lorentz matching analysis indeed restricts the charge-relevant finite/null-regular part of `beta_ab` to reflection-odd solutions, which then satisfy the homogeneous equation

\[
\boxed{(D^2-2)\beta_{ab}=0.}
\]

**Status:** `KNOWN_THEOREM` in the matching sector of the cited paper.

The even sourced component should not be silently identified with the charge-carrying odd component.

---

## 7. Minimal operator-valued cross-sheet grading

The nonlinear equation dictates the minimal repaired cross-sheet rule:

\[
\boxed{
\Upsilon^*\beta_-^{ev}=+\beta_+^{ev},
}
\]

\[
\boxed{
\Upsilon^*\beta_-^{odd}=-\beta_+^{odd}.
}
\]

**Status:** `PROVED_HERE` as the minimal parity rule preserving the split field equations under the electric deck `E_-=-E_+`.

Equivalently, on the beta fiber,

\[
\boxed{
\Gamma_\beta=\Pi_{ev}-\Pi_{odd}=R^*.
}
\]

The cross-sheet deck is therefore **operator-valued**, not a scalar sign.

**Status:** `PROVED_HERE`.

This is the spatial-infinity analogue of the project's earlier hard/gauge and hard/soft grading splits: nonlinear forced/common data and homogeneous physical charge data need not carry the same parity.

**Status:** `PROVED_HERE` as a structural comparison; no claim is made that the variables are identical across those decompositions.

The rule is involutive because

\[
\Pi_{ev}\Pi_{odd}=0,
\qquad
\Pi_{ev}+\Pi_{odd}=I,
\qquad
\Gamma_\beta^2=I.
\]

**Status:** `PROVED_HERE`.

---

## 8. Spatial-infinity Lorentz charge and `J` even

In Ashtekar-Hansen gauge, the Lorentz charge on a cross-section `S` is

\[
\boxed{
Q[X;S]
=-\frac1{8\pi}
\int_S\epsilon_2\,u^a\beta_{ab}\,{}^\star X^b.
}
\]

**Status:** `KNOWN_THEOREM` (Prabhu-Shehzad 2022, Eq. 5.5).

The Lorentz Killing field `X^a` and its hyperboloid Hodge dual `{}^star X^a` are reflection-even in the conventions used for matching:

\[
\boxed{R^*X=X,\qquad R^*({}^\star X)={}^\star X.}
\]

**Status:** `KNOWN_THEOREM`.

Because

\[
R^*(\epsilon_2u^a)=-\epsilon_2u^a,
\]

the Lorentz charge receives only the reflection-odd part of `beta_ab` in the matched/null-regular sector.

**Status:** `KNOWN_THEOREM` / direct consequence used in Prabhu-Shehzad's charge-matching argument.

Under the repaired cross-sheet deck,

\[
\Upsilon^*\beta_-^{odd}=-\beta_+^{odd},
\]

while the measure-normal factor also contributes a minus sign and `{}^star X` is even. Therefore

\[
\boxed{Q_-[X_-;S_-]=+Q_+[X_+;S_+].}
\]

**Status:** `PROVED_HERE`.

Thus the spatial-infinity Lorentz block obeys

\[
\boxed{J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]

**Status:** `PROVED_HERE` under the stated Ashtekar-Hansen/null-regular assumptions and the electric/operator-valued deck.

Combining with the translation result gives

\[
\boxed{
P_-^\mu=-P_+^\mu,
\qquad
J_-^{\mu\nu}=+J_+^{\mu\nu}.
}
\]

**Status:** `PROVED_HERE` for compatibility at the spatial-infinity charge level; the grading itself is `SOURCE_JANUS`.

---

## 9. Kerr benchmark at charge level

Prabhu-Shehzad state that the continuity/null-boundary condition used for the Lorentz matching is satisfied by the Kerr-Newman family, and their appendix analyzes the reflection-odd `beta_ab` sector carrying the Lorentz charges.

**Status:** `KNOWN_THEOREM` / primary-source benchmark.

Therefore, within the stationary asymptotic charge block, the repaired deck gives

\[
\boxed{M\mapsto-M,\qquad J\mapsto+J.}
\]

**Status:** `PROVED_HERE` at the asymptotic charge level.

Writing `J=Ma`, this implies

\[
\boxed{(M,a)\mapsto(-M,-a).}
\]

**Status:** `PROVED_HERE` at the same charge/parameter bookkeeping level.

This is the same JSG-compatible Kerr grading found in earlier project benchmarks.

It does **not** prove that the full exact Kerr metric is globally mapped by the nonlinear Moller readout.

**Status:** `CONJECTURE` for the global exact stationary deck realization.

---

## 10. Correction: raw supertranslation scalar signs are convention-dependent

An earlier project note distinguished the PT-conjugated parameter rule

\[
\alpha f=-\mathcal A^*f
\]

from the standard diagonal scattering identification partly by comparing the raw sign of the scalar supertranslation parameter.

Prabhu's spatial-infinity analysis shows that, depending on the orientation and pullback conventions used to compare `I^-` and `I^+`, the totally-fluxless/antipodal matching can itself be written with a minus antipodal relation. The same physical matching is often written without that explicit minus after a different identification convention.

**Status:** `KNOWN_THEOREM` / convention fact in the primary matching literature.

Therefore the blanket diagnostic

\[
\boxed{\text{“raw scalar sign alone distinguishes PT/deck matching from diagonal BMS matching”}}
\]

is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `REFUTED` as a convention-independent criterion.

The invariant distinction must be made at the level of the oriented generator, its action on the fields, and the associated charges/fluxes.

**Status:** `PROVED_HERE` as the corrected methodological statement.

This correction does not alter the earlier hard/soft BMS-equivariance calculation itself; it only removes an over-strong interpretation of a coordinate sign.

---

## 11. Relation to the null-infinity WZ corner result

The preceding Wald-Zoupas pass found that, after splitting the null shear into a soft base and hard relative shear, the only full Lorentz-flux parity defect is a soft-hard term that integrates to a corner coboundary. A half-corner dressing restores strict Lorentz flux parity on each fixed soft leaf.

**Status:** prior `PROVED_HERE`.

The present spatial-infinity result has the same architecture:

\[
\boxed{
\text{base/Coulomb nonlinear sourced data}
+\text{homogeneous charge-carrying fiber data}
}
\]

with different parity assignments fixed by the field equations rather than imposed uniformly.

**Status:** `PROVED_HERE` as a structural compatibility statement.

Together the two calculations support the candidate asymptotic geometry

\[
\boxed{
\text{soft/Coulomb base}
\longleftarrow
\text{hard/Lorentz charge fibers}
}
\]

with affine moment-map/corner transition terms and an operator-valued Janus deck.

**Status:** `CONJECTURE` as the global nonlinear fibration; the local parity ingredients are `PROVED_HERE`.

---

## 12. What this does not solve

The result is deliberately narrow.

1. It does not prove existence of a global nonlinear Moller deck through `i^0`; only the asymptotic field equations and charge map have been tested.
2. It does not prove that every reflection-even sourced `beta` solution has the same null-regularity properties as the reflection-odd charge sector. The field-equation covariance is exact, but global regularity/existence of all components remains separate.
3. It does not repair the earlier no-go for one uniformly symplectic/anti-symplectic map on a nondegenerate hard+soft canonical BMS phase space.
4. It does not yet identify the WZ half-corner charge dressing with the complete Ashtekar-Hansen/CWY moment-map transition through the cylinder `C`.
5. It does not prove the exact stationary Kerr metric readout.

**Status:** `PROVED_HERE` as scope limitations.

---

## 13. Main result

Within the stated Ashtekar-Hansen/null-regular class, the spatial-infinity Einstein equations do **not** permit a scalar-sign Janus rule for all Lorentz data. They instead select the operator-valued deck

\[
\boxed{
E_-\sim-E_+,
\qquad
\beta_-^{ev}\sim+\beta_+^{ev},
\qquad
\beta_-^{odd}\sim-\beta_+^{odd}.
}
\]

This preserves the nonlinear beta equation and yields

\[
\boxed{
P_-^\mu=-P_+^\mu,
\qquad
J_-^{\mu\nu}=+J_+^{\mu\nu}.
}
\]

**Status:** `PROVED_HERE` under the explicit asymptotic assumptions and the cross-sheet electric sign choice.

The strongest new falsification is:

\[
\boxed{
\text{uniformly odd full }\beta_{ab}\text{ with }E_-=-E_+
}
\]

is `REFUTED` whenever the quadratic electric source is nonzero.

The strongest positive result is that the **minimal repair is not a new field or a second graviton**. It is a parity decomposition already present in the standard spatial-infinity Einstein equations.

**Status:** `PROVED_HERE`.