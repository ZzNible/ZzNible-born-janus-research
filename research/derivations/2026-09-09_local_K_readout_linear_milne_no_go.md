# Local `K`-dependent FLRW readout: linear Milne no-go from dust+radiation source matching

**Date:** 2026-09-09

## Purpose

The preceding pass eliminated smooth zero-derivative algebraic metric maps as a simultaneous Janus dust+radiation source completion with one affine parent lapse.  The natural next escape was the smallest local derivative-dependent homogeneous readout

\[
M=N\,m(a,K),
\qquad
b=B(a,K),
\qquad
K:=\frac{\dot a}{Na}.
\]

The hope was that the dependence on the geometric normal velocity / extrinsic curvature `K` would let the adjoint metric chain rule contract pressure into the parent lapse source and generate the missing radiation factor while keeping the dust source unchanged.

This note tests that idea before attempting a full Legendre transform.

The result is a sharper local no-go:

> if the same smooth local `K`-dependent readout is required to reproduce both the Janus dust and radiation source weights at the common Milne family, then its first `K` derivative must vanish there.  Because the minus scale readout equals the plus scale along the whole common Milne curve, this also forces its first `a` derivative to equal `+1`.  Consequently the minus scale perturbation is **even**, `delta b=delta a`, for every infinitesimal homogeneous perturbation.  This contradicts the required Janus physical tangent `delta b=-delta a`.

Thus the minimal instantaneous local readout `(a,K)->b` already fails at the **linear common-Milne tangent**, independently of the detailed second-order Legendre/Hamiltonian calculation.

This does not refute first-order Cartan/Holst realizations with extra constrained frame/connection directions, history/nonlocal normal reconstruction, or matter-dressed constrained extensions.  It does show that merely replacing `b(a)` by `b(a,K)` in the homogeneous metric reconstruction is not enough.

---

## 1. Candidate class

Take the plus homogeneous metric

\[
\boxed{
 ds_+^2=-N^2dt^2+a^2d\Sigma^2.
}
\]

Define the minus metric by the local first-derivative readout

\[
\boxed{
 ds_-^2=-M^2dt^2+b^2d\Sigma^2,
\qquad
M=N\,m(a,K),
\qquad
b=B(a,K),
}
\]

with

\[
\boxed{
K=\frac{\dot a}{Na}.
}
\]

Status: definition of the minimal local normal-velocity class.

Assume `m,B` are `C^1` on a neighborhood of the common cosmological reference family and `K != 0` there.

Status: regularity/scope assumption.

No matter variables or EOS labels are inserted in `m,B`.

Status: gravity-only readout assumption.

---

## 2. On-shell perfect-fluid variation

For minimally coupled minus matter,

\[
\delta S_m^-
=\frac12\int d^4x\sqrt{|g_-|}\,T_-^{\mu\nu}\delta g^-_{\mu\nu}
\]

on the matter equations of motion.

Status: `KNOWN_THEOREM`.

For a homogeneous isotropic fluid this becomes, per unit comoving spatial volume,

\[
\boxed{
\delta S_m^-
=\int dt\left[-b^3\rho\,\delta M
+3Mb^2p\,\delta b\right].
}
\]

Status: previous/current `PROVED_HERE`.

For a parent lapse variation at fixed `a, dot a`,

