# DeWitt conformal anchor and variable relative-normal scale

**Date:** 2026-09-06

## Purpose

The previous pass established, under the special choice of opposite equal-magnitude lapses

\[
N_-=-N_+,
\]

that an anti-cotangent-lifted configuration reflection must preserve the inverse DeWitt kinetic map exactly.

This pass removes that hidden restriction.

The relative-normal analysis already showed that for one parent spacetime vector the two ADM descriptors are related by

\[
N_-=a^{-1}N_+,
\]

with a state-dependent relative-normal coefficient `a[z]` in general.

Once `a` is restored, the exact kinetic condition is not "DeWitt isometry" but a **DeWitt conformal condition with conformal factor fixed by the normal/lapse ratio**.

For strict inverse-soldering on the spatial metric,

\[
q_-=\bar q\,q_+^{-1}\bar q,
\]

the DeWitt metric is conformally preserved exactly, with conformal factor equal to the spatial determinant Jacobian

\[
J_3=\sqrt{\frac{\det q_-}{\det q_+}}.
\]

The anti-cotangent normal anchor is then solved exactly by

\[
\boxed{a=-J_3^{-1},\qquad N_-=-J_3N_+.}
\]

Thus the earlier exact-isometry requirement is a correct special case at `a=-1`, not the general condition.

---

## 1. Setup

Let `C` be the physical/reduced configuration patch, with two spatial metric readouts related by a configuration map

\[
q_-=F(q_+).
\]

Use the canonical anti-cotangent lift

\[
\boxed{
p_-=-\,(DF^{-1})^\dagger p_+.}
\]

Status: `PROVED_HERE` in the preceding pass; this lift is anti-symplectic independently of the DeWitt metric.

Let the plus normal metric velocity be

\[
\dot q_+=N_+\,\mathbb G_{q_+}p_+,
\]

where `mathbb G_q` is the inverse DeWitt kinetic map.

The same parent spacetime deformation is decomposed on the minus reconstruction with

\[
\boxed{N_-=a^{-1}N_+}
\]

on a no-tilt normalized slice.  The general tilted case adds the already separated spatial-shift block.

Status of the descriptor relation: `PROVED_HERE` in the previous relative-normal pass.

---

## 2. General anti-cotangent normal anchor

Chain-rule evolution of the configuration readout gives

\[
\dot q_-=DF\,[N_+\mathbb G_{q_+}p_+].
\]

Intrinsic minus ADM kinematics gives

\[
\dot q_-=N_-\mathbb G_{q_-}p_-
=a^{-1}N_+\mathbb G_{q_-}
\left[-(DF^{-1})^\dagger p_+\right].
\]

Equality for arbitrary `N_+` and `p_+` is therefore equivalent to

\[
\boxed{
DF\,\mathbb G_{q_+}
=-a^{-1}\mathbb G_{q_-}(DF^{-1})^\dagger.
}
\]

Multiplying on the right by `DF^dagger` gives

\[
\boxed{
DF\,\mathbb G_{q_+}\,DF^\dagger
=-a^{-1}\mathbb G_{q_-}.
}
\]

Status: `PROVED_HERE`.

For `a=-1`, this reduces to the previous isometry condition

\[
DF\mathbb G_+DF^\dagger=\mathbb G_-.
\]

Thus the earlier theorem remains valid under its declared equal-magnitude opposite-lapse assumption.

---

## 3. Covariant DeWitt conformal form

Let `G_q` denote the covariant DeWitt metric on configuration tangent vectors.

Suppose `F` is conformal:

\[
\boxed{
G_{F(q)}(DF\,u,DF\,v)=c(q)\,G_q(u,v).
}
\]

Equivalently,

\[
\boxed{F^*G_{DW}=c\,G_{DW}.}
\]

For a nondegenerate bilinear form, this is equivalent on the inverse kinetic map to

\[
\boxed{
DF\,\mathbb G_q\,DF^\dagger
=c(q)\,\mathbb G_{F(q)}.
}
\]

Status: `PROVED_HERE` by inversion of the bilinear form.

