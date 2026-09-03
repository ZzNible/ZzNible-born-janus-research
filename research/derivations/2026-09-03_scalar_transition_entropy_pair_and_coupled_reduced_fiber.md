# Scalar dust-radiation transition: entropy pair, adiabatic-chart no-go, and coupled reduced fibre

**Date:** 2026-09-03

## Executive result

The tensor transition patch passed because TT propagation is a pure gravitational vertical problem once the homogeneous background is fixed. The scalar sector is different: scalar gravity is constrained and its physical dynamics is inseparable from matter perturbations.

For a genuine noninteracting dust+radiation mixture, there are generically **two scalar matter canonical pairs** after the gravitational lapse/shift constraints are eliminated: one adiabatic/curvature combination and one relative entropy/isocurvature combination. The second pair is not an extra graviton. It is already present because the two matter components are independent.

This leads to four results.

1. The total adiabatic sound speed is

\[
\boxed{
 c_a^2
 =\frac{\dot p}{\dot\rho}
 =\frac{4\rho_r}{3(3\rho_m+4\rho_r)}.
}
\]

It interpolates smoothly from `1/3` in radiation domination to `0` in dust domination.

2. A generic perturbation cannot be encoded by a single barotropic Mukhanov variable because

\[
\boxed{\delta p=c_a^2\delta\rho+\delta p_{nad},}
\]

with one independent relative matter variable in `delta p_nad`.

3. At finite spatial momentum, even an initially adiabatic dust+radiation perturbation does not remain a one-variable invariant subspace generically: radiation pressure changes the radiation velocity relative to dust. Thus the single-pair adiabatic truncation is not dynamically invariant for generic hard scalar modes.

4. Consequently Layer I must be refined: the tensor fibres can be pure-gravity radiative fibres, but cosmological scalar fibres are **coupled reduced gravity+matter fibres**. This does not violate the one-graviton requirement. It only prevents us from pretending that all physical scalar information can be carried by a gravitational metric deck alone.

The correct next object is a 4-dimensional-per-mode reduced scalar canonical system (two pairs) with a sheet map that is anti-symplectic on the coupled reduced fibre and introduces no third, sheet-specific pair.

---

## 1. Background dust+radiation system

Take two separately conserved perfect-fluid components on one FLRW background:

\[
\boxed{p_m=0,\qquad p_r=\frac13\rho_r.}
\]

Their background conservation laws are

\[
\boxed{\rho_m\propto a^{-3},\qquad \rho_r\propto a^{-4}.}
\]

Status: `KNOWN_THEOREM`.

The total density and pressure are

\[
\boxed{\rho=\rho_m+\rho_r,\qquad p=\frac13\rho_r.}
\]

Status: `PROVED_HERE`.

This section concerns a standard two-fluid perturbation benchmark. It is not a claim that the fundamental Born-Janus completion must literally be a standard two-fluid GR action with signed energy densities.

---

## 2. Exact adiabatic sound speed of the mixture

Differentiate with respect to `ln a`:

\[
\frac{d\rho}{d\ln a}
=-3\rho_m-4\rho_r,
\]

\[
\frac{dp}{d\ln a}
=-\frac43\rho_r.
\]

Therefore

\[
\boxed{
 c_a^2
 :=\frac{\dot p}{\dot\rho}
 =\frac{dp/d\ln a}{d\rho/d\ln a}
 =\frac{4\rho_r}{3(3\rho_m+4\rho_r)}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Limits:

\[
\boxed{
\rho_r\gg\rho_m\Rightarrow c_a^2\to\frac13,
}
\]

\[
\boxed{
\rho_m\gg\rho_r\Rightarrow c_a^2\to0.
}
\]

Status: `PROVED_HERE`.

The acoustic principal speed of a **single effective adiabatic description** therefore degenerates continuously in the dust limit.

This is not by itself a pathology of the true two-fluid system; it signals that a one-variable effective description is becoming incomplete.

---

## 3. Relative entropy variable is algebraically independent

At linear order,

\[
\boxed{\delta\rho=\delta\rho_m+\delta\rho_r,}
\]

\[
\boxed{\delta p=\frac13\delta\rho_r.}
\]

Define

\[
\boxed{\delta p_{nad}:=\delta p-c_a^2\delta\rho.}
\]

Then

\[
\boxed{
\delta p_{nad}
=\frac13\delta\rho_r
-c_a^2(\delta\rho_m+\delta\rho_r).
}
\]

Status: `PROVED_HERE`.

At fixed total density perturbation `delta rho`, `delta rho_r` can still be varied independently by compensating with `delta rho_m`. Therefore `delta p_nad` is an independent scalar perturbation datum.

Status: `PROVED_HERE`.

Equivalently, one may use a relative entropy variable such as

\[
\boxed{
S_{mr}
:=\frac{\delta\rho_m}{\rho_m+p_m}
-\frac{\delta\rho_r}{\rho_r+p_r},
}
\]

up to conventional normalization/gauge-invariant completion.

Status: `KNOWN_THEOREM` for the standard relative-entropy construction.

Thus generic dust+radiation scalar perturbations are not barotropic even though each component is individually barotropic.

---

## 4. Reduced scalar DOF count

Pure GR carries no local propagating scalar graviton around FLRW: scalar lapse and shift perturbations act as constraints/gauge variables.

Status: `KNOWN_THEOREM`.

A separately conserved barotropic perfect fluid contributes one physical scalar canonical pair per Fourier/harmonic mode in a standard canonical fluid formulation.

Status: `KNOWN_THEOREM`.

Therefore two independent fluids give, after solving gravitational scalar constraints and quotienting scalar gauge,

\[
\boxed{
\dim\mathcal P_{scalar,red}=4
}
\]

per generic nonzero scalar mode: two canonical pairs.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM / PROVED_HERE application}.}
\]

