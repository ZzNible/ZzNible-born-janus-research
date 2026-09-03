# Full two-sector scalar reduction: difference/sum blocks and dust Dollard modifier

**Date:** 2026-09-04

## Executive result

The previous scalar-transition note correctly identified that a single dust+radiation mixture contains two physical scalar matter pairs (adiabatic/entropy). But it must **not** be read as the full Born-Janus scalar phase space, because the project requires two independent matter sectors.

For two independent identical dust+radiation sectors, scalar GR constraints remove the nondynamical scalar metric variables but do not identify the two matter sectors. Therefore the full reduced scalar matter phase space has **four canonical pairs per mode**, i.e. dimension eight.

On a neutral symmetric background, the quadratic one-parent Born-Janus action diagonalizes exactly into:

\[
\boxed{\text{difference block }D\text{ coupled to scalar gravity}}
\]

and

\[
\boxed{\text{sum block }S\text{ decoupled from scalar gravity at quadratic order}.}
\]

This is the cosmological scalar analogue of the previously derived neutral-pair hard Hessian result.

A second new result concerns dust asymptotics. In the gravitationally active difference block, the dust velocity momentum has a secular conformal-time term proportional to `eta`. The naive free Moller coordinate for the decaying dust mode therefore does not converge. A triangular **Dollard-like symplectic shear** removes the secular term without adding any canonical pair.

Thus the corrected scalar target is not one `4x4` deck identifying plus and minus matter. It is an `8x8` reduced system with independent matter sectors, which block-diagonalizes to two `4x4` systems on the symmetric neutral benchmark.

---

## 1. Scope and correction

The project assumptions retain:

- one gravitational phase space;
- two independent matter sectors `+` and `-`;
- linear physical metric tangents `delta g_-=-delta g_+` on the physical odd block;
- no identification of `psi_+` with `psi_-`.

Status: prior `PROVED_HERE` / architecture assumption.

A single dust+radiation perfect-fluid sector contains two independent scalar matter pairs after scalar gravity constraints are solved.

Status: `KNOWN_THEOREM` for a generic two-fluid scalar system.

Therefore two independent such sectors contain four matter pairs.

Hence:

\[
\boxed{\dim \mathcal P^{red}_{scalar}=8}
\]

per generic Fourier/harmonic mode in the full two-sector dust+radiation benchmark.

Status: `PROVED_HERE` by DOF counting.

Consequently:

\[
\boxed{\texttt{REFUTED: the full two-sector Born-Janus dust+radiation scalar fibre is four-dimensional.}}
\]

The previous `4x4` discussion remains valid only as a **single signed-sheet / single two-fluid benchmark**, not as the complete two-sector phase space.

---

## 2. Generic quadratic one-parent neutral-pair structure

Let `h` denote the physical scalar gravitational perturbation block after gauge variables have been separated but before the nondynamical scalar constraints are eliminated.

Let `xi_+` and `xi_-` denote the scalar matter perturbation collections of two identical matter sectors. For dust+radiation, each `xi_sigma` contains two physical scalar matter pairs after internal fluid constraints are reduced.

Around a common neutral background with identical matter configurations in the two sectors, the quadratic action has the general form

\[
\boxed{
S^{(2)}
=\frac12\langle h,Dh\rangle
+\frac12\langle h,(U_++U_-)h\rangle
+\langle h,V_+\xi_+-V_-\xi_-\rangle
+\frac12\langle\xi_+,L_+\xi_+\rangle
+\frac12\langle\xi_-,L_-\xi_-\rangle.
}
\]

The signs follow from the odd physical metric readout:

\[
\delta g_+=+h,
\qquad
\delta g_-=-h.
\]

The metric Hessian terms add because the second variation is even under this sign, while the linear matter-gravity vertices subtract.

Status: `PROVED_HERE` by direct second variation of

\[
S_G+S_m^+[g_+]+S_m^-[g_-].
\]

For identical neutral backgrounds,

\[
U_+=U_-=U,
\qquad
V_+=V_-=V,
\qquad
L_+=L_-=L.
\]

Then

\[
\boxed{
S^{(2)}
=\frac12\langle h,(D+2U)h\rangle
+\langle h,V(\xi_+-\xi_-)\rangle
+\frac12\langle\xi_+,L\xi_+\rangle
+\frac12\langle\xi_-,L\xi_-\rangle.
}
\]

Status: `PROVED_HERE`.

---

## 3. Exact difference/sum diagonalization

Define normalized combinations

\[
\boxed{
\xi_D=\frac{\xi_+-\xi_-}{\sqrt2},
\qquad
\xi_S=\frac{\xi_++\xi_-}{\sqrt2}.
}
\]

Then

