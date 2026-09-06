# Dirac graph reduction preserves the parent Poisson algebra

**Date:** 2026-09-06

## Purpose

We now test the local auxiliary-graph mechanism at the level of Dirac brackets.

The key question is:

> If an auxiliary canonical pair `(C,P_C)` is removed by the second-class graph constraints `P_C≈0` and `C-F[z]≈0`, does the resulting Dirac bracket deform the Poisson algebra of observables that depend only on the true parent variables `z`?

For the canonical graph pair, the answer is **no**: the parent Poisson algebra is unchanged exactly.

This matters because it removes one possible obstruction. A zero-DOF common/soldering graph variable can be introduced and eliminated without, by itself, spoiling the parent HDA algebra. Any obstruction must come from the reduced scalar constraint/readout dependence itself, not from the mere presence of the graph pair.

---

## 1. Setup

Let the extended phase space be a direct product

\[
\mathcal P_{ext}=\mathcal P_z\times T^*\mathcal C,
\]

with true parent variables `z` and an auxiliary canonical pair `(C,P_C)` satisfying

\[
\{C^A,P_{C\,B}\}=\delta^A{}_B,
\]

and vanishing cross brackets between `z` and `(C,P_C)`.

Impose the graph constraints

\[
\chi_1^A=P_C^A\approx0,
\qquad
\chi_2^A=C^A-F^A[z]\approx0.
\]

Here `A` may denote discrete indices or continuous field labels.

Status: setup.

---

## 2. Constraint matrix

Define

\[
\Delta^{AB}:=\{F^A,F^B\}_z.
\]

Then

\[
\{\chi_1^A,\chi_1^B\}=0,
\]

\[
\{\chi_1^A,\chi_2^B\}=-\delta^{AB},
\]

\[
\{\chi_2^A,\chi_1^B\}=+\delta^{AB},
\]

and

\[
\{\chi_2^A,\chi_2^B\}=\Delta^{AB}.
\]

Thus the constraint matrix is

\[
C_{ab}
=
\begin{pmatrix}
0 & -I\\
I & \Delta
\end{pmatrix}.
\]

Its inverse is

\[
\boxed{
C^{-1}
=
\begin{pmatrix}
\Delta & I\\
-I & 0
\end{pmatrix}.
}
\]

Indeed direct multiplication gives the identity without requiring `Delta=0`.

Status: `PROVED_HERE`.

Therefore the graph pair is second-class independently of whether the components of `F[z]` mutually Poisson-commute.

---

## 3. Dirac bracket of parent observables

For observables `A[z]` and `B[z]` independent of `C,P_C`,

\[
\{A,\chi_1\}=0,
\qquad
\{\chi_1,B\}=0.
\]

Meanwhile

\[
\{A,\chi_2\}=-\{A,F\}_z,
\qquad
\{\chi_2,B\}=-\{F,B\}_z.
\]

The Dirac bracket is

\[
\{A,B\}_D
=\{A,B\}
-\{A,\chi_a\}(C^{-1})^{ab}\{\chi_b,B\}.
\]

Because the `(2,2)` block of `C^{-1}` vanishes and every term involving the `1` index contains a zero bracket with a parent observable,

\[
\boxed{
\{A[z],B[z]\}_D=\{A[z],B[z]\}_z.
}
\]

Status: `PROVED_HERE`.

This is exact and does **not** require `F` to be independent of matter, nor does it require `\{F,F\}=0`.

---

## 4. Consequence for parent first-class constraints

Let `G_I[z]` be any family of constraints/functions depending only on the true parent variables. Then immediately

\[
\boxed{
\{G_I,G_J\}_D=\{G_I,G_J\}_z.
}
\]

Therefore if the parent `z`-theory already satisfies a first-class algebra

\[
\{G_I,G_J\}_z=f_{IJ}{}^K[z]G_K,
\]

then introducing and eliminating the graph pair leaves that algebra unchanged when the generators themselves are not modified by explicit dependence on the auxiliary variables.

Status: `PROVED_HERE`.

In particular, a canonical graph pair does not by itself deform a pre-existing HDA.

---

## 5. Important qualification: the physical scalar constraint may be changed

The previous theorem is **not** yet a proof of Born--Janus scalar closure.

If the extended/local scalar constraint is

\[
H_{ext}[N]=H[z,C;N],
\]

then after imposing

\[
C=F[z],
\]

the reduced scalar constraint becomes

\[
\boxed{
H_{red}[N]=H[z,F[z];N].
}
\]

This is a new function of the parent variables. Its Poisson/Dirac bracket need not equal the original GR scalar bracket.

Because parent brackets are unchanged by the graph reduction,

\[
\boxed{
\{H_{red}[N],H_{red}[M]\}_D
=\{H_{red}[N],H_{red}[M]\}_z.
}
\]

So the decisive closure problem is transferred cleanly to the reduced functional `H_red`.

Status: `PROVED_HERE`.

This is useful conceptually: the graph-pair machinery itself is innocent. The whole nontrivial problem is whether the **composite readout correction inside the scalar constraint** preserves the one-HDA algebra.

---

## 6. Local elliptic graph constraint

Now consider the local field constraint

\[
\chi_2=\mathcal A C-J[z]\approx0
\]

with `A` an invertible local operator on the declared reduced/horizontal sector.

Let

\[
\chi_1=P_C\approx0.
\]

Then schematically

