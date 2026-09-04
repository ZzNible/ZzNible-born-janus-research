# Moment-map reduction and a Z2-graded history groupoid for Born-Janus

**Date:** 2026-09-04

## Executive result

The previous passes established three facts:

1. the JSG/BMS charge block is naturally **symplectic** under the published grading `P^mu` odd / Lorentz even;
2. the tested hard radiative fibre is **anti-symplectic** under the sheet map;
3. Bondi flux balance is compatible with the grading only when the sheet correspondence reverses null-time orientation.

This note formalizes the minimal mathematical object that can accommodate all three.

Let a Hamiltonian symmetry group `G` act on an extended asymptotic phase space

\[
(\mathcal P_{ext},\Omega_{ext})
\]

with equivariant moment map

\[
\boxed{\mu:\mathcal P_{ext}\to\mathfrak g^*.}
\]

For a regular charge value `b in g*`, define the fixed-charge reduced space

\[
\boxed{\mathcal P_b:=\mu^{-1}(b)/G_b}
\]

with reduced form `Omega_b`.

The central theorem is:

> if a sheet map on the level sets maps `G_b`-orbits to `G_{j_Bb}`-orbits and is anti-presymplectic on the level-set directions, then it descends uniquely to an anti-symplectic map
>
> \[
> \boxed{J_b:(\mathcal P_b,\Omega_b)\to(\mathcal P_{j_Bb},\Omega_{j_Bb}).}
> \]

Thus the hard Born-Janus map can be anti-symplectic **after charge reduction**, even though the charge block itself transforms symplectically.

A second theorem explains why one should not demand a single global anti-symplectic equivariant lift on `P_ext`. If a global anti-symplectic map `Jhat` intertwines the `G` action through a Lie-algebra automorphism `alpha`, then its moment map must transform as

\[
\boxed{\mu\circ\widehat J=-(\alpha^{-1})^*\mu}
\]

up to the usual additive central constant.

For the Poincare/JSG charge parity

\[
P\mapsto-P,\qquad J\mapsto+J,
\]

this would require the generator automorphism

\[
P\mapsto+P,\qquad J\mapsto-J,
\]

which is **not** a Lie-algebra automorphism because

\[
[J,J]\sim J.
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: a global anti-symplectic Poincare-equivariant lift on the unreduced charge phase space realizes the JSG parities under the standard same-algebra assumptions.}
}
\]

By contrast, a global **symplectic** charge-block action requires

\[
P\mapsto-P,\qquad J\mapsto+J
\]

on generators, which is compatible with the Poincare brackets. This recovers the previous corner-sign theorem from moment-map geometry.

Finally, the Bondi balance law defines a charge-flux cocycle on histories. If a history `gamma` runs from charge `b_1` to `b_2`, define

\[
\boxed{F(\gamma):=b_1-b_2.}
\]

For the orientation-reversing Janus history arrow

\[
J\gamma:j_Bb_2\to j_Bb_1,
\]

one necessarily has

\[
\boxed{F(J\gamma)=-j_BF(\gamma).}
\]

This law is compatible with composition and exactly reproduces the local flux-parity theorem derived previously.

The natural object is therefore not a standard symplectic groupoid in the Weinstein sense, which has a symplectic form on the arrow manifold. What is presently justified is a more modest but precise structure:

\[
\boxed{
\text{a }\mathbb Z_2\text{-graded groupoid/category of symplectic and anti-symplectic maps between charge-reduced fibres.}
}
\]

Degree-0 arrows are within-sheet symplectic evolutions/transfers; degree-1 arrows are sheet-changing anti-symplectic maps. Their signs multiply under composition.

This gives the first mathematically explicit form of the current Born-Janus global architecture, while keeping the existence of a full BMS extended moment map and global smooth reduction as `CONJECTURE/OPEN`.

---

## 1. Moment-map setup

