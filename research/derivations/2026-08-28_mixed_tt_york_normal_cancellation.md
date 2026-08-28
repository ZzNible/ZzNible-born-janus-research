# Mixed TT × York scalar/longitudinal normal cancellation at leading order

Date: 2026-08-28

## 1. Purpose

The preceding Route-A passes established that:

- the pure hard-TT `G_{3,pp}` mutual-readout residue is cancelled by the first York-clock/FP term;
- the next pure-TT `omega={K,K}` residue is cancelled by the next term of the same master normal redressing;
- spatial FP/pull-over corrections are vertical Diff/Gauss terms when metric and matter are co-dressed;
- the York scalar/longitudinal variables are elliptically determined functionals on the regular reduced patch.

The next requested falsifier is the first **mixed normal channel** between

\[
K^A=\frac{\delta G_3}{\delta p_A}
\]

and the York scalar/longitudinal reconstruction

\[
Y^a=(\psi,W_i).
\]

This note isolates the leading mixed `K-Y` term. The result is a PASS:

> at the first order where `Y` is sourced linearly by matter and deformed linearly by a hard TT field, the naive mixed `K-Y` scalar residue is exactly the part of the full matter normal flow already contained in the master redressing `-T{K,C_m}`. Its induced FP scalar term cancels the naive residue.

No new canonical pair is required.

This does **not** settle the later order where the York solution itself becomes momentum dependent through gravitational kinetic terms, nor the full nonlinear matter self-brackets.

## 2. York conformal benchmark

Use the standard three-dimensional conformal decomposition

\[
\boxed{
q_{ij}=e^{4\psi}\,\widetilde q_{ij},
\qquad
\widetilde q_{ij}=\delta_{ij}+h^{TT}_{ij}+O(h^2).
}
\]

For a 3-metric conformal transformation,

\[
\boxed{
R[q]
=e^{-4\psi}
\left(
\widetilde R
-8\widetilde\Delta\psi
-8\widetilde q^{ij}\partial_i\psi\partial_j\psi
\right).
}
\]

Status: `KNOWN_THEOREM`.

For a transverse-traceless perturbation,

\[
\partial_i h^{ij}=0,
\qquad
h^i{}_i=0,
\]

the first variation of the scalar Laplacian acting on a scalar is

\[
\boxed{
\delta_h(\Delta\psi)
=-h^{ij}\partial_i\partial_j\psi.
}
\]

Status: `PROVED_HERE` by direct variation of the Laplace-Beltrami operator on the flat TT background.

Since `R^(1)[h_TT]=0`, the mixed curvature term is

\[
\boxed{
R^{(h\psi)}
=+8h^{ij}\partial_i\partial_j\psi.
}
\]

Status: `PROVED_HERE` in this conformal/York convention.

Using the project ADM normalization

\[
\mathcal H_G
=\frac{2\kappa}{\sqrt q}
\left(\pi_{ij}\pi^{ij}-\frac12\pi^2\right)
-\frac{\sqrt q}{2\kappa}R,
\]

the scalar constraint therefore contains

\[
\boxed{
\frac4\kappa
\left(\Delta-h^{ij}\partial_i\partial_j\right)\psi
+\rho_{rel}
+\delta_h\rho_{rel}
+\cdots=0
}
\]

at the first `h × matter` order, where the omitted terms are higher in the displayed counting or belong to other York blocks.

Status: `PROVED_HERE` for the geometric cross term; `delta_h rho_rel` denotes the ordinary chain-rule metric response of the matter density.

## 3. Self-adjointness of the mixed scalar York operator

Define

\[
L_0:=\Delta,
\qquad
\delta_hL:=-h^{ij}\partial_i\partial_j.
\]

For TT `h` with compact support or asymptotically-flat falloff,

\[
\boxed{
(\delta_hL)^\dagger=\delta_hL
}
\]

with respect to the flat `L^2` pairing at this order.

Indeed, after two integrations by parts, all derivatives of `h` drop out because

\[
\partial_i h^{ij}=0,
\qquad
\partial_i\partial_jh^{ij}=0.
\]

Status: `PROVED_HERE`.

Let

\[
G=L_0^{-1}
\]

on the regular nonzero-mode/asymptotically-flat patch. Then

\[
\boxed{
\delta_hG
=-G(\delta_hL)G
=G\,h^{ij}\partial_i\partial_j\,G.
}
\]

Status: `PROVED_HERE` by differentiating `L G=I`.

Because `G` and `delta_hL` are self-adjoint,

\[
\boxed{
(\delta_hG)^\dagger=\delta_hG.
}
\]

Status: `PROVED_HERE`.

Thus the TT deformation of the York scalar Green kernel is reciprocal/symmetric. It is not an antisymmetric new interaction kernel.

## 4. Explicit leading mixed scalar solution

At zero TT field the prior York solve is

\[
\psi_\rho
=-\frac\kappa4G\rho_{rel}.
\]

