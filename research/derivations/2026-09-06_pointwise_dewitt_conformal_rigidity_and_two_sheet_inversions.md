# Pointwise DeWitt conformal rigidity and the two sheet-inversion branches

**Date:** 2026-09-06

## Purpose

The previous pass generalized the anti-cotangent normal anchor to

\[
F^*G_{DW}=c\,G_{DW},\qquad c=-a^{-1},
\]

and showed that full spatial inverse-soldering is exactly DeWitt-conformal.

The natural next question is whether this conformal freedom is large enough to support an arbitrary nonlinear scalar/volume readout while keeping the hard traceless reflection.

For the **finite-dimensional pointwise metric fiber** the answer is much more rigid than the first-order expansion suggested.

Under the assumptions stated below, the local DeWitt-conformal involutions fixing a reference metric and acting as `-I` on the traceless shape tangent reduce to two branches:

1. full inversion: volume odd, shape odd;
2. unimodular inversion: volume even, shape odd.

In particular, on the volume-odd branch there is no independent nonlinear scalar second jet: the map is locally forced to the exact inverse-soldering involution.

This is a pointwise metric-fiber theorem, **not** yet a theorem on the full CMC/spatial-harmonic reduced coupled field theory.

---

## 1. Pointwise DeWitt fiber

Fix one spatial point and a positive reference metric `bar q`.  Work first in a `bar q`-orthonormal frame so that

\[
\bar q=I.
\]

Let

\[
\mathcal M=\mathrm{SPD}(3)
\]

with DeWitt bilinear form

\[
\boxed{
G_q(u,v)
=\sqrt{\det q}\,
\left[
\operatorname{tr}(q^{-1}u\,q^{-1}v)
-\operatorname{tr}(q^{-1}u)\operatorname{tr}(q^{-1}v)
\right].
}
\]

Status: `KNOWN_THEOREM` / standard ADM kinetic metric up to an irrelevant positive normalization.

The signature is one negative volume direction plus five positive traceless-shape directions.

---

## 2. Exact volume-shape decomposition

Write

\[
\boxed{
q=e^{2\rho}\hat q,
\qquad
\det\hat q=1.
}
\]

For a tangent variation,

\[
q^{-1}\delta q=2\,\delta\rho\,I+\hat A,
\qquad
\operatorname{tr}\hat A=0.
\]

Therefore

\[
\operatorname{tr}(AB)-\operatorname{tr}A\operatorname{tr}B
=
\operatorname{tr}(\hat A\hat B)-24\,\delta\rho\,\delta\sigma.
\]

Since

\[
\sqrt{\det q}=e^{3\rho},
\]

we obtain the exact decomposition

\[
\boxed{
G=e^{3\rho}
\left(
G_{S}-24\,d\rho^2
\right),
}
\]

where `G_S` is the affine-invariant metric on

\[
S=SL(3,\mathbb R)/SO(3).
\]

Status: `PROVED_HERE`.

Introduce

\[
r=e^{3\rho/2}.
\]

Then

\[
\boxed{
G=-\frac{32}{3}\,dr^2+r^2G_S.
}
\]

Thus the pointwise DeWitt fiber is a Lorentzian cone over the five-dimensional shape symmetric space.

Status: `PROVED_HERE`.

---

## 3. Geometry of the shape factor

The shape space

\[
S=SL(3,\mathbb R)/SO(3)
\]

is an irreducible noncompact Riemannian symmetric space, hence Einstein with nonzero scalar curvature.

Status: `KNOWN_THEOREM`.

At the identity, its tangent space is

\[
T_I S=\mathrm{Sym}_0(3),
\]

and its sectional curvature has the standard symmetric-space form

\[
\boxed{
K(X,Y)
=-C\,
\frac{\|[X,Y]\|^2}
{\|X\|^2\|Y\|^2-\langle X,Y\rangle^2},
\qquad C>0,
}
\]

for linearly independent traceless symmetric `X,Y`, up to normalization of `G_S`.

Status: `KNOWN_THEOREM`.

Consequently, for every nonzero `X`:

- choose a nonparallel traceless symmetric `Y` diagonal in the same eigenbasis: `[X,Y]=0`, hence `K(X,Y)=0`;
- choose an off-diagonal traceless symmetric `Z` mixing unequal eigenspaces of `X`: `[X,Z]\neq0`, hence `K(X,Z)<0`.

