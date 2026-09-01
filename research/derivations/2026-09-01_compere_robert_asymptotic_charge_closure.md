# Compère–Robert 2026: invariant super-Lorentz matching and closure of the asymptotic Poincaré charge block

**Date:** 2026-09-01

## Purpose

The preceding Born–Janus asymptotic passes had reduced the problem to a very narrow question: whether the null-infinity Wald–Zoupas/improved Lorentz description and the nonlinear spatial-infinity Beig–Schmidt description define compatible physical Lorentz charges once the forced nonlinear subleading response is separated from the charge-carrying homogeneous data.

A new primary result directly addresses this point:

- G. Compère and S. Robert, *Conservation law of super-Lorentz charges across spatial infinity*, arXiv:2606.26848 (2026).

They construct supertranslation-invariant super-Lorentz charges from Bondi–Sachs data, construct the corresponding supertranslation/log-translation invariant objects at spatial infinity, and prove their conservation/matching across `i^0` under assumptions designed to be compatible with generic gravitational scattering, including tails and peeling violations.

**Status:** `KNOWN_THEOREM`.

This paper is not about Janus. The use made of it below is to test whether standard GR asymptotic geometry supplies a consistent carrier for the Janus/JSG finite Poincaré grading

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
\]

The JSG grading is `SOURCE_JANUS`; every composition with the GR matching map is our completion.

---

## 1. What Compère–Robert actually prove

Under their hypotheses, the leading asymptotic field is encoded by supermomentum, dual supermomentum and a global supertranslation frame. At subleading order they identify three further charge families: super-Lorentz, leading-tail and leading peeling-breaking charges.

They provide invariant definitions at both null and spatial infinity and derive a conservation law across spatial infinity using the homogeneous/inhomogeneous decomposition of the relevant fields on the boundary `dS_3`.

**Status:** `KNOWN_THEOREM`.

This materially improves the older restricted Lorentz-matching benchmark used in this project because the new framework is explicitly built to tolerate generic scattering features such as tails and polyhomogeneous/peeling-violating asymptotics.

**Status:** `KNOWN_THEOREM` as a statement of the paper's scope.

---

## 2. Invariant corner super-Lorentz aspect

At the null-infinity corners, Compère–Robert introduce a supertranslation-invariant subleading aspect. In their notation the invariant combination has the form

\[
\boxed{
\mathcal N_A^{\mathrm{inv}\,\pm(0)}
=
\mathcal N_A^{\pm(0)}
-3\mathcal M_{AB}^{\pm(0)}\nabla^B C^{\pm(0)}
-C^{\pm(0)}\nabla^B\mathcal M_{AB}^{\pm(0)}.
}
\]

**Status:** `KNOWN_THEOREM` (Compère–Robert 2026, invariant corner definition in Sec. 2).

The important conceptual point is that the physical asymptotic Lorentz observable is an **improved/composite aspect**, not the raw Bondi angular-momentum coefficient. This independently supports the project's earlier raw-`N_A` no-go and CWY/Wald–Zoupas repair logic.

**Status:** `PROVED_HERE` as the comparison with the project architecture.

The paper also notes that certain quasi-conserved shifts with the same matching parity amount to changes of charge basis/nonlinear redefinitions rather than new physical charges.

**Status:** `KNOWN_THEOREM` in the charge-basis discussion of the paper.

Therefore an apparent difference between two improved corner representatives is not by itself a no-go; the invariant question is whether it changes the physical charge outside the allowed charge-basis/coboundary class.

**Status:** `PROVED_HERE`.

---

## 3. Exact field-odd / charge-even mechanism

For a smooth sphere vector field `Y^A`, the corner super-Lorentz charges are defined with opposite future/past orientation conventions. Schematically, in the conventions of the paper,

\[
\boxed{
Q_Y^{\mathcal I^+}
=\frac1{8\pi}\int_{S^2}Y^A\mathcal N_A^{+(0)},
}
\]

\[
\boxed{
Q_Y^{\mathcal I^-}
=-\frac1{8\pi}\int_{S^2}({}^*Y^A)\mathcal N_A^{-(0)}.
}
\]

**Status:** `KNOWN_THEOREM` (Compère–Robert 2026, corner charge definitions).

Their matching theorem gives for the invariant aspect

\[
\boxed{
{}^*\mathcal N_A^{\mathrm{inv}+(0)}
=-\mathcal N_A^{\mathrm{inv}-(0)}.
}
\]

**Status:** `KNOWN_THEOREM` (their antipodal matching result).