\[
\boxed{
\delta_NK=-\frac KN\delta N.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\delta_NM
=\left(m-Km_K\right)\delta N
=m(1-\alpha)\delta N,
\]

where

\[
\boxed{
\alpha:=K\partial_K\ln m.
}
\]

Status: `PROVED_HERE`.

Likewise

\[
\delta_Nb
=-\frac KN b_K\delta N
=-\frac bN\beta\,\delta N,
\]

where

\[
\boxed{
\beta:=K\partial_K\ln b.
}
\]

Status: `PROVED_HERE`.

---

## 3. Exact effective density seen by the parent lapse

Insert the previous variations into the matter variation:

\[
\delta_NS_m^-
=-m b^3\left[(1-\alpha)\rho+3\beta p\right]\delta N.
\]

Status: `PROVED_HERE`.

Define the effective pulled-over density by

\[
\delta_NS_m^-
=-a^3\rho_X\delta N.
\]

Then with

\[
\boxed{
J:=\frac{Mb^3}{Na^3}=m\frac{b^3}{a^3},
}
\]

one gets

\[
\boxed{
\rho_X
=J\left[(1-\alpha)\rho+3\beta p\right].
}
\]

Status: `PROVED_HERE`.

For a constant equation of state `p=w rho`,

\[
\boxed{
\rho_X
=J\left(1-\alpha+3w\beta\right)\rho.
}
\]

Status: `PROVED_HERE`.

This is the exact homogeneous lapse-source formula for the local `(a,K)` readout before any use of the gravitational equations.

---

## 4. Dust fixes the normal-lapse derivative

The source-audited Janus dust endpoint requires, after the four-volume factor is extracted,

\[
\boxed{\Upsilon_0=1.}
\]

Status: `SOURCE_JANUS` endpoint / established project dictionary.

For dust, `w=0`, so the candidate gives

\[
\rho_X=J(1-\alpha)\rho.
\]

Matching the Janus dust source requires

\[
\boxed{\alpha=0.}
\]

Status: `PROVED_HERE`.

On a cosmological reference point with `K != 0`, this implies

\[
\boxed{m_K=0.}
\]

Status: `PROVED_HERE`.

Thus the local `K` dependence of the minus lapse cannot be used to alter the dust lapse source at the common Milne point.

---

## 5. Radiation fixes the spatial `K` derivative

For radiation, `w=1/3`, the source-audited Janus endpoint requires

\[
\boxed{
\Upsilon_{rad}=\Omega,
\qquad
\Omega:=\frac ba.
}
\]

Status: `SOURCE_JANUS` endpoint after the corrected source dictionary.

The candidate source factor is

\[
1-\alpha+\beta.
\]

Using the dust condition `alpha=0`, radiation matching requires

\[
\boxed{
\beta=\Omega-1.
}
\]

Status: `PROVED_HERE`.

At a common point where

\[
\boxed{b=a}
\]

one has `Omega=1`, hence

\[
\boxed{\beta=0.}
\]

Since the Milne reference has `K != 0`, this implies

\[
\boxed{b_K=0}
\]

at every point of the common Milne family.

Status: `PROVED_HERE`.

---

## 6. Common Milne curve

Use units/conventions in which the common zero-source Milne history is

\[
\boxed{
a_0(t)=x(t),
\qquad
b_0(t)=x(t),
\qquad
K_0(t)=\frac{\dot x}{N x}.}
\]

Status: source/project reference branch definition.

On the usual common-time Milne normalization `N=1`, `dot x=1`,

\[
\boxed{K_0=1/x\neq0.}
\]

Status: `PROVED_HERE`.

Because the readout reproduces the common branch,

\[
\boxed{
B(a,K_0(a))=a
}
\]

for an interval of `a` values along the Milne family.

Status: required readout condition.

Differentiate this identity along the reference curve:

\[
B_a+B_K\frac{dK_0}{da}=1.
\]

Status: `PROVED_HERE`.

But Section 5 gave

\[
B_K=0
\]

on the same reference curve.

Therefore

\[
\boxed{B_a=1.}
\]

Status: `PROVED_HERE`.

Thus the full first differential of the spatial readout at a common Milne point is

\[
\boxed{
db=da.
}
\]

Status: `PROVED_HERE`, because `B_a=1` and `B_K=0`.

This holds for **every** infinitesimal homogeneous tangent `(delta a, delta K)` at that point:

\[
\boxed{
\delta b=\delta a.
}
\]

Status: `PROVED_HERE`.

---

## 7. Conflict with the Janus physical tangent

The already-established Janus homogeneous physical grading requires the first physical scale perturbations to be opposite around the common branch:

\[
\boxed{
\delta b=-\delta a
}
\]

for the non-gauge homogeneous physical tangent.

Status: previous `PROVED_HERE` as the homogeneous anti-symplectic/source-reflection tangent, consistent with the source-audited dust/radiation weak branch.

Sections 4--6 instead force

\[
\delta b=+\delta a.
\]

Therefore

\[
\boxed{
\texttt{REFUTED:}
\quad
b=B(a,K),\ M=Nm(a,K)
\text{ can simultaneously reproduce}
\]
\[
\boxed{
\text{(i) the common Milne family,}
\quad
\text{(ii) Janus dust source weight,}
\quad
\text{(iii) Janus radiation source weight, and}
\quad
\text{(iv) the odd homogeneous physical tangent.}
}
\]

Status: `REFUTED` for the declared smooth local `(a,K)` class.

The contradiction is local and first-order; no second-order gravitational field equation is needed.

Status: `PROVED_HERE`.

---

## 8. Stronger interpretation

The hoped-for mechanism was:

\[
\text{pressure dependence}
\longrightarrow
b_K\neq0
\longrightarrow
\text{radiation source factor}.
\]

But dust fixes `m_K=0`, and radiation matching at the common point fixes

\[
b_K=0.
\]

Because the readout also agrees with `b=a` along an entire reference curve, its remaining derivative is forced to

\[
b_a=1.
\]

Thus the differential of the minus scale readout collapses to the **even** tangent before the Janus odd physical perturbation can be generated.

Status: `PROVED_HERE`.

This is not merely a failure to get the finite-amplitude radiation coefficient; it is an incompatibility between the desired source Jacobian and the required first physical metric Jacobian inside this two-variable local readout.

Status: `PROVED_HERE`.

---

## 9. Scope: why `K=0` static points do not prove the theorem

The step

\[
\beta=K\partial_K\ln b=0
\Rightarrow b_K=0
\]

uses

\[
K\neq0.
\]

Status: explicit hypothesis.

Therefore the theorem is a **cosmological Milne-family no-go** and does not by itself apply at an exact static/maximal point with `K=0`.

Status: `PROVED_HERE` scope statement.

This is appropriate because the present falsifier is the Janus FLRW radiation branch, whose common Milne reference has nonzero expansion.

---

## 10. Possible exits

At least one assumption used above must be relaxed.

### Exit A -- extra constrained first-order variable

Let the minus scale depend on an additional nonpropagating frame/connection/soldering variable `s`:

\[
\boxed{b=B(a,K,s)}.
\]

Then the common-curve identity only constrains

\[
B_a+B_KK_0'+B_s s_0'=1,
\]

and the source condition `B_K=0` no longer forces the whole transverse first differential to be even.

Status: `PROVED_HERE` as a kinematic escape; existence of a consistent Cartan/Holst realization is `CONJECTURE`.

The variable must be auxiliary/constrained so as not to add a new gravitational canonical pair.

Status: project requirement.

### Exit B -- history/nonlocal normal reconstruction

A readout depending on a finite history, boundary datum or noninstantaneous relational clock is not a function on the two-dimensional instantaneous `(a,K)` space, so the curve-differentiation argument does not apply directly.

Status: `PROVED_HERE` as a scope escape; viability `CONJECTURE`.

### Exit C -- matter-dressed constrained reconstruction

The fixed physical readout may depend on constrained matter/gravity combinations rather than a gravity-only `(a,K)` pair.  This can add a transverse direction without a new propagating gravitational DOF, but it weakens the gravity-only reconstruction principle and must be re-tested for independent matter minimality and HDA closure.

Status: `CONJECTURE`.

### Exit D -- abandon simultaneous universal dust+radiation source matching

A readout tuned only to one EOS can avoid the two-endpoint argument, but that is incompatible with the intended Janus cosmological matter transition unless another mechanism changes the map between eras.

Status: `PROVED_HERE` logical escape; physically unattractive completion option.

---

## 11. Relation to the current Cartan/Holst frontier

The result increases the value of the project's standing first-order frontier.

A tetrad/connection formulation already contains nondynamical lapse/shift/tetrad-normal components and Lorentz-Gauss constrained directions before reduction.  A nontrivial induced metric may depend on those first-order variables while the Dirac analysis removes them through primary/secondary constraints.

Status: `KNOWN_THEOREM` for the existence of auxiliary/gauge components in first-order GR; their use for Born--Janus reconstruction is `CONJECTURE`.

Therefore the next honest route is not to add a new propagating scalar, but to ask whether the missing transverse derivative can live in an already-constrained first-order gravitational direction.

Status: `CONJECTURE` as completion strategy.

This is exactly compatible with the project's original target:

\[
\boxed{
\text{construct and close one parent Hamiltonian/scalar constraint in Cartan/Holst with two induced metric reconstructions.}
}
\]

---

## 12. New minimal Cartan/Holst falsifier

The next pass should introduce the smallest homogeneous first-order auxiliary normal variable `s` and test whether

\[
\boxed{
M=N\,m(a,K,s),
\qquad
b=B(a,K,s)
}
\]

can satisfy at the common branch:

\[
\boxed{
\begin{aligned}
&b=a,\qquad M=N,\\
&\delta b_{phys}=-\delta a_{phys},\\
&\Upsilon_{dust}=1,\\
&\Upsilon_{rad}=b/a,\\
&\text{no extra physical homogeneous canonical pair}.
\end{aligned}}
\]

Status: `OPEN`.

The key Dirac question is whether `s` can be a pure multiplier/second-class auxiliary coordinate whose conjugate momentum is removed, while its elimination leaves one regular parent scalar constraint rather than fixing the parent lapse.

Status: `OPEN`.

If no such auxiliary first-order direction exists in the minimal Cartan/Holst phase space, the homogeneous radiation benchmark would become a substantially stronger no-go against the one-parent matter-minimal completion.

Status: conditional research logic.

---

## Claim-status summary

- `KNOWN_THEOREM`: on-shell matter variation is `1/2 int sqrt(g) T^{mu nu} delta g_mu nu`.
- `PROVED_HERE`: for `M=N m(a,K)`, `b=B(a,K)`, the parent-lapse density is `rho_X=J[(1-alpha)rho+3 beta p]` with `alpha=K d_K ln m`, `beta=K d_K ln b`.
- `PROVED_HERE`: Janus dust matching requires `alpha=0`.
- `PROVED_HERE`: simultaneous radiation matching then requires `beta=Omega-1`.
- `PROVED_HERE`: on the common Milne family `Omega=1`, `K != 0`, hence `b_K=0`.
- `PROVED_HERE`: because `B(a,K_0(a))=a` along the common Milne curve, `b_K=0` implies `b_a=1`.
- `PROVED_HERE`: the entire first differential is therefore `delta b=delta a`.
- `REFUTED`: the smooth local instantaneous `(a,K)` readout simultaneously reproduces the common Milne family, dust source, radiation source and odd Janus homogeneous physical tangent.
- `OPEN`: whether an already-constrained first-order Cartan/Holst auxiliary normal/frame direction can supply the missing transverse readout derivative with no new gravitational DOF.
- `CONJECTURE`: the minimal viable remaining route is such a first-order constrained reconstruction, or a genuinely noninstantaneous/history-dependent relation, rather than a two-variable instantaneous metric readout.
