# Source-rich FP/Born isometry scope correction and extrinsic readout modulus

**Date:** 2026-09-12

## Executive result

The latest DeWitt+FP calculation fixed a **parent constraint-normal class** modulo HDA gauge. It did not yet fix the nonlinear Hessian of a generic physical readout in the graph-master architecture.

The distinction is exact. Write the physical readout as

\[
\mathscr E_\sigma=r_\sigma\circ\iota,
\]

where `iota` embeds reduced physical data into the one-parent constraint surface and `r_sigma` maps that parent state to the physical sheet metric/coframe.

Then at second order

\[
D^2\mathscr E_\sigma
=Dr_\sigma\,D^2\iota
+D^2r_\sigma(D\iota,D\iota).
\]

The source-rich quadratic parent constraints, including the full FP-fixed `J_2`, determine the constraint-normal part of `D^2 iota`. They do **not** determine the intrinsic readout Hessian `D^2 r_sigma` unless an additional readout principle is imposed.

Status: `PROVED_HERE`.
## 1. Parent embedding versus physical readout

Let `x` be reduced coordinates and consider a straight reduced curve

\[
x(\epsilon)=x_0+\epsilon X.
\]

Use the no-factorial convention

\[
\iota(x(\epsilon))
=z_0+\epsilon z_1+\epsilon^2 z_2+O(\epsilon^3).
\]

For the parent constraints `C(z)=0`, expansion gives

\[
A z_2+\frac12D^2C[z_1,z_1]=0.
\]

With the complete matter/readout/descriptor contribution included, denote the quadratic parent source by `J_2`; then on the regular FP/York patch

\[
A z_{2,N}=-J_2,
\]

with the representative defined modulo the parent HDA tangent.

Status: previous/current `PROVED_HERE`.
The physical sheet readout is instead

\[
\mathscr E_\sigma(x)=r_\sigma(\iota(x)).
\]

Its quadratic coefficient is

\[
\boxed{
(\mathscr E_\sigma)_2
=Dr_\sigma[z_2]
+\frac12D^2r_\sigma[z_1,z_1].
}
\]

The first term transports the source-rich parent embedding curvature. The second term is new extrinsic reconstruction data of the readout map itself.

The graph-master action gives `r_sigma` no autonomous Einstein/Holst kinetic equation. Therefore the parent constraint does not separately impose

\[
A(\mathscr E_\sigma)_2=-J_2.
\]

Status: `PROVED_HERE`; this is the stored 2026-09-10 scope correction applied to the present source-rich FP setting.

---

## 2. What an isometric immersion actually fixes

Let `(P,G_P)` be the reduced parent physical manifold and `(A,G_A)` the ambient observable/readout manifold. Suppose

\[
r^*G_A=G_P
\]

on the tested block.
For Levi-Civita connections `nabla^P` and `nabla^A`, the Gauss formula is

\[
\boxed{
\nabla^A_{Dr(X)}Dr(Y)
=Dr(\nabla^P_XY)+\mathrm{II}(X,Y),
}
\]

with

\[
\mathrm{II}(X,Y)\perp Dr(TP).
\]

Status: `KNOWN_THEOREM` for a nondegenerate isometric immersion.

Thus isometry fixes the **tangential** connection part of the covariant second derivative, but leaves the normal second fundamental form `II` as extrinsic data.

In normal coordinates for both metrics at the base point this reduces to

\[
D^2r(X,Y)=\mathrm{II}(X,Y),
\]

which is normal, but its magnitude and normal direction are not fixed by isometry alone.

Status: `PROVED_HERE` / direct specialization of the Gauss formula.

Therefore the previous statement "isometry makes the common Hessian normal" is correct, while the stronger inference "therefore the physical readout Hessian equals the parent Dirac normal" requires an additional identification of two distinct normal bundles.

## 3. Source-rich `J_2` does not remove the readout extrinsic modulus

Let the source-rich parent embedding acceleration be written on the fixed FP/York representative as

\[
z_2=z_{2,N}+z_{2,T},
\]

with `z_{2,N}` determined by `J_2` and `z_{2,T}` a parent tangent/gauge choice fixed by the section/boundary prescription.

