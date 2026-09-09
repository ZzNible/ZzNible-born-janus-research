# Tilted embedding, Frobenius boundary, and explicit `O_2` observer test

**Date:** 2026-09-09

## Executive result

The previous pass isolated the correct covariantization falsifier:

\[
P_H\,\delta_rF_\sigma\stackrel{?}=0
\]

for a change of observer/split.  This note performs the first explicit hard test around the flat time-symmetric common point.

The answer has two parts.

First, the phrase "arbitrary local observer tilt" was too broad.  The canonical Born--Janus parent has one ordinary hypersurface-deformation algebra.  A generic local timelike observer field can have vorticity and need not be normal to any foliation.  Such a tilt is **not** a scalar refoliation gauge transformation.  At linear order around Minkowski, for

\[
 u^\flat=-dt+\alpha v_i dx^i+O(\alpha^2),
\]

Frobenius gives

\[
\boxed{
 u^\flat\wedge du^\flat=0
 \iff
 \partial_{[i}v_{j]}=0
 \iff
 v_i=\partial_i\tau
}
\]

locally.  Thus the minimal covariantization only needs **hypersurface-orthogonal embedding tilts**, not every Gielen--Wise observer field.

Second, that physically relevant subset passes the explicit test through the current second-order patch.

For a tilted Minkowski embedding

\[
X^0=\alpha\tau(x),\qquad X^i=x^i,
\]

the induced data are

\[
\boxed{
 q_{ij}=\delta_{ij}-\alpha^2\tau_i\tau_j+O(\alpha^4),
 \qquad
 K_{ij}=\alpha\tau_{ij}+O(\alpha^3).
}
\]

The apparently nontrivial `O(alpha^2)` spatial metric is pure embedding geometry.  Its scalar curvature satisfies

\[
R^{(2)}
=|\partial_i\partial_j\tau|^2-(\Delta\tau)^2,
\]

while

\[
K^2-K_{ij}K^{ij}
=(\Delta\tau)^2-|\partial_i\partial_j\tau|^2,
\]

so

\[
\boxed{R+K^2-K_{ij}K^{ij}=0+O(\alpha^3).}
\]

This gives a concrete warning: the tensor `-tau_i tau_j` can have a nonzero ordinary spatial TT projection, but it is **not new TT Cauchy data**.  It is a forced component of a pure-gauge embedding orbit.

Because both Born--Janus readouts are equivariant under the same parent Diff, a pure embedding tilt of the common Minkowski state gives

\[
\boxed{q_+(\alpha)=q_-(\alpha)=q(\alpha)}
\]

through this order, indeed exactly while the orbit remains in the regular chart.  The `O(alpha^2)` TT-looking piece is therefore sheet-even/common.

The mixed physical test is stronger.  Start with a linear TT state

\[
q_+=\delta+\eta h^{TT},
\qquad
q_-=\delta-\eta h^{TT},
\qquad
K_+=K_-=\eta p^{TT}
\]

at the common reference slice.  Under the same infinitesimal normal deformation with lapse `N=alpha tau`, the ADM kinematic equation gives

\[
\boxed{
q_+'=\delta+\eta h^{TT}+2\alpha\eta\tau p^{TT}+\cdots,
}
\]

\[
\boxed{
q_-'=\delta-\eta h^{TT}+2\alpha\eta\tau p^{TT}+\cdots.
}
\]

Thus the mixed tilt--momentum term is **common/even**, not odd.  This is precisely what one expects from the reduced deck grading `(Q,P)->(-Q,+P)` after the same parent refoliation.

The corresponding extrinsic-curvature transformation is

\[
\delta_NK_{ij}
=-D_iD_jN+NR_{ij}+O(K^2),
\]

so for TT `h`

\[
\boxed{
B_{ij}[h,\tau]
=\Gamma^{(1)k}_{ij}[h]\,\partial_k\tau
-\frac12\tau\Delta h_{ij}
}
\]

and

\[
K_\pm'
=\eta p^{TT}-\alpha\tau_{ij}
\pm\alpha\eta B_{ij}[h,\tau]+\cdots.
\]

Hence the pure normal Hessian is common while the mixed curvature/connection response is odd.  The apparent simple parity of individual canonical components is therefore slice-dependent, exactly as expected in the one-parent architecture.

Abstractly this explicit cancellation is the differentiated full-FP identity

\[
\boxed{H_zR_z=0}
\]

which gives

\[
\boxed{
(DH)_z[\delta z]R_z[\tau]
+H_z(DR)_z[\delta z][\tau]=0.
}
\]

