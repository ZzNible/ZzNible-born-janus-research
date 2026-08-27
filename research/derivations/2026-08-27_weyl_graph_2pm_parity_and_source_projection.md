# Weyl graph at 2PM: nonlinear parity, matter sources, and projection onto published Janus equations

Date: 2026-08-27

## 1. External equations used

For a 1+3 split with timelike congruence `u`, electric/magnetic Weyl tensors `E_ab,H_ab`, expansion `Theta`, shear `sigma_ab`, acceleration `A_a`, vorticity `omega_a`, energy density `mu`, pressure `p`, energy flux `q_a`, and anisotropic stress `pi_ab`, the standard Ricci/Bianchi system contains

\[
\dot\sigma_{\langle ab\rangle}-D_{\langle a}A_{b\rangle}
= -\frac23\Theta\sigma_{ab}+A_{\langle a}A_{b\rangle}
-\sigma_{c\langle a}\sigma_{b\rangle}{}^c
-\omega_{\langle a}\omega_{b\rangle}
-\left(E_{ab}-\frac12\pi_{ab}\right),
\]

and

\[
\left(\dot E_{\langle ab\rangle}+\frac12\dot\pi_{\langle ab\rangle}\right)
-(\operatorname{curl}H)_{ab}
+\frac12 D_{\langle a}q_{b\rangle}
=
-\frac12(\mu+p)\sigma_{ab}
-\Theta\left(E_{ab}+\frac16\pi_{ab}\right)
+3\sigma_{\langle a}{}^c\left(E_{b\rangle c}-\frac16\pi_{b\rangle c}\right)
-A_{\langle a}q_{b\rangle}+\cdots,
\]

\[
\dot H_{\langle ab\rangle}+(\operatorname{curl}E)_{ab}
-\frac12(\operatorname{curl}\pi)_{ab}
=
-\Theta H_{ab}+3\sigma_{\langle a}{}^cH_{b\rangle c}+\cdots.
\]

The omitted terms are the standard acceleration/vorticity/flux terms. For the benchmark below we set `A=omega=0`.

Status: `KNOWN_THEOREM`.

## 2. Setup and folding convention

Work around Minkowski with a geodesic, irrotational normal congruence and use the sheet proper-time folding

\[
t_-=-t_+.
\]

For a quantity with order-`n` coefficient `F_n`, write the folded branch relation as

\[
F_{-,n}(t)=s_{F,n}F_{+,n}(-t).
\]

Then

\[
\partial_tF_{-,n}=-s_{F,n}\,\partial_tF_{+,n}(-t).
\]

At linear radiative order the Cauchy/Weyl graph is

\[
s_{E,1}=-1,\qquad s_{H,1}=+1,\qquad s_{\sigma,1}=+1,
\]

i.e.

\[
E_-^{(1)}=-E_+^{(1)},\qquad H_-^{(1)}=+H_+^{(1)},\qquad \sigma_-^{(1)}=+\sigma_+^{(1)}
\]

after the folded time identification.

Status: `PROVED_HERE` as the linear graph convention already established.

## 3. Naive exact Weyl parity fails at 2PM

For vacuum TT first-order data take `Theta_1=0`. The shear propagation equation gives

\[
\dot\sigma_1+E_1=0,
\]

and at second order

\[
\boxed{
\dot\sigma_2+E_2
=-(\sigma_1^2)^{TF}.
}
\]

Suppose one naively continues the linear parity to second order,

\[
s_{\sigma,2}=+1,\qquad s_{E,2}=-1.
\]

Then the folded minus left-hand side is

\[
-(\dot\sigma_2+E_2)=+(\sigma_1^2)^{TF},
\]

while its nonlinear right-hand side is

\[
-(\sigma_{-,1}^2)^{TF}=-(\sigma_1^2)^{TF}.
\]

The residual is therefore

\[
\boxed{
\mathcal R_{\sigma}^{(2)}=2(\sigma_1^2)^{TF}.
}
\]

