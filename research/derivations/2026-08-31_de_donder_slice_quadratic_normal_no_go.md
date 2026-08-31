# De Donder/York slice reflection: quadratic normal-equivariance no-go

**Date:** 2026-08-31

This pass continues `2026-08-31_linear_slice_reflection_normal_equivariance_pass.md` and deliberately red-teams its surviving loophole.

The previous pass proved that the linear de Donder/York slice reflection

\[
\Gamma=2P_G-I
\]

has the required physical-odd / gauge-even grading and that, for an arbitrary lapse, its nonlocal linear correction is a pure spatial shift. That first test passes.

The question here is the first nonlinear one:

> Can a nonlinear, configuration-only completion
> \[
> F(q_0+h)=q_0+\Gamma h+\frac12B(h,h)+O(h^3)
> \]
> repair the quadratic normal-equivariance defect while keeping the same de Donder/York horizontal split, one parent bulk lapse sign, no momentum dependence in the metric readout, and no extra relational datum that breaks the flat-background translations?

The answer is **no**.

There are two levels of result:

1. the especially simple affine-slice reflection `F(q0+u)=q0-u` fails by an explicit TT Fourier residue;
2. more strongly, even an **arbitrary translation-equivariant quadratic horizontal Hessian `B_HH`** and an arbitrary regular first-order lapse reaction cannot satisfy the normal-equivariance equation for all modes. A finite exact rational Fourier certificate gives a contradiction.

Thus the pure metric de Donder/York slice branch is closed at quadratic normal order under the assumptions stated below.

This does **not** yet refute every possible configuration-only relational readout `F_X`. A surviving candidate must now alter at least one theorem hypothesis: use a different horizontal/connection structure, or use additional relational/embedding/boundary/Born data `X` that is not reducible to the translation-invariant pure-metric slice construction.

All statuses use the project vocabulary.

---

## 1. Sign lock: same bulk lapse sign is mandatory

The current Born-Janus parent action has same-sign matter terms,

\[
S=S_G+S_m^+[g_+]+S_m^-[g_-],
\]

and on the physical odd tangent

\[
Dg_-=-Dg_+.
\]

Therefore the Janus source difference is

\[
T_+-T_-.
\]

Adding a second minus sign in the minus bulk scalar/lapse coefficient would instead give `T_++T_-`.

**Status:** prior `PROVED_HERE` (`2026-08-29_sign_lock_and_symplectic_legendre_test.md`).

Hence this pass uses

\[
\boxed{N_-=N_+ + O(h)}
\]

rather than an opposite background lapse sign.

This point matters: the quadratic defect below cannot be dismissed by simply flipping the minus normal orientation inside the bulk scalar generator, because that would leave the current Janus source architecture.

---

## 2. Flat de Donder/York split

Work around

\[
q_0=\delta
\]

on the nonzero Fourier sector of flat `R^3` or a flat three-torus.

For a symmetric tensor `v_ij`, define

\[
C_i(v)=\partial^jv_{ij}-\frac12\partial_i v,
\]

\[
X_i[v]=\Delta^{-1}C_i(v),
\]

\[
P_Gv=L_{X[v]}\delta,
\qquad
P_H=I-P_G.
\]

Then

\[
P_G^2=P_G,
\qquad
\Gamma=2P_G-I,
\qquad
\Gamma^2=I.
\]

Gauge directions are even and horizontal directions odd:

\[
\Gamma L_\xi\delta=L_\xi\delta,
\qquad
P_Hv=v\Rightarrow\Gamma v=-v.
\]

**Status:** prior `PROVED_HERE`.

For horizontal extrinsic-curvature data `K`, multiplication by a nonconstant lapse is not horizontal. Write

\[
NK=w_N+L_{\xi_N}\delta,
\]

with

\[
\boxed{w_N=P_H(NK),\qquad \xi_N=X[NK].}
\]

**Status:** `PROVED_HERE`.

---

## 3. Exact differential of the affine-slice reflection

Consider first the exact affine-slice representative

\[
\mathcal S=\{q_0+h\mid C(h)=0\},
\]

\[
F(\varphi^*(q_0+h))=\varphi^*(q_0-h).
\]

At a point `q=q0+h` on the slice, decompose an arbitrary variation as

\[
v=v_H+L_\xi(q_0+h),
\qquad
C(v_H)=0.
\]

Differentiating the definition of `F` gives

\[
DF_q[v]=-v_H+L_\xi(q_0-h).
\]

Using

\[
v_H=v-L_\xi(q_0+h)
\]

yields the exact identity

\[
\boxed{DF_q[v]=-v+2L_\xi q_0.}
\]

