# Field-space connection as the missing fiber twist, and the curvature obstruction to a global product involution

Date: 2026-08-27

## 1. Purpose

The local finite-jet Cartan/Holst pass proved that the required Janus infrared tangent cannot come from a local analytic finite-derivative second metric built only from one tetrad/connection. The surviving readout must be nonlocal, relational or boundary-defined.

This note identifies an existing mathematical structure that realizes exactly the **operator-valued gauge/physical grading** already required by the project:

\[
\boxed{\Gamma=+1\text{ on gauge directions},\qquad \Gamma=-1\text{ on physical/horizontal directions}.}
\]

The structure is a functional/field-space connection of Singer-DeWitt / Vilkovisky-DeWitt type, or its canonical Faddeev-Popov analogue.

The result is promising but also reveals a new obstruction: a generic curved field-space connection gives an **almost-product** grading, not an integrable global product structure. A simple path-independent finite reflection exists only when the relevant horizontal distribution is integrable; nonzero field-space curvature obstructs that.

Thus the field-space connection is a strong candidate for the missing Born-Janus fiber twist, but the nonlinear two-readout map must generically carry path/holonomy/boundary information rather than be a simple pointwise conjugation.

## 2. External primary structure

Primary reference used here:

Henrique Gomes and Aldo Riello,
*The Observer's Ghost: a field-space connection-form and its application to gauge theories and general relativity*,
JHEP 05 (2017) 017, arXiv:1608.08226.

They define a functional connection `varpi` on field space satisfying, for a vertical/fundamental gauge vector `X#`,

