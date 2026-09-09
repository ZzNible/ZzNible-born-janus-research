# Exact adapted-clock Dirac reduction and realization of the isotropic Janus projector

**Date:** 2026-09-09

## Executive result

The previous correction showed that a local normal-velocity readout cannot be rejected from `d^2L/dN^2` at fixed coordinate velocity.  The next required step was therefore the exact Dirac/Legendre reduction of the adapted clock block, including a generic nonlinear matter Hamiltonian such as canonical KG.

That calculation can be done exactly.

Take a normalized gauge pair `(T,Pi)` and a matter block whose off-slice metric readout depends on the normalized clock velocity

\[
 v:=\dot T/N.
\]

The local first-order block is

\[
\boxed{
L=N\big[\Pi(v-1)-h(v;z,m)\big]
}
\]

with all other canonical one-forms suppressed.

For `h_vv != 0` the Dirac algorithm gives one second-class pair and reduces to the canonical scalar

\[
\boxed{
C_{can}=P_T+h(1).
}
\]

The original gravitational gauge momentum is shifted by

\[
\boxed{
\Pi=P_T+h_v(1).
}
\]

and the lapse equation written in the original gravitational variable `Pi` is

\[
\boxed{
\Pi+h(1)-h_v(1)=0.
}
\]

Thus the normal-velocity readout does not add a degree of freedom and does not destroy lapse affinity.  Its physical effect on the original gravitational scalar source is the exact **Legendre source reaction**

\[
\boxed{h\mapsto h-h_v.}
\]

For the projective isotropic extension

\[
 b(v)=\frac{a}{1-yv},
 \qquad
 y=1-\Omega^{-1},
 \qquad
 \Omega=b/a
\]

on the physical slice `v=1`, the standard matter stress identity

\[
 b\,\partial_b h=-b^3S
\]

gives

\[
\boxed{
h_v(1)=-(\Omega-1)b^3S.
}
\]

Since `h(1)=b^3 rho`, the gravitational lapse source becomes

\[
\boxed{
h-h_v=b^3\big[\rho+(\Omega-1)S\big].
}
\]

Dividing by the plus coordinate volume `a^3` yields

\[
\boxed{
\rho_X
=\Omega^3\big[\rho+(\Omega-1)S\big],
}
\]

which is **exactly** the unique isotropic source transport previously derived from the Janus dust/radiation endpoints,

\[
\boxed{
\mathsf M_\Omega:
\rho\mapsto\rho+(\Omega-1)S.
}
\]

Together with the previously derived spatial Jacobian component

\[
S_X=\Omega S
\]

on the isotropic stress space, the projective normal-velocity Legendre reaction realizes

\[
\boxed{
\mathsf M_\Omega=P_D+\Omega P_R.
}
\]

This is not limited to dust or radiation.  It holds for **arbitrary homogeneous isotropic minimally coupled matter** for which the standard stress-variation identity is valid.

For canonical homogeneous KG,

\[
h_{KG}=A b^{-3}+C b^3,
\]

the nonlinear clock block is Dirac-regular on the positive-energy regular branch and gives

\[
\boxed{
h-h_v
=A b^{-3}(3\Omega-2)
+C b^3(4-3\Omega).
}
\]

This is precisely

\[
b^3[\rho+(\Omega-1)S]
\]

for homogeneous KG.

Therefore the generic-KG question is no longer `OPEN` at the minisuperspace Legendre level:

\[
\boxed{
\texttt{PROVED_HERE: homogeneous canonical KG passes the exact adapted-clock Dirac/Legendre reduction and realizes the same isotropic projector source law.}
}
\]

The remaining hard problem is 3+1: promote the construction to a Diff-equivariant normal/frame extension with the required spatially nonlocal normal-weight covariance, and prove one first-class scalar/HDA rather than only the homogeneous constraint.

---

## 1. Adapted clock block

On a regular local gauge chart use a normalized canonical gauge coordinate `T` with reference gravitational momentum `Pi`.

