# Lattice-ready trace-stabilization equation for the primordial odd mode

**Date:** 2026-09-12

## Setup

Write the completion-specific primordial relative contribution to the declared odd quadratic channel as
\[
B_{rel}(T)=-2NV\rho\,\kappa(T),
\]
where `kappa>0` denotes destabilizing curvature in this normalization. This is only a parametrization; deriving `kappa` from the one-parent interaction remains open.

For a conformal common second jet with coefficient `c_2`, the exact general-EOS own-sheet contribution derived in the companion note is
\[
B_m=2NV\rho\left[9\Xi_m+c_2\Delta_{tr}\right],
\]
with
\[
\Xi_m=(1+p/\rho)c_s^2-p/\rho,\qquad
\Delta_{tr}=1-3p/\rho.
\]
The bare total quadratic coefficient is therefore
\[
\boxed{
\frac{B_{tot}}{2NV\rho}
=9\Xi_m(T)+c_2\Delta_{tr}(T)-\kappa(T).
}
\]
A continuous marginal crossing must satisfy
\[
\boxed{
9\Xi_m(T_*)+c_2\Delta_{tr}(T_*)=\kappa(T_*).
}
\]

**Status:** `PROVED_HERE` within the declared quadratic benchmark; the physical reduced crossing still requires the constrained Jacobi audit.

If `c_2` and `kappa` are independently fixed by the readout/interaction geometry, this becomes a falsifiable temperature equation using lattice-QCD thermodynamics. If no solution exists in the transition interval, the trace-stabilization route is refuted.
