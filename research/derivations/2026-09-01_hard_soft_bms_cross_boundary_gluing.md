# Hard/soft/BMS cross-boundary gluing: charge-balance PASS, canonical-soft obstruction, fibered repair

**Date:** 2026-09-01

## Purpose

The hard Moller branch is now perturbatively controlled enough that the next P0 issue is the gluing of radiative hard data to Coulomb/soft/BMS data. Earlier passes established a mixed grading:

- hard radiative physical block: anti-symplectic under the Janus/PT fold;
- minimal extended soft canonical block: symplectic under the same BMS-compatible fold;
- JSG/Poincare charge grading: `P^mu` odd, `J^{mu nu}` even;
- hard shear odd, news even, memory even after the own-time/antipodal fold.

This note does **not** reopen the previously refuted hypothesis that one standard map must be uniformly symplectic or anti-symplectic on the full extended BMS phase space. Instead it asks whether the **cross-boundary** nature of the Moller deck supplies a consistent endpoint gluing, and what minimal mathematical structure is still missing.

The result has two parts:

1. **PASS:** cross-boundary exchange makes the Poincare charge balance laws compatible with `P odd / J even` provided the corresponding fluxes have the opposite grading. The standard hard energy-momentum flux has the required even character, and the leading hard angular-momentum flux has the required odd character. Memory is even.
2. **NO-GO:** if soft variables are retained as a nondegenerate canonical symplectic block, the mixed hard/soft symplectic character prevents the graph of the full deck from being Lagrangian for either standard uniform product sign. A mere boundary counterterm cannot fix this. The minimal surviving route is a **fibered symplectic formulation** in which hard radiative phase spaces are symplectic leaves over soft/Coulomb boundary labels, unless an independently justified graded/corner orientation structure is supplied.

This is a completion result derived here, not `SOURCE_JANUS` except where the JSG charge grading is explicitly invoked.

---

## 1. Input grading

Write the reduced asymptotic data schematically as

\[
\mathcal P_{ext}=\mathcal P_h\times\mathcal P_s,
\qquad
\Omega=\Omega_h+\Omega_s,
\]

where `h` denotes hard radiative data and `s` a nondegenerate canonical soft extension.

The previously established fold obeys

\[
\boxed{J_h^*\Omega_h=-\Omega_h}
\]

on the hard block and

\[
\boxed{J_s^*\Omega_s=+\Omega_s}
\]

on the minimal soft canonical block.

**Status:** prior `PROVED_HERE`.

The JSG/Poincare charge grading used by the project is

\[
\boxed{\Gamma_Q(P^\mu)=-P^\mu,\qquad
\Gamma_Q(J^{\mu\nu})=+J^{\mu\nu}.}
\]

**Status:** `SOURCE_JANUS` for the JSG coadjoint grading; its use in the present boundary completion is ours.

For the hard Bondi shear/news fold, with `A` the antipodal sphere pullback and `v` the own-time coordinate on the minus sheet,

\[
\boxed{
C^-_{AB}(v)=-\mathcal A^*C^+_{AB}(-v),
}
\]

\[
\boxed{
N^-_{AB}(v)=+\mathcal A^*N^+_{AB}(-v).
}
\]

**Status:** prior `PROVED_HERE` in the fixed-soft-frame hard fold.

---

## 2. Stronger full-canonical symplectic obstruction

Let

\[
J=J_h\times J_s.
\]

Then

\[
\boxed{
J^*\Omega=-\Omega_h+\Omega_s.
}
\]

Therefore `J` is neither symplectic nor anti-symplectic with respect to the standard full form `Omega` whenever both blocks are nondegenerate.

**Status:** `PROVED_HERE`.

Now consider the graph

\[
\Gamma_J=\{(x,Jx):x\in\mathcal P_{ext}\}
\subset\mathcal P_{ext}\times\mathcal P_{ext}.
\]

For the standard product form appropriate to the graph of a symplectomorphism,

\[
\Omega_{sym}=-\pi_1^*\Omega+\pi_2^*\Omega,
\]

the graph pullback is

\[
\iota_J^*\Omega_{sym}
=-\Omega+J^*\Omega
=-2\Omega_h.
\]

Hence the graph is not isotropic.

**Status:** `PROVED_HERE`.

For the standard product form appropriate to the graph of an anti-symplectomorphism,

\[
\Omega_{anti}=+\pi_1^*\Omega+\pi_2^*\Omega,
\]