**Status:** `PROVED_HERE`.

For unit lapse and horizontal `K`, one has `xi=0`, hence

\[
DF_q[2K]=-2K.
\]

Thus the induced minus extrinsic curvature is

\[
\boxed{K_-=-K}
\]

on this physical slice in the same-sign lapse convention.

**Status:** `PROVED_HERE`.

---

## 4. Quadratic defect of the affine slice

For a general lapse, at leading order

\[
\xi_N=X[NK].
\]

The exact affine differential gives

\[
DF_q[2NK]
=-2NK+4L_{\xi_N}\delta+O(hK).
\]

The linear shift required by the previous pass is therefore

\[
b_N^{(1)}=4\xi_N.
\]

But the shift acts on the **minus** metric

\[
q_-=q_0-h,
\]

so

\[
L_{b_N^{(1)}}q_-
=4L_{\xi_N}\delta-4L_{\xi_N}h.
\]

After the linear gauge term is matched, a quadratic physical residue remains:

\[
\boxed{
\mathcal E^{(2)}_{N,\mathrm{aff}}
\equiv
2P_H(L_{\xi_N}h)
+\nu_N[h]K
}
\]

up to an irrelevant overall normalization convention, where `nu_N[h]` is the most general regular first-order scalar lapse reaction in the `hK` sector.

Any second-order shift contributes `L_{b^{(2)}}q0` and is therefore vertical at this order.

**Status:** `PROVED_HERE`.

Hence a nonzero TT projection of `L_{xi_N}h` not proportional to the TT projection of `K` is a decisive affine-slice no-go.

---

## 5. Explicit TT Fourier counterexample

Choose complex Fourier modes; real and imaginary parts give real test fields.

Let

\[
h_{xy}=h_{yx}=e^{iz},
\]

with all other components zero. This is TT with wavevector

\[
a=(0,0,1).
\]

Choose the independent TT polarization

\[
K_{xx}=e^{iz},
\qquad
K_{yy}=-e^{iz},
\]

with wavevector

\[
p=(0,0,1).
\]

Take

\[
N=e^{ix},
\qquad
n=(1,0,0).
\]

Then `NK` has wavevector

\[
r=p+n=(1,0,1).
\]

Since `tr K=0`,

\[
C_i(NK)=i\,r^jK_{ij},
\]

and with `Delta^{-1}=-1/|r|^2` one obtains, up to the common Fourier amplitude,

\[
\boxed{
\xi_N=(-i,0,0)e^{i(x+z)}.
}
\]

**Status:** `PROVED_HERE`.

The Lie derivative `L_{xi_N}h` has output wavevector

\[
s=a+r=(1,0,2)
\]

and amplitude

\[
S=
\begin{pmatrix}
0&1&0\\
1&0&1\\
0&1&0
\end{pmatrix}
\]

up to a nonzero common scalar.

**Status:** `PROVED_HERE`.

For `s=(1,0,2)`, the spatial TT projector gives

\[
\boxed{
P_{TT}^{(s)}S=
\begin{pmatrix}
0&2/5&0\\
2/5&0&-1/5\\
0&-1/5&0
\end{pmatrix}
\neq0.
}
\]

**Status:** `PROVED_HERE`.

The same output-mode TT projection of the `K` polarization tensor

\[
K_0=\operatorname{diag}(1,-1,0)
\]

is

\[
\boxed{
P_{TT}^{(s)}K_0=
\begin{pmatrix}
18/25&0&-9/25\\
0&-9/10&0\\
-9/25&0&9/50
\end{pmatrix}.
}
\]

**Status:** `PROVED_HERE`.

The two displayed TT tensors are linearly independent: the first is cross/off-diagonal while the second contains the independent plus/diagonal-xz polarization.

Therefore no scalar lapse correction `nu_N[h]K` and no shift can cancel the quadratic TT residue.

Hence

