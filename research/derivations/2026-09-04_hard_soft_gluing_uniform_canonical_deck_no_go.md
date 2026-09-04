# Hard-soft gluing: no-go for a uniform canonical deck

**Date:** 2026-09-04

## Executive result

The previous passes established two different symplectic characters for two physically distinct reduced sectors:

- hard radiative bulk fibre:

\[
\boxed{J_h^*\Omega_h=-\Omega_h}
\]

on the tested hard Moller patch;

- Poincare/BMS soft-corner block carrying the JSG grading:

\[
\boxed{J_s^*\Omega_s=+\Omega_s}
\]

under the standard same-algebra moment-map assumption.

This note asks whether a mixed hard-soft term

\[
\Omega_{hs}
\]

could repair the sign conflict and restore one global symplectic or anti-symplectic sheet involution.

The answer is no if the hard and soft/corner subbundles are invariant under the sheet map and each restricted two-form is nondegenerate.

Let

\[
\boxed{T\mathcal P=H\oplus S}
\]

with

\[
\Omega=\Omega_H+\Omega_S+\Omega_{HS}.
\]

Assume

\[
J(H)=H,\qquad J(S)=S,
\]

and

\[
J_H^*\Omega_H=-\Omega_H,\qquad J_S^*\Omega_S=+\Omega_S.
\]

If a global sign existed,

\[
\boxed{J^*\Omega=\sigma\Omega,\qquad \sigma=\pm1,}
\]

then restricting both arguments to `H` forces

\[
\boxed{\sigma=-1,}
\]

while restricting both arguments to `S` forces

\[
\boxed{\sigma=+1.}
\]

Contradiction.

The mixed term cannot help because it vanishes automatically when both test vectors are restricted to one subspace.

Therefore:

\[
\boxed{
\texttt{REFUTED: a block-preserving Born-Janus sheet map can be one global symplectic or anti-symplectic automorphism of a nondegenerate hard+soft phase space while retaining both the hard anti-symplectic rule and the JSG/BMS symplectic charge rule.}
}
\]

A second result prevents overinterpreting `Omega_HS`: locally, if the soft/corner block is itself symplectic, one can always choose its symplectic complement