The first hard-TT deformation is

\[
\boxed{
\psi_{h\rho}
=-\frac\kappa4
\left[
\delta_hG\,\rho_{rel}
+G\,\delta_h\rho_{rel}
\right].
}
\]

Equivalently, the purely geometric part is

\[
\boxed{
\psi_{h\rho}^{geom}
=-\frac\kappa4
G\,h^{ij}\partial_i\partial_jG\rho_{rel}.
}
\]

Status: `PROVED_HERE`.

The second term `G delta_h rho_rel` is the ordinary matter metric response and is variational by construction from the matter Hamiltonian. It does not introduce direct `+/-` matter identification.

Status: `PROVED_HERE` as a chain-rule statement.

## 5. Longitudinal York block has the same structural property

The linear momentum constraint on the maximal/York slice is

\[
\boxed{
\Delta_LW_i
=\frac12j_i^{rel},
\qquad
(\Delta_LW)_i
=\Delta W_i+\frac13\partial_i\partial_jW^j.
}
\]

Status: prior `PROVED_HERE`.

The conformal vector Laplacian is the divergence of the conformal Killing operator and is formally self-adjoint on the regular patch.

Status: `KNOWN_THEOREM`.

Its metric variation under a TT perturbation is therefore also formally self-adjoint to first order when the variation of the natural pairing is included; because the TT perturbation has zero trace, the flat measure is unchanged at the displayed order.

Hence, with `G_L=Delta_L^{-1}`,

\[
\boxed{
\delta_hG_L
=-G_L(\delta_h\Delta_L)G_L
}
\]

is self-adjoint on the regular no-zero-mode/no-conformal-Killing-vector patch.

Status: `PROVED_HERE` under the stated boundary/gauge assumptions.

Thus the scalar and longitudinal York responses share the same reciprocity structure.

## 6. Condensed York map and leading momentum independence

Collect

\[
\boxed{
Y^a=(\psi,W_i).
}
\]

On the first mixed `TT × matter` order just calculated,

\[
Y^a
=Y_0^a[\text{matter}]
+Y_1^a[h^{TT},\text{matter}]
+\cdots.
\]

The displayed scalar-curvature and vector-constraint contributions depend on the hard TT **configuration** `q_TT=h_TT` but not on `p_TT`.

Therefore

\[
\boxed{
D_{p_{TT}}Y^a=0
}
\]

at this first mixed order.

Status: `PROVED_HERE` for the isolated first mixed York block.

Gravitational kinetic terms generate `p_TT` dependence in the York solve at the next gravitational order; that later block remains `OPEN`.

## 7. Mixed Poisson kernel with the common TT readout

Let

\[
K^A=\frac{\delta G_3}{\delta p_A}
\]

be the common hard TT readout. Define

\[
\boxed{
\Xi^{Aa}:=\{K^A,Y^a\}.
}
\]

Using `D_pY=0` at the displayed order,

\[
\boxed{
\Xi^{Aa}
=-K^A{}_{,p_C}\,Y^a{}_{,q^C}.
}
\]

Since

\[
K_{,p}=G_{3,pp}=O(\epsilon),
\qquad
Y_{,q}=O(\mu),
\]

one has

\[
\boxed{
\Xi=O(\epsilon\mu).
}
\]

Status: `PROVED_HERE`.

This is precisely the first mixed `TT × York` kernel that could have produced a two-matter scalar anomaly at `O(epsilon mu_+ mu_-)`.

## 8. Orientation-neutral response bookkeeping

Use the convention-neutral matter scalar

\[
C_m[N]
=H_+[N]+\chi H_-[N],
\qquad
\chi^2=1.
\]

The proper-future convention remains `chi=-1`.

For the **common** TT readout `K`, define its matter response combination

\[
\boxed{
S_A:=\Pi_{+A}+\chi\Pi_{-A}.
}
\]

For an **odd** York readout component `Y`, define

\[
\boxed{
D_a:=\Pi_{+a}-\chi\Pi_{-a}.
}
\]

Status: `PROVED_HERE` by the branch parity of the corresponding metric variation.

The dependence of the full matter scalar on the York solution implies

\[
\frac{\delta C_m}{\delta q^C}
\supset
(Y_{,q^C})^\dagger D.
\]

Hence the exact matter normal flow of `K` contains

\[
\boxed{
\{K^A,C_m[N]\}
\supset
\Xi^{Aa}(N D_a).
}
\]

Status: `PROVED_HERE` by the canonical chain rule.

This is the crucial observation: the mixed `K-Y` kernel is already a term in the **same full matter normal flow** that generated the earlier `G_{3,pp}` and `omega` master corrections.

## 9. Naive mixed scalar residue

At response-linear order in each matter sector, the mixed contribution to the antisymmetrized scalar bracket has the condensed form

