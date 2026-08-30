# Holst first-order parent, constraint-surface reflection, and the true normal-equivariance defect

**Date:** 2026-08-30

This pass returns to the bulk P0 problem after the finite Poincare/JSG boundary block survived the first nonlinear radiative/memory-sensitive tests.

The aim is to sharpen the scalar-constraint problem rather than merely restate it.

The main conclusions are:

1. In a genuine first-order Holst/Cartan canonical description, a readout that depends on extrinsic curvature `K` need not deform the fundamental gravitational symplectic form at all: `K` is algebraic in the canonical connection. The `Omega_mix` found in second-order ADM variables is the image of eliminating/reparametrizing the connection, not automatically a new fundamental 2-form.
2. The common even 2PM correction has a general geometric origin: it is the second-order correction required to stay on a curved constraint surface when the first-order physical tangent is reflected. This follows from Taylor expansion of the constraints and is independent of the detailed Janus ansatz.
3. At a regular compact-support point, a local one-Diff reflection with gauge-even and physical anti-symplectic tangent can always be constructed on the reduced constraint surface and lifted back with a local gauge connection. This is an **existence theorem only**, not a predictive Janus law.
4. Once Gauss/spatial-Diff equivariance is built in, the remaining scalar problem is one precise condition: **normal/refoliation equivariance of the physical readout**. In first-order variables the decisive obstruction can be written directly as a geometric equivariance defect, without introducing an independent `Omega_mix` obstruction.
5. If the two readouts obey an exact sheet-exchange identity, differentiation of that identity automatically transports the chain-rule matter source between the two sectors. At the linear hard benchmark this reproduces the compatibility of anti-symplectic phase grading with the `T_+ - T_-` source.

The pass therefore does not yet produce the unique nonlinear Janus readout. It does, however, remove one layer of the scalar problem and isolates the next genuinely falsifiable equation.

All statuses use the project vocabulary.

---

## 1. One Holst kinetic pair

Take the parent gravitational action in first-order form

\[
\boxed{
S_H[e,\omega]
=\frac1{4\kappa}\int
\left(\epsilon_{IJKL}+\frac2\gamma\eta_{I[K}\eta_{L]J}\right)
 e^I\wedge e^J\wedge F^{KL}[\omega].
}
\]

**Status:** `KNOWN_THEOREM`.

After the standard canonical reduction/time gauge, use

\[
\boxed{
A_a^i=\Gamma_a^i(E)+\gamma K_a^i
}
\]

and the densitized triad `E^a_i`, with

\[
\boxed{
\Omega_H
=\frac1{\kappa\gamma}
\int_\Sigma
\delta E^a_i\wedge\delta A_a^i.
}
\]

**Status:** `KNOWN_THEOREM`.

The gravitational local phase-space dimension is 18 per spatial point before constraints. With the standard 3 Gauss, 3 spatial-Diff and 1 scalar first-class constraints, the gravitational reduced phase-space dimension is

\[
18-2(3+3+1)=4,
\]

namely two configuration-space gravitational DOF.

**Status:** `KNOWN_THEOREM`.

The Born-Janus target is to preserve this single kinetic pair.

---

## 2. Composite first-order readouts

Let the two physical spatial coframe/metric readouts be reconstructed from the **same** canonical pair:

\[
\boxed{
\mathfrak e_{\pm a}{}^i
=\mathcal E_{\pm a}{}^i[E,K]
}
\]

with

\[
K_a^i=\frac1\gamma\left(A_a^i-\Gamma_a^i[E]\right).
\]

The dependence may be spatially nonlocal/pseudodifferential and may use the embedding normal/frame, but at this stage assume it contains no time derivatives of `A` or `E` beyond the first-order canonical variables themselves.

**Status:** `CONJECTURE` as the target readout class.

For the KG benchmark, the matter Lagrangians depend on their metric readout and on derivatives of the scalar fields, but not on time derivatives of `A` generated indirectly through `K`, because `K` is an algebraic function of `(A,E)` in the first-order canonical description.

Therefore

