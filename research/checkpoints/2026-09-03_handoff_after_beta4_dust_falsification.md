# Handoff — after beta0=+4 dust falsification

**Date:** 2026-09-03

## Where the previous chat stopped

The previous conversation ended at the global homogeneous candidate

\[
ab=A_*^2,
\qquad
N_-=-\frac ba N_+,
\qquad
\beta_0=+4,
\]

with the explicit instruction to test the resulting dust `a^{-3}` correction against late-time Janus acceleration, then test JSG grading.

Those tests have now been done.

## New hard results

### A. Metric-only beta4 dust completion fails the late-acceleration benchmark

With conserved plus dust and reciprocal minus dust,

\[
\dot a^2=-k+\frac Aa-\frac D{a^3},
\]

\[
\ddot a=-\frac{A}{2a^2}+\frac{3D}{2a^4}.
\]

As an expanding solution crosses the unique acceleration zero, it goes

\[
\text{acceleration}\to\text{deceleration},
\]

not the Janus-targeted late transition in the opposite direction.

`REFUTED`: full beta4 metric/lapse-only reciprocal law as the whole dust completion.

### B. No single EOS-independent lapse power reproduces both dust and radiation

For

\[
\ell=(b/a)^{\beta/4},
\qquad b=A_*^2/a,
\]

the effective barotropic dual is

\[
w_*=\frac\beta6-w.
\]

Same-EOS transport requires

\[
\beta=12w.
\]

Thus dust requires `beta=0`, radiation `beta=4`.

`PROVED_HERE` / universal-lapse claim `REFUTED`.

### C. Radiation is special because it is trace-free

For the full conformal reciprocal metric

\[
g_-=\Omega^2g_+,
\qquad \Omega=b/a,
\]

the residual metric-only matter factor is

\[
\Omega^{1-3w}.
\]

It disappears only at

\[
w=1/3.
\]

This explains the exact radiation success of beta4 without making it a universal completion.

`PROVED_HERE`.

### D. The missing matter factor is known exactly

To recover the published/common-marker Janus factor

\[
V_w=\Omega^{3w},
\]

from the beta4 lapse `ell=Omega`, one would need

\[
\boxed{Z_w=\Omega^{3w-1}}.
\]

Dust: `Z=a/b`. Radiation: `Z=1`.

`PROVED_HERE` as a necessary algebraic factor.

### E. Weyl interpretation

For a constant-w fluid

\[
\rho=\kappa_w n^{1+w},
\]

one has

\[
[\kappa_w]=L^{-1+3w}.
\]

Hence its Weyl/unit weight is exactly

\[
\kappa_w\mapsto\Omega^{3w-1}\kappa_w=Z_w\kappa_w.
\]

`PROVED_HERE` algebraically.

But interpreting this as a physical inter-sheet scaling law of masses/microphysics is only `CONJECTURE`; do not turn it into a varying-mass theory without a parent matter derivation.

### F. Mixtures falsify a universal scalar repair

For dust+radiation or any mixture of different `w_i`, each component requires

\[
Z_i=\Omega^{3w_i-1}.
\]

So a genuine completion must transport matter variables/current components before summing the total stress tensor. One universal post-hoc scalar multiplying total `T_{mu nu}` is generically insufficient.

`PROVED_HERE` under the multi-fluid assumptions.

### G. The global Milne inversion is not JSG PT

The reciprocal Milne map is conformal inversion

\[
I_A:x^\mu\mapsto-\frac{A_*^2x^\mu}{x^2}.
\]

It acts on conformal generators as

\[
P_\mu\leftrightarrow K_\mu,
\qquad D\to-D,
\qquad M_{\mu\nu}\to M_{\mu\nu}.
\]

JSG PT instead sends the four-momentum `P^mu -> -P^mu` while the Lorentz moment is even.

`REFUTED`: direct identification of the reciprocal Milne inversion with JSG PT.

It also sends `t=infinity` to `t=0`, not infinity-to-infinity, so it is not the hard Moller scattering deck.

### H. A_* is not selected by scale-free reciprocity

For `R_A(a)=A^2/a` and dilation `S_c(a)=ca`,

\[
S_cR_AS_c^{-1}=R_{cA}.
\]

All positive `A` are conjugate under scaling.

`REFUTED`: conformal/Milne symmetry alone predicts a unique dimensionful `A_*`.

Matter/boundary matching may select it, but that is not a symmetry prediction.

## Interpretation

Do **not** discard the one-phase-space Janus program.

What has failed is the stronger package

\[
\text{global reciprocal metric/lapse}
+\text{minimal matter}
+\text{all cross transport encoded by the metric alone}.
\]

The spatial reciprocal zero-mode and Milne inversion remain mathematically valid, but the full conformal lapse should now be treated as a vacuum/global side branch unless a genuine matter chain rule rescues it.

## CURRENT FRONTIER

P0 is now:

1. derive or kill `Z_w` from a genuine perfect-fluid/current 3-form parent variation, without adding a canonical pair;
2. verify own-sheet Euler/geodesic motion and diagonal Diff/Bianchi closure;
3. test dust+radiation mixtures componentwise;
4. keep hard/asymptotic JSG PT/Moller deck separate from the global conformal zero mode until a precise gluing is constructed;
5. only if 1-3 pass, return to the one-parent scalar Hamiltonian constraint in Cartan/Holst form.

The useful possibility is that the cross source factorizes as

\[
\boxed{
\text{gravitational reconstruction Jacobian}
\times
\text{matter/current pull-over Jacobian}
}
\]

rather than being metric-only.

## New derivations

- `research/derivations/2026-09-03_beta4_dust_no_go_conformal_JSG_and_minimal_repair.md`
- `research/derivations/2026-09-03_weyl_weight_of_barotrope_normalization_matches_Zw.md`

Do not resurrect the beta4 metric-only dust completion without addressing the no-go above.
