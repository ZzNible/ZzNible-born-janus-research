# Dust second common target modulo synchronization: boundary-invariant forcing form

**Date:** 2026-09-09

## Purpose

The preceding note rewrote the forced 2021 Janus dust common second-order response as a local quadratic form in the odd homogeneous configuration/velocity or phase-space tangent.  That derivation set the unforced common integration constant `C_2` to zero in order to isolate the forced piece.

For the strict reference-leaf comparison, however, the most robust target should not depend on how that unforced common homogeneous mode is fixed by synchronization/boundary data.

This note removes that ambiguity completely.

The key result is the boundary-invariant differential identity

\[
\boxed{
(\partial_T+1)S_2
=-2r_1^2-3r_1r_1'-\frac12(r_1')^2.
}
\]

Equivalently, with the dimensionless FLRW momentum perturbation

\[
\pi_1=2r_1+r_1',
\]

\[
\boxed{
(\partial_T+1)S_2
=2r_1^2-r_1\pi_1-\frac12\pi_1^2.
}
\]

Because `(partial_T+1)(C_2 e^{-T})=0`, these formulas hold for **every** choice of the unforced common second-order synchronization mode.  They are therefore the correct P0-B target to compare with the fixed compact reference-leaf second jet modulo allowed homogeneous synchronization freedom.

---

## 1. Input equations

For the source-audited 2021 dust branch around the common Milne solution, use

\[
\boxed{
r_1'+r_1=-\frac\Gamma2e^{-T}.
}
\]

Status: previous `PROVED_HERE`.

The fractional second-order common equation is

\[
\boxed{
s_2'+s_2
=\frac\Gamma2e^{-T}r_1
-\frac{\Gamma^2}{8}e^{-2T}.
}
\]

Status: previous `PROVED_HERE`.

The logarithmic common coefficient is

\[
\boxed{S_2=s_2-\frac12r_1^2.}
\]

Status: previous `PROVED_HERE`.

No choice of `C_2` is made below.

---

## 2. Differentiate the logarithmic common mode

Differentiate

\[
S_2=s_2-\frac12r_1^2.
\]

Then

\[
S_2'+S_2
=(s_2'+s_2)-r_1r_1'-\frac12r_1^2.
\]

Status: `PROVED_HERE`.

Insert the `s_2` equation:

\[
S_2'+S_2
=\frac\Gamma2e^{-T}r_1
-\frac{\Gamma^2}{8}e^{-2T}
-r_1r_1'
-\frac12r_1^2.
\]

Status: `PROVED_HERE`.

Using

\[
\boxed{
\frac\Gamma2e^{-T}=-(r_1'+r_1),
}
\]

we obtain

\[
\begin{aligned}
S_2'+S_2
&=-(r_1'+r_1)r_1
-\frac12(r_1'+r_1)^2
-r_1r_1'
-\frac12r_1^2\\
&=-2r_1^2-3r_1r_1'-\frac12(r_1')^2.
\end{aligned}
\]

Therefore

\[
\boxed{
(\partial_T+1)S_2
=-2r_1^2-3r_1r_1'-\frac12(r_1')^2.
}
\]

Status: `PROVED_HERE`.

---

## 3. Independence from the common homogeneous mode

The general second-order common solution contains

\[
\boxed{S_2(T)=C_2e^{-T}+S_{2,forced}(T).}
\]

Status: previous `PROVED_HERE`.

But

\[
\boxed{(\partial_T+1)(C_2e^{-T})=0.}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
(\partial_T+1)S_2
=(\partial_T+1)S_{2,forced}
}
\]

for every `C_2`.

Status: `PROVED_HERE`.

Thus the quadratic forcing identity of Section 2 is **synchronization/boundary invariant with respect to the entire allowed unforced common mode**.

Status: `PROVED_HERE`.

This is stronger than comparing a particular explicit `S_2(T)` obtained after fixing `C_2`.

---

## 4. Phase-space form

Use the dimensionless odd FLRW momentum perturbation from the preceding note,

\[
\boxed{\pi_1=2r_1+r_1'.}
\]

Status: previous `PROVED_HERE` in standard cosmic-time FLRW normalization.

Then

\[
r_1'=\pi_1-2r_1.
\]

Substitution into the boundary-invariant forcing gives

\[
\begin{aligned}
(\partial_T+1)S_2
&=-2r_1^2
-3r_1(\pi_1-2r_1)
-\frac12(\pi_1-2r_1)^2\\
&=2r_1^2-r_1\pi_1-\frac12\pi_1^2.
\end{aligned}
\]

Therefore

\[
\boxed{
(\partial_T+1)S_2
=2r_1^2-r_1\pi_1-\frac12\pi_1^2.
}
\]

Status: `PROVED_HERE`.

The fixed numerical quadratic form is now independent both of the explicit dust source amplitude `Gamma e^{-T}` and of the unforced common boundary mode.

Status: `PROVED_HERE`.

---

## 5. Relation to the integrated quadratic jet

If one chooses the particular forced representative with `C_2=0`, the preceding note proved

\[
\boxed{
S_{2,forced}
=2r_1^2+4r_1r_1'+\frac32(r_1')^2
}
\]

or

\[
\boxed{
S_{2,forced}
=\frac32\pi_1^2-2r_1\pi_1.
}
\]

Status: previous `PROVED_HERE`.

The present note shows that this integrated formula should **not** be used as the primary strict-class falsifier because another admissible synchronization choice adds `C_2e^{-T}`.

Status: `PROVED_HERE` as a scope correction.

The differential forcing equation is the quotient of the target by exactly that ambiguity.

Status: `PROVED_HERE`.

---

## 6. Revised homogeneous second-order falsifier

Let `S_2^{BJ}` be the common logarithmic second jet produced by the strict compact reference-leaf one-parent construction, and let `(r_1^{BJ},pi_1^{BJ})` be its already-normalized odd first-order Milne dust response.

The correct target comparison modulo the allowed homogeneous common synchronization mode is

\[
\boxed{
(\partial_T+1)S_2^{BJ}
\stackrel{?}{=}
2(r_1^{BJ})^2
-r_1^{BJ}\pi_1^{BJ}
-\frac12(\pi_1^{BJ})^2.
}
\]

Status: `OPEN` on the Born--Janus side; right-hand target `PROVED_HERE`.

Equivalently in configuration/velocity variables,

\[
\boxed{
(\partial_T+1)S_2^{BJ}
\stackrel{?}{=}
-2r_1^2-3r_1r_1'-\frac12(r_1')^2.
}
\]