\[
\boxed{\varpi(X^\#)=X,}
\]

and an equivariance law under field-space gauge transformations. The horizontal distribution is

\[
\boxed{H=\ker\varpi.}
\]

They also define the functional curvature

\[
\boxed{\mathfrak F=\delta\varpi+\frac12[\varpi,\varpi],}
\]

with the fundamental identity that the vertical component of the bracket of horizontal vector fields is controlled by `mathfrak F`.

Status: `KNOWN_THEOREM` / primary external source.

The more metric-based Vilkovisky-DeWitt/Singer-DeWitt construction uses a field-space metric and the inverse metric on gauge orbits to define vertical/horizontal projectors. The inverse orbit operator is a Green/Faddeev-Popov type inverse and is therefore generically spatially/functionally nonlocal.

Status: `KNOWN_THEOREM`.

## 3. Abstract gauge/physical projector

Let `P` be a configuration or phase space carrying gauge generators

\[
R_z:\mathfrak g\to T_z\mathcal P,
\qquad
\xi\mapsto R_z(\xi).
\]

Assume a functional connection

\[
\varpi_z:T_z\mathcal P\to\mathfrak g
\]

satisfying

\[
\boxed{\varpi_z(R_z\xi)=\xi.}
\]

Define the vertical and horizontal projectors

\[
\boxed{P_V:=R\circ\varpi,}
\]

\[
\boxed{P_H:=I-P_V.}
\]

Then

\[
P_V^2=P_V,
\qquad
P_H^2=P_H,
\qquad
P_VP_H=P_HP_V=0.
\]

Status: `PROVED_HERE` from `varpi R=I`.

Now define

\[
\boxed{\Gamma:=P_V-P_H=2P_V-I=I-2P_H.}
\]

Then

\[
\boxed{\Gamma^2=I.}
\]

Status: `PROVED_HERE`.

For a pure gauge tangent,

\[
\delta z=R\xi,
\]

one has

\[
\boxed{\Gamma(R\xi)=+R\xi.}
\]

For a horizontal/physical tangent,

\[
\varpi(\delta z_H)=0,
\]

one has

\[
\boxed{\Gamma(\delta z_H)=-\delta z_H.}
\]

Status: `PROVED_HERE`.

This is exactly the operator-valued grading previously required by the one-Diff Born-Janus architecture.

## 4. Identification with the project's linear grading

Earlier the project proved that a scalar fiber character `chi I` is impossible because the one parent Diff requires the same sign on gauge tangents while the physical Janus tangent requires the opposite sign.

The minimal abstract solution was

\[
\Gamma_1=I-2P_{odd}.
\]

The field-space construction supplies a geometrically canonical interpretation:

\[
\boxed{P_{odd}=P_H,}
\]

so that

\[
\boxed{\Gamma_1=I-2P_H=2P_V-I.}
\]

Status: `PROVED_HERE` as an identification of the previously abstract projector with a gauge-horizontal projector.

This does **not** mean every horizontal direction must be Janus-odd in the final nonlinear theory; it gives the minimal tangent structure in a chart where all non-gauge gravitational directions are reflected. Further splitting of the horizontal sector may be required by soft/BMS grading.

Status: `PROVED_HERE` as a scope limitation.

## 5. Canonical Faddeev-Popov realization

The same structure can be written directly on a constrained phase space.

Let first-class constraints be `C_alpha` with Hamiltonian gauge vectors

\[
X_\alpha:=X_{C_\alpha}.
\]

Choose local gauge-fixing functions/clocks `chi^alpha` with invertible Faddeev-Popov matrix

\[
\boxed{M^\alpha{}_{\beta}:=d\chi^\alpha(X_\beta)=\{\chi^\alpha,C_\beta\}.}
\]

Define

\[
\boxed{
\varpi(\delta z)^\beta
=(M^{-1})^\beta{}_{\alpha}\,d\chi^\alpha(\delta z).
}
\]

Then

\[
\varpi(X_\gamma)^\beta
=(M^{-1})^\beta{}_{\alpha}M^\alpha{}_{\gamma}
=\delta^\beta{}_\gamma.
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
P_V\delta z
=X_\beta(M^{-1})^\beta{}_{\alpha}\,d\chi^\alpha(\delta z)
}
\]

is a genuine pointwise tangent projector wherever `M` is invertible.

Status: `PROVED_HERE`.

Because `M^{-1}` is the inverse of a differential constraint/gauge-fixing operator in field theory, this projector is generically pseudodifferential/nonlocal on the spatial slice.

Status: `PROVED_HERE` structurally; the detailed kernel depends on the gauge choice.

## 6. York/spatial clocks are an explicit local-patch realization

The project already constructed nonzero-mode gravitational clocks of the form

\[
T=-\kappa\Delta^{-1}\pi,
\]

and spatial coordinates

\[
X_i=\Delta^{-1}\left(\partial^jh_{ij}-\frac12\partial_i h\right),
\]

with FP normalization such that on the gauge slice

\[
R_N\widetilde T=N,
\qquad
R_vX_i=v_i
\]

at the linear flat benchmark.

Status: prior `PROVED_HERE`.

In this normalized chart the FP matrix is the identity to leading order on the nonzero-mode gauge directions. Hence the canonical projector of Section 5 reduces precisely to

\[
P_V(\delta z)
=X_{H[d\widetilde T(\delta z)]}
+X_{D[dX(\delta z)]}
+\cdots,
\]

and `Gamma=2P_V-I` acts `+1` on the normal/spatial gauge tangent and `-1` on the complementary reduced tangent.

Status: `PROVED_HERE` at the linear nonzero-mode benchmark, modulo Gauss/Lorentz blocks in first-order variables.

Thus the York-clock route is not merely an ad hoc inverse Laplacian: it is the local Faddeev-Popov realization of a field-space connection.

Status: `PROVED_HERE` as a structural identification.

## 7. First-order tetrad/Lorentz extension

For Cartan/Holst variables, enlarge the gauge algebra to

\[
\mathfrak g=\mathrm{Diff}\ltimes\mathrm{SO}(1,3)_{loc}
\]

(or the canonical spatial Diff plus Gauss/Lorentz algebra after 3+1 split).

Let

\[
\mathcal R_z(\xi,\lambda)
\]

denote the combined infinitesimal gauge generator. A field-space metric on tetrad/connection variations yields an orbit operator

\[
\mathcal M=\mathcal R^\dagger\mathbb G\mathcal R,
\]

and, where invertible,

\[
\boxed{
P_V=\mathcal R\,\mathcal M^{-1}\mathcal R^\dagger\mathbb G.
}
\]

Status: `KNOWN_THEOREM` as the standard orthogonal gauge-orbit projector construction; its use here is a completion proposal.

Then

\[
\Gamma=2P_V-I
\]

is automatically `+` on Diff/Lorentz gauge directions and `-` on the chosen horizontal complement.

Status: `PROVED_HERE`.

This supplies a concrete candidate for the previously unspecified **fiber twist** without adding a second tetrad or second kinetic spin-2.

Existence of a globally regular gravitational `mathcal M^{-1}` is not assumed.

## 8. Equivariance

For an equivariant functional connection,

\[
A_{\varphi^*}^*\varpi
=\varphi_*\varpi\varphi_*^{-1}
\]

schematically, and therefore the vertical/horizontal projectors are transported covariantly under the gauge group.

Status: `KNOWN_THEOREM` / field-space connection geometry.

Consequently

\[
\boxed{
\Gamma_{\varphi\cdot z}(\varphi_*\delta z)
=\varphi_*\Gamma_z(\delta z).
}
\]

Status: `PROVED_HERE`.

This is exactly the tangent equivariance needed to avoid the old `xi -> -xi` Diff no-go.

## 9. New obstruction: `Gamma` is generically only an almost-product structure

Because

\[
\Gamma^2=I,
\]

`Gamma` defines an almost-product structure on the tangent bundle of field/phase space: its `+1` eigenspace is vertical and its `-1` eigenspace is horizontal.

Status: `KNOWN_THEOREM` / standard differential geometry terminology.

An almost-product structure is locally integrable to product coordinates only if both eigendistributions are involutive; equivalently its Nijenhuis tensor vanishes.

Status: `KNOWN_THEOREM`.

The vertical distribution is involutive because gauge orbits are generated by the gauge algebra.

Status: `KNOWN_THEOREM`.

For a principal/functional connection, however, the vertical component of the bracket of two horizontal vector fields is

\[
\boxed{
P_V[X_H,Y_H]
=-\mathfrak F(X_H,Y_H)^\#
}
\]

up to the standard sign convention for the connection curvature.

Status: `KNOWN_THEOREM`; explicitly exhibited in Gomes-Riello.

Therefore

\[
\boxed{
\mathfrak F\neq0
\Longrightarrow
H\text{ is not involutive}
\Longrightarrow
\Gamma\text{ is not an integrable product structure}.
}
\]

Status: `PROVED_HERE` from Frobenius plus the curvature identity.

## 10. Consequence for a finite Janus reflection

At a single tangent space, `Gamma` does exactly what Born-Janus needs.

But if `mathfrak F != 0`, one cannot choose local field-space coordinates over an open region in which

\[
\Gamma=\mathrm{diag}(+I_{gauge},-I_{phys})
\]

is a constant product reflection and the horizontal physical coordinates are path-independent.

Status: `PROVED_HERE` under `mathfrak F !=0`.

Thus the completion class

> globally/path-independently integrate the operator grading into a simple finite product involution with no holonomy/path data

is

\[
\boxed{\texttt{REFUTED}}
\]

whenever the relevant field-space connection has nonzero curvature.

This is **not** a no-go for the one-parent/two-readout architecture itself.

## 11. Path-ordered/holonomy readout as the surviving nonlinear form

A curved connection still allows horizontal transport along a chosen path `gamma` in field space. The result depends on the path through the holonomy of `varpi`.

Status: `KNOWN_THEOREM`.

Therefore a natural nonlinear candidate is no longer a pointwise map

\[
g_-=F[g_+]
\]

but a reconstruction using field-space parallel transport from a chosen midpoint/reference/boundary datum:

\[
\boxed{
\widehat g_\pm[z]
=\operatorname{PT}_{\gamma_z}^{\varpi}
\Big(\exp_{\bar g}(\pm X_H[z]+\text{forced common corrections})\Big)
}
\]

schematically.

Status: `CONJECTURE`.

The connection/holonomy supplies precisely the type of nonlocal relational fiber data that the local Cartan IR no-go showed to be necessary.

## 12. Relation to dynamic soldering / exponential midpoint

The previous local language

\[
g_\pm=g_0\exp(\pm X)
\]

can now be refined:

- `X` should be horizontal with respect to a functional connection;
- the common/gauge embedding is carried by vertical transport;
- if the horizontal connection is curved, the nonlinear reconstruction must include connection-dependent parallel transport/holonomy.

Status: `CONJECTURE` as the nonlinear Born-Janus identification.

At tangent level, the relation is exact:

\[
\delta g_-
=+\delta g_V-\delta g_H,
\qquad
\delta g_+
=+\delta g_V+\delta g_H.
\]

Status: `PROVED_HERE`.

This is the cleanest geometric formulation obtained so far of "same gauge tangent, opposite physical tangent".

## 13. Field-space curvature naturally predicts reaction/common terms

Because horizontal directions fail to commute when `mathfrak F !=0`, successive physical displacements generate a vertical/gauge displacement.

Status: `KNOWN_THEOREM`.

Hence even if the first-order physical tangent is purely odd, second-order composition generically produces an even/common vertical correction controlled by the connection curvature.

Status: `PROVED_HERE` qualitatively from the bracket/holonomy expansion; the exact identification with the project's computed 2PM common metric is `CONJECTURE`.

This provides a geometric mechanism for why

\[
1PM\;\text{odd}
\quad\not\Rightarrow\quad
2PM\;\text{odd},
\]

without introducing a second graviton.

## 14. Relation to the symplectic correction

Gomes-Riello show that horizontal/covariant presymplectic structures acquire terms involving the functional connection and, generically, its curvature.

Status: `KNOWN_THEOREM`.

The Born-Janus project independently found that momentum-dependent/readout dressings force

\[
\Omega_{mix}
\]

and corresponding Hamiltonian cross terms.

The statement

\[
\boxed{\Omega_{mix}\text{ is exactly the Gomes-Riello field-space curvature term}}
\]

is **not proved**.

Status: `CONJECTURE`.

But the structural match is strong enough to define a precise next calculation: derive `Theta_mix` using horizontal variations `delta_H` for the two readouts and compare term by term with the Legendre-derived `Theta_mix`.

## 15. Important circularity for the scalar constraint

There is one major limitation.

For spatial Diff and Lorentz/Gauss, the functional connection can be constructed from already known gauge generators.

For the **normal/refoliation** direction in the desired Born-Janus parent, the canonical projector requires the very scalar constraint `C_BJ` that we are trying to construct:

\[
M^0{}_0
=\{\chi^0,C_{BJ}\}.
\]

Status: `PROVED_HERE`.

Therefore the full HDA functional connection does **not** solve OQ-001 by itself. It turns it into a self-consistency/fixed-point problem.

## 16. Fixed-point formulation of the classical completion

Define schematically the map

\[
\boxed{
C
\longmapsto
\varpi[C]
\longmapsto
\Gamma[C]
\longmapsto
(g_+[C],g_-[C])
\longmapsto
\Theta_{mix}[C]
\longmapsto
C'[C].
}
\]

A full one-parent completion is a fixed point

\[
\boxed{C'[C_*]=C_*.}
\]

Status: `PROVED_HERE` as a reformulation of the mutual dependence.

Perturbatively,

\[
C=C_0+\epsilon C_1+\epsilon^2C_2+\cdots,
\]

and

\[
M^{-1}
=M_0^{-1}
-\epsilon M_0^{-1}M_1M_0^{-1}
+O(\epsilon^2).
\]

Status: `PROVED_HERE`.

Thus the field-space connection and fiber grading can be reconstructed recursively once the correction to the scalar generator is known at the preceding order.

This removes part of the apparent circularity and gives a concrete perturbative program.

## 17. What has been achieved

The following are now separated sharply.

### Tangent kinematics

A functional connection gives an explicit, equivariant, nonlocal operator

\[
\boxed{\Gamma=2P_V-I}
\]

with exactly the required one-Diff Janus grading.

Status: `PROVED_HERE`.

### Nonlinear finite integration

If the functional connection is curved, the grading is not an integrable product structure; a simple global/path-independent finite reflection is unavailable.

Status: `PROVED_HERE` conditional on nonzero curvature.

### Surviving nonlinear completion

Use connection-dependent parallel transport/holonomy and a midpoint/boundary datum to reconstruct the two physical readouts from one parent state.

Status: `CONJECTURE`.

### Dynamics

The scalar constraint remains unsolved and must satisfy the fixed-point consistency of Section 16.

Status: `CONJECTURE` / open.

## 18. Immediate next calculation

Instead of choosing an arbitrary pseudodifferential `Q_±`, the next scalar pass should use the **FP/field-space projector itself**:

1. choose the linear York + spatial gauge clocks already validated;
2. construct `P_V^(0)`, `P_H^(0)`, `Gamma_0=2P_V^(0)-I` explicitly;
3. derive the first field-dependent correction `delta Gamma` from

\[
\delta M^{-1}=-M^{-1}(\delta M)M^{-1};
\]

4. construct the quadratic readout forced by parallel transport with this connection;
5. derive its matter-induced `Theta_mix`;
6. compare the resulting normal-generator correction with the Legendre/moment-map term already found;
7. evaluate the first physical residue in the scalar-scalar bracket.

This is now a more constrained and geometrically motivated version of the previous `delta alpha_N` program.
