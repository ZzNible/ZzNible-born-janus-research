# Local slice reflection passes the first normal-equivariance test

**Date:** 2026-08-31

This pass attacks the current surviving branch directly:

\[
\boxed{
q_- = F_X[q_+],
\qquad D_PF_X=0,
}
\]

with one parent gravitational phase space, two independent matter sectors, physical-odd / gauge-even grading, and no second generic vacuum Einstein equation for the minus readout.

The aim is to determine whether the spatially nonlocality that is *necessary* to distinguish gauge and physical metric directions already produces a physical normal/HDA anomaly at linear order.

It does not.

Using an explicit de Donder/York slice projector around a flat spatial background, the nonlocal part of the reflected normal deformation is exactly a spatial Lie derivative. It can therefore be absorbed into the minus-sector shift/pull-over. The physical part remains the desired local odd normal response. The mixed two-matter Poisson anomaly remains absent because the readout is configuration-only.

This is a genuine positive result, but it is only a first-order/local result. It does **not** yet prove refoliation invariance of a nonlinear spacetime completion. The next obstruction can first occur in the nonlinear dependence of the slice/descriptor connection and in the physical Maurer-Cartan curvature.

All statuses use the project vocabulary.

---

## 1. Local slices exist for the spatial Diff action

For a closed spatial manifold, on a suitable Sobolev completion of the space of positive Riemannian metrics, the Ebin-Palais slice theorem gives a local slice transverse to the pullback action of `Diff(Sigma)` near a metric `q0` (with the usual isotropy qualifications).

**Status:** `KNOWN_THEOREM`.

Reference:

- D. G. Ebin, *The manifold of Riemannian metrics*, Proc. Sympos. Pure Math. 15 (1970).
- Modern review: D. Corro and J.-B. Kordass, *Short survey on the existence of slices for the space of Riemannian metrics*, arXiv:1904.07031.

Thus locally one may write

\[
\boxed{
q=\varphi^*\sigma(u),
}
\]

with `u` a coordinate on a slice and `varphi` the gauge/diffeomorphism coordinate.

Choose slice coordinates centered at `q0=sigma(0)` and define

\[
\boxed{
F(\varphi^*\sigma(u)):=\varphi^*\sigma(-u).
}
\]

Then, wherever the local decomposition is unique,

\[
\boxed{F^2=I}
\]

and

\[
\boxed{F(\psi^*q)=\psi^*F(q).}
\]

**Status:** `PROVED_HERE` from the slice theorem and the definition.

Therefore a **configuration-only, Diff-equivariant, local-in-field-space involution with physical reflection and gauge-even action exists abstractly**.

**Status:** `PROVED_HERE` locally in configuration space.

This does not make it unique or dynamical.

---

## 2. Explicit flat-space gauge projector

Work on a flat spatial background

\[
q_{0,ij}=\delta_{ij}
\]

on nonzero modes, with boundary conditions for which `Delta^-1` is defined.

For a symmetric perturbation `h_ij`, define the de Donder/York gauge functional

\[
\boxed{
C_i(h)
:=\partial^j h_{ij}-\frac12\partial_i h,
\qquad h=\delta^{ij}h_{ij}.
}
\]

For an infinitesimal spatial diffeomorphism

\[
(L\xi)_{ij}
:=\partial_i\xi_j+\partial_j\xi_i,
\]

one has

\[
\boxed{C_i(L\xi)=\Delta\xi_i.}
\]

**Status:** `PROVED_HERE` by direct differentiation.

Define

\[
\boxed{
X_i[h]:=\Delta^{-1}C_i(h)
}
\]

and the gauge projector

\[
\boxed{
P_G h:=L X[h].
}
\]

Then on the chosen nonzero-mode domain

\[
\boxed{P_G^2=P_G.}
\]

**Status:** `PROVED_HERE`.

The complementary horizontal projector is

\[
P_H:=I-P_G.
\]

Define the linear reflection

\[
\boxed{
\Gamma:=2P_G-I=P_G-P_H.
}
\]

Then

\[
\boxed{
\Gamma^2=I,
}
\]

\[
\boxed{
\Gamma(L\xi)=+L\xi,
}
\]

and

\[
\boxed{
C(h_H)=0
\Longrightarrow
\Gamma h_H=-h_H.
}
\]

**Status:** `PROVED_HERE`.

This is the explicit linearization of the desired physical-odd / gauge-even readout.

---

## 3. Normal deformation of a horizontal metric velocity

At the ADM kinematic level, a pure normal deformation of the spatial metric is

\[
\boxed{
\delta_N q_{ij}=2N K_{ij}
}
\]

up to the overall sign convention for `K`.

**Status:** `KNOWN_THEOREM`.

