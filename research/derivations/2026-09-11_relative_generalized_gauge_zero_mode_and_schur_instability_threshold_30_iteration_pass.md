# Relative generalized-gauge mode and Schur-complement instability threshold

**Date:** 2026-09-11

## Executive result

The 2025 variable-constants source fixes a one-parameter scaling law in each sheet but does not provide a coupled quadratic action for the relative scaling. This pass isolates exactly where a primordial instability can arise in a one-parent completion.

Let `lambda_+` and `lambda_-` be the logarithmic generalized-gauge parameters of the two sectors, with field logarithms `u_i^sigma` carrying weights `w_i`:

\[
\delta u_i^\sigma=w_i\,\delta\lambda_\sigma.
\]

Define diagonal and relative coordinates

\[
S=(\lambda_++\lambda_-)/2,\qquad Q=(\lambda_+-\lambda_-)/2.
\]

The published scaling laws determine the weight vector `w`, but not the reduced Hessian in `Q`.
## 1. Published weight vector

From the source laws

\[
c\propto a^{-1/2},\quad G\propto a^{-1},\quad m\propto a,\quad h\propto a^{3/2},\quad e\propto a^{1/2},\quad \hat t\propto a^{3/2},\quad \mu_0\propto a,
\]

the logarithmic weights with respect to `lambda=log a` are

\[
\boxed{w=(-1/2,-1,+1,3/2,1/2,3/2,+1)}.
\]

**Status:** `SOURCE_JANUS` for the scaling laws; vector assembly `PROVED_HERE`.

The relative tangent in the full constitutive-variable space is therefore one-dimensional:

\[
\boxed{v_{rel}=2w\,\delta Q.}
\]

Thus the entire inter-sheet variable-constant asymmetry is kinematically rank one in this logarithmic sector.

**Status:** `PROVED_HERE`.
## 2. Decoupled generalized-gauge theorem

Suppose first that the two sectors admit independent generalized-gauge invariances before gravitational/readout coupling:

\[
S_+[u^+]+S_-[u^-].
\]

Infinitesimal invariance along each weight orbit implies that the corresponding first variation vanishes. At a stationary point, the Hessian annihilates the infinitesimal gauge generator modulo the usual constraint/gauge directions.

Therefore an exactly independent pair of generalized-gauge symmetries cannot by itself generate a physical negative quadratic eigenvalue for the relative combination `Q`: before coupling, the relative scaling is another gauge/flat direction rather than a tachyonic physical mode.

**Status:** `KNOWN_THEOREM` (Noether/gauge zero-mode statement) applied here.

Consequently the sign selecting primordial asymmetry must enter when only the diagonal parent symmetry survives and the relative sheet scaling becomes a physical relational direction.

**Status:** `PROVED_HERE` as an architecture consequence.
## 3. One-parent constrained quadratic block

On a regular gauge-fixed patch, split the quadratic variables into constrained/normal parent variables `x` and physical relative variables `y`:

\[
H_2=\frac12 x^T Kx+x^TLy+\frac12 y^TMy.
\]

If `K` is invertible, the normal equation gives

\[
x=-K^{-1}Ly,
\]

hence

\[
\boxed{M_{red}=M-L^TK^{-1}L.}
\]

**Status:** `KNOWN_THEOREM` (Schur complement).

The primordial Janus candidate direction is the projection of `v_rel` onto the physical reduced sector. Its quadratic coefficient is

\[
\boxed{B_{rel}=v_{rel}^T M_{red}v_{rel}.}
\]

The desired source-stated exponential divergence requires `B_rel<0` with a healthy reduced kinetic form.

**Status:** criterion `PROVED_HERE`; actual sign `OPEN`.
## 4. Conditional sign theorem

If the eliminated normal block is positive definite on the regular gauge-fixed subspace,

\[
K>0,
\]

then

\[
L^TK^{-1}L\ge0.
\]

Therefore gravitational/readout constraint elimination can only lower the bare relative potential Hessian:

\[
\boxed{M_{red}\le M}
\]

in the quadratic-form sense.

**Status:** `KNOWN_THEOREM` / elementary matrix positivity, conditional on `K>0`.

For one relative mode,

\[
H_2=\frac K2x^2+Lxy+\frac M2y^2
\]

gives

\[
\boxed{B_{eff}=M-\frac{L^2}{K}.}
\]

A healthy gravity-mediated instability occurs when the kinetic coefficient of `y` is positive and

\[
\boxed{L^2>KM.}
\]

This is now the simplest quantitative falsifier/target for a coefficient-complete primordial reduction.

**Status:** `PROVED_HERE` under the displayed one-mode and positivity assumptions.
## 5. Exact link to projective inverse-coframe endpoint

In the isotropic readout write

\[
a=Ae^Q,\qquad b=Ae^{-Q}.
\]

The scalar inverse-coframe separation is

\[
\mathcal K=\frac1a-\frac1b
=A^{-1}(e^{-Q}-e^Q)
=\boxed{-\frac{2}{A}\sinh Q}.
\]

Hence

\[
\boxed{\partial_Q\mathcal K|_{Q=0}=-2/A\neq0}
\]

for finite positive `A`.

**Status:** `PROVED_HERE`.

Therefore any physical exponential growth of the reduced relative mode automatically generates exponential sheet separation at linear order; no additional endpoint bifurcation or new variable is required.

Conversely, if the computed reduced odd eigenvector is orthogonal to this constitutive direction after constraints, it cannot explain the Janus scale-factor/constant asymmetry.

**Status:** `PROVED_HERE` as a selector criterion.