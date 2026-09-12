# Exact finite-amplitude background + linear TT fibered groupoid PASS

**Date:** 2026-09-12

## Executive result

The exact one-pair dust+radiation endpoint deck and the previously proved hard-TT cross-Moller deck can be combined without introducing a second graviton pair.

Use the signed background-label base

\[
\beta=(A,D),\qquad j_B\beta=-\beta,
\]

with exact open-FLRW branches

\[
\dot a_\sigma^2=1+\sigma A/a_\sigma+\sigma D/a_\sigma^2,
\qquad \sigma=\pm1.
\]

The synchronized time-of-flight rule gives the exact background arrow from the `+` branch to the `-` branch. Over each background label, the hard canonical TT phase space carries the standard symplectic form and the cross-Moller map

\[
J^{TT}_\beta=W_{j_B\beta}\,R_0\,W_\beta^{-1}.
\]

Status of the background equations/deck and TT Moller existence on the stated regular branch: previous `PROVED_HERE`.## 1. Exact background arrow

Let `Theta_beta(a)` be the exact synchronized phase primitive for the signed branch `beta=(A,D)`, with the generalized Dollard normalization fixed once at the boundary.

The endpoint relation is

\[
\boxed{\Theta_{-\beta}(b)=\Theta_{\beta}(a).}
\]

Status: `PROVED_HERE` from the exact mixture phase construction.

Denote the resulting map by

\[
\boxed{J^{bg}_\beta:a\mapsto b.}
\]

Because the same boundary prescription is used in both directions,

\[
\Theta_{\beta}(a)=\Theta_{-\beta}(b)
\]

is exactly the inverse relation. Hence

\[
\boxed{J^{bg}_{-\beta}\circ J^{bg}_{\beta}=I.}
\]

Status: `PROVED_HERE` on every regular monotone branch.## 2. Hard TT fiber arrow

For each regular background `beta`, let `(P_beta^TT,Omega_beta^TT)` denote the reduced hard canonical TT phase space. The standard wave operators `W_beta` are symplectic on the hard scattering patch.

Let `R_0` be the fixed free PT/reflection map with

\[
R_0^*\Omega_0=-\Omega_0,
\qquad R_0^2=I.
\]

Define

\[
\boxed{J^{TT}_\beta=W_{-\beta}R_0W_\beta^{-1}.}
\]

Then

\[
\boxed{(J^{TT}_\beta)^*\Omega_{-\beta}^{TT}=-\Omega_\beta^{TT}.}
\]

Also

\[
J^{TT}_{-\beta}=W_\beta R_0W_{-\beta}^{-1},
\]

so

\[
\boxed{J^{TT}_{-\beta}\circ J^{TT}_\beta=I.}
\]

Status: `PROVED_HERE` from symplecticity of `W`, anti-symplecticity/involution of `R_0`, and the previous TT Moller existence theorem.## 3. Combined fibered arrow

Define the reduced cosmological bundle

\[
\pi:\mathfrak P^{bg+TT}\to\mathcal B,
\qquad \pi^{-1}(\beta)=\mathcal P_\beta^{TT},
\]

where the exact homogeneous background determined by `beta` and the fixed synchronization prescription is part of the base data, not a second vertical gravitational pair.

Define

\[
\boxed{\mathfrak J(\beta,\xi)=(-\beta,J^{TT}_\beta\xi).}
\]

The exact background endpoint is read simultaneously through `J_beta^bg`.

Then

\[
\boxed{\mathfrak J^2=I}
\]

because both the background arrow and the TT arrow reverse under `beta->-beta`.

On every fiber,

\[
\boxed{\mathfrak J_\beta^*\Omega_{-\beta}^{TT}=-\Omega_\beta^{TT}.}
\]

Status: `PROVED_HERE`.

Thus the exact finite-amplitude zero mode and the linear hard graviton deck form one involutive fibered anti-symplectic groupoid arrow on the tested cosmological stratum.## 4. Degree-of-freedom count

The labels `A,D` are conserved coupled matter/background charges in this reduced cosmological stratum. Treating them as base labels does not add a vertical gravitational canonical pair.

The hard fiber carries the usual single TT graviton canonical pair per polarization/mode. The map `J_beta^TT` is a map between those same fibers, not a duplication of them.

Therefore

\[
\boxed{\Delta N_{grav}=0}
\]

for the combined exact-background/linear-TT construction.

Status: `PROVED_HERE` in the fibered reduced sense.

If one later promotes the charge labels to dynamical canonical variables, their conjugate phases belong to the coupled matter/boundary reduced sector and must be included explicitly; they must not be miscounted as a second graviton.

Status: previous/current `PROVED_HERE` scope statement.

## 5. HDA/Gauss interpretation

The cross-Moller deck is defined on reduced solution space and does not replace the local bulk constraints. The local base parent remains the single Holst constraint system.

The existing combined `O_3` FP-graph Legendre--Dirac theorem gives

\[
\Omega_{red}^{(O_3)}=\Omega_{Holst}+\Omega_{m,+}+\Omega_{m,-}
\]

with no auxiliary gravitational pair on the regular local patch.

Status: previous `PROVED_HERE`.

Hence the present groupoid assembly introduces no new local Gauss/Diff/scalar generator. It is compatible with one parent Lorentz/Gauss group and the already-tested local base HDA orders.

Status: `PROVED_HERE` as compatibility/inheritance; exact all-order base HDA remains `OPEN`.## 6. What this closes and what remains

This is stronger than the earlier radiation-only overlap: `A` and `D` may both be nonzero, so the exact finite-amplitude background crosses continuously from radiation to dust dominance while the hard TT deck remains well-defined on the same regular expanding stratum.

Thus

\[
\boxed{\texttt{PASS: exact finite-amplitude homogeneous background + linear hard TT one-graviton groupoid.}}
\]

Status: `PROVED_HERE` under the stated Moller regularity/no-threshold assumptions.

This does **not** yet prove:

- nonlinear TT self-interactions;
- scalar/vector inhomogeneous deck closure;
- supercurvature/threshold modes;
- an exact local all-order scalar constraint realizing the complete endpoint reconstruction;
- the manifest source-target Cartan 4-form.

Those are the surviving pieces of OQ-056.

## Claim-status summary

- `PROVED_HERE`: the exact synchronized dust+radiation background deck is involutive under signed charge reversal.
- `PROVED_HERE`: `J_beta^TT=W_-beta R0 W_beta^-1` is anti-symplectic and `J_-beta J_beta=I`.
- `PROVED_HERE`: the two arrows assemble into one fibered involutive groupoid over `beta->-beta`.
- `PROVED_HERE`: no second gravitational pair is introduced by this assembly.
- `PROVED_HERE`: the assembly is compatible with the one-Gauss and finite-`O_3` local base-parent rank/HDA passes already established.
- `OPEN`: nonlinear hard sector, scalar/vector deck, exact all-order base scalar, and global/boundary completion.