One convenient local canonical basis is schematically

\[
\boxed{(Q_A,P_A;Q_S,P_S),}
\]

where `A` denotes the adiabatic/curvature direction and `S` the relative entropy/isocurvature direction.

The transformation from individual fluid variables to adiabatic/entropy variables is nonsingular when both background enthalpies are nonzero.

Status: `KNOWN_THEOREM` locally.

The entropy pair is matter DOF. It is not an extra gravitational spin-2 or scalar-gravity pair.

Status: `PROVED_HERE` as a DOF classification.

---

## 5. Single Mukhanov-variable generic completion is impossible

Suppose one attempts to represent the entire generic dust+radiation scalar sector by one canonical pair

\[
(v,\pi_v).
\]

A one-pair phase space has dimension two per mode, whereas the true generic reduced two-fluid scalar phase space has dimension four.

No regular invertible canonical coordinate map can reduce dimension four to two.

Status: `KNOWN_THEOREM` / dimension preservation under local symplectomorphism.

Therefore

\[
\boxed{
\texttt{REFUTED: one regular single-pair Mukhanov variable represents the full generic two-fluid dust+radiation scalar sector.}
}
\]

A single variable is valid only after imposing an additional invariant restriction, e.g. a true single-clock matter model or a dynamically preserved adiabatic submanifold.

Status: `PROVED_HERE`.

---

## 6. The adiabatic submanifold is not invariant for generic finite-k dust+radiation modes

Use standard Newtonian-gauge scalar fluid equations schematically, neglecting anisotropic stress for the benchmark.

For dust,

\[
\boxed{
\theta_m'+\mathcal H\theta_m-k^2\Phi=0.
}
\]

For radiation,

\[
\boxed{
\theta_r'
-k^2\left(\frac14\delta_r+\Phi\right)=0
}
\]

(up to standard convention signs for `theta`; the relative-pressure conclusion is convention-independent).

Status: `KNOWN_THEOREM`.

Subtract the equations. Even if initially

\[
\theta_r=\theta_m
\]

and the density perturbations satisfy the adiabatic relation, the radiation pressure-gradient term contains

\[
\boxed{\frac{k^2}{4}\delta_r,}
\]

which has no dust counterpart.

For generic

\[
\boxed{k\neq0,\qquad\delta_r\neq0,}
\]

the relative velocity derivative is therefore nonzero.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

from the standard linear equations.

Hence the one-dimensional adiabatic matter subspace is not a dynamically invariant subspace for generic finite-wavelength dust+radiation perturbations.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

On super-Hubble limits or specially tuned data, an adiabatic approximation may be preserved; that restricted statement does not change the generic count.

---

## 7. Interpretation of the sound-speed degeneration

The effective adiabatic speed

\[
c_a^2\to0
\]

in the dust limit might suggest that the scalar symplectic dynamics itself loses a pair.

That inference is wrong for the full two-fluid system.

The full reduced phase-space dimension remains four while the decomposition between acoustic adiabatic and relative/entropy dynamics changes.

Status: `PROVED_HERE` by the DOF count.

Thus

\[
\boxed{
\texttt{REFUTED: }c_a^2\to0\texttt{ means a physical scalar canonical pair disappears at dust domination.}
}
\]

The singularity belongs to the one-effective-fluid chart, not to the generic two-fluid reduced phase space.

---

## 8. Consequence for the reduced Born-Janus architecture

The earlier fibre slogan

\[
\mathcal B\ \text{of charges} + \mathcal P_h\ \text{of pure gravitational radiation}
\]

is sufficient for TT tests but not for scalar cosmological perturbations.

The scalar sector requires a coupled reduced fibre

\[
\boxed{
\mathcal P_{scalar,b}^{red}
=\mathcal P_{gravity+matter,scalar}^{red}(b),
}
\]

with two physical scalar pairs for the generic dust+radiation benchmark.

Status: `PROVED_HERE` as an architectural requirement from the standard constraint/DOF count.

This does **not** abandon the one-graviton principle. The gravitational scalar variables remain constrained; the extra pair is matter entropy/isocurvature.

Status: `PROVED_HERE`.

---

