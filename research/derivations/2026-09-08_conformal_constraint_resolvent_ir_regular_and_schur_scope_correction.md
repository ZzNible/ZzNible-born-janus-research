# Conformal constraint resolvent: IR regularity and scope correction to the gravitational Schur test

**Date:** 2026-09-08

## Purpose

The preceding stability pass proposed the next calculation as a Birman--Schwinger test for a "gravitational scalar/conformal Schur channel".  That wording is too loose and, if read literally, is wrong.

The canonical gravitational conformal scalar is not an ordinary positive physical fluctuation block to be minimized.  In ADM it is removed by the Hamiltonian constraint.  The familiar negative conformal quadratic form is precisely why treating it as a positive `A_s` in

\[
A_{eff}=A_h-B A_s^{-1}B^\dagger
\]

is not legitimate.

This note replaces that proposal by the correct **constraint-manifold Hessian** calculation.  It also proves a useful infrared result: on a smooth localized time-symmetric source background, the mixed TT-to-conformal **constraint resolvent is bounded at zero spatial momentum** in the natural homogeneous Sobolev norm.  The apparent `Delta^{-1}` monopole singularity is killed by the two derivatives with which the background Newtonian/conformal potential enters the TT coupling.

The main consequences are:

1. `REFUTED`: the gravitational conformal variable may be tested as an ordinary positive Schur block in the same way as the physical KG fluctuation.
2. `PROVED_HERE`: the correct reduced Hessian contains a second-fundamental-form term `DH · B_constraint`, not a universal negative Schur term.
3. `PROVED_HERE`: the mixed TT/source conformal constraint response is IR bounded for localized sources with `rho,G in L^(3/2)`.
4. `PROVED_HERE`: at first order in a weak source amplitude, that mixed first derivative of the constraint embedding does not enter the reduced TT Hessian; the leading correction is a direct Hessian term plus the source normal gradient paired with the **vacuum** second fundamental form.

Thus the next stability target is the explicit **relative constrained TT Jacobi form** at source-linear order, not a gravitational Birman--Schwinger operator built from a fictitious positive conformal Hessian.

---

## 1. Conventions

Use the project ADM normalization

\[
C[N]=\int d^3x\,N\bigl(\mathcal C_G+\kappa\mathcal C_m\bigr),
\qquad
\kappa=16\pi G.
\]

On a time-symmetric/maximal slice,

\[
\pi^{ij}=0,
\]

the Hamiltonian constraint is

\[
\boxed{R[q]=\kappa\rho.}
\]

Status: `KNOWN_THEOREM` in the declared convention.

For the local scalar calculation use the conformal-TT parameterization

\[
\boxed{
q_{ij}=e^{2\psi}\widetilde q_{ij},
\qquad
\widetilde q_{ij}=\delta_{ij}+h_{ij}+\cdots,
}
\]

with

\[
\partial^jh_{ij}=0,
\qquad
h^i{}_i=0.
\]

Status: local gauge/parameterization choice.

---

## 2. Exact conformal curvature formula

In three spatial dimensions,

\[
\boxed{
R[e^{2\psi}\widetilde q]
=e^{-2\psi}
\left(
\widetilde R
-4\widetilde\Delta\psi
-2|\widetilde\nabla\psi|^2
\right).
}
\]

Status: `KNOWN_THEOREM` (conformal transformation of scalar curvature in dimension three).

At flat reference metric and first order in the scalar,

\[
\boxed{R^{(1)}[2\psi\delta]=-4\Delta\psi.}
\]

Thus the source-induced scalar response satisfies

\[
\boxed{
L_c\psi:=4(-\Delta)\psi=\kappa\rho.
}
\]

Status: `PROVED_HERE` by linearization of the exact formula.

For a Fourier source `rho_l exp(i l x)`,

\[
\boxed{
\psi_l=\frac{\kappa\rho_l}{4l^2},
}
\]

which matches the previously used scalar-harmonic coefficient `Psi_l`.

Status: `PROVED_HERE` consistency check.

---

## 3. The conformal quadratic form is not a positive physical scalar Hessian

At `widetilde q=delta`, the gravitational potential density is