\[
\frac{\partial L_m}{\partial \dot A_a^i}=0
\]

for this readout class.

**Status:** `PROVED_HERE` under the displayed first-order assumptions.

Hence the gravitational canonical momentum conjugate to `A` remains the Holst triad variable and the fundamental gravitational symplectic form remains `Omega_H`.

\[
\boxed{
\Omega_{grav}^{fund}=\Omega_H
}
\]

for the KG benchmark.

**Status:** `PROVED_HERE` under the displayed assumptions.

This is the first major simplification of the P0 problem.

---

## 3. Relation to the previous ADM `Omega_mix`

In second-order metric variables, a physical readout depending on extrinsic curvature is a velocity-dependent readout because

\[
K_{ij}\sim\dot q_{ij}+\cdots.
\]

The matter action then shifts the momentum conjugate to `q`, producing schematically

\[
P^{ij}
=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij}
\]

and an ADM-coordinate expression

\[
\Omega_{ADM}=\Omega_0+\Omega_{mix}.
\]

**Status:** prior `PROVED_HERE`.

But in the first-order variables `(A,E)`, the same `K` is already part of the canonical coordinate `A`. No new velocity enters the matter Lagrangian merely because the readout depends on `K`.

Therefore the ADM `Omega_mix` is not automatically a new fundamental symplectic structure; it is the result of expressing/eliminating first-order variables in a second-order polarization.

\[
\boxed{
\text{`K`-dependent readout}
\not\Rightarrow
\text{new fundamental gravitational symplectic pair}
}
\]

in the Holst/KG benchmark.

**Status:** `PROVED_HERE`.

This is fully compatible with the earlier Moser result: the local canonicalizability seen there is now given a natural first-order interpretation.

Important scope caveat: if a proposed readout uses curvature components containing `\dot A`, derivatives of `K` in the normal direction, or a composite torsionless connection of the readout that itself introduces `\dot A`, the statement above no longer follows. Such a candidate must be re-audited for higher derivatives.

**Status:** `PROVED_HERE` as a scope condition.

---

## 4. Lorentz/spatial-Diff covariance should be imposed on `(E,K)`, not bare `A`

The Ashtekar-Barbero connection transforms inhomogeneously under internal rotations. By contrast `K_a^i` transforms homogeneously in the adjoint representation.

Therefore the natural first-order readout variables are

\[
\boxed{(E,K)}
\]

rather than an arbitrary algebraic function of bare `A`.

**Status:** `KNOWN_THEOREM` for the transformation behavior; the readout-design conclusion is `PROVED_HERE`.

Require

\[
\boxed{
\mathcal E_\sigma[g\cdot E,g\cdot K]
=g\cdot\mathcal E_\sigma[E,K]
}
\]

for internal rotations and

\[
\boxed{
\mathcal E_\sigma[\varphi^*E,\varphi^*K]
=\varphi^*\mathcal E_\sigma[E,K]
}
\]

for spatial diffeomorphisms.

**Status:** `CONJECTURE` as the required off-shell covariance condition.

If these hold, the diagonal Gauss and spatial-Diff symmetries are kinematically compatible with both readouts.

**Status:** `PROVED_HERE` as a Noether/equivariance consequence, modulo boundary terms.

The nontrivial remaining gauge direction is the **normal deformation/refoliation**.

---

## 5. The exact geometric normal-equivariance defect

Let the parent canonical normal deformation generated by the candidate scalar be

\[
X_N:=X_{H_{BJ}[N]}.
\]

Let

\[
\rho_{\sigma,z}: (N,N^a)\mapsto Nn_\sigma+N^ae_a^{(\sigma)}
\]

be the map from ADM descriptors to the spacetime deformation vector seen by readout `sigma`, and retain the state-dependent geometric pull-over

\[
\Phi_{-,z}
=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
\]

For a coframe readout define the normal-equivariance defect

\[
\boxed{
\mathfrak E_{\sigma,N}
:=D\mathcal E_\sigma[X_N]
-\mathcal L_{\rho_{\sigma,z}(\Phi_\sigma N)}\mathcal E_\sigma
-\lambda_{\sigma,N}\cdot\mathcal E_\sigma.
}
\]

