# Bondi/BMS flux balance requires null-time reversal

**Date:** 2026-09-04

## Executive result

The current reduced Born-Janus architecture assigns different parities to asymptotic charges:

\[
\boxed{P^\mu\ \text{odd},\qquad J^{\mu\nu}\ \text{even}}
\]

under the PT component of the published Janus Symplectic Group.

The hard radiative sector is anti-symplectic, while the BMS/Poincare charge block is symplectic. The next question is whether this grading is compatible with Bondi/Wald-Zoupas flux-balance laws.

It is, but only if the sheet correspondence reverses the orientation of null time.

Let any charge satisfy a local balance law

\[
\boxed{\frac{dQ}{du}=-\Phi.}
\]

Suppose the sheet map acts by

\[
\boxed{u_-=-u_+,}
\]

and

\[
\boxed{Q_-(u_-)=\epsilon_Q Q_+(-u_-),\qquad \epsilon_Q=\pm1.}
\]

Then covariance of the balance law forces

\[
\boxed{\Phi_-(u_-)=-\epsilon_Q\Phi_+(-u_-).}
\]

Therefore:

- odd charges (`epsilon_Q=-1`) require **even** flux density;
- even charges (`epsilon_Q=+1`) require **odd** flux density.

This is exactly compatible with the minimal Bondi transformation

\[
\boxed{C^-_{AB}(u_-,x)=-A^*C^+_{AB}(-u_-,x),}
\]

where `A` is the angular antipodal/PT pullback. The Bondi news then obeys

\[
\boxed{N^-_{AB}(u_-,x)=+A^*N^+_{AB}(-u_-,x).}
\]

Hence the positive gravitational energy flux density

\[
N_{AB}N^{AB}
\]

is even, as required for the odd translation four-charge.

Conversely, if one insists on a future-orientation-preserving map

\[
u_-=u_+,
\]

while keeping `P^mu` odd and the standard positive Bondi energy flux on both sheets, the mass-loss law is inconsistent for every radiating solution.

Thus:

\[
\boxed{
\texttt{REFUTED: a future-orientation-preserving asymptotic sheet map can realize }P^\mu\texttt{ odd with the same-sign positive Bondi flux on both sheets.}
}
\]

The null-time reversal is not optional; it is required by flux balance.

A related subtlety is that an endpoint shear/soft-frame coordinate can be odd while the **chronological memory difference** between corresponding histories is even. If

\[
C_-(u_-)=-C_+(-u_-),
\]

then for the corresponding chronological intervals

\[
[u_1,u_2]_+\longleftrightarrow[-u_2,-u_1]_-,
\]

one gets

\[
\boxed{\Delta C_- = \Delta C_+.}
\]

So “soft coordinate odd” and “memory transition even” are not contradictory.

This makes the global object naturally arrow-reversing: a radiative history from one cut to a later cut is sent to a history between the transformed cuts with reversed boundary-time orientation. That is more naturally described as a contravariant/groupoid involution than as an ordinary same-oriented canonical deck.

---

## 1. Source status

The following standard facts are used as external theorems:

- the Bondi news tensor characterizes gravitational radiation at null infinity;
- Wald-Zoupas charges satisfy a cut-to-cut flux-balance relation;
- the gravitational translation-energy flux contains the positive quadratic news term;
- BMS charges/fluxes are covariantly defined on null infinity.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Primary/derivational references used for conventions:

- R. M. Wald and A. Zoupas, *A General Definition of Conserved Quantities in General Relativity and Other Theories of Gravity*, Phys. Rev. D 61 (2000) 084027.
- A. M. Grant, K. Prabhu and I. Shehzad, *The Wald-Zoupas prescription for asymptotic charges at null infinity in general relativity*, Class. Quantum Grav. 39 (2022) 085002, arXiv:2105.05919.

Grant-Prabhu-Shehzad give the cut-to-cut relation

\[
\mathcal F[\xi;\Delta\mathscr I]
=\mathcal Q[\xi;S_2]-\mathcal Q[\xi;S_1]
\]

and define the news covariantly as the null-time derivative of shear in a Bondi frame.

The Janus charge parity

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}
\]

is `SOURCE_JANUS` from the 2024 Janus Symplectic Group paper.

The compatibility statements below are our derivations.

---

## 2. Abstract balance-parity theorem

Take a scalar charge component `Q(u)` satisfying

