# Primordial asymmetry as relational Jacobi amplification on the existing `(D,tau)` pair

**Date:** 2026-09-11

## Executive correction

The preceding odd-Hessian pass identified a negative reduced potential Hessian as a clean sufficient mechanism for primordial Janus symmetry breaking. The homogeneous Dirac audit and the already-derived radiation reduced phase space permit a more economical possibility: **the exponentially growing object need not itself be a new canonical coordinate.**

The exact coupled radiation minisuperspace already has the reduced physical pair

\[
\boxed{(D,\tau)},\qquad
\Omega_{red}=-(3/\kappa)dD\wedge d\tau,
\]

with deck

\[
\boxed{(D,\tau)\mapsto(-D,\tau)}.
\]

`D` is the signed radiation charge and `tau` its relational fluid-clock phase. This is previous `PROVED_HERE`.

The relative metric/constant asymmetry can therefore be a **readout** `Q_rel=Q(D,tau)` on this existing pair rather than a new homogeneous gravitational pair.
## 1. Deck parity fixes the readout expansion

Let

\[
Q_{rel}:=\frac12\log(a_+/a_-).
\]

Deck equivariance requires

\[
Q_{rel}(-D,\tau)=-Q_{rel}(D,\tau).
\]

Hence, on a smooth symmetric patch,

\[
\boxed{Q_{rel}(D,\tau)=D f_1(\tau)+D^3 f_3(\tau)+O(D^5).}
\]

**Status:** `PROVED_HERE` from smooth odd parity.

Thus the first physically relevant instability diagnostic is not necessarily a new Hessian eigenvalue. It can be growth of the Jacobi/readout coefficient

\[
\boxed{f_1(\tau)=\partial_D Q_{rel}(0,\tau).}
\]

This coefficient measures sensitivity of the relative geometry to an infinitesimal signed seed charge.
## 2. Generic relational linearization

Let the variable-constants phase induce a first-order relational equation

\[
\frac{dQ_{rel}}{d\tau}=F(Q_{rel},D;u(\tau)),
\]

where `u` denotes deck-even background data and equivariance gives

\[
F(-Q,-D;u)=-F(Q,D;u).
\]

Linearization at the fully symmetric solution gives

\[
\boxed{Q_{rel}'=\alpha(\tau)Q_{rel}+\beta(\tau)D+O(2).}
\]

For conserved `D`, the odd Jacobi coefficient obeys

\[
\boxed{f_1'=\alpha f_1+\beta.}
\]

Therefore

\[
\boxed{f_1(\tau)=G(\tau,\tau_0)f_1(\tau_0)+\int_{\tau_0}^{\tau}G(\tau,s)\beta(s)ds},
\]

with

\[
G(\tau,s)=\exp\!\left(\int_s^\tau\alpha(r)dr\right).
\]

**Status:** `PROVED_HERE` for the declared relational normal form.
## 3. Exponential amplification criterion

If over a primordial interval

\[
\int_{\tau_0}^{\tau}\alpha(r)dr\gg1,
\]

then `G` grows exponentially and an arbitrarily small nonzero signed seed `D` can produce a large `Q_rel` while the phase space remains exactly the already-counted `(D,tau)` pair.

**Status:** `PROVED_HERE` as a linear ODE statement.

This gives a second healthy completion mechanism:

\[
\boxed{\text{relational Jacobi amplification}}
\]

rather than a new homogeneous tachyonic canonical pair.

A negative reduced potential Hessian is one sufficient realization of positive `alpha` in a second-order Hamiltonian formulation, but it is not logically necessary for a time-dependent relational readout.

**Status:** `PROVED_HERE` scope correction.

Hence the previous requirement `B_pot<0` is narrowed from a necessary condition to one concrete sufficient mechanism.
## 4. Exact fixed-radiation baseline is not exponential

The already-derived fixed-constant radiation fold is

\[
a_+^2=u^2+D,\qquad a_-^2=u^2-D.
\]

Therefore

\[
Q_{rel}
=\frac12\log\frac{a_+}{a_-}
=\frac14\log\frac{u^2+D}{u^2-D}.
\]

Expanding at `D=0` gives

\[
\boxed{Q_{rel}=\frac{D}{2u^2}+O(D^3)},
\qquad
\boxed{f_1(u)=\frac1{2u^2}}.
\]

**Status:** `PROVED_HERE`.

Thus the published fixed-radiation branch has only the algebraic sensitivity inherited from its affine signed-charge fold. It does not display the source-announced exponential amplification.

This independently confirms that a future primordial instability calculation must change the relational Jacobi operator during the variable-constants phase rather than merely reuse the fixed-radiation endpoint map.

**Status:** `PROVED_HERE`.
## 5. Transition matching gives a boundary condition on the amplifier

Assume the variable-constants phase joins the classical radiation phase across a common homogeneous transition hypersurface with no distributional surface stress. For FLRW readouts this requires continuity of the induced spatial metric and extrinsic curvature, hence of `a_±` and their normal first derivatives.

**Status:** `KNOWN_THEOREM` (standard junction condition) under the no-surface-layer assumption.

Consequently

\[
\boxed{Q_{rel}^{VC}=Q_{rel}^{rad}},\qquad
\boxed{D_nQ_{rel}^{VC}=D_nQ_{rel}^{rad}}
\]

at the transition.

At linear order in the signed radiation seed,

\[
Q_{rel}=D f_1+O(D^3),
\]

so the variable-constants Jacobi amplifier must match the outgoing fixed-radiation coefficient and its first normal derivative.

Using the exact radiation fold,

\[
\boxed{f_{1,rad}=1/(2u^2)}
\]

in the normalization of the previous section.

**Status:** `PROVED_HERE` conditional matching statement.

This turns the vague phrase "the divergence is interrupted" into a concrete endpoint test: a proposed primordial Jacobi equation must both amplify on the early interval and land smoothly on the known algebraic radiation branch.