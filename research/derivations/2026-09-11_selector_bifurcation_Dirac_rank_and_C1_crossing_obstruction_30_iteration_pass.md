# Selector bifurcation: Dirac rank, irregular critical stratum, and the C1 crossing obstruction

**Date:** 2026-09-11

## Executive result

The preceding pass proved a structural no-go: a deck-equivariant endpoint selector that is locally unique and regular at a deck-fixed symmetric state can only select the symmetric relative endpoint `K=0`; it cannot at the same regular point generate two nonzero deck-related broken branches.

This pass asks the next Hamiltonian question: **does the rank loss required by symmetry breaking necessarily introduce a new gravitational degree of freedom?**

The answer is more nuanced and useful:

\[
\boxed{
\texttt{PROVED_HERE: on each regular broken branch, a non-kinetic selector auxiliary is second-class and carries zero DOF.}
}
\]

At the critical branch-intersection point the standard Dirac matrix becomes singular, but for a pitchfork-type normal form this is an **irregular constraint presentation**, not automatically a new physical canonical pair.  At fixed critical control parameter, `Phi=k^3=0` has the same real zero set as the regular radical constraint `k=0`, even though `dPhi=0` on that set.  Thus:

\[
\boxed{
\texttt{REFUTED: selector rank loss at the bifurcation automatically means a new graviton/continuous physical mode.}
}
\]

However a stronger dynamical obstruction appears.  For the generic deck-odd pitchfork leading relation

\[
k^2=\lambda
\]

on a broken branch, any `C^1` trajectory reaching the symmetric point `k=0, lambda=0` satisfies

\[
\boxed{\dot\lambda(t_c)=0.}
\]

Therefore a smooth endpoint readout cannot cross the critical locus **transversely** in the control variable.  If `dot lambda(t_c) != 0`, then the square-root branch has divergent `dk/dt` and the physical readout/chain-rule Jacobian is singular.

This gives a new falsifier for the Born–Janus completion:

\[
\boxed{
\text{a primordial symmetry-breaking selector must either approach the critical stratum tangentially,}
}
\]

\[
\boxed{
\text{or have a non-generic normal form softer than the ordinary pitchfork, or use a stratified transition not described by one }C^1\text{ graph.}
}
\]

The 2025 Janus source says only that the strong asymmetry is believed to arise from an instability of a fully symmetrical system in the variable-constants regime. It does **not** give the local bifurcation normal form. Hence the pitchfork remains our diagnostic, not a published Janus law.

---

## Iteration 1 — Minimal non-kinetic selector block

Take one scalar relative auxiliary `k` and a multiplier `mu`, with parent variables collectively `z`.  Let a parent scalar control `lambda=lambda[z]` enter a graph condition

\[
\Phi(\lambda,k)=0.
\]

Use the auxiliary action

\[
S_{sel}=\int dt\,\mu\,\Phi(\lambda[z],k).
\]

There are no `dot k` or `dot mu` kinetic terms.

**Status:** construction.

---

## Iteration 2 — Primary constraints

The canonical momenta obey

\[
p_k\approx0,
\qquad
p_\mu\approx0.
\]

**Status:** `PROVED_HERE` by direct Legendre transform.

---

## Iteration 3 — Secondary selector constraint

Preserving `p_mu` gives

