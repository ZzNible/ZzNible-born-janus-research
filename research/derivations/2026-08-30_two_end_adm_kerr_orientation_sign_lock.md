# Two-ended ADM/Kerr orientation sign-lock

**Date:** 2026-08-30

This pass red-teams the immediately preceding orientation-twist proposal against explicit two-ended ADM data. The result is mixed but highly informative.

A standard positive-mass two-ended Schwarzschild/Kerr geometry already produces sign changes in the **global boundary generators** because the asymptotic ends have opposite orientation relative to a single global Killing/ADM evolution. In particular, the JSG charge pattern `(P odd, J even)` can be reproduced from an isometric positive-mass two-ended geometry after an end-orientation twist.

Therefore the JSG coadjoint grading alone does **not** imply a negative-mass physical metric on the second sheet. Conversely, if a candidate minus readout already has an intrinsic negative-mass Coulomb/Kerr tail, multiplying all of its charges by a second independent orientation sign double-counts the effect and gives the wrong grading.

The physical metric sign and the boundary orientation sign are therefore **alternative pieces of the charge mechanism, not independent signs to multiply blindly**.

All status labels follow the project convention.

---

## 1. Primary Schwarzschild input: Kuchar's two-ended canonical theory

Karel Kuchar's canonical treatment of the maximally extended Schwarzschild solution uses a Cauchy hypersurface with topology

\[
\Sigma\simeq\mathbb R\times S^2,
\]

whose radial label runs from the left infinity to the right infinity.

Kuchar explicitly writes the ADM boundary action for the two ends as

\[
\boxed{
S_{\partial\Sigma}
=-\int dt\,\big(N_+E_+ + N_-E_-\big)
}
\]

and obtains

\[
\boxed{E_\pm=M_\pm.}
\]

Reference: K. V. Kuchar, *Geometrodynamics of Schwarzschild Black Holes*, Phys. Rev. D 50, 3961 (1994), arXiv:gr-qc/9403003, Eqs. (60)--(63).

**Status:** `KNOWN_THEOREM` / primary-source GR result.

The same canonical reduction gives the equivalent vacuum constraints

