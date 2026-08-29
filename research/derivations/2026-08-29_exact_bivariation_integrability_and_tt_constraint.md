# Exact 2015 bivariation: integrability, Diff obstruction, and a 2PM TT scalar-constraint test

**Date:** 2026-08-29

This note continues `2026-08-29_corrected_bivariation_field_space_reflection.md` and deliberately attacks the **exact** reading of the 2015 Janus bivariation before using the corrected one-phase-space reflection.

Status labels are canonical.

## 1. Exact integration of the 2015 contravariant rule

`SOURCE_JANUS`: the 2015 variational paper imposes

\[
\delta g_+^{\mu\nu}=-\delta g_-^{\mu\nu}.
\]

Let

\[
G_\pm:=g_\pm^{-1}
\]

be the contravariant metrics regarded as points of the open subset of nondegenerate symmetric contravariant tensors. The admissible tangent distribution is

\[
\delta G_++\delta G_-=0.
\]

Therefore

\[
\boxed{\delta(G_++G_-)=0}
\]

and the distribution is exactly integrable. Its connected leaves are

\[
\boxed{G_++G_-=Q_0}
\]

for a fixed symmetric contravariant tensor `Q_0` on each leaf.

If the two metrics coincide at a reference configuration `\bar g`, then

\[
\boxed{Q_0=2\bar g^{-1}.}
\]

**Status:** `PROVED_HERE`.

So the exact bivariation is much more restrictive than a first-order sign statement: it selects affine anti-diagonal leaves in the space of inverse metrics.

## 2. Diagonal Diff obstruction for a fixed nonzero leaf

Under one parent Diff, generated infinitesimally by `xi`, the inverse metrics transform as

\[
\delta_\xi G_\pm=\mathcal L_\xi G_\pm.
\]

Hence

\[
\delta_\xi(G_++G_-)=\mathcal L_\xi Q_0.
\]

If a particular leaf `G_++G_-=Q_0` is to be invariant while `Q_0` is held fixed, one must have

\[
\mathcal L_\xi Q_0=0
\]

for every compactly supported vector field `xi`.

At a point `p`, choose `xi(p)=0` and arbitrary derivative `A^\mu{}_\nu=\partial_\nu\xi^\mu|_p`. Then

\[
(\mathcal L_\xi Q_0)^{\mu\nu}|_p
=-A^\mu{}_{\rho}Q_0^{\rho\nu}-A^\nu{}_{\rho}Q_0^{\mu\rho}.
\]

Taking `A=lambda I` gives

\[
-2\lambda Q_0^{\mu\nu}=0
\]

for arbitrary `lambda`, hence

\[
Q_0=0.
\]

A nondegenerate reference pair instead has `Q_0=2\bar g^{-1}\neq0`.

Therefore:

\[
\boxed{
\text{exact Eq.(14) leaf with fixed }Q_0\neq0
\quad\text{is not invariant under a full diagonal Diff action.}
}
\]

**Status:** `PROVED_HERE`.

A spurionic/background transformation of `Q_0` makes the **family** of leaves covariant but introduces background structure. A dynamical/readout `Q_0[z]` removes that background only by abandoning `delta Q_0=0` on all tangent directions — precisely the corrected common-sector route.

## 3. Exact Eq.(14) fixes the covariant common 2PM algebraically

Work near a common background `\bar g`. Write

\[
g_+=\bar g+\epsilon h+\epsilon^2 a+O(\epsilon^3).
\]

The inverse is

\[
g_+^{-1}
=\bar g^{-1}
-\epsilon\bar g^{-1}h\bar g^{-1}
+\epsilon^2\left(
\bar g^{-1}h\bar g^{-1}h\bar g^{-1}
-\bar g^{-1}a\bar g^{-1}
\right)+O(\epsilon^3).
\]

Impose the exact integrated leaf

\[
g_-^{-1}=2\bar g^{-1}-g_+^{-1}.
\]

Inverting again gives

\[
\boxed{
g_-
=\bar g-\epsilon h
+\epsilon^2\left(2h\bar g^{-1}h-a\right)
+O(\epsilon^3).
}
\]

