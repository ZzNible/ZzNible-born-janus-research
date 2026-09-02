# Born-Janus handoff after q-only Newtonian-vs-dust no-go

**Date:** 2026-09-02

## CURRENT FRONTIER

The latest decisive result is:

\[
\boxed{
\text{same local q-only scalar reflection}
+\text{static Newtonian Janus lapse jet}
+\text{positive minus-dust cosmological repulsion}
}
=\texttt{REFUTED}.
\]

See:

`research/derivations/2026-09-02_q_only_midpoint_newtonian_vs_dust_repulsion_no_go.md`

commit `0f2bff35346ee32f8a5f14c0c37572e75f076f01`.

The proof is local and independent of the nonlinear details of the midpoint. If the homogeneous conformal scalar is reflected, then with `delta=delta ln a` one has

\[
\alpha:=\frac{d\ln u}{d\delta}=-\frac12.
\]

The static Newtonian lapse sign fixes

\[
\beta:=g'(0)=-4.
\]

For positive minus dust entering the parent scalar constraint as `-mu E_- exp(g)`, the midpoint acceleration is

\[
\ddot a_*=
\frac{\mu E_-}{6a_*^2}(1-\alpha\beta)
=-\frac{\mu E_-}{6a_*^2}<0.
\]

Thus the same local scalar/lapse rule that gives the desired static Janus sign makes minus dust attractive/decelerating in the homogeneous zero mode.

## IMPORTANT SCOPE

This does **not** refute all one-phase-space completions. It refutes the q-only route in which the same local scalar reflection rule is applied to both:

- local/nonzero scalar modes (Newtonian/Coulomb sector), and
- the global homogeneous conformal zero mode.

The most conservative surviving route is now a **local/global scalar split**:

\[
\boxed{
\text{local/nonzero scalar modes: Janus odd reflection},
\qquad
\text{global homogeneous conformal mode: separate finite-dimensional Born rule}.
}
\]

This is analogous in spirit to the already established need for a finite-dimensional global Poincare-charge section while keeping one local gravitational phase space.

## DO NOT REOPEN WITHOUT NEW REASON

- universal physical `-I` antipode: refuted/scoped;
- two independent EH/GR gravities: abandoned;
- generic explicit `pi_TT` readout dependence: excluded in globally stable minimal branch;
- CMC-vacuum Yamabe midpoint `Rbar=-(2/3)K^2`: failed mixed-KG Legendre-rank test;
- optimizing only the lapse function `g` cannot save that midpoint for arbitrary mixed positive KG states;
- q-only `r=0` midpoint with the **same** local rule on the homogeneous zero mode: now refuted by Newtonian-vs-dust sign conflict.

## STILL ALIVE

- one parent gravitational phase space;
- one spatial Diff group;
- common TT graviton;
- constrained local scalar odd response;
- two independent positive-energy matter sectors;
- global/boundary/synchronization data allowed if finite-dimensional and nonpropagating;
- preferred foliation / Born / midpoint structures as constitutive data, not extra propagating fields.

## NEXT HIGH-VALUE TEST

Construct a Diff-covariant split of the conformal scalar into:

1. a local/nonzero-mode part fixed by the normalized Yamabe/elliptic projector and reflected with eigenvalue `-1`;
2. one global volume/Yamabe zero mode with an independent finite-dimensional map.

Then test whether the global map can:

- give minus-dust cosmological repulsion;
- preserve the local static Newtonian sign;
- introduce no new local canonical pair;
- remain compatible with one scalar multiplier and the preferred-foliation Dirac count;
- avoid the mixed-KG Legendre no-go by keeping local momentum sensitivity small/zero;
- define a predictive rule rather than an arbitrary synchronization function.

A natural variable is the logarithmic volume

\[
\zeta:=\frac16\ln\frac{V[q]}{V_*(T)}
\]

on compact/normalized leaves, with local conformal field constrained to zero mean. The candidate global deck could act on `(zeta,P_zeta)` by a finite-dimensional anti-symplectic involution selected by Born/JSG data, while the local scalar field is reflected elliptically.

Whether such a split can be made without creating a genuine new homogeneous gravitational DOF is the immediate question.

## RECENT COMMITS TO READ FIRST

- `60939489...` previous checkpoint after mixed-KG Legendre no-go
- `ecb256c3...` clock-normalized Yamabe midpoint, exact `r=0`
- `0f2bff35...` q-only Newtonian-vs-dust local no-go (latest derivation)

## RESTART PROMPT

“Reprends Born-Janus depuis `research/checkpoints/2026-09-02_handoff_after_q_only_newtonian_dust_no_go.md` dans le repo canonique. Continue exactement au CURRENT FRONTIER. Ne réouvre pas le q-only universal zero-mode route sans nouvelle hypothèse. Construis et falsifie d'abord un split Diff-covariant local/global du mode scalaire, avec un seul phase space et aucun nouveau DOF local.”
