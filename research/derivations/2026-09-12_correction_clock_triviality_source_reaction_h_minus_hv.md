# Correction: adapted-clock canonicalization does not erase the gravitational source reaction

**Date:** 2026-09-12

## Executive correction

The recent clock-normal note correctly derived the coupled Darboux scalar

\[
C_{can}=P_T+h(1)
\]

for

\[
L=N[\Pi(v-1)-h(v)],\qquad v=\dot T/N.
\]

But it then made an over-broad inference: that the physical gravitational source therefore returns to strict own-sheet substitution `h(1)` and that the projective radiation transvection is canonically trivial.

That inference is false. The exact adapted-clock calculation already stored in the repository keeps the distinction

\[
\boxed{\Pi=P_T+h_v(1)}
\]

between the original gravitational constraint momentum `Pi` and the coupled Darboux momentum `P_T`. Consequently the original gravitational lapse equation is

\[
\boxed{\Pi+h(1)-h_v(1)=0.}
\]

The source reaction is therefore `h-h_v`, even though the canonically reduced scalar is `P_T+h(1)`. Status: `PROVED_HERE`.## 1. Exact reconciliation

The canonical momenta are

\[
P_T=\Pi-h_v(v),\qquad P_\Pi=0.
\]

For `h_{vv}\neq0`, preservation of `P_\Pi≈0` gives `v=1`. The canonical Hamiltonian then reduces to

\[
H_{red}=N[P_T+h(1)].
\]

This statement is exact.

But before replacing the original gravitational momentum,

\[
\Pi=P_T+h_v(1),
\]

so the same constraint is equivalently

\[
\boxed{\Pi+h(1)-h_v(1)=0.}
\]

Thus canonicalization moves the source reaction into the momentum transvection; it does not remove it. Status: `PROVED_HERE`.## 2. Projective radiation source survives

For the projective isotropic extension

\[
b(v)=\frac{a}{1-yv},\qquad \Omega=b/a,\qquad y=1-\Omega^{-1},
\]

one has at `v=1`

\[
\frac{b_v}{b}=\Omega-1.
\]

For homogeneous minimally coupled matter,

\[
bh_b=-b^3S,
\]

so

\[
\boxed{h_v(1)=-(\Omega-1)b^3S.}
\]

Hence the original gravitational source is

\[
\boxed{h-h_v=b^3[\rho+(\Omega-1)S].}
\]

Dust has `S=0`; radiation has `S=\rho` and therefore receives exactly the additional factor `\Omega=b/a` after the determinant factor is separated. Status: previous/current `PROVED_HERE`.## 3. Correct scope of the no-go

What is trivial is a **pure gauge-leaf reparameterization** when one identifies observables only after quotient and forgets which momentum represents the original gravitational scalar. What is not trivial is a normal-velocity readout whose Legendre transform shifts that original gravitational momentum by a stress-dependent amount.

Therefore the recent statements that the adapted-clock mechanism is physically dead are superseded.

The correct frontier is:

\[
\boxed{\text{projective normal transvection passes homogeneous Dirac/Legendre reduction and is HDA-covariant conditional on a base first-class parent.}}
\]

Status: homogeneous PASS `PROVED_HERE`; 3+1 completion `OPEN`.

## Claim-status summary

- `PROVED_HERE`: `C_can=P_T+h(1)` and `Pi=P_T+h_v(1)` are simultaneously true.
- `PROVED_HERE`: the source entering the original gravitational scalar is `h-h_v`.
- `PROVED_HERE`: projective isotropic normal velocity yields the exact dust/radiation projector source law with no new pair.
- `REFUTED`: the inference `C_can=P_T+h(1) => the projective source reaction is physically trivial`.
- `OPEN`: construct the full 3+1 Diff-equivariant transvection and close the scalar/HDA algebra.