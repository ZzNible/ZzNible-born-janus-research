# Dynamic soldering exactly rescues the healthy non-reciprocal `mu` branch

**Date:** 2026-09-04

## Executive result

The preceding scalar-stability no-go showed:

\[
\boxed{\text{fixed midpoint inverse-soldering}\Rightarrow\mu=1/2,}
\]

while the healthy neutral radiation+dust scalar family requires

\[
\boxed{\mu>3/2.}
\]

This does **not** force abandonment of the more general Born/inverse-soldering identity

\[
\boxed{g_-=s^Tg_+^{-1}s.}
\]

Instead, the soldering tensor must become a **reconstructed even functional of the same one-phase-space state**, not an independent field and not a fixed midpoint tensor.

For any commuting/self-adjoint one-variable readout family

\[
\boxed{g_+=\bar g f(X),\qquad g_-=\bar g f(-X),}
\]

define

\[
\boxed{S(X):=[f(-X)f(X)]^{1/2},\qquad s=\bar g S(X).}
\]

Because all factors are analytic functions of the same mixed tensor `X`, they commute on the reduced self-adjoint chart. Then

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

holds exactly on the domain where the square root exists.

For

\[
f(X)=I+X+\mu X^2+O(X^3),
\]

one finds

\[
\boxed{S(X)=I+(\mu-1/2)X^2+O(X^4).}
\]

Thus:

\[
\boxed{Ds|_{X=0}=0.}
\]

The soldering correction begins at quadratic even order and therefore leaves the linear Janus odd tangent untouched.

For the healthy branch `mu>3/2`,

\[
\boxed{\mu-1/2>1.}
\]

so the required dynamic-soldering common correction is finite and positive in the scalar benchmark.

For the explicit rational readout

\[
\boxed{f_\mu(X)=[I+(1-\mu)X][I-\mu X]^{-1},}
\]

the exact soldering factor is

\[
\boxed{
S_\mu(X)
=\left[(I-(1-\mu)^2X^2)(I-\mu^2X^2)^{-1}\right]^{1/2}.
}
\]

In particular, for the manifestly healthy representative `mu=2`,

\[
\boxed{
S_2(X)=\left[(I-X^2)(I-4X^2)^{-1}\right]^{1/2}
=I+\frac32X^2+O(X^4).
}
\]

Hence a healthy scalar Layer-I readout can retain exact generalized inverse-soldering **without a second gravitational phase space**.

The correct architectural statement is now:

\[
\boxed{
\text{fixed soldering is not viable, but reconstructed even dynamic soldering remains viable kinematically.}
}
\]

This is a Layer-I algebraic construction. It does not prove the Layer-II HDA/local-covariant closure.

---

## 1. Normalized matrix notation

Work on a local reduced chart with a nondegenerate midpoint/background metric `gbar` and a `gbar`-self-adjoint mixed tensor `X`.

Write

\[
\boxed{g_+(X)=\bar g f(X),\qquad g_-(X)=\bar g f(-X).}
\]

Assume