Here `lambda_{sigma,N}` is the compensating internal Lorentz rotation needed to compare coframes rather than metrics.

**Status:** `PROVED_HERE` as the natural first-order definition of the readout's normal-equivariance defect.

The decisive condition is

\[
\boxed{
\mathfrak E_{+,N}=0,
\qquad
\mathfrak E_{-,N}=0
}
\]

modulo the already-existing Gauss/spatial-Diff constraints and controlled boundary terms.

**Status:** `CONJECTURE` as the completion condition.

A compact-support physical component of `mathfrak E` that cannot be absorbed by Gauss/Diff is a direct no-go for the proposed readout.

**Status:** `PROVED_HERE` as a falsifier.

---

## 6. Why this condition is enough to recover one scalar algebra

Suppose an off-shell action

\[
S_{BJ}
=S_H[e,\omega]
+S_m^+[g_+[e,\omega],\psi_+]
+S_m^-[g_-[e,\omega],\psi_-]
\]

is invariant under one diagonal spacetime Diff and one diagonal Lorentz group, with the readouts transforming equivariantly.

Then Noether's second theorem implies the corresponding differential identities, and in the Hamiltonian description the gauge generators form a first-class moment-map system, up to the usual boundary extensions.

**Status:** `KNOWN_THEOREM` under regularity/projectability assumptions.

Therefore, once spatial/Gauss equivariance is already imposed, a successful direct check of the normal-equivariance equations is enough to justify **one** scalar gauge generator rather than postulating two independent scalar constraints.

**Status:** `PROVED_HERE` as the logical reduction of the problem.

The hypersurface-deformation bracket then uses the single parent embedding geometry. The two physical readout metrics do not supply two independent structure functions because they are not independent gauge metrics.

**Status:** `PROVED_HERE` conditionally on the one-parent Diff action.

This does **not** solve the problem by assumption: the nontrivial task has merely been concentrated into the explicit equation `mathfrak E=0` for the composite readouts.

---

## 7. Constraint-surface geometry explains the common 2PM term

Let the complete parent constraint map be

\[
\mathcal C(z)=0,
\]

where `z` denotes the canonical gravitational variables for the moment. Work at a regular background `z_0` with

\[
\mathcal C(z_0)=0.
\]

Take a first-order physical tangent `v` lying in the tangent space of the constraint surface:

\[
\boxed{D\mathcal C_{z_0}[v]=0.}
\]

Consider the two reflected branches

\[
\boxed{
z_\pm
=z_0\pm\epsilon v+\epsilon^2c+O(\epsilon^3).
}
\]

Taylor expand:

\[
\begin{aligned}
\mathcal C(z_\pm)
={}&\mathcal C(z_0)
\pm\epsilon D\mathcal C[v]\\
&+\epsilon^2\left(
D\mathcal C[c]
+\frac12D^2\mathcal C[v,v]
\right)
+O(\epsilon^3).
\end{aligned}
\]

The zeroth and first orders vanish. Both branches therefore obey the **same** second-order equation

\[
\boxed{
D\mathcal C[c]
=-\frac12D^2\mathcal C[v,v].
}
\]

**Status:** `PROVED_HERE`.

Thus a common/even second-order correction is not an arbitrary Janus decoration. It is the generic correction required for a reflected first-order tangent to remain on a curved constraint surface.

\[
\boxed{
\text{odd tangent}
\quad\Rightarrow\quad
\text{common even second fundamental correction}
}
\]

**Status:** `PROVED_HERE` at any regular constraint point.

This gives a general geometric explanation of the common 2PM terms previously found explicitly from the ADM scalar constraint.

---

## 8. The second fundamental form interpretation

Modulo tangent/gauge directions, the solution of

\[
D\mathcal C[c]
=-\frac12D^2\mathcal C[v,v]
\]

is the normal component of the second fundamental form of the constraint surface embedded in the ambient canonical field space.