\[
\boxed{
S^{(2)}
=\frac12\langle h,(D+2U)h\rangle
+\sqrt2\langle h,V\xi_D\rangle
+\frac12\langle\xi_D,L\xi_D\rangle
+\frac12\langle\xi_S,L\xi_S\rangle.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore the sum block is exactly absent from the scalar gravitational source at quadratic order:

\[
\boxed{\xi_S\text{ is gravitationally neutral at this order}.}
\]

Status: `PROVED_HERE` on the identical neutral background.

The difference block is the unique matter combination coupled to the scalar gravitational constraint.

Status: `PROVED_HERE`.

This is the scalar cosmological version of the general rule

\[
\boxed{
\text{background/source response: difference},
\qquad
\text{gravitational Hessian correction: background sum}.
}
\]

Status: `PROVED_HERE`.

---

## 4. Eliminate the scalar gravitational constraint

Assume the scalar gravitational block `D+2U` is invertible on the chosen gauge-fixed hard/subcurvature patch after zero/gauge modes are removed.

Then

\[
\boxed{
h_*=-\sqrt2(D+2U)^{-1}V\xi_D.}
\]

Substitution gives

\[
\boxed{
S^{(2)}_{red}
=\frac12\langle\xi_S,L\xi_S\rangle
+\frac12\left\langle\xi_D,
\left[L-2V^\dagger(D+2U)^{-1}V\right]\xi_D
\right\rangle.
}
\]

Status: `PROVED_HERE` by Schur complement.

No scalar gravitational canonical pair appears after reduction.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

For dust+radiation:

- `xi_D` carries two matter pairs;
- `xi_S` carries two matter pairs.

Hence the full reduced phase space contains four matter pairs and zero extra scalar graviton pairs.

Status: `PROVED_HERE`.

---

## 5. Relation to the earlier single-sector entropy result

Within either one of the `D` or `S` blocks, dust and radiation have different sound speeds. Therefore each block itself generically requires two scalar matter pairs; an adiabatic/entropy basis may be used inside that block.

Status: `KNOWN_THEOREM`.

Thus there are two independent binary decompositions:

\[
\boxed{\text{sheet sum/difference }(S,D)}
\]

and

\[
\boxed{\text{species adiabatic/entropy }(A,E).}
\]

They must not be conflated.

Status: `PROVED_HERE` as a bookkeeping distinction.

---

## 6. Concrete Newtonian-gauge hard benchmark

Use a common open Milne background for an exactly neutral pair of identical dust+radiation backgrounds. This is a benchmark of the one-parent linear source-difference structure, not a claim that every historical Janus cosmology is neutral.

For each sheet, neglect anisotropic stress and use the standard conformal-Newtonian perfect-fluid equations (Ma-Bertschinger conventions up to harmless sign conventions for the potential):

\[
\delta_m'=-\theta_m+3\Phi',
\]

\[
\theta_m'+\mathcal H\theta_m=k^2\Phi,
\]

\[
\delta_r'=-\frac43\theta_r+4\Phi',
\]

\[
\theta_r'=k^2\left(\frac14\delta_r+\Phi\right).
\]

Status: `KNOWN_THEOREM`.

Primary reference: Ma & Bertschinger, Astrophys. J. 455 (1995) 7, arXiv:astro-ph/9506072. Multi-fluid gauge-invariant structure: Kodama & Sasaki, Prog. Theor. Phys. Suppl. 78 (1984) 1.

Because the physical metric perturbation is odd, the minus equations contain the opposite potential sign. Define unnormalized sheet combinations

\[
\delta_i^D=\delta_i^+-\delta_i^-,
\qquad
\delta_i^S=\delta_i^++\delta_i^-,
\]

and similarly for `theta_i`.

Then the metric terms cancel from the `S` equations and double in the `D` equations.

For dust:

\[
\boxed{
(\delta_m^S)'=-\theta_m^S,
\qquad
(\theta_m^S)'+\mathcal H\theta_m^S=0,
}
\]

while

\[
\boxed{
(\delta_m^D)'=-\theta_m^D+6\Phi',
\qquad
(\theta_m^D)'+\mathcal H\theta_m^D=2k^2\Phi.
}
\]

For radiation:

\[
\boxed{
(\delta_r^S)'=-\frac43\theta_r^S,
\qquad
(\theta_r^S)'=\frac{k^2}{4}\delta_r^S,
}
\]

while

\[
\boxed{
(\delta_r^D)'=-\frac43\theta_r^D+8\Phi',
\qquad
(\theta_r^D)'=\frac{k^2}{4}\delta_r^D+2k^2\Phi.
}
\]

Status: `PROVED_HERE` by addition/subtraction of the standard fluid equations.

Thus the full `8x8` system block-diagonalizes into a free `4x4 S` block plus a gravitationally active `4x4 D` block on the neutral symmetric benchmark.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 7. Scalar constraint in the active block

For a subcurvature harmonic, write the gauge-invariant scalar constraint schematically as

\[
\boxed{
\mathcal K_k\Phi
=-4\pi G a^2\left[
\bar\rho_m\delta_m^D+
\bar\rho_r\delta_r^D
+\text{velocity terms}
\right]
+\text{metric-Hessian terms}.
}
\]

Here `mathcal K_k>0` is the open-space Poisson eigenvalue; in the hard limit `k^2/mathcal K_k -> 1`.

Status: `KNOWN_THEOREM` for the standard constraint structure; the sheet-difference source is `PROVED_HERE` from the odd readout.

On the neutral Milne background, each sector obeys

\[
\bar\rho_m\propto a^{-3},
\qquad
\bar\rho_r\propto a^{-4}.
\]

Parameterize one-sector background densities by

\[
\frac{8\pi G}{3}a^2\bar\rho_m=\frac{A}{a},
\qquad
\frac{8\pi G}{3}a^2\bar\rho_r=\frac{B}{a^2}.
\]

Then, for bounded hard asymptotic matter amplitudes,

\[
\boxed{
k^2\Phi
=-\frac{3A}{2a}\chi_k\,\delta_m^D
+O(a^{-2}\,\mathrm{poly}(\eta)),
}
\]

where

\[
\boxed{\chi_k:=\frac{k^2}{\mathcal K_k}.}
\]

Status: `PROVED_HERE` at leading late-time subcurvature order; the overall potential sign follows the stated Newtonian convention.

The radiation density and velocity pieces are one inverse power of `a` shorter-range than the leading dust density piece.

Status: `PROVED_HERE`.

---

## 8. Dust active-mode secular asymptotic

On exact Milne,

\[
\mathcal H=1,
\qquad a=a_0e^\eta.
\]

Define

\[
\boxed{p_m^D:=a\theta_m^D.}
\]

From the active dust Euler equation,

\[
(p_m^D)'=2ak^2\Phi.
\]

Using the leading constraint gives

\[
\boxed{
(p_m^D)'
=-3A\chi_k\,\delta_m^D
+O(a^{-1}\,\mathrm{poly}(\eta)).
}
\]

Status: `PROVED_HERE`.

The continuity equation and the decay of `Phi` imply

\[
\boxed{\delta_m^D(\eta)\to D_m}
\]

for a finite asymptotic constant `D_m` on the regular hard patch.

Status: `PROVED_HERE` by integrability of `eta e^{-eta}` tails.

Therefore

\[
\boxed{
p_m^D
=-3A\chi_k D_m\,\eta+P_m+o(1).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The gravitationally active dust scalar therefore has a secular asymptotic momentum even though its physical velocity

\[
\theta_m^D=p_m^D/a
\]

still tends to zero as `eta e^{-eta}`.

---

## 9. Naive scalar Moller coordinate fails for the second dust datum

A naive future free coordinate would use

\[
\lim_{\eta\to\infty}a\theta_m^D.
\]

But Section 8 gives

\[
\boxed{a\theta_m^D\sim-3A\chi_kD_m\eta.}
\]

Hence this limit does not exist when `A D_m != 0`.

Therefore:

\[
\boxed{
\texttt{REFUTED: the unmodified Milne scalar Moller map captures the full active dust canonical pair.}
}
\]

This is the perturbative scalar analogue of the long-range dust/Dollard phenomenon previously found in the homogeneous background phase.

---

## 10. Modified dust boundary momentum

Define

\[
\boxed{
\widetilde p_m^D(\eta)
:=a\theta_m^D
+3A\chi_k\,\eta\,\delta_m^D.
}
\]

Then

\[
\begin{aligned}
(\widetilde p_m^D)'
&=(p_m^D)'
+3A\chi_k\delta_m^D
+3A\chi_k\eta(\delta_m^D)'\\
&=O(a^{-1}\,\mathrm{poly}(\eta)).
\end{aligned}
\]

The remainder is integrable because `a^{-1}=O(e^{-eta})`.

Therefore

\[
\boxed{
P_m^D
:=\lim_{\eta\to\infty}\widetilde p_m^D(\eta)
}
\]

exists on the hard regular patch.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the two active dust asymptotic data are

\[
\boxed{(D_m,P_m^D).}
\]

No third datum is required.

Status: `PROVED_HERE`.

---

## 11. The Dollard modifier is symplectic, not a new DOF

On any local Darboux normalization of the active dust asymptotic pair `(Q_m,P_m)` with `Q_m` proportional to `D_m`, the modifier has the triangular form

\[
\boxed{
Q_m\mapsto Q_m,
\qquad
P_m\mapsto P_m+c_k\eta Q_m,
}
\]

with

\[
\boxed{c_k=3A\chi_k}
\]

up to the harmless normalization of the canonical pair.

Then

\[
d(P_m+c_k\eta Q_m)\wedge dQ_m
=dP_m\wedge dQ_m.
\]

Therefore the long-range modifier is symplectic.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Equivalently it is generated by the time-dependent quadratic boundary generator

\[
\boxed{F_D=\frac12c_k\eta Q_m^2.}
\]

Status: `KNOWN_THEOREM` / direct canonical check.

Hence the secular dust correction adds **zero** canonical pairs.

---

## 12. Radiation and neutral blocks

The active radiation pair has a nonzero acoustic frequency on hard subcurvature modes. Its gravitational forcing from dust is `O(e^{-eta})` and therefore nonresonant/integrable against the oscillatory free evolution.

Status: `PROVED_HERE` at the leading asymptotic level.

The neutral `S` block contains no metric potential at quadratic order. On exact Milne:

- dust `S` has the ordinary free two-constant solution;
- radiation `S` has the ordinary acoustic oscillator.

Status: `PROVED_HERE`.

Thus only the **active dust difference pair** requires the Dollard-like scalar modifier.

Status: `PROVED_HERE`.

---

## 13. Corrected future reduced scattering structure

After applying the symplectic dust modifier, the active `D` block has only integrable late-time interactions on the hard/subcurvature patch. The neutral `S` block is already free in the exact neutral Milne benchmark.

Therefore a future reduced wave map can be defined on the full four-pair scalar matter phase space under the usual regularity/no-threshold assumptions.

Status: `PROVED_HERE` conditional on standard linear asymptotic-integration hypotheses.

Because the finite-time reduced evolution and the dust modifier are symplectic, the resulting reduced wave map is symplectic.

Status: `PROVED_HERE` conditional on the quadratic variational reduction.

A free anti-symplectic grading can then be composed with the two sectoral wave maps to produce a reduced sheet relation **without identifying the independent matter data**.

Status: `CONJECTURE` for the physical grading; algebraic anti-symplectic composition is `PROVED_HERE`.

---

## 14. Crucial distinction: metric deck versus matter-sector identification

The fundamental Born-Janus architecture requires independent matter sectors. Therefore one must distinguish:

\[
\boxed{\text{gravitational metric reconstruction/deck}}
\]

from

\[
\boxed{\text{a map identifying }\xi_+\text{ with }\xi_-.}
\]

The latter is **not** required and would violate sector independence if imposed as a constraint.

Status: `PROVED_HERE` from the architecture.

The `D/S` transformation above is only a change of coordinates on the **simultaneous two-sector matter phase space**. It does not identify either sector with the other.

Status: `PROVED_HERE`.

Thus the proper scalar Layer-I question is:

> Given four independent matter pairs, can one unique gravitational scalar reconstruction be solved from their difference-active block while leaving the sum block independent?

This is the correct replacement for the earlier question asking for one `4x4` sheet-to-sheet matter deck.

---

## 15. Relation to the neutral-pair hard result

The previously derived hard Hessian for identical neutral matter backgrounds was

\[
\boxed{P_{neutral}=D+2U-2B(C,\cdot)}
\]

schematically, with background difference zero and propagation correction controlled by the background sum.

The scalar quadratic action here has precisely the same algebraic pattern:

\[
\boxed{
D+2U
}
\]

for the gravitational scalar operator and only `xi_D` in the linear matter-gravity vertex.

Status: `PROVED_HERE`.

This is a nontrivial consistency bridge between the earlier hard neutral-pair calculation and constrained cosmological scalar perturbations.

---

## 16. What this does not prove

This pass does not establish:

- the historical nonlinear Janus source factors;
- a local HDA lift;
- a global scalar deck through a big-bang/turning-point singularity;
- a unique physical parity assignment for all four matter pairs;
- nonlinear scalar stability;
- full photon/neutrino Boltzmann hierarchies.

The perfect-radiation fluid approximation has zero anisotropic stress and is only a controlled benchmark.

---

## 17. New frontier

The next decisive scalar calculation is now well posed.

Work directly with the gravitationally active `D` block for dust+radiation and:

1. write the exact reduced `4x4` Jacobi/Hamiltonian system after eliminating lapse/shift;
2. include the `D+2U` neutral-background gravitational Hessian rather than the naive vacuum Poisson operator;
3. implement the symplectic dust Dollard shear;
4. test for threshold/zero-boundary modes and differentiability of the reduced wave map;
5. then add back the exactly independent `S` block.

If the active `D` block requires an additional scalar boundary datum beyond its two dust/radiation matter pairs, Layer I fails.

If not, the scalar sector remains compatible with one graviton plus independent matter sectors, with the only new structure being a long-range but symplectic dust boundary modifier.