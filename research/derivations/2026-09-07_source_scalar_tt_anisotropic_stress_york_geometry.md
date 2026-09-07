# Source-scalar × TT anisotropic-stress York geometry

**Date:** 2026-09-07

## Purpose

The previous passes established two complementary facts for canonical Klein--Gordon matter on a maximal/time-symmetric gravitational slice:

1. the explicit matter part of the York FP potential is controlled by
   \[
   W:=\rho+S,
   \]
   with
   \[
   \mathcal M_Y=-2\Delta_q+\frac\kappa2W
   \]
   on the constraint surface;
2. for a direct TT metric variation at fixed canonical matter data,
   \[
   \delta_hW=0,
   \]
   so there is no independent local TT--stress term in the **explicit** York potential.

What remained open was the indirect channel: matter first sources a constrained scalar metric response `s_m`, and a hard TT mode then couples to this response through the mixed constraint geometry.  This note computes that channel explicitly.

The main result is that the mixed source-rich York geometry is sensitive to the **orientation of the traceless spatial stress**, even when `(rho,j,S,W)` are held fixed.  This dependence enters through the second-order constrained metric correction, not through a new direct matter term in the York clock.

Thus the source-rich normal response splits cleanly into:

\[
\boxed{
\text{trace-stress dependence through }W
\quad+\quad
\text{anisotropic-stress dependence through constrained metric geometry}.
}
\]

No new gravitational canonical pair and no direct matter-dependent physical readout are introduced.

---

## 1. Conventions and source counting

Use the canonical ADM convention already fixed in the corrected York note, with a gravitationally time-symmetric/maximal background

\[
q_{ij}^{(0)}=\delta_{ij},
\qquad
\pi^{ij}_{(0)}=0.
\]

The Hamiltonian constraint is

\[
R[q]=\kappa\rho
\]

on this slice.

Status: `KNOWN_THEOREM` in the displayed normalization.

We introduce two independent weak amplitudes:

- `a` for a physical hard TT perturbation `h`;
- `b` for a weak canonical-KG source and its first constrained scalar metric response `s_m`.

We retain the mixed coefficient `ab`.

Matter variables are canonical `(phi,pi_phi)`.  At order `b`, their energy density is treated as the source amplitude.  A metric correction already of order `b` changes that source only at order `b^2`; therefore such feedback is consistently excluded from the `ab` coefficient unless explicitly stated.

Status: perturbative bookkeeping definition.

---

## 2. First scalar metric response to the matter density

Take one matter-density Fourier component

\[
\rho_m(x)=\rho_\ell e^{i\ell\cdot x}.
\]

Use the scalar harmonic spatial-gauge representative

\[
\boxed{
(s_m)_{ij}
=2\Psi_\ell
\left(\delta_{ij}+\frac{\ell_i\ell_j}{\ell^2}\right)
e^{i\ell\cdot x}.
}
\]

The linear scalar curvature is

\[
R^{(1)}[s_m]
=4\ell^2\Psi_\ell e^{i\ell\cdot x}.
\]

Status: previous `PROVED_HERE`.

The first Hamiltonian constraint therefore fixes

\[
\boxed{
\Psi_\ell=\frac{\kappa\rho_\ell}{4\ell^2}.
}
\]

Status: `PROVED_HERE`.

Thus two matter configurations with the same `rho_ell` induce the same first scalar gravitational response in this fixed gauge, irrespective of their stress anisotropy.

---

## 3. Hard TT mode

Take

\[
\boxed{
h_{ij}=H_{ij}e^{ikz},}
\]

with

\[
H_{zi}=0,
\qquad
\operatorname{tr}H=0.
\]

Define

\[
Q_\ell:=H_{ij}\ell_i\ell_j.
\]

The previously derived mixed scalar-curvature source is

\[
\boxed{
R_{h s_m}^{(2)}
=-\Psi_\ell Q_\ell
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
\,e^{iP\cdot x},
}
\]

where

\[
\boxed{P:=k\hat z+\ell.}
\]

Status: previous `PROVED_HERE`.

This is the purely geometric part of the mixed Hamiltonian constraint.

