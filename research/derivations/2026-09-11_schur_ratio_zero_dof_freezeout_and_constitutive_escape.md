# Schur-ratio zero-DOF freezeout and constitutive escape

**Date:** 2026-09-11

## Executive result

A physical transition can be defined without adding a new gravitational field if the already-existing constrained gravity/readout block changes its coupling to the existing matter-sector state. The natural invariant is not `dot c`, `dot h`, or a Weyl compensator, but the generalized Schur ratio controlling the sign of the reduced odd Hessian.

For one reduced odd matter/relational coordinate `y` coupled to one positive constrained coordinate `x`,
\[
H_2=\frac12Kx^2+Lxy+\frac12My^2,
\qquad K>0.
\]
Eliminating `x` gives
\[
\boxed{M_{eff}=M-\frac{L^2}{K}.}
\]
The dimensionless control
\[
\boxed{\Xi:=\frac{L^2}{KM}}
\]
(for `M>0`) gives instability for `Xi>1`, marginality at `Xi=1`, and stability for `Xi<1`.

**Status:** `KNOWN_THEOREM` / Schur complement; application as a primordial selector `CONJECTURE`.## 1. Multi-mode invariant criterion

For a positive constrained block `K>0` and a positive bare physical block `M>0`, define
\[
\mathcal R:=M^{-1/2}L^T K^{-1}L M^{-1/2}.
\]
Then
\[
M_{eff}=M^{1/2}(I-\mathcal R)M^{1/2}.
\]
Hence the reduced odd sector has a negative direction iff
\[
\boxed{\lambda_{max}(\mathcal R)>1.}
\]
It is marginal when the largest eigenvalue reaches one.

Under invertible changes of constrained and physical coordinates, this criterion is unchanged because it is equivalent to the inertia of the Schur complement.

**Status:** `PROVED_HERE` from standard Schur-complement inertia.## 2. Pure generalized gauge cannot move the Schur threshold

If `(K,L,M)` at two points are related only by the invertible tangent representation of an exact gauge symmetry, the inertia of the full quadratic form and of its regular Schur reduction is unchanged. Therefore `lambda_max(R)` cannot cross the physical threshold `1` merely because dimensional representatives rescale along the same gauge orbit.

This is the Schur-complement form of the gauge-orbit freezeout no-go.

**Status:** `PROVED_HERE` under regular exact gauge equivariance.

## 3. Minimal escape: existing matter constitutive state

The blocks `K,L,M` may nevertheless depend on gauge-invariant matter state data already present in the two own-sheet sectors: equation-of-state derivatives, entropy/chemical-potential ratios, anisotropic stresses, or other constitutive invariants. A physical change of those data is transverse to a pure generalized-scale orbit and can move `lambda_max(R)` through unity without adding a new gravitational canonical pair.

At the fundamental level own-sheet matter may remain minimally coupled. The matter dependence of `M_eff` can arise after elimination of the constrained gravity/readout block through `K,L,M`; no primitive direct cross-matter potential is required.

**Status:** algebraic possibility `PROVED_HERE`; realization in Born--Janus `CONJECTURE`.## 4. QCD constitutive data are a plausible transverse control, not a derived Janus mechanism

Standard quantum gauge theory has a trace/dilatation anomaly tied to the renormalization-group beta function (Collins--Duncan--Joglekar, Phys. Rev. D 16, 438 (1977)). Finite-temperature lattice QCD with physical quark masses exhibits a rapid crossover with changing bulk thermodynamic observables rather than an exactly scale-similar radiation fluid (HotQCD, Phys. Rev. D 90, 094503 (2014)).

These are `KNOWN_THEOREM` / established QCD results. They show that a dimensionless constitutive quantity such as a normalized interaction measure can in principle vary physically even when no new gravitational field is introduced.

However, importing such a quantity into Born--Janus does **not** derive the transition. If the generalized-gauge transformation is claimed to map the complete quantum state and all dimensionless QCD observables exactly, then the same gauge-orbit theorem freezes that quantity too. A QCD-based selector works only if the exact generalized-gauge regime is an effective branch whose constitutive law ceases to be exact near the crossover.

**Status:** possible QCD escape `CONJECTURE`; claim that QCD automatically solves Janus freezeout `REFUTED`.