For any symmetric bilinear ambient-normal tensor `K(X,Y)` satisfying

\[
G_A(K(X,Y),Dr(Z))=0
\]

for all physical tangents `Z`, define a deformed readout with the same value and first jet by

\[
r_\lambda=r_0+\frac\lambda2 K(x,x)+O(x^3).
\]

Then

\[
Dr_\lambda|_0=Dr_0|_0,
\]

and the first derivative of the isometry condition at the base point is unchanged because the added Hessian is normal.

Therefore the source-rich parent `J_2`, one Diff/Lorentz parent, the fixed FP section and first-order Born isometry do not by themselves fix `lambda`.

Status: `PROVED_HERE` locally on a nondegenerate readout-normal block.
On the hard scalar block, the stored nonlocal/off-shell nonuniqueness theorem already provides a one-parameter family with identical on-shell reduced data and identical first jet but shifted common normal-normal second jet. The present Gauss-formula argument shows why a Born-isometry condition at first nonlinear order does not eliminate that family unless it also prescribes the readout second fundamental form.

Hence

\[
\boxed{
\texttt{REFUTED: source-rich FP-fixed Born isometry + the parent Dirac normal uniquely selects the generic physical readout Hessian.}
}

This is a scope correction to the over-broad reading of the previous Born normal-graph theorem. That theorem remains valid for the **parent constraint-surface embedding itself**, or for an explicitly constraint-preserving readout subclass in which the readout normal is identified with the parent normal.

Status: `REFUTED` / scope correction.

---

## 4. Minimal-immersion extremality is also insufficient by itself

A natural rescue is to extremize readout volume/area and impose vanishing mean curvature

\[
\mathcal H=\operatorname{tr}_{G_P}\mathrm{II}=0.
\]

Status: `KNOWN_THEOREM` for minimal immersions in a nondegenerate setting.

But `H=0` fixes only the trace of the second fundamental form. For physical tangent dimension greater than one, any nonzero tracefree normal-valued symmetric bilinear form can be added while preserving minimality.

Thus

\[
\boxed{
\texttt{REFUTED: ordinary minimal-surface extremality alone uniquely fixes the nonlinear readout Hessian.}
}

A stronger extrinsic principle is required: e.g. a specified normal connection/second fundamental form, a norm-minimizing functional with fixed boundary data, or independently fixed in/out scattering geometry.
## 5. Consequence for the current P0

Completing every coefficient in `rho_eff^(2), j_eff^(2)` remains useful for the parent constraint embedding and for regression of the local Dirac/HDA construction. It is no longer logically capable, by itself, of selecting a generic physical readout Hessian.

The sharp selector equation must instead act on the **extrinsic readout tensor**

\[
\mathrm{II}_{r_\sigma}
\]

or an equivalent invariant normal jet of `r_sigma`, independently of the unknown scalar coefficient.

A valid completion principle must therefore satisfy all of:

1. fixed upstream of the nonlinear readout coefficient;
2. Diff/Lorentz equivariant after full FP return;
3. zero new canonical pairs;
4. agrees with hard-TT Moller/DeWitt data;
5. reproduces the exact homogeneous endpoint/source benchmarks;
6. yields a scalar readout in the healthy regular class;
7. survives `O_3+`, energy and QFT tests.

Status: research program / `OPEN`.

## Status summary

- `PROVED_HERE`: source-rich `J_2` fixes the parent constraint-normal acceleration, not the intrinsic Hessian of a generic graph-master readout.
- `KNOWN_THEOREM`: isometric immersion fixes the tangential Levi-Civita connection component; its normal second fundamental form is independent extrinsic data.
- `PROVED_HERE`: adding a normal-valued quadratic readout tensor preserves the value, first jet and first nonlinear isometry equation.
- `REFUTED`: FP-fixed Born isometry plus the parent Dirac normal uniquely selects the generic physical readout Hessian.
- `REFUTED`: ordinary mean-curvature/minimal-immersion extremality alone removes the full extrinsic modulus.
- `OPEN`: derive an independently fixed extrinsic second-fundamental-form law or boundary/scattering condition that selects the physical scalar readout without new DOF.