Therefore no nonzero tangent vector sees one constant sectional curvature in every containing two-plane.

Status: `PROVED_HERE`.

---

## 4. Shape Weyl nullity is zero

Because `S` is Einstein and has dimension five,

\[
R=W+\text{constant-curvature part}.
\]

If a nonzero vector `X` were in the Weyl nullity,

\[
W(X,\cdot,\cdot,\cdot)=0,
\]

then every two-plane containing `X` would have the same sectional curvature, equal to the Einstein constant contribution.

Section 3 gives both a zero-curvature and a negative-curvature plane through every nonzero `X`.

Hence

\[
\boxed{
\mathrm{Null}(W_S)=\{0\}.
}
\]

Status: `PROVED_HERE`.

---

## 5. Weyl nullity of the DeWitt cone

For a metric cone

\[
G=-A\,dr^2+r^2G_S,
\qquad A>0,
\]

over an Einstein base, the Weyl tensor satisfies

\[
W(\partial_r,\cdot,\cdot,\cdot)=0,
\]

and its purely tangential part is the lift of the base Weyl tensor up to the standard `r^2` factor.

Status: `KNOWN_THEOREM` / direct warped-product curvature computation.

Using the zero Weyl nullity of `S`, the full cone therefore has exactly one Weyl-null direction:

\[
\boxed{
\mathrm{Null}(W_G)=\mathrm{span}\{\partial_r\}.
}
\]

Status: `PROVED_HERE`.

This line is the intrinsic volume/radial direction.  It is characterized by the conformal curvature tensor itself, without choosing coordinates.

---

## 6. Any local conformal map preserves the volume line

In dimension `n>=4`, a conformal diffeomorphism preserves the Weyl tensor up to its standard conformal weight and hence preserves the Weyl-null distribution.

Status: `KNOWN_THEOREM`.

Let

\[
F^*G=c\,G
\]

be a local DeWitt-conformal diffeomorphism.

Because the Weyl-null line is unique,

\[
\boxed{
DF(\partial_r)\parallel\partial_r.
}
\]

Since `\partial_r` is non-null and the map is conformal, its orthogonal complement is preserved as well.

Therefore locally

\[
\boxed{
F(r,x)=\big(f(r),\phi(x)\big),
}
\]

with no radial-shape mixing.

Status: `PROVED_HERE`.

This is the key rigidity step.  The mixed `rho X` compensation suggested by a first-order Taylor ansatz cannot be the jet of an exact conformal diffeomorphism of the bare pointwise DeWitt fiber.

---

## 7. Factorized conformal equation

Substitute

\[
F(r,x)=(f(r),\phi(x))
\]

into

\[
G=-A\,dr^2+r^2G_S.
\]

Then

\[
F^*G
=-A f'(r)^2dr^2+f(r)^2\phi^*G_S.
\]

Conformality requires

\[
-A f'^2dr^2+f^2\phi^*G_S
=
c(r,x)\left(-A dr^2+r^2G_S\right).
\]

The radial block gives

