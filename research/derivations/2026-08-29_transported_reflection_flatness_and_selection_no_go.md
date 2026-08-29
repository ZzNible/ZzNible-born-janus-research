# Transported reflection: vacuum refoliation flatness and the real selection obstruction

**Date:** 2026-08-29

This pass deliberately asks whether the newly proposed refoliation-curvature computation is actually an independent test. The answer is important: **in vacuum, once the sheet map is defined by exact parallel transport with the GR constraints, the local refoliation curvature vanishes modulo gauge essentially by construction.** The genuinely nontrivial problem is therefore not local HDA closure in vacuum, but the selection of the initial/boundary involution and its extension to matter.

All statuses follow the project convention.

---

## 1. Setup: phase-space bundle over Cauchy embeddings

Let `P_Sigma` denote the reduced/gravity phase space associated with a Cauchy embedding `Sigma`. The GR constraints generate the standard hypersurface-deformation transport between nearby embeddings. Denote the corresponding covariant derivative by

\[
\nabla_u,
\]

where `u=(N,N^i)` is a hypersurface-deformation descriptor.

Its curvature is

\[
\mathcal F(u,v)
:=[\nabla_u,\nabla_v]
-\nabla_{[u,v]_{HDA}}.
\]

For GR, the first-class HDA implies that `F` is vertical/pure gauge (plus controlled boundary terms) on the constraint surface.

**Status:** `KNOWN_THEOREM` in canonical GR, with the usual regularity/boundary qualifications.

---

## 2. Endomorphism transport

Let `R_Sigma` be a sheet involution acting on the gravitational phase space over `Sigma`. The natural induced connection on phase-space endomorphisms is

\[
\boxed{
\nabla_u^{End}\mathcal R
:=\nabla_u\circ\mathcal R
-\mathcal R\circ\nabla_u.
}
\]

Parallel transport means

\[
\boxed{\nabla_u^{End}\mathcal R=0.}
\]

Equivalently, along a finite path `gamma` from `Sigma_0` to `Sigma`,

\[
\boxed{
\mathcal R_\Sigma
=U_\gamma\,\mathcal R_{\Sigma_0}\,U_\gamma^{-1},
}
\]

where `U_gamma` is the exact GR evolution/constraint transport.

**Status:** `PROVED_HERE`.

---

## 3. Curvature on the transported involution

The curvature induced on endomorphisms is

\[
\boxed{
\mathcal F^{End}(u,v)\mathcal R
=[\mathcal F(u,v),\mathcal R].
}
\]

This follows directly from the commutator connection.

If the original GR curvature is only a diagonal Diff/Gauss transformation on shell and `R` is gauge-equivariant under that same parent gauge action, then

\[
[\mathcal F(u,v),\mathcal R]\approx0
\]

modulo boundary terms.

Hence

\[
\boxed{
\mathcal F^{End}(u,v)\mathcal R\approx0.
}
\]

**Status:** `PROVED_HERE`.

This is the exact abstract version of the lower-order York cancellation found earlier.

---

## 4. Consequence: the planned vacuum refoliation test is not an independent obstacle

If `R_Sigma` is **defined by exact GR parallel transport** from a gauge-equivariant initial involution, then local path independence under refoliation follows from the GR HDA itself, modulo gauge/boundary.

Therefore computing higher and higher York coefficients of

\[
[\nabla_N,\nabla_M]\mathcal R
-\nabla_{[N,M]_{HDA}}\mathcal R
\]

in vacuum would only perturbatively re-derive an identity already guaranteed by the transport construction.

**Status:** `PROVED_HERE`.

### Strategic correction

The proposed “next decisive test = vacuum refoliation curvature of the transported readout” is therefore downgraded. It remains useful as a check of an approximate truncation, but it is not the fundamental no-go test for the exact transported construction.

---

## 5. Exact vacuum construction is mathematically cheap

Let `R_0` be **any** gauge-equivariant local involution on one reference reduced phase space. Define

\[
\mathcal R_\Sigma
=U_{\Sigma\leftarrow\Sigma_0}
\mathcal R_0
U_{\Sigma_0\leftarrow\Sigma}.
\]

Then automatically:

\[
\mathcal R_\Sigma^2=I,
\]

and if `R_0` is anti-symplectic,

\[
\mathcal R_\Sigma^*\Omega_\Sigma=-\Omega_\Sigma.
\]

Moreover the two vacuum readouts obtained from `z` and `R_Sigma z` both lie on exact GR vacuum trajectories.

**Status:** `PROVED_HERE`.

This is good for consistency but reveals a new problem: the vacuum Einstein equations plus one-Diff covariance do **not** select the Janus sheet relation. They transport whatever initial involution was supplied.

---

## 6. Vacuum dynamics cannot determine the initial sheet map

Let `R_0` and `R'_0` be two distinct gauge-equivariant anti-symplectic involutions with the same linear tangent on the chosen background. Their transported families

\[
R_\Sigma=U R_0 U^{-1},
\qquad
R'_\Sigma=U R'_0 U^{-1}
\]

both satisfy the same exact vacuum transport and HDA/refoliation identities.

Thus the Einstein/HDA dynamics cannot distinguish them.

**Status:** `PROVED_HERE`.

So a full Born-Janus theory needs an **extra selection principle** specifying the initial/boundary involution. This principle cannot be obtained from vacuum GR evolution alone.

---

## 7. JSG charge grading is insufficient to select the full radiative involution

The JSG/deck data constrain asymptotic generators by

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
\]

These are finitely many charge constraints on an infinite-dimensional radiative phase space.

