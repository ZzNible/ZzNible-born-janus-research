# Oriented Green reconstruction: common/off-shell and relative/on-shell decomposition

Date: 2026-08-27

## 1. Purpose

The previous pass showed that opposite time orientations convert the ordinary variational retarded/advanced adjoint pair into **retarded propagation on each sheet in its own future**. This note tests the same structure directly on the forced radiative common sector.

The key result is that a retarded/advanced pair splits canonically into:

- a time-symmetric/off-shell particular solution, which reproduces the previously found pseudodifferential `1/D` common graph away from resonance;
- a causal/on-shell homogeneous solution, which is completely source-determined and therefore carries no independent Cauchy pair.

This provides a precise bridge between the earlier invariant-graph analysis and the oriented history-level reconstruction.

## 2. Gauge-fixed linearized gravity benchmark

Around Minkowski, use trace-reversed perturbations in de Donder gauge,

\[
\partial^\mu \bar c_{\mu\nu}=0.
\]

For a conserved effective quadratic source,

\[
\partial^\mu S_{\mu\nu}=0,
\]

the linearized Einstein equation for the forced second-order field is schematically

\[
\boxed{
P\bar c_{\mu\nu}=S_{\mu\nu},
\qquad P\sim \Box
}
\]

up to the conventional overall Einstein factor.

On the physical TT block this reduces to a formally self-adjoint wave operator

\[
\boxed{P_{TT}c^{TT}=S^{TT}.}
\]

Status: `KNOWN_THEOREM` for linearized Einstein gravity in harmonic/TT gauge.

Let `G_R` and `G_A` denote the retarded and advanced Green operators of `P_TT` in the folded plus time orientation.

## 3. Oriented branch pair

Assume the two sheets carry opposite proper-time orientations. After folding them onto the plus-oriented chart, define the forced branch responses

\[
\boxed{
c_+=G_R S,\qquad c_-=G_A S.}
\]

The second expression is retarded in the minus sheet's own future because `t_-=-t_+`.

Status: `PROVED_HERE` under the time-orientation assumptions established in the preceding note.

Define common and relative forced responses

\[
\boxed{
C:=\frac12(c_++c_-),
\qquad
R:=\frac12(c_+-c_-).
}
\]

Then

\[
\boxed{
C=G_S S,
\qquad
R=G_C S,
}
\]

where

\[
G_S:=\frac12(G_R+G_A),
\qquad
G_C:=\frac12(G_R-G_A).
\]

Status: `PROVED_HERE`.

## 4. Particular versus homogeneous equations

Since

\[
PG_R=PG_A=I
\]

on compactly supported sources,

\[
\boxed{PC=S.}
\]

But

\[
P(G_R-G_A)=0,
\]

so

\[
\boxed{PR=0.}
\]

Status: `PROVED_HERE`.

Thus the average is a particular forced solution, while the retarded/advanced difference is an exact homogeneous solution.

Crucially, `R` is **not independent homogeneous data**. Once the source and the Green boundary prescription are fixed,

\[
\boxed{R=G_C S}
\]

is fixed uniquely.

Status: `PROVED_HERE`.

This is a concrete example of the project distinction

\[
\boxed{
\text{homogeneous equation}
\neq
\text{independent homogeneous Cauchy datum}.
}
\]

## 5. Fourier-space decomposition

For a translation-invariant wave operator write its symbol as `D(k)`. The retarded/advanced prescriptions have the distributional form

\[
\widehat G_R(k)=\frac{1}{D(k)+i0\,k^0},
\qquad
\widehat G_A(k)=\frac{1}{D(k)-i0\,k^0}
\]

up to an overall sign convention for `P`.

Therefore

\[
\boxed{
\widehat G_S(k)=\operatorname{PV}\frac{1}{D(k)}
}
\]

and

\[
\boxed{
\widehat G_C(k)
\propto
-i\pi\,\operatorname{sgn}(k^0)\,\delta(D(k))
}
\]

with the proportionality sign allowing the overall convention for `P`.

Status: `KNOWN_THEOREM` / standard distribution identity; the common/relative application is `PROVED_HERE`.

Thus:

- `G_S` is purely off-shell/principal-value;
- `G_C` is supported entirely on the characteristic/on-shell cone.

## 6. Direct match to the previous 2PM invariant graph

The project nonresonant hard-TT graph was

\[
\boxed{
F_2^{TT}=-\frac{S_2^{TT}}{D}
}
\]

for real nonresonant modes (`BJ-C059 — PROVED_HERE`).

Away from `D=0`, the principal-value prescription is just the ordinary inverse:

\[
\operatorname{PV}\frac1D=\frac1D.
\]

Hence, up to the previously fixed sign convention in the wave equation,

\[
\boxed{
C_2^{TT}=G_S S_2^{TT}
}
\]

is exactly the Green-operator completion of the earlier nonresonant pseudodifferential graph.

Status: `PROVED_HERE`.

This means the history-level oriented construction is not a disconnected new ansatz: its time-symmetric common part reduces to the same `1/D` kernel already forced by the Cauchy normal-form calculation.

## 7. Resonant sector

