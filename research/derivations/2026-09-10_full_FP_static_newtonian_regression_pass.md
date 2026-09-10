# Full-FP static Newtonian regression PASS

**Date:** 2026-09-10

## Executive result

The preceding two-KG `O_2` audit exposed a possible sign ambiguity: the isolated folded canonical scalar block can carry a zeroth-order sum even when the hard horizontal metric response carries the Janus difference.  This pass tests the physically decisive quantity directly, at the simplest nontrivial level:

> a static conserved weak source, the full linear gauge-connection reflection, the parent linear Einstein equation, and the two own-sheet geodesic responses.

On an asymptotically flat Minkowski patch, choose the de Donder gauge connection

\[
\chi_\nu(h):=\partial^\mu\bar h_{\mu\nu},
\qquad
\bar h_{\mu\nu}:=h_{\mu\nu}-\frac12\eta_{\mu\nu}h,
\]

with linearized gauge generator

\[
(K\xi)_{\mu\nu}=2\partial_{(\mu}\xi_{\nu)}.
\]

Then

\[
\chi(K\xi)=\Box\xi.
\]

On the regular decaying/zero-mode-fixed patch define

\[
\boxed{Q:=\Box^{-1}\chi,\qquad QK=I,}
\]

and the Born--Janus reflection

\[
\boxed{\Gamma:=2KQ-I.}
\]

It obeys

\[
\boxed{\Gamma K=K,\qquad \Gamma h_H=-h_H\quad(\chi(h_H)=0).}
\]

Status: `PROVED_HERE` (specialization of the previous abstract reflection theorem).

For a conserved source covector,

\[
\partial_\mu T^{\mu\nu}=0,
\]

integration by parts gives

\[
\langle T,K\xi\rangle=0.
\]

Therefore

\[
\boxed{\langle T,\Gamma h\rangle=-\langle T,h\rangle}
\]

for every test perturbation in the declared boundary class. Equivalently,

\[
\boxed{\Gamma^\dagger T=-T.}
\]

Status: `PROVED_HERE`.

Hence the linearized two-readout matter source action

\[
S_{src}^{(1)}[h]
=\frac12\langle T_+,h\rangle
+\frac12\langle T_-,\Gamma h\rangle
\]

reduces exactly to

\[
\boxed{
S_{src}^{(1)}[h]
=\frac12\langle T_+-T_-,h\rangle.
}
\]

Thus the parent linear Einstein equation is sourced by

\[
\boxed{T_{eff}=T_+-T_-.}
\]

Status: `PROVED_HERE` for arbitrary conserved linear sources on this regular patch, not only for dust.

For a static nonrelativistic benchmark,

\[
T^{00}_{eff}=\rho_+-\rho_-,
\qquad
T^{0i},T^{ij}=O(v),O(v^2),
\]

the harmonic-gauge linear Einstein equation

\[
\Box\bar h_{\mu\nu}=-16\pi G T^{eff}_{\mu\nu}
\]

gives, with

\[
\bar h_{00}=-4\Phi,
\]

\[
\boxed{
\Delta\Phi=4\pi G(\rho_+-\rho_-).
}
\]

Status: `KNOWN_THEOREM` for linearized GR plus the current `PROVED_HERE` source identification.

The standard weak static solution is

\[
\boxed{
h_{00}=-2\Phi,\qquad h_{ij}=-2\Phi\delta_{ij},\qquad h_{0i}=0.}
\]

Its trace reversal has

\[
\bar h_{00}=-4\Phi,
\qquad
\bar h_{ij}=0,
\]

so

\[
\chi_\nu(h)=0.
\]

Therefore it lies exactly in the chosen horizontal/de Donder section and

\[
\boxed{\Gamma h=-h.}
\]

Status: `PROVED_HERE`.

The two physical metric readouts are consequently

\[
\boxed{g_+=\eta+h,\qquad g_-=\eta-h,}
\]

so the Newtonian potentials seen by the two matter sectors are

\[
\boxed{\Phi_+=\Phi,\qquad \Phi_-=-\Phi.}
\]

For slow test bodies following the own-sheet geodesics,

