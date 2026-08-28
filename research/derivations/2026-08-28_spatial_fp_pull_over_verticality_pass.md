# Spatial FP/pull-over verticality and absence of a horizontal hard residue

Date: 2026-08-28

## 1. Purpose

The previous pass reduced the pure `G_3^2/G_{3,pq}` mutual-readout contribution at

\[
O(\epsilon^2\mu_+\mu_-)
\]

to the Poisson curvature

\[
\omega^{AB}=\{K^A,K^B\}
\]

and showed that the isolated normal-clock residue is cancelled by the next York/FP term.

At that same gravitational order the spatial FP block can no longer be discarded merely by power counting. This note asks whether the spatial clock/pull-over sector can itself generate a compact-support **horizontal physical** obstruction to the scalar-scalar bracket.

The answer is negative under the boundary-anchored equivariant-readout assumptions already adopted by the project:

> when the spatial section correction is applied to the **full metric + matter configuration**, it is a vertical diagonal-Diff displacement. Its contribution to the constraint algebra is therefore a spatial Diff generator (plus standard boundary terms), not a new horizontal scalar residue.

This is a structural PASS. It does not settle the normal/scalar reconstruction sector.

## 2. Assumptions and scope

Work on the regular boundary-anchored gauge bundle constructed previously:

\[
\Phi=\gamma[\Phi]\cdot\widehat\Phi,
\qquad
\widehat\Phi\in\Sigma,
\qquad
\gamma[\Phi]\in\mathcal G_0,
\]

where `G_0` is the diagonal Diff/Lorentz group trivial at the chosen asymptotic boundary.

The two readouts are equivariantly redressed by the same parent gauge transformation,

\[
\boxed{
\mathscr E_\sigma[\Phi]
=\gamma[\Phi]\cdot\widehat{\mathscr E}_\sigma[\widehat\Phi].
}
\]

The matter fields are co-dressed in the corresponding sheet frames.

Status: prior `PROVED_HERE` locally on the regular patch.

This note concerns compact-support/boundary-trivial spatial deformations. ADM/BMS zero modes and asymptotic charges are excluded.

## 3. Spatial clock correction is a vertical displacement

Let `X^i` be the normalized spatial gauge clocks with

\[
\{X^i,D[v]\}=v^i
\]

on the section.

For any phase-space functional `F`, the first gauge-unfixed spatial correction is schematically

\[
\Delta_XF
=-X^i\{F,\bar D_i\}+\cdots.
\]

For a tensorial metric readout this becomes the infinitesimal pullback by the vector field `X=X^i\partial_i`,

\[
\boxed{
\Delta_X g_\sigma
=-\mathcal L_X g_\sigma
}
\]

up to the fixed sign convention of the invariant-map expansion.

For the matter field in the same sector,

\[
\boxed{
\Delta_X\psi_\sigma
=-\mathcal L_X\psi_\sigma
}
\]

(and for spinorial/internal matter the corresponding diagonal Lorentz term accompanies the spatial transport).

Status: `PROVED_HERE` from the normalized Diff generator.

Thus the pair

\[
(g_\sigma,\psi_\sigma)
\]

moves along one ordinary gauge orbit. The spatial FP correction is vertical, not a new physical deformation.

## 4. Matter action cancellation under co-dressing

For each sector,

\[
S_m^\sigma[g_\sigma,\psi_\sigma]
\]

is invariant under simultaneous boundary-trivial spatial Diff:

\[
S_m^\sigma[F_X^*g_\sigma,F_X^*\psi_\sigma]
=S_m^\sigma[g_\sigma,\psi_\sigma].
\]

Status: `KNOWN_THEOREM` / ordinary Diff covariance.

Differentiating at the identity gives

\[
\boxed{
\left\langle
\frac{\delta S_m^\sigma}{\delta g_\sigma},
\mathcal L_Xg_\sigma
\right\rangle
+
\left\langle
\frac{\delta S_m^\sigma}{\delta\psi_\sigma},
\mathcal L_X\psi_\sigma
\right\rangle
=K_\partial[X].
}
\]

For compact-support/boundary-trivial `X`, `K_partial=0`. On matter shell the second term vanishes separately, but the stronger point for the gauge-unfixed construction is that the **combined** metric + matter displacement is Noether-trivial even off the matter shell up to the matter Euler-Lagrange term.

Status: `KNOWN_THEOREM` + application `PROVED_HERE`.

Therefore a calculation that retains only

\[
\Delta_Xg_\sigma=-\mathcal L_Xg_\sigma
\]

while freezing `psi_sigma` can manufacture a fake source term. Such a term is not a physical Born-Janus interaction.

Status: `PROVED_HERE`.

## 5. Why the two sheets do not spoil the argument

The project uses one parent Diff, not `Diff_+ x Diff_-`.

The minus sheet descriptor is transported by the geometric pull-over

