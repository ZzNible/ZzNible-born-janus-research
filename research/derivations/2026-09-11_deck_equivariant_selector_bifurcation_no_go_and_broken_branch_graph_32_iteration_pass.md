# Deck-equivariant selector bifurcation no-go — why a globally regular unique soldering graph cannot also generate Janus asymmetry

**Date:** 2026-09-11

## Executive result

The current Born–Janus program had narrowed the endpoint problem to finding a geometric graph condition

\[
\Phi(z,\mathcal K)=0,
\qquad
D_{\mathcal K}\Phi\ \text{invertible},
\]

so that the inverse-coframe soldering variable

\[
\mathcal K=e_+^{-1}-e_-^{-1}
\]

would be locally reconstructed as a unique functional

\[
\mathcal K=\mathscr K[z]
\]

without introducing a second canonical pair.

A new symmetry argument shows that this cannot be the **global** story if one simultaneously wants the asymmetry to emerge from a deck-symmetric primordial state.

Assume a deck involution

\[
j:z\mapsto jz,
\qquad
\mathcal K\mapsto-\mathcal K,
\]

and an equivariant selector whose solution set is preserved:

\[
\Phi(jz,-\mathcal K)=\mathcal R\,\Phi(z,\mathcal K)
\]

for an invertible target action `R`.  At a deck-fixed state `z_*`, if the equation has a **unique** local solution `mathcal K_*`, then deck equivariance produces a second solution `-mathcal K_*`.  Uniqueness therefore forces

\[
\boxed{\mathcal K_*=0.}
\]

Consequently, an invertible-IFT selector through a symmetric point cannot produce two nonzero broken branches `±mathcal K` from that point.  Genuine spontaneous branch formation requires one of:

1. `D_K Phi` loses invertibility at the bifurcation;
2. the solution set is globally multivalued/branched;
3. the symmetric point is not in the same regular selector patch;
4. an external/non-dynamical branch datum explicitly breaks the deck.

Thus:

\[
\boxed{
\texttt{REFUTED: one globally regular deck-equivariant unique graph selector both crosses the symmetric point and generates nonzero Janus asymmetry.}
}
\]

This is not a no-go for the one-parent architecture.  It changes the required global geometry:

\[
\boxed{
\text{regular one-parent graph on each broken branch}
+\text{singular/stratified bifurcation set}
+\text{discrete branch choice},
}
\]

with no new continuous canonical pair required.

The result fits an explicit statement in the 2025 Petit–Margnat–d'Agostini variable-constants paper: the authors say they believe the strong asymmetry arises from an instability of the coupled equations in the variable-constant regime and display a “fully symmetrical system” as the starting point.  That statement is `SOURCE_JANUS`; our bifurcation theorem is `PROVED_HERE` and is a constraint on any proposed completion, not something claimed in the source.

---

## Iteration 1 — Current endpoint variable

Use the inverse-coframe relative variable

\[
\mathcal K=e_+^{-1}-e_-^{-1}.
\]

Sheet exchange gives