Let `G` be a finite- or infinite-dimensional symmetry group acting Hamiltonianly on a symplectic manifold

\[
\boxed{(\mathcal P_{ext},\Omega_{ext}).}
\]

Assume an equivariant moment map

\[
\boxed{\mu:\mathcal P_{ext}\to\mathfrak g^*.}
\]

For `xi in g`, write

\[
\boxed{\mu_\xi:=\langle\mu,\xi\rangle.}
\]

The infinitesimal Hamiltonian action satisfies

\[
\boxed{\iota_{X_\xi}\Omega_{ext}=d\mu_\xi.}
\]

Status: `KNOWN_THEOREM` / Hamiltonian group action.

Primary classical reference for reduction:

- J. Marsden and A. Weinstein, *Reduction of symplectic manifolds with symmetry*, Reports on Mathematical Physics 5 (1974) 121-130.

The relation to charges/coadjoint geometry is also standard in Souriau's symplectic formulation.

Status: `KNOWN_THEOREM`.

For full radiative BMS/Wald-Zoupas gravity, existence of a single global smooth Hamiltonian extended phase space satisfying all these hypotheses requires boundary improvement/extension and is not assumed proved here.

Status:

\[
\boxed{\texttt{CONJECTURE / OPEN}}
\]

for the full nonlinear BMS application.

---

## 2. Fixed-charge reduction

Let

\[
\boxed{b\in\mathfrak g^*}
\]

be a regular moment-map value and let `G_b` be its coadjoint stabilizer.

Under the standard free/proper regularity hypotheses, define

\[
\boxed{\mathcal P_b:=\mu^{-1}(b)/G_b.}
\]

Let

\[
i_b:\mu^{-1}(b)\hookrightarrow\mathcal P_{ext}
\]

and

\[
\pi_b:\mu^{-1}(b)\to\mathcal P_b.
\]

The reduced symplectic form is defined by

\[
\boxed{\pi_b^*\Omega_b=i_b^*\Omega_{ext}.}
\]

Status: `KNOWN_THEOREM` / Marsden-Weinstein reduction.

If stabilizer type changes, the quotient is generally stratified rather than one smooth manifold.

Status: `KNOWN_THEOREM`.

This matches the project's independent conclusion that the global Born-Janus object should be treated stratum by stratum.

Status: architectural application `PROVED_HERE`.

---

## 3. Anti-symplectic reduction-descent theorem

Let

\[
\boxed{j_B:\mathcal B\to\mathcal B}
\]

be an involution on a regular subset `B subset g*`, with

\[
\boxed{j_B^2=I.}
\]

For the JSG Poincare benchmark,

\[
\boxed{j_B(P,J)=(-P,+J).}
\]

Status: `SOURCE_JANUS` for the Poincare grading.

Assume a map on level sets

\[
\boxed{\widehat J_b:\mu^{-1}(b)\to\mu^{-1}(j_Bb)}
\]

satisfies:

1. it maps each `G_b` orbit into a `G_{j_Bb}` orbit;
2. on tangent vectors to the level set,

\[
\boxed{\widehat J_b^*i_{j_Bb}^*\Omega_{ext}=-i_b^*\Omega_{ext}.}
\]

Then `Jhat_b` descends to a unique map

\[
\boxed{J_b:\mathcal P_b\to\mathcal P_{j_Bb}}
\]

satisfying

\[
\boxed{\pi_{j_Bb}\circ\widehat J_b=J_b\circ\pi_b.}
\]

Status: `PROVED_HERE` by quotient descent.

Now compute

\[
\begin{aligned}
\pi_b^*(J_b^*\Omega_{j_Bb})
&=\widehat J_b^*(\pi_{j_Bb}^*\Omega_{j_Bb})\\
&=\widehat J_b^*(i_{j_Bb}^*\Omega_{ext})\\
&=-i_b^*\Omega_{ext}\\
&=-\pi_b^*\Omega_b.
\end{aligned}
\]

