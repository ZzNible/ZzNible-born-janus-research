# Layer-II tightening: non-additive matter constraints and matter-dependent readouts

**Date:** 2026-09-04

## Executive result

Layer I now contains a nontrivial healthy reduced scalar dust+radiation patch with reconstructed even dynamic soldering. The remaining question is whether such a patch can come from a **regular local one-HDA parent**.

Two candidate escape routes listed in `docs/open_questions.md` can be sharply constrained:

1. **non-additive local matter scalar constraint**;
2. **matter-dependent physical metric readouts**.

Under the project assumptions of two independent matter sectors, exact own-sheet minimal matter dynamics, source-rich matter data, and one parent local scalar generator, both routes collapse unless they become variationally trivial or change a core assumption.

The main results are:

### A. Non-additive local matter scalar constraints

Let the parent local scalar density depend on two independent matter scalar densities through

\[
\boxed{\mathcal C_m=F(z;\mathcal C_+,\mathcal C_-).}
\]

The Hamiltonian vector field of sector `+` is multiplied by

\[
\boxed{F_+:=\partial F/\partial\mathcal C_+.}
\]

If the physical `+` metric/readout is matter-independent and `+` matter must evolve minimally with a lapse/shift determined only by the gravitational parent state `z`, then `F_+` cannot depend on the independently specifiable `minus` matter density. Source-rich independence therefore requires

\[
\boxed{F_{+-}=0.}
\]

Similarly from the minus sector.

Hence locally

\[
\boxed{F(z;C_+,C_-)=F_+(z;C_+)+F_-(z;C_-)+F_G(z).}
\]

If one further requires standard minimal Hamiltonian evolution for arbitrary amplitudes of each matter sector, each one-sector dependence must be affine in its own matter constraint:

\[
\boxed{F_+(z;C_+)=\ell_+(z)C_++V_+(z),}
\]

\[
\boxed{F_-(z;C_-)=\ell_-(z)C_-+V_-(z).}
\]

Thus the apparently non-additive escape collapses back to the additive/readout-lapse class already constrained by the one-HDA cone/mixed-stress results.

Result:

\[
\boxed{\texttt{REFUTED: generic local non-additive }F(C_+,C_-)\texttt{ preserves two independent exact minimal matter flows with matter-independent readouts.}}
\]

### B. Matter-dependent metric readouts

If

\[
\boxed{g_\sigma=g_\sigma[z,\psi_+,\psi_-],}
\]

then variation of the matter action contains the chain-rule term

\[
\boxed{
\frac{\delta S_m^\sigma}{\delta\psi_\sigma}
=E_\sigma^{min}
+\frac12\sqrt{|g_\sigma|}
T_\sigma^{\mu\nu}
\frac{\delta g_{\sigma\mu\nu}}{\delta\psi_\sigma}
+\text{cross-sector metric terms}.
}
\]

For source-rich stresses and arbitrary local matter perturbations, exact own-sheet minimal equations require the source-visible derivative `D_{psi_sigma}g_sigma` to vanish on the physical matter tangent, modulo terms proportional to the matter equations or fixed/superselected charges.

Therefore generic matter dependence produces nonminimal/fifth-force/self-interaction terms rather than rescuing the one-HDA algebra.

Result:

\[
\boxed{\texttt{REFUTED: generic local matter-dependent readouts preserve exact independent minimal matter equations while providing a new HDA repair.}}
\]

Combined with the existing configuration-only and regular momentum-dependent obstructions, this leaves the regular local Layer-II problem with a much smaller set of genuine escapes:

- singular/irregular constraint conversion;
- a nonlocal parent scalar generator / history-dependent lift;
- abandoning exact independent minimal matter;
- adding additional gauge/constraint structure whose DOF count must be redone.

No claim is made that all conceivable local field theories are refuted. The theorem applies to the explicit source-rich, regular, exact-minimal class stated below.

---

## 1. Assumptions

We test a local parent canonical theory with:

**L1.** One gravitational phase space `z` and one diagonal parent HDA.

**L2.** Two independent matter sectors with canonical variables `psi_+`, `psi_-` and independently specifiable local Cauchy data.

