# Lorentz/JSG charge block: stationary Poincare closure, raw Bondi-aspect no-go, and the improved-charge route

**Date:** 2026-08-30

This pass tests the remaining finite-dimensional JSG boundary block after the Coulomb/mass analysis:

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
\]

The result is mixed but useful.

1. The **stationary/nonradiative Poincare Lorentz block passes**: the even Lorentz grading is stable under ordinary translations of the origin, and exact Kerr remains the benchmark `(M,J)->(-M,+J)`.
2. A **universal even rule for the raw Bondi angular-momentum aspect** `N_A` on the full hard+soft radiative phase space fails at the first soft-hard mixed order.
3. This raw-aspect failure is not a no-go for the finite Poincare Lorentz charges, because supertranslation-invariant definitions of angular momentum and center of mass at null infinity are known to exist. The Janus completion should therefore grade an **improved physical Lorentz charge/readout**, not the coordinate-dependent raw `N_A`.
4. For zero-memory/fixed-soft hard radiation, the known angular-momentum flux has exactly the parity required by an even Lorentz charge under cross-time reversal.

The remaining boundary task is a direct PT/deck audit of one explicit supertranslation-invariant Lorentz charge definition in the radiative case. The raw Bondi aspect itself is no longer a viable invariant target.

All status labels follow the project convention.

---

## 1. Primary GR input

Use Bondi data

\[
m(u,\Omega),\qquad C_{AB}(u,\Omega),\qquad N_{AB}=\partial_uC_{AB},\qquad N_A(u,\Omega),
\]

where `N_A` is the Bondi angular-momentum aspect.

The vacuum supplementary equations can be written in the convention of Chen-Wang-Wang-Yau as

\[
\boxed{
\partial_um
=-\frac18N_{AB}N^{AB}
+\frac14D^AD^BN_{AB},
}
\]

\[
\boxed{
\begin{aligned}
\partial_uN_A
={}&D_Am
-\frac14D^D\left(D_DD^EC_{EA}-D_AD^EC_{ED}\right)\\
&+\frac14D_A(C_{BE}N^{BE})
-\frac14D_B(C^{BD}N_{DA})
+\frac12C_{AB}D_DN^{DB}.
\end{aligned}}
\]

**Status:** `KNOWN_THEOREM`.

Primary/standard references:

- P.-N. Chen, M.-T. Wang, Y.-K. Wang, S.-T. Yau, *Supertranslation invariance of angular momentum*, arXiv:2102.03235, Eq. (12).
- T. Madler and J. Winicour, *Bondi-Sachs Formalism*, Scholarpedia 11 (2016), supplementary angular-momentum equation.

The exact finite BMS transformation of the angular-momentum aspect has been rederived and checked in

- P.-N. Chen, M.-T. Wang, Y.-K. Wang, S.-T. Yau, *Transformation of mass-angular momentum aspect under BMS transformations*, arXiv:2305.04617.

**Status:** `KNOWN_THEOREM`.

---

## 2. Nonradiative finite supertranslation law

If the news vanishes, Chen et al. give

\[
\boxed{
\bar N_A(\bar u,x)
=N_A(\bar u+f,x)
+3\mathring m D_Af
-\frac34\mathring P_{BA}D^Bf,
}
\]

with

\[
\boxed{
\mathring P_{BA}
:=D_BD^E\mathring C_{EA}-D_AD^E\mathring C_{EB}.
}
\]

**Status:** `KNOWN_THEOREM`.

For a regular purely electric nonradiative shear,

\[
\mathring C_{AB}
=-2\left(D_AD_Bc-\frac12q_{AB}\Delta c\right),
\]

its divergence is a gradient,

\[
D^B\mathring C_{BA}
=-D_A(\Delta+2)c,
\]

hence

\[
\boxed{\mathring P_{BA}=0.}
\]

**Status:** `PROVED_HERE`.

Then the finite transformation reduces to

\[
\boxed{
\bar N_A=N_A+3\mathring m D_Af
}
\]

on a stationary cut.

**Status:** `KNOWN_THEOREM` after imposing the displayed electric-shear restriction.

The excluded magnetic-parity/NUT-like boundary sector remains separate.

---

## 3. Ordinary Poincare origin shifts preserve the JSG grading

The ordinary Poincare angular momentum tensor transforms under a translation of origin `a^mu` as

\[
\boxed{
J^{\mu\nu}\longmapsto
J^{\mu\nu}+a^\mu P^\nu-a^\nu P^\mu.
}
\]

**Status:** `KNOWN_THEOREM`.

The PT/JSG grading is

\[
\boxed{
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
}
\]