\[
\boxed{f(0)=I,\qquad f'(0)=I.}
\]

Status: definition.

Because `f(X)` and `f(-X)` are analytic functions of the same operator `X`,

\[
\boxed{[f(X),f(-X)]=0.}
\]

Status: `KNOWN_THEOREM` / analytic functional calculus.

---

## 2. Exact reconstructed soldering

Define the mixed soldering endomorphism

\[
\boxed{S(X):=[f(-X)f(X)]^{1/2}.}
\]

Take the branch satisfying

\[
\boxed{S(0)=I.}
\]

Status: definition on a local spectral domain where the square root exists.

Since all factors commute,

\[
S f(X)^{-1}S
=S^2 f(X)^{-1}.
\]

But

\[
S^2=f(-X)f(X).
\]

Therefore

\[
\boxed{S f(X)^{-1}S=f(-X).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Restoring covariant metric indices with

\[
\boxed{s=\bar g S,}
\]

and using `gbar`-self-adjointness gives

\[
\boxed{g_-=s^Tg_+^{-1}s.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

on the local commuting/self-adjoint chart.

---

## 3. Evenness of the reconstructed soldering

Because

\[
S(-X)^2=f(X)f(-X)=f(-X)f(X)=S(X)^2,
\]

and the square-root branch is chosen continuously from `S(0)=I`,

\[
\boxed{S(-X)=S(X).}
\]

Status: `PROVED_HERE` locally on the chosen branch.

Thus the soldering is sheet-even.

Consequently its Taylor expansion contains only even powers:

\[
\boxed{S(X)=I+S_2(X,X)+S_4(X^4)+\cdots.}
\]

Status: `PROVED_HERE`.

In particular,

\[
\boxed{DS_0=0.}
\]

Therefore reconstructed dynamic soldering does not modify the linear sheet sign.

Status: `PROVED_HERE`.

---

## 4. Quadratic coefficient

Let

\[
\boxed{f(X)=I+X+\mu X^2+O(X^3).}
\]

Then

\[
f(-X)=I-X+\mu X^2+O(X^3).
\]

Multiplication gives

\[
\boxed{f(-X)f(X)=I+(2\mu-1)X^2+O(X^4).}
\]

The cubic term vanishes if the two readouts are exactly related by `X -> -X`; more generally the product is even because the factors commute.

Status: `PROVED_HERE`.

Taking the square root,

\[
\boxed{
S(X)=I+\frac12(2\mu-1)X^2+O(X^4)
=I+(\mu-1/2)X^2+O(X^4).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus fixed midpoint soldering `S=I` is equivalent at this order to

\[
\mu=1/2,
\]

whereas the healthy scalar family requires a nontrivial even soldering correction.

---

## 5. Necessary healthy soldering coefficient

The scalar stability theorem gave

\[
\boxed{\mu>3/2.}
\]

Therefore the reconstructed soldering coefficient must satisfy

\[
\boxed{\nu_s:=\mu-1/2>1.}
\]

Status: `PROVED_HERE` as a necessary condition within the tested family.

Hence the healthy branch has

\[
\boxed{s=\bar g+\nu_s\,\bar g X^2+O(X^4),\qquad \nu_s>1.}
\]

The soldering has no independent linear perturbation.

Status: `PROVED_HERE`.

---

## 6. Exact rational family

Use the previously introduced reduced rational family

\[
\boxed{
f_\mu(X)
=[I+(1-\mu)X][I-\mu X]^{-1}.}
\]

Status: prior `PROVED_HERE`.

Then

\[
f_\mu(-X)
=[I-(1-\mu)X][I+\mu X]^{-1}.
\]

Because all factors commute,

\[
\begin{aligned}
f_\mu(-X)f_\mu(X)
&=[I-(1-\mu)^2X^2]
[I-\mu^2X^2]^{-1}.
\end{aligned}
\]

Therefore

\[
\boxed{
S_\mu(X)
=\left[(I-(1-\mu)^2X^2)(I-\mu^2X^2)^{-1}\right]^{1/2}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This realizes exact generalized inverse-soldering on the local spectral domain.

---

## 7. Explicit healthy representative `mu=2`

For

\[
\boxed{\mu=2,}
\]

\[
f_2(X)=(I-X)(I-2X)^{-1}.
\]

The soldering factor is

\[
\boxed{
S_2(X)=\left[(I-X^2)(I-4X^2)^{-1}\right]^{1/2}.
}
\]

Expanding,

\[
\boxed{S_2(X)=I+\frac32X^2+O(X^4).}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{s_2=\bar g+\frac32\bar g X^2+O(X^4).}
\]

This is the simplest explicit soldering found so far that is simultaneously compatible with:

- the linear odd Janus readout;
- the healthy pure-radiation scalar benchmark;
- the regular dust/radiation scalar transition;
- exact generalized inverse-soldering on a local reduced chart;
- no additional soldering canonical pair.

Status: `PROVED_HERE` for the listed Layer-I benchmark properties.

---

## 8. Domain and signature caveat

The rational family and square root have spectral singularities when eigenvalues of `X` encounter zeros/poles of

\[
I-\mu^2X^2
\]

or cross a branch cut of the square root.

For `mu=2`, potential poles occur at mixed-tensor eigenvalues

\[
\boxed{x_X=\pm1/2.}
\]

Status: `PROVED_HERE`.

Therefore the explicit formula is asserted only on a local weak/moderate-field reduced patch where the spectrum avoids these singularities.

Status: scope statement.

This does not affect the quadratic perturbative PASS but becomes a strong-field invertibility test.

---

## 9. Diff-equivariance at the kinematic level

If `gbar[z]` and `X[z]` are Diff-equivariant tensorial readouts of the single parent/reduced state, then any analytic functional calculus expression

\[
S(X),\quad f(X)
\]

transforms tensorially under the same parent Diff action.

Status: `KNOWN_THEOREM` / naturality of tensor algebra and analytic functional calculus.

Thus the reconstructed soldering does not require a second Diff group.

Status: `PROVED_HERE` conditionally on the equivariance of `gbar[z]` and `X[z]`.

This is only kinematic Diff-equivariance; it does not prove the local Hamiltonian constraint algebra.

---

## 10. No new canonical pair

The soldering is not introduced as an independent variable:

\[
\boxed{s=s[X].}
\]

Therefore

\[
\boxed{\delta s=Ds[X]\cdot\delta X}
\]

and its initial data are completely fixed by those of `X`.

Status: `PROVED_HERE`.

There is no independent momentum `pi_s` and no new Cauchy datum.

Hence

\[
\boxed{\text{reconstructed dynamic soldering adds zero canonical pairs}.}
\]

Status: `PROVED_HERE`.

This avoids the earlier failure of a **free** dynamic soldering field used as an independent dynamics selector.

---

## 11. Relation to the old chain-rule formula

For general inverse-soldering,

\[
\delta g_-
=-A^T\delta g_+A
+(\delta s)^TA+A^T\delta s,
\qquad
A=g_+^{-1}s.
\]

Status: prior `PROVED_HERE`.

Because

\[
Ds|_0=0,
\]

the linearized relation remains

\[
\boxed{\delta g_-=-\delta g_+}
\]

on the physical odd tangent.

Status: `PROVED_HERE`.

At quadratic order, however, `delta s` contributes exactly the common correction needed to move away from the reciprocal `mu=1/2` value.

Status: `PROVED_HERE`.

This gives a concrete realization of the project's long-standing statement that the Janus sign can come from opposite reconstruction Jacobians while nonlinear common corrections are reconstructed/forced rather than new fields.

---

## 12. Architectural correction

The prior shorthand

\[
\text{“inverse-soldering is only a kinematic chart and must be abandoned dynamically”}
\]

is too coarse.

The sharper statement is:

\[
\boxed{
\texttt{REFUTED: fixed/state-independent midpoint soldering is the healthy scalar dynamics.}
}
\]

but

\[
\boxed{
\texttt{PROVED_HERE: reconstructed even dynamic soldering can encode the healthy non-reciprocal readouts while preserving exact generalized inverse-soldering.}
}
\]

on the reduced commuting/self-adjoint patch.

Global/local-parent existence remains `CONJECTURE`.

---

## 13. New Layer-II target

The local-lift problem can now be stated more sharply.

Do **not** introduce an independent soldering field.

Instead seek one parent Cartan/Holst state `z` and tensorial reconstructions

\[
\boxed{\bar g[z],\quad X[z],\quad s[z]=\bar g[z]S_\mu(X[z])}
\]

with a healthy representative such as `mu=2`, such that

\[
\boxed{g_\pm[z]=\bar g[z]f_\mu(\pm X[z])}
\]

and

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

hold identically, while the single parent scalar constraint closes under the Dirac/HDA bracket.

The decisive question is now no longer “can soldering repair the scalar sector?” — Layer I says yes algebraically — but:

\[
\boxed{
\text{can the reconstructed even soldering arise from one local parent scalar constraint without violating the previously proved HDA/mixed-stress obstructions?}
}
\]

That is the next genuine Layer-II falsification target.