# Scalar common-Hessian underdetermination and metric-affine repair

**Date:** 2026-09-04

## Executive result

The preceding affine-ADM radiation benchmark found a finite scalar constraint pole and an early wrong-sign reduced kinetic coefficient. The next target was to compute the common quadratic readout contribution `Delta M`, especially its projection on the affine null direction

\[
\boxed{n=(1,-1)^T.}
\]

This note gives two distinct results.

### Result A — reduced/on-shell data do not fix `n^T Delta M n`

A reduced deck fixes the value of the readout and its derivatives tangent to the reduced physical phase space. It does **not** fix the second derivative in directions normal to the constraint surface. If `E[z]=0` denotes the parent residual/constraint equations, then

\[
\boxed{
\widehat J_{\mathcal B}
=\widehat J_0+\mathcal B(E,E)
}
\]

has the same on-shell readout and the same first derivative on shell, but

\[
\boxed{
D^2\widehat J_{\mathcal B}|_{E=0}
=D^2\widehat J_0
+2\mathcal B(DE\,\cdot,DE\,\cdot).
}
\]

Hence the source-visible auxiliary normal-normal Hessian can be changed without changing Layer-I reduced geometry or its physical first jet.

Therefore:

\[
\boxed{
\texttt{REFUTED: the reduced Moller/on-shell deck alone uniquely predicts }n^T\Delta M n.
}
\]

A local/off-shell lift principle is required to fix it.

### Result B — one very simple common Hessian repairs the hard radiation scalar pole and ghost

Consider the one-parameter family of total quadratic **metric-component** common terms

\[
\boxed{
c_{\mu\nu}=\mu\,h_{\mu\alpha}\bar g^{\alpha\beta}h_{\beta\nu}.}
\]

Relevant values are:

- `mu=0`: metric-component affine readout `g_\pm=\bar g\pm h+O(h^3)`;
- `mu=1/2`: exponential midpoint `g_\pm=\bar g\exp(\pm X)`;
- `mu=1`: the quadratic common term enforced by the exact inverse-bivariation/Eq.(14) benchmark in the convention `g_\pm=\bar g\pm h+c+...`.

For the conformal radiation benchmark, the metric-affine choice `mu=0` changes the ADM-affine auxiliary matrix to

\[
\boxed{
M_0=
\begin{pmatrix}
15B-3a^2 & a^2\Lambda\\
a^2\Lambda & \Lambda(a^2-3B)
\end{pmatrix}.
}
\]

With

\[
 x:=a^2/B,
\]

its determinant is

\[
\boxed{
\det M_0
=B^2\Lambda\left[-(\Lambda+3)x^2+24x-45\right].
}
\]

For every open-FLRW subcurvature scalar harmonic

\[
\boxed{\Lambda>1,}
\]

the discriminant is negative,

\[
\boxed{\Delta_{det}=36-180\Lambda<0,}
\]

and the leading coefficient is negative. Therefore

\[
\boxed{\det M_0<0\quad\forall x>0,\ \Lambda>1.}
\]

There is no scalar-constraint pole.

Eliminating lapse and shift gives the exact reduced kinetic coefficient

\[
\boxed{
K_0
=6B\,
\frac{-(\Lambda+3)x^2+12x-9}
{-(\Lambda+3)x^2+24x-45}.
}
\]

The numerator discriminant is

\[
\boxed{\Delta_K=36(1-\Lambda)<0}
\]

for `Lambda>1`, and both numerator and denominator are strictly negative. Hence

\[
\boxed{K_0>0\quad\forall a>0,\ \Lambda>1.}
\]

Thus:

\[
\boxed{
\texttt{PASS: the metric-component affine common Hessian removes both the finite affine-ADM pole and the early scalar ghost on the hard/subcurvature radiation patch.}
}
\]

This is a **reduced scalar benchmark PASS**, not yet a local Diff/HDA parent construction.

By contrast, the exponential (`mu=1/2`) and exact-bivariation quadratic (`mu=1`) members remove the affine pole for hard modes but retain a negative early kinetic coefficient. Thus they fail the same scalar-health test.

