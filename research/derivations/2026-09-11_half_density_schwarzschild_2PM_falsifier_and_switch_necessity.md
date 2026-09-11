# Half-density Schwarzschild 2PM falsifier and switch necessity

**Date:** 2026-09-11

## Executive result

The primordial half-density potential cannot remain universally active in the fixed-constant vacuum if the current exact isotropic Schwarzschild `M -> -M` benchmark is retained.

For the standard isotropic pair
\[
ds^2_\pm=-\left(\frac{1\mp u}{1\pm u}\right)^2dt^2+(1\pm u)^4d\vec x^2,
\qquad u=\frac{M}{2r},
\]
the positive exterior volume densities are
\[
\nu_+=(1-u)(1+u)^5,\qquad
\nu_-=(1+u)(1-u)^5.
\]

**Status:** `PROVED_HERE` from the standard isotropic Schwarzschild determinant.
Hence
\[
\sigma=\log(\nu_+/\nu_-)=4\log\frac{1+u}{1-u}=8\,\operatorname{artanh}u,
\]
and
\[
\nu_0=\sqrt{\nu_+\nu_-}=(1-u^2)^3.
\]
The half-density identity gives exactly
\[
\boxed{\nu_0[1-\cosh(\sigma/2)]=-8u^2(1-u^2).}
\]
Equivalently `-(1/2)(sqrt(nu_+)-sqrt(nu_-))^2` gives the same expression because the half-density difference is `4u sqrt(1-u^2)`.

**Status:** `PROVED_HERE`.
For weak field `Phi_N=M/r=2u`,
\[
-8u^2(1-u^2)=-2\Phi_N^2+O(\Phi_N^4).
\]
Thus a nonzero fixed coefficient multiplying this interaction contributes already at second post-Minkowskian order on the exact fixed-era vacuum pair.

This does not prove by itself that no compensation is possible, but it proves that the term is not invisible to the Schwarzschild calibration.

## Consequence

If the current fixed-era exact `M -> -M` Schwarzschild pair is to remain a solution with its already-calibrated common second jet, then one of the following is necessary:

1. the half-density interaction is switched off on that fixed-era vacuum branch;
2. an additional independently justified term cancels its `O(M^2)` Euler variation there;
3. the fixed-era endpoint reconstruction itself is changed and recalibrated.

The minimal current architecture strongly prefers option 1.

**Status:** `PROVED_HERE` as a necessary alternative under the existing benchmark assumptions.
### Identification caveat

The result uses the **same common-manifold isotropic identification** already used by the repository to calibrate inverse soldering. Reparametrizing the two metrics separately is not a parent Diff and changes the inter-sheet identification, so it is not a gauge escape within this benchmark.

Accordingly
\[
\boxed{\texttt{REFUTED: the determinant interaction can remain universally nonzero after freezeout while being automatically invisible to the existing Schwarzschild calibration.}}
\]

A physical phase selector is therefore not optional if this interaction is retained.