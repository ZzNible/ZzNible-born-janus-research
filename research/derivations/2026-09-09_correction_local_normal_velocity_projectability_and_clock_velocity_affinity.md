# Correction: local normal-velocity projectability and the correct dust/radiation specialness

**Date:** 2026-09-09

## Executive correction

Two immediately preceding notes used the criterion

\[
\frac{d^2}{dN^2}\left[N h\!\left(b\left(\dot\chi/N\right)\right)\right]=0
\]

at fixed `dot chi` as if it were necessary for a projectable canonical Hamiltonian.

That criterion is **incorrect for a local normal-velocity readout before the Legendre transform**.

The repository had already established the correct Route-B statement: if a readout is local in geometric normal velocity

\[
 u=\dot q/N,
\]

then the lapse factors cancel in the momentum reaction and, on a regular Legendre block, the final Hamiltonian is affine in `N`.  The nonprojectability obstruction arises for **spatially nonlocal** velocity kernels without the required normal-weight conjugation, not from ordinary local dependence on `u`.

Therefore the following claims in the immediately preceding projective notes are superseded and must not be used:

- `9af0057b...`: “homogeneous lapse affinity holds iff w=0 or 1/3”;
- `4ef2f39...`: the generic-matter/KG no-go derived solely from the second derivative with respect to `N` at fixed `dot chi`.

Status of those specific claims:

\[
\boxed{\texttt{REFUTED}.}
\]

The **projective stress-Jacobian PASS**, the FP reconstruction formula, and the sheet-reciprocity calculation are not affected by this correction.

The right special property of dust and radiation is different:

> for the projective clock-normal extension, dust and radiation are exactly the constant-`w` sectors for which the matter block is **affine in the normalized clock velocity**, so the clock coupling produces only a velocity-independent canonical one-form shift and no nonlinear clock Legendre reaction.

This note derives that corrected statement and isolates the real generic-matter obstruction.

---

## 1. The already-established local Route-B theorem

Let a local gravitational configuration be `q^A` and define the geometric normal velocity

\[
\boxed{
 u^A:=\frac{\dot q^A-\mathcal L_{\vec N}q^A}{N}.
}
\]

For a local readout and local matter coupling, the Lagrangian has the reparametrization-covariant form

\[
\boxed{
 L=N\,\mathcal L(q,u,\text{matter})
}
\]

up to the standard shift terms and first-order matter symplectic pieces.

Status: `KNOWN_THEOREM` / standard ADM normal-velocity structure.

The canonical momentum is

\[
\boxed{
 P_A=\frac{\partial\mathcal L}{\partial u^A},
}
\]

because

\[
\frac{\partial u^A}{\partial\dot q^B}=\frac1N\delta^A_B.
\]

Hence `P_A` is independent of the lapse as an external multiplier.

Status: `PROVED_HERE`.

If the local Legendre map

\[
 u\mapsto P
\]

is regular on the block under consideration, then

\[
 u=u(q,P,\text{matter})
\]

is lapse independent and

\[
\boxed{
 H=N\left(P_Au^A-\mathcal L\right)
}
\]

is affine in `N`.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This reproduces the earlier repository result at commit `264092d...`: **local normal-velocity dependence does not by itself destroy lapse projectability**.

---

## 2. Why the fixed-velocity second-lapse-derivative test was wrong

Consider

\[
F(N)=N\,G(\dot q/N).
\]

At fixed `dot q`, `F''(N)` is generically nonzero.

Status: elementary `PROVED_HERE`.

But this does **not** imply that the canonical Hamiltonian is non-affine in `N`, because `dot q` is not held fixed in the Legendre transform; the invariant variable is the normal velocity `u=dot q/N`, and the canonical momentum is obtained by differentiating with respect to `u`.

Status: `PROVED_HERE`.

The standard reparametrization-invariant kinetic term

\[
L=\frac{\dot q^2}{2N}
=N\frac{u^2}{2}
\]

is the simplest counterexample: it has nonzero `d^2L/dN^2` at fixed `dot q`, yet its canonical Hamiltonian is

\[
H=N\frac{P^2}{2}.
\]

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: }F''(N)=0\texttt{ at fixed coordinate velocity is a necessary criterion for lapse projectability of a local normal-velocity readout.}
}
\]

---

## 3. Scope of the true projectability obstruction

For a spatially nonlocal velocity kernel

\[
B(x,y)=\frac{\delta K(x)}{\delta u(y)},
\]

the matter-induced momentum reaction contains

\[
\frac{N(x)}{N(y)}B(x,y),
\]

so a spatially varying lapse does not factor out.

Status: prior `PROVED_HERE` at `264092d...`.

The minimal repair is the normal-weight law

\[
\boxed{
B_N=M_N^{-1}\bar B M_N,
}
\]

