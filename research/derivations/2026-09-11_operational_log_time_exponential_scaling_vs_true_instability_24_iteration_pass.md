# Operational log-time: exponential scaling is not yet a dynamical instability

**Date:** 2026-09-11

## Executive result

The 2025 source derives

\[
\hat t\propto a^{3/2},
\qquad
p_{clock}\propto a^{3/2}\propto\hat t,
\]

and therefore the number of cycles of its elementary clock behaves logarithmically in `hat t`.

This creates an important ambiguity in the phrase "the asymmetry arises exponentially": the generalized-gauge kinematics is already exponential when written in an operational logarithmic clock, even before any instability is present.

Define

\[
\boxed{\nu:=\log(\hat t/\hat t_*)}.
\]
Since `hat t/hat t_*=(a/a_*)^(2/3)`, the published scaling law gives

\[
\boxed{a/a_*=e^{2\nu/3}}.
\]

**Status:** `PROVED_HERE` from `SOURCE_JANUS` scaling exponents.

For the two sheets, define `nu_+` and `nu_-` with matched reference normalization. Then

\[
\boxed{
Q_{rel}=\frac12\log(a_+/a_-)
=\frac34(\nu_+-\nu_-).
}
\]

Thus

\[
\boxed{a_+/a_-=\exp\left[\frac32(\nu_+-\nu_-)\right]}.
\]

**Status:** `PROVED_HERE`.
## 2. Exponential versus power-law is clock dependent

A mode that behaves as a power law in `hat t`,

\[
X\propto \hat t^p,
\]

becomes

\[
X\propto e^{p\nu}
\]

in the logarithmic clock `nu=log(hat t/hat t_*)`.

Therefore the statement "exponential divergence" is not invariant under nonlinear reparametrization of time.

**Status:** `KNOWN_THEOREM` / elementary change of parameter.

The 2025 source itself stresses that the definition of time in the variable-constants era is delicate and introduces an elementary clock whose cycle count diverges logarithmically. Hence a completion must specify the relational/operational clock before assigning physical meaning to an exponential instability.

**Status:** source premise `SOURCE_JANUS`; inference `PROVED_HERE`.
## 3. Correct instability criterion

The physically meaningful local question is not whether some coordinate representation contains an exponential. It is whether the linearized **relational map** between nearby physical solutions amplifies the deck-odd perturbation after gauge/time reparametrization has been fixed.

For the readout coefficient

\[
f_1(\tau)=\partial_DQ_{rel}(0,\tau),
\]

a valid instability claim requires an explicitly chosen physical/relational clock `tau` and a growing fundamental solution of its Jacobi equation.

Equivalently, in a second-order Hamiltonian description one may diagnose a positive real characteristic exponent of the reduced physical linearized flow. Gauge directions and pure reparametrization modes must be removed first.

**Status:** `KNOWN_THEOREM`/standard constrained stability criterion applied here.

Therefore:

\[
\boxed{\texttt{REFUTED: the word "exponential" by itself demonstrates a physical primordial instability.}}
\]

The source claim remains a research target, not yet a demonstrated dynamical result.