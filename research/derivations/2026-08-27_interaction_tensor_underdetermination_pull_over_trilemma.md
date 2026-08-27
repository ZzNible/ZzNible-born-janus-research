# Interaction-tensor underdetermination and pull-over trilemma

Date: 2026-08-27

## 1. Source-faithful 2024 starting point

Petit, Margnat and Zejli, EPJC 84 (2024) 1226, write the two-layer action

\[
A=\int \left(\frac{R}{2\chi}+S+\mathcal S\right)\sqrt{|g|}\,d^4x
+\int \left(\frac{\kappa\bar R}{2\bar\chi}+\bar S+\bar{\mathcal S}\right)\sqrt{|\bar g|}\,d^4x,
\]

with `S,bar S` producing own-sector matter tensors and `mathcal S,bar mathcal S` producing interaction tensors. For `kappa=-1` the branch equations are

\[
G[g]=\chi\left(T+J\mathcal T\right),
\qquad
G[\bar g]=-\bar\chi\left(\bar T+J^{-1}\bar{\mathcal T}\right),
\]

\[
J:=\sqrt{|\bar g|/|g|}.
\]

They impose

\[
\nabla^\mu(J\mathcal T_{\mu\nu})=0,
\qquad
\bar\nabla^\mu(J^{-1}\bar{\mathcal T}_{\mu\nu})=0.
\]

The paper later states that the exact interaction tensor need not be supplied and that its form would be imposed by the Bianchi/zero-divergence condition.

Status: `SOURCE_JANUS`.

## 2. Bianchi alone does not determine the interaction tensor

Let `mathcal T` be one solution of

\[
\nabla^\mu(J\mathcal T_{\mu\nu})=0.
\]

Let `X_{mu nu}` be any symmetric transverse tensor,

\[
\nabla^\mu X_{\mu\nu}=0.
\]

Then

