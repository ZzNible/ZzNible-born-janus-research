# Parent odd-mode escape from the selector bifurcation — correction of scope and regular one-parent graph

**Date:** 2026-09-11

## Executive correction

The immediately preceding bifurcation pass proved a correct but potentially over-broad statement:

> at a **deck-fixed parent state** `z_*`, a deck-equivariant locally unique endpoint selector must give `K=0`; nonzero `±K` solutions over that same fixed base point require branch multiplicity / loss of uniqueness.

What it does **not** imply is that a one-parent completion needs a singular endpoint selector in order for asymmetry to grow dynamically.

The current architecture already contains the crucial escape: the parent physical phase space itself has a deck-odd physical direction.  In locally straightened coordinates,

\[
z=(u,X),\qquad j(u,X)=(u,-X),
\]

where `u` denotes deck-even data and `X` the physical odd gravitational coordinate.  A perfectly regular equivariant graph may satisfy

\[
\boxed{\mathcal K=\mathscr K(u,X),\qquad
\mathscr K(u,-X)=-\mathscr K(u,X),}
\]

with expansion

\[
\boxed{\mathscr K(u,X)=A(u)X+C_3(u)[X,X,X]+O(X^5).}
\]

Then `K=0` at the symmetric state `X=0`, but `K` becomes nonzero smoothly whenever the **parent trajectory itself leaves the deck-fixed submanifold**.  No selector rank loss is needed.

Therefore the previous global formulation must be narrowed:

\[
\boxed{
\texttt{REFUTED as over-broad: spontaneous Janus asymmetry necessarily requires a singular/multibranch endpoint selector.}
}
\]

The correct theorem is only:

\[
\boxed{
\texttt{PROVED_HERE: nonzero endpoint asymmetry over the same deck-fixed parent state requires failure of local uniqueness.}
}
\]

If the instability is instead an instability of the existing parent deck-odd physical mode `X=0`, the endpoint graph can remain regular and zero-DOF throughout.

This is actually more compatible with the one-parent program and with the 2025 Janus source statement that the strong asymmetry is believed to arise from an instability of a fully symmetrical system: the source does not say that an auxiliary soldering variable supplies a new branch degree of freedom.  We can therefore place the instability in the already-existing parent gravitational physical direction, while keeping `K` a reconstructed readout.

---

## Iteration 1 — Separate base symmetry from fiber symmetry

Let the parent physical state be `z` and the relative readout coordinate be `K`.

Deck acts as

\[
(z,K)\mapsto(jz,-K).
\]

An equivariant graph obeys

\[
\boxed{\mathscr K(jz)=-\mathscr K(z).}
\]

**Status:** `PROVED_HERE` from graph equivariance.

---

## Iteration 2 — Fixed-state theorem remains valid

If

\[
jz_*=z_*,
\]

then

\[
\mathscr K(z_*)=-\mathscr K(z_*),
\]

hence

\[
\boxed{\mathscr K(z_*)=0.}
\]

**Status:** `PROVED_HERE`.

This is exactly the theorem Lean formalizes in the abstract unique-solution form.

---

## Iteration 3 — The hidden extra assumption in the bifurcation reading

The previous bifurcation interpretation implicitly asked for nonzero `±K` **while holding the parent base state fixed at a deck-fixed value**.

That is stronger than the one-parent architecture requires.

**Status:** `PROVED_HERE` scope correction.

---

## Iteration 4 — Parent phase space already has odd physical directions

The project established long ago that one parent Diff requires gauge directions to be deck-even/co-transported while the physical Janus tangent is odd.

In local physical coordinates, write

\[
\boxed{z=(u,X),\qquad j(u,X)=(u,-X).}
\]

**Status:** local straightening `KNOWN_THEOREM` in finite dimension; use on the field-theory reduced patch remains local/formal. The gauge-even/physical-odd split is previous `PROVED_HERE`.

---

## Iteration 5 — Regular odd graph

A smooth equivariant endpoint graph may be as simple as

\[
\boxed{\mathscr K(u,X)=A(u)X}
\]

at leading order.

Then