Status: same.

A mismatch in this equation cannot be repaired by changing `C_2`, because `C_2e^{-T}` lies in the kernel of `partial_T+1`.

Status: `PROVED_HERE`.

Therefore such a mismatch would be a genuine homogeneous second-order mismatch of the strict reference-leaf section, subject only to any separately declared common-marker/time-coordinate redefinition.

Status: `PROVED_HERE` as the falsification logic; actual mismatch remains `OPEN`.

---

## 7. What would count as a repair

Suppose the strict reference-leaf calculation yields

\[
(\partial_T+1)S_2^{BJ}
=Q_{ref}(r_1,\pi_1)
\]

with a quadratic form `Q_ref` different from

\[
\boxed{Q_J(r,\pi)=2r^2-r\pi-\frac12\pi^2.}
\]

Status: hypothetical setup.

Then:

1. adding the homogeneous mode `C_2e^{-T}` cannot help;
2. changing the constant-`nu` configuration-only embedding cannot help in general, by the zero-crossing no-go of the preceding note;
3. an admissible common-marker redefinition must be written explicitly and checked against the source-audited chronological comparison;
4. if the only remaining repair is a new independent constraint-normal momentum jet, the mixed zero/nonzero scalar HDA must be recomputed in the enlarged class.

Statuses: items 1--2 `PROVED_HERE`; items 3--4 current project discipline / previous `PROVED_HERE` scope logic.

This makes the next pass genuinely falsifiable.

---

## 8. Research consequence

The second-order dust target has now been compressed from a long time-dependent polynomial to one fixed quadratic form:

\[
\boxed{Q_J(r,\pi)=2r^2-r\pi-\frac12\pi^2.}
\]

Status: `PROVED_HERE`.

This is the object that should be derived independently from the compact reference-leaf second jet.

Status: research priority.

The comparison is now local in phase space, independent of the unforced common integration constant, and normalized by the already-locked first-order Janus coefficient.

Status: `PROVED_HERE`.

---

## Claim-status summary

- `PROVED_HERE`: the 2021 dust target satisfies
  \[
  (\partial_T+1)S_2=-2r_1^2-3r_1r_1'-\frac12(r_1')^2.
  \]
- `PROVED_HERE`: this identity is independent of the arbitrary/unforced common homogeneous mode `C_2e^{-T}`.
- `PROVED_HERE`: in the standard dimensionless FLRW momentum variable `pi_1=2r_1+r_1'`, the target is
  \[
  (\partial_T+1)S_2=2r_1^2-r_1\pi_1-\frac12\pi_1^2.
  \]
- `PROVED_HERE`: adding the allowed common homogeneous synchronization mode cannot repair a mismatch of this quadratic forcing form.
- `OPEN`: compute the fixed compact reference-leaf second common jet and compare its quadratic forcing with `Q_J(r,pi)=2r^2-r pi-(1/2)pi^2` without introducing a new constraint-normal momentum jet.
