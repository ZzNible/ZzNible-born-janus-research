# FLRW radiative source audit and one-phase-space deck

Date: 2026-09-01

## Scope

This note audits the published Janus FLRW radiation equations before using them as a benchmark for the current one-gravitational-phase-space completion. It also corrects the sign branch used in the previous local dust calculation and derives the exact radiation minisuperspace deck.

Every substantive statement is assigned one status: `PROVED_HERE`, `KNOWN_THEOREM`, `SOURCE_JANUS`, `NUMERICAL_EVIDENCE`, `CONJECTURE`, or `REFUTED`.

## 1. Primary-source audit

### 1.1 2024 EPJC dust solution

Petit, Margnat and Zejli, *A bimetric cosmological model based on Andrei Sakharov's twin universe approach*, Eur. Phys. J. C 84, 1226 (2024), equations (92)--(96), use two FLRW metrics with common chronological marker `x^0`, obtain

\[
k=\bar k=-1,
\]

and for the dust era

\[
a^2 a''=-\frac{4\pi G}{c^2}E,
\qquad
\bar a^2\bar a''=+\frac{4\pi \bar G}{\bar c^2}E,
\]

with

\[
E=\rho c^2a^3+\bar\rho\bar c^2\bar a^3=\mathrm{const}.
\]

They state that the observed positive-sector acceleration corresponds to `E<0`.

Status: `SOURCE_JANUS`.

### 1.2 2021 radiation system

Petit, d'Agostini and Debergh, *Janus cosmological model* / radiative-era versions (2021), give

\[
E=\rho_r c^2a^4+\bar\rho_r\bar c^2b^4=\mathrm{const},
\qquad
V=\frac ba,
\qquad
W=\frac ab,
\]

and, in the notation of their equations (41)--(44),

\[
-\frac{\chi E}{a^4}
=
\frac{3k}{a^2}+\frac{3\dot a^2}{a^2},
\]

\[
-\frac{\chi E}{3a^4}
=
-\frac{k}{a^2}-\frac{\dot a^2}{a^2}-2\frac{\ddot a}{a},
\]

\[
\frac{\chi E}{b^4}
=
\frac{3k}{b^2}+\frac{3\dot b^2}{b^2},
\]

\[
\frac{\chi E}{3b^4}
=
-\frac{k}{b^2}-\frac{\dot b^2}{b^2}-2\frac{\ddot b}{b}.
\]

For the phenomenological branch they take `E<0`, `chi<0`, hence `chi E>0`, and `k=-1`.

Status: `SOURCE_JANUS`.

### 1.3 The 2021 equations imply an `a^3 a''` law

Eliminate the Friedmann combination between the first two equations:

\[
\frac{k}{a^2}+\frac{\dot a^2}{a^2}
=-\frac{\chi E}{3a^4}.
\]

Substitution in the second equation gives

\[
\boxed{a^3\ddot a=\frac{\chi E}{3}}.
\]

Likewise

\[
\boxed{b^3\ddot b=-\frac{\chi E}{3}}.
\]

Thus for `E<0`, `chi<0`, the positive sector accelerates and the negative sector decelerates.

Status: `PROVED_HERE`.

This agrees with the explicit 2021 equations giving a positive acceleration proportional to `1/a^3` and an opposite acceleration proportional to `-1/b^3`.

### 1.4 2025 preprint discrepancy

Petit, Margnat and d'Agostini, *Alternative to Inflation -- Variable Constants Regime in Primeval Era* (HAL-04919593, 2025), equations (6)--(8), instead write for the classical radiative era

\[
a\,a''=-\frac{4\pi G}{c^2}E,
\qquad
\bar a\,\bar a''=+\frac{4\pi\bar G}{\bar c^2}E,
\]

while simultaneously keeping

\[
E=\rho c^2a^4+\bar\rho\bar c^2\bar a^4=\mathrm{const}.
\]

Status: `SOURCE_JANUS`.

Under the same definitions of `a`, `x^0` and the conserved radiative `E`, these equations are not equivalent to the 2021 radiative system. The 2021 field equations algebraically force `a^3 a'' = const`, not `a a'' = const`.

