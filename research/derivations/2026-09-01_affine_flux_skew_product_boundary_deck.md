# Exact affine flux skew-product boundary deck

**Date:** 2026-09-01

## Purpose

The anti-symplectic moment-map theorem found an apparent sign tension:

- hard radiative Moller map: anti-symplectic;
- finite JSG charge grading: `P odd / J even`, naturally Poisson/symplectic on the charge carrier.

The tension disappears once one distinguishes **radiative flux moment maps** from **endpoint Coulomb charges**. In fact, the extra anti-symplectic minus sign is exactly the sign required by the previously derived cross-boundary balance theorem.

This note makes that statement constructive. It gives an explicit affine skew-product involution on

\[
\boxed{\text{incoming charge datum} + \text{hard radiative history}}
\]

whose outgoing charge is fixed by the ordinary balance law. No second endpoint charge is independent, and no new gravitational pair is introduced.

Under the assumptions already established for the hard Moller deck and standard asymptotic charge balance, the finite Poincare charge + hard-radiation boundary gluing is therefore algebraically closed.

This is our completion construction, not `SOURCE_JANUS` except for the target JSG charge grading.

---

## 1. Hard radiative phase space and flux moment map

Let `(P_h,Omega_h)` be the reduced hard radiative asymptotic phase space. For a Poincare/BMS generator `xi`, the Ashtekar-Streubel/Wald-Zoupas radiative Hamiltonian is the corresponding integrated flux functional, up to the fixed sign convention relating Hamiltonian and physical loss flux.

Write the vector-valued physical loss flux as

\[
\boxed{\mathcal F:P_h\to\mathfrak g^*.}
\]

**Status:** `KNOWN_THEOREM` at the level of the standard radiative Hamiltonian/flux construction; sign conventions are fixed below by the balance law.

Use the physical endpoint convention

\[
\boxed{Q_{out}-Q_{in}=-\mathcal F.}
\]

**Status:** `KNOWN_THEOREM` as the standard balance-law form / convention.

Thus

\[
\boxed{Q_{out}=Q_{in}-\mathcal F(a)}
\]

for a hard radiative history `a`.

---

## 2. Anti-symplectic hard deck forces the correct flux sign

Let

\[
J_h:P_h^+\to P_h^-
\]

be the hard cross-Moller map, with

\[
\boxed{J_h^*\Omega_h^-=-\Omega_h^+.}
\]

**Status:** prior `PROVED_HERE`.

Let `alpha` be the transported Poincare generator automorphism and `Gamma_Q=alpha^{-*}` the corresponding coadjoint/charge automorphism on the finite Poincare block. For the JSG/PT target,

\[
\boxed{\Gamma_Q(P,J)=(-P,+J).}
\]

**Status:** `SOURCE_JANUS` for the target grading; `PROVED_HERE` that it is a Poincare automorphism/coadjoint Poisson map.

The anti-symplectic moment-map sign theorem gives for the radiative Hamiltonian/flux moment map

\[
\boxed{\mathcal F(J_h a)=-\Gamma_Q\mathcal F(a).}
\]

**Status:** `PROVED_HERE`.

This is not a defect. It is exactly the flux parity previously obtained from endpoint charge balance:

\[
\boxed{\mathcal F^-=-\Gamma_Q\mathcal F^+.}
\]

**Status:** prior and present `PROVED_HERE`.

Therefore the anti-symplectic hard Moller map and the JSG endpoint charge grading are mutually consistent **provided flux and endpoint charge are not identified as the same moment-map object**.

**Status:** `PROVED_HERE`.

---

## 3. Explicit skew-product state space

Parameterize the boundary data by

\[
\boxed{(Q,a)},
\]

where

- `Q=Q_in` is one incoming Coulomb/Poincare charge datum;
- `a in P_h` is the hard radiative history/scattering datum;
- the outgoing charge is not independent:

\[
\boxed{Q_{out}=Q-\mathcal F(a).}
\]

**Status:** definition using the balance law.

This parameterization contains only one endpoint charge datum plus the hard history. The second endpoint charge is reconstructed.

**Status:** `PROVED_HERE`.

No additional canonical pair is introduced by this bookkeeping.

**Status:** `PROVED_HERE` as a DOF statement for the boundary construction.

---

## 4. Exact affine Janus deck

Define

\[
\boxed{
\mathfrak J(Q,a)
:=\left(
\Gamma_Q\big[Q-\mathcal F(a)\big],
J_h a
\right).
}
\]

**Status:** definition of the combined boundary deck.

The first component is simply

\[
\boxed{Q^-_{in}=\Gamma_Q Q^+_{out}.}
\]

The outgoing minus charge reconstructed from the balance law is

\[
\begin{aligned}
Q^-_{out}
&=Q^-_{in}-\mathcal F(J_h a)\\
&=\Gamma_Q[Q-\mathcal F(a)]
+\Gamma_Q\mathcal F(a)\\
&=\Gamma_Q Q.
\end{aligned}
\]

Hence

