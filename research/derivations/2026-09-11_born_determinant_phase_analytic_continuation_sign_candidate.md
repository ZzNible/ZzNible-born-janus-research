# Born determinant-phase analytic continuation as a sign candidate

**Date:** 2026-09-11

## Scope

This note explores a possible origin of the negative primordial trace Hessian without adding a second kinetic spin-2. It is a mathematical completion candidate, not a published Janus mechanism.

The current source-target construction already supplies the real relative volume scalar

\[
\sigma:=\log(\nu_+/\nu_-)=6q
\]

on common-lapse FLRW. The older Born/complex line suggests comparing a real determinant modulus `e^sigma` with a compact determinant phase `e^{i theta}` through the local analytic continuation

\[
\boxed{\theta\leftrightarrow i\sigma.}
\]

Only the algebraic consequences of this continuation are proved here.## 1. Stable compact phase becomes unstable real modulus

Take the minimal even periodic compact potential

\[
V_c(\theta)=\Lambda(1-\cos\theta),\qquad \Lambda>0.
\]

It has a stable minimum at `theta=0` with

\[
V_c''(0)=\Lambda>0.
\]

Under `theta=i sigma`,

\[
\boxed{V_c(i\sigma)=\Lambda(1-\cosh\sigma)=-2\Lambda\sinh^2(\sigma/2).}
\]

Thus the real direction has negative quadratic curvature:

\[
V_c(i\sigma)=-\frac{\Lambda}{2}\sigma^2+O(\sigma^4).
\]

**Status:** `PROVED_HERE` as complex analysis/algebra.## 2. Relation to the Janus relative logarithm

On common-lapse FLRW, `sigma=6q`, so

\[
\boxed{V_c(i\sigma)=\Lambda(1-\cosh 6q)=-18\Lambda q^2+O(q^4).}
\]

Therefore a positive compact-phase stiffness produces a negative real-volume Hessian without a negative kinetic term.

In the conditional four-density matching of the companion note, the old 2007 target is `mu=-3A^-4` multiplying `q^2`. Matching the quadratic coefficient would require

\[
\boxed{\Lambda(A)=\frac1{6}A^{-4}}
\]

in that normalization.

**Status:** `PROVED_HERE` as coefficient matching; physical identification of `Lambda` is `CONJECTURE`.## 3. What this does and does not solve

The sign flip is attractive because it acts on the determinant/trace sector selected by the volume ratio rather than on the full traceless spin-2 norm. It is therefore compatible with the scalar-selective `I_4` construction at quadratic order.

But three gaps remain:

1. the current canonical repository has not derived the determinant phase as a physical variable of the one-parent Cartan/Holst master;
2. analytic continuation alone does not determine the positive coefficient `Lambda(A)`;
3. `1-cosh sigma` is unbounded below on the real line, so it cannot be the complete nonlinear potential without a finite-domain transition, additional even terms, or a contour/real-form restriction.

Thus

\[
\boxed{\texttt{CONJECTURE: a compact Born determinant-phase stiffness is the geometric origin of the primordial negative relative Hessian.}}
\]

The only `PROVED_HERE` statement is the local sign reversal under analytic continuation.