\[
\boxed{\mathbf a_+=-\nabla\Phi,\qquad \mathbf a_-=+\nabla\Phi.}
\]

Status: `PROVED_HERE` in the weak static geodesic limit.

Hence:

- a positive source attracts positive test matter and repels negative-sector test matter;
- a negative-sector source attracts negative-sector test matter and repels positive test matter.

Thus the full-FP linear weak-field benchmark gives

\[
\boxed{\text{like-like attraction, unlike repulsion}.}
\]

Status: `PROVED_HERE` for this completion's linear Newtonian limit.

This PASS resolves the sign ambiguity found in the isolated folded scalar coefficient.  The latter is not the physical source by itself: the physical parent source is the derivative of the **readout-composed action**, and the full off-slice Jacobian `Gamma` contributes the missing sign.

Accordingly,

\[
\boxed{
\texttt{REFUTED: the zeroth-order sign of the isolated folded }w_-H_-
\texttt{ block is by itself a Newtonian phenomenological obstruction.}
}
\]

This does not erase the earlier scope correction: the orientation square alone is still insufficient.  What closes the linear source sign is the complete conserved-source reflection

\[
\Gamma^\dagger T=-T.
\]

Status: `PROVED_HERE`.

The result is also gauge-consistent.  For an admissible gauge transformation

\[
h\mapsto h+K\xi,
\]

one has

\[
Q(h+K\xi)=Qh+\xi
\]

and hence

\[
\boxed{\Gamma(h+K\xi)=\Gamma h+K\xi.}
\]

Therefore both readouts acquire the **same** gauge increment.  The gauge-even/physical-odd grading is preserved and no `Diff_+\times Diff_-` is generated.

Status: `PROVED_HERE`.

What is **not** proved here is the full component-level Legendre equivalence of every previously used folded canonical sign chart with this covariant linear action.  In particular, the precise redistribution of the sign among lapse, shift, spatial metric and matter canonical orientation in the opposite-normal chart still needs a coefficient-level canonical regression.

Status: `OPEN`.

The immediate P0 therefore moves back to the nonlinear/local problem: complete `rho_eff^(2),j_eff^(2)` with descriptor/full-FP terms and compare the resulting `J_2` coefficient-by-coefficient with the already-proved `C_2` parent.

---

## 1. Conventions

Use signature

\[
\eta_{\mu\nu}=\operatorname{diag}(-,+,+,+).
\]

The linear metric perturbation is

\[
g_{\mu\nu}=\eta_{\mu\nu}+h_{\mu\nu}.
\]

Define the trace reverse

\[
\boxed{
\bar h_{\mu\nu}
=h_{\mu\nu}-\frac12\eta_{\mu\nu}h,
\qquad
h=\eta^{\mu\nu}h_{\mu\nu}.
}
\]

The linear gauge action is

\[
\boxed{
(K\xi)_{\mu\nu}
=\partial_\mu\xi_\nu+\partial_\nu\xi_\mu.
}
\]

Status: `KNOWN_THEOREM` / convention.

---

## 2. Concrete de Donder gauge connection

Choose

\[
\boxed{
\chi_\nu(h)=\partial^\mu\bar h_{\mu\nu}.
}
\]

For a pure gauge perturbation,

\[
\overline{K\xi}_{\mu\nu}
=\partial_\mu\xi_\nu
+\partial_\nu\xi_\mu
-\eta_{\mu\nu}\partial_\alpha\xi^\alpha.
\]

Taking the divergence,

\[
\begin{aligned}
\chi_\nu(K\xi)
&=\partial^\mu\partial_\mu\xi_\nu
+\partial_\nu\partial_\mu\xi^\mu
-\partial_\nu\partial_\alpha\xi^\alpha\\
&=\Box\xi_\nu.
\end{aligned}
\]

Therefore the FP operator is

\[
\boxed{M:=\chi K=\Box I.}
\]

Status: `PROVED_HERE`.

Fix retarded/advanced/boundary data as appropriate in the dynamical problem.  For the static asymptotically flat regression below, `Box` reduces to `Delta` and the decaying inverse is unique modulo the already-excluded harmonic/zero modes.