---

## 4. Direct TT variation of the matter energy density

For canonical KG,

\[
\rho
=\frac12\left(\frac{\pi_\phi}{\sqrt q}\right)^2
+\frac12q^{ij}\partial_i\phi\partial_j\phi
+V(\phi).
\]

For a TT metric variation,

\[
\delta_h\sqrt q=0
\]

and therefore

\[
\boxed{
\delta_h\rho
=-\frac12h^{ij}\partial_i\phi\partial_j\phi.
}
\]

Status: previous `PROVED_HERE`.

Let the relevant Fourier component of the gradient dyad be

\[
G_{ij,\ell}:=
\left(\partial_i\phi\partial_j\phi\right)_\ell
\]

and define the polarization contraction

\[
\boxed{
\mathcal A_\ell:=H^{ij}G_{ij,\ell}.
}
\]

Then the `a b` matter-density source at total momentum `P` is

\[
\boxed{
(\delta_h\rho_m)_P
=-\frac12\mathcal A_\ell e^{iP\cdot x}.
}
\]

Status: `PROVED_HERE`.

This is the first place in the present benchmark where the orientation of the spatial stress relative to the hard TT polarization enters.

---

## 5. Source-dressed mixed common scalar correction

Let the mixed constrained metric coefficient be represented in scalar harmonic gauge by

\[
\boxed{
(c_{hm})_{ij}
=2\chi_{hm}
\left(\delta_{ij}+\frac{P_iP_j}{P^2}\right)
e^{iP\cdot x}.
}
\]

Then

\[
R^{(1)}[c_{hm}]=4P^2\chi_{hm}e^{iP\cdot x}.
\]

Status: previous scalar-harmonic identity.

The mixed Hamiltonian constraint is

\[
R^{(1)}[c_{hm}]
+R_{h s_m}^{(2)}
=\kappa\,\delta_h\rho_m.
\]

Status: `PROVED_HERE` by collecting the `ab` coefficient of `R=\kappa\rho` in the declared source counting.

Hence

\[
\boxed{
\chi_{hm}
=
\frac{
\Psi_\ell Q_\ell
\dfrac{2k^2+k\ell_z+2\ell^2}{\ell^2}
-\dfrac\kappa2\mathcal A_\ell
}{4P^2}.
}
\]

Status: `PROVED_HERE`.

The first numerator term is the previously known geometric TT--scalar embedding curvature.  The second is a new explicit **anisotropic-stress contribution**.

Therefore

\[
\boxed{
\mathcal B_2^{TT,matter}
=\mathcal B_2^{TT,S(\rho)}
+\mathcal B_2^{TT,anisotropic\ stress}
}
\]

on this benchmark.

Status: `PROVED_HERE` as a decomposition of the constrained mixed scalar response.

---

## 6. The direct York potential still has no `h × matter` term

For canonical KG,

\[
W:=\rho+S
=2\left[\left(\frac{\pi_\phi}{\sqrt q}\right)^2-V\right].
\]

The previous pass proved

\[
\delta_hW=0
\]

for TT `h` at fixed canonical matter variables.

Status: previous `PROVED_HERE`.

In the present source counting, the scalar metric response `s_m=O(b)` changes the already `O(b)` matter source only at `O(b^2)`.  The mixed constrained correction `c_{hm}=O(ab)` likewise changes the matter source only beyond `ab` around vacuum.

Therefore the explicit multiplication-potential part of the York operator has no independent `ab` coefficient:

\[
\boxed{
(\mathcal M_{hm})_{explicit\ KG\ potential}=0.
}
\]

Status: `PROVED_HERE` in the declared weak-source expansion around vacuum.

All `h × matter` dependence of the York operator at this order is therefore geometric: through the metric dependence of the Laplacian and through `c_{hm}`.

---

## 7. Mixed second variation of the scalar Laplacian

Consider a lapse Fourier mode

\[
N=n_r e^{ir\cdot x}.
\]

Let

\[
S_{ij}:=2\Psi_\ell\left(\delta_{ij}+\frac{\ell_i\ell_j}{\ell^2}\right)
\]

