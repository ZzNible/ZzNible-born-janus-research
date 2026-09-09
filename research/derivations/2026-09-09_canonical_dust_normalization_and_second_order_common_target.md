# Canonical dust normalization and second-order common target

**Date:** 2026-09-09

## Purpose

The preceding pass showed that the 2021 Janus dust branch linearized around the common Milne solution has exactly the one-parent mode pattern wanted by the Born--Janus program: an unforced common mode and a sourced odd relative mode with equal-magnitude opposite coefficients.

Two questions remained:

1. **P0-A:** does the absolute coefficient
   \[
   \gamma=\frac{8\pi G}{3c^4}
   \]
   arise automatically from the canonical one-parent source normalization, or is an extra coefficient required?
2. **P0-B:** what is the first nonzero common response of the exact published dust orbit at second order in the conserved charge, and can it be represented by the simplest constant-coefficient algebraic deck?

This note answers both at the homogeneous benchmark level.

The results are:

- the historical Janus convention `T_- = absolute magnitude of the negative-energy stress` makes the one-parent chain-rule source `T_+-T_-` exactly the signed total dust source at the common branch;
- the standard FLRW `00` Einstein equation with the Janus sign convention then gives the published coefficient `8 pi G/(3 c^4)` with no extra normalization parameter;
- the exact dust target has an `E^2` **common/even** response while the `E^2` relative/odd response is unforced under symmetric sheet-exchange boundary data;
- the resulting common logarithmic response is **not** proportional to the square of the first-order odd mode with any constant coefficient `nu` on an open time interval;
- therefore the bare constant-`nu` exponential ansatz is refuted as an exact finite-amplitude dust completion, although it remains a useful local representative.  The common second jet must be generated dynamically/reference-leaf-wise and may be time/background dependent.

---

## 1. Source convention for negative matter

An early Janus formulation explicitly states that `rho_-` and `T_-` are taken to denote the **absolute value** of the negative-mass/negative-energy density and stress tensor, and writes the plus Einstein source schematically as

\[
\boxed{S_+[g_+]=\chi\,(T_+-T_-).}
\]

Status: `SOURCE_JANUS`.

Introduce therefore a positive canonical magnitude

\[
\boxed{\varrho_-\ge0}
\]

and the signed physical negative-sector density

\[
\boxed{\rho_-^{phys}=-\varrho_-.}
\]

Status: definition/dictionary.

At a common homogeneous branch `a=b=x`, the signed generalized dust energy is then

\[
\boxed{
E
=c^2x^3\bigl(\rho_+^{phys}+\rho_-^{phys}\bigr)
=c^2x^3(\rho_+-\varrho_-).
}
\]

Status: `PROVED_HERE` as the translation between the absolute-magnitude and signed-density conventions.

The Born--Janus chain-rule linear source on the odd physical gravitational tangent is also

\[
\boxed{T_+-T_-}
\]

with both canonical own-sheet matter Hamiltonians taken with healthy positive phase-space energy before the orientation/readout sign is applied.

Status: previous `PROVED_HERE`.

Therefore the historical Janus source convention and the one-parent canonical source convention coincide at the common branch after the above dictionary.

Status: `PROVED_HERE`.

---

## 2. Absolute FLRW coefficient from the one-parent source

Use the 2021 Janus Einstein constant convention

\[
\boxed{\chi=-\frac{8\pi G}{c^4}.}
\]

Status: `SOURCE_JANUS`.

For an FLRW metric with common chronological time `t`, the mixed `00` Einstein equation in this signature/convention is

\[
\boxed{
\frac{3}{x^2}\left(\frac{\dot x^2}{c^2}+k\right)
=\chi\,\rho_{eff}c^2.
}
\]

Status: `KNOWN_THEOREM` / standard FLRW specialization with the displayed sign convention.

Set

\[
\boxed{\rho_{eff}=\rho_+-\varrho_-=rac{E}{c^2x^3}.}
\]

Status: `PROVED_HERE` from Section 1.

Then

\[
\frac{\dot x^2}{c^2}+k
=-\frac{8\pi G}{3c^4}\frac{E}{x}.
\]

Thus

\[
\boxed{
\dot x^2
=c^2\left[-k-\frac{8\pi G}{3c^4}\frac{E}{x}\right].
}
\]

Status: `PROVED_HERE`.

Define

\[
\boxed{\gamma:=\frac{8\pi G}{3c^4}.}
\]

