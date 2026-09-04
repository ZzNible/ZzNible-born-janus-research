# Residual gauge zero-modes, corner charges, and mixed symplectic grading

**Date:** 2026-09-04

## Executive result

The symmetric Green-projector construction

\[
\Pi_S=I-KG_SK^\dagger
\]

solves the gauge-even / physical-odd grading problem only on a domain where the ghost/gauge operator

\[
Q:=K^\dagger K
\]

is actually inverted by the chosen Green prescription.

For a global residual gauge parameter satisfying

\[
Q\xi_0=0,
\]

one instead has

\[
\boxed{\Pi_SK\xi_0=K\xi_0.}
\]

Thus a Green projector alone cannot decide whether a homogeneous residual is:

1. a stabilizer/Killing zero-mode;
2. a proper residual gauge transformation to be quotiented;
3. an improper/asymptotic symmetry carrying a nonzero boundary charge.

The covariant phase-space symplectic form makes the distinction. On shell,

\[
\boxed{
\Omega_\Sigma(\delta g,\mathcal L_\xi g)
=\int_{\partial\Sigma}k_\xi(\delta g)
}
\]

up to the usual boundary/improvement terms. If the boundary term vanishes, the direction is presymplectic gauge. If it does not vanish, the transformation is a genuine boundary/asymptotic symmetry and must not be removed as gauge.

This gives a precise zero-mode trichotomy and corrects the scope of the previous `Pi K=0` statement.

A second result concerns the Janus Symplectic Group charge grading. The published JSG coadjoint action has, under PT,

\[
\boxed{P^\mu\mapsto-P^\mu,\qquad J^{\mu\nu}\mapsto+J^{\mu\nu}.}
\]

For a map whose pullback changes the symplectic form by a sign

\[
\mathfrak J^*\Omega=\sigma\Omega,
\qquad \sigma=\pm1,
\]

and charge functions with parities `epsilon_A`, Poisson compatibility implies

\[
\boxed{\epsilon_C=\sigma\epsilon_A\epsilon_B}
\]

whenever

\[
\{Q_A,Q_B\}=f_{AB}{}^CQ_C
\]

with the same structure constants on the two sides.

Applying this to the Poincare algebra and the JSG parities gives

\[
\boxed{\sigma=+1.}
\]

Therefore the Poincare charge/corner block carrying the JSG grading is naturally **symplectic**, not anti-symplectic.

This proves that the hard radiative anti-symplectic deck and the JSG Poincare charge block cannot be pieces of one globally uniform symplectic-sign involution. The global Born-Janus object must be sector-graded/fibered:

\[
\boxed{
\text{proper gauge: even},\qquad
\text{hard radiative fibre: anti-symplectic},\qquad
\text{Poincare charge/corner block: symplectic JSG grading}.
}
\]

This does not add a second bulk graviton. It does show that treating every soft/Coulomb zero-mode as if it belonged to the same anti-symplectic hard fibre is mathematically incorrect.

---

## 1. Domain of the Green projector

Let

\[
K:\mathcal G\to\mathcal V
\]

be the linearized Diff generator

\[
K\xi=\mathcal L_\xi\bar g,
\]

and define a formally self-adjoint gauge/ghost operator on the chosen gauge patch

\[
\boxed{Q=K^\dagger K.}
\]

Status: setup / standard gauge-fixed construction.

For retarded, advanced, or symmetric Green operators on compactly supported test sections,

\[
QG_*=G_*Q=I
\]

on their proper Green domains.

Status: `KNOWN_THEOREM` for Green-hyperbolic operators on the stated domains.

Define

\[
\boxed{\Pi_*=I-KG_*K^\dagger.}
\]

For a gauge parameter `xi` in the domain where

\[
G_*Q\xi=\xi,
\]

one obtains

\[
\begin{aligned}
\Pi_*K\xi
&=K\xi-KG_*K^\dagger K\xi\\
&=K\xi-KG_*Q\xi\\
&=0.
\end{aligned}
\]

Status: prior `PROVED_HERE` with the domain assumption now made explicit.

---

## 2. Residual homogeneous gauge parameters

Let instead

\[
\boxed{Q\xi_0=0.}
\]

Then

\[
\boxed{G_*Q\xi_0=0}
\]

for the fixed Green solution, unless an additional homogeneous prescription is supplied.

Therefore