\[
\boxed{\mathcal K\mapsto-\mathcal K.}
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 2 — Desired graph selector

The natural predictivity target is an equation

\[
\boxed{\Phi(z,\mathcal K)=0}
\]

with a regular partial derivative in the relative direction.

If

\[
D_{\mathcal K}\Phi(z_0,\mathcal K_0)
\]

is invertible, the implicit-function theorem gives a locally unique graph

\[
\mathcal K=\mathscr K[z].
\]

**Status:** `KNOWN_THEOREM` plus proposed application.

---

## Iteration 3 — Why this looked ideal

A unique graph `mathcal K=mathscr K[z]` would make all homogeneous relative phases, including the radiation `delta`, functions of the single parent state rather than independent gravitational data.

**Status:** `PROVED_HERE` as a phase-space counting statement.

---

## Iteration 4 — Impose deck equivariance

Let `j` be the parent deck.  Require the selector zero set to be equivariant:

\[
\boxed{\Phi(jz,-\mathcal K)=\mathcal R\Phi(z,\mathcal K)}
\]

with invertible target representation `mathcal R`.

Then

\[
\Phi(z,\mathcal K)=0
\Rightarrow
\Phi(jz,-\mathcal K)=0.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 5 — Symmetric parent state

At a symmetric state,

\[
\boxed{jz_*=z_*.}
\]

This is the abstract completion analogue of a fully symmetric two-sector configuration.

**Status:** definition.

---

## Iteration 6 — Deck generates the partner solution

If

\[
\Phi(z_*,\mathcal K_*)=0,
\]

then equivariance gives

\[
\boxed{\Phi(z_*,-\mathcal K_*)=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 7 — Uniqueness forces the fixed relative point

If the selector has only one solution near `(z_*,mathcal K_*)`, both `mathcal K_*` and `-mathcal K_*` must coincide:

\[
\mathcal K_*=-\mathcal K_*.
\]

Over a real vector space,

\[
\boxed{\mathcal K_*=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 8 — IFT consequence

If `D_K Phi` is invertible at a symmetric zero `(z_*,0)`, the IFT gives a unique local branch through that point.

Deck equivariance then maps that branch to itself and enforces the odd relation

\[
\boxed{\mathscr K[jz]=-\mathscr K[z].}
\]

At the fixed base point this again gives `mathscr K[z_*]=0`.

**Status:** `KNOWN_THEOREM` + `PROVED_HERE` equivariant corollary.

---

## Iteration 9 — What uniqueness cannot produce

A genuine symmetry-breaking pattern requires, for the same symmetric control state or as a control parameter crosses a critical point, two deck-related nonzero branches

\[
\boxed{\mathcal K_+(\lambda)=-\mathcal K_-(\lambda)\neq0.}
\]

A single locally unique IFT branch cannot contain both.

**Status:** `PROVED_HERE`.

---

## Iteration 10 — Minimal bifurcation condition

For two nonzero branches to meet the symmetric branch continuously, local uniqueness must fail at the meeting point.

Therefore a necessary condition is

\[
\boxed{D_{\mathcal K}\Phi\ \text{non-invertible at the bifurcation point}}
\]

or failure of some other IFT hypothesis.

**Status:** `PROVED_HERE` as an IFT contrapositive.

---

## Iteration 11 — Simple scalar normal form

The canonical toy normal form is

\[
\Phi(\lambda,k)=k(k^2-\lambda).
\]

For `lambda<0`, only `k=0` is real.  For `lambda>0`,

\[
k=0,\qquad k=\pm\sqrt\lambda.
\]

At `(lambda,k)=(0,0)`,

\[
\partial_k\Phi=0.
\]

**Status:** `KNOWN_THEOREM`/elementary bifurcation example, not a proposed Janus equation.

---

## Iteration 12 — Do not promote the pitchfork form

Nothing in the current Janus sources fixes `Phi=k(k^2-lambda)` or any Landau potential.

**Status:** `REFUTED` as an inference from the symmetry theorem.

The theorem only requires singularity/multibranching if spontaneous deck breaking occurs.

---

## Iteration 13 — Source statement on asymmetry

The 2025 variable-constants paper states that the authors believe the strong asymmetry arises from an instability of the two coupled field equations in the variable-constants regime and labels the precursor as a fully symmetrical system.

**Status:** `SOURCE_JANUS`.

It is explicitly described there as a belief/current work, not a completed published instability calculation.

---

## Iteration 14 — Completion consequence of the source statement

If we choose to preserve that Janus programmatic idea, our global selector should **not** be demanded to remain regular across the primordial symmetric/broken transition.

**Status:** `PROVED_HERE` conditional consequence.

---

## Iteration 15 — Local regularity can survive after breaking

Away from the bifurcation set, on one chosen broken branch,

\[
D_{\mathcal K}\Phi\ \text{may again be invertible}.
\]

Then

\[
\boxed{\mathcal K=\mathscr K_\pm[z]}
\]

is locally unique on that branch.

**Status:** `KNOWN_THEOREM` conditional application.

---

## Iteration 16 — No extra continuous DOF is required by branch multiplicity

A finite/discrete choice between connected local solution branches does not by itself add a canonical pair.  It is analogous to choosing a connected component or superselection branch.

**Status:** `PROVED_HERE` at classical phase-space counting level, assuming no continuous modulus remains on a branch.

---

## Iteration 17 — But a continuous family would be dangerous

If for fixed parent `z` the selector admits a continuous family

\[
\mathcal K(s),
\]

then the endpoint remains underdetermined unless that parameter is gauge, fixed by boundary data, or constrained by another zero-DOF equation.

**Status:** `PROVED_HERE`.

---

## Iteration 18 — Radiation `delta` reinterpreted

The radiation relative-origin constant `delta` is a coordinate on the homogeneous relative endpoint/soldering data.  It is harmless if the selected broken branch fixes it as a function of the parent state and charges.

**Status:** previous `PROVED_HERE`.

---

## Iteration 19 — Deck symmetry alone cannot choose the sign branch

At a symmetric control point, deck symmetry treats `+mathcal K` and `-mathcal K` equally.  Therefore the symmetry itself cannot select one sign without additional orientation/boundary/history data.

**Status:** `PROVED_HERE`.

---

## Iteration 20 — JSG grading is compatible with branch exchange, not sign selection

The current JSG audit gives a nontrivial discrete grading (`P^mu` odd under PT, `J^{mu nu}` even).  Such a grading can identify how branches are exchanged, but no audited equation fixes a cosmological branch sign/amplitude from that grading alone.

**Status:** first clause `SOURCE_JANUS`/previous audit; second clause `PROVED_HERE` scope statement.

---

## Iteration 21 — Midpoint geometry does not cure the bifurcation theorem

The dynamic midpoint representation

\[
g_\pm=s^{1/2}e^{\pm X}s^{1/2}
\]

makes the deck action `X->-X` transparent.  At a deck-fixed state `X=0`.

A unique regular equivariant equation for `X` therefore has the same theorem: it cannot produce two nonzero `±X` branches through the fixed point while retaining local uniqueness.

**Status:** `PROVED_HERE`.

---

## Iteration 22 — Inverse-coframe formulation is even sharper

Because

\[
F_{\mathcal K}^{-1}=F_{-\mathcal K},
\]

the two broken branches are literally inverse projective transvections.

**Status:** previous `PROVED_HERE`.

Thus the natural global picture is a pair of inverse branch charts glued at a singular symmetric stratum.

**Status:** `CONJECTURE` as global geometry.

---

## Iteration 23 — Source-target graph implication

The embedding/FP/localizer sector may still be zero-DOF and regular on each broken chart.  The loss of invertibility may live only in the endpoint selector block `Phi`, not in the parent HDA gauge-fixing block.

**Status:** `CONJECTURE` but structurally important separation.

Do not confuse endpoint bifurcation rank loss with a gravitational kinetic rank loss.

---

## Iteration 24 — Constraint classification warning

If `Phi=0` is imposed with an auxiliary multiplier, at the bifurcation point its linearized selector rank drops.  One must redo the Dirac rank analysis there; the previous regular second-class graph theorem cannot simply be extrapolated through the singular stratum.

**Status:** `KNOWN_THEOREM`/`PROVED_HERE` consequence of regular constraint theory.

---

## Iteration 25 — Broken branch Dirac rank

On a branch where `D_K Phi` is invertible, an auxiliary graph pair `(K,lambda)` with no kinetic term remains algebraically eliminable and carries zero symplectic pullback, just as in the existing graph-master theorem.

**Status:** `PROVED_HERE` conditional on the same regularity assumptions.

---

## Iteration 26 — New no-go statement

\[
\boxed{
\texttt{NG candidate: globally regular unique deck-equivariant endpoint graph through a symmetric point cannot realize spontaneous nonzero soldering asymmetry.}
}
\]

**Status:** `REFUTED` architecture subclass / theorem `PROVED_HERE`.

---

## Iteration 27 — Minimal escape

The minimal surviving architecture is

\[
\boxed{
\mathcal P_{parent}
\xrightarrow{\text{one phase space}}
\left\{
\begin{array}{l}
\mathscr K_+[z]\\
\mathscr K_-[z]=-\mathscr K_+[jz]
\end{array}
\right.
}
\]

on broken patches, with a singular/bifurcation matching locus.

**Status:** `CONJECTURE` global realization; local branch form follows from IFT when regular.

---

## Iteration 28 — What would falsify even this escape

The branch construction fails if, away from the bifurcation locus, any of the following occurs:

1. `D_K Phi` remains singular on an open set;
2. a continuous relative modulus survives at fixed parent state;
3. the branch graph requires a new kinetic field;
4. the graph is not Diff/Lorentz equivariant;
5. the induced matter chain rule fails the source-law/HDA tests.

**Status:** `PROVED_HERE` falsification ladder.

---

## Iteration 29 — Best candidate for the control parameter

The source corpus suggests the primordial variable-constant regime and its instability as the natural control region, but it does not provide the actual invariant scalar that crosses the bifurcation.

Candidates include invariant density/curvature combinations or Born-geometric invariants.

**Status:** source region `SOURCE_JANUS`; candidate invariant `CONJECTURE`.

---

## Iteration 30 — Why a bare matter density control is not automatically acceptable

Using a matter density directly in `Phi` would make the physical metric reconstruction matter-state dependent.  That is not automatically forbidden, but it changes the current minimal architecture and must be rechecked against independent own-sheet matter equations and mixed-source HDA constraints.

**Status:** `PROVED_HERE` scope warning.

A pure geometric/Born control parameter is preferable if it exists.

---

## Iteration 31 — Lean-verifiable kernel

The core finite-dimensional implication is suitable for Lean:

- if `sol k` and deck invariance gives `sol (-k)`;
- if solutions are unique;
- then `k=-k` and hence `k=0` over `R`.

A second theorem can encode branch pairing:

\[
sol(k)\Rightarrow sol(-k),
\]

so any nonzero solution has a distinct partner.

These do not formalize the Banach-space IFT itself, but they kernel-check the exact symmetry/uniqueness algebra used in the no-go.

**Status:** formalization target.

---

## Iteration 32 — Updated frontier

The endpoint problem is no longer simply:

\[
\text{find one regular global }\Phi(z,\mathcal K)=0.
\]

It is:

\[
\boxed{
\text{construct a deck-equivariant branched selector whose broken branches are individually regular and zero-DOF,}
}
\]

\[
\boxed{
\text{and whose singular stratum can represent the primordial symmetry-breaking transition without creating a new graviton.}
}
\]

The next decisive calculation is therefore a **normal-form analysis of the selector near the symmetric stratum**, followed by a Dirac-rank analysis on and off that stratum.  A cubic pitchfork is only a toy template; the actual invariant `Phi` must be derived from the Born/source-target geometry rather than imposed.

---

# Pass ledger

## `PROVED_HERE`
- Deck equivariance plus a deck-fixed parent state maps any endpoint solution `K` to `-K` at the same parent state.
- Local uniqueness then forces `K=0`.
- Therefore a locally invertible IFT graph cannot generate two nonzero broken branches through the symmetric point.
- Spontaneous branch formation requires loss of regular uniqueness at the bifurcation or a global branch/multivalued structure.
- Discrete branch multiplicity does not by itself add a continuous canonical pair.

## `KNOWN_THEOREM`
- Implicit-function theorem: invertible partial derivative gives a locally unique graph.
- Rank loss invalidates direct use of the regular second-class graph reduction theorem at the singular point.

## `SOURCE_JANUS`
- The 2025 variable-constants paper says the authors believe the strong asymmetry arises from an instability in the coupled equations in the variable-constant regime and displays a fully symmetric precursor system.

## `REFUTED`
- A globally regular, locally unique, deck-equivariant endpoint graph can both pass through the symmetric point and realize spontaneous nonzero Janus asymmetry.
- Deck/JSG symmetry alone selects one of the two broken signs.

## `CONJECTURE`
- The correct global completion is stratified: two regular broken branch graphs exchanged by deck and glued through a singular symmetric stratum.
- The bifurcation control invariant can be constructed from Born/source-target geometry without direct matter-dependent metric reconstruction.
