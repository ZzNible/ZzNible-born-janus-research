# Anti-symplectic family theorem and reduction of the local moment-map obstruction

**Date:** 2026-08-30

This pass performs the next invariant test proposed after replacing a preferred CMC clock by a deck-equivariant family over Cauchy embeddings. The main result is a strategic simplification:

> On the compact-support bulk/reduced sector, once the sheet relation is a smooth **anti-symplectic family for the corrected Born-Janus symplectic form**, its infinitesimal embedding velocity is automatically a locally Hamiltonian vector field. Therefore the previously advertised closedness test `delta alpha_N = 0` is not an independent obstruction inside this class.

The real classical obstruction moves one level higher: existence of the anti-symplectic family for the **full corrected phase space**, and equivariance/flatness of its forced Hamiltonian transport over the hypersurface-deformation groupoid.

This does not solve the parent theory. It removes one false bottleneck and isolates the invariant one.

All status labels use the canonical project vocabulary.

---

## 1. Phase-space bundle over embeddings

Let `i` be a Cauchy embedding and let

\[
(\mathcal P_i,\Omega_i)
\]

be the corresponding Born-Janus phase space, including the corrected Legendre/symplectic structure when the physical metric readouts depend on momentum/extrinsic curvature.

Let

\[
\tau i
\]

be the deck-paired embedding. A candidate sheet relation is

\[
\boxed{\mathscr J_i:\mathcal P_i\to\mathcal P_{\tau i}.}
\]

On the compact-support bulk block, assume

\[
\boxed{\mathscr J_i^*\Omega_{\tau i}=-\Omega_i.}
\]

**Status:** `CONJECTURE` for the full Born-Janus construction; the hard gravitational reduced fold and ordinary time-reversed matter exchange realize this property in the already-tested local sectors.

The BMS soft block is excluded from this statement: the project has already proved that the minimal hard+soft BMS phase space does not admit one uniform global anti-symplectic PT/JSG map.

---

## 2. Trivialize the phase-space bundle canonically

Along a small one-parameter deformation of embeddings, use any canonical/symplectic transport to identify the neighboring fibers with one reference fiber. In this local trivialization the symplectic form is constant:

\[
\Omega_s=\Omega.
\]

Write the resulting family as

\[
J_s:\mathcal P\to\mathcal P,
\qquad
J_s^*\Omega=-\Omega.
\]

Define its right-trivialized velocity

\[
\boxed{V_s:=\dot J_s\circ J_s^{-1}.}
\]

---

## 3. Anti-symplectic family velocity theorem

Differentiate

\[
J_s^*\Omega=-\Omega.
\]

Using the standard derivative of a pullback,

\[
\frac d{ds}J_s^*\Omega
=J_s^*(\mathcal L_{V_s}\Omega),
\]

so

\[
\boxed{\mathcal L_{V_s}\Omega=0.}
\]

Because `d Omega=0`, Cartan's identity gives

\[
\boxed{d\,\iota_{V_s}\Omega=0.}
\]

Hence the infinitesimal velocity of every smooth anti-symplectic family is a symplectic vector field.

**Status:** `PROVED_HERE`.

On a contractible/local reduced phase-space patch, Poincare's lemma then gives a Hamiltonian `K_s` such that

\[
\boxed{\iota_{V_s}\Omega=dK_s.}
\]

**Status:** `PROVED_HERE` locally; the possible global `H^1(\mathcal P)` / boundary obstruction is separate.

---

## 4. Infinitesimal deck naturality under a general hypersurface deformation

Let `u` be an arbitrary compact-support hypersurface-deformation descriptor at `i`, and let

\[
\alpha_i u
\]

be its deck/pull-over image at `tau i`, including the correct normal-orientation and state-dependent descriptor map.

Let

\[
X_i[u],\qquad X_{\tau i}[\alpha_i u]
\]

be the corresponding source and target phase-space vector fields.

Differentiating the finite naturality relation

\[
\mathscr J_jU_{j\leftarrow i}
=U_{\tau j\leftarrow\tau i}\mathscr J_i
\]

gives

\[
\boxed{
\delta_u\mathscr J_i
+D\mathscr J_i\,X_i[u]
-X_{\tau i}[\alpha_i u]\circ\mathscr J_i
=0.
}
\]

**Status:** `PROVED_HERE`.

In right-trivialized form,

\[
\boxed{
V_u
+(\mathscr J_i)_*X_i[u]
-X_{\tau i}[\alpha_i u]
=0.
}
\]

This is the coordinate-free replacement for the previous `partial_t R + DR X = ...` equations.

---

## 5. Hamiltonian form of the transport defect

Assume the source and target deformation fields are Hamiltonian:

