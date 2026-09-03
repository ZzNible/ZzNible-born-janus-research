# Minimal separation theorem for exact nonlinear Janus source laws

**Date:** 2026-09-03

## Executive result

The accumulated local, Hamiltonian and cosmological tests can now be compressed into one conditional no-go theorem.

Within the regular one-phase-space class tested here, the following package cannot be realized simultaneously:

\[
\boxed{
\begin{array}{c}
\text{ONE gravitational phase space}\\
+\text{ONE parent Diff/HDA}\\
+\text{TWO independent minimal matter sectors}\\
+\text{matter-independent local physical metric readouts }g_\pm[z]\\
+\text{regular zero-DOF pure-gravity auxiliaries only}\\
+\text{exact nonlinear local Janus coupled-source laws}
\end{array}}
\]

where “exact nonlinear local Janus coupled-source laws” means promoting the historical two Einstein-like equations with local pull-over/cross-source factors to fundamental equations for arbitrary admissible matter histories, including the dust and radiation FLRW factors.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

**under the assumptions explicitly listed below.**

This theorem does **not** refute the linear Janus source difference, the two-geodesic phenomenology, the JSG/Kerr grading, or the existence of two physical metric readouts. It says that the exact historical nonlinear source prescription cannot remain fundamental together with all the other minimal requirements.

The least structurally costly assumption to relax is:

\[
\boxed{
\text{“the published nonlinear coupled equations are exact fundamental Euler equations”}
}
\]

while retaining their linear/Newtonian content and using selected FLRW/static solutions as phenomenological benchmarks.

Status of that choice: `CONJECTURE` / architecture recommendation, not a theorem.

---

## 1. What is actually published

The 2021 Janus paper writes two Einstein-like coupled equations, schematically

\[
G[g_+]
=\chi\left(T_+ + \text{local transported source from }T_-\right),
\]

\[
G[g_-]
=-\bar\chi\left(T_- + \text{local transported source from }T_+\right).
\]

It explicitly presents the construction as a modification of the Hossenfelder bimetric approach by a different sign choice in the Lagrangian/source terms. It then uses two FLRW metrics on one manifold with a common chronological marker.

Status: `SOURCE_JANUS`.

In the dust era the paper obtains

\[
\boxed{V=W=1,}
\]

while in the radiation era it obtains

\[
\boxed{V=b/a,\qquad W=a/b.}
\]

Status: `SOURCE_JANUS`.

Independently, under the same FLRW transport assumptions, this project rederived

\[
\boxed{V=(b/a)^{3w}}
\]

for a constant-w barotrope.

Status: `PROVED_HERE`.

Nothing in the source paper proves that these two coupled Einstein-like equations arise from a local one-graviton parent action with one gravitational phase space.

Status: `PROVED_HERE` as a statement about what is and is not established by the source derivation.

---

## 2. Assumptions of the theorem

We assume the following class.

### A1. One gravitational phase space

There is one fundamental gravitational canonical phase space

\[
\boxed{z\in\mathcal P_{grav}}
\]

with the local physical content of one GR graviton.

### A2. One parent gauge symmetry

There is one parent Diff/Lorentz gauge group and, canonically, one diagonal hypersurface-deformation algebra after reduction.

### A3. Two physical metric readouts

The two matter sectors see

\[
\boxed{g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z],}
\]

possibly after elimination of regular pure-gravity zero-DOF auxiliaries.

The readouts are matter-independent.

### A4. Independent minimal matter

The two matter sectors are independent before gravitational mediation:

\[
\boxed{
S_m=S_m^+[g_+,\psi_+]+S_m^-[g_-,\psi_-]
}
\]

with no primitive direct `psi_+ psi_-` interaction.

### A5. Regular local first-order parent

Any auxiliary completion is regular and local in the first-order Cartan/Holst sense. Pure-gravity auxiliary constraints are second-class and do not add a physical canonical pair.

### A6. Source-rich matter

The admissible matter data are rich enough that, at fixed gravitational data, independent variations can polarize the local spatial stress components. This is satisfied by the KG benchmarks already used in the project and by admitting independently variable dust/radiation amplitudes in FLRW.

### A7. Exact historical nonlinear target

