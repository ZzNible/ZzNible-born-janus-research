# K-clock turning point is not a metric singularity

**Date:** 2026-09-02

This note follows the homogeneous KG scalar-rank calculation for the reciprocal Born/Yamabe candidate. The previous pass found backgrounds where

\[
\mathcal G:=\{K,\mathcal C_B\}=0.
\]

The present pass determines what that zero means dynamically. The key result is that, on the homogeneous branch and with proper plus time, all readout variables can remain finite and the zero corresponds first to a turning point of the CMC clock `K`, not automatically to a curvature or metric singularity.

All important statements use the project status vocabulary.

---

## 1. Homogeneous evolution in proper plus time

Use the current candidate

\[
q_- = u^8q,
\qquad
N_-=-u^{-4}N,
\]

with homogeneous hyperbolic CMC data. Choose the plus proper-time parametrization

\[
\boxed{N=1.}
\]

Status: gauge/time-label choice within the homogeneous parent evolution.

The Hamilton equation for the mean curvature is then

\[
\boxed{\frac{dK}{d\tau_+}=\mathcal G}
\]

where `mathcal G={K,C_B}` is the coefficient derived in the previous note.

Status: `PROVED_HERE`.

For minus-only homogeneous KG backgrounds,

\[
\boxed{
\mathcal G
=\frac3{a^2}\left[1+\frac{s}{2}(3w_- -1)\right],
}
\]

with

\[
s=1-\frac{a^2K^2}{9},
\qquad
0<s<1.
\]

Status: prior `PROVED_HERE`.

At

\[
\boxed{s_*=\frac2{1-3w_-}},
\qquad w_-<-\frac13,
\]

one has

\[
\boxed{\mathcal G=0.}
\]

Status: prior `PROVED_HERE`.

---

## 2. Finite readout data at the rank-loss surface

At every such root one has

\[
0<s_*<1.
\]

Therefore

\[
\boxed{
v^2=1-s_*>0}
\]

and

\[
\boxed{K^2=\frac{9(1-s_*)}{a^2}}
\]

is finite and nonzero for finite positive `a`.

Status: `PROVED_HERE`.

The homogeneous Yamabe factor is

\[
\boxed{u^4=\frac1{v^2}=\frac1{1-s_*}},
\]

so `u` is finite and positive.

Status: `PROVED_HERE`.

With plus proper time `N=1`, the reciprocal lapse is

\[
\boxed{N_-=-u^{-4}=-(1-s_*)}
\]

and is likewise finite and nonzero.

Status: `PROVED_HERE`.

The minus spatial scale factor is

\[
\boxed{b=u^4a=\frac{a}{1-s_*}},
\]

also finite and positive.

Status: `PROVED_HERE`.

Hence neither `q_-` nor the lapse magnitude degenerates merely because `mathcal G=0`.

Status: `PROVED_HERE`.

---

## 3. The zero is a turning point of the CMC clock

At the root,

\[
\frac{dK}{d\tau_+}=0.
\]

If

\[
\boxed{\left.\frac{d\mathcal G}{d\tau_+}\right|_*\neq0,}
\]

then locally

\[
\boxed{
K(\tau_+)=K_*+
\frac12\dot{\mathcal G}_*(\tau_+-\tau_*)^2
+O((\tau_+-\tau_*)^3).
}
\]

Status: `PROVED_HERE` under the nondegenerate-root hypothesis.

Thus `K` has an ordinary local extremum and ceases to be a monotonic time variable across the surface.

Status: `PROVED_HERE`.

If one insists on using York/CMC time itself as the coordinate label,

\[
t=K,
\]

then

\[
\boxed{N_{K\text{-clock}}\propto\frac{d\tau_+}{dK}=\frac1{\mathcal G}}
\]

and the lapse diverges at the turning point.

Status: `PROVED_HERE`.

This divergence is therefore the Jacobian singularity of the coordinate change from regular proper time to the nonmonotonic clock `K`.

Status: `PROVED_HERE`.

---

## 4. What the Dirac-rank loss means

The preferred-foliation gauge/constitutive condition used so far is

\[
\chi=K-\tau(t)\approx0.
\]

Its Dirac partner satisfies

\[
\{\chi,\mathcal C_B[N]\}=\mathcal L_BN,
\]

whose homogeneous zero mode reduces to `N mathcal G`.

Status: prior/current `PROVED_HERE`.