\[
\boxed{
\Pi_*K\xi_0=K\xi_0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus a residual gauge transformation satisfying the homogeneous gauge-preserving equation lies in the apparent `Pi_*` complement rather than being automatically annihilated.

Consequently the previous statement

\[
\Pi_*K=0
\]

must be read as a statement on the chosen **proper Green-invertible gauge domain**, not on all global gauge parameters.

Status: `PROVED_HERE` scope correction.

---

## 3. Three types of `Q` zero-mode

A homogeneous parameter

\[
Q\xi_0=0
\]

can fall into three physically distinct classes.

### 3.1 Stabilizer / Killing mode

If

\[
\boxed{K\xi_0=0,}
\]

then `xi_0` is in the stabilizer of the background metric.

It does not produce a field perturbation at that background.

Status: `KNOWN_THEOREM` / definition.

Such a zero-mode makes `Q` noninvertible as an operator on parameters but does not itself create a new tangent gravitational degree of freedom.

Status: `PROVED_HERE`.

### 3.2 Proper residual gauge

If

\[
Q\xi_0=0,
\qquad
K\xi_0\neq0,
\]

but the associated covariant phase-space boundary charge vanishes for all allowed perturbations, then `K xi_0` is still a degeneracy of the presymplectic form.

It is a residual **proper gauge** direction and must be removed by an additional boundary gauge condition or by quotienting the residual gauge group.

Status: `KNOWN_THEOREM` / covariant phase-space application.

### 3.3 Improper/asymptotic symmetry

If

\[
Q\xi_0=0,
\qquad
K\xi_0\neq0,
\]

and the associated boundary charge variation is nonzero, then the direction is not presymplectic gauge.

It is an asymptotic/corner symmetry direction and must be retained as physical boundary/charge structure.

Status: `KNOWN_THEOREM` / Iyer-Wald-Wald-Zoupas framework.

---

## 4. Covariant phase-space criterion

For a diffeomorphism-invariant Lagrangian, the on-shell covariant phase-space identity has the schematic form

\[
\boxed{
\Omega_\Sigma(\delta g,\mathcal L_\xi g)
=\int_{\partial\Sigma}
\left(\delta Q_\xi-\xi\cdot\theta(\delta g)\right)
}
\]

with the appropriate Wald-Zoupas improvement when symplectic flux crosses the boundary.

Status: `KNOWN_THEOREM`.

Primary references:

- V. Iyer and R. M. Wald, *Some Properties of Noether Charge and a Proposal for Dynamical Black Hole Entropy*, Phys. Rev. D 50 (1994) 846;
- R. M. Wald and A. Zoupas, *A General Definition of Conserved Quantities in General Relativity and Other Theories of Gravity*, Phys. Rev. D 61 (2000) 084027.

If the boundary expression vanishes for every allowed `delta g`, then

\[
\boxed{\Omega_\Sigma(\delta g,K\xi)=0}
\]

for all tangent perturbations, so the direction is presymplectic gauge.

Status: `PROVED_HERE` from the theorem.

If it is nonzero, then `K xi` is not a degeneracy and cannot be removed by the gauge projector without deleting a Hamiltonian/asymptotic symmetry direction.

Status: `PROVED_HERE`.

---

## 5. Proper-gauge projector

Let

\[
\boxed{\mathcal G_{prop}}
\]

denote gauge parameters satisfying the chosen proper boundary conditions, modulo stabilizers.

Restrict

\[
Q_{prop}=Q|_{\mathcal G_{prop}}
\]

to a domain on which the chosen Green inverse is unique.

Define

\[
\boxed{
\Pi_{prop}=I-KG_{prop}K^\dagger.
}
\]

Then

\[
\boxed{\Pi_{prop}K\xi=0}
\]

for all `xi in G_prop`.

Status: `PROVED_HERE`.

Improper/asymptotic symmetry parameters are **not** included in the inversion domain and are therefore not silently projected out.

Status: definition / required construction.

This is the correct global interpretation of the nonlocal gauge dressing.

---

## 6. No extra bulk graviton from residual gauge handling

Passing from `Pi_S` to `Pi_prop` does not introduce an independent bulk field.

It changes only the quotient/boundary domain used to reconstruct the gauge representative.

Status: `PROVED_HERE`.

A stabilizer zero-mode produces no tangent field perturbation.

A proper residual gauge mode is quotiented.

An improper residual is a boundary/charge degree, not a new bulk spin-2 polarization.

Thus:

\[
\boxed{
\texttt{REFUTED: every zero-mode of }Q\texttt{ is automatically a new graviton pole.}
}
\]

Status: `REFUTED`.

---

## 7. Boundary/edge phase-space caution

When a finite subregion or unfixed boundary frame is used, gauge-invariant gluing may require explicit boundary frame/edge variables.

Status: `KNOWN_THEOREM` in extended phase-space constructions; a primary modern reference is W. Donnelly and L. Freidel, *Local subsystems in gauge theory and gravity*, JHEP 09 (2016) 102, arXiv:1601.04744.

Such edge variables can form genuine boundary canonical pairs.

They are not a second **bulk** graviton, but they also cannot always be demoted to nondynamical scalar labels.

Status: `KNOWN_THEOREM` / scope distinction.

Therefore the earlier architecture phrase “soft/Coulomb data live on the base” must be interpreted flexibly:

- with an asymptotic frame fixed externally, charges may be treated as base/moment-map labels;
- with boundary frame variables included dynamically, the corner can carry its own finite/soft symplectic factor.

Status: `PROVED_HERE` as an architectural distinction.

---

## 8. Symplectic-sign parity theorem

Let

\[
\mathfrak J:(\mathcal P,\Omega)\to(\mathcal P,\Omega)
\]

satisfy

\[
\boxed{\mathfrak J^*\Omega=\sigma\Omega,
\qquad \sigma\in\{+1,-1\}.}
\]

Let charge functions `Q_A` transform diagonally:

\[
\boxed{\mathfrak J^*Q_A=\epsilon_AQ_A,
\qquad \epsilon_A=\pm1.}
\]

Assume their Poisson algebra is

\[
\boxed{\{Q_A,Q_B\}=f_{AB}{}^CQ_C}
\]

with the same structure constants before and after the map.

For a `sigma`-symplectic map,

\[
\boxed{
\{\mathfrak J^*F,\mathfrak J^*G\}
=\sigma\mathfrak J^*\{F,G\}.
}
\]

Status: `KNOWN_THEOREM` / direct Poisson-tensor transformation.

Applying this to `Q_A,Q_B` gives

\[
\epsilon_A\epsilon_B f_{AB}{}^CQ_C
=\sigma f_{AB}{}^C\epsilon_CQ_C.
\]

For any nonzero structure coefficient,

\[
\boxed{
\epsilon_C=\sigma\epsilon_A\epsilon_B.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 9. Apply the theorem to the JSG Poincare grading

The 2024 Janus Symplectic Group paper gives under the PT component the coadjoint grading

\[
\boxed{P^\mu\mapsto-P^\mu}
\]

while the Lorentz/angular-momentum tensor remains even:

\[
\boxed{J^{\mu\nu}\mapsto+J^{\mu\nu}.}
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The Poincare moment-map algebra has

\[
\boxed{\{J,J\}\sim J,}
\]

\[
\boxed{\{J,P\}\sim P,}
\]

\[
\boxed{\{P,P\}=0.}
\]

Status: `KNOWN_THEOREM`.

Set

\[
\epsilon_J=+1,
\qquad
\epsilon_P=-1.
\]

From

\[
\{J,J\}\sim J
\]

the parity theorem requires

\[
+1=\sigma(+1)(+1),
\]

hence

\[
\boxed{\sigma=+1.}
\]

The mixed bracket independently gives

\[
-1=\sigma(+1)(-1),
\]

again implying

\[
\boxed{\sigma=+1.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore the JSG Poincare charge block is compatible with a **symplectic** sheet action under the standard same-algebra convention.

---

## 10. Anti-symplectic JSG charge block is impossible under the same-algebra assumption

If instead

\[
\sigma=-1,
\]

then `J` even would imply from the Lorentz bracket

\[
\epsilon_J
=-\epsilon_J^2
=-1,
\]

contradicting

\[
\epsilon_J=+1.
\]

Likewise the mixed bracket would predict the wrong parity for `P`.

Therefore:

\[
\boxed{
\texttt{REFUTED: a single anti-symplectic map preserves the standard Poincare moment-map algebra while realizing the JSG parities }P\texttt{ odd},J\texttt{ even.}
}
\]

Status: `REFUTED` under the same-structure-constants assumption.

This is an algebraic result independent of any coordinate realization of the corner phase space.

---

## 11. Compatibility with the hard radiative block

The hard radiative sheet map previously found satisfies

\[
\boxed{J_h^*\Omega_h=-\Omega_h.}
\]

Status: prior `PROVED_HERE`.

The JSG Poincare charge block instead requires

\[
\boxed{J_{corner}^*\Omega_{corner}=+\Omega_{corner}}
\]

if it realizes the published charge grading and standard Poincare Poisson algebra.

Status: `PROVED_HERE`.

Hence on a product patch

\[
\Omega=\Omega_h+\Omega_{corner}
\]

one has schematically

\[
\boxed{
J^*\Omega=-\Omega_h+\Omega_{corner},
}
\]

which is neither

\[
+\Omega
\]

nor

\[
-\Omega
\]

when both blocks are nonzero.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: the full hard+radiative+Poincare-charge reduced object admits one uniform global symplectic sign under the sheet map.}
}
\]

This sharpens the earlier fibered/stratified conclusion.

---

## 12. Local corner Darboux realization

On a regular local corner chart, let

\[
\Omega_{corner}=dP_A\wedge dX^A+dJ_I\wedge d\Theta^I+\cdots.
\]

This is only a local Darboux representation; for the full nonabelian Lorentz moment map the exact global group geometry is more complicated.

Status: `KNOWN_THEOREM` / Darboux local form.

A symplectic parity assignment consistent with the JSG charge parities is locally

\[
\boxed{P_A\mapsto-P_A,\qquad X^A\mapsto-X^A,}
\]

and

\[
\boxed{J_I\mapsto+J_I,\qquad \Theta^I\mapsto+\Theta^I.}
\]

Then

\[
dP_A\wedge dX^A\mapsto dP_A\wedge dX^A,
\]

and

\[
dJ_I\wedge d\Theta^I\mapsto dJ_I\wedge d\Theta^I.
\]

Status: `PROVED_HERE` locally.

A global Poincare/corner realization must be constructed using the appropriate group/cotangent-orbit geometry.

Status: `CONJECTURE / OPEN`.

---

## 13. Corrected global grading

The linear/full reduced decomposition should no longer be written as only

\[
\text{gauge}\oplus\text{physical}.
\]

On a boundary-sensitive patch the minimal decomposition is

\[
\boxed{
\mathcal V
\sim
\mathcal V_{proper\ gauge}
\oplus
\mathcal V_{hard\ bulk}
\oplus
\mathcal V_{corner/charge}
\oplus\cdots.
}
\]

Status: `PROVED_HERE` as the necessary bookkeeping split.

The sheet grading is correspondingly:

\[
\boxed{
\Gamma_{BJ}
=+I_{proper\ gauge}
\oplus
J_{hard}^{anti}
\oplus
J_{corner}^{symp}
\oplus\cdots.
}
\]

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as a global object, with the signs of the tested blocks `PROVED_HERE`.

This is a **graded presymplectic/fibered correspondence**, not one ordinary symplectic or anti-symplectic involution on every stratum.

---

## 14. Relation to the Janus Symplectic Group

The JSG paper's statement that PT sends the energy and spatial momentum to their negatives while leaving the angular-momentum/spin-type quantity even is a property of its coadjoint action.

Status: `SOURCE_JANUS`.

The conclusion that this grading forces a symplectic charge block when combined with the standard Poincare Poisson algebra is **not** stated in that paper.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus this note supplies a new bridge between the published JSG grading and the reduced Born-Janus phase-space architecture.

---

## 15. Consequence for zero-modes and edge DOF

The residual modes of `Q` therefore cannot all be assigned the hard physical eigenvalue `-1` of

\[
E_-=I-2\Pi.
\]

That simple operator is valid only on a patch where corner/asymptotic modes have been fixed/excluded.

Status: `PROVED_HERE`.

Globally:

- proper residual gauge remains even and is quotiented;
- hard physical radiative data carry the anti-symplectic grading;
- Poincare/corner charge data require their own symplectic JSG grading.

Status: `PROVED_HERE` for the sign requirements on the tested blocks.

Thus:

\[
\boxed{
\texttt{REFUTED: every }Q\texttt{ zero-mode may be treated as either a gauge pole or a hard anti-symplectic physical mode.}
}
\]

---

## 16. What remains open

The decisive global questions are now:

1. construct the proper-gauge Green projector with explicit asymptotic boundary conditions on an AF and an FLRW stratum;
2. identify the complete soft/corner symplectic factor rather than only Poincare charges;
3. test whether BMS supertranslations/superrotations admit a grading extending the JSG Poincare one without algebraic contradiction;
4. determine whether any required edge pair is merely a boundary frame/gluing pair or adds a genuinely new propagating physical datum;
5. test how the symmetric two-boundary Moller map acts on memory/soft charges.

A no-go would occur if the same unavoidable nondegenerate canonical pair were forced to be simultaneously symplectic by the charge algebra and anti-symplectic by the hard radiative reconstruction with no graded corner splitting available.

Status: `OPEN`.