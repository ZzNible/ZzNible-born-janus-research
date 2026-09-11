# Weyl-compensated half-determinant parent and freezeout no-go

**Date:** 2026-09-11

## Executive result

A zero-DOF diagonal scale compensator can supply exactly the missing weight `-4` without a second gravitational kinetic sector. In first-order form the construction is especially economical.

Introduce one common scalar compensator `phi` and the local rescaling
\[
e^I\mapsto \Omega e^I,\qquad \phi\mapsto \Omega^{-1}\phi,
\qquad \omega^{IJ}\mapsto\omega^{IJ}.
\]
Then
\[
\phi^2 e^I\wedge e^J\wedge R^{KL}[\omega]
\]
is pointwise invariant. On every patch `phi!=0`, the gauge `phi=phi_0` reduces this sector to ordinary one-parent Holst gravity with a rescaled Newton constant.
**Status:** `PROVED_HERE` for the local invariance and gauge-equivalence statement; interpreting the Janus generalized scaling as this local Weyl redundancy is `CONJECTURE`.

The compensator carries no independent physical scalar on such a regular gauge patch: one added configuration variable is accompanied by one added local gauge generator. A complete Cartan/Holst Dirac count with the existing graph/localizer block is still required.

## 1. Exact weight-minus-four coefficient

The scalar
\[
\boxed{\mu_\phi:=\lambda\phi^4}
\]
has diagonal scale weight `-4`. If `phi` is identified kinematically with the inverse Planck length, then the coherent Janus scaling `ell_P proportional A` gives
\[
\phi\propto A^{-1},\qquad \mu_\phi\propto A^{-4}.
\]
Thus the required primordial radial weight appears without inserting an external spacetime-dependent coupling.

**Status:** `PROVED_HERE` for the weight and scaling; Planck-compensator identification `CONJECTURE`.
## 2. Half-determinant interaction

Let
\[
\nu_0:=\sqrt{\nu_+\nu_-},\qquad
\sigma:=\log(\nu_+/\nu_-).
\]
Under the common rescaling, `nu_0 -> Omega^4 nu_0` while `sigma` is invariant. Under the deck, `sigma -> -sigma`.

Therefore
\[
\boxed{S_{1/2}=\frac23\int \nu_0\,\phi^4\left[1-\cosh(\sigma/2)\right]}
\]
is simultaneously common-Diff invariant, deck-even and diagonal-scale invariant.

It contains no second curvature term and no direct matter field. Its first variation in the relative direction vanishes at `sigma=0`, so it leaves the already-fixed linear Janus signed source unchanged.

**Status:** `PROVED_HERE` for these symmetry properties. The interaction itself is an invented completion term.
## 3. Exact recovery of the 2007 relative potential profile

In homogeneous common-time gauge,
\[
\nu_0=N A^3,\qquad \sigma=6q.
\]
Choose the generalized-scale gauge representative `phi=A^{-1}`. Then
\[
L_{1/2}^{hom}=\frac{2N}{3A}\left[1-\cosh(3q)\right].
\]
This is exactly the relative potential profile reconstructed from the full CITV 2007 odd equation.

Hence the old nonlinear relative force can be embedded, at the potential/readout level, into a one-parent, one-Diff, deck-even, scale-compensated interaction with no second Einstein-Hilbert/Holst kinetic term.

**Status:** `PROVED_HERE` as exact minisuperspace potential matching. It does **not** prove that the current one-parent reduced kinetic term for the relational odd observable equals the old 2007 kinetic term.
## 4. Exact TT blindness of the interaction

For symmetric exponential readouts, the determinant log-ratio is proportional to `tr X`. Thus any pure traceless hard mode has `sigma=0` exactly. The interaction has no primitive TT mass term in this chart.

This is stronger than the earlier Frobenius-norm invariant `tr(K^T K)`, which also sees TT.

**Status:** `PROVED_HERE` within the exponential trace/traceless split. Constraint-mediated higher-order TT feedback remains `OPEN`.

## 5. The compensator cannot by itself switch the interaction off

If `phi` is a pure local scale compensator, its value is gauge. Statements such as `phi is varying` versus `phi is constant` are not gauge-invariant phase labels.

Moreover any local algebraic switch `s(phi)` multiplying a scale-invariant action is itself invariant under `phi -> Omega^-1 phi` only if it is constant on the nonzero gauge orbit. Therefore `phi` alone cannot provide a physical primordial-on / fixed-era-off selector while the local scale redundancy is exact.

**Status:** `PROVED_HERE` on a connected nonzero compensator orbit.
Hence
\[
\boxed{\texttt{REFUTED: freezing a pure generalized-scale gauge compensator is a physical mechanism that switches off }S_{1/2}.}
\]

A viable switch must depend on an additional gauge-invariant quantity: e.g. a parent curvature/constraint scalar whose derivative order is controlled, a zero-DOF relational clock/localizer invariant, or a global/boundary datum. A new propagating order parameter is not minimal.

## 6. What this does and does not solve

The construction now solves four algebraic requirements simultaneously: correct deck parity, exact old-2007 hyperbolic profile, generalized-scale weight `-4`, and primitive TT blindness.

It does not yet solve the decisive dynamical requirements: the reduced odd kinetic norm, full scalar/HDA closure after coupling the compensator to the existing source-target localizer, the physical activation/freezeout invariant, and the radiation junction.

The next falsifier is therefore sharp: perform the first-order Dirac/HDA reduction of the Weyl-compensated graph master and verify that the compensator gauge constraint remains first class and that the determinant interaction does not create an extra scalar pole.