\[
\iota_{X_i[u]}\Omega_i=dH_i[u],
\qquad
\iota_{X_{\tau i}[\alpha u]}\Omega_{\tau i}
=dH_{\tau i}[\alpha u].
\]

For an anti-symplectic map,

\[
\boxed{
(\mathscr J_i)_*X_{H_i[u]}
=-X_{H_i[u]\circ\mathscr J_i^{-1}}.
}
\]

**Status:** `PROVED_HERE`.

Substitution into the naturality equation gives

\[
X_{K_u}
-X_{H_i[u]\circ\mathscr J_i^{-1}}
-X_{H_{\tau i}[\alpha u]}
=0,
\]

so, up to a phase-space constant/boundary term,

\[
\boxed{
K_u
=H_i[u]\circ\mathscr J_i^{-1}
+H_{\tau i}[\alpha_i u].
}
\]

**Status:** `PROVED_HERE` with the sign convention above. When the deck reverses the normal orientation, that sign is carried by `alpha_i u`; in a gauge where `alpha N=-N` this reproduces the earlier cross-time difference formula.

Thus the embedding dependence of the sheet map is not an arbitrary repair: it is generated by the Hamiltonian mismatch forced by the two oriented descriptions.

---

## 6. Why the old local closedness obstruction collapses in this class

Earlier the project defined a possible local obstruction

\[
\mathfrak O_u
=\mathcal L_{\Delta X_u}\Omega_{BJ},
\]

or equivalently tested closedness of

\[
\alpha_u=\iota_{X_u^{geom}}\Omega_{BJ}.
\]

But if the geometric sheet relation is a smooth anti-symplectic family on the **corrected** phase space, its extra embedding velocity `V_u` is symplectic by Section 3. The source and target Hamiltonian fields are also symplectic. Hence every term in the naturality defect is symplectic.

Therefore

\[
\boxed{
\mathcal L_{\Delta X_u}\Omega_{BJ}=0
}
\]

locally for the compact-support bulk block, provided the candidate really belongs to the anti-symplectic-family class.

**Status:** `PROVED_HERE` under that class assumption.

Consequently:

\[
\boxed{
\text{“Omega_mix produces a new non-Hamiltonian compact-support obstruction by itself”}
}
\]

is `REFUTED` inside the deck-covariant anti-symplectic class.

**Status:** `REFUTED` for that restricted claim.

This does not prove that the required anti-symplectic family exists for the full theory.

---

## 7. Legendre/Moser correction is naturally included at the Poincare-Cartan level

Let the reduced Lagrangian have Poincare-Cartan one-form

\[
\Theta_{BJ}
=\Theta_G+\Theta_{m,+}+\Theta_{m,-}+\theta_A,
\]

where `theta_A` is the matter-induced momentum shift from any physical `K`-dependence of the readouts. Then

\[
\Omega_{BJ}=d\Theta_{BJ}
\]

up to the project's fixed sign convention.

Suppose the **pre-Legendre matter block** is exactly deck-covariant under sheet exchange plus the appropriate time-orientation/CPT map. Then the induced Legendre transformation is functorial: the transformed Poincare-Cartan form obeys

\[
\boxed{
\mathscr J_i^*\Theta_{BJ,\tau i}
=-\Theta_{BJ,i}+dF_i
}
\]

for a possible generating/boundary function `F_i`.

Differentiating gives

