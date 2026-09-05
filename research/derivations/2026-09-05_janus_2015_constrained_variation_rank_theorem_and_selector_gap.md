# Janus 2015 constrained-variation rank theorem and nonlinear selector gap

**Date:** 2026-09-05

## Executive result

A targeted audit of the primary 2015 paper

J.-P. Petit, G. D'Agostini, *Lagrangian derivation of the two coupled field equations in the Janus cosmological model*, Astrophys. Space Sci. **357**, 67 (2015), DOI 10.1007/s10509-015-2250-6

reveals a structural issue directly relevant to the current one-phase-space Born-Janus program.

The paper introduces, in inverse-metric variables, the bivariation condition

\[
\boxed{\delta g_+^{\mu\nu}=-\delta g_-^{\mu\nu}}
\tag{J15.14}
\]

and explicitly states that Eq. (14) will be considered the mathematical definition of Janus geometry.

It then writes the variation of a sum of two Einstein-Hilbert-plus-matter functionals and obtains an integral of the schematic form

\[
\delta S
=
\langle \mathcal E_+,\delta g_+\rangle
+
\langle \mathcal E_-,\delta g_-\rangle
=0,
\tag{1}
\]

where the displayed paper includes the appropriate volume-density factors and cross-source terms. The authors then state that this condition is *satisfied by* their two coupled field equations separately.

The key theorem is elementary but decisive:

\[
\boxed{
\delta g_-=DF\,\delta g_+
\quad\Longrightarrow\quad
\delta S_{|\mathcal C}
=
\langle \mathcal E_+ + DF^\dagger\mathcal E_-,\delta g_+\rangle .
}
\]

Therefore stationarity of an action restricted to a conjugacy submanifold gives only

\[
\boxed{\mathcal E_+ + DF^\dagger\mathcal E_-=0,}
\tag{2}
\]

not, in general,

\[
\mathcal E_+=0,
\qquad
\mathcal E_-=0.
\tag{3}
\]

For the 2015 condition (J15.14), in the inverse-metric chart `DF=-I`, hence the restricted variational equation is the appropriate density-weighted version of

\[
\boxed{\mathcal E_+-\mathcal E_-=0.}
\tag{4}
\]

The pair `(3)` is a sufficient condition for `(4)` but it is stronger and does not follow from the restricted variational principle unless an additional theorem proves that the two Euler expressions are functionally redundant on the conjugacy submanifold.

The 2015 paper itself uses the logically accurate phrase “Which is satisfied by the following system”, but this establishes sufficiency, not equivalence.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the constrained-variation theorem and its application to the displayed variational structure.

This is not a claim that the published Janus field equations have no solutions. It is a precise statement that the displayed constrained variation by itself does not derive both field equations as independent Euler-Lagrange equations.

---

## 1. Primary-source facts

The 2015 paper first introduces the bimetric scalar density consisting of two Ricci terms and two matter terms. It then says that the two metric variations need to be linked and writes

