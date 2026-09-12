# Standard ADM DeWitt metric gives a null Hamiltonian-constraint normal

**Date:** 2026-09-12

## Executive result

OQ-061 asks whether an independently fixed field-space supermetric can supply the scalar ambient normal required by the Born selector. The most natural upstream candidate is the standard ADM DeWitt kinetic metric, because it is fixed by the one-Holst/ADM gravitational action and does not depend on the unknown nonlinear readout.

On the flat time-symmetric York benchmark this candidate fails sharply.

For the linear Hamiltonian constraint operator

\[
Lh=\partial_i\partial_jh_{ij}-\Delta h,
\]

the adjoint defined by the standard DeWitt metric is

\[
\boxed{L^{\dagger_{DW}}\alpha=\partial_i\partial_j\alpha.}
\]

But

\[
\boxed{L L^{\dagger_{DW}}\alpha=0.}
\]

Thus the DeWitt gradient of the Hamiltonian constraint is itself tangent to the constraint surface: the constraint normal is null, the tangent hypersurface is degenerate for the DeWitt pairing, and no orthogonal direct-sum normal projector exists from this metric.

Status: `PROVED_HERE`.
## 1. Standard DeWitt bilinear form

At `q_ij=delta_ij`, use the standard ADM DeWitt pairing on symmetric metric tangents,

\[
G_{DW}(u,v)=\int d^3x\,[u_{ij}v_{ij}-uv],
\qquad u=\delta^{ij}u_{ij}.
\]

Status: `KNOWN_THEOREM` / standard ADM kinetic geometry.

The ordinary `L^2` adjoint of `L` is

\[
L^{\dagger_{L^2}}\alpha
=\partial_i\partial_j\alpha-\delta_{ij}\Delta\alpha.
\]

Status: previous `PROVED_HERE`.

The DeWitt adjoint `n=L^{\dagger_{DW}}\alpha` is defined by

\[
G_{DW}(n,h)=\int d^3x\,\alpha Lh
\]

for all compactly supported `h`.
Integrating by parts on the right gives

\[
\int \alpha Lh
=\int d^3x\,
(\partial_i\partial_j\alpha-\delta_{ij}\Delta\alpha)h_{ij}.
\]

Therefore `n` must satisfy

\[
n_{ij}-\delta_{ij}n
=\partial_i\partial_j\alpha-\delta_{ij}\Delta\alpha.
\]

Taking the trace,

\[
-2n=-2\Delta\alpha,
\]

so

\[
n=\Delta\alpha.
\]

Substituting back,

\[
\boxed{n_{ij}=\partial_i\partial_j\alpha.}
\]

Status: `PROVED_HERE`.

## 2. The DeWitt normal is null/tangent

Apply `L`:

\[
\begin{aligned}
L(n)
&=\partial_i\partial_j\partial_i\partial_j\alpha
-\Delta(\Delta\alpha)\\
&=\Delta^2\alpha-\Delta^2\alpha\\
&=0.
\end{aligned}
\]

Hence

\[
\boxed{L L^{\dagger_{DW}}=0.}
\]

Status: `PROVED_HERE`.
The same fact appears as nullity of the normal vector:

\[
G_{DW}(n,n)
=\int \alpha L(n)=0.
\]

So `n` belongs simultaneously to the DeWitt-orthogonal complement of `ker L` and to `ker L` itself.

\[
\boxed{
(\ker L)^{\perp_{DW}}\cap\ker L\neq\{0\}.
}
\]

Therefore the standard orthogonal decomposition required by the normal-graph selector fails already in the scalar Hamiltonian block.

Status: `PROVED_HERE`.

This is not a degeneracy of the full DeWitt metric itself; the DeWitt metric is nondegenerate but indefinite. It is a degeneracy of the **constraint hypersurface tangent** with respect to that metric.

Status: `PROVED_HERE`.

## 3. One-parameter ultralocal supermetric family

To isolate the obstruction, consider

\[
G_c(u,v)=\int d^3x\,[u_{ij}v_{ij}-c\,uv],
\]

with `c != 1/3` so the pointwise supermetric is nondegenerate.

Let `n=L^{\dagger_c}\alpha`. Then

\[
n_{ij}-c\delta_{ij}n
=\partial_i\partial_j\alpha-\delta_{ij}\Delta\alpha.
\]

Taking the trace gives

\[
(1-3c)n=-2\Delta\alpha.
\]
Thus

\[
\boxed{
n_{ij}
=\partial_i\partial_j\alpha
-\frac{1-c}{1-3c}\,\delta_{ij}\Delta\alpha.
}
\]