**Status:** `KNOWN_THEOREM` / standard differential geometry, applied here.

The equation determines only the component of `c` seen by the linearized constraints. Any element

\[
h\in\ker D\mathcal C
\]

may be added:

\[
c\mapsto c+h.
\]

**Status:** `PROVED_HERE`.

Therefore the constraint alone cannot decide whether an apparent common TT contribution is forced or an independent homogeneous datum.

The project rule remains essential:

\[
\boxed{
\text{forced/common solution}
\neq
\text{new independent TT pair}.
}
\]

The homogeneous part must be fixed by transport/evolution/boundary conditions if the one-phase-space architecture is to survive.

**Status:** `PROVED_HERE`.

---

## 9. Formal third-order parity

Continue the expansion as

\[
\boxed{
z_\pm
=z_0\pm\epsilon v+\epsilon^2c\pm\epsilon^3d+O(\epsilon^4).
}
\]

At third order the constraint gives

\[
\boxed{
D\mathcal C[d]
+D^2\mathcal C[v,c]
+\frac16D^3\mathcal C[v,v,v]
=0.
}
\]

for the plus branch, with the overall opposite sign for the minus branch before setting the coefficient to zero.

Thus, once the second-order common correction is fixed and no new homogeneous datum is inserted, the next forced correction is naturally odd.

**Status:** `PROVED_HERE` as a formal Taylor statement.

This explains why the project repeatedly finds

\[
\boxed{
1PM\;odd,
\qquad
2PM\;even/common,
\qquad
3PM\;odd
}
\]

at the level of constraint-compatible reflected branches.

This is not an all-order proof of a global Janus involution.

**Status:** scope limitation.

---

## 10. Local reduced reflection exists at every regular point

Let

\[
\mathcal C\subset\mathcal P
\]

be a regular first-class constraint surface and let

\[
\mathcal R=\mathcal C/\mathcal G
\]

be its local reduced phase space.

On a regular patch, Darboux coordinates exist:

\[
\Omega_{red}
=\sum_A dP_A\wedge dQ^A.
\]

**Status:** `KNOWN_THEOREM`.

Then

\[
\boxed{
j(Q,P)=(-Q,+P)
}
\]

is an anti-symplectic local involution:

\[
j^*\Omega_{red}=-\Omega_{red}.
\]

**Status:** `PROVED_HERE`.

Choose locally a connection/slice for the gauge bundle and lift `j` back to the full constraint surface while acting trivially on the gauge fiber.

The lifted tangent is therefore

\[
\boxed{
+1\ \text{on gauge directions},
\qquad
(-Q,+P)\ \text{on reduced physical directions}.
}
\]

**Status:** `PROVED_HERE` locally under the regular gauge-slice assumptions.

This is the nonlinear geometric version of the project's linear grading

\[
\Gamma_1=2P_G-I
\]

on configuration variables.

---

## 11. What the local existence theorem does **not** solve

The construction in Section 10 is deliberately weak.

It depends on

- a local reduced chart;
- a gauge connection/slice;
- a choice of anchor/fixed Lagrangian locus;
- a choice of how the reduced coordinates are split into the reflected `Q` and even `P` variables.

It therefore proves only

\[
\boxed{
\text{no local canonical/topological obstruction to such a reflection at regular points}
}
\]

and nothing about uniqueness or physical selection.

**Status:** `PROVED_HERE`.

It does not show that the lifted coframe is the Janus physical metric readout, does not impose the Schwarzschild/Kerr Coulomb law, and does not establish normal/refoliation equivariance.

**Status:** `PROVED_HERE` as a scope distinction.

This prevents a formal Darboux construction from being mistaken for the desired theory.

---

## 12. A concrete field-space seed for the linear grading

On a spatial slice, let vertical gravitational variations be generated by spatial Diff/internal rotations. A local field-space connection `varpi` defines

\[
P_V=K\varpi,
\qquad
P_H=I-P_V,
\]

where `K` is the map from gauge parameters to vertical field variations.

Then

\[
\boxed{
\Gamma_1=P_V-P_H=2P_V-I.
}
\]

