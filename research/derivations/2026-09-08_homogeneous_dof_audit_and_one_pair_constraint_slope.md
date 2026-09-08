# Homogeneous DOF audit and one-pair relational constraint slope

**Date:** 2026-09-08

## Purpose

The recent homogeneous passes correctly separated common gauge time from the relative Janus metric history, but they introduced one canonical interpretation that is too strong.

The compact-CMC note exhibited the homogeneous ADM canonical pair

\[
(Q_0,P_0),
\]

and the relational-FLRW note later wrote a parametrized four-dimensional chart

\[
(T,\Pi_T;R,P_R).
\]

Both constructions are algebraically legitimate in suitable enlarged/parametrized models, but **the same strictly homogeneous isotropic ADM gravitational sector does not contain two independent canonical pairs**.  It contains one gravitational canonical pair before imposing the scalar constraint.

This note performs the missing Dirac-count audit, corrects the scope of the recent homogeneous claims, and derives the correct one-pair relational formula.  The result is stronger and simpler:

> one single constrained two-dimensional homogeneous gravitational phase space can encode the two common-clock FLRW histories through two readouts `a(q,p),b(q,p)`.  Whenever
> \[
> T=\tfrac12(\log a+\log b),\qquad
> R=\tfrac12(\log a-\log b)
> \]
> form local coordinates, the one scalar constraint itself determines the gauge-invariant relational slope
> \[
> \boxed{\frac{dR}{dT}=-\frac{C_T}{C_R}}.
> \]

No second pure-gravity homogeneous canonical pair is required.

The Janus time-of-flight target from the preceding dust analysis is exactly realizable as such a one-pair constraint surface.  However that target constraint is still engineered from the published trajectories; deriving it from the strict `ADM/Holst + two own-sheet matter` parent remains the genuine open problem.

---

## 1. Homogeneous isotropic ADM phase-space dimension

Restrict the gravitational ADM symplectic potential to the spatially homogeneous isotropic conformal sector.  The previous compact-CMC calculation gave

\[
\boxed{\Theta_{\rm hom}=P_0\,\delta Q_0,}
\]

with for example

\[
Q_0=\frac13\log\frac{V}{V_*},
\qquad
P_0=2\int_\Sigma p.
\]

Status: previous `PROVED_HERE`.

Therefore the strictly homogeneous isotropic **gravitational** phase space has

\[
\boxed{\dim\mathcal P^{\rm hom}_{\rm grav}=2.}
\]

Status: `PROVED_HERE`.

A regular first-class scalar constraint removes one phase-space dimension by the constraint equation and one further dimension by quotienting its gauge orbit.

Status: `KNOWN_THEOREM` / Dirac counting.

Hence in the matter-free strictly homogeneous isotropic gravitational truncation,

\[
\boxed{
\dim\mathcal P^{\rm hom,red}_{\rm grav}
=2-2=0.
}
\]

Status: `PROVED_HERE` under regularity of the scalar constraint.

This is the standard fact that pure homogeneous isotropic GR does not carry a local propagating gravitational degree of freedom; its scale factor is gauge/constrained unless matter or boundary data supply relational observables.

Status: `KNOWN_THEOREM` / interpretation of the Dirac count.

---

## 2. Scope correction to the compact-CMC homogeneous deck note

The compact-CMC note correctly proved that `(Q_0,P_0)` is a canonical pair contained in the existing ADM phase space and that

\[
j_0(Q_0,P_0)=(-Q_0,+P_0)
\]

is anti-symplectic algebraically.

Status: previous `PROVED_HERE`.

However calling `(Q_0,P_0)` a **reduced homogeneous physical gravitational pair** before quotienting the scalar constraint overcounts the pure-gravity homogeneous sector.

Therefore

\[
\boxed{
\texttt{REFUTED: }(Q_0,P_0)\texttt{ is automatically an independent reduced physical gravitational pair of the strict isotropic ADM sector.}
}
\]

Status: `REFUTED` as an overclaim.

Likewise a four-dimensional purely gravitational chart

\[
\boxed{(T_0,\Pi_0;Q_0,P_0)}
\]

cannot be supplied entirely by the same two-dimensional isotropic ADM gravitational sector without an enlargement of phase space.

Status: `PROVED_HERE` by dimension counting.

Thus

\[
\boxed{
\texttt{REFUTED: the same single 2D isotropic ADM gravitational sector alone supplies both a clock canonical pair and an additional independent reduced gravitational canonical pair.}
}
\]

