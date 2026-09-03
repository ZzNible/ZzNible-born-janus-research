# Neutral-pair dust scalar mode: exact Bessel solution, symplectic Wronskian, and early amplification

**Date:** 2026-09-04

## Executive result

The full two-sector scalar reduction showed that, on an exactly neutral symmetric background, sheet-sum matter perturbations decouple from scalar gravity while sheet-difference perturbations remain gravitationally active.

For pressureless dust on an open Milne parent background, the hard/Newtonian difference mode obeys an exactly solvable equation:

\[
\boxed{
\Delta_D''+\Delta_D'-\frac{3A}{a}\Delta_D=0,
\qquad a=a_0e^\eta.
}
\]

Its exact solution is

\[
\boxed{
\Delta_D=x\left[C_KK_1(x)+C_II_1(x)\right],
\qquad
x=2\sqrt{\frac{3A}{a}}.
}
\]

The `K_1` branch tends to a constant at late time and contains the logarithmic/secular correction

\[
\sim \frac{A}{a}\ln a,
\]

which is the same long-range structure that required the scalar Dollard shear in the first-order system.

The weighted Wronskian is exactly conserved, so the two Bessel coefficients form one and only one physical dust matter canonical pair. No hidden scalar gravitational datum appears.

However, as `a->0`, the two solutions behave as `exp(+x)` and `exp(-x)` with `x~a^{-1/2}`. Thus the exact neutral cancellation background is not uniformly perturbatively tame toward the Milne origin: one difference-mode transfer branch has exponentially large finite-time amplification in `1/sqrt(a_i)`.

This is a classical matter-difference/Jeans-type sensitivity, not a ghost and not a second graviton.

---

## 1. Neutral dust benchmark

Take two independent pressureless matter sectors of equal positive background density

\[
\boxed{\bar\rho_+=\bar\rho_-=\bar\rho_m>0}
\]

on a common open Milne background.

At the one-parent linear-source level, the background gravitational source cancels:

\[
\boxed{\bar T_+-\bar T_-=0.}
\]

Hence the parent background may be vacuum Milne even though each matter sector is nonempty.

Status: `PROVED_HERE` in the one-parent source-difference benchmark.

Matter conservation gives

\[
\bar\rho_m\propto a^{-3}.
\]

Define the positive one-sector dust coefficient `A` by

\[
\boxed{
\frac{8\pi G}{3}a^2\bar\rho_m=\frac{A}{a}.
}
\]

Status: definition.

---

## 2. Difference and sum perturbations

For scalar density perturbations define

\[
\boxed{
\Delta_D:=\delta_+-\delta_-,
\qquad
\Delta_S:=\delta_++\delta_-.
}
\]

The odd metric response means the same gravitational potential enters the two Euler equations with opposite signs.

Therefore the sum mode is gravity-neutral while the difference mode feels twice the one-sector force.

Status: `PROVED_HERE` from the linear fluid equations.

In the hard/subhorizon pressureless benchmark, the sum mode obeys

\[
\boxed{
\Delta_S''+\mathcal H\Delta_S'=0.
}
\]

The difference mode obeys

\[
\boxed{
\Delta_D''+\mathcal H\Delta_D'
-8\pi G a^2\bar\rho_m\Delta_D=0.
}
\]

Status: `KNOWN_THEOREM` for the standard dust growth equation plus `PROVED_HERE` for the doubled difference-channel coupling.

This is the hard/Newtonian limit; relativistic horizon/curvature corrections are not claimed absent at small harmonic number.

---

## 3. Milne reduction

For open Milne,

\[
\boxed{a=a_0e^\eta,\qquad \mathcal H=1.}
\]

Using

\[
8\pi Ga^2\bar\rho_m=\frac{3A}{a},
\]

the active equation becomes

\[
\boxed{
\Delta_D''+\Delta_D'
-\frac{3A}{a}\Delta_D=0.
}
\]

Status: `PROVED_HERE`.

The neutral sum mode is simply

