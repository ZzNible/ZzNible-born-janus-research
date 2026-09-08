# Zero-mode Abelian chart: charge pullback equals the homogeneous reference-leaf extension

**Date:** 2026-09-08

## Purpose

The preceding passes reached two apparently competing descriptions of the homogeneous sector:

1. the compact-CMC/volume analysis supplied a regular scalar zero-mode gauge chart on broad cosmological patches;
2. the charge-pullback construction showed that a momentum-dependent readout
   \[
   b=F_{\mathcal E_G(a,p)}(a)
   \]
   can reproduce an open Janus FLRW family with one gravitational pair.

The missing question was whether that momentum dependence is an **ad hoc physical momentum dependence** or exactly the kind of **vertical gauge dependence** already allowed by the reference-leaf construction.

This note proves, in the regular homogeneous one-constraint model, that it is the latter.

> Once the homogeneous scalar constraint is put in a local Abelian/clock chart, the strict isotropic gravitational sector is a single gauge pair `(T,Pi)`.  There is no additional pure-gravity homogeneous reduced pair.  If a conserved Janus matter/energy label is encoded on shell in `Pi`, then the unique reference-leaf extension of a boundary scale-factor readout is precisely a charge-pullback/momentum-dependent function of `(T,Pi)`.

The construction gives a clean finite-amplitude mechanism:

\[
\boxed{
 a_+(T)=A(T,-h),\qquad
 a_-(T)=A(T,+h)
}
\]

on the scalar constraint `Pi=-h(T,I_m)`, with the exact deck implemented by `Pi -> -Pi` together with the appropriate transformation of the matter invariants.

At the common point `Pi=0`, variation of an odd matter charge produces equal-and-opposite metric responses automatically.  Even powers of `Pi` give common nonlinear corrections and odd powers give relative corrections.

This is a genuine structural bridge between the finite-amplitude FLRW problem and the already established local anti-symplectic/reference-leaf architecture.

It still does **not** prove that the full ADM/Holst field theory generates the published Janus cosmology; the remaining issue is whether the strict homogeneous constraint has the required charge dependence and whether the zero-mode construction extends consistently to the local HDA.

---

## 1. Correct homogeneous gravitational normal form

On a regular compact homogeneous scalar-gauge patch, the strictly isotropic gravitational ADM sector has one canonical pair before scalar reduction.

Status: previous `PROVED_HERE`.

Use local Darboux coordinates

\[
\boxed{(T,\Pi),\qquad \{T,\Pi\}=1.}
\]

Status: `KNOWN_THEOREM` / Darboux chart.

There is no independent pure-gravity homogeneous physical pair after imposing and quotienting one regular scalar constraint.

Status: previous `PROVED_HERE` by Dirac counting.

Therefore the homogeneous specialization of the project's full local anti-symplectic lift is simply

\[
\boxed{\mathcal J_0(T,\Pi)=(T,-\Pi).}
\]

Status: `PROVED_HERE` as the zero-mode restriction of the previously constructed lift.

It is anti-symplectic:

\[
\boxed{\mathcal J_0^*(d\Pi\wedge dT)=-d\Pi\wedge dT.}
\]

Status: `PROVED_HERE`.

Thus the homogeneous **gauge coordinate is even** and its conjugate scalar-constraint momentum is **odd**.

Status: `PROVED_HERE`.

---

## 2. Local deparametrized scalar constraint

Include the homogeneous matter variables and their Dirac/integration data collectively as `I_m`.

On a regular scalar patch, after a local canonical/constraint normalization, write

\[
\boxed{
C(T,\Pi;\mathcal I_m)
=\Pi+h(T;\mathcal I_m)\approx0.
}
\]

Status: `KNOWN_THEOREM` locally for a regular single constraint, interpreted as a normal form; strict ADM/Holst representability of a chosen `h` remains separate.

The constraint surface gives

\[
\boxed{\Pi=-h(T;\mathcal I_m).}
\]

Status: `PROVED_HERE`.

The function `h` contains the matter/integration data only through the scalar constraint.  A metric readout may still be a function of the gravitational variables `(T,Pi)` alone.

Status: `PROVED_HERE` as a distinction between the fundamental readout function and its on-shell evaluation.

---

## 3. Universal same-function deck readout

Take one smooth positive scale-factor function

\[
\boxed{A=A(T,\Pi)>0.}
\]

Status: construction.

Define the two physical homogeneous readouts by

\[
\boxed{
a_+(T,\Pi)=A(T,\Pi),
\qquad
a_-(T,\Pi)=A(T,-\Pi).}
\]

Status: construction.

Then exactly

\[
\boxed{a_- = a_+\circ\mathcal J_0,}
\]

