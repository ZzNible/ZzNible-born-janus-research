# Normal-gauge York atlas benchmark and explicit hard-TT FP clock correction

**Date:** 2026-09-07

## Purpose

The preceding atlas benchmark changed only the **spatial** gauge and showed explicitly that a raw second-order common-TT coefficient is chart dependent.  The next required test is harder: change the **normal/time slicing** itself, because this probes the scalar gauge anchor rather than merely spatial Diff covariance.

This note performs the first explicit normal-gauge overlap calculation on a flat hard-TT patch.  It also computes the first hard-TT correction `T_1` to the normalized York/Faddeev--Popov normal coordinate, which was one of the missing ingredients in the second descriptor coefficient `phi_2`.

The main results are:

1. in the stated ADM convention, the linear York FP operator is `M_0=-2 Delta`, hence `T_0=-1/2 Delta^{-1}p`, consistently with the earlier benchmark;
2. on a TT metric perturbation, the first FP-operator correction is
   \[
   M_1[N]=2h^{ij}\partial_i\partial_jN,
   \]
   so
   \[
   T_1=\Delta^{-1}(h^{ij}\partial_i\partial_jT_0);
   \]
3. a normal slice deformation `t=t'+epsilon tau(x)` changes the trace momentum by `p'=2 epsilon Delta tau+...`, so it is an explicit nearby York/trace-momentum atlas transition;
4. at mixed order `h x tau`, the scalar-curvature contribution of the induced metric correction `tau dot h` cancels **exactly** against the mixed extrinsic-curvature term in the Hamiltonian constraint;
5. the pure `tau^2` normal-gauge terms also cancel exactly in the vacuum Hamiltonian constraint;
6. the normal gauge transition generically creates a nonzero raw second-order TT coefficient, fixed completely by first-order data and the slicing function, without any new homogeneous TT datum.

This is a genuine normal-atlas PASS for the vacuum constraint geometry on the controlled local benchmark.  It is **not** yet a proof of the Born--Janus parent scalar/HDA closure.

---

## 1. Conventions

Use spacetime signature

\[
(-,+,+,+)
\]

and define the extrinsic curvature by

\[
\boxed{K_{ij}=-\frac12\mathcal L_n q_{ij}.}
\]

The vacuum ADM Hamiltonian constraint is

\[
\boxed{\mathcal H=R[q]+K^2-K_{ij}K^{ij}=0.}
\]

For the canonical momentum use

\[
\pi^{ij}=\sqrt q\,(K^{ij}-q^{ij}K),
\]

so its trace is

\[
\boxed{p:=q_{ij}\pi^{ij}=-2\sqrt q\,K.}
\]

Status: `KNOWN_THEOREM` / standard ADM formulas in the displayed sign convention.

The local York/maximal gauge is

\[
\boxed{\chi_Y=p=0.}
\]

We work on nonzero spatial Fourier modes with fixed inverse-Laplacian boundary prescription.

---

## 2. Linear York FP operator

At a flat time-symmetric point

\[
q_{ij}=\delta_{ij},
\qquad
\pi^{ij}=0,
\]

the normal ADM evolution of the trace momentum has the form

\[
\boxed{
X_Np
=-2\Delta N+\frac12NR+O(\pi^2,R\,h,\text{matter})
}
\]

in the normalization used throughout this local benchmark.

Status: `KNOWN_THEOREM` / contraction of the ADM momentum evolution equation, with the overall normalization fixed to the previous York-clock convention.

At the flat background `R=0`, therefore

\[
\boxed{\mathcal M_0[N]=\{p,H[N]\}=-2\Delta N.}
\]

Status: `PROVED_HERE` from the displayed ADM evolution equation.

The normalized FP coordinate is

\[
Y^0=\mathcal M^{-1}p.
\]

Hence at zeroth order

\[
\boxed{T_0=-\frac12\Delta^{-1}p.}
\]