The completion is required to reproduce the exact local Janus cross-source laws for generic admissible states, not merely their linearization or a selected solution family.

---

## 3. Chain-rule source structure in a one-parent theory

For matter-independent readouts, the exact parent matter variation has the form

\[
\boxed{
J_z
=(D\mathscr E_+)^\dagger\Pi_+
+(D\mathscr E_-)^\dagger\Pi_-.
}
\]

Status: `PROVED_HERE`.

At the common vacuum, the physical odd tangent can satisfy

\[
D\mathscr E_-=-D\mathscr E_+
\]

on the reduced physical block while gauge tangents remain even. Therefore the linear physical source becomes

\[
\boxed{T_+-T_-.}
\]

Status: `PROVED_HERE`.

Thus the linear Janus sign does **not** require the nonlinear historical source prescription and does not require a second negative-kinetic spin-2.

---

## 4. Vacuum 2PM forces a nontrivial common response

The project has already established that a one-phase-space nonlinear completion cannot keep the two metric readouts exactly antipodal beyond linear order.

Write on a reduced gauge slice

\[
q_\pm=q_0\pm Q+C_2[Q,P]+O(3).
\]

The common correction `C_2` is forced by the nonlinear Einstein scalar constraint. In particular,

\[
\boxed{
R^{(1)}[C_2]
=P^2-R^{(2)}[Q,Q].
}
\]

Status: `PROVED_HERE`.

The scalar constraint does not determine the full common TT content, but it already forces a momentum-dependent common response whose generic solution is inverse-differential/nonlocal on the spatial slice.

Status: `PROVED_HERE`.

Differentiating in momentum gives

\[
\boxed{
R^{(1)}[D_PC_2\,\delta P]=2P:\delta P.
}
\]

A purely order-zero local `D_PC_2` cannot satisfy this identity for arbitrary high-frequency `delta P`; the required response is nonlocal/inverse-differential.

Status: `PROVED_HERE`.

---

## 5. Independent minimal matter exposes the mixed bracket

For two independent minimal matter Hamiltonians built from `q_+` and `q_-`, the gravitational Poisson bracket of the readouts enters the mixed scalar-constraint bracket.

Define

\[
\boxed{\Pi_{+-}:=\{q_+,q_-\}_G.}
\]

Stress polarization at fixed local energy and momentum densities isolates the stress-visible part of this kernel from any gravity-only descriptor reaction.

Status: `PROVED_HERE`.

At the first nonlinear order, if

\[
\mathcal A=D_PC_2,
\]

then the decisive mixed kernel contains

\[
\boxed{
\operatorname{Sym}\Pi_{+-}^{(1)}
=E\mathcal A^*+\mathcal A E^*.
}
\]

Status: `PROVED_HERE`.

The one-parent HDA with strictly additive independent matter requires this stress-visible symmetric mixed operator to be ultralocal/absent in the tested regular class, whereas the vacuum 2PM relation forces the nonlocal common momentum response above.

Therefore the two requirements are incompatible.

Status: `PROVED_HERE` under A1-A6.

This is the core local scalar/HDA obstruction.

---

## 6. Regular pure-gravity auxiliaries cannot cancel the decisive part

A regular pure-gravity second-class reduction changes the symplectic structure by a skew two-form. The explicit one-pair Cartan/Holst graph calculation gives

\[
\boxed{
\Omega_{red}=\Omega_H+\delta A\wedge\delta S.
}
\]

Status: `PROVED_HERE`.

For a holonomic pair `A=0`, the parent gravitational bracket is exactly unchanged.

Status: `PROVED_HERE`.

For an active regular graph pair, the induced first Poisson correction is skew and does not cancel the symmetric nonlocal mixed-readout kernel isolated above.

Status: `PROVED_HERE`.

Hence a finite collection of auxiliaries of this same regular pure-gravity second-class type does not repair the decisive mixed-stress obstruction.

Status: `PROVED_HERE` within the regular perturbative class covered by the earlier general auxiliary theorem.

---

## 7. FLRW independently blocks an algebraic matter-independent soldering rescue

Suppose an algebraic auxiliary `s` controls the minus FLRW readout

\[
N_-=N\ell(z,s),
\qquad
b=B(z,s).
\]

