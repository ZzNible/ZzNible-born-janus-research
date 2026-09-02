# Geometric mean curvature versus canonical trace: auxiliary-K formulation and Legendre-rank loss

**Date:** 2026-09-02

This pass corrects a kinematic identification that became invalid once the minus matter Hamiltonian acquired explicit dependence on the parent trace momentum through the Yamabe factor `u[q,K]`.

The correction is essential: if `K` is defined algebraically from the canonical momentum using the vacuum ADM relation, then a matter term depending on `K` modifies `dot q = delta H/delta pi`, so that this canonical `K` is no longer the geometric mean curvature of the plus metric. Therefore the words “CMC”, the Yamabe target `Rbar = -(2/3)K^2`, and the lapse reconstruction from extrinsic curvature cannot all be used literally without correcting the first-order formulation.

The clean repair is to treat geometric `K` as a nonpropagating auxiliary scalar tied kinematically to the trace velocity, while the canonical trace momentum is shifted by the matter readout. This preserves one gravitational phase space and two local gravitational DOF where the auxiliary Legendre map is regular. For the simple reciprocal Born lapse, however, the auxiliary Legendre map loses rank on ordinary potential-dominated canonical-KG backgrounds at finite field strength.

All important statements use the project status vocabulary.

---

## 1. The canonical-K shortcut fails once matter depends on K

In the homogeneous normalization previously used,

\[
\{V,K_c\}=\frac32,
\qquad
H_G=-\frac13VK_c^2+3V^{1/3},
\]

where `V=a^3` and `K_c` denotes the trace variable identified with the canonical momentum in vacuum.

With a minus matter term `M_-(V,K_c,psi,p)` the scalar constraint is schematically

\[
C=H_G-M_-.
\]

Hamilton's equation gives

\[
\dot V
=\frac32N\,\partial_{K_c}C
=-NVK_c-\frac32N\,\partial_{K_c}M_-.
\]

Thus, whenever

\[
\partial_{K_c}M_-\neq0,
\]

one no longer has

\[
K_c=-\frac{\dot V}{NV}.
\]

Status: `PROVED_HERE`.

Therefore a trace variable defined by the vacuum ADM momentum relation is not the geometric mean curvature after coupling pressure matter through a momentum-dependent readout.

Status: `PROVED_HERE`.

The earlier homogeneous calculations that simultaneously used the matter-dependent Hamiltonian and the vacuum identity `K=-3 dot a/(Na)` are not valid as geometric-CMC calculations beyond the regimes where `partial_K M_-=0`.

Status: previous unrestricted geometric interpretation `REFUTED`.

This does not invalidate their algebra as calculations in a canonical trace variable; it invalidates calling that variable the geometric mean curvature without an additional first-order construction.

---

## 2. Correct first-order homogeneous formulation with geometric K

Introduce:

- `V=a^3`;
- canonical momentum `Lambda` conjugate to `V`;
- an auxiliary geometric mean curvature `K` with no independent kinetic term;
- one lapse `N`.

For the minus-only sector the first-order action can be written

\[
S=\int dt\Big[
\Lambda\dot V+p_\phi\dot\phi
-N\,C_{ext}
\Big],
\]

with

\[
\boxed{
C_{ext}
=\frac13VK^2+3V^{1/3}-\Lambda VK-\mu M_-(V,K,\phi,p_\phi).
}
\]

Status: `PROVED_HERE` as a first-order rewriting which reduces to the previous vacuum ADM normalization.

Variation with respect to `Lambda` gives

\[
\boxed{
\dot V=-NVK,
}
\]

hence

\[
\boxed{
K=-\frac{\dot V}{NV}=-3H_+.
}
\]

Status: `PROVED_HERE`.

Thus `K` is now genuinely the geometric mean curvature of the plus FLRW metric.

Variation with respect to `K` gives the auxiliary/Legendre relation

\[
\boxed{
\Lambda
=\frac23K-\frac{\mu}{V}\,\partial_KM_-.
}
\]

Status: `PROVED_HERE`.

In vacuum this reduces to the usual ADM relation `Lambda=2K/3`. Matter shifts the canonical trace momentum rather than changing the geometric definition of `K`.

Status: `PROVED_HERE`.

---

## 3. Local DOF count with auxiliary K

Promote `K` temporarily to an extended phase-space coordinate with primary constraint

\[
p_K\approx0.
\]

Preservation gives the secondary auxiliary constraint

\[
\boxed{
\Psi_K
:=\Lambda-\frac23K+\frac{\mu}{V}M_{-,K}
\approx0.
}
\]

Its bracket with `p_K` is controlled by

\[
\boxed{
D_K
:=\frac23-\frac{\mu}{V}M_{-,KK}.
}
\]

Where `D_K != 0`, `(p_K,Psi_K)` is a second-class auxiliary pair and removes exactly the added `(K,p_K)` pair.

Status: `PROVED_HERE`.

Together with three spatial-diffeomorphism constraints first-class and one scalar constraint paired with one physical foliation condition second-class, the local gravitational count is

