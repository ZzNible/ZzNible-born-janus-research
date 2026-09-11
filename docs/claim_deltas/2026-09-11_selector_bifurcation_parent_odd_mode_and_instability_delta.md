# Claim delta — selector bifurcation, parent odd-mode escape, and healthy instability

**Date:** 2026-09-11

This delta supersedes any broader reading of the immediately preceding endpoint-selector bifurcation note. The fixed-base theorem remains valid; the claim that asymmetry dynamics requires endpoint-selector singularity is narrowed/refuted.

## Claims

### BJ-C296 — Fixed-base deck uniqueness theorem
**Status: PROVED_HERE**

At a deck-fixed parent state `jz=z`, if the endpoint solution set is deck invariant under `K -> -K` and locally unique, the selected relative endpoint is `K=0`.

### BJ-C297 — Nonzero fixed-base endpoint implies nonuniqueness
**Status: PROVED_HERE**

At a deck-fixed parent state, any nonzero endpoint solution has a distinct deck partner. Hence a unique fixed-base selector cannot support nonzero `±K` there.

### BJ-C298 — Regular broken selector graph is zero-DOF
**Status: PROVED_HERE**

For a non-kinetic auxiliary selector `Phi(z,K)=0` with `D_K Phi` invertible, the selector/multiplier block is second-class and carries no auxiliary physical canonical pair.

### BJ-C299 — Critical pitchfork presentation can be irregular without a new continuous mode
**Status: PROVED_HERE**

In the toy selector `Phi(lambda,k)=k(k^2-lambda)`, the critical equation is `k^3=0`, whose real zero set is `k=0` although its displayed linearization vanishes. Rank loss of this irregular presentation does not by itself prove a new continuous degree of freedom.

### BJ-C300 — C1 pitchfork tangency condition
**Status: PROVED_HERE**

For a C1 broken branch satisfying `k^2=lambda` and reaching `k=lambda=0`, the chain rule forces `dot lambda=0` at the meeting point. A transverse control crossing is incompatible with a finite C1 branch derivative.

### BJ-C301 — Parent odd-mode regular escape
**Status: PROVED_HERE**

If the parent reduced state has a deck-odd physical coordinate `X`, a regular equivariant endpoint graph `K=Kscr(X)` with `Kscr(-X)=-Kscr(X)` can vanish at `X=0` and become nonzero smoothly as the parent trajectory leaves the deck-fixed submanifold. Endpoint-selector rank loss is not required.

### BJ-C302 — Correct endpoint predictivity criterion
**Status: PROVED_HERE**

A solution-dependent radiation relative phase is not an extra gravitational DOF if it is a single-valued function of the ordinary one-parent Cauchy data and matter charges. A genuine extra relative mode would require continuous physical endpoint nonuniqueness at fixed parent state.

### BJ-C303 — Anti-symplectic odd-mode quadratic normal form
**Status: PROVED_HERE**

For local physical grading `j(Q,P)=(-Q,+P)` and invariant autonomous Hamiltonian, a scalar quadratic block can have `H2=A P^2/2+B Q^2/2` while a bare `QP` term is forbidden at a deck-fixed background.

### BJ-C304 — Positive-kinetic negative-potential instability
**Status: PROVED_HERE**

In the one-mode normal form, `A>0,B<0` yields `ddot Q=-AB Q` and therefore exponential linear instability of the symmetric background while retaining positive kinetic sign. This is a tachyonic/background instability, not a ghost.

### BJ-C305 — Quartic broken minima without second pair
**Status: PROVED_HERE**

For `V(Q)=B Q^2/2+C Q^4/4` with `B<0,C>0`, the nonzero stationary points satisfy `Q^2=-B/C` and have Hessian `-2B>0`. They are two deck-related values of the existing parent coordinate, not a new canonical pair.

### BJ-C306 — Primordial Janus instability as parent odd-mode instability
**Status: CONJECTURE**

The instability mentioned programmatically by Petit–Margnat–d'Agostini in the variable-constants regime may be realized in the completion as an instability of the existing one-parent deck-odd physical mode, with a regular zero-DOF endpoint graph. The actual reduced Hessian has not yet been derived.

### BJ-C307 — Source statement on primordial asymmetry
**Status: SOURCE_JANUS**

Petit–Margnat–d'Agostini (2025) state that they believe the strong asymmetry arises from an instability in the coupled field equations in the variable-constants regime and display a fully symmetrical precursor system. They do not provide the instability Hessian or selector normal form.

## No-go / refutation delta

### NG107 — Globally regular unique endpoint graph must bifurcate to produce any asymmetry
**Status: REFUTED**

Too broad. It is only true if nonzero endpoints are demanded over the same deck-fixed parent state. A regular deck-odd graph can become nonzero when the parent physical state itself leaves the fixed locus.

### NG108 — Selector rank loss automatically means a new graviton
**Status: REFUTED**

Critical rank loss can be an irregular/stratified constraint presentation; on regular branches the non-kinetic graph carries zero DOF. Full field-theory critical-stratum analysis remains open.

### NG109 — A solution-dependent radiation phase is itself a second gravitational degree of freedom
**Status: REFUTED**

Only independence from the one-parent Cauchy state would constitute an extra relative mode.

### NG110 — Healthy symmetry breaking requires negative kinetic spin-2
**Status: REFUTED**

A positive-kinetic existing parent mode can be unstable through a negative background potential Hessian and stabilized by even nonlinear terms.

### NG111 — Generic transverse simple-pitchfork endpoint crossing is C1 regular
**Status: REFUTED**

For `k^2=lambda`, C1 crossing through `k=lambda=0` requires `dot lambda=0`; a transverse crossing produces a square-root derivative singularity.

## Immediate P0

1. Derive, rather than assume, the reduced homogeneous deck-odd Hessian of the one-parent source-target Cartan/Holst system around the symmetric primordial background.
2. Determine the linear endpoint coefficient in `Kscr=A1 X+A3 X^3+...` from inverse-coframe/source-target geometry and existing linear Janus tangent.
3. Verify that any negative odd potential eigenvalue is a physical constrained mode, not gauge, while the kinetic quadratic form remains positive.
4. Only after this, study nonlinear stabilization and the variable-constants regime.