Comparing with the normal anchor gives the exact matching rule

\[
\boxed{c(q)=-a(q)^{-1}.}
\]

Hence

\[
\boxed{a(q)=-c(q)^{-1}.}
\]

Status: `PROVED_HERE`.

This is the correct generalization of the previous DeWitt-isometry condition.

---

## 4. Exact spatial inverse-soldering map

Fix a positive spatial reference/midpoint metric `bar q` and define

\[
\boxed{
F_{\bar q}(q)=\bar q\,q^{-1}\bar q.
}
\]

In a pointwise frame with `bar q=I`, this is simply

\[
F(q)=q^{-1}.
\]

Its differential is

\[
\boxed{DF_q[u]=-q^{-1}u\,q^{-1}.}
\]

The standard ADM DeWitt bilinear form can be written, up to an irrelevant positive overall normalization, as

\[
\boxed{
G_q(u,v)
=\int d^3x\,\sqrt q\,
\left[
\operatorname{tr}(q^{-1}u\,q^{-1}v)
-\operatorname{tr}(q^{-1}u)\operatorname{tr}(q^{-1}v)
\right].
}
\]

Status: `KNOWN_THEOREM` / standard ADM kinetic geometry.

Under inversion, the trace bracket is unchanged:

\[
\operatorname{tr}\!\left(F^{-1}DF[u]F^{-1}DF[v]\right)
=\operatorname{tr}(q^{-1}u\,q^{-1}v),
\]

and the single-trace factors each change sign, so their product is also unchanged.

The only change is the volume prefactor.

---

## 5. Determinant conformal factor

For

\[
q_-=\bar q\,q_+^{-1}\bar q,
\]

we have

\[
\det q_-=
\frac{(\det\bar q)^2}{\det q_+}.
\]

Therefore

\[
\frac{\sqrt{\det q_-}}{\sqrt{\det q_+}}
=\frac{\det\bar q}{\det q_+}
=\sqrt{\frac{\det q_-}{\det q_+}}.
\]

Define

\[
\boxed{
J_3(q)
:=\sqrt{\frac{\det q_-}{\det q_+}}
=\frac{\det\bar q}{\det q_+}.
}
\]

Then the inverse-soldering map satisfies exactly

\[
\boxed{
F_{\bar q}^*G_{DW}
=J_3\,G_{DW}.
}
\]

Status: `PROVED_HERE`.

Thus spatial inverse-soldering is not a DeWitt isometry on the full traceful metric space; it is an exact **DeWitt conformal transformation**.

---

## 6. Exact normal-scale compensation

The general anchor matching condition is

\[
c=-a^{-1}.
\]

For inverse-soldering, `c=J_3`.  Therefore

\[
\boxed{
a=-J_3^{-1}.}
\]

Equivalently,

\[
\boxed{
N_-=a^{-1}N_+=-J_3N_+.
}
\]

Status: `PROVED_HERE` for the pure-normal kinetic block under the anti-cotangent lift.

This is an exact result, not a perturbative statement.

At the symmetric/unimodular point where

\[
J_3=1,
\]

we recover

\[
\boxed{a=-1,\qquad N_-=-N_+.}
\]

So the previously studied opposite-equal-lapse branch is the unit-determinant subcase.

---

## 7. Unimodular hard sector closes the DeWitt anchor exactly

Take the undressed exponential hard chart

\[
\boxed{q_+=\bar q\,e^X,}
\]

with `X` `bar q`-self-adjoint and pointwise tracefree:

\[
\operatorname{tr}X=0.
\]

Then

\[
\det(q_+)/\det(\bar q)=e^{\operatorname{tr}X}=1.
\]

Hence

\[
J_3=1.
\]

The minus inverse-soldered metric is

\[
\boxed{q_-=\bar q\,e^{-X}.}
\]

Therefore on this pointwise unimodular sector

\[
\boxed{F^*G_{DW}=G_{DW}}
\]

exactly for arbitrary finite amplitude `X`.

Status: `PROVED_HERE` for the pointwise unimodular metric fiber.

