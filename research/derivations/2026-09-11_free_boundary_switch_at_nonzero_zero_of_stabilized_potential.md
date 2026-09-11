# Free-boundary switch: a no-shell exit exists at the nonzero zero of the stabilized relative potential

**Date:** 2026-09-11

## Executive result

A sharp primordial-on / fixed-era-off transition need not automatically create a junction shell if the transition hypersurface is allowed to move and the interaction is derivative-free. The Weierstrass--Erdmann corner conditions require continuity of canonical momenta and Hamiltonian. If the two phases differ only by a derivative-free interaction, the nontrivial free-boundary condition is simply that the interaction potential vanish at the switching point.

For the bounded CITV-sign completion
\[
U_{stab}=C(A)\,[-Y+\lambda Y^2],\qquad
Y=\cosh(3q)-1,\quad \lambda>0,
\]
there are exactly two nonnegative zeros,
\[
Y=0,\qquad Y=1/\lambda.
\]
Thus there is a mathematically distinguished nonzero amplitude at which the interaction can switch off with continuous Hamiltonian and without adding a surface action.

**Status:** corner theorem `KNOWN_THEOREM`; application `PROVED_HERE`; physical use as Janus freezeout `CONJECTURE`.
## 1. Mechanical corner theorem

Let
\[
S=\int_{t_0}^{t_*}L_-(q,\dot q,t)dt+\int_{t_*}^{t_1}L_+(q,\dot q,t)dt
\]
with continuous `q`, and let the corner time `t_*` vary. The Weierstrass--Erdmann conditions are
\[
[p]_* =0,\qquad [H]_* =0,
\]
where `p=partial L/partial qdot` and `H=p qdot-L`.

Assume
\[
L_-=L_0-W(q,t),\qquad L_+=L_0,
\]
with `W` derivative-free. Then `p_-=p_+` automatically for continuous velocity, while
\[
H_--H_+=W(q_*,t_*).
\]
Therefore a free, no-surface-layer switch requires
\[
\boxed{W(q_*,t_*)=0.}
\]

**Status:** `PROVED_HERE` from the standard corner conditions.
## 2. Application to the stabilized relative potential

For
\[
W=U_{stab}=C(A)[-Y+\lambda Y^2],
\]
with positive prefactor `C(A)`, the free-boundary equation is
\[
Y(\lambda Y-1)=0.
\]
Besides the symmetric root `Y=0`, there is the nonzero root
\[
\boxed{Y_*=1/\lambda.}
\]
Equivalently,
\[
\boxed{|q_*|=\frac13\operatorname{arcosh}(1+1/\lambda).}
\]
The two signs are deck partners. No new continuous datum is introduced once `lambda` is fixed.

The force does not vanish at this root:
\[
\partial_YU_{stab}|_{Y_*}=C(A)>0.
\]
Hence an abrupt switch to `U=0` gives a finite jump in acceleration, but no delta-function impulse: `q` and its canonical momentum remain continuous. A `C^2` matching would require an additional condition or a smoother switching layer.

**Status:** `PROVED_HERE`.
## 3. A no-shell finite-amplitude exit necessarily contains a restoring region

There is a useful structural consequence independent of the quartic ansatz. Let `U(Y)` be `C^1` on `[0,Y_*]`, with
\[
U(0)=0,\qquad U_Y(0)<0,
\]
so that the symmetric point is unstable in the `q` direction because `Y~q^2`, and impose the free-boundary condition
\[
U(Y_*)=0,
\qquad Y_*>0.
\]
Then `U` is negative for sufficiently small positive `Y`, but returns to zero at `Y_*`. Therefore it attains an interior minimum `Y_m in (0,Y_*)` with
\[
\boxed{U_Y(Y_m)=0.}
\]
For `q>0`, `Y_q>0`; the force `-U_q=-U_Y Y_q` is outward while `U_Y<0` and restoring once `U_Y>0` on the return toward zero.

Thus a finite-amplitude no-shell exit cannot have a purely runaway force all the way to the switching surface. It necessarily contains a turnover/stabilizing region before exit.

**Status:** `PROVED_HERE` by continuity/Rolle plus the sign of `Y_q`.

This independently matches the Jacobi turnover theorem: a smooth completion which starts unstable and joins a stable branch must lose its tachyonic sign before the transition.