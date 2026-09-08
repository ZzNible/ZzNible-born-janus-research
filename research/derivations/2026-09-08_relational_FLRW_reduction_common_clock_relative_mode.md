# Relational FLRW reduction: common clock + one relative physical mode

**Date:** 2026-09-08

## Purpose

The previous pass corrected an over-strong homogeneous no-go by restoring the distinction between the **even gauge-time direction** and the **odd reduced physical deck direction**.  This note makes that correction constructive and canonical.

The central result is elementary but structurally important:

> two positive FLRW scale-factor histories sharing one chronological marker contain, modulo common time reparametrization, only one independent relational history.  On every patch where the logarithmic common expansion is monotone, one may choose it as the gauge clock and write
> \[
> a=e^{T+R(T)},\qquad b=e^{T-R(T)}.
> \]
> The single function `R(T)` is the relative physical cosmological mode; `T` is the common gauge clock.

Thus the existence of two Janus scale factors does **not** by itself require two gravitational physical canonical pairs or a rank-two horizontal metric readout.  The exact reduced deck is simply `R -> -R` at fixed `T`.

For any pair of regular autonomous target laws `dot a=v_+(a)`, `dot b=v_-(b)`, the two equations reduce exactly to one first-order relational ODE for `R(T)` plus one clock-rate equation.  Applied to the source-audited Janus dust branch, this gives an explicit one-mode relational equation.

This is still not a derivation from the strict ADM/Holst parent.  It identifies the **correct homogeneous target** that the parent scalar constraint must reproduce.

---

## 1. Common/relative logarithmic variables

Let

\[
\boxed{a(t)>0,\qquad b(t)>0}
\]

be two smooth FLRW scale-factor histories written with the same chronological parameter `t`.

Status: setup; the existence of a common marker for the published Janus histories is `SOURCE_JANUS`.

Define

\[
\boxed{
C(t):=\frac12\bigl(\log a(t)+\log b(t)\bigr),
}
\]

\[
\boxed{
R(t):=\frac12\bigl(\log a(t)-\log b(t)\bigr).
}
\]

Status: definition.

Then exactly

\[
\boxed{
a(t)=e^{C(t)+R(t)},
\qquad
b(t)=e^{C(t)-R(t)}.}
\]

Status: `PROVED_HERE`.

The common/relative split is unique once the positive branches of `a,b` are fixed.

Status: `PROVED_HERE`.

---

## 2. One common time reparametrization removes one history

Assume on an interval `I`

\[
\boxed{\dot C(t)\ne0.}
\]

Then `C:I -> C(I)` is locally invertible.

Status: `KNOWN_THEOREM` / inverse function theorem.

Choose the gauge clock

\[
\boxed{T:=C(t).}
\]

Let `t=t(T)` denote the inverse function and define

\[
\boxed{\mathcal R(T):=R(t(T)).}
\]

Then the same two histories become

\[
\boxed{
a(T)=e^{T+\mathcal R(T)},
\qquad
b(T)=e^{T-\mathcal R(T)}.}
\]

Status: `PROVED_HERE`.

Therefore, modulo the choice of common time parameter, the pair `(a,b)` is encoded by a **single relational function** `mathcal R(T)`.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED: two positive FLRW scale-factor histories sharing one common clock require two independent physical configuration histories.}
}
\]

Status: `REFUTED` as a kinematical necessity claim.

---

## 3. Exact deck in relational variables

Define the homogeneous deck on the clock/relative variables by

\[
\boxed{j(T,R)=(T,-R).}
\]

Status: construction.

Then

\[
\boxed{a\circ j=b,
\qquad b\circ j=a.}
\]

Status: `PROVED_HERE`.

Thus the exact sheet exchange acts on the relative variable while leaving the common gauge clock fixed.

Status: `PROVED_HERE`.

This is the homogeneous scalar version of the project's established local grading

\[
\boxed{\text{gauge directions even},\qquad\text{physical relative directions odd}.}
\]

Status: previous/current `PROVED_HERE`.

No time-independent algebraic relation `b=F(a)` follows unless `R` happens to be a function of `a` alone in the chosen gauge.

Status: `PROVED_HERE`.

---

## 4. Canonical realization with no extra physical pair

Introduce a parametrized canonical chart

