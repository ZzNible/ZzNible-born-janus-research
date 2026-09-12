# Exact dust+radiation mixture phase completion

**Date:** 2026-09-12

## Executive result

The exact finite-amplitude dust and radiation constructions are not isolated era-by-era tricks. Because the projective source map is linear on the isotropic stress space, independent dust and radiation contributions superpose exactly. This produces a smooth one-parent FLRW mixture with no sharp dust/radiation switch:

\[
\boxed{\dot a^2=1-\frac{A}{a}-\frac{D}{a^2}},
\qquad
\boxed{\dot b^2=1+\frac{A}{b}+\frac{D}{b^2}},
\]

with `A,D>=0` the effective signed dust/radiation charge magnitudes in the current normalization.

Both time-of-flight integrals are elementary. A single generalized Dollard synchronization then defines an exact one-pair readout `b=B(a,p_a;A,D)` and reproduces both equations at finite amplitude.

This is our Born--Janus completion result, not a published Janus formula.
## 1. Source superposition is exact

For an isotropic mixture, dust has `S_m=0` and radiation has `S_r=rho_r`. The projective source reaction is

\[
h-h_v=b^3[\rho+(\Omega-1)S],\qquad \Omega=b/a.
\]

Hence

\[
\boxed{h-h_v=b^3[\rho_m+\Omega\rho_r]}.
\]

After the determinant factor is separated, dust carries weight `1` and radiation weight `Omega` simultaneously.

Status: `PROVED_HERE` from linear stress variation. No effective single-`w` approximation is used.

Therefore the fixed-era parent scalar contains independent signed dust and radiation tails and gives the plus first integral

\[
\boxed{\dot a^2=1-A/a-D/a^2}
\]

in the normalized open branch; the conjugate readout target has the opposite signs shown above.

Status: `PROVED_HERE` in the homogeneous projective completion, with `A,D` absorbing the established coupling/charge normalizations.
## 2. Exact plus phase

For the expanding plus branch,

\[
F_+(a)=\sqrt{1-A/a-D/a^2}=\frac{\sqrt{a^2-Aa-D}}{a}.
\]

Thus

\[
\Theta_+(a)=\int\frac{a\,da}{\sqrt{a^2-Aa-D}}.
\]

Writing `Q_+=a^2-Aa-D`, `dQ_+=(2a-A)da`, gives

\[
\boxed{\Theta_+(a)=\sqrt{Q_+}+\frac A2\log\!\left(a-\frac A2+\sqrt{Q_+}\right)+c_+},
\]

where the logarithm scale is absorbed in `c_+`.

Equivalently, with `L_+^2=A^2/4+D`, the logarithm can be written as an `arcosh` on the regular domain.

Status: `PROVED_HERE` by direct integration.
## 3. Exact minus phase

For the expanding minus branch,

\[
F_-(b)=\sqrt{1+A/b+D/b^2}=\frac{\sqrt{b^2+Ab+D}}{b}.
\]

Therefore

\[
\Theta_-(b)=\int\frac{b\,db}{\sqrt{b^2+Ab+D}}.
\]

With `Q_-=b^2+Ab+D`, one obtains

\[
\boxed{\Theta_-(b)=\sqrt{Q_-}-\frac A2\log\!\left(b+\frac A2+\sqrt{Q_-}\right)+c_-}.
\]

Status: `PROVED_HERE`.

For `D=0` these formulas reduce, after elementary hyperbolic identities and additive constants, to the corrected dust `arcosh/arsinh` phases. For `A=0` they reduce exactly to `sqrt(a^2-D)` and `sqrt(b^2+D)`.

Status: `PROVED_HERE`.
## 4. One generalized Dollard synchronization

At large scale,

\[
\Theta_+(a)=a+\frac A2\log a+O(1),\qquad
\Theta_-(b)=b-\frac A2\log b+O(1),
\]

with radiation entering only at subleading order. This is the same generalized Dollard structure previously derived asymptotically.

Normalize the additive constants by one common Dollard boundary prescription and impose

\[
\boxed{\Theta_-(b;A,D)=\Theta_+(a;A,D)}.
\]

Implicit differentiation gives

\[
\frac{db}{da}=\frac{F_-(b)}{F_+(a)}.
\]

Hence every plus solution induces exactly the minus solution with the same parent clock:

\[
\boxed{\dot b=F_-(b)}.
\]

Status: `PROVED_HERE`.
## 5. Smooth dominance crossover, no sharp era reset

Differentiating the mixed first integrals gives

\[
\boxed{\ddot a=\frac{A}{2a^2}+\frac{D}{a^3}>0},
\qquad
\boxed{\ddot b=-\frac{A}{2b^2}-\frac{D}{b^3}<0}.
\]

Radiation dominates the correction when `D/a^2 >> A/a`; dust dominates when `A/a >> D/a^2`. The plus crossover scale is

\[
\boxed{a_{eq}=D/A}
\]

when `A,D>0`, with the analogous minus scale.

Thus the projective one-parent completion admits a continuous fixed-era dust+radiation interpolation without changing the gravitational readout rule or resetting a branch.

Status: `PROVED_HERE` for the mixed homogeneous model. This does not model the earlier primordial variable-constants freezeout; it only removes the need for an artificial sharp switch between ordinary radiation and dust eras.