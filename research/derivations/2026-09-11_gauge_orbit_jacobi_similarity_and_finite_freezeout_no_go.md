# Gauge-orbit Jacobi similarity and finite-freezeout no-go

**Date:** 2026-09-11

## Executive result

If the full primordial parent equations are exactly equivariant under the generalized-scale group and the background evolution is only motion along one connected generalized-gauge orbit, then the physical Jacobi operators at different points of that orbit are related by the tangent representation of the gauge map. After expressing rates in a gauge-invariant relational clock, their dimensionless spectra are conjugate.

Therefore the sign of a physical odd instability cannot change at a finite point of the same exact gauge orbit. In particular, an unstable relative mode cannot dynamically become stable merely because the dimensional representatives `c,G,h,m,...` approach constant coordinate values.

A finite physical freezeout requires at least one transverse gauge-invariant datum, a genuine breakdown/change of the effective equations, or a boundary/junction condition.

**Status:** `PROVED_HERE` under the explicit equivariance/regularity hypotheses below.## 1. Equivariant field equations

Let the equations be `F[y]=0` and let `g_s` denote the generalized-scale action. Assume
\[
F[g_s y]=R_s F[y],
\]
with `R_s` invertible on the equation bundle. If `y_0` is a solution, every `y_s=g_s y_0` is also a solution.

Differentiate with respect to a perturbation `delta y` at `y_s`. Writing `T_s=Dg_s`,
\[
DF[y_s]T_s=R_s DF[y_0].
\]
Hence
\[
\boxed{DF[y_s]=R_s DF[y_0]T_s^{-1}.}
\]
This is the exact covariance relation for the Jacobi operator before gauge reduction.

**Status:** `PROVED_HERE` by differentiating equivariance.## 2. Action/Hessian version: inertia is invariant

Assume more strongly that the reduced physical action is invariant on the connected gauge orbit,
\[
S[g_s y]=S[y],
\]
and evaluate at a stationary solution. For physical perturbations `u,v`,
\[
H_s(T_su,T_sv)=H_0(u,v),
\]
so in matrix/operator notation
\[
\boxed{H_s=T_s^{-T}H_0T_s^{-1}.}
\]
This is a congruence, not merely a numerical equality of coefficients. By Sylvester's law of inertia, on every finite-dimensional regular reduction (and mode-by-mode on a controlled spectral decomposition) the numbers of positive, negative and zero directions are unchanged under invertible `T_s`.

Thus a negative physical odd Hessian cannot become nonnegative at a finite regular point by moving only along the same exact gauge orbit.

**Status:** `KNOWN_THEOREM` (Sylvester inertia) plus `PROVED_HERE` application.## 3. Operational-clock version

Let `N` be a relational cycle count invariant under the generalized scaling up to positive affine normalization. Let a reduced physical perturbation obey
\[
\frac{du}{dN}=A(N)u.
\]
If evolution in `N` is only the representation of a gauge orbit, then the reduced flow matrices at gauge-related points differ by an invertible change of physical coordinates. The sign of a Lyapunov/Jacobi exponent cannot switch merely because one dimensional representative such as `c(t)` or `h(t)` is written in a gauge that tends to a constant.

A genuine switch therefore requires the reduced physical generator itself to depend on a gauge-invariant control that changes along the history, or a change of dynamical law at a boundary.

**Status:** `PROVED_HERE` at the level of regular finite-dimensional reduced flow / mode-by-mode linear system.

## 4. Consequence for the source freezeout statement

The source statement that the strong asymmetry grows through a variable-constants instability and ceases when the constants stabilize cannot be realized by a parent in which (i) the variable-constants evolution is pure generalized gauge and (ii) the instability term is itself exactly invariant under that same gauge, with no additional physical control.

\[
\boxed{\texttt{REFUTED: exact pure generalized-gauge evolution alone can both generate and later shut off the physical odd instability.}}
\]

Minimal escapes are: a transverse physical state variable already present in the matter sector, a change of constitutive law/effective theory, a gauge-invariant relational boundary criterion, or a singular/nonregular endpoint where the regular-orbit theorem ceases to apply.

No new propagating field is required by this theorem.