\[
\boxed{
\frac{14-6-2-2}{2}=2.
}
\]

Status: `PROVED_HERE` under regularity of both second-class blocks.

Thus treating geometric `K` as an auxiliary does not itself introduce a new local gravitational degree of freedom.

---

## 4. Reciprocal Born/Yamabe KG Hamiltonian

For the current simple candidate

\[
q_-=u^8q,
\qquad
N_-=-u^{-4}N,
\]

and homogeneous KG matter,

\[
A:=\frac{p_\phi^2}{2V},
\qquad
C:=\frac{V}{2}m^2\phi^2,
\]

one has

\[
\boxed{
M_-=\widetilde A+\widetilde C
=u^{-16}A+u^8C.
}
\]

Status: `PROVED_HERE`.

On homogeneous hyperbolic CMC data the Yamabe midpoint gives

\[
\boxed{
u:=u^4=\frac{9}{a^2K^2}.}
\]

Status: `PROVED_HERE`.

At fixed `V`, therefore

\[
\widetilde A\propto K^8,
\qquad
\widetilde C\propto K^{-4}.
\]

Hence

\[
\boxed{
M_{-,K}
=\frac{8\widetilde A-4\widetilde C}{K}
}
\]

and

\[
\boxed{
M_{-,KK}
=\frac{56\widetilde A+20\widetilde C}{K^2}.
}
\]

Status: `PROVED_HERE`.

Define

\[
M_-:=\widetilde A+\widetilde C,
\qquad
w_-:=\frac{\widetilde A-\widetilde C}{\widetilde A+\widetilde C},
\qquad
\epsilon_-:=\mu\frac{M_-}{V}>0.
\]

Then

\[
\boxed{
M_{-,KK}
=\frac{(38+18w_-)M_-}{K^2}.
}
\]

Status: `PROVED_HERE`.

For a canonical homogeneous KG field `-1 <= w_- <= 1`, so this coefficient is strictly positive.

Status: `PROVED_HERE`.

The auxiliary Legendre factor is therefore

\[
\boxed{
D_K
=\frac23-(38+18w_-)\frac{\epsilon_-}{K^2}.
}
\]

Status: `PROVED_HERE`.

---

## 5. Correct geometric scalar constraint

Use the auxiliary equation for `Lambda` inside `C_ext=0`. One finds

\[
\boxed{
-\frac13K^2+\frac3{a^2}
+(1+6w_-)\epsilon_-=0
}
\]

for the minus-only homogeneous KG sector.

Status: `PROVED_HERE`.

This differs from the scalar constraint obtained by treating `K` as the vacuum canonical trace momentum, because the matter contribution to the Legendre map is now included correctly.

Status: `PROVED_HERE`.

Define

\[
y:=\frac{a^2K^2}{9},
\qquad
s:=1-y.
\]

On the sub-Milne branch `0<s<1`, positive minus KG energy in the minus-only certificate requires

\[
\boxed{w_-<-\frac16.}
\]

Status: `PROVED_HERE` from the corrected constraint.

For such data

\[
\boxed{
\frac{\epsilon_-}{K^2}
=\frac{y-1}{3y(1+6w_-)}.
}
\]

Status: `PROVED_HERE`.

---

## 6. Exact Legendre-rank-loss surface

Substitute the corrected constraint into `D_K`. The auxiliary pair loses rank at

\[
D_K=0.
\]

This occurs at

\[
\boxed{
 y_*
=\frac{19+9w_-}{3(6+w_-)}
}
\]

or equivalently

\[
\boxed{
 s_*
=\frac{-(1+6w_-)}{3(6+w_-)}.
}
\]

Status: `PROVED_HERE`.

For every

\[
-1\le w_-<-\frac16,
\]

one has

\[
0<s_*\le\frac13,
\]

so the rank-loss surface lies inside the regular sub-Milne region.

Status: `PROVED_HERE`.

The cleanest certificate is potential-dominated KG data,

\[
w_-=-1.
\]

Then

\[
\boxed{s_*=\frac13,
\qquad
y_*=\frac23.}
\]

At this point

\[
u^4=\frac1{y_*}=\frac32,
\]

so `q_-` and the reciprocal lapse magnitude are finite and nonzero.

Status: `PROVED_HERE`.

Therefore the rank loss is not caused by a metric singularity.

---

## 7. Why this rank loss is more structural than the earlier K-clock turning point

The earlier zero of `{K,C}` in the canonical-K treatment could be reinterpreted as loss of monotonicity of a chosen clock while the metrics remained regular.

The present zero is different. It is

