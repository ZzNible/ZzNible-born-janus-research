# Turnover theorem for primordial-to-radiation Jacobi matching

**Date:** 2026-09-11

## Executive result

The derivative-sign mismatch between the regular 2007 growing branch and the 2021 decreasing radiation sensitivity can be sharpened into a local theorem. A smooth positive Jacobi coefficient cannot turn from growth to decay while its instantaneous potential/frequency coefficient remains tachyonic.

Consider the healthy second-order relational Jacobi equation
\[
f''+\Gamma(\tau)f'+\Omega^2(\tau)f=0,
\]
with `f>0`. Suppose `f'` changes from positive to negative continuously. Then at a first turnover `tau_m`, `f'(tau_m)=0` and `f''(tau_m)<=0`. Therefore
\[
\boxed{\Omega^2(\tau_m)=-f''(\tau_m)/f(\tau_m)\ge0.}
\]

**Status:** `PROVED_HERE`.
If the primordial interval begins with `Omega^2<0` and the coefficients are continuous, a C1 transition to the decreasing radiation branch therefore requires a point `tau_*<=tau_m` where
\[
\boxed{\Omega^2(\tau_*)=0.}
\]
The tachyonic sign must be lost before or at the first maximum of the positive sensitivity. Friction alone cannot make the first turnover occur while `Omega^2<0`, because at `f'=0` one would have `f''=|Omega^2|f>0`, a local minimum rather than a maximum.

**Status:** `PROVED_HERE`.

This is stronger than the earlier intermediate-value statement for a Hessian sign: it is forced directly by the observed derivative orientation of the two benchmark branches and does not assume a particular damping function `Gamma`.
## First-order relational version

For the already-established normal form
\[
f_1'=\alpha(\tau)f_1+\beta(\tau),
\]
a positive coefficient can turn over only when
\[
\boxed{\alpha f_1+\beta=0.}
\]
Hence a model with `alpha>=0` and `beta>=0` throughout the primordial-to-radiation interpolation cannot match the decreasing radiation branch.

If `beta=0` (pure multiplicative amplification), the first turnover requires `alpha=0` and subsequent decay requires `alpha<0`. If `alpha` stays positive, `beta` must become sufficiently negative before the transition.

**Status:** `PROVED_HERE` for the declared relational normal form.