# Shared-K lapse and proper-time acceleration flip in FLRW

**Date:** 2026-09-02

This note follows the CMC-Yamabe midpoint scalar reflection with the lapse reconstruction forced by sharing the same physical mean curvature `K` between the two metric readouts.

The central result is that the Yamabe midpoint reflection, which fails to reverse the sign of `d^2b/dt^2` with a common coordinate time, **does reverse the sign of the minus proper-time acceleration** near the Milne regime once the minus lapse is fixed by the common-`K` condition. This provides a concrete corrected-completion mechanism distinct from the published Janus common-chronological-marker equations.

All substantive claims use the project status vocabulary.

---

## 1. Spatial midpoint result recalled

For hyperbolic FLRW plus data

\[
q^+_{ij}=a^2\gamma^{(-1)}_{ij},
\qquad
N_+=1,
\qquad
v:=\dot a>0,
\]

and common CMC scalar

\[
K=-3H_+=-3\frac{v}{a},
\]

the CMC-Yamabe midpoint reflection gives exactly

\[
\boxed{b=\frac{a}{v^2}}.
\]

Status: prior/current `PROVED_HERE`.

For a barotropic plus branch write

\[
v^2=1-s,
\qquad
s=\lambda a^{-n},
\qquad
n=1+3w>0.
\]

Then

\[
\dot v=\ddot a=\frac{ns}{2a}.
\]

Status: `PROVED_HERE` under the barotropic FLRW branch assumption.

The coordinate-time derivative of `b` is

\[
\boxed{
\dot b=\frac{1-(n+1)s}{(1-s)^{3/2}}
}
\]

and with common coordinate time its second derivative is positive for dust and radiation on `0<s<1`, so common-time opposite acceleration fails.

Status: prior `PROVED_HERE` / exact published common-time benchmark `REFUTED`.

---

## 2. Common physical K fixes the minus lapse

Let the minus spacetime readout be

\[
ds_-^2=-N_-^2dt^2+b^2(t)d\Sigma_{-1}^2.
\]

Its mean curvature is

\[
K_-=-3\frac{1}{N_-}\frac{\dot b}{b}.
\]

If the two readouts share the same physical CMC scalar `K`, then

\[
K_-=K_+=-3\frac{\dot a}{a}
\]

with `N_+=1`.

Therefore the minus lapse is not free:

\[
\boxed{
N_-=rac{H_b^{(t)}}{H_a^{(t)}}
=\frac{(\dot b/b)}{(\dot a/a)}.
}
\]

Status: `PROVED_HERE` as a kinematic consequence of common `K`.

Using `b=a/v^2`, this simplifies to

\[
\boxed{N_-=v\dot b.}
\]

For `v^2=1-s`,

\[
\boxed{
N_-=
\frac{1-(n+1)s}{1-s}.
}
\]

Status: `PROVED_HERE`.

Thus the common-`K` readout is future-oriented with positive lapse only on

\[
\boxed{s<\frac1{n+1}}.
\]

At `s=1/(n+1)`, `N_-=0` and the shared-CMC time coordinate degenerates.

Status: `PROVED_HERE`.

For dust this threshold is `s=1/2`; for radiation it is `s=1/3`.

---

## 3. Minus proper-time velocity

Define minus proper time by

\[
d\tau_-=N_-dt.
\]

Then

\[
\frac{db}{d\tau_-}=\frac{\dot b}{N_-}.
\]

Using `N_-=v\dot b`, one obtains the exact simplification

\[
\boxed{
\frac{db}{d\tau_-}=\frac1v
=\frac1{\sqrt{1-s}}.
}
\]

Status: `PROVED_HERE`.

Thus, even though `d^2b/dt^2` has the same sign as the plus acceleration for the natural midpoint readout, the physical minus expansion rate is measured with a nontrivial lapse fixed by the shared CMC geometry.

---

## 4. Minus proper-time acceleration

Differentiate once more:

\[
\frac{d^2b}{d\tau_-^2}
=\frac1{N_-}\frac{d}{dt}\left(\frac1v\right)
=-\frac{\dot v}{N_-v^2}.
\]

Since

\[
\dot v=\frac{ns}{2a},
\qquad
v^2=1-s,
\qquad
N_-=rac{1-(n+1)s}{1-s},
\]