**Status:** `PROVED_HERE`.

Therefore

\[
\Gamma_1v_G=+v_G
\]

for gauge variations and

\[
\Gamma_1v_H=-v_H
\]

for horizontal physical variations.

**Status:** `PROVED_HERE`.

A DeWitt/York/Singer-type orthogonality condition supplies such a connection locally when the associated elliptic gauge operator is invertible.

**Status:** `KNOWN_THEOREM` in local gauge-reduction language; global Gribov/zero-mode issues remain.

Because the projector requires inversion of a differential gauge operator, the construction is naturally spatially nonlocal.

**Status:** `PROVED_HERE`.

This is exactly consistent with the earlier no-go against a local metric-only regular projector.

---

## 13. Exact readout exchange gives an exact Jacobian identity

Let a local sheet map `R_i` on the gravitational constraint data exchange the two physical metric/coframe readouts:

\[
\boxed{
\mathcal E_+[R_i z]
=\tau^*\mathcal E_-[z],
\qquad
\mathcal E_-[R_i z]
=\tau^*\mathcal E_+[z].
}
\]

**Status:** `CONJECTURE` as the target exact sheet-exchange relation.

Differentiate the first identity:

\[
\boxed{
D\mathcal E_+|_{R_i z}\circ DR_i
=\tau^*\circ D\mathcal E_-|_z.
}
\]

Similarly,

\[
\boxed{
D\mathcal E_-|_{R_i z}\circ DR_i
=\tau^*\circ D\mathcal E_+|_z.
}
\]

**Status:** `PROVED_HERE` conditionally on the exact exchange identity.

Taking adjoints gives the corresponding transport law for chain-rule stress sources.

Thus the exchange of matter source maps is not an extra sign convention once the physical readout exchange is fixed.

**Status:** `PROVED_HERE` conditionally on the exact exchange identity.

---

## 14. Linear matter-source check in phase-space grading

At the flat hard benchmark use reduced gravitational canonical coordinates `(Q,P)` and the anti-symplectic tangent

\[
\boxed{
DR_0:(\delta Q,\delta P)\mapsto(-\delta Q,+\delta P).
}
\]

Matter stress enters the linearized gravitational evolution as a force in the momentum equation, schematically

\[
\dot P=\cdots+\mathcal S_+[T_+]+\mathcal S_-[T_-].
\]

For the Janus readout Jacobians on the conserved-source physical quotient,

\[
\boxed{
\mathcal S_-[T]=-\mathcal S_+[T].
}
\]

**Status:** prior `PROVED_HERE` / chain-rule `T_+-T_-` result.

Because the source vector lies in the `P`-component and `DR_0` is even on `P`,

\[
DR_0\,\mathcal S_+[T]
=+\mathcal S_+[T]
=-\mathcal S_-[T].
\]

**Status:** `PROVED_HERE`.

This is precisely the sign required by the antichronous cross-time vector-field relation

\[
\partial_tR_t+DR_tX_t=-X_{-t}\circ R_t
\]

when the full deck also exchanges the two matter sectors.

**Status:** `PROVED_HERE` at the linear hard benchmark, using the previously established cross-time relation.

This removes an apparent tension: the configuration readout is odd, but the matter **force vector** lives in the phase-space component on which the anti-symplectic reflection is even.

---

## 15. New nonlinear matter-independence falsifier

The gravitational readout is intended to depend on the gravitational state, not on an arbitrary extra choice of the independent matter microstates.

Let the gravitational component of the full parent vector field be

\[
X_g(z;m_+,m_-).
\]

If the sheet map `R_i(z)` is matter-independent while the full deck exchanges the matter sectors, differentiate the exact cross-time naturality equation with respect to an arbitrary variation of `m_+`.

One obtains the necessary intertwining condition

\[
\boxed{
DR_i\,
\frac{\partial X_g}{\partial m_+}[\delta m]
=
-\frac{\partial X_g}{\partial m_-}
\big[R_i z;\Theta\delta m\big]
}
\]

