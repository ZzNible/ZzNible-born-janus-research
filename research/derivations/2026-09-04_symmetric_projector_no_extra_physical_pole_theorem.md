# Symmetric gauge projector: no-extra-physical-pole theorem on a regular patch

**Date:** 2026-09-04

## Executive result

The preceding note constructed the symmetric nonlocal gauge projector

\[
\Pi_S=I-KG_SK^\dagger,
\qquad
G_S=\frac12(G_R+G_A),
\]

and the linear sheet grading

\[
E_+=I,
\qquad
E_-=I-2\Pi_S.
\]

The remaining concern was whether the explicit Green inverse in `Pi_S` introduces an additional physical gravitational pole or canonical pair.

On any regular patch where

\[
Q:=K^\dagger K
\]

is invertible on the chosen gauge-parameter subspace and there are no residual gauge zero modes, the answer is no.

The field space decomposes as

\[
\boxed{
\mathcal V=\operatorname{Im}K\oplus\ker K^\dagger.
}
\]

On this decomposition,

\[
\boxed{
\Gamma_S:=KG_SK^\dagger
=\begin{pmatrix}I&0\\0&0\end{pmatrix},
\qquad
\Pi_S
=\begin{pmatrix}0&0\\0&I\end{pmatrix}.
}
\]

Therefore

\[
\boxed{
E_-
=\begin{pmatrix}+I&0\\0&-I\end{pmatrix}.
}
\]

The nonlocal `Q^{-1}` representation disappears completely in adapted gauge/physical coordinates.

Consequently:

- the projector carries no independent homogeneous mode;
- it creates no extra physical pole on the reduced quotient;
- it does not change the number of physical gravitational canonical pairs;
- any pole of `Q^{-1}` is a gauge-complex singularity, not automatically a physical graviton pole.

Thus:

\[
\boxed{
\texttt{PROVED_HERE: on a regular gauge patch, symmetric nonlocal gauge dressing by }\Pi_S\texttt{ introduces no extra physical graviton pole or pair.}
}
\]

This does not prove full nonlinear global regularity. Residual-gauge zero modes, Gribov-type failures, boundaries, or matter-induced physical zeros can still obstruct the construction.

---

## 1. Regular gauge decomposition

Let

\[
K:\mathcal G\to\mathcal V
\]

be the linearized Diff generator and

\[
Q=K^\dagger K.
\]

Assume `Q` is invertible on the gauge-parameter subspace under the chosen boundary prescription.

Status: regular-patch assumption.

For any `h in V`, define

\[
\xi=G_SK^\dagger h.
\]

Then

\[
h=K\xi+\Pi_Sh.
\]

Because

\[
K^\dagger\Pi_S=0,
\]

we have

\[
\Pi_Sh\in\ker K^\dagger.
\]

Thus

\[
\boxed{\mathcal V=\operatorname{Im}K+\ker K^\dagger.}
\]

Status: `PROVED_HERE`.

If an element belongs to the intersection,

\[
h=K\xi,
\qquad
K^\dagger h=0,
\]

then

\[
Q\xi=0.
\]

By regular invertibility,

\[
\xi=0,
\]

hence

\[
h=0.
\]

Therefore

\[
\boxed{\mathcal V=\operatorname{Im}K\oplus\ker K^\dagger.}
\]

Status: `PROVED_HERE`.

---

## 2. Projectors in adapted coordinates

Write

\[
h=h_g+h_p,
\qquad
h_g\in\operatorname{Im}K,
\quad
h_p\in\ker K^\dagger.
\]

For the gauge piece `h_g=Kxi`,

\[
\Gamma_Sh_g
=KG_SK^\dagger K\xi
=KG_SQ\xi
=K\xi=h_g.
\]

For the physical piece,

\[
K^\dagger h_p=0,
\]

so

\[
\Gamma_Sh_p=0.
\]

Hence

\[
\boxed{
\Gamma_S
=\begin{pmatrix}I_g&0\\0&0\end{pmatrix}.
}
\]

Since

\[
\Pi_S=I-\Gamma_S,
\]