Therefore the proposition

> the 2025 equations (6)--(8), as printed and with the same variable definitions, are the same radiative FLRW system as the 2021 equations (39)--(44)

is status: `REFUTED`.

The minimal explanation is a likely missing factor `a^2` (and analogously `bar a^2`) in the 2025 preprint, unless an unannounced redefinition of the chronological marker or of `E` is intended.

Status of that diagnosis: `CONJECTURE`.

## 2. Correction of the previous dust sign branch

The previous local calculation used the algebraically valid opposite-sign branch corresponding to `E>0`. The phenomenological Janus branch used for positive-sector cosmic acceleration has `E<0`.

For equal normalized couplings define `C_M>0`. The physical accelerated branch is then

\[
\boxed{\dot a^2=1-\frac{C_M}{a}},
\qquad
\boxed{\ddot a=+\frac{C_M}{2a^2}},
\]

\[
\boxed{\dot b^2=1+\frac{C_M}{b}},
\qquad
\boxed{\ddot b=-\frac{C_M}{2b^2}}.
\]

Status: `PROVED_HERE` from the 2024 dust equations plus the `E<0`, `k=-1` branch.

Thus the earlier time-of-flight formulas survive but their plus/minus sector assignment must be swapped.

For the expanding branches:

\[
\Theta^{M}_+(a;C_M)
=
\sqrt{a(a-C_M)}
+C_M\operatorname{arcosh}\sqrt{\frac a{C_M}},
\]

\[
\Theta^{M}_-(b;C_M)
=
\sqrt{b(b+C_M)}
-C_M\operatorname{arsinh}\sqrt{\frac b{C_M}}.
\]

They satisfy

\[
\frac{d\Theta^M_+}{da}=\frac1{\sqrt{1-C_M/a}},
\qquad
\frac{d\Theta^M_-}{db}=\frac1{\sqrt{1+C_M/b}}.
\]

Status: `PROVED_HERE`.

## 3. Exact radiative deck from the internally consistent 2021 equations

Define

\[
\kappa_R:=\frac{|\chi E|}{3}>0
\]

in the common `x^0` normalization.

For `E<0`, `chi<0`, `k=-1`, the 2021 equations give

\[
\boxed{\dot a^2=1-\frac{\kappa_R}{a^2}},
\qquad
\boxed{\ddot a=+\frac{\kappa_R}{a^3}},
\]

\[
\boxed{\dot b^2=1+\frac{\kappa_R}{b^2}},
\qquad
\boxed{\ddot b=-\frac{\kappa_R}{b^3}}.
\]

Status: `PROVED_HERE` from the 2021 source equations.

The time-of-flight primitives are elementary:

\[
\boxed{\Theta^R_+(a;\kappa_R)=\sqrt{a^2-\kappa_R}},
\]

\[
\boxed{\Theta^R_-(b;\kappa_R)=\sqrt{b^2+\kappa_R}}.
\]

Indeed

\[
\frac{d\Theta^R_+}{da}=\frac1{\sqrt{1-\kappa_R/a^2}},
\qquad
\frac{d\Theta^R_-}{db}=\frac1{\sqrt{1+\kappa_R/b^2}}.
\]

Therefore two same-time solutions satisfy

\[
\boxed{
\Theta^R_-(b;\kappa_R)-\Theta^R_+(a;\kappa_R)=\Delta_R
}
\]

with one integration-time offset `Delta_R`.

Status: `PROVED_HERE`.

Equivalently,

\[
\boxed{
\sqrt{b^2+\kappa_R}-\sqrt{a^2-\kappa_R}=\Delta_R.
}
\]

The radiation constant is reconstructible from either phase-space state:

\[
\boxed{\kappa_R=a^2(1-\dot a^2)=b^2(\dot b^2-1)}.
\]

Hence on every monotone branch the second scale factor is an instantaneous phase-space readout

\[
\boxed{b=F^R_{\Delta_R}(a,\dot a)}
\]

without a second independent canonical pair.

Status: `PROVED_HERE` in the radiative minisuperspace.

