# Primordial radiation trace no-go and the only local common-jet escape

**Date:** 2026-09-11

## Executive result

The previous trace-selective common-second-jet mechanism is mathematically real but cannot be the primordial Janus instability if the published variable-constants phase is taken literally as radiation dominated and the common second jet is four-dimensionally conformal.

For the homogeneous readout jet
\[
N_\pm=N\exp(n_2q^2/2+\cdots),\qquad
a_\pm=A\exp(\pm q+s_2q^2/2+\cdots),
\]
a positive barotropic own-sheet sector has bare relative curvature
\[
B_w^{bare}=2NPA^{-3w}[9w^2+n_2-3ws_2].
\]
The source describes the variable-constants epoch as a radiative/radiation-dominated regime with thermal speeds close to `c`. Therefore `w=1/3` is the published benchmark, not `w=0`.

**Status:** source characterization `SOURCE_JANUS`; algebra below `PROVED_HERE`.
## 1. Four-dimensional conformal common jet is blind to exact radiation

If the common second jet is conformal in four dimensions,
\[
n_2=s_2=c_2,
\]
then
\[
B_w^{bare}=2NPA^{-3w}[9w^2+c_2(1-3w)].
\]
At exact radiation,
\[
\boxed{B_{1/3}^{bare}=2NP/A>0,}
\]
independently of `c_2`.

Thus the trace-selective term proportional to `1-3w` vanishes exactly in the very phase where the published Janus programme places the primordial instability. It can be a constitutive correction away from conformality, but not the leading source of the published radiation-era instability under these hypotheses.

**Status:** `PROVED_HERE`.

\[
\boxed{\texttt{REFUTED: a purely conformal common second jet contracted with an exactly radiative own-sheet stress can generate the required primordial negative bare Hessian.}}
\]
## 2. Covariant decomposition identifies the missing tensor structure

On an isotropic background with unit timelike normal `u^mu`, the most general algebraic isotropic common second metric increment has the form
\[
c_{\mu\nu}^{(2)}=q^2\left[s_2 g_{\mu\nu}+(s_2-n_2)u_\mu u_\nu\right]
\]
(up to the normalization convention of `q`). Indeed its spatial part is `s_2 q^2 g_{ij}` while its lapse component is `n_2 q^2 g_{00}`.

For a perfect fluid,
\[
T^{\mu\nu}c_{\mu\nu}^{(2)}
=q^2\rho\,[s_2(-1+3w)+(s_2-n_2)]
=q^2\rho(3ws_2-n_2).
\]
The Hamiltonian curvature therefore contains the opposite combination `n_2-3ws_2`, exactly matching the direct barotropic expansion.

**Status:** `PROVED_HERE`.

At `w=1/3`, the conformal part `s_2 g_{mu nu}` drops out and only the preferred-normal piece survives. The bare radiation instability condition is
\[
\boxed{1+n_2-s_2<0\iff s_2-n_2>1.}
\]
So a local chain-rule instability in exact radiation requires a sufficiently large nonconformal lapse-versus-space common second jet.
## 3. Lorentz/Diff price of the radiation escape

If the readout second jet is algebraic and constructed from the parent metric alone, there is no independent timelike vector with which to form the `u_mu u_nu` term. On an isotropic patch its common quadratic correction is therefore proportional to `g_mu nu`, i.e. `n_2=s_2`, and the exact-radiation chain-rule contribution vanishes.

A nonzero `s_2-n_2` requires additional covariant structure selecting a normal: for example an already-existing clock/localizer, embedding normal, matter four-velocity, or a derivative/curvature tensor.

Using the matter four-velocity directly in the fundamental metric reconstruction makes the readout explicitly matter-state dependent and falls under the repository's existing own-sheet-minimality/Schur-interaction warning. A zero-DOF parent clock/localizer can avoid adding a propagating pair but must pass the scalar HDA/projectability and observer-independence audits. Curvature/derivative constructions must pass the higher-derivative and Cauchy tests.

**Status:** `PROVED_HERE` for the tensor-structure statement; viability of a zero-DOF normal selector `CONJECTURE`.

The surviving sharp target is therefore not an arbitrary EOS trace switch. It is the coefficient of the **normal anisotropic common second jet**
\[
\boxed{\Delta_2:=s_2-n_2,}
\]
with primordial exact-radiation instability requiring `Delta_2>1` in the current normalization, followed by a transition to the already-known healthy fixed-radiation readout class.

This is a much narrower completion problem than an unrestricted `mu(C)` potential.