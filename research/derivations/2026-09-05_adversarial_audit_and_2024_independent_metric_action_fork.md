# Adversarial audit and the 2024 independent-metric action fork

**Date:** 2026-09-05

## Executive result

This pass was deliberately adversarial. The goal was not to extend the Born-Janus completion, but to try to break the five central claims accumulated over the previous passes.

The audit produces one major correction and one new source-level fork.

### Major source correction

The 2024 EPJC Janus paper

> J.-P. Petit, F. Margnat, H. Zejli, *A bimetric cosmological model based on Andreï Sakharov's twin universe approach*, Eur. Phys. J. C 84, 1226 (2024)

uses an action containing **two Einstein-Hilbert metric sectors** and then explicitly states that, for arbitrary variations

\[
\delta g^{\mu\nu},\qquad \delta \bar g^{\mu\nu},
\]

one obtains two Euler equations separately.

Therefore the latest published formulation audited here is **not** a one-gravitational-state constrained-bivariation theory. It is an independently varied two-metric variational theory.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}
\]

for the source fact.

Consequently, the project's one-phase-space/two-readout architecture is a proposed **completion/modification**, not a faithful restatement of the 2024 fundamental variational architecture.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The 2015 constrained-bivariation rank theorem remains correct, but its source scope must be stated as the 2015/Hossenfelder-like route, not the current 2024 action.

### Major internal correction

The previous nonlocal off-shell ambiguity theorem was stated too broadly. A correction of the form

\[
B(E,E)
\]

preserves the on-shell map only relative to the solution manifold on which `E=0`. If `E` is the **full coupled** Euler map, the correction is explicitly matter-dependent and therefore violates the current matter-independent readout assumption `g_\pm=g_\pm[z]`. If `E` is the pure-gravity Euler tensor, then it does not vanish on generic matter-supported solutions.

Therefore the existing construction proves off-shell nonuniqueness for a **restricted vacuum/fixed-source solution manifold**, but it does not by itself prove an arbitrary universal shift of the scalar parameter `mu` while preserving matter-independent readouts on all source-rich coupled solutions.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

for the over-broad universal version of that claim.

A source-rich projection lemma below shows precisely what is needed to recover or remove the ambiguity.

---

# 1. Claim A — constrained bivariation gives one projected Euler equation

## Attack

Could a constrained bivariation nevertheless produce two independent Einstein equations?

Let

\[
S[Q_+,Q_-]
\]

have first variation

\[
\delta S=\langle E_+,\delta Q_+\rangle+\langle E_-,\delta Q_-\rangle.
\]

Suppose allowed variations obey a linearized relation

\[
\delta Q_-=L\,\delta Q_+
\]

where `L` may itself be a differential operator.

Then integration by parts gives

\[
\boxed{\delta S_{\rm allowed}=\langle E_+ +L^\dagger E_-,\delta Q_+\rangle.}
\]

Thus one obtains one projected Euler expression per independent test function.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This remains true even if the allowed-variation distribution is not globally integrable as a holonomic graph: at first-variation level the stationarity condition annihilates the allowed tangent distribution and gives its adjoint projection.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

## Genuine loophole

Additional **independently varied fields** can give extra Euler equations. For example, a dynamical pull-over/soldering/multiplier with its own variation can supply extra conditions.

Status: logical loophole.

But then those fields and their constraints must enter the Hamiltonian/DOF count. They cannot be silently invoked while also claiming only one gravitational variational direction.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

## Verdict

\[
\boxed{\texttt{PASS / PROVED_HERE}}
\]

for the constrained-variation theorem.

**Scope correction:** it applies to the 2015 constrained-bivariation route, not automatically to the 2024 EPJC action.

---

# 2. Source update — the 2024 Janus action varies the metrics independently

The 2024 EPJC paper writes

\[
A=\int \sqrt{|g|}\left(\frac{R}{2\chi}+S+\mathcal S\right)d^4x
+\int \sqrt{|\bar g|}\left(\frac{\kappa\bar R}{2\bar\chi}+\bar S+\bar{\mathcal S}\right)d^4x.
\tag{1}
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

Its Eq. (81) contains separate coefficients of

\[
\delta g^{\mu\nu}
\]

and

\[
\delta\bar g^{\mu\nu}.
\]

The text then explicitly says that **for any variation** of both metrics one locally obtains the two separate equations (82) and (83).

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

No metric-conjugacy relation is inserted in this variational step.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited action section.

Therefore the 2024 model has two independent metric tangent directions at the level of the displayed action.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is a material change relative to the 2015-style bivariation discussion and must be reflected in the project source ledger.

---

# 3. Quadratic DOF consequence of the 2024 action

Ignore for the moment the unspecified interaction terms and linearize the displayed gravitational kinetic part around a common regular background.

Its principal quadratic form is block diagonal in the two metric perturbations:

\[
\boxed{
S^{(2)}_{grav}\sim
\frac1\chi S_{PF}[h]
+\frac\kappa{\bar\chi}S_{PF}[\bar h]
}
\tag{2}
\]

up to normalization and background curvature corrections.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

from the displayed two Einstein-Hilbert terms.

If the interaction terms contain no additional degenerate two-derivative kinetic structure, the physical principal symbol therefore contains two independent massless spin-2 sectors.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the stated principal-symbol assumption.

Hence the generic count is

\[
\boxed{2+2=4\ \text{bulk tensor polarizations}}
\]

before any extra constraint reducing the relative metric sector.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM + PROVED_HERE application}}.
\]

