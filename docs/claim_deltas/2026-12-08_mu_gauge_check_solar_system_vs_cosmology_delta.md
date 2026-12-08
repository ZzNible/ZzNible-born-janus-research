# Claim delta — `mu` gauge check: Solar System calibration vs cosmological health

**Date:** 2026-12-08
**Author of this pass:** Claude (external review), with reproducible scripts in `research/scripts/`.

## Question tested

Can the Schwarzschild/Solar-System calibration of the common second jet
(`mu_tt = 1/2`, `mu_s = 3/8`, from `2026-09-10_dynamic_soldering_hessian_underdetermination_and_schwarzschild_calibration.md`)
be compared directly with the healthy cosmological condition `mu_scalar > 3/2`
(from `2026-09-04_radiation_scalar_full_spectral_test_and_mu2_positive_branch.md`
and `2026-09-04_dust_radiation_scalar_transition_regular_mu_gt_3_2.md`)?

If yes, `mu = 2` would give PPN `beta = 4`, excluded by Solar System data (`|beta - 1| ~ 1e-4`).

## Claims

### BJ-C308 — PPN `beta` of the `mu` family in isotropic gauge
**Status: PROVED_HERE** (`research/scripts/mu_gauge_check.py`)

For `g_± = gbar ± h + mu h gbar^{-1} h` applied to the static weak field in isotropic gauge,
`g_tt = -1 + 2U - 2 beta U^2` gives `beta = 2 mu_tt`. GR (`beta = 1`) corresponds to `mu_tt = 1/2`.

### BJ-C309 — `mu` is a gauge-dependent label, not a physical coefficient
**Status: PROVED_HERE** (`research/scripts/mu_gauge_check.py`)

The same exact Schwarzschild solution gives `mu_tt = 0` in areal (Schwarzschild) coordinates
and `mu_tt = 1/2` in isotropic or harmonic coordinates. The bare component family
`c = mu h gbar^{-1} h` is not covariant under linear gauge transformations of `h`, so a numerical
value of `mu` has meaning only together with the gauge in which the family is applied.

### BJ-C310 — The static point mass has no spatially-flat-gauge representative on Minkowski
**Status: PROVED_HERE**

The cosmological `mu > 3/2` tests use the spatially-flat scalar gauge `h_ij = 0`
(perturbation carried by lapse `alpha` and shift `beta` only). On a Minkowski background,
removing `h_ij = 2 Phi delta_ij` requires `d_i xi_j + d_j xi_i = -2 Phi delta_ij`, i.e. `xi` a
conformal Killing field of flat `R^3`. Their divergence is at most affine in `x`, so `Phi` would
have to be affine. `Phi = M/r` has nonzero Hessian. Hence the static Solar-System direction
cannot be written in the gauge where `mu_scalar` was defined (the FLRW slice uses the Hubble
term to reach `h_ij = 0`, which is absent in the static limit).

### BJ-C311 — Direct comparison `mu_scalar > 3/2` vs `mu_tt = 1/2`
**Status: REFUTED**

The statement "the Solar System excludes the healthy cosmological branch `mu > 3/2`" does not
follow: the two numbers are defined in incompatible gauges, on different physical directions
(static constrained scalar vs time-dependent radiation scalar harmonic).

### BJ-C312 — Well-posed version of the test
**Status: CONJECTURE / OPEN**

A meaningful test needs one prescription applied in both regimes. Two candidates:

1. **Longitudinal-gauge prescription.** Apply the `mu` family to the Bardeen/longitudinal-gauge
   tangent (`h_00 = -2a^2 Phi`, `h_ij = -2a^2 Psi gamma_ij`, `h_0i = 0`), whose static limit is the
   isotropic gauge. Then the Solar System fixes `mu_00 = 1/2`, `mu_s = 3/8`, and the radiation
   scalar health test must be **recomputed** in that gauge. New terms appear because `c_ij` now
   contracts with the background radiation pressure.
2. **Covariant/FP-projected second jet.** Define `S` on physical (FP-horizontal) directions as in
   `docs/architecture.md` §4–9 and ask whether the subset reproducing `beta = gamma = 1` for a static
   plus source intersects the subset giving a healthy radiation scalar sector.

**Falsifier:** if, in either well-posed prescription, the Solar-System values lie outside the
healthy cosmological region, the one-parent completion needs a scale- or frequency-dependent
(pseudodifferential) even second jet, or fails.

## Also checked in this pass (all PASS)

`research/scripts/spot_check_claims.py` independently reproduces:

- BJ-C124 / NG-046: residual `-2HH'' - (5/2)H'^2`;
- BJ-C128: `f_2k = (7A^2/32) cos(2kz)`, plus a nonzero DC part `-A^2k^2/4` requiring global data;
- STATUS §12: radiation quadrature `a^2 = tau^2 + K`, `b^2 = (tau+delta)^2 - K`, `delta` conserved;
- audit §B: exact Schwarzschild pair violates Eq.(14) beyond first order in `M`.