Status: `PROVED_HERE`; this reproduces the earlier D-021 York benchmark.

---

## 3. First hard-TT correction to the FP operator

Perturb the spatial metric by a TT field

\[
q_{ij}=\delta_{ij}+\epsilon h_{ij},
\qquad
\partial^ih_{ij}=0,
\qquad
h^i{}_i=0,
\]

while staying at the time-symmetric momentum point for the operator linearization.

For a scalar lapse `N`, the first metric variation of the Laplacian is

\[
\delta_h(\Delta N)
=-h^{ij}\partial_i\partial_jN
-\delta^{ij}\delta_h\Gamma^k{}_{ij}\partial_kN.
\]

For TT `h`,

\[
\delta^{ij}\delta_h\Gamma^k{}_{ij}
=\partial_i h^{ik}-\frac12\partial^kh=0.
\]

Also

\[
\delta_hR=0,
\qquad
\delta_h\sqrt q=0
\]

at first order.

Therefore the first correction to the York FP operator is

\[
\boxed{\mathcal M_1[N]=2h^{ij}\partial_i\partial_jN.}
\]

Status: `PROVED_HERE`.

---

## 4. Explicit `T_1`

Use the general inverse-FP expansion already derived,

\[
Y_1=-\mathcal M_0^{-1}\mathcal M_1Y_0.
\]

With

\[
\mathcal M_0^{-1}=-\frac12\Delta^{-1}
\]

and the result above,

\[
\boxed{
T_1
=\Delta^{-1}\left(h^{ij}\partial_i\partial_jT_0\right).
}
\]

Status: `PROVED_HERE` on the flat time-symmetric hard-TT York patch.

For

\[
h_{ij}=T_{ij}e^{ikz},
\qquad
T_{zi}=0,
\]

and a scalar/clock Fourier component

\[
T_0(\ell)e^{i\ell\cdot x},
\]

define

\[
Q:=T_{AB}\ell_A\ell_B,
\qquad
P:=k\hat z+\ell.
\]

Then

\[
h^{ij}\partial_i\partial_jT_0=-Q\,T_0(\ell)e^{iP\cdot x},
\]

so

\[
\boxed{
T_1(k,\ell)
=\frac{Q}{|P|^2}T_0(\ell)e^{iP\cdot x}.
}
\]

Status: `PROVED_HERE`.

The correction is spatially pseudodifferential of order zero after the two derivatives are compensated by the inverse Laplacian.

---

## 5. Consequence for the previously derived `phi_2`

On the hard-TT benchmark the second pure-normal descriptor coefficient was

\[
\phi_2(N,0)
=
\left(
\ell_2N+T_0X_N^{(0)}\ell_2,
\;N\left[d_2^{ij}\partial_jT_0+2h^{ij}\partial_jT_1\right]
\right),
\]

with

\[
d_2^{ij}=2\ell_2\delta^{ij}+4h^i{}_kh^{kj}-f_2^{ij}.
\]

Status: previous `PROVED_HERE`.

The `T_1` term is therefore no longer merely formal:

\[
\boxed{
2Nh^{ij}\partial_jT_1
=2Nh^{ij}\partial_j
\Delta^{-1}(h^{ab}\partial_a\partial_bT_0)
}
\]

on this hard-TT York sub-benchmark.

Status: `PROVED_HERE`.

This fills one explicit part of OQ-025.  The source-dressed `ell_2` and the fully coupled `f_2` remain open.

---

## 6. A nearby normal-gauge chart

Now use a linear TT spacetime representative in synchronous TT coordinates,

\[
\boxed{
 ds^2=-dt^2+
 \left[\delta_{ij}+\epsilon h_{ij}(t,x)\right]dx^idx^j
 +O(\epsilon^2),
}
\]

with

\[
\partial^ih_{ij}=0,
\qquad
h^i{}_i=0.
\]

Change the slicing by