This is generically nonzero. For example, a cross-polarized first-order shear with only `sigma_xy=s` gives

\[
(\sigma_1^2)^{TF}
=s^2\,\mathrm{diag}(1/3,1/3,-2/3)\neq0.
\]

Therefore the all-order statement

\[
E_-=-E_+,\qquad H_-=+H_+
\]

with the same linear Cauchy parity is already incompatible with the nonlinear Ricci/shear propagation equation at 2PM.

Status: `REFUTED` for the naive exact all-order Weyl parity.

## 4. Forced common parity fixes the 2PM obstruction

Instead use the parity forced by a common second-order metric correction:

\[
\boxed{
s_{\sigma,2}=-1,\qquad s_{E,2}=+1,\qquad s_{H,2}=-1.
}
\]

Then

\[
\dot\sigma_{-,2}+E_{-,2}
=\dot\sigma_2+E_2
=-(\sigma_1^2)^{TF},
\]

so the shear equation closes exactly at this order.

For vacuum geodesic/irrotational Bianchi propagation,

\[
\dot E_2-\operatorname{curl}H_2
=3(\sigma_1E_1)^{TF}
\]

and

\[
\dot H_2+\operatorname{curl}E_2
=3(\sigma_1H_1)^{TF}
\]

when `Theta_1=0`. Under

\[
E_1\mapsto-E_1,\quad H_1\mapsto+H_1,\quad \sigma_1\mapsto+\sigma_1,
\]

and the second-order parities above, both equations transform consistently.

Thus the nonlinear curvature graph is not an exact fixed sign law; it must acquire the same forced common-even correction already found from the metric 2PM analysis.

Status: `PROVED_HERE` in the vacuum TT 2PM benchmark.

## 5. Linear generic matter test

Linearizing the standard Bianchi propagation equations around Minkowski gives, restoring a conventional gravitational coupling factor schematically as `kappa`,

\[
\dot E_1-\operatorname{curl}H_1
=-\frac\kappa2\left(\dot\pi_1+D_{\langle a}q_{b\rangle,1}\right),
\]

\[
\dot H_1+\operatorname{curl}E_1
=\frac\kappa2\operatorname{curl}\pi_1.
\]

The linear constraints have the schematic form

\[
\operatorname{div}\left(E_1+\frac\kappa2\pi_1\right)
-\frac\kappa3D\mu_1=0,
\]

\[
\operatorname{div}H_1+\frac\kappa2\operatorname{curl}q_1=0.
\]

The folded Weyl graph is preserved for arbitrary linear matter iff the effective branch-source projections transform as

\[
\boxed{
\mu_-=-\mu_+,
\quad p_-=-p_+,
\quad \pi_-=-\pi_+,
\quad q_-=+q_+,
}
\]

with the folded time reversal. Direct substitution verifies both propagation and constraint equations.

Status: `PROVED_HERE` as an algebraic property of the linearized Einstein-Bianchi system.

This statement concerns the **effective source entering a branch Einstein equation**, not the positive physical stress of either matter sector by itself.

## 6. Matter terms at 2PM

In the geodesic/irrotational benchmark, the quadratic source terms in the `E` equation include

\[
-\frac12(\mu_1+p_1)\sigma_1,
\quad
-\Theta_1\left(E_1+\frac16\pi_1\right),
\quad
3\sigma_1\left(E_1-\frac16\pi_1\right),
\]

and the `H` equation contains the corresponding `Theta_1H_1`, `sigma_1H_1` and flux terms.

If the second-order effective source pieces obey the common/alternating parities

\[
\mu_2,p_2,\pi_2:\ +,
\qquad q_2:\ -,
\]

while first-order kinematic and source parities are as above, every term has the parity required by the 2PM `E/H` equations.

Therefore there is no intrinsic 2PM Bianchi obstruction from generic matter **provided** the effective branch sources themselves possess the required parity.