Suppress all spectator physical and matter canonical one-forms and write

\[
\boxed{
L
=\Pi\dot T-N\Pi-Nh(v;z,m),
\qquad
v:=\frac{\dot T}{N}.
}
\]

Equivalently,

\[
\boxed{
L=N\left[\Pi(v-1)-h(v;z,m)\right].
}
\]

Status: candidate local Route-B block in adapted normal coordinates.

The physical normalized clock equation in the absence of the readout deformation is `v=1`.

Status: prior `PROVED_HERE` / normalization of the FP clock.

---

## 2. Canonical momenta

Treat `T` and `Pi` as configuration variables for the Dirac analysis of this first-order block.

The canonical momenta are

\[
\boxed{
P_T
=\frac{\partial L}{\partial\dot T}
=\Pi-h_v(v),
}
\]

and

\[
\boxed{P_\Pi=0.}
\]

Status: `PROVED_HERE`.

For a generic nonlinear matter block with

\[
h_{vv}\neq0,
\]

the first relation can be locally inverted for `v` as a function of `P_T-Pi` and the spectator variables.

Status: `PROVED_HERE` on a regular Legendre patch.

---

## 3. Canonical Hamiltonian before the secondary constraint

The canonical Hamiltonian is

\[
\begin{aligned}
H_c
&=P_T\dot T-L\\
&=N\left[(P_T-\Pi)v+\Pi+h(v)\right].
\end{aligned}
\]

Using

\[
P_T-\Pi=-h_v(v),
\]

one obtains

\[
\boxed{
H_c
=N\left[\Pi+h(v)-v h_v(v)\right].
}
\]

Status: `PROVED_HERE`.

---

## 4. Dirac secondary constraint

The primary constraint is

\[
\boxed{\phi_1:=P_\Pi\approx0.}
\]

Status: `PROVED_HERE`.

Preserving it gives

\[
\dot P_\Pi=-\frac{\partial H_c}{\partial\Pi}.
\]

From

\[
P_T-\Pi+h_v(v)=0
\]

one has

\[
\frac{\partial v}{\partial\Pi}=\frac1{h_{vv}}.
\]

Then

\[
\frac{\partial}{\partial\Pi}
\left[\Pi+h-vh_v\right]
=1-v.
\]

Therefore the secondary constraint is

\[
\boxed{\phi_2:=v-1\approx0.}
\]

Status: `PROVED_HERE`.

For `h_vv != 0`,

\[
\boxed{
\{\phi_1,\phi_2\}
\propto\frac1{h_{vv}}\neq0,
}
\]

so the pair is second class.

Status: `PROVED_HERE`.

It removes exactly the auxiliary first-order doubling and leaves one canonical clock pair.

Status: `PROVED_HERE` DOF count.

---

## 5. Exact reduced scalar

On

\[
v=1,
\]

the momentum relation becomes

\[
\boxed{
\Pi=P_T+h_v(1).
}
\]

Status: `PROVED_HERE`.

Substitute this and `v=1` into the canonical Hamiltonian:

\[
\begin{aligned}
H_{red}
&=N\left[\Pi+h(1)-h_v(1)\right]\\
&=N\left[P_T+h(1)\right].
\end{aligned}
\]

Thus

