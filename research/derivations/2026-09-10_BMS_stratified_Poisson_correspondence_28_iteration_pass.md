# BMS hard/soft sign split as a stratified Poisson correspondence — 28 iterations

**Date:** 2026-09-10

## Executive result

An earlier boundary analysis established a genuine obstruction: in the minimal extended BMS phase-space description, the hard radiative block transforms anti-Poisson under the Janus/PT fold, whereas the soft canonical block transforms Poisson.  Therefore one naive global map cannot be uniformly symplectic or anti-symplectic on the full hard+soft phase space.

This pass asks what mathematical object **does** naturally carry such mixed character.

The answer is not a single Poisson automorphism.  On a decoupled product model

\[
\mathcal P=\mathcal P_h\times\mathcal P_s,
\qquad
\Pi=\Pi_h+\Pi_s,
\]

with hard map `J_h` anti-Poisson and soft map `J_s` Poisson, the product map

\[
J=(J_h,J_s)
\]

is exactly a **Poisson isomorphism between two different Poisson structures**:

\[
\boxed{
J_*\Pi
=-\Pi_h+\Pi_s
=:\Pi'.
}
\]

Thus

\[
\boxed{
J:(\mathcal P,\Pi)\longrightarrow(\mathcal P,\Pi')
}
\]

is a legitimate Poisson correspondence even though it is neither Poisson nor anti-Poisson as a self-map of `(P,Pi)`.

This suggests a mathematically cleaner global architecture for the boundary sector: the two Janus sheets should be regarded as **two Poisson objects/fibers with different blockwise orientations**, related by an isomorphism, rather than forcing one uniform symplectic sign on a single extended BMS phase space.

This does not solve the physical BMS problem yet.  The real BMS phase space can have hard-soft/corner coupling.  If the Poisson tensor contains a mixed block

\[
\Pi_{hs},
\]

then under a block map `J=(J_h,J_s)` the transformed mixed bivector must satisfy its own compatibility law.  In local product coordinates, if the linearized hard and soft tangent maps are `A_h,A_s`, then

\[
\boxed{
\Pi_{hs}'
=(A_h\otimes A_s)\Pi_{hs}
}
\]

with the appropriate antisymmetrization/index convention.  There is no reason for this block to equal either `+Pi_hs` or `-Pi_hs` automatically.

Therefore the next **global BMS falsifier** is sharply identified:

\[
\boxed{
\text{compute the actual hard-soft/corner cross Poisson structure and test whether it transforms into a consistent target Poisson tensor.}
}
\]

If the transformed bivector fails the Jacobi identity or cannot be assigned consistently to the opposite sheet/boundary fiber while retaining the published JSG translation/Lorentz grading, the stratified Poisson completion fails.

If it passes, the prior “uniform symplectic character” no-go is no longer an obstruction to a two-object/source-target boundary correspondence; it only refutes the stronger one-object automorphism picture.

---

# Iteration 1 — Recall the established hard/soft characters

Previous boundary work found, in the minimal standard extended BMS structure:

\[
\boxed{J_h^*\Omega_h=-\Omega_h}
\]

for the hard radiative block, while

\[
\boxed{J_s^*\Omega_s=+\Omega_s}
\]

for the soft canonical block.

**Status:** previous `PROVED_HERE` in the declared BMS model.

---

# Iteration 2 — Uniform global character is impossible

If one asks for one scalar `epsilon=+/-1` such that

\[
J^*\Omega=\epsilon\Omega
\]

on both nondegenerate blocks, hard requires `epsilon=-1` and soft requires `epsilon=+1`.

Contradiction.

**Status:** previous `REFUTED` result, restated.

---

# Iteration 3 — Replace automorphism question by morphism question

A map need not preserve one Poisson tensor to define a useful geometric equivalence.  It may map one Poisson manifold to another.

Let

\[
(\mathcal P_+,\Pi_+),
\qquad
(\mathcal P_-,\Pi_-)
\]

be two boundary Poisson objects and seek

\[
J_*\Pi_+=\Pi_-.
\]

**Status:** `KNOWN_THEOREM` / definition of Poisson map/isomorphism between different Poisson manifolds.

---

# Iteration 4 — Decoupled product model

Take

\[
\mathcal P=\mathcal P_h\times\mathcal P_s,
\]

\[
\boxed{\Pi=\Pi_h+\Pi_s}
\]

with vanishing hard-soft cross brackets.

**Status:** model assumption used to isolate the algebraic issue.

---

# Iteration 5 — Hard anti-Poisson map

By definition,

\[
\boxed{(J_h)_*\Pi_h=-\Pi_h.}
\]

**Status:** previous `PROVED_HERE` in the hard fold.

---

# Iteration 6 — Soft Poisson map

Likewise,

\[
\boxed{(J_s)_*\Pi_s=+\Pi_s.}
\]

**Status:** previous `PROVED_HERE` in the soft canonical fold.

---

# Iteration 7 — Product pushforward

For

\[
J=(J_h,J_s),
\]

linearity of pushforward gives

\[
J_*\Pi
=(J_h)_*\Pi_h+(J_s)_*\Pi_s.
\]

Therefore

\[
\boxed{J_*\Pi=-\Pi_h+\Pi_s.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Define target Poisson structure

Set

\[
\boxed{\Pi':=-\Pi_h+\Pi_s.}
\]

Because the blocks Poisson-commute in the product model and each is Poisson, `Pi'` is also a Poisson bivector.

**Status:** `PROVED_HERE` in the decoupled product model.

---

# Iteration 9 — Exact two-object isomorphism

Thus

\[
\boxed{J:(\mathcal P,\Pi)\to(\mathcal P,\Pi')}
\]

is a Poisson isomorphism whenever `J_h,J_s` are individually invertible.

**Status:** `PROVED_HERE`.

It is neither a Poisson nor anti-Poisson **automorphism** of `(P,Pi)` unless one block is absent/degenerate.

---

# Iteration 10 — What the old no-go really says

The previous BMS no-go therefore refutes

\[
\boxed{\text{one extended phase space + one uniform symplectic sign automorphism}}
\]

but not

\[
\boxed{\text{two Poisson fibers/objects related by a blockwise-oriented Poisson isomorphism}.}
\]

**Status:** `PROVED_HERE` scope correction/clarification.

No previous no-go is erased; its hypothesis is sharpened.

---

# Iteration 11 — Relation to the project’s stratified-groupoid conjecture

The claims ledger already conjectured that the global Layer-I object may be a stratified/fibered reduced groupoid over boundary/charge strata rather than one uniform symplectic manifold.

The two-object calculation above provides a concrete mathematical reason for that conjecture.

**Status:** `PROVED_HERE` as supporting construction in the decoupled model; global BMS application remains `CONJECTURE`.

---

# Iteration 12 — Include a mixed hard-soft bivector

Now let the real Poisson structure have

\[
\boxed{\Pi=\Pi_h+\Pi_s+\Pi_{hs}.}
\]

Here `Pi_hs` denotes all cross hard-soft/corner brackets.

**Status:** general decomposition/definition.

---

# Iteration 13 — Linearized block transformation

In local split coordinates, let the derivative of the sheet map be block diagonal for the moment,

\[
DJ=A_h\oplus A_s.
\]

Then the cross bivector transforms tensorially:

\[
\boxed{
\Pi'_{hs}
=(A_h\otimes A_s)\Pi_{hs}
}
\]

with antisymmetrization implicit.

**Status:** `PROVED_HERE` from bivector pushforward.

---

# Iteration 14 — No universal plus/minus character for the mixed block

Knowing only

\[
A_h\Pi_hA_h^T=-\Pi_h,
\qquad
A_s\Pi_sA_s^T=+\Pi_s
\]

does not determine the sign/eigencharacter of

\[
(A_h\otimes A_s)\Pi_{hs}.
\]

**Status:** `PROVED_HERE`.

Therefore one must compute the cross block explicitly; assigning it a guessed sign is unjustified.

---

# Iteration 15 — Jacobi couples the blocks

For the full bivector to be Poisson,

\[
[\Pi,\Pi]_S=0
\]

where `[ , ]_S` is the Schouten bracket.

Expanding gives self and cross compatibility equations among `Pi_h,Pi_s,Pi_hs`.

**Status:** `KNOWN_THEOREM`.

Thus an arbitrary transformed mixed block cannot be chosen independently.

---

# Iteration 16 — Pushforward preserves Jacobi automatically if the source map is a diffeomorphism

If `J` is an actual smooth diffeomorphism of the full boundary manifold and one **defines**

\[
\Pi_-:=J_*\Pi_+,
\]

then

\[
[\Pi_-,\Pi_-]_S=J_*[\Pi_+,\Pi_+]_S=0.
\]

**Status:** `KNOWN_THEOREM` / naturality of Schouten bracket.

So Jacobi itself is not an obstruction if a full smooth boundary map already exists.

The real problem is whether the required hard/soft/JSG transformations are restrictions of one such smooth map on the physical constrained/corner-matched phase space.

---

# Iteration 17 — Correct global BMS existence question

The boundary completion problem is therefore:

\[
\boxed{
\text{Does there exist a smooth invertible }J_{BMS}
\text{ whose restrictions reproduce the established hard and soft maps and the JSG charge grading?}
}
\]

**Status:** `PROVED_HERE` reformulation.

If yes, define the minus Poisson tensor by pushforward. If no, the stratified correspondence fails.

---

# Iteration 18 — Corner matching is the likely obstruction locus

Hard radiative and soft variables are not independent arbitrary coordinates once matching conditions, memory relations and boundary corners are imposed.

**Status:** `KNOWN_THEOREM` generically in asymptotic gravity; exact chosen phase-space implementation remains model dependent.

Therefore the hard/soft product construction may fail precisely because `J_h x J_s` does not preserve the physical matching submanifold.

**Status:** `CONJECTURE` as the likely Born–Janus obstruction locus.

---

# Iteration 19 — Constraint-submanifold preservation criterion

Let the physical boundary phase space be cut out inside a larger product by constraints

\[
F_A(h,s)=0.
\]

A candidate block map descends only if

\[
\boxed{F_A(J_hh,J_ss)=0}
\]

whenever `F_A(h,s)=0`.

**Status:** `PROVED_HERE` elementary necessity.

Failure is a sharp no-go independent of symplectic-sign rhetoric.

---

# Iteration 20 — Infinitesimal tangent criterion

At a regular matching surface, let `DF` be the constraint differential.  The map preserves the tangent space only if

\[
\boxed{DF\,DJ\,v=0\quad\forall v\in\ker DF.}
\]

Equivalently `DJ(ker DF) subset ker DF`.

**Status:** `PROVED_HERE`.

This is the cheapest boundary test before nonlinear charge algebra calculations.

---

# Iteration 21 — Memory relation as a natural test class

The earlier project result found hard shear odd while the soft Goldstone/memory block is even under the conjugated supertranslation structure.

Status: previous `PROVED_HERE` in the adopted BMS model.

Any physical matching relation connecting net hard news flux/shear change to soft memory must therefore be checked with both transformations simultaneously.

**Status:** `PROVED_HERE` as necessary next test; explicit full relation `OPEN`.

---

# Iteration 22 — Translation subalgebra remains special

The earlier BMS audit found the naive odd grading survives on the four ordinary translations even though it fails uniformly on all supertranslations.

Status: previous `PROVED_HERE`.

Thus the Poincare translation/Lorentz sector can remain consistent while genuinely angle-dependent soft modes require the two-object/stratified treatment.

**Status:** `PROVED_HERE` synthesis.

---

# Iteration 23 — JSG does not by itself specify full BMS grading

The published JSG target concerns the Poincare-like momentum/Lorentz generators, not a complete infinite-dimensional BMS soft/corner representation.

**Status:** `SOURCE_JANUS` for the finite JSG grading; absence of a published complete BMS extension is a source-scope statement to be checked against the corpus before any stronger historical claim.

Therefore the BMS extension constructed here belongs to **our completion program**, not published Janus.

---

# Iteration 24 — Minimal global architecture candidate

The mathematically minimal surviving boundary picture is

\[
\boxed{
(\mathcal P_+,\Pi_+)
\xrightarrow{\ J_{BMS}\ }
(\mathcal P_-,\Pi_-:=J_*\Pi_+),
}
\]

with hard, soft and Coulomb subbundles carrying different local characters after trivialization.

**Status:** `CONJECTURE` as the Born–Janus global boundary architecture.

No new bulk gravitational phase space is implied by using two boundary fibers as source/target objects.

---

# Iteration 25 — Relation to one bulk parent phase space

A single bulk parent phase space may possess multiple boundary charts/readout fibers without acquiring a second bulk canonical pair, provided their data are constrained/readout images of the same parent solution.

**Status:** `PROVED_HERE` as a geometric/DOF distinction already used in the Møller scattering graph.

Thus the boundary two-object picture is compatible in principle with one bulk graviton.

---

# Iteration 26 — Sharp next BMS calculation

Choose one explicit standard extended BMS phase-space convention and write:

- hard shear/news variables;
- soft Goldstone/supertranslation pair;
- corner/matching constraints;
- full symplectic or Poisson form including cross/corner terms.

Then apply the already-derived hard odd / soft even map and test preservation of the matching constraint tangent space.

**Status:** `PROVED_HERE` as the minimal discriminating protocol.

---

# Iteration 27 — Possible outcomes

If the physical matching surface is preserved, define `Pi_- = J_*Pi_+`; the mixed-character sign problem is resolved geometrically as a two-object Poisson isomorphism.

**Status:** `CONJECTURE` until explicit BMS matching test.

If it is not preserved for any allowed corner adjustment consistent with JSG Poincare grading, the proposed stratified boundary completion is `REFUTED` in that asymptotic model.

**Status:** `PROVED_HERE` as falsification criterion.

---

# Iteration 28 — Global frontier

The previous statement

\[
\text{“hard anti-Poisson + soft Poisson = obstruction”}
\]

must now be read precisely as

\[
\boxed{
\text{obstruction to a uniform one-object automorphism, not yet to a source-target Poisson correspondence.}
}
\]

The next global calculation is not another sign count.  It is the **corner/memory matching-surface preservation test**.

**Status:** `PROVED_HERE` scope refinement.

---

## Status ledger

### `PROVED_HERE`

- In a decoupled hard+soft product, hard anti-Poisson and soft Poisson maps combine into a Poisson isomorphism from `Pi_h+Pi_s` to `-Pi_h+Pi_s`.
- The previous uniform-character no-go does not by itself refute a two-object/source-target Poisson correspondence.
- With a hard-soft cross bivector, its transformation is an independent tensorial block and no universal sign follows from the diagonal blocks.
- A full smooth diffeomorphism automatically transports Jacobi; the true existence issue is preservation of the physical matching/corner submanifold.
- Tangent preservation `DJ(ker DF) subset ker DF` is a sharp first boundary test.

### `KNOWN_THEOREM`

- Poisson isomorphisms between distinct Poisson manifolds.
- Schouten-bracket characterization of Poisson bivectors and naturality under diffeomorphisms.

### `SOURCE_JANUS`

- Finite JSG target grading `P^mu` odd and `J^{mu nu}` even.

### `REFUTED`

- “Different hard/soft symplectic characters alone refute every possible global two-sheet boundary correspondence.”
- The older, narrower statement “one uniform Poisson/anti-Poisson automorphism on the minimal extended BMS phase space” remains `REFUTED`.

### `CONJECTURE`

- A smooth source-target BMS map exists that preserves the physical corner/memory matching surface and induces the required blockwise target Poisson tensor.

### `OPEN`

- Explicit corner/memory matching preservation.
- Hard-soft cross Poisson block.
- Full Wald–Zoupas flux/charge balance under the source-target map.