Substituting this odd **field/aspect** relation into the oriented past charge gives

\[
\begin{aligned}
Q_Y^{\mathcal I^-}
&=-\frac1{8\pi}
\int({}^*Y)^A\mathcal N_A^-\\
&=+\frac1{8\pi}
\int({}^*Y)^A({}^*\mathcal N_A^+)\\
&=Q_Y^{\mathcal I^+},
\end{aligned}
\]

with the sphere identification understood in the same conventions as the theorem.

Hence

\[
\boxed{
\text{super-Lorentz aspect odd}
\quad\Longrightarrow\quad
\text{oriented super-Lorentz charge even/conserved}.
}
\]

**Status:** `PROVED_HERE` from the `KNOWN_THEOREM` charge definitions and matching relation.

For `ell=1`, this includes the six ordinary Lorentz charges. Thus standard GR provides an exact and convention-controlled realization of the sign mechanism needed for

\[
\boxed{J_-^{\mu\nu}=+J_+^{\mu\nu}}
\]

at the **charge carrier** level.

**Status:** `PROVED_HERE` for compatibility with the Janus/JSG Lorentz grading; the grading itself is `SOURCE_JANUS`.

This is stronger and cleaner than the project's earlier hand bookkeeping with raw angular-momentum aspects.

---

## 4. Standard GR matching does not give Janus `P -> -P`

Compère–Robert's leading mass/supermomentum matching is the standard GR scattering matching. In their conventions the leading mass aspect is antipodally identified with the **same physical charge**, not with a Janus sign reversal.

**Status:** `KNOWN_THEOREM`.

Therefore the new theorem must not be misread as deriving

\[
P_-^\mu=-P_+^\mu.
\]

It does not.

**Status:** `PROVED_HERE` as a scope distinction.

The Janus sign on four-momentum remains an extra cross-sheet coadjoint grading supplied by the JSG target.

**Status:** `SOURCE_JANUS` for the target grading.

This distinction is essential: standard GR supplies the **transport/matching infrastructure**; the Janus completion supplies a second sheet/fiber action on the transported Poincaré charge.

---

## 5. Poincaré grading is an exact Lie-algebra automorphism

Let the Poincaré algebra satisfy schematically

\[
[J,J]\sim J,
\qquad
[J,P]\sim P,
\qquad
[P,P]=0.
\]

Define

\[
\boxed{
\Gamma_{JSG}(J_{\mu\nu})=+J_{\mu\nu},
\qquad
\Gamma_{JSG}(P_\mu)=-P_\mu.
}
\]

Then

\[
[\Gamma J,\Gamma J]=[J,J]=\Gamma[J,J],
\]

\[
[\Gamma J,\Gamma P]=[J,-P]=-[J,P]=\Gamma[J,P],
\]

and

\[
[\Gamma P,\Gamma P]=0=\Gamma[P,P].
\]

Thus

\[
\boxed{\Gamma_{JSG}\in\operatorname{Aut}(\mathfrak{iso}(1,3)).}
\]

**Status:** `PROVED_HERE`.

It is involutive:

\[
\boxed{\Gamma_{JSG}^2=I.}
\]

**Status:** `PROVED_HERE`.

On the dual/coadjoint charge space this induces the corresponding Poisson automorphism.

**Status:** `KNOWN_THEOREM` for the dual of a Lie-algebra automorphism + `PROVED_HERE` application.

The Poincaré Casimirs remain invariant:

\[
P^2\mapsto P^2,
\]

while the Pauli–Lubanski vector

\[
W^\mu=\frac12\epsilon^{\mu\nu\rho\sigma}P_\nu J_{\rho\sigma}
\]

obeys

\[
W^\mu\mapsto-W^\mu,
\qquad
W^2\mapsto W^2.
\]

**Status:** `PROVED_HERE`.

This is a classical charge-algebra statement. It does **not** evade the previously recorded quantum positive-energy/Wigner no-go.

**Status:** `PROVED_HERE` as a scope distinction.

---

## 6. Formal cross-sheet charge deck

Let

\[
\Sigma_{i^0}^{GR}:\mathcal Q_{in}\to\mathcal Q_{out}
\]

be the standard GR antipodal/corner transport on the finite Poincaré charge block, as supplied by the spatial-infinity matching theorem.

**Status:** `KNOWN_THEOREM` for the GR transport, under the paper's asymptotic assumptions.

Define the Born–Janus **charge-level** cross-sheet map

\[
\boxed{
\mathscr J_{charge}
:=\Gamma_{JSG}\circ\Sigma_{i^0}^{GR}.
}
\]

