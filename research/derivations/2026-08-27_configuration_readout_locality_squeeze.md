# Configuration-readout locality squeeze: HDA vs radiative 2PM

Date: 2026-08-27

## 1. Purpose

Recent 1+1 proxy results suggest that genuine normal-velocity dependence in the **physical spatial metric readout** is dangerous for the scalar HDA. A natural escape is therefore to keep the spatial readouts configuration-only and place momentum dependence in their normal jets/extrinsic curvatures.

This note tests that escape directly in 3+1 ADM at the level of the scalar bracket.

The result is a locality squeeze: for a standard one-parent ADM/Holst kinetic sector with independent matter, generic scalar closure forces a configuration-only spatial readout to be a module map (hence pointwise/fiberwise, possibly over a deck diffeomorphism). But the already-proved hard 2PM radiative graph cannot be finite-jet local. Therefore a generic **instantaneous configuration-only radiative graph** is excluded under the combined assumptions.

## 2. Setup

Use one parent ADM gravitational phase space `(q_ij,pi^ij)` and a minus matter sector minimally coupled to a physical spatial metric readout

\[
Q_{ij}=F_{ij}[q],
\]

with no dependence on `pi` and no additional canonical pair.

The scalar generator is, in the configuration-only class,

\[
H[N]=H_G[N]+H_+[N;q,\psi_+]+H_-[N;Q[q],\psi_-].
\]

Because the readout has no velocity/momentum dependence, the matter terms do not alter the gravitational Legendre map or symplectic form.

Status: `PROVED_HERE` under the stated configuration-only assumptions.

Define the minus metric response density `tau_-` by

\[
\delta H_-[M]
=\langle M\tau_-,\delta Q\rangle
=\langle M\tau_-,DF_q[\delta q]\rangle.
\]

For the standard ADM gravitational scalar,

\[
\frac{\delta H_G[N]}{\delta\pi^{ij}}
=N\,V_{ij}(q,\pi),
\]

where the DeWitt kinetic map `pi -> V` is pointwise and invertible on symmetric tensors in 3 spatial dimensions.

Status: `KNOWN_THEOREM` for the ADM kinetic structure.

## 3. Exact GR-minus-matter cross residue

Since `H_-` is independent of the parent gravitational momentum,

\[
\{H_G[N],H_-[M]\}
=-\langle M\tau_-,DF_q[NV]\rangle
\]

up to the global Poisson-sign convention. Therefore the antisymmetrized cross term is

\[
\boxed{
\mathcal R_F[N,M]
=\langle\tau_-,\,N\,DF_q[MV]-M\,DF_q[NV]\rangle
}
\]

up to the same irrelevant overall sign.

Status: `PROVED_HERE`.

This is the covariant 3+1 version of the previously isolated `[P,N]` residue for nonlocal configuration readouts.

## 4. Physical-quotient necessity

A state-dependent descriptor correction can change the scalar bracket only by elements of the spatial Diff/Gauss ideal (previous descriptor-repair lemma). Hence, if `R_F` can be nonzero at a phase-space point where all spatial gauge constraints vanish, it is a physical anomaly and cannot be repaired by descriptor dressing alone.

Choose parent momentum data with

\[
D_j\pi^{ij}=0
\]

but arbitrary nonzero local `pi^{ij}` (for example a transverse radiative packet), so the gravitational spatial Diff constraint vanishes while `V_ij` remains freely variable on the physical tangent. Choose minus scalar-matter data with vanishing matter momentum but nonzero spatial gradients/potential, so its momentum constraint vanishes while its metric stress `tau_-` is nonzero.

Therefore closure modulo the gauge ideal for arbitrary such independent data requires the tensor inside the pairing to vanish on the stress-detected subspace:

\[
\boxed{
N\,DF_q[MV]-M\,DF_q[NV]=0.
}
\]

Status: `PROVED_HERE` as a necessary condition on the stress-detected physical subspace.

If the admissible matter class separates symmetric metric variations (or if one demands closure for generic minimally coupled matter, not only one special stress family), the condition holds as a tensor identity.

## 5. Module-linearity theorem

Take `M=1` on the support of the test configuration. The necessary condition becomes

\[
\boxed{DF_q[NV]=N\,DF_q[V]}
\]

for arbitrary lapse `N` and arbitrary physical symmetric tensor `V` in the image of the DeWitt kinetic map. Since that map is pointwise invertible, `V` can be chosen arbitrarily.

Thus

\[
\boxed{DF_q[fX]=f\,DF_q[X]}
\]

for all smooth functions `f` and symmetric tensor variations `X`.

Status: `PROVED_HERE` under the stress-separation assumption above.

A `C^infinity(M)`-linear map between spaces of smooth sections is induced by a smooth bundle map; it is a differential operator of order zero.

Status: `KNOWN_THEOREM` (module-homomorphism/bundle-map correspondence; equivalently the order-zero case of the locality theorems for section maps).

Therefore `DF_q` cannot contain genuine spatial derivatives, inverse elliptic operators, or extended spatial kernels.

