# Operational-cycle Jacobi criterion and constant-chi no-go

**Date:** 2026-09-11

## Executive result

The 2025 variable-constants source gives two ingredients simultaneously:

1. an elementary clock period `p_clock` scaling as the time gauge `t_hat`;
2. an invariant Einstein coupling `chi = 4 pi G_hat/c_hat^2` in each sheet.

These sharpen the primordial-instability problem substantially.

First, if the operational cycle count is

\[
d\mathcal N = d\hat t/p_{clock},
\]

then `p_clock proportional t_hat` implies

\[
\boxed{\mathcal N = \alpha^{-1}\log(\hat t/\hat t_*)+const}
\]

for a positive clock-normalization constant `alpha`.

Second, because `G_hat/c_hat^2` is constant, variation of the source scaling laws alone cannot generate a relative instability through a varying Einstein coefficient.
## 1. Exact operational clock map

The source gives

\[
p_{clock}\propto a^{3/2}\propto \hat t.
\]

Write `p_clock=alpha t_hat` locally, with `alpha>0`. Then

\[
\frac{d\mathcal N}{d\hat t}=\frac1{\alpha\hat t},
\]

hence

\[
\boxed{\mathcal N-\mathcal N_* = \frac1\alpha\log(\hat t/\hat t_*)}.
\]

**Status:** `PROVED_HERE` from `SOURCE_JANUS` scaling.

Thus the logarithmic variable used in the previous pass is not merely an arbitrary mathematical reparametrization: up to affine normalization it is the cycle count of the elementary clock proposed in the source.

This means that exponential growth in `mathcal N` can be physically meaningful, provided the perturbation is a reduced relational observable rather than gauge.
## 2. Scale-free Jacobi equation in source time

The variable-constants regime has no intrinsic fixed time scale in the published gauge laws. The minimal scale-free linear relative equation therefore has Euler-Cauchy form

\[
\boxed{\hat t^2 Q''+\gamma\hat t Q'+\beta Q=0.}
\]

This is a diagnostic ansatz, not a published Janus equation.

With `nu=log(t_hat/t_hat_*)`,

\[
\hat t Q'=Q_\nu,
\qquad
\hat t^2Q''=Q_{\nu\nu}-Q_\nu,
\]

so

\[
\boxed{Q_{\nu\nu}+(\gamma-1)Q_\nu+\beta Q=0.}
\]

The characteristic exponents are

\[
\boxed{\lambda_\pm=\frac{-(\gamma-1)\pm\sqrt{(\gamma-1)^2-4\beta}}2.}
\]

**Status:** `PROVED_HERE` for the diagnostic class.
## 3. Operational-cycle instability criterion

Since `nu=alpha (mathcal N-mathcal N_*)`, the same solution behaves as

\[
Q\sim e^{\alpha\lambda\mathcal N}.
\]

For `alpha>0`, the sign of `Re lambda` is unchanged by the clock normalization.

Therefore, within the scale-free diagnostic class, a physical primordial amplifier requires

\[
\boxed{\max Re\lambda_\pm>0}
\]

for a reduced deck-odd Jacobi field.

**Status:** `PROVED_HERE`.

This corrects the previous wording: exponentiality is not meaningful in an arbitrary coordinate time, but exponentiality in the source-proposed operational cycle count is a legitimate invariant criterion up to positive affine clock normalization.

## 4. Scaling laws do not determine the indicial roots

The published generalized-gauge relations specify background scalings but provide neither `gamma` nor `beta` for the relative Jacobi equation.

Hence arbitrarily different stability classes share exactly the same published background gauge laws.

**Status:** `PROVED_HERE` as underdetermination.
## 5. Constant Einstein coupling removes one naive mechanism

The source gives

\[
\hat G\propto a^{-1},
\qquad
\hat c\propto a^{-1/2},
\]

therefore

\[
\boxed{\hat G/\hat c^2=constant}
\]

and explicitly treats

\[
\chi=4\pi\hat G/\hat c^2
\]

and its barred counterpart as absolute constants.

Consequently

\[
\boxed{\delta\chi=0,\qquad \delta^2\chi=0}
\]

along the generalized-gauge direction.

**Status:** `PROVED_HERE` from `SOURCE_JANUS` scalings.
Thus a primordial relative instability cannot come merely from inserting the source scaling `G(a),c(a)` into a field equation whose dependence on them is only through `chi`.

Any nonzero relative Jacobi coefficient must instead arise from at least one of:

- the metric/time-gauge dependence hidden in the source-target readout;
- variation of the matter stress tensor and constitutive relations;
- derivatives of the generalized-gauge variables in a genuine parent action;
- cross-source/pull-over geometry;
- a further dynamical variable or constraint not specified by the published scaling laws.

**Status:** `PROVED_HERE` as a conditional exclusion.

\[
\boxed{\texttt{REFUTED: varying }G\texttt{ and }c\texttt{ with fixed }G/c^2\texttt{ is by itself the missing Janus instability mechanism.}}
\]

## 6. Sharp next calculation

The completion should derive the reduced coefficient pair `(gamma,beta)` or the equivalent first-order Jacobi matrix from the coefficient-complete one-parent source-target action.

Success requires a physical deck-odd eigenmode with `max Re lambda>0` during the variable-constants regime, while the same mode matches continuously to the known constant-regime radiation readout and carries no new gravitational canonical pair.

**Status:** mechanism `CONJECTURE`; calculation target `OPEN`.