# Regular zero-DOF auxiliary trilemma under independent matter sectors

**Date:** 2026-08-31

**Purpose.** This pass tests the last local escape left after the two preceding notes:

- strict configuration-only inverse soldering fails under repeated normal transport;
- the minimal forced `K`-dependent continuation has a symmetric positive-order mixed bracket that a regular matter-independent pure-gravity Dirac deformation cannot cancel.

The remaining proposal was to introduce a zero-DOF structural auxiliary sector `(s,lambda,...)` whose elimination would generate exactly the nonseparable reaction needed by the scalar algebra, while the two matter sectors would remain independent and minimally coupled to their own physical metrics.

The result is a conditional no-go for the regular **same-slice auxiliary** class.

> A regular zero-DOF auxiliary can evade the previous pure-gravity Dirac no-go only by making the reduced symplectic structure or the reduced Hamiltonian genuinely matter-mixed. The first option destroys the canonical product structure of the two independent matter sectors; the second generates a direct variational cross-interaction. If both are forbidden, the auxiliary reduction is locally equivalent to the already-refuted matter-independent pure-gravity class.

This does **not** refute parametrized embedding/Stueckelberg variables kept as first-class pure-gauge data over embedding space. That surviving possibility is relational rather than an instantaneous same-slice auxiliary elimination.

All statuses use the project vocabulary.

---

## 1. Extended canonical setup

Let

\[
\mathcal P_{ext}
=\mathcal P_G\times\mathcal P_{m,+}\times\mathcal P_{m,-}\times\mathcal P_{aux}
\]

with

\[
\Omega_{ext}
=\Omega_G+\Omega_++\Omega_-+\Omega_{aux}.
\]

The two matter sectors are initially independent canonical systems.

Assume the auxiliary sector has no physical degree of freedom after a regular Dirac reduction. Denote its second-class constraints by

\[
\chi_A=0,
\qquad
C_{AB}:=\{\chi_A,\chi_B\},
\qquad
\det C\neq0
\]

on the local patch.

**Status:** `KNOWN_THEOREM` / regular Dirac reduction setup.

The reduced Dirac bracket is

\[
\boxed{
\{F,G\}_D
=\{F,G\}
-\{F,\chi_A\}C^{AB}\{\chi_B,G\}.
}
\]

**Status:** `KNOWN_THEOREM`.

The target matter requirement is stronger than merely keeping the correct number of matter DOF. We require the usual kinematic product structure

\[
\boxed{
\{m_+,m_-\}_{red}=0,
\qquad
\{m_\sigma,z_G\}_{red}=0,
\qquad
\{\cdot,\cdot\}_{m_\sigma,red}
=\{\cdot,\cdot\}_{m_\sigma,can}
}
\]

before the Hamiltonian generates gravitational interaction.

**Status:** completion assumption encoding "two independent matter sectors".

---

## 2. Matter-independent auxiliary constraints reduce to the old pure-gravity class

Suppose first

\[
\boxed{
\frac{\delta\chi_A}{\delta m_+}
=\frac{\delta\chi_A}{\delta m_-}=0.
}
\]

Then for every matter observable

\[
\{m_\sigma,\chi_A\}=0.
\]

Therefore

\[
\boxed{
\{m_+,m_-\}_D=0,
}
\]

and the individual matter brackets remain canonical.

**Status:** `PROVED_HERE` directly from the Dirac formula.

The entire effect of the auxiliary sector is then confined to the gravitational/reconstruction block:

\[
\boxed{
\Omega_{red}
=\Omega_{G,red}
+\Omega_++\Omega_-.
}
\]

**Status:** `PROVED_HERE`.

If the reduction is regular around Minkowski/linear GR, this is exactly the class already tested in `2026-08-31_forced_K_soldering_two_matter_obstruction.md`: a regular matter-independent pure-gravity Dirac deformation cannot cancel the symmetric positive-order mixed readout bracket forced by normal transport.

**Status:** prior `PROVED_HERE` applied here.

Hence