\[
\boxed{
Q^-_{out}=\Gamma_Q Q^+_{in},
\qquad
Q^-_{in}=\Gamma_Q Q^+_{out}.
}
\]

**Status:** `PROVED_HERE`.

Thus the skew-product deck reproduces exactly the cross-boundary endpoint exchange previously postulated from the reversing-history geometry.

---

## 5. Exact involution theorem

Assume

\[
\boxed{\Gamma_Q^2=I,\qquad J_h^2=I}
\]

on the doubled/cross-sheet identification, and

\[
\mathcal F(J_h a)=-\Gamma_Q\mathcal F(a).
\]

Then apply `Jfrak` twice:

\[
\begin{aligned}
\mathfrak J^2(Q,a)
&=\mathfrak J\left(
\Gamma_Q[Q-\mathcal F(a)],J_ha
\right)\\
&=\left(
\Gamma_Q\left[
\Gamma_Q(Q-\mathcal F(a))
-\mathcal F(J_ha)
\right],
J_h^2a
\right)\\
&=\left(
\Gamma_Q\left[
\Gamma_Q(Q-\mathcal F(a))
+\Gamma_Q\mathcal F(a)
\right],a
\right)\\
&=(Q,a).
\end{aligned}
\]

Therefore

\[
\boxed{\mathfrak J^2=I.}
\]

**Status:** `PROVED_HERE`.

This is an exact algebraic involution for arbitrary flux amplitude; no perturbative expansion is used in the proof.

**Status:** `PROVED_HERE`.

Its physical realization still depends on the existence of the nonlinear hard Moller history map and asymptotic charges in the chosen solution class.

**Status:** `CONJECTURE` globally in nonlinear GR.

---

## 6. The affine reaction is forced, not optional

Suppose one tried instead to act independently on the incoming charge by

\[
Q^-_{in}=\Gamma_Q Q^+_{in}
\]

while reversing a radiative history with nonzero flux. Then the desired endpoint relation

\[
Q^-_{in}=\Gamma_Q Q^+_{out}
\]

would fail by

\[
\Gamma_Q\mathcal F(a).
\]

Thus a radiative history necessarily induces an affine charge-base reaction.

The unique reaction compatible with the chosen incoming-coordinate parameterization and the endpoint exchange is

\[
\boxed{Q\mapsto\Gamma_Q[Q-\mathcal F(a)].}
\]

**Status:** `PROVED_HERE`.

This gives a concrete meaning to the project's repeated conclusion that the Coulomb/common/zero-mode sector cannot be assigned a universal pointwise odd sign independently of the hard radiation.

**Status:** `PROVED_HERE`.

---

## 7. Translation/four-momentum specialization

For four-momentum,

\[
\boxed{\Gamma_P=-I.}
\]

The hard flux is even:

\[
\boxed{\mathcal F_P(J_ha)=+\mathcal F_P(a).}
\]

**Status:** `PROVED_HERE`.

The incoming minus momentum is

\[
\boxed{
P^-_{in}
=-P^+_{out}
=-P^+_{in}+\mathcal F_P^+.
}
\]

The outgoing minus momentum is

\[
\boxed{P^-_{out}=-P^+_{in}.}
\]

**Status:** `PROVED_HERE`.

Therefore a universal relation such as

\[
P^-(v)=-P^+(-v)
\]

at the *same endpoint label without accounting for history reversal* is not the correct nonlinear radiative statement. The flux correction is compulsory.

**Status:** `PROVED_HERE`.

This is the integrated charge-level counterpart of the earlier Bondi result that the positive news-square term obstructs a coefficient-by-coefficient odd mass-aspect rule.

**Status:** `PROVED_HERE`.

---

## 8. Lorentz specialization

For Lorentz charges,

\[
\boxed{\Gamma_J=+I.}
\]

The hard/improved Lorentz flux is odd:

\[
\boxed{\mathcal F_J(J_ha)=-\mathcal F_J(a).}
\]

**Status:** `PROVED_HERE` after the WZ/improved-charge audit.

Thus

\[
\boxed{
J^-_{in}=J^+_{out}=J^+_{in}-\mathcal F_J^+,
}
\]

and

\[
\boxed{J^-_{out}=J^+_{in}.}
\]

**Status:** `PROVED_HERE`.

Again the charge is even under cross-sheet grading, while its change along the reversed history is odd.

**Status:** `PROVED_HERE`.

This is precisely the field-odd / charge-even mechanism found independently in the Compere-Robert invariant super-Lorentz matching.

**Status:** `PROVED_HERE` as the structural identification; the Compere-Robert theorem itself is `KNOWN_THEOREM`.

---

## 9. Stationary limit

If

\[
\mathcal F(a)=0,
\]

then the affine term disappears and

\[
\boxed{\mathfrak J(Q,a)=(\Gamma_QQ,J_ha).}
\]

For a stationary Kerr charge state,

\[
\boxed{(M,J)\mapsto(-M,+J).}
\]

