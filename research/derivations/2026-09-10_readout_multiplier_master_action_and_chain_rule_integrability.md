# Readout-multiplier master action and chain-rule variational integrability

**Date:** 2026-09-10

## Executive result

The previous passes have now removed three local structural obstructions:

1. the nonlocal physical gauge projector can be localized by zero-DOF elliptic auxiliaries;
2. the composite minus coframe can be equipped with a torsion-compatible auxiliary Lorentz connection without a second curvature kinetic sector;
3. after York--CMC embedding gauge fixing, the compatibility-induced symplectic shift vanishes on the reduced second-class surface.

The next question is whether the desired cross-source rule can actually come from a **local variational 4D parent**, rather than being imposed by hand.

There is a simple master-action construction that makes this issue precise.

Introduce the two physical readout coframes `e_+^I,e_-^I` as **independent auxiliary readout variables**, but give them no Einstein--Hilbert/Holst curvature term.  Constrain them to the one-parent reconstructions by vector-valued 3-form multipliers `Lambda_{sigma I}`:

\[
\boxed{
S_{graph}
=\sum_{\sigma=\pm}\int_{\mathcal S}
\Lambda_{\sigma I}\wedge
\left(e_\sigma^I-\mathscr E_\sigma^I[z,a,X]\right).
}
\]

Here

- `z` is the single parent Cartan/Holst gravitational state;
- `X` is the zero-DOF source--target embedding sector;
- `a` denotes the zero-DOF local readout/FP/common auxiliaries;
- `mathscr E_sigma` is the local reconstruction before auxiliary elimination.

Couple each matter sector minimally only to its own readout:

\[
\boxed{
S_m
=S_m^+[e_+,\psi_+]+S_m^-[e_-,\psi_-].
}
\]

Then variation of `Lambda_sigma` imposes

\[
\boxed{e_\sigma=\mathscr E_\sigma[z,a,X].}
\]

Variation of `e_sigma` fixes the graph multiplier to minus the own-sheet coframe stress 3-form (modulo section/compatibility terms that vanish on the final gauge-fixed surface):

\[
\boxed{
\Lambda_{\sigma I}
=-\tau_{\sigma I}
\qquad
\text{on the physical auxiliary surface}.
}
\]

Finally variation of the one parent gravitational state gives

\[
\boxed{
E_H[z]
+\sum_{\sigma=\pm}
(D\mathscr E_\sigma)^\dagger\tau_\sigma
=0
}
\]

with the sign fixed by the graph convention.

Thus the desired Born--Janus cross-source structure is not an additional interaction ansatz.  It is the ordinary constrained-variation chain rule of a local graph action.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Moreover, after all graph/localizer constraints are solved, the master action reduces exactly to

\[
\boxed{
S_{red}[z,\psi_+,\psi_-]
=S_H[z]
+S_m^+[\mathscr E_+[z],\psi_+]
+S_m^-[\mathscr E_-[z],\psi_-].
}
\]

Therefore its Hessian is automatically symmetric.  The Helmholtz/inverse-variational integrability of the chain-rule source operator is automatic **conditional on the existence of the reconstruction graph**.

Hence:

\[
\boxed{
\texttt{REFUTED: the chain-rule cross-source needs a separate local direct cross-matter potential in order to be variational.}
}
\]

and

\[
\boxed{
\texttt{REFUTED: Helmholtz integrability is an independent obstruction once the local readout graph action exists.}
}
\]

The remaining hard problem is now concentrated in the reconstruction itself: construct the complete local/equivariant `mathscr E_\pm` and zero-DOF localizer to the desired order/all orders.  The variational source mechanism is solved structurally.

This master action also keeps the distinction with published Janus explicit: the construction below is **our one-parent completion**, not the two-EH 2024 Janus action.

---

## 1. One gravitational kinetic sector

Take the standard Holst 4-form

\[
\boxed{
S_H[e,\omega]
=\frac1{4\kappa}
\int
P_{IJKL}\,e^I\wedge e^J\wedge R^{KL}[\omega],
}
\]

with

\[
P_{IJKL}
=\epsilon_{IJKL}
+\frac{2}{\gamma}\eta_{I[K}\eta_{L]J}
\]