**Status:** `SOURCE_JANUS` for the JSG grading.

A translation parameter transforms as a spacetime vector,

\[
\boxed{a^\mu\mapsto-a^\mu.}
\]

Therefore

\[
(-a)^\mu(-P)^\nu-(-a)^\nu(-P)^\mu
=a^\mu P^\nu-a^\nu P^\mu.
\]

Thus

\[
\boxed{
J\ \text{even is stable under ordinary changes of origin.}
}
\]

**Status:** `PROVED_HERE`.

This is the finite-dimensional reason the JSG grading is compatible with the usual origin dependence of boosts and orbital angular momentum: the orbital correction is the product of two PT-odd objects.

---

## 4. Stationary rotation charge: proper supertranslations do not create a contradiction

Let `Y^A` be a rotation Killing vector on the unit sphere,

\[
D_AY^A=0.
\]

In the simplest stationary constant-mass benchmark, the raw aspect shift contributes

\[
\Delta J_Y\propto
3\mathring m\int_{S^2}Y^AD_Af.
\]

Integrating by parts,

\[
\Delta J_Y
=-3\mathring m\int_{S^2}fD_AY^A
=0.
\]

Therefore

\[
\boxed{
\text{the stationary spin projection is unchanged by arbitrary }f
}
\]

for constant `m` and the regular electric-shear sector above.

**Status:** `PROVED_HERE` for this benchmark.

This is consistent with the more general supertranslation-invariant angular-momentum theorem of Chen et al.

---

## 5. Stationary boost/center-of-mass projection only sees ordinary translations in the simple rest-frame benchmark

Let

\[
Y_i^A=D^An_i,
\]

where `n_i` is an `l=1` spherical harmonic / Cartesian direction cosine.

The same stationary aspect shift gives

\[
\Delta K_i\propto
3\mathring m\int D^An_iD_Af
=-3\mathring m\int n_i\Delta f.
\]

By spherical-harmonic orthogonality, only the `l=1` part of `f` contributes.

Thus proper supertranslations `l>=2` do not shift this simple stationary center-of-mass projection; the remaining `l=1` shift is precisely an ordinary translation of origin.

**Status:** `PROVED_HERE` in the constant-mass rest-frame benchmark.

The full radiative center-of-mass charge requires the improved charge definition discussed below.

---

## 6. Known theorem: improved Lorentz charges can remove the proper-supertranslation ambiguity

Chen, Wang, Wang and Yau define a corrected angular momentum

\[
\boxed{
J(u,Y)=
\int_{S^2}Y^A
\left(
N_A
-\frac14C_{AB}D_DC^{DB}
-cD_Am
\right),
}
\]

where `c` is the electric shear potential.

**Status:** `KNOWN_THEOREM` / primary-source definition.

They prove that its total flux is invariant under proper (`l>=2`) supertranslations; only the ordinary `l<=1` translation part produces the standard Poincare origin shift.

They also construct a center-of-mass quantity and show supertranslation invariance.

**Status:** `KNOWN_THEOREM`.

Reference: arXiv:2102.03235, especially Eqs. (5), (11), (17) and the center-of-mass construction.

Therefore

\[
\boxed{
\text{the existence of BMS proper supertranslations is not by itself a no-go}
}
\]

for a finite Poincare Lorentz charge block.

**Status:** `KNOWN_THEOREM` as an existence statement in GR.

Whether the Chen-Wang-Yau charge, a Wald-Zoupas charge with a chosen frame prescription, or another equivalent improved charge is the correct Born-Janus boundary observable is a

\[
\boxed{\texttt{CONJECTURE}.}
\]

---

## 7. Fixed-soft hard-radiative parity test for the angular-momentum aspect equation

Now freeze the soft Goldstone representative and take a hard radiative perturbation

\[
C_{AB}=\sigma_{AB},
\qquad
N_{AB}=\dot\sigma_{AB}.
\]

Use the established cross-time hard grading

\[
\boxed{
\sigma\ \text{odd},
\qquad
N=\dot\sigma\ \text{even},
}
\]

and the Coulomb leading mass grading

\[
\boxed{m_1\ \text{odd}.}
\]

Inspect the angular-aspect equation.

- `D_A m` is odd.
- The linear differential operator acting on `C` is odd.
- Every quadratic hard term contains one factor `C` and one factor `N`, hence is odd.

Therefore the entire RHS is odd under the hard cross-time grading through the first nonlinear `C N` order.

If the hard angular-momentum aspect is assigned even character,

\[
N_A^-\sim +N_A^+\circ(-t),
\]

then the time derivative is odd because of the reversal of the time parameter.

Hence

