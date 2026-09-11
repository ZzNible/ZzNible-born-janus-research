# Anti-symplectic parent odd mode — healthy double-well instability without a second graviton

**Date:** 2026-09-11

## Executive result

The preceding correction relocated any primordial Janus symmetry breaking from the zero-DOF endpoint selector into the **existing one-parent physical odd gravitational mode**.  This pass derives the minimal Hamiltonian normal form compatible with the already-established local deck grading

\[
\boxed{j(Q,P)=(-Q,+P)}
\]

on a reduced physical canonical pair.  This map is anti-symplectic.  If it represents a time-reversing/deck symmetry of the reduced autonomous parent dynamics, the Hamiltonian can be chosen invariant:

\[
H(-Q,+P;u)=H(Q,P;u),
\]

where `u` denotes even background/control data.

The key consequence is that the lowest normal form is

\[
\boxed{
H_{odd}=
\frac{A}{2}P^2+rac{B}{2}Q^2+rac{C}{4}Q^4-JQ+\cdots,
}
\]

where `J` is a deck-odd matter/background source (`J->-J`) so that `JQ` is deck-even.

At exact symmetric matter data `J=0`:

- `A>0` gives a healthy kinetic sign;
- `B>0` gives linear oscillatory stability;
- `B<0` gives a **tachyonic/background instability** of `Q=0` without any negative kinetic term;
- if also `C>0`, the quartic normal form is bounded below and has two nonzero minima satisfying

\[
\boxed{Q^2=-B/C.}
\]

Thus:

\[
\boxed{
\texttt{PROVED_HERE: at normal-form level, a one-parent positive-kinetic mode can undergo deck-symmetric classical symmetry breaking without a ghost and without a second canonical pair.}
}
\]

This does **not** prove that the Born–Janus parent actually has `B<0` on the primordial background.  The sign of the real reduced Hessian is now a precise calculation target.

This construction also removes the previous endpoint square-root-crossing concern as a generic necessity.  The control coefficient `B` need not cross zero during the physical trajectory.  If the primordial regime already has `B<0`, the symmetric solution is an unstable equilibrium and an arbitrarily small parent perturbation grows dynamically while the endpoint readout remains the regular odd graph

\[
\mathcal K=A_1Q+A_3Q^3+\cdots.
\]

The 2025 Petit–Margnat–d'Agostini paper says the strong asymmetry is believed to arise from an instability of the coupled equations in the variable-constants regime.  That is `SOURCE_JANUS`; identifying it with this one-parent double-well normal form is only `CONJECTURE` until the actual reduced Hessian is derived.

---

## Iteration 1 — Reduced physical odd pair

Use one reduced physical canonical pair

\[
(Q,P),
\qquad
\Omega=dP\wedge dQ.
\]

**Status:** local reduced normal-form model.

---

## Iteration 2 — Existing deck grading

The project previously identified the anti-cotangent local reflection

\[
\boxed{j(Q,P)=(-Q,+P).}
\]

Then