For the TT perturbation `delta z`, this is the mixed `alpha eta` observer test.  Therefore

\[
\boxed{
P_H\delta_\tau F_\pm=0
}
\]

through the current `O_2` regular reference-leaf class.

So there is **no observer-covariantization no-go at this stage** for hypersurface-orthogonal tilts.

The next obstruction has moved again: a manifest 4D action must encode the normal as an embedding/Stueckelberg variable without making it physical.  A convenient covariant candidate is a clock `T` with

\[
n_\mu=-\frac{\nabla_\mu T}{\sqrt{-\nabla T\cdot\nabla T}},
\qquad
h^{\mu\nu}=g^{\mu\nu}+n^\mu n^\nu,
\]

and spatial elliptic principal operator

\[
\Delta_T\sim h^{\mu\nu}\nabla_\mu\nabla_\nu.
\]

But **Diff covariance alone does not prove that `T` carries zero DOF**.  The next Dirac test must show an additional degeneracy/first-class embedding constraint reproducing the already-constructed canonical Stueckelberg sector.

---

## 1. Scope

We test only changes of the spacelike embedding that belong to the one parent hypersurface-deformation gauge orbit.

Status: declared scope.

This is narrower than an arbitrary change of a timelike observer congruence.

The gravitational background is flat and time symmetric,

\[
q_{ij}=\delta_{ij},\qquad K_{ij}=0,
\]

with the common Born--Janus fixed point

\[
g_+=g_-=\eta.
\]

Status: benchmark definition.

---

## 2. Frobenius test for a local observer tilt

Take a normalized timelike observer one-form to first order,

\[
\boxed{
u^\flat=-dt+\alpha v_i(x)dx^i+O(\alpha^2).
}
\]

Then

\[
du^\flat
=\alpha\,\partial_i v_j\,dx^i\wedge dx^j+O(\alpha^2),
\]

and therefore

\[
\boxed{
u^\flat\wedge du^\flat
=-\alpha\,dt\wedge
\partial_{[i}v_{j]}dx^i\wedge dx^j+O(\alpha^2).
}
\]

Status: `PROVED_HERE`.

By Frobenius, the orthogonal distribution is integrable iff

\[
\boxed{\partial_{[i}v_{j]}=0.}
\]

Status: `KNOWN_THEOREM` applied here.

On a simply connected local patch,

\[
\boxed{v_i=\partial_i\tau.}
\]

Status: `KNOWN_THEOREM` / local Poincare lemma.

Thus a generic vorticose observer change is not a change of canonical slicing.

\[
\boxed{
\texttt{REFUTED: every infinitesimal local observer tilt is a refoliation generated by the one scalar HDA.}
}
\]

The earlier Stueckelberg theorem remains valid for those observer changes which genuinely label sections/embeddings of the same parent gauge bundle.

---

## 3. Exact tilted Minkowski graph

Choose a hypersurface graph

\[
\boxed{X^\mu_\alpha(x)=(\alpha\tau(x),x^i).}
\]

Its tangent basis is

\[
e_i^\mu=(\alpha\tau_i,\delta_i{}^j),
\qquad
\tau_i:=\partial_i\tau.
\]

In Minkowski signature `(-,+,+,+)`, the induced metric is

\[
\boxed{
q_{ij}
=\eta_{\mu\nu}e_i^\mu e_j^\nu
=\delta_{ij}-\alpha^2\tau_i\tau_j.
}
\]

Status: `PROVED_HERE` exactly for the graph.

The unit future normal is

\[
 n^\mu
 =\frac{(1,\alpha\tau^i)}{\sqrt{1-\alpha^2|\nabla\tau|^2}}.
\]

Status: `PROVED_HERE`.

With `K_ij=e_i^mu e_j^nu nabla_mu n_nu` in the convention used here,

\[
\boxed{
K_{ij}=\alpha\tau_{ij}+O(\alpha^3),
\qquad
\tau_{ij}:=\partial_i\partial_j\tau.
}
\]

Status: `PROVED_HERE`.

---

## 4. Second-order Hamiltonian-constraint cancellation

Write

\[
q_{ij}=\delta_{ij}+\alpha^2s_{ij},
\qquad
s_{ij}=-\tau_i\tau_j.
\]

The linearized scalar curvature of `s` is

\[
R^{(1)}[s]
=\partial_i\partial_j s_{ij}-\Delta s^i{}_i.
\]

Direct differentiation gives

