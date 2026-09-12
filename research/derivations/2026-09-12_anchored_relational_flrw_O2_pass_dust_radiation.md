# Anchored relational FLRW observable: dust/radiation O(E^2) PASS

**Date:** 2026-09-12

## Executive result

A canonical transvection can change a constraint representative without changing physics, so matching only the coefficient `V=b/a` is insufficient. The correct next test is an anchored relational observable built from the two physical FLRW readouts themselves.

Write the deck-symmetric weak branch around common Milne `x=e^T` as

`log(a/x)=+epsilon r(T)+epsilon^2 S(T)+O(epsilon^3)`,

`log(b/x)=-epsilon r(T)+epsilon^2 S(T)+O(epsilon^3)`.

Define the directly readout-based observables

`R(T)=1/2 log(a/b)`, `C(T)=1/2 log(ab/x^2)`.

Then

`R=epsilon r+O(epsilon^3)`, `C=epsilon^2 S+O(epsilon^3)`.

Thus the odd relational separation is controlled by `r`, while the first nonlinear common backreaction is controlled by `S`. Status: `PROVED_HERE`.## Dust branch

The source-audited dust expansion gives

`r'+r=-(Gamma/2)e^{-T}`

and

`S'+S=Q_D(r,pi)`, `Q_D=2r^2-r pi-(1/2)pi^2`, `pi=2r+r'`.

The one-parent ADM/Holst homogeneous scalar with the affine signed dust charge reproduces both the first-order normalization and exactly the same second-order common forcing. Status: stored `PROVED_HERE`.

Fix one physical anchor time `T0` and impose the same readout data `R(T0)` and `C(T0)` as in the Janus target. Equivalently fix the same `r(T0)` and the same common homogeneous coefficient in `S(T0)`.

The two first-order ODEs for `r,S` are regular on the chosen monotone patch. By uniqueness, the one-parent candidate and the source target have identical `r(T)` and `S(T)` through the retained order.

Therefore

`R_parent(T)-R_Janus(T)=O(epsilon^3)`,

`C_parent(T)-C_Janus(T)=O(epsilon^3)`.

Status: `PROVED_HERE` on the anchored dust weak branch.## Radiation branch

For the internally consistent 2021 radiation branch,

`r'+r=-(Gamma/2)e^{-2T}`

and

`S'+S=Q_R(r,pi)`, `Q_R=3r^2-2r pi-(1/2)pi^2`.

The one-parent homogeneous scalar plus the strict own-sheet radiation block with the source-audited descriptor factor `lambda=b/a` reproduces the same first-order equation and exactly the same `Q_R` common forcing through `O(epsilon^2)`. Status: stored `PROVED_HERE`.

Fix the same physical anchor `R(T0),C(T0)` in the parent candidate and in the Janus target. ODE uniqueness again gives identical `r,S` on the common regular interval.

Hence

`R_parent(T)-R_Janus(T)=O(epsilon^3)`,

`C_parent(T)-C_Janus(T)=O(epsilon^3)`

on the anchored radiation weak branch. Status: `PROVED_HERE`.

This statement concerns the actual two metric readouts as functions of the common physical chronological marker, not merely a canonically chosen scalar-constraint coefficient.## What this proves and what it does not

This removes one important physical-equivalence caveat at weak finite amplitude: the currently selected one-parent homogeneous candidate does not merely reproduce a convenient source coefficient; after fixing the same physical synchronization/boundary anchor it reproduces the relational odd separation and common nonlinear backreaction of the audited Janus dust and radiation branches through second order.

It does **not** prove finite-amplitude equality of the complete Janus trajectories, uniqueness of the endpoint reconstruction, exact all-order HDA closure, or the primordial variable-constants instability. Those remain separate tests.

The common homogeneous mode `C_2 e^{-T}` is not silently discarded: equality requires the same anchored value. Whether this mode is globally pure synchronization or contains physical boundary information remains `CONJECTURE` outside the local homogeneous chart.

## Revised next falsifier

Extend the anchored comparison beyond the weak branch. Use the exact source time-of-flight functions `Theta_+(a;E),Theta_-(b;E)` and the reconstructed one-parent physical readouts to test

`Theta_-(b;E)-Theta_+(a;E)=Delta`

on a finite interval with the same fixed boundary phase `Delta`, without fitting the readout to the target orbit. A PASS would establish finite-amplitude relational Janus matching; a mismatch would expose where the present `O(E^2)` agreement ceases.

## Claim-status summary

- `PROVED_HERE`: `R=1/2 log(a/b)` and `C=1/2 log(ab/x^2)` isolate the odd `r` and common `S` coefficients through `O(epsilon^2)`.
- `PROVED_HERE`: with identical physical anchor data, the one-parent dust candidate and audited Janus dust target give identical `R,C` through `O(epsilon^2)`.
- `PROVED_HERE`: the same anchored relational PASS holds for the internally consistent 2021 radiation branch with `lambda=b/a`.
- `CONJECTURE`: the common homogeneous `C_2` mode is globally only synchronization/boundary gauge.
- `OPEN`: finite-amplitude time-of-flight comparison, exact endpoint reconstruction and primordial Jacobi dynamics.