---

## 1. Setup and notation

Use the conformal-radiation neutral benchmark from the preceding note:

\[
P(X)=\lambda X^2,
\qquad
B=8\pi G\,a^4\bar p>0,
\]

and one scalar harmonic

\[
-D^2Q=\Lambda Q.
\]

The linear physical scalar metric perturbation in the chosen reduced gauge is represented by

\[
\boxed{h_{00}=-2a^2\alpha,}
\]

\[
\boxed{h_{0i}=a^2D_i\beta,}
\]

\[
\boxed{h_{ij}=0.}
\]

Status: definition of the benchmark linear tangent.

The ADM-affine readout previously tested was

\[
N_\pm=a(1\pm\alpha),
\qquad
N_\pm^i=\pm D^i\beta,
\qquad
q^\pm_{ij}=a^2\gamma_{ij}.
\]

Its auxiliary matrix was

\[
\boxed{
M_{ADM}=
\begin{pmatrix}
12B-3a^2 & a^2\Lambda\\
a^2\Lambda & a^2\Lambda
\end{pmatrix}.
}
\]

Status: prior `PROVED_HERE`.

---

## 2. Why Layer I does not determine the normal-normal second jet

Let the ambient parent field space be `X`, the regular solution/constraint surface be

\[
\Sigma=\{z:E[z]=0\},
\]

and let a reduced deck be specified on `Sigma` modulo gauge.

Take any ambient extension `J_0`.

For any symmetric bilinear operator `Bcal`, define

\[
\boxed{J_{Bcal}[z]=J_0[z]+Bcal(E[z],E[z]).}
\]

On `Sigma`,

\[
E=0,
\]

so

\[
\boxed{J_{Bcal}|_\Sigma=J_0|_\Sigma.}
\]

Status: `PROVED_HERE`.

Differentiate once:

\[
D(Bcal(E,E))[v]
=Bcal(DE[v],E)+Bcal(E,DE[v]),
\]

therefore on `Sigma`

\[
\boxed{DJ_{Bcal}|_\Sigma=DJ_0|_\Sigma.}
\]

Status: `PROVED_HERE`.

Differentiate twice. At `E=0`, all terms containing an undifferentiated `E` vanish, leaving

\[
\boxed{
D^2J_{Bcal}[v,w]
=D^2J_0[v,w]
+Bcal(DE[v],DE[w])
+Bcal(DE[w],DE[v]).
}
\]

For symmetric `Bcal`,

\[
\boxed{
D^2J_{Bcal}|_\Sigma
=D^2J_0|_\Sigma
+2Bcal(DE\,\cdot,DE\,\cdot).
}
\]

Status: `PROVED_HERE`.

Therefore the second jet in directions with

\[
DE[v]\neq0
\]

is not determined by the reduced/on-shell map or its first physical jet.

Status: `PROVED_HERE`.

The lapse/shift auxiliary directions used in the scalar constraint test are precisely off-shell/constraint-normal directions after the reduced physical scalar variables have been isolated.

Status: `PROVED_HERE` for the benchmark reduction.

Hence the scalar quantity

\[
\boxed{n^T\Delta M n}
\]

is not a Layer-I invariant.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This does not say that every `Bcal` admits a local covariant anti-symplectic parent lift. It says only that **reduced geometry alone cannot select among them**.

Status: scope statement.

---

## 3. Quadratic metric-component family

Now test a concrete one-parameter family instead of leaving the ambiguity abstract.

Let the total common second-order metric coefficient be

\[
\boxed{
c^{(\mu)}_{\mu\nu}
=\mu\,h_{\mu\alpha}\bar g^{\alpha\beta}h_{\beta\nu}.}
\]

Status: definition.

For the linear scalar tangent,

\[
(h\bar g^{-1}h)_{00}
=a^2[-4\alpha^2+(D\beta)^2],
\]

\[
(h\bar g^{-1}h)_{0i}
=2a^2\alpha D_i\beta,
\]

\[
(h\bar g^{-1}h)_{ij}
=-a^2D_i\beta D_j\beta.
\]