we obtain

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=-\frac{ns}{2a\,[1-(n+1)s]}.
}
\]

Status: `PROVED_HERE`.

Hence throughout the future-oriented shared-CMC domain

\[
0<s<\frac1{n+1},
\]

one has

\[
\boxed{
\frac{d^2a}{dt^2}>0,
\qquad
\frac{d^2b}{d\tau_-^2}<0.
}
\]

Status: `PROVED_HERE`.

Therefore the natural CMC-Yamabe reflection **does realize opposite physical acceleration signs** when each metric is evaluated in its own proper time, at least locally near the Milne regime.

Status: `PROVED_HERE` for the reduced FLRW construction.

---

## 5. Dust and radiation formulas

### Dust (`n=1`)

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=-\frac{s}{2a(1-2s)}<0
}
\]

for `0<s<1/2`.

Status: `PROVED_HERE`.

### Radiation (`n=2`)

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=-\frac{s}{a(1-3s)}<0
}
\]

for `0<s<1/3`.

Status: `PROVED_HERE`.

Thus the same spatial readout and same lapse principle handle dust and radiation without an EOS-dependent readout. The EOS enters only through the plus-sector evolution parameter `n`.

Status: `PROVED_HERE` at reduced FLRW level.

This does **not** reproduce the published Janus equations in their common chronological marker `x^0`; it defines a corrected completion with different physical time assignments for the two readouts.

Status: `PROVED_HERE` as a scope distinction.

---

## 6. Relation to JSG/PT intuition

The JSG source audit gives the nonuniform PT grading

\[
P^\mu\to-P^\mu,
\qquad
J^{\mu\nu}\to J^{\mu\nu},
\]

and antichronous components reverse the time/energy orientation.

Status: `SOURCE_JANUS`.

The shared-CMC lapse reconstruction does not by itself prove that `N_-` is the JSG antichronous lapse, but it shows concretely that a nontrivial relative time parametrization can carry the sign reversal that the spatial metric readout alone failed to produce.

Status: `CONJECTURE` as a JSG interpretation; reduced kinematics `PROVED_HERE`.

---

## 7. New obstruction: lapse degeneracy

The minus lapse

\[
N_-=rac{1-(n+1)s}{1-s}
\]

vanishes at

\[
s=\frac1{n+1}.
\]

At that point the shared-CMC coordinate system ceases to define a regular future-oriented minus time.

Status: `PROVED_HERE`.

Therefore the present construction is only a **local weak/late-time branch** around `s=0` unless a different foliation continuation exists.

Status: `PROVED_HERE` for this lapse choice.

Crossing the zero while retaining a Lorentzian future-oriented metric with the same CMC clock is not allowed without changing orientation/branch.

Status: `PROVED_HERE`.

Whether the zero can be interpreted as a JSG branch/orientation transition rather than a physical pathology is

\[
\boxed{\texttt{CONJECTURE}}.
\]

---

## 8. What this result rescues and what it does not

It rescues the following possibility:

\[
\boxed{
\text{one natural CMC-Yamabe spatial reflection}
+\text{one shared physical }K
+\text{derived relative lapse}
}
\]

can give opposite physical FLRW accelerations for dust and radiation near Milne without an EOS-dependent metric readout.

Status: `PROVED_HERE` at minisuperspace level.

It does not yet prove:

- the full CMC lapse-preservation elliptic equation in 3+1 for both readouts;
- nonlinear matter backreaction consistency;
- preservation of the second-class scalar pair;
- global continuation through `N_-=0`;
- exact published Janus common-time cosmology;
- a field-theoretic action producing the entire readout/lapse pair.

Status: all remain `CONJECTURE` / open.

---

## 9. Next decisive test

The next calculation must derive the lapse pair from the full 3+1 CMC-preservation equation

\[
\dot K
=-D^2N+N\left(K_{ij}K^{ij}+4\pi G(\rho+S)\right)+\beta^iD_iK
\]

(up to convention signs), with the minus metric treated as a composite readout and all chain-rule reactions included.

The key question is whether the homogeneous ratio

\[
N_-/N_+=H_b/H_a
\]

emerges from one parent scalar/foliation system rather than being imposed as a second independent lapse condition.

Status: `CONJECTURE` / current frontier.