Thus the arithmetic covariant common readout is

\[
C:=\frac12(g_++g_-)
=\bar g+\epsilon^2h\bar g^{-1}h+O(\epsilon^3),
\]

so exact Eq.(14) predicts

\[
\boxed{C^{(2)}=h\bar g^{-1}h}
\]

independently of the undetermined second-order coefficient `a` of `g_+`.

Equivalently, with the Hessian convention

\[
C=\bar g+\frac{\epsilon^2}{2}B[h,h]+\cdots,
\]

one obtains

\[
\boxed{B[h,h]=2h\bar g^{-1}h.}
\]

**Status:** `PROVED_HERE`.

This is a sharp nonlinear prediction of the exact 2015 tangent rule. It can be tested against the gravitational constraints.

## 4. Vacuum ADM scalar-constraint benchmark

Use a time-symmetric Cauchy slice (`pi=0`) and spatial background `delta_ij`. Consider a first-order TT perturbation

\[
h_{xx}=H(z),\qquad h_{yy}=-H(z),
\]

all other components zero. It satisfies

\[
\partial^ih_{ij}=0,\qquad h^i{}_i=0.
\]

For a spatial metric

\[
q_{ij}=\delta_{ij}+\epsilon h_{ij}+O(\epsilon^2),
\]

the scalar curvature has

\[
R^{(1)}[h]=0
\]

and direct expansion gives