\[
\boxed{(T,\Pi_T;R,P_R)}
\]

with

\[
\boxed{\Omega=d\Pi_T\wedge dT+dP_R\wedge dR.}
\]

Status: standard parametrized canonical construction.

A single first-class scalar constraint removes the clock pair from the physical count.

Status: `KNOWN_THEOREM` / Dirac counting under regularity.

For example a deparametrized form

\[
\boxed{\mathcal C=\Pi_T+H_{rel}(T,R,P_R;\text{matter})\approx0}
\]

has one physical gravitational canonical pair `(R,P_R)` before the remaining full-field gauge constraints are restored.

Status: `KNOWN_THEOREM` in the finite-dimensional parametrized model; use as structural target only.

The anti-symplectic lift

\[
\boxed{
\mathcal J(T,\Pi_T;R,P_R)
=(T,-\Pi_T;-R,+P_R)
}
\]

satisfies

\[
\boxed{\mathcal J^*\Omega=-\Omega.}
\]

Status: `PROVED_HERE`.

Thus this reduction matches the reference-leaf anti-symplectic grading already constructed in the field-theory patch.

Status: `PROVED_HERE`.

---

## 5. Exact reduction of arbitrary autonomous target flows

Suppose the target histories obey

\[
\boxed{\dot a=v_+(a),
\qquad
\dot b=v_-(b)}
\]

on a regular branch.

Status: definition of target class.

Define logarithmic Hubble rates

\[
\boxed{u_+(a):=\frac{v_+(a)}a,
\qquad
u_-(b):=\frac{v_-(b)}b.}
\]

Status: definition.

From the common/relative variables,

\[
\boxed{\dot C=\frac12(u_++u_-),}
\]

\[
\boxed{\dot R=\frac12(u_+-u_-).}
\]

Status: `PROVED_HERE`.

On every patch where

\[
\boxed{u_++u_-\ne0,}
\]
we may use `T=C` as clock and obtain

\[
\boxed{
\frac{dR}{dT}
=\frac{u_+(e^{T+R})-u_-(e^{T-R})}
{u_+(e^{T+R})+u_-(e^{T-R})}.
}
\]

Status: `PROVED_HERE`.

The original common chronological rate is reconstructed from

\[
\boxed{
\frac{dT}{dt}
=\frac12\left[
 u_+(e^{T+R})+u_-(e^{T-R})
\right].
}
\]

Status: `PROVED_HERE`.

Therefore the original **two** first-order target equations are exactly equivalent, on the regular patch, to:

1. one relational ODE for `R(T)`;
2. one gauge-clock rate equation.

Status: `PROVED_HERE`.

This is the precise sense in which one physical homogeneous pair is sufficient kinematically.

---

## 6. Source-audited Janus dust specialization

For the observational `E<0` dust branch, the previous primary-source sign audit gave

\[
\boxed{
v_+(a)=C_+\sqrt{1-\frac Aa},
\qquad
v_-(b)=C_-\sqrt{1+\frac Bb},}
\]

with

\[
\boxed{A>0,
\quad B>0,
\quad C_+>0,
\quad C_->0}
\]

on the regular expanding domain `a>A,b>0`.

Status: previous `PROVED_HERE` derived from `SOURCE_JANUS` acceleration equations.

Hence

\[
\boxed{
 u_+(T,R)
=C_+e^{-(T+R)}
\sqrt{1-Ae^{-(T+R)}},
}
\]

\[
\boxed{
 u_-(T,R)
=C_-e^{-(T-R)}
\sqrt{1+Be^{-(T-R)}}.
}
\]

Status: `PROVED_HERE`.

The exact dust relational equation is therefore

\[
\boxed{
\frac{dR}{dT}
=
\frac{
C_+e^{-(T+R)}\sqrt{1-Ae^{-(T+R)}}
-
C_-e^{-(T-R)}\sqrt{1+Be^{-(T-R)}}
}{
C_+e^{-(T+R)}\sqrt{1-Ae^{-(T+R)}}
+
C_-e^{-(T-R)}\sqrt{1+Be^{-(T-R)}}
}.
}
\]

Status: `PROVED_HERE`.

The common chronological rate is