\[
\boxed{\mathcal T'_{\mu\nu}=\mathcal T_{\mu\nu}+J^{-1}X_{\mu\nu}}
\]

satisfies the same Bianchi condition exactly.

The kernel is infinite-dimensional. On a flat patch with constant `J`, choose

\[
X_{0\mu}=0,
\qquad
X_{ij}=e_{ij}f(k\cdot x),
\qquad
k^ie_{ij}=0,
\]

with arbitrary profile `f` and constant symmetric transverse polarization `e_ij`; then `partial^mu X_{mu nu}=0`.

Therefore a zero-divergence condition supplies four differential equations for a symmetric tensor with ten components and cannot generically determine the tensor uniquely without additional symmetry, constitutive, boundary or variational information.

Status: `PROVED_HERE`.

The generic statement that Bianchi alone precisely fixes the full interaction tensor is therefore `REFUTED`. Under special symmetry ansaetze it may determine the reduced unknowns.

## 3. Perturbative determinant ratio

Use

\[
g_+=\eta+\epsilon h+\epsilon^2(c+r)+O(\epsilon^3),
\]

\[
g_-=\eta-\epsilon h+\epsilon^2(c-r)+O(\epsilon^3).
\]

Define

\[
H=\eta^{-1}h,
\qquad R=\eta^{-1}r,
\qquad a=\operatorname{tr}H,
\qquad b=\operatorname{tr}R.
\]

Using `log det(I+X)=tr X-1/2 tr X^2+...`,

\[
\boxed{\log J=-\epsilon a-\epsilon^2b+O(\epsilon^3)},
\]

so

\[
\boxed{J=1-\epsilon a+\epsilon^2\left(\frac12a^2-b\right)+O(\epsilon^3)},
\]

\[
\boxed{J^{-1}=1+\epsilon a+\epsilon^2\left(\frac12a^2+b\right)+O(\epsilon^3)}.
\]

The common correction `c` and the quadratic `tr H^2` cancel from the logarithmic determinant ratio.

Status: `PROVED_HERE`.

For first-order TT `h`, `a=0`. If the reduced normal-coordinate choice is `r=0`, then

\[
\boxed{J=1+O(\epsilon^3)}.
\]

Thus determinant factors cannot by themselves enforce the nontrivial second-order source relation in the TT benchmark.

Status: `PROVED_HERE`.

## 4. Correct weighted common/relative projection

Write source expansions

\[
\mathscr S_+=T+J\mathcal T,
\qquad
\mathscr S_-=\bar T+J^{-1}\bar{\mathcal T}.
\]

The source-faithful branch equations are

\[
G[g_+]=\chi\mathscr S_+,
\qquad
G[g_-]=-\bar\chi\mathscr S_-.
\]

At first order the odd metric block requires

\[
\boxed{\chi\mathscr S_+^{(1)}=\bar\chi\mathscr S_-^{(1)}=G^{(1)}[h]}.
\]

At second order,

\[
G^{(1)}[c+r]+G^{(2)}[h,h]=\chi\mathscr S_+^{(2)},
\]

\[
G^{(1)}[c-r]+G^{(2)}[h,h]=-\bar\chi\mathscr S_-^{(2)}.
\]

Hence

\[
\boxed{
G^{(1)}[c]+G^{(2)}[h,h]
=\frac12\left(\chi\mathscr S_+^{(2)}-\bar\chi\mathscr S_-^{(2)}\right)
},
\]

\[
\boxed{
G^{(1)}[r]
=\frac12\left(\chi\mathscr S_+^{(2)}+\bar\chi\mathscr S_-^{(2)}\right)
}.
\]

Status: `PROVED_HERE`.

Therefore the reduced choice `r_2=0` requires

\[
\boxed{
\chi\mathscr S_+^{(2)}+\bar\chi\mathscr S_-^{(2)}=0
}
\]

modulo gauge/kernel pieces. This weighted form supersedes the earlier equal-`chi` simplification.

Status: `PROVED_HERE`.

## 5. Expansion of the published-type source

Let

\[
T=T_0+\epsilon T_1+\epsilon^2T_2+\cdots,
\qquad
\mathcal T=\mathcal T_0+\epsilon\mathcal T_1+\epsilon^2\mathcal T_2+\cdots,
\]

and similarly for the barred sector. Then

\[
\mathscr S_+^{(1)}=T_1+\mathcal T_1-a\mathcal T_0,
\]

\[
\boxed{
\mathscr S_+^{(2)}
=T_2+\mathcal T_2-a\mathcal T_1+
\left(\frac12a^2-b\right)\mathcal T_0
},
\]

\[
\mathscr S_-^{(1)}=\bar T_1+\bar{\mathcal T}_1+a\bar{\mathcal T}_0,
\]

\[
\boxed{
\mathscr S_-^{(2)}
=\bar T_2+\bar{\mathcal T}_2+a\bar{\mathcal T}_1+
\left(\frac12a^2+b\right)\bar{\mathcal T}_0
}.
\]

Status: `PROVED_HERE`.

In the TT + `r=0` benchmark, all determinant corrections through second order vanish. The required weighted cancellation is therefore a statement about the unknown second-order matter/interaction Hessians themselves. The 2024/2025 published equations do not specify enough information to calculate it uniquely.

Status: `PROVED_HERE` as a source-audit/perturbative consequence.

Moreover one may add an order-`epsilon^2` transverse `X` to an interaction tensor without violating Bianchi, directly shifting the right-hand side of the `r_2` equation. Thus `r_2` is not fixed by the published Bianchi condition alone.

Status: `PROVED_HERE`.

## 6. Candidate constitutive completion: variational current pull-over

A natural completion candidate is to specify `mathcal S` rather than postulate `mathcal T`.

Let `N_-` be a closed particle-current 3-form on the minus sheet and let `Phi:M_+ -> M_-` be a pull-over map. Define

\[
N_\times=\Phi^*N_-,
\]

and for an isentropic barotropic fluid

\[
\boxed{
S_{\times,+}[g_+,\Phi,N_-]
=-\lambda_-\int_{M_+}\rho_-(n[g_+,N_\times])\,\epsilon_{g_+}.
}
\]

The metric variation is the standard perfect-fluid stress built from the pulled current.

Status: `KNOWN_THEOREM` for the perfect-fluid variational mechanism; application as a Janus interaction Lagrangian is `CONJECTURE`.

For variations of the map generated by a target vector field `zeta`, closure `dN_-=0` gives

\[
\delta_\Phi N_\times
=\Phi^*(\mathcal L_\zeta N_-)
=d\,\Phi^*(\iota_\zeta N_-).
\]

The resulting Euler-Lagrange equation is the usual isentropic Euler/Taub equation for the pulled fluid, and on that equation its stress is covariantly conserved in `g_+`.

Status: `PROVED_HERE` modulo the standard perfect-fluid variational identity.

Thus this construction supplies a genuine constitutive law whose Bianchi identity is an Euler-Lagrange consequence rather than an imposed post-hoc condition.

## 7. Exact FLRW reduction of the pull-over action

For comoving FLRW metrics with spatial scale factors `a,b`, take the same comoving closed current locally,

\[
N=N_0\,dx^1\wedge dx^2\wedge dx^3.
\]

Then

\[
n_-=N_0/b^3,
\qquad
n_\times=N_0/a^3,
\]

hence

\[
\boxed{n_\times=J n_-},
\qquad
J=(b/a)^3.
\]

For constant barotropic `p=w rho`, the isentropic first law gives

\[
\rho(n)\propto n^{1+w}.
\]

Therefore

\[
\rho_\times=J^{1+w}\rho_-.
\]

Writing the published cross source as `J V T_-` gives

\[
\boxed{V=J^w=(b/a)^{3w}}.
\]

Thus dust gives `V=1` and radiation gives `V=b/a`.

Status: `PROVED_HERE` for this FLRW reduction of the candidate pull-over-fluid action.

This is a concrete mechanism that reproduces the published dust/radiation factors without treating `V` as an independent field.

## 8. Red-team: an independent pull-over map is not auxiliary

The attractive completion above has a serious cost. If `Phi` is an independent field, its Euler equation is the Euler equation of an additional image fluid.

Linearize on Minkowski around a uniform pulled current with density `n_0`. Parametrize a spatial pull-over displacement by `xi^i(t,x)`. To first order the induced density/velocity perturbations obey

\[
\dot{\delta n}+n_0\,\partial_i v^i=0,
\]

\[
(\rho_0+p_0)\dot v_i+\partial_i\delta p=0.
\]

For a barotropic fluid with

\[
c_s^2=\frac{dp}{d\rho},
\]

these imply

\[
\boxed{\ddot{\delta n}-c_s^2\Delta\delta n=0}.
\]

Therefore for `c_s^2>0` the pull-over sector carries at least one propagating longitudinal sound mode and requires independent Cauchy data. For dust the sound speed vanishes, but arbitrary initial density/velocity/image-map data remain.

Status: `PROVED_HERE` in the linear barotropic benchmark.

Hence an unconstrained variational pull-over cannot be called a nondynamical interaction tensor; it introduces an additional image-matter sector.

Status: `REFUTED` for the claim that an independent variational pull-over supplies the missing interaction tensor with no new Cauchy data.

## 9. Interaction-completion trilemma

Under the current architecture, the missing interaction sector has three logically distinct options:

1. Leave `mathcal T,bar mathcal T` specified only by Bianchi. Then the nonlinear theory is underdetermined and does not predict `r_2` uniquely.
2. Promote the pull-over/image current to an independent variational field. Bianchi closes, but extra image-matter Cauchy data propagate.
3. Reconstruct/constrain the pull-over/readout from the existing parent gravitational/matter state so that it carries no independent data. Then the extra DOF can be avoided, but one must prove that the single parent Diff/scalar constraint closes and that the induced cross stress is conserved.

Status: `PROVED_HERE` as a logical trilemma under the stated assumptions.

Option 3 is the preferred Born-Janus completion target. It returns directly to the current frontier: one parent phase space, two readouts, state-dependent normal/frame pull-over, and one scalar constraint.

## 10. Immediate next falsifier

Construct the simplest constrained pull-over/current graph whose value is fixed by the one parent phase space and test its Dirac stabilization. The decisive condition is whether the reduced scalar generators obey

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=D_{BJ}[q^{-1}(N\,dM-M\,dN)]+G_{BJ}[\Lambda]
\]

without leaving a nonconstraint radiative or matter residual.
