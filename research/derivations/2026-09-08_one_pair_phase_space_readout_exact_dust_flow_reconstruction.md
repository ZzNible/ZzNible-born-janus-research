# One-pair phase-space readout: exact reduced dust-flow reconstruction

**Date:** 2026-09-08

## Purpose

The preceding homogeneous no-go eliminated the entire **configuration-only** exact-deck class, including the narrower fixed-`E` global-charge-labelled version.  The remaining minimal local escape was to keep one and only one homogeneous gravitational canonical pair but allow the physical scale-factor readouts to depend on both members of that pair.

This note tests that escape constructively.

The result is important:

> at the reduced homogeneous level, one canonical pair is sufficient to reconstruct **exactly** any regular pair of autonomous Janus-like scale-factor flows, including the published dust sign structure, with a universal matter-independent exact deck readout
> \[
> a=e^{P+Q},\qquad b=e^{P-Q}
> \]
> and one scalar constraint plus one state-dependent parent lapse.

Thus the previous finite-amplitude homogeneous obstruction is **not** a one-pair symplectic no-go.  It is specifically a configuration-only/readout no-go.

However, the scalar constraint produced by this reconstruction is a reduced time-of-flight constraint.  It has not been derived from the strict parent form

\[
C_G+C_+^m+\widehat C_-^m
\]

with undeformed ADM/Holst gravity and standard own-sheet matter.  Therefore this note gives a kinematic/canonical **existence proof**, not yet an acceptable Born--Janus completion.

The true frontier moves to whether the exact reduced reconstruction can be realized by the strict one-parent chain-rule architecture.

---

## 1. Target autonomous homogeneous flows

Fix a regular matter/global-charge sector labelled collectively by `lambda` (for the published dust branch this includes the conserved `E<0` and constants such as `G_pm,c_pm,k_pm`).

Assume the two physical scale factors obey autonomous first-order equations

\[
\boxed{
\frac{da}{dt}=v_+(a;\lambda),
\qquad
\frac{db}{dt}=v_-(b;\lambda),
}
\]

on an open domain where

\[
\boxed{a>0,\quad b>0,\quad v_+\neq0,\quad v_-\neq0.}
\]

Status: definition of the regular target class.

For the published dust sign structure on the observational `E<0` branch, the preceding source-audited note derived

\[
\boxed{
v_+(a)=C_+\sqrt{1-\frac{A}{a}},
\qquad
v_-(b)=C_-\sqrt{1+\frac{B}{b}},
}
\]

with `A,B,C_+,C_->0` on the expanding regular domain `a>A,b>0`.

Status: previous `PROVED_HERE` from the `SOURCE_JANUS` acceleration equations.

---

## 2. Minimal exact-deck phase-space readout

Take one canonical pair

\[
\boxed{\{Q,P\}=1.}
\]

Define logarithmic physical scale factors by

\[
\boxed{
\alpha_+:=\log a=P+Q,
\qquad
\alpha_-:=\log b=P-Q.
}
\]

Equivalently,

\[
\boxed{
a=e^{P+Q},
\qquad
b=e^{P-Q}.}
\]

Status: construction.

The reduced deck

\[
\boxed{j(Q,P)=(-Q,+P)}
\]

is anti-symplectic and exchanges the two physical readouts exactly:

\[
\boxed{a\circ j=b,
\qquad
b\circ j=a.}
\]

Status: `PROVED_HERE`.

The Jacobian is

\[
\boxed{
D_{(Q,P)}(a,b)
=\begin{pmatrix}
a&a\\
-b&b
\end{pmatrix},
}
\]

so

\[
\boxed{
\det D(a,b)=2ab>0.
}
\]

Status: `PROVED_HERE`.

Therefore the readout has rank two everywhere on the positive scale-factor domain and removes the previous algebraic relation `b=F(a)` without introducing a second canonical pair.

Status: `PROVED_HERE`.

---

## 3. Poisson structure in the physical logarithms

From `alpha_+=P+Q`, `alpha_-=P-Q`,

