# 2007 symmetric-branch instability: exact odd linearization and singular-origin audit

**Date:** 2026-09-11

## Executive result

A source audit uncovered an older Janus precursor that already contains an explicit mathematical instability of the symmetric two-scale-factor branch.

Petit and d'Agostini (CITV 2007) write

\[
R_+^2R_+''+1-\frac{R_+^3}{R_-^3}=0,
\qquad
R_-^2R_-''+1-\frac{R_-^3}{R_+^3}=0,
\]

and identify

\[
\boxed{R_+=R_-=v x}
\]

as a trivial solution which they call unstable.

**Status:** `SOURCE_JANUS`.

This is not yet the 2025 variable-constants instability, and it belongs to an older two-metric field-equation architecture.
## 1. Relative logarithmic perturbation

Set

\[
R_+=R\,e^q,\qquad R_-=R\,e^{-q},
\]

with symmetric background `R=v x`, `v>0`, and retain terms linear in the deck-odd variable `q`.

Using `R''=0`, the first equation gives

\[
R^3q''+2R^2R'q'-6q=0.
\]

The second equation gives exactly its negative, hence no additional odd equation.

Therefore

\[
\boxed{q''+2\frac{R'}R q'-\frac6{R^3}q=0.}
\]

For `R=vx`,

\[
\boxed{q''+\frac2xq'-\frac{6}{v^3x^3}q=0.}
\]

**Status:** `PROVED_HERE`.
## 2. The old source really has a negative relative restoring coefficient

The linear equation has the form

\[
q''+2Hq'-\Omega_J^2(x)q=0,
\qquad
\Omega_J^2(x)=\frac6{R^3}>0.
\]

Thus the relative sector has a negative instantaneous `q^2` coefficient in this old reduced equation.

**Status:** `PROVED_HERE` as a property of the 2007 equations.

This is mathematically much closer to the later verbal phrase "fundamental instability" than the fixed-era equations audited earlier.

However it must not be imported as a healthy Born--Janus mode without a kinetic/Dirac audit: the 2007 equations use the older two-metric construction and do not establish the current one-parent canonical count.

## 3. Exact linear solution

Define

\[
y=x^{-1/2},\qquad \kappa=\frac6{v^3},\qquad \mu=2\sqrt\kappa.
\]

The equation becomes

\[
q_{yy}-\frac1yq_y-\mu^2q=0.
\]

Writing `q=y f(y)` gives the modified Bessel equation of order one.
Hence

\[
\boxed{q(x)=x^{-1/2}\left[c_1 I_1\!\left(\frac\mu{\sqrt x}\right)+c_2 K_1\!\left(\frac\mu{\sqrt x}\right)\right].}
\]

**Status:** `PROVED_HERE` by direct reduction to the modified Bessel equation.

As `x -> 0+`,

\[
I_1(\mu/\sqrt x)\sim e^{\mu/\sqrt x},
\qquad
K_1(\mu/\sqrt x)\sim e^{-\mu/\sqrt x}
\]

up to algebraic prefactors.

Thus one linear solution diverges violently toward the singular endpoint, while the other tends to zero faster than any power.

## 4. Regular-origin subtlety

At every regular `x_0>0`, the linear ODE has ordinary local uniqueness. Exact Cauchy data

\[
q(x_0)=q'(x_0)=0
\]

therefore imply `q=0` identically.

**Status:** `KNOWN_THEOREM` applied here.
At `x=0`, however, the coefficient `6/(v^3x^3)` is singular. The decaying Bessel branch can approach `q=0` with extremely strong suppression while becoming nonzero for `x>0`.

Therefore the old statement "the symmetric solution is unstable" does **not** by itself prove deterministic spontaneous departure from exact symmetric regular Cauchy data. The origin is an irregular singular point of the linearized equation.

\[
\boxed{\texttt{REFUTED: the 2007 instability alone supplies a regular-Cauchy spontaneous symmetry breaking theorem.}}
\]

## 5. Operational clock comparison

The companion 2007 variable-constant construction gives `T^2 proportional R^3`, `R=cT`, and later introduces the logarithmic marker `tau=log x` for the common linear branch.

Thus the old corpus already distinguished chronological marker, physical clock scale, and logarithmic event count.

But the linear odd equation above is not a constant-coefficient exponential in `log x`: with `N=log x`,

\[
\boxed{q_{NN}+q_N-\frac6{v^3}e^{-N}q=0.}
\]

**Status:** `PROVED_HERE`.

So the 2007 instability is a concrete source benchmark, but it is not yet the later claimed simple exponential divergence in operational cycle count.
## 6. Finite-action branch does not fix the amplitude

The odd equation can be written in self-adjoint form

\[
(x^2q')'-\frac{\kappa}{x}q=0,
\qquad \kappa=6/v^3.
\]

It is the Euler-Lagrange equation of the quadratic functional

\[
S_2[q]=\frac12\int dx\left[x^2(q')^2+\frac{\kappa}{x}q^2\right]
\]

(up to an overall sign/convention; this is a variational representative, not the audited 2007 gravitational action).

For the regular Bessel branch

\[
q_K=x^{-1/2}K_1(\mu/\sqrt x),
\]

one has

\[
q_K\sim C x^{-1/4}e^{-\mu/\sqrt x}\quad(x\to0^+).
\]

Thus `q_K` and every finite derivative tend to zero at the origin, and the quadratic integral is finite there. The `I_1` branch diverges exponentially and fails this regularity/finite-action test.

**Status:** `PROVED_HERE` for the displayed linear variational representative.## 7. Strong non-uniqueness at the singular origin

Because

\[
x^{-1/4}e^{-\mu/\sqrt x}
\]

is flat at `x=0`, every multiple `c_2 q_K` extends by zero to the same infinite Taylor jet

\[
q(0)=q'(0)=q''(0)=\cdots=0.
\]

Hence even `C^infinity` zero-jet regularity at the singular boundary does not select the amplitude `c_2`.

By contrast, requiring real analyticity at `x=0` and a zero Taylor series selects the trivial analytic continuation.

**Status:** `PROVED_HERE` using the standard flat-function property of `exp(-a/sqrt(x))`.

Therefore the 2007 instability gives a mathematically clean singular-boundary escape from regular-Cauchy uniqueness, but it does not by itself predict the asymmetry amplitude.## 8. Matching-sign obstruction to the audited radiation fold

Let

\[
F_K(x)=x^{-1/2}K_1(\mu/\sqrt x),\qquad z=\mu/\sqrt x.
\]

Using `K_1'(z)=-K_0(z)-K_1(z)/z`,

\[
\boxed{\frac{xF_K'}{F_K}=\frac z2\frac{K_0(z)}{K_1(z)}>0}
\]

for every `x>0` because `K_0,K_1>0` on the positive real axis.

Thus the regular/finite-action 2007 odd branch grows monotonically in forward `x`.

The source-audited fixed-radiation one-parent fold instead has

\[
f_{1,rad}(u)=\frac1{2u^2},\qquad \frac{u f_{1,rad}'}{f_{1,rad}}=-2
\]

on its expanding branch `u>0`.

Therefore no positive-orientation smooth clock reparametrization `u=u(x)` with `du/dx>0` can make a nonzero multiple of `F_K` match both value and first derivative to `f_{1,rad}` at a transition point.

**Status:** `PROVED_HERE` under the stated identification of the relative Jacobi coefficient and monotone forward clock orientation.

This is a sharp no-go against simply identifying the old 2007 regular instability branch with the complete 2025 primordial amplifier followed by a `C^1` transition to the audited 2021 radiation fold.