Applying `L`,

\[
\boxed{
L L^{\dagger_c}\alpha
=\frac{2(1-c)}{1-3c}\,\Delta^2\alpha.
}
\]

Status: `PROVED_HERE`.

Therefore:

- for `c=0`, one recovers the stored `L^2` normal and `LL^dagger=2 Delta^2`;
- for `c=1`, the standard ADM DeWitt value, the vertical Gram operator vanishes identically;
- for generic `c != 1,1/3`, the scalar orthogonal normal exists on the nonzero-mode patch.

Status: `PROVED_HERE`.

This makes the selector issue explicit: the current Moore--Penrose normal graph corresponds to the `c=0` Ebin/`L^2` choice, whereas the action-selected ADM kinetic supermetric is `c=1` and does not define that normal at all.
## 4. Unexpected quotient rescue: the regular `c`-dependence is pure spatial gauge

The previous conclusion concerns a strict ambient orthogonal projector. The physical quotient is subtler.

For a prescribed scalar quadratic constraint source `J`, solve

\[
L n_c=-J
\]

with the `G_c`-normal ansatz. Since

\[
L L^{\dagger_c}
=\frac{2(1-c)}{1-3c}\Delta^2,
\]

for `c != 1,1/3` one has

\[
\alpha_c
=-\frac{1-3c}{2(1-c)}\Delta^{-2}J.
\]

Therefore

\[
\boxed{
n_{c,ij}
=-\frac{1-3c}{2(1-c)}
\partial_i\partial_j\Delta^{-2}J
+\frac12\delta_{ij}\Delta^{-1}J.
}
\]

Status: `PROVED_HERE`.
For two regular parameters `c,c'`, the difference is

