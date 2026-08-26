# Canonical migration checkpoint — 2026-08-26

This file freezes the state reached before moving to the Cartan/Holst scalar-constraint calculation.

## A. Core kinematics

1. Born/soldering block compatibility gives `g_-=s^Tg_+^{-1}s`.
2. `A=g_+^{-1}s`, `g_-=A^Tg_+A`, `J=|det A|`.
3. Fixed-s variation yields `δg_-=-A^Tδg_+A`.
4. Dynamic-s variation adds `(δs)^TA+A^Tδs` and is generically necessary beyond linear order.
5. The relative current `Q=A^{-1}∇A` organizes determinant and connection-difference identities.

## B. Bianchi/Noether

6. Correct transport of a mixed tensor between two Levi-Civita connections includes both trace and lower-index connection-difference terms.
7. A simple scalar integrating factor works only in special symmetry reductions, not universally.
8. If `g_±[z]` are Diff-equivariant, the chain-rule matter current automatically satisfies the parent Noether identity on matter shell.
9. The literal old 2007 use of the same untransported source in two inequivalent covariant derivatives is generically inconsistent beyond linear order; determinant/pull-over corrections are structurally necessary.

## C. Nonlinear/common sector

10. Schwarzschild `±M`, Weyl and McVittie show the recurring pattern relative/odd at first order and common/even quadratic backreaction.
11. ADM 2PM demonstrates that the common sector can contain TT response forced by evolution.
12. The correct one-graviton condition is no independent homogeneous TT pair in the common sector.
13. The midpoint relation `g_±=g0 exp(±X)` locally packages inverse-soldering; at 2PM `S2=k2−1/2 H^2`.
14. `g0,X` without a phase-space relation are only a reparameterization of two metrics and therefore do not by themselves reduce DOF.

## D. Major no-go results

15. Minimal para-complex Palatini/Plebanski splits into two GR sectors: rejected as one-graviton completion.
16. Two independent EH terms with opposite signs contain an independent negative-energy spin-2 direction.
17. Sum/difference of antipodal EH actions cannot keep both PF quadratic and GR cubic vertex.
18. A local Diff-natural metric-only conjugation cannot have `DF=-I` at the vacuum.
19. A fixed full phase-space antipode commuting with the nonlinear GR flow kills odd Hamiltonian vertices; incompatible with the GR cubic interaction.
20. Two independent HDA algebras cannot generically be identified by a local spatial pull-over when the spatial metrics differ.
21. A double cover alone does not reduce the field DOF.

## E. Dynamic/global conjugation

22. A transported involution `Θ_t=Φ_tΘ_0Φ_-t` is mathematically consistent and acquires quadratic corrections driven by the cubic Hamiltonian.
23. A conjugation defined on one Cauchy slice is not automatically an intrinsic covariant involution on solution space; a boundary/deck/orientation structure is needed.
24. A twofold deck structure with opposite time orientation provides a natural global Z2 scaffold but must be supplemented by a relation on physical data.
25. The JSG grading corrects the naive full antipode: `P^μ` is odd under PT whereas `J^{μν}` is even.

## F. Bondi/Kerr benchmarks

26. Bondi radial constraints provide exact examples of relative radiation sourcing common quadratic geometry without new radiative seed data.
27. The angular Bondi metric inversion `H→H^-1` leaves the `β` radial source `Tr(Q_r^2)` invariant.
28. Subsequent Bondi variables transform affinely, with Coulombic integration data such as angular-momentum aspect contributing independently to the grading.
29. Kerr benchmark required by JSG: `(M,J)→(-M,J)`, hence `(M,a)→(-M,-a)`.
30. In the Kinnersley principal tetrad, the chosen antichronous sheet map realizes a local frame sign `R=-I4`.
31. The local separated Teukolsky equation is covariant under the corresponding flip of `(M,a,r,ω)` while `m,s` remain in the chosen representation.
32. This local covariance does not equate black-hole QNM boundary-value problems; global horizons/conditions differ.

## G. Matter and one phase space

33. Minimal parent candidate: `S_G[z]+S_m^+[g_+[z],ψ_+]+S_m^-[g_-[z],ψ_-]`.
34. The chain rule gives cross-sources `(Dg_+)†T_+ +(Dg_-)†T_-` exactly.
35. At linear order, `Dg_-=-Dg_+` gives `T_+-T_-` while each KG sector may retain a positive proper Hamiltonian.
36. A naive pair of independent Einstein–KG systems constrained afterward to be conjugate would force a relation between the matter sources and is rejected.
37. An auxiliary doubled system with conjugation constraints reproduces the one-phase-space parent after Dirac reduction.

## H. Dirac reduction

38. With oriented doubled symplectic form `Ω_D=1/2(Ω_+−Ω_-)` and anti-symplectic `J`, constraints `z_−−Jz_+=0` are second-class.
39. Their Dirac matrix is locally `Δ=-4Π_-` in the conventions adopted; it is invertible on the nondegenerate physical phase space.
40. The reduction removes exactly one gravitation copy.
41. Pure matter brackets are unchanged because the conjugation constraints depend only on gravitational variables.
42. The reduced Hamiltonian contains `H_-[J(z)]`, whose derivative gives the desired adjoint Jacobian / pull-over source.

## I. Before Diff reduction

43. Under equivariance, the graph/conjugation constraints are compatible with a single diagonal/twisted Gauss/Lorentz gauge.
44. Under spatial-Diff equivariance, a single spatial Diff algebra survives.
45. Two independent gauge groups are not wanted; relative gauge transformations are eliminated with the second-class sector.
46. Ashtekar–Barbero auxiliary count: 36 phase dimensions −18 conjugation second-class =18; one Gauss triplet + one spatial-Diff triplet remove 12; 6 remain.
47. Therefore exactly one additional first-class scalar constraint would leave 4 phase dimensions = two graviton polarizations.

## J. Current frontier

Construct **one**, and only one, scalar/Hamiltonian parent constraint in a first-order Cartan/Holst formulation and demonstrate closure under the Dirac bracket.

Target:

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=V_{BJ}[\beta(N,M)]+G_{BJ}[\cdots].
\]

Failure must be recorded as an explicit obstruction term and traced to the minimum assumption that must change.
