# Half-density AGM identity and ultralocal HDA pass

**Date:** 2026-09-11

## Executive result

The half-determinant hyperbolic interaction has a much simpler exact form. For positive oriented volume densities `nu_+`,`nu_-`, define
\[
\nu_0=\sqrt{\nu_+\nu_-},\qquad \sigma=\log(\nu_+/\nu_-).
\]
Then
\[
\boxed{\nu_0\left[1-\cosh(\sigma/2)\right]
=\sqrt{\nu_+\nu_-}-\frac{\nu_++\nu_-}{2}
=-\frac12(\sqrt{\nu_+}-\sqrt{\nu_-})^2.}
\]

**Status:** `PROVED_HERE` by elementary algebra.
The old 2007 half-angle profile is therefore exactly the negative arithmetic--geometric-mean deficit of the two four-volume densities, equivalently minus the squared distance between their positive half-densities.

No probabilistic interpretation is assumed. The identity only shows that the apparently special half-angle is algebraically canonical once square-root densities are used.

## 1. Covariant interaction in half-density form

With the common scale compensator,
\[
S_{1/2}=-\frac13\int \phi^4(\sqrt{\nu_+}-\sqrt{\nu_-})^2.
\]
The square of a difference of two half-densities is a density under the single common Diff, and is manifestly deck-even.

At `nu_+=nu_-` its first variation vanishes and its quadratic form is negative in the relative volume direction.

**Status:** `PROVED_HERE`.
## 2. Restricted ADM scalar-bracket lemma

Consider a canonical parent scalar constraint deformed by an ultralocal configuration potential density,
\[
C[N]=C_0[N]+V[N],\qquad V[N]=\int d^3x\,N\,v(q),
\]
with no momentum dependence and no spatial derivatives in `v`. Then
\[
\{V[N],V[M]\}=0.
\]
Moreover the only cross bracket uses `delta C_0/delta p`; it is local and proportional to `NM`. Therefore
\[
\{C_0[N],V[M]\}+\{V[N],C_0[M]\}=0
\]
by antisymmetry under `N<->M`.

Hence the scalar--scalar HDA bracket is unchanged by such a potential.

**Status:** `PROVED_HERE` for the stated canonical class; this is the standard ultralocal-potential cancellation mechanism.
The momentum constraint also remains compatible whenever `v(q)` is a scalar density under the parent spatial Diff.

## 3. Application and scope

Before graph elimination, the half-density interaction is ultralocal in the auxiliary readout coframes and contains no readout momenta. Therefore it has precisely the benign potential form on the enlarged master phase space.

If the graph/localizer constraints are regular second class and the full graph is parent-Diff equivariant, Dirac reduction preserves the first-class algebra of the surviving parent constraints.

**Status:** `KNOWN_THEOREM` for regular Dirac reduction plus the current `PROVED_HERE` graph assumptions through the established completion order.

This is a genuine HDA PASS for the new interaction **conditional on the already-open all-order reconstruction/localizer existence problem**. It is not a proof that an arbitrary momentum-dependent or nonlocal reduced representative can be inserted directly into ADM without the graph auxiliaries.

## 4. Remaining danger

The interaction changes only the potential sector; it cannot create a new canonical pair by itself. But it can change the reduced scalar stability matrix after constraint elimination. The next required calculation is therefore the Schur-reduced odd Hessian on the gravity+matter relational pair and the physical freezeout selector, not another primitive HDA repair.