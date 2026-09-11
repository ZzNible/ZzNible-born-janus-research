# Anchored relational radiation endpoint transport and fixed-point involution no-go — 32-iteration pass

**Date:** 2026-09-11

## Executive result

The projective inverse-coframe pass solved a source-normal problem but exposed a canonical-equivalence warning: matching the displayed Janus factor `V=b/a` in a transformed scalar constraint is not yet physical matching.  A genuinely anchored comparison must use physical readout observables.

This pass performs the first such comparison in the homogeneous radiation sector using the source-audited 2021 Janus equations.

The published radiation branch uses one common chronological coordinate and, after the compatibility condition `V=b/a`, `W=a/b`, gives (with the paper's signs and `k=-1`)

\[
\boxed{\dot a^2=1-\frac{K}{a^2},\qquad
\dot b^2=1+\frac{K}{b^2},\qquad K:=\frac{|\chi E|}{3}>0.}
\]

The second equations imply the opposite accelerations

\[
\ddot a=+\frac{K}{a^3},\qquad
\ddot b=-\frac{K}{b^3}
\]

on non-turning branches.

If a one-parent completion represents the minus scale factor as an anchored endpoint readout along the parent homogeneous trajectory,

\[
\boxed{b=B(a)}
\]

on a branch with `dot a != 0`, then physical Janus matching is equivalent to the first-order relational transport equation

\[
\boxed{
(B')^2\left(1-\frac{K}{a^2}\right)
=1+\frac{K}{B^2}.}
\]

Equivalently, for a chosen orientation sign,

\[
\boxed{
B'
=\pm\sqrt{
\frac{1+K/B^2}{1-K/a^2}}
.}
\]

On the open region `a>sqrt(K)`, `B>0`, the right-hand side is smooth, so standard ODE existence/uniqueness gives a local one-parameter family of endpoint maps through every initial value `B(a0)=b0>0`.

Therefore:

\[
\boxed{
\texttt{PROVED_HERE: the two published radiation first integrals do not by themselves force a second homogeneous gravitational canonical pair.}
}
\]

They can be represented locally as two observables of one parent trajectory.  But they also do **not** select a unique readout: the initial endpoint datum `b0` remains free until an additional geometric/anchoring condition fixes it.

A sharper negative result follows if one imposes an overly simple deck interpretation.  Suppose the sheet exchange in the homogeneous configuration sector were represented by a differentiable one-variable involution

\[
B(B(a))=a
\]

with a common fixed point

\[
B(a_*)=a_*.
\]

Then differentiating the involution at the fixed point gives

\[
\boxed{(B'(a_*))^2=1.}
\]

But the Janus radiation transport equation at `B=a=a_*` gives

\[
(B')^2
=\frac{1+K/a_*^2}{1-K/a_*^2},
\]

which differs from `1` for every `K>0`.  Hence

\[
\boxed{
K>0\quad\Longrightarrow\quad
\text{no differentiable configuration-only involutive }B(a)
\text{ can pass through a common fixed point while reproducing the radiation branch.}
}
\]

Status: `PROVED_HERE` under the stated one-variable/configuration-only assumptions.

This is a useful no-go but **not** a no-go for the current projective one-parent branch, because that branch already uses the normalized embedding normal coordinate and a phase-space/dynamic soldering variable; its deck acts on the full phase space rather than as a one-variable involution `a -> b(a)`.

The result instead tells us exactly what the physical endpoint reconstruction must do: it must be genuinely **phase-space/fibered**, or avoid crossing such a common fixed point on the radiation branch.  A metric-cone configuration involution alone is too rigid.

Finally this pass separates two independent tasks which had repeatedly been conflated:

\[
\boxed{
\text{normal extension/source Jacobian}
\neq
\text{endpoint evolution/readout transport}.}
\]

The projective inverse-coframe interpolation solves the first.  The relational ODE above is the invariant homogeneous test for the second.

---

## Iteration 1 — Source-audited radiation equations

The 2021 Janus paper gives, after generalized radiative conservation,

\[
V=b/a,\qquad W=a/b,
\]

and the two Friedmann first integrals.  With `k=-1` and the sign convention used by the paper, define

\[
K=|\chi E|/3>0.
\]

Then

\[
\boxed{\dot a^2=1-K/a^2.}
\]

**Status:** `SOURCE_JANUS` for the equation, notation `K` our abbreviation.

---

## Iteration 2 — Minus first integral

The corresponding minus equation gives

\[
\boxed{\dot b^2=1+K/b^2.}
\]

**Status:** `SOURCE_JANUS` rewritten in the same abbreviation.

---

## Iteration 3 — Domain of the plus expanding branch

Reality of `dot a` requires

\[
a^2\ge K.
\]

Away from the turning point use

\[
\boxed{a>\sqrt K}
\]

for the positive-scale branch.

**Status:** `PROVED_HERE`.

---

## Iteration 4 — Anchored one-parent endpoint hypothesis

Assume that along a chosen homogeneous parent trajectory the physical minus endpoint is an observable

\[
\boxed{b=B(a)}.
\]

This is weaker than assuming that the full field-theory readout is configuration-only; it is only a relation on the selected homogeneous solution curve.

**Status:** benchmark hypothesis.

---

## Iteration 5 — Chain rule for the relational velocity

On a differentiable branch,

\[
\boxed{\dot b=B'(a)\dot a.}
\]

**Status:** `KNOWN_THEOREM` / ordinary chain rule.

---

## Iteration 6 — Square the chain rule

Therefore

\[
\dot b^2=(B')^2\dot a^2.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 7 — Substitute the Janus first integrals

Using Iterations 1–2,

\[
\boxed{
(B')^2\left(1-\frac K{a^2}\right)
=1+\frac K{B^2}.}
\]

**Status:** `PROVED_HERE` from the `SOURCE_JANUS` first integrals plus chain rule.

This is the anchored relational endpoint equation.

---

## Iteration 8 — Oriented first-order form

For `a>sqrt K` and `B>0`, both factors are positive.  Hence on a fixed orientation branch

\[
\boxed{
B'=\sigma
\sqrt{\frac{1+K/B^2}{1-K/a^2}},
\qquad \sigma=\pm1.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Local smoothness

On

\[
\mathcal U=\{(a,B):a>\sqrt K,\ B>0\},
\]

the right-hand side is smooth.

**Status:** elementary analysis / `KNOWN_THEOREM` application.

---

## Iteration 10 — Local existence

For every `(a0,b0)` in `U` and chosen sign `sigma`, Picard--Lindelof gives a local solution `B(a)`.

**Status:** `KNOWN_THEOREM` applied to the displayed smooth ODE.

---

## Iteration 11 — Local uniqueness after an initial endpoint is specified

For fixed

\[
B(a_0)=b_0,
\]

the local solution is unique on the regular branch.

**Status:** `KNOWN_THEOREM`.

---

## Iteration 12 — The published first integrals do not require an independent second pair locally

A single one-dimensional parent solution trajectory can therefore carry both observables

\[
a(t),\qquad b(t)=B(a(t)).
\]

No independent homogeneous Cauchy pair is logically required merely to reproduce these two first integrals locally.

**Status:** `PROVED_HERE` as a local representability statement, not a full field-theory DOF theorem.

---

## Iteration 13 — But the endpoint map is not selected

The ODE admits one local solution for every initial `b0`.  Therefore Janus radiation dynamics alone does not determine a unique universal reconstruction `B` without an additional relation selecting `b0`.

**Status:** `PROVED_HERE`.

---

## Iteration 14 — Relation to the projective normal source interpolation

The projective inverse-coframe formula

\[
e(v)^{-1}=e_+^{-1}-v(e_+^{-1}-e_-^{-1})
\]

uses both endpoint values `e_+` and `e_-` and specifies how the readout moves in the **normal/off-slice direction** `v`.

It does not determine the on-shell function `e_-[z]` from `e_+[z]`.

**Status:** `PROVED_HERE` by inspection of the endpoint interpolation.

---

## Iteration 15 — Source matching and endpoint matching are independent

Thus exact recovery of

\[
V=b/a
\]

through the normal source Jacobian does not imply that the physical endpoint evolution satisfies the published `b` Friedmann equation.

**Status:** `PROVED_HERE`.

---

## Iteration 16 — Acceleration of the plus branch

Differentiate

\[
\dot a^2=1-K/a^2.
\]

On a branch with `dot a !=0`,

\[
2\dot a\ddot a=2K\dot a/a^3,
\]

hence

\[
\boxed{\ddot a=K/a^3>0.}
\]

**Status:** `PROVED_HERE`, matching the sign of the published radiation acceleration equation.

---

## Iteration 17 — Acceleration of the minus branch

Likewise

\[
\dot b^2=1+K/b^2
\]

gives

\[
\boxed{\ddot b=-K/b^3<0.}
\]

on `dot b !=0`.

**Status:** `PROVED_HERE`, matching the published sign.

---

## Iteration 18 — The first-integral endpoint equation already carries the acceleration information

On non-turning branches, satisfying the relational ODE plus the plus first integral automatically reproduces the minus first integral, and differentiating gives the corresponding acceleration signs.

**Status:** `PROVED_HERE` locally.

---

## Iteration 19 — Test a simple configuration involution

Now strengthen the endpoint hypothesis to a genuine one-variable sheet involution:

\[
\boxed{B(B(a))=a.}
\]

**Status:** additional hypothesis to be tested, not part of the surviving full phase-space architecture.

---

## Iteration 20 — Common fixed point

Suppose

\[
\boxed{B(a_*)=a_*}
\]

for some regular `a_*>sqrt K`.

**Status:** test hypothesis.

---

## Iteration 21 — Derivative of a differentiable involution at a fixed point

Differentiate

\[
B(B(a))=a.
\]

At `a_*`,

\[
\boxed{(B'(a_*))^2=1.}
\]

**Status:** `KNOWN_THEOREM` / chain rule.

---

## Iteration 22 — Radiation transport derivative at the same fixed point

Set `B=a=a_*` in Iteration 7:

\[
(B')^2(1-K/a_*^2)=1+K/a_*^2.
\]

Therefore

\[
\boxed{
(B')^2
=\frac{1+K/a_*^2}{1-K/a_*^2}.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 23 — Contradiction for nonzero radiation charge

If `(B')^2=1`, the equation of Iteration 22 implies

\[
1-K/a_*^2=1+K/a_*^2,
\]

and hence

\[
K=0.
\]

Thus for `K>0` no such regular fixed point exists.

**Status:** `PROVED_HERE`.

---

## Iteration 24 — Configuration-only involutive fixed-point no-go

\[
\boxed{
K>0\Rightarrow
\texttt{REFUTED: differentiable one-variable involutive }B(a)
\texttt{ with a common regular fixed point reproduces Janus radiation.}
}
\]

**Status:** `REFUTED` in that restricted class.

---

## Iteration 25 — Why this does not kill the projective phase-space deck

The current straightened deck acts schematically as

\[
j(Q,P)=(-Q,+P),
\]

and the projective/source-target construction contains embedding/fiber variables.  Therefore its induced relation between `a` and `b` need not be a one-variable involution `B(B(a))=a`.

**Status:** previous/current `PROVED_HERE` scope distinction.

---

## Iteration 26 — Minimal lesson for endpoint reconstruction

Any endpoint reconstruction matching the radiation branch near a nontrivial common point must either:

- depend on additional coordinates already present in the one parent phase space (e.g. momentum/fiber data), or
- realize sheet exchange in a source-target/fibered manner rather than a one-variable metric-cone involution, or
- avoid a common fixed point in the radiation branch.

**Status:** `PROVED_HERE` logical consequence of the restricted no-go.

---

## Iteration 27 — Phase-space transport equation

For a general endpoint observable

\[
b=\mathcal B(z)
\]

on one parent homogeneous phase space with Hamiltonian vector field `X_H`, the invariant target is

\[
\boxed{
(X_H\mathcal B)^2=1+K/\mathcal B^2
}
\]

on the Janus radiation constraint surface, together with

\[
(X_H a)^2=1-K/a^2.
\]

**Status:** `PROVED_HERE` reformulation.

---

## Iteration 28 — This is a first-order transport PDE, not a new evolution equation

The equation for `mathcal B(z)` specifies its derivative along the already-existing parent flow.  Locally, prescribing `mathcal B` on a transverse section determines it along characteristics.

**Status:** `KNOWN_THEOREM` / method of characteristics, conditional on a regular nonvanishing parent flow.

---

## Iteration 29 — Predictivity remains an anchoring problem

The transverse boundary value of `mathcal B` is not determined by the transport equation.  Thus a one-parent realization can exist without a second pair but remains underdetermined until the Born/soldering/JSG/strong-field/global structure fixes this boundary datum.

**Status:** `PROVED_HERE`.

---

## Iteration 30 — New physical falsifier

Given a proposed one-parent endpoint map `mathcal B[z]`, evaluate

\[
\boxed{
\mathcal R_{rad}[z]
:=(X_H\mathcal B)^2-1-K/\mathcal B^2.
}
\]

A nonzero value on one admissible radiation trajectory refutes physical Janus radiation matching for that reconstruction even if the source coefficient `V=b/a` is correct.

**Status:** `PROVED_HERE` falsification criterion.

---

## Iteration 31 — Formalization target

The purely algebraic core

\[
\dot b=B'\dot a,\quad
\dot a^2=1-K/a^2,\quad
\dot b^2=1+K/b^2
\]

implying the relational equation, and the fixed-point contradiction with `(B')^2=1`, are suitable for Lean kernel checking without formalizing differential geometry.

**Status:** formalization plan.

---

## Iteration 32 — Updated frontier

The projective route now has two separately testable layers:

\[
\boxed{
\text{Layer S: source-normal projective Jacobian — PASS}
}
\]

and

\[
\boxed{
\text{Layer E: physical endpoint transport — OPEN for the full one-parent map.}
}
\]

A simple configuration-only involutive endpoint is ruled out at a nontrivial radiation fixed point.  The next constructive target is a phase-space/fibered endpoint `B[z]` satisfying `R_rad=0` and the already-required Kerr/Schwarzschild/JSG anchors.

---

# Status summary

## `SOURCE_JANUS`

- In the 2021 radiation solution, `V=b/a`, `W=a/b`, `k=-1`, and the displayed first integrals are equivalent to `dot a^2=1-K/a^2`, `dot b^2=1+K/b^2` with `K=|chi E|/3` in the paper's conventions.

## `PROVED_HERE`

- A one-parent homogeneous trajectory with `b=B(a)` matches both radiation first integrals iff the displayed relational ODE holds on a non-turning branch.
- The relational ODE has local solutions for arbitrary positive initial `b0` on `a>sqrt K`; local representability does not itself require a second homogeneous canonical pair.
- The endpoint readout is underdetermined by the radiation equations alone.
- A differentiable one-variable involution through a common regular fixed point contradicts the radiation transport equation whenever `K>0`.
- Source-normal matching and endpoint-evolution matching are independent tests.

## `REFUTED`

- A differentiable configuration-only one-variable involution `B(B(a))=a` with a common regular fixed point can represent the nontrivial Janus radiation branch.
- Matching the normal source factor alone establishes relational cosmological matching.

## `CONJECTURE`

- A phase-space/fibered endpoint reconstruction using the existing one-parent variables can satisfy the radiation transport equation while simultaneously satisfying the hard Kerr/Schwarzschild/JSG anchors.

## `OPEN`

- Construct `mathcal B[z]` explicitly rather than by characteristic extension.
- Determine its transverse/Born boundary condition.
- Check matter-era endpoint transport and transition to the radiation/variable-constant regime.
- Check full nonhomogeneous HDA, boundaries/global structure and QFT only after the endpoint map is fixed.