Status: `PROVED_HERE` for parity covariance of the 1+3 equations under the stated assumptions; source realization in Born-Janus remains `CONJECTURE`.

## 7. What the 2025 Janus paper actually supplies

Petit and d'Agostini (HAL-05212126v1, 2025) present the 2024 Janus system schematically as

\[
G[g]=\chi\left(T+\sqrt{\bar g/g}\,K'\right),
\]

\[
G[\bar g]=-\chi\left(\bar T+\sqrt{g/\bar g}\,\bar K'\right),
\]

with distinct interaction tensors `K'` and `bar K'`. The paper does not, in the displayed equations used here, identify the two bracketed effective source tensors as one tensor related by the exact parity needed above.

Status: `SOURCE_JANUS` for the displayed branch equations; `CONJECTURE/OPEN` for the required nonlinear effective-source parity.

## 8. Source-faithful common/relative projection condition

Write a weak-field expansion without factorials,

\[
g_+=\eta+\epsilon h+\epsilon^2(c+r)+O(\epsilon^3),
\]

\[
g_-=\eta-\epsilon h+\epsilon^2(c-r)+O(\epsilon^3),
\]

and write the published-type branch equations abstractly as

\[
G[g_+]=\chi S_+,
\qquad
G[g_-]=-\chi S_-.
\]

Assume the linear Janus block has

\[
S_+^{(1)}=S_-^{(1)}=:S_1,
\]

so

\[
G^{(1)}[h]=\chi S_1.
\]

At second order,

\[
G^{(1)}[c+r]+G^{(2)}[h,h]=\chi S_+^{(2)},
\]

\[
G^{(1)}[c-r]+G^{(2)}[h,h]=-\chi S_-^{(2)}.
\]

Adding and subtracting gives the exact perturbative decomposition

\[
\boxed{
G^{(1)}[c]+G^{(2)}[h,h]
=\frac\chi2\left(S_+^{(2)}-S_-^{(2)}\right),
}
\]

\[
\boxed{
G^{(1)}[r]
=\frac\chi2\left(S_+^{(2)}+S_-^{(2)}\right).
}
\]

Status: `PROVED_HERE`.

Consequently the reduced normal-coordinate choice `r_2=0` is compatible with the published two-branch equations only if

\[
\boxed{
S_+^{(2)}+S_-^{(2)}=0
}
\]

modulo gauge/kernel pieces. The 2025 displayed equations do not establish this cancellation for generic independent matter.

Therefore:

- `r_2=0` remains a useful vacuum/Kerr or gauge-slice normal-coordinate benchmark;
- `r_2=0` is **not established** as a universal matter-coupled, source-faithful completion of the published Janus equations.

Status: `PROVED_HERE` for the necessary condition; universal cancellation remains `CONJECTURE`.

## 9. Structural consequence

The one-parent chain-rule architecture and the two published branch Einstein equations must now be compared explicitly, rather than assumed equivalent. A one-phase-space action varies only along the readout graph and produces one pullback equation

\[
(Dg_+)^\dagger\mathcal E_+
+(Dg_-)^\dagger\mathcal E_-=0.
\]

It implies both branch equations separately only if the second equation is redundant on the Cauchy graph, i.e. if the graph maps the parent dynamics into the second branch dynamics. In vacuum that is precisely the graph-preservation/reversing-equivalence issue already isolated in the project.

Status: `PROVED_HERE` as a variational rank/graph statement; existence of a full Born-Janus graph satisfying it remains `CONJECTURE`.

## 10. Current next target

Before another full scalar-bracket calculation, derive the explicit second-order effective source tensors `S_+^(2),S_-^(2)` from the most source-faithful available Janus action/pull-over formulation and test

\[
S_+^{(2)}+S_-^{(2)}\stackrel{?}{=}0
\]

on a non-collinear two-KG benchmark. This directly decides whether the source-faithful Janus branch admits the minimal `r_2=0` normal graph or forces a genuine relative 2PM correction.