\[
\partial_i\partial_j(\tau_i\tau_j)
=(\Delta\tau)^2
+2\nabla\tau\cdot\nabla\Delta\tau
+|\mathrm{Hess}\,\tau|^2,
\]

and

\[
\Delta|\nabla\tau|^2
=2|\mathrm{Hess}\,\tau|^2
+2\nabla\tau\cdot\nabla\Delta\tau.
\]

Hence

\[
\boxed{
R^{(2)}
=|\mathrm{Hess}\,\tau|^2-(\Delta\tau)^2.
}
\]

Status: `PROVED_HERE`.

Meanwhile

\[
K^2-K_{ij}K^{ij}
=\alpha^2\left[(\Delta\tau)^2-|\mathrm{Hess}\,\tau|^2\right]+O(\alpha^4).
\]

Status: `PROVED_HERE`.

Therefore the vacuum ADM scalar constraint gives

\[
\boxed{
R+K^2-K_{ij}K^{ij}=0+O(\alpha^3)
}
\]

(and in fact the exact graph obeys the exact Gauss constraint).

Status: `PROVED_HERE` perturbatively / `KNOWN_THEOREM` for the exact Gauss relation.

---

## 5. TT-looking does not mean independent TT data

The tensor

\[
s_{ij}=-\tau_i\tau_j
\]

is not generically scalar/longitudinal with respect to a fixed flat York decomposition.  For generic non-collinear Fourier support, its TT projection need not vanish.

Status: `PROVED_HERE` by standard tensor-product Fourier support; no universal TT annihilation identity exists.

Yet `(s_ij,K_ij)` above is generated entirely by embedding flat Minkowski space differently.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: a nonzero TT projection of a second-order spatial metric coefficient need not represent new TT Cauchy data.}
}
\]

This is an explicit realization of the project's distinction between **TT composite/forced** and **independent TT homogeneous data**.

---

## 6. Pure-gauge sheet equality

Let `z_0` be the common flat state and `G_alpha` the parent Diff mapping the reference embedding to the tilted one.

Single-parent equivariance gives

\[
 g_\sigma[G_\alpha z_0]
 =G_\alpha^*g_\sigma[z_0].
\]

At the fixed point,

\[
g_+[z_0]=g_-[z_0]=\eta.
\]

Therefore

\[
\boxed{
 g_+[G_\alpha z_0]
 =g_-[G_\alpha z_0]
 =G_\alpha^*\eta.
}
\]

Status: `PROVED_HERE` exactly on the regular orbit.

Consequently the induced spatial data satisfy

\[
\boxed{
q_+(\alpha)=q_-(\alpha)
=\delta-\alpha^2d\tau\otimes d\tau+\cdots.
}
\]

Status: `PROVED_HERE`.

Thus every pure embedding term is sheet-even/common.

---

## 7. Mixed TT plus normal-tilt benchmark

Take a physical TT perturbation at the reference slice,

\[
\boxed{
q_+=\delta+\eta h,
\qquad
q_-=\delta-\eta h,
}
\]

with

\[
\partial^ih_{ij}=0,
\qquad
h^i{}_i=0.
\]

Status: first physical Janus tangent / previous `PROVED_HERE`.

The reduced anti-symplectic deck is

\[
(Q,P)\mapsto(-Q,+P),
\]

so to linear order in the same regular canonical chart take

\[
\boxed{K_+=K_-=\eta p}
\]

for TT momentum `p`.

Status: current realization of the established reduced deck grading.

The normal ADM deformation with lapse `N=alpha tau` has

\[
\boxed{
\delta_N q_{ij}=2NK_{ij}
}
\]

in the convention used here.

Status: `KNOWN_THEOREM` / ADM Hamilton equation.

Therefore

\[
\boxed{
q_+'
=\delta+\eta h+2\alpha\eta\tau p+\cdots,
}
\]

and

\[
\boxed{
q_-'
=\delta-\eta h+2\alpha\eta\tau p+\cdots.
}
\]

Status: `PROVED_HERE`.

The mixed `alpha eta` term is common/even.

This term can itself have TT projection, but it is generated by the same normal gauge displacement and carries no new homogeneous TT datum.

Status: `PROVED_HERE`.

---

## 8. Mixed extrinsic-curvature parity

To the same order,

\[
\boxed{
\delta_NK_{ij}
=-D_iD_jN+NR_{ij}+O(K^2)
}
\]

in vacuum.

Status: `KNOWN_THEOREM` / ADM evolution equation.

Expand

\[
D_iD_jN
=\partial_i\partial_jN
-\Gamma^k_{ij}\partial_kN.
\]