The common principal-value part does not invert the on-shell pole. Instead the causal part

\[
R_2^{TT}=G_C S_2^{TT}
\]

selects the on-shell radiation associated with the source.

For the real three-wave Einstein benchmark, the project already found that the resonant TT source vanishes generically because the TT cross-source carries the factor `1-c^2` and real massless three-wave resonance is collinear (`BJ-C055`, `BJ-C057`). Therefore in that specific hard 2PM three-wave sector,

\[
\boxed{R_2^{TT}|_{\rm real\,3-wave\,res}=0.}
\]

Status: `PROVED_HERE` by combining the Green support decomposition with BJ-C055/BJ-C057.

This is consistent with the earlier reduced choice `hat r_{2,TT}=0` in the nonzero hard sector.

At higher nonlinear order, however, real non-collinear on-shell resonances do exist (e.g. the five-wave sector already used in the stationary-antichrony no-go), so a source-determined `G_C S` term need not vanish.

Status: `PROVED_HERE` as a logical possibility; a nonzero explicit higher-order Born-Janus `R_n` remains `CONJECTURE` until computed.

## 8. Relation to the five-graviton obstruction

The stationary reversing-symmetry no-go required an exact time-local phase-space involution preserving the full hard Einstein dynamics. The oriented Green construction does not impose such a stationary involution. It permits an on-shell relative radiation piece

\[
R=G_C S
\]

whose value depends on the global boundary prescription.

Therefore it is not constrained to keep all higher-order relative radiative coefficients zero.

Status: `PROVED_HERE` as a distinction of assumptions.

This provides a concrete mechanism by which the one-content/two-readout architecture can evade the stationary five-graviton obstruction without introducing an independent second graviton.

Successful all-order construction remains `CONJECTURE`.

## 9. No-independent-DOF count

Suppose `S[h]` is a fixed functional of the single parent gravitational history and no homogeneous solution is added beyond the chosen Green prescription. Then

\[
C[h]=G_S S[h],
\qquad
R[h]=G_C S[h]
\]

are both functionals of the same parent history.

The variations satisfy

\[
\delta C=G_S\,DS[h]\delta h,
\qquad
\delta R=G_C\,DS[h]\delta h.
\]

There is no independent variation `delta C_hom` or `delta R_hom`.

Status: `PROVED_HERE`.

Thus the source-determined homogeneous relative field does not add a canonical TT pair **as a readout reconstruction**.

Whether a local auxiliary-field representation reintroduces such a pair before imposing two-boundary conditions is a separate issue and remains subject to the earlier hyperbolic-auxiliary no-go.

## 10. Gauge issue

The metric Green operators above are gauge-fixed. The physically invariant statement can instead be made on the linearized Weyl tensor: if `c_R-c_A` is a homogeneous metric solution, its linearized Weyl tensor is gauge invariant under compactly supported pure-gauge shifts and represents the radiative difference selected by the causal propagator.

Status: `KNOWN_THEOREM` at linear order for Weyl gauge invariance around conformally flat/Minkowski background.

A fully Diff/Lorentz-equivariant nonlinear Green reconstruction requires a gauge complex or BRST/covariant phase-space treatment and is not proved here.

Status: `CONJECTURE`.

## 11. New structural interpretation

The oriented reconstruction naturally separates the nonlinear radiative correction into

\[
\boxed{
\text{common} = \text{off-shell / principal-value / forced particular part},
}
\]

\[
\boxed{
\text{relative} = \text{on-shell / causal / source-determined homogeneous part}.
}
\]

Status: `PROVED_HERE` for the linear forced Green problem.

This is a sharper interpretation than the earlier binary language "common TT versus homogeneous TT". A homogeneous equation can carry a **forced boundary-selected radiation field** without constituting a new independent graviton.

## 12. Strategic consequence

The accumulated instantaneous-graph no-gos and the current Green decomposition point to a plausible minimal modification of the original canonical target:

- keep **one fundamental gravitational phase space/content**;
- do not require the two physical spacetime readouts to be instantaneous functions on every Cauchy slice;
- reconstruct the nonlinear forced sector by an oriented two-boundary Green prescription;
- retain exact own-metric matter actions;
- interpret the minus advanced kernel in folded time as retarded in minus proper time.

This class is `CONJECTURE` as a full Born-Janus completion, but the mathematical bridge between the nonresonant Cauchy graph and the oriented Green reconstruction is now `PROVED_HERE`.

## 13. Next falsifier

The next calculation should use the **quadratic Einstein TT source explicitly** and test whether the oriented Green pair respects the nonlinear folded parity already derived from the 1+3 equations. In particular, compute for a non-collinear two-wave packet:

\[
C_2^{TT}=G_S S_2^{TT}[h,h],
\qquad
R_2^{TT}=G_C S_2^{TT}[h,h],
\]

and verify:

1. `R_2^{TT}=0` for the real three-wave resonant support predicted by BJ-C055;
2. `C_2^{TT}` has the forced even/common parity required by the 2PM Weyl benchmark;
3. the resulting curvature graph is preserved under the antichronous fold.

Failure of the parity test would kill this oriented Green completion before any QFT step.