## 9. Kinematic anti-symplectic grading on two scalar pairs

Let the reduced scalar symplectic form be put locally in Darboux form

\[
\boxed{
\Omega_s
=dP_A\wedge dQ_A
+dP_S\wedge dQ_S.
}
\]

Status: `KNOWN_THEOREM` locally.

An anti-symplectic involution can act, for example, as

\[
\boxed{
Q_A\mapsto-Q_A,
\qquad
P_A\mapsto+P_A,
}
\]

and

\[
\boxed{
Q_S\mapsto+Q_S,
\qquad
P_S\mapsto-P_S.
}
\]

Then

\[
\boxed{J_s^*\Omega_s=-\Omega_s,\qquad J_s^2=I.}
\]

Status: `PROVED_HERE`.

This is only a **kinematic existence proof**. It does not establish that Born-Janus dynamics selects this particular entropy grading.

Status of the proposed physical grading: `CONJECTURE`.

The important result is simply that the existence of the entropy pair does not create a symplectic parity obstruction by itself.

---

## 10. Dynamic reduced scalar map

After constraint elimination, the most general linear two-pair system can be written as

\[
\boxed{
X'=A_\sigma(\eta;b)X,
\qquad
X=(Q_A,P_A,Q_S,P_S)^T,
}
\]

with

\[
A_\sigma^TJ+JA_\sigma=0
\]

for the standard symplectic matrix `J`.

Status: `KNOWN_THEOREM` for a quadratic reduced Hamiltonian system.

Every finite-time transfer matrix is symplectic.

Status: `KNOWN_THEOREM`.

If appropriate asymptotic wave/zero-mode comparison systems can be chosen on the two sheets, a cross map

\[
\boxed{
\mathscr J_{s,+-}
=W_{s,-,A}\,R_{s,0}\,W_{s,+,R}^{-1}
}
\]

will be anti-symplectic whenever the wave/transfer maps are symplectic and `R_{s,0}` is anti-symplectic.

Status: `PROVED_HERE` algebraically, conditional on existence of the asymptotic maps.

The new difficulty is not symplecticity but the mixed asymptotics: radiation supports acoustic oscillations while the dust density mode has a zero-frequency/growing-decaying character rather than ordinary oscillator scattering.

Status: `PROVED_HERE` qualitatively from `c_s^2=1/3` versus `0`; a rigorous asymptotic canonical construction remains `CONJECTURE`.

---

## 11. No new sheet-specific datum criterion

A valid Layer-I scalar deck may use all physical parent data already present in

\[
(Q_A,P_A;Q_S,P_S).
\]

It fails the one-phase-space requirement only if reconstruction of the minus scalar metric/matter solution requires an additional independent datum

\[
\boxed{\xi_-}
\]

that is not a function of the existing reduced state and is not gauge/boundary convention.

Status: `PROVED_HERE` as the relevant DOF criterion.

Thus the entropy mode itself is **not** a failure; it is pre-existing parent matter information.

---

## 12. Implication for the published two-sector picture

The historical Janus language of two independently evolving matter sectors should not be conflated with an additional gravitational scalar degree of freedom.

In a one-graviton completion, scalar cosmological data can still be numerous because independent matter sectors/components carry their own physical perturbation pairs.

Status: `PROVED_HERE` as a degree-of-freedom distinction.

Whether the exact published pull-over/source laws induce the same adiabatic/entropy transfer matrix is not established here.

Status: `OPEN`.

---

## 13. New no-go

The following statement is now refuted:

\[
\boxed{
\texttt{A single regular adiabatic Mukhanov pair can represent generic independent dust+radiation scalar perturbations through the transition.}
}
\]

Reason: generic reduced phase-space dimension is four per mode, and the adiabatic subspace is not invariant at finite `k` because radiation pressure generates relative velocity/entropy dynamics.

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

This is a no-go against an **over-reduced scalar chart**, not against Layer I itself.

---

## 14. Positive result

A coupled reduced scalar fibre with two canonical pairs has exactly the right dimension and admits anti-symplectic involutions without adding a second gravitational DOF.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the kinematic/symplectic statement.

Therefore the scalar frontier remains alive but is now correctly formulated.

---

## 15. Next decisive calculation

The next calculation should construct an explicit reduced two-fluid scalar Hamiltonian matrix on the mixed open-FLRW background and examine its asymptotic blocks.

The decisive questions are:

1. can the radiation acoustic pair and dust/entropy zero-frequency pair be assigned a common cross-boundary canonical relation with no extra data?
2. is the transfer matrix smooth at `rho_m ~ rho_r`?
3. does the sheet charge flip act on the entropy variable with a fixed parity or a background-dependent rotation?
4. does the exact radiation limit reduce to the expected conformal/odd metric grading?
5. does any physical zero-boundary scalar solution appear?

A positive answer would give the first genuinely constrained cosmological Layer-I overlap beyond TT. A failure requiring a third sheet-specific pair would refute the reduced one-phase-space cosmological completion.