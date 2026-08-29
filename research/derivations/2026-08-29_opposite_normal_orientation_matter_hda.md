# Opposite normal orientation and the matter scalar constraint

**Date:** 2026-08-29

This pass attacks the P0 matter-coupled scalar constraint at the simplest nontrivial level. The aim is to separate three logically distinct signs:

1. the sign of the **normal generator** seen by the antichrone sector;
2. the sign of the **metric readout Jacobian** that gives opposite gravitational response;
3. any sign of a kinetic term.

Only (1) and (2) are needed classically here. No wrong-sign matter kinetic term is introduced.

## 1. Normal reversal is an exact HDA automorphism

For a standard minimally coupled matter sector on a spatial metric `q`, write

\[
H[N],\qquad D[v]
\]

for the scalar and spatial-diffeomorphism generators. They satisfy

\[
\{H[N],H[M]\}=D[\beta_q(N,M)],
\]

\[
\{D[v],H[N]\}=H[\mathcal L_vN],
\]

\[
\{D[v],D[w]\}=D[[v,w]],
\]

with

\[
\beta_q^i(N,M)=q^{ij}(N\partial_jM-M\partial_jN).
\]

Define the normal-orientation reversal

\[
\boxed{\mathcal T_n:\quad H[N]\mapsto-H[N],\qquad D[v]\mapsto D[v].}
\]

Then

\[
\{-H[N],-H[M]\}=D[\beta_q],
\]

\[
\{D[v],-H[N]\}=-H[\mathcal L_vN],
\]

and the `D-D` bracket is unchanged. Therefore `T_n` is an exact automorphism of the HDA for fixed `q`.

**Status:** `PROVED_HERE`.

This is the canonical expression of reversing the choice of unit normal while keeping the tangent basis fixed. It is not the invalid map `xi -> -xi` on all vector fields.

## 2. Two independent Klein-Gordon sectors: exact shared-metric skeleton

For each sector `sigma=+,-`, take

\[
H_\sigma[N]=\frac12\int d^3x\,N\left[
\frac{\pi_\sigma^2}{\sqrt q}
+\sqrt q\left(q^{ij}\partial_i\phi_\sigma\partial_j\phi_\sigma+m_\sigma^2\phi_\sigma^2\right)
\right],
\]

\[
D_\sigma[v]=\int d^3x\,v^i\pi_\sigma\partial_i\phi_\sigma.
\]

The matter sectors have vanishing mutual Poisson brackets. Define

\[
\boxed{
H_{rel}[N]=H_+[N]-H_-[N],
\qquad
D_{diag}[v]=D_+[v]+D_-[v].
}
\]

Then exactly,

\[
\boxed{
\{H_{rel}[N],H_{rel}[M]\}
=D_{diag}[\beta_q(N,M)],
}
\]

\[
\boxed{
\{D_{diag}[v],H_{rel}[N]\}
=H_{rel}[\mathcal L_vN],
}
\]

and

\[
\{D_{diag}[v],D_{diag}[w]\}=D_{diag}[[v,w]].
\]

**Status:** `PROVED_HERE`.

Thus a **difference of scalar matter constraints plus a sum of spatial constraints is first-class** when both sectors share the same metric. The minus sign does not spoil the HDA because it is a normal-orientation sign and appears twice in the `H-H` bracket.

## 3. Adding one ordinary GR parent does not spoil the shared-metric skeleton

Let `H_G,D_G` be the ordinary ADM gravity constraints for the same `q`. Consider

\[
H_0[N]=H_G[N]+H_+[N]-H_-[N],
\]

\[
D_0[v]=D_G[v]+D_+[v]+D_-[v].
\]

For the minimally coupled KG Hamiltonians above, the antisymmetrized mixed `H_G-H_sigma` term vanishes because `H_sigma` contains no gravitational momentum and its variation with respect to `q` contains the lapse algebraically; the mixed contribution is proportional to `NM` and cancels under `N <-> M`.

