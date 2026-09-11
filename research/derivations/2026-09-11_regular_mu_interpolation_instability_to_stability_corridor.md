# Regular `mu` interpolation corridor: instability to stability without pole or kinetic ghost

**Date:** 2026-09-11

## Executive result

A previously derived pure-radiation scalar family already contains a mathematically clean template for the desired sign switch. For every hard/subcurvature harmonic `Lambda>1`, there is a nonempty open region in background scale `x=a^2/B` where the readout common-Hessian parameter can be varied continuously from `mu=0` to `mu=2` while the auxiliary determinant never vanishes and the reduced kinetic coefficient stays positive, yet the Sturm--Liouville potential changes sign from negative to positive.

Thus an instability-to-stability transition is **not forced** to pass through a constraint pole or kinetic ghost in this one-parent quadratic class.

**Status:** `PROVED_HERE` below; physical identification of `mu` with the primordial constitutive selector remains `CONJECTURE`.
Recall
\[
D_\mu=-Ax^2+6(4-3\mu)x+3(5-4\mu)(2\mu-3),
\]
\[
N_\mu=-Ax^2+6(2-3\mu)x+3(2\mu-3)(1-4\mu),
\qquad A=\Lambda+3,
\]
and
\[
K_\mu=6B\,N_\mu/D_\mu.
\]
Both `D_mu` and `N_mu` are concave quadratics in `mu`.

**Status:** previous `PROVED_HERE` formulas.
For `0<=x<=7/3`, the maximum of `N_mu` on `mu in [0,2]` occurs at
\[
\mu_N=\frac{7-3x}{8}
\]
and equals
\[
\boxed{N_{max}(x)=\frac38(x-5)^2-\Lambda x^2.}
\]
Hence `N_mu<0` for every `mu in [0,2]` whenever
\[
\boxed{x>x_{safe}(\Lambda):=\frac5{1+\sqrt{8\Lambda/3}}.}
\]
For `x>=7/3`, the vertex lies left of the interval and `N_mu` is maximized at `mu=0`; direct evaluation shows it is already negative there and decreases thereafter.

**Status:** `PROVED_HERE` by exact quadratic maximization.
Similarly, for `0<=x<=11/3`, the maximum of `D_mu` occurs at
\[
\mu_D=\frac{11-3x}{8}
\]
and is
\[
\boxed{D_{max}(x)=\frac38(x-1)^2-\Lambda x^2.}
\]
Thus `D_mu<0` for all `mu in [0,2]` if
\[
x>\frac1{1+\sqrt{8\Lambda/3}}.
\]
Since `x_safe` is five times larger, the `N_mu` bound automatically implies the no-pole `D_mu<0` bound. For `x>=11/3`, the same endpoint argument keeps `D_mu<0`.

Therefore
\[
\boxed{x>x_{safe}(\Lambda)\Longrightarrow D_\mu<0,\ N_\mu<0,\ K_\mu>0\quad\forall\mu\in[0,2].}
\]

**Status:** `PROVED_HERE`.
## Potential sign crossing inside the healthy corridor

The exact potential is
\[
U_\mu=\frac{2B\Lambda P_\mu(A,x)}{(-D_\mu)^2},
\]
so its sign is the sign of `P_mu`. At `mu=2`, the previous positive-polynomial theorem gives
\[
P_2(A,x)>0\qquad(x>0,\Lambda>1).
\]
At `mu=0`,
\[
P_0=A^2x^4-12Ax^3+(30A+288)x^2-1260x-675.
\]
Set `s=sqrt(8 Lambda/3)` and evaluate at `x_safe=5/(1+s)`. Exact simplification gives
\[
(1+s)^4P_0(x_{safe})=3600-7200s-12375s^2-9000s^3-\frac{19575}{64}s^4<0,
\]
because `s>sqrt(8/3)>1/2`.

**Status:** `PROVED_HERE` by exact substitution.
By continuity, there exists `epsilon_Lambda>0` such that for
\[
x\in(x_{safe},x_{safe}+\epsilon_\Lambda)
\]
one still has `P_0<0`, while the kinetic/no-pole inequalities above are strict for the whole interval `mu in [0,2]`. Since `P_2>0`, the intermediate value theorem gives at least one
\[
\boxed{\mu_*(x,\Lambda)\in(0,2):\quad U_{\mu_*}=0.}
\]
Throughout the path from `mu=0` to `mu=2`, `K_mu>0` and `D_mu!=0`. Hence the mode crosses from hyperbolic to oscillatory through a regular marginal point without a kinetic ghost or scalar-constraint pole.

**Status:** `PROVED_HERE`.

This is only a hard/subcurvature radiation scalar existence theorem, not yet the homogeneous primordial Janus mode. Its importance is architectural: it provides an explicit one-parent counterexample to the claim that a healthy sign-changing odd/scalar stability operator must encounter a ghost or constraint singularity.