\[
\boxed{
\frac{dT}{dt}
=\frac12\left[
C_+e^{-(T+R)}\sqrt{1-Ae^{-(T+R)}}
+C_-e^{-(T-R)}\sqrt{1+Be^{-(T-R)}}
\right].
}
\]

Status: `PROVED_HERE`.

No second physical homogeneous coordinate is required to encode this exact target branch.

Status: `PROVED_HERE` kinematically.

---

## 7. Local existence and monotonicity domain

The right-hand side of the relational dust ODE is smooth wherever

\[
\boxed{e^{T+R}>A}
\]

and the denominator is nonzero.

On the expanding branch both `u_+` and `u_-` are positive, so

\[
\boxed{u_++u_->0.}
\]

Status: `PROVED_HERE`.

Therefore the common logarithmic clock `T=C` is strictly increasing on that branch.

Status: `PROVED_HERE`.

The relational ODE then has a unique local solution for every admissible initial value.

Status: `KNOWN_THEOREM` / Picard--Lindelof.

Thus the gauge-clock reduction is not merely formal on the regular expanding dust branch.

---

## 8. Asymptotic behavior

For large `a,b`,

\[
v_+(a)\to C_+,
\qquad
v_-(b)\to C_-.
\]

Status: `PROVED_HERE` from the dust target laws.

Hence

\[
u_+\sim C_+/a,
\qquad
u_-\sim C_-/b.
\]

With `a=e^{T+R}`, `b=e^{T-R}`,

\[
\boxed{
\frac{dR}{dT}
\sim
\frac{C_+e^{-R}-C_-e^{R}}
{C_+e^{-R}+C_-e^{R}}.
}
\]

Status: `PROVED_HERE`.

The asymptotic fixed relative value satisfies

\[
\boxed{e^{2R_\infty}=\frac{C_+}{C_-},}
\]

so

\[
\boxed{R_\infty=\frac12\log\frac{C_+}{C_-}.}
\]

Status: `PROVED_HERE`.

At this fixed value the two logarithmic Hubble rates coincide asymptotically even though the absolute linear slopes `C_+,C_-` may differ.

Status: `PROVED_HERE`.

This matches the qualitative source statement that the two scale factors approach linear behavior in the common chronological marker; no claim is made here about the exact published normalization of the asymptotic slopes.

Status: source/completion scope statement.

---

## 9. Even/odd matter-source decomposition in a parametrized parent

Now consider a local homogeneous parametrized scalar constraint

\[
\boxed{
\mathcal C
=\Pi_T+H_G(T,R,P_R)
+H_+^m[a_+(T,R),\psi_+]
+\lambda(T,R,P_R)H_-^m[a_-(T,R),\psi_-].
}
\]

Status: construction mirroring the strict parent; not claimed as Janus-published.

Assume the exact deck parities at the common point `R=0`:

\[
\boxed{a_-(T,R)=a_+(T,-R),}
\]

and a deck-even geometric descriptor

\[
\boxed{\partial_R\lambda|_{R=0}=0.}
\]

Status: construction assumptions.

Then

\[
\boxed{\partial_Ta_-|_0=\partial_Ta_+|_0,}
\]

\[
\boxed{\partial_Ra_-|_0=-\partial_Ra_+|_0.}
\]

Status: `PROVED_HERE`.

Therefore the matter part of the gauge-momentum equation

\[
\dot\Pi_T=-\partial_T\mathcal C
\]
contains the **even/sum** combination of the two own-sheet metric responses, while the matter part of the physical relative-momentum equation

\[
\dot P_R=-\partial_R\mathcal C
\]
contains the **odd/difference** combination, modulo the common `lambda_T H_-` clock term and the declared normalization of `lambda`.

Status: `PROVED_HERE`.

Schematically at `lambda=1`,

\[
\boxed{(\dot\Pi_T)_m\sim-(\mathcal S_++\mathcal S_-),}
\]

\[
\boxed{(\dot P_R)_m\sim-(\mathcal S_+-\mathcal S_-),}
\]

where `mathcal S_pm` denotes the metric derivative/stress contraction of the own-sheet matter Hamiltonian.

Status: `PROVED_HERE` as parity decomposition, not as a full FLRW field equation.

This gives a canonical mechanism by which the common embedding/gauge sector can respond to source sums while the single physical relative mode carries the Janus source difference.