Status: `PROVED_HERE` by direct multiplication.

---

## 4. Background-stress contraction

For radiation,

\[
\bar T^{00}=\frac{\bar\rho}{a^2},
\qquad
\bar T^{ij}=\frac{\bar p}{a^2}\gamma^{ij},
\qquad
\bar\rho=3\bar p.
\]

The first variation of one matter action under a second-order metric increment `c` is

\[
\boxed{
\delta_cS_m
=\frac12\int\sqrt{-\bar g}\,\bar T^{\mu\nu}c_{\mu\nu}.
}
\]

Status: `KNOWN_THEOREM` / application.

For `c=c^(mu)`, one sector contributes

\[
\boxed{
\delta_cL_m^{(1\ sector)}
=\mu\Pi[-6\alpha^2+(D\beta)^2],
}
\]

where

\[
\Pi=a^4\bar p=M_P^2B.
\]

Thus both sectors contribute

\[
\boxed{
\delta_cL_m^{(2\ sectors)}
=2\mu\Pi[-6\alpha^2+(D\beta)^2].
}
\]

Status: `PROVED_HERE`.

---

## 5. Difference from the ADM-affine metric Hessian

The ADM-affine variables already contain a nonzero quadratic metric-component term because

\[
g_{00}=-N^2+q_{ij}N^iN^j.
\]

For the ADM-affine readout,

\[
\boxed{
c^{ADM}_{00}=a^2[-\alpha^2+(D\beta)^2],}
\]

with

\[
c^{ADM}_{0i}=0,
\qquad
c^{ADM}_{ij}=0.
\]

Status: `PROVED_HERE`.

Its background-stress contraction from both sectors is

