# Trace-selective common second jet as a zero-new-DOF constitutive freezeout mechanism

**Date:** 2026-09-11

## Executive result

There is a more economical route than a primitive determinant potential. The existing chain-rule term `DS_m[D^2 E]` can generate a negative odd matter Hessian in a nonconformal phase and make it disappear automatically in exact radiation, while matter remains minimally coupled and the readout second jet carries no new canonical pair.

Take a homogeneous deck-equivariant readout expansion
\[
N_\pm=N\exp\!\left(\frac{n_2}{2}q^2+O(q^4)\right),
\]
\[
a_\pm=A\exp\!\left(\pm q+\frac{s_2}{2}q^2+O(q^3)\right).
\]
The coefficients `n_2,s_2` are common even second jets, not new fields.

**Status:** definition of a local homogeneous readout jet class.
For one positive conserved homogeneous barotropic charge `P` with `p=w rho`, the canonical own-sheet Hamiltonian is
\[
H_{w,\sigma}=N_\sigma P a_\sigma^{-3w}.
\]
Therefore the symmetric two-sheet sum is exactly, through the declared jet order,
\[
H_{w,+}+H_{w,-}=2NP A^{-3w}
\exp\!\left[\frac12(n_2-3ws_2)q^2+O(q^4)\right]\cosh(3wq+O(q^3)).
\]
Its relative quadratic curvature is
\[
\boxed{B_w^{bare}=2NP A^{-3w}\left[9w^2+n_2-3ws_2\right].}
\]

**Status:** `PROVED_HERE` by direct Taylor expansion.
## Full conformal common second jet

If the common second jet is locally four-dimensionally conformal, lapse and spatial scale carry the same logarithmic correction,
\[
\boxed{n_2=s_2=:c_2.}
\]
Then
\[
\boxed{B_w^{bare}=2NP A^{-3w}\left[9w^2+c_2(1-3w)\right].}
\]
The common-jet contribution is proportional to `1-3w`, i.e. to minus the perfect-fluid trace factor `3w-1` in signature `(-+++)`.

In particular,
\[
B_{1/3}^{bare}=2NP/A>0
\]
independently of `c_2`, while
\[
B_0^{bare}=2NP\,c_2.
\]

**Status:** `PROVED_HERE`.
Let `c_2=-gamma` with `gamma>0`. Then for `0<=w<1/3`
\[
B_w^{bare}<0
\iff
9w^2-\gamma(1-3w)<0.
\]
The unique positive crossing is
\[
\boxed{w_*(\gamma)=\frac{\sqrt{\gamma^2+4\gamma}-\gamma}{6}},
\qquad 0<w_*<\frac13.
\]
Hence
\[
B_w^{bare}<0\quad(0\le w<w_*),
\qquad
B_w^{bare}>0\quad(w_*<w\le1/3).
\]
For finite `gamma`, the sign therefore becomes stabilizing **before** the exactly conformal radiation value is reached.

**Status:** `PROVED_HERE` within this barotropic/readout jet benchmark.