# Strict inverse-soldering versus scalar stability: a quadratic no-go

**Date:** 2026-09-04

## Executive result

The reduced neutral-radiation scalar analysis found a healthy family of common quadratic readout coefficients

\[
\boxed{\mu>3/2}
\]

in

\[
\boxed{g_\pm=\bar g\pm h+\mu\,h\bar g^{-1}h+O(h^3).}
\]

This note compares that result with the strict inverse-soldering / reciprocal midpoint relation

\[
\boxed{g_-=\bar g\,g_+^{-1}\bar g.}
\]

The result is immediate but structurally important:

\[
\boxed{
\text{strict reciprocity fixes }\mu=1/2
}
\]

for any analytic odd midpoint chart normalized by `Dg_+=+I` at the background.

But the exact primitive-radiation reduced kinetic coefficient is

\[
\boxed{
K_-^{(\mu)}
=6B\frac{4\mu-1}{4\mu-5}.
}
\]

At the reciprocal value

\[
\boxed{\mu=1/2}
\]

this gives

\[
\boxed{K_-^{rec}=-2B<0.}
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: strict inverse-soldering can be the fundamental reduced scalar deck of the healthy neutral primitive-radiation patch.}
}
\]

This is not a no-go against inverse-soldering as a kinematic identity in restricted sectors. It says that imposing the reciprocal midpoint relation as a universal dynamical reconstruction is incompatible with the explicit healthy scalar Layer-I branch found here.

The minimal quadratic reciprocal defect required by the healthy branch is

\[
\boxed{
f(-X)f(X)=I+(2\mu-1)X^2+O(X^3),}
\]

and for every healthy `mu>3/2`,

\[
\boxed{2\mu-1>2.}
\]

Thus the departure from strict reciprocity is finite already at the first common nonlinear order.

---

## 1. General analytic midpoint chart

Let the physical readouts be represented near a common background `gbar` by a self-adjoint mixed tensor `X`:

\[
\boxed{
g_+(X)=\bar g\,f(X),
\qquad
g_-(X)=\bar g\,f(-X).}
\]

Assume

\[
\boxed{f(0)=I,\qquad Df_0=I.}
\]

Thus

\[
\boxed{f(X)=I+X+\mu X^2+O(X^3).}
\]

Status: definition of the normalized analytic midpoint chart.

The sheet exchange is

\[
\boxed{X\mapsto-X.}
\]

Status: definition.

No rational/Mobius ansatz is assumed.

---

## 2. Strict inverse-soldering condition

The strict reciprocal midpoint relation is

\[
\boxed{g_-=\bar g\,g_+^{-1}\bar g.}
\]

In mixed-index form this is exactly

\[
\boxed{f(-X)=f(X)^{-1}.}
\]

Status: `PROVED_HERE`.

Expand the inverse:

\[
\begin{aligned}
f(X)^{-1}
&=[I+X+\mu X^2+O(X^3)]^{-1}\\
&=I-X+(1-\mu)X^2+O(X^3).
\end{aligned}
\]

Status: `PROVED_HERE`.

On the other hand,

\[
\boxed{f(-X)=I-X+\mu X^2+O(X^3).}
\]

Equating the quadratic coefficients gives

\[
\boxed{\mu=1-\mu.}
\]

Hence