up to convention-dependent normalization.

Status: `KNOWN_THEOREM` / standard Holst gravity.

There is only one such curvature kinetic term.

No term of the form

\[
e_-\wedge e_-\wedge R[\varpi_-]
\]

is introduced.

Status: construction requirement.

---

## 2. Own-sheet matter actions

For the scalar benchmark,

\[
\boxed{
S_{KG,\sigma}[e_\sigma,\phi_\sigma]
=-\frac12\int
\left(
d\phi_\sigma\wedge *_\sigma d\phi_\sigma
+m_\sigma^2\phi_\sigma^2 *_\sigma1
\right).
}
\]

Status: `KNOWN_THEOREM` / standard minimally coupled KG action.

The two matter fields are independent:

\[
\boxed{
\frac{\delta S_{KG,+}}{\delta\phi_-}=0,
\qquad
\frac{\delta S_{KG,-}}{\delta\phi_+}=0.
}
\]

Their equations at fixed readout coframes are the ordinary own-sheet Klein--Gordon equations.

Status: `PROVED_HERE` by construction.

---

## 3. Local reconstruction graph

Let the two readout coframes be local variables

\[
\boxed{e_+^I,\qquad e_-^I.}
\]

They are not assigned independent curvature actions.

Let

\[
\boxed{
\mathscr E_\sigma^I[z,a,X]
}
\]

be the local reconstruction maps on the extended source--target field space.

At the current perturbative stage these maps include:

- the physical odd readout on the reduced section;
- the common even corrections fixed by the one-parent constraint geometry;
- the full FP/descriptor vertical return;
- source--target embedding dressing;
- local elliptic auxiliaries replacing inverse FP/constraint operators.

Status: existence through the already-tested local `O_2` construction is `PROVED_HERE` in canonical/reduced form; a complete all-order 4D formula remains `CONJECTURE`.

Define the graph constraint one-forms

\[
\boxed{
C_\sigma^I:=e_\sigma^I-\mathscr E_\sigma^I[z,a,X].
}
\]

Introduce vector-valued 3-form multipliers

\[
\boxed{\Lambda_{\sigma I}\in\Omega^3(\mathcal S).}
\]

The graph action is

\[
\boxed{
S_{graph}
=\sum_\sigma\int\Lambda_{\sigma I}\wedge C_\sigma^I.
}
\]

Status: our construction.

---

## 4. Graph equation

Variation with respect to `Lambda_sigma` gives

\[
\boxed{C_\sigma^I=0.}
\]

Therefore

\[
\boxed{e_\sigma^I=\mathscr E_\sigma^I[z,a,X].}
\]

Status: `PROVED_HERE`.

Thus the apparently doubled readout coframes are auxiliary coordinates on a constraint graph, not two independent gravitational Cauchy fields.

---

## 5. Coframe stress 3-form

Define the own-sheet matter coframe Euler form by

\[
\boxed{
\delta_{e_\sigma}S_m^\sigma
=\int\delta e_\sigma^I\wedge\tau_{\sigma I}
}
\]

(up to the chosen wedge/sign ordering).

Status: definition.

For minimally coupled matter, `tau_{sigma I}` is the usual coframe energy-momentum 3-form.

Status: `KNOWN_THEOREM`.

---

## 6. Variation of the readout coframes

Ignoring for one moment the compatibility/section terms, variation of

\[
S_m^\sigma+S_{graph,\sigma}
\]

with respect to `e_sigma` gives

\[
\boxed{
\tau_{\sigma I}+\Lambda_{\sigma I}=0.
}
\]

Hence

\[
\boxed{
\Lambda_{\sigma I}=-\tau_{\sigma I}.
}
\]

Status: `PROVED_HERE`.

If the minus compatibility/York terms also depend on `e_-`, the exact equation is

\[
\Lambda_-=-\tau_- -J_{comp/sec}.
\]

But the previous combined Dirac pass established on the final physical auxiliary surface

\[
\lambda=0,
\qquad
B=0.
\]

Therefore

\[
\boxed{J_{comp/sec}=0}
\]

on that surface and the physical graph multiplier again equals `-tau_-`.

Status: `PROVED_HERE` under the previous regular embedding-gauge result.