\[
j^*\Omega=-\Omega.
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 3 — Time-reversing Hamiltonian symmetry

For an anti-symplectic symmetry of an autonomous Hamiltonian system, invariance of the Hamiltonian,

\[
\boxed{H\circ j=H,}
\]

makes `j` reverse the Hamiltonian flow parameter.

**Status:** `KNOWN_THEOREM`.

---

## Iteration 4 — Parity of the Hamiltonian in Q

At fixed deck-even controls `u`, invariance gives

\[
H(-Q,P;u)=H(Q,P;u).
\]

Therefore the Taylor expansion contains only even powers of `Q` unless multiplied by deck-odd sources.

**Status:** `PROVED_HERE`.

---

## Iteration 5 — Why a QP quadratic mixing is forbidden

Under the deck,

\[
QP\mapsto-QP.
\]

Thus a bare `QP` term is forbidden at a deck-fixed background.

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Quadratic normal form

The most general scalar quadratic block after eliminating such odd mixing is

\[
\boxed{H_2=\frac A2P^2+\frac B2Q^2.}
\]

**Status:** `PROVED_HERE` in the one-mode normal form.

---

## Iteration 7 — Healthy kinetic criterion

The kinetic sign is healthy when

\[
\boxed{A>0.}
\]

This is distinct from the sign of `B`.

**Status:** `KNOWN_THEOREM` in finite-dimensional Hamiltonian mechanics.

---

## Iteration 8 — Linear equations

Hamilton's equations are

\[
\dot Q=AP,
\qquad
\dot P=-BQ.
\]

Hence

\[
\boxed{\ddot Q=-ABQ.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Stable sign

If

\[
A>0,\qquad B>0,
\]

then `AB>0` and the linearized mode oscillates.

**Status:** `KNOWN_THEOREM`.

---

## Iteration 10 — Unstable but non-ghost sign

If

\[
A>0,\qquad B<0,
\]

then

\[
\ddot Q=|AB|Q.
\]

The symmetric point has an exponentially growing linear mode even though the kinetic energy remains positive.

**Status:** `PROVED_HERE`.

---

## Iteration 11 — Important distinction

A negative potential Hessian (`B<0`) is a background/tachyonic instability.  A negative kinetic coefficient (`A<0`) is a ghost-type instability.

They are not equivalent.

**Status:** `KNOWN_THEOREM`.

---

## Iteration 12 — Quartic stabilization

Add the leading deck-even nonlinear potential term:

\[
\boxed{V(Q)=\frac B2Q^2+\frac C4Q^4.}
\]

For `C>0`, `V->+infinity` as `|Q|->infinity`.

**Status:** `PROVED_HERE`.

---

## Iteration 13 — Stationarity equation

\[
V'(Q)=BQ+CQ^3
=Q(B+CQ^2).
\]

Thus stationary points satisfy

\[
Q=0
\]

or

\[
\boxed{Q^2=-B/C.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 14 — Broken extrema exist for B<0,C>0

When

\[
B<0,\qquad C>0,
\]

one has `-B/C>0`, so there are two real nonzero extrema

\[
Q_\pm=\pm\sqrt{-B/C}.
\]

**Status:** `KNOWN_THEOREM`/elementary real algebra.

---

## Iteration 15 — Hessian at the origin

\[
V''(0)=B<0.
\]

Therefore `Q=0` is a local maximum in the odd direction.

**Status:** `PROVED_HERE`.

---

## Iteration 16 — Hessian on the broken extrema

At `Q^2=-B/C`,

\[
V''=B+3CQ^2=-2B>0.
\]

Thus the two nonzero extrema are local minima.

**Status:** `PROVED_HERE`.

---

## Iteration 17 — No new pair

The broken configurations are different values of the already-existing coordinate `Q`; no new variable has been introduced.

**Status:** `PROVED_HERE`.

---

## Iteration 18 — Endpoint graph remains regular

Let the inverse-coframe endpoint be reconstructed by

\[
\boxed{\mathcal K=\kappa(Q)=a_1Q+a_3Q^3+\cdots.}
\]

This is deck odd and can have a nonsingular linear coefficient at `Q=0`.

**Status:** parity `PROVED_HERE`; actual coefficients `OPEN`.

---

## Iteration 19 — Broken endpoints

At the two parent minima,

\[
\mathcal K_\pm=\kappa(Q_\pm),
\]

and oddness gives

\[
\boxed{\mathcal K_-=-\mathcal K_+.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 20 — No endpoint branch singularity

The graph equation

\[
\Phi(Q,\mathcal K)=\mathcal K-\kappa(Q)=0
\]

has

\[
D_{\mathcal K}\Phi=I
\]

everywhere.

Thus the endpoint zero-DOF constraint need not become singular when the parent potential bifurcates.

**Status:** `PROVED_HERE`.

---

## Iteration 21 — Odd matter source

Let `J` denote the deck-odd component of matter/background data.  Since

\[
J\mapsto-J,
\qquad Q\mapsto-Q,
\]

the product `JQ` is invariant.

Hence the lowest sourced normal form is

\[
\boxed{H=\frac A2P^2+V(Q)-JQ.}
\]

**Status:** `PROVED_HERE` symmetry classification.

---

## Iteration 22 — Relation to the chain-rule source difference

The one-parent matter action gives a leading physical odd source proportional to

\[
T_+-T_-.
\]

This supplies the natural tensor precursor of `J` in the scalar normal form.

**Status:** previous `PROVED_HERE`.

---

## Iteration 23 — Symmetric matter data

For exactly deck-related matter data, the odd source can vanish:

\[
J=0.
\]

Then any departure from `Q=0` must be due to parent initial perturbations and/or genuine instability of the symmetric background.

**Status:** `PROVED_HERE` at linear source level.

---

## Iteration 24 — No need for the control parameter to cross zero in time

If the physical primordial regime already has

\[
B<0,
\]

then `Q=0` is unstable for the entire interval.  A tiny perturbation grows without any trajectory crossing `B=0`.

**Status:** `PROVED_HERE` normal-form statement.

This avoids the generic square-root `C1` crossing obstruction of a quasi-static auxiliary pitchfork.

---

## Iteration 25 — What the Janus source actually says

The 2025 variable-constants paper says the strong asymmetry is believed to arise from an instability in the coupled equations in that regime and that the authors are working on it.

**Status:** `SOURCE_JANUS`.

It does not provide `A,B,C`, a Hamiltonian Hessian, or the double-well form above.

---

## Iteration 26 — Completion hypothesis

The economical one-parent completion hypothesis is:

\[
\boxed{
A>0,\quad B_{primordial}<0,\quad C>0
}
\]

for one physical odd cosmological mode, with `B` later changing sign or the background leaving the unstable regime.

**Status:** `CONJECTURE`.

---

## Iteration 27 — Strong falsifier

If the actual reduced parent Hessian on the source-compatible primordial symmetric background is positive in every physical odd direction and the odd matter source vanishes exactly, then a linear spontaneous instability of this type is absent.

**Status:** `PROVED_HERE` conditional no-go criterion.

---

## Iteration 28 — Strong safety criterion

Even if a negative potential direction is found, one must verify that:

1. the kinetic quadratic form stays positive on the physical odd mode;
2. nonlinear terms bound the reduced Hamiltonian in the relevant sector or otherwise control runaway;
3. constraints do not convert the apparent mode into gauge;
4. no additional homogeneous pair has been introduced by the reduction.

**Status:** `PROVED_HERE` validation ladder.

---

## Iteration 29 — Lean-verifiable algebra

The following are suitable for Lean kernel checking:

\[
BQ+CQ^3=Q(B+CQ^2),
\]

\[
Q^2=-B/C\Rightarrow B+3CQ^2=-2B,
\]

and the linear system identity

\[
\dot Q=AP,\ \dot P=-BQ\Rightarrow\ddot Q=-ABQ
\]

when derivatives are represented algebraically.

**Status:** formalization target.

---

## Iteration 30 — Relation to the earlier selector bifurcation theorem

The earlier theorem remains valid when the **parent state is held fixed**.  Here the two broken solutions are distinct parent states `Q_+` and `Q_-`, exchanged by deck.  The endpoint for each parent state remains unique.

**Status:** `PROVED_HERE` reconciliation.

---

## Iteration 31 — Conceptual gain

The problem has now separated cleanly into three objects:

\[
\boxed{
\text{parent dynamics }H_{red}[Q,P]
}
\]

controls whether asymmetry grows;

\[
\boxed{
\text{endpoint graph }\mathcal K=\kappa(Q,P,\ldots)
}
\]

controls how the single parent state is read on two sheets;

\[
\boxed{
\text{projective normal interpolation }e(v)^{-1}=e_+^{-1}-v\mathcal K
}
\]

controls the source Jacobian and supplies the dust/radiation factor.

Mixing these three roles was creating artificial no-gos.

**Status:** `PROVED_HERE` architecture clarification.

---

## Iteration 32 — New P0

The decisive next calculation is the actual **quadratic reduced homogeneous odd-mode Hessian** of a one-parent Cartan/Holst + two-matter source-target model around a symmetric FLRW/variable-constant background.

We should compute the analogues of `A` and `B`, not assume them.  The desired outcome is

\[
A>0,\qquad B<0
\]

in a finite primordial interval, followed by nonlinear stabilization, but this is now a falsifiable requirement rather than a narrative.

If no such negative physical potential eigenvalue can occur under the already-fixed one-parent/source assumptions, then the source-program instability cannot be reproduced without modifying an assumption.

---

# Pass ledger

## `PROVED_HERE`
- The anti-symplectic local grading `Q->-Q, P->P` permits positive `P^2` kinetic energy and an even potential in `Q`.
- `A>0,B<0` yields exponential background instability without a negative kinetic term.
- `B<0,C>0` gives two deck-related stable nonzero minima in the quartic scalar normal form.
- A regular odd endpoint graph can map those two parent states to opposite readout solderings without selector rank loss or extra pair.

## `KNOWN_THEOREM`
- An anti-symplectic Hamiltonian symmetry with invariant Hamiltonian reverses the flow parameter.
- Negative potential Hessian and negative kinetic norm are distinct notions.

## `SOURCE_JANUS`
- Petit–Margnat–d'Agostini (2025) state that strong asymmetry is believed to arise from an instability of the fully symmetric coupled system in the variable-constants regime.

## `REFUTED`
- A healthy one-parent symmetry-breaking instability logically requires a second negative-kinetic spin-2.
- Endpoint graph singularity is required if the existing parent odd physical state itself is the symmetry-breaking coordinate.

## `CONJECTURE`
- The actual Born–Janus reduced parent has a finite primordial interval with positive kinetic form and negative physical odd potential Hessian, stabilized nonlinearly.
