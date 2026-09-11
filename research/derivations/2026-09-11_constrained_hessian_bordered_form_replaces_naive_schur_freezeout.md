# Constrained Hessian correction: bordered form replaces the naive Schur freezeout criterion

**Date:** 2026-09-11

## Executive result

The previous `lambda_max(R)=1` Schur criterion is exact only when the eliminated block is fixed by stationarity of the same Hamiltonian (or by a regular algebraic auxiliary equivalent to that situation). It is **not** the generic formula for a gravitational Hamiltonian constraint.

For a genuine constraint surface `F=0`, the reduced Hessian contains the second fundamental form of the embedding. The invariant stability object is the Hessian of the augmented functional
\[
\mathcal L=H-\lambda^a F_a
\]
restricted to the tangent space `ker DF`, with multipliers fixed by the constrained stationary background.

**Status:** `KNOWN_THEOREM` / constrained second-variation geometry; application below `PROVED_HERE`.
## 1. One constraint, one physical coordinate

Let `F(x,y)=0` with `F_x != 0`, so locally `x=X(y)`. Then
\[
X'=-\frac{F_y}{F_x},
\]
and differentiating the constraint again gives
\[
X''=-\frac{F_{yy}+2F_{xy}X'+F_{xx}X'^2}{F_x}.
\]
The exact reduced second derivative is
\[
B_{red}=H_{yy}+2H_{xy}X'+H_{xx}X'^2+H_xX''.
\]
**Status:** `PROVED_HERE` by direct differentiation.
At a constrained stationary point there is a multiplier `lambda` such that
\[
H_i=\lambda F_i.
\]
Taking the tangent `t=(X',1)`, substitution of `H_x=lambda F_x` yields
\[
\boxed{B_{red}=t^T\bigl(H''-\lambda F''\bigr)t.}
\]
The term `-lambda t^T F''t` is exactly the constraint-curvature/second-fundamental-form correction missed by a naive positive-block Schur reduction.

**Status:** `PROVED_HERE`.

Only if the eliminated coordinate is instead fixed by `H_x=0` does differentiation give `X'=-H_{xx}^{-1}H_{xy}` and recover the standard Schur complement.
## 2. Multi-constraint form

For regular constraints `F_a(z)=0` and constrained stationary background
\[
dH=\lambda^a dF_a,
\]
physical tangent vectors satisfy `DF_a[v]=0`. Their quadratic stability form is
\[
\boxed{Q_{phys}[v]=D^2H[v,v]-\lambda^aD^2F_a[v,v],\qquad v\in\ker DF.}
\]
Modulo gauge directions, the physical odd instability is a negative eigenvalue of this restricted bordered Hessian relative to the positive reduced kinetic form.

**Status:** `KNOWN_THEOREM`; identification as the correct Born--Janus primordial target `PROVED_HERE` from the project's constraint architecture.