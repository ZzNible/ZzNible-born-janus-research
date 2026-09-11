# Hadron/Compton and thermal-ratio freezeout selector no-go

**Date:** 2026-09-11

## Executive result

The primary 2025 variable-constants source itself suggests a physical transition criterion: the mean separation of hadronic constituents becomes comparable to their Compton length. The later 2025 text also phrases the forward transition in terms of thermal agitation speeds departing from `c`.

However the published generalized-gauge equations make both corresponding **dimensionless ratios constant throughout the exact variable-constants regime**.

This gives a precise selector no-go: those ratios can define a matching surface, but they cannot by themselves evolve through a threshold and dynamically switch the phase while the published scaling laws hold exactly.

**Status:** source criteria `SOURCE_JANUS`; no-go below `PROVED_HERE`.
## 1. Mean hadron spacing has the same scale weight as the Compton length

The source appendix gives
\[
\widehat n\,a^3=\mathrm{const},
\]
interpreted there as preservation of the number of species. Therefore the mean spacing
\[
d_h\sim \widehat n^{-1/3}
\]
obeys
\[
\boxed{d_h\propto a.}
\]
The same source imposes by construction
\[
\boxed{\lambda_C=\widehat h/(\widehat m\widehat c)\propto a.}
\]
Hence
\[
\boxed{\zeta_h:=d_h/\lambda_C=\mathrm{const}}
\]
throughout the exact generalized-gauge branch.

**Status:** `PROVED_HERE` from `SOURCE_JANUS` relations.
If the transition is imposed continuously at `d_h=lambda_C`, then the exact variable-constants solution has
\[
\boxed{\zeta_h\equiv1}
\]
throughout that branch. It does not subsequently move to `<1` or `>1` without leaving at least one published scaling assumption.

This is not a contradiction with using equality as a boundary condition. It is a contradiction with treating `zeta_h` as an autonomous smooth order parameter whose evolution inside the exact branch causes the switch.

## 2. Thermal velocity ratio is also frozen

The source Boltzmann scaling gives
\[
\widehat v\propto \widehat c
\]
and explicitly keeps the Lorentz factor built from `v_hat^2/c_hat^2` invariant. Therefore
\[
\boxed{\zeta_v:=\widehat v/\widehat c=\mathrm{const}}
\]
within the same generalized-gauge regime.

**Status:** `PROVED_HERE` from `SOURCE_JANUS` Boltzmann scaling.