\[
\boxed{
\delta_{c^{ADM}}L_m
=3\Pi[-\alpha^2+(D\beta)^2].
}

Status: `PROVED_HERE`.

Therefore replacing the ADM-affine second jet by `c^(mu)` changes the auxiliary matrix by

\[
\boxed{
\Delta M_{11}=B(3-12\mu),
}
\]

\[
\boxed{
\Delta M_{22}=B\Lambda(2\mu-3),
}
\]

\[
\boxed{
\Delta M_{12}=0.
}
\]

Status: `PROVED_HERE`.

At the old affine pole, whose null vector is `n=(1,-1)`, the eigenvalue shift is

\[
\boxed{
n^T\Delta Mn
=B[(3-12\mu)+(2\mu-3)\Lambda].
}
\]

Status: `PROVED_HERE`.

In particular:

\[
\boxed{
\mu=0:\quad n^T\Delta Mn=3B(1-\Lambda),
}
\]

\[
\boxed{
\mu=\frac12:\quad n^T\Delta Mn=-B(2\Lambda+3),
}
\]

\[
\boxed{
\mu=1:\quad n^T\Delta Mn=-B(\Lambda+9).
}
\]

For hard/subcurvature `Lambda>1`, all three remove the exact affine zero eigenvalue, but this alone is not enough: the reduced kinetic sign must also be tested.

Status: `PROVED_HERE`.

---

## 6. General auxiliary matrix for the `mu` family

The total matrix is

\[
\boxed{
M_\mu=
\begin{pmatrix}
(15-12\mu)B-3a^2 & a^2\Lambda\\
a^2\Lambda & \Lambda[a^2+(2\mu-3)B]
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

Set

\[
\boxed{x=a^2/B.}
\]

Then

\[
\boxed{
\det M_\mu=B^2\Lambda D_\mu(x),
}
\]

with

\[
\boxed{
D_\mu(x)
=-(\Lambda+3)x^2
+6(4-3\mu)x
+3(5-4\mu)(2\mu-3).
}
\]

Status: `PROVED_HERE`.

The difference-mode source vector remains

\[
\boxed{
j=
\begin{pmatrix}
-6\sqrt2B q_D'\\
-2\sqrt2B\Lambda q_D
\end{pmatrix},}
\]

because the tested common metric term is purely quadratic in the gravitational auxiliaries and does not change the linear matter-gravity vertex.

Status: `PROVED_HERE`.

---

## 7. General reduced kinetic coefficient

Eliminating `(alpha,beta)` gives

\[
L_{red}=L_0-j^TM_\mu^{-1}j.
\]

The coefficient of `(q_D')^2` is

\[
\boxed{
K_\mu
=6B\frac{N_\mu(x)}{D_\mu(x)},
}
\]

where

\[
\boxed{
N_\mu(x)
=-(\Lambda+3)x^2
+6(2-3\mu)x
+3(2\mu-3)(1-4\mu).
}
\]

Status: `PROVED_HERE`.

As `x->infinity`, both numerator and denominator have the same leading term, hence

\[
\boxed{K_\mu\to6B>0.}
\]

Status: `PROVED_HERE`.

The primitive-radiation sign depends on `mu`.

---

## 8. Metric-component affine readout `mu=0`

For

\[
\boxed{\mu=0,}
\]

the total metric expansion is

\[
\boxed{g_\pm=\bar g\pm h+O(h^3)}
\]

in the chosen reduced scalar chart.

The auxiliary matrix is

\[
\boxed{
M_0=
\begin{pmatrix}
15B-3a^2 & a^2\Lambda\\
a^2\Lambda & \Lambda(a^2-3B)
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

Its determinant polynomial is

\[
\boxed{
D_0(x)=-(\Lambda+3)x^2+24x-45.
}
\]

The discriminant is

\[
\boxed{
\Delta[D_0]
=24^2-4(\Lambda+3)45
=36-180\Lambda.
}
\]

For

\[
\boxed{\Lambda>1,}
\]

\[
\Delta[D_0]<0.
\]

Since the leading coefficient is negative,

\[
\boxed{D_0(x)<0\quad\forall x>0.}
\]

Therefore

\[
\boxed{\det M_0\neq0\quad\forall a>0,\ \Lambda>1.}
\]

Status: `PROVED_HERE`.

No finite scalar constraint pole exists on this hard/subcurvature patch.

---

## 9. Positive reduced kinetic coefficient for `mu=0`

The kinetic numerator is

\[
\boxed{
N_0(x)=-(\Lambda+3)x^2+12x-9.
}
\]

Its discriminant is

\[
\boxed{
\Delta[N_0]
=12^2-4(\Lambda+3)9
=36(1-\Lambda).
}
\]

For

\[
\Lambda>1,
\]

\[
\Delta[N_0]<0.
\]

Again the leading coefficient is negative, hence

\[
\boxed{N_0(x)<0\quad\forall x>0.}
\]

Since `D_0<0`,

\[
\boxed{
K_0
=6B\frac{N_0}{D_0}>0
\quad\forall a>0,\ \Lambda>1.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

At the threshold `Lambda=1`,

\[
N_0=-(2x-3)^2,
\]

so the kinetic coefficient reaches zero at `x=3/2`. The threshold/supercurvature corner is therefore not included in the hard PASS.

Status: `PROVED_HERE`.

---

## 10. Hard gradient limit

The exact reduced Lagrangian for `mu=0` is

\[
\boxed{
\begin{aligned}
L_{D,red}/M_P^2
={}&K_0(q_D')^2
+\frac{48B\Lambda x}{D_0}q_Dq_D'\\
&+B\Lambda\left[-2-\frac{24(5-x)}{D_0}\right]q_D^2.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

For fixed `a>0` and `Lambda->infinity`,

\[
D_0\sim-\Lambda x^2,
\qquad
N_0\sim-\Lambda x^2,
\]

so

\[
\boxed{K_0\to6B,}
\]

and the leading spatial term is

\[
\boxed{-2B\Lambda q_D^2.}
\]

Thus the UV propagation speed is

\[
\boxed{c_s^2=\frac{2}{6}=\frac13,}
\]

as expected for the underlying conformal radiation matter.

Status: `PROVED_HERE`.

Therefore the `mu=0` repair is not hiding a UV gradient ghost.

Finite-`Lambda` spectral/tachyonic stability remains a separate question.

Status: `OPEN`.

---

## 11. Exponential midpoint `mu=1/2`

For

\[
\boxed{\mu=1/2,}
\]

corresponding to

\[
\boxed{g_\pm=\bar g\exp(\pm X)}
\]

at quadratic order,

\[
D_{1/2}
=-(\Lambda+3)x^2+15x-18,
\]

\[
N_{1/2}
=-(\Lambda+3)x^2+3x+6.
\]

Status: `PROVED_HERE`.

For `Lambda>=1`, the determinant polynomial has no positive zero in the hard regime, but

\[
\boxed{N_{1/2}(0)=6>0,\qquad D_{1/2}(0)=-18<0.}
\]

Hence

\[
\boxed{K_{1/2}<0}
\]

for sufficiently small `a`.

Status:

\[
\boxed{\texttt{REFUTED: the exponential common Hessian gives a globally healthy primitive-radiation scalar difference mode in this benchmark.}}
\]

This does not refute the exponential language as a kinematic soldering chart in other sectors.

---

## 12. Exact-bivariation quadratic common `mu=1`

For

\[
\boxed{\mu=1,}
\]

\[
D_1
=-(\Lambda+3)x^2+6x-3,
\]

\[
N_1
=-(\Lambda+3)x^2-6x+9.
\]

Status: `PROVED_HERE`.

At early time,

\[
\boxed{N_1(0)=9>0,\qquad D_1(0)=-3<0,}
\]

therefore

\[
\boxed{K_1<0}
\]

for sufficiently small `a`.

Status:

\[
\boxed{\texttt{REFUTED: the exact-bivariation quadratic common gives a globally healthy primitive-radiation scalar difference mode in this benchmark.}}
\]

This is independent of the earlier 2PM vacuum-constraint no-go against imposing that exact bivariation as a generic full theory.

---

## 13. Interpretation of the metric-affine PASS

The result is not that “the correct Born-Janus readout is `mu=0`”.

The proved statement is narrower:

\[
\boxed{
\text{there exists a very simple reduced scalar second jet with no affine pole and positive hard kinetic coefficient.}
}
\]

Status: `PROVED_HERE`.

Therefore the affine-ADM ghost is not a universal Layer-I no-go.

Status:

\[
\boxed{\texttt{REFUTED: the scalar pole/ghost persists for every regular common quadratic readout.}}
\]

The `mu=0` choice is particularly suggestive because the exact radiation homogeneous spatial metric fold was already affine in

\[
q=a^2:
\qquad
q_\pm=u^2\pm D.
\]

Status: prior `PROVED_HERE`.

Whether that homogeneous affine structure uniquely extends to the inhomogeneous scalar reduced chart is

\[
\boxed{\texttt{CONJECTURE}}.
\]

---

## 14. Why this is not yet Layer II

The metric-component affine rule in one reduced scalar gauge is not by itself a nonlinear Diff-equivariant spacetime readout.

Second-order gauge covariance generally forces common gauge-completion terms.

Status: prior `PROVED_HERE`.

Therefore the `mu=0` PASS establishes a viable **Layer-I reduced scalar chart**, not a local Cartan/Holst/HDA completion.

Status: `PROVED_HERE` as a scope distinction.

A local lift would have to reproduce the healthy reduced Hessian after all gauge/constraint reactions while satisfying the one-parent HDA.

Status: `CONJECTURE / OPEN`.

---

## 15. New frontier

The scalar problem now splits cleanly.

### Layer I question

Can the metric-affine hard scalar chart be extended from pure radiation to the dust+radiation transition without a finite-`Lambda` spectral instability and while matching the exact radiation background fold?

This is now a concrete reduced ODE/transfer-matrix problem.

### Layer II question

Can a Diff-equivariant local lift reproduce the same reduced second jet? Reduced Moller data do not fix the normal-normal Hessian, so an additional lift principle is needed. Candidate principles include residual intertwining strengthened to second normal order, Peierls/BV construction, or a Cartan/Holst moment-map condition.

The immediate next calculation should remain in Layer I and test the finite-`Lambda` spectrum of the `mu=0` radiation scalar operator before attempting another local lift.