\[
\boxed{
\Pi_S
=\begin{pmatrix}0&0\\0&I_p\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

The Green inverse is therefore only the covariant formula for the change to adapted coordinates.

---

## 3. Sheet grading in adapted coordinates

The minus linear readout operator is

\[
E_-=I-2\Pi_S.
\]

Therefore

\[
\boxed{
E_-=
\begin{pmatrix}
+I_g&0\\
0&-I_p
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

Thus parent gauge directions are even and physical directions odd exactly.

No Green denominator remains in the action of `E_-` after quotient adaptation.

---

## 4. Quadratic gravitational operator

Let `D` be the gauge-invariant quadratic Einstein/Jacobi operator, so

\[
DK=0,
\qquad
K^\dagger D=0
\]

on the background solution, modulo the usual boundary assumptions.

Status: `KNOWN_THEOREM`.

On the gauge/physical decomposition,

\[
D=
\begin{pmatrix}
0&0\\
0&D_p
\end{pmatrix}.
\]

Status: `PROVED_HERE` from the gauge identities.

The physical propagating poles are therefore zeros of

\[
\boxed{\det D_p.}
\]

The projector does not replace `D_p` by an operator containing a new denominator. It acts as the identity on the physical block.

Hence the pure-gravity pole spectrum is unchanged.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 5. Matter Hessian on a neutral background

For two matter sectors, the quadratic parent action has schematic physical block

\[
\frac12\langle h_p,D_ph_p\rangle
+\frac12\langle h_p,(U_++U_-)h_p\rangle
+\langle h_p,V_+\xi_+-V_-\xi_-\rangle
+\cdots.
\]

Status: prior `PROVED_HERE`.

Because

\[
\Pi_Sh_p=h_p,
\]

the symmetric gauge dressing simply reduces to the identity on this physical block.

Thus the physical scalar/tensor operators are the same reduced operators already tested in Layer I, provided the nonlinear readout second jet is chosen consistently.

Status: `PROVED_HERE` at quadratic order.

The `Q^{-1}` factors remain confined to the gauge reconstruction and do not create a new denominator in the reduced matter-coupled physical operator.

Status: `PROVED_HERE`.

---

## 6. Pole distinction

There are three conceptually different kinds of zeros:

### A. Physical Jacobi zeros

\[
\det D_p=0
\]

or, with matter/background reaction,

\[
\det(D_p+U_{phys}+\cdots)=0.
\]

These can correspond to genuine propagating/unstable physical modes.

### B. Gauge-complex zeros

\[
\det Q=0.
\]

These signal residual gauge transformations, boundary zero modes, Killing directions, Gribov-like failures, or breakdown of the chosen gauge slice.

They invalidate the local projector chart but do not by themselves establish a new physical graviton.

### C. Readout singularities

A nonlinear map `g_±[h]` may lose invertibility even when A and B are regular.

The dressed-exponential readout avoids finite algebraic determinant zeros for finite self-adjoint `X`, but global gauge-dressing invertibility remains open.

Status: classification `PROVED_HERE`.

Conflating B with A would incorrectly count a gauge pole as a physical degree of freedom.

---

## 7. Canonical-pair count

The decomposition

\[
\mathcal V=\operatorname{Im}K\oplus\ker K^\dagger
\]

does not enlarge `V`; it only rewrites the same parent field.

`Pi_S h` is uniquely determined by `h` and the fixed Green prescription.

No independent initial value is assigned to `Pi_S h` beyond that already contained in the parent physical state.

Therefore the projector itself contributes

\[
\boxed{0\text{ new canonical pairs}.}
\]

Status: `PROVED_HERE`.

After quotienting Diff, the gravitational pair count is the original one-parent count.

Status: `PROVED_HERE` at linear/quadratic regular-patch level.

---

## 8. Relation to localization by auxiliary fields

One may formally localize a kernel `Q^{-1}` by introducing an auxiliary field `chi` satisfying

\[
Q\chi=K^\dagger h.
\]

If `chi` is treated as an unconstrained local dynamical field, homogeneous solutions of

\[
Q\chi=0
\]

appear and can look like extra modes.

But the original nonlocal projector corresponds to a **fixed Green solution**

\[
\boxed{\chi=G_SK^\dagger h,}
\]

with no independent homogeneous datum.

Status: `PROVED_HERE`.

Therefore naive localization overcounts the nonlocal theory unless the Green/boundary constraint eliminating homogeneous `chi` data is retained.

Status: `PROVED_HERE`.

This is the same distinction previously encountered for forced common TT corrections.

---

## 9. Stronger statement for the symmetric branch

On the regular patch, the symmetric projector is self-adjoint:

\[
\Pi_S^\dagger=\Pi_S.
\]

Therefore the gauge/physical decomposition is orthogonal with respect to the chosen field-space pairing.

Status: `PROVED_HERE`.

The nonlocal quadratic action can be rewritten exactly as an action on the physical block plus a gauge-null block.

Consequently its physical Hessian has exactly the same number of poles as the corresponding reduced physical Hessian.

Thus:

\[
\boxed{
\texttt{PROVED_HERE: symmetric Green gauge dressing does not add a second physical graviton pole on a regular patch.}
}
\]

---

## 10. Limits of the theorem

The theorem fails to apply if any of the following occurs:

- `Q` develops a zero mode;
- the gauge slice ceases to intersect orbits uniquely;
- boundaries require additional edge/soft data;
- the background possesses Killing zero modes not separated from the gauge inverse;
- nonlinear gauge fixing develops caustics/Gribov copies;
- the physical reduced operator itself acquires a new zero or ghost;
- the nonlinear readout ceases to be invertible.

Status: scope statement.

These are the correct places to search for the next obstruction.

---

## 11. Current status of Branch B

For the symmetric/two-boundary nonlocal branch we now have, on a regular perturbative patch:

\[
\boxed{
\begin{array}{l}
\text{one parent Diff},\\
\text{gauge-even / physical-odd sheet grading},\\
\text{linear source }T_+-T_-,\\
\text{self-adjoint variational projector},\\
\text{no extra physical pole from the projector},\\
\text{no new gravitational canonical pair from gauge dressing}.
\end{array}}
\]

Status: `PROVED_HERE` at linear/quadratic regular-patch level.

Together with the previously passed TT and scalar reduced sectors, this makes the symmetric nonlocal branch the strongest surviving candidate for a mathematically coherent Layer-I-plus-variational completion.

Global nonlinear existence remains `CONJECTURE`.

---

## 12. Next decisive obstruction test

The next question is no longer the local propagating pole count of the projector. It is **global gauge/boundary regularity**:

1. isolate Killing/residual zero modes of `Q` on FLRW and asymptotically-flat strata;
2. determine whether they are pure gauge, physical soft/charge data, or require new edge pairs;
3. test whether the symmetric projector remains well-defined on the overlaps where the Born-Janus deck is supposed to act;
4. verify whether the nonlinear dressed-exponential readout preserves the gauge slice under finite-amplitude evolution.

A required nondegenerate edge pair that cannot be assigned consistently to the existing base/fibre grading would be the next serious no-go.