\[
\boxed{\{\alpha_+,\alpha_-\}=2.}
\]

Status: `PROVED_HERE` in the convention `{Q,P}=1`.

Hence for any scalar constraint `C(alpha_+,alpha_-)` and parent lapse `N`, Hamilton's equations are

\[
\boxed{
\dot\alpha_+=2N\,\partial_{\alpha_-}C,
\qquad
\dot\alpha_-=-2N\,\partial_{\alpha_+}C.
}
\]

Status: `PROVED_HERE`.

Define the target logarithmic velocities

\[
\boxed{
u_+(a;\lambda):=\frac{v_+(a;\lambda)}{a},
\qquad
u_-(b;\lambda):=\frac{v_-(b;\lambda)}{b}.}
\]

Then the target equations become

\[
\dot\alpha_+=u_+(a;\lambda),
\qquad
\dot\alpha_-=u_-(b;\lambda).
\]

Status: `PROVED_HERE`.

---

## 4. Exact time-of-flight scalar constraint

Define the target time-of-flight functions

\[
\boxed{
\mathcal T_+(a;\lambda)
:=\int^a\frac{d\tilde a}{v_+(\tilde a;\lambda)},
\qquad
\mathcal T_-(b;\lambda)
:=\int^b\frac{d\tilde b}{v_-(\tilde b;\lambda)}.
}
\]

Status: definition.

Choose one synchronization leaf labelled by a constant `Delta tau_lambda` and define

\[
\boxed{
C_\lambda(Q,P)
:=\frac12\left[
\mathcal T_-(b;\lambda)
-\mathcal T_+(a;\lambda)
-\Delta\tau_\lambda
\right].
}
\]

Status: construction.

Because

\[
\frac{\partial\mathcal T_+}{\partial\alpha_+}
=\frac{a}{v_+(a)}
=\frac1{u_+(a)},
\]

and

\[
\frac{\partial\mathcal T_-}{\partial\alpha_-}
=\frac{b}{v_-(b)}
=\frac1{u_-(b)},
\]

we obtain

\[
\boxed{
\partial_{\alpha_+}C_\lambda
=-\frac1{2u_+(a;\lambda)},
\qquad
\partial_{\alpha_-}C_\lambda
=+\frac1{2u_-(b;\lambda)}.
}
\]

Status: `PROVED_HERE`.

---

## 5. Exact parent lapse

Choose the parent lapse

\[
\boxed{
N_\lambda(Q,P)
:=u_+(a;\lambda)\,u_-(b;\lambda).
}
\]

Status: construction / state-dependent gauge choice.

Hamilton's equations then give

\[
\dot\alpha_+
=2N_\lambda\frac1{2u_-}
=u_+,
\]

and

\[
\dot\alpha_-
=-2N_\lambda\left(-\frac1{2u_+}\right)
=u_-.
\]

Therefore

\[
\boxed{
\dot a=v_+(a;\lambda),
\qquad
\dot b=v_-(b;\lambda)
}
\]

**exactly** on the declared regular domain.

Status: `PROVED_HERE`.

This is an exact local reduced reconstruction theorem for arbitrary nonvanishing autonomous target velocities.

---

## 6. Constraint surface equals the selected synchronization orbit

The scalar constraint equation

\[
C_\lambda=0
\]

is precisely

\[
\boxed{
\mathcal T_-(b;\lambda)-\mathcal T_+(a;\lambda)
=\Delta\tau_\lambda.
}
\]

Status: `PROVED_HERE`.

Thus the constraint surface is exactly the selected fixed-`lambda` orbit relation previously derived directly from the Janus equations.

Status: `PROVED_HERE`.

A different value of `Delta tau_lambda` selects a different synchronization leaf.  In a one-pair/one-constraint homogeneous gravitational truncation, that constant is not an additional local gravitational degree of freedom.

Status: `PROVED_HERE`; whether the full theory fixes it by PT/boundary conditions is `OPEN`.

---

## 7. Constraint rank

Using `alpha_pm=P+/-Q`,