be the amplitude tensor of `s_m`.

For

\[
q=\delta+aH e^{ikz}+bS e^{i\ell x}+O(a^2,ab,b^2),
\]

a direct expansion of

\[
\Delta_qN
=\frac1{\sqrt q}\partial_i
\left(\sqrt q\,q^{ij}\partial_jN\right)
\]

gives the bilinear coefficient

\[
\boxed{
\begin{aligned}
(\Delta_{h,s_m}^{(2)}N)_{k+\ell+r}
={}&-\Omega_i r_j(HS+SH)^{ij}n_r\\
&+\frac{\operatorname{tr}S}{2}\,\ell_iH^{ij}r_j\,n_r\\
&+\frac{H:S}{2}\,(k\hat z+\ell)\!\cdot r\,n_r,
\end{aligned}
}
\]

where

\[
\Omega:=k\hat z+\ell+r.
\]

Status: `PROVED_HERE` by explicit determinant/inverse-metric expansion.

For the scalar-harmonic `S` this becomes

\[
\boxed{
\begin{aligned}
(\Delta_{h,s_m}^{(2)}N)
=\Psi_\ell\Bigg[&
-4Q_r
+\frac{Q_\ell}{\ell^2}
\left((k\hat z)\!\cdot r-\ell\cdot r\right)\\
&-\frac{2Q_{\ell r}}{\ell^2}
\left((k\hat z)\!\cdot\ell+\ell^2+2\ell\cdot r\right)
\Bigg]n_r e^{i\Omega\cdot x},
\end{aligned}
}
\]

with

\[
Q_r:=H_{ij}r_ir_j,
\qquad
Q_{\ell r}:=H_{ij}\ell_i r_j.
\]

Status: `PROVED_HERE`.

This is a new explicit mixed symbol for the scalar Laplacian in the source-induced scalar gauge used by the project.

---

## 8. Contribution of the mixed constrained correction to the Laplacian

Because `c_hm` obeys the scalar harmonic gauge condition

\[
\partial^j(c_{hm})_{ij}-\frac12\partial_i c_{hm}=0,
\]

the linear variation of the scalar Laplacian is simply

\[
\delta_{c_{hm}}\Delta N
=-c_{hm}^{ij}\partial_i\partial_jN.
\]

Therefore

\[
\boxed{
(\delta_{c_{hm}}\Delta N)_{P+r}
=2\chi_{hm}
\left[
r^2+\frac{(P\cdot r)^2}{P^2}
\right]n_r e^{i(P+r)\cdot x}.
}
\]

Status: `PROVED_HERE`.

---

## 9. Explicit mixed source-rich York operator coefficient

Since the direct explicit KG potential contributes no `ab` term in the declared source counting,

\[
\mathcal M_Y=-2\Delta_q+\frac\kappa2W
\]

gives

\[
\boxed{
\mathcal M_{hm}[N]
=-2\left(
\Delta_{h,s_m}^{(2)}N
+\delta_{c_{hm}}\Delta N
\right).
}
\]

Status: `PROVED_HERE` on the constrained weak-source/maximal patch.

Substituting Sections 7--8 yields a completely explicit Fourier symbol.  Crucially, its anisotropic-stress dependence enters only through the fixed coefficient `chi_hm`.

Thus

\[
\boxed{
\text{no free TT--matter York counterterm remains in this channel}.
}
\]

Status: `PROVED_HERE` relative to `C_geom^strict`.

---

## 10. Orthogonal plus-polarized witness

Take

\[
k\hat z=(0,0,k),
\qquad
\ell=(\ell,0,0),
\]

\[
H_{ij}=A\,\operatorname{diag}(1,-1,0),
\]

and choose a lapse mode perpendicular to the `x-z` plane,

\[
r=(0,r,0).
\]

Then

\[
P^2=k^2+\ell^2=:K^2,
\qquad
P\cdot r=0,
\]

and the mixed scalar-curvature source is

\[
R_{h s_m}^{(2)}=-2A\Psi_\ell K^2.
\]

Status: previous `PROVED_HERE`.

The source-dressed common scalar coefficient becomes