\[
\boxed{
\mathcal R_{KY}[N,M]
=
\langle N S,\Xi(MD)\rangle
-
\langle M S,\Xi(ND)\rangle.
}
\]

Status: `PROVED_HERE` by expanding the gravitational Poisson bracket between the common `K` insertion and the odd York `Y` insertion.

This expression includes the cross-sector part when `S` and `D` are expanded into their `+/-` responses. Its exact sign in the proper-future convention is carried by `chi` inside `S,D`; no additional convention-dependent sign is hidden in `Xi`.

## 10. The master normal redressing cancels the mixed residue

The preceding pass established the local normal gauge-unfixing identity

\[
\boxed{
\Delta_TK
=-\int dy\,T(y)\{K,C_m(y)\}.
}
\]

Status: prior `PROVED_HERE` at the displayed deformation orders.

Using Section 8, its mixed York part is

\[
\boxed{
\Delta_TK^A\big|_{KY}
=-\int dy\,T(y)\,\Xi^{Aa}(\cdot,y)D_a(y).
}
\]

The induced scalar correction is

\[
\boxed{
C_{FP}^{KY}[M]
=\langle M S,\Delta_TK|_{KY}\rangle.
}
\]

Status: `PROVED_HERE`.

On the normalized clock patch,

\[
\{C_G[N],T(y)\}=-N(y).
\]

Therefore

\[
\boxed{
\{C_G[N],C_{FP}^{KY}[M]\}
-(N\leftrightarrow M)
=-\mathcal R_{KY}[N,M].
}
\]

Status: `PROVED_HERE` by direct substitution.

Hence

\[
\boxed{
\mathcal R_{KY}
+\mathcal R_{KY,FP}
=0
}
\]

at the first mixed `TT × York × two-matter` order.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

on the regular hard/York patch and under the stated response-linear/order assumptions.

## 11. Interpretation

The cancellation is not a new special miracle. It is the next component of the universal statement

\[
\boxed{
\Delta_TK=-T\{K,C_m^{full}\}.
}
\]

Once `C_m^{full}` is evaluated with the full gauge-slice dependence

\[
C_m^{full}
=C_m[q,K,Y(q,\text{matter}),\text{matter}],
\]

the normal redressing automatically contains:

1. the direct odd TT response giving the old `G_{3,pp}` term;
2. the common-readout self-curvature giving the `omega` term;
3. the York scalar/longitudinal response giving the new `Xi={K,Y}` term.

Status: `PROVED_HERE` through the explicitly displayed orders.

Thus these three residues must not be counted as three independent threats to the scalar constraint.

## 12. Why the source-dependent correction is not an arbitrary new metric coupling

The local gauge-invariant extension of any section functional has the standard form

\[
\mathcal I[f]
=f-\chi^\alpha\{f,\bar C_\alpha\}+\cdots.
\]

Status: `KNOWN_THEOREM`.

For the normal clock, the total lower-order normal generator contains matter. Consequently the differential of the section projection along a total normal flow is source dependent even when the **section readout itself** is matter independent.

Therefore the appearance of source-dependent coefficients in the off-section normal completion is a property of the gauge redressing of a matter-independent reduced readout; it does not by itself imply a fundamental metric map `g[z,psi_+,psi_-]`.

Status: `PROVED_HERE` locally at the deformation order where the lower-order normal generator is already known.

Whether one fully projectable covariant first-order action reproduces this same completion to all orders remains `CONJECTURE`.

## 13. What is still not controlled

The present PASS does not include:

1. the first `p_TT` dependence of the York scalar/longitudinal solution generated by the gravitational kinetic term;
2. the resulting `\{Y,Y\}` physical Poisson curvature at the next gravitational order;
3. generic nonlinear matter self-brackets after eliminating `Y`; self-sector terms should reduce to the matter Diff algebra but this has not been explicitly recomputed here;
4. soft/zero modes and boundary charges;
5. the fully projectable Lorentz-covariant Palatini/Holst action;
6. Route-B geometric-extrinsic-curvature corrections.

No all-order scalar-constraint theorem is claimed.

## 14. Updated strongest falsifier

The first mixed `K-Y` normal anomaly has now joined the previous `G_{pp}` and `omega` terms as a gauge-completion effect.

The next genuinely new hard local target is therefore the order at which the York solution becomes momentum dependent:

\[
\boxed{
D_{p_{TT}}Y\neq0.
}
\]

At that order one must calculate

\[
\boxed{
\Omega_Y^{ab}:=\{Y^a,Y^b\}
}
\]

and the corrected mixed kernel

\[
\Xi^{Aa}
=K_{,q}Y_{,p}-K_{,p}Y_{,q}.
\]

If the full clock/descriptor completion still removes these terms, Route A passes one more deformation order. If a compact-support horizontal component of `Omega_Y` survives outside Diff/Gauss and outside the master normal redressing, that would be a genuinely new scalar-constraint obstruction.

This is now the highest-value local falsifier before switching to Route B.