\[
\boxed{
R^{(2)}[h,h]
=2HH''+\frac32(H')^2.
}
\]

Now write

\[
q_+=\delta+\epsilon h+\epsilon^2 a,
\]

and impose exact Eq.(14), which gives

\[
q_-=\delta-\epsilon h+\epsilon^2(2h^2-a).
\]

If **both** branches obey the vacuum Einstein scalar constraint on this time-symmetric slice, then through `O(epsilon^2)`:

\[
R^{(1)}[a]+R^{(2)}[h,h]=0,
\]

\[
R^{(1)}[2h^2-a]+R^{(2)}[-h,-h]=0.
\]

Since `R^(2)` is quadratic,

\[
R^{(2)}[-h,-h]=R^{(2)}[h,h].
\]

Using the first equation in the second yields the necessary identity

\[
\boxed{R^{(1)}[h^2]+R^{(2)}[h,h]=0.}
\]

But here

\[
h^2=\operatorname{diag}(H^2,H^2,0),
\]

and

\[
R^{(1)}[h^2]
=\partial_i\partial_j(h^2)_{ij}-\Delta\operatorname{tr}(h^2)
=-4\big((H')^2+HH''\big).
\]

Therefore

\[
\boxed{
R^{(1)}[h^2]+R^{(2)}[h,h]
=-2HH''-\frac52(H')^2,
}
\]

which is not identically zero.

For `H=A cos(kz)`, explicitly,

\[
R^{(2)}
=-\frac{k^2A^2}{4}\left(1+7\cos 2kz\right),
\]

\[
R^{(1)}[h^2]
=4k^2A^2\cos 2kz,
\]

so

\[
\boxed{
R^{(1)}[h^2]+R^{(2)}
=\frac{k^2A^2}{4}\left(-1+9\cos2kz\right)\neq0.
}
\]

Hence:

\[
\boxed{
\text{exact 2015 bivariation}
+\text{two vacuum-Einstein scalar constraints}
\text{ fail generically already at 2PM TT.}
}
\]

**Status:** `PROVED_HERE` under the explicit assumptions: common flat background, time-symmetric TT data, exact Eq.(14) interpreted as a nonlinear leaf, and each branch reducing to the vacuum Einstein scalar constraint when matter/cross sources vanish.

This does **not** refute every conceivable Janus completion: a nonzero geometric cross-source in nominal vacuum, or a one-parent readout theory, can change the second-order branch equations. It does refute the simplest exact-Eq.(14) + two-vacuum-GR reading.

## 5. Corrected one-phase-space reflection passes the same scalar benchmark

Now use the architecture

\[
q_\pm=\delta\pm\epsilon h+\epsilon^2c+O(\epsilon^3),
\]

with one common second-order reconstruction `c` and, more generally, the reduced anti-symplectic fold

\[
p_-^{(1)}=p_+^{(1)}=p^{TT}.
\]

The ADM scalar constraint (suppressing the overall `16 pi G` normalization) is

\[
\mathcal H
=\frac1{\sqrt q}\left(\pi^{ij}\pi_{ij}-\frac12\pi^2\right)
-\sqrt q\,R^{(3)}.
\]

For TT first-order data, both branch constraints at `O(epsilon^2)` reduce to the **same** equation

\[
\boxed{
R^{(1)}[c]
=p^{ij}p_{ij}-R^{(2)}[h,h].
}
\]

The equality is automatic because both `p^2` and `R^(2)[h,h]` are even under

\[
(h,p)\mapsto(-h,+p).
\]

**Status:** `PROVED_HERE`.

Thus the corrected common/relative readout has no scalar-constraint mismatch in this quadratic vacuum TT benchmark.

## 6. What the scalar constraint actually determines

The linear scalar-curvature operator is

\[
R^{(1)}[c]=\partial_i\partial_jc_{ij}-\Delta c^i{}_i.
\]

Therefore the equation

\[
R^{(1)}[c]=p^2-R^{(2)}[h,h]
\]

fixes only one scalar projection of `c`. Any TT addition `c^{TT}` lies in the kernel:

\[
R^{(1)}[c^{TT}]=0.
\]

Hence the unique scalar constraint **cannot determine the full common Hessian**:

\[
\boxed{
B=D^2C
\text{ is fixed by the scalar constraint only modulo }\ker R^{(1)}.
}
\]

In particular, the common TT part must be fixed by Hamiltonian evolution / invariant-graph equations / boundary conditions, not by the scalar constraint alone.

**Status:** `PROVED_HERE`.

This sharpens the P0 target: the scalar moment map determines the constrained part of `B`; the forced TT part belongs to the dynamical reconstruction.

## 7. Explicit scalar reconstruction and the zero mode

For the time-symmetric plus-polarized wave above, choose a simple scalar gauge

\[
c_{ij}=f(z)\delta_{ij}.
\]

Then

\[
R^{(1)}[c]=-2\Delta f,
\]

so at `p=0`

\[
\boxed{
\Delta f=\frac12R^{(2)}[h,h].
}
\]

For `H=A cos(kz)`:

\[
\Delta f
=-\frac{k^2A^2}{8}\left(1+7\cos2kz\right).
\]

The nonzero harmonic is fixed:

\[
\boxed{
f_{2k}(z)=\frac{7A^2}{32}\cos2kz.}
\]

The constant source cannot be inverted by a periodic/spatially decaying `Delta^{-1}` without specifying the global/zero-mode sector. It is precisely a DC/backreaction/boundary datum.

**Status:** `PROVED_HERE`.

This gives an explicit bridge between the quadratic scalar constraint and the previously isolated `K=0` / ADM-Bondi zero-mode problem.

## 8. Consequence for the current program

The attempt to “determine all of `B` from the scalar constraint” was too strong. The correct decomposition is

\[
\boxed{
B=B_{\rm constrained}+B_{TT}+B_{\rm gauge/soft},
}
\]

where:

- `B_constrained` is fixed by scalar + momentum constraints;
- `B_TT` is a forced dynamical/readout term, with no independent homogeneous pair;
- zero modes require boundary/charge data;
- gauge pieces are fixed by the state-dependent frame/pull-over.

The pure-vacuum TT scalar benchmark **passes** for the corrected one-phase-space reflection and **fails** for the exact integrated 2015 bivariation under the two-vacuum-GR reading.

Therefore the next genuinely discriminating P0 calculation is no longer the pure-gravity scalar projection. It is the normal-generator / scalar-scalar bracket **with matter present**, including simultaneously:

1. the chain-rule source `T_+-T_-` on physical odd directions;
2. the state-dependent lapse/shift pull-over;
3. the momentum/extrinsic-curvature dependence of the physical readout;
4. the induced symplectic/Legendre correction `Omega_mix` and `H_mix`.

A compact-support residual after those four corrections remains the decisive classical no-go.