\[
\mathscr K(u,-X)=-\mathscr K(u,X)
\]

and no singularity occurs at `X=0` if `A` is regular.

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Odd Taylor parity

For a smooth graph with exact oddness in `X`, all even Taylor coefficients in `X` vanish at the symmetric locus:

\[
\boxed{D_X^{2m}\mathscr K(u,0)=0.}
\]

The expansion is therefore

\[
\boxed{\mathscr K=A X+C_3[X^3]+C_5[X^5]+\cdots.}
\]

**Status:** `KNOWN_THEOREM`/standard parity consequence; application `PROVED_HERE`.

---

## Iteration 7 — This matches the existing linear inverse-coframe tangent

At the common point the projective inverse-coframe audit found, for a physical odd coframe tangent,

\[
\boxed{\delta\mathcal K=-2e^{-1}(\delta e_+)e^{-1}.}
\]

Thus the leading coefficient `A` is not merely allowed; a nonzero linear odd map is already required by the Janus physical tangent.

**Status:** previous `PROVED_HERE`.

---

## Iteration 8 — Smooth departure from symmetry

Let a parent trajectory satisfy

\[
X(t_c)=0,
\qquad
\dot X(t_c)\neq0.
\]

Then

\[
\mathcal K(t)=A X(t)+O(X^3)
\]

gives

\[
\boxed{\dot{\mathcal K}(t_c)=A\dot X(t_c)}
\]

with no square-root divergence.

**Status:** `PROVED_HERE`.

---

## Iteration 9 — No endpoint IFT rank loss is required

The graph may be imposed by the regular equation

\[
\boxed{\Phi(z,\mathcal K)=\mathcal K-\mathscr K(z)=0.}
\]

for which

\[
D_{\mathcal K}\Phi=I
\]

identically.

**Status:** `PROVED_HERE`.

Hence the endpoint auxiliary remains an ordinary zero-DOF graph even at the symmetric parent state.

---

## Iteration 10 — Where the instability must then live

If the cosmological history starts on the symmetric solution `X=0` and develops `X != 0`, the instability is a property of the **parent reduced dynamics** in the odd physical sector, not of the endpoint graph constraint.

**Status:** `PROVED_HERE` architecture consequence.

---

## Iteration 11 — This does not add a second graviton

`X` belongs to the one parent gravitational phase space.  Its conjugate is part of the already-counted parent pair; `K=K[z]` has no independent conjugate momentum.

**Status:** `PROVED_HERE` phase-space counting.

---

## Iteration 12 — Radiation phase `delta` becomes ordinary state dependence

Since the homogeneous projective coordinate

\[
k=1/a-1/b
\]
can be a regular function of the one parent state, the radiation relative phase

\[
\delta=\sqrt{b^2+K_r}-\sqrt{a^2-K_r}
\]
may vary from one Cauchy solution to another without being an extra gravitational DOF.

**Status:** `PROVED_HERE` as a counting/coordinate statement.

Here `K_r` denotes the radiation constant to avoid confusing it with the soldering `mathcal K`.

---

## Iteration 13 — Correct predictivity criterion

The completion does **not** need a universal numerical value of `delta`.

It needs the map

\[
\boxed{z\mapsto(g_+[z],g_-[z])}
\]

to be single-valued on the physical branch.

Then every relative cosmological integration constant must be a function of ordinary parent Cauchy data and matter charges.

**Status:** `PROVED_HERE`.

---

## Iteration 14 — What would really signal an extra mode

A second relative DOF appears only if, at fixed parent physical state and fixed matter data, multiple continuously inequivalent endpoints remain:

\[
\boxed{z\ \text{fixed},\qquad \mathcal K(s)\ \text{continuous and physically distinct}.}
\]

**Status:** `PROVED_HERE` criterion.

Discrete deck-related descriptions require a separate branch/superselection analysis but do not automatically add a canonical pair.

---

## Iteration 15 — Source statement revisited

Petit–Margnat–d'Agostini (2025) state that they believe the strong asymmetry arises from an instability of the coupled equations in the variable-constants regime, starting from a fully symmetrical system.