**Status:** `PROVED_HERE` as the stationary reduction of the boundary deck, with the target grading `SOURCE_JANUS`.

Thus the radiative skew-product is a genuine extension of the stationary Kerr benchmark rather than a separate ad hoc rule.

**Status:** `PROVED_HERE`.

---

## 10. Relation to the moment-map no-go

The preceding no-go states that a **single anti-symplectic Hamiltonian map** cannot transform an ordinary Poincare moment map as `P odd/J even`.

The skew-product does not violate that theorem because it uses two distinct geometric roles:

1. `mathcal F(a)` is the Hamiltonian moment map of the hard radiative symplectic block and therefore acquires the anti-symplectic minus;
2. `Q_in/Q_out` are endpoint/Coulomb charge data related by the balance law and exchanged across the reversed history.

**Status:** `PROVED_HERE`.

The no-go therefore becomes a **selection theorem**:

\[
\boxed{
\text{endpoint charges cannot be identified with the hard radiative moment map.}
}
\]

**Status:** `PROVED_HERE` under the current assumptions.

This is exactly the separation between charge base and hard fiber that the project had been converging toward.

---

## 11. Source-target / reversing-groupoid form

Define source and target charge maps on boundary-history data:

\[
\boxed{s(Q,a)=Q,}
\]

\[
\boxed{t(Q,a)=Q-\mathcal F(a).}
\]

Then the deck satisfies

\[
\boxed{s\circ\mathfrak J=\Gamma_Q\circ t,}
\]

\[
\boxed{t\circ\mathfrak J=\Gamma_Q\circ s.}
\]

**Status:** `PROVED_HERE`.

Thus `Jfrak` is a **reversing source-target involution covering the Poincare charge automorphism**.

**Status:** `PROVED_HERE`.

This is the finite-charge realization of the previously derived abstract base naturality

\[
\sigma_-\circ j_{oi}\circ\sigma_+=j_{io}.
\]

**Status:** `PROVED_HERE` as the identification of the two formulations.

The resemblance to inversion in a symplectic/Poisson groupoid is exact at the source-target algebraic level: inversion exchanges source and target and is anti-symplectic, while a base Poisson automorphism may be composed with it.

**Status:** `KNOWN_THEOREM` for symplectic-groupoid inversion + `PROVED_HERE` structural analogy.

Whether the full GR hard+soft solution space itself forms the required symplectic/presymplectic groupoid is

**Status:** `CONJECTURE`.

A strict symplectic-groupoid claim is not made here because the infinite-dimensional hard history space and the physical boundary base require a separate dimension/multiplicativity analysis.

---

## 12. No new DOF

The data

\[
(Q_{in},a)
\]

already determine

\[
Q_{out}=Q_{in}-\mathcal F(a).
\]

The deck determines both minus endpoints from the same data. There is no independent

\[
Q^-_{in},Q^-_{out}
\]

pair to specify.

**Status:** `PROVED_HERE`.

Similarly the hard history `J_h a` is reconstructed from `a`; no second hard radiative datum is independent.

**Status:** prior `PROVED_HERE`.

Thus the affine skew-product does not alter the hard gravitational DOF count.

**Status:** `PROVED_HERE`.

---

## 13. What remains to lift into the bulk

At the finite Poincare charge + hard-radiation boundary level, the construction is now explicit:

\[
\boxed{
\mathfrak J(Q,a)
=
\left(
\Gamma_Q[Q-\mathcal F(a)],
J_ha
\right).
}
\]

The unresolved problem is to realize this boundary map as the asymptotic trace of one nonlinear Diff-equivariant metric/history readout

\[
\boxed{g_- = \widehat{\mathscr J}_{+-}[g_+]}
\]

with the same matter chain rule and no hidden homogeneous mode.

**Status:** `CONJECTURE`.

The exact boundary target is now sufficiently rigid to act as a falsifier: any bulk candidate whose asymptotic charges fail the affine skew-product law is rejected.

**Status:** `PROVED_HERE`.

---

## 14. Main conclusion

The anti-symplectic sign that first looked like an obstruction is exactly the sign needed for a reversing two-boundary theory.

The hard radiative moment map obeys

\[
\boxed{\mathcal F^-=-\Gamma_Q\mathcal F^+,}
\]

while endpoint charges obey

\[
\boxed{
Q^-_{out}=\Gamma_QQ^+_{in},
\qquad
Q^-_{in}=\Gamma_QQ^+_{out}.
}
\]

These combine into the exact involution

\[
\boxed{
\mathfrak J(Q,a)
=
(\Gamma_Q[Q-\mathcal F(a)],J_ha),
\qquad
\mathfrak J^2=I.
}
\]

**Status:** `PROVED_HERE` under the established hard-deck and standard balance-law assumptions.

This closes an important part of the classical asymptotic completion: the finite Poincare Coulomb charges and hard radiation can be glued without a second graviton and without forcing one uniform symplectic character. The remaining difficulty is the nonlinear bulk/history lift and the still-separate canonical soft-sector problem.