Since `pi_b` is a surjective submersion,

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus anti-symplectic fibre maps are perfectly compatible with a nontrivial charge-base involution.

---

## 4. Reduced involution condition

Suppose additionally

\[
\boxed{\widehat J_{j_Bb}\circ\widehat J_b}
\]

acts as the identity modulo a `G_b` transformation on `mu^{-1}(b)`.

Then on the quotient

\[
\boxed{J_{j_Bb}\circ J_b=I_{\mathcal P_b}.}
\]

Status: `PROVED_HERE`.

Hence the reduced sheet map can be an exact involution even when its level-set representative closes only modulo gauge/asymptotic stabilizer action.

This is the appropriate reduced notion for a one-Diff parent.

Status: `PROVED_HERE` as an architectural interpretation.

---

## 5. Global anti-symplectic equivariant moment-map law

Now test a stronger hypothesis.

Assume a single global map

\[
\boxed{\widehat J:\mathcal P_{ext}\to\mathcal P_{ext}}
\]

is anti-symplectic:

\[
\boxed{\widehat J^*\Omega_{ext}=-\Omega_{ext}.}
\]

Assume it intertwines the group action through an automorphism

\[
\boxed{\alpha:G\to G,}
\]

so infinitesimally

\[
\boxed{\widehat J_*X_\xi=X_{\alpha_*\xi}.}
\]

Status: hypothesis.

Then

\[
\begin{aligned}
d\,\widehat J^*\mu_{\alpha\xi}
&=\widehat J^*d\mu_{\alpha\xi}\\
&=\widehat J^*\iota_{X_{\alpha\xi}}\Omega_{ext}\\
&=\iota_{X_\xi}(\widehat J^*\Omega_{ext})\\
&=-\iota_{X_\xi}\Omega_{ext}\\
&=-d\mu_\xi.
\end{aligned}
\]

Therefore

\[
\boxed{\widehat J^*\mu_{\alpha\xi}=-\mu_\xi+c_\xi.}
\]

Status: `PROVED_HERE`.

For an equivariant normalization with no central additive constant,

