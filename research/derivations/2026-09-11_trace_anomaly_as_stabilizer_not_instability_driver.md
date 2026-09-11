# Trace anomaly / nonconformality as a stabilizer, not the primordial instability driver

**Date:** 2026-09-11

## Executive result

The source orientation reverses the most useful role of the trace-selective common second jet. In the variable-constants phase the source describes thermal speeds near `c` and a radiation-dominated regime, so the stress is approximately conformal. Moving forward through the proposed freezeout, masses cease to behave like radiation and the stress becomes nonconformal.

Therefore a conformal common second jet with **positive** coefficient can naturally be negligible during the primordial radiative phase and become stabilizing as `1-3w` grows. It need not generate the primordial instability; it can terminate an instability supplied by a separate relative interaction.

**Status:** source phase orientation `SOURCE_JANUS`; mathematical mechanism below `PROVED_HERE`; QCD identification `CONJECTURE`.
## 1. Minimal reduced sign model

Normalize the positive direct radiative curvature so that the barotropic contribution is
\[
b_m(w)=9w^2+c(1-3w),
\]
with `c>0` the conformal common-second-jet coefficient. Add an independent primordial relative interaction contributing a negative normalized curvature `-kappa`, `kappa>0`. Then
\[
\boxed{b_{tot}(w)=9w^2+c(1-3w)-\kappa.}
\]
At exact radiation,
\[
\boxed{b_{tot}(1/3)=1-\kappa.}
\]
Thus the primordial state is unstable if
\[
\boxed{\kappa>1.}
\]
At the opposite dust-like endpoint,
\[
\boxed{b_{tot}(0)=c-\kappa,}
\]
which is stable if
\[
\boxed{c>\kappa.}
\]
Therefore the open parameter region
\[
\boxed{c>\kappa>1}
\]
guarantees an instability-to-stability crossing as `w` decreases continuously from `1/3` toward `0`.
The crossing solves
\[
9w^2-3cw+(c-\kappa)=0.
\]
Hence
\[
\boxed{w_\pm=\frac{c\pm\sqrt{c^2-4c+4\kappa}}{6}.}
\]
Because `b_tot(0)>0` and `b_tot(1/3)<0` for `c>kappa>1`, at least one root lies in `(0,1/3)` by continuity. The relevant first forward-time crossing from the radiative endpoint is the root encountered as `w` decreases from `1/3`.

**Status:** `PROVED_HERE` in the declared normalized model.

## 2. Why this is structurally attractive

The stabilizing term comes from the ordinary chain-rule contraction of the background stress with a **matter-independent** conformal common readout second jet. It therefore does not require a primitive function `g_\pm(psi_+,psi_-)` and does not, by itself, violate own-sheet matter minimality.

At exact conformality it vanishes because `T^mu_mu=0`; when the matter equation of state becomes nonconformal, it turns on automatically through the existing stress tensor. No new propagating order parameter is needed.

**Status:** `PROVED_HERE` for the variational structure; actual coefficient/sign in Born--Janus `OPEN`.
## 3. QCD-scale interpretation is suggestive but not derived

The audited Janus source places the transition at a printed temperature of order `10^12 K`. Independent lattice QCD gives a chiral crossover near `156.5 MeV`, i.e. `1.82e12 K`. Around such a crossover the trace anomaly `epsilon-3p` is nonzero, so an effective `w=p/rho` departs from `1/3`.

This makes a trace-controlled stabilizing contribution physically plausible as a **boundary-layer mechanism**: an early nearly conformal phase leaves the stabilizer weak, while increasing nonconformality can make the total bordered Hessian cross through zero.

However this is not yet a Janus derivation. The exact source generalized-gauge laws freeze dimensionless ratios on their own orbit; QCD can supply a transverse control only if the generalized-gauge regime is an effective phase whose exact similarity law ceases in the crossover layer.

**Status:** QCD crossover fact `KNOWN_THEOREM`; Born--Janus use `CONJECTURE`.

The decisive next test is coefficient-complete: insert the common second jet into the actual constrained gravity+radiation Hessian and verify that the trace-dependent positive contribution survives the `H''-lambda^a F_a''` reduction with positive physical kinetic norm.