\[
\boxed{
\mathscr J_i^*\Omega_{BJ,\tau i}
=-\Omega_{BJ,i}.
}

**Status:** `PROVED_HERE` as a general Legendre/Poincare-Cartan consequence of exact deck covariance of the pre-Legendre action; verifying the premise for a complete realistic matter model remains `CONJECTURE`.

Hence `Omega_mix` and `H_mix` must be tested as one inherited structure, not as independent correction terms.

---

## 8. Classical symmetric-matter block: the matter defect cancels before and after Legendre transform

For two identical independent classical matter sectors with the appropriate orientation-reversal map `Theta_m`, the earlier cross-time calculation proved that the ordinary matter Hamiltonians exchange exactly under the full deck map.

If the pre-Legendre action is deck-covariant, Section 7 extends this cancellation to the momentum-shift/Legendre terms as well: the matter contribution to the transport cocycle `K_u` is a deck-exchanged pair and cancels, modulo the exact generating/boundary term `F_i`.

Thus

\[
\boxed{
K_u^{matter}=0
\quad\text{mod exact/boundary}
}
\]

for the symmetric classical matter benchmark.

**Status:** `PROVED_HERE` conditional on exact deck covariance of the full pre-Legendre matter block; this is established for the simple T-invariant toy sector but not yet for the full Standard Model/CPT implementation.

This explains why the gravitational sheet transport can remain a functional of the gravitational parent state rather than acquiring independent matter Cauchy data.

---

## 9. Hard 2PM check already satisfies the anti-symplectic premise

On the reduced hard/nonzero-mode gravitational block, previous work established:

1. the linear fold
   \[
   (Q,P)\mapsto(-Q,+P)
   \]
   is anti-symplectic;
2. its 2PM nonlinear dressing can be generated by a canonical transformation `exp(X_G3)`;
3. conjugating an anti-symplectic involution by a symplectomorphism preserves anti-symplecticity;
4. cross-time transport by the exact GR symplectic flow also preserves anti-symplecticity.

Therefore the compact-support hard gravitational candidate satisfies

\[
\boxed{R_i^*\Omega_G=-\Omega_G}
\]

through the tested 2PM construction, and formally at every order generated purely by symplectic transport from the initial anti-symplectic relation.

**Status:** `PROVED_HERE` for the tested hard construction; global existence and boundary completion remain open.

So the proposed `delta alpha_N` test cannot falsify the already-constructed hard 2PM fold merely through a local failure of symplectic closedness.

---

## 10. Curvature of the transport Hamiltonians

Because `J_i` is a family over embeddings, its right-trivialized velocities obey a Maurer-Cartan-type identity. Schematically,

\[
\boxed{
\delta_uV_v-\delta_vV_u-[V_u,V_v]-V_{[u,v]_{Emb}}=0
}
\]

when the family is path-independent as an actual map over the embedding groupoid.

**Status:** `PROVED_HERE` as the integrability identity of a map-valued family; descriptor/state-dependent anchor terms must be included in `[u,v]_{Emb}`.

With

\[
V_u=X_{K_u},
\]

this becomes

\[
\boxed{
X_{\mathcal C(u,v)}=0,
}
\]

where the transport curvature is schematically

\[
\boxed{
\mathcal C(u,v)
=\delta_uK_v-\delta_vK_u
+\{K_u,K_v\}
-K_{[u,v]_{Emb}}
+\text{anchor-reaction terms}.
}
\]

Therefore `C(u,v)` can only be a phase-space constant/controlled boundary charge when an honest smooth deck family exists.

**Status:** `PROVED_HERE` locally.

This is the invariant form of the scalar-scalar/refoliation closure test.

---

## 11. The apparent circularity is real and must be stated

Sections 3--10 are conditional statements:

- if an anti-symplectic deck family exists on the corrected phase space, local Hamiltonicity follows;
- if it is a genuine family over embeddings, its curvature vanishes modulo central/boundary terms.

One must therefore **not** claim that the parent scalar constraint has been constructed from these identities alone.

The actual unsolved problem is existence/self-consistency:

\[
\boxed{
\text{construct }\mathscr J_i
\text{ from the physical Born/deck/readout geometry without already assuming the desired parent first-class flow.}
}
\]

**Status:** `CONJECTURE` as the remaining completion problem.

The tautological construction

\[
\mathscr J_j
=U_{\tau j\leftarrow\tau i}^{BJ}
\mathscr J_i
U_{i\leftarrow j}^{BJ}
\]

is not a proof if the very existence of `U^{BJ}` depends on the unknown first-class scalar generator.

**Status:** `PROVED_HERE` as a logical non-circularity requirement.

---

## 12. Corrected P0 falsifier

The previous P0 wording emphasized

\[
\delta\alpha_N\stackrel{?}=0.
\]

Inside the anti-symplectic-family class, this condition is automatically local once the corrected `Omega_BJ` is used.

The sharper falsifier is now:

\[
\boxed{
\text{Can the physical readout/deck construction itself be made anti-symplectic on }\Omega_{BJ}
\text{ and integrated over arbitrary compact-support embedding deformations?}
}
\]

with the forced transport curvature

\[
\boxed{\mathcal C(u,v)}
\]

required to be only Diff/Gauss/controlled boundary.

A nonzero **physical compact-support** component of `C(u,v)` for an explicitly constructed readout is the decisive local no-go.

**Status:** `PROVED_HERE` as the corrected criterion.

---

## 13. Immediate research consequence

Do not separately calculate `Omega_mix` closedness and then separately calculate a scalar bracket for a candidate already known to arise from a deck-covariant Poincare-Cartan action. That duplicates the same geometry.

The next useful explicit benchmark is narrower:

1. take the compact-support two-KG one-gravity model;
2. use the already-fixed 1PM odd readout plus the York/homological 2PM hard reconstruction in a local chart;
3. build the full Poincare-Cartan form including the induced momentum shift;
4. apply the full cross-sheet exchange to it;
5. test directly whether
   \[
   \mathscr J^*\Theta_{BJ}=-\Theta_{BJ}+dF
   \]
   holds through the first nontrivial mixed gravity-matter order.

Failure leaves a genuine compact-support obstruction. Success proves the Legendre/Moser sector is deck-compatible at that order and moves P0 to the next curvature/global step.