Hence

\[
\boxed{\{H_0[N],H_0[M]\}=D_0[\beta_q(N,M)]}
\]

with the usual `D-H` and `D-D` brackets.

**Status:** `PROVED_HERE` for the displayed KG system.

This is an explicit one-gravity, two-matter, one-scalar-constraint model with exactly two gravitational local DOF. It is only a **skeleton** because `g_+=g_-` here, so it does not yet give Janus opposite geodesic response.

## 4. Interpretation of the minus Hamiltonian sign

The folded parent-time generator of the minus sector is `-H_-`. This does not by itself say that the local matter kinetic energy is negative.

Let `tau_-` be the future time parameter intrinsic to the minus sheet and let parent folded time satisfy

\[
\tau_-=-t.
\]

Then

\[
\frac{dF}{dt}=-\frac{dF}{d\tau_-}.
\]

If own-time evolution is

\[
\frac{dF}{d\tau_-}=\{F,H_-\},
\]

then folded evolution is

\[
\boxed{\frac{dF}{dt}=\{F,-H_-\}.}
\]

So `-H_-` is the parent-time generator of a sector whose own-future Hamiltonian `H_-` is positive in the ordinary sense.

**Status:** `PROVED_HERE` as a reparametrization identity. It is not yet a nonlinear stability theorem.

## 5. Weak-field source sign appears directly in the scalar constraint

At a common weak-field background, the constraint

\[
H_G+H_+-H_-=0
\]

contains, to leading nonrelativistic order,

\[
\boxed{\rho_+-\rho_-}
\]

as the matter source.

Combined with an odd physical metric readout

\[
g_+=\eta+h+\cdots,
\qquad
g_-=\eta-h+\cdots,
\]

the Newtonian limit is

\[
\Delta\Phi=4\pi G(\rho_+-\rho_-),
\]

with test accelerations

\[
\mathbf a_+=-\nabla\Phi,
\qquad
\mathbf a_-=+\nabla\Phi.
\]

This yields like-like attraction and unlike repulsion.

**Status:** `PROVED_HERE` for the linear Newtonian reduction of this skeleton plus odd readout.

The two required signs have different geometric roles:

- **normal orientation** gives the relative source sign in the scalar generator;
- **fiber/readout reflection** gives the opposite metric response / geodesic force.

Neither requires a second negative-kinetic spin-2 field.

## 6. Important distinction from “gauge directions are even”

The statement

\[
Dg_-=+Dg_+
\]

on a pure gauge tangent of the **canonical state** does not force the sector lapse descriptors to have the same orientation.

A lapse is a coefficient of a normal deformation, not a tangent vector in reduced physical field space. With opposite chosen normals, the same parent spacetime deformation can have sector descriptors related at the background by

\[
\boxed{N_-=-N_+}
\]

while the two readouts still transform under the same parent Diff on their gauge orbits.

**Status:** `PROVED_HERE` as a distinction between field-space gauge tangent and hypersurface descriptor.

This removes an apparent sign contradiction in earlier formulations.

## 7. Nontrivial two-readout metrics: the frozen mismatch

Now let

\[
q_+=q_0+\epsilon r+O(\epsilon^2),
\qquad
q_-=q_0-\epsilon r+O(\epsilon^2).
\]

Then

\[
q_+^{ij}=q_0^{ij}-\epsilon r^{ij}+O(\epsilon^2),
\]

\[
q_-^{ij}=q_0^{ij}+\epsilon r^{ij}+O(\epsilon^2).
\]

If one keeps the descriptors frozen and simply uses

\[
H_{rel}=H_+[N]-H_-[N],
\]

the matter `H-H` bracket is

\[
\{H_{rel}[N],H_{rel}[M]\}
=D_+[\beta_+]+D_-[\beta_-],
\]

where

\[
\beta_\pm^i=q_\pm^{ij}(N\partial_jM-M\partial_jN).
\]