This explains the previous perturbative selection

\[
\mu_{TT}=\frac12,
\qquad
\nu_{TT}=0:
\]

it is the Taylor expansion of the exact inversion/isometry

\[
e^X\longmapsto e^{-X}.
\]

The exact hard kinetic anchor is therefore not merely a second-order accident.

---

## 8. Relation to symmetric-space geometry

At fixed spatial point and fixed determinant, positive-definite metrics form the homogeneous space

\[
SL(3,\mathbb R)/SO(3)
\]

with the affine-invariant trace metric induced by the DeWitt form on traceless tangents.

The map

\[
q\mapsto q^{-1}
\]

at the identity is the standard geodesic symmetry of this symmetric space.

Status: `KNOWN_THEOREM` for the finite-dimensional symmetric-space statement.

Project interpretation:

\[
\boxed{
\text{the hard pointwise Janus reflection coincides with a genuine symmetric-space geodesic inversion.}
}
\]

Status of the identification on the pointwise unimodular fiber: `PROVED_HERE`; extension to the full spatially transverse reduced field space is still `CONJECTURE` because nonlinear gauge-slice return must be included.

---

## 9. Why this does not resurrect strict inverse-soldering as the full theory

The scalar cosmological benchmark previously found that using the same strict midpoint coefficient

\[
\mu=\frac12
\]

as the scalar common second jet fails the primitive scalar kinetic test, while an explicit healthy region exists for

\[
\mu_{scalar}>\frac32.
\]

That result remains unchanged.

The present theorem applies to the **hard/unimodular physical kinetic sector**.

Therefore the correct conclusion is not

\[
\text{strict inverse-soldering everywhere}.
\]

It is the sectoral statement

\[
\boxed{
\text{hard unimodular block: exact inverse-soldering/geodesic symmetry survives,}
}
\]

while

\[
\boxed{
\text{constrained scalar/volume block: reconstructed even soldering remains necessary.}
}
\]

Status: `PROVED_HERE` as a synthesis of the two established benchmarks; full coupled implementation remains `CONJECTURE`.

---

## 10. First-order conformal test for the one-parameter dressed chart

The previous pass computed for

\[
q(X)=I+X+\mu X^2+O(X^3)
\]

the pullback DeWitt metric

\[
\mathcal G_X=\mathcal G_0+C_X+O(X^2),
\]

where

\[
\begin{aligned}
C_X(Y,Z)
=&(2\mu-1)
\big[
\operatorname{tr}(XYZ)+\operatorname{tr}(YXZ)
-\operatorname{tr}(XY)\operatorname{tr}Z
-\operatorname{tr}(XZ)\operatorname{tr}Y
\big]
\\
&+\frac12\operatorname{tr}X
\big[
\operatorname{tr}(YZ)-\operatorname{tr}Y\operatorname{tr}Z
\big].
\end{aligned}
\]

A reflection `X->-X` is conformal to first odd order only if there exists a scalar linear functional `ell(X)` such that

\[
\boxed{2C_X(Y,Z)+\ell(X)\mathcal G_0(Y,Z)=0}
\]

for all physical tangent `Y,Z`.

Status: `PROVED_HERE`.

---

## 11. TT anisotropy cannot be absorbed by the lapse scale

For traceless TT `X,Y,Z`,

\[
C_X^{TT}(Y,Z)
=2(2\mu-1)\operatorname{tr}(XYZ).
\]

For generic TT `X`, the trilinear form

\[
(Y,Z)\mapsto\operatorname{tr}(XYZ)
\]

is not proportional to the DeWitt TT bilinear form

\[
(Y,Z)\mapsto\operatorname{tr}(YZ).
\]

Therefore no scalar conformal factor `ell(X)` can remove this anisotropic defect unless

\[
\boxed{\mu_{TT}=\frac12.}
\]

Status: `PROVED_HERE`.

Thus allowing the state-dependent lapse/normal factor does **not** rescue an arbitrary dressed coefficient in the hard TT sector.

The earlier TT selection remains robust.

---

