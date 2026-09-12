# Second-class soldering existence is easy; selection is the real problem

**Date:** 2026-09-12

## Executive result

A regular second-class soldering/localizer remains a possible zero-new-DOF **selector/reconstruction** alongside the projective canonical transvection. Mere existence of such an auxiliary is **not predictive**: on any regular patch with one available second-class/localizer scalar `C[z]` vanishing on the physical slice and `D_n C != 0`, one can engineer an auxiliary soldering constraint that reproduces an arbitrary prescribed homogeneous normal jet while leaving the physical slice value unchanged.

Therefore the radiation target

\[
D_n\log s_{sp}=1-b/a
\]

cannot by itself select the soldering law. A deeper geometric principle must fix the normal coefficient independently of the Janus target, or the completion only fits the answer by construction.

Status: `PROVED_HERE` for the local existence/nonuniqueness theorem below.## 1. Minimal auxiliary block

Let `s` be an auxiliary scalar soldering variable with primary constraint

\[
p_s\approx0.
\]

Let `C[z]` be an already-existing localizer/compatibility coordinate satisfying

\[
C|_{\mathcal S}=0,
\qquad
D_n C|_{\mathcal S}\neq0
\]

on the physical slice `S`.

Choose the secondary algebraic constraint

\[
\boxed{\Phi_s:=\log\frac{s}{s_0(z)}-\lambda(z)C[z]\approx0,}
\]

where `s_0(z)` is the desired physical-slice soldering value, e.g. `s_0=ab` in homogeneous FLRW.

Since `\partial\Phi_s/\partial s=1/s`,

\[
\{p_s,\Phi_s\}=-1/s
\]

is invertible on `s\neq0`. Hence `(p_s,\Phi_s)` is a regular second-class pair and removes exactly the auxiliary pair. Status: `PROVED_HERE`.## 2. Physical-slice value and arbitrary normal derivative

Solving `Phi_s=0` gives

\[
\log s=\log s_0+\lambda C.
\]

Therefore on `C=0`,

\[
\boxed{s|_{\mathcal S}=s_0.}
\]

The normal derivative is

\[
D_n\log s
=D_n\log s_0
+(D_n\lambda)C
+\lambda D_nC.
\]

On the physical slice,

\[
\boxed{D_n\log s|_{\mathcal S}=D_n\log s_0+\lambda\,D_nC.}
\]

Hence for any prescribed target `J_*(z)` one can choose

\[
\boxed{\lambda_*(z)=\frac{J_*(z)-D_n\log s_0}{D_nC}}
\]

on a regular patch. Then `D_n log s=J_*` exactly while `s=s_0` on the physical slice. Status: `PROVED_HERE`.## 3. Application to the Janus radiation target

For homogeneous inverse/dynamic soldering take

\[
s_0=ab.
\]

The source-audited target is

\[
\boxed{J_*=1-b/a.}
\]

Therefore the engineered coefficient is

\[
\boxed{\lambda_J=\frac{1-b/a-D_n\log(ab)}{D_nC}.}
\]

This proves local **existence** of a regular zero-DOF second-class auxiliary realizing the desired normal derivative whenever `D_n C != 0`.

But `lambda_J` has been defined from the target itself. It contains no prediction. Status: `PROVED_HERE`.

Thus

\[
\boxed{\texttt{REFUTED: existence of some regular second-class soldering law reproducing }V=b/a\texttt{ is by itself evidence for a predictive completion.}}
\]

The coefficient must instead be fixed independently by Cartan/Holst geometry, a Born/symplectic principle, a natural localizer, or another source-independent law.## 4. What would count as a real selector

An acceptable completion must provide `F(s,z)=0` **before** imposing the Janus radiation target and then predict its normal derivative. The resulting coefficient must be invariant under admissible redefinitions of the auxiliary constraint. In particular, multiplying `Phi_s` by a nonvanishing function changes no constraint surface; only the induced reduced readout class is physical.

Useful candidate selector principles already present in the project are:

1. inverse-soldering compatibility plus a natural midpoint/Born structure;
2. a Cartan/Holst moment-map or torsion/compatibility equation;
3. the fixed reference-leaf second fundamental form from the coupled scalar constraint;
4. a local elliptic graph equation whose coefficients are fixed by parent geometry rather than fitted to `V=b/a`.

The next falsifier is therefore stronger than mere construction:

\[
\boxed{\text{derive }\lambda\text{ from an independent parent principle, then compare its predicted }J\text{ to }1-b/a.}
\]

Status: research criterion `PROVED_HERE`; success remains `OPEN`.

## Claim-status summary

- `PROVED_HERE`: regular second-class auxiliaries can realize arbitrary prescribed local normal jets without new DOF.
- `REFUTED`: existence alone of a second-class soldering matching the radiation factor is predictive evidence.
- `OPEN`: find an independently selected Cartan/Holst/Born/localizer equation whose forced normal jet predicts the Janus target.