or an equivalent geometric normal/frame transport.

Status: prior `PROVED_HERE`.

Thus the current distinction is:

\[
\boxed{
\text{local normal-velocity Route B: projectability can PASS if Legendre-regular},
}
\]

\[
\boxed{
\text{bare spatially nonlocal Route B: projectability generically FAILS}.
}
\]

Status: prior/current `PROVED_HERE`.

---

## 4. Correct projective clock-normal setup

Use an adapted normalized parent clock coordinate `T` and define

\[
\boxed{
v:=D_nT=\frac{\dot T}{N}}
\]

in homogeneous zero-shift notation.

Status: definition on the adapted normal block.

Let the physical sheet ratio at the chosen slice be encoded by a lapse-independent coefficient `y`, and extend the minus scale factor off the slice by

\[
\boxed{
b(v)=\frac{a}{1-yv}.}
\]

Status: candidate off-slice projective extension, not `SOURCE_JANUS`.

Choose the physical normalized clock slice at

\[
\boxed{v=1.}
\]

Then

\[
 b_*:=b(1)=\frac{a}{1-y},
\]

so

\[
\boxed{
y=1-\frac{a}{b_*}=1-\Omega^{-1}.}
\]

Status: `PROVED_HERE`.

This is the adapted-clock version of the previous identity

\[
D_n\chi=\frac1a-\frac1b.
\]

---

## 5. Constant-w matter block

For a homogeneous constant-`w` own-sheet fluid, define

\[
\alpha:=3w.
\]

The Routh/canonical matter coefficient is

\[
\boxed{
h_w(b)=Q_w b^{-\alpha}.}
\]

Status: `KNOWN_THEOREM` for the homogeneous barotropic reduction.

Under the projective extension,

\[
\boxed{
h_w(v)=Q_wa^{-\alpha}(1-yv)^\alpha.}
\]

Status: `PROVED_HERE`.

Its first two normalized-clock derivatives are

\[
\boxed{
\partial_vh_w
=-Q_wa^{-\alpha}\alpha y(1-yv)^{\alpha-1},
}
\]

and

\[
\boxed{
\partial_v^2h_w
=Q_wa^{-\alpha}\alpha(\alpha-1)y^2(1-yv)^{\alpha-2}.
}
\]

Status: `PROVED_HERE`.

---

## 6. Correct dust/radiation selector

The matter contribution is affine in the clock normal velocity `v` iff

\[
\partial_v^2h_w=0.
\]

On a nontrivial regular branch

\[
y\neq0,
\qquad Q_w\neq0,
\]

this requires

\[
\boxed{
\alpha(\alpha-1)=0.
}
\]

Hence