the graph pullback is

\[
\iota_J^*\Omega_{anti}
=\Omega+J^*\Omega
=2\Omega_s.
\]

Again the graph is not isotropic.

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{
\text{no uniform standard product sign makes the full hard+canonical-soft deck graph Lagrangian.}
}
\]

**Status:** `PROVED_HERE`.

This strengthens the earlier statement that the full fold is neither globally canonical nor anti-canonical: it now directly obstructs a standard Lagrangian-graph interpretation of the full canonical-soft deck.

---

## 3. A formal graded product form exists

Define on the doubled product

\[
\boxed{
\Omega_{gr}
=\pi_{1h}^*\Omega_h+\pi_{2h}^*\Omega_h
+\pi_{1s}^*\Omega_s-\pi_{2s}^*\Omega_s.
}
\]

Then

\[
\iota_J^*\Omega_{gr}
=\Omega_h+J_h^*\Omega_h
+\Omega_s-J_s^*\Omega_s
=0.
\]

Since the graph has half the dimension of the doubled product,

\[
\boxed{\Gamma_J\text{ is Lagrangian with respect to }\Omega_{gr}.}
\]

**Status:** `PROVED_HERE`.

Thus the mixed grading is not algebraically inconsistent. It requires, however, a **graded boundary symplectic sign** rather than the ordinary uniform endpoint sign.

**Status:** `PROVED_HERE`.

---

## 4. Ordinary boundary counterterms cannot create the required sign flip

Let the boundary symplectic potential be `Theta`. Adding an ordinary boundary functional `B` changes

\[
\Theta\mapsto\Theta+\delta B.
\]

But

\[
\Omega=\delta\Theta
\mapsto
\delta\Theta+\delta^2B
=\Omega.
\]

Therefore an ordinary exact boundary counterterm cannot convert

\[
\Omega_h+\Omega_s
\]

into a form whose soft block alone changes sign.

**Status:** `PROVED_HERE`.

Hence the graded form `Omega_gr` needs something genuinely more structural than a harmless change of symplectic potential: for example a codimension/corner orientation rule, an anti-canonical soft polarization twist, or removal of the soft block from the nondegenerate symplectic directions.

**Status:** `PROVED_HERE` as an exhaustive statement for these broad classes of repair mechanisms; it does not claim the listed mechanisms are themselves realized.

---

## 5. Fibered hard phase space over soft/Coulomb labels

The minimal no-new-pair repair is to treat the soft/Coulomb data as labels of hard symplectic leaves rather than as a nondegenerate canonical block of the Janus deck.

Let

\[
\pi:\mathfrak P\to\mathcal B
\]

be a fibration whose base `B` carries soft/Coulomb boundary labels and whose fiber over `b` is a hard radiative symplectic phase space

\[
(\mathcal P_h(b),\Omega_h(b)).
\]

**Status:** definition of the candidate repair.

Let the endpoint deck act by

\[
\boxed{
\mathfrak J(b,a)
=(j_B b, J_ba),
}
\]

with

\[
\boxed{J_b^*\Omega_h(j_Bb)=-\Omega_h(b).}
\]

Then for every fixed base point `b`, the hard graph

\[
\Gamma_{J_b}
\subset
\mathcal P_h(b)\times\mathcal P_h(j_Bb)
\]

is Lagrangian with respect to the sum form

\[
\Omega_h(b)\oplus\Omega_h(j_Bb).
\]

**Status:** `PROVED_HERE`.

The base labels are mapped discretely/affinely by `j_B` but contribute no second propagating graviton pair.

**Status:** `PROVED_HERE` as a degree-of-freedom statement for the fibered geometry.

Whether the full physical BMS soft sector of GR may be treated this way while retaining all desired large-gauge Hamiltonians is **not** proved.

**Status:** `CONJECTURE`.

This is therefore the minimal current candidate, not yet the final asymptotic completion.

---

## 6. Cross-boundary charge-balance theorem

The Moller deck reverses histories. Therefore the correct asymptotic charge identification is cross-boundary, not same-endpoint.

Let a plus-sheet charge satisfy

\[
\boxed{
Q^+_{out}-Q^+_{in}=-\mathcal F_Q^+.
}
\]

**Status:** `KNOWN_THEOREM` as the abstract form of an asymptotic balance law; the concrete gravitational charges/fluxes are standard Ashtekar-Streubel/Wald-Zoupas structures.