---

## 7. Parent gravitational variation

Let `z` denote any parent variable on which the reconstruction depends.

The graph term varies as

\[
\delta_zS_{graph}
=-\sum_\sigma
\int
\Lambda_{\sigma I}\wedge
D_z\mathscr E_\sigma^I[\delta z].
\]

By definition of the formal adjoint,

\[
\delta_zS_{graph}
=-\int
\left[
\sum_\sigma(D_z\mathscr E_\sigma)^\dagger\Lambda_\sigma
\right]\cdot\delta z.
\]

Status: `PROVED_HERE`.

Substituting

\[
\Lambda_\sigma=-\tau_\sigma
\]

gives the parent equation

\[
\boxed{
E_H[z]
+\sum_\sigma
(D_z\mathscr E_\sigma)^\dagger\tau_\sigma
+E_{aux}[z]
=0.
}
\]

After the zero-DOF auxiliary graph is imposed, `E_aux` is precisely the chain-rule contribution from the dependence `a=a_*(z)` and introduces no independent source field.

Status: `PROVED_HERE` / previous graph-Dirac chain-rule theorem.

Hence the physical source rule is

\[
\boxed{
J_{grav}
=(D\mathscr E_+)^\dagger\tau_+
+(D\mathscr E_-)^\dagger\tau_-.
}
\]

Status: `PROVED_HERE`.

At linear physical order where

\[
D\mathscr E_-|_{phys}=-D\mathscr E_+|_{phys},
\]

this reduces to the desired signed source difference.

Status: previous/current `PROVED_HERE` within the completion architecture.

---

## 8. Matter equations remain own-sheet minimal

The graph terms contain no matter field `psi_sigma` except through any already-declared matter-dependent reconstruction auxiliary.  In the current exact own-sheet minimal architecture the readout variation for deriving the matter equation is held fixed.

Thus

\[
\boxed{
\frac{\delta S}{\delta\psi_\sigma}
=\frac{\delta S_m^\sigma[e_\sigma,\psi_\sigma]}{\delta\psi_\sigma}=0.
}
\]

Status: `PROVED_HERE` in the declared matter-minimal class.

After eliminating the readout graph, this remains the ordinary minimal matter equation in the induced metric because constrained variation and elimination commute on the regular graph.

Status: standard auxiliary elimination / `PROVED_HERE` here.

No direct term

\[
\psi_+\psi_-
\]

or other direct cross-matter density is required.

---

## 9. Reduced action theorem

Solve the regular graph equations

\[
e_\sigma=\mathscr E_\sigma[z,a,X]
\]

and all zero-DOF auxiliary equations

\[
a=a_*(z,\psi_+,\psi_-),
\qquad
X\sim\text{gauge-fixed embedding section}.
\]

Substitution gives the reduced physical action

\[
\boxed{
S_{red}
=S_H[z]
+S_m^+[\mathscr E_+[z],\psi_+]
+S_m^-[\mathscr E_-[z],\psi_-]
}
\]

with the fixed inverse/boundary prescription implicit in the reconstructed maps.

Status: `PROVED_HERE` locally on the regular graph.

Therefore the master action and reduced constrained-variation formulation are equivalent there.

---

## 10. Helmholtz/inverse-variational integrability

Let

\[
E_A(\Phi)=\frac{\delta S_{red}}{\delta\Phi^A}
\]

be the reduced Euler operator for all physical fields.

Because it is the Euler derivative of an action, its linearization satisfies the usual variational self-adjointness/Helmholtz condition, modulo gauge identities and boundary terms:

\[
\boxed{
D_BE_A\simeq(D_AE_B)^\dagger.
}
\]

Status: `KNOWN_THEOREM` / Helmholtz property of Euler--Lagrange systems.

In particular, the cross-source part

\[
(D\mathscr E_\sigma)^\dagger\tau_\sigma
\]

is automatically completed by the second derivatives of `mathscr E_sigma` and the matter stress Hessian required for symmetry.

Status: `PROVED_HERE` as the Hessian of the displayed reduced action.

Thus a separate Helmholtz test can still falsify a **guessed source law**, but it cannot obstruct the chain-rule law derived from an existing regular reconstruction action.

---