\[
\boxed{
\partial_PC_\lambda
=\frac12\left(\frac1{u_-}-\frac1{u_+}\right),
}
\]

\[
\boxed{
\partial_QC_\lambda
=-\frac12\left(\frac1{u_-}+\frac1{u_+}\right).
}
\]

Status: `PROVED_HERE`.

On an expanding branch with

\[
u_+>0,\qquad u_->0,
\]

we have

\[
\boxed{\partial_QC_\lambda<0.}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{dC_\lambda\neq0}
\]

throughout the regular expanding patch even if `partial_P C` vanishes somewhere.

Status: `PROVED_HERE`.

So the homogeneous scalar constraint has constant local rank one and introduces no accidental extra homogeneous gravitational degree of freedom in this toy reconstruction.

Status: `PROVED_HERE` / Dirac counting in the one-pair toy.

---

## 8. Explicit published-dust specialization

For

\[
v_+(a)=C_+\sqrt{1-\frac Aa},
\qquad
v_-(b)=C_-\sqrt{1+\frac Bb},
\]

the preceding note derived

\[
\boxed{
\mathcal T_+(a)
=\frac1{C_+}\left[
\sqrt{a(a-A)}
+A\operatorname{arcosh}\sqrt{\frac aA}
\right],
}
\]

and

\[
\boxed{
\mathcal T_-(b)
=\frac1{C_-}\left[
\sqrt{b(b+B)}
-B\operatorname{arsinh}\sqrt{\frac bB}
\right].
}
\]

Status: previous `PROVED_HERE`.

Therefore an explicit reduced one-pair dust constraint is

\[
\boxed{
\begin{aligned}
C_E(Q,P)=\frac12\Bigg\{&
\frac1{C_-}\left[
\sqrt{b(b+B)}-B\operatorname{arsinh}\sqrt{\frac bB}
\right]\\
&-\frac1{C_+}\left[
\sqrt{a(a-A)}+A\operatorname{arcosh}\sqrt{\frac aA}
\right]
-\Delta\tau_E
\Bigg\},
\end{aligned}
}
\]

with

\[
\boxed{a=e^{P+Q},\qquad b=e^{P-Q}.}
\]

Status: `PROVED_HERE`.

The corresponding lapse is

\[
\boxed{
N_E
=\frac{C_+C_-}{ab}
\sqrt{1-\frac Aa}
\sqrt{1+\frac Bb}.
}
\]

Status: `PROVED_HERE`.

The pair `(C_E,N_E)` reproduces the published dust first-order flows exactly on `a>A,b>0`.

Status: `PROVED_HERE` relative to the source-audited dust sign structure.

---

## 9. Exact deck survives at the readout level

Unlike the configuration-only fixed-`E` attempt, the present readout is an exact universal same-function deck:

\[
\boxed{
a(Q,P)=A_0(Q,P),
\qquad
b(Q,P)=A_0(-Q,P),
}
\]

with

\[
\boxed{A_0(Q,P)=e^{P+Q}.}
\]

Status: `PROVED_HERE`.

Thus the earlier involutive relation `b=F(a)` disappears because the projection `(Q,P)->a` is not invertible by itself; both physical scale factors are independent functions of the same **pair**, not of the same single configuration coordinate.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: the fixed-}E\texttt{ configuration-only involution no-go extends to every one-pair homogeneous exact-deck readout.}
}
\]

Status: `REFUTED` by explicit counterexample at the reduced Hamiltonian level.

The correct no-go scope is configuration-only.

---

## 10. The deck is not a symmetry of the matter-loaded reduced constraint

Although the readout obeys exact exchange under

\[
j(Q,P)=(-Q,P),
\]

the reconstructed scalar constraint generally satisfies neither

\[
C_\lambda\circ j=C_\lambda
\]

nor

\[
C_\lambda\circ j=-C_\lambda.
\]

Status: `PROVED_HERE` by direct substitution for unequal target flows.

Indeed

\[
C_\lambda\circ j
=\frac12\left[
\mathcal T_-(a)-\mathcal T_+(b)-\Delta\tau_\lambda
\right].
\]

