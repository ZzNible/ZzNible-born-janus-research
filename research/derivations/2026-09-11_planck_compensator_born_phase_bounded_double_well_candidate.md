# Planck-compensator Born phase and bounded determinant double-well candidate

**Date:** 2026-09-11

## Executive result

The previous pass fixed the generalized-scale weight of the primordial determinant coefficient to `-4` but left its origin and sign open. The corrected Janus variable-constant scalings provide a natural zero-DOF weight carrier.

Using

\[
\ell_P^2\propto \frac{hG}{c^3},
\]

with source weights `w(h)=3/2`, `w(G)=-1`, `w(c)=-1/2`, one obtains

\[
w(\ell_P^2)=2,\qquad \boxed{w(\ell_P)=1}.
\]

Thus the Planck length scales exactly like the cosmological coframe scale in the coherent generalized-gauge branch.

**Status:** `PROVED_HERE` from the corrected `SOURCE_JANUS` weights and the standard Planck-length definition.## 1. Deck-even weight-minus-four compensator

Let `ell_P,+` and `ell_P,-` be the two source-sector Planck lengths. Define the geometric-mean compensator

\[
L_*^2:=\ell_{P,+}\ell_{P,-}.
\]

Under the common generalized scaling, `L_* -> Omega L_*`; under deck exchange it is even. Hence

\[
\boxed{M_*:=L_*^{-4}}
\]

is deck-even and has exactly weight `-4`.

If the source scaling `ell_P,sigma proportional a_sigma` holds on the primordial chart, then for `a_±=A exp(±q)`

\[
L_*\propto\sqrt{a_+a_-}=A,
\qquad M_*\propto A^{-4},
\]

and the compensator is independent of the relative coordinate `q` at fixed `A`.

**Status:** `PROVED_HERE` for the scaling identities. Treating the varying constants as zero-DOF generalized-gauge spurions in the parent action is `CONJECTURE`.## 2. Compact phase parent and analytic continuation

Let `theta` denote a compact determinant phase and consider the positive compact potential

\[
V_c(\theta)=M_*\left[(1-\cos\theta)+\lambda(1-\cos\theta)^2\right],
\qquad \lambda>0.
\]

For real compact `theta`, `1-cos theta>=0`, so `V_c>=0` and `theta=0` is a minimum.

Now make only the analytic map

\[
\theta=i\sigma,
\qquad \sigma:=\log(\nu_+/\nu_-)=6\Phi.
\]

Then

\[
\boxed{V_R(\sigma)=M_*\left[-Y+\lambda Y^2\right],\qquad Y:=\cosh\sigma-1\ge0.}
\]

**Status:** `PROVED_HERE` as an analytic identity. Interpreting `theta` as a Born/complex parent phase of the Janus readout is `CONJECTURE`.## 3. Exact bounded double well after continuation

Because `Y>=0` and `lambda>0`,

\[
V_R=M_*\lambda\left(Y-\frac1{2\lambda}\right)^2-\frac{M_*}{4\lambda},
\]

so the continued potential is bounded below despite its negative quadratic curvature at the origin.

Stationarity gives

\[
\sinh\sigma\,[-1+2\lambda(\cosh\sigma-1)]=0.
\]

Thus `sigma=0` is the symmetric stationary point, while the two nonzero stationary points obey

\[
\boxed{\cosh\sigma_*=1+\frac1{2\lambda}},
\qquad
\boxed{\sigma_*=\pm\operatorname{arcosh}\left(1+\frac1{2\lambda}\right)}.
\]

At `sigma=0`, `V_R''(0)=-M_*<0`; at the nonzero points the second derivative is `2 lambda M_* sinh^2 sigma_*>0`.

**Status:** `PROVED_HERE`. Hence the analytic continuation can convert a stable compact phase into a bounded real double-well instability rather than an unbounded `-cosh` potential.## 4. Translation to the Janus relative scale

Since `sigma=6q`, the small-`q` expansion is

\[
V_R(q)=M_*\left[-18q^2+(54\lambda-\tfrac{27}{2})q^4+O(q^6)\right].
\]

Equivalently the exact nonzero minima are

\[
\boxed{q_*=\pm\frac16\operatorname{arcosh}\left(1+\frac1{2\lambda}\right)}.
\]

The scale-factor ratio selected by the minima is

\[
\boxed{\frac{a_+}{a_-}=e^{2q_*}
=\exp\left[\pm\frac13\operatorname{arcosh}\left(1+\frac1{2\lambda}\right)\right].}
\]

**Status:** `PROVED_HERE` for this candidate potential, not a prediction of published Janus.

For `M_*~A^-4`, the homogeneous potential contribution scales as `A^3 V_R~A^-1`, exactly the radial scaling of the 2007 Jacobi potential. Matching its quadratic coefficient `-3q^2/A` would require a normalization `M_*=A^-4/6` in the chosen homogeneous units.

**Status:** `PROVED_HERE` as normalization matching; no fundamental derivation of the numerical `1/6` is claimed.