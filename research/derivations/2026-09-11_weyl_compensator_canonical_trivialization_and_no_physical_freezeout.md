# Weyl-compensator canonical trivialization and no-physical-freezeout theorem

**Date:** 2026-09-11

## Executive result

The diagonal scale compensator introduced in the previous pass can be audited exactly. On every patch `phi!=0`, define the scale-invariant coframe
\[
\widetilde e^I:=\phi e^I.
\]
With `omega` inert under the local scale redundancy,
\[
\phi^2 e^I\wedge e^J\wedge R^{KL}[\omega]
=\widetilde e^I\wedge\widetilde e^J\wedge R^{KL}[\omega].
\]
Thus the Weyl-compensated first-order gravitational action is exactly ordinary one-parent Holst gravity written with a redundant pair `(e,phi)`.

**Status:** `PROVED_HERE` by invertible field redefinition on `phi!=0`.
## 1. Readout sector in invariant variables

Assume the two readout coframes transform homogeneously under the same diagonal scale redundancy and define
\[
\widetilde e_\sigma:=\phi e_\sigma.
\]
Then their volume densities obey
\[
\nu_\sigma=\phi^{-4}\widetilde\nu_\sigma,
\qquad
\nu_0\phi^4=\sqrt{\widetilde\nu_+\widetilde\nu_-},
\]
while
\[
\sigma=\log(\nu_+/\nu_-)=\log(\widetilde\nu_+/\widetilde\nu_-).
\]
Therefore the half-determinant interaction becomes independent of `phi` exactly.
Explicitly,
\[
S_{1/2}=\frac23\int\sqrt{\widetilde\nu_+\widetilde\nu_-}\,
\left[1-\cosh\!\left(\frac12\log\frac{\widetilde\nu_+}{\widetilde\nu_-}\right)\right].
\]

**Status:** `PROVED_HERE` under Weyl-equivariance of the readout graph.

Thus the compensator supplies no physical coupling profile by itself. The apparent `phi^4~A^-4` coefficient in a source gauge is the gauge representation of a coefficient that is constant in the invariant coframes.

## 2. Canonical consequence

In variables `(widetilde e,omega;phi)`, the gravitational plus determinant action is independent of `phi`. Hence the momentum conjugate to `phi` is constrained,
\[
\boxed{p_\phi\approx0,}
\]
and preservation gives no independent secondary equation from this sector:
\[
\dot p_\phi=-\partial H/\partial\phi=0.
\]
The constraint generates the redundant local scale coordinate. Gauge fixing `phi=phi_0` removes the pair `(phi,p_phi)` and leaves the one-parent Holst/readout system.
**Status:** `PROVED_HERE` locally on the regular nonzero-compensator patch. This is the explicit no-extra-scalar result for the compensator itself; it does not replace the already-open Dirac audit of the full reconstruction/localizer.

## 3. Strong freezeout no-go

Because `phi` disappears from every gauge-invariant expression after passing to `widetilde e`, no physical observable can distinguish a gauge in which `phi` varies from one in which `phi` is constant. Therefore a phase boundary defined solely by `dot phi=0`, `dot ell_P=0`, or equivalent compensator gauge data is not physical.

\[
\boxed{\texttt{REFUTED: a pure Weyl/Stueckelberg compensator can both preserve the generalized-scale gauge and physically switch the primordial interaction off when the constants freeze.}}
\]

A genuine switch requires an additional gauge-invariant control not removable with `phi`: a reduced relational clock invariant, a curvature/constraint invariant with a healthy derivative audit, or a global/boundary datum.

## 4. Interpretation of the 2007 `A^{-4}` match

In the source gauge `phi~A^{-1}`, the determinant coefficient appears as `A^{-4}` and reproduces the old 2007 radial weight. In invariant variables this time dependence is absent. Therefore the `A^{-4}` agreement is a covariance/gauge-consistency check, not a derivation of a physical running coupling.

**Status:** `PROVED_HERE`.

This correction prevents overinterpreting the Planck-compensator match.