The audited 2024 paper does not provide a Hamiltonian constraint analysis eliminating one relative spin-2 pair.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited source scope.

If the two EH coefficients have opposite sign on a common canonical orientation, the quadratic kinetic form is indefinite; if their signs are chosen equal, the theory still carries two independent spin-2 sectors. Thus the one-graviton target requires an additional degeneracy/constraint mechanism in either case.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

conditional on standard canonical orientation and no hidden derivative constraint in the unspecified interaction sector.

---

# 4. Claim B — published two-equation dynamics are not a regular local redundancy

## FLRW audit

The 2021 source explicitly states that after inserting two FLRW metrics one obtains:

- a first pair containing the first and second derivatives of `a`;
- a second pair containing the first and second derivatives of `b`.

It then says that compatibility of Eqs. (25)--(28) determines the source factors and yields the generalized energy-conservation relation.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

This is stronger and safer than the earlier informal phrase “choose arbitrary `b_0` at fixed `a_0`”. The source itself treats `a` and `b` as distinct unknown functions and the compatibility relation as an additional conservation condition, not as a published local conjugacy `b=F(a)`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The 2024 paper likewise gives distinct FLRW metrics and two second-order equations

\[
a^2a''=-\frac{4\pi G}{c^2}E,
\qquad
\bar a^2\bar a''=+\frac{4\pi G}{\bar c^2}E.
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

So the FLRW nonredundancy conclusion survives.

## Characteristic-cone audit

The earlier proof can be strengthened. Suppose only that the minus physical equation is a regular local consequence of the plus equation:

\[
D\mathcal E_-\,J_1=R\,D\mathcal E_+.
\]

On a plus characteristic covector `k`,

\[
\sigma(D\mathcal E_+)(k)=0.
\]

If `J_1(k)` is invertible on the physical TT fibre, then

\[
\sigma(D\mathcal E_-)(k)=0.
\]

Thus only the inclusion

\[
\boxed{\mathcal N_+\subseteq\mathcal N_-}
\]

is needed.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

For two nondegenerate Lorentzian quadratic forms in dimension at least three, if one full null quadric is contained in the other, irreducibility implies proportional quadratic forms and hence conformal metrics.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Therefore even a one-way regular local redundancy forces conformality.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

## Loopholes

The theorem does not cover:

- singular/noninvertible `J_1` on characteristics;
- pseudodifferential/history/Møller intertwiners;
- derivative interaction terms that change the spin-2 principal symbol;
- special backgrounds where the two metrics happen to be conformal.

These are explicit assumption changes, not failures of the theorem.

## Verdict

\[
\boxed{\texttt{PASS / PROVED_HERE}}
\]

for regular local nonredundancy on generic nonconformal backgrounds.

---

# 5. Claim C — finite-jet same-slice gauge-even / TT-odd no-go

The proof used a flat time-symmetric common vacuum and a linear readout

\[
\delta q_\sigma=A_\sigma(k)h+B_\sigma(k)p.
\]

Spatial Diff equivariance on pure gauge data with `p=0` gives

\[
A_\sigma(k)S(k,\xi)=S(k,\xi).
\]

Regularity at `k=0` forces

\[
A_\sigma(0)=I
\]

because the span of `v\odot\xi` is the full symmetric tensor space.

A nonzero time-symmetric TT datum also has `p=0`; exact odd grading then contradicts continuity as `k\to0`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

## Adversarial loopholes

The argument fails if one changes any of:

1. regularity at `k=0` — e.g. a TT/gauge projector containing `1/Delta`;
2. the common regular vacuum assumption;
3. one-state/no-extra-reference-field assumption;
4. exact TT odd grading down to arbitrarily small nonzero `k`.

All four are substantive architecture changes.

In particular, the known York/Green/Møller constructions evade the theorem precisely because their symbols are nonlocal/nonanalytic at `k=0`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

## Verdict

\[
\boxed{\texttt{PASS / PROVED_HERE}}.
\]

This remains the cleanest local-readout no-go in the one-state completion.

---

# 6. Claim D — audit correction to the nonlocal off-shell ambiguity theorem

The previous construction used

\[
J_B[z]=J_0[z]+B(E[z],E[z])
\]

or

\[
R=G_SE,
\qquad
C_\lambda=\lambda R\bar g^{-1}R.
\]

For a fixed solution manifold `E=0`, it is true that these modifications preserve the on-shell value and first tangent while changing normal second jets.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

But the universal two-matter completion imposes more structure.

### Problem 1 — use the full coupled Euler map

If

\[
E=E_{full}[z,\psi_+,\psi_-],
\]

then

\[
C_\lambda\sim B(E_{full},E_{full})
\]

makes the metric readout explicitly matter-dependent.

That conflicts with the current architecture

\[
\boxed{g_\pm=g_\pm[z]}
\]

and, generically, with exact independent minimality.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### Problem 2 — use only the pure-gravity Euler map

If instead

\[
E=E_G[z],
\]

then on a matter-supported coupled solution one generally has

\[
E_G\neq0.
\]

Therefore the correction need not vanish on the physical coupled solution manifold and does not preserve the same physical deck there.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Hence the earlier inference

> “the healthy scalar `mu` can be shifted arbitrarily while preserving the same universal matter-independent completion data”

was too strong.

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

What remains true is narrower:

\[
\boxed{
\text{vacuum/fixed-source reduced on-shell data do not determine a unique ambient normal second jet.}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

# 7. Source-rich projection lemma

Let the full coupled solution space be

\[
\mathcal S_{full}\subset\mathcal Z\times\mathcal M_+\times\mathcal M_-.
\]

Let

\[
\pi_Z:\mathcal S_{full}\to\mathcal Z
\]

be projection onto the gravitational parent state.

Take two **matter-independent** readouts

\[
g_1,g_2:\mathcal Z\to \mathrm{Met}
\]

that agree on all coupled physical solutions:

\[
g_1(z)=g_2(z)
\qquad
\forall z\in\pi_Z(\mathcal S_{full}).
\]

If

\[
\pi_Z(\mathcal S_{full})
\]

contains an open neighborhood of `z_0`, then

\[
\boxed{g_1=g_2}
\]

on that neighborhood and therefore all their jets at `z_0` coincide.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

More weakly, if the projection contains curves/surfaces spanning a given tangent or second-jet direction, the ambiguity vanishes along those directions.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This gives a new possible selector mechanism:

\[
\boxed{\text{source richness of the two matter sectors}.}
\]

If arbitrary nearby gravitational Cauchy data can be supported by suitable independent `+/-` matter data, then a universal matter-independent on-shell deck may determine the readout on an open gravitational patch.

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

for Born-Janus, because no fully closed parent constraint system has yet been constructed to prove the required submersion/open-projection property.

This is important: the nonlocal branch may be **less underdetermined** than previously thought once all source-rich coupled solutions are imposed.

---

# 8. Claim E — source selectors for the common second jet

## 2015 bivariation

The strong literal same-fibre interpretation

\[
\delta g_+^{-1}=-\delta g_-^{-1}
\]

integrates to a fixed inverse-affine relation and gives `mu=1` in the normalized symmetric chart.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

**conditional on that strong fixed-identification interpretation**.

But if the comparison between the two inverse metrics includes a state-dependent pull-over/fibre identification, the simple integration is no longer justified without varying that identification as well.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore `mu=1` must not be advertised as an unconditional published Janus prediction.

Status: scope correction.

## 2024 action

The 2024 action does not impose the 2015 bivariation in its displayed variational derivation. It varies the metrics independently.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

Thus the latest source does not supply a one-state second-jet selector at all.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited action section.

## JSG / Souriau

The audited JSG determines charge/torsor grading but does not specify `D^2g_\pm`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited source scope.

## Born geometry

The unique Born connection is unique **given** the Born structure `(eta,omega,H)`; it does not select the generalized metric `H` itself.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM + PROVED_HERE application}}.
\]