\[
\{\chi_1,\chi_2\}=-\mathcal A.
\]

If `A` is field-independent and self-adjoint for simplicity, the inverse constraint matrix contains `A^{-1}` in its off-diagonal blocks. For parent observables `A[z],B[z]`, the same structural cancellation holds: the parent-parent Dirac bracket is unchanged because they have zero brackets with `P_C` and the lower-right inverse block remains zero.

Status: `PROVED_HERE` under the stated fixed-operator assumptions.

If `A=A[z]`, extra terms enter `\{\chi_2,\chi_2\}` but not the crucial canonical off-diagonal pairing with `P_C`; the same block-matrix inversion suggests the zero lower-right block persists in the natural operator ordering. A full field-dependent operator proof is left `OPEN` because domains/adjoints/operator ordering must be handled carefully.

---

## 7. Correction to an earlier worry about matter dependence

An earlier branch of the project worried that if the graph function `F[z]` depends on matter variables then the Dirac bracket between the two matter sectors might automatically become nonzero.

For the canonical graph pair

\[
(P_C, C-F[z]),
\]

that inference is false for observables depending only on the parent variables: their Dirac bracket equals their original parent Poisson bracket exactly, regardless of the matter dependence of `F`.

Therefore:

\[
\boxed{
\texttt{REFUTED: matter dependence of a canonical zero-DOF graph auxiliary automatically induces cross-matter Dirac brackets.}
}
\]

This does **not** rescue arbitrary matter-dependent readouts. Matter equations can still be modified through the reduced Hamiltonian/action `H[z,F[z]]`; the theorem concerns the symplectic bracket, not the Hamiltonian functional.

Status: `REFUTED` for the automatic-bracket claim; `PROVED_HERE` for the distinction.

This correction should be compared carefully with earlier no-go statements that assumed a different auxiliary realization or explicit mixed symplectic structure.

---

## 8. The scalar closure problem in perturbation theory

Write the reduced scalar constraint as

\[
H_{red}[N]=H_{GR}[N]+\epsilon\,U[N]+O(\epsilon^2),
\]

where `U` represents the first Born--Janus/readout-induced correction.

Then

\[
\{H_{red}[N],H_{red}[M]\}
=
\{H_{GR}[N],H_{GR}[M]\}
+\epsilon\Bigl(
\{H_{GR}[N],U[M]\}
-\{H_{GR}[M],U[N]\}
\Bigr)
+O(\epsilon^2).
\]

The GR term is

\[
D[\beta_{GR}(N,M)].
\]

Hence first-order closure requires

\[
\boxed{
\{H_{GR}[N],U[M]\}
-\{H_{GR}[M],U[N]\}
\approx D[\delta\beta(N,M)] + \text{Gauss terms}.
}
\]

Status: `PROVED_HERE` as the linearized deformation condition.

This is the next calculable cohomological equation. It is sharper than asking abstractly whether a nonlinear scalar constraint exists.

---

## 9. What `U` must encode

The previous passes imply that `U` cannot be an arbitrary local potential:

1. it must reproduce the chain-rule source difference `T_+-T_-` on the physical odd block;
2. it must be compatible with one diagonal Diff;
3. its reduced readout contains an elliptic inverse/gauge connection `Q`;
4. it must not create a second homogeneous TT pair;
5. the antisymmetrized bracket above must be a spatial Diff/Gauss generator.

Thus the next problem is a genuine first-order deformation problem for the scalar constraint.

A useful target is to derive `U` from the auxiliary graph equation itself rather than guess it independently.

---

## 10. Current conclusion

The canonical second-class graph mechanism passes an important structural test:

\[
\boxed{
\text{zero-DOF graph reduction preserves the parent symplectic/Poisson algebra.}
}
\]

So the one-parent completion is not killed merely by adding a local auxiliary `(C,P_C)` and eliminating it.

The remaining P0 obstruction is now isolated to the reduced scalar functional:

\[
\boxed{
\{H_{red}[N],H_{red}[M]\}
\stackrel{?}{=}
D[\beta]+G[\Lambda].
}
\]

At first nontrivial order this is the deformation equation

\[
\boxed{
\delta_{H_{GR}}U\ \text{antisymmetrized in }(N,M)
\in \operatorname{span}\{D,G\}.
}
\]

Passing this would be the first real scalar-constraint closure result of the Born--Janus one-parent program. Failing it under a sufficiently general ansatz would give the desired precise no-go.

---

## Claim-status summary

- `PROVED_HERE`: the graph constraint matrix for `(P_C,C-F[z])` is invertible with inverse `[[Delta,I],[-I,0]]`.
- `PROVED_HERE`: Dirac brackets of observables depending only on `z` equal their original parent Poisson brackets exactly.
- `PROVED_HERE`: any pre-existing parent first-class algebra remains unchanged if its generators depend only on `z`.
- `PROVED_HERE`: the reduced composite scalar `H_red[z]=H[z,F[z]]` must itself be checked; graph reduction does not guarantee its HDA closure.
- `REFUTED`: matter dependence of a canonical graph auxiliary automatically induces cross-matter Dirac brackets.
- `PROVED_HERE`: first-order scalar closure reduces to the antisymmetrized deformation equation `{H_GR[N],U[M]}-{H_GR[M],U[N]}≈D[delta beta]+Gauss`.
- `OPEN`: solve or obstruct this equation for the minimal elliptic/gauge-connection Born--Janus correction `U`.