\[
\boxed{Q'(u)=-\Phi(u).}
\]

Status: abstraction of the standard balance law.

Let the sheet/time correspondence be

\[
\boxed{\tau:u_-\mapsto u_+=-u_-.}
\]

and suppose

\[
\boxed{Q_-(u_-)=\epsilon_Q Q_+(\tau u_-).}
\]

Differentiate with respect to `u_-`:

\[
\begin{aligned}
Q_-'(u_-)
&=\epsilon_Q Q_+'(-u_-)(-1)\\
&=-\epsilon_Q[-\Phi_+(-u_-)]\\
&=\epsilon_Q\Phi_+(-u_-).
\end{aligned}
\]

But the minus-sheet balance law requires

\[
Q_-'(u_-)=-\Phi_-(u_-).
\]

Therefore

\[
\boxed{\Phi_-(u_-)=-\epsilon_Q\Phi_+(-u_-).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This formula is independent of the detailed form of the flux.

---

## 3. Translation sector

For the JSG translation four-charge,

\[
\boxed{\epsilon_P=-1.}
\]

Status: `SOURCE_JANUS`.

Hence the balance-parity theorem gives

\[
\boxed{\Phi_P^-(u_-)=+\Phi_P^+(-u_-).}
\]

Status: `PROVED_HERE`.

Thus translation-energy/momentum flux must be even under the orientation-reversing sheet map.

For the energy component in vacuum GR, the hard Bondi flux density is quadratic in the news,

\[
\boxed{\Phi_E^{grav}\propto N_{AB}N^{AB}\ge0,}
\]

up to standard normalization conventions.

Status: `KNOWN_THEOREM`.

Matter adds the corresponding null energy flux term when present.

Status: `KNOWN_THEOREM`.

Therefore the translation sector is compatible if the news and positive matter flux are even under the sheet/time correspondence.

---

## 4. Shear and news parity

Let `A` denote the angular PT/antipodal pullback on the celestial two-sphere.

Take the minimal shear transformation

\[
\boxed{
C^-_{AB}(u_-,x)
=-A^*C^+_{AB}(-u_-,x).
}
\]

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as the nonlinear global asymptotic sheet transformation; it is the natural extension of the already-derived odd soft/frame coordinate and hard configuration grading.

Since in Bondi gauge

\[
N_{AB}=\partial_u C_{AB}
\]

(up to conventional factor normalizations), differentiation gives

\[
\begin{aligned}
N^-_{AB}(u_-)
&=\partial_{u_-}\left[-A^*C^+_{AB}(-u_-)\right]\\
&=+A^*N^+_{AB}(-u_-).
\end{aligned}
\]

Therefore

\[
\boxed{N^-_{AB}=+A^*N^+_{AB}\circ\tau.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

conditional on the shear transformation.

Because the antipodal map is an isometry of the unit sphere,

\[
\boxed{
N^-_{AB}N_-^{AB}
=A^*(N^+_{AB}N_+^{AB})\circ\tau.
}
\]

Thus the gravitational energy flux is even.

Status: `PROVED_HERE`.

This is precisely the parity required by the odd JSG translation charge.

---

## 5. Integrated cut-to-cut balance

Let the plus history run chronologically from

\[
u_1<u_2.
\]

The corresponding chronological minus interval is

\[
\boxed{-u_2<-u_1.}
\]

For an odd charge,

\[
Q_-(-u)= -Q_+(u).
\]

Therefore

\[
\begin{aligned}
Q_-(-u_1)-Q_-(-u_2)
&=-Q_+(u_1)+Q_+(u_2)\\
&=Q_+(u_2)-Q_+(u_1).
\end{aligned}
\]

Status: `PROVED_HERE`.

For an even flux density,

\[
\begin{aligned}
\int_{-u_2}^{-u_1}du_-\,\Phi_-(u_-)
&=\int_{-u_2}^{-u_1}du_-\,\Phi_+(-u_-)\\
&=\int_{u_1}^{u_2}du_+\,\Phi_+(u_+).
\end{aligned}
\]

Status: `PROVED_HERE`.

Hence the same signed balance equation holds on the two corresponding histories.

---

## 6. Orientation-preserving no-go

Now suppose instead that one identifies future-oriented cuts with

\[
\boxed{u_-=u_+=u}
\]

while maintaining the odd translation charge

\[
Q_-(u)=-Q_+(u).
\]

Differentiate:

\[
Q_-'(u)=-Q_+'(u)=+\Phi_+(u).
\]

But the minus mass-loss law requires

\[
Q_-'(u)=-\Phi_-(u).
\]

Therefore

\[
\boxed{\Phi_-(u)=-\Phi_+(u).}
\]

Status: `PROVED_HERE`.

For the standard positive gravitational energy flux

\[
\Phi_E\propto N^2\ge0
\]

on each sector, this is impossible for nonzero radiation if both sectors retain the same healthy-sign gravitational/matter flux convention.

Therefore:

\[
\boxed{
\texttt{REFUTED: future-orientation-preserving sheet identification + odd Bondi four-momentum + same-sign positive hard energy flux on both sheets.}
}
\]

The minimal hypothesis to change is the orientation-preserving identification.

---

## 7. Lorentz-charge sector

For the JSG Lorentz/angular-momentum charge,

\[
\boxed{\epsilon_J=+1.}
\]

Status: `SOURCE_JANUS`.

The balance-parity theorem gives

\[
\boxed{\Phi_J^-(u_-)=-\Phi_J^+(-u_-).}
\]

Status: `PROVED_HERE`.

Thus Lorentz/angular-momentum flux must be odd under the combined sheet/time reversal.

This is structurally natural because the gravitational Lorentz flux is built from terms containing one radiative-time derivative and one shear/angular structure, schematically

\[
C\,N,
\qquad
N\,D C,
\qquad
\text{and angular derivatives / improvement terms}.
\]

With

\[
C\ \text{odd},\qquad N\ \text{even},
\]

such bilinear terms are odd after antipodal transport.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for this schematic parity class; a full convention-by-convention Wald-Zoupas Lorentz-flux audit remains `OPEN`.

The general covariant WZ balance law itself is consistent with the required parity once the PT transformation of the BMS generator is included.

Status: `KNOWN_THEOREM` + `PROVED_HERE` application.

---

## 8. Supertranslations

The project extension of the JSG grading takes supertranslation charges to be odd:

\[
\boxed{Q_f^-=-Q_{A^*f}^+\circ\tau.}
\]

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as the BMS extension; its algebraic consistency was previously `PROVED_HERE`.

The balance theorem then requires supertranslation flux to be even.

The hard news-squared term is even.

The soft term is linear in the news with sphere derivatives acting on the transported supertranslation parameter. Because the antipodal pullback is a sphere isometry and the news is even, the soft flux has the same required transported parity.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

at the level of the standard Bondi/WZ tensor structure, modulo convention-dependent overall signs in the definition of `Q_f` and `F_f`.

Thus no new BMS flux-parity obstruction is found in the supertranslation sector.

---

## 9. Endpoint soft coordinate versus memory difference

The local soft/corner Darboux argument gave an odd soft coordinate conjugate to an odd supertranslation charge:

\[
\boxed{C_f\mapsto-C_f.}
\]

Status: prior `PROVED_HERE` locally.

At the level of an asymptotic shear field, assume

\[
C_-(u_-)=-C_+(-u_-).
\]

For corresponding chronological intervals,

\[
[u_1,u_2]_+\leftrightarrow[-u_2,-u_1]_-,
\]

the memory difference is

\[
\begin{aligned}
\Delta C_-
&=C_-(-u_1)-C_-(-u_2)\\
&=-C_+(u_1)+C_+(u_2)\\
&=\Delta C_+.
\end{aligned}
\]

Hence

\[
\boxed{\Delta C_- = \Delta C_+.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

conditional on the endpoint shear transformation.

Therefore:

\[
\boxed{
\text{endpoint soft/frame variable odd}\quad\not\Rightarrow\quad\text{chronological memory transition odd}.
}
\]

The two signs differ because the sheet map also reverses the order of the endpoints.

This corrects any earlier informal wording that treated “soft memory” without distinguishing a cut variable from a cut-to-cut memory observable.

---

## 10. Arrow reversal and groupoid interpretation

Represent a radiative history as an oriented arrow

\[
\boxed{\gamma:S_1\to S_2}
\]

between null-infinity cuts with `u_1<u_2`.

The sheet/time map sends it naturally to

\[
\boxed{J\gamma:J_B(S_2)\to J_B(S_1),}
\]

because the chronological order is reversed under `u\mapsto-u`.

Status: `PROVED_HERE` from the time-orientation reversal.

For composable histories

\[
\gamma_1:S_1\to S_2,
\qquad
\gamma_2:S_2\to S_3,
\]

one obtains

\[
\boxed{
J(\gamma_2\circ\gamma_1)
=J\gamma_1\circ J\gamma_2.
}
\]

Status: `PROVED_HERE`.

Thus the boundary-time sheet operation is naturally **contravariant / order-reversing** on the history category.

This provides a concrete reason the global Born-Janus structure has repeatedly appeared groupoid-like rather than as one ordinary phase-space involution.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the local history-arrow property; existence of a complete global symplectic groupoid remains `CONJECTURE`.

---

## 11. Relation to PT and cross-boundary Moller maps

The required orientation reversal is exactly what one expects from a PT-type transformation at null infinity.

Status: `KNOWN_THEOREM` qualitatively / `SOURCE_JANUS` for the PT grading itself.

It is also compatible with the project’s hard cross-Moller construction, which already relates retarded and advanced boundary data rather than treating the sheet map as a same-oriented instantaneous transformation.

Status: prior `PROVED_HERE`.

Whether the global geometric realization should be written explicitly as

\[
\mathscr I^+_+\leftrightarrow\mathscr I^-_-
\]

or as a reversal of each sheet’s own oriented null-time coordinate depends on the eventual global completion.

Status:

\[
\boxed{\texttt{CONJECTURE / OPEN}}.
\]

The invariant result is only that the **charge-flow orientation must reverse**.

---

## 12. Current verdict

The Bondi/BMS flux-balance test does **not** refute the charge-base/fibered Born-Janus architecture.

Instead it fixes an additional structural requirement:

\[
\boxed{
\text{sheet exchange must reverse null-time orientation on radiative charge-flow arrows.}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the standard positive Bondi-flux and JSG charge-parity assumptions.

The precise no-go is:

\[
\boxed{
\texttt{REFUTED: same-oriented future-to-future sheet map with }P^\mu\texttt{ odd and positive even Bondi hard flux.}
}
\]

The next test should formulate the charge-base construction as a moment-map/fixed-charge reduction and ask whether the orientation-reversing history arrows compose consistently with symplectic reduction and flux-induced changes of the moment-map level.