Let

\[
w_j=N\partial_jM-M\partial_jN,
\qquad
\beta_0^i=q_0^{ij}w_j.
\]

Then

\[
\boxed{
\{H_{rel}[N],H_{rel}[M]\}
=D_{diag}[\beta_0]
+\epsilon(D_--D_+)[r^{ij}w_j]
+O(\epsilon^2).
}
\]

The extra term is physical because the two matter sectors are independent; it cannot in general be rewritten as a single diagonal spatial constraint.

**Status:** `PROVED_HERE`.

Therefore:

\[
\boxed{\text{opposite normal orientation alone is insufficient when }q_+\neq q_-.}
\]

This is a clean no-go against the frozen-descriptor completion, not against the geometric pull-over architecture.

## 8. Exact form of the required descriptor reaction

Write the normal descriptor map in sector `sigma` at first order as

\[
\Phi_\sigma(N,0)
=\big(s_\sigma N,\,b_\sigma[N;z]\big),
\qquad
s_+=+1,\quad s_-=-1,
\]

with `b_sigma=O(epsilon)` and vanishing background shift.

The shift generated by the sector HDA from two normal deformations is

\[
q_\sigma^{-1}w
+\Big(
R_Nb_\sigma[M]-R_Mb_\sigma[N]
\Big)
+O(\epsilon^2).
\]

A single parent shift `beta_0=q_0^{-1}w` requires

\[
\boxed{
R_Nb_\sigma[M]-R_Mb_\sigma[N]
=s_\sigma\,r^{ij}w_j+O(\epsilon^2).
}
\]

Thus the needed frame reaction is automatically **odd between the two readouts**.

**Status:** `PROVED_HERE`.

This is precisely the local first-order content of the previously derived Lie-algebroid morphism condition

\[
\Phi_\sigma([u,v]_P)
=[\Phi_\sigma u,\Phi_\sigma v]_\sigma
+(R_u\Phi_\sigma)v-(R_v\Phi_\sigma)u.
\]

The existing York/TT benchmark (`BJ-C088`--`BJ-C092`) supplies an explicit gravitational clock realization of this reaction at the first nontrivial order. Hence the matter `H-H` structure-function mismatch is not a new obstruction once the geometric pull-over is included.

## 9. What is solved and what is not

This pass establishes three things.

### A. Sign compatibility: PASS

There is no algebraic HDA obstruction to the Janus source difference itself. The normal-reversed matter scalar generator

\[
H_+-H_-
\]

is compatible with a diagonal spatial Diff generator.

### B. Two-readout frozen descriptors: FAIL

As soon as `q_+ != q_-`, the frozen prescription leaves

\[
(D_--D_+)[r^\sharp w]
\]

and fails.

### C. Geometric pull-over: PASS at the previously tested first nontrivial order

The state-dependent descriptor reaction required to cancel that residue is exactly the one already forced by the HDA morphism and realized in the York benchmark.

The remaining P0 obstruction is therefore **not the source sign and not the frozen HDA structure function**. It is the Hamiltonian/symplectic integrability of the genuinely phase-space-dependent physical readout:

\[
\boxed{
\Omega_{mix},\quad H_{mix},\quad
\delta\big(\iota_{X_N^{diag}}\Omega_{BJ}\big)=0\;?
}
\]

## 10. Next calculation

Use two compact-support KG sectors and a first-order readout whose frame part is the York pull-over. Include the lowest `K`-dependent physical term required by the 2PM common reconstruction. Then compute the one-form

\[
\alpha_N=\iota_{X_N^{diag}}\Omega_{BJ}
\]

through the first order where a matter stress, the state-dependent descriptor, and `Omega_mix` coexist.

A nonzero compact-support two-form

\[
\delta\alpha_N
\]

after the descriptor reaction is the decisive no-go. If it vanishes, integrate `alpha_N` to obtain the first explicit `H_BJ[N]` beyond the shared-metric skeleton.