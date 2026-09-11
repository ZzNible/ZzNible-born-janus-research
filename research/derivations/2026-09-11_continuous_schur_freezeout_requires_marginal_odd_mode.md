# Continuous Schur freezeout requires a marginal odd mode

**Date:** 2026-09-11

## Executive result

Assume the reduced physical odd quadratic Hamiltonian is
\[
H_{odd}^{(2)}=\frac12 A(C)P^2+\frac12 B_{eff}(C)Q^2,
\qquad A(C)>0,
\]
where `C` is a gauge-invariant constitutive control already present in the parent and `B_eff` is the regular Schur-reduced Hessian.

If the primordial phase is unstable, `B_eff(C_i)<0`, and the fixed-radiation phase is stable/non-tachyonic, `B_eff(C_f)>0`, with `B_eff` continuous along the physical transition, then there exists `C_*` such that
\[
\boxed{B_{eff}(C_*)=0.}
\]

**Status:** `KNOWN_THEOREM` / intermediate value theorem applied to the reduced Hessian.## 1. Linear consequence

Hamilton's equations give
\[
\dot Q=A(C)P,\qquad \dot P=-B_{eff}(C)Q.
\]
If coefficients vary slowly compared with the local odd time scale, the instantaneous eigenvalues satisfy
\[
\lambda^2=-A(C)B_{eff}(C).
\]
Hence `B_eff<0` gives one growing and one decaying real direction, `B_eff>0` gives an oscillatory/stable pair, and at the crossing
\[
\boxed{\lambda(C_*)=0.}
\]
The smooth switch necessarily passes through a marginal odd mode.

**Status:** `PROVED_HERE` for the frozen-coefficient/local linear system; adiabatic use for a time-dependent transition is conditional.

## 2. Relation to the 2007/2021 slope mismatch

The regular 2007 branch has positive forward logarithmic slope, whereas the audited radiation sensitivity has negative slope. If the physical readout coefficient is continuous, it must turn over before or at the transition. A continuous Hessian sign crossing provides a concrete dynamical mechanism for that turnover rather than hiding it in a time reparametrization.

**Status:** `PROVED_HERE` as a compatibility requirement; actual Janus realization `CONJECTURE`.