\[
\boxed{
\chi_{hm}
=\frac{A\Psi_\ell}{2}
-\frac{\kappa\mathcal A_\ell}{8K^2}.
}
\]

Status: `PROVED_HERE`.

The mixed Laplacian coefficient simplifies to

\[
\boxed{
\Delta_{h,s_m}^{(2)}N
=4A\Psi_\ell r^2N.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\mathcal M_{hm}[N]
=
\left[
-10A\Psi_\ell
+\frac{\kappa\mathcal A_\ell}{2K^2}
\right]r^2N.
}
\]

Status: `PROVED_HERE`.

This is a particularly simple nonparallel source-rich normal-FP benchmark.

---

## 11. Stronger anisotropic-stress orientation witness with identical `(rho,j,S,W)`

A more discriminating test is possible than the earlier kinetic-versus-gradient stress witness.

Fix the same field value `phi_0`, hence the same `V_0`, and set

\[
\pi_\phi=0
\]

in both states.  Let `E>0`.

### State X: gradient along `x`

\[
\partial_i\phi=\sqrt{2E}\,(1,0,0).
\]

### State Y: gradient along `y`

\[
\partial_i\phi=\sqrt{2E}\,(0,1,0).
\]

For both states,

\[
\boxed{
\rho=E+V_0,
\qquad
j_i=0,
\qquad
S=-E-3V_0,
\qquad
W=\rho+S=-2V_0.
}
\]

Status: `PROVED_HERE`.

Thus:

- the first Hamiltonian scalar source `rho` is identical;
- the first scalar metric response `s_m` is identical;
- the momentum source is identical;
- the York explicit matter potential `W` is identical;
- even the spatial stress **trace** `S` is identical.

Nevertheless, for the plus TT polarization

\[
H=A\,\operatorname{diag}(1,-1,0),
\]

one has

\[
\boxed{
\mathcal A_X=+2AE,
\qquad
\mathcal A_Y=-2AE.
}
\]

Status: `PROVED_HERE`.

Therefore the mixed common scalar corrections differ by

\[
\boxed{
\chi_X-\chi_Y
=-\frac{\kappa AE}{2K^2}.
}
\]

Status: `PROVED_HERE`.

And the orthogonal-lapse mixed York coefficients differ by

\[
\boxed{
\mathcal M_{hm}^{X}[N]-\mathcal M_{hm}^{Y}[N]
=rac{2\kappa AE}{K^2}r^2N.
}
\]

Status: `PROVED_HERE`.

This isolates **traceless anisotropic stress orientation** as a second-order gravitational/FP datum which is invisible to `(rho,j,S,W)` at first order.

---

## 12. Interpretation: what is and is not refuted

The result does **not** refute the one-parent architecture.

The physical metric readout need not depend directly on matter.  Instead, the parent gravitational state on the coupled constraint surface acquires a different second-order constrained scalar component for the two stress orientations.  The same metric readout evaluated on those different gravitational states can therefore reproduce the difference.

Status: `PROVED_HERE` as the canonical interpretation of the coupled constraint solution.

What is ruled out is the stronger truncation

\[
\boxed{
\texttt{REFUTED: at second source-rich order, dressing the York clock only by }W=\rho+S\texttt{ while freezing the matter-sourced constrained metric geometry is sufficient.}
}
\]

The explicit counterexample is Section 11: `W` and the complete first scalar source data listed there agree, yet the mixed constrained metric and York operator differ.

This is a no-go for a **truncated FP-only matter dressing**, not for Born--Janus.

---

## 13. Relation to `phi_2` and order bookkeeping

The exact descriptor map uses

\[
Y=\mathcal M^{-1}\chi.
\]

The earlier Janus-deformation expansion of `phi_2` requires the first deformation coefficient of `Y`, not an arbitrary second weak-field coefficient.  The present `M_hm` is a second coefficient in a **simultaneous weak-field/source expansion**.

Therefore it should not be inserted mechanically as a new free term in the previously written `phi_2` formula.

Status: `PROVED_HERE` as bookkeeping distinction.