Status: `REFUTED`.

The CMC and volume clocks remain valid local **gauge charts/gauge conditions** on the same homogeneous gravitational gauge orbit where their FP brackets are nonzero.

Status: previous/current `PROVED_HERE`.

---

## 3. Matter restores relational observables, not a new pure-gravity pair by fiat

When homogeneous matter canonical variables are included, the total minisuperspace phase space is larger.  One scalar constraint still removes two dimensions from the **total** phase space, leaving matter-gravity relational observables.

Status: `KNOWN_THEOREM` / Dirac counting.

A metric quantity such as a scale factor can then evolve relationally with respect to a matter clock or another admissible clock variable even though the pure homogeneous gravitational subsector by itself has no reduced canonical pair.

Status: `KNOWN_THEOREM`.

Therefore the existence of a nontrivial relational Janus history

\[
R(T)
\]

does not by itself prove the existence of an independent pure-gravity canonical pair `(R,P_R)`.

Thus

\[
\boxed{
\texttt{REFUTED: the kinematic identity }a=e^{T+R(T)},\ b=e^{T-R(T)}\texttt{ proves an additional independent pure-gravity pair }(R,P_R).
}
\]

Status: `REFUTED` as an inference.

The relational history itself remains valid.

Status: `PROVED_HERE`.

---

## 4. Correct one-pair homogeneous formulation

Take the actual single two-dimensional homogeneous gravitational phase space on a regular chart,

\[
\boxed{(q,p),\qquad \{q,p\}=1.}
\]

Let the two positive physical homogeneous metric readouts be

\[
\boxed{a=a(q,p)>0,\qquad b=b(q,p)>0.}
\]

Status: construction.

Define common and relative logarithmic readouts

\[
\boxed{
T(q,p):=\frac12\bigl(\log a+\log b\bigr),
}
\]

\[
\boxed{
R(q,p):=\frac12\bigl(\log a-\log b\bigr).
}
\]

Status: definition.

Their Poisson Jacobian is

\[
\boxed{J(T,R):=\{T,R\}.}
\]

Status: definition.

If

\[
\boxed{J\ne0}
\]

on an open patch, then `(T,R)` themselves are valid local coordinates on the **same one canonical pair**, by the inverse function theorem.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

No phase-space enlargement has occurred.

---

## 5. Poisson and symplectic tensors in `(T,R)` coordinates

In the coordinate patch of Section 4, the Poisson bracket is

\[
\boxed{
\{F,G\}
=J(T,R)\bigl(F_TG_R-F_RG_T\bigr).
}
\]

Status: `PROVED_HERE`.

Equivalently the Poisson bivector is

\[
\boxed{
\Pi
=J(T,R)\,\partial_T\wedge\partial_R.
}
\]

Status: `PROVED_HERE`.

The inverse symplectic form is

\[
\boxed{
\Omega
=J(T,R)^{-1}\,dR\wedge dT.
}
\]

Status: `PROVED_HERE` in the convention above.

Thus `T` and `R` need not be a canonical pair with unit bracket; their nonzero bracket is enough to coordinatize the single constrained gravitational pair.

Status: `PROVED_HERE`.

---

## 6. One scalar constraint fixes the relational slope

Let the strict or candidate homogeneous parent scalar constraint, after fixing the matter Dirac/integration data `I_m`, be represented locally as

\[
\boxed{C(T,R;\mathcal I_m)=0.}
\]

Status: local representation / construction.

With parent lapse multiplier `N`, Hamilton's equations give

\[
\boxed{\dot T=NJ\,C_R,}
\]

\[
\boxed{\dot R=-NJ\,C_T.}
\]

Status: `PROVED_HERE`.

On every regular patch where

\[
\boxed{J\ne0,\qquad C_R\ne0,}
\]

the lapse and the Poisson Jacobian cancel from the relational quotient:

\[
\boxed{
\frac{dR}{dT}
=\frac{\dot R}{\dot T}
=-\frac{C_T}{C_R}.
}
\]

Status: `PROVED_HERE`.

This is the correct one-pair homogeneous comparator.

It uses one 2D constrained gravitational pair only; no four-dimensional gravitational chart is required.

Status: `PROVED_HERE`.

---

## 7. Constraint-rescaling invariance

A regular first-class constraint may be replaced locally by

\[
\boxed{\widetilde C=f(T,R,\mathcal I_m)C}
\]