and

\[
\boxed{a_+ = a_-\circ\mathcal J_0.}
\]

Status: `PROVED_HERE`.

No second gravitational pair and no explicit matter variable occurs in either readout.

Status: `PROVED_HERE`.

On the scalar constraint surface,

\[
\boxed{
a_+(T;\mathcal I_m)=A(T,-h(T;\mathcal I_m)),}
\]

\[
\boxed{
a_-(T;\mathcal I_m)=A(T,+h(T;\mathcal I_m)).}
\]

Status: `PROVED_HERE`.

Thus two different common-clock metric histories arise from one gravitational gauge pair because the constraint embeds the matter invariants into the odd gravitational momentum.

Status: `PROVED_HERE`.

---

## 4. Linear Janus source sign from the scalar constraint

Let `I` be one matter/global charge coordinate that is odd under the relevant sheet/PT operation, and assume at the common point

\[
\boxed{h(T;0)=0.}
\]

Status: construction assumption.

On shell,

\[
\Pi=-h(T;I).
\]

Therefore

\[
\delta_I\Pi=-h_I\,\delta I.
\]

Status: `PROVED_HERE`.

At `Pi=0`,

\[
\delta_I a_+
=A_\Pi(T,0)\,\delta_I\Pi
=-A_\Pi h_I\delta I,
\]

while

\[
\delta_I a_-
=-A_\Pi(T,0)\,\delta_I\Pi
=+A_\Pi h_I\delta I.
\]

Hence

\[
\boxed{\delta_Ia_-=-\delta_Ia_+.}
\]

Status: `PROVED_HERE`.

This is the homogeneous scalar analogue of the project's chain-rule Janus tangent `Dg_-|phys=-Dg_+|phys`, but here the odd direction is the scalar-constraint momentum rather than an additional homogeneous reduced gravitational coordinate.

Status: `PROVED_HERE`.

---

## 5. Even-common / odd-relative nonlinear hierarchy

Taylor-expand the universal readout in the odd scalar momentum:

\[
\boxed{
A(T,\Pi)
=A_0(T)+A_1(T)\Pi
+\frac12A_2(T)\Pi^2
+\frac16A_3(T)\Pi^3+\cdots.
}
\]

Status: definition.

Then

\[
\boxed{
\frac{a_++a_-}{2}
=A_0+\frac12A_2\Pi^2+\frac1{24}A_4\Pi^4+\cdots,
}
\]

and

\[
\boxed{
\frac{a_+-a_-}{2}
=A_1\Pi+\frac16A_3\Pi^3+\cdots.
}
\]

Status: `PROVED_HERE`.

Thus even powers are common and odd powers are relative, exactly mirroring the established metric embedding language

\[
g_\pm=\mathcal E(\pm X).
\]

Status: `PROVED_HERE` as the homogeneous zero-mode analogue.

No even/common term introduces an additional Cauchy datum because all coefficients are functions of the same constrained pair.

Status: `PROVED_HERE` in this homogeneous construction.

---

## 6. Reference-leaf uniqueness theorem in one gauge dimension

Let `S` be a local gauge slice transverse to the scalar flow, and let `y` denote the parent gauge-flow parameter with `y=0` on `S`.

Let `E` denote any invariant label of the orbit:

\[
\boxed{X_CE=0.}
\]

Status: definition.

Suppose the plus readout along an orbit obeys

\[
\boxed{X_Ca_+=v_+(a_+;E),}
\]

and the desired minus readout obeys

\[
\boxed{X_Ca_-=\sigma v_-(a_-;E).}
\]

Status: target equations / construction.

Fix one boundary value on the slice,

\[
\boxed{a_-|_S=b_S(E).}
\]

Status: boundary prescription.

On every regular patch where `v_+ != 0`, eliminate the gauge parameter and obtain

\[
\boxed{
\frac{da_-}{da_+}
=\sigma\frac{v_-(a_-;E)}{v_+(a_+;E)}.
}
\]

Status: `PROVED_HERE`.

Let `F_E` be the unique local solution with the prescribed boundary value.  Then

\[
\boxed{a_-=F_E(a_+).}
\]

Status: `KNOWN_THEOREM` / Picard--Lindelof plus `PROVED_HERE` application.

Because `E` is constant along each gauge leaf, this function is exactly the unique gauge-leaf extension of the slice boundary data compatible with the target minus evolution.

Status: `PROVED_HERE`.

Therefore the charge-pullback form

\[
\boxed{a_-=F_{E(z)}(a_+(z))}
\]

is **not an arbitrary extra momentum dependence** once the parent flow and boundary data are fixed: it is the characteristic solution of the one-dimensional reference-leaf transport problem.

