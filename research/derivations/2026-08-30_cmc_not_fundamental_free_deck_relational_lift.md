# CMC is not a fundamental selector: free deck and relational embedding lift

**Date:** 2026-08-30

This pass tests whether the currently useful CMC/York midpoint can be promoted from a perturbative/reduced construction tool to the **fundamental global definition** of the Born-Janus sheet relation.

It cannot, under the intended broad one-parent GR architecture. Two independent reasons force a correction:

1. a nontrivial deck transformation of a connected covering acts freely, so a base-space deck is not literally a pointwise reflection with a fixed midpoint locus;
2. vacuum GR contains maximal globally hyperbolic spacetimes with **no CMC Cauchy surface at all**.

The correct invariant object is therefore not a preferred CMC midpoint, but a **deck-equivariant relation over the groupoid of Cauchy embeddings**. CMC/York remains a highly useful local gauge/reconstruction chart where it exists.

All statuses use the canonical project vocabulary.

---

## 1. Nontrivial deck transformations of connected covers are fixed-point free

Let

\[
\pi:\widetilde M\to M
\]

be a connected covering and let

\[
\tau:\widetilde M\to\widetilde M
\]

be a deck transformation.

A standard covering-space theorem says that a deck transformation is uniquely determined by the image of one point. In particular, if

\[
\tau(\tilde x)=\tilde x
\]

for one point of a connected cover, then `tau` is the identity transformation.

Therefore any **nontrivial** deck transformation satisfies

\[
\boxed{\operatorname{Fix}(\tau)=\varnothing.}
\]

**Status:** `KNOWN_THEOREM`.

For a connected twofold cover, the nontrivial `Z2` deck therefore acts freely.

---

## 2. Three notions of “midpoint” must be separated

The project has used “midpoint” in several mathematically different senses. They must not be identified.

### A. Base-space deck fixed point

A point `x in M~` satisfying `tau x=x`.

For a nontrivial deck of a connected genuine cover this does not exist.

**Status:** `KNOWN_THEOREM` by Section 1.

### B. Setwise invariant hypersurface

A hypersurface `Sigma` may satisfy

\[
\tau(\Sigma)=\Sigma
\]

while every point is paired with a distinct point on the same hypersurface.

This is compatible with a free deck.

**Status:** `PROVED_HERE` as a logical distinction.

### C. Fixed locus of the fiber/phase-space involution

An anti-symplectic fiber map `R` can possess a Lagrangian fixed submanifold in reduced phase space even when the base deck has no fixed points.

**Status:** `KNOWN_THEOREM` locally for anti-symplectic involutions with nonempty fixed locus; distinction from the base deck is `PROVED_HERE`.

### Consequence

The phrase “the CMC midpoint is the fixed locus of the Janus deck” is too strong and in a genuine connected cover can be false literally. At most, a `K=0` or York-time-zero slice may be a **setwise paired slice** or a convenient gauge representative for the fiber relation.

**Status:** `REFUTED` for the blanket identification of all three notions.

---

## 3. A global deck-odd real clock is topologically constrained

Suppose there is a continuous scalar

\[
T:\widetilde M\to\mathbb R
\]

with

\[
\boxed{T(\tau x)=-T(x).}
\]

If `T` were nowhere zero, then

\[
\widetilde M_+=\{T>0\},\qquad
\widetilde M_-=\{T<0\}
\]

would be two disjoint nonempty open subsets whose union is `M~`; each is also closed in `M~` because there is no zero set. Hence `M~` would be disconnected.

Therefore on a **connected** twofold cover,

\[
\boxed{
T\circ\tau=-T
\quad\Longrightarrow\quad
T^{-1}(0)\neq\varnothing
}
\]

for every continuous deck-odd real clock `T`.

**Status:** `PROVED_HERE`.

The zero set need not contain fixed points of `tau`; it is only setwise invariant and its points occur in deck pairs.

**Status:** `PROVED_HERE`.

This clarifies the geometry behind a possible `tau_Y -> -tau_Y` representation: `tau_Y=0` need not be a branch/fixed surface.

---

## 4. CMC slices do not exist in all vacuum GR spacetimes

