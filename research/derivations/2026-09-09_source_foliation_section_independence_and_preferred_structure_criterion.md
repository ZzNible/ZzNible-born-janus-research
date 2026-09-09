# Source foliation: section independence and preferred-structure criterion

**Date:** 2026-09-09

## Executive result

The source--target embedding construction introduced a fixed source foliation label `tau` to make the elliptic localizer manifestly spatial on the source manifold.  This raises the obvious danger that `tau` is a hidden preferred foliation.

The answer is precise.

A fixed external `tau` is **not automatically pure gauge** merely because the source action is written covariantly.  If `tau` is held fixed, source diffeomorphisms that change `tau` are not symmetries of that representative action; only the stabilizer of `tau` remains.  Thus

\[
\boxed{
\texttt{REFUTED: source-Diff covariance with a fixed spurionic }\tau\texttt{ by itself proves absence of a preferred foliation.}
}
\]

However, a source foliation can still be physically harmless if it enters **only as a choice of local gauge section** for the already-existing parent Diff/HDA quotient.

Let `chi_tau=0` be a regular family of local gauge sections and

\[
M_\tau=D\chi_\tau\,R,
\qquad
Q_\tau=M_\tau^{-1}D\chi_\tau,
\qquad
H_\tau=I-RQ_\tau.
\]

For two regular choices `tau,tau'`,

\[
\boxed{
H_{\tau'}-H_\tau=-R(Q_{\tau'}-Q_\tau),
}
\]

so the change of horizontal projector is purely vertical.  Hence on the physical quotient