## Verdict

The safe statement is now:

\[
\boxed{
\text{No audited Janus/Souriau/Born principle has yet selected the healthy common second jet.}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the explicitly audited sources only.

It is **not** a theorem over every Janus source ever written.

---

# 9. New 2024 action-level gap: interaction tensors are not yet an explicit variational model

The 2024 paper introduces symbols

\[
\mathcal S,
\qquad
\bar{\mathcal S}
\]

and defines the interaction tensors through their metric variations:

\[
\mathcal T_{\mu\nu}
\propto
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta g^{\mu\nu}},
\]

\[
\bar{\mathcal T}_{\mu\nu}
\propto
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta \bar g^{\mu\nu}}.
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

But the audited paper does not give an explicit full nonlinear local functional form for these interaction Lagrangians. Later it states that outside the Newtonian approximation the exact interaction tensor need not yet be given and is expected to be fixed by a zero-divergence/Bianchi condition.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

This creates a precise mathematical gap.

A divergence-free tensor is not automatically the variational derivative of a local scalar action.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

For a prescribed metric one-form

\[
\Theta_g
=\int d^4x\,A_{\mu\nu}[g,\ldots]\,\delta g^{\mu\nu},
\]

existence of a local action requires the Helmholtz/variational-integrability conditions: the linearization of the Euler expression must be formally self-adjoint modulo boundary/gauge identities.

Schematically,

\[
\boxed{
\frac{\delta A_{\mu\nu}(x)}{\delta g^{\rho\sigma}(y)}
\sim
\frac{\delta A_{\rho\sigma}(y)}{\delta g^{\mu\nu}(x)}
}
\]

with the appropriate differential adjoints.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

The Bianchi condition

\[
\nabla^\mu A_{\mu\nu}=0
\]

is necessary for a Diff-invariant metric action but is not sufficient for Helmholtz integrability.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: zero divergence alone is sufficient to establish that the desired Janus interaction tensor comes from the displayed local action.}
}
\]