**Status:** definition of our completion candidate.

After the standard GR corner identification, `Sigma` transports conserved charges with the usual signs. Therefore

\[
\boxed{
\mathscr J_{charge}:(P^\mu,J^{\mu\nu})
\longmapsto
(-P^\mu,+J^{\mu\nu}).
}
\]

**Status:** `PROVED_HERE` at the finite Poincaré charge level.

Because the standard transport is invertible and Poincaré-equivariant, the two opposite cross-boundary maps built from `Gamma_JSG` and the inverse GR transport are mutual inverses. In the identified charge fiber this reduces to

\[
\boxed{\mathscr J_{charge}^2=I.}
\]

**Status:** `PROVED_HERE` at the formal charge-space level.

This is the exact boundary analogue of the hard cross-Møller groupoid construction.

**Status:** `PROVED_HERE` as a structural analogy.

Crucially, the existence of this charge-space involution does **not** prove that a metric/history readout realizing it exists globally.

**Status:** `CONJECTURE` for the physical Møller/deck lift.

---

## 7. Homogeneous versus sourced fields: standard GR now supplies the needed quotient

At spatial infinity Compère–Robert explicitly separate inhomogeneous/sourced solutions from homogeneous charge data. In their invariant variables one has a structure of the form

\[
\boxed{J_a=J_a^{(S)}+\widehat J_a,}
\]

where `J_a^(S)` is a particular inhomogeneous solution determined by lower-order fields and `hat J_a` solves the corresponding homogeneous equation.

**Status:** `KNOWN_THEOREM` (Compère–Robert 2026, spatial-infinity charge construction).

The super-Lorentz charge is extracted from the homogeneous charge-carrying part after subtraction of the sourced primitive.

**Status:** `KNOWN_THEOREM`.

This is precisely the asymptotic distinction the project had been forced to discover independently:

\[
\boxed{
\text{forced/common nonlinear response}
\neq
\text{new homogeneous physical datum}.
}
\]

**Status:** `PROVED_HERE` as the match between the external theorem and our architecture.

It does not prove the bulk Born–Janus no-second-graviton statement. It proves only that, at spatial infinity in standard GR, nonlinear sourced subleading fields can be separated from the homogeneous charge-carrying quotient without treating the sourced piece as a new free charge datum.

**Status:** `PROVED_HERE` as the exact scope.

This resolves the main conceptual defect in the previous raw-`beta_ab` attempt: the Janus grading should be placed on the **invariant/homogeneous charge quotient**, not on the complete sourced raw tensor.

**Status:** `PROVED_HERE`.

---

## 8. Status of the earlier WZ half-corner dressing

The project introduced on a fixed soft leaf

\[
Q_X^\sharp=Q_{WZ,X}+k_X[h;s]
\]

because the mixed soft-hard WZ Lorentz-flux parity defect integrated to a corner coboundary.

**Status:** prior `PROVED_HERE`.

At the `i^0` anchor, choosing

\[
s=\sigma|_{i^0},
\qquad
h=\sigma-s
\]

gives

\[
k_X|_{i^0}=0,
\]

so

\[
Q_X^\sharp|_{i^0}=Q_{WZ,X}|_{i^0}.
\]

**Status:** prior `PROVED_HERE`.

The Compère–Robert theorem now supplies a more invariant corner charge basis than our ad hoc fixed-soft representative. Therefore the correct updated interpretation is:

\[
\boxed{
Q_X^\sharp\text{ is a useful local/fixed-soft representative, not the canonical global definition.}
}
\]

**Status:** `PROVED_HERE` as a methodological correction.

We do **not** claim

\[
Q_X^\sharp(u)=Q_X^{CR}(u)
\]

on arbitrary finite cuts. Compère–Robert's super-Lorentz aspect is fundamentally a corner/asymptotic object and is nonlocally reconstructed from Bondi data; an all-cut equality is neither required nor established.

**Status:** `REFUTED` for any assertion that this equality has already been proved.

At the Poincaré corner, however, both descriptions agree on the same matched physical Lorentz charge under their common domain of validity.

**Status:** `PROVED_HERE` conditional on the standard matching assumptions and the prior anchor construction.

---

## 9. The old affine-cocycle frontier is partially resolved

The previous frontier asked whether the WZ half-corner and the Beig–Schmidt/Compère–Dehouck descriptions differed by an allowed affine moment-map cocycle or by a genuine state-dependent obstruction.

Compère–Robert show that invariant super-Lorentz charges can be represented consistently in both Bondi–Sachs and Beig–Schmidt languages and conserved across `i^0`.

