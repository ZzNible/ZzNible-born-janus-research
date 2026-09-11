# Local relative-amplitude selector reactivation no-go

**Date:** 2026-09-11

## Executive result

A tempting repair is to let the primordial interaction switch itself off when the deck-even relative amplitude
\[
Y=\cosh(\sigma/2)-1
\]
reaches a finite threshold. This can produce a mathematically clean one-time exit along a monotone primordial trajectory. It fails as a universal **local** phase selector, because the fixed-era vacuum also contains configurations arbitrarily close to `Y=0` (Minkowski and weak-field Schwarzschild/Kerr regions).

Any local algebraic rule that is active near `Y=0` strongly enough to destabilize the primordial symmetric state is therefore active again near late weak-field symmetric configurations unless another invariant or history label distinguishes the phases.

**Status:** `PROVED_HERE`; this sharpens the previous Schwarzschild 2PM falsifier.
## 1. Local theorem near the symmetric locus

Let a derivative-free deck-even interaction be
\[
S_{int}=\int \nu_{parent}\,F(Y),
\qquad Y\ge0,
\]
with `F` continuous and sufficiently differentiable near `Y=0`. Since `Y=O(q^2)`, a primordial linear instability requires a nonzero coefficient of `Y`:
\[
F(Y)=F(0)+F_1Y+O(Y^2),\qquad F_1\neq0,
\]
with the appropriate sign after the action/potential convention is fixed.

The same Taylor coefficient is a local property of the action at every spacetime point whose readout pair approaches `Y=0`. It cannot know whether that point lies in the primordial generalized-gauge era or in the late fixed-constant vacuum.

Therefore a local `F(Y)` cannot be simultaneously nontrivial in an arbitrarily small primordial neighbourhood of `Y=0` and identically absent in an arbitrarily small late-vacuum neighbourhood of `Y=0`.

**Status:** `PROVED_HERE` by locality and uniqueness of the Taylor germ.
## 2. Why the finite-amplitude free-boundary root does not solve the global selector problem

The stabilized potential can be arranged to vanish at a nonzero primordial amplitude `Y_*`, so a trajectory that reaches `Y_*` can cross to an interaction-free branch with continuous canonical energy. But a purely local rule such as
\[
F_{on}(Y)\;\text{for }Y<Y_*,\qquad F=0\;\text{for }Y\ge Y_*
\]
reactivates whenever later dynamics returns to `Y<Y_*`.

The fixed-era Schwarzschild benchmark has
\[
Y=\cosh(\sigma/2)-1=O((M/r)^2)
\]
in the weak field and therefore enters arbitrarily deeply into the same small-`Y` neighbourhood that had to be active primordially.

Thus a one-way primordial exit based on `Y` requires at least one extra piece of **phase information**: a global/boundary branch label, hysteretic constitutive state, or another gauge-invariant control variable that differs between primordial and fixed eras.

**Status:** `PROVED_HERE` for the reactivation statement; candidate phase-memory mechanisms `CONJECTURE`.

\[
\boxed{\texttt{REFUTED: the relative determinant amplitude alone can serve as a universal local on/off selector while preserving the fixed-era Schwarzschild endpoint.}}
\]