Define

\[
\boxed{Q=M^{-1}\chi=\Box^{-1}\chi.}
\]

Then

\[
\boxed{QK=I}
\]

on the regular patch.

Status: `PROVED_HERE`.

---

## 3. Gauge/physical reflection

Define

\[
P_V:=KQ
\]

and

\[
\boxed{\Gamma:=2P_V-I=2KQ-I.}
\]

Since `QK=I`,

\[
P_V^2=P_V,
\qquad
\Gamma^2=I.
\]

Status: previous/current `PROVED_HERE`.

For a vertical perturbation,

\[
\boxed{\Gamma(K\xi)=K\xi.}
\]

For a horizontal perturbation satisfying

\[
\chi(h_H)=0,
\]

one has `Qh_H=0` and therefore

\[
\boxed{\Gamma h_H=-h_H.}
\]

Status: `PROVED_HERE`.

---

## 4. Conserved stress annihilates the vertical subspace

Use the source pairing

\[
\boxed{
\langle T,h\rangle
:=\int d^4x\,T^{\mu\nu}h_{\mu\nu}
}
\]

with compact-support/decaying boundary conditions.

For symmetric `T`,

\[
\begin{aligned}
\langle T,K\xi\rangle
&=2\int T^{\mu\nu}\partial_\mu\xi_\nu\\
&=-2\int \xi_\nu\partial_\mu T^{\mu\nu}.
\end{aligned}
\]

Hence if

\[
\boxed{\partial_\mu T^{\mu\nu}=0,}
\]

then

\[
\boxed{\langle T,K\xi\rangle=0.}
\]

Status: `PROVED_HERE` / linear Noether identity.

For arbitrary `h`,

\[
\begin{aligned}
\langle T,\Gamma h\rangle
&=2\langle T,KQh\rangle-\langle T,h\rangle\\
&=-\langle T,h\rangle.
\end{aligned}
\]

Thus

\[
\boxed{\Gamma^\dagger T=-T.}
\]

Status: `PROVED_HERE`.

---

## 5. Full linear source action

Take

\[
\boxed{
g_+[h]=\eta+h,
\qquad
g_-[h]=\eta+\Gamma h.}
\]

The linear minimal source term is

\[
\boxed{
S_{src}^{(1)}
=\frac12\langle T_+,h\rangle
+\frac12\langle T_-,\Gamma h\rangle.
}
\]

For separately conserved matter stresses,

\[
\boxed{
S_{src}^{(1)}
=\frac12\langle T_+-T_-,h\rangle.
}
\]

Status: `PROVED_HERE`.

The parent gravitational source is therefore

\[
\boxed{T_{eff}=T_+-T_-.}
\]

No negative kinetic spin-2 and no direct cross-matter potential is used.

Status: `PROVED_HERE` within this linear completion.

---

## 6. Harmonic-gauge Einstein equation

The linear Einstein tensor in de Donder gauge is

\[
\boxed{
G^{(1)}_{\mu\nu}
=-\frac12\Box\bar h_{\mu\nu}.
}
\]

Status: `KNOWN_THEOREM`.

Thus

\[
G^{(1)}_{\mu\nu}
=8\pi G T^{eff}_{\mu\nu}
\]

is equivalent to

\[
\boxed{
\Box\bar h_{\mu\nu}
=-16\pi G(T_{+\mu\nu}-T_{-\mu\nu}).
}
\]

Status: `KNOWN_THEOREM` plus current source identification.

---

## 7. Static nonrelativistic source

Take a static leading-PN source with

\[
T^{eff}_{00}=\rho_+-\rho_-=:\rho_{eff},
\]

and neglect `O(v),O(v^2)` components for the Newtonian benchmark.

Set

\[
\boxed{\bar h_{00}=-4\Phi.}
\]

The `00` equation gives

\[
\Delta(-4\Phi)=-16\pi G\rho_{eff},
\]

hence

\[
\boxed{
\Delta\Phi=4\pi G(\rho_+-\rho_-).
}
\]

Status: `PROVED_HERE` given the standard linear Einstein equation.