\[
\boxed{
w=0\quad\text{or}\quad w=1/3.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the correct specialness of dust and radiation in the projective extension.

It is **not** a lapse-projectability theorem.

---

## 7. Meaning of clock-velocity affinity

In the adapted first-order gauge block, write schematically

\[
\boxed{
L_T
=\Pi(\dot T-N)-N h(v).
}
\]

Status: canonical adapted-clock model.

The momentum conjugate to `T` receives the matter shift

\[
\boxed{
P_T=\Pi-\partial_vh.
}
\]

Status: `PROVED_HERE`.

If

\[
\partial_v^2h=0,
\]

then the shift `P_T-\Pi` is independent of `v`.  The matter extension changes only the canonical one-form; it does not create a nonlinear clock-velocity Legendre relation.

Status: `PROVED_HERE`.

If

\[
\partial_v^2h\neq0,
\]

then `P_T-\Pi` depends on the clock velocity and a genuine nonlinear Legendre reaction must be treated before any scalar/HDA claim is made.

Status: `PROVED_HERE`.

Therefore dust and radiation are exactly the constant-`w` sectors for which the projective normal extension is a **pure first-order clock one-form deformation**.

Status: `PROVED_HERE`.

---

## 8. Dust

For dust, `alpha=0`,

\[
\boxed{h_d(v)=Q_d.}
\]

Thus

\[
\partial_vh_d=0.
\]

Status: `PROVED_HERE`.

The dust sector does not modify the clock one-form at all.

Status: `PROVED_HERE`.

---

## 9. Radiation

For radiation, `alpha=1`,

\[
\boxed{
h_r(v)=\frac{Q_r}{a}(1-yv).}
\]

Hence

\[
\boxed{
\partial_vh_r=-\frac{Q_ry}{a},
\qquad
\partial_v^2h_r=0.
}
\]

Status: `PROVED_HERE`.

The adapted-clock Lagrangian is

\[
\begin{aligned}
L_{T,r}
&=\Pi(\dot T-N)
-N\frac{Q_r}{a}(1-y\dot T/N)\\
&=\left(\Pi+\frac{Q_ry}{a}\right)\dot T
-N\left(\Pi+\frac{Q_r}{a}\right).
\end{aligned}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus the desired radiation scalar coefficient `Q_r/a` appears together with a velocity-independent one-form shift.

At the physical slice

\[
y=1-a/b,
\]

so

\[
\frac{Q_ry}{a}
=Q_r\left(\frac1a-\frac1b\right),
\]

which is exactly the previously identified radiation correction.

Status: `PROVED_HERE`.

---

## 10. Canonical removal of the radiation one-form shift

Suppose the homogeneous radiation charge `Q_r` is conjugate to a cyclic matter coordinate `theta`.

Status: `KNOWN_THEOREM` in the standard fluid canonical chart.

The symplectic one-form contains

\[
\boxed{
\Theta
=\Pi\,dT+Q_r\,d\theta
+Q_r f(z)\,dT,
}
\]

where

\[
f(z)=\frac1a-\frac1b.
\]

Status: `PROVED_HERE`.

Locally define

\[
\boxed{\theta'=\theta+Tf(z).}
\]

Then

\[
Q_r d\theta+Q_r f dT
=Q_r d\theta'-Q_rT\,df.
\]

Status: `PROVED_HERE`.

The remaining `-Q_rT df` is absorbed by the corresponding shift of the gravitational momenta generated by the same canonical transformation.

Status: `KNOWN_THEOREM` / canonical point transformation; `PROVED_HERE` locally.

On the physical reference slice `T=0`, this momentum shift vanishes.

Status: `PROVED_HERE`.

Therefore the radiation one-form deformation introduces no new canonical pair and can be canonicalized while leaving the physical slice gravitational variables unchanged.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

within the homogeneous cyclic-fluid chart.

---

## 11. Generic constant-w matter is nonlinear in clock velocity

For

\[
w\neq0,1/3,
\]

one has generically

\[
\boxed{\partial_v^2h_w\neq0.}
\]

Status: `PROVED_HERE`.

Hence the projective normal extension does not reduce to a pure canonical one-form shift.

Status: `PROVED_HERE`.

This does **not** by itself refute lapse projectability or the existence of a regular Legendre transform.

Status:

\[
\boxed{\texttt{PROVED_HERE correction of the previous overclaim}.}
\]

The correct status is:

\[
\boxed{\texttt{OPEN: generic-w nonlinear clock Legendre reaction and its scalar/HDA closure}.}
\]

---

## 12. Explicit homogeneous KG clock curvature

For a homogeneous canonical KG field, suppress gradients and write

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

up to the fixed comoving-volume normalization.

Status: `KNOWN_THEOREM`.

Under the projective extension,

\[
\boxed{
h_{KG}(v)
=Aa^{-3}(1-yv)^3
+Ca^3(1-yv)^{-3}.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\partial_v^2h_{KG}
=6Aa^{-3}y^2(1-yv)
+12Ca^3y^2(1-yv)^{-5}.
}
\]

Status: `PROVED_HERE`.

For

\[
A\ge0,
\qquad C\ge0,
\qquad y\neq0,
\qquad1-yv>0,
\]

this is strictly positive.

Status: `PROVED_HERE`.

Thus a positive-energy homogeneous KG sector necessarily produces a nonlinear clock-momentum reaction in this projective extension.

Status: `PROVED_HERE`.

This is a real obstruction to the **harmless one-form** interpretation, but not yet a no-go against a regular full Legendre completion.

---

## 13. No universal harmless normal/lapse compensator

Allow the most general local homogeneous normal extension of the matter lapse and spatial scale through one clock velocity:

\[
\boxed{
M=N\,m(v),
\qquad
b=B(v),
}
\]

on a regular patch with `m != 0`.

Status: setup.

The matter block is

\[
\boxed{F_h(v)=m(v)h(B(v)).}
\]

For the extension to be a pure one-form deformation for an open class of matter Hamiltonians, require

\[
\boxed{F_h''(v)=0}
\]

for all `h` in that class.

Now

\[
\boxed{
F_h''
=m''h
+\left(2m'B'+mB''\right)h_b
+m(B')^2h_{bb}.
}
\]

Status: `PROVED_HERE`.

If `h,h_b,h_{bb}` can vary independently at the same gravitational point, the coefficient of `h_{bb}` forces

\[
\boxed{B'=0.}
\]

Status: `PROVED_HERE`.

Thus any nontrivial velocity-dependent spatial readout fails to remain a harmless first-order one-form deformation for a generic open matter class.

Therefore

\[
\boxed{
\texttt{REFUTED: a single local normal/lapse compensator makes a nontrivial velocity-dependent spatial readout affine in clock velocity for an arbitrary open class of minimally coupled matter Hamiltonians.}
}
\]

This is a **clock-Legendre** no-go, not a lapse-projectability no-go.

---

## 14. Reassessment of the FP reconstruction result

The preceding note constructed

\[
\boxed{\chi=T\,\mathfrak s_0\!\left(\frac1a-\frac1b\right)}
\]

with

\[
D_n\chi|_S=\frac1a-\frac1b.
\]

Status: prior `PROVED_HERE`.

That local representation theorem is unaffected by the present correction.

Status: `PROVED_HERE`.

Likewise, its sheet parity

\[
\chi\mapsto-\chi
\]

and the reciprocal projective identity remain valid.

Status: prior/current `PROVED_HERE`.

What changes is the interpretation of generic matter: one must perform the **full nonlinear clock Legendre/Dirac reduction**, not reject the model from fixed-coordinate-velocity lapse derivatives.

Status: `PROVED_HERE` correction.

---

## 15. Revised P0 frontier

The P0 problem is now sharper and more faithful to the established Route-B analysis.

For dust and radiation, the projective clock-normal extension is exceptionally simple:

\[
\boxed{\partial_v^2h=0.}
\]

The radiation source correction is a canonical one-form transvection with no new pair.

Status: `PROVED_HERE` in homogeneous reduction.

For canonical KG and generic matter,

\[
\boxed{\partial_v^2h\neq0}
\]

generically, so a nonlinear clock Legendre reaction is unavoidable.

Status: `PROVED_HERE`.

The next decisive test is therefore:

1. formulate the projective extension directly in the adapted canonical block `(T,Pi;Q,P)`;
2. perform the exact Dirac/Legendre reduction for one canonical KG sector;
3. check whether the resulting reduced physical metric can remain matter-independent;
4. check whether the scalar constraint remains first class and HDA-compatible;
5. determine whether the radiation `Q/a` source transvection survives simultaneously;
6. only then return to the spatially pseudodifferential 3+1 normal-weight condition.

Status: `OPEN`.

A failure here would be much stronger than the superseded fixed-lapse test because it would occur after the correct local Legendre treatment.

---

## Supersession ledger

The following previous statements are superseded:

### From commit `9af0057b53a95c9ae3727d1a35e8a98c4933c36d`

Claim: the projective readout is lapse-affine only for dust/radiation based on `d^2/dN^2` at fixed `dot chi`.

New status:

\[
\boxed{\texttt{REFUTED}.}
\]

Replacement: dust/radiation are exactly the constant-`w` sectors with **clock-velocity affine** matter coupling and hence no nonlinear clock Legendre reaction.

### From commit `4ef2f39db624e7d6e8d7d867040cce2619943e71`

Claim: a generic matter/KG no-go follows from fixed-coordinate-velocity lapse non-affinity of `N h(B(z/N))`.

New status:

\[
\boxed{\texttt{REFUTED}.}
\]

Replacement: generic KG necessarily has nonzero clock-velocity Hessian, so its nonlinear Legendre reaction must be treated explicitly.  Fundamental viability remains `OPEN`.

The following previous results remain active:

- projective FLRW stress Jacobian `(A,B,C,D)=(1,1-Omega,0,Omega)`: `PROVED_HERE`;
- exact dust/radiation source endpoint match before full 3+1 closure: `PROVED_HERE`;
- FP reconstruction `chi=T s_0(1/a-1/b)`: `PROVED_HERE` on a regular patch;
- sheet-odd `chi` and reciprocal projective representation: `PROVED_HERE`;
- pure-gravity universal `chi(a,p)` split-independence no-go: remains `REFUTED` in its stated class;
- bare spatially nonlocal Route-B projectability: remains `REFUTED` without normal-weight redressing.

---

## Claim-status summary

- `PROVED_HERE`: every regular local normal-velocity Lagrangian `L=N Lcal(q,u,...)` yields a lapse-affine Hamiltonian after a regular Legendre transform.
- `REFUTED`: fixed-coordinate-velocity `d^2L/dN^2=0` is a necessary lapse-projectability criterion.
- `PROVED_HERE`: the true bare Route-B projectability obstruction is spatial nonlocality with mismatched local lapse weights.
- `PROVED_HERE`: in the projective constant-`w` block, `h_vv=0` iff `w=0` or `w=1/3` on a nontrivial branch.
- `PROVED_HERE`: dust gives no clock momentum shift; radiation gives a velocity-independent canonical one-form shift.
- `PROVED_HERE`: homogeneous positive-energy KG gives a nonzero nonlinear clock-velocity Hessian.
- `REFUTED`: one nontrivial velocity-dependent spatial readout plus one local lapse compensator can remain a pure one-form deformation for an arbitrary open matter class.
- `OPEN`: exact adapted-clock Dirac/Legendre reduction for canonical KG and subsequent scalar/HDA closure.