\[
\boxed{\mu=1/2.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This conclusion is independent of all higher coefficients of `f`.

---

## 3. Odd coordinate changes do not remove the result

A sheet-compatible redefinition of the odd reduced coordinate has the form

\[
\boxed{Y=X+C_3(X,X,X)+O(X^5)}
\]

if it preserves

\[
Y(-X)=-Y(X).
\]

There is no quadratic term in an odd analytic coordinate change.

Status: `PROVED_HERE`.

Therefore the coefficient multiplying

\[
h\bar g^{-1}h
\]

at second order is invariant under regular odd chart changes normalized by the same linear tangent.

Status: `PROVED_HERE`.

Thus the reciprocal value

\[
\mu=1/2
\]

cannot be moved into the healthy branch merely by changing the sheet-odd reduced coordinate.

Status: `PROVED_HERE`.

---

## 4. Primitive radiation kinetic coefficient

For the conformal-radiation neutral benchmark, the exact primitive reduced kinetic coefficient of the active scalar difference mode is

\[
\boxed{
K_-^{(\mu)}
=6B\frac{4\mu-1}{4\mu-5},
\qquad B>0.
}
\]

Status: prior `PROVED_HERE`.

At strict reciprocity,

\[
\mu=1/2,
\]

so

\[
\boxed{
K_-^{rec}
=6B\frac{1}{-3}
=-2B<0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Hence the gravitationally active radiation-difference scalar has a wrong-sign reduced kinetic term in the primitive asymptotic under strict reciprocal soldering.

---

## 5. No-go statement

Assume simultaneously:

1. the neutral conformal-radiation reduced benchmark used in the scalar analysis;
2. one gravitational phase space and two independent positive-sign matter sectors;
3. analytic sheet-odd midpoint coordinate `X` with linear tangent `g_±=gbar±h+...`;
4. strict inverse-soldering

\[
g_-=\bar g g_+^{-1}\bar g
\]

through quadratic order;
5. no additional independent scalar gravitational pair.

Then strict inverse-soldering forces

\[
\mu=1/2,
\]

while scalar health requires, in the explicit globally healthy family,

\[
\mu>3/2.
\]

More directly, the reciprocal value has

\[
K_-=-2B<0.
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: assumptions 1--5 define a healthy primitive-radiation reduced scalar completion.}
}
\]

Status: `REFUTED`.

---

## 6. Reciprocal defect

For a general normalized analytic chart,

\[
f(-X)f(X)
=[I-X+\mu X^2][I+X+\mu X^2]+O(X^3).
\]

Therefore

\[
\boxed{
f(-X)f(X)
=I+(2\mu-1)X^2+O(X^3).}
\]

Status: `PROVED_HERE`.

Strict reciprocity is exactly the vanishing of this quadratic defect:

\[
\boxed{2\mu-1=0.}
\]

For the healthy scalar branch

\[
\mu>3/2,
\]

one instead has

\[
\boxed{2\mu-1>2.}
\]

Status: `PROVED_HERE`.

Thus scalar stability does not ask for an infinitesimal perturbation of inverse-soldering; it selects a genuinely non-reciprocal common second jet.

---

## 7. Relation to the exponential language

The exponential midpoint chart

\[
\boxed{f(X)=e^X}
\]

satisfies

\[
f(-X)=f(X)^{-1}
\]

exactly and has

\[
\boxed{\mu=1/2.}
\]

Status: `PROVED_HERE`.

Therefore its primitive scalar failure is not accidental to the exponential parametrization; it is the generic quadratic consequence of strict reciprocity itself.

Status: `PROVED_HERE`.

The exponential language may remain useful as a **kinematic** representation of a reciprocal soldering relation in sectors where no scalar-health contradiction is probed.

Status: scope statement.

---

## 8. Relation to exact inverse-soldering with a nontrivial soldering tensor

The more general identity

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

need not reduce to strict midpoint reciprocity if the soldering tensor `s` itself has a nontrivial common/odd perturbative expansion.

Status: `PROVED_HERE`.

Write

\[
s=\bar g+\delta s^{(1)}+\delta s^{(2)}+\cdots.
\]

Then the quadratic coefficient in `g_-` receives contributions from `delta s` in addition to the inverse metric term.

Status: prior chain-rule / `PROVED_HERE`.

Therefore the no-go of this note applies to **fixed/midpoint strict inverse-soldering** where the physical reciprocal relation is directly

\[
g_-=\bar g g_+^{-1}\bar g.
\]

A dynamic `s` could in principle shift the effective `mu`.

However, previous project results already showed that a free dynamic soldering tensor cannot be used as a dynamics selector without either extra structure/constraints or reintroducing hidden variables.

Status: prior `REFUTED` in the tested free-soldering classes.

Thus a viable dynamic-soldering rescue would have to reconstruct `s` uniquely from the same one-phase-space state and reproduce a healthy effective `mu>3/2` without a new canonical pair.

Status: `CONJECTURE / OPEN`.

---

## 9. Architectural consequence

The project should now distinguish three statements:

### Kinematic identity

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

may remain useful in a Born/generalized-geometry chart.

Status: `PROVED_HERE` as an algebraic identity when the generalized metric constraint is imposed.

### Strict dynamical reciprocal deck

\[
\boxed{g_-=\bar g g_+^{-1}\bar g}
\]

as the physical scalar reconstruction is incompatible with the healthy neutral radiation benchmark.

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

### Healthy reduced scalar deck

The explicit stable branch instead requires

\[
\boxed{\mu>3/2}
\]

and therefore a nonzero reciprocal defect at quadratic order.

Status: `PROVED_HERE` in the benchmark.

---

## 10. New target for any soldering-based completion

If a soldering variable is retained, it must not be treated as fixed at the midpoint.

The minimum required quadratic contribution is obtained by demanding that its reconstructed physical readout shift the effective common coefficient from

\[
\mu_{inv}=1/2
\]

to

\[
\boxed{\mu_{eff}>3/2.}
\]

Equivalently the soldering contribution must supply

\[
\boxed{\Delta\mu_s>1.}
\]

at the scalar common second jet.

Status: `PROVED_HERE` as a necessary benchmark condition.

Whether a one-phase-space, Diff-equivariant, no-new-pair reconstruction of `s[z]` can do this is an open Layer-II question.