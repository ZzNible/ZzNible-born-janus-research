# Radiation common-time quadrature — explicit one-parent endpoint family and boundary modulus

**Date:** 2026-09-11

## Executive result

The preceding anchored-endpoint pass reduced physical radiation matching to

\[
\dot a^2=1-\frac{K}{a^2},\qquad
\dot b^2=1+\frac{K}{b^2},\qquad K>0,
\]

and, along a one-parent trajectory with `b=B(a)`, to

\[
(B')^2\left(1-\frac{K}{a^2}\right)=1+\frac{K}{B^2}.
\]

This pass integrates the two published first integrals explicitly on monotone expanding branches.  The result is much simpler than the implicit ODE suggests.

For the plus branch choose a time-origin constant `t_+` and define

\[
\boxed{\tau:=t-t_+.}
\]

Then

\[
\boxed{a^2=\tau^2+K.}
\]

For the minus branch choose `t_-` and set

\[
\boxed{\sigma:=t-t_-=\tau+\delta,\qquad \delta:=t_+-t_-.}
\]

Then

\[
\boxed{b^2=\sigma^2-K=(\tau+\delta)^2-K.}
\]

Therefore the entire common-time radiation endpoint family can be written as

\[
\boxed{
B_\delta(a)
=\sqrt{\left(\sqrt{a^2-K}+\delta\right)^2-K}
}
\]

on the branch where the square roots are real and the chosen time orientations are fixed.

This proves constructively that the published pair of homogeneous radiation first integrals is locally representable by **one common trajectory parameter plus one fixed relative-origin modulus `delta`**.  No second homogeneous canonical pair is required for this representability statement.

However, `delta` is not determined by the radiation equations.  It is a boundary/anchoring modulus.  Promoting it to an independent dynamical datum would defeat the one-phase-space objective; a genuine Born--Janus completion must fix it from the deck/soldering/global matching or prescribe it once as part of the branch definition.

The explicit formula also clarifies the fixed-point no-go.  A common point `a=b` along the family requires

\[
\boxed{2\delta\tau+\delta^2=2K.}
\]

For `delta=0` and `K>0` there is no common point at all.  For `delta !=0`, at most one value of `tau` satisfies the common-point equation on a monotone branch.  Thus the radiation geometry naturally avoids a persistent `a=b` symmetry; trying to encode the branch by a one-variable involution with a regular fixed point was indeed too restrictive.

A further useful identity is the invariant time reconstruction

\[
\boxed{\tau=\sqrt{a^2-K},\qquad \sigma=\sqrt{b^2+K}}
\]

for the chosen expanding orientations, giving

\[
\boxed{\delta=\sqrt{b^2+K}-\sqrt{a^2-K}.}
\]

Along every exact radiation solution this quantity is constant.  It is therefore a natural candidate **branch label / matching charge**, not automatically a new phase-space degree of freedom.

This makes the next selector problem exceptionally concrete: determine whether the source-target/JSG/soldering architecture supplies a preferred value or transformation law for

\[
\boxed{\delta_{rad}}
\]

and whether the same choice is compatible with the matter-era branch and the transition between regimes.

---

## Iteration 1 — Plus first integral

Use the source-audited radiation equation

\[
\dot a^2=1-K/a^2,
\qquad K>0.
\]

**Status:** `SOURCE_JANUS` after the abbreviation `K=|chi E|/3`.

---

## Iteration 2 — Choose expanding orientation

On a branch with `a>sqrt K`, take

\[
\dot a=+\sqrt{1-K/a^2}=\frac{\sqrt{a^2-K}}{a}.
\]

**Status:** `PROVED_HERE` branch choice.

---

## Iteration 3 — Separate variables

Then

\[
dt=\frac{a\,da}{\sqrt{a^2-K}}.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 4 — Integrate

Since

\[
\frac{d}{da}\sqrt{a^2-K}=\frac a{\sqrt{a^2-K}},
\]

one gets

\[
\boxed{t-t_+=\sqrt{a^2-K}.}
\]

**Status:** `PROVED_HERE` on the selected branch.

---

## Iteration 5 — Explicit plus scale factor

Let `tau=t-t_+`.  Squaring gives

\[
\boxed{a^2=\tau^2+K.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Minus first integral

Use

\[
\dot b^2=1+K/b^2.
\]

**Status:** `SOURCE_JANUS` in the same abbreviation.

---

## Iteration 7 — Choose expanding minus orientation

Take

\[
\dot b=+\sqrt{1+K/b^2}=\frac{\sqrt{b^2+K}}{b}
\]

for `b>0`.

**Status:** `PROVED_HERE` branch choice.

---

## Iteration 8 — Integrate minus branch

Then

\[
dt=\frac{b\,db}{\sqrt{b^2+K}},
\]

so

\[
\boxed{t-t_-=\sqrt{b^2+K}.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Explicit minus scale factor

Let `sigma=t-t_-`.  Then

\[
\boxed{b^2=\sigma^2-K.}
\]

**Status:** `PROVED_HERE`.

The branch exists where `sigma^2>K`.

---

## Iteration 10 — Relative time-origin modulus

Because both readouts use the same chronological parameter `t`,

\[
\sigma=\tau+\delta,
\qquad
\boxed{\delta=t_+-t_-.}
\]

**Status:** `PROVED_HERE` definition.

---

## Iteration 11 — Pair solution

Therefore

\[
\boxed{a^2=\tau^2+K,\qquad b^2=(\tau+\delta)^2-K.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 12 — Direct verification of the plus first integral

Differentiate `a^2=tau^2+K`, using `dot tau=1`:

\[
a\dot a=\tau.
\]

Hence

\[
\dot a^2=\tau^2/a^2=(a^2-K)/a^2=1-K/a^2.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 13 — Direct verification of the minus first integral

Similarly,

\[
b\dot b=\tau+\delta,
\]

and

\[
\dot b^2=(\tau+\delta)^2/b^2=(b^2+K)/b^2=1+K/b^2.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 14 — Eliminate common time

From the plus branch,

\[
\tau=\sqrt{a^2-K}.
\]

Insert this into the minus branch:

\[
\boxed{
B_\delta(a)^2
=\left(\sqrt{a^2-K}+\delta\right)^2-K.
}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 15 — Positive endpoint

Where the right-hand side is positive,

\[
\boxed{
B_\delta(a)
=\sqrt{\left(\sqrt{a^2-K}+\delta\right)^2-K}.
}
\]

**Status:** `PROVED_HERE` on the positive-scale branch.

---

## Iteration 16 — This solves the relational ODE

Because both first integrals and `bdot=B'(a)adot` hold, the explicit `B_delta` satisfies

\[
(B_\delta')^2(1-K/a^2)=1+K/B_\delta^2
\]

where differentiable and non-turning.

**Status:** `PROVED_HERE` by the previous relational theorem.

---

## Iteration 17 — One-parent representability is explicit

The pair `(a,b)` is a pair of functions of the single parameter `tau` plus the fixed constants `(K,delta)`.

Thus the two first integrals do not imply two independent dynamical coordinates.

**Status:** `PROVED_HERE` as homogeneous solution representability only.

---

## Iteration 18 — `delta` is not fixed by the differential equations

Neither first integral contains `t_+` or `t_-`; time integration introduces them independently and only their difference survives in the relation between the two readouts.

**Status:** `PROVED_HERE`.

---

## Iteration 19 — Do not silently count `delta` as a new canonical datum

In a two-independent-metric theory `delta` could arise from independent initial data.  In the one-parent completion this is not allowed as an extra gravitational Cauchy datum.

It must instead be fixed by the readout definition/global branch matching or be a nondynamical superselection/branch parameter.

**Status:** `PROVED_HERE` requirement; mechanism fixing it `OPEN`.

---

## Iteration 20 — Constant branch-label expression

On the expanding branch,

\[
\sqrt{b^2+K}=\tau+\delta,
\qquad
\sqrt{a^2-K}=\tau.
\]

Therefore

\[
\boxed{
\delta=\sqrt{b^2+K}-\sqrt{a^2-K}.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 21 — Common point condition

Set `a=b`.  Comparing the squared formulas gives

\[
\tau^2+K=(\tau+\delta)^2-K.
\]

Thus

\[
\boxed{2\delta\tau+\delta^2=2K.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 22 — No common point for `delta=0`, `K>0`

If `delta=0`, the common-point equation becomes

\[
0=2K,
\]

impossible for `K>0`.

**Status:** `PROVED_HERE`.

---

## Iteration 23 — At most one common point for fixed nonzero `delta`

If `delta !=0`,

\[
\boxed{\tau_*=(2K-\delta^2)/(2\delta).}
\]

Thus a fixed branch has at most one common endpoint crossing.

**Status:** `PROVED_HERE`.

---

## Iteration 24 — Relation to the fixed-point involution no-go

The previous no-go assumed a one-variable involutive map with a regular fixed point.  The explicit solution family instead has a relative-origin modulus and is generically not involutive as a map of `a` alone.

**Status:** `PROVED_HERE` scope clarification.

---

## Iteration 25 — Sheet exchange action on the integration constants

Exchanging the labels `+` and `-` swaps `t_+` and `t_-`, hence

\[
\boxed{\delta\mapsto-\delta.}
\]

**Status:** `PROVED_HERE` at the level of the common-time integration constants.

This is suggestive of a deck-odd branch label, but identification with a JSG charge is `CONJECTURE` and is not made here.

---

## Iteration 26 — A new global matching target

A source-target completion should produce `delta_rad` from its global anchoring data and transform it consistently under sheet exchange, rather than adding an independent gravitational canonical pair.

**Status:** `PROVED_HERE` requirement; existence `CONJECTURE`.

---

## Iteration 27 — Matter-era transition becomes decisive

The 2021 program treats matter and radiation regimes differently.  A universal endpoint map must either continue the same branch label through the transition or supply a well-defined matching law.

Thus the next homogeneous test is not another local radiation calculation but the compatibility of `delta_rad` with the dust/matter endpoint dynamics and transition conditions.

**Status:** `PROVED_HERE` research target.

---

## Iteration 28 — Updated conclusion

The radiation endpoint problem is no longer merely an existence question.  It has an explicit one-parameter family:

\[
\boxed{B_\delta(a)=\sqrt{(\sqrt{a^2-K}+\delta)^2-K}.}
\]

The actual Born--Janus question is whether the surviving source-target/soldering/JSG architecture **selects or transports `delta` without making it a new Cauchy degree of freedom**.

That is a sharper global/anchoring problem and is suitable for partial Lean verification at the algebraic level.

---

# Status summary

## `SOURCE_JANUS`

- The two radiation first integrals used as input, with the paper's `k=-1` branch and `K=|chi E|/3` abbreviation.

## `PROVED_HERE`

- Explicit quadratures `a^2=tau^2+K`, `b^2=(tau+delta)^2-K` on expanding branches.
- Explicit endpoint family `B_delta(a)`.
- Direct recovery of both radiation first integrals.
- The invariant relative-origin expression `delta=sqrt(b^2+K)-sqrt(a^2-K)`.
- Common-point condition `2 delta tau+delta^2=2K`.
- No common point for `delta=0,K>0`; at most one for fixed nonzero `delta`.
- Sheet-label exchange sends the integration-constant difference `delta` to `-delta`.

## `REFUTED`

- The radiation first integrals uniquely determine the one-parent endpoint reconstruction.  They leave the relative-origin modulus `delta` unfixed.

## `CONJECTURE`

- The Born/soldering/JSG/global structure fixes `delta` without adding an independent gravitational Cauchy datum.

## `OPEN`

- Determine the physical/global selection law for `delta`.
- Match to the matter/dust branch and the radiation-to-matter transition.
- Lift the explicit endpoint relation into the full source-target/Cartan one-parent field theory.