For a point source of effective mass `M_eff`,

\[
\boxed{\Phi(r)=-\frac{GM_{eff}}r.}
\]

Status: `KNOWN_THEOREM` on asymptotically flat `R^3`.

---

## 8. The Newtonian solution is horizontal

The standard static weak-field metric in harmonic/isotropic linear form is

\[
\boxed{
h_{00}=-2\Phi,
\qquad
h_{ij}=-2\Phi\delta_{ij},
\qquad
h_{0i}=0.}
\]

Its trace is

\[
h=-4\Phi,
\]

so

\[
\boxed{\bar h_{00}=-4\Phi,\qquad \bar h_{ij}=0,\qquad \bar h_{0i}=0.}
\]

For a static `Phi`,

\[
\boxed{\partial^\mu\bar h_{\mu\nu}=0.}
\]

Thus

\[
\boxed{Qh=0}
\]

and the full reflection acts simply as

\[
\boxed{\Gamma h=-h.}
\]

Status: `PROVED_HERE`.

This is the key regression: the physically relevant static scalar solution actually lies in the horizontal subspace on which the Janus sign is exact.

---

## 9. Two readout potentials

The plus readout is

\[
\begin{aligned}
g_{+00}&=-1-2\Phi,\\
g_{+ij}&=(1-2\Phi)\delta_{ij}.
\end{aligned}
\]

The minus readout is

\[
\begin{aligned}
g_{-00}&=-1+2\Phi,\\
g_{-ij}&=(1+2\Phi)\delta_{ij}.
\end{aligned}
\]

Therefore the minus metric has the same weak-field form with potential

\[
\boxed{\Phi_-=-\Phi.}
\]

Thus

\[
\boxed{\Phi_+=\Phi,\qquad\Phi_-=-\Phi.}
\]

Status: `PROVED_HERE`.

---

## 10. Own-sheet geodesic accelerations

For a static weak metric

\[
g_{00}=-(1+2\Phi),
\]

the slow-velocity geodesic equation gives

\[
\boxed{\mathbf a=-\nabla\Phi.}
\]

Status: `KNOWN_THEOREM`.

Therefore

\[
\boxed{
\mathbf a_+=-\nabla\Phi,
\qquad
\mathbf a_-=-\nabla(-\Phi)=+\nabla\Phi.
}
\]

Status: `PROVED_HERE`.

### Positive source

For `rho_+>0,rho_-=0`,

\[
\Phi=-GM/r.
\]

Then `a_+` points inward and `a_-` outward.

Status: `PROVED_HERE`.

### Minus-sector source

For `rho_+=0,rho_->0`,

\[
\rho_{eff}=-\rho_-,
\qquad
\Phi=+GM/r.
\]

Then `a_+` points outward while `a_-` points inward.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
(+,+)\text{ attracts},\qquad
(-,-)\text{ attracts},\qquad
(+,-)\text{ repels}.
}
\]

Status: `PROVED_HERE` in this weak-field completion.

---

## 11. Gauge covariance of the reflection

Let

\[
h' = h+K\xi.
\]

Then

\[
Qh'=Qh+QK\xi=Qh+\xi.
\]

Therefore

\[
\begin{aligned}
\Gamma h'
&=2K(Qh+\xi)-(h+K\xi)\\
&=\Gamma h+K\xi.
\end{aligned}
\]

Thus

\[
\boxed{\Gamma(h+K\xi)=\Gamma h+K\xi.}
\]

Status: `PROVED_HERE`.

So

\[
g_+\mapsto g_++K\xi,
\qquad
g_-\mapsto g_-+K\xi.
\]

Both readouts transform under the same parent Diff.  There is no independent relative gauge group.

Status: `PROVED_HERE`.

---

## 12. Resolution of the preceding sign-channel warning

The preceding `2026-09-10_two_KG_O2_metric_taylor_and_sign_channel_audit.md` correctly found that in one folded canonical representation the isolated scalar matter coefficient can satisfy

\[
C_m^{(0)}=H_{0,+}+H_{0,-}
\]

while the hard horizontal metric response is a difference.