Take `K_ij` horizontal with respect to the linear gauge condition,

\[
C_i(K)=0.
\]

Then

\[
\begin{aligned}
C_i(NK)
&=\partial^j(NK_{ij})
-\frac12\partial_i(NK)\\
&=K_{ij}\partial^jN
-\frac12K\partial_iN.
\end{aligned}
\]

Hence

\[
\boxed{
X_i[2NK]
=2\Delta^{-1}
\left(
K_{ij}\partial^jN
-\frac12K\partial_iN
\right).
}
\]

**Status:** `PROVED_HERE`.

Using `Gamma=2P_G-I`,

\[
\boxed{
\Gamma(2NK)
=-2NK+2L X[2NK].
}
\]

Define the shift reaction

\[
\boxed{
b_N:=2X[2NK].}
\]

Then

\[
\boxed{
\Gamma(2NK)
=-2NK+L_{b_N}\delta.
}
\]

**Status:** `PROVED_HERE`.

For TT `K` this simplifies to

\[
\boxed{
(b_N)_i
=4\Delta^{-1}(K_{ij}\partial^jN).
}
\]

**Status:** `PROVED_HERE`.

This is the central result of the pass:

\[
\boxed{
\text{the nonlocal part of the reflected arbitrary-lapse normal deformation is pure spatial gauge.}
}
\]

The physical horizontal component is simply the desired odd response `-2NK`.

---

## 4. Why this avoids the stress-linear nonlocal anomaly at this order

Let `E_-^{ij}` denote the spatial metric variation of a minimally coupled minus matter Hamiltonian.

Because `F` is configuration-only,

\[
\boxed{D_Pq_-=0}
\]

and therefore the shared-gravity mixed matter bracket

\[
\boxed{\{H_+,H_-\}_G=0}
\]

remains absent.

**Status:** prior/current `PROVED_HERE`.

The only new nonlocal term generated by the linear reflection of a parent normal metric velocity is

\[
L_{b_N}\delta.
\]

But spatial diffeomorphisms act simultaneously on the matter fields and their metric. The metric stress pairing with `L_b q`, together with the canonical Lie variation of the matter variables, is exactly the standard spatial-diffeomorphism Noether transformation generated by `D_-[b]`.

**Status:** `KNOWN_THEOREM` for minimally coupled covariant matter.

Therefore the `Delta^-1` dependence in Section 3 is not a physical stress anomaly: it is a descriptor/shift reaction.

**Status:** `PROVED_HERE` at the tested linearized order.

This is precisely the mechanism that the project required: spatial nonlocality may be tolerated when it lives entirely in the gauge/descriptor block rather than in a new physical TT datum.

---

## 5. Linear HDA / Maurer-Cartan curvature vanishes on the configuration anchor

The classical hypersurface-deformation brackets form a Lie-algebroid-type structure over the space of spatial geometries; in particular two pure normal deformations close into a tangential deformation with

\[
\boxed{
\beta^i
=q^{ij}(N\partial_jM-M\partial_jN).
}
\]

**Status:** `KNOWN_THEOREM`.

Reference for the algebroid viewpoint:

- M. Bojowald, S. Brahma, U. Buyukcam, F. D'Ambrosio, *Hypersurface-deformation algebroids and effective spacetime models*, Phys. Rev. D 94, 104032 (2016), arXiv:1610.08355.

Now use the exact local slice reflection `F` of Section 1, not merely the matrix `Gamma`.

For any vector fields `X,Y` on the local configuration patch,

\[
\boxed{
[F_*X,F_*Y]=F_*[X,Y].
}
\]

**Status:** `KNOWN_THEOREM` for pushforwards by a local diffeomorphism.

At the common background the normal-normal parent bracket on the spatial metric is vertical:

\[
[X_N,X_M]q_0
=L_\beta q_0.
\]

Since the readout is gauge-even,

\[
DF_{q_0}[L_\beta q_0]
=L_\beta q_0.
\]

Therefore

\[
\boxed{
[F_*X_N,F_*X_M]q_0
=L_\beta q_0.
}
\]

**Status:** `PROVED_HERE`.

Equivalently, the physical projection of the candidate Maurer-Cartan curvature vanishes at this order:

\[
\boxed{
P_H\widehat{\mathfrak F}^{(1)}_{N,M}=0.
}
\]

**Status:** `PROVED_HERE` for the linearized configuration anchor.

This is **not** yet a proof of the full canonical scalar-scalar bracket. It is the correct first normal-equivariance/HDA benchmark for the surviving configuration readout.

---

## 6. Explicit reaction identity for two lapses

There is a useful direct check of the shift reaction.

At the flat, time-symmetric point `K=0`, vacuum ADM evolution gives, in the present sign convention,