\[
\boxed{H'=S^\Omega}
\]

so that

\[
\boxed{\Omega(H',S)=0.}
\]

Thus a local hard-soft cross term is chart/splitting dependent and is not by itself a no-go. The invariant obstruction is the opposite symplectic character of the two nondegenerate invariant restrictions.

The surviving possibilities are therefore sharply separated:

1. **charge-base / symplectic-reduction architecture:** soft/Poincare charges are treated as moment-map values/base labels and the anti-symplectic deck acts on reduced hard fibres over them;
2. **hard-soft mixing deck:** abandon invariance of `H` and `S` and allow the sheet map to mix radiative and corner directions;
3. **noncanonical correspondence:** abandon the requirement that the full sheet operation be a symplectic or anti-symplectic automorphism of one ordinary symplectic phase space.

The first option is the minimal continuation of the current fibered/groupoid architecture.

---

## 1. Abstract setting

Let `(P,Omega)` be an ordinary symplectic phase space on a regular patch.

Suppose its tangent bundle admits a direct splitting

\[
\boxed{T\mathcal P=H\oplus S,}
\]

where:

- `H` contains hard radiative bulk degrees of freedom;
- `S` contains a nondegenerate soft/corner canonical block.

No orthogonality is initially assumed.

Write the bilinear two-form as

\[
\boxed{
\Omega
=\Omega_H+\Omega_S+\Omega_{HS},
}
\]

where `Omega_H` is the restriction to `H x H`, `Omega_S` the restriction to `S x S`, and `Omega_HS` the mixed piece.

Status: definition.

Assume both restricted forms are nonzero and nondegenerate on their respective blocks.

Status: hypothesis.

---

## 2. Block-preserving sheet map

Let

\[
J:\mathcal P\to\mathcal P
\]

be the candidate sheet map and suppose its tangent preserves the two sectors:

\[
\boxed{DJ(H)=H,\qquad DJ(S)=S.}
\]

Status: hypothesis.

This is precisely the asymptotic meaning of saying that hard radiative data remain hard radiative data while Poincare/BMS corner data remain charge/corner data under the sheet correspondence.

The tested hard sector obeys

\[
\boxed{J_H^*\Omega_H=-\Omega_H.}
\]

Status: prior `PROVED_HERE` on the hard reduced Moller patch.

The tested JSG/BMS corner sector obeys

\[
\boxed{J_S^*\Omega_S=+\Omega_S.}
\]

Status: prior `PROVED_HERE` from the JSG charge parity plus standard charge algebra.

---

## 3. Uniform-sign theorem

Assume there exists

\[
\boxed{\sigma\in\{+1,-1\}}
\]

such that

\[
\boxed{J^*\Omega=\sigma\Omega.}
\]

Take arbitrary

\[
h_1,h_2\in H.
\]

Because the mixed and soft pieces vanish on two hard arguments,

\[
\Omega(h_1,h_2)=\Omega_H(h_1,h_2).
\]

Because `J` preserves `H`,

\[
(J^*\Omega)(h_1,h_2)
=(J_H^*\Omega_H)(h_1,h_2)
=-\Omega_H(h_1,h_2).
\]

The global-sign hypothesis requires

\[
-\Omega_H(h_1,h_2)
=\sigma\Omega_H(h_1,h_2).
\]

Since `Omega_H` is nonzero/nondegenerate,

\[
\boxed{\sigma=-1.}
\]

Status: `PROVED_HERE`.

Now take

\[
s_1,s_2\in S.
\]

Then

\[
\Omega(s_1,s_2)=\Omega_S(s_1,s_2),
\]

and block preservation gives

\[
(J^*\Omega)(s_1,s_2)
=(J_S^*\Omega_S)(s_1,s_2)
=+\Omega_S(s_1,s_2).
\]

Hence

\[
+\Omega_S(s_1,s_2)
=\sigma\Omega_S(s_1,s_2),
\]

so

\[
\boxed{\sigma=+1.}
\]

Status: `PROVED_HERE`.

Contradiction.

Therefore:

\[
\boxed{
\texttt{REFUTED: a uniform global symplectic sign exists under the stated block-preserving nondegenerate assumptions.}
}
\]

---

## 4. Why a mixed term cannot repair the contradiction

The proof above did not assume

\[
\Omega_{HS}=0.
\]

It used only the elementary fact that a mixed bilinear form vanishes when both arguments lie in the same block.

Therefore no choice of

\[
\Omega_{HS}
\]

can alter the hard-hard restriction or the soft-soft restriction.

Hence:

\[
\boxed{
\texttt{REFUTED: an unavoidable hard-soft mixed symplectic term can by itself reconcile the opposite hard and soft symplectic signs while the two subspaces remain invariant.}
}
\]

Status: `REFUTED`.

This closes the specific gluing loophole targeted in the previous note.

---

## 5. Local symplectic-complement theorem

Now assume only that `S` is a symplectic subspace of the total linearized tangent space, i.e.

\[
\Omega_S=\Omega|_{S\times S}
\]

is nondegenerate.

Define its symplectic orthogonal complement

\[
\boxed{S^\Omega:=\{v\in T\mathcal P\mid \Omega(v,s)=0\ \forall s\in S\}.}
\]

Standard symplectic linear algebra gives

\[
\boxed{T\mathcal P=S\oplus S^\Omega}
\]

when `S` is a nondegenerate symplectic subspace.

Status: `KNOWN_THEOREM`.

In this adapted splitting,

\[
\boxed{\Omega(S^\Omega,S)=0.}
\]

Therefore the mixed hard-soft term can be removed locally by redefining the hard complement to be the symplectic orthogonal complement of the corner block.

Status: `PROVED_HERE` / application of the theorem.

Consequently:

\[
\boxed{
\text{a local }\Omega_{HS}\neq0\text{ is not an invariant obstruction.}
}
\]

Status: `PROVED_HERE`.

Global topology, boundary-condition changes, or curvature of the resulting symplectic connection can obstruct a global product decomposition, but that is a separate issue.

Status: `OPEN`.

---

## 6. Edge extension when the soft sector is degenerate

If the original soft sector is isotropic or presymplectically degenerate, an extended phase-space construction can add boundary frame variables so that the corner sector becomes nondegenerate.

Status: `KNOWN_THEOREM` in standard edge-mode constructions.

Once this is done, the local symplectic-complement theorem applies to the extended corner block.

Status: `PROVED_HERE`.

Therefore a mixed term is again not by itself the invariant obstruction.

What changes is that the corner block is now a genuine symplectic factor, which makes the opposite-sign global canonical obstruction of Section 3 unavoidable if the sheet map preserves the two factors.

Status: `PROVED_HERE`.

---

## 7. Stronger global canonical-deck no-go

Suppose the full extended phase space contains both:

\[
\boxed{(H,\Omega_H)\neq0}
\]

and

\[
\boxed{(S,\Omega_S)\neq0}
\]

as invariant nondegenerate symplectic sectors.

Suppose further that the Born-Janus sheet operation is required to be an ordinary canonical or anti-canonical transformation of the full phase space:

\[
J^*\Omega=\pm\Omega.
\]

Then the hard anti-symplectic rule and the JSG/BMS soft symplectic rule are incompatible.

Therefore:

\[
\boxed{
\texttt{REFUTED: the current hard and JSG/BMS gradings fit into one ordinary global canonical/anti-canonical deck on a single nondegenerate product phase space, if the asymptotic hard and soft sectors are invariant.}
}
\]

Status: `REFUTED`.

This is stronger than saying merely that the total map has no uniform sign in a convenient chart: the contradiction follows from the invariant restrictions of the two-form.

---

## 8. Minimal escapes

At least one hypothesis must change.

### Escape A — charge/base reduction

Do not place the JSG/Poincare charge values in the same nondegenerate symplectic tangent space as the hard radiative fibre.

Instead use a moment map

\[
\mu:\mathcal P_{ext}\to\mathfrak g^*
\]

and work on reduced symplectic spaces at fixed charge value `b`.

Then the sheet map may act as

\[
\boxed{J_b:\mathcal P_b\to\mathcal P_{j_Bb}}
\]

anti-symplectically on each hard reduced fibre, while

\[
\boxed{j_B:b\mapsto b'}
\]

acts on the charge base/coadjoint label.

Status: `CONJECTURE` as the Born-Janus global construction; mathematically standard reduction framework `KNOWN_THEOREM`.

### Escape B — hard-soft mixing

Allow

\[
DJ(H)\not\subset H
\]

and/or

\[
DJ(S)\not\subset S.
\]

Then the restriction proof no longer applies.

Status: logical escape.

But this would mean that a sheet change mixes asymptotic radiative data with boundary charge/frame data. Such mixing must be derived explicitly and must preserve the JSG charge assignment and Moller asymptotics.

Status: `OPEN`.

### Escape C — noncanonical correspondence

Treat the sheet relation as a correspondence/groupoid arrow between differently graded reduced structures rather than a symplectic or anti-symplectic automorphism of one ordinary phase space.

Status: `CONJECTURE`.

This is mathematically weaker than a canonical symmetry and must not be described as one.

---

## 9. Relation to the existing fibered architecture

The project already arrived at a candidate family

\[
\pi:\mathfrak P\to\mathcal B
\]

of reduced radiative phase spaces over boundary/charge labels.

The present no-go explains why this architecture was not merely convenient bookkeeping.

If the JSG/BMS charge block is retained as a genuine nondegenerate canonical factor in the same phase space, its symplectic sheet action conflicts with the anti-symplectic hard action.

Treating charges as base/moment-map values before hard reduction avoids asking for one impossible uniform canonical sign.

Status: `PROVED_HERE` as an architectural implication of the no-go.

---

## 10. Important caveat: GR charges are not arbitrary external constants

In radiative GR, Bondi/BMS charges satisfy flux-balance laws and are related to hard radiation and memory.

Status: `KNOWN_THEOREM`.

Therefore the charge-base architecture cannot simply declare all charges independent external parameters.

The correct mathematical object should be closer to a family of symplectic reductions/level sets linked by flux constraints, or a symplectic groupoid over charge space.

Status: `CONJECTURE`.

This motivates the next test: formulate the hard-radiative phase space as a moment-map/fixed-charge reduction and determine whether the JSG/BMS base action and the anti-symplectic fibre map are compatible with the Bondi flux-balance relation.

---

## 11. Current verdict

The originally proposed gluing falsifier was:

> an unavoidable mixed hard-soft symplectic term may be forced simultaneously even and odd.

The calculation shows that this is not the correct invariant obstruction.

Locally, a nondegenerate corner sector admits a symplectic complement, so the mixed term can be removed from the splitting.

Status:

\[
\boxed{\texttt{PASS: no local mixed-term obstruction by itself.}}
\]

But a stronger obstruction is present:

\[
\boxed{
\texttt{REFUTED: one global block-preserving canonical/anti-canonical deck with the tested hard and JSG/BMS signs.}
}
\]

The minimal surviving route is therefore the charge-base / moment-map reduced fibered construction, which must now pass the Bondi/BMS flux-balance test.