\[
-\sqrt q\,R
=-e^{\psi}\left[-4\Delta\psi-2|\nabla\psi|^2\right].
\]

Integrating by parts with vanishing boundary contribution gives

\[
\boxed{
\int d^3x\,(-\sqrt q R)
=-2\int d^3x\,e^{\psi}|\nabla\psi|^2.
}
\]

Status: `PROVED_HERE` by direct integration by parts.

Hence at quadratic order about flat space,

\[
\boxed{
Q_{conf}^{(2)}[\psi]
=-2\|\nabla\psi\|_2^2.
}
\]

Status: `PROVED_HERE`.

The conformal scalar is therefore not a positive physical block analogous to a massive KG fluctuation.  In Lorentzian canonical GR it is removed by the Hamiltonian constraint rather than retained as an independent negative-energy mode.

Status: `KNOWN_THEOREM` for the constraint interpretation; the displayed sign is `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: the gravitational conformal variable can be inserted as a positive }A_s
\texttt{ in the ordinary Schur/Birman--Schwinger stability test.}
}
\]

This does not affect the previous Birman--Schwinger result for the **physical KG fluctuation**, whose Hessian `-Delta+m^2` is positive.

---

## 4. Mixed TT--source conformal constraint equation

Let `psi` be the first scalar response to a weak source and let `u[h]` denote the mixed scalar correction linear in both the TT perturbation `h` and the source background.

For TT `h`, the first variation of the scalar Laplacian acting on `psi` is

\[
\boxed{
\delta_h(\Delta\psi)
=-h^{ij}\partial_i\partial_j\psi,
}
\]

because `tr h=0` and `partial_j h^{ij}=0`.

Status: `PROVED_HERE` by direct variation of the Laplace--Beltrami operator.

Using the exact conformal curvature formula, the mixed scalar curvature coefficient is therefore

\[
\boxed{
R_{h\psi}^{(2)}
=4h^{ij}\partial_i\partial_j\psi.
}
\]

Status: `PROVED_HERE`.

For canonical KG matter, at fixed canonical matter data,

\[
\boxed{
\delta_h\rho
=-\frac12h^{ij}G_{ij},
\qquad
G_{ij}:=\partial_i\phi\partial_j\phi.
}
\]

Status: previous/current `PROVED_HERE`.

Collecting the mixed coefficient of `R=kappa rho` gives

\[
\boxed{
4(-\Delta)u[h]
=-h^{ij}\left(
4\partial_i\partial_j\psi
+\frac\kappa2G_{ij}
\right).
}
\]

Status: `PROVED_HERE`.

Define the source tensor

\[
\boxed{
V_{ij}
:=4\partial_i\partial_j\psi+\frac\kappa2G_{ij}.
}
\]

Then

\[
\boxed{
u[h]
=-\frac14(-\Delta)^{-1}(V_{ij}h^{ij}).}
\]

Status: `PROVED_HERE` on the fixed nonzero-mode/boundary prescription.

---

## 5. Fourier cross-check against the previous mixed source calculation

Take

\[
\psi=\Psi_l e^{il\cdot x},
\qquad
h_{ij}=H_{ij}e^{ik\cdot x},
\qquad
P=k+l.
\]

Then

\[
h^{ij}\psi_{ij}
=-\Psi_l Q_l e^{iP\cdot x},
\qquad
Q_l:=H^{ij}l_il_j.
\]

Therefore

\[
\boxed{
u_P
=\frac{\Psi_lQ_l}{P^2}
-\frac{\kappa\mathcal A_l}{8P^2},
}
\]

where

\[
\mathcal A_l:=H^{ij}G_{ij,l}.
\]

Status: `PROVED_HERE`.

For the previous orthogonal witness `k perpendicular l` with `|k|=|l|` and plus polarization, `Q_l=A l^2`, `P^2=2l^2`, hence

\[
\boxed{
u_P=\frac{A\Psi_l}{2}-\frac{\kappa\mathcal A_l}{8P^2}.}
\]

Status: `PROVED_HERE`.

This is exactly the previously derived source-dressed common scalar coefficient `chi_hm` in that witness.  The conformal gauge therefore reproduces the physical constrained response while eliminating the longitudinal-gauge clutter.

---

## 6. The apparent Newtonian `1/k^2` infrared pole is removed from the TT coupling

From the first constraint equation,

\[
\psi=\frac\kappa4(-\Delta)^{-1}\rho.
\]

Therefore

\[
\boxed{
4\partial_i\partial_j\psi
=\kappa\,\mathcal R_i\mathcal R_j\rho,
}
\]

where `R_i R_j` denotes the order-zero double Riesz transform with Fourier symbol

\[
-\frac{k_i k_j}{|k|^2}
\]

up to the fixed sign convention.

Status: `PROVED_HERE` by Fourier transformation.

Thus

\[
\boxed{
V_{ij}
=\kappa\left(
\mathcal R_i\mathcal R_j\rho
+\frac12G_{ij}
\right).
}
\]

Status: `PROVED_HERE`.

This is the key IR cancellation.  Although the background conformal potential itself has the Newtonian symbol

\[
\psi(k)\sim\rho(k)/k^2,
\]

the TT mixing sees **two derivatives** of `psi`, so its source coefficient is order zero in the source momentum.

Status: `PROVED_HERE`.

Consequently the nonzero total-mass/monopole component does not create a `1/k^2` singularity in the local TT--constraint coupling tensor `V_ij`.

Status: `PROVED_HERE` for the bulk coupling; boundary/ADM-charge data remain a separate global sector.

---

## 7. Zero-energy Sobolev bound for the constraint resolvent

Assume

\[
\rho\in L^{3/2}(\mathbb R^3),
\qquad
G_{ij}\in L^{3/2}(\mathbb R^3),
\]

with smooth localized data.

The Riesz transforms are bounded on `L^p` for `1<p<infinity`, hence

\[
\boxed{
\|V\|_{3/2}
\le
\kappa\left(
C_{CZ,3/2}\|\rho\|_{3/2}
+\frac12\|G\|_{3/2}
\right),
}
\]

where `C_CZ,3/2` is the relevant Calderon--Zygmund operator norm.

Status: `KNOWN_THEOREM` for Riesz-transform boundedness plus `PROVED_HERE` for the displayed consequence.

For TT `h in dot H^1`, Sobolev gives

\[
\|h\|_6\le C_S\|\nabla h\|_2,
\]

and Holder gives

\[
\|V:h\|_{6/5}
\le\|V\|_{3/2}\|h\|_6.
\]

Status: `KNOWN_THEOREM` / direct Holder.

Using the Hardy--Littlewood--Sobolev estimate

\[
\langle f,(-\Delta)^{-1}f\rangle
\le C_H\|f\|_{6/5}^2,
\]

we obtain from `u=-(1/4)(-Delta)^-1(V:h)`

\[
\boxed{
\|\nabla u[h]\|_2
\le
\frac{\sqrt{C_H}C_S}{4}
\|V\|_{3/2}\|\nabla h\|_2.
}
\]

Status: `PROVED_HERE`.

Combining the two bounds,

\[
\boxed{
\|\nabla u[h]\|_2
\le
\frac{\kappa\sqrt{C_H}C_S}{4}
\left(
C_{CZ,3/2}\|\rho\|_{3/2}
+\frac12\|G\|_{3/2}
\right)
\|\nabla h\|_2.
}
\]

Status: `PROVED_HERE`.

Therefore the mixed TT-to-conformal **constraint resolver is bounded at zero energy** on the localized source class.

Status: `PROVED_HERE`.

This is the correct analogue of the previous "is `K_BS(0)` finite?" question for the constrained gravitational scalar.

---

## 8. Weak canonical-KG scaling

For a canonical KG background scaled by

\[
\phi_{bg}=\eta\Phi,
\qquad
\pi_{bg}=\eta\Pi,
\]

its stress components satisfy

\[
\rho=O(\eta^2),
\qquad
G_{ij}=O(\eta^2).
\]

Status: `PROVED_HERE` for canonical KG.

Hence

\[
\boxed{
\|\nabla u[h]\|_2
=O(\kappa\eta^2)\|\nabla h\|_2.
}
\]

Status: `PROVED_HERE`.

Thus the source-dressed constraint graph remains perturbatively close to the vacuum TT tangent for sufficiently weak localized KG data, with no thresholdless IR blow-up in this mixed conformal response.

Status: `PROVED_HERE` under the stated function-space assumptions.

---

## 9. Why the ordinary Schur formula is the wrong reduced Hessian here

Let a constraint manifold be defined locally by

\[
F(x,y)=0,
\]

with `F_y` invertible and therefore

\[
y=Y(x).
\]

Let `H(x,y)` be the Hamiltonian functional whose restriction is being tested.

For tangent variations `v,w` in `x`, the Hessian of the restricted functional is

\[
\boxed{
\begin{aligned}
D^2(H\circ\iota)[v,w]
={}&H_{xx}[v,w]
+H_{xy}[v,DY\,w]
+H_{yx}[DY\,v,w]\\
&+H_{yy}[DY\,v,DY\,w]
+H_y[D^2Y(v,w)].
\end{aligned}
}
\]

Status: `PROVED_HERE` by the ordinary second chain rule.

The last term

\[
\boxed{H_y[D^2Y(v,w)]}
\]

is the normal gradient paired with the second fundamental form of the constraint embedding.

Status: `PROVED_HERE` / standard constrained-Hessian geometry.

Only in the special case where `y` is determined by **stationarity of H in y**,

\[
H_y=0,
\qquad
H_{yy}DY+H_{yx}=0,
\]

does this reduce to the ordinary Schur complement

\[
H_{xx}-H_{xy}H_{yy}^{-1}H_{yx}.
\]

Status: `PROVED_HERE` by substitution; the Schur formula itself is `KNOWN_THEOREM`.

The gravitational conformal scalar is instead fixed by the Hamiltonian constraint `F=0`; it is not obtained by minimizing a positive scalar energy block.

Therefore the second-fundamental-form term is essential and its sign is not universally negative.

Status: `PROVED_HERE` as the mathematical scope correction.

---

## 10. Flat-vacuum TT/conformal orthogonality

At the flat vacuum reference point, the linear TT tangent does not source the scalar constraint:

\[
\boxed{DY_0[h_{TT}]=0.}
\]

Status: `PROVED_HERE` because `R^(1)[h_TT]=0`.

The integrated quadratic GR potential also has no TT--conformal cross term.  Indeed the mixed term from the conformal curvature formula is

\[
4\int d^3x\,h^{ij}\partial_i\partial_j\psi,
\]

which vanishes by two integrations by parts using `partial_i h^{ij}=0` and the fixed boundary prescription.

Thus

\[
\boxed{H_{h\psi}^{(0)}=0.}
\]

Status: `PROVED_HERE`.

The momentum Hessian likewise separates TT momentum from the trace/scalar momentum in the standard York decomposition at the flat reference point.

Status: `KNOWN_THEOREM` / standard ADM York orthogonality.

---

## 11. Source-linear reduced TT Hessian theorem

Introduce a weak **source amplitude** `beta` (not the KG field amplitude itself) and write the constrained embedding as

\[
\iota_\beta(h)=(h,Y_\beta(h)).
\]

Assume the reference vacuum satisfies

\[
H_y^{(0)}=0,
\qquad
DY_0[h_{TT}]=0,
\qquad
H_{hy}^{(0)}=0.
\]

Statuses: first is the flat-reference stationarity assumption for the chosen reduced Hamiltonian; second and third are Section 10 `PROVED_HERE`.

Differentiate the general constrained-Hessian formula with respect to `beta` at `beta=0`.  Every term containing the mixed first derivative

\[
\partial_\beta DY_\beta|_0
\]

is multiplied by either `H_hy^(0)` or `DY_0` and therefore vanishes.

The first source correction is

\[
\boxed{
\partial_\beta A_{red}\big|_0
=
\partial_\beta H_{hh}\big|_0
+
\left(\partial_\beta H_y\big|_0\right)
\circ D^2Y_0.
}
\]

Status: `PROVED_HERE` under the displayed reference assumptions.

This is a major simplification.

The source-linear reduced TT Hessian is controlled by:

1. the **direct source-dressed TT Hessian**;
2. the source normal gradient paired with the **vacuum second fundamental form** of the Hamiltonian-constraint manifold.

The mixed TT/source first constraint response `u[h]=partial_beta DY_beta[h]|_0` does **not** enter at source-linear order.

Status: `PROVED_HERE`.

Hence the inverse-Laplacian mixed response whose IR behavior was analyzed in Sections 4--8 can affect the reduced Hessian only at quadratic source order (or through a breakdown of the reference assumptions).

Status: `PROVED_HERE`.

For canonical KG field amplitude `eta`, source amplitude scales as `beta=O(eta^2)`, so this mixed-resolver feedback begins at

\[
\boxed{O(eta^4)}
\]

in the reduced TT Hessian, while the direct source-linear correction is `O(eta^2)`.

Status: `PROVED_HERE` under the weak KG scaling and reference assumptions.

---

## 12. Relation to the previously computed common second fundamental form

The tensor

\[
D^2Y_0[h,h]
\]

is precisely the constrained common second-order scalar/readout correction generated by two TT tangents, modulo the fixed spatial gauge representative.

Status: `PROVED_HERE` as identification of the constraint-manifold second fundamental form used throughout the project.

Thus the source-linear stability correction

\[
(\partial_\beta H_y|_0)\circ D^2Y_0
\]

is not a new arbitrary gravitational scalar interaction.  It is determined by the already-computed common forced geometry.

Status: `PROVED_HERE`.

This ties the stability problem back to the central Born--Janus principle:

\[
\boxed{
\text{common nonlinear corrections are reconstructed/forced, not new canonical data.}
}
\]

Status: `PROVED_HERE` in this local perturbative interpretation.

---

## 13. Revised stability frontier

The previous proposal

\[
\boxed{\|K_{BS,grav}(0)\|\stackrel? <\infty}
\]

must be scope-corrected.

There is no positive physical conformal Hessian whose Birman--Schwinger operator would give the correct gravitational reduction.

Status: `REFUTED` for that literal formulation.

The correct source-linear object is instead the **relative constrained TT Jacobi form**

\[
\boxed{
\Delta A_{BJ}^{(1)}
:=
\left[
\partial_\beta H_{hh}
+(\partial_\beta H_y)\circ D^2Y_0
\right]_{BJ}
-
\left[
\partial_\beta H_{hh}
+(\partial_\beta H_y)\circ D^2Y_0
\right]_{ref}.
}
\]

Status: definition / corrected next observable.

Here `ref` must be a stable ordinary own-sheet GR+matter background calculation with the same physical source and boundary normalization.  This avoids mistaking an ordinary GR background instability for a Born--Janus pathology.

Status: `PROVED_HERE` as comparison logic.

The next falsifier is therefore:

\[
\boxed{
Q_{ref}[h]+\langle h,\Delta A_{BJ}^{(1)}h\rangle
<0
}
\]

for a compact-support TT test function `h`, on a domain where `Q_ref>=0` is established.

Status: `OPEN` / next explicit calculation.

---

## 14. What is now eliminated

Under the localized regularity assumptions,

\[
\boxed{
\texttt{REFUTED: the Newtonian }1/k^2\texttt{ pole of the conformal background automatically makes the mixed TT constraint response IR divergent.}
}
\]

Status: `REFUTED`.

The two derivatives in `V_ij=4 psi_ij+kappa G_ij/2` convert the Newtonian inverse Laplacian into an order-zero Riesz transform.

Likewise,

\[
\boxed{
\texttt{REFUTED: the constrained gravitational scalar can be analyzed by the same positive Schur/Birman--Schwinger argument as the physical KG fluctuation.}
}
\]

Status: `REFUTED`.

Finally, for weak KG sources,

\[
\boxed{
\texttt{REFUTED: the mixed TT/source conformal resolver is the leading }O(eta^2)\texttt{ reduced-Hessian danger channel.}
}
\]

Status: `REFUTED` under the Section 11 reference assumptions; it enters only from `O(eta^4)` in that reduced-Hessian expansion.

---

## 15. Remaining possible failures

After this correction the local stability problem can still fail through:

1. a negative **direct relative constrained TT Jacobi form** `Delta A_BJ^(1)` at source-linear order;
2. the source normal gradient paired with the vacuum second fundamental form producing a sufficiently negative completion-specific contribution;
3. boundary/charge/zero-mode terms not controlled by the bulk Riesz/Sobolev estimate;
4. source backgrounds outside `L^(3/2)` / localized weak-data class;
5. loss of regularity of the constraint inverse on a global/strong-field patch;
6. higher-source or higher-Janus-order terms, including the `O(eta^4)` mixed-resolver feedback;
7. later hyperbolicity/well-posedness or QFT failure.

Status: `PROVED_HERE` as exhaustion relative to the assumptions of this note; actual occurrence is `OPEN`.

---

## 16. Next explicit benchmark

Use a smooth localized time-symmetric KG source, preferably the existing Gaussian family,

\[
\Phi(r)=A e^{-r^2/(2R^2)},
\]

and a compact-support/nonparallel TT packet.

Compute the two terms of

\[
\boxed{
\Delta A_{BJ}^{(1)}
=
\Delta(\partial_\beta H_{hh})
+
\Delta(\partial_\beta H_y\circ D^2Y_0)
}
\]

between the Born--Janus reference-leaf candidate and the ordinary own-sheet reference.

The vacuum `D^2Y_0` is already part of the project's 2PM common constrained geometry, so the real missing ingredient is the **source-normal gradient difference** and its contraction with that known second fundamental form.

Status: `OPEN` / next calculation.

A sign-definite negative compact-support witness on a reference-stable background would be a genuine local stability no-go for the candidate.  A form-small bound `|Delta Q_BJ| <= c eta^2 Q_ref` with `c eta^2<1` would instead give a weak-source stability PASS at source-linear order.

Status: `PROVED_HERE` as falsification/pass logic; the bound itself is `OPEN`.

---

## Claim-status summary

- `KNOWN_THEOREM`: three-dimensional conformal scalar-curvature transformation displayed in Section 2.
- `PROVED_HERE`: on a time-symmetric flat reference slice the scalar constraint operator is `L_c=4(-Delta)` and reproduces `psi_l=kappa rho_l/(4l^2)`.
- `PROVED_HERE`: the integrated ADM conformal quadratic potential is negative, `Q_conf=-2||grad psi||^2` in the displayed convention.
- `REFUTED`: the gravitational conformal variable is an ordinary positive scalar block suitable for the same Schur/Birman--Schwinger reduction as physical KG fluctuations.
- `PROVED_HERE`: the mixed conformal constraint response is `u[h]=-(1/4)(-Delta)^-1(V_ij h^ij)` with `V_ij=4 psi_ij+kappa G_ij/2`.
- `PROVED_HERE`: in Fourier this reproduces the previously derived orthogonal source-rich common scalar coefficient.
- `PROVED_HERE`: `4 psi_ij=kappa R_i R_j rho`; the Newtonian `1/k^2` pole is removed from the TT coupling by two derivatives.
- `PROVED_HERE`: for localized `rho,G in L^(3/2)`, the mixed TT-to-conformal constraint resolver is bounded from TT `dot H^1` to scalar `dot H^1` at zero energy.
- `PROVED_HERE`: for weak canonical KG, the resolver norm is `O(kappa eta^2)`.
- `PROVED_HERE`: the correct Hessian on a constraint manifold contains the normal-gradient/second-fundamental-form term `H_y D^2Y`; ordinary negative Schur form is a special stationarity case, not the gravitational constraint case.
- `PROVED_HERE`: flat vacuum TT and conformal scalar are orthogonal at first constraint and quadratic-Hamiltonian order.
- `PROVED_HERE`: under the displayed reference assumptions, the source-linear reduced TT Hessian is `partial_beta H_hh + (partial_beta H_y) D^2Y_0`; the mixed first constraint response does not enter at that order.
- `REFUTED`: the mixed TT/source conformal resolver is the leading `O(eta^2)` reduced-Hessian danger channel for weak KG; under the stated assumptions its feedback begins at `O(eta^4)`.
- `OPEN`: explicit relative source-linear constrained TT Jacobi form `Delta A_BJ^(1)`, boundary/charge modes, strong/nonlocalized sources, higher source order, global well-posedness and QFT.