\[
\boxed{\mu\circ\widehat J=-(\alpha^{-1})^*\mu.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the anti-symplectic moment-map transformation law.

---

## 6. Poincare/JSG obstruction to a global anti-symplectic lift

Let `P_mu` denote translation generators and `J_{mu nu}` Lorentz generators.

The desired JSG charge parity is

\[
\boxed{P^\mu\mapsto-P^\mu,\qquad J^{\mu\nu}\mapsto+J^{\mu\nu}.}
\]

Status: `SOURCE_JANUS`.

Under the anti-symplectic moment-map law

\[
j_B=-(\alpha^{-1})^*,
\]

these charge parities require, on the corresponding generators,

\[
\boxed{\alpha(P)=+P,\qquad \alpha(J)=-J}
\]

when the translation and Lorentz subspaces are preserved.

Status: `PROVED_HERE`.

But the Poincare Lie algebra contains

\[
\boxed{[J,J]\sim J.}
\]

If `alpha(J)=-J`, then

\[
[\alpha J_1,\alpha J_2]
=[-J_1,-J_2]
=[J_1,J_2],
\]

while

\[
\alpha([J_1,J_2])=-[J_1,J_2].
\]

They disagree for nonzero Lorentz brackets.

Therefore `alpha` is not a Lie-algebra automorphism.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Hence:

\[
\boxed{
\texttt{REFUTED: a global anti-symplectic Poincare-equivariant map on the unreduced Hamiltonian charge phase space realizes the JSG parity }P\texttt{ odd},J\texttt{ even, under the same-algebra and subspace-preserving assumptions.}
}
\]

This independently confirms that the anti-symplectic structure belongs to the reduced radiative fibre, not to the full charge phase space.

---

## 7. Why the symplectic charge-block action works

For comparison, suppose

\[
\widehat J^*\Omega_{ext}=+\Omega_{ext}.
\]

The same derivation gives

\[
\boxed{\mu\circ\widehat J=(\alpha^{-1})^*\mu.}
\]

Status: `PROVED_HERE`.

The desired JSG charge parity then requires

\[
\boxed{\alpha(P)=-P,\qquad \alpha(J)=+J.}
\]

This **is** compatible with the Poincare brackets:

\[
[J,J]\sim J,
\]

\[
[J,P]\sim P,
\]

\[
[P,P]=0.
\]

Status: `PROVED_HERE`.

Therefore the moment-map calculation reproduces the earlier conclusion:

\[
\boxed{
\text{JSG Poincare charge action is naturally symplectic.}
}
\]

Status: `PROVED_HERE`.

---

## 8. BMS extension

For the proposed BMS extension,

\[
\boxed{\text{supertranslations odd},\qquad \text{Lorentz/superrotations even}.}
\]

Status: algebraically consistent project extension `PROVED_HERE`; global physical identification `CONJECTURE`.

A global anti-symplectic equivariant lift would again require the opposite generator signs:

\[
\boxed{\text{supertranslation generators even},\qquad \text{Lorentz generators odd}.}
\]

The Lorentz subalgebra obstruction

\[
[Y_1,Y_2]\sim Y
\]

already rules out that sign assignment as an automorphism.

Status: `PROVED_HERE`.

Thus the same reduced-fibre conclusion extends to the standard BMS semidirect structure under the stated assumptions.

---

## 9. Flux as a base 1-cocycle

Let a radiative history `gamma` connect two cuts whose charge labels are

\[
\boxed{b_1\to b_2.}
\]

Define the integrated outgoing flux vector

\[
\boxed{F(\gamma):=b_1-b_2.}
\]

Thus the balance law is

\[
\boxed{b_2=b_1-F(\gamma).}
\]

Status: definition consistent with the previous Bondi sign convention.

For composable histories

\[
\gamma_1:b_0\to b_1,
\qquad
\gamma_2:b_1\to b_2,
\]

one has

\[
\boxed{F(\gamma_2\circ\gamma_1)=F(\gamma_1)+F(\gamma_2).}
\]

Status: `PROVED_HERE` from charge telescoping.

Thus `F` is an additive 1-cocycle on the history category with values in the additive charge vector space.

Status: `PROVED_HERE`.

---

## 10. Janus action on the flux cocycle

The orientation-reversing sheet map sends

\[
\boxed{\gamma:b_1\to b_2}
\]

to

\[
\boxed{J\gamma:j_Bb_2\to j_Bb_1.}
\]

Status: prior `PROVED_HERE` from null-time reversal.

Therefore

\[
\begin{aligned}
F(J\gamma)
&=j_Bb_2-j_Bb_1\\
&=j_B(b_2-b_1)\\
&=-j_B(b_1-b_2).
\end{aligned}
\]

Hence

\[
\boxed{F(J\gamma)=-j_BF(\gamma).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Componentwise, for a charge parity `epsilon_Q`, this is exactly

\[
\boxed{F_Q(J\gamma)=-\epsilon_QF_Q(\gamma),}
\]

which reproduces the previously derived local flux-parity theorem:

- odd charges have even chronological flux;
- even charges have odd chronological flux.

Status: `PROVED_HERE`.

---

## 11. Compatibility with composition

For

\[
\gamma_1:b_0\to b_1,
\qquad
\gamma_2:b_1\to b_2,
\]

orientation reversal gives

\[
\boxed{J(\gamma_2\circ\gamma_1)=J\gamma_1\circ J\gamma_2.}
\]

Status: prior `PROVED_HERE`.

Then

\[
\begin{aligned}
F(J(\gamma_2\circ\gamma_1))
&=-j_B[F(\gamma_1)+F(\gamma_2)]\\
&=-j_BF(\gamma_1)-j_BF(\gamma_2)\\
&=F(J\gamma_1)+F(J\gamma_2).
\end{aligned}
\]

Status: `PROVED_HERE`.

Thus the Bondi flux cocycle is exactly compatible with the contravariant Janus involution.

No algebraic flux-balance obstruction remains at this level.

Status:

\[
\boxed{\texttt{PASS / PROVED_HERE}}.
\]

---

## 12. Z2-graded symplectic-sign category

Let an arrow `a` between reduced fibres carry degree

\[
\boxed{|a|\in\mathbb Z_2.}
\]

Define:

- `|a|=0` for within-sheet Hamiltonian/Moller transfer;
- `|a|=1` for a sheet-changing Janus map.

Require

\[
\boxed{a^*\Omega_{t(a)}=(-1)^{|a|}\Omega_{s(a)}.}
\]

Status: definition.

For composable arrows `a,b`,

\[
\begin{aligned}
(b\circ a)^*\Omega
&=a^*(b^*\Omega)\\
&=(-1)^{|b|}a^*\Omega\\
&=(-1)^{|a|+|b|}\Omega.
\end{aligned}
\]

Therefore the consistent composition law is

\[
\boxed{|b\circ a|=|a|+|b|\ \mathrm{mod}\ 2.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

In particular, two Janus arrows compose to a symplectic degree-0 map, as expected from

\[
J_{j_Bb}\circ J_b=I
\]

when the involution closes exactly.

---

## 13. Intertwining with within-sheet evolution

Let

\[
U_+:\mathcal P_{b_1,+}\to\mathcal P_{b_2,+}
\]

be a degree-0 plus-sheet evolution/transfer map.

The reversed minus history runs

\[
U_-:\mathcal P_{j_Bb_2,-}\to\mathcal P_{j_Bb_1,-}.
\]

Endpoint compatibility requires

\[
\boxed{
U_-\circ J_{b_2}\circ U_+=J_{b_1}.
}
\]

Equivalently,

\[
\boxed{
J_{b_2}\circ U_+=U_-^{-1}\circ J_{b_1}
}
\]

when the inverse transfer exists.

Status: `PROVED_HERE` as the categorical form of order-reversing history covariance.

Symplectic signs are consistent:

\[
(+1)\times(-1)\times(+1)=-1.
\]

Status: `PROVED_HERE`.

This is the precise reduced replacement for asking that the sheet map commute with a same-oriented time evolution.

---

## 14. Why this is not yet a Weinstein symplectic groupoid

A **symplectic groupoid** in the standard Weinstein sense is a Lie groupoid whose **arrow manifold itself** carries a multiplicative symplectic form satisfying

\[
m^*\omega=pr_1^*\omega+pr_2^*\omega
\]

on composable arrows.

Status: `KNOWN_THEOREM` / standard definition.

The present construction has not established such an arrow-manifold symplectic form.

What has been established is instead:

\[
\boxed{
\text{a groupoid/category of maps between symplectic fibres with a }\mathbb Z_2\text{ symplectic-sign grading.}
}
\]

Status: `PROVED_HERE` as the abstract algebraic structure, conditional on existence of the fibres/maps.

Therefore:

\[
\boxed{
\texttt{REFUTED: it is already justified to call the present object a symplectic groupoid in the strict Weinstein sense.}
}
\]

Status: terminology correction / `REFUTED`.

A genuine multiplicative symplectic groupoid realization remains `CONJECTURE / OPEN`.

---

## 15. Charge strata and stabilizers

The reduction

\[
\mathcal P_b=\mu^{-1}(b)/G_b
\]

is smooth only on regular orbit-type strata.

Status: `KNOWN_THEOREM`.

For Poincare charges, the PT/JSG base involution preserves invariants such as the mass-shell quadratic `P^2` and maps stabilizer types isomorphically on regular extended-Poincare orbits.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the discrete PT map at the level of regular Poincare orbit type.

Special strata such as

- zero momentum;
- massless orbit boundaries;
- enhanced stabilizers;
- soft/BMS zero-modes

may have different quotient dimensions or singularities.

Status: `KNOWN_THEOREM` / `OPEN` for the detailed Born-Janus treatment.

Thus the base is inherently stratified.

---

## 16. DOF interpretation

On a regular fixed-charge fibre, the charge value `b` is a parameter of the reduced space, not a new bulk canonical coordinate.

Status: `KNOWN_THEOREM` / symplectic reduction.

The anti-symplectic Janus map

\[
J_b:\mathcal P_b\to\mathcal P_{j_Bb}
\]

therefore does not introduce a second bulk gravitational phase space.

Status: `PROVED_HERE`.

However, if the asymptotic frame/soft conjugate variables are themselves kept dynamical rather than quotiented/fixed, they form a genuine corner symplectic factor and cannot be silently treated as scalar labels.

Status: prior `KNOWN_THEOREM` / `PROVED_HERE` distinction.

Hence the “charge-base” picture is exact only after a stated boundary-frame reduction or polarization.

Status: `PROVED_HERE` scope condition.

---

## 17. Current mathematical architecture

On a regular stratum and after the required corner/frame reduction, the minimal current candidate is:

\[
\boxed{
\pi:\mathfrak P_{red}\to\mathcal B,
}
\]

with fibres

\[
\boxed{(\mathcal P_b,\Omega_b)}
\]

and base involution

\[
\boxed{j_B^2=I.}
\]

The sheet arrows satisfy

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b,}
\]

\[
\boxed{J_{j_Bb}\circ J_b=I,}
\]

while history fluxes satisfy

\[
\boxed{F(J\gamma)=-j_BF(\gamma).}
\]

Within-sheet transfer arrows are symplectic and sheet-switching arrows are anti-symplectic.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the abstract consistency relations; existence of the full nonlinear GR/BMS realization is `CONJECTURE`.

---

## 18. What has now been ruled out

The following stronger but simpler global pictures are no longer viable under the tested assumptions:

\[
\boxed{
\texttt{REFUTED: one uniform global symplectic/anti-symplectic deck on hard + charge sectors.}
}
\]

\[
\boxed{
\texttt{REFUTED: a global anti-symplectic Poincare-equivariant unreduced lift realizing the JSG charge parity.}
}
\]

\[
\boxed{
\texttt{REFUTED: same-oriented charge-flow arrows with }P^\mu\texttt{ odd and positive Bondi flux.}
}
\]

\[
\boxed{
\texttt{REFUTED: the present construction is already a symplectic groupoid in the strict Weinstein sense.}
}
\]

Each failure is repaired by the same minimal architectural change: reduce/fibre over charge data and use an order-reversing `Z2`-graded family of symplectic/anti-symplectic arrows.

---

## 19. Next decisive problem

The abstract charge/fibre algebra now closes.

The next problem is no longer algebraic but genuinely gravitational:

\[
\boxed{
\text{Can the Wald-Zoupas/BMS radiative phase space be extended and polarized so that the charge-fixed fibres }\mathcal P_b\text{ are smooth symplectic manifolds and the hard Moller }J_b\text{ descends as above?}
}
\]

The first concrete test should be the **translation/Bondi-mass sector only**, before full BMS:

1. use the standard radiative shear/news symplectic form at null infinity;
2. include the Bondi mass aspect and the minimal corner variable needed for a Hamiltonian time-translation charge;
3. fix the translation charge value and reduce the conjugate asymptotic time-frame variable;
4. check whether the previously derived hard anti-symplectic map is well-defined on that quotient;
5. verify that mass loss moves between the reduced fibres according to the flux cocycle without creating an extra canonical bulk pair.

A failure already in this one-charge model would be a precise obstruction to the charge-base architecture. A PASS would justify extending the construction to the full BMS corner.