This is a benchmark construction only. It is not yet a covariant 3+1 theory.

## 4. Unified barotropic minisuperspace pattern

Assume a barotropic phase with constant `w`, the Janus/Bianchi transport law already derived in the project

\[
V=(b/a)^{3w},
\]

and the corresponding FLRW scaling. Put

\[
n:=1+3w.
\]

The dust (`w=0`) and radiation (`w=1/3`) physical branches are both contained in

\[
\boxed{\dot a^2=1-\lambda a^{-n}},
\qquad
\boxed{\dot b^2=1+\lambda b^{-n}},
\]

which imply

\[
\ddot a=+\frac{n\lambda}{2}a^{-(n+1)},
\qquad
\ddot b=-\frac{n\lambda}{2}b^{-(n+1)}.
\]

Status: `PROVED_HERE` under the stated barotropic-extension assumption.

The general deck is then

\[
\Theta^{(w)}_+(a;\lambda)
=
\int^a\frac{du}{\sqrt{1-\lambda u^{-n}}},
\]

\[
\Theta^{(w)}_-(b;\lambda)
=
\int^b\frac{du}{\sqrt{1+\lambda u^{-n}}},
\]

with

\[
\boxed{\Theta^{(w)}_-(b)-\Theta^{(w)}_+(a)=\Delta_w},
\]

and

\[
\boxed{\lambda=a^n(1-\dot a^2)=b^n(\dot b^2-1)}.
\]

Status: `PROVED_HERE` under the same assumption.

For `w=0` these integrals give the `arcosh/arsinh` dust formulas; for `w=1/3` they reduce to the square-root radiation formulas.

## 5. Matter-radiation matching: what is and is not physical

The additive constants in the primitives `Theta` are arbitrary. Consequently, demanding literally the same numerical `Delta` in two eras is not a coordinate-independent matching condition.

Status: `PROVED_HERE`.

The nontrivial matching conditions are continuity of

\[
(a,\dot a,b,\dot b)
\]

at the transition, together with the change of the phase coefficients.

In the simplified equal-coupling normalization,

\[
\dot a_M^2=1-\frac{C_M}{a},
\qquad
\dot a_R^2=1-\frac{\kappa_R}{a^2},
\]

so continuity at `a=a_*` requires

\[
\boxed{\kappa_R=C_M a_*}.
\]

Similarly

\[
\boxed{\kappa_R=C_M b_*}
\]

for the minus sector if one also insists on the same coefficients on the two sheets.

Thus that highly restricted equal-coefficient toy matching forces

\[
\boxed{a_*=b_*}.
\]

Status: `PROVED_HERE` under the explicit equal-coefficient and sharp-transition assumptions.

This is NOT a no-go against published Janus: the publications allow different barred/unbarred constants, and a realistic transition may redistribute the effective radiative constants. It is only a useful constraint on the simplest one-parameter matching ansatz.

## 6. Consequence for the completion program

The FLRW benchmark is now stronger than before:

1. Dust and radiation both admit exact one-phase-space minisuperspace reconstructions.
2. The second scale factor need not carry its own canonical pair.
3. Momentum dependence is essential.
4. The physical Janus accelerated branch uses the opposite sign assignment from the previous local dust note; that earlier assignment must not be propagated.
5. The 2025 radiative preprint contains, as printed, a power-of-`a` discrepancy with the internally consistent 2021 radiative field equations.

Status of items 1--4: `PROVED_HERE` within the stated minisuperspace/source assumptions.

Status of item 5: `REFUTED` for equivalence of the two printed systems; `CONJECTURE` that the 2025 expression is a typographical omission of `a^2`.

## 7. Next falsification target

The high-value next test is not another FLRW integration. It is to ask whether the preferred-foliation/York reconstruction can possess a reduced homogeneous limit whose scalar Hamiltonian flow reproduces the unified phase-space deck

\[
\lambda=a^{1+3w}(1-\dot a^2)
\]

without introducing a second homogeneous canonical pair.

A failure would isolate the missing assumption between the successful minisuperspace benchmark and the 3+1 completion.

Status: `CONJECTURE` / open test.