\[
\boxed{
\Delta_S=C_0+C_1e^{-\eta}.
}

Status: `PROVED_HERE`.

---

## 4. Exact modified-Bessel solution

Set

\[
\boxed{x:=2\sqrt{\frac{3A}{a}}}
\]

so that

\[
\frac{dx}{d\eta}=-\frac x2.
\]

The active equation becomes

\[
\boxed{
x^2\Delta_{xx}-x\Delta_x-x^2\Delta=0.}
\]

Write

\[
\Delta=xy.
\]

Then

\[
\boxed{
x^2y_{xx}+xy_x-(x^2+1)y=0,}
\]

the modified Bessel equation of order one.

Therefore

\[
\boxed{
\Delta_D(x)
=x\left[C_I I_1(x)+C_KK_1(x)\right].
}

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 5. Late-time asymptotics and the Dollard term

As `a->infinity`,

\[
x\to0.
\]

The standard Bessel expansions give

\[
I_1(x)=\frac x2+O(x^3),
\]

and

\[
K_1(x)=\frac1x+\frac x2\left(\ln\frac x2+\gamma_E-\frac12\right)+O(x^3\ln x).
\]

Status: `KNOWN_THEOREM`.

Therefore

\[
\boxed{
xI_1(x)=\frac{x^2}{2}+O(x^4)
=\frac{6A}{a}+O(a^{-2}),}
\]

while

\[
\boxed{
xK_1(x)
=1+\frac{x^2}{2}\left(\ln\frac x2+\gamma_E-\frac12\right)+O(x^4\ln x).}
\]

Since

\[
\ln x
=-\frac12\ln a+\text{const},
\]

the constant mode contains

\[
\boxed{
\Delta_D
=C_K\left[1-\frac{3A}{a}\ln a+O(a^{-1})\right]
+O(a^{-1})C_I.
}
\]

Status: `PROVED_HERE` for the logarithmic structure; the constant nonlogarithmic `1/a` coefficient depends on the normalization convention for `a`.

Thus the long-range scalar dust correction is an exact feature of the active equation, not an artifact of the first-order variable choice.

Status: `PROVED_HERE`.

---

## 6. Relation to the secular velocity momentum

For the growing/constant density branch,

\[
\Delta_D=C_K+O(\eta e^{-\eta}).
\]

The dust Euler/constraint system gives

\[
\boxed{a\theta_D=-3A C_K\,\eta+P_D+o(1)}
\]

in the hard convention where the open Poisson factor tends to one.

Status: prior `PROVED_HERE`; the exact Bessel expansion independently confirms the `eta e^{-eta}` correction in `Delta_D`.

Therefore the modified boundary momentum

\[
\boxed{
P_D^{mod}
=\lim_{\eta\to\infty}
\left(a\theta_D+3A\eta\Delta_D\right)
}

is the natural second asymptotic datum.

Status: `PROVED_HERE` in the hard benchmark.

---

## 7. Exact symplectic Wronskian count

For the damped second-order equation

\[
\Delta''+\Delta'-V(\eta)\Delta=0,
\]

the ordinary Wronskian satisfies

\[
W'=-W.
\]

Hence

\[
\boxed{e^\eta W=\text{constant}.}
\]

Status: `KNOWN_THEOREM` / direct differentiation.

Let

\[
f_K=xK_1(x),
\qquad
f_I=xI_1(x).
\]

Using the Bessel identity

\[
I_1K_1'-I_1'K_1=-\frac1x,
\]

one obtains

\[
\boxed{W_\eta(f_K,f_I)=-\frac{x^2}{2}.}
\]

Since

\[
x^2=\frac{12A}{a_0}e^{-\eta},
\]

\[
\boxed{
e^\eta W_\eta(f_K,f_I)=-\frac{6A}{a_0}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The weighted Wronskian is nonzero for `A>0`, so the two solution coefficients form exactly one nondegenerate physical pair.

Therefore:

\[
\boxed{
\text{the active dust difference mode carries one matter pair and no extra scalar graviton pair.}
}
\]

Status: `PROVED_HERE`.

---

## 8. Early-time asymptotics

As `a->0+`,

\[
x\to+\infty.
\]

The standard asymptotics are

\[
I_1(x)\sim\frac{e^x}{\sqrt{2\pi x}},
\qquad
K_1(x)\sim\sqrt{\frac\pi{2x}}e^{-x}.
\]

Status: `KNOWN_THEOREM`.

Therefore

\[
\boxed{
f_I=xI_1(x)\sim\sqrt{\frac{x}{2\pi}}e^x,}
\]

\[
\boxed{
f_K=xK_1(x)\sim\sqrt{\frac{\pi x}{2}}e^{-x}.}
\]

Status: `PROVED_HERE`.

Since

\[
\boxed{x=2\sqrt{3A/a},}
\]

the two branches are exponentially separated in `1/sqrt(a)` near the Milne origin.

---

## 9. Large finite-time amplification of the regular-future branch

The `K_1` branch is the one that approaches a nonzero constant at late time.

At an early scale factor `a_i`, its value is approximately

\[
f_K(a_i)\sim\sqrt{\frac{\pi x_i}{2}}e^{-x_i},
\qquad
x_i=2\sqrt{3A/a_i}.
\]

Normalize this branch to unit density amplitude at `a_i`. The coefficient is then

\[
C_K\sim\sqrt{\frac{2}{\pi x_i}}e^{x_i}.
\]

At late time

\[
\Delta_D\to C_K.
\]

Thus the density-amplitude transfer factor behaves as

\[
\boxed{
\mathcal G(a_i\to\infty)
\sim
\sqrt{\frac{2}{\pi x_i}}e^{x_i},
\qquad
x_i=2\sqrt{3A/a_i}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for this normalized hard/Newtonian difference branch.

Hence the neutral Milne background with nonzero cancelling dust densities is not uniformly perturbatively tame as the initial surface approaches `a=0`.

Status: `PROVED_HERE` within this benchmark.

---

## 10. Interpretation: Jeans-like sensitivity, not a ghost

The amplification arises from the ordinary attractive gravitational response of a density **difference** perturbation around a background whose mean stresses cancel.

The matter kinetic terms remain of the standard sign and the solution space contains only the expected dust pair.

Therefore this effect is not evidence for a negative-kinetic scalar ghost.

Status: `PROVED_HERE` as a distinction in the benchmark.

It is better described as a Jeans/plasma-like instability or extreme sensitivity of the neutral cancellation to relative density perturbations.

Status: `CONJECTURE` as terminology; the analytic amplification is `PROVED_HERE`.

---

## 11. A precise no-go for a global neutral-dust Milne phase

Consider the hypothesis:

> An exactly neutral Milne phase with two nonzero equal dust backgrounds remains uniformly linearly controlled all the way to `a->0` for generic hard relative-density perturbations.

The amplification factor of Section 9 diverges as

\[
\mathcal G\to\infty
\]

when

\[
a_i\to0.
\]

Therefore that hypothesis is

\[
\boxed{\texttt{REFUTED}}
\]

within the hard/Newtonian dust benchmark.

This does **not** refute:

- a finite-start neutral phase;
- radiation pressure stabilized early eras;
- a nonsingular/bounce completion;
- a non-neutral Janus cosmological background;
- nonlinear saturation of the dust mode.

---

## 12. Repulsive-sign comparison

If the effective difference-channel sign were reversed,

\[
\Delta''+\Delta'+\frac{3A}{a}\Delta=0,
\]

the same change of variables yields the ordinary Bessel equation of order one and solutions

\[
\boxed{\Delta=x[C_JJ_1(x)+C_YY_1(x)].}
\]

Status: `PROVED_HERE`.

The early behavior is oscillatory rather than exponentially split.

Thus the sign of the active scalar gravitational channel has a sharp, falsifiable effect on early perturbation transfer.

Status: `PROVED_HERE`.

The one-parent Newtonian benchmark with like-sector attraction selects the attractive sign used in Sections 3–11.

---

## 13. Consequence for Layer I

The positive result remains:

\[
\boxed{\text{no extra scalar gravitational datum is required.}}
\]

The negative result is instead stability-related:

\[
\boxed{
\text{an exact neutral dust cancellation extended arbitrarily close to }a=0
\text{ is linearly ill-conditioned in the active difference channel.}
}
\]

Status: `PROVED_HERE` within the stated benchmark.

Thus the next cosmological scalar test should not be another DOF count. It should examine whether an early **radiation-dominated signed background** regularizes this difference mode and whether the dust/radiation transition produces a finite transfer matrix for physically normalized adiabatic/entropy data.