For TT `h`,

\[
\boxed{
R_{ij}^{(1)}[h]=-\frac12\Delta h_{ij},
}
\]

and

\[
\boxed{
\Gamma^{(1)k}_{ij}[h]
=\frac12
(\partial_i h_j{}^k+\partial_j h_i{}^k-\partial^k h_{ij}).
}
\]

Status: `KNOWN_THEOREM` / direct linearized geometry.

Hence the mixed physical--tilt term is

\[
\boxed{
B_{ij}[h,\tau]
=\Gamma^{(1)k}_{ij}[h]\partial_k\tau
-\frac12\tau\Delta h_{ij}.
}
\]

Status: `PROVED_HERE`.

Since `B` is linear in `h`, the two sheets give

\[
\boxed{
K_\pm'
=\eta p-\alpha\tau_{ij}
\pm\alpha\eta B[h,\tau]+\cdots.
}
\]

Status: `PROVED_HERE`.

Thus:

- `eta p`: even;
- pure tilt Hessian: even;
- mixed `h x tilt` curvature/connection reaction: odd.

This is not a contradiction with the reduced deck.  It is the transformed representation of the same deck after changing the embedding.

---

## 9. Full-FP Ward identity gives the abstract cancellation

On a regular gauge patch, the full horizontal projector obeys

\[
\boxed{H_zR_z=0.}
\]

Status: previous `PROVED_HERE`.

Differentiate with respect to a physical perturbation `delta z`:

\[
\boxed{
(DH)_z[\delta z]R_z[\tau]
+H_z(DR)_z[\delta z][\tau]
=0.
}
\]

Status: `PROVED_HERE` by differentiation.

The second term is precisely the mixed state-dependence of the normal gauge anchor; in ADM it contains the `2 tau p` metric term and `B[h,tau]` curvature/connection terms computed above.

The first term is the compensating variation of the FP horizontal projector/connection.

Therefore their horizontal sum vanishes.

\[
\boxed{
P_H\,\delta_\tau F_\sigma=0
}
\]

through the mixed second-order benchmark.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is an explicit nontrivial check of the observer/section-change theorem rather than an additional assumption.

---

## 10. What happened to the proposed observer no-go test

The previous falsifier was

\[
P_H\delta_rF_\sigma\neq0.
\]

For a genuine hypersurface-normal tilt `r=tau`, the explicit benchmark gives zero through `O_2`.

Therefore

\[
\boxed{
\texttt{REFUTED in the tested class: an infinitesimal hypersurface-orthogonal observer tilt already produces a physical horizontal Born--Janus readout defect at }O_2.
}
\]

This does not prove all-order covariantization.  It closes this particular local obstruction.

---

## 11. Why arbitrary Gielen--Wise observer invariance is not the target

The Gielen--Wise local-observer formalism permits a general unit timelike observer field, not necessarily normal to a foliation.  Their framework remains spacetime/Lorentz covariant and recovers Hamiltonian variables when the observer is foliation-normal.

Status: `KNOWN_THEOREM` / primary sources `arXiv:1111.7195`, `arXiv:1206.0658`.

The current Born--Janus elliptic reconstruction, however, is a canonical **slice** construction.

A vorticose observer congruence has no orthogonal hypersurfaces, so its local rest-space derivative is not the intrinsic derivative of a Cauchy slice.

Status: `KNOWN_THEOREM` by Frobenius.

Thus requiring invariance under all vorticose observer changes would impose a stronger structure than the one-parent HDA itself requires.

The minimal target is an **embedding-normal** covariantization.

---

## 12. Clock/embedding candidate

A hypersurface-orthogonal unit normal can be represented locally by a scalar clock `T` with timelike gradient:

\[
\boxed{
 n_\mu
 =-\frac{\nabla_\mu T}{\sqrt{-X}},
 \qquad
 X:=g^{\mu\nu}\nabla_\mu T\nabla_\nu T<0.
}
\]

Status: `KNOWN_THEOREM` locally for hypersurface-orthogonal normals.

Define

\[
\boxed{h^{\mu\nu}=g^{\mu\nu}+n^\mu n^\nu.}
\]

Then

\[
h^{\mu\nu}n_\nu=0.
\]

Status: `PROVED_HERE`.

A covariant representative of a spatial second-order principal operator is

\[
\boxed{
\Delta_T a
:=h^{\mu\nu}\nabla_\mu\nabla_\nu a
+\text{lower-order observer-connection terms}.
}
\]

Status: candidate operator.

On a `T=const` spacelike leaf its principal symbol is positive spatial:

\[
\boxed{
\sigma_2(\Delta_T)(k)=h^{\mu\nu}k_\mu k_\nu
}
\]

for covectors tangent to the leaf.

Status: `PROVED_HERE`.

Thus a spatial elliptic localizer can be written in manifest tensor notation once a hypersurface-normal `T` is supplied.

---

## 13. But a naive scalar clock is not yet zero-DOF

A new spacetime scalar `T` is not automatically pure gauge merely because the full action is Diff invariant.

Diff acts simultaneously on all fields; adding an independent field does not by itself add a new gauge generator.

Status: `PROVED_HERE` as a canonical gauge-counting distinction.

Therefore

\[
\boxed{
\texttt{REFUTED: Diff covariance alone guarantees that an added clock }T\texttt{ carries zero physical DOF.}
}
\]

To reproduce the successful canonical parent, the 4D clock/embedding formulation must be degenerate in precisely the way that yields the Stueckelberg/embedding first-class constraints already constructed canonically.

Status: `PROVED_HERE` as a necessary requirement.

An ordinary scalar-tensor clock or aether is not an acceptable silent substitute.

---

## 14. New decisive canonical test for the 4D action

For a candidate local spacetime action

\[
S[e,\omega,T,a,\lambda,\psi_\pm],
\]

built using `n(T)`, `h(T)` and localized elliptic constraints, perform the full Legendre--Dirac analysis.

The required outcome is:

1. no independent propagating `T` canonical pair;
2. the embedding/clock constraints are first class and generate changes of the hypersurface-normal split;
3. `(a,p_a)` remain the already-proved zero-DOF elliptic second-class sector;
4. after gauge fixing `T=t`, the reduced constraints coincide with the local canonical parent already proven through `O_2`;
5. the one scalar HDA remains the same parent HDA rather than acquiring an extra scalar generator.

Status: `OPEN` / next hard falsifier.

A failure of item 1 or 2 would mean the manifestly covariant clock route introduces preferred-frame/clock physics and must be rejected or explicitly reinterpreted as a different theory.

---

## 15. Compact benchmark table

For a physical TT perturbation `(h,p)` and hypersurface tilt `tau`:

| term | `q_+` vs `q_-` | `K_+` vs `K_-` | status |
|---|---|---|---|
| physical `eta` | `+h / -h` | `+p / +p` | reduced deck |
| pure tilt `alpha` | `0 / 0` at first q order | `-tau_ij / -tau_ij` | common gauge |
| pure tilt `alpha^2` | `-tau_i tau_j / same` | higher | common forced |
| mixed `alpha eta` | `+2 tau p / same` | `+B / -B` | gauge-transported parity |

Status: `PROVED_HERE` in the declared ADM convention/benchmark.

This table is a direct regression test for any future 4D Cartan/clock action.

---

## 16. Status ledger for this pass

- `REFUTED`: every local observer tilt is a refoliation of the one parent HDA.
- `PROVED_HERE`: hypersurface-orthogonal infinitesimal tilts satisfy `v_i=partial_i tau` locally.
- `PROVED_HERE`: tilted Minkowski graph has `q_ij=delta_ij-alpha^2 tau_i tau_j` and `K_ij=alpha tau_ij+...`.
- `PROVED_HERE`: its second-order intrinsic curvature cancels `K^2-K_ijK^ij` in the vacuum Hamiltonian constraint.
- `PROVED_HERE`: the TT projection of the second-order spatial metric can be nonzero while carrying no independent TT Cauchy datum.
- `PROVED_HERE`: pure embedding terms are identical/common in both sheet readouts by one-parent equivariance.
- `PROVED_HERE`: the mixed tilt--TT metric term is common, `2 tau p`, while the mixed extrinsic-curvature response is odd, `B[-h,tau]=-B[h,tau]`.
- `PROVED_HERE`: differentiated full-FP identity cancels the mixed horizontal observer variation, so `P_H delta_tau F_sigma=0` through the tested `O_2` class.
- `REFUTED` in this class: hypersurface-orthogonal observer tilt already causes an `O_2` physical covariantization defect.
- `REFUTED`: Diff covariance alone makes a newly added scalar clock `T` zero-DOF.
- `CONJECTURE`: a degenerate clock/embedding Cartan action can reproduce the already-proved canonical Stueckelberg sector without adding physical modes.
- `OPEN`: full Legendre--Dirac test of the manifest 4D clock/localizer action, all-orders/global split independence, zero/boundary modes, strong-field and QFT checks.