That observation remains valid.

But the present calculation proves that the **physical linear gravitational source** is not the isolated coefficient `C_m^(0)`; it is the derivative of the fully composed readout action.

The relevant identity is

\[
\boxed{\Gamma^\dagger T_-=-T_-.}
\]

Hence the full static scalar/Newtonian source is

\[
\boxed{T_+-T_-}
\]

and not the apparent isolated sum.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: the isolated folded scalar-block sum is by itself a linear Newtonian no-go.}
}
\]

At the same time the previous scope correction remains:

\[
\boxed{
\texttt{the orientation square alone still does not prove the source sign.}
}
\]

What proves it here is the complete full-FP/readout Jacobian acting on a conserved source.

---

## 13. What remains open about canonical orientation charts

A fully equivalent covariant-to-canonical reduction must distribute the same source response among:

- lapse variation;
- shift variation;
- spatial-metric variation;
- normal orientation;
- matter canonical symplectic orientation;
- FP/readout return terms.

The present test proves the final covariant/reduced linear observable but does **not** yet prove coefficient-by-coefficient that the previously used opposite-normal sign chart is exactly the Legendre image of this full readout action.

Status: `OPEN`.

A mismatch there would force a correction of that canonical chart, not of the full linear reflection theorem.

---

## 14. New frontier after the PASS

The strongest immediate linear phenomenological falsifier has passed.

The next hard calculation is again genuinely nonlinear/local:

\[
\boxed{
\rho_{eff}^{(2)},\ j_{i,eff}^{(2)}
\quad\text{including metric Taylor + descriptor + full-FP + common }c_2
}
\]

followed by the explicit normal solve

\[
\boxed{
2\Delta^2\alpha=-J_H^{(2)},
}
\]

\[
\boxed{
-\frac12(\Delta\delta_i{}^j+3\partial_i\partial^j)v_j
=-J_{M,i}^{(2)}
}
\]

and a coefficient-level comparison with the already-proved local `C_2` HDA parent.

If that comparison fails after all full-FP reaction terms are included, it is the next real Layer-II no-go.

---

## 15. Claim-status summary

### `PROVED_HERE`

1. For de Donder `chi` and `K xi=2 partial_(mu xi_nu)`, the FP operator is `chi K=Box I`; `Q=Box^-1 chi` obeys `QK=I` on the regular fixed-boundary patch.
2. `Gamma=2KQ-I` is gauge-even and horizontal-odd.
3. Every conserved source covector annihilates the vertical image of `K`, hence `Gamma^dagger T=-T`.
4. The full linear two-readout source is exactly `T_+-T_-`.
5. The static Newtonian equation is `Delta Phi=4 pi G(rho_+-rho_-)`.
6. The standard harmonic Newtonian solution is horizontal and therefore `Gamma h=-h` exactly.
7. The two readout potentials are `Phi_+=Phi`, `Phi_-=-Phi`.
8. Own-sheet geodesics give like-like attraction and unlike repulsion.
9. Under `h->h+Kxi`, `Gamma h->Gamma h+Kxi`; the construction uses one parent Diff, not `Diff_+ x Diff_-`.
10. The isolated folded scalar-block sum is not by itself a Newtonian obstruction once the full readout Jacobian is retained.

### `KNOWN_THEOREM`

1. Linearized Einstein equation in de Donder gauge.
2. Weak-field geodesic acceleration `a=-grad Phi`.
3. Asymptotically flat solution of the Poisson equation.

### `REFUTED`

1. The apparent zeroth-order sum of an isolated folded canonical scalar block is sufficient to falsify the linear Newtonian Born--Janus completion.

### `CONJECTURE`

None is needed for the linear static PASS itself.

### `OPEN`

1. Component-level Legendre equivalence of the full readout action and the previously used opposite-normal canonical sign chart.
2. Full `O_2` effective source including descriptor/full-FP/common-readout terms.
3. Coefficient-level `J_2` versus canonical `C_2` comparison.
4. Zero/boundary modes beyond the declared asymptotically flat regular patch.
5. Nonlinear/strong-field and QFT questions.