Chrusciel, Isenberg and Pollack constructed spatially compact maximal globally hyperbolic **vacuum** spacetimes with no constant-mean-curvature spacelike Cauchy surfaces, using local gluing of vacuum initial data.

Reference:

Piotr T. Chrusciel, James Isenberg, Daniel Pollack,
*Gluing Initial Data Sets for General Relativity*, Phys. Rev. Lett. **93**, 081101 (2004), DOI 10.1103/PhysRevLett.93.081101; expanded construction in *Initial data engineering*, Commun. Math. Phys. **257** (2005) 29--42.

**Status:** `KNOWN_THEOREM`.

Earlier non-vacuum examples were given by Bartnik; the vacuum examples are sufficient for the present conclusion.

---

## 5. Universal CMC-midpoint completion is refuted

Assume a candidate Born-Janus completion requires, for every admissible parent gravitational solution,

1. a CMC Cauchy slice;
2. the sheet relation to be initialized/defined there;
3. the rest of the readout to be obtained by transport away from that slice.

The vacuum spacetimes of Chrusciel-Isenberg-Pollack satisfy the ordinary vacuum Einstein equations but possess no CMC Cauchy surface.

Therefore such a construction is undefined on those valid parent-GR solutions.

Hence

\[
\boxed{
\text{“global CMC/York midpoint is a universal fundamental definition of the sheet map”}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

if the intended parent solution class contains generic vacuum GR solutions.

**Status:** `REFUTED` under that solution-class assumption.

This does **not** refute using CMC/York on the large and important class of spacetimes where it exists.

---

## 6. Minimal correction: CMC/York is a chart, not the ontology

The hard 2PM York/Lichnerowicz calculations remain valid. What changes is their interpretation.

CMC/York should be treated as

\[
\boxed{
\text{a regular reduced gauge/reconstruction chart where available,}
}
\]

not as

\[
\boxed{
\text{the globally defining physical midpoint structure of the theory.}
}
\]

**Status:** `PROVED_HERE` as the minimal logical correction after Section 5.

The already-derived York common scalar, TT graph, clocks and pull-over benchmarks remain useful local representatives of a more invariant relation.

---

## 7. Replace `t -> -t` by a relation over Cauchy embeddings

Let `Emb` denote the groupoid/category of admissible Cauchy embeddings of an abstract Cauchy manifold into the parent spacetime/cover.

For each embedding

\[
i:\Sigma\hookrightarrow\widetilde M,
\]

let

\[
\mathcal P_i
\]

be the gravitational Cauchy-data phase space on that embedding.

The deck induces a paired embedding

\[
\boxed{\tau i:=\tau\circ i.}
\]

The invariant sheet object should be a family

\[
\boxed{
\mathscr R_i:\mathcal P_i\to\mathcal P_{\tau i}
}
\]

satisfying the deck-involution law

\[
\boxed{
\mathscr R_{\tau i}\circ\mathscr R_i=I.
}
\]

**Status:** `PROVED_HERE` as the coordinate-free algebraic replacement of `R_{-t}R_t=I`.

No global scalar time coordinate and no fixed midpoint slice are required to state this law.

---

## 8. Transport/naturality condition

Let

\[
U_{j\leftarrow i}:\mathcal P_i\to\mathcal P_j
\]

be the parent evolution/constraint transport between two admissible embeddings `i` and `j` in the same solution domain.

Deck-equivariant transport requires

\[
\boxed{
\mathscr R_j\circ U_{j\leftarrow i}
=
U_{\tau j\leftarrow\tau i}\circ\mathscr R_i.
}
\]

**Status:** `PROVED_HERE` as the naturality condition for a family of maps over the embedding groupoid.

If one chooses a gauge clock `t` for which the deck is represented as `t -> -t`, this reduces to the earlier cross-time transport equation.

Therefore the previous cross-time formulas are **coordinate/gauge representatives** of this embedding-groupoid relation, not the fundamental statement.

**Status:** `PROVED_HERE`.

---

## 9. Vacuum path independence is inherited from the parent HDA

For exact vacuum GR transport, the first-class hypersurface-deformation algebra makes `U` independent of the deformation path modulo Diff/Gauss/boundary data on shell.

**Status:** `KNOWN_THEOREM` in canonical GR under the usual regularity and boundary assumptions.

If `R_i` satisfies the naturality condition in Section 8, changing the interpolation path between embeddings changes both sides only by the same parent gauge/boundary action.

Thus the exact vacuum deck relation does not need a preferred CMC foliation to be refoliation-consistent.

**Status:** `PROVED_HERE` under the stated HDA assumptions.

This recovers the earlier “transported reflection flatness” result in an invariant form.

---

## 10. Matter exchange can also be written without a midpoint clock

Let the two matter sectors be independent copies of a classical matter theory and let `Theta` be the appropriate time-orientation/CPT map on its Cauchy data.

Over an embedding `i`, define the full deck action schematically by

\[
\boxed{
\mathscr J_i(z,m_+,m_-)
=
(\mathscr R_i z,\Theta m_-,\Theta m_+).
}
\]

If the matter Hamiltonian/readout is deck-covariant,

\[
M_{\tau i}(E_{\tau i}[\mathscr R_i z],\Theta m)
=M_i(E_i[z],m),
\]

then the two matter contributions exchange under `J_i` and cancel from the deck-covariance defect exactly as in the previous `t <-> -t` calculation.

**Status:** `PROVED_HERE` algebraically under the same identical-matter and orientation-symmetry assumptions used in the earlier KG benchmark.

Thus the exact matter cancellation did not fundamentally rely on a CMC or global time coordinate.

---

## 11. The role of York variables after this correction

On a patch admitting CMC/York reduction, choose the usual York clocks and TT variables. Then the embedding-groupoid sheet map has the local representation

\[
(Q,P)\mapsto(-Q,+P)+F_2+\cdots
\]

with

- scalar common correction from Lichnerowicz/York;
- forced TT common correction from the homological/Duhamel equation;
- dynamic symmetric soldering fixed algebraically by the reconstructed metrics.

**Status:** prior `PROVED_HERE` on the perturbative hard/nonzero-mode patch.

The correction in this note does not invalidate any of those equations. It removes only the claim that their CMC gauge is globally fundamental.

---

## 12. Stronger formulation of the remaining parent problem

The invariant completion target is now:

\[
\boxed{
\text{one parent gravitational solution/phase space}
+\text{one }Z_2\text{ deck on the embedding/base structure}
+\text{a deck-equivariant family }\mathscr R_i
+\text{two metric reconstructions}
+\text{two matter sectors}.
}
\]

The family `R_i` must satisfy simultaneously:

\[
\boxed{\mathscr R_{\tau i}\mathscr R_i=I,}
\]

\[
\boxed{
\mathscr R_jU_{j\leftarrow i}
=U_{\tau j\leftarrow\tau i}\mathscr R_i,
}
\]

plus the hard linear Janus grading, JSG boundary grading and the known hard/soft BMS split.

**Status:** `CONJECTURE` as the full Born-Janus construction target; the algebraic requirements themselves are `PROVED_HERE` as necessary conditions.

---

## 13. New no-go / surviving route

### No-go

\[
\boxed{
\text{universal Born-Janus completion defined only through a global CMC/York midpoint}
}
\]

is `REFUTED` if generic vacuum GR solutions are intended to remain admissible.

### Surviving route

\[
\boxed{
\text{free deck + embedding-groupoid natural sheet relation}
}
\]

with CMC/York used only as a local computational chart is not affected by the no-CMC examples.

**Status:** `PROVED_HERE` as the minimal logical escape; global existence of the required natural sheet relation remains `CONJECTURE`.

---

## 14. Strategic consequence

Do not spend further effort trying to prove that a global `tau_Y=0` slice exists or is uniquely selected by Born/JSG. That cannot be universal.

The next decisive calculation should instead be phrased **without a preferred clock**:

> construct the infinitesimal deck-equivariant naturality condition for `R_i` under an arbitrary compact-support normal deformation of the embedding, including the already-known Legendre/Moser reaction from matter-dependent readouts.

If the resulting infinitesimal equation has a compact-support physical obstruction after quotienting Diff/Gauss/boundary, the one-parent completion fails.

If it integrates, CMC/York can remain what it is best at: an explicit local gauge in which the abstract relation can be calculated.