For a conserved constant-w component,

\[
C_w^-=E_w\ell B^{-3w}.
\]

The matter contribution to the auxiliary equation is

\[
\partial_sC_w^-
=E_w\ell B^{-3w}
\left(
\partial_s\ln\ell
-3w\partial_s\ln B
\right).
\]

Status: `PROVED_HERE`.

If the auxiliary equation is required to remain pure gravity for two independently variable equations of state `w_1\neq w_2`, then

\[
\boxed{\partial_sB=0,\qquad\partial_s\ell=0.}
\]

Status: `PROVED_HERE`.

Dust and radiation already suffice. Thus a nontrivial algebraic soldering cannot simultaneously control the physical metric and remain matter-independent for the exact dust/radiation problem.

---

## 8. Matter-dependent auxiliary changes the theory instead of repairing it

If the auxiliary is allowed to solve

\[
\partial_sC(z,s,\psi_+,\psi_-)=0
\]

with matter dependence, eliminating it gives the Schur complement

\[
\boxed{
C^{red}_{XY}
=C_{XY}-C_{Xs}C_{ss}^{-1}C_{sY}.
}
\]

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

For two independent matter amplitudes,

\[
\boxed{
\frac{\partial^2C_{red}}{\partial E_1\partial E_2}
=-F_{1,s}C_{ss}^{-1}F_{2,s}.
}
\]

Status: `PROVED_HERE`.

Therefore the matter sectors acquire a direct effective interaction after elimination, or equivalently the readout becomes matter-dependent. This abandons A3/A4 rather than preserving them.

---

## 9. History/Moller reconstruction does not provide the missing local source

One might replace local auxiliary reconstruction by a pure boundary/Moller history map.

For homogeneous cosmology, a readout reconstructed only from finitely many asymptotic labels has finite-rank Frechet derivative. Its adjoint therefore produces a finite-rank nonlocal source depending on finitely many global stress integrals.

Status: `PROVED_HERE`.

The exact Janus FLRW cross-source is a nonzero pointwise multiplication operator on the matter stress history and therefore has infinite rank on a source-rich history space.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

Hence a pure finite-dimensional boundary map cannot be the fundamental variation responsible for the exact local Janus source.

Status: `REFUTED` for that role.

The Moller/deck construction may still exist as an **on-shell map between physical solution/scattering spaces**.

Status: `PROVED_HERE` as a logical distinction; full nonlinear existence remains `CONJECTURE`.

---

## 10. Minimal separation theorem

### Theorem

Under assumptions A1-A7, no regular local first-order completion exists in the tested class.

### Proof

- A1-A5 plus nonlinear GR vacuum consistency force a nontrivial common 2PM response `C_2[Q,P]`.
- The vacuum scalar constraint forces its stress-visible momentum derivative to contain a nonlocal inverse-differential component.
- A2+A4+A6 force, through the mixed two-matter scalar bracket and stress polarization, the corresponding symmetric cross-readout kernel to be ultralocal/absent for HDA closure in the regular additive class.
- Regular pure-gravity second-class auxiliaries cannot cancel that symmetric component.
- An algebraic auxiliary that instead reacts to matter cannot remain both nontrivial and matter-independent once dust and radiation are independently admissible.
- Allowing matter response induces effective direct matter interactions and exits A3/A4.
- Moving the readout entirely to finite-dimensional boundary data cannot reproduce the exact local source operator.

Contradiction.

Therefore at least one of A1-A7 must be relaxed.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

within the stated regular class.

---

## 11. Which assumption is least costly to abandon?

The no-go itself does not mathematically choose which assumption nature should abandon. But the accumulated project results rank the options very unevenly.

### Relax A1: add a second independent gravitational phase space

This trivially makes two Einstein equations easier to write, but it reintroduces the second spin-2 problem that motivated the entire completion program. Opposite kinetic signs give the classical ghost signature; same signs lose the simple Janus source mechanism and require a genuine bimetric interaction.

Status: not preferred; previous relevant subclasses `REFUTED`.

### Relax A2: use `Diff_+ x Diff_-`

This conflicts with the one-parent geometric interpretation and the established pull-over/HDA analysis. It also turns the two metrics back into genuinely independent gravitational systems.