\[
\boxed{
\text{affine de Donder/York slice reflection}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

as a quadratic normal-equivariant completion.

---

## 6. General nonlinear Hessian: identities forced by Diff equivariance and involution

Now allow the most general `C^2` configuration-only completion with the same linear split:

\[
\boxed{
F(q_0+h)
=q_0+\Gamma h+\frac12B(h,h)+O(h^3),
}
\]

where `B` is a symmetric bilinear Hessian of the readout.

For horizontal `h`, involution `F^2=I` gives

\[
(\Gamma+I)B(h,h)=0.
\]

Since `Gamma=-I` on the horizontal block and `+I` on the gauge block,

\[
\boxed{B(h,k)\in\operatorname{Im}P_H}
\]

for horizontal `h,k`, by polarization.

**Status:** `PROVED_HERE`.

Next differentiate spatial-Diff equivariance

\[
F(\varphi^*q)=\varphi^*F(q).
\]

At `q0`, with horizontal `h` and a vertical tangent `L_xi q0`, the quadratic terms give

\[
\boxed{
B(h,L_\xi q_0)
=-L_\xi h-\Gamma(L_\xi h)
=-2P_G(L_\xi h).
}
\]

**Status:** `PROVED_HERE`.

Thus the mixed horizontal/vertical Hessian is not a free repair term: Diff equivariance fixes it completely and it is pure gauge.

Only the horizontal-horizontal operator `B_HH` remains free.

---

## 7. The quadratic normal-equivariance homological equation

For horizontal `h,K`, define

\[
w_N=P_H(NK),
\qquad
\xi_N=X[NK].
\]

Unit lapse fixes the physical minus extrinsic-curvature readout at this order:

\[
\boxed{
K_-=-K+B(h,K)+O(2).
}
\]

Allow the most general regular same-sign lapse pull-over in the `hK` sector,

\[
N_-=N+\nu_N[h]+O(2).
\]

After using the forced linear shift and allowing an arbitrary second-order shift, the horizontal part of normal-equivariance is exactly

\[
\boxed{
P_H\left[
B(h,w_N)
-NB(h,K)
+2L_{\xi_N}h
+\nu_N[h]K
\right]=0.
}
\]

**Status:** `PROVED_HERE`.

This is the correct quadratic homological equation for a configuration-only nonlinear repair of the de Donder/York reflection.

It supersedes the weaker statement at the end of the preceding pass that an arbitrary `B_HH` remained unconstrained.

An equivalent operator form is useful. On the fixed horizontal space define projected multiplication

\[
T_N:=P_H M_N P_H.
\]

Then, schematically,

\[
\boxed{
[B_h,T_N]
=2\,\delta_hT_N-T_{\nu_N[h]},
}
\]

where

\[
\delta_hP_H\,v=-P_HL_{X[v]}h.
\]

**Status:** `PROVED_HERE`.

Thus the problem is an inner-derivation/cohomology problem for the projected multiplication representation induced by the spatial-Diff connection.

---

## 8. Translation equivariance makes the Fourier problem finite at fixed momenta

Assume now that no extra relational datum breaks the translations of the flat common background. Since `F` is Diff-equivariant and `q0=delta` is translation invariant, its Hessian is translation equivariant.

Therefore

\[
\boxed{
B(h_a,K_b)
\text{ has momentum }a+b.
}
\]

**Status:** `PROVED_HERE` under the stated no-extra-background assumption.

This turns the homological equation into finite-dimensional linear algebra for each set of momenta.

The lapse correction `nu_N[h]` may be an arbitrary regular nonlocal scalar functional of `h,N`; translation equivariance only fixes its output momentum to `a+n`. No restriction on its scalar coefficient is imposed below.

**Status:** scope statement.

---

## 9. Exact finite Fourier contradiction for arbitrary `B_HH`

Fix the horizontal `h` polarization and momentum

\[
a=(0,0,1),
\qquad
h_{xy}=h_{yx}.
\]

Use the de Donder horizontal spaces

\[
H_k:=\ker C_k.
\]

For each momentum `b`, let

\[
B_b:H_b\to H_{a+b}
\]

denote the linear map `K_b -> B(h_a,K_b)`.

No symmetry of `B_b` is used in the contradiction below; allowing arbitrary `B_b` only makes the no-go stronger.

Consider

\[
b_0=(0,0,1),
\qquad
b_x=(1,0,1),
\qquad
b_y=(0,1,1),
\]

and the four lapse momenta

\[
\pm n_x=\pm(1,0,0),
\qquad
\pm n_y=\pm(0,1,0).
\]

Choose any fixed rational bases of the three-dimensional spaces `H_k`; for definiteness one may obtain them by solving `C_k(T)=0` in the component ordering

\[
(T_{xx},T_{yy},T_{zz},T_{xy},T_{xz},T_{yz}).
\]

Let the following five matrix entries of the unknown maps be denoted

\[
x=(B_{b_0})_{31},
\quad
y=(B_{b_0})_{32},
\quad
u=(B_{b_x})_{31},
\quad
v=(B_{b_x})_{32},
\quad
w=(B_{b_y})_{23}.
\]

(`u` is written `nu` here only to avoid collision with the lapse symbol.)

Selected components of the exact homological equation for the four transitions

\[
(b_0,n_x),
\quad
(b_0,n_y),
\quad
(b_x,-n_x),
\quad
(b_y,-n_y)
\]

give the six rational equations

\[
\boxed{
\frac25x+\frac12v+\frac15=0,
}
\tag{E1}
\]

\[
\boxed{
\frac25y+u=0,
}
\tag{E2}
\]

\[
\boxed{
\frac25x-\frac12w-\frac15=0,
}
\tag{E3}
\]

\[
\boxed{
y+2u=0,
}
\tag{E4}
\]

\[
\boxed{
2x+2y+2v-2=0,
}
\tag{E5}
\]

\[
\boxed{
2y+2w-2=0.
}
\tag{E6}
\]

**Status:** `PROVED_HERE` by exact Fourier evaluation of the projector, connection and Lie-reaction matrices.

Crucially, the selected components contain **no lapse-reaction coefficient**. Thus these equations already allow an arbitrary `nu_N[h]` and an arbitrary second-order shift.

From (E2) and (E4),

\[
y=0,
\qquad
u=0.
\]

From (E6),

\[
w=1.
\]

Then (E3) gives

\[
x=\frac74.
\]

Equation (E1) gives

\[
v=-\frac95.
\]

Substitution into (E5) yields

\[
\frac72-\frac{18}{5}-2
=-\frac{21}{10}
\neq0.
\]

Contradiction.

Equivalently, the linear combination

\[
16(E1)-60(E2)+4(E3)+30(E4)-4(E5)+(E6)
\]

reduces identically to

\[
\boxed{\frac{42}{5}=0.}
\]

**Status:** `PROVED_HERE`.

Therefore no translation-equivariant horizontal Hessian `B_HH`, even without imposing its symmetry, can solve the quadratic normal-equivariance equation for this finite set of Fourier tests.

---

## 10. Main theorem

### Theorem — quadratic de Donder/York metric-slice no-go

Assume:

1. a flat common spatial background `q0=delta`;
2. one parent bulk scalar sign, with same-sign background lapse descriptors as required by the Janus chain-rule sign lock;
3. a `C^2`, configuration-only minus metric readout `F(q)`;
4. spatial-Diff equivariance and involution;
5. linearization `DF_q0=2P_G-I` for the de Donder/York projector `P_G=L Delta^-1 C`;
6. no additional relational datum that breaks the translations of the flat common background, so the quadratic Hessian is translation equivariant;
7. a regular gravity/embedding-only lapse reaction and arbitrary shift reaction;
8. normal-equivariance required for arbitrary horizontal gravitational data and arbitrary lapse modes.

Then no quadratic Hessian `B` can satisfy the normal-equivariance equation.

**Status:** `PROVED_HERE`.

Consequently the class

\[
\boxed{
\text{pure-metric de Donder/York slice reflection}
+\text{arbitrary translation-equivariant nonlinear }B
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

at quadratic normal order.

---

## 11. Scope: what is and is not dead

### Closed

The previous affine candidate is closed.

More importantly, merely curving the same de Donder/York physical slice by choosing an arbitrary translation-equivariant physical Hessian does **not** rescue it.

**Status:** `REFUTED` under the theorem assumptions.

Thus the project should not spend another pass tuning `B_HH` inside this same pure-metric connection.

### Still open

The theorem does **not** cover a readout

\[
F_X(q)
\]

whose additional relational datum `X` changes the horizontal connection or whose background value is not invariant under the flat translations used in the Fourier certificate.

It also does not cover a different spatial-Diff connection/projector whose linear horizontal splitting is not the de Donder/York one used here.

These remain

\[
\boxed{\texttt{CONJECTURE}}
\]

branches.

However such `X` must be genuine structural/embedding/boundary information. It cannot be an arbitrary free soldering, because arbitrary dynamic soldering was already shown to be tautological.

**Status:** prior `PROVED_HERE`.

---

## 12. New frontier

The problem has narrowed again.

A surviving configuration-only branch must construct an actual relational connection

\[
\boxed{
\omega_X:T\mathrm{Met}(\Sigma)\to\mathrm{Vect}(\Sigma)
}

such that

- `omega_X(L_xi q)=xi` on gauge directions;
- the induced reflection is physical-odd / gauge-even;
- `D_PF_X=0` remains true after reduction;
- the quadratic analogue of the homological equation has a solution;
- its physical Maurer-Cartan curvature vanishes.

The next discriminant should therefore be **connection-level**, not another ad hoc Hessian ansatz:

\[
\boxed{
\text{classify/test admissible relational horizontal connections }\omega_X
\text{ against the quadratic normal module identity.}
}
\]

A no-go for every regular Diff-equivariant connection with no new physical datum would close the present configuration-only route. A successful `omega_X` would be the first genuinely relational nonlinear candidate rather than a gauge-slice artifact.