**Status:** `SOURCE_JANUS`.

The source does not locate the instability in an auxiliary endpoint selector.

---

## Iteration 16 — One-parent interpretation of that source program

A completion-compatible interpretation is:

\[
\boxed{X=0\ \text{symmetric parent solution becomes dynamically unstable},}
\]

and the readouts respond through

\[
\boxed{\mathcal K=\mathscr K(X),\qquad \mathscr K(-X)=-\mathscr K(X).}
\]

**Status:** `CONJECTURE`, not `SOURCE_JANUS`.

---

## Iteration 17 — Parent stability becomes the new test

The relevant quadratic object is the reduced parent Hamiltonian Hessian in the deck-odd physical sector around the symmetric cosmological background:

\[
\boxed{\delta^2 H_{red}|_{odd}.}
\]

A negative/unstable direction could realize the source intuition; a positive-definite Hessian would block spontaneous linear instability in that background.

**Status:** `KNOWN_THEOREM` stability criterion; actual sign `OPEN`.

---

## Iteration 18 — Matter can participate without becoming a new graviton

The odd parent gravitational equation is sourced at linear level by the chain-rule difference

\[
T_+-T_-.
\]

Therefore asymmetric matter initial data can drive `X` away from zero even if the pure-gravity odd Hessian is stable.

**Status:** source-difference `PROVED_HERE`; cosmological instability mechanism `CONJECTURE`.

---

## Iteration 19 — Exact symmetric matter requires a sharper test

If the two matter sectors are exactly deck-related so that their parent odd source cancels at the symmetric point, then spontaneous departure requires an actual instability/noise/boundary perturbation of the parent odd mode.

**Status:** `PROVED_HERE` linear source statement; nonlinear fate `OPEN`.

---

## Iteration 20 — The pitchfork remains useful, but moves location

A pitchfork may still occur in the **parent reduced Hamiltonian/effective equation for `X`**, rather than in the zero-DOF endpoint graph.

For example a reduced equation with an even effective potential

\[
V(X;\lambda)=\tfrac12a(\lambda)X^2+\tfrac14bX^4+\cdots
\]

has an odd stationarity equation.

**Status:** `KNOWN_THEOREM` toy mechanism; not a Janus derivation.

---

## Iteration 21 — This relocation avoids the graph Dirac singularity

If the endpoint graph is simply `K-Kscr(X)=0`, its second-class rank stays regular even when the parent Hessian changes sign.

**Status:** `PROVED_HERE` in the finite-dimensional local graph model.

This is structurally preferable to putting the criticality in an auxiliary zero-DOF constraint.

---

## Iteration 22 — But physical stability must now be honest

A genuine parent negative Hessian direction is not automatically desirable.  One must distinguish:

- a finite-time classical instability of a symmetric cosmological solution;
- an unbounded Hamiltonian/ghost instability.

The former can be physical; the latter is unacceptable.

**Status:** `KNOWN_THEOREM`/standard stability distinction.

---

## Iteration 23 — One graviton kinetic sign remains protected locally

The existing TT kinetic Hessian and finite `O_3` graph reduction retain the one-parent GR/Holst kinetic sign.  Therefore any desired cosmological odd instability should arise from an effective potential/background mode, not a second negative kinetic spin-2.

**Status:** previous `PROVED_HERE`.

---

## Iteration 24 — New no-go for a purely convex selector potential

If one tries to generate asymmetry solely by minimizing a strictly convex, positive-definite fiber distance in `K` at fixed symmetric `z`, the unique minimizer is the symmetric point and no broken pair arises.

**Status:** `KNOWN_THEOREM` for strict convexity; application `PROVED_HERE`.

Thus a positive metric-distance principle alone cannot explain symmetry breaking.

---

## Iteration 25 — Pseudo-Born indefiniteness may matter, but is not yet a solution

The older complex/Born work found an indefinite pseudo-Born structure in the realification of a Hermitian space with compatible real structure.  Such indefiniteness means a naive positive-distance argument is not forced.

**Status:** algebraic pseudo-Born construction previous `PROVED_HERE`; using it to generate the cosmological parent instability `CONJECTURE`.