## 11. Exact second-variation identity

For one sheet write

\[
S_\sigma[z,\psi]
:=S_m[\mathscr E(z),\psi].
\]

The first variation in a gravitational direction `u` is

\[
\boxed{
DS_\sigma[u]
=\langle\tau,D\mathscr E[u]\rangle.
}
\]

The second variation in directions `u,v` is

\[
\boxed{
D^2S_\sigma[u,v]
=\langle D\tau[D\mathscr E[v]],D\mathscr E[u]\rangle
+\langle\tau,D^2\mathscr E[u,v]\rangle.
}
\]

Interchanging `u,v` leaves the expression equal because it is the Hessian of the scalar functional `S_sigma`.

Status: `PROVED_HERE`.

This shows explicitly why the nonlinear common readout jet `D^2 mathscr E` is not optional: it participates in variational integrability of the cross-source.

---

## 12. Diagonal Diff/Lorentz Ward identity

Assume the local graph map is equivariant under the unique parent gauge group:

\[
\boxed{
\mathscr E_\sigma[g\cdot z,g\cdot a,g\cdot X]
=g\cdot\mathscr E_\sigma[z,a,X].
}
\]

Transform `Lambda_sigma` in the dual representation.

Then

\[
\Lambda_\sigma\wedge(e_\sigma-\mathscr E_\sigma)
\]

is invariant under the **single diagonal parent Diff/Lorentz action**.

Status: `PROVED_HERE` kinematically.

Combined with invariance of `S_H` and the two own-sheet matter actions, the master action has one parent Noether/Ward identity.

Status: `PROVED_HERE` conditional on full reconstruction equivariance.

After graph elimination this identity is exactly the Bianchi/chain-rule consistency condition of the reduced action.

Thus no hand-added Bianchi repair is needed if the graph is equivariant.

---

## 13. No accidental `Diff_+ x Diff_-`

The readout coframes `e_+` and `e_-` are independent **variables** in the master action but not independent gauge/gravitational sectors.

Their graph constraints tie both to the same parent state and transform under the same parent gauge descriptor.

There are no independent first-class generators acting separately on `e_+` and `e_-` while leaving the parent graph fixed.

Status: `PROVED_HERE` by the graph construction, provided the reconstruction graph is regular.

Therefore introducing auxiliary readout coframes does not itself reintroduce `Diff_+ x Diff_-`.

---

## 14. Algebraic DOF count of a readout graph without compatibility

For intuition, ignore the minus compatibility sector and consider one readout component set `r` with multiplier `Lambda` and no derivatives of `r` in the gravitational graph term.

The equations

\[
r-E(z,a)=0,
\qquad
\Lambda+\tau(r,\psi)=0
\]

fix `(r,Lambda)` uniquely given the parent/matter state.

Thus they contain no homogeneous Cauchy data.

Status: `PROVED_HERE` as a regular algebraic graph.

The minus compatibility sector modifies this intermediate algebraic picture through `B wedge de_-`, but the previous pass proved that its final reduced presymplectic contribution vanishes under regular York--CMC embedding gauge fixing.

Status: previous `PROVED_HERE`.

---

## 15. Source-rich matter is now a selector, not an integrability threat

Because the graph action exists, independent matter stress polarizations do not threaten variational integrability.  Instead they can be used to **measure/select the readout Jacobian**.

If the matter stress forms span the relevant symmetric tensor/coframe dual space, equality of two source responses implies equality of the corresponding adjoint readout derivatives on that space.

Status: previous source-rich selector result / `PROVED_HERE` in the tested KG polarization class.

Thus matter richness helps falsify wrong reconstruction maps without requiring a direct cross-matter action.

---

## 16. Relation to the 2024 Janus action

The master action here is **not** the published 2024 Janus action with two Einstein--Hilbert terms and independently varied metrics.

The present construction has:

\[
\boxed{1\text{ Holst kinetic parent}+2\text{ auxiliary readout coframes}+2\text{ own-sheet matter sectors}.}
\]

The physical readouts are constrained reconstructions of one parent state.

Status: our completion / `PROVED_HERE` distinction from `SOURCE_JANUS` architecture as previously audited.

---

## 17. Candidate complete local skeleton