\[
\boxed{M'(r)=0,\qquad P_{\mathsf R}(r)=0.}
\]

Hence on an exact connected vacuum Schwarzschild bridge,

\[
\boxed{M_+=M_-=m.}
\]

**Status:** `KNOWN_THEOREM` in Kuchar's canonical reduction.

Thus the ordinary intrinsic ADM masses of the two asymptotic ends are equal, not opposite.

---

## 2. The boundary time orientation is already opposite

Kuchar parametrizes the two asymptotic lapses by clocks `tau_±` as

\[
\boxed{N_\pm=\pm\dot\tau_\pm.}
\]

He states explicitly that the left-infinity clock is conventionally oriented so that its parameter decreases from past to future, in order to follow the Schwarzschild Killing time across the Kruskal diagram.

The boundary action becomes

\[
\boxed{
S_{\partial\Sigma}
=-\int dt\,\big(M_+\dot\tau_+ - M_-\dot\tau_-\big).
}
\]

**Status:** `KNOWN_THEOREM` / primary-source result, Kuchar Eq. (68)--(69), equivalently Eq. (127).

For the vacuum solution `M_+=M_-=m`, a single global Killing-time convention therefore assigns opposite coefficients to the two end-time translations even though each end has positive intrinsic ADM mass.

**Status:** `PROVED_HERE` as the interpretation of Kuchar's displayed boundary action.

This is the explicit Schwarzschild realization of the distinction

\[
\boxed{
\text{intrinsic end ADM mass}
\neq
\text{coefficient of a globally oriented two-end time generator}.
}
\]

---

## 3. Two-ended Schwarzschild already gives a charge-sign ambiguity

Let

\[
E_+^{\rm own}=m,
\qquad
E_-^{\rm own}=m
\]

be the ADM energies computed in the standard own-end convention.

For a single global Killing-time orientation, the left time translation is past-directed relative to the left observer's own future. Therefore the oriented Hamiltonian coefficient is

\[
\boxed{
E_-^{\rm Kill}=-E_-^{\rm own}=-m.
}
\]

while

\[
E_+^{\rm Kill}=+m.
\]

**Status:** `PROVED_HERE` from the Kuchar boundary-time convention.

Hence a sign pair

\[
(+m,-m)
\]

in a globally folded description does **not** by itself establish the existence of one positive-mass and one negative-mass Schwarzschild geometry.

**Status:** `PROVED_HERE`.

This is a direct warning for Born-Janus: a charge label and a local Coulomb/Weyl metric coefficient are not the same datum.

---

## 4. Axisymmetric two-ended angular-momentum flux theorem

Now take any vacuum axisymmetric initial data set `(Sigma,q_ij,K_ij)` with two asymptotically flat ends and a globally defined axial Killing field `phi^i` of the initial data.

Define

\[
\Pi^{ij}:=K^{ij}-Kq^{ij}.
\]

The vacuum momentum constraint is

\[
D_j\Pi^{ij}=0.
\]

Because `Pi^{ij}` is symmetric and `phi^i` is Killing,

\[
\Pi^{ij}D_j\phi_i=0.
\]

Therefore

\[
\boxed{
D_j(\Pi^{ij}\phi_i)=0.
}
\]

**Status:** `PROVED_HERE`.

Integrate over a compact region bounded by large spheres `S_+` and `S_-` in the two asymptotic ends. With each boundary normal chosen outward from the compact region into its own end,

\[
0
=\int_\Omega D_j(\Pi^{ij}\phi_i)dV
=\oint_{S_+}\Pi^{ij}\phi_i s_jdS
+\oint_{S_-}\Pi^{ij}\phi_i s_jdS.
\]

Thus, for the same globally extended axial generator `phi`,

\[
\boxed{
J_+[\phi]+J_-[\phi]=0.
}
\]

**Status:** `PROVED_HERE`.

No assumption about a Janus completion enters this statement; it is a consequence of the vacuum momentum constraint and axisymmetry.

---

## 5. Kerr supplies the relevant two-ended benchmark

Standard Kerr initial data are vacuum and axisymmetric, and the usual nonextreme black-hole initial slice has the two-ended asymptotically-flat topology used in standard conformal constructions. Dain's treatment of Kerr initial data explicitly places the Kerr conformal data in the class with the two singular/asymptotic end points required by the momentum-constraint construction and identifies the angular momentum parameter by `|J|=am`.

Reference: S. Dain, *Initial data for a head on collision of two Kerr-like black holes with close limit*, Phys. Rev. D 64, 124002 (2001), arXiv:gr-qc/0103030, especially the review of Kerr data and the multi-end momentum-constraint construction.

**Status:** `KNOWN_THEOREM` for the standard Kerr initial-data properties used here.

Combining the two-end mass statement with Section 4, a standard positive-mass two-ended Kerr slice has, with one fixed globally extended axial generator,

\[
\boxed{
(M,J)_+^{\rm own}=(M,J),
\qquad
(M,J)_-^{\rm own}=(M,-J).
}
\]

**Status:** `PROVED_HERE` under the stated common-generator convention.

The sign of the second angular momentum is a boundary-orientation/generator statement; choosing the opposite axial generator at the second end would of course relabel it.

---

## 6. One overall end-orientation character reproduces the JSG pattern

Introduce an oriented comparison character

\[
\epsilon_+=+1,
\qquad
\epsilon_-=-1,
\]

and define parent-oriented end charges by

\[
Q_E^{\rm par}=\epsilon_EQ_E^{\rm own}
\]

for a fixed globally compared generator convention.

Then the minus-end Kerr charges become

\[
\boxed{
(M,J)_-^{\rm par}=(-M,+J).
}
\]

This is precisely the finite-dimensional JSG grading

\[
P^\mu\ \text{odd},
\qquad
J^{\mu\nu}\ \text{even}
\]

on the mass/spin benchmark.

**Status:** `PROVED_HERE` as an oriented two-end charge construction, using the `SOURCE_JANUS` JSG grading as the target.

Thus the orientation-twist mechanism found in the preceding abstract moment-map pass has an explicit ADM analogue.

---

## 7. Important underdetermination theorem: JSG charge grading does not select negative-M geometry

The construction in Sections 1--6 uses an ordinary positive-mass two-ended Schwarzschild/Kerr geometry. Nevertheless its parent-oriented end charges can be labeled

\[
(-M,+J)
\]

on the opposite end.

Therefore the implication

\[
\boxed{
(P^0,J)\mapsto(-P^0,+J)
\quad\Longrightarrow\quad
\text{the second physical metric has a negative-mass Kerr/Schwarzschild Coulomb tail}
}
\]

is false.

**Status:** `REFUTED` for that implication.

Equivalently,

\[
\boxed{
\text{JSG coadjoint grading alone underdetermines the local metric/curvature sheet relation.}
}
\]

**Status:** `PROVED_HERE`.

This strengthens the project's general distinction between charge grading and metric/readout grading.

---

## 8. Pure deck/isometric end is still not a Janus metric completion

The preceding result does **not** rescue the pure-deck construction.

If the two physical readouts are merely the two isometric ends of one positive-mass Kerr/Schwarzschild geometry, the local curvature/Coulomb response is not the Janus opposite-response metric required by the existing weak-field source and geodesic benchmarks.

The project already established

\[
\boxed{g_-=\tau^*g_+\ \text{alone}}
\]

as insufficient because it gives isometric geometries.

**Status:** prior `REFUTED`.

The new calculation shows only that **the asymptotic JSG charge signs cannot distinguish that insufficient pure-deck case from a genuinely sign-reversed physical metric**.

**Status:** `PROVED_HERE`.

So the physical curvature/readout tests remain indispensable.

---

## 9. Boundary sign double-counting no-go

Now take instead a candidate physical minus metric whose **intrinsic** asymptotic charges already have the Kerr/Janus pattern

\[
\boxed{
(M,J)_-^{\rm intr}=(-M,+J).
}
\]

For example, this is the charge pattern suggested by the explicit parameter transformation

\[
(M,a)\mapsto(-M,-a),
\qquad J=Ma\mapsto J.
\]

If one now multiplies the entire minus charge block by an additional independent end-orientation character `epsilon_-=-1`, one gets

\[
\boxed{
(M,J)_-^{\rm par}=(+M,-J),
}
\]

which is the **opposite** of the JSG target.

Therefore the package

\[
\boxed{
\text{intrinsic negative-M/+J metric charge}
+\text{independent overall minus orientation of all charges}
}
\]

is inconsistent with the JSG grading.

**Status:** `REFUTED`.

This is the boundary analogue of the scalar-source sign double counting already found in the bulk.

---

## 10. Correction to the Kerr benchmark interpretation

The previously derived metric parameter map

\[
\boxed{(M,a)\mapsto(-M,-a)}
\]

and its curvature/Teukolsky consequences remain valid **as a metric/readout benchmark within the conventions in which they were derived**.

**Status:** prior `PROVED_HERE` for that metric benchmark.

What must be withdrawn is the stronger interpretation

> “because this parameter map gives `(M,J)->(-M,+J)`, it independently proves that the JSG charge grading has been realized.”

The two-ended ADM calculation supplies a counterexample to uniqueness of that inference: an isometric positive-mass geometry plus orientation already gives the same coadjoint sign labels.

Hence that stronger charge-mechanism inference is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `REFUTED`.

The metric benchmark and the charge benchmark must be tested separately and then glued without double counting.

---

## 11. Consequence for the anti-symplectic boundary map

The hard compact-support/radiative Born-Janus fold is anti-symplectic in the tested reduced/Cauchy and Ashtekar-Streubel sectors.

**Status:** prior `PROVED_HERE`.

But the BMS analysis already showed that the soft block has a different canonical sign, and the present ADM calculation shows that the Coulomb/Poincare charge block has an independent orientation issue.

Therefore there is no justification for imposing one uniform statement

\[
J^*\Omega=-\Omega
\]

on every hard, soft and asymptotic charge component with a single notion of intrinsic orientation.

**Status:** `PROVED_HERE` as a limitation of the previous blanket formulation, using the already proved hard/soft split and the explicit two-end charge calculation.

A viable full phase-space architecture may instead require a graded boundary decomposition, schematically

\[
\boxed{
J_{\rm bulk,rad}^{*}\Omega_{\rm bulk,rad}=-\Omega_{\rm bulk,rad},
\qquad
J_{\rm bdry}^{*}\Omega_{\rm bdry}=+\Omega_{\rm bdry}
}
\]

after the appropriate end-orientation convention is included.

**Status:** `CONJECTURE` as the global completion; the need not to assume a uniform sign is `PROVED_HERE`.

This is qualitatively consistent with the independently derived BMS hard/soft sign split.

---

## 12. Coulomb sign-lock problem

The project now faces a sharper binary choice in the asymptotic Coulomb block.

### Route A — physical metric carries the Janus sign

The minus readout itself has an opposite Coulomb/Weyl tail and intrinsic charges like

\[
(-M,+J).
\]

Then **do not** apply an additional overall orientation sign to that same charge block. The boundary sheet map must have the canonical character that leaves the already-correct intrinsic JSG grading intact.

**Status:** `CONJECTURE` as the completion route; the no-double-sign requirement is `PROVED_HERE`.

### Route B — geometry is isometric/positive-mass, sign is only oriented charge

The two intrinsic ends have `(M,J)` and `(M,-J)` and the orientation character produces `(-M,+J)`.

This realizes the JSG charge labels but fails the already-required nontrivial Janus local metric response if used as the whole completion.

**Status:** `REFUTED` as a complete Janus metric model, though `PROVED_HERE` as a charge-label realization.

Therefore a successful Born-Janus completion cannot evade the metric reconstruction problem by hiding the whole Janus sign in boundary orientation.

---

## 13. Most discriminating next boundary test

The next calculation must simultaneously use the **physical minus metric readout** and the covariant phase-space/ADM boundary form.

For an explicit asymptotically flat 1PM/2PM readout, compute

\[
\boxed{
\delta H_\xi^{\pm}
=\Omega_\pm(\delta g_\pm,\mathcal L_\xi g_\pm)
}
\]

with all target-end orientations stated.

Then test separately:

1. intrinsic ADM/Bondi mass and angular momentum extracted from `g_-`;
2. the generator automorphism `alpha_PT`;
3. the orientation of the target symplectic/boundary form;
4. the final JSG charge labels.

A sign may enter **once**, but not twice.

The decisive consistency condition is

\[
\boxed{
\text{metric Coulomb sign}
+\text{generator/end orientation bookkeeping}
\Longrightarrow
(P_-^{JSG},J_-^{JSG})=(-P_+,+J_+)
}
\]

without changing an already-correct sign a second time.

**Status:** `CONJECTURE` as the remaining global boundary construction problem.

---

## 14. Strategic conclusion

The preceding orientation-twist pass was algebraically correct as a possible charge convention, but it was too close to being promoted to a universal physical mechanism.

The explicit two-ended ADM calculation gives the necessary correction:

\[
\boxed{
\text{JSG charge sign}
\neq
\text{unique diagnostic of negative-mass geometry}.
}
\]

**Status:** `PROVED_HERE`.

The same sign can arise from ordinary positive-mass geometry plus end orientation.

At the same time,

\[
\boxed{
\text{negative-M physical readout sign}
+\text{independent global orientation sign}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

as a combined JSG mechanism.

The clean next frontier is therefore the **Coulomb/boundary symplectic character of the actual non-isometric Janus metric readout**, not another abstract charge-sign argument.