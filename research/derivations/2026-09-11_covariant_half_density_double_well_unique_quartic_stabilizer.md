# Covariant half-density double well: minimal quartic stabilizer

**Date:** 2026-09-11

## Executive result

The bounded `-Y+lambda Y^2` completion found from the formal Born phase has a direct real covariant expression requiring no complex variable.

Define positive half-densities
\[
a:=\sqrt{\nu_+},\qquad b:=\sqrt{\nu_-},\qquad \nu_0=ab,
\]
and their deck-odd difference `d=a-b`. Then `d^2` is a weight-one density and
\[
\frac{d^4}{\nu_0}
\]
is also a weight-one density on the regular positive-volume patch.

**Status:** `PROVED_HERE`.
The minimal bounded even density that leaves the quadratic term unchanged is therefore
\[
\boxed{\mathcal V_{hd}=-\frac\kappa2 d^2+\frac{\lambda\kappa}{4}\frac{d^4}{\nu_0}},\qquad \lambda>0.
\]
Using
\[
d^2=2\nu_0Y,\qquad Y:=\cosh(\sigma/2)-1\ge0,
\]
one gets exactly
\[
\boxed{\mathcal V_{hd}=\kappa\nu_0[-Y+\lambda Y^2].}
\]
Thus the previously invented hyperbolic double well is exactly a polynomial in the two volume half-densities.

**Status:** `PROVED_HERE`.
Completing the square,
\[
\mathcal V_{hd}=\kappa\nu_0\lambda\left(Y-\frac1{2\lambda}\right)^2-\frac{\kappa\nu_0}{4\lambda}.
\]
For fixed positive `nu_0` and `kappa>0`, the relative-volume direction is bounded below and the nonzero extrema satisfy
\[
\boxed{Y_*=\frac1{2\lambda}},\qquad
\boxed{\cosh(\sigma_*/2)=1+\frac1{2\lambda}}.
\]
Because `sigma=6q` in common-time FLRW,
\[
\boxed{q_*=\pm\frac13\operatorname{arcosh}\left(1+\frac1{2\lambda}\right)}.
\]
The deck exchanges the two minima.

**Status:** `PROVED_HERE` for fixed midpoint volume; whether the full coupled dynamics selects this family is `CONJECTURE`.
## Local uniqueness at quartic order

Restrict to derivative-free, deck-even, common-Diff scalar densities built only from `a,b`, analytic near `a=b>0`, and homogeneous of density weight one. Factoring `nu_0=ab`, every such relative interaction can locally be written
\[
\mathcal V=\nu_0 F\!\left(\frac{d^2}{\nu_0}\right)
\]
for an analytic even relative function after choosing `d^2/nu_0` as the local dimensionless coordinate. Hence
\[
\mathcal V=c_1d^2+c_2\frac{d^4}{\nu_0}+O(d^6/\nu_0^2).
\]
So once the quadratic 2007 sign/normalization is fixed, the displayed `d^4/nu_0` term is the unique independent derivative-free quartic monomial in this one-invariant half-density class, up to its coefficient.

**Status:** `PROVED_HERE` within the stated one-invariant analytic class, not a uniqueness theorem among all geometric interactions.