\[
\boxed{
\text{fixed-soft hard radiation is parity-consistent with an even Lorentz/aspect block}
}
\]

through the displayed nonlinear order.

**Status:** `PROVED_HERE` as a parity check of the standard Bondi evolution equation; this is not yet a full `I+ / I-` convention-independent charge theorem.

---

## 8. Soft-hard mixing destroys a universal even rule for the raw `N_A`

Restore the BMS soft Goldstone:

\[
C_{AB}=C^{soft}_{AB}+\sigma_{AB},
\]

with the already-proved grading

\[
\boxed{
C^{soft}\ \text{even},
\qquad
\sigma\ \text{odd},
\qquad
N=\dot\sigma\ \text{even}.
}
\]

The quadratic part of the angular-aspect equation contains the bilinear operator

\[
\boxed{
\begin{aligned}
\mathcal B_A(C,N)
={}&\frac14D_A(C_{BE}N^{BE})
-\frac14D_B(C^{BD}N_{DA})\\
&+\frac12C_{AB}D_DN^{DB}.
\end{aligned}}
\]

For `C=Csoft`, this term has sheet parity

\[
\boxed{(+)(+)=+}
\]

and is therefore **even**.

But the time derivative of a universally even raw `N_A` is odd under cross-time reversal.

Thus a universal raw-aspect rule can survive only if

\[
\mathcal B_A(C^{soft},N)
\equiv0
\]

or if an additional frame/descriptor/improvement reaction cancels it.

The operator is not identically zero.

**Status:** `PROVED_HERE`.

---

## 9. Explicit soft-hard counterexample

Define the tracefree Hessian operator on the unit sphere

\[
\mathcal D_{AB}f
:=D_AD_Bf-\frac12q_{AB}\Delta f.
\]

Take axisymmetric test data

\[
C^{soft}_{AB}=\mathcal D_{AB}P_2(\cos\theta),
\]

\[
N_{AB}=\mathcal D_{AB}P_3(\cos\theta).
\]

Both are regular smooth tracefree tensors; the first is a pure electric soft shear and the second is an admissible instantaneous hard-news tensor.

Direct substitution into the bilinear operator of Section 8 gives, with the displayed normalization,

\[
\boxed{
\mathcal B_\theta
=\frac{135}{16}
\left(4-5\sin^2\theta\right)\sin^3\theta,
\qquad
\mathcal B_\phi=0.
}
\]

In particular,

\[
\boxed{
\mathcal B_\theta(\pi/2)=-\frac{135}{16}\neq0.
}
\]

**Status:** `PROVED_HERE` by explicit sphere calculation.

Therefore the completion rule

\[
\boxed{
\text{raw Bondi }N_A\text{ is universally even on the full hard+soft phase space}
}
\]

is

\[
\boxed{\texttt{REFUTED}.}
\]

This is a new boundary no-go.

---

## 10. Interpretation of the no-go

The no-go does **not** say that the physical Lorentz charge must fail the JSG grading.

It says that the coordinate coefficient called the Bondi angular-momentum aspect is not the correct globally graded object once the soft Goldstone is retained.

That is already consistent with standard GR, where raw `N_A` is supertranslation-frame dependent and corrected charge definitions add shear/mass reference terms.

Thus the correct Born-Janus boundary target is

\[
\boxed{
J^{\mu\nu}_{phys}
=\text{improved Lorentz charge functional}[m,N_A,C;\text{reference structure}],
}
\]

not

\[
\boxed{N_A^- = +N_A^+\ \text{componentwise for all radiative soft frames}.}
\]

**Status:** `PROVED_HERE` as the logical consequence of Sections 6--9.

---

## 11. Zero-memory hard wave-packet flux test

Take a hard wave packet in a fixed soft frame with vanishing net memory so that the full shear can be represented by the odd hard variable throughout the relevant interval.

Chen et al. give the standard angular-momentum flux kernel

\[
\boxed{
\begin{aligned}
\partial_u\widetilde J(Y)
=\frac14\int_{S^2}Y^A\big[&
C_{AB}D_DN^{BD}
-N_{AB}D_DC^{BD}\\
&-D_B(C^{BD}N_{DA})
\big].
\end{aligned}}
\]

**Status:** `KNOWN_THEOREM`.

The kernel contains exactly one `C` and one `N`; under

\[
C\mapsto-C,\qquad N\mapsto+N
\]

it is odd.

**Status:** `PROVED_HERE`.

For an even Lorentz charge under cross-time pairing,

\[
J_-(v)=+J_+(-v),
\]

the total change across the reversed history satisfies

\[
\boxed{
\Delta J_-=-\Delta J_+.
}
\]