with the analogous `+ <-> -` equation, in the parent-oriented antichronous convention.

**Status:** `PROVED_HERE` as a necessary condition, assuming `partial_{m}R_i=0` and the established cross-time deck equation.

At linear order Section 14 verifies it.

At nonlinear order it is a **new sharp falsifier**:

\[
\boxed{
\text{if it fails for arbitrary independent matter variations,}
\quad
R_i\text{ cannot remain a gravity-only readout map.}
}
\]

**Status:** `PROVED_HERE`.

The alternatives would be:

- allow the gravitational readout map itself to depend explicitly on matter microstate;
- weaken exact cross-time sheet exchange;
- or modify the one-parent architecture.

Those are genuine changes of hypothesis, not algebraic repairs.

---

## 16. Revised P0 hierarchy

The scalar/HDA problem is now more sharply ordered.

### P0-A — Kinetic/DOF level

For KG matter and readouts `E_pm[E,K]` with no normal derivatives of the connection, the first-order Holst kinetic rank is unchanged.

\[
\boxed{\texttt{PASSED conditionally}.}
\]

No second gravitational canonical pair is introduced merely by `K`-dependence.

### P0-B — Constraint-surface kinematics

A gauge-even / physical anti-symplectic local reflection exists at every regular reduced point, and the common 2PM correction is the second fundamental correction required by the constraints.

\[
\boxed{\texttt{PASSED locally / non-unique}.}
\]

### P0-C — Physical selection

Choose the reflection/readout so that it reproduces the physical Coulomb/radiative grading, boundary conditions, and no extra homogeneous data.

\[
\boxed{\texttt{OPEN}.}
\]

### P0-D — Normal/refoliation equivariance

Compute

\[
\boxed{\mathfrak E_{\sigma,N}}
\]

for the selected readout.

\[
\boxed{\texttt{OPEN — decisive bulk test}.}
\]

### P0-E — Matter-independence intertwiner

Check the nonlinear source condition of Section 15 for arbitrary independent matter variations.

\[
\boxed{\texttt{OPEN — decisive coupled test}.}
\]

If P0-D and P0-E pass, one parent Diff/Holst scalar is locally sufficient; only then is it worth expanding the explicit scalar-scalar bracket beyond the guaranteed Noether/HDA form to verify boundary and regularity subtleties.

---

## 17. Minimal first-order candidate class to test next

A concrete candidate class is now visible:

\[
\boxed{
\mathfrak e_\pm
=\bar e
+V[E,K]
\pm H[E,K]
+C_2[H,P_HK]
+O(\epsilon^3),
}
\]

where

- `V` is the gauge/vertical component obtained from a local field-space connection;
- `H` is the horizontal physical component;
- `C_2` is the common constraint/evolution correction with no independently chosen homogeneous TT datum;
- the spatial pseudodifferential inverse is fixed by boundary/zero-mode data;
- the full construction is expressed in `(E,K)` so no new kinetic pair is introduced.

**Status:** `CONJECTURE`.

The first direct calculation should not be another abstract bracket. It should insert this class into

\[
\mathfrak E_{\sigma,N}
\]

on the simplest compact-support TT + two-KG benchmark and compute the first nonzero physical remainder.

That remainder is now the cleanest local classical falsifier of the surviving architecture.

---

## 18. Strategic conclusion

The first-order reformulation changes the interpretation of the old scalar frontier.

The hard problem is **not** to invent a second scalar constraint or to repair an arbitrary mixed symplectic form. With one Holst pair, the kinetic structure can remain standard.

The genuinely difficult equation is

\[
\boxed{
D\mathcal E_\sigma[X_{H_{BJ}[N]}]
=\text{geometric normal deformation of the same readout}
}
\]

for both sheets, together with the nonlinear matter-source intertwiner.

The common 2PM term is now understood geometrically as the curvature/second-fundamental correction of the constraint surface, while the missing homogeneous data remain a selection problem rather than a new graviton.

The next pass should therefore compute the explicit `mathfrak E_{sigma,N}` residue in a compact-support TT + two-KG first-order benchmark.