If one additionally imposed `C o j = +/- C` on an open positive domain, differentiating with respect to `a,b` forces the two time-of-flight derivatives to coincide and hence

\[
\boxed{v_+(x)=v_-(x)}
\]

up to the trivial orientation convention.

Status: `PROVED_HERE`.

Therefore distinct Janus flows require the anti-symplectic deck to be a **kinematic relation between physical readouts**, not an exact symmetry of this matter-loaded reduced scalar constraint.

Status: `PROVED_HERE` for the toy reconstruction.

Whether the full Born--Janus parent must satisfy a stronger dynamical deck covariance is `OPEN`; it must not be assumed silently.

---

## 11. Homogeneous kinetic Hessian of the toy constraint

Define

\[
f_+(a):=\frac{a}{v_+(a)},
\qquad
f_-(b):=\frac{b}{v_-(b)}.
\]

Then

\[
\boxed{
C_{PP}
=\frac12\left[
b f_-'(b)-a f_+'(a)
\right].
}

Status: `PROVED_HERE`.

For the dust target,

\[
\boxed{
a f_+'(a)
=\frac{a}{C_+}
\frac{1-\frac{3A}{2a}}
{\left(1-\frac Aa\right)^{3/2}},
}
\]

and

\[
\boxed{
b f_-'(b)
=\frac{b}{C_-}
\frac{1+\frac{3B}{2b}}
{\left(1+\frac Bb\right)^{3/2}}.
}
\]

Status: `PROVED_HERE`.

Thus `C_PP` is not sign-definite over the whole two-dimensional readout domain.

Status: `PROVED_HERE`.

However, in this one-pair/one-first-class-constraint homogeneous toy the `(Q,P)` gravitational pair carries no independent local homogeneous physical DOF after quotienting the scalar gauge flow.  Therefore the sign of this coordinate Hessian is **not by itself a propagating ghost criterion**.

Status: `KNOWN_THEOREM` / Dirac counting plus scope correction.

It is nevertheless relevant to deparametrization/Legendre regularity and must be revisited in any embedding into the full field theory.

---

## 12. Why this is not yet the strict Born--Janus completion

The constructed constraint

\[
C_\lambda
=\frac12(\mathcal T_- -\mathcal T_+ -\Delta\tau)
\]

is an **effective reduced orbit constraint** engineered from the desired target flows.

Status: `PROVED_HERE`.

It has not been derived from

\[
\boxed{
C_G
+C_+^m[g_+(Q,P),\psi_+]
+\widehat C_-^m[\Phi(Q,P);g_-(Q,P),\psi_-]
}
\]

with

- undeformed one-parent ADM/Holst gravity at the tested order;
- two independent standard own-sheet matter Hamiltonians;
- cross-sources only from the metric/descriptor chain rule;
- one parent Diff/Lorentz gauge group.

Status: `OPEN`.

In particular the target parameters `lambda` enter the reduced time-of-flight functions nonlinearly.  A strict completion must explain that dependence from the canonical matter sector rather than inserting the published solution by hand.

Status: `PROVED_HERE` as the remaining requirement.

Therefore this construction is classified as

\[
\boxed{\texttt{PROVED_HERE reduced canonical existence theorem, not a full completion}.}
\]

---

## 13. Relation to local Abelianization

Any single regular first-class constraint can locally be put into an Abelianized canonical form

\[
\Pi_T=0
\]

by a canonical transformation.

Status: `KNOWN_THEOREM` / local constraint Abelianization under regularity assumptions.

Since `dC_lambda != 0`, the time-of-flight constraint is locally in this regular class.

Status: `PROVED_HERE`.

Thus the construction proves that there is no **local one-constraint symplectic obstruction** to the desired finite-amplitude homogeneous trajectories.

Status: `PROVED_HERE`.

But local Abelian equivalence does not prove equivalence to the specific ADM/Holst-plus-own-sheet-matter functional required by the Born--Janus program.

Status: `PROVED_HERE` as scope distinction.

---

## 14. Revised homogeneous no-go hierarchy

### H0 -- one configuration coordinate

\[
a=A(Q),\quad b=A(-Q)
\]

Status: `REFUTED` for finite-amplitude published dust matching.

### H1 -- one configuration coordinate plus global charge label

\[
a=A(Q;E),\quad b=A(-Q;E)
\]

Status: `REFUTED` in the exact same-readout dust class.

### H2 -- one canonical pair, phase-space readout

\[
\boxed{a=e^{P+Q},\quad b=e^{P-Q}}
\]

with one scalar time-of-flight constraint and state-dependent parent lapse.

Status: `PROVED_HERE` as an exact reduced Hamiltonian reconstruction of every regular autonomous target flow pair.

### H2-strict -- same readout inside ADM/Holst + two own-sheet matter parent

Status: `OPEN` and now the true frontier.

### H3 -- second gravitational pair

Not required by the reduced homogeneous kinematics and therefore still disfavored.

Status: `REFUTED` as a *necessary* response to the homogeneous rank obstruction; not refuted as a mathematically possible theory class.

---

## 15. Next falsification target: strict-parent representability

The sharp next question is now:

> can the reduced constraint vector field generated by `C_lambda` be obtained, modulo a nonvanishing lapse multiplier and canonical redefinition, from the homogeneous truncation of the strict one-parent functional
> \[
> C_G+C_+^m+\widehat C_-^m
> \]
> with the phase-space readout `a=e^{P+Q}, b=e^{P-Q}` or a nearby deck-equivalent ansatz?

Status: `OPEN`.

A useful invariant comparison is to avoid comparing constraints themselves, since

\[
C\to f(Q,P,\psi)C
\]

with nonvanishing `f` only reparametrizes the scalar gauge flow on the constraint surface.

Status: `KNOWN_THEOREM` locally for one regular first-class constraint.

Instead compare:

1. the **constraint zero set**;
2. the characteristic/gauge line field on that zero set;
3. the chain-rule matter-source derivatives with respect to the physical deck-odd direction;
4. the dependence on the independent matter charges, not merely on their already-combined `E`;
5. the weak-field limit against the previously proved local parent cocycle `C_1`.

Status: research prescription / `PROVED_HERE` as the invariant data to compare under constraint rescaling.

If no strict additive own-sheet parent reproduces these invariants even locally in homogeneous phase space, that would be the next genuine one-parent no-go.  If one exists, the homogeneous finite-amplitude obstruction is essentially solved without a second graviton.

---

## Claim-status summary

- `PROVED_HERE`: `a=e^(P+Q), b=e^(P-Q)` is a universal matter-independent rank-two exact-deck readout from one canonical pair.
- `PROVED_HERE`: for arbitrary regular autonomous target velocities `v_+(a),v_-(b)`, the scalar time-of-flight constraint `C=1/2(T_- - T_+ - Delta tau)` and lapse `N=(v_+/a)(v_-/b)` reproduce both target flows exactly.
- `PROVED_HERE`: the constraint surface is exactly the selected synchronization orbit and has rank one on the regular expanding domain.
- `PROVED_HERE`: the published dust target therefore admits an explicit exact reduced one-pair Hamiltonian realization.
- `REFUTED`: the fixed-`E` configuration-only involution no-go extends to all one-pair exact-deck phase-space readouts.
- `PROVED_HERE`: the reconstructed matter-loaded scalar constraint is generally not even or odd under the deck; imposing exact deck symmetry of the scalar constraint would force equal target velocity laws.
- `PROVED_HERE`: the toy homogeneous `C_PP` Hessian is not sign-definite, but this is not by itself a propagating ghost criterion in a one-pair/one-constraint minisuperspace sector.
- `KNOWN_THEOREM`: every regular single first-class constraint is locally Abelianizable, so no local symplectic/constraint-algebra obstruction remains at homogeneous reduced level.
- `OPEN`: representability by the strict ADM/Holst + two independent own-sheet matter parent with chain-rule sources and compatibility with the previously constructed full reference-leaf field-theory extension.
