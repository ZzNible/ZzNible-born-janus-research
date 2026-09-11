# Exact 2007 nonlinear relative equation, cosh potential, and half-determinant phase

**Date:** 2026-09-11

## Executive result

The full CITV 2007 homogeneous equations determine more than the Jacobi sign. Their exact relative-log reduction fixes a `sinh(3q)` force and therefore a unique relative potential profile (for the natural integrating factor) proportional to `1-cosh(3q)`.

Start from the source equations

\[
R_+^2R_+''+1-R_+^3/R_-^3=0,
\qquad
R_-^2R_-''+1-R_-^3/R_+^3=0.
\]

Set

\[
R_+=A e^q,\qquad R_-=A e^{-q},\qquad H=A'/A.
\]

The source equations imply

\[
\frac{R_+''}{R_+}=\frac{2}{A^3}\sinh(3q),
\qquad
\frac{R_-''}{R_-}=-\frac{2}{A^3}\sinh(3q).
\]

**Status:** `PROVED_HERE` from `SOURCE_JANUS` equations.Using the exact identities

\[
\frac{R_+''}{R_+}=\frac{A''}{A}+q''+2Hq'+q'^2,
\qquad
\frac{R_-''}{R_-}=\frac{A''}{A}-q''-2Hq'+q'^2,
\]

one obtains the exact equivalent pair

\[
\boxed{q''+2Hq'=\frac{2}{A^3}\sinh(3q)},
\]

\[
\boxed{A''=-A q'^2}.
\]

**Status:** `PROVED_HERE`.

The linearization of the first equation is precisely

\[
q''+2Hq'-\frac{6}{A^3}q=0,
\]

recovering the previous Jacobi result.## 1. Exact relative potential profile

Multiplying the relative equation by `A^2` gives

\[
(A^2q')'=\frac{2}{A}\sinh(3q).
\]

For fixed background `A(x)`, this is the Euler--Lagrange equation of

\[
L_q=\frac12A^2 q'^2-U_{2007}(A,q)
\]

with

\[
\boxed{U_{2007}(A,q)=\frac{2}{3A}\left(1-\cosh(3q)\right)}
\]

up to a `q`-independent function of `A`. Indeed `-A^{-2} partial_q U_2007=2A^{-3}sinh(3q)`.

**Status:** `PROVED_HERE` as the exact relative one-field variational representative on a prescribed `A` background. This is not yet a proof that the full `(A,q)` 2007 system follows from this two-variable Lagrangian.## 2. Exact half-determinant form

In the homogeneous common-time gauge,

\[
\sigma:=\log(\nu_+/\nu_-)=3\log(a_+/a_-)=6q.
\]

Hence

\[
\boxed{3q=\sigma/2}
\]

and the exact old relative potential is

\[
\boxed{U_{2007}=\frac{2}{3A}\left(1-\cosh(\sigma/2)\right).}
\]

This is stronger than the previous quadratic matching: the entire old nonlinear relative force has the profile of a hyperbolic cosine of **half the determinant log-ratio**.

**Status:** `PROVED_HERE`.## 3. Exact analytic-continuation identity

Let `theta` be a compact phase variable and make the formal continuation

\[
\theta=i\sigma.
\]

Then

\[
1-\cos(\theta/2)\mapsto 1-\cosh(\sigma/2).
\]

Therefore the exact nonlinear relative profile of the 2007 equations is the analytic continuation of the lowest half-angle compact cosine potential.

**Status:** `PROVED_HERE` as an analytic identity; identifying `theta` with a Born/JSG determinant phase is `CONJECTURE`.

The half-angle means the compact representative is `4 pi` periodic in `theta`, rather than `2 pi`. No spinorial interpretation is claimed here.

## 4. Minimal bounded completion preserving the full 2007 Jacobi coefficient

The old profile is unbounded below as `|q|->infinity`. Add the first even stabilizer that begins only at quartic order:

\[
U_{stab}=\frac{2}{3A}\left[-Y+\lambda Y^2\right],
\qquad Y:=\cosh(3q)-1,\qquad \lambda>0.
\]

Since `Y=9q^2/2+O(q^4)`, the `lambda Y^2` term starts at `q^4` and leaves the complete 2007 linear Jacobi equation unchanged.Moreover

\[
U_{stab}=\frac{2}{3A}\left[\lambda\left(Y-\frac1{2\lambda}\right)^2-\frac1{4\lambda}\right]
\]

is bounded below. Its nonzero minima satisfy

\[
\boxed{\cosh(3q_*)=1+\frac1{2\lambda}},
\qquad
\boxed{q_*=\pm\frac13\operatorname{arcosh}\left(1+\frac1{2\lambda}\right)}.
\]

**Status:** `PROVED_HERE` for this invented completion family; it is not `SOURCE_JANUS`.

Thus a single quartic-in-`Y` correction can retain the exact old linear instability while converting the runaway into a finite deck-paired asymmetry.

The remaining selector problem is the value of `lambda` and, more importantly, why this interaction is active only in the primordial variable-constant phase.