**L3.** Each sector is required to obey its own standard minimal matter equations in a physical metric `g_sigma`.

**L4.** In the non-additive test, `g_sigma=g_sigma[z]` is matter-independent.

**L5.** Matter is source-rich: local values of the two matter Hamiltonian/stress densities can be varied independently on an open patch.

**L6.** Constraints/readouts are regular enough for ordinary functional differentiation.

Status: assumptions of the tested class.

---

## 2. Generic non-additive local scalar density

Let

\[
\boxed{
\mathcal C[N]
=\int d^3x\,N
\left[
\mathcal C_G(z)
+F(z;\mathcal C_+(z,\psi_+),\mathcal C_-(z,\psi_-))
\right].
}
\]

Status: definition.

Here `C_+` and `C_-` denote the standard local scalar densities that would generate the two minimal matter flows once dressed by the corresponding gravitational lapse/readout factors.

No additivity is assumed initially.

---

## 3. Hamiltonian flow of plus matter

For any plus matter observable `A_+[psi_+]`, independence of canonical sectors gives

\[
\{A_+,\mathcal C_-\}=0.
\]

Therefore

\[
\boxed{
\dot A_+
=\{A_+,\mathcal C[N]\}
=\int d^3x\,N\,F_+(x)
\{A_+,\mathcal C_+(x)\},
}
\]

where

\[
\boxed{F_+:=\frac{\partial F}{\partial \mathcal C_+}.}
\]

Status: `PROVED_HERE` by the chain rule and independent matter brackets.

Thus the effective local lapse multiplying the plus matter Hamiltonian flow is

\[
\boxed{N_+^{eff}=N F_+.}
\]

Status: `PROVED_HERE`.

Similarly,

\[
\boxed{N_-^{eff}=N F_-.}
\]

---

## 4. Independent minimality forces vanishing mixed derivative

Under assumption L4, the physical plus metric and hence the physical lapse/shift seen by plus matter are functions of `z` only.

Therefore the coefficient multiplying the standard plus matter Hamiltonian vector field may depend on `z`, but it may not depend on the independently variable local minus matter density.

Hence

\[
\boxed{
\frac{\partial F_+}{\partial\mathcal C_-}=0.
}
\]

That is,