\[
\boxed{
\partial_K\Psi_K=0,
}

namely failure of the algebraic Legendre map which relates geometric `K` to the canonical trace momentum.

Status: `PROVED_HERE`.

Equivalently, the Hessian of the Lagrangian in the trace-velocity direction becomes degenerate.

Status: `PROVED_HERE`.

In the extended Dirac system, the second-class bracket between `p_K` and `Psi_K` vanishes at this surface. Thus the auxiliary constraint rank changes.

Status: `PROVED_HERE`.

Whether a special tertiary constraint renders the rank-changing surface dynamically consistent is not yet established.

Status: `CONJECTURE`.

The stronger claim

> the reciprocal Born/Yamabe candidate has uniform auxiliary/Legendre rank for all positive-energy canonical KG backgrounds

is therefore

\[
\boxed{\texttt{REFUTED}}.
\]

This is a more robust finite-field obstruction than the previous choice-of-clock zero.

---

## 8. Scope correction for the previous CMC/lapse claims

Two routes must now be distinguished.

### Route C: canonical trace K

Keep `K` as the vacuum ADM canonical trace variable. Then the reciprocal matter Hamiltonian is a perfectly defined phase-space function, but

\[
K\neq K_{geom}
\]

for pressure matter. The construction is not literally a geometric CMC/Yamabe theory.

Status: `PROVED_HERE`.

### Route G: geometric mean curvature K

Use the auxiliary formulation of this note. Then the Yamabe midpoint has its intended geometric meaning and the plus metric satisfies genuine CMC kinematics, but the canonical momentum is matter-shifted and the auxiliary Legendre map can lose rank at finite field strength.

Status: `PROVED_HERE`.

The project should use Route G when making claims involving geometric CMC, extrinsic curvature, proper lapse, or the conformal Hamiltonian constraint.

Status: `PROVED_HERE` as a consistency requirement.

Consequently the prior homogeneous `K-clock` turning-point calculation is no longer the decisive test of the reciprocal geometric candidate; it used the canonical-K shortcut. Its conclusion about a possible clock failure remains valid only for that shortcut model.

Status: scope correction `PROVED_HERE`.

---

## 9. Full-spacetime involution scope correction

The spatial map at fixed parent `K^2`,

\[
q_- = u^8q,
\]

is an exact involution in the conformal scalar variable because the midpoint is shared and `u -> u^{-1}`.

Status: `PROVED_HERE` at fixed target `K^2`.

The reciprocal lapse law

\[
N_-=-u^{-4}N
\]

also satisfies the algebraic reciprocity relation under `u -> u^{-1}`.

Status: `PROVED_HERE`.

However a **full physical spacetime involution** would additionally require that the geometric data reconstructed from the minus metric reproduce the same target used in the inverse map, e.g. `K_-^2=K^2` if the midpoint equation is parameterized by geometric mean curvature.

The reciprocal lapse does not enforce that identity generically.

Status: `PROVED_HERE` from the exact trace relation.

Therefore the earlier phrase “true spacetime involution” for the reciprocal lapse candidate was too strong.

\[
\boxed{\texttt{REFUTED}}
\]

as an unconditional statement.

The correct current interpretation is two composite spacetime readouts from one parent phase space; a full field-space deck remains `CONJECTURE`.

---

## 10. Lapse-midpoint functional freedom

More generally write

\[
\boxed{
N_-=-\ell(u)N,
\qquad \ell(u)>0.
}
\]

Algebraic involution under `u -> u^{-1}` requires

\[
\boxed{
\ell(u)\ell(u^{-1})=1.
}
\]

Let

\[
x=\ln u,
\qquad
\ell(e^x)=e^{g(x)}.
\]

Then the involution condition is simply

\[
\boxed{g(-x)=-g(x).}
\]

Status: `PROVED_HERE`.

The static weak-field Janus lapse sign, together with the already derived spatial scalar reflection, fixes only

\[
\boxed{g'(0)=-4.}
\]

Status: `PROVED_HERE` under the established weak-field relation between lapse and spatial scalar potentials.

Thus

\[
g(x)=-4x
\]

and hence `ell=u^{-4}` is the simplest choice but is **not uniquely forced** by involution plus the weak-field benchmark.

Status: `PROVED_HERE`.

The finite-field Legendre-rank loss proved above therefore refutes the simple reciprocal-power candidate, not the entire functional class of lapse midpoints with the same weak-field jet.

Status: `PROVED_HERE`.

No Janus/JSG primary-source principle presently inspected selects one nonlinear `g(x)` from this infinite family.

Status: `PROVED_HERE` as a source-scope statement.

---

## 11. Updated frontier

The high-value problem is now sharper than the abandoned `a`-clock test.

One must decide whether there exists an involutive lapse-midpoint function `g(x)` with

\[
g\text{ odd},
\qquad
g'(0)=-4,
\]

such that, in the geometric auxiliary-K formulation,

1. the auxiliary Legendre block never loses rank on the intended positive-energy matter domain;
2. the scalar/foliation block remains regular;
3. the TT kinetic sector remains unchanged;
4. the weak-field Newtonian sign is retained;
5. the resulting FLRW pressure sector is physically acceptable.

Existence of such a function is

\[
\boxed{\texttt{CONJECTURE}}.
\]

If no such `g` exists under reasonable regularity/growth assumptions, that would be a genuine no-go for the whole CMC-Yamabe/Born lapse-midpoint branch rather than only for `u^{-4}`.