At `mathcal G=0`, the condition `K=tau(t)` fails to provide a good local section of the scalar Hamiltonian flow. Geometrically, the hypersurface `K=const` is tangent to the parent scalar orbit there.

Status: `PROVED_HERE`.

Therefore the statement

> `mathcal G=0` by itself proves a physical instability or spacetime singularity

is

\[
\boxed{\texttt{REFUTED}}.
\]

The correct statement is:

\[
\boxed{\mathcal G=0\ \text{proves failure of }K\text{ as the chosen local clock/second-class section}.}
\]

Status: `PROVED_HERE`.

---

## 5. This does not make the issue irrelevant

In ordinary GR, a gauge-fixing condition may be replaced when it ceases to be a good coordinate choice.

Status: `KNOWN_THEOREM` in constrained Hamiltonian systems.

In the current Born/Janus completion, however, the preferred foliation is not meant to be a disposable gauge choice: the physical readouts `u[q,K]`, `q_-`, and the mixed grading have been built using it.

Status: architecture `CONJECTURE` / current design premise.

Therefore a failure of the `K` clock is not automatically harmless. The completion must specify one of the following:

1. the physical domain ends before `mathcal G=0`;
2. the constitutive foliation is defined by a different scalar clock `chi=F[q,pi,matter]-tau(t)` which remains transverse;
3. the foliation is an atlas of several local clocks/sections with a prescribed transition law, while the metric readout remains invariant under changing the section description.

Status: logical alternatives `PROVED_HERE`; their viability is `CONJECTURE`.

Without such a rule, the current global formulation is incomplete even though the spacetime readouts themselves can remain regular at the turning point.

Status: `PROVED_HERE`.

---

## 6. No immediate TT pathology at the turning point

The previous Dirac pass proved

\[
D_\pi u[\delta\pi^{TT}]=0
\]

and therefore no direct matter-induced modification of the TT momentum Hessian.

Status: prior `PROVED_HERE`.

At a homogeneous `mathcal G=0` point with finite `a,K,u`, none of those identities changes. Thus the rank-loss surface does not by itself create a TT ghost through the explicit readout Hessian.

Status: `PROVED_HERE`.

Whether integrating out the scalar sector near a small nonzero eigenvalue of `mathcal L_B` generates a large nonlocal TT interaction is a separate question and remains open.

Status: `CONJECTURE`.

---

## 7. Near-zero scalar response

Away from the exact zero, solving the scalar/lapse sector involves the inverse

\[
\mathcal L_B^{-1}.
\]

If its lowest eigenvalue `lambda_0` approaches zero while the source has nonzero projection on the corresponding eigenfunction, the constrained scalar response scales as

\[
\boxed{\delta z_{scalar}\sim\lambda_0^{-1}J_{scalar}.}
\]

Status: `KNOWN_THEOREM` / spectral property of an invertible self-adjoint elliptic operator, applied conditionally.

Thus even if the exact `mathcal G=0` surface is only a clock turning point, approaching it can produce large scalar susceptibility in the `K`-fixed representation.

Status: `PROVED_HERE` conditional on nonzero source overlap.

Whether this divergence disappears completely after changing to a regular clock/section is the decisive next test.

Status: `CONJECTURE`.

---

## 8. Revised status of the KG result

The previous statement

> the reciprocal Born/Yamabe candidate globally fails because `mathcal G` can vanish on positive-energy KG backgrounds

is too strong.

Status: `REFUTED` as an unconditional dynamical conclusion.

The corrected result is:

\[
\boxed{
\text{global use of }K\text{ as the unique preferred clock is REFUTED on those backgrounds.}
}
\]

Status: `REFUTED`.

The candidate spacetime readout itself is **not** refuted by this calculation; it remains locally regular at the homogeneous turning point.

Status: `PROVED_HERE`.

---

## 9. Next falsification target

The next high-value test is to replace the clock condition by a nearby transverse scalar clock and verify whether the apparent `1/mathcal G` scalar susceptibility is removed or whether a clock-independent invariant diverges.

A minimal homogeneous test is to use the volume/scale variable as local clock near the turning point, since

\[
\frac{da}{d\tau_+}=v
\]

and at `s_*<1`,

\[
v^2=1-s_*>0.
\]

Thus `a` is locally monotonic even when `K` is not.

Status: `PROVED_HERE`.

If the reduced equations and both metric readouts remain finite when parametrized by `a`, the rank-loss surface is a pure clock-section singularity. If some invariant response still diverges, the candidate has a genuine dynamical pathology.

Status: `CONJECTURE` / next task.