Then the one-parent common-branch Friedmann coefficient is exactly the coefficient appearing in the 2021 Janus first integral.

Status: `PROVED_HERE` / source comparison.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: no additional homogeneous coupling normalization is required at the common linear dust benchmark; the standard one-parent Einstein coefficient already reproduces the published }\gamma.
}
\]

This solves P0-A **at the common-branch linear normalization level**.

The exact finite-amplitude two-readout weighting away from `a=b` remains `OPEN`.

---

## 3. Why the minus coefficient is automatically opposite at first order

The one-parent physical readout tangent at the common point obeys

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys}.}
\]

Status: previous `PROVED_HERE`.

Therefore the same parent source perturbation that changes the plus scale factor with coefficient `-gamma E/x` changes the minus physical scale-factor perturbation with the opposite sign.

Status: `PROVED_HERE` at linear order by the chain rule.

Hence the pair

\[
\dot a^2=c^2\left[-k-\gamma\frac Ea\right],
\qquad
\dot b^2=c^2\left[-k+\gamma\frac Eb\right]
\]

has exactly the linear coefficient pattern of a single normalized odd parent mode.

Status: `PROVED_HERE` as a linear/common-point statement using the `SOURCE_JANUS` target; the full nonlinear pair is not derived here.

---

## 4. Signed-charge expansion of the exact dust target

Take the source-audited 2021 dust target with `k=-1` and use the signed conserved charge `E` directly:

\[
\boxed{
\dot a=c\sqrt{1-\gamma E/a},
\qquad
\dot b=c\sqrt{1+\gamma E/b}.
}
\]

Status: `SOURCE_JANUS` / previously `PROVED_HERE` rewrite of the published first integrals.

At `E=0`, choose the common Milne branch

\[
\boxed{x(\tau)=c\tau}
\]

and define

\[
\boxed{T:=\log(x/x_*)}.
\]

Status: definition.

Expand at fixed common chronological marker:

\[
\boxed{
a=x\left[1+Ey_+(T)+E^2z_+(T)+O(E^3)\right],}
\]

\[
\boxed{
b=x\left[1+Ey_-(T)+E^2z_-(T)+O(E^3)\right].}
\]

Status: definition.

Let

\[
\boxed{\Gamma:=\gamma/x_*}
\]

so that `gamma/x = Gamma e^{-T}`.

Status: definition.

---

## 5. First-order equations

Expanding the square roots gives

