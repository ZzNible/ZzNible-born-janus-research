# Variable-constant exponent source audit and clock consistency

**Date:** 2026-09-11

## Executive result

A source-to-source audit exposes a concrete exponent inconsistency in the Janus variable-constants corpus.

The 2021 JCM manuscript gives the coherent family

\[
G\propto a^{-1},\quad c\propto a^{-1/2},\quad h\propto a^{3/2},\quad e\propto a^{1/2},\quad \mu_0\propto a,\quad m\propto a,\quad t\propto a^{3/2}.
\]

The January 2025 variable-constants preprint instead prints `h_hat,t_hat proportional a^(2/3)` in its compact scaling list, while the same paper also derives the elementary clock law

\[
p_{clock}\propto a^{3/2}\propto\hat t.
\]

These statements cannot all hold simultaneously.
## 1. Internal derivation fixes the time exponent

The generalized-gauge derivation itself gives

\[
a\propto \hat c\,\hat t.
\]

With

\[
\hat c\propto a^{-1/2},
\]

one obtains uniquely

\[
\boxed{\hat t\propto a^{3/2}.}
\]

Therefore the printed `a^(2/3)` exponent for `t_hat` is incompatible with the paper's own Lorentz/gauge relation.

**Status:** `PROVED_HERE`; printed formulas are `SOURCE_JANUS`.

The reciprocal statement

\[
\boxed{a\propto \hat t^{2/3}}
\]

is of course consistent and is likely the origin of the reciprocal-exponent transcription.
## 2. Schrodinger/gauge relation fixes the Planck exponent

The source also derives the invariant combination

\[
\frac{\hat h\hat t}{\hat m a^2}=constant.
\]

Using `m_hat proportional a` and the internally required `t_hat proportional a^(3/2)`, this gives

\[
\boxed{\hat h\propto a^{3/2}.}
\]

Thus the printed `h_hat proportional a^(2/3)` is inconsistent with the same source derivation.

**Status:** `PROVED_HERE`.

This agrees with the 2021 JCM scaling table and with its quoted inter-sheet estimate `h_-/h_+ approximately (a_-/a_+)^(3/2)`.

## 3. Corrected relative logarithmic weights

Let

\[
q=\frac12\log(a_+/a_-).
\]

For the coherent source family the logarithmic weights in `a` are

\[
\boxed{(-1/2,-1,+1,+3/2,+1/2,+3/2,+1)}
\]

for `(c,G,m,h,e,t,mu0)`.
Hence

\[
\boxed{c_+/c_-=e^{-q},\quad G_+/G_-=e^{-2q},\quad m_+/m_-=e^{2q},}
\]

\[
\boxed{h_+/h_-=e^{3q},\quad e_+/e_-=e^q,\quad t_+/t_-=e^{3q},\quad \mu_{0+}/\mu_{0-}=e^{2q}.}
\]

**Status:** `PROVED_HERE` from the coherent `SOURCE_JANUS` branch.

The previously stored ratios `h_+/h_-=t_+/t_-=e^(4q/3)` are therefore refuted as completion inputs.

## 4. Operational log clock after correction

With the coherent relation

\[
\hat t\propto a^{3/2},
\]

define `nu=log(t_hat/t_hat*)`. Then

\[
\boxed{a/a_*=e^{2\nu/3}}.
\]

For matched sheet normalizations,

\[
\boxed{q=\frac13(\nu_+-\nu_-).}
\]

The previously stored coefficients `3/2` and `3/4` arose from taking the inconsistent printed reciprocal exponent literally and must be superseded.
## 5. Consequence for the primordial instability program

The clock-period relation now becomes internally coherent:

\[
p_{clock}\propto a^{3/2}\propto\hat t.
\]

Therefore

\[
\mathcal N-\mathcal N_*=\alpha^{-1}\log(\hat t/\hat t_*)
\]

remains valid and gains stronger support: the elementary clock itself selects the `3/2` branch.

The scale-free Jacobi/indicial calculation of the companion note is unaffected, because it only uses `p_clock proportional t_hat` and `nu=log t_hat`.

## 6. Source-status discipline

`SOURCE_JANUS`: both the coherent 2021 `3/2` family and the discrepant 2025 printed `2/3` family occur in the corpus.

`PROVED_HERE`: the equations `a proportional c_hat t_hat`, `c_hat proportional a^-1/2` and `h_hat t_hat/(m_hat a^2)=const` select the `3/2` exponents.

`CONJECTURE`: the `2/3` entries are typographical reciprocal-exponent errors. We do not need that diagnosis for the mathematical inconsistency claim.

This source correction must be applied before using the variable-constant laws as completion input.