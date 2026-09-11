# Nonstationary constrained cosmology: Jacobi flow, not a static bordered Hessian, is the final instability object

**Date:** 2026-09-12

## Executive correction

The bordered Hessian `D^2H-lambda^a D^2F_a` is the correct second variation at a constrained stationary point. A primordial FLRW background is instead a nonstationary constrained trajectory. Therefore a pointwise bordered-Hessian sign is not, by itself, the final gauge-invariant instability criterion for OQ-050/OQ-051.

For a generally covariant parent with canonical action
\[
S=\int dt\,[p\dot q-NC-\lambda^A G_A],
\]
the physical perturbation problem is obtained by linearizing the equations, imposing the linearized constraints/gauge conditions, and quotienting gauge directions along the full background trajectory.

**Status:** `KNOWN_THEOREM` / standard constrained Hamiltonian variational theory.
After regular gauge fixing and constraint elimination, one physical odd canonical pair `u=(Q,P)^T` obeys a linear Hamiltonian system
\[
\dot u=A(t)u,
\qquad
A(t)=J_2 H_2(t),
\]
where `H_2(t)` is the symmetric reduced quadratic Hamiltonian matrix and `J_2` the canonical symplectic matrix. Hence
\[
\operatorname{tr}A(t)=0
\]
in canonical time, and the exact propagator is the time-ordered symplectic fundamental matrix
\[
\boxed{\Phi(t,t_0)=\mathcal T\exp\!\int_{t_0}^{t}A(s)ds.}
\]

**Status:** `KNOWN_THEOREM` / direct linear Hamiltonian theory.
Pointwise eigenvalues of `A(t)` or signs of `H_2(t)` are generally insufficient when `[A(t_1),A(t_2)]!=0`. A positive instantaneous oscillator can have parametric growth, while a finite interval with hyperbolic instantaneous generator need not yield asymptotic growth after subsequent evolution.

Therefore the invariant finite-interval amplification diagnostic is a singular value / Lyapunov exponent of the physical propagator (with the physical norm fixed), or equivalently the coefficient of the reduced second-order Jacobi equation after a declared canonical/clock choice.

**Status:** `KNOWN_THEOREM`; application to the primordial Janus problem `PROVED_HERE` as a scope correction.

The previously proved turnover theorem remains valid for a declared second-order scalar Jacobi equation `f''+Gamma f'+Omega^2 f=0`: a positive `f` cannot undergo its first maximum while `Omega^2<0`. What is refuted is the stronger inference that every physical freezeout must be diagnosed by a static potential Hessian crossing in arbitrary canonical coordinates.