## 12. Pure volume direction is different

Take instead a pure trace base deformation

\[
X=\alpha I.
\]

Then for arbitrary tangent `Y,Z`,

\[
\boxed{
C_{\alpha I}(Y,Z)
=\left(4\mu-\frac12\right)\alpha\,\mathcal G_0(Y,Z).
}
\]

Status: `PROVED_HERE`.

Hence the entire first odd defect is **purely conformal** in a volume direction for any `mu`.

The reflection can therefore be kinetically matched by a suitable state-dependent `a` at this order.

This is exactly the behavior expected from the exact inverse-soldering conformal factor and explains why the scalar/volume coefficient need not equal the TT coefficient merely from the normal kinetic anchor.

---

## 13. Geometric meaning of the TT/scalar split

The preceding results sharpen the operator-valued second-jet picture.

The hard traceless anisotropic block is constrained by a genuine isometry condition:

\[
\boxed{\mu_{TT}=\frac12}
\]

in the simple exponential chart.

The pure volume block is only constrained up to a conformal factor that can be absorbed by the relative normal scale:

\[
\boxed{c=-a^{-1}.}
\]

Longitudinal/scalar-shear components are not independent physical graviton directions and must be treated together with the spatial shift / FP connection.

Therefore a single universal coefficient was indeed too restrictive, but now for a precise geometric reason:

\[
\boxed{
\text{traceless horizontal anisotropy, volume, and vertical longitudinal directions obey different anchor equations.}
}
\]

Status: `PROVED_HERE` at the linearized block-decomposition level; nonlinear coupled realization remains `CONJECTURE`.

---

## 14. Constraint-slice second jet: intrinsic versus normal components

Let `S` be a regular gauge-fixed constraint slice embedded in the full metric configuration space `M`, with physical tangent `H=T_{q_0}S` at the background.

The Gauss formula decomposes the ambient Levi-Civita derivative as

\[
\boxed{
\nabla^M_XY
=\nabla^S_XY+II(X,Y),
}
\]

where `II` is the second fundamental form normal to the slice.

Status: `KNOWN_THEOREM`.

Consequently:

- the **tangential** second jet is fixed by the intrinsic reduced DeWitt connection if one chooses geodesic-normal physical coordinates;
- the **normal/constraint** second jet is fixed by the nonlinear Hamiltonian and gauge constraints;
- these are geometrically distinct pieces and need not share one coefficient.

On a flat time-symmetric vacuum background, a first-order TT deformation satisfies the linearized scalar and spatial-gauge constraints.  At second order, the correction `c[h,h]` obeys schematically

\[
R^{(1)}[c]=-R^{(2)}[h,h],
\]

\[
L^{(1)}[c]=-L^{(2)}[h,h].
\]

The scalar/longitudinal solution lies in the complement of the TT tangent, while its homogeneous TT part is not fixed by these elliptic equations.

Status: `PROVED_HERE` at the linearized York-decomposition level; exact nonlinear slice statement is `CONJECTURE`.

Thus the earlier proposed operator-valued common second jet has a natural Gauss decomposition rather than being an ad hoc sector patch.

---

## 15. Explicit flat orthogonality of constraint corrections

At `q_0=delta`, a TT tangent satisfies

\[
\partial^ih_{ij}=0,
\qquad
h^i{}_i=0.
\]

A pure trace correction `f delta_{ij}` obeys

\[
G_0(h,f\delta)=0.
\]

A longitudinal correction

\[
(K\xi)_{ij}=\partial_i\xi_j+\partial_j\xi_i
\]

obeys, after integration by parts,

\[
G_0(h,K\xi)=0.
\]

Status: `PROVED_HERE`.

Therefore the second-order scalar/longitudinal correction required to stay on the constraint/gauge slice does not alter the first intrinsic TT Christoffel coefficient.

The tangential geodesic-normal component remains independently selectable/fixed as

\[
\boxed{
B_{TT}(X,Y)
=\frac12P_{TT}(XY+YX)
}
\]

in the simple flat chart, equivalently

