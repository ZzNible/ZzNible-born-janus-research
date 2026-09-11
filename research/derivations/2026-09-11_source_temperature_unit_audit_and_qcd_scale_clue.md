# Source temperature-unit audit: `10^12 K` is hadronic/QCD scale, not `10 TeV`

**Date:** 2026-09-11

## Executive result

The 2025 Janus variable-constants source prints a transition temperature of order `10^12 K` and in the same sentence identifies it with `10 TeV`. These are not equivalent units. Using the exact Boltzmann conversion,
\[
k_B=8.617333262\times10^{-5}\;\mathrm{eV/K},
\]
one finds
\[
\boxed{k_B(10^{12}\,\mathrm K)=86.17\;\mathrm{MeV}=0.0862\;\mathrm{GeV}.}
\]
Conversely,
\[
\boxed{10\;\mathrm{TeV}\leftrightarrow1.16\times10^{17}\;\mathrm K.}
\]
The printed pair differs by a factor about `1.16e5` in energy/temperature.

**Status:** printed values `SOURCE_JANUS`; unit conversion `PROVED_HERE`.
## 1. Comparison with a primary lattice-QCD crossover scale

HotQCD reports the zero-density chiral crossover temperature
\[
T_c=(156.5\pm1.5)\;\mathrm{MeV}
\]
(Bazavov et al., arXiv:1812.08235). This corresponds to
\[
\boxed{T_c\simeq1.82\times10^{12}\;\mathrm K.}
\]
Thus the **Kelvin** value printed in the Janus source is within a factor of two of the modern QCD crossover scale, whereas `10 TeV` is about five orders of magnitude higher in temperature.

**Status:** lattice-QCD value `KNOWN_THEOREM`/primary external result; numerical comparison `PROVED_HERE`.

This does not prove that the Janus transition is QCD-driven. But it makes the hadron/Compton language and the `10^12 K` value mutually suggestive, while the `10 TeV` parenthetical conversion is dimensionally false.

**Status:** possible QCD interpretation `CONJECTURE`.