This is not a claim that no such interaction action exists. It says it still has to be constructed or its Helmholtz conditions proved.

---

# 10. Matter-minimality test for a direct cross interaction action

Suppose the plus interaction source is generated from minus matter by an ordinary local term

\[
S_{cross,+}[g,\psi_-].
\]

Then

\[
\frac{\delta S_{cross,+}}{\delta g}
\]

can generate a cross stress in the plus metric equation.

But varying the same action with respect to `psi_-` gives an additional term

\[
\boxed{\frac{\delta S_{cross,+}}{\delta\psi_-}}
\]

in the minus-matter equation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

If minus matter is required to obey exactly its own minimal equation in `bar g` for source-rich data, then this extra variation must vanish or be Noether/EOM-trivial on the whole allowed family.

A generic cross stress depending on `psi_-` cannot satisfy that condition while remaining source-visible in the `g` equation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under exact source-rich independent minimality.

This reproduces the earlier project no-go against a direct cross-matter action and shows why the one-parent chain-rule route was attractive.

Possible escapes are:

- pull-over variables with additional constrained variations;
- a common parent gravitational variable so cross sources arise by chain rule rather than direct matter interaction;
- relaxation of exact own-sheet minimality;
- nonlocal/topological terms whose matter variation is genuinely trivial.

Each must be explicit.

---

# 11. Updated research picture

The adversarial audit changes the current landscape to:

### Latest published Janus (2024)

\[
\boxed{\text{two independently varied metrics}}
\]

with two EH kinetic sectors and incompletely specified full nonlinear interaction tensors.

Status: `SOURCE_JANUS` for the action structure; interaction completion `OPEN`.

### Our Born-Janus completion attempt

\[
\boxed{\text{one gravitational phase space + two readouts}}
\]

is a different architecture designed specifically to avoid the second spin-2 pair.

Status: `CONJECTURE` globally; reduced patches `PASS` as documented.

### Local one-state route

Regular finite-jet same-slice realization remains `REFUTED` under the documented assumptions.

### Nonlocal one-state route

Still viable on reduced patches, but the previous universal `mu`-underdetermination claim must be narrowed. Source richness may constrain the extension more strongly.

---

# 12. New P0

Do not return to BMS/groupoids or invent another nonlinear readout.

The most useful next calculation is now directly anchored in the latest published Janus action:

\[
\boxed{
\text{Can one explicitly construct the 2024 interaction action }\mathcal S,\bar{\mathcal S}
\text{ so that all required cross tensors, Bianchi identities, own-sheet matter equations and DOF count hold?}
}
\]

Test in this order:

1. **Helmholtz/integrability:** does the desired cross-source one-form in metric field space come from an action?
2. **Matter variation:** does that action preserve exact own-sheet geodesic/minimal equations?
3. **Quadratic spin-2 Hessian:** does the interaction sector generate a degeneracy eliminating the second graviton, or are there two spin-2 sectors / an indefinite kinetic mode?
4. **Constraint algebra:** if a degeneracy is claimed, identify the explicit primary/secondary constraints and count DOF.

This is now more directly useful to Jean-Pierre Petit than further refinement of the reduced Born-Janus readout family.