\[
\boxed{
C_{can}=P_T+h(1).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The lapse remains an affine multiplier.

Status: `PROVED_HERE`.

---

## 6. Affine clock blocks as a separate regular case

If

\[
h(v)=A+Bv,
\]

then `h_vv=0` and the inversion used above is unavailable.

Status: observation.

Now

\[
P_T=\Pi-B
\]

is itself a primary constraint together with `P_Pi=0`.

The pair is second class whenever the ordinary first-order block is nondegenerate, and eliminating it gives

\[
\boxed{
H_{red}=N[P_T+A+B]=N[P_T+h(1)].
}
\]

Status: `PROVED_HERE`.

Thus dust and radiation fit continuously into the same reduced formula even though their constraint bookkeeping is the affine special case.

---

## 7. The source seen by the original gravitational scalar

Before replacing `Pi` by the true canonical momentum `P_T`, the lapse equation is

\[
\boxed{
\Pi+h(v)-v h_v(v)=0.
}
\]

Status: `PROVED_HERE`.

On the normalized physical clock shell `v=1`,

\[
\boxed{
\Pi+h(1)-h_v(1)=0.
}
\]

Status: `PROVED_HERE`.

Therefore the matter source entering the **original gravitational constraint variable** `Pi` is

\[
\boxed{
h_{grav}:=h-h_v.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The canonical variable after coupling is instead

\[
P_T=\Pi-h_v.
\]

Hence the source reaction is encoded as a matter-dependent shift between the original pure-gravity constraint momentum and the Darboux momentum of the coupled theory.

Status: `PROVED_HERE`.

This is exactly the type of matter-induced momentum reaction anticipated by Route B.

---

## 8. Why the canonical form does not erase the source reaction

It is tempting to look only at

\[
C_{can}=P_T+h(1)
\]

and conclude that the source has returned to strict own-sheet substitution.

That conclusion would confuse the coupled Darboux momentum `P_T` with the original gravitational constraint variable `Pi`.

Status: `PROVED_HERE` distinction.

Their relation is

\[
\boxed{\Pi=P_T+h_v(1).}
\]

and therefore

\[
P_T+h(1)=0
\]

is identically equivalent to

\[
\boxed{\Pi+h(1)-h_v(1)=0.}
\]

Status: `PROVED_HERE`.

Thus the modified gravitational source is not lost by canonicalization; it is carried by the matter-dependent momentum transvection.

Status: `PROVED_HERE`.

No second gravitational phase space is introduced.

Status: `PROVED_HERE`.

---

## 9. Projective isotropic extension

Take

\[
\boxed{
b(v)=\frac{a}{1-yv}}
\]

with physical slice at `v=1`.

Define

\[
\boxed{
\Omega:=\frac ba,
\qquad
y=1-\Omega^{-1}.
}
\]

Status: prior/current `PROVED_HERE`.

Differentiate:

\[
\frac{b_v}{b}
=\frac{y}{1-yv}.
\]

At `v=1`,

\[
\boxed{
\frac{b_v}{b}
=\frac{y}{1-y}
=\Omega-1.
}
\]

Status: `PROVED_HERE`.

---

## 10. Universal isotropic stress identity

For homogeneous minimally coupled matter with Hamiltonian per comoving coordinate volume

\[
\boxed{h(b)=b^3\rho,}
\]

the spatial metric variation at fixed canonical matter variables gives

\[
\boxed{
b\frac{\partial h}{\partial b}=-b^3S,}
\]

where

\[
S=q^{ij}T_{ij}.
\]

Status: `PROVED_HERE` from the standard canonical stress variation; checked previously for dust, radiation, and KG.

For a perfect fluid `S=3p`, this reduces to

\[
bh_b=-3pb^3.
\]

Status: `KNOWN_THEOREM` / direct consequence.

---

## 11. Exact Legendre source reaction equals the projector map

By the chain rule,

\[
\boxed{
h_v=h_b b_v.}
\]

At `v=1`, use Sections 9--10:

\[
\begin{aligned}
h_v
&=\left(bh_b\right)\frac{b_v}{b}\\
&=-b^3S(\Omega-1).
\end{aligned}
\]

Thus

\[
\boxed{
h_v(1)=-(\Omega-1)b^3S.}
\]

Status: `PROVED_HERE`.

Since

\[
h(1)=b^3\rho,
\]

the original gravitational scalar source is

\[
\boxed{
h-h_v
=b^3\left[\rho+(\Omega-1)S\right].}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Now

\[
b^3=\Omega^3a^3.
\]

Therefore the source density measured against the plus coordinate volume is

\[
\boxed{
\rho_X
=\Omega^3\left[\rho+(\Omega-1)S\right].
}
\]

Status: `PROVED_HERE`.

This is exactly the energy component of the previously derived isotropic transport

\[
\boxed{
\mathcal M_\Omega[T]
=T+(\Omega-1)\mathcal R[T].
}
\]

Status: `PROVED_HERE` matching the earlier unique dust/radiation source map.

---

## 12. Spatial pressure component

The previous exact FLRW stress-Jacobian theorem for

\[
M=N,
\qquad
b=\frac{a}{1-a\dot\chi/N}
\]

gave

\[
(A,B,C,D)=(1,1-\Omega,0,\Omega).
\]

Status: prior `PROVED_HERE`.

Hence for isotropic matter

\[
\boxed{
p_X=\Omega^3\Omega p.}
\]

or equivalently

\[
\boxed{S_X=\Omega^3\Omega S.}
\]

when the determinant factor is included.

Status: prior/current `PROVED_HERE`.

After factoring out `J=Omega^3`, the intrinsic stress-space map is therefore

\[
\boxed{
(\rho,S)\mapsto
\left(\rho+(\Omega-1)S,\;\Omega S\right).
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\mathsf M_\Omega
=\begin{pmatrix}
1&\Omega-1\\
0&\Omega
\end{pmatrix}
=P_D+\Omega P_R.
}
\]

Status: `PROVED_HERE`.

This is the exact unique linear dust/radiation transport found before the projective construction.

---

## 13. Dust and radiation checks

### Dust

For `S=0`,

\[
\boxed{h-h_v=b^3\rho.}
\]

After dividing by `a^3`,

\[
\boxed{\rho_X=\Omega^3\rho.}
\]

Status: `PROVED_HERE`, matching the source-audited dust determinant factor.

### Radiation

For `S=\rho`,

\[
\boxed{
h-h_v=b^3\Omega\rho.}
\]

Hence

\[
\boxed{\rho_X=\Omega^4\rho.}
\]

and after the determinant `Omega^3` is separated the additional factor is

\[
\boxed{\Upsilon_{rad}=\Omega=b/a.}
\]

Status: `PROVED_HERE`, matching the source-audited Janus radiation endpoint.

---

## 14. General constant-w check

For

\[
h_w=Q_wb^{-\alpha},
\qquad
\alpha=3w,
\]

one has

\[
bh_b=-\alpha h.
\]

Thus

\[
\boxed{
h_v=-\alpha(\Omega-1)h}
\]

and

\[
\boxed{
h-h_v
=h\left[1+\alpha(\Omega-1)\right].}
\]

Status: `PROVED_HERE`.

For `alpha=0` and `alpha=1` this gives exactly the dust and radiation factors.

For generic constant `w`, this differs nonlinearly from the separate EOS-preserving Bianchi interpolation `Omega^alpha` except to first order around `Omega=1`.

Status: `PROVED_HERE`.

There is no contradiction: `Omega^(3w)` was derived under the additional assumption that each EOS line is preserved by a scalar-multiple source map; the universal linear chain-rule operator cannot preserve a continuum of EOS lines.

Status: prior/current `PROVED_HERE` / previous `REFUTED` universal-EOS claim.

---

## 15. Exact homogeneous canonical KG block

For a homogeneous canonical KG field, write

\[
\boxed{
h_{KG}(b)=A b^{-3}+C b^3,}
\]

with

\[
A=\frac{\pi_\phi^2}{2},
\qquad
C=V(\phi)
\]

up to the fixed coordinate-volume convention.

Status: `KNOWN_THEOREM`.

For the projective extension define

\[
s(v):=1-yv,
\qquad
b=a/s.
\]

Then

\[
\boxed{
h_{KG}(v)
=Aa^{-3}s^3
+Ca^3s^{-3}.}
\]

Status: `PROVED_HERE`.

Differentiate:

\[
\boxed{
h_v
=-3yAa^{-3}s^2
+3yCa^3s^{-4}.}
\]

Status: `PROVED_HERE`.

At `v=1`, `s=a/b=Omega^{-1}`.  The kinetic contribution obeys

\[
\frac{h_{v,K}}{h_K}
=-3(\Omega-1),
\]

while the potential contribution obeys

\[
\frac{h_{v,V}}{h_V}
=+3(\Omega-1).
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
h_{KG}-h_{v,KG}
=A b^{-3}(3\Omega-2)
+C b^3(4-3\Omega).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

---

## 16. KG stress check

For homogeneous KG,

\[
\rho=K+V,
\qquad
p=K-V,
\qquad
S=3(K-V),
\]

with

\[
b^3K=A b^{-3},
\qquad
b^3V=C b^3.
\]

Status: `KNOWN_THEOREM` / direct canonical KG stress.

Then

\[
\begin{aligned}
b^3[\rho+(\Omega-1)S]
={}&b^3[(K+V)+3(\Omega-1)(K-V)]\\
={}&A b^{-3}(3\Omega-2)
+C b^3(4-3\Omega).
\end{aligned}
\]

Status: `PROVED_HERE`.

Thus the exact KG Dirac/Legendre source agrees identically with the universal isotropic projector formula.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

---

## 17. KG Dirac regularity

The second clock derivative is

\[
\boxed{
h_{vv}
=6Aa^{-3}y^2s
+12Ca^3y^2s^{-5}.}
\]

Status: prior/current `PROVED_HERE`.

On the regular positive-energy branch

\[
A\ge0,
\qquad
C\ge0,
\qquad
y\neq0,
\qquad
s>0,
\]

one has

\[
\boxed{h_{vv}>0}
\]

unless both matter amplitudes vanish.

Status: `PROVED_HERE`.

Therefore the nonlinear KG clock Legendre map is locally invertible and the second-class pair in Sections 2--5 is regular.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Hence

\[
\boxed{
\texttt{REFUTED: nonlinear homogeneous positive-energy KG clock curvature by itself creates a Legendre degeneracy in the projective adapted-clock block.}
}
\]

---

## 18. Degree-of-freedom count

Before the Dirac elimination the first-order clock block is represented by the variables

\[
(T,\Pi;P_T,P_\Pi).
\]

The two second-class conditions remove two phase-space dimensions, leaving exactly one canonical pair `(T,P_T)`.

Status: `PROVED_HERE`.

No extra homogeneous gravitational or clock Cauchy datum is introduced.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The matter sector keeps its original canonical pair(s).

Status: `PROVED_HERE`.

The gravitational/matter split of the canonical momentum is shifted, but the total phase-space dimension is unchanged.

Status: `PROVED_HERE`.

---

## 19. Canonical transvection interpretation

Define

\[
\boxed{F(z,m):=h_v(1;z,m).}
\]

Then

\[
\boxed{\Pi=P_T+F.}
\]

Status: `PROVED_HERE`.

If `F` is independent of `T` and `Pi` on the chosen slice patch, the exact Hamiltonian flow generated by

\[
\boxed{G=T F}
\]

shifts the gauge momentum and simultaneously supplies the companion transformation of all physical/matter variables required to preserve the total symplectic form.

Status: `KNOWN_THEOREM` / Hamiltonian canonical flow; `PROVED_HERE` locally.

At

\[
T=0,
\]

the companion transformation of the physical variables vanishes while the momentum transvection remains encoded in the normal derivative.

Status: `PROVED_HERE`.

Thus the projective source reaction is naturally a **constraint-normal canonical transvection**, not a second graviton or an additional matter potential.

Status: `PROVED_HERE` as local canonical interpretation.

---

## 20. What is and is not solved

### Solved in this note

1. Exact adapted-clock Dirac/Legendre reduction for nonlinear matter.
2. Exact lapse affinity after reduction on the local homogeneous block.
3. No-new-DOF count.
4. Exact realization of the isotropic projector source map.
5. Exact homogeneous KG source formula.
6. Local KG Legendre regularity on the positive branch.
7. Canonical transvection interpretation of the original gravitational source shift.

Status: `PROVED_HERE`.

### Not solved

1. A 3+1 Diff-equivariant tensorial projective readout.
2. Spatially nonlocal normal-weight redressing required by the hard reconstructed TT/nonlocal sector.
3. Exact local HDA closure for all spatially varying lapse/shift descriptors.
4. Compatibility with anisotropic stresses beyond the isotropic projector subspace.
5. Global FP patches / Gribov-type issues.
6. Whether the physical metric reconstruction remains matter-independent in a globally canonical chart, rather than only on the selected physical slice.

Status: `OPEN`.

---

## 21. Revised P0 frontier

The immediate P0 is no longer the homogeneous KG Legendre transform: that block passes.

The correct next test is a **first nonhomogeneous scalar-bracket benchmark** for the projective normal transvection.

A minimal version should:

1. use one regular full-FP clock field `T(x)`;
2. choose a spatial conformal projective extension whose isotropic reduction is
   \[
   \partial_v\ln b|_{v=1}=\Omega-1;
   \]
3. keep the physical slice metrics fixed and matter-independent;
4. include one canonical KG sector;
5. derive the local momentum transvection `F(x)=h_v(x)`;
6. restore canonical variables with the full companion transformation generated by `G=\int T F`;
7. compute the first nontrivial `\{C[N],C[M]\}` term with spatially varying `N,M`;
8. verify whether the residual is exactly a momentum constraint or reproduces the previously isolated nonlocal lapse-weight obstruction.

Status: `OPEN`.

If this nonhomogeneous bracket passes, the projective normal-transvection route becomes a serious candidate for the parent scalar completion.  If it fails in a way not removable by the already-required normal-weight conjugation, the route receives a sharp 3+1 no-go.

---

## Supersession update

The immediately preceding note `db8f175...` correctly refuted the fixed-coordinate-velocity lapse test and correctly identified nonzero KG clock curvature.  Its final status `OPEN: exact adapted-clock Dirac/Legendre reduction for KG` is now resolved:

\[
\boxed{\texttt{PASS in homogeneous minisuperspace}.}
\]

The statement that generic matter is not a *pure one-form* deformation remains true, but it is not an obstruction: the nonlinear KG block is Dirac-regular and reduces without new DOF.

Status: `PROVED_HERE`.

The previous source-projector results from `2f19117...` are strengthened: the projector is now realized as the exact Legendre reaction of the projective normal extension rather than merely as an abstract source-space operator.

Status: `PROVED_HERE`.

---

## Claim-status summary

- `PROVED_HERE`: exact Dirac reduction of `L=N[Pi(v-1)-h(v)]` gives `C_can=P_T+h(1)` and `Pi=P_T+h_v(1)`.
- `PROVED_HERE`: the original gravitational lapse source is `h-h_v`.
- `PROVED_HERE`: the projective isotropic extension gives `h_v=-(Omega-1)b^3 S`.
- `PROVED_HERE`: therefore the source is `b^3[rho+(Omega-1)S]`.
- `PROVED_HERE`: including the determinant factor gives the exact previously derived isotropic projector `M_Omega=P_D+Omega P_R`.
- `PROVED_HERE`: dust and radiation source-audited endpoints are recovered exactly.
- `PROVED_HERE`: homogeneous canonical KG obeys `h-h_v=A b^-3(3Omega-2)+C b^3(4-3Omega)` and this equals the projector formula.
- `PROVED_HERE`: positive-energy homogeneous KG is locally Dirac/Legendre regular on the regular projective branch.
- `REFUTED`: nonlinear KG clock curvature alone implies a Legendre degeneracy in this block.
- `PROVED_HERE`: no new canonical pair is introduced.
- `PROVED_HERE`: the source reaction is a local matter-dependent constraint-normal canonical transvection.
- `OPEN`: 3+1 Diff-equivariant construction, anisotropic extension, normal-weight redressing, and first nonhomogeneous scalar/HDA closure.