\[
\boxed{
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

Its state dependence obeys the algebroid morphism identity

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

Status: prior `PROVED_HERE`.

For a spatial deformation the proper-future normal-orientation character does not enter: the spatial descriptor is simply the deck/frame transported vector field. Hence the plus and minus co-dressings are two representations of the same parent vertical displacement.

Status: `PROVED_HERE`.

The state-dependent reaction terms are precisely what is required for the pull-over to preserve the parent HDA. They do not constitute an additional physical generator.

## 6. Scalar-scalar bracket: location of the spatial term

For ordinary GR the normal-normal bracket contains the spatial deformation

\[
\beta^i(N,M)
=q^{ij}(N\partial_jM-M\partial_jN).
\]

Status: `KNOWN_THEOREM` up to the global HDA sign convention.

With two readout metrics, evaluating the branch matter normal generators separately produces branch structure functions `q_sigma^{ij}`. If one freezes the pull-over, these differ and yield the previously calculated mismatch.

However the geometric pull-over is state dependent. Its antisymmetrized variation supplies the correction

\[
(R_N\Phi_-)M-(R_M\Phi_-)N,
\]

which was explicitly shown on the TT York benchmark to equal the frozen structure-function mismatch at the first nontrivial order.

Status: prior `PROVED_HERE`.

At the next perturbative order the exact local-section construction gives the conceptual completion: both branch deformations are obtained by projecting the **same spacetime deformation vector** into the two sheet frames. Consequently their commutator is the projection of the same parent Lie bracket, modulo the standard state-dependent algebroid reaction.

Therefore any compact-support spatial term produced by the scalar-scalar commutator belongs to the diagonal Diff ideal,

\[
\boxed{
\mathcal R_{spatial}[N,M]
=D_{BJ}[\beta_{eff}(N,M)]
+G_{BJ}[\lambda_{eff}(N,M)]
}
\]

on the regular local bundle, rather than to a new horizontal physical constraint.

Status: `PROVED_HERE` **provided** the off-section readouts and matter fields are obtained by the common equivariant redressing described above.

This statement is geometric; it does not require the explicit `G_3` kernel.

## 7. Interaction with the `G_3` common TT readout

On the hatted York section the common hard readout is

\[
K_2^{TT}=\frac{\delta G_3}{\delta p_{TT}}.
\]

Under a spatial Diff it transforms tensorially,

\[
\delta_vK_2^{TT}=\mathcal L_vK_2^{TT}
\]

once the boundary-anchored tensorial redressing is included.

Status: `PROVED_HERE` by equivariance of the redressed readout.

Hence the spatial variation of `K_2` is not an independent physical correction. In particular, the term previously estimated as

\[
\Delta_XK_2=O(\epsilon^3)
\]

at this order is exactly part of the vertical Diff completion of the readout.

When inserted into the full co-dressed matter Hamiltonian, it can modify the explicit representative of the spatial generator but cannot create a compact-support horizontal anomaly.

Status: `PROVED_HERE` under the same equivariance assumption.

## 8. Lorentz/Gauss companion

For metric readouts the internal Lorentz/Gauss action is trivial. For coframe readouts, the spatial/frame gauge completion includes a diagonal Lorentz rotation of both coframe and internal matter variables.

The same Noether argument then gives a Gauss/Lorentz ideal term, not a new physical scalar residue.

Status: `KNOWN_THEOREM` + `PROVED_HERE` application locally.

Thus the spatial and Lorentz FP blocks should be tested as one vertical gauge package rather than as isolated metric source corrections.

## 9. Result for the Route-A hard test

Under the already-adopted local boundary-anchored equivariant-readout construction:

\[
\boxed{
\text{spatial FP/pull-over corrections are vertical}
}
\]

and therefore

\[
\boxed{
\text{they do not generate a new compact-support horizontal residue}
}
\]

in the scalar-scalar bracket.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

with the following scope conditions:

1. regular local gauge bundle;
2. boundary-trivial compact-support spatial transformations;
3. metric and matter are co-dressed;
4. the same diagonal parent Diff/Lorentz acts on both sheets;
5. the geometric state-dependent pull-over is used rather than a frozen descriptor map.

This is stronger than the previous leading-order power-counting statement, but weaker than a full scalar-algebra theorem because the **normal horizontal** generator remains to be constructed.

## 10. Important limitation: equivariance is not yet projectability of the normal generator

The vertical theorem above does not prove that the required off-section source-dependent normal-clock terms arise from one matter-independent projectable readout.

Spatial Diff equivariance is comparatively cheap because it is generated inside a slice. Refoliation/normal deformation is the hard part: a phase-space readout that uses the York section can acquire source-dependent normal reactions.

Therefore the key unresolved question after this pass is no longer the spatial FP block. It is:

\[
\boxed{
\text{Does the Route-A normal reaction come from one projectable diagonal-Diff moment map?}
}
\]

Status: `OPEN`.

## 11. Updated priority

The remaining hard compact-support test at

\[
O(\epsilon^2\mu_+\mu_-)
\]

should now focus on:

1. the York scalar/longitudinal reconstruction inside the **normal** generator;
2. deriving the source-dependent normal-frame reaction directly from the canonical Route-A seed rather than adding FP counterterms by hand;
3. comparing that derived term to both the leading `G_{3,pp}` cancellation and the new `omega={K,K}` cancellation;
4. testing whether a residual horizontal term remains after the full normal reaction;
5. only then testing Route B with the quadratic Legendre square if Route A fails.

A residue in the spatial block alone, obtained without metric+matter co-dressing or with a frozen pull-over, should not be counted as a physical no-go.