---

## Iteration 26 — Revised selector target

Instead of searching for a bifurcating auxiliary equation `Phi(lambda,K)=0`, the cleaner target is a regular reconstruction

\[
\boxed{\Phi(z,K)=K-\mathscr K[z]=0,}
\]

where `mathscr K` is deck-equivariant and has the already-calibrated linear tangent.

**Status:** `CONJECTURE` as full nonlinear construction; local algebraic properties `PROVED_HERE`.

---

## Iteration 27 — Revised symmetry-breaking target

Separately, test the parent reduced cosmological dynamics for the deck-odd physical mode:

\[
\boxed{X=0\ \text{solution: stable, unstable, or sourced?}}
\]

This question belongs to the Hamiltonian/background dynamics, not endpoint graph rank.

**Status:** `OPEN`.

---

## Iteration 28 — Lean-verifiable correction kernel

Lean can kernel-check the elementary counterexample to the over-broad inference:

\[
\kappa(x)=c x
\]

is deck odd, regular, vanishes at the fixed point, and is nonzero for `c != 0`, `x != 0`.

It can also verify that a graph selector `Phi(x,k)=k-cx` has constant derivative one in `k` algebraically.

**Status:** formalization target.

---

## Iteration 29 — Corrected hierarchy

1. Fixed parent `z_*` + deck fixed + unique equivariant graph ⇒ `K=0`: **PROVED_HERE**.
2. Nonzero `±K` over the same fixed `z_*` ⇒ nonuniqueness/rank/bifurcation somewhere: **PROVED_HERE**.
3. Parent trajectory leaves fixed set `X=0` ⇒ regular odd `K(X)` can become nonzero: **PROVED_HERE**.
4. Janus primordial asymmetry is actually generated by an instability of the one-parent `X` mode: **CONJECTURE**.
5. A second spin-2 is needed for that instability: **REFUTED** as a logical necessity.

---

## Iteration 30 — New P0

The strongest next calculation is now two-part:

### P0-1 — Regular endpoint graph coefficient

Use the projective/inverse-coframe and source-target geometry to determine as much as possible of

\[
\mathscr K=A X+C_3[X^3]+\cdots
\]

while preserving one Diff/Lorentz and the source Jacobian.

### P0-2 — Parent symmetric-background odd stability

Derive the homogeneous reduced Hamiltonian/evolution operator for the one existing odd physical gravitational mode around the symmetric primordial branch, including the two matter sectors, and determine whether `X=0` is stable, unstable, or merely source-driven.

This avoids manufacturing a new endpoint bifurcation field and is more faithful to the one-parent architecture.

---

# Pass ledger

## `PROVED_HERE`
- A unique deck-equivariant graph vanishes at a deck-fixed parent state.
- The same graph may become nonzero smoothly when the parent state leaves the fixed submanifold.
- A regular graph `Phi=K-Kscr(z)` has no selector rank loss and no extra auxiliary canonical pair.
- The radiation relative phase may depend on ordinary parent Cauchy data without constituting an extra gravitational DOF.
- The correct extra-mode test is continuous endpoint nonuniqueness at fixed parent state, not solution-to-solution variation of `delta`.

## `KNOWN_THEOREM`
- Odd smooth maps have only odd Taylor jets at the fixed point.
- Strictly convex fiber potentials have unique minimizers and cannot generate a broken pair at fixed symmetric base data.

## `SOURCE_JANUS`
- The 2025 variable-constants paper states that the authors believe the strong asymmetry arises from an instability of a fully symmetrical coupled system; the instability calculation is not supplied there.

## `REFUTED`
- Spontaneous Janus asymmetry necessarily requires a singular/multibranch **endpoint selector**.
- A solution-dependent radiation relative phase is by itself evidence of a second graviton.

## `CONJECTURE`
- The published-program asymmetry can be realized as instability/source-driven evolution of the existing one-parent deck-odd physical mode, with a regular zero-DOF endpoint graph.
- Pseudo-Born structure may provide a natural background potential/connection controlling this odd-mode dynamics.
