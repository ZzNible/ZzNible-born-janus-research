# Homogeneous lapse PASS and freeze-out switch no-go for the determinant candidate

**Date:** 2026-09-11

## Executive result

The determinant-ratio candidate passes a nontrivial homogeneous scalar-constraint test in the audited common-time Janus gauge, but it exposes a new freeze-out problem.

In the source common-time FLRW gauge,

\[
N_+=N_-=N,
\qquad \sqrt{q_+}=a_+^3,
\qquad \sqrt{q_-}=a_-^3.
\]

Therefore

\[
\nu_0=N(a_+a_-)^{3/2}=NA^3,
\qquad
\Phi=\frac16\log\frac{a_+^3}{a_-^3}=q.
\]

Hence

\[
\boxed{L_V^{hom}=N A^3\mu(A)\,V(q)}
\]

is exactly linear in the parent lapse `N` on this source benchmark.**Status:** `PROVED_HERE` using the already-audited same-vector FLRW descriptor relation.

Thus the determinant interaction does not by itself turn the homogeneous parent lapse into an auxiliary algebraic variable. This is only a minisuperspace PASS; it does not replace the full nonhomogeneous HDA test.

## 1. Primordial scaling

If the Planck compensator obeys

\[
\mu_{prim}(A)\propto A^{-4},
\]

then

\[
L_V^{hom}\propto N A^{-1}V(q).
\]

This is exactly the radial scaling required by the 2007 Jacobi benchmark.

**Status:** `PROVED_HERE` as a scaling identity.

## 2. What happens if the same interaction survives after constants freeze

In the fixed-constant regime the source has `h,G,c` constant, hence any Planck-length compensator built only from those constants becomes constant rather than continuing as `A^{-4}`.

If the same determinant potential remains present with nonzero constant coefficient `mu_f`, then

\[
\boxed{L_V^{hom}\sim N A^3\mu_f V(q).}
\]

Its extensive coefficient grows as the physical volume rather than decaying like `A^{-1}`.

**Status:** `PROVED_HERE`.Therefore a persistent determinant potential with a Planck compensator does **not** automatically switch itself off when the variable constants freeze. On the contrary, once `mu` freezes to a nonzero constant its homogeneous contribution scales extensively with `A^3`.

\[
\boxed{\texttt{REFUTED: freezing the variable constants alone automatically removes the determinant instability.}}
\]

A genuine activation factor `s` with

\[
s_{prim}\neq0,\qquad s_{fixed}=0
\]

is required if this candidate is to reproduce the source transition to the classical fixed-constant radiation regime.

## 3. The switch cannot be the rate of a pure gauge quantity without extra structure

If the variable constants are literally a generalized-gauge phenomenon, a coordinate/gauge rate such as

\[
\frac{d}{dt}\log \ell_P
\]

is not by itself a gauge-invariant physical scalar. A physical switch cannot be defined solely as 'the constants are changing' unless the theory also specifies the relational clock/congruence and a gauge-invariant criterion for the phase boundary.

**Status:** `PROVED_HERE` as a gauge-invariance requirement.

Hence the surviving switch candidates are narrower: a scalar built from the already-existing parent geometric/constraint data, a zero-DOF clock/localizer invariant, or a global/boundary transition datum. A new propagating order-parameter field would violate minimality unless independently forced by the constraint analysis.