\[
\boxed{
y_+'+y_+=-\frac\Gamma2e^{-T},}
\]

\[
\boxed{
y_-'+y_-=+\frac\Gamma2e^{-T}.}
\]

Status: `PROVED_HERE`.

Define

\[
\boxed{s_1:=\frac{y_++y_-}{2},\qquad r_1:=\frac{y_+-y_-}{2}.}
\]

Then

\[
\boxed{s_1'+s_1=0,}
\]

\[
\boxed{r_1'+r_1=-\frac\Gamma2e^{-T}.}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{s_1=C_s e^{-T},}
\]

\[
\boxed{r_1=e^{-T}\left(C_r-\frac\Gamma2T\right).}
\]

Status: `PROVED_HERE`.

For symmetric sheet-exchange boundary data choose the unforced common first-order mode `C_s=0`.

Status: boundary convention / `CONJECTURE` as a preferred symmetric synchronization; the source equation itself is `PROVED_HERE`.

---

## 6. Second-order equations

Expanding to `O(E^2)` gives

\[
\boxed{
z_+'+z_+
=\frac\Gamma2e^{-T}y_+
-\frac{\Gamma^2}{8}e^{-2T},}
\]

\[
\boxed{
z_-'+z_-
=-\frac\Gamma2e^{-T}y_-
-\frac{\Gamma^2}{8}e^{-2T}.}
\]

Status: `PROVED_HERE` by direct Taylor expansion.

Define the second-order fractional common/relative modes

\[
\boxed{s_2:=\frac{z_++z_-}{2},\qquad r_2:=\frac{z_+-z_-}{2}.}
\]

Then

\[
\boxed{
s_2'+s_2
=\frac\Gamma2e^{-T}r_1
-\frac{\Gamma^2}{8}e^{-2T},}
\]

\[
\boxed{
r_2'+r_2
=\frac\Gamma2e^{-T}s_1.}
\]

Status: `PROVED_HERE`.

Therefore, for symmetric first-order data `s_1=0`, the second-order **relative** mode has no forced source:

\[
\boxed{r_2'+r_2=0.}
\]

Status: `PROVED_HERE`.

Conversely the second-order **common** mode is forced by the first-order odd mode and by the direct square-root term.

Status: `PROVED_HERE`.

This is exactly the nonlinear parity pattern expected from one odd mode plus forced even reconstruction.

Status: `PROVED_HERE` as a comparison of representation content.

---

## 7. Exact sheet/charge parity

The dust target equations are invariant under the simultaneous operation

\[
\boxed{a\leftrightarrow b,\qquad E\mapsto-E}
\]

when the sheet constants and synchronization prescription are exchanged symmetrically.

Status: `PROVED_HERE` from the displayed target equations, conditional on symmetric boundary data.

Hence one may choose the exact solution family so that

\[
\boxed{a(T,E)=b(T,-E).}
\]

Status: `PROVED_HERE` locally by uniqueness of the regular ODE initial-value problem under symmetric data.

Therefore the logarithmic common variable

\[
\boxed{S:=\frac12\log\frac{ab}{x^2}}
\]

is even in `E`, while

\[
\boxed{R:=\frac12\log\frac ab}
\]

is odd in `E`.

Status: `PROVED_HERE`.

In particular, under symmetric data:

\[
\boxed{S=E^2S_2+O(E^4),\qquad R=Er_1+O(E^3).}
\]

Status: `PROVED_HERE`.

This is the finite-family homogeneous analogue of the Born--Janus even-common / odd-relative grading.

Status: `PROVED_HERE` as a structural match.

---

## 8. Explicit second-order common solution

With `s_1=0`, insert

\[
r_1=e^{-T}\left(C_r-\frac\Gamma2T\right)
\]

into the common equation.  One obtains

\[
\boxed{
s_2(T)
=C_2e^{-T}
+e^{-2T}\left[
-\frac{\Gamma C_r}{2}
+\frac{\Gamma^2}{4}T
+\frac{3\Gamma^2}{8}
\right].}
\]

Status: `PROVED_HERE` by direct integration.

The logarithmic common coefficient is

\[
\boxed{S_2=s_2-\frac12r_1^2.}
\]

Status: `PROVED_HERE` from `log(1+u)=u-u^2/2+...`.

Thus

\[
\boxed{
\begin{aligned}
S_2(T)
={}&C_2e^{-T}\\
&+e^{-2T}\Bigg[
-\frac12C_r^2
+\frac{\Gamma C_r}{2}T
-\frac{\Gamma C_r}{2}
-\frac{\Gamma^2}{8}T^2
+\frac{\Gamma^2}{4}T
+\frac{3\Gamma^2}{8}
\Bigg].
\end{aligned}}
\]

Status: `PROVED_HERE`.

The `C_2e^{-T}` term is an unforced common homogeneous integration mode.  The remaining `e^{-2T}` polynomial is the forced second-order target in the chosen common-marker gauge.

Status: `PROVED_HERE` for the decomposition; interpretation of the homogeneous piece as pure synchronization/gauge globally is `CONJECTURE`.

---

## 9. Bare constant-`nu` exponential readout test

Consider the simple algebraic homogeneous completion language

\[
\boxed{
\log(a/x)=X+\nu X^2+O(X^3),
}
\]

\[
\boxed{
\log(b/x)=-X+\nu X^2+O(X^3),
}
\]

with one constant `nu` and an odd mode

\[
X=E r_1+O(E^3).
\]

Status: candidate class / construction.

Then the common logarithmic target would have to satisfy

\[
\boxed{S_2(T)=\nu r_1(T)^2.}
\]

Status: `PROVED_HERE` within this ansatz.

The right-hand side is

\[
\boxed{
\nu e^{-2T}\left[C_r^2-\Gamma C_rT+\frac{\Gamma^2}{4}T^2\right].
}
\]

Status: `PROVED_HERE`.

For equality on an open interval, the independent `C_2e^{-T}` term must first vanish:

\[
\boxed{C_2=0.}
\]

Status: `PROVED_HERE`.

Comparing the `T^2` coefficients then gives

\[
\boxed{\nu=-\frac12.}
\]

Status: `PROVED_HERE`.

But with `nu=-1/2`, comparison of the `T` coefficients leaves the nonzero residual

\[
\boxed{\frac{\Gamma^2}{4}T,}
\]

which cannot be removed by any choice of `C_r` when `Gamma != 0`.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: a bare time-independent constant-}\nu\texttt{ exponential common correction reproduces the exact Janus dust family through }O(E^2)\texttt{ on an open common-time interval.}
}
\]

Status: `REFUTED` for the stated algebraic class.

This includes the previously used constant-`nu` exponential benchmarks as exact finite-amplitude cosmological completions.  They remain valid local representatives for other tests, but their constant common coefficient is not the published dust second-order dynamics.

Status: scope correction / `PROVED_HERE`.

---

## 10. Interpretation: the common second jet must be dynamical

The failure in Section 9 does **not** conflict with the one-parent architecture.  That architecture never required the common second jet to be a constant algebraic function of the odd mode.  The full reference-leaf/constraint reconstruction can depend on the background gauge time, extrinsic curvature, source invariants and elliptic/projector data while carrying no independent Cauchy pair.

Status: architecture statement / previous `PROVED_HERE` possibilities; exact dust realization remains `OPEN`.

The target therefore selects a stronger form:

\[
\boxed{
S_2^{BJ}(T)
\stackrel{?}{=}
S_2^{Janus}(T),
}
\]

with `S_2^{Janus}` given explicitly in Section 8.

Status: `OPEN`.

The crucial point is that the comparison is no longer against an arbitrary coefficient `mu` or `nu`; it is against a complete time-dependent function fixed by the published dust branch once synchronization data are chosen.

Status: `PROVED_HERE` as a research-design consequence.

---

## 11. Revised P0

### P0-A — closed at the common linear benchmark

The canonical source dictionary and standard FLRW `00` equation give

\[
\boxed{\gamma=\frac{8\pi G}{3c^4}}
\]

without a new coupling coefficient.

Status: `PROVED_HERE` at the common linear dust benchmark.

### P0-B — now a functional second-order test

Compute the homogeneous second reference-leaf jet of the strict one-parent parent/readout and derive

\[
\boxed{S_2^{BJ}(T).}
\]

Compare it to

\[
\boxed{
\begin{aligned}
S_2^{Janus}(T)
={}&C_2e^{-T}\\
&+e^{-2T}\Bigg[
-\frac12C_r^2
+\frac{\Gamma C_r}{2}T
-\frac{\Gamma C_r}{2}
-\frac{\Gamma^2}{8}T^2
+\frac{\Gamma^2}{4}T
+\frac{3\Gamma^2}{8}
\Bigg].
\end{aligned}}
\]

Status: target `PROVED_HERE`; Born--Janus side `OPEN`.

A mismatch in the forced `e^{-2T}` polynomial that cannot be removed by the allowed common homogeneous mode, clock redefinition preserving the published common-marker comparison, or fixed reference-leaf descriptor would be a genuine homogeneous nonlinear no-go for the strict class.

Status: `OPEN` / falsification criterion.

---

## Claim-status summary

- `SOURCE_JANUS`: an early Janus convention defines the negative-sector stress as an absolute magnitude and uses the difference `T_+-T_-` as gravitational source.
- `PROVED_HERE`: at the common branch this is exactly the signed generalized dust energy density `E/(c^2x^3)`.
- `SOURCE_JANUS`: the 2021 JCM uses `chi=-8 pi G/c^4` and first-integral coefficient `8 pi G/(3c^4)`.
- `PROVED_HERE`: the standard one-parent FLRW `00` equation with the chain-rule source difference reproduces that coefficient exactly; no extra linear homogeneous coupling normalization is needed.
- `PROVED_HERE`: the second-order fractional equations are `s_2'+s_2=(Gamma/2)e^{-T}r_1-(Gamma^2/8)e^{-2T}` and `r_2'+r_2=(Gamma/2)e^{-T}s_1`.
- `PROVED_HERE`: for symmetric first-order data the `E^2` relative mode is unforced while the common mode is forced.
- `PROVED_HERE`: under symmetric sheet/charge boundary data the exact dust family has common logarithmic variable even in `E` and relative logarithmic variable odd in `E`.
- `PROVED_HERE`: the explicit second-order common logarithmic target is the function displayed in Section 8.
- `REFUTED`: a constant-`nu` bare exponential common correction reproduces the exact dust target through `O(E^2)` on an open time interval.
- `OPEN`: derive the fixed strict-reference-leaf prediction `S_2^{BJ}(T)` and compare with the source target.