\[
\boxed{\Phi\approx0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 4 — Reaction equation

Preserving `p_k` gives, up to the chosen Hamiltonian sign convention,

\[
\boxed{\mu\,\Phi_k\approx0.}
\]

where `Phi_k=partial Phi/partial k`.

**Status:** `PROVED_HERE`.

---

## Iteration 5 — Regular branch

If

\[
\boxed{\Phi_k\neq0,}
\]

then the reaction equation gives

\[
\boxed{\mu=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Regular Dirac matrix

The relevant brackets include

\[
\{p_k,\Phi\}=-\Phi_k,
\qquad
\{p_\mu,\mu\}=-1.
\]

Thus the constraints may be organized into two second-class pairs

\[
(p_k,\Phi),
\qquad
(p_\mu,\mu)
\]

when `Phi_k != 0`.

**Status:** `PROVED_HERE` in the finite-dimensional selector block.

---

## Iteration 7 — DOF count on a broken regular branch

The two auxiliary configuration variables `(k,mu)` give a four-dimensional auxiliary phase space. Four second-class conditions remove all four auxiliary dimensions.

\[
\boxed{N_{phys}^{sel}=0.}
\]

**Status:** `PROVED_HERE`.

This is the finite-dimensional analogue of the existing zero-DOF graph-master theorem.

---

## Iteration 8 — Deck-odd pitchfork benchmark

Use only as a diagnostic normal form

\[
\boxed{\Phi(\lambda,k)=k(k^2-\lambda).}
\]

It obeys

\[
\Phi(\lambda,-k)=-\Phi(\lambda,k).
\]

**Status:** `PROVED_HERE` algebraically; not `SOURCE_JANUS`.

---

## Iteration 9 — Branches

For `lambda>0`, the real zeros are

\[
k=0,
\qquad
k=\pm\sqrt\lambda.
\]

The two nonzero branches are exchanged by the deck.

**Status:** `KNOWN_THEOREM` / elementary algebra.

---

## Iteration 10 — Linearized selector

The relative derivative is

\[
\Phi_k=3k^2-\lambda.
\]

On a broken root `k^2=lambda`,

\[
\boxed{\Phi_k=2\lambda.}
\]

Thus every broken point with `lambda>0` is regular.

**Status:** `PROVED_HERE`.

---

## Iteration 11 — Central branch away from criticality

On `k=0`,

\[
\Phi_k=-\lambda.
\]

Thus the symmetric central branch is also regular for `lambda != 0`.

**Status:** `PROVED_HERE`.

---

## Iteration 12 — Critical rank loss

At

\[
(\lambda,k)=(0,0),
\]

\[
\boxed{\Phi_k=0.}
\]

The regular second-class matrix therefore loses rank.

**Status:** `PROVED_HERE`.

---

## Iteration 13 — Set-theoretic critical constraint

At `lambda=0`,

\[
\Phi(0,k)=k^3.
\]

Over the reals,

\[
k^3=0
\quad\Longleftrightarrow\quad
k=0.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 14 — Irregular presentation

Although the zero set is the same as `k=0`, the gradients differ:

\[
d(k^3)|_{k=0}=0,
\qquad
dk|_{k=0}\neq0.
\]

Thus `k^3=0` is an irregular presentation of a regular set at the critical stratum.

**Status:** `KNOWN_THEOREM` terminology + `PROVED_HERE` calculation.

---

## Iteration 15 — Rank loss does not automatically imply a physical mode

At fixed `lambda=0`, replacing the irregular equation by its real radical representative

\[
k=0
\]

restores the second-class pair `(p_k,k)` and leaves no selector DOF.

**Status:** `PROVED_HERE` for the fixed-stratum finite-dimensional toy model.

This replacement is **not** claimed to be a single smooth replacement valid on the whole branched family.

---

## Iteration 16 — Why one cannot globally regularize the same way

Replacing `Phi=k(k^2-lambda)` by `k=0` globally would delete the broken branches. Replacing it by `k^2-lambda=0` deletes the symmetric branch and is not a regular single-valued graph at the meeting point.

**Status:** `PROVED_HERE`.

The singularity therefore carries genuine branch topology even when it carries no continuous auxiliary phase-space dimension on an individual stratum.

---

## Iteration 17 — Constraint-ideal warning

Standard Dirac rank counts assume regularity of the constraint surface.  At a non-radical/irregular constraint presentation, counting first-class directions from the rank-deficient displayed Dirac matrix can overcount gauge or physical modes.

**Status:** `KNOWN_THEOREM` / standard constrained-Hamiltonian warning.

---

## Iteration 18 — Dynamic control variable

Now let `lambda=lambda(t)` be the value of a smooth parent observable along a parent trajectory, and let the selected broken readout satisfy

\[
\boxed{k(t)^2=\lambda(t).}
\]

**Status:** diagnostic assumption for the pitchfork branch.

---

## Iteration 19 — Differentiate the branch relation

If `k` and `lambda` are `C^1`, then

\[
\boxed{\dot\lambda=2k\dot k.}
\]

**Status:** `KNOWN_THEOREM` chain rule.

---

## Iteration 20 — Critical crossing condition

At a meeting time `t_c` with

\[
k(t_c)=0,
\qquad
\lambda(t_c)=0,
\]

Iteration 19 gives

\[
\boxed{\dot\lambda(t_c)=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 21 — Transverse crossing obstruction

If instead

\[
\dot\lambda(t_c)\neq0,
\]

there is no `C^1` broken-branch function `k(t)` satisfying `k^2=lambda` through `t_c`.

**Status:** `PROVED_HERE` contrapositive.

---

## Iteration 22 — Square-root blow-up

For `lambda>0`, locally

\[
k=\pm\sqrt\lambda,
\]

and where `lambda>0`,

\[
\dot k=\frac{\dot\lambda}{2k}.
\]

Thus if `dot lambda` tends to a nonzero value while `k->0`, `dot k` diverges.

**Status:** `PROVED_HERE` on the regular broken branch.

---

## Iteration 23 — Physical importance for readouts

If `k` parametrizes the relative coframe readout, divergent `dot k` means divergent normal derivative of the metric reconstruction unless a compensating degeneracy is present.

That would contaminate the chain-rule stress Jacobian and/or extrinsic-curvature reconstruction.

**Status:** `CONJECTURE` for the full tensor theory; the scalar kinematic divergence is `PROVED_HERE`.

---

## Iteration 24 — Minimal smooth escape

A `C^1` pitchfork-type endpoint transition therefore requires a tangent approach

\[
\boxed{\dot\lambda(t_c)=0.}
\]

For example, locally `lambda~(t-t_c)^2` permits `k~±(t-t_c)` on a signed branch.

**Status:** `PROVED_HERE` as a scalar example.

---

## Iteration 25 — But tangent approach is not yet selected

No currently audited Janus equation proves that the relevant invariant control parameter has a stationary point exactly at symmetry breaking.

**Status:** `OPEN`.

The 2025 source only states that the asymmetry is believed to arise from an instability of the coupled equations in the variable-constants regime.

---

## Iteration 26 — Alternative normal forms

A different deck-equivariant selector may have a higher-order branch law, e.g. `k^{2m}=lambda`, or a non-polynomial/stratified form.  Generic exponents can make differentiability better or worse depending on how the parent control approaches the critical locus.

**Status:** `CONJECTURE` class; must be derived, not chosen ad hoc.

---

## Iteration 27 — One-parent implication

The globally acceptable picture can therefore be:

- one smooth parent gravitational trajectory `z(t)`;
- two deck-related regular endpoint graph charts away from criticality;
- a singular selector chart transition at symmetry restoration/breaking;
- no continuous auxiliary canonical pair on either regular branch;
- a discrete branch label/history choice.

**Status:** `CONJECTURE` global architecture.

---

## Iteration 28 — Strong falsifier

If the actual Born/source-target selector necessarily has a simple pitchfork transverse to every physically admissible parent flow, then the one-parent `C^1` metric readout fails at the transition.

**Status:** `PROVED_HERE` conditional no-go.

This is stronger than merely noticing rank loss.

---

## Iteration 29 — Lean targets

The following finite algebraic cores are suitable for kernel checking:

1. deck-invariant unique solution implies `k=0`;
2. a nonzero deck solution has a distinct partner;
3. `Phi(lambda,-k)=-Phi(lambda,k)` for the toy pitchfork;
4. `Phi_k=0` at the critical point;
5. on `k^2=lambda`, `Phi_k=2lambda`, hence regular for `lambda>0`;
6. algebraic derivative relation `dLambda=2*k*dk` plus `k=0` implies `dLambda=0`.

**Status:** formalization program.

---

## Iteration 30 — Updated frontier

The best next task is no longer to guess a potential for `k`.  It is to derive the **lowest nonvanishing deck-equivariant normal-form coefficients** of the endpoint selector from the source-target/Born geometry.

Schematically, after choosing a scalar broken channel,

\[
\Phi(\lambda,k)
=A\lambda k+B k^3+C\lambda^2k+D\lambda k^3+E k^5+\cdots.
\]

Deck oddness forbids even powers of `k`.  If `A B != 0`, the generic pitchfork/C1 tangency obstruction applies.  If `A=0` or `B=0`, the bifurcation is higher-codimension and needs an independent structural reason.

So the decisive question becomes:

\[
\boxed{
\text{does the actual one-parent Born/source-target geometry force }A\neq0,\ B\neq0,\text{ or force one coefficient to vanish?}
}
\]

That is a concrete nonlinear selector calculation rather than a qualitative symmetry argument.

---

# Pass ledger

## `PROVED_HERE`
- Regular non-kinetic scalar selector graph has zero auxiliary DOF.
- Pitchfork broken branches are regular for `lambda>0`; only the branch intersection is singular.
- At fixed critical `lambda=0`, the irregular constraint `k^3=0` has the same real zero set as `k=0`.
- Critical rank loss alone does not prove a new continuous mode.
- A `C^1` broken branch `k^2=lambda` reaching `k=lambda=0` forces `dot lambda=0`.
- Transverse control crossing is incompatible with a `C^1` pitchfork readout.

## `KNOWN_THEOREM`
- Dirac rank counting assumes a regular constraint presentation.
- Chain rule gives `dot lambda=2k dot k` on `k^2=lambda`.

## `SOURCE_JANUS`
- Petit–Margnat–d'Agostini (2025) state that they believe strong asymmetry arises from an instability in the coupled equations in the variable-constants regime; they do not supply the selector normal form.

## `REFUTED`
- Bifurcation rank loss automatically introduces a new graviton or continuous canonical pair.
- A generic transverse simple-pitchfork crossing can give a smooth `C^1` endpoint metric readout.

## `CONJECTURE`
- The full Born–Janus endpoint selector has a stratified broken/symmetric structure whose regular strata each carry zero selector DOF.
- A Born/source-target structural identity may force a non-generic vanishing of one leading pitchfork coefficient and thereby soften the crossing.