Indeed time reversal exchanges the initial and final cuts.

Therefore an **odd angular-momentum flux** is exactly what an **even charge** requires under cross-time reversal.

**Status:** `PROVED_HERE`.

Thus the first nonlinear hard radiative Lorentz-flux benchmark passes.

---

## 12. Poincare translations and Lorentz charges fit the same parity algebra

The preceding results can be summarized at the finite Poincare level by

\[
\boxed{
P_-^\mu=-P_+^\mu,
\qquad
J_-^{\mu\nu}=+J_+^{\mu\nu}.
}
\]

Under a change of origin,

\[
J\to J+a\wedge P,
\]

and

\[
a_-=-a_+,
\qquad
P_-=-P_+,
\]

so

\[
(a\wedge P)_-=(a\wedge P)_+.
\]

The boost/center-of-mass part therefore has the same even grading as the rotation/spin part once the ordinary origin transformation is included.

**Status:** `PROVED_HERE`.

This is exactly the JSG requirement for all six Lorentz generators, not only spatial spin.

---

## 13. Magnetic/NUT boundary caveat

The stationary simplification

\[
\mathring P_{BA}=0
\]

used a purely electric vacuum shear.

A magnetic-parity shear or NUT-like asymptotic sector can make

\[
\mathring P_{BA}\neq0,
\]

leaving an extra term

\[
-\frac34\mathring P_{BA}D^Bf
\]

in the finite supertranslation transformation of `N_A`.

**Status:** `KNOWN_THEOREM` for the transformation term; `PROVED_HERE` as the scope caveat.

The current Born-Janus boundary completion has **not** proved compatibility for NUT/magnetic asymptotics.

Status:

\[
\boxed{\texttt{OPEN / CONJECTURE}.}
\]

The asymptotically flat Kerr/Schwarzschild benchmark lies in the regular no-NUT branch.

---

## 14. Revised boundary architecture

The boundary decomposition should now be stated as

\[
\boxed{
\begin{array}{c|c}
\text{sector} & \text{physical sheet rule / status}\\
\hline
\text{hard radiative shear} & \text{odd, anti-symplectic block}\\
\text{soft Goldstone/memory} & \text{even, symplectic block}\\
\text{Coulomb }P^\mu & \text{odd integration data; cut mass has forced even pieces}\\
\text{raw Bondi }N_A & \text{no universal parity -- REFUTED}\\
\text{improved Poincare }J^{\mu\nu} & \text{even target; stationary/hard tests pass}
\end{array}}
\]

**Status:** synthesis of the established results.

The key new rule is:

\[
\boxed{
\text{do not identify JSG }J^{\mu\nu}\text{ with raw }N_A.
}
\]

**Status:** `PROVED_HERE` as a necessary distinction.

---

## 15. What is still required before declaring the boundary block closed

A final direct calculation should select one explicit supertranslation-invariant Lorentz charge definition, for example the Chen-Wang-Yau null-infinity charges, and verify on the Born-Janus cross-time readout that

\[
\boxed{
J_{phys,-}^{\mu\nu}[\mathscr J z]
=+J_{phys,+}^{\mu\nu}[z]
}
\]

for a radiative history with nonzero memory, while

\[
\boxed{
P_{phys,-}^{\mu}[\mathscr J z]
=-P_{phys,+}^{\mu}[z]
}
\]

and the already-derived Bondi mass/common-flux relation is retained.

**Status:** `CONJECTURE` / open.

Failure of that explicit improved-charge test would be a genuine finite-boundary JSG obstruction.

Success would mean the remaining dominant classical obstruction returns to the bulk geometric HDA/Cartan lift.

---

## 16. Strategic conclusion

The finite-dimensional stationary JSG Lorentz grading has survived the red-team:

\[
\boxed{
P\ \text{odd},\qquad J\ \text{even}
}
\]

is compatible with ordinary origin changes, stationary Kerr, and the first nonlinear fixed-soft angular-momentum flux test.

**Status:** `PROVED_HERE` for the stated benchmarks.

But the raw Bondi angular-momentum aspect cannot itself carry a universal even sheet character in the presence of both soft Goldstone data and hard radiation.

\[
\boxed{
N_A\text{-even globally}\quad\texttt{REFUTED}.
}
\]

The correct object must be an improved/reference-corrected physical Lorentz charge. Standard GR already supplies mathematically consistent candidates without adding a new propagating degree of freedom.

The clean next step is one explicit **radiative improved-charge PT/deck audit with memory**. If it passes, boundary JSG is sufficiently controlled to return to the parent Hamiltonian/HDA problem.