# Pole-free dressed-exponential realization of the healthy scalar readout

**Date:** 2026-09-04

## Executive result

The healthy reduced scalar family is characterized at quadratic order by

\[
\boxed{g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3),\qquad \mu>3/2.}
\]

A rational exact realization was previously given, but it has finite-field poles. This note replaces it by a simpler **entire, pole-free, signature-preserving local matrix function**:

\[
\boxed{
f_\nu(\pm X)=\exp(\pm X+\nu X^2),
\qquad \nu:=\mu-1/2.}
\]

Thus

\[
\boxed{g_\pm(X)=\bar g\exp(\pm X+\nu X^2).}
\]

The healthy scalar condition is simply

\[
\boxed{\nu>1.}
\]

The associated reconstructed soldering is exactly

\[
\boxed{s(X)=\bar g\exp(\nu X^2),}
\]

and one has the exact generalized inverse-soldering identity

\[
\boxed{g_-=s^Tg_+^{-1}s.}
\]

The soldering is even, has no linear perturbation, carries no independent canonical pair, and is itself entire in `X`.

For the manifestly healthy benchmark `mu=2`, `nu=3/2`:

\[
\boxed{
g_+=\bar g e^{X+\frac32X^2},
\qquad
g_-=\bar g e^{-X+\frac32X^2},
\qquad
s=\bar g e^{\frac32X^2}.}
\]

Unlike the rational realization, these readouts have no finite spectral poles. If `X` is `gbar`-self-adjoint and real, the reconstructed metrics remain nondegenerate and in the same signature class as `gbar` for all finite `X` in the matrix-exponential chart.

This gives the cleanest explicit Layer-I kinematic realization found so far of:

- linear Janus oddness;
- healthy scalar common second jet;
- sheet exchange by `X -> -X`;
- exact generalized inverse-soldering with reconstructed even soldering;
- no second gravitational field or soldering momentum;
- no rational strong-field pole.

It is **not** a proof of local HDA dynamics.

---

## 1. Definition

Let `X` be a real `gbar`-self-adjoint mixed tensor on a local reduced chart.

Define

\[
\boxed{
Y_\pm(X):=\pm X+\nu X^2
}
\]

and

\[
\boxed{
f_\pm(X):=e^{Y_\pm(X)}.}
\]

Then

\[
\boxed{g_\pm=\bar g f_\pm.}
\]

Status: definition.

The sheet exchange is exactly

\[
\boxed{X\mapsto-X,}
\]

because

\[
Y_+(-X)=Y_-(X).
\]

Status: `PROVED_HERE`.

---

## 2. Quadratic expansion

Since

\[
e^{\pm X+\nu X^2}
=I+(\pm X+\nu X^2)+\frac12X^2+O(X^3),
\]

we get

\[
\boxed{
f_\pm
=I\pm X+(\nu+1/2)X^2+O(X^3).}
\]

Therefore

\[
\boxed{\mu=\nu+1/2.}
\]

Status: `PROVED_HERE`.

The healthy scalar branch

\[
\mu>3/2
\]

is equivalent to

\[
\boxed{\nu>1.}
\]

Status: `PROVED_HERE`.

---

## 3. Exact reconstructed soldering

Because `X` and `X^2` commute,

\[
f_-(X)f_+(X)
=e^{-X+\nu X^2}e^{X+\nu X^2}
=e^{2\nu X^2}.
\]

Thus the canonical positive/identity-connected square-root branch is

\[
\boxed{S(X)=e^{\nu X^2}.}
\]

Status: `PROVED_HERE`.

Define

\[
\boxed{s=\bar g S=\bar g e^{\nu X^2}.}
\]

Then

\[
\begin{aligned}
S f_+^{-1}S
&=e^{\nu X^2}
e^{-X-\nu X^2}
e^{\nu X^2}\\
&=e^{-X+\nu X^2}\\
&=f_-.
\end{aligned}
\]

Therefore