Status: `PROVED_HERE`.

---

## 7. Identification with the previous `E_G(a,p)` construction

Suppose the scalar constraint reconstructs the conserved family label from the gravitational pair,

\[
\boxed{E=\mathcal E_G(a,p)}
\]

on the regular homogeneous branch.

Status: previous construction / local solvability assumption.

Then the reference-leaf solution of Section 6 becomes

\[
\boxed{
a_-(a,p)=F_{\mathcal E_G(a,p)}(a).}
\]

Status: `PROVED_HERE`.

This is exactly the charge-pullback formula derived in the preceding pass.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: in the regular one-dimensional homogeneous scalar-gauge problem, the charge-pullback readout is precisely a reference-leaf/characteristic extension, not an independent physical momentum ansatz.}
}
\]

The required momentum dependence is vertical/gauge in origin provided `E_G` and `a` are the variables induced by the same scalar reference-leaf chart.

Status: `PROVED_HERE` conditionally on that chart identification.

---

## 8. Source audit: JSG energy versus cosmological generalized energy

The Janus Symplectic Group paper defines

\[
P=(E,\mathbf p)
\]

and explicitly calls `E` the energy component of the stress-energy vector.

Status: `SOURCE_JANUS` (Pigeon--d'Agostini--Zejli--Petit, JSG 2024, Definition 4.3).

Its discrete coadjoint action gives

\[
T:\quad E\mapsto-E,
\]

and for `PT`, both `E` and `\mathbf p` reverse while the angular-momentum variable has the separate grading described in the paper.

Status: `SOURCE_JANUS` (JSG 2024, Corollaries 4.2--4.3).

Separately, the Janus cosmology papers define a **generalized conserved energy** in the dust regime,

\[
\boxed{
E_{\rm cos}
=\rho_+c_+^2a^3+\rho_-c_-^2b^3
=\mathrm{const},
}
\]

and the analogous radiation quantity with fourth powers.

Status: `SOURCE_JANUS` (2021 radiative-era paper; 2025 variable-constants paper).

The cosmology sources also describe the two folds as PT-related and explicitly associate the negative sector with negative energies.

Status: `SOURCE_JANUS`.

However the papers audited here do **not** explicitly prove that the FLRW integration constant `E_cos` is literally the integrated Noether/coadjoint JSG energy charge transforming under the same finite-dimensional torsor representation.

Therefore

\[
\boxed{
E_{\rm JSG}\text{ is PT/T-odd: SOURCE_JANUS,}
}
\]

but

\[
\boxed{
E_{\rm cos}\equiv E_{\rm JSG,total}:\quad CONJECTURE.
}
\]

Status: exact source/completion distinction.

This corrects the weaker wording of the preceding note: the **oddness of JSG energy itself is sourced**, while the identification with the cosmological generalized energy remains conjectural.

---

## 9. Conditional exact deck covariance of the homogeneous constraint

Let `sigma` denote the transformation of matter invariants induced by sheet/PT exchange.

Assume

\[
\boxed{h(T;\sigma\mathcal I_m)=-h(T;\mathcal I_m).}
\]

Status: `CONJECTURE` for the full cosmological matter invariant set; source-motivated by the JSG energy grading.

Define the total deck

\[
\boxed{
\mathcal J(T,\Pi;\mathcal I_m)
=(T,-\Pi;\sigma\mathcal I_m).
}
\]

Status: construction.

For

\[
C=\Pi+h(T;\mathcal I_m),
\]

we obtain

\[
\boxed{C\circ\mathcal J=-C.}
\]

Status: `PROVED_HERE` under the oddness assumption.

Since `\mathcal J` is anti-symplectic in the gravitational pair,

\[
\boxed{\mathcal J_*X_C=X_C.}
\]

Status: `PROVED_HERE` using the standard anti-symplectic Hamiltonian-vector-field identity.

Thus the scalar gauge tangent is deck-even while the scalar constraint momentum is deck-odd.

Status: `PROVED_HERE`.

This is exactly the grading sought by the Born--Janus reference-leaf program.

---

## 10. Conditional exact reproduction of PT-exchanged Janus FLRW equations

The source-audited dust equations have opposite `E_cos` source signs:

\[
 a^2a''=-K_+E_{\rm cos},
\qquad
 b^2b''=+K_-E_{\rm cos},
\]

with `K_\pm>0` in the declared conventions.

Status: `SOURCE_JANUS`.

Algebraically, under

\[
\boxed{
+\leftrightarrow-,
\qquad
E_{\rm cos}\mapsto-E_{\rm cos},
\qquad
K_+\leftrightarrow K_-,
}
\]

the two equations exchange.

Status: `PROVED_HERE` from the published equations.

Therefore, **if** the cosmological generalized energy is the PT-odd orbit label and the synchronization/boundary data are exchanged compatibly, one universal function `A(T,Pi)` with `Pi` odd can encode both sheet histories as

\[
\boxed{a_+=A(T,-h),\qquad a_-=A(T,+h).}
\]

Status: `PROVED_HERE` kinematically under the stated identification and boundary assumptions; strict dynamical generation of `A` remains `OPEN`.

---

## 11. What has actually been gained

The previous finite-amplitude problem can now be organized without introducing a fake homogeneous reduced graviton:

\[
\boxed{
\text{one scalar gauge pair }(T,\Pi)
+\text{matter Dirac labels}
+\text{universal deck readout }A(T,\pm\Pi).
}
\]

Status: `PROVED_HERE` as a consistent local constrained-mechanics architecture.

The two FLRW histories are different evaluations of one readout on the same constrained state; their relative behavior is a **composite relational observable**, not an independent pure-gravity canonical coordinate.

Status: `PROVED_HERE`.

The source difference at the common point follows automatically from the odd scalar momentum, and nonlinear common/relative parity follows from even/odd powers of `Pi`.

Status: `PROVED_HERE`.

The charge-pullback required at finite amplitude is exactly the characteristic/reference-leaf extension in the homogeneous one-gauge-direction problem.

Status: `PROVED_HERE`.

This removes a major conceptual tension between the cosmological escape and the existing full-FP architecture.

Status: `PROVED_HERE` at homogeneous level.

---

## 12. Remaining obstruction: lifting the zero-mode construction into the full HDA

The homogeneous proof does not resolve the local scalar-scalar bracket because one integrated homogeneous scalar constraint has a trivial self-bracket.

Status: `KNOWN_THEOREM` / scope limitation.

The earlier mixed zero-mode/nonzero-mode toy showed that naively inserting a global momentum-dependent readout can generate finite-rank lapse-average defects for inhomogeneous matter.

Status: previous `REFUTED` naive lift.

The present result sharpens what must be tested: the required zero-mode momentum dependence is not arbitrary; it is fixed by the **same reference-leaf characteristic transport**.

Status: `PROVED_HERE`.

Therefore the next full-field calculation should use that fixed transport and test whether its metric-projector variation, FP vertical jet, descriptor pull-over and inhomogeneous gravitational response cancel the mixed `0 x k` lapse defect.

Status: `OPEN`.

A nonzero residual after all fixed reference-leaf terms would refute the exact zero-mode charge-pullback realization in the strict one-HDA class.

Status: `OPEN` / falsification criterion.

A cancellation would connect the finite-amplitude FLRW branch directly to the previously established local second-order one-parent PASS without adding a gravitational pair.

Status: `OPEN`.

---

## Claim-status summary

- `PROVED_HERE`: the correct pure-gravity homogeneous zero-mode normal form is one scalar gauge pair `(T,Pi)`, with deck `T even / Pi odd`.
- `PROVED_HERE`: a universal same-function readout `a_+=A(T,Pi)`, `a_-=A(T,-Pi)` produces two different on-shell histories because the scalar constraint sets `Pi=-h(T,I_m)`.
- `PROVED_HERE`: at the common point, variation of an odd scalar charge gives equal-and-opposite metric response.
- `PROVED_HERE`: even powers of `Pi` are common nonlinear corrections and odd powers are relative corrections, with no new Cauchy data.
- `PROVED_HERE`: in one gauge dimension, solving the minus target evolution along the parent gauge leaf with fixed slice boundary data gives uniquely `a_-=F_E(a_+)`.
- `PROVED_HERE`: if the scalar constraint reconstructs `E=E_G(a,p)`, the charge-pullback `F_{E_G}(a)` is exactly that reference-leaf/characteristic extension.
- `SOURCE_JANUS`: JSG defines `E` as the energy component of `P=(E,p)` and T/PT reverse its sign.
- `SOURCE_JANUS`: Janus cosmology defines a generalized conserved dust/radiation energy `E_cos` and uses opposite source signs in the two FLRW equations.
- `CONJECTURE`: the cosmological generalized `E_cos` is literally the integrated JSG/PT-odd energy charge.
- `PROVED_HERE`: under an odd matter-label transformation, `C=Pi+h` is deck-odd and its Hamiltonian gauge vector is deck-even.
- `PROVED_HERE`: the published dust equations exchange algebraically under sheet exchange plus `E_cos -> -E_cos` and exchange of sheet-labelled constants.
- `OPEN`: full reference-leaf/HDA `0 x k` cancellation for the exact zero-mode charge-pullback transport.
