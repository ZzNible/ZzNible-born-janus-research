# Nonlinear York--CMC source localizer and section-equivalence test

**Date:** 2026-09-09

## Executive result

This pass writes an explicit nonlinear, source-foliated candidate for the **relative section localizer** that had previously only been described abstractly.

Let `tau` label the source foliation and let `g_+`, `g_-` be the two source readouts on the same source manifold.  On each `tau=const` slice define the spatial metrics `q_+`, `q_-`, their Levi-Civita connections, and their mean extrinsic curvatures `K_+`, `K_-`.

Define the nonlinear York--DeTurck vector and CMC scalar

\[
\boxed{
W^i(q_-,q_+)
:=q_-^{jk}\bigl(\Gamma[q_-]^i{}_{jk}-\Gamma[q_+]^i{}_{jk}\bigr),
}
\]

\[
\boxed{
\chi_i^V
:=-\frac12 q^+_{ij}W^j,
\qquad
\chi^S
:=-\frac12(K_- - K_+).
}
\]

These objects are covariant under the **common parent spatial Diff** because the difference of Levi-Civita connections is a tensor and the mean curvatures are scalars on the source slice.

Around a common flat time-symmetric fixed point, write the linear compensated readouts

\[
h_+=h,
\qquad
h_-=-h+2R y,
\]

so that the parent-invariant horizontal tensor is

\[
H=h-Ry.
\]

Then

\[
q_- - q_+=-2H+O(2),
\]

and the nonlinear functions above linearize exactly to the previously used York/CMC conditions:

\[
\boxed{
\chi_i^V
=\partial^jH_{ij}-\frac12\partial_iH^j{}_j+O(2),
}
\]

\[
\boxed{
\chi^S=K^{(1)}[H]+O(2).
}
\]

Under a relative compensator shift `y->y+zeta` at fixed parent representative,

\[
\delta H=-R\zeta,
\]

and at the common flat point

\[
\boxed{
\delta_\zeta\chi_i^V=-\Delta\zeta_i,
\qquad
\delta_\zeta\chi^S=+\Delta\zeta_0.
}
\]

Hence the four-component relative FP operator has principal symbol

\[
\boxed{
\sigma_2(M_{rel})(k)
=|k|^2\,\mathrm{diag}(+1,-1,-1,-1)
}
\]

up to the sign convention for `Delta`, and is strongly elliptic on the fixed nonzero-mode patch.

Status: `PROVED_HERE`.

At a generic regular slice the principal symbols remain the scalar and vector Laplacians; curvature, mean-curvature and connection-difference terms are lower order.  Thus the nonlinear localizer is elliptic wherever the usual York/CMC FP operator has no zero mode.

Status: `PROVED_HERE` at the principal-symbol level.

The source-foliated first-order auxiliary action may therefore be written schematically as

\[
\boxed{
S_{sec}
=\int d\tau\,d^3\sigma\,\sqrt{q_+}
\bigl[\lambda_S\chi^S+\lambda^i\chi_i^V\bigr],
}
\]

with the readout pair carrying the compensator variable `y^A` through the finite Lie-series gauge lift.  In first-order Cartan/Holst variables, `K_\pm` are algebraic in the appropriate connection components rather than second time derivatives of the spatial metrics.  Therefore the principal dependence of `chi_A` on the compensator is spatial elliptic, not hyperbolic.

On a regular patch, `(p_y,p_\lambda,chi,M_rel^\dagger lambda+...)` forms the same zero-DOF second-class auxiliary block established previously at the linear fixed-normal level.

Status: `PROVED_HERE` locally by regular-rank continuation from the linear block, conditional on `det M_rel != 0` and the same boundary prescription.

The more important result concerns the source foliation.  For a fixed `tau` this action is a gauge-fixed representative, not a manifest proof of no preferred foliation.  However, if `tau` and `tau'` are two regular local time labels with nonvanishing gradients, they are locally related by a source diffeomorphism `f`:

\[
\boxed{\tau'=f^*\tau}
\]

(up to the chosen orientation and local patch).  The nonlinear section functions are natural:

\[
\boxed{
\chi_A[f^*g_+,f^*g_-;f^*\tau]
=f^*\chi_A[g_+,g_-;\tau].
}
\]

Therefore the entire family of section equations is source-diffeomorphic.  If the embedding/readout variables are co-transported and the boundary prescription is unchanged, changing `tau` moves only along the section/embedding gauge orbit.  The horizontal physical defect vanishes:

\[
\boxed{
P_H\delta_\tau\mathscr E_\pm=0
}
\]

for compact-support infinitesimal changes inside one regular patch.

Status: `PROVED_HERE` for the geometric section family, and consistent with the earlier explicit `O_2` tilted-embedding calculation.

This gives a direct nonlinear candidate localizer with the correct principal FP symbol and the correct section-equivalence mechanism.  What is **not** yet proved is that the full Born--Janus readout/matter 4-form realizes this candidate off shell with no extra terms in the Legendre--Dirac analysis.  That remains the next hard step.

---

## 1. Source-slice geometry

Let `S` be the source manifold and let

\[
\tau:S\to\mathbb R
\]

be a regular local time label with

\[
d\tau\neq0.
\]

Let the two source readout metrics be

\[
g_+,
\qquad
g_-.
\]

Assume the same source slices `tau=const` are spacelike for both metrics on the local common-time patch.

Define the unit future normals

\[
n_\pm
\]

and induced spatial metrics

\[
q_\pm=g_\pm+n_\pm\otimes n_\pm.
\]

Let

\[
K_{\pm\,ij}
\]

be the second fundamental forms and

\[
K_\pm=q_\pm^{ij}K_{\pm\,ij}
\]

their traces.

Status: standard hypersurface geometry / `KNOWN_THEOREM`.

---

## 2. Nonlinear relative York--DeTurck vector

The difference

\[
C^i{}_{jk}
:=\Gamma[q_-]^i{}_{jk}-\Gamma[q_+]^i{}_{jk}
\]

is a `(1,2)` tensor on each source slice.

Define

\[
\boxed{
W^i=q_-^{jk}C^i{}_{jk}.
}
\]

Then `W^i` is a genuine spatial vector under the **common** source spatial Diff.

Define the covector section functional

\[
\boxed{
\chi_i^V
=-\frac12q^+_{ij}W^j.
}
\]

The factor `-1/2` is chosen so that the common flat linearization matches the previous York gauge normalization.

Status: definition.

---

## 3. Nonlinear relative CMC scalar

Define

\[
\boxed{
\chi^S
=-\frac12(K_- - K_+).
}
\]

This is a scalar under common spatial Diff and depends on the shared source foliation only through the two hypersurface embeddings/normals.

Status: definition.

The relative section equations are

\[
\boxed{
\chi^S=0,
\qquad
\chi_i^V=0.
}
\]

They state that the two readout representatives are placed in a common relative York/CMC section, not that the physical metrics are equal.

---

## 4. Linearization around the common flat fixed point

Take

\[
g_+=\eta+h_++O(2),
\qquad
g_-=\eta+h_-+O(2),
\]

on the standard `tau=t` source section.

Use the linear compensated architecture

\[
\boxed{
h_+=h,\qquad h_-=-h+2Ry.}
\]

Define

\[
\boxed{H=h-Ry.}
\]

Then

\[
\boxed{h_--h_+=-2H.}
\]

For the spatial block,

\[
\delta q_{ij}:=(q_- -q_+)_{ij}=-2H_{ij}.
\]

The linearized connection difference is

\[
C^{(1)i}{}_{jk}
=\frac12\delta^{i\ell}
(\partial_j\delta q_{\ell k}
+\partial_k\delta q_{\ell j}
-\partial_\ell\delta q_{jk}).
\]

Contracting,

\[
W^{(1)}_i
=\partial^j\delta q_{ij}
-\frac12\partial_i\delta q^j{}_j.
\]

Substituting `delta q=-2H`,

\[
W^{(1)}_i
=-2\left(
\partial^jH_{ij}
-\frac12\partial_iH^j{}_j
\right).
\]

Therefore

\[
\boxed{
\chi_i^{V(1)}
=\partial^jH_{ij}
-\frac12\partial_iH^j{}_j.
}
\]

Status: `PROVED_HERE`.

For the scalar condition, at the common time-symmetric fixed point

\[
K_+=K_-=0,
\]

and the first-order difference satisfies

\[
K_-^{(1)}-K_+^{(1)}=-2K^{(1)}[H]
\]

in the same convention as the previous fixed-normal pass.

Hence

\[
\boxed{\chi^{S(1)}=K^{(1)}[H].}
\]

Status: `PROVED_HERE` in the declared first-order convention.

---

## 5. Relative compensator variation

At fixed parent representative `h`, shift

\[
y\mapsto y+\zeta.
\]

Then

\[
\boxed{\delta_\zeta H=-R\zeta.}
\]

For the spatial part,

\[
(R\zeta)_{ij}=\partial_i\zeta_j+\partial_j\zeta_i.
\]

Therefore

\[
\begin{aligned}
\delta_\zeta\chi_i^V
&=-\partial^j(\partial_i\zeta_j+\partial_j\zeta_i)
+\frac12\partial_i[2\partial^j\zeta_j]\\
&=-\Delta\zeta_i.
\end{aligned}
\]

Thus

\[
\boxed{\delta_\zeta\chi_i^V=-\Delta\zeta_i.}
\]

Status: `PROVED_HERE`.

For the normal component, the previous explicit fixed-normal calculation gives

\[
\boxed{\delta_\zeta\chi^S=+\Delta\zeta_0}
\]

at the common flat time-symmetric point.

Status: previous/current `PROVED_HERE`.

Hence

\[
\boxed{
M_{rel}
=\begin{pmatrix}
+\Delta&0\\
0&-\Delta I_3
\end{pmatrix}
}
\]

at principal linear order.

---

## 6. Generic principal symbol

For a spatial diffeomorphism generated by `zeta^i`, the variation of the DeTurck vector has principal part

\[
\delta_\zeta W^i
=2\bigl(\Delta_L\zeta\bigr)^i+\text{lower order},
\]

where the leading symbol of the vector Laplacian is

\[
|k|^2\delta^i_j.
\]

Curvature terms are lower order.

Status: `KNOWN_THEOREM` for DeTurck/harmonic gauge linearization; normalization here gives the displayed factor.

For a normal hypersurface deformation `f`, the variation of the mean curvature has principal part

\[
\delta_fK
=-\Delta f+\text{lower order}
\]

(the Jacobi/lapse operator).

Status: `KNOWN_THEOREM`.

Therefore the combined nonlinear relative FP operator has strongly elliptic principal symbol on every common-time regular slice:

\[
\boxed{
\sigma_2(M_{rel})(k)
\sim |k|^2 I_4
}
\]

up to block sign conventions.

Status: `PROVED_HERE` at principal-symbol level.

---

## 7. Explicit source-foliated multiplier localizer

Introduce compensator coordinates

\[
y^A=(y^0,y^i)
\]

and multipliers

\[
\lambda_A=(\lambda_S,\lambda_i).
\]

The source action candidate is

\[
\boxed{
S_{sec}
=\int d\tau\,d^3\sigma\,\sqrt{q_+}
\left[
\lambda_S\chi^S(g_+,g_-;\tau)
+\lambda^i\chi_i^V(g_+,g_-;\tau)
\right].
}
\]

Status: `CONJECTURE` as the nonlinear Born--Janus section-localizer action; its principal linear block is proved.

The readout `g_-` is itself built from the same parent state and compensator by the finite Lie-series equivariant lift through the perturbative order considered.

At fixed perturbative order this is finite-jet local.

Status: previous `PROVED_HERE` for finite Lie-series locality at fixed order.

---

## 8. Why first-order Cartan/Holst matters

In second-order metric variables, `K` contains a metric time derivative and a multiplier term `lambda_S K` can look kinetic.

In first-order Cartan/Holst variables the extrinsic-curvature block is an algebraic component of the connection after the usual canonical split.

Therefore the relative CMC section condition can be imposed without introducing a second normal derivative of the spatial metric.

Status: `KNOWN_THEOREM` for first-order gravity structure; Born--Janus use `CONJECTURE` until the full 4-form Legendre transform is written.

At the principal linear fixed-normal level, the compensator enters `chi^S` through `Delta y^0`, not through `ddot y^0`.

Status: previous/current `PROVED_HERE`.

---

## 9. Local auxiliary DOF count by rank continuation

At the linear fixed point the auxiliary sector has configuration variables

\[
(y^A,\lambda_A),
\]

eight configuration variables and sixteen phase dimensions.

The primary constraints are

\[
p_{yA}\approx0,
\qquad
p_\lambda^A\approx0.
\]

Preservation yields the section equations

\[
\chi_A\approx0
\]

and the adjoint multiplier equations

\[
M_{rel}^\dagger\lambda+\cdots\approx0.
\]

When `M_rel` is invertible, these sixteen constraints form a regular second-class block.

Status: previous `PROVED_HERE` at the linear point.

By continuity of rank, there exists a neighborhood of any regular point with

\[
\det M_{rel}\neq0
\]

and no additional degeneracy in which the same second-class count persists.

Hence

\[
\boxed{\Delta N_{phys}^{sec}=0}
\]

locally on that regular nonlinear patch.

Status: `PROVED_HERE` conditional on the complete nonlinear Legendre matrix having no additional velocity block beyond the first-order structure.  Full all-order Cartan/Holst verification remains `OPEN`.

---

## 10. Naturality under source diffeomorphisms

Let

\[
f:S\to S
\]

be a source diffeomorphism.

Because the connection difference, induced metrics and mean curvatures are natural geometric objects,

\[
\boxed{
W[f^*q_-,f^*q_+]
=f^*W[q_-,q_+],
}
\]

and

\[
\boxed{
K_\pm[f^*g_\pm;f^*\tau]
=f^*K_\pm[g_\pm;\tau].
}
\]

Therefore

\[
\boxed{
\chi_A[f^*g_+,f^*g_-;f^*\tau]
=f^*\chi_A[g_+,g_-;\tau].
}
\]

Status: `PROVED_HERE` by naturality.

Thus the family of section equations is source-Diff equivariant.

---

## 11. Local equivalence of regular foliation labels

Let `tau` and `tau'` be two regular local time functions with the same time orientation and no critical points on a sufficiently small patch.

By the submersion theorem and local flow construction there exists a local diffeomorphism `f` such that

\[
\boxed{\tau'=f^*\tau.}
\]

Status: `KNOWN_THEOREM` locally.

Then if

\[
\chi_A[g_+,g_-;\tau]=0,
\]

one has

\[
\chi_A[f^*g_+,f^*g_-;\tau']=0.
\]

Therefore changing the source foliation and co-transporting the readouts maps one local section solution to another.

Status: `PROVED_HERE`.

---

## 12. Physical section-equivalence criterion

The embedding/Stueckelberg sector makes source reparametrizations gauge on the enlarged source--target description, while the parent physical gauge remains the single transported HDA/Lorentz sector.

Thus the transformation

\[
(g_+,g_-,\tau)
\mapsto
(f^*g_+,f^*g_-,f^*\tau)
\]

is a change of source representative, not a change of reduced physical state, provided `f` is compactly supported or preserves the fixed boundary data.

Hence

\[
\boxed{
P_H\delta_\tau\mathscr E_\pm=0
}
\]

for infinitesimal changes inside the regular local family.

Status: `PROVED_HERE` for the geometric section family under the embedding-gauge interpretation.

This agrees with the explicit previous `O_2` tilt identity.

---

## 13. Why fixed `tau` is still only a gauge-fixed representative

If one freezes one specific `tau` and refuses to transform it, then the action `S_sec[tau]` is invariant only under the stabilizer of `tau`.

Thus

\[
\boxed{
\texttt{fixed }\tau\texttt{ action alone }\neq\texttt{ manifest proof of full source-Diff independence.}
}

Status: `PROVED_HERE` / previous pass.

The correct statement is instead:

\[
\boxed{
\{S_{sec}[\tau]\}
\text{ is a family of gauge-fixed representatives related locally by source reparametrization.}
}
\]

Status: `PROVED_HERE` for the section equations; full equality of the complete Born--Janus actions remains `CONJECTURE` until all readout/matter terms are inserted explicitly.

---

## 14. Direct O2 consistency

At the common fixed point the present nonlinear functions reduce to the exact linear York/CMC localizer used in the earlier tilt calculation.

That calculation established

\[
\boxed{
(DH)[\delta z]R[\tau]
+H(DR)[\delta z][\tau]=0
}
\]

and therefore

\[
\boxed{P_H\delta_\tau F_\pm=0}
\]

through `O_2` in the regular configuration-only class.

Thus the explicit nonlinear localizer proposed here passes the available perturbative regression check.

Status: `PROVED_HERE` through the already-tested order.

---

## 15. Remaining Legendre--Dirac test

The unresolved point is not the principal elliptic symbol.

The unresolved point is whether, after inserting the actual nonlinear readouts and own-sheet matter 4-forms, the complete first-order action produces exactly:

\[
\boxed{
p_y\approx0,
\quad
p_\lambda\approx0,
\quad
\chi_A\approx0,
\quad
M_{rel}^\dagger\lambda+\mathcal J_A^{matter/readout}\approx0
}
\]

with no additional velocity-dependent constraint that changes the rank.

If a regular kinetic block for `y` or `lambda` appears, the localizer candidate is `REFUTED` as zero-DOF.

If the rank remains second-class and the reduced chain rule equals the known canonical parent, the localizer passes the main 4D test through the chosen perturbative order.

---

## 16. New P0

The next calculation should insert the explicit first-order Cartan/Holst source readouts and two KG sectors into

\[
S_H+S_m^+[g_+]+S_m^-[g_-]+S_{sec}
\]

and perform the quadratic/`O_2` Legendre--Dirac matrix for the auxiliary block.

The target is to prove

\[
\boxed{
\operatorname{rank}C_{aux}=16
}
\]

for the eight auxiliary configuration variables `(y^A,lambda_A)` on the regular nonzero-mode patch, with no independent homogeneous auxiliary data.

This is now a concrete finite calculation rather than an architectural question.

---

## 17. Status ledger for this pass

### `PROVED_HERE`

1. The nonlinear relative York--DeTurck vector `W^i=q_-^{jk}(Gamma_-^i{}_{jk}-Gamma_+^i{}_{jk})` is common-spatial-Diff covariant.
2. `chi_i^V=-q^+_{ij}W^j/2` linearizes to `partial^jH_ij-1/2 partial_iH`.
3. `chi^S=-(K_--K_+)/2` linearizes to the previous relative CMC scalar `K^(1)[H]` at the common time-symmetric point.
4. The compensator FP variations are `delta chi_i^V=-Delta zeta_i`, `delta chi^S=+Delta zeta_0` at the common flat point.
5. The generic principal symbol of the nonlinear relative section operator is scalar/vector Laplace type and strongly elliptic on the regular patch.
6. Naturality gives `chi_A[f^*g_+,f^*g_-;f^*tau]=f^*chi_A[g_+,g_-;tau]`.
7. Regular local foliation labels of the same orientation are locally related by source diffeomorphism.
8. Consequently the family of section equations is locally foliation-equivalent under source reparametrization.
9. The candidate reduces to the already-tested O2 York/CMC localizer and therefore passes the existing compact-support tilt regression test.

### `KNOWN_THEOREM`

1. Difference of Levi-Civita connections is a tensor.
2. Principal DeTurck variation gives a vector Laplacian.
3. Mean-curvature variation under normal deformation has Jacobi/lapse operator principal part `-Delta`.
4. Local regular time functions are equivalent by local diffeomorphism on a sufficiently small oriented patch.
5. First-order Cartan/Holst makes extrinsic-curvature variables connection/canonical variables rather than second metric time derivatives after standard split.

### `REFUTED`

1. A fixed source-foliation representative by itself proves manifest full source-Diff independence.
2. The remaining localizer problem is whether an elliptic principal symbol exists; an explicit nonlinear Laplace-type candidate now exists.

### `CONJECTURE`

1. The full Born--Janus first-order 4D action can use this nonlinear York--CMC localizer without changing the auxiliary second-class rank when readout/matter terms are included.
2. The complete family of gauge-fixed actions for different regular `tau` is physically equivalent to all perturbative orders.

### `OPEN`

1. Full quadratic/O2 Legendre--Dirac matrix after actual Cartan/Holst and two KG couplings are inserted.
2. All-order rank continuation.
3. Boundary/zero-mode/large-refoliation dependence.
4. Exact global source--target action and embedding atlas.