with

\[
\boxed{f\ne0}
\]

without changing its constraint surface or characteristic line field there, up to gauge-parameter rescaling.

Status: `KNOWN_THEOREM`.

On `C=0`,

\[
\widetilde C_T=fC_T,
\qquad
\widetilde C_R=fC_R.
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
-\frac{\widetilde C_T}{\widetilde C_R}
=-\frac{C_T}{C_R}
}
\]

on the constraint surface.

Status: `PROVED_HERE`.

Hence the relational slope is invariant under both lapse choice and nonvanishing constraint rescaling.

Status: `PROVED_HERE`.

This makes it a substantially cleaner homogeneous observable for comparing the strict parent with Janus than raw lapse-dependent Friedmann velocities.

Status: `PROVED_HERE` as a methodological conclusion.

---

## 8. Janus time-of-flight constraint in the same one-pair chart

For the already source-audited target flows

\[
\dot a=v_+(a),
\qquad
\dot b=v_-(b),
\]

define

\[
\boxed{
\mathcal T_+(a)=\int^a\frac{d\alpha}{v_+(\alpha)},
\qquad
\mathcal T_-(b)=\int^b\frac{d\beta}{v_-(\beta)}.
}
\]

Status: definition.

Let

\[
\boxed{a=e^{T+R},\qquad b=e^{T-R}.}
\]

Define the target constraint curve

\[
\boxed{
C_J(T,R)
:=\mathcal T_-(e^{T-R})
-\mathcal T_+(e^{T+R})
-\Delta\tau.
}
\]

Status: construction from the target histories.

Introduce the logarithmic velocities

\[
\boxed{u_+(a)=\frac{v_+(a)}a,
\qquad
u_-(b)=\frac{v_-(b)}b.}
\]

Status: definition.

Direct differentiation gives

\[
\boxed{
(C_J)_T
=\frac1{u_-}-\frac1{u_+},
}
\]

and

\[
\boxed{
(C_J)_R
=-\left(\frac1{u_-}+\frac1{u_+}\right).
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
-\frac{(C_J)_T}{(C_J)_R}
=
\frac{u_+-u_-}{u_++u_-}.
}
\]

Status: `PROVED_HERE`.

This is exactly the relational Janus target obtained independently by taking the ratio of the two common-clock scale-factor equations.

Status: `PROVED_HERE`.

Thus one constrained two-dimensional homogeneous gravitational pair is kinematically sufficient to encode the target pair of FLRW histories.

Status: `PROVED_HERE`.

---

## 9. Important scope: this is not yet strict-parent representability

The constraint

\[
C_J=\mathcal T_--\mathcal T_+-\Delta\tau
\]

was engineered from the desired Janus target trajectories.

Status: `PROVED_HERE`.

It has **not** been derived from

\[
\boxed{
C_{\rm strict}
=C_G+C_+^m+\widehat C_-^m
}
\]

with the project's strict requirements:

- one undeformed parent ADM/Holst gravitational sector at the declared order;
- two independent own-sheet minimally coupled matter sectors;
- one parent Diff/HDA;
- cross-sources from chain rule;
- fixed reference-leaf/FP geometric descriptor;
- no direct cross-matter scalar;
- no extra propagating gravitational pair.

Status: `OPEN`.

Therefore the existence of `C_J` proves only **one-pair constrained kinematic realizability**, not a Born--Janus completion.

Status: `PROVED_HERE` as a scope statement.

---

## 10. Exact deck condition on the one-pair Poisson structure

Let the sheet exchange act in the relational chart as

\[
\boxed{j(T,R)=(T,-R).}
\]

Status: construction.

Using

\[
\Omega=J(T,R)^{-1}dR\wedge dT,
\]

we have

\[
j^*\Omega
=-J(T,-R)^{-1}dR\wedge dT.
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{j^*\Omega=-\Omega}
\]

iff

\[
\boxed{J(T,-R)=J(T,R).}
\]

Status: `PROVED_HERE`.

Thus the anti-symplectic deck requires the Poisson Jacobian `{T,R}` to be deck-even; it does **not** require a second canonical pair.

Status: `PROVED_HERE`.

---

## 11. Deck covariance of the target constraint with sheet-label exchange

Write the target constraint with explicit sheet data as

\[
\boxed{
C_J[T,R;\mathcal I_+,\mathcal I_-,\Delta\tau]
=\mathcal T_-[e^{T-R};\mathcal I_-]
-\mathcal T_+[e^{T+R};\mathcal I_+]
-\Delta\tau.
}
\]

