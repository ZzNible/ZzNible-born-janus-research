# Ultralocal Cauchy-readout no-go — 2026-08-27

## Question

Can the second physical spatial metric be an ultralocal algebraic phase-space readout

\[
Q_{ij}(x)=F_{ij}(q(x),\pi(x))
\]

of a single ADM/Holst gravitational phase space while transforming as the spatial metric of a genuine second spacetime readout under the same parent hypersurface-deformation algebra?

## Assumptions

1. The parent gravitational scalar constraint has the standard local ADM/GR principal part.
2. `Q_ij=F_ij(q,pi)` is ultralocal/algebraic in the canonical fields: no spatial derivatives, inverse elliptic operators or boundary functionals.
3. The minus descriptor pull-over is the geometric change of normal/frame: the decomposition of the same spacetime vector in the two frames is pointwise in the lapse/shift and therefore contains no spatial derivatives of the lapse.
4. `Q_ij` is required to have the first-normal-jet transformation law of a spatial metric:

\[
\delta_N Q_{ij}=2N_-K^-_{ij}+\mathcal L_{\beta_-}Q_{ij},
\]

where `K^-` is a phase-space readout independent of the arbitrary lapse descriptor.
5. Lapse `N(x)` is arbitrary.

## ADM principal symbol

For the standard ADM scalar constraint,

\[
\delta_N q_{ij}=\{q_{ij},H_G[N]\}
\]

contains no spatial derivatives of `N`, while

\[
\delta_N\pi^{kl}\big|_{\partial^2N}
=\frac{\sqrt q}{2\kappa}
\left(D^kD^lN-q^{kl}D^2N\right)
\]

up to the overall convention for the ADM momentum/extrinsic-curvature sign.

Hence

\[
\delta_NQ_{ij}\big|_{\partial^2N}
=\frac{\partial F_{ij}}{\partial\pi^{kl}}
\frac{\sqrt q}{2\kappa}
\left(D^kD^lN-q^{kl}D^2N\right).
\]

The geometric RHS `2N_-K^-+L_{beta_-}Q` has no Hessian of `N` when the frame pull-over is pointwise in the descriptor. Therefore, for every symmetric Hessian `H_kl`,

\[
\frac{\partial F_{ij}}{\partial\pi^{kl}}
\left(H^{kl}-q^{kl}H\right)=0.
\]

In three spatial dimensions the trace-reversal map

\[
\mathcal T(H)^{kl}=H^{kl}-q^{kl}H
\]

is invertible: `tr T(H)=-2H`, so

\[
H^{kl}=\mathcal T(H)^{kl}
-\frac12q^{kl}\operatorname{tr}\mathcal T(H).
\]

Consequently

\[
\boxed{\partial F_{ij}/\partial\pi^{kl}=0.}
\]

Thus an ultralocal spatial metric readout satisfying the geometric first-normal transformation law cannot depend on the ADM momentum/extrinsic curvature under the assumptions above.

Status: `PROVED_HERE`.

## Combination with the earlier metric-only naturality no-go

The result reduces the ultralocal readout to `Q=F(q)`. If no additional local tensor structure is available, pointwise Diff naturality/isotropy forces `Q=c q`; matching the same background fixes `c=1` for positive spatial metrics. Its tangent is therefore `+I`, not the Janus physical odd tangent required in the IR.

Hence:

\[
\boxed{
\text{standard one-GR parent}
+\text{ultralocal algebraic }Q(q,\pi)
+\text{pointwise geometric pull-over}
\not\Rightarrow\text{Janus odd metric readout}.
}
\]

Status: `PROVED_HERE` under the stated assumptions.

## Why FLRW misses this obstruction

In homogeneous minisuperspace, `N=N(t)`, so

\[
D_iD_jN=0.
\]

The principal-symbol obstruction vanishes identically. Therefore a momentum-looking realization of the second scale factor in FLRW does not imply that a local momentum-dependent metric readout exists in the inhomogeneous 4D theory.

Status: `PROVED_HERE`.

## Escape routes not excluded

The no-go does **not** exclude:

1. spatially differential/elliptic or pseudodifferential readouts;
2. boundary/soft/global data;
3. a local extended parent with nondynamical auxiliary readout/coframe variables constrained by spatial differential second-class equations, whose reduced solution is nonlocal in the Holst state;
4. a derivative-dependent descriptor map, although this would no longer be the simple pointwise normal/frame pull-over and must be justified geometrically;
5. solution-level/history-level reconstruction;
6. modifying the standard GR/Holst kinetic principal symbol (disfavoured strategically unless forced).

The preferred escape is currently (3): preserve one Holst kinetic pair and locality of the extended action, but let the second readout be an auxiliary geometric field fixed by differential second-class constraints. After reduction it becomes a nonlocal functional of the single parent phase space and carries no independent homogeneous TT pair.

## Methodological consequence

The proposed next test based solely on calculating a coefficient in `DK_-` was underdetermined unless the full scalar constraint/readout extension was already specified. The first-normal covariance test above is stronger: it eliminates the entire ultralocal momentum-dependent class before a detailed 2PM coefficient calculation.

The central question should now be reformulated as:

> Can a local extended Cartan/Holst parent with one kinetic tetrad/connection pair and differential second-class readout constraints produce two Cauchy readouts `(q_±,K_±)` while preserving one first-class HDA after Dirac reduction?