\[
\boxed{\delta g_+^{\mu\nu}=-\delta g_-^{\mu\nu}.}
\tag{5}
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The paper motivates this relation using the weak-field/external Schwarzschild pair and subsequently states:

> Eq. (14) is taken as the mathematical definition of Janus geometry.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

After inserting the variations of the Ricci and matter terms, the paper writes an integral stationarity equation, Eq. (22), containing one term multiplying `delta g_+` and one multiplying `delta g_-`. It then says that Eq. (22) is satisfied by the displayed pair of coupled field equations (23a,b).

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

---

## 2. General constrained-variation theorem

Let `Q_+` and `Q_-` be two configuration variables and let

\[
S[Q_+,Q_-]
\]

be differentiable. Write

\[
\delta S
=\langle E_+,\delta Q_+\rangle
+\langle E_-,\delta Q_-\rangle.
\tag{6}
\]

Suppose the physical configuration space is a submanifold

\[
\mathcal C=\{(Q_+,Q_-):Q_-=F[Q_+]\}.
\tag{7}
\]

Then tangent variations obey

\[
\boxed{\delta Q_-=DF\,\delta Q_+.}
\tag{8}
\]

Substitution into (6) gives

\[
\begin{aligned}
\delta S_{|\mathcal C}
&=\langle E_+,\delta Q_+\rangle
 +\langle E_-,DF\,\delta Q_+\rangle\\
&=\langle E_+ + DF^\dagger E_-,\delta Q_+\rangle.
\end{aligned}
\tag{9}
\]

Thus the Euler-Lagrange equation of the restricted action is

\[
\boxed{E_+ + DF^\dagger E_-=0.}
\tag{10}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

It does not imply `E_+=0=E_-` unless extra functional dependence/redundancy is proved.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is simply the chain rule on a constrained configuration manifold.

---

## 3. Application to Janus Eq. (14)

Use inverse metrics as the configuration coordinates,

\[
Q_+=g_+^{-1},
\qquad
Q_-=g_-^{-1}.
\]

The Janus bivariation condition is

\[
\boxed{\delta Q_-=-\delta Q_+.}
\tag{11}
\]

Therefore

\[
DF=-I
\]

on the displayed variational tangent.

The restricted Euler-Lagrange equation is consequently

\[
\boxed{E_+-E_-=0}
\tag{12}
\]

with the exact determinant/volume weights absorbed into the definitions of the Euler densities `E_sigma`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The two equations

\[
E_+=0,
\qquad E_-=0
\tag{13}
\]

are sufficient for (12), but the implication cannot be reversed in general.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 4. Rank interpretation

Before the constraint, the pair `(Q_+,Q_-)` has two metric variation directions per spacetime tensor component.

After imposing

\[
\delta Q_-=-\delta Q_+,
\]

there is only one independent metric variation direction per component.

Therefore a restricted variational principle can produce only one independent metric Euler equation per component.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Twenty displayed component equations can still be mutually compatible if ten of them are consequences of the other ten plus identities/constraints, but that redundancy must be separately demonstrated; it is not a consequence of the restricted variation itself.

Status: `PROVED_HERE` logical requirement.

On special reduced/linear symmetric solutions, such redundancy may indeed occur. This does not establish it off shell in the full nonlinear theory.

Status: `CONJECTURE` as to where redundancy occurs; no universal claim.

---

## 5. Lagrange-multiplier check

Could one recover two independent equations by imposing conjugacy with a multiplier?

Take

\[
S_{ext}[Q_+,Q_-,\Lambda]
=S[Q_+,Q_-]
+\langle\Lambda,Q_- -F[Q_+]\rangle.
\tag{14}
\]

Independent variation gives

\[
E_+-(DF)^\dagger\Lambda=0,
\]

\[
E_-+\Lambda=0,
\]

\[
Q_--F[Q_+]=0.
\]

Eliminating `Lambda` yields

\[
\boxed{E_+ + (DF)^\dagger E_-=0,}
\]

exactly the restricted equation (10).

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus an ordinary holonomic multiplier does not turn one constrained gravitational variation into two independent Euler equations.

---

## 6. Direct connection with the one-phase-space Born-Janus architecture

The current project assumes one fundamental gravitational state `z` and two readouts

\[
g_+[z],\qquad g_-[z].
\]

For any parent action

\[
S[z,\psi_+,\psi_-]
=S_G[z]
+S_m^+[g_+[z],\psi_+]
+S_m^-[g_-[z],\psi_-],
\]

the metric-source part of the `z` equation is necessarily

\[
\boxed{
(Dg_+)^\dagger T_+
+(Dg_-)^\dagger T_-.
}
\tag{15}
\]

Status: prior `PROVED_HERE`, now seen as the direct generalization of (9).

Thus the chain-rule cross-source structure is not an arbitrary completion device. It is precisely what an honest constrained/conjugate variational principle requires.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Conversely, if `g_+` and `g_-` are independently varied so that one obtains two independent Einstein equations directly, the gravitational configuration space has two independent metric directions before any further constraint reduction.

Status: `PROVED_HERE` at configuration-space level.

This is the central fork:

\[
\boxed{
\begin{array}{ll}
\text{independent metric variations} &\Rightarrow \text{two gravitational metric directions};\\
\text{conjugate/one-state variations} &\Rightarrow \text{one projected chain-rule equation}.
\end{array}}
\tag{16}
\]

Any theory claiming both one gravitational state and two independently derived metric Euler equations must exhibit an additional gauge/constraint redundancy proving that the second equation is not independent.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 7. What Eq. (14) selects nonlinearly if read strongly

There is a second, independent consequence relevant to the current scalar-stability result.

The paper writes Eq. (14) in inverse-metric variables:

\[
\delta g_+^{-1}=-\delta g_-^{-1}.
\tag{17}
\]

If this is interpreted strongly as an exact differential condition on a connected local configuration submanifold, then it integrates componentwise to

\[
\boxed{g_+^{-1}+g_-^{-1}=2\bar g^{-1}}
\tag{18}
\]

for a suitable constant midpoint inverse metric `bar g^{-1}` on that connected patch.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

conditional on the strong/global differential interpretation of Eq. (14).

Use the normalized sheet-symmetric expansion

\[
g_+=\bar g\left(I+X+\mu X^2+O(X^3)\right),
\]

\[
g_-=\bar g\left(I-X+\mu X^2+O(X^3)\right).
\tag{19}
\]

The inverses are

\[
g_+^{-1}
=\left(I-X+(1-\mu)X^2+O(X^3)\right)\bar g^{-1},
\]

\[
g_-^{-1}
=\left(I+X+(1-\mu)X^2+O(X^3)\right)\bar g^{-1}.
\tag{20}
\]

Therefore (18) requires

\[
2(1-\mu)X^2=0
\]

for generic `X`, hence

\[
\boxed{\mu=1.}
\tag{21}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the strong interpretation.

If Eq. (14) is intended only as a first-order tangent relation at selected joint solutions, then it fixes only the odd first jet and **does not** select `mu`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus there is a robust dichotomy:

- strong interpretation: `mu=1`;
- weak/tangent interpretation: `mu` remains undetermined.

Neither case selects the tested healthy region `mu>3/2`.

---

## 8. Scalar stability consequence of the strong 2015 selector

The previously derived primitive-radiation coefficients for the common-Hessian family are

\[
K_{\mu,-}=6B\frac{4\mu-1}{4\mu-5},
\]

\[
U_{\mu,-}=2B\Lambda\frac{2\mu+1}{2\mu-3},
\qquad B>0,\ \Lambda>1.
\tag{22}
\]

Status: prior `PROVED_HERE` in the tested scalar family.

For the strong 2015 value

\[
\mu=1,
\]

one obtains

\[
\boxed{K_{1,-}=-18B<0,}
\]

\[
\boxed{U_{1,-}=-6B\Lambda<0.}
\tag{23}
\]

The radiation matter mode therefore has the wrong kinetic sign relative to the healthy radiation sector in this benchmark.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

for the strong inverse-affine Eq. (14) representative as a healthy primitive-radiation completion in the tested one-phase-space family.

This does **not** refute the historical reduced Janus cosmological solutions. It refutes using the strong Eq. (14) bivariation as the nonlinear one-state readout selector in the tested perturbative completion.

---

## 9. Comparison with Hossenfelder's fixed-`a` prescription

Hossenfelder 2008 defines a tensorial map `a` relating the two metric descriptions and explicitly states that `a` is a convenience rather than a dynamical field. During the variation she imposes

\[
\boxed{\delta a=0}
\]

and derives a variation law of inverse-soldering type

\[
\boxed{
\delta h_{\kappa\lambda}
=-[a^{-1}]^\mu{}_\kappa [a^{-1}]^\nu{}_\lambda\,
\delta g_{\mu\nu}.
}
\tag{24}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM/SOURCE\_PRIMARY}}
\]

for Hossenfelder's published construction; it is not `SOURCE_JANUS` by itself.

On the common-background normalized one-state branch, a fixed soldering gives strict generalized reciprocity

\[
g_-=s^Tg_+^{-1}s
\]

with state-independent `s`. In the sheet-symmetric expansion (19), this forces

\[
\boxed{\mu=\frac12.}
\]

Status: prior `PROVED_HERE`.

But the primitive-radiation kinetic coefficient is then

\[
\boxed{K_{1/2,-}=-2B<0.}
\]

Status: prior `REFUTED` for the healthy scalar completion target.

Later Janus writings explicitly emphasize the kinship between the Hossenfelder fixed-`a` variation and their own bivariation construction. This historical relation is `SOURCE_JANUS`, but it does not repair the scalar selector problem.

---

## 10. Three natural midpoint selectors all fail the primitive radiation test

The scalar calculation now gives a useful compact comparison.

### Metric-component affine midpoint

\[
g_++g_-=2\bar g
\quad\Rightarrow\quad
\mu=0.
\]

Then

\[
K_{0,-}=\frac65B>0,
\qquad
U_{0,-}=-\frac23B\Lambda<0.
\]

Status: `REFUTED` by tachyonic/negative-potential primitive radiation behavior.

### Strict reciprocal / exponential midpoint

\[
g_-=\bar g g_+^{-1}\bar g
\quad\Rightarrow\quad
\mu=\frac12.
\]

Then

\[
K_{1/2,-}=-2B<0.
\]

Status: `REFUTED` by kinetic sign.

### Janus-2015 inverse-component affine midpoint

\[
g_+^{-1}+g_-^{-1}=2\bar g^{-1}
\quad\Rightarrow\quad
\mu=1.
\]

Then

\[
K_{1,-}=-18B<0.
\]

Status: `REFUTED` by kinetic sign.

The tested healthy region begins only at

\[
\boxed{\mu>\frac32.}
\]

Status: prior `PROVED_HERE`.

Thus the standard affine/logarithmic/inverse-affine midpoint structures do not land in the healthy region.

---

## 11. Born geometry does not supply the missing coefficient automatically

The mathematical Born-geometry theorem of Freidel, Rudolph and Svoboda states that a Born structure

\[
(\eta,\omega,\mathcal H)
\]

admits a unique generalized-torsionless connection preserving all three structures.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Crucially, the generalized metric `mathcal H` is part of the **input Born structure**. The uniqueness theorem fixes the connection **given** `(eta,omega,H)`; it does not select `H` itself.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

as a direct logical consequence of the theorem's hypotheses.

Therefore if the parameter `mu` labels inequivalent embeddings/readouts inside `mathcal H`, the unique Born connection does not by itself fix `mu`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

If instead one imposes the strongest fixed-pairing Born compatibility in the simple block ansatz, one recovers strict inverse-soldering and hence `mu=1/2`, already excluded by the radiation benchmark.

Status: prior `PROVED_HERE` + `REFUTED` for the healthy completion target.

Allowing the soldering/pairing to be reconstructed even in `X` restores the healthy `mu>3/2` family, but then Born compatibility is satisfied for a continuum of `mu` values and loses selector power.

Status: prior `PROVED_HERE`.

---

## 12. Souriau/JSG and complex-space source audit

The Janus Symplectic Group papers determine the action of discrete connected components on the momentum/torsor data. In particular, the current project retains the nontrivial grading in which energy-momentum is odd under the relevant PT operation while Lorentz/angular-momentum data are even.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

No equation in the audited JSG construction specifies the second functional derivative of a curved spacetime metric readout

\[
D^2g_\pm[z].
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited source scope.

Likewise the Petit/Debergh complex-spacetime papers construct complexified Minkowski/Poincare algebra, transformations and Casimirs, but the audited construction does not supply a nonlinear curved two-readout Hessian selecting `mu`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited source scope.

This does **not** refute complex geometry as a possible completion principle. It says only that the published complex kinematics audited here does not contain the missing selector.

---

## 13. Precise current conclusion

The source audit gives a stronger result than “no selector found”.

There are two cases.

### Case A — use the published 2015 bivariation strongly

Then the inverse-metric differential condition selects

\[
\boxed{\mu=1,}
\]

which fails the tested primitive-radiation scalar kinetic criterion.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

as the healthy nonlinear one-state completion representative.

### Case B — weaken the published relation to a first-jet/on-shell condition

Then it is compatible with the required linear Janus sign, but leaves the normal second jet free.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The nonlocal off-shell ambiguity theorem then applies and `mu` remains completion data.

Thus:

\[
\boxed{
\text{the audited Janus/Souriau/Born principles do not select a healthy }\mu>3/2.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

within the explicitly audited principles and tested scalar family.

---

## 14. What is potentially most useful to Jean-Pierre Petit

The most direct mathematical issue is no longer merely the scalar value `mu`.

It is the variational fork exposed by the 2015 paper itself:

\[
\boxed{
\text{conjugate metrics / one gravitational state}
\Longrightarrow
\text{projected chain-rule Euler equation, not two independent Einstein equations.}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

To retain the two displayed Janus equations as fundamental while also claiming one gravitational physical phase space, one must provide an additional structure proving that the two equations are functionally dependent/redundant after constraints.

Status: required condition `PROVED_HERE`; existence `OPEN`.

A mathematically clean future completion therefore has three possible routes:

1. **One-state route:** accept one parent Euler equation generated by the chain rule, with two metric readouts. Re-derive the historical Janus reduced equations as consequences on symmetry-reduced solution sectors.
2. **Two-metric route:** vary the metrics independently and accept that a complete constraint/ghost/DOF analysis must eliminate the unwanted relative spin-2 mode by an explicit mechanism.
3. **Redundancy route:** keep the displayed pair but construct an additional gauge/constraint identity showing that one metric equation follows from the other plus conjugacy, Bianchi and matter equations.

Status: research alternatives.

The current project favors route 1 because it is the only route that has so far passed the no-second-graviton requirement on reduced patches.

Status: research decision / `CONJECTURE` as full completion.

---

## 15. Next falsifier

Do **not** invent another arbitrary nonlinear metric relation.

The next decisive calculation is now:

\[
\boxed{
\text{Can the published Janus pair become functionally redundant on a one-state conjugacy manifold?}
}
\]

Test this at the lowest nontrivial nonlinear order.

Take

\[
g_\pm=\bar g\exp(\pm X+\nu X^2),
\]

or, separately, the strong published `mu=1` inverse-affine relation, and compute whether

\[
\mathcal E_-[g_-,T_+,T_-]
\]

is implied by

\[
\mathcal E_+[g_+,T_+,T_-]=0
\]

plus conjugacy, Bianchi identities and the two independent matter equations.

If not, then the historical two-equation system and the one-graviton conjugate-metric interpretation cannot both be retained nonlinearly without additional gauge/constraint structure.

That would be a precise completion no-go directly anchored in the published 2015 variational formulation.