\[
\boxed{g_-=s^Tg_+^{-1}s.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 4. Soldering parity and tangent

Since

\[
S(-X)=e^{\nu(-X)^2}=S(X),
\]

\[
\boxed{S\text{ is exactly sheet-even}.}
\]

Status: `PROVED_HERE`.

Its expansion is

\[
\boxed{S=I+\nu X^2+O(X^4).}
\]

Hence

\[
\boxed{DS_0=0.}
\]

Status: `PROVED_HERE`.

Therefore the linear readout remains

\[
\boxed{\delta g_-=-\delta g_+}
\]

on the physical odd tangent.

Status: `PROVED_HERE`.

---

## 5. Explicit healthy representative

Take

\[
\boxed{\mu=2.}
\]

Then

\[
\boxed{\nu=3/2.}
\]

The readouts are

\[
\boxed{
g_+=\bar g e^{X+\frac32X^2},}
\]

\[
\boxed{
g_-=\bar g e^{-X+\frac32X^2},}
\]

and

\[
\boxed{s=\bar g e^{\frac32X^2}.}
\]

Status: `PROVED_HERE`.

Their perturbative expansion is

\[
\boxed{
g_\pm
=\bar g\left[I\pm X+2X^2+O(X^3)\right],}
\]

which is exactly the `mu=2` common Hessian whose pure-radiation and dust/radiation scalar tests passed.

Status: `PROVED_HERE`.

---

## 6. No finite spectral poles

For every finite matrix `X`, the matrix exponential

\[
e^{Y_\pm(X)}
\]

is invertible with inverse

\[
\boxed{e^{-Y_\pm(X)}.}
\]

Status: `KNOWN_THEOREM`.

Thus the dressed-exponential readouts have no finite poles analogous to the rational factors

\[
(I-\mu X)^{-1}.
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Likewise

\[
S=e^{\nu X^2}
\]

is invertible for every finite `X`.

Status: `KNOWN_THEOREM` / application.

This removes the explicit finite-field spectral-pole caveat of the earlier rational realization.

---

## 7. Symmetry and Lorentzian signature

Assume `X` is `gbar`-self-adjoint:

\[
\boxed{X^T\bar g=\bar g X.}
\]

Then any real polynomial in `X`, including

\[
Y_\pm=\pm X+\nu X^2,
\]

is also `gbar`-self-adjoint.

Status: `PROVED_HERE`.

Therefore

\[
E_\pm:=e^{Y_\pm/2}
\]

satisfies

\[
E_\pm^T\bar g=\bar g E_\pm.
\]

Using

\[
e^{Y_\pm}=E_\pm^2,
\]

we obtain

\[
\boxed{
g_\pm
=E_\pm^T\bar g E_\pm.}
\]

Status: `PROVED_HERE`.

Since `E_\pm` is invertible, Sylvester's law of inertia gives

\[
\boxed{\operatorname{signature}(g_\pm)=\operatorname{signature}(\bar g).}
\]

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

Hence if `gbar` is Lorentzian, both physical readouts remain Lorentzian for every finite real self-adjoint `X` in this algebraic chart.

This is stronger than the local weak-field signature statement available for a generic Taylor series.

---

## 8. Determinants

From

\[
\det e^Y=e^{\operatorname{tr}Y},
\]

\[
\boxed{
\frac{\det g_\pm}{\det\bar g}
=\exp\left[\operatorname{tr}(\pm X+\nu X^2)\right].
}
\]

Status: `KNOWN_THEOREM` / application.

Therefore the determinant never vanishes for finite `X`.

Status: `PROVED_HERE`.

The relative volume factor is

\[
\boxed{
\frac{\det g_-}{\det g_+}
=e^{-2\operatorname{tr}X}.
}
\]

The even dressing `nu X^2` cancels from the determinant ratio.

Status: `PROVED_HERE`.

This is a useful structural simplification: the common scalar-stability dressing changes both volumes equally and does not alter the odd relative determinant at this level.

---

## 9. Reciprocal defect

The product is

\[
\boxed{f_-f_+=e^{2\nu X^2}.}
\]

Thus strict reciprocity holds iff

\[
\boxed{\nu=0,}
\]

i.e.

\[
\boxed{\mu=1/2.}
\]

Status: `PROVED_HERE`.

The healthy branch `nu>1` has a controlled exact reciprocal defect carried entirely by the even soldering:

\[
\boxed{S^2=e^{2\nu X^2}.}
\]

Status: `PROVED_HERE`.

---

## 10. No new DOF

The readouts and soldering are all algebraic functions of the same reduced variable `X`:

\[
\boxed{g_\pm=g_\pm[X],\qquad s=s[X].}
\]

No independent field equation or conjugate momentum is assigned to `s`.

Therefore the construction adds

\[
\boxed{0\text{ canonical pairs}.}
\]

Status: `PROVED_HERE`.

The physical canonical content remains whatever is carried by the parent/reduced `(X,P_X,...)` state.

---

## 11. Relation to the previous exponential candidate

The old exponential language was

\[
\boxed{g_\pm=\bar g e^{\pm X}.}
\]

This is recovered at

\[
\nu=0,
\qquad
\mu=1/2.
\]

It is strictly reciprocal but failed the primitive radiation scalar kinetic test.

Status: prior `REFUTED` in that scalar benchmark.

The minimal structural repair is not to abandon exponentials, but to add an **even quadratic generator**:

\[
\boxed{\pm X\longrightarrow \pm X+\nu X^2,\qquad \nu>1.}
\]

Status: `PROVED_HERE` as an explicit healthy second-jet realization.

This is conceptually cleaner than treating the common term as a separate metric field.

---

## 12. Interpretation in Born/generalized-geometry language

The odd generator

\[
\pm X
\]

carries the sheet opposition.

The even generator

\[
\boxed{\nu X^2}
\]

is common to both physical metrics and simultaneously equals the logarithm of the reconstructed soldering factor:

\[
\boxed{\log S=\nu X^2.}
\]

Status: `PROVED_HERE`.

Thus, at least in this commuting reduced chart, the same nonlinear correction that cures the constrained scalar sector can be interpreted geometrically as the **even dynamic soldering dressing**.

Status: `PROVED_HERE` for the algebraic identity; physical uniqueness is `CONJECTURE`.

---

## 13. Compatibility with the scalar PASS

The pure-radiation and dust/radiation transition calculations depend on the readout through its quadratic common coefficient `mu` at the order tested.

The dressed exponential has

\[
\mu=\nu+1/2.
\]

Therefore every

\[
\boxed{\nu>1}
\]

inherits the previously proved quadratic scalar stability results:

- no radiation scalar constraint pole;
- positive radiation kinetic coefficient;
- positive radiation Sturm-Liouville potential;
- regular dust/radiation transition auxiliary Hessian;
- fixed matter-pair count;
- smooth finite crossover transfer.

Status: `PROVED_HERE` by substitution into the prior quadratic theorems.

No claim beyond quadratic perturbation theory follows automatically from the exact exponential form.

---

## 14. Threshold `Lambda -> 1+`

The positivity proofs for the `mu>3/2` radiation and dust/radiation auxiliary polynomials use only

\[
\Lambda>0
\]

once the nonzero harmonic gauge patch is defined.

In particular, all relevant coefficients remain strictly positive/negative at

\[
\Lambda=1.
\]

The primitive radiation frequency is proportional to `Lambda` and remains positive:

\[
\boxed{
\omega_-^2
=\frac\Lambda3
\frac{(2\mu+1)(4\mu-5)}{(2\mu-3)(4\mu-1)}>0.
}
\]

Status: `PROVED_HERE` algebraically for every `Lambda>0`.

Therefore there is **no algebraic stability singularity as `Lambda -> 1+`** in the healthy family.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Questions of global normalizability and the physical status of supercurvature harmonics `0<Lambda<1` are separate spectral/boundary-condition issues and are not settled here.

Status: `OPEN`.

---

## 15. Current preferred explicit Layer-I chart

The simplest concrete representative is now

\[
\boxed{
\mu=2,\qquad \nu=3/2,
}
\]

\[
\boxed{
g_\pm=\bar g\exp\left(\pm X+\frac32X^2\right),}
\]

\[
\boxed{s=\bar g\exp\left(\frac32X^2\right).}
\]

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as a preferred full nonlinear Layer-I readout; its algebraic properties and its quadratic scalar consequences are `PROVED_HERE`.

Reasons to prefer it as the next benchmark:

- entire matrix function;
- no finite readout pole;
- exact sheet exchange;
- exact generalized inverse-soldering;
- automatic even soldering;
- Lorentzian signature preservation on real self-adjoint charts;
- quadratic coefficient lies safely inside the healthy scalar region;
- no new field or canonical pair.

No uniqueness is claimed.

---

## 16. Next falsification

The exact dressed exponential makes the next question sharper:

> Can a one-HDA local Cartan/Holst parent generate a physical reduced readout whose second jet is `mu=2` (or any `mu>3/2`) while retaining the same TT odd tangent and independent minimal matter?

The algebraic Born/soldering problem is no longer the main obstruction. The remaining obstruction is dynamical: HDA/locality/backreaction.

That is the proper Layer-II frontier.