Status: definition.

Under the simultaneous operation

\[
\boxed{
R\mapsto-R,
\qquad
\mathcal I_+\leftrightarrow\mathcal I_-,
\qquad
\Delta\tau\mapsto-\Delta\tau,
}
\]

we obtain algebraically

\[
\boxed{
C_J[T,-R;\mathcal I_-,\mathcal I_+,-\Delta\tau]
=-C_J[T,R;\mathcal I_+,\mathcal I_-,\Delta\tau]
}
\]

provided the time-of-flight functions are exchanged with the sheet labels.

Status: `PROVED_HERE` conditional on the stated label exchange.

Whether the published Janus/JSG parameter grading implements precisely this exchange, including the physical meaning of `Delta tau`, remains

\[
\boxed{\texttt{OPEN}.}
\]

Status: `OPEN`.

---

## 12. Anti-symplectic odd constraint gives an even gauge tangent

For an anti-symplectic diffeomorphism `j`, Hamiltonian vector fields transform as

\[
\boxed{j_*X_C=-X_{C\circ j^{-1}}.}
\]

Status: `KNOWN_THEOREM`.

If `j^2=I` and

\[
\boxed{C\circ j=-C,}
\]

then

\[
\boxed{j_*X_C=X_C.}
\]

Status: `PROVED_HERE`.

Thus the gauge-orbit tangent is deck-even while the relative coordinate `R` is deck-odd, exactly the grading required by the reference-leaf construction.

Status: `PROVED_HERE`.

This is a cleaner homogeneous realization of the previously established `gauge-even / physical-odd` structure than introducing an additional clock canonical pair by hand.

Status: `PROVED_HERE`.

---

## 13. Scope correction to the cross-sheet KG determinant theorem

The cross-sheet KG determinant theorem explicitly assumed that its variables `(Q,P)` are **horizontal/reduced physical gravitational coordinates** on the normalized slice.

Status: previous theorem assumption.

The single isotropic ADM pair `(q,p)` before imposing the scalar constraint is instead the full constrained homogeneous gravitational gauge pair; after one regular scalar constraint its pure-gravity reduced dimension is zero.

Status: `PROVED_HERE`.

Therefore the theorem cannot be applied without modification to conclude

\[
\boxed{\{a,b\}=0}
\]

for arbitrary readouts on the entire unreduced two-dimensional homogeneous gravitational constraint phase space.

Thus

\[
\boxed{
\texttt{REFUTED: the horizontal KG determinant theorem directly forces }\{a,b\}=0\texttt{ on the entire single homogeneous gauge pair before scalar reduction.}
}
\]

Status: `REFUTED` as an overextension.

The determinant theorem itself remains valid in its declared horizontal/reduced class.

Status: `PROVED_HERE` as scope preservation.

In fact a nonzero full-pair bracket

\[
\{T,R\}=J\ne0
\]

is precisely what permits `(T,R)` to coordinatize the **same one constrained pair** and encode a nontrivial gauge trajectory.  It does not imply an extra propagating homogeneous graviton.

Status: `PROVED_HERE`.

---

## 14. Revised interpretation of the recent homogeneous sequence

The recent results should now be read as follows.

- The zero-mode CMC/volume analysis correctly establishes regular homogeneous gauge charts on broad compact cosmological patches.
  Status: previous `PROVED_HERE`.
- The common/relative FLRW decomposition and explicit dust relational equation are correct kinematics.
  Status: previous/current `PROVED_HERE`.
- The four-dimensional purely gravitational interpretation `(T,Pi_T;R,P_R)` is not justified by the strict one-pair isotropic ADM truncation.
  Status: `REFUTED` as a strict-sector interpretation.
- The rank-two phase-space time-of-flight model remains a mathematically valid enlarged/parametrized toy, but it is not necessary for the strict homogeneous one-pair problem.
  Status: `PROVED_HERE` / scope correction.
- The fixed-time involution no-go remains valid only for the narrower time-independent algebraic-conjugacy class.
  Status: previous `PROVED_HERE` conditional theorem.
- The horizontal cross-KG determinant theorem remains valid only on an actual reduced physical horizontal pair.
  Status: previous theorem / scope correction.

---

## 15. The sharp homogeneous falsifier

Let the actual homogeneous truncation of the strict parent define a regular scalar constraint