Integrating the differential along a path `q_t=q_0+t(q-q_0)` shows that a smooth `F` whose differential is order-zero at every point is itself pointwise in `q` (up to fixed/background/fiber data):

\[
\boxed{F[q](x)=\mathfrak F_x(q(x))}
\]

locally on configuration space.

Status: `PROVED_HERE`.

## 6. Twisted/deck version

If the two sheets are related by a fixed base diffeomorphism/deck map `tau`, the appropriate condition is semilinearity rather than ordinary module-linearity:

\[
\boxed{DF_q[fX]=(\tau^*f)\,DF_q[X].}
\]

A semilinear section map of this type is a bundle map **covering `tau`**. After composing with the inverse pullback, it reduces to an ordinary `C^infinity`-linear bundle map.

Status: `KNOWN_THEOREM` / immediate reduction to the module-homomorphism theorem.

Thus the HDA does not exclude a local deck/fiber readout. It excludes a genuinely spatially extended configuration kernel unless additional non-gauge canonical structure participates in the scalar generator.

## 7. Two configuration readouts from one parent configuration

Suppose more generally

\[
q_+=E_+[Q],\qquad q_-=E_-[Q]
\]

are both order-zero configuration readouts of one parent configuration `Q`. On the physical radiative tangent, the Janus linear branch requires `DE_+` to be nonsingular (it carries the single graviton). By the local inverse-function theorem on that block, one can eliminate `Q` locally and write

\[
q_-=F[q_+]
\]

with `F` again order-zero (or order-zero over the deck).

Status: `PROVED_HERE` locally on the nonsingular physical tangent.

So introducing a neutral parent configuration does not evade the locality conclusion if both physical spatial metrics are instantaneous configuration-only bundle maps.

## 8. Collision with the hard radiative 2PM result

The project already has:

- `BJ-C058 — PROVED_HERE`: no bilinear finite-jet local operator `F_2` can reconstruct the generic forced common TT response; otherwise the nonzero complex Einstein cubic vertex would be annihilated.
- `BJ-C059 — PROVED_HERE`: on real nonresonant modes the formal common TT graph exists as `F_2^TT=-S_2^TT/D` and is pseudodifferential/nonlocal on a Cauchy slice.

An order-zero instantaneous relation `q_-=F[q_+]` has a quadratic Taylor coefficient `F_2` that is a fortiori finite-jet local. Hence it cannot supply the generic hard common TT graph required to remove the second homogeneous radiative pair while following Einstein nonlinear dynamics.

Therefore, under the combined assumptions,

\[
\boxed{
\text{HDA-compatible configuration-only instantaneous locality}
\quad\cap\quad
\text{generic Einstein hard-2PM invariant graph}
=\varnothing.
}
\]

Status: `PROVED_HERE` by combining the current locality theorem with BJ-C058/BJ-C059, within their common assumptions.

## 9. Instantaneous configuration-graph no-go

Under the assumptions:

1. one standard GR/ADM/Holst gravitational kinetic phase space;
2. two independent minimally coupled matter sectors;
3. physical spatial metric readouts depend only on the instantaneous parent configuration (no parent momentum/normal velocity);
4. no extra first-class reference field or nonstandard scalar constraint contribution;
5. scalar closure is required modulo only the existing spatial Diff/Gauss constraints;
6. the nonlinear hard radiative sector is Einstein and the second sheet carries no independent homogeneous TT pair;
7. the two readouts are smooth and instantaneous on the same oriented Cauchy data (possibly local over a fixed deck map);

there is no generic completion in which both spatial physical metrics are configuration-only instantaneous readouts.

Status: `REFUTED` for this completion class.

## 10. What survives

The no-go does **not** refute the full one-phase-space/two-readout program. It forces at least one assumption to change. Remaining escapes include:

- use momentum/normal-jet dependence in a way outside the 1+1 velocity-readout no-go class, with the full Cartan/Holst constraint algebra modified consistently;
- put momentum dependence only in `K_±` but define the second spatial metric through history/boundary data rather than an instantaneous graph;
- use an additional reference/clock structure whose first-class contribution participates nontrivially in `H,D`;
- formulate the two-sheet relation at the spacetime/solution level (including opposite time orientation) rather than as a same-time configuration graph;
- modify the standard parent HDA/kinetic principal structure;
- use an in-in/time-symmetric or boundary-value variational framework if genuine temporal nonlocality is unavoidable.

## 11. Strategic consequence

The surviving architecture is narrower than the previous statement "configuration-only but spatially nonlocal/fiber readout for `q_-`". In the ordinary additive ADM/Holst parent, **genuine spatial nonlocality in a configuration-only physical metric readout is itself generically incompatible with scalar closure for independent matter**.

The preferred remaining geometric possibility is therefore not an arbitrary elliptic `q_-[q]`, but a local bundle/deck/fiber reconstruction for the kinematic readout together with a non-instantaneous/normal-jet/boundary mechanism for the forced radiative common sector.

This is a major tension and should be treated as a new central no-go, not hidden by descriptor freedom.