Instead, the present calculation provides the source dependence of the exact FP family from which the appropriate Janus-deformation coefficients are to be evaluated.  In a joint expansion, `M_hm` contributes to the second inverse-FP coefficient

\[
Y_2
=\left(
M_0^{-1}M_1M_0^{-1}M_1
-M_0^{-1}M_2
\right)Y_0,
\]

with the already fixed resolvent pieces treated consistently.

Status: previous `PROVED_HERE` plus present specialization.

This prevents a category mistake between:

- order in the Born--Janus readout deformation;
- order in weak gravitational fields;
- order in source amplitude.

---

## 14. Consequence for the phase-space atlas residual

The source-rich normal sector is now split into three controlled pieces:

\[
\boxed{
\mathcal M_{source-rich}
=
\mathcal M_{W\text{-}resolvent}
+\mathcal M_{TT\times scalar\ geometry}
+\mathcal M_{anisotropic\ stress\ geometry}.
}
\]

All three are fixed by the canonical coupled system on the tested patch.

Status: `PROVED_HERE`.

Therefore a genuine strict second-order obstruction cannot be manufactured by independently tuning any of these pieces.  The remaining candidate obstruction is still in the **symplectic/parent-scalar phase-space lift** after these fixed terms and the corresponding normal atlas transport are included.

The narrowed target remains

\[
\boxed{
[\mathcal R_{gravity/phase}^{strict}]_{atlas}^{phase}
\stackrel{?}{=}0,
}
\]

where `gravity/phase` now means the remainder after subtracting intrinsic matter, exact descriptor, `W`-resolvent, mixed constrained scalar geometry, and the explicit anisotropic-stress correction derived here.

Status: `OPEN`.

---

## 15. Next calculation

The next step should move from configuration geometry to the **canonical momentum lift** of the source-dressed mixed correction.

For the Section 11 pair of stress orientations, keep the same `(rho,j,S,W)` and same first scalar metric response, then:

1. compute the normal evolution / canonical momentum induced by the mixed constrained metric correction `c_hm` under two nearby York charts;
2. include the corresponding FP return in `(q,pi)` rather than in `q` alone;
3. evaluate whether the difference of the two source polarizations is fully vertical/constraint-generated or leaves a horizontal compact-support remainder in the parent scalar bracket.

A nonzero atlas-quotiented remainder there would finally be a genuine candidate Layer-II no-go.  If it cancels, the project obtains a substantially stronger source-rich second-order PASS.

Status: `OPEN` / current P0.

---

## Claim-status summary

- `PROVED_HERE`: first matter-sourced scalar response `Psi_l=kappa rho_l/(4 l^2)` in the selected scalar harmonic gauge.
- `PROVED_HERE`: mixed constraint equation `R^(1)[c_hm]+R^(2)[h,s_m]=kappa delta_h rho_m`.
- `PROVED_HERE`: source-dressed mixed common scalar coefficient `chi_hm` displayed in Section 5.
- `PROVED_HERE`: new explicit mixed scalar-Laplacian symbol `Delta_{h,s_m}^{(2)}`.
- `PROVED_HERE`: full constrained mixed York coefficient `M_hm=-2(Delta_hs+delta_c Delta)` in the weak-source vacuum expansion.
- `PROVED_HERE`: orthogonal witness `M_hm=[-10 A Psi_l + kappa A_l/(2K^2)] r^2`.
- `PROVED_HERE`: two pure-gradient KG states can have identical `(rho,j,S,W)` and identical first scalar gravitational response but opposite TT anisotropic-stress contraction.
- `PROVED_HERE`: their mixed common scalar corrections and mixed York operators differ by the explicit formulas in Section 11.
- `REFUTED`: second-order source-rich York dressing is exhausted by the explicit `W=rho+S` potential if the matter-sourced constrained metric geometry is frozen.
- `PROVED_HERE`: the present `M_hm` is a weak-field/source second coefficient and must not be confused with the Janus-deformation order entering `phi_2`.
- `OPEN`: canonical momentum/normal-atlas lift of the anisotropic-stress mixed correction and the resulting atlas-quotiented phase-space parent-scalar residual.