\[
\boxed{
C_{\rm strict}(T,R;\mathcal I_m)=0
}
\]

on a patch where `(T,R)` are coordinates on the same one gravitational pair.

Status: `CONJECTURE` / target representation to derive.

Its relational prediction is

\[
\boxed{
F_{\rm parent}(T,R;\mathcal I_m)
:=\frac{dR}{dT}
=-\frac{(C_{\rm strict})_T}{(C_{\rm strict})_R}.
}
\]

Status: `PROVED_HERE` conditional on the local representation.

The published/source-audited Janus dust target gives

\[
\boxed{
F_{\rm Janus}(T,R)
=\frac{u_+-u_-}{u_++u_-},
}
\]

with the explicit `u_+,u_-` already derived from the Janus dust equations.

Status: previous `PROVED_HERE` from `SOURCE_JANUS` input.

Therefore the decisive homogeneous comparison is

\[
\boxed{
F_{\rm parent}\stackrel{?}{=}F_{\rm Janus}.
}
\]

Status: `OPEN`.

Because `F_parent` is invariant under lapse choice and nonvanishing rescaling of the scalar constraint, a mismatch cannot be dismissed as a trivial time-reparametrization artifact.

Status: `PROVED_HERE`.

A mismatch that remains after the allowed canonical redefinitions, sheet descriptor pull-over and reference-leaf construction would be a genuine homogeneous no-go for the strict one-parent completion.

Status: `OPEN` / falsification criterion.

Conversely an exact match would solve the finite-amplitude homogeneous branch at the constraint-curve level **without adding a second homogeneous gravitational pair**; full field-theory HDA, constraint rank away from minisuperspace, stability and QFT would still remain.

Status: `OPEN`.

---

## 16. Predictivity warning

For an unrestricted single regular constraint, one may always engineer locally a zero set whose characteristic curve matches a prescribed one-dimensional target history.

Status: `KNOWN_THEOREM` / local constrained-Hamiltonian flexibility.

Therefore the mere existence of `C_J` is not predictive.

Status: `PROVED_HERE`.

The only meaningful next test is **strict representability** by the geometrically fixed Born--Janus parent class, not further arbitrary minisuperspace fitting.

Status: `PROVED_HERE` as research-selection conclusion.

---

## Claim-status summary

- `PROVED_HERE`: the strictly homogeneous isotropic ADM gravitational sector has one canonical pair before scalar reduction.
- `KNOWN_THEOREM`: one regular first-class scalar constraint removes two phase-space dimensions.
- `PROVED_HERE`: the matter-free homogeneous isotropic pure-gravity reduced phase-space dimension is therefore zero.
- `REFUTED`: `(Q_0,P_0)` is automatically an additional reduced physical homogeneous gravitational pair after imposing the scalar constraint.
- `REFUTED`: a purely gravitational 4D chart `(T,Pi_T;Q_0,P_0)` can be supplied by the same single 2D isotropic ADM gravitational sector without enlargement.
- `REFUTED`: the kinematic relational history `R(T)` proves an independent pure-gravity pair `(R,P_R)`.
- `PROVED_HERE`: if `J={T,R} != 0`, `(T,R)` are local coordinates on the same one homogeneous gravitational pair.
- `PROVED_HERE`: for one scalar constraint `C(T,R)=0`, the relational slope is `dR/dT=-C_T/C_R` on every regular patch.
- `PROVED_HERE`: this slope is invariant under lapse choice and nonvanishing constraint rescaling.
- `PROVED_HERE`: the Janus time-of-flight constraint `C_J=T_- - T_+ - Delta tau` gives exactly `(u_+-u_-)/(u_++u_-)` without a second gravitational pair.
- `PROVED_HERE`: `j(T,R)=(T,-R)` is anti-symplectic iff `{T,R}` is even under `R -> -R`.
- `PROVED_HERE`: with sheet-label exchange and `Delta tau -> -Delta tau`, the target time-of-flight constraint is deck-odd algebraically.
- `PROVED_HERE`: anti-symplectic deck plus deck-odd scalar constraint yields a deck-even Hamiltonian gauge tangent.
- `REFUTED`: the horizontal cross-KG determinant theorem can be applied unchanged to the entire unreduced one-pair homogeneous gauge sector to force `{a,b}=0`.
- `OPEN`: derive the actual strict homogeneous constraint `C_strict(T,R;I_m)` and test `-C_T/C_R = F_Janus`.