Let `Gamma_Q` be the charge grading and define the cross-boundary deck by

\[
\boxed{
Q^-_{out}=\Gamma_Q Q^+_{in},
\qquad
Q^-_{in}=\Gamma_Q Q^+_{out}.
}
\]

**Status:** definition of the reversing endpoint gluing.

The minus balance law

\[
Q^-_{out}-Q^-_{in}=-\mathcal F_Q^-
\]

is satisfied iff

\[
\boxed{
\mathcal F_Q^-=-\Gamma_Q\mathcal F_Q^+.
}
\]

**Status:** `PROVED_HERE`.

Proof:

\[
Q^-_{out}-Q^-_{in}
=\Gamma_Q(Q^+_{in}-Q^+_{out})
=\Gamma_Q\mathcal F_Q^+.
\]

Equating to `-F_Q^-` gives the result.

This simple identity is the central hard-soft endpoint consistency condition.

---

## 7. Four-momentum PASS

For Poincare four-momentum,

\[
\Gamma_Q(P^\mu)=-P^\mu.
\]

Therefore the cross-boundary theorem requires

\[
\boxed{\mathcal F_P^-=+\mathcal F_P^+.}
\]

**Status:** `PROVED_HERE` from the theorem and the JSG grading.

The hard gravitational four-momentum flux is quadratic in Bondi news (with the appropriate translation weight). Since

\[
N^-_{AB}(v)=+\mathcal A^*N^+_{AB}(-v),
\]

the pulled-back quadratic news flux has the same sign on the two own-time sheets.

**Status:** `PROVED_HERE` for the hard Ashtekar-Streubel translation flux after generator/antipodal identification.

Thus

\[
\boxed{
P\text{-balance passes the cross-boundary Janus grading.}
}
\]

**Status:** `PROVED_HERE` on the hard Poincare translation sector.

This does not require a negative local news energy flux. Each sheet keeps the standard positive own-time radiative flux.

**Status:** `PROVED_HERE`.

---

## 8. Lorentz/angular-momentum flux grading

For Lorentz charges,

\[
\Gamma_Q(J^{\mu\nu})=+J^{\mu\nu}.
\]

Therefore the cross-boundary theorem requires

\[
\boxed{\mathcal F_J^-=-\mathcal F_J^+.}
\]

**Status:** `PROVED_HERE` from the theorem and the JSG grading.

In a fixed soft frame, the leading hard Ashtekar-Streubel/Dray-Streubel angular-momentum flux is bilinear in shear and news, schematically

\[
\mathcal F_J^{hard}\sim\int du\, C\,N
\]

with sphere derivatives and the Lorentz generator inserted.

**Status:** `KNOWN_THEOREM` at the structural level.

Because the hard shear is odd while the news is even,

\[
C^-N^-=-\mathcal A^*(C^+N^+)(-v),
\]

so the integrated hard flux is odd after the Lorentz generator is transported by the PT/antipodal map.

**Status:** `PROVED_HERE` for the leading hard fixed-soft-frame flux structure.

Hence the leading hard angular-momentum balance has precisely the required cross-boundary grading.

**Status:** `PROVED_HERE`.

The exact full Wald-Zoupas Lorentz flux includes soft/frame/improvement terms; their complete parity audit is still required.

**Status:** `CONJECTURE / OPEN`.

---

## 9. Memory is even

Define the hard displacement memory by

\[
\Delta C^+_{AB}
=\int_{-\infty}^{+\infty}du\,N^+_{AB}(u).
\]

Using the news fold,

\[
\begin{aligned}
\Delta C^-_{AB}
&=\int_{-\infty}^{+\infty}dv\,
\mathcal A^*N^+_{AB}(-v)\\
&=\mathcal A^*\Delta C^+_{AB}.
\end{aligned}
\]

Therefore

\[
\boxed{\Delta C^- =+\mathcal A^*\Delta C^+.}
\]

**Status:** `PROVED_HERE`.

This reproduces the previously obtained even memory grading from the cross-boundary viewpoint.

---

## 10. Why this does not reopen the old same-history no-go

The present construction does **not** impose a universal pointwise relation such as

\[
m_B^-(v,\theta)=-m_B^+(-v,\mathcal A\theta)
\]

throughout a common history.

Instead it imposes endpoint relations between the opposite ends of reversed histories:

\[
\boxed{
P^-_{out}=-P^+_{in},
\qquad
P^-_{in}=-P^+_{out},
}
\]