Status: not preferred; relevant naive subclasses `REFUTED`.

### Relax A3/A4: let matter determine the readout or interact directly

Mathematically possible, but auxiliary elimination generically induces matter cross interactions and threatens own-sheet minimal geodesic motion/equivalence.

Status: possible only after changing a central phenomenological assumption.

### Relax A5: singular/nonregular constraint conversion

This could create an emergent gauge symmetry, but it requires a new complete constraint/DOF/stability analysis and may hide strong coupling.

Status: `CONJECTURE`, high risk.

### Relax A7: do not promote the exact historical nonlinear source laws to fundamental equations

This leaves intact:

\[
\boxed{\text{one graviton}}
\]

\[
\boxed{\text{one parent Diff/Lorentz}}
\]

\[
\boxed{\text{two independent matter sectors}}
\]

\[
\boxed{\text{two physical metric/geodesic readouts}}
\]

\[
\boxed{\text{linear physical source }T_+-T_-}
\]

and the JSG/Kerr charge grading already established.

It changes only the claim that the historical equations (12a,b), with their exact nonlinear local cross-source/pull-over factors, are both fundamental Euler equations of the completed theory.

Status:

\[
\boxed{\texttt{CONJECTURE: minimal-cost relaxation}.}
\]

---

## 12. Proposed completed-theory target after relaxing A7

The minimal parent should instead be required to have one gravitational Euler equation

\[
\boxed{
E_z[z]
+(D\mathscr E_+)^\dagger\Pi_+
+(D\mathscr E_-)^\dagger\Pi_-
=0,
}
\]

with one closed Diff/HDA constraint system.

Status: `CONJECTURE` as the target architecture; the chain-rule form itself is `PROVED_HERE`.

At the common weak-field vacuum,

\[
\boxed{
(D\mathscr E_-)_{phys}
=-(D\mathscr E_+)_{phys},
}
\]

so

\[
\boxed{
E_z^{(1)}+T_+-T_-=0.
}
\]

Status: `PROVED_HERE` under the odd physical tangent condition.

Beyond linear order, the cross-source coefficients are **derived from the nonlinear readout Jacobians and constraints**, not imposed in advance as exact historical `V,W` factors.

Status: `CONJECTURE` as completion rule.

The published dust/radiation solutions then become benchmarks:

- recover them exactly if the parent happens to select the same subfamily;
- otherwise quantify the deviation and identify an observational falsifier.

They are no longer assumed as two independent fundamental Euler equations.

---

## 13. What remains genuinely Janus in this minimal relaxation

The following can be retained without contradiction from the theorem:

1. two distinct physical metric readouts and hence two geodesic families;
2. positive fundamental matter actions in both sectors;
3. the weak-field source difference `T_+-T_-` from the readout Jacobian;
4. attraction for like sectors and repulsion for unlike sectors in the Newtonian toy limit;
5. JSG grading `P^mu` odd and `J^{mu nu}` even;
6. Kerr benchmark `(M,J)->(-M,J)`;
7. no independent second graviton;
8. on-shell sheet exchange/deck may be history/Moller-like even though the source-generating readout cannot be pure finite-boundary data.

Status: mixture of previously `PROVED_HERE`, `SOURCE_JANUS` phenomenological targets, and `CONJECTURE` for their simultaneous nonlinear realization. No single stronger status is assigned to the whole list.

---

## 14. Immediate next falsifier

After relaxing A7, the next task is constructive rather than another rescue of the old equations.

Build the most general local one-parent scalar constraint near the common vacuum consistent with:

\[
\text{Diff/HDA}
+\text{one phase space}
+\text{two matter-independent readouts}
+\text{linear odd physical tangent}.
\]

Determine the first nonlinear cross-source coefficient forced by closure.

Then compare that coefficient, rather than assuming it, with the historical FLRW values

\[
V_{dust}=1,
\qquad
V_{rad}=b/a.
\]

This gives an immediate falsifiable fork:

- if closure uniquely reproduces the Janus factors, a genuine completion has been found;
- if closure predicts different nonlinear factors, the theory remains a Janus-inspired one-graviton completion but the historical nonlinear source prescription is not fundamental.

This is now the cleanest mathematical frontier.