\[
\boxed{t=t'+\epsilon\tau(x),}
\]

keeping the spatial coordinates fixed.

This is a pure normal/time gauge transformation near the flat slice.

Status: construction.

On `t'=0`, direct pullback gives the induced spatial metric

\[
\boxed{
q'_{ij}
=\delta_{ij}
+\epsilon h_{ij}(0,x)
+\epsilon^2
\left[
\tau\dot h_{ij}(0,x)
-\partial_i\tau\partial_j\tau
\right]
+O(\epsilon^3).
}
\]

Status: `PROVED_HERE` by direct coordinate pullback.

The transformed shift is

\[
N'_i=-\epsilon\partial_i\tau+O(\epsilon^2),
\]

and the extrinsic curvature is

\[
\boxed{
K'_{ij}
=-\frac\epsilon2\dot h_{ij}
-\epsilon\partial_i\partial_j\tau
+O(\epsilon^2).
}
\]

Status: `PROVED_HERE` in the convention of Section 1.

---

## 7. The slicing change is an explicit York/trace-momentum atlas transition

Because `dot h` is traceless,

\[
K'=-\epsilon\Delta\tau+O(\epsilon^2).
\]

Hence

\[
\boxed{
p'=2\epsilon\Delta\tau+O(\epsilon^2).}
\]

Status: `PROVED_HERE`.

Thus, to move from the maximal slice `p=0` to a nearby prescribed trace-momentum slice

\[
p'=\epsilon\rho(x),
\]

choose

\[
\boxed{
\tau=\frac12\Delta^{-1}\rho.
}
\]

Since the York FP clock applied to the gauge displacement is

\[
T_0[\rho]=-\frac12\Delta^{-1}\rho,
\]

this reads

\[
\boxed{\tau=-T_0[\rho].}
\]

Status: `PROVED_HERE`.

So the coordinate slicing transformation is exactly the expected nearby normal FP transition between two regular trace-momentum charts, modulo the declared nonzero-mode boundary prescription.

---

## 8. Mixed `h x tau` Hamiltonian-constraint cancellation

The mixed second-order metric term generated by the slicing change is

\[
\boxed{c_{h\tau,ij}=\tau\dot h_{ij}.}
\]

Because `dot h` is TT,

\[
\boxed{
R^{(1)}[c_{h\tau}]
=\dot h^{ij}\partial_i\partial_j\tau.
}
\]

Status: `PROVED_HERE` by the linear scalar-curvature operator

\[
R^{(1)}[c]=\partial_i\partial_jc_{ij}-\Delta c.
\]

Split the first extrinsic curvature as

\[
K'_{ij}=K^{TT}_{ij}+K^{\tau}_{ij},
\]

with

\[
K^{TT}_{ij}=-\frac12\dot h_{ij},
\qquad
K^\tau_{ij}=-\partial_i\partial_j\tau.
\]

Since `tr K^TT=0`, the mixed coefficient of

\[
K^2-K_{ij}K^{ij}
\]

is

\[
\boxed{
-2K^{TT}_{ij}K_\tau^{ij}
=-\dot h^{ij}\partial_i\partial_j\tau.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
R^{(1)}[c_{h\tau}]
+\left(K^2-K_{ij}K^{ij}\right)_{h\tau}
=0.
}
\]

Status: `PROVED_HERE`.

This is the first explicit **normal-gauge mixed atlas cancellation** in the project.

It shows directly why a metric-only second-order residual is incomplete under a slicing change: the extrinsic-curvature/momentum part is essential.

---

## 9. Pure `tau^2` gauge cancellation

The pure slicing-generated quadratic spatial metric term is

\[
\boxed{c_{\tau\tau,ij}=-\partial_i\tau\partial_j\tau.}
\]

A direct differentiation gives

\[
\boxed{
R^{(1)}[c_{\tau\tau}]
=|\partial_i\partial_j\tau|^2-(\Delta\tau)^2.
}
\]

Status: `PROVED_HERE`.

For

\[
K^\tau_{ij}=-\partial_i\partial_j\tau,
\]

one has

\[
\boxed{
(K^\tau)^2-K^\tau_{ij}K_\tau^{ij}
=(\Delta\tau)^2-|\partial_i\partial_j\tau|^2.
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
R^{(1)}[c_{\tau\tau}]
+\left(K^2-K_{ij}K^{ij}\right)_{\tau\tau}
=0.
}
\]

Status: `PROVED_HERE`.

This provides an independent nonlinear sanity check of the normal atlas transition.

---

## 10. Normal-gauge-generated common TT coefficient

The mixed normal-gauge metric term

\[
c_{h\tau}=\tau\dot h
\]

is not generally TT with respect to its **total** spatial momentum, even when `dot h` is TT with respect to the original hard momentum.  Its TT projection is therefore chart dependent.

Take the orthogonal Fourier witness

\[
\dot h_{ij}
=B\,\operatorname{diag}(1,-1,0)e^{ikz},
\qquad
\tau=Ae^{i\ell x}.
\]

Define

\[
F:=ABe^{i(\ell x+kz)},
\qquad
K_*^2:=k^2+\ell^2,
\qquad
\nu:=\frac\ell{K_*},
\qquad
v:=\frac{k}{K_*}.
\]

The total unit wavevector is

\[
n=(\nu,0,v),
\]

with transverse orthonormal basis

\[
e_1=(v,0,-\nu),
\qquad
e_2=(0,1,0).
\]

The mixed tensor is

\[
c_{h\tau}=F\,\operatorname{diag}(1,-1,0).
\]

Its TT projection relative to the total momentum is

\[
\boxed{
P_{TT}^{(P)}c_{h\tau}
=\frac{1+v^2}{2}F
\left(e_1\otimes e_1-e_2\otimes e_2\right).
}
\]

Status: `PROVED_HERE` by explicit transverse-traceless projection.

For

\[
k=\ell,
\]

one has `v^2=1/2`, hence the induced TT amplitude is

\[
\boxed{\frac34F.}
\]

Status: `PROVED_HERE`.

This is sizeable, but it is fixed entirely by `dot h` and the slicing function `tau`.  No new homogeneous TT solution was supplied.

Therefore

\[
\boxed{
\text{normal-gauge-generated TT coefficient}
\neq
\text{new TT canonical datum}.
}
\]

Status: `PROVED_HERE` on the benchmark.

---

## 11. Second atlas lesson for the common TT sector

The preceding spatial-gauge benchmark already showed that a raw second-order TT coefficient changes under nonlinear spatial gauge transport.

The present calculation shows the same phenomenon under a **normal/refoliation gauge transition**:

\[
\boxed{
\texttt{REFUTED: a raw second-order common-TT coefficient is invariant under the full local gauge atlas.}
}
\]

Status: `REFUTED`, now with explicit spatial and normal gauge witnesses.

Any future use of a common TT coefficient as a physical Born--Janus datum must therefore be phrased through a gauge-invariant observable, reduced phase-space class, curvature quantity, or boundary/scattering datum.

---

## 12. Relation to vertical momentum dependence

The normal gauge transition changes the extrinsic curvature and hence the canonical momentum even when the reduced physical spatial readout is chosen configuration-only.

The dependence is not an additional physical momentum degree of freedom; it is generated by the normal gauge orbit and is captured by the FP connection.

This provides an explicit spacetime realization of the earlier differential statement

\[
D\mathscr E_-=DF_SH+K_-Q,
\]

for which momentum dependence in the `K_-Q` piece is vertical.

Status: `PROVED_HERE` on this benchmark.

Thus the design rule survives:

\[
\boxed{
\text{configuration-only physical slice readout}
+\text{momentum-dependent vertical FP extension}
}
\]

is internally consistent on the tested normal atlas overlap.

---

## 13. What this PASS does and does not establish

### Established here

- the linear York FP operator and the explicit hard-TT correction `T_1`;
- an explicit nearby normal/trace-momentum gauge transition;
- exact mixed `h x tau` cancellation in the vacuum Hamiltonian constraint;
- exact pure `tau^2` gauge cancellation;
- explicit normal-gauge generation of a forced TT coefficient with no new homogeneous TT datum.

Statuses: `PROVED_HERE` in the declared local perturbative class.

### Not established

This note does **not** prove:

- existence of the Born--Janus parent scalar constraint;
- closure of its normal-normal bracket beyond the already derived descriptor identity;
- vanishing of the strict gravity--FP residual `R_2^strict`;
- a fully source-dressed normal atlas with arbitrary KG stress;
- global treatment of zero/boundary modes;
- Hamiltonian boundedness or QFT consistency.

Statuses: `OPEN`.

---

## 14. Revised strict residual requirement

The normal-atlas calculation sharpens the definition of the remaining residual.

A candidate second-order obstruction cannot be formed from `f_2` / spatial metric coefficients alone.  It must include the canonical momentum/extrinsic-curvature transport induced by the same normal FP transition.

Hence the meaningful strict object is a **phase-space** atlas class

\[
\boxed{
[\mathcal R_2^{strict}]_{atlas}^{phase}
}

rather than a configuration-only metric residual.

Status: `PROVED_HERE` as a methodological consequence of the explicit cancellation.

A compact-support nonzero representative in this phase-space atlas quotient would be a genuine Layer-II no-go.  A residual that disappears after adding the `K`/momentum transition is only a gauge-chart artifact.

---

## 15. Next calculation

The next source-rich benchmark should retain the same nonparallel hard-TT mode but add canonical KG data whose spatial stress has a component independent of `(rho,j)`.  Then:

1. use the **full matter-dressed** York FP operator rather than the vacuum `M_0+M_1` above;
2. compute the induced `T_1`, `ell_2` and normal transition in two nearby gauges;
3. insert the already explicit own-sheet KG `C_2` coefficient and `phi_2`;
4. evaluate the remaining gravity--FP phase-space residual after quotienting by the normal atlas transition.

A surviving stress-polarized compact-support remainder would finally test the strict parent-scalar architecture rather than a frozen gauge representative.

Status: `OPEN` / current P0 target.

---

## Claim-status summary

- `KNOWN_THEOREM`: ADM formulas and the trace-momentum normal evolution used in the stated convention.
- `PROVED_HERE`: `M_0=-2 Delta` and `T_0=-1/2 Delta^{-1}p` on the flat York patch.
- `PROVED_HERE`: `M_1[N]=2h^{ij} partial_i partial_j N` for TT `h`.
- `PROVED_HERE`: `T_1=Delta^{-1}(h^{ij} partial_i partial_jT_0)` and its Fourier symbol `Q/|k zhat+ell|^2`.
- `PROVED_HERE`: `t=t'+epsilon tau(x)` gives `p'=2epsilon Delta tau+...` and therefore realizes a nearby trace-momentum gauge transition.
- `PROVED_HERE`: exact cancellation of the mixed `h x tau` metric-curvature and extrinsic-curvature contributions to the vacuum scalar constraint.
- `PROVED_HERE`: exact cancellation of the pure `tau^2` slicing contributions.
- `PROVED_HERE`: normal gauge transport generates a nonzero TT coefficient `[(1+v^2)/2]F`, equal to `3F/4` for `k=ell`, with no new homogeneous TT datum.
- `REFUTED`: a raw second-order common-TT coefficient is invariant under the full local gauge atlas.
- `PROVED_HERE`: the remaining second-order no-go test must be formulated on the full phase-space atlas, not on configuration metric coefficients alone.
- `OPEN`: source-dressed KG normal-atlas residual in the strict Born--Janus class.