A minimal source--target master skeleton is

\[
\boxed{
\begin{aligned}
S_{master}={}&S_H[e,\omega]\\
&+S_m^+[e_+,\psi_+]+S_m^-[e_-,\psi_-]\\
&+\sum_{\sigma=\pm}\int\Lambda_{\sigma I}\wedge
(e_\sigma^I-\mathscr E_\sigma^I[z,a,X])\\
&+\int B_I\wedge T_-^I(e_-,\varpi_-)\\
&+S_{sec}[e_\pm,\varpi_-,X,\lambda]\n+S_{aux}[z,a,X].
\end{aligned}
}
\]

There is no `R[varpi_-)` kinetic term.

Status: `CONJECTURE` as the complete all-order action skeleton; each structural block except the final all-order `mathscr E_sigma,S_aux` has now been individually audited locally.

At fixed perturbative order `O_2`, the already-constructed local auxiliary reconstruction provides a finite-order realization of the required inverse FP/common operators.

Status: `PROVED_HERE` at the canonical/localized level; exact 4-form coefficient matching remains to be written.

---

## 18. New hard falsifier

The remaining action problem is now sharply formulated.

Construct explicit local `mathscr E_sigma` and `S_aux` through `O_2` in source--target differential forms and perform the full variation.

A candidate fails if:

1. the graph equations cease to be regular;
2. `e_sigma` acquire an independent curvature kinetic block;
3. the reconstructed parent source differs from `(D mathscr E_sigma)^dagger tau_sigma` after auxiliary reduction;
4. the matter equations acquire a direct nonminimal cross-sheet term;
5. the diagonal embedding/Diff Ward identity fails;
6. the final reduced symplectic form differs from the one-parent form by a horizontal pair.

The abstract variational integrability itself is no longer the uncertain part.

---

## 19. Status ledger for this pass

### `PROVED_HERE`

1. Auxiliary readout coframes constrained by 3-form graph multipliers yield the reconstruction equations `e_sigma=mathscr E_sigma`.
2. On the physical auxiliary surface their multipliers equal minus the own-sheet coframe stress forms.
3. Parent variation then gives exactly the adjoint chain-rule source `sum (D mathscr E_sigma)^dagger tau_sigma`.
4. Eliminating the graph yields the reduced action `S_H+S_m^+[mathscr E_+]+S_m^-[mathscr E_-]`.
5. The nonlinear cross-source derived from that reduced action satisfies Helmholtz/second-variation integrability automatically.
6. The second readout derivative `D^2 mathscr E` is part of that integrability and cannot in general be dropped.
7. Own-sheet matter equations remain minimal because each matter field varies only in its own readout action.
8. An equivariant graph has one diagonal parent Diff/Lorentz Ward identity and does not require a hand-added Bianchi repair.
9. Auxiliary readout variables do not create `Diff_+ x Diff_-` when both are tied to the same regular one-parent graph.
10. In the linear physical limit the graph chain rule yields the signed Janus source difference when the readout tangents are opposite.

### `KNOWN_THEOREM`

1. Standard Holst action and minimally coupled KG action.
2. Euler--Lagrange systems satisfy the Helmholtz/self-adjointness condition for their linearized Hessian modulo gauge/boundary identities.
3. Regular Lagrange-multiplier graph elimination reproduces constrained variation.

### `REFUTED`

1. A separate direct local cross-matter potential is required in order for the chain-rule cross-source to be variational.
2. Helmholtz integrability is an independent obstruction after a regular local reconstruction graph action has been constructed.
3. Merely introducing two auxiliary readout coframes is equivalent to introducing two independent gravitational kinetic sectors.

### `CONJECTURE`

1. The displayed master skeleton admits a complete explicit source--target differential-form realization to all orders with the existing one-parent/readout architecture.

### `OPEN`

1. Explicit `O_2` source--target 4-form coefficients for `mathscr E_\pm` and the local elliptic/common auxiliary sector.
2. Exact off-shell match of that 4-form reduction to the already-proved canonical `O_2` parent scalar/HDA.
3. All-order reconstruction equivariance/regularity and global boundary/zero-mode sectors.
4. QFT/vacuum/unitarity tests remain downstream.