Status: `PROVED_HERE` structurally / `CONJECTURE` as the full Janus cosmological mechanism.

---

## 10. Why the determinant KG theorem is no longer a cosmological contradiction

The cross-sheet KG determinant theorem constrains the **horizontal reduced** readout map in one canonical physical pair.

Status: previous theorem.

The relational representation requires only one horizontal variable `R`; the second apparent scale-factor direction is the gauge clock `T`.

Status: `PROVED_HERE`.

Thus horizontal rank one is exactly what the relational reduction predicts.

Therefore

\[
\boxed{
\texttt{REFUTED: the KG determinant rank-one result is in tension with the mere existence of two Janus FLRW scale factors.}
}
\]

Status: `REFUTED` as an inference.

The theorem remains a restriction against **additional physical momentum dependence** that would make `(a,b)` rank two on the reduced horizontal phase space.

Status: scope correction.

---

## 11. What remains genuinely dynamical

The relational reduction is exact kinematics.  It does **not** show that the strict one-parent constraint generates the dust relational vector field

\[
\boxed{\frac{dR}{dT}=F_{dust}(T,R).}
\]

Status: `OPEN`.

The sharp homogeneous completion problem is now:

> derive the relational Hamiltonian `H_rel(T,R,P_R;matter)` from the homogeneous truncation of the strict parent `C_G+C_+^m+\widehat C_-^m`, and determine whether its constrained Hamilton equations reproduce the source-audited `F_dust(T,R)` above for the published branch.

Status: `OPEN`.

This target is stronger and cleaner than comparing two raw scale-factor histories independently because common time reparametrization has already been quotiented correctly.

Status: `PROVED_HERE` as research-design conclusion.

---

## 12. Minimal falsifier for the next pass

Let the strict homogeneous parent, after choosing the common clock `T`, induce a relational vector field

\[
\boxed{\frac{dR}{dT}=F_{parent}(T,R;\mathcal I_m),}
\]

where `mathcal I_m` denotes the independent conserved matter data.

Status: definition.

The source-audited Janus target provides an explicit

\[
\boxed{F_{Janus}(T,R;E,C_\pm,A,B).}
\]

Status: `PROVED_HERE` above from the published dust sign structure.

A mismatch

\[
\boxed{F_{parent}\ne F_{Janus}}
\]

that cannot be removed by a nonvanishing clock reparametrization, canonical redefinition of `(R,P_R)`, or the allowed geometric descriptor is a genuine homogeneous no-go for the strict one-parent class.

Status: `OPEN` / next falsifier.

Conversely an exact match would solve the finite-amplitude homogeneous branch with only one physical gravitational pair, after which the field-theory HDA and stability tests still remain.

Status: `OPEN`.

---

## Claim-status summary

- `PROVED_HERE`: any two positive scale-factor histories with common time can be uniquely decomposed into common log expansion `C` and relative log mode `R`.
- `PROVED_HERE`: on every patch with `dot C != 0`, choosing `T=C` leaves a single relational history `R(T)` and reconstructs `a=e^(T+R), b=e^(T-R)` exactly.
- `REFUTED`: two common-clock FLRW histories require two independent physical configuration histories.
- `PROVED_HERE`: the exact homogeneous deck is `T even, R odd` and exchanges the two readouts.
- `PROVED_HERE`: arbitrary autonomous target flows reduce exactly to one relational ODE `dR/dT=(u_+-u_-)/(u_++u_-)` plus one clock-rate equation.
- `PROVED_HERE`: the source-audited dust branch yields the explicit relational ODE displayed in Section 6 and has a monotone common-log clock on its regular expanding domain.
- `PROVED_HERE`: asymptotically the relational mode tends to `R_inf=1/2 log(C_+/C_-)` in the derived dust target.
- `PROVED_HERE`: at the common point, even gauge-clock variations couple to matter-source sums while odd relative variations couple to matter-source differences in the parametrized strict-parent ansatz.
- `REFUTED`: the KG determinant rank-one theorem contradicts the mere existence of two Janus FLRW scale-factor histories.
- `OPEN`: derivation of the exact relational dust vector field from the strict one-parent ADM/Holst + two-own-sheet-matter scalar constraint.