\[
\boxed{
\text{matter-independent regular zero-DOF second-class auxiliary}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

as a rescue of the forced local `K`-dependent inverse-soldering continuation.

**Status:** `PROVED_HERE` for the reduction to the previous theorem.

---

## 3. Holonomic multiplier example: why a matter-dependent reaction multiplier adds no hidden freedom

Consider the tempting local action pattern

\[
S
=S_G[z]
+S_m^+[g_+(z,s),\psi_+]
+S_m^-[g_-(z,s),\psi_-]
+\int\lambda\,\mathcal C(z,s).
\]

Assume

\[
\mathcal C(z,s)=0
\]

is regular and solves

\[
\boxed{s=S[z]}
\]

independently of matter.

Variation with respect to `s` fixes the multiplier schematically as

\[
\lambda
\sim
-(\mathcal C_s^\dagger)^{-1}
\left[
(D_sg_+)^\dagger\Pi_+
+(D_sg_-)^\dagger\Pi_-
\right].
\]

**Status:** `PROVED_HERE` by the auxiliary Euler-Lagrange equation.

Thus `lambda` can indeed become matter-dependent even though the constraint surface `s=S[z]` is pure gravity.

However, after regular elimination the reduced action is simply

\[
\boxed{
S_{red}
=S_G[z]
+S_m^+[g_+(z,S[z]),\psi_+]
+S_m^-[g_-(z,S[z]),\psi_-].
}
\]

The apparent `lambda` reaction in the unreduced `z` equation is exactly the chain-rule derivative of this reduced action.

**Status:** `KNOWN_THEOREM` / regular auxiliary elimination, and `PROVED_HERE` by direct chain rule.

Therefore a matter-dependent multiplier is **not** an additional independent source of scalar-algebra counterterms. It repackages the reduced readout variation already present.

**Status:** `PROVED_HERE`.

This closes the simplest hope that a Lagrange multiplier could cancel the mixed two-matter obstruction while leaving the reduced phase-space structure unchanged.

---

## 4. If the auxiliary constraints depend on matter, the Dirac tensor becomes matter-mixed

Now allow

\[
\frac{\delta\chi_A}{\delta m_\sigma}\neq0.
\]

For arbitrary observables `F_+(m_+)` and `G_-(m_-)`,

\[
\boxed{
\{F_+,G_-\}_D
=-\{F_+,\chi_A\}
C^{AB}
\{\chi_B,G_-\}.
}
\]

**Status:** `PROVED_HERE`.

Therefore a matter-dependent second-class sector generically induces a cross Poisson block

\[
\boxed{\Pi_{+-}^{matter}\neq0.}
\]

If this cross block is used to generate a nonzero correction to the mixed matter scalar bracket, then by definition the reduced matter phase space is no longer the canonical product

\[
\mathcal P_{m,+}\times\mathcal P_{m,-}.
\]

**Status:** `PROVED_HERE`.

Conversely, if one imposes

\[
\boxed{
\{F_+,G_-\}_D=0
\quad\text{for all }F_+,G_-,
}
\]

then the matter-matter block of the reduced Poisson tensor vanishes and cannot itself supply the desired cross scalar correction.

**Status:** `PROVED_HERE`.

---

## 5. A matter-dependent gravitational Poisson block cannot coexist with a strict product kinematics

A subtler possibility would be:

- keep the two matter brackets canonical;
- keep all gravity-matter equal-time cross brackets zero;
- but let the reduced gravitational Poisson tensor depend on the matter microstate and use that dependence to cancel the stress-polarized obstruction.

Write schematically

\[
\Pi_{red}
=\Pi_G(z;m_+,m_-)
+\Pi_+^{can}
+\Pi_-^{can}
\]

with no cross blocks.

Consider the Jacobi identity for one gravitational observable pair `F_G,G_G` and one matter observable `u_+`:

\[
\{u_+,\{F_G,G_G\}\}
+\{F_G,\{G_G,u_+\}\}
+\{G_G,\{u_+,F_G\}\}=0.
\]

The last two terms vanish because gravity-matter cross brackets vanish. Hence

\[
\boxed{
\{u_+,\Pi_G(dF_G,dG_G)\}_{m,+}=0
}
\]

for arbitrary `u_+,F_G,G_G`.

Nondegeneracy of the canonical matter bracket implies

\[
\boxed{
\frac{\delta\Pi_G}{\delta m_+}=0.
}
\]

Similarly

\[
\boxed{
\frac{\delta\Pi_G}{\delta m_-}=0.
}
\]

**Status:** `PROVED_HERE` by Jacobi.

Thus:

\[
\boxed{
\text{canonical independent matter kinematics}
+\text{zero gravity-matter cross brackets}
\Rightarrow
\Pi_G\text{ is matter-independent}.
}
\]

A matter-dependent gravitational Dirac correction can therefore exist only together with nonzero gravity-matter symplectic mixing.

**Status:** `PROVED_HERE`.

That mixing already changes the kinematic notion of two independently minimally coupled matter sectors.

---

## 6. Hamiltonian alternative: a genuine mixed counterterm is a direct interaction after reduction

Suppose instead that the reduced symplectic structure keeps the desired product form, but auxiliary elimination produces an explicit nonseparable reduced Hamiltonian term

\[
\boxed{
H_{cross}[z;m_+,m_-].
}
\]

If

\[
\frac{\delta H_{cross}}{\delta m_+}\neq0
\]

and depends on `m_-`, then the plus matter equations contain minus-sector variables directly:

\[
\dot m_+
\supset
\{m_+,H_{cross}\}_{m,+}.
\]

Likewise for the minus sector.

**Status:** `PROVED_HERE`.

Therefore a nontrivial smooth mixed Hamiltonian counterterm is a direct variational matter interaction unless it is one of the following exceptional classes:

1. a combination of already-existing first-class constraints;
2. a total spatial/boundary divergence;
3. a Noether-trivial field-redefinition term;
4. a term whose functional derivative vanishes identically on the full independent matter state space.

**Status:** `KNOWN_THEOREM` / standard variational equivalence classes.

The mixed stress-polarized kernel required to cancel the previously derived obstruction is nonzero on arbitrary compact-support independent KG stress variations. It cannot belong to class 4. By construction it is a hard-bulk term, so it is not a pure boundary term.

**Status:** `PROVED_HERE` using the prior stress-span benchmark.

No representation of that required generic stress-bilinear kernel as an already-existing separate plus/minus matter constraint has been found; such a representation would itself need proof before it could count as a loophole.

**Status:** `CONJECTURE / OPEN` only for an exotic constraint-trivial identity; no such identity is present in the current model.

Hence the ordinary reduced-Hamiltonian route trades the scalar-algebra problem for a direct matter interaction and is not acceptable under the current Janus completion requirements.

---

## 7. Schur-complement version for a regular algebraic common auxiliary

The same conclusion is visible directly at Lagrangian second order.

Let `y` be a regular algebraic auxiliary with Hessian

\[
K=\frac{\delta^2S}{\delta y^2}
\]

invertible on the auxiliary subspace, and let the two matter sectors source it through currents

\[
J_+=\frac{\delta S_m^+}{\delta y},
\qquad
J_-=\frac{\delta S_m^-}{\delta y}.
\]

Linearized elimination gives

\[
\delta y
=-K^{-1}(J_++J_-)+\cdots.
\]

Substitution into the action produces

\[
\boxed{
S_{eff}^{(2)}
\supset
-\frac12
\langle J_++J_-,K^{-1}(J_++J_-)\rangle.
}
\]

Therefore the mixed effective term is

\[
\boxed{
S_{cross}^{(2)}
=-\langle J_+,K^{-1}J_-\rangle.
}
\]

**Status:** `KNOWN_THEOREM` / Schur complement, applied here.

To keep the reduced matter actions variationally independent for arbitrary states, one needs

\[
\boxed{
J_+^\dagger K^{-1}J_-=0
}
\]

on the source-relevant subspace.

But then that same regular auxiliary cannot mediate a generic bilinear plus/minus stress counterterm.

**Status:** `PROVED_HERE`.

This algebraic argument does not cover singular gauge auxiliaries such as lapse/shift or parametrized embeddings; those belong to a first-class/relational class.

---

## 8. Zero-DOF auxiliary trilemma

Under regular same-slice reduction, a zero-DOF auxiliary attempting to repair the mixed scalar algebra has only three possibilities.

### A. Matter-independent auxiliary constraints

Then the reduced effect is purely gravitational and belongs to the regular pure-gravity Dirac/readout class already refuted for the forced `K`-dependent continuation.

\[
\boxed{\texttt{REFUTED}}
\]

under the previous theorem assumptions.

### B. Matter-dependent symplectic/Dirac repair

Then the reduced Poisson tensor necessarily develops matter-matter and/or gravity-matter cross blocks if it actually carries matter-dependent gravitational information.

\[
\boxed{
\text{two canonical independent matter phase spaces are lost.}
}
\]

**Status:** `PROVED_HERE`.

### C. Matter-mixed Hamiltonian repair

Then the reduced Hamiltonian contains a genuine `H_cross[m_+,m_-]`, which modifies each matter equation by the other sector unless the term is constraint/boundary/Noether-trivial.

\[
\boxed{
\text{direct variational cross interaction is introduced.}
}
\]

**Status:** `PROVED_HERE`.

Therefore the class

\[
\boxed{
\begin{gathered}
\text{regular same-slice zero-DOF auxiliary},\\
\text{one ordinary gravitational phase space},\\
\text{two canonical independent matter sectors},\\
\text{separate minimal matter actions after reduction},\\
\text{no direct }m_+m_-\text{ interaction}
\end{gathered}
}
\]

cannot supply the missing mixed scalar-algebra cancellation for the forced local inverse-soldering continuation.

\[
\boxed{\texttt{REFUTED}}
\]

**Status:** `PROVED_HERE` under the stated regularity/product-kinematics assumptions.

---

## 9. Important loophole: first-class parametrized embeddings are not covered

A lapse, shift, Stueckelberg reference field, or parametrized embedding variable can carry zero **physical** DOF while remaining part of an enlarged first-class gauge system. Such variables are not equivalent to regular algebraic/second-class elimination on one instantaneous reduced slice.

**Status:** `KNOWN_THEOREM`.

They may encode the sheet relation as a connection over embedding space,

\[
\mathscr R_X:\mathcal P_X\to\mathcal P_{\tau X},
\]

with nontrivial normal holonomy/reaction before quotienting.

**Status:** current `CONJECTURE` / relational route.

This is precisely the class for which the previously derived Maurer-Cartan condition

\[
\boxed{
P_{phys}\widehat{\mathfrak F}_{N,M}=0
}
\]

is the correct falsifier.

Hence this pass does **not** prove that every zero-DOF structural soldering is impossible. It proves that the remaining successful version cannot be a regular instantaneous auxiliary eliminated once and for all. It must behave as genuine gauge/embedding structure or abandon one of the matter-independence assumptions.

---

## 10. Consequence for the architecture

The local branch has now undergone the following sequence:

\[
\begin{array}{lll}
\text{configuration-only fixed-s} &\to& \texttt{REFUTED}\ \text{by normal iterability},\\
\text{minimal forced }K\text{-dependence} &\to& \texttt{REFUTED}\ \text{in regular pure-gravity Dirac class},\\
\text{regular zero-DOF matter-dressed auxiliary} &\to& \texttt{REFUTED}\ \text{if independent matter kinematics and no direct cross term are retained}.
\end{array}
\]

The surviving minimal classical direction is therefore

\[
\boxed{
\text{ONE gravitational phase space}
+\text{TWO physical readouts}
+\text{ONE parent Diff/Lorentz}
+\text{FIRST-CLASS relational/embedding deck data}
}
\]

rather than a second-class same-slice soldering eliminated locally.

**Status:** `CONJECTURE` as the surviving completion architecture, but now selected by the accumulated no-go results.

---

## 11. New P0

Construct the smallest parametrized embedding/deck model in which the soldering is not an independent physical field but a functional of embedding/reference variables and the one parent gravitational state:

\[
\boxed{
s=s[z,X],
\qquad
(X^\mu,P_\mu)\ \text{pure gauge},
}
\]

with four first-class embedding constraints removing the four added canonical pairs.

Required tests:

1. exactly two local gravitational physical DOF after all first-class constraints;
2. `g_-=s^Tg_+^{-1}s` on the chosen spatial reconstruction or its covariant generalization;
3. physical odd / gauge even tangent;
4. exact independent matter canonical brackets;
5. geometric pull-over of lapse/shift;
6. compute the normal reaction Hamiltonians `K_N`;
7. test
   \[
   P_{phys}\widehat{\mathfrak F}_{N,M}=0;
   \]
8. compare stationary Schwarzschild/Kerr and homogeneous FLRW submanifolds only after closure.

If the parametrized first-class construction fails, the same-slice local completion program is essentially exhausted under the current assumptions, leaving a genuinely solution-space/scattering-space relational construction.

**Status:** research program / `CONJECTURE`.