\[
\boxed{F_{+-}=0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

using source-rich independence.

The same result follows from demanding that the minus matter flow not depend on arbitrary plus matter data.

---

## 5. Local separability theorem

On a connected local patch, the condition

\[
F_{+-}=0
\]

implies

\[
\boxed{
F(z;C_+,C_-)
=f_+(z;C_+)+f_-(z;C_-)+f_0(z).
}
\]

Status: `KNOWN_THEOREM` / elementary integration of the mixed-partial condition.

Therefore the genuinely mixed local matter nonlinearity is absent.

Status: `PROVED_HERE`.

This already removes the proposed use of a local `C_+ C_-` or more general mixed matter function as a way to repair the HDA while retaining exact independent minimal matter flows.

---

## 6. Exact standard minimal flow forces affine one-sector dependence

For plus matter, after separability,

\[
\dot A_+
=\int N\,\partial_{C_+}f_+(z;C_+)
\{A_+,C_+\}.
\]

Exact minimal evolution in a metric readout `g_+[z]` requires the effective lapse factor to be a function of the gravitational state, not of the instantaneous amplitude/value of the matter Hamiltonian density itself.

With source-rich matter, `C_+` varies independently over an open interval. Therefore

\[
\boxed{
\partial_{C_+}f_+(z;C_+)=\ell_+(z).
}
\]

Integrating,

\[
\boxed{
f_+(z;C_+)=\ell_+(z)C_++V_+(z).}
\]

Status: `PROVED_HERE`.

Similarly,

\[
\boxed{
f_-(z;C_-)=\ell_-(z)C_-+V_-(z).}
\]

Thus

\[
\boxed{
F
=\ell_+(z)C_+
+\ell_-(z)C_-
+V(z).
}
\]

Status: `PROVED_HERE`.

The `V(z)` term can be absorbed into the gravitational scalar constraint/potential.

Therefore the allowed matter dependence is precisely additive and linear in the independent matter constraints.

---

## 7. Consequence for the HDA escape

The non-additive route was supposed to generate new cross-bracket terms capable of repairing the one-HDA mismatch between the two physical matter cones/readouts.

But exact independent minimality removes the mixed nonlinearity before the HDA is even tested.

The theory is driven back to

\[
\boxed{
\mathcal C
=\mathcal C_G^{eff}(z)
+\ell_+(z)\mathcal C_+
+\ell_-(z)\mathcal C_-.
}
\]

Status: `PROVED_HERE`.

This is the additive matter scalar class already subject to:

- configuration-only cone universality;
- odd-TT obstruction;
- regular momentum-dependent mixed-stress obstruction.

Status: prior `PROVED_HERE / REFUTED` results.

Hence:

\[
\boxed{
\texttt{REFUTED: local non-additivity of }F(C_+,C_-)
\texttt{ is a new repair while L1--L6 and exact minimality are retained.}
}
\]

---

## 8. Possible loophole: global charges instead of local densities

A coefficient may depend on a conserved global/superselected charge `Q_-` without making the instantaneous local plus flow depend on arbitrary local minus Cauchy data.

Status: `PROVED_HERE` as a logical distinction.

But then the dependence is boundary/global/nonlocal rather than a new local scalar-density coupling.

Status: `PROVED_HERE`.

Such a route belongs naturally to Layer I/base-charge or a nonlocal Layer-II lift, not to the regular local non-additive escape tested here.

---

## 9. Generic matter-dependent metric readout

Now drop L4 and allow

\[
\boxed{g_\sigma=g_\sigma[z,\psi_+,\psi_-].}
\]

Consider one matter action

\[
S_m^\sigma[g_\sigma(z,\psi),\psi_\sigma].
\]

Vary with respect to `psi_sigma`.

By the functional chain rule,

\[
\boxed{
\delta_{\psi_\sigma}S_m^\sigma
=\left.\delta_{\psi_\sigma}S_m^\sigma\right|_{g_\sigma\ fixed}
+\frac12\int d^4x\sqrt{|g_\sigma|}
T_\sigma^{\mu\nu}\,\delta_{\psi_\sigma}g_{\sigma\mu\nu}.
}
\]

Status: `KNOWN_THEOREM` / direct variational chain rule.

Thus the matter Euler-Lagrange equation is

\[
\boxed{
E_\sigma^{min}
+\frac12(D_{\psi_\sigma}g_\sigma)^\dagger
(\sqrt{|g_\sigma|}T_\sigma)
+\text{terms from other matter actions whose metrics depend on }\psi_\sigma
=0.
}
\]

Status: `PROVED_HERE`.

---

## 10. Exact minimal own-sheet equations constrain the derivative

Exact own-sheet minimality demands

\[
\boxed{E_\sigma^{min}=0}
\]

as the physical matter equation, without an extra force/self-interaction term generated by the reconstruction.

For source-rich stress tensors on an open matter patch, the contraction

\[
(D_{\psi_\sigma}g_\sigma)^\dagger T_\sigma
\]

cannot vanish identically for arbitrary `T_sigma` unless the source-visible part of

\[
D_{\psi_\sigma}g_\sigma
\]

vanishes, is pure gauge/degenerate against all allowed stresses, or is proportional to matter equations and hence removable by a variationally trivial field redefinition.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the source-rich nondegeneracy assumption.

Therefore generic local matter dependence of the physical metric changes the matter equation.

---

## 11. Cross-sector matter dependence is even more restrictive

Suppose

\[
g_- = g_-[z,\psi_+].
\]

Then varying plus matter produces a term from the minus matter action:

\[
\boxed{
\delta_{\psi_+}S_m^-
=\frac12\int\sqrt{|g_-|}
T_-^{\mu\nu}
D_{\psi_+}g_{-\mu\nu}\cdot\delta\psi_+.
}
\]

Status: `PROVED_HERE`.

For independent source-rich minus matter this is an explicit local interaction between the two otherwise independent matter sectors.

Thus exact independence requires

\[
\boxed{D_{\psi_+}g_-=0}
\]

in source-visible directions, modulo the same variationally trivial/global-charge exceptions.

Status: `PROVED_HERE`.

Similarly

\[
\boxed{D_{\psi_-}g_+=0.}
\]

---

## 12. Matter-dependent readout no-go in the exact-minimal class

Under assumptions L1--L3, L5--L6 and exact independent minimal matter equations, a generic source-visible local matter dependence of `g_±` is incompatible with the required matter dynamics.

Therefore:

\[
\boxed{
\texttt{REFUTED: generic local matter-dependent metric readouts provide a new HDA repair while preserving exact independent minimal matter equations.}
}
\]

Status: `REFUTED`.

Allowed exceptions are structurally different:

- dependence only on fixed/superselected global charges;
- dependence proportional to matter equations / field-redefinition triviality;
- deliberate abandonment of exact minimal matter motion;
- introduction of new constraints/gauge symmetries that make the derivative null on the physical quotient.

These are not the generic local matter-dependent escape originally contemplated.

---

## 13. Combined Layer-II narrowing theorem

Combine the project results:

### Route 1 — configuration-only matter-independent readouts

One HDA forces cone/conformal universality and kills nonzero odd TT.

Status: prior `REFUTED` for the desired Janus odd-TT completion.

### Route 2 — regular momentum-dependent matter-independent readouts

Vacuum 2PM common response forces a nonlocal/symmetric mixed-stress kernel that regular pure-gravity second-class corrections cannot cancel.

Status: prior `REFUTED` in the tested class.

### Route 3 — local non-additive matter scalar density

Exact independent minimal matter flows force local separability and affine dependence, reducing back to the additive class.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

by this note.

### Route 4 — generic local matter-dependent readout

Functional chain rule generates nonminimal/cross-matter force terms; exact source-rich minimality forces the source-visible matter derivative to vanish.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

by this note.

Thus, within the regular exact-minimal source-rich local class, the remaining escape set is substantially reduced.

---

## 14. What remains genuinely open

The following are **not** refuted by this theorem:

1. a singular/irregular constraint conversion where rank changes are part of a controlled gauge structure;
2. a genuinely nonlocal/history-dependent parent scalar generator;
3. a BV/Peierls or boundary-defined lift not representable as a same-slice finite-jet ADM constraint;
4. relaxing exact independent minimal matter dynamics;
5. adding new gauge/auxiliary structure followed by a fresh complete DOF count, provided no second spin-2 survives.

Status: `OPEN / CONJECTURE` depending on route.

The first route is dangerous because singular constraints threaten Cauchy regularity. The second and third are now the structurally most natural companions of the successful reduced/Moller Layer I.

Status: research assessment, not theorem.

---

## 15. Consequence for reconstructed dynamic soldering

The healthy Layer-I soldering

\[
\boxed{s=s[X[z]]}
\]

is matter-independent and carries no extra pair.

Therefore it does not use the matter-dependent escape closed above.

Status: `PROVED_HERE`.

But if `X[z]` is configuration-only in a local parent, the old cone/odd-TT theorem applies.

If `X[z]` depends regularly on momentum/extrinsic curvature, the old 2PM mixed-stress obstruction applies in the tested additive class.

Since the present theorem forces exact-minimal local matter back to the additive class, the healthy reconstructed soldering does **not** by itself evade those Layer-II obstructions.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

as a logical combination of the stated results.

---

## 16. Current architectural verdict

Layer I has become more constructive while regular local Layer II has become less plausible.

The precise current split is:

\[
\boxed{
\text{Layer I reduced/fibered one-graviton geometry: nontrivial PASSes exist.}
}
\]

and

\[
\boxed{
\text{regular same-slice local one-HDA lift with exact independent minimal matter: no surviving explicit class found.}
}
\]

Status of the second line: `PROVED_HERE` only for the union of the explicitly tested classes, not a universal theorem over all imaginable local theories.

The next mathematically serious step is therefore to formulate a **reduced-to-local lift obstruction theorem** in terms of locality/Peierls support or to construct a controlled nonlocal parent constraint whose reduced bracket is still consistent.