\[
\boxed{\pi H_{\tau'}=\pi H_\tau=\pi}
\]

and the gauge-even/physical-odd reflection obeys

\[
\boxed{
\Gamma_{\tau'}-\Gamma_\tau
=2R(Q_{\tau'}-Q_\tau),
}
\]

again purely vertical.

Status: `PROVED_HERE` exactly on the regular linearized FP patch.

The nonlinear local statement is the standard section relation of a principal gauge bundle: two local sections of the same quotient differ by a unique local parent gauge transformation.  Therefore an equivariant readout lifted from a `tau`-independent reduced readout changes only by parent gauge under `tau -> tau'`; every parent-gauge-invariant observable is unchanged.

Status: `PROVED_HERE` locally under the declared regular-section assumptions.

This produces the correct physical criterion:

\[
\boxed{
\tau\text{ is harmless }
\Longleftrightarrow
P_H\,\delta_\tau \mathscr E_\sigma=0
\text{ (equivalently }\delta_\tau\mathscr E_\sigma=R_\sigma[\zeta_\tau]\text{)}
}
\]

for compact-support infinitesimal refoliations on the regular patch, together with the corresponding co-transport of matter.

Crucially, **zero auxiliary DOF is not enough**.  If an elliptic localizer

\[
L_\tau a_\tau=S_\tau
\]

is changed with `tau`, then

\[
\boxed{
\dot a_\tau
=L_\tau^{-1}
(\dot S_\tau-\dot L_\tau a_\tau),
}
\]

and a physical readout `E(z,a_tau)` generically develops a horizontal variation unless a section/Ward identity cancels it.  Hence

\[
\boxed{
\texttt{REFUTED: zero propagating DOF of the localizer automatically implies no preferred foliation.}
}
\]

The existing Born--Janus construction does pass the first nontrivial check.  The previous tilted-embedding/full-FP calculation established, for hypersurface-orthogonal compact-support tilts in the tested configuration-only regular class,

\[
\boxed{
P_H\,\delta_\tau F_\pm=0
\quad\text{through }O_2.
}
\]

Therefore the source foliation is **not physically preferred through the already-tested `O_2` patch**, provided the source-foliated localizer is identified with the same FP/York section family.

Status: `PROVED_HERE` by combining the section-change theorem with the previous explicit tilt identity.

What remains open is all-order/global independence.  In particular, large refoliations, zero modes, boundaries and asymptotic charges can obstruct the identification of two sections by a small pure-gauge transformation.  A fixed `tau` may then label genuinely different boundary data rather than a harmless chart.

The P0 therefore sharpens once more:

\[
\boxed{
\text{build the 4D source--target localizer so that its }\tau\text{-dependence is provably section-only,}
}
\]

not merely elliptic and zero-DOF.

---

## 1. Family covariance is not fixed-`tau` gauge invariance

Let

\[
S_\tau[\widehat Z,a]
\]

be a source action depending on a fixed scalar label `tau` through the projector

\[
\widehat h^{AB}(\tau,\widehat g).
\]

Under a source diffeomorphism `f`, tensorial covariance gives a family identity

\[
\boxed{
S_\tau[\widehat Z,a]
=S_{f^*\tau}[f^*\widehat Z,f^*a]
}
\]

up to the declared boundary prescription.

Status: `PROVED_HERE` by tensorial naturality of the source action.

But for a **fixed** `tau`, a transformation with

\[
f^*\tau\neq\tau
\]

does not map the same representative action to itself.

The fixed-`tau` symmetry group is only

\[
\boxed{
\mathrm{Diff}_\tau
=\{f\in\mathrm{Diff}(\mathcal S)\mid f^*\tau=\tau\}.
}
\]

Status: `PROVED_HERE`.

Thus writing the action as a source scalar density does not by itself remove the background foliation structure.

---

## 2. Linear FP section family

Let the parent gauge action have tangent map

\[
R:\epsilon\mapsto R[\epsilon].
\]

For a regular family of gauge conditions

\[
\chi_\tau(z)=0,
\]

define

\[
\boxed{
M_\tau:=D\chi_\tau\,R.
}
\]

Assume `M_tau` is invertible on the declared nonzero-mode/fixed-boundary patch.

Define

\[
\boxed{
Q_\tau=M_\tau^{-1}D\chi_\tau,
\qquad
H_\tau=I-RQ_\tau.
}
\]

Then

\[
Q_\tau R=I,
\qquad
H_\tau R=0.
\]

Status: previous/current `PROVED_HERE`.

For any two regular section choices,

\[
\begin{aligned}
H_{\tau'}-H_\tau
&=(I-RQ_{\tau'})-(I-RQ_\tau)\\
&=-R(Q_{\tau'}-Q_\tau).
\end{aligned}
\]

Therefore

\[
\boxed{
H_{\tau'}-H_\tau\in\operatorname{Im}R.
}
\]

Status: `PROVED_HERE`.

If `pi` denotes projection to the local reduced quotient,

\[
\pi R=0,
\]

so

\[
\boxed{
\pi H_{\tau'}=\pi H_\tau.
}
\]

Moreover `pi H_tau=pi`, hence

\[
\boxed{
\pi H_\tau=\pi
}
\]

for every regular section in the family.

Status: `PROVED_HERE`.

---

## 3. Reflection/readout tangent independence

The linear gauge-even/physical-odd reflection is

\[
\boxed{
\Gamma_\tau=I-2H_\tau.
}
\]

Then

\[
\begin{aligned}
\Gamma_{\tau'}-\Gamma_\tau
&=-2(H_{\tau'}-H_\tau)\\
&=2R(Q_{\tau'}-Q_\tau).
\end{aligned}
\]

Therefore

\[
\boxed{
\Gamma_{\tau'}-\Gamma_\tau
\text{ is purely vertical.}
}
\]

Status: `PROVED_HERE`.

Consequently the quotient action of the Janus tangent is independent of the section:

\[
\boxed{
\pi\Gamma_\tau=-\pi
}
\]

on the physical horizontal block, while gauge directions remain represented with the common parent sign after equivariant lifting.

Status: `PROVED_HERE` in the declared linear regular patch.

---

## 4. Nonlinear local section theorem

Let

\[
\mathcal P\xrightarrow{\pi}\mathcal B
\]

be the regular local parent gauge bundle over the physical quotient `B`.

Let

\[
s_\tau,s_{\tau'}:\mathcal U\subset\mathcal B\to\mathcal P
\]

be two local sections.

On a free regular gauge patch there exists a unique local gauge element

\[
g_{\tau'\tau}(b)
\]

such that

\[
\boxed{
s_{\tau'}(b)=g_{\tau'\tau}(b)\cdot s_\tau(b).
}
\]

Status: `KNOWN_THEOREM` for a principal bundle; applied here `PROVED_HERE` under the local regularity assumptions.

Let the physical readout be a reduced map

\[
\mathscr E_{red}:\mathcal B\to\mathcal F
\]

with an equivariant lift to the full gauge bundle.

Then the two section representatives satisfy

\[
\boxed{
\mathscr E_{\tau'}(b)
=g_{\tau'\tau}(b)\cdot\mathscr E_\tau(b).
}
\]

Status: `PROVED_HERE`.

For any parent-gauge-invariant observable `O`,

\[
\boxed{
O[\mathscr E_{\tau'}(b)]
=O[\mathscr E_\tau(b)].
}
\]

Status: `PROVED_HERE`.

Thus a foliation label that only chooses the section is physically harmless locally.

---

## 5. Matter co-transport

The two own-sheet matter sectors are minimally coupled to their own physical readouts.

Under a section change generated by the parent gauge element `g`, transform simultaneously

\[
\boxed{
g_\sigma\mapsto g^*g_\sigma,
\qquad
\psi_\sigma\mapsto g^*\psi_\sigma.
}
\]

Then diffeomorphism covariance gives

\[
\boxed{
S_m^\sigma[g^*g_\sigma,g^*\psi_\sigma]
=S_m^\sigma[g_\sigma,\psi_\sigma]
}
\]

up to the usual boundary representative.

Status: `KNOWN_THEOREM` / previous `PROVED_HERE` in the co-dressing context.

Therefore section-only `tau` dependence does not introduce a matter fifth force or change own-sheet observables.

---

## 6. Infinitesimal physical-foliation criterion

Let `dot tau` be a compact-support infinitesimal change of source foliation on the regular patch.

The necessary local condition for physical independence is

\[
\boxed{
P_H\,\delta_\tau\mathscr E_\sigma=0.
}
\]

Equivalently, there must exist a parent gauge descriptor `zeta_tau` such that

\[
\boxed{
\delta_\tau\mathscr E_\sigma
=R_\sigma[\zeta_\tau].
}
\]

Status: `PROVED_HERE` as the local quotient criterion.

If this fails for a compact-support `dot tau`, then the source foliation changes a physical reduced output and is a genuine preferred structure.

This is the sharp falsifier for any proposed local 4D source-foliated action.

---

## 7. Zero-DOF auxiliaries do not imply foliation independence

Suppose the eliminated auxiliary satisfies

\[
\boxed{
L_\tau a_\tau=S_\tau,
}
\]

with `L_tau` elliptic and invertible on the regular patch.

Differentiate with respect to a one-parameter foliation family:

\[
\dot L\,a+L\dot a=\dot S.
\]

Hence

\[
\boxed{
\dot a
=L^{-1}(\dot S-\dot L\,a).
}
\]

Status: `PROVED_HERE`.

For a readout

\[
\mathscr E=\mathscr E(z,a_\tau;\tau),
\]

one obtains

\[
\boxed{
\dot{\mathscr E}
=\partial_\tau\mathscr E
+D_a\mathscr E\,L^{-1}(\dot S-\dot L\,a).
}
\]

Nothing in elliptic invertibility or second-class DOF counting forces the horizontal projection of this expression to vanish.

Therefore

\[
\boxed{
\texttt{REFUTED: elliptic + second-class + zero local DOF automatically means }\tau\texttt{ is pure gauge.}
}
\]

A separate section/Ward identity is required.

---

## 8. Section-localizer Ward identity

Suppose instead that the localizer is not arbitrary: it is exactly a localization of a gauge-section equation.

Let `y_tau(z)` be the local gauge coordinate defined implicitly by

\[
\boxed{
\chi_\tau(G_{-y_\tau(z)}\cdot z)=0.
}
\]

Differentiate with respect to `tau` at fixed physical orbit.

At linear order,

\[
M_\tau\,\dot y_\tau
=\partial_\tau\chi_\tau+\cdots,
\]

so

\[
\boxed{
\dot y_\tau=M_\tau^{-1}(\partial_\tau\chi_\tau+\cdots).
}
\]

The induced change of the lifted readout is the parent gauge displacement generated by `dot y_tau`.

Thus

\[
\boxed{
P_H\dot{\mathscr E}_\sigma=0.
}
\]

Status: `PROVED_HERE` at the linear FP level and exact locally at the principal-bundle section level.

This is the identity the 4D source-foliated localizer must realize after Legendre--Dirac reduction.

---

## 9. Explicit O2 regression check from tilted embeddings

The previous tilted-embedding calculation considered a compact-support hypersurface-orthogonal change

\[
X^0=\alpha\tau(x),
\]

including mixed terms with a physical TT perturbation.

The differentiated full-FP identity was

\[
\boxed{
(DH)[\delta z]R[\tau]
+H(DR)[\delta z][\tau]=0.
}
\]

It implies

\[
\boxed{
P_H\delta_\tau F_\pm=0
}
\]

through the tested `O_2` regular reference-leaf class.

Status: previous/current `PROVED_HERE`.

Therefore the actual candidate architecture passes the preferred-foliation falsifier through `O_2`, provided the source `tau` is identified with this same family of FP/York sections.

This is stronger than merely saying the embedding and elliptic auxiliaries carry zero DOF.

---

## 10. Fixed-source family versus one fundamental action

There are two logically distinct objects.

### A. Family of gauge-fixed representatives

\[
\{S_\tau\}_{\tau\in\mathcal T}
\]

may describe the same reduced theory if all regular `tau` are related by the section theorem above.

Status: locally viable.

### B. A single fundamental fixed-`tau` action

If one declares one `tau` to be fundamental and provides no section-equivalence theorem, the theory contains a background foliation structure even if it has no propagating clock mode.

Status: `PROVED_HERE` as a structural distinction.

Therefore the project should not call the source-foliated action fully covariant merely because it is written with source tensors.  It is, at best, a **gauge-fixed representative** until `tau`-independence is established.

---

## 11. Boundary and large-gauge caveat

The local theorem assumes:

- regular FP rank;
- small gauge transformations inside one local bundle patch;
- fixed zero-mode/boundary prescription;
- no large transformation carrying a distinct asymptotic charge.

If changing `tau` changes the asymptotic cut, boundary charge, zero mode or topological sector, the gauge element relating the sections may be large/nontrivial.

Then

\[
\boxed{
O[\mathscr E_{\tau'}]
=O[\mathscr E_\tau]
}

need not hold for boundary-sensitive observables.

Status: `OPEN` globally.

This is consistent with the existing BMS/charge stratification and Torre/global-patch caveats.

---

## 12. Corrected interpretation of source foliation

The current status is therefore:

### `PROVED_HERE`

- fixed `tau` covariance alone does not remove preferred structure;
- different regular FP sections change the horizontal projector/readout lift only vertically;
- gauge-invariant reduced observables are section-independent locally;
- zero auxiliary DOF alone is insufficient;
- the explicit Born--Janus tilt/full-FP construction passes the compact-support foliation-independence test through `O_2`.

### `CONJECTURE`

The full source--target Cartan/Holst localizer can be written so that all `tau` dependence remains section-only to all perturbative orders.

### `OPEN`

Global/large-gauge/boundary/zero-mode foliation independence.

---

## 13. New P0

For any proposed full 4D localizer action, perform the following before calling the source foliation pure gauge:

1. derive its eliminated readout `E_sigma[z;tau]`;
2. vary `tau` by an arbitrary compact-support `dot tau`;
3. calculate
   \[
   P_H\delta_\tau E_\sigma;
   \]
4. require
   \[
   \boxed{P_H\delta_\tau E_\sigma=0}
   \]
   modulo the same parent constraints and boundary prescription;
5. verify matter co-transport;
6. only then test large/boundary changes separately.

A compact-support witness with

\[
\boxed{P_H\delta_\tau E_\sigma\neq0}
\]

would refute the source-foliated 4D completion as a no-preferred-foliation realization, even if its auxiliary DOF count were zero.

---

## 14. Status ledger for this pass

### `PROVED_HERE`

1. Source-Diff covariance of a family `S_tau` is distinct from invariance of a fixed-`tau` representative.
2. The fixed-`tau` source symmetry group is the stabilizer of `tau` unless an additional section equivalence is supplied.
3. `H_tau'-H_tau=-R(Q_tau'-Q_tau)` and `Gamma_tau'-Gamma_tau=2R(Q_tau'-Q_tau)` on the regular linear FP patch.
4. Therefore regular changes of FP/York section are physically vertical on the reduced quotient.
5. Nonlinear local sections of the same regular parent gauge bundle differ by a parent gauge transformation; equivariant readouts give identical gauge-invariant observables.
6. The physical preferred-foliation falsifier is `P_H delta_tau E_sigma != 0` for compact-support section changes.
7. Differentiating `L_tau a_tau=S_tau` gives `dot a=L^-1(dot S-dot L a)`; zero auxiliary DOF does not force physical foliation independence.
8. A localizer that exactly localizes the gauge-section equation obeys the section/Ward cancellation and has purely vertical `tau` variation locally.
9. The previously computed hypersurface-orthogonal tilt gives `P_H delta_tau F_±=0` through `O_2` in the tested class.

### `REFUTED`

1. Fixed spurionic source-foliation covariance alone proves absence of a preferred foliation.
2. Elliptic second-class zero-DOF localization alone proves the source foliation is pure gauge.

### `KNOWN_THEOREM`

1. Two local sections of a regular principal bundle differ by a local gauge transformation.
2. Diffeomorphism covariance of own-sheet matter under simultaneous metric/matter pullback.

### `CONJECTURE`

1. The full nonlinear source--target Born--Janus localizer admits all-order section-only `tau` dependence.

### `OPEN`

1. All-order compact-support section independence of the complete 4D localizer/readouts.
2. Large-gauge, BMS, zero-mode and boundary-cut dependence.
3. Global foliation/embedding atlas and Gribov sectors.