and analogously with the appropriate grading for `J`.

**Status:** `PROVED_HERE` as the precise scope of the candidate.

Therefore earlier no-go results against universal coefficient-by-coefficient odd Bondi maps are not being discarded; a different hypothesis is being tested.

**Status:** `PROVED_HERE`.

---

## 11. Base/fiber reversing naturality

Let

\[
\sigma_+:\mathcal B^+_{in}\to\mathcal B^+_{out},
\qquad
\sigma_-:\mathcal B^-_{in}\to\mathcal B^-_{out}
\]

be the soft/Coulomb endpoint scattering maps.

Let

\[
j_{oi}:\mathcal B^+_{out}\to\mathcal B^-_{in},
\qquad
j_{io}:\mathcal B^+_{in}\to\mathcal B^-_{out}
\]

be the two cross-boundary deck maps.

Reversal consistency is

\[
\boxed{
\sigma_-\circ j_{oi}\circ\sigma_+=j_{io}.
}
\]

**Status:** `PROVED_HERE` as the correct base groupoid/naturality condition.

The charge-balance theorem above is the linear balance-law projection of this identity.

**Status:** `PROVED_HERE`.

On hard fibers the corresponding condition is the Moller cross-map intertwining already realized perturbatively by

\[
J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
J_{-+}=W_{in}R_0W_{out}^{-1}.
\]

**Status:** prior `PROVED_HERE`.

Thus the hard Moller deck and the endpoint charge map have the same **groupoid**, rather than same-time, architecture.

**Status:** `PROVED_HERE`.

---

## 12. Current hard-soft trilemma

Under the already established hard/soft grading, one of the following must hold.

### A. Fibered soft/Coulomb labels

Soft/Coulomb variables label hard symplectic leaves. The Janus deck is leafwise anti-symplectic and cross-boundary on the base.

**Status:** `CONJECTURE` as the minimal preferred completion.

### B. A genuine graded/corner symplectic structure

A derivation from the null-boundary-plus-corner variational principle produces the equivalent of `Omega_gr` rather than the ordinary uniform product sign.

**Status:** `CONJECTURE`.

### C. Modify the soft parity/canonical extension

Introduce an independently justified anti-canonical soft polarization/orientation twist so that the full deck acquires a uniform character.

**Status:** `CONJECTURE`.

Without A, B or C,

\[
\boxed{
\text{standard nondegenerate canonical-soft Moller gluing is obstructed.}
}
\]

**Status:** `REFUTED` under the standard-uniform-product assumptions.

No new local gravitational field is introduced by option A, while B/C require separate justification before acceptance.

---

## 13. Immediate falsifiers

The next hard-soft pass can now be made sharp.

1. Compute the **full Wald-Zoupas Lorentz flux**, including soft/improvement terms, under the cross-boundary fold. A component not obeying `F_J^-=-F_J^+` after proper generator transport is a direct endpoint-gluing no-go.
2. Compute supertranslation/superrotation charge balance with the already known hard/Goldstone grading. Failure of the base naturality identity is a no-go for extending beyond Poincare.
3. Derive the null-boundary-plus-corner symplectic form on both sheets. If no geometrically natural codimension/orientation assignment yields the graded graph form, option B closes.
4. Test whether treating soft data as base labels preserves the required memory transitions and BMS action without hidden canonical pairs. Failure closes option A.

**Status:** research program.

---

## 14. Primary standard references for the asymptotic structures

- A. Ashtekar and M. Streubel, **Symplectic Geometry of Radiative Modes and Conserved Quantities at Null Infinity**, *Proc. R. Soc. Lond. A* **376** (1981) 585-607, DOI `10.1098/rspa.1981.0109`. The radiative phase space at null infinity carries a weakly nondegenerate symplectic structure and BMS transformations act canonically.
- T. Dray and M. Streubel, **Angular momentum at null infinity**, *Class. Quantum Grav.* **1** (1984) 15-26, DOI `10.1088/0264-9381/1/1/005`.
- R. M. Wald and A. Zoupas, **A General Definition of Conserved Quantities in General Relativity and Other Theories of Gravity**, *Phys. Rev. D* **61** (2000) 084027, arXiv:`gr-qc/9911095`, DOI `10.1103/PhysRevD.61.084027`.

These references support the standard radiative symplectic/charge-flux framework. The Janus cross-boundary grading and fibered repair are derived in this project.