Even fixing the action on all ten Poincare charges does not determine the action on the infinitely many radiative modes. Distinct gravitational wave configurations can share the same total Poincare charges, so a prescription for the charges alone cannot specify how each radiative datum is mapped.

Therefore

\[
\boxed{
\text{JSG charge grading alone does not determine }R_0
\text{ on the full radiative phase space.}
}
\]

**Status:** `PROVED_HERE` as an underdetermination statement.

This does not diminish the JSG result: it fixes a necessary boundary grading. It is simply not a complete sheet-map definition.

---

## 8. Existing BMS result sharpens the boundary problem

Earlier project work established that, on the minimal extended BMS phase space, the PT/JSG fold is anti-symplectic on the hard radiative block but symplectic on the soft Goldstone block. Therefore no single globally canonical or anti-canonical PT/JSG map exists on that minimal hard+soft phase space.

**Status:** `REFUTED` for a naive global anti-symplectic BMS-complete sheet map in the minimal extended phase space (existing project result).

Hence an asymptotic selection principle has only a few surviving forms:

1. fix/quotient the soft frame and define `R_0` only on the hard reduced block;
2. add a controlled boundary/edge structure that repairs the hard/soft symplectic grading;
3. use a different global topological/deck construction whose reduced action reproduces the JSG charges without requiring one uniform anti-symplectic BMS map.

The first is the minimal perturbative option. The second and third require additional structure.

---

## 9. A clean vacuum Born-Janus skeleton

The strongest vacuum construction currently supported is therefore:

1. choose one physical GR phase space;
2. choose one reference surface/boundary sector;
3. specify a gauge-equivariant initial sheet involution `R_0` satisfying:
   - physical tangent `(Q,P)->(-Q,+P)` near the common vacuum;
   - JSG grading on asymptotic Poincare charges;
   - appropriate hard/soft boundary treatment;
4. transport it exactly by the parent GR constraints:

\[
\boxed{
R_\Sigma=U_{\Sigma\leftarrow\Sigma_0}
R_0
U_{\Sigma_0\leftarrow\Sigma};
}
\]

5. define

\[
\boxed{
g_+[z]=E_\Sigma[z],\qquad
g_-[z]=E_\Sigma[R_\Sigma z].}
\]

Then vacuum Einstein evolution, involutivity, anti-symplecticity and local refoliation consistency are automatic modulo the stated gauge/boundary assumptions.

**Status:** `PROVED_HERE` as a vacuum construction conditional on a chosen `R_0`.

It is not yet a predictive Born-Janus theory because `R_0` is not uniquely selected.

---

## 10. Matter is now the genuine local dynamical frontier

The above simplification works cleanly because vacuum transport uses the known GR constraint flow.

With two independent matter sectors, the parent gravitational vector field depends on matter stresses. If the readout relation is still transported dynamically, one must decide what transports it:

- pure GR vacuum flow;
- the full interacting Born-Janus flow;
- or a boundary/scattering transport law.

Using only vacuum GR transport will generically fail to incorporate the nonlinear matter backreaction required by the coupled Janus equations.

Using the full interacting flow produces a coupled problem because the Hamiltonian depends on `g_-`, hence on `R`, while the evolution of `R` depends on the Hamiltonian flow.

Schematically,

\[
\boxed{
H_{BJ}[R]
=H_G
+H_m^+[E(z)]
+H_m^-[E(Rz)],
}
\]

and

\[
\boxed{
\partial_tR
=X_{H_{BJ}[R]}\circ R
-DR\,X_{H_{BJ}[R]}.
}
\]

**Status:** `PROVED_HERE` as the structural self-consistency equation; local/global existence is `CONJECTURE`.

This is the first genuinely new dynamical equation not already guaranteed by GR HDA.

---

## 11. Does `R` become a new degree of freedom?

If `R_0` is fixed once and for all by the theory and `R_t` is uniquely slaved to the transport equation, then no new local canonical pair is introduced. `R` is a derived nonlocal functional/history object.

If instead `R_0` is arbitrary initial functional data, then the theory acquires a huge extra functional freedom even though it is not written as a local canonical field.

Therefore the “one gravitational phase space” claim is predictively meaningful only if the selection principle fixes `R_0` up to gauge/boundary equivalence.

**Status:** `PROVED_HERE`.

---

## 12. Updated no-go / target

### No-go

The following package is insufficient as a complete theory:

\[
\boxed{
\text{vacuum GR dynamics}
+\text{JSG action on ten charges}
+\text{unspecified transported involution}.
}
\]

It leaves infinitely many inequivalent radiative sheet maps.

**Status:** `REFUTED` as a unique/predictive completion.

### Minimal surviving target

A predictive one-phase-space Born-Janus completion now needs two additional achievements:

1. **selection theorem:** derive `R_0` from Born/soldering/deck/boundary geometry rather than choose it arbitrarily;
2. **matter transport theorem:** show that the coupled implicit evolution of `(z,R)` exists, is gauge/refoliation consistent, and introduces no independent local Cauchy data.

The second item is the next local dynamical calculation. The first is the next structural/geometric calculation.

---

## 13. Strategic consequence

Do not spend another pass computing vacuum York refoliation coefficients merely to test exact transported `R`: exact HDA transport already makes those coefficients close modulo gauge.

The next useful work should instead attack the **matter-coupled transport equation** and, in parallel, ask whether inverse soldering/Born geometry can provide a non-arbitrary `R_0` on one slice/boundary.

This is a genuine narrowing of the research program rather than another local repair.