\[
\boxed{
\delta_NK_{ij}=-\partial_i\partial_jN.
}
\]

**Status:** `KNOWN_THEOREM` in ADM.

For

\[
\beta_i=N\partial_iM-M\partial_iN,
\]

a direct calculation gives

\[
\boxed{
C_i(M\,\partial\partial N)
-C_i(N\,\partial\partial M)
=-\frac12\Delta\beta_i.
}
\]

**Status:** `PROVED_HERE`.

With the normalization of `b_N` in Section 3, this implies

\[
\boxed{
\delta_N b_M-\delta_M b_N=2\beta
}
\]

at this point.

**Status:** `PROVED_HERE` in the stated convention.

The factor `2` is not, by itself, a curvature defect: the total transformed normal vector field also contains the sign-reflected horizontal normal part. The exact pushforward identity in Section 5 shows that the **combined** bracket is the single required tangential deformation `beta`.

**Status:** `PROVED_HERE` as a consistency interpretation.

---

## 7. An especially simple nonlinear local slice candidate

The linear gauge condition can itself be used to define a local nonlinear slice near `q0`:

\[
\boxed{
\mathcal S_{q_0}
=\{q_0+u\;|\;C(u)=0\}
}
\]

intersected with the positive-metric neighborhood.

The nonlinear step is not the slice equation but solving for the unique nearby diffeomorphism that moves an arbitrary `q` into this affine slice.

**Status:** `CONJECTURE` globally; `KNOWN_THEOREM` locally under the usual slice hypotheses.

On the slice itself define the exact reflection

\[
\boxed{
r(q_0+u)=q_0-u.}
\]

Then for the unique local decomposition

\[
q=\varphi^*(q_0+u)
\]

define

\[
\boxed{
F(q)=\varphi^*(q_0-u).
}
\]

This has, locally,

\[
F^2=I,
\qquad
F(\psi^*q)=\psi^*F(q),
\]

and on the gauge-fixed physical slice it is exactly linear:

\[
\boxed{F(q_0+u)=q_0-u.}
\]

**Status:** `PROVED_HERE` given the local unique slice decomposition.

Thus the physical physical-slice Hessian can be chosen

\[
\boxed{
P_H D^2F_{q_0}[h_H,k_H]=0
}
\]

for this affine-slice representative.

**Status:** `PROVED_HERE`.

Any nonlinear terms generated when returning to an arbitrary gauge are then frame/gauge reconstruction terms rather than an independently postulated physical common metric response.

**Status:** `PROVED_HERE` locally for this construction.

This is exactly compatible with the weakened one-parent hypothesis, because the minus readout is no longer required to contain the old second-Einstein common 2PM response.

---

## 8. What this does and does not solve

The pass establishes the following.

### Passed

\[
\boxed{
\text{configuration-only}
+\text{physical odd}
+\text{gauge even}
+\text{spatially nonlocal gauge projector}
}
\]

is **not** killed by arbitrary-lapse normal transport at linear order.

**Status:** `PROVED_HERE`.

The `Delta^-1` reaction is pure shift, not a new physical TT datum.

**Status:** `PROVED_HERE`.

The configuration-anchor normal-normal curvature has zero physical projection at the common linear background.

**Status:** `PROVED_HERE`.

### Still open

1. The exact readout above depends on a local slice/trivialization and on a center `q0`; neither is yet selected by the Born-Janus dynamics.
2. Spatial Diff equivariance does not by itself prove full spacetime/refoliation covariance.
3. Away from the common point the descriptor connection becomes state-dependent; the first possible decisive obstruction is the **quadratic physical Maurer-Cartan curvature**.
4. A background-free or cover/fiber interpretation of the center/slice data is still required.
5. The cosmological homogeneous sector must be re-derived; the fixed homogeneous inverse-soldering law was already refuted.

All five are `CONJECTURE/OPEN` questions rather than proved failures.

---

## 9. New sharp P0

Take the explicit affine de Donder slice reflection above and expand

\[
F(q_0+h)
=q_0+\Gamma h+\frac12B(h,h)+O(h^3),
\]

where `B` is generated only by the nonlinear gauge-restoration map in the affine-slice representative.

The next decisive calculation is

\[
\boxed{
P_{phys}\widehat{\mathfrak F}^{(2)}_{N,M}
}
\]

for compact-support TT `(h,K)` and nonconstant lapses `N,M`.

If it is nonzero and cannot be removed by the same slice/embedding gauge reaction, this branch is `REFUTED`.

If it vanishes, we will have the first explicit one-parent readout candidate to pass:

- kinematics;
- one spatial Diff;
- arbitrary-lapse linear normal equivariance;
- absence of mixed two-matter Poisson anomaly;
- and first nontrivial HDA curvature.

That is now the most informative next test.