**Status:** `KNOWN_THEOREM`.

They also identify a class of quasi-conserved same-parity shifts as charge-basis changes/nonlinear redefinitions.

**Status:** `KNOWN_THEOREM`.

Therefore the broad possibility

\[
\boxed{
\text{“Bondi and spatial-infinity improved Lorentz moment maps are intrinsically incompatible”}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

within the Compère–Robert asymptotic class.

**Status:** `REFUTED`.

The more specific identity between our finite-cut `Q^sharp` representative and their invariant corner representative remains unproved and is no longer a necessary P0 condition.

**Status:** `PROVED_HERE` as a reprioritization.

---

## 10. What is now closed asymptotically

### Finite Poincaré charge carrier

Standard GR supplies a consistent, invariant null/spatial matching infrastructure for the Lorentz charges; the physical Lorentz charge is conserved/even although its invariant aspect has odd antipodal parity.

**Status:** `KNOWN_THEOREM` + `PROVED_HERE` for the field-odd/charge-even deduction.

### Janus finite charge grading

Composition with the exact Poincaré automorphism

\[
\Gamma_{JSG}(P,J)=(-P,+J)
\]

gives an involutive cross-sheet **charge-space** deck.

**Status:** `PROVED_HERE`.

Thus the asymptotic finite Poincaré charge block is no longer the dominant unresolved algebraic problem.

**Status:** `PROVED_HERE`.

---

## 11. What is emphatically not closed

### 11.1 Full hard+soft symplectic realization

The established mixed sign remains

\[
J_h^*\Omega_h=-\Omega_h,
\qquad
J_s^*\Omega_s=+\Omega_s.
\]

Therefore no uniform standard product sign makes the full hard+nondegenerate-canonical-soft deck graph Lagrangian.

**Status:** prior `PROVED_HERE`; no-go unchanged.

Compère–Robert solve a **charge/matching** problem, not this full symplectic one.

### 11.2 Metric/history lift

The charge-space deck

\[
\mathscr J_{charge}=\Gamma_{JSG}\circ\Sigma_{i^0}^{GR}
\]

does not by itself prove existence of a global spacetime metric readout

\[
g_- = \widehat{\mathscr J}_{+-}[g_+]
\]

that realizes it and also satisfies the Born–Janus matter chain rule.

**Status:** `CONJECTURE`.

### 11.3 Full BMS extension

The finite JSG grading must not be extended by hand to a uniform sign on all supertranslations. The project already proved that such a uniform odd extension fails in the minimal soft phase-space conventions.

**Status:** prior `REFUTED`.

Compère–Robert provide a richer six-family asymptotic charge basis, but no Janus/JSG grading on that entire infinite-dimensional charge system is published or derived here.

**Status:** `CONJECTURE` if such an extension is desired.

### 11.4 QFT

Nothing in the classical asymptotic charge theorem changes the previously recorded positive-energy/Wigner/soft-graviton quantum no-go results under their hypotheses.

**Status:** `PROVED_HERE` as scope.

---

## 12. New priority shift

The asymptotic charge program has now done enough to stop being the main P0 bottleneck. The remaining serious classical tests are:

1. **nonlinear two-boundary existence/uniqueness** for the Møller/composite action modulo Diff;
2. **finite-amplitude/strong-field zero-boundary spectrum** beyond the weak Gaussian PASS;
3. **full hard/soft symplectic realization** only to the extent needed to show that the physical metric/history deck exists globally without a new canonical pair;
4. **stationary/cosmological zero-mode lift**: realize the charge-space `M -> -M, J -> J` in an actual Schwarzschild/Kerr readout and then attack FLRW.

The finite Poincaré charge matching itself is no longer P0.

**Status:** `PROVED_HERE` as a project-strategy consequence of the external theorem and the preceding calculations.

---

## 13. Falsifier going forward

The key asymptotic falsifier is no longer a sign mismatch of raw Bondi/Beig–Schmidt coefficients.

It is:

\[
\boxed{
\text{Does there exist a metric/history Møller deck whose induced invariant corner moment map equals }
\Gamma_{JSG}\circ\Sigma_{i^0}^{GR}
\text{ while retaining one gravitational phase space?}
}
\]

A proof that no such lift exists, despite the consistent charge-level automorphism, would be a genuine asymptotic no-go for the current completion.

**Status:** `CONJECTURE` / open falsifier.

Conversely, charge-level consistency alone is not enough to declare the completion solved.

**Status:** `PROVED_HERE`.