\[
n_c-n_{c'}
=-\frac12\left[
\frac{1-3c}{1-c}-\frac{1-3c'}{1-c'}
\right]\partial_i\partial_j\Delta^{-2}J.
\]

But on flat space a scalar spatial diffeomorphism with

\[
\xi_i=\partial_i\chi
\]

changes the metric by

\[
(\mathcal L_\xi\delta)_{ij}=2\partial_i\partial_j\chi.
\]

Hence

\[
\boxed{n_c-n_{c'}\in\operatorname{Im}R_{Diff}}
\]

for every regular `c,c'`.

Status: `PROVED_HERE`.

Therefore the physical quotient class is independent of `c`:

\[
\boxed{
[n_c]_{Diff}
=\left[\frac12\delta_{ij}\Delta^{-1}J\right]_{Diff}.
}
\]

In particular the stored `L^2`/Ebin representative `c=0` lies in the same physical scalar normal class as every non-null ultralocal `G_c` representative.

Status: `PROVED_HERE` on the flat nonzero-mode patch.
## 5. Meaning of the `c=1` DeWitt singularity

At the action-selected value `c=1`, the coefficient of the longitudinal Hessian representative diverges if one approaches through regular `c`, while the quotient class above remains finite. The divergent piece is entirely spatial-gauge.

Thus the strict statement is:

\[
\boxed{
\text{standard DeWitt orthogonality alone does not define a scalar normal representative,}
}
\]

but this does **not** imply that the physical quotient normal class is undefined.

A spatial FP/York gauge return can remove the longitudinal gauge ambiguity and choose a finite representative of the same quotient class. This is exactly the type of hybrid construction already present in the one-parent architecture.

Status: quotient statement `PROVED_HERE`; existence of the full nonlinear curved hybrid representative `OPEN`.

This is a substantial refinement of the raw no-go: the natural DeWitt metric fails as a stand-alone mechanical connection for the scalar Hamiltonian constraint, but its failure is aligned with a gauge direction rather than with a new physical scalar modulus.
## 6. Momentum-constraint companion calculation

The flat time-symmetric momentum constraint operator is

\[
(Mk)_i=\partial^jk_{ij}-\partial_i k.
\]

Its ordinary `L^2` adjoint is

\[
(M^{\dagger_0}v)_{ij}
=-\frac12(\partial_i v_j+\partial_jv_i)
+\delta_{ij}\partial\cdot v.
\]

Status: previous `PROVED_HERE`.

Use on symmetric momentum/extrinsic-curvature tangents the ultralocal family

\[
G_c(k,l)=\int[k_{ij}l_{ij}-c\,kl].
\]

Solving the adjoint equation gives

\[
\boxed{
(M^{\dagger_c}v)_{ij}
=-\frac12(\partial_i v_j+\partial_jv_i)
+\frac{1-c}{1-3c}\delta_{ij}\partial\cdot v.
}
\]

Status: `PROVED_HERE`.
Applying `M`,

\[
\boxed{
M M^{\dagger_c}v
=-\frac12\Delta v
-\frac{3-c}{2(1-3c)}\nabla\operatorname{div}v.
}
\]

Status: `PROVED_HERE`.

In Fourier space the transverse and longitudinal eigenvalues are respectively

\[
\frac{|k|^2}{2},
\qquad
\frac{2(1-c)}{1-3c}|k|^2.
\]

Thus the momentum Gram operator is invertible on nonzero modes for `c != 1,1/3`.

For the inverse-DeWitt momentum value `c=1/2`, the longitudinal eigenvalue is `-2|k|^2`, so this block is nondegenerate.

Status: `PROVED_HERE`.

## 7. Metric-dependence of the solved momentum normal is also gauge

Decompose a momentum-constraint source into transverse and longitudinal parts. The transverse normal is independent of `c`. For a longitudinal source

\[
j_i=\partial_i\varphi,
\]

the `G_c`-normal solution of

\[
M n_c=-j
\]

is

\[
\boxed{
(n_c^{L})_{ij}
=\frac{1-3c}{2(1-c)}
\partial_i\partial_j\Delta^{-1}\varphi
-\frac12\delta_{ij}\varphi.
}
\]

Status: `PROVED_HERE`.
For two regular parameters the difference is proportional to a pure Hessian:

\[
(n_c^{L}-n_{c'}^{L})_{ij}
\propto\partial_i\partial_j\Delta^{-1}\varphi.
\]

On the flat time-symmetric slice, an infinitesimal normal deformation with lapse `N` changes the extrinsic curvature by

\[
\delta_N K_{ij}=-\partial_i\partial_jN
\]

up to the fixed sign convention.

Status: `KNOWN_THEOREM` / flat ADM normal-deformation law.

Hence the `c`-dependence of the solved longitudinal momentum normal is a parent Hamiltonian-gauge direction.

\[
\boxed{
[n_c^{L}]_{HDA}=[n_{c'}^{L}]_{HDA}.
}
\]

Status: `PROVED_HERE` on the flat time-symmetric nonzero-mode patch.

Together with Section 4, the normal solution obtained from any regular ultralocal supermetric in this family has the **same full constraint-quotient class** as the stored `L^2` York normal. The parameter dependence is carried by spatial/normal gauge representatives.

Status: `PROVED_HERE` for the linear flat normal operator.
## 8. Consequence for OQ-061

The action-selected spatial DeWitt metric is therefore neither a clean PASS nor a fatal physical no-go.

- As a stand-alone mechanical metric, it fails because the Hamiltonian-constraint normal is null.
- After quotienting by the existing parent HDA gauge, the regular-supermetric normal solutions all define the same physical class as the stored York/`L^2` normal.
- The singular DeWitt representative differs from that class only through an unbounded gauge representative in the `c -> 1` limit; a full FP/York return is therefore the natural place to choose a finite section.

\[
\boxed{
\texttt{PROVED_HERE: on the flat nonzero-mode benchmark, DeWitt + full gauge quotient is compatible with the existing Dirac normal class.}
}

This is a **partial PASS for compatibility**, not yet a scalar readout selector. It does not determine the quadratic source `J_2` or the residual tangential readout modulus. To become predictive, the isometric/extremality condition must still be evaluated on the complete physical observable embedding with the FP-fixed representative.

Status: `PROVED_HERE` for the flat linear-normal compatibility; nonlinear/source-rich selection `OPEN`.

## Status summary

- `KNOWN_THEOREM`: standard ADM DeWitt kinetic metric and flat ADM normal-deformation law.
- `PROVED_HERE`: `L^{dagger_DW} alpha = Hess(alpha)` and `L L^{dagger_DW}=0` at the flat time-symmetric point.
- `REFUTED`: the standard DeWitt metric alone gives a nondegenerate scalar mechanical normal projector there.
- `PROVED_HERE`: for the ultralocal family `G_c`, every regular solved scalar normal differs from the `L^2` representative only by spatial Diff gauge.
- `PROVED_HERE`: the corresponding momentum-normal dependence differs only by parent normal/Hamiltonian gauge.
- `PROVED_HERE`: modulo the complete constraint gauge, the flat normal class agrees with the current York normal graph.
- `OPEN`: curved/source-rich extension, full FP-fixed isometry condition, and whether it selects the healthy scalar second jet uniquely.
