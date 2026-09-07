# Normal-gauge York atlas benchmark and explicit hard-TT FP clock correction

**Date:** 2026-09-07

## Correction audit

A post-commit sign audit found that the first version mixed two opposite conventions for extrinsic curvature: it stated `K_ij=-1/2 L_n q_ij` while simultaneously using the canonical ADM Hamiltonian convention that gives `M_0=-2 Delta`.  The present version is corrected to one internally consistent convention:

\[
\boxed{K_{ij}=+\frac12\mathcal L_n q_{ij}},
\qquad
\boxed{\pi^{ij}=\sqrt q\,(K^{ij}-q^{ij}K)},
\qquad
\boxed{p=-2\sqrt q\,K}.
\]

With this convention the nearby slicing `t=t'+epsilon tau(x)` gives

\[
\boxed{p'=-2\epsilon\Delta\tau+O(\epsilon^2)},
\]

so the normalized York displacement is `tau=T_0[rho]`, not `-T_0[rho]`.  The central mixed and pure-gauge Hamiltonian-constraint cancellations, the `T_1` formula, and the normal-gauge-generated TT projection are unchanged.

Status: `PROVED_HERE` correction by direct canonical/sign audit.

---

## Purpose

The preceding atlas benchmark changed only the **spatial** gauge and showed explicitly that a raw second-order common-TT coefficient is chart dependent.  The next required test is harder: change the **normal/time slicing** itself, because this probes the scalar gauge anchor rather than merely spatial Diff covariance.

This note performs the first explicit normal-gauge overlap calculation on a flat hard-TT patch.  It also computes the first hard-TT correction `T_1` to the normalized York/Faddeev--Popov normal coordinate, which was one of the missing ingredients in the second descriptor coefficient `phi_2`.

The corrected main results are:

1. in the canonical ADM convention used here, the linear York FP operator is
   \[
   \mathcal M_0=-2\Delta,
   \]
   hence
   \[
   T_0=-\frac12\Delta^{-1}p;
   \]
2. on a TT metric perturbation,
   \[
   \mathcal M_1[N]=2h^{ij}\partial_i\partial_jN,
   \qquad
   T_1=\Delta^{-1}(h^{ij}\partial_i\partial_jT_0);
   \]
3. a normal slice deformation `t=t'+epsilon tau(x)` changes the trace momentum by
   \[
   p'=-2\epsilon\Delta\tau+\cdots,
   \]
   so it is an explicit nearby York/trace-momentum atlas transition;
4. at mixed order `h x tau`, the scalar-curvature contribution of `tau dot h` cancels exactly against the mixed extrinsic-curvature term in the Hamiltonian constraint;
5. the pure `tau^2` normal-gauge terms also cancel exactly;
6. the normal gauge transition generically creates a nonzero raw second-order TT coefficient fixed completely by first-order data and the slicing function, without a new homogeneous TT datum.

This is a normal-atlas PASS for the vacuum constraint geometry on the controlled local benchmark.  It is **not** a proof of the Born--Janus parent scalar/HDA closure.

---

## 1. Conventions

Use spacetime signature

\[
(-,+,+,+)
\]

and the canonical ADM convention

\[
\boxed{K_{ij}=+\frac12\mathcal L_n q_{ij}.}
\]

The vacuum ADM Hamiltonian constraint is

\[
\boxed{R[q]+K^2-K_{ij}K^{ij}=0.}
\]

Use

\[
\pi^{ij}=\sqrt q\,(K^{ij}-q^{ij}K),
\]

so

\[
\boxed{p:=q_{ij}\pi^{ij}=-2\sqrt q\,K.}
\]

Status: `KNOWN_THEOREM` / standard ADM formulas in the displayed convention.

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

the contraction of the canonical ADM momentum equation gives

\[
\boxed{
X_Np
=-2\Delta N+\frac12NR+O(\pi^2,Rh,\text{matter})
}
\]

in the normalization used throughout this local benchmark.

Status: `KNOWN_THEOREM` / standard ADM canonical evolution in the displayed convention.

At the flat background `R=0`,

\[
\boxed{\mathcal M_0[N]=\{p,H[N]\}=-2\Delta N.}
\]

Status: `PROVED_HERE` from the displayed ADM evolution equation.

The normalized FP coordinate is

\[
Y^0=\mathcal M^{-1}p,
\]

hence

\[
\boxed{T_0=-\frac12\Delta^{-1}p.}
\]

Status: `PROVED_HERE`; this reproduces the earlier York-clock benchmark.

---

## 3. First hard-TT correction to the FP operator

Perturb

\[
q_{ij}=\delta_{ij}+\epsilon h_{ij},
\qquad
\partial^ih_{ij}=0,
\qquad
h^i{}_i=0,
\]

while staying at the time-symmetric momentum point for the operator linearization.

For a scalar lapse `N`,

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

at first order.  Therefore

\[
\boxed{\mathcal M_1[N]=2h^{ij}\partial_i\partial_jN.}
\]

Status: `PROVED_HERE`.

---

## 4. Explicit `T_1`

The inverse-FP expansion gives

\[
Y_1=-\mathcal M_0^{-1}\mathcal M_1Y_0.
\]

Since

\[
\mathcal M_0^{-1}=-\frac12\Delta^{-1},
\]

we get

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

and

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
h^{ij}\partial_i\partial_jT_0
=-Q\,T_0(\ell)e^{iP\cdot x},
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

On the hard-TT benchmark,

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

The previously formal clock correction is now explicit:

\[
\boxed{
2Nh^{ij}\partial_jT_1
=2Nh^{ij}\partial_j
\Delta^{-1}(h^{ab}\partial_a\partial_bT_0).
}
\]

Status: `PROVED_HERE` on this sub-benchmark.

The source-dressed `ell_2` and fully coupled `f_2` remain open.

---

## 6. A nearby normal-gauge chart

Use a linear TT spacetime representative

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

Change slicing by

\[
\boxed{t=t'+\epsilon\tau(x),}
\]

with spatial coordinates fixed.

Status: construction.

On `t'=0`, direct pullback gives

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

Status: `PROVED_HERE`.

The transformed shift is

\[
N'_i=-\epsilon\partial_i\tau+O(\epsilon^2).
\]

With `K_ij=+1/2 L_n q_ij`,

\[
\boxed{
K'_{ij}
=+\frac\epsilon2\dot h_{ij}
+\epsilon\partial_i\partial_j\tau
+O(\epsilon^2).
}
\]

Status: `PROVED_HERE` by direct ADM decomposition.

---

## 7. Explicit York/trace-momentum atlas transition

Since `dot h` is traceless,

\[
K'=\epsilon\Delta\tau+O(\epsilon^2).
\]

Therefore

\[
\boxed{
p'=-2\epsilon\Delta\tau+O(\epsilon^2).}
\]

Status: `PROVED_HERE`.

For a nearby trace-momentum slice

\[
p'=\epsilon\rho(x),
\]

choose

\[
\boxed{
\tau=-\frac12\Delta^{-1}\rho.
}
\]

But

\[
T_0[\rho]= -\frac12\Delta^{-1}\rho,
\]

so

\[
\boxed{\tau=T_0[\rho].}
\]

Status: `PROVED_HERE`.

Thus the explicit coordinate refoliation agrees with the normalized York FP coordinate in the same canonical sign convention.

---

## 8. Mixed `h x tau` Hamiltonian-constraint cancellation

The mixed second-order metric term is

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

Status: `PROVED_HERE`.

Split

\[
K'_{ij}=K^{TT}_{ij}+K^\tau_{ij},
\]

with

\[
K^{TT}_{ij}=+\frac12\dot h_{ij},
\qquad
K^\tau_{ij}=+\partial_i\partial_j\tau.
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

Hence

\[
\boxed{
R^{(1)}[c_{h\tau}]
+\left(K^2-K_{ij}K^{ij}\right)_{h\tau}
=0.
}
\]

Status: `PROVED_HERE`.

This is an explicit normal-gauge mixed atlas cancellation.  A metric-only second-order residual is incomplete under refoliation; the momentum/extrinsic-curvature transport is essential.

---

## 9. Pure `tau^2` gauge cancellation

The pure slicing-generated quadratic metric term is

\[
\boxed{c_{\tau\tau,ij}=-\partial_i\tau\partial_j\tau.}
\]

Direct differentiation gives

\[
\boxed{
R^{(1)}[c_{\tau\tau}]
=|\partial_i\partial_j\tau|^2-(\Delta\tau)^2.
}
\]

Status: `PROVED_HERE`.

For

\[
K^\tau_{ij}=+\partial_i\partial_j\tau,
\]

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

---

## 10. Normal-gauge-generated common TT coefficient

The mixed normal-gauge metric term

\[
c_{h\tau}=\tau\dot h
\]

is not generally TT with respect to its **total** spatial momentum even when `dot h` is TT with respect to the original hard momentum.

Take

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

The total unit momentum is

\[
n=(\nu,0,v)
\]

with transverse basis

\[
e_1=(v,0,-\nu),
\qquad
e_2=(0,1,0).
\]

Then

\[
c_{h\tau}=F\,\operatorname{diag}(1,-1,0)
\]

and

\[
\boxed{
P_{TT}^{(P)}c_{h\tau}
=\frac{1+v^2}{2}F
\left(e_1\otimes e_1-e_2\otimes e_2\right).
}
\]

Status: `PROVED_HERE` by explicit TT projection.

For `k=ell`, `v^2=1/2`, so

\[
\boxed{\text{TT amplitude}=\frac34F.}
\]

Status: `PROVED_HERE`.

This coefficient is fixed entirely by `dot h` and `tau`; no homogeneous TT solution is added. Therefore

\[
\boxed{
\text{normal-gauge-generated TT coefficient}
\neq
\text{new TT canonical datum}.
}
\]

Status: `PROVED_HERE` on the benchmark.

---

## 11. Full local atlas lesson

The earlier spatial-gauge benchmark showed that a raw second-order TT coefficient changes under nonlinear spatial Diff transport.  The present corrected calculation shows the same under normal/refoliation transport.

Therefore

\[
\boxed{
\texttt{REFUTED: a raw second-order common-TT coefficient is invariant under the full local gauge atlas.}
}
\]

Status: `REFUTED`, with explicit spatial and normal witnesses.

Any physical use of the common TT sector must be phrased through a gauge-invariant observable, reduced phase-space class, curvature quantity or boundary/scattering datum.

---

## 12. Relation to vertical momentum dependence

The normal gauge transition changes `K` and hence the canonical momentum even when the reduced physical spatial readout is configuration-only.  This momentum dependence is generated by the gauge orbit and is precisely the type captured by the FP connection.

This realizes explicitly

\[
D\mathscr E_-=DF_SH+K_-Q,
\]

where the momentum dependence in `K_-Q` is vertical.

Status: `PROVED_HERE` on this benchmark.

Thus the design rule

\[
\boxed{
\text{configuration-only physical slice readout}
+\text{momentum-dependent vertical FP extension}
}
\]

remains internally consistent on the tested normal overlap.

---

## 13. Scope

### Established here

- `M_0=-2 Delta` and `T_0=-1/2 Delta^{-1}p` in one consistent canonical ADM convention;
- `M_1[N]=2h^{ij}partial_i partial_jN` for hard TT `h`;
- explicit `T_1`;
- explicit nearby York/trace-momentum normal transition with `tau=T_0[rho]`;
- exact mixed `h x tau` and pure `tau^2` vacuum scalar-constraint cancellations;
- normal-gauge generation of a forced TT coefficient without an independent TT datum.

Statuses: `PROVED_HERE` in the declared perturbative class.

### Not established

- existence of the Born--Janus parent scalar constraint;
- full normal-normal HDA closure;
- vanishing of the strict gravity--FP residual;
- a fully source-dressed KG normal atlas;
- global zero/boundary-mode control;
- bounded Hamiltonian, classical stability or QFT consistency.

Statuses: `OPEN`.

---

## 14. Revised strict residual requirement

A candidate second-order obstruction cannot be built from `f_2` / spatial metric coefficients alone. It must include the canonical momentum/extrinsic-curvature transport induced by the same normal FP transition.

The meaningful object is therefore a phase-space atlas class

\[
\boxed{
[\mathcal R_2^{strict}]_{atlas}^{phase}
}
\]

rather than a configuration-only metric residual.

Status: `PROVED_HERE` as a methodological consequence of the explicit cancellation.

A compact-support nonzero representative in this phase-space quotient would be a genuine Layer-II no-go.  A residual that disappears after the `K`/momentum transition is a gauge-chart artifact.

---

## 15. Next calculation

The next source-rich benchmark should retain a nonparallel hard-TT mode but add canonical KG data. Then:

1. derive the full matter-dressed York FP operator;
2. compute the induced clock correction and normal transition;
3. include the already explicit own-sheet KG second Taylor coefficient and `phi_2`;
4. evaluate the remaining gravity--FP phase-space residual after quotienting by the normal atlas transition.

Status: `OPEN` / current P0 target.

---

## Claim-status summary

- `KNOWN_THEOREM`: ADM formulas and trace-momentum evolution in the stated canonical convention.
- `PROVED_HERE`: `M_0=-2 Delta`, `T_0=-1/2 Delta^{-1}p`.
- `PROVED_HERE`: `M_1[N]=2h^{ij} partial_i partial_jN` for TT `h`.
- `PROVED_HERE`: `T_1=Delta^{-1}(h^{ij}partial_i partial_jT_0)` and its Fourier symbol `Q/|k zhat+ell|^2`.
- `PROVED_HERE`: `t=t'+epsilon tau(x)` gives `p'=-2epsilon Delta tau+...`, hence `tau=T_0[rho]` for a prescribed trace-momentum displacement `rho`.
- `PROVED_HERE`: exact cancellation of mixed `h x tau` metric-curvature and extrinsic-curvature contributions.
- `PROVED_HERE`: exact cancellation of pure `tau^2` slicing contributions.
- `PROVED_HERE`: normal gauge transport generates a nonzero TT coefficient `[(1+v^2)/2]F`, equal to `3F/4` for `k=ell`, with no new homogeneous TT datum.
- `REFUTED`: raw second-order common-TT coefficient is invariant under the full local gauge atlas.
- `PROVED_HERE`: remaining second-order no-go tests must use the full phase-space atlas, not configuration metric coefficients alone.
- `OPEN`: source-dressed KG normal-atlas residual in the strict Born--Janus class.