\[
\boxed{c=f'^2.}
\]

The shape block gives

\[
\phi^*G_S
=
\frac{f'^2r^2}{f^2}\,G_S.
\]

The left-hand side is independent of `r`; hence the factor

\[
k:=\frac{f'^2r^2}{f^2}
\]

is constant, and `phi` is a homothety of `S`.

Status: `PROVED_HERE`.

---

## 8. The shape homothety is an isometry

The shape metric `G_S` is Einstein with nonzero scalar curvature.

If

\[
\phi^*G_S=kG_S
\]

with constant `k>0`, then scalar curvature of the right-hand side is `R_S/k`, while scalar curvature of the pullback is the same constant `R_S`.

Since `R_S\neq0`,

\[
\boxed{k=1.}
\]

Therefore

\[
\boxed{\phi^*G_S=G_S.}
\]

Status: `PROVED_HERE`.

The radial equation becomes

\[
\boxed{
f'^2=\frac{f^2}{r^2}.}
\]

Hence locally

\[
\boxed{f(r)=Cr\quad\text{or}\quad f(r)=\frac{C}{r}.}
\]

Status: `PROVED_HERE`.

---

## 9. Involutions fixing the symmetric point

Normalize the reference point to

\[
r=1,
\qquad
\hat q=I.
\]

Require

\[
F(1,I)=(1,I).
\]

Then `C=1` in either radial branch.

Thus the only radial possibilities are

\[
\boxed{r\mapsto r}
\]

and

\[
\boxed{r\mapsto r^{-1}}.
\]

Status: `PROVED_HERE`.

Now impose that the shape differential at the fixed point is

\[
D\phi_I=-I
\]

on `Sym_0(3)`.

An isometry is determined locally by its value and first derivative at one point.  On the symmetric space `S`, the isometry fixing `I` with derivative `-I` is the geodesic symmetry

\[
\boxed{
\phi(\hat q)=\hat q^{-1}.
}
\]

Status: `KNOWN_THEOREM` for uniqueness of the local isometry 1-jet and `PROVED_HERE` for the identification with the standard Cartan symmetry.

---

## 10. Branch A: full inversion

Take

\[
r\mapsto r^{-1},
\qquad
\hat q\mapsto\hat q^{-1}.
\]

Since

\[
r=e^{3\rho/2},
\]

this is

\[
\rho\mapsto-\rho.
\]

Therefore

\[
q=e^{2\rho}\hat q
\mapsto
e^{-2\rho}\hat q^{-1}
=q^{-1}
\]

in the `bar q=I` frame.

Restoring the reference metric,

\[
\boxed{
F_{full}(q)=\bar q\,q^{-1}\bar q.
}
\]

Status: `PROVED_HERE`.

Its determinant ratio is

\[
J_3
:=\sqrt{\frac{\det q_-}{\det q_+}}
=e^{-6\rho},
\]

and

\[
\boxed{
F_{full}^*G_{DW}=J_3G_{DW}.
}
\]

The anti-cotangent normal anchor requires

\[
\boxed{
a=-J_3^{-1},\qquad N_-=-J_3N_+.}
\]

Status: `PROVED_HERE`.

The linear tangent is odd on both shape and volume:

\[
\boxed{DF_{full}|_{I}=-I.}
\]

---

## 11. Branch B: unimodular inversion

Take

\[
r\mapsto r,
\qquad
\hat q\mapsto\hat q^{-1}.
\]

Then `rho` and therefore the determinant are unchanged.

In the `bar q=I` frame,

\[
\boxed{
F_{uni}(q)
=(\det q)^{2/3}q^{-1}.
}
\]

Indeed, if

\[
q=e^{2\rho}\hat q,
\]

then

\[
(\det q)^{2/3}q^{-1}
=e^{4\rho}e^{-2\rho}\hat q^{-1}
=e^{2\rho}\hat q^{-1}.
\]

Restoring `bar q`, define the relative determinant

\[
d:=\frac{\det q}{\det\bar q}.
\]

Then

\[
\boxed{
F_{uni}(q)
=d^{2/3}\,\bar q\,q^{-1}\bar q.
}
\]

Status: `PROVED_HERE`.

It satisfies exactly

\[
\boxed{\det F_{uni}(q)=\det q,}
\]

\[
\boxed{F_{uni}^2=I,}
\]

and

\[
\boxed{F_{uni}^*G_{DW}=G_{DW}.}
\]

Status: `PROVED_HERE`.

Its tangent at the reference metric is

\[
\boxed{
DF_{uni}[u]
=-u+\frac23\operatorname{tr}(\bar q^{-1}u)\,\bar q.
}
\]

Thus

\[
DF_{uni}=-I
\]

on traceless shape perturbations, while

\[
DF_{uni}=+I
\]

on the pure volume direction.

Status: `PROVED_HERE`.

The anti-cotangent normal anchor has

\[
\boxed{c=1,\qquad a=-1.}
\]

---

## 12. Classification theorem for the bare pointwise conformal class

Collecting the preceding sections:

> **Theorem (pointwise DeWitt conformal two-branch classification).**
>
> Let `F` be a local conformal diffeomorphism of the pointwise `SPD(3)` DeWitt metric, fixing a reference metric `bar q`.  Assume its differential on the traceless shape tangent is `-I`.  Then the intrinsic Weyl-null splitting forces `F` to preserve the volume and shape foliations.  If `F` is an involution, the radial branch is locally either even or odd.  With the shape derivative fixed to `-I`, the two resulting local branches are the full inversion `F_full` and the determinant-preserving unimodular inversion `F_uni` displayed above.

Status: `PROVED_HERE`, conditional only on the standard conformal/Weyl and symmetric-space facts marked `KNOWN_THEOREM`.

This theorem applies to the **bare pointwise spatial metric fiber**.  It does not include derivative-dependent gauge return, constraint elimination, matter dressing, or the full field-space quotient.

---

## 13. Precise no-go for a bare odd-volume scalar common jet

On Branch A the map is exactly

\[
q_-=\bar q q_+^{-1}\bar q.
\]

Suppose one represents the two sheets in a symmetric local parameter `h` by

\[
q_+=\bar q+h+\mu h\bar q^{-1}h+O(h^3),
\]

\[
q_-=\bar q-h+\mu h\bar q^{-1}h+O(h^3).
\]

Expanding the exact inversion gives

\[
q_+^{-1}
=\bar q^{-1}-\bar q^{-1}h\bar q^{-1}
+(1-\mu)\bar q^{-1}h\bar q^{-1}h\bar q^{-1}
+O(h^3).
\]

Matching the common quadratic coefficient on the two sheets forces

\[
\boxed{\mu=\frac12.}
\]

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: within the bare pointwise DeWitt-conformal, volume-odd, anti-cotangent class,}
}
\]

\[
\boxed{
\texttt{one can freely choose a nonlinear even scalar/volume second jet independently of inverse-soldering.}
}
\]

The only such branch is exact inverse-soldering, whose symmetric second-order coefficient is `mu=1/2`.

This is a much sharper statement than the earlier fixed-chart cubic test.

---

## 14. What the no-go does and does not say about the healthy scalar benchmark

The project previously found a healthy reduced cosmological scalar benchmark in a dressed family with an effective coefficient

\[
\mu_{scalar}>\frac32.
\]

The present theorem does **not** refute that reduced calculation.

It proves instead that such an effective scalar common response cannot be interpreted as an independently chosen **bare pointwise spatial-metric conformal involution** in the volume-odd Branch A.

Therefore at least one of the following must happen in any successful lift:

- the healthy scalar coefficient is generated only after solving Hamiltonian/gauge constraints and is not a coefficient of the bare pointwise metric involution;
- the scalar sector uses the volume-even Branch B at the bare gravitational-fiber level, with the required Janus scalar sign carried by lapse/normal/constraint response rather than by an odd spatial determinant;
- the full field-space readout is conformal only after vertical FP projection rather than pointwise before reduction;
- or one abandons the anti-cotangent/conformal-anchor hypothesis.

Status: `PROVED_HERE` as an exhaustion relative to the stated theorem assumptions; viability of each escape is `CONJECTURE`.

---

## 15. Branch B is structurally interesting but not yet a Janus scalar solution

Branch B has the exact grading

\[
\boxed{
\text{traceless shape odd},\qquad \text{volume even}.
}
\]

This resembles the project's repeated conclusion that one should not impose a uniform antipode on all gravitational directions.

However a published/phenomenological Janus scalar perturbation cannot be claimed from this fact alone.

In particular, Newtonian/cosmological scalar response involves lapse and constrained scalar metric components, not merely the pointwise spatial determinant.

Therefore:

\[
\boxed{
F_{uni}\text{ is a new canonical benchmark, not a completed Janus scalar readout.}
}
\]

Status: `CONJECTURE` as a candidate branch; its exact geometric properties above are `PROVED_HERE`.

---

## 16. Four-dimensional determinant bridge on Branch A

On a no-tilt ADM slice,

\[
\sqrt{|g|}=|N|\sqrt{q}.
\]

For Branch A the spatial determinant ratio is

\[
J_3=\sqrt{\frac{q_-}{q_+}},
\]

and the normal anchor gives

\[
\left|\frac{N_-}{N_+}\right|=J_3.
\]

Therefore the four-dimensional volume ratio is

\[
\boxed{
J_4
:=\sqrt{\frac{|g_-|}{|g_+|}}
=J_3^2.
}
\]

Hence the DeWitt conformal factor satisfies

\[
\boxed{c=J_3=\sqrt{J_4}.}
\]

Status: `PROVED_HERE` under the no-tilt Branch-A normal-anchor assumptions.

This is noteworthy because determinant ratios of exactly the `J_4` type appear in published Janus source equations.  The relation derived here is **our completion result**, not a published Janus derivation.

It gives a concrete bridge to test next against the chain-rule cross-source weights.

---

## 17. Implication for chain-rule source weights

For a matter action minimally coupled to `g_-`, variation with respect to the parent plus-frame variable produces schematically

\[
\delta S_m^-
\sim
\int \sqrt{|g_-|}\,T_-:\delta g_-.
\]

When the parent equation is normalized with the plus measure `sqrt(|g_+|)`, the relative measure contributes

\[
\boxed{J_4=\sqrt{|g_-|/|g_+|}.}
\]

The remaining tensor transformation is the adjoint readout Jacobian `(Dg_-)^dagger`.

Status: `PROVED_HERE` as a chain-rule measure identity.

Thus the determinant factor used in published Janus equations has the correct structural form to arise automatically from a one-parent chain-rule variation.  Equality of the complete published pull-over tensor with the present adjoint readout still requires a separate calculation.

Status of that complete identification: `CONJECTURE`.

---

## 18. Revised decisive tests

The pointwise metric-fiber conformal problem is now essentially classified under its assumptions.  The true uncertainty has moved to the **constraint/gauge lift**.

The next three calculations are therefore:

1. test whether the nonlinear CMC/spatial-harmonic gauge return preserves the Weyl-selected volume/shape splitting modulo vertical terms;
2. determine whether Branch B can reproduce the required scalar Janus source sign through lapse/normal and constraint response while keeping spatial volume even;
3. on Branch A, compute the exact chain-rule adjoint and check whether
   \[
   J_4(Dg_-)^\dagger T_-
   \]
   reproduces the published determinant-weighted pull-over structure in the Newtonian/FLRW limits.

A failure of both Branch A and Branch B after full horizontal projection would be a substantially stronger one-parent no-go than any current reduced benchmark.

---

## Claim-status summary

- `PROVED_HERE`: the pointwise SPD(3) DeWitt metric is the Lorentzian cone `-(32/3)dr^2+r^2G_S` over `SL(3,R)/SO(3)`.
- `KNOWN_THEOREM`: `SL(3,R)/SO(3)` is irreducible symmetric Einstein with nonzero scalar curvature and sectional curvature controlled by matrix commutators.
- `PROVED_HERE`: the shape Weyl tensor has zero nullity because every nonzero tangent lies in both a flat commuting plane and a negatively curved noncommuting plane.
- `PROVED_HERE`: the DeWitt cone Weyl-null distribution is exactly the radial/volume line.
- `KNOWN_THEOREM`: conformal diffeomorphisms preserve Weyl nullity in dimension at least four.
- `PROVED_HERE`: every local DeWitt-conformal map therefore preserves the volume/shape splitting and factorizes locally as `(r,x)->(f(r),phi(x))`.
- `PROVED_HERE`: the shape factor must be an isometry and `f(r)` is locally `Cr` or `C/r`.
- `PROVED_HERE`: fixing the reference point and requiring shape derivative `-I` yields two branches: full inversion and unimodular inversion.
- `PROVED_HERE`: `F_full(q)=bar q q^{-1}bar q`, is volume-odd, DeWitt-conformal with factor `J_3`, and requires `a=-J_3^{-1}` under the anti-cotangent normal anchor.
- `PROVED_HERE`: `F_uni(q)=d^{2/3}bar q q^{-1}bar q`, preserves determinant, is an exact DeWitt isometry, is shape-odd/volume-even, and has `a=-1`.
- `REFUTED`: within the bare pointwise DeWitt-conformal volume-odd anti-cotangent class, an arbitrary nonlinear scalar common second jet can be chosen independently of inverse-soldering.
- `PROVED_HERE`: the symmetric quadratic coefficient of Branch A is `mu=1/2`.
- `PROVED_HERE`: on no-tilt Branch A, `J_4=J_3^2` and the DeWitt conformal factor is `sqrt(J_4)`.
- `PROVED_HERE`: normalizing a minimally coupled minus-matter variation by the plus measure automatically produces the determinant factor `J_4`; the full tensor pull-over identification remains `CONJECTURE`.
- `CONJECTURE`: the healthy scalar reduced response is generated by constraint/FP dressing rather than by a freely chosen bare pointwise volume-odd metric involution.
- `CONJECTURE`: Branch B may provide a cleaner hard-shape grading if scalar Janus response can be carried by lapse/normal/constraint variables.