\[
B_{TT}(X,X)=P_{TT}(X^2).
\]

Status: `PROVED_HERE` from the cubic DeWitt calculation plus orthogonal decomposition.

This is the bilinear form corresponding to `mu_TT=1/2` when

\[
q=I+X+\frac12B(X,X)+\cdots.
\]

---

## 16. Scope correction to the previous P0

Previous formulation:

\[
F^*G_{DW}=G_{DW}
\]

was stated as the core normal/refoliation condition.

Correct general formulation:

\[
\boxed{
F^*G_{DW}=c\,G_{DW},
\qquad
c=-a^{-1},
}
\]

plus the separate tilt/shift FP equations.

Therefore:

- exact DeWitt isometry remains required on the `a=-1` branch;
- exact conformal DeWitt maps survive when the relative-normal scale is allowed to vary;
- anisotropic nonconformal horizontal defects remain fatal unless removed by changing the physical readout;
- pure vertical defects may still be removable by the full gauge connection.

Status: `PROVED_HERE`.

This is a strengthening/generalization, not a refutation of the earlier equal-lapse theorem.

---

## 17. Revised P0

The next decisive test should use the full descriptor pair rather than freeze the lapse ratio.

### P0-A — hard anisotropic block

Use

\[
q_-\simeq\bar q q_+^{-1}\bar q
\]

on the unimodular physical hard block and verify that the nonlinear gauge-return map preserves the reduced DeWitt isometry modulo vertical terms.

### P0-B — volume/scalar block

Determine the scalar conformal factor `c[z,psi]` of the reconstructed readout and solve

\[
\boxed{a=-c^{-1}}
\]

simultaneously with the full CMC/spatial-harmonic FP equations.

### P0-C — mixed TT-scalar block

Compute the mixed horizontal defect.  Any part not expressible as a conformal scalar times the DeWitt metric or as a vertical FP correction is a physical obstruction.

This mixed block is now the cleanest falsifier.

---

## Claim-status summary

- `PROVED_HERE`: with general relative-normal ratio `N_-=a^{-1}N_+`, anti-cotangent ADM kinematics requires `DF mathbb G_+ DF^dagger = -a^{-1} mathbb G_-`.
- `PROVED_HERE`: a DeWitt-conformal configuration map `F^*G=cG` satisfies the kinetic anchor iff `c=-a^{-1}`.
- `PROVED_HERE`: spatial inverse-soldering `q_-=bar q q_+^{-1}bar q` is exactly DeWitt-conformal with factor `J_3=sqrt(det q_-/det q_+)`.
- `PROVED_HERE`: its exact pure-normal anchor is `a=-J_3^{-1}`, equivalently `N_-=-J_3N_+`.
- `PROVED_HERE`: on the pointwise unimodular exponential sector `q_+=bar q e^X`, `tr X=0`, inverse-soldering is an exact DeWitt isometry and `q_-=bar q e^{-X}`.
- `KNOWN_THEOREM`: the fixed-determinant positive-metric fiber is the symmetric space `SL(3,R)/SO(3)` with inversion as geodesic symmetry at the identity.
- `PROVED_HERE`: allowing variable `a` does not remove the hard TT anisotropic defect of a generic dressed coefficient; the fixed-flat-TT chart still requires `mu_TT=1/2`.
- `PROVED_HERE`: a pure volume base deformation produces only a conformal first-order DeWitt defect, so its coefficient is not fixed by the kinetic anchor alone.
- `KNOWN_THEOREM`: Gauss decomposition separates intrinsic reduced connection from normal second fundamental form.
- `PROVED_HERE`: flat trace and longitudinal second-order constraint corrections are DeWitt-orthogonal to TT tangents, so they do not change the first intrinsic TT Christoffel coefficient.
- `CONJECTURE`: the nonlinear CMC/spatial-harmonic gauge-return of the hard inverse-soldering map remains an isometry on the reduced quotient modulo vertical terms.
- `CONJECTURE`: the healthy scalar common response can be implemented through the conformal normal-scale plus full FP constraint block without introducing a new graviton pair.
