# Auxiliary Legendre--Dirac rank with one Holst parent and two KG sectors

**Date:** 2026-09-10

## Executive result

This pass performs the finite calculation left open by the nonlinear York--CMC localizer note: does inserting the **one-pair Holst parent plus two independent minimally coupled Klein--Gordon sectors** generate an auxiliary kinetic block for the relative section variables `(y^A,lambda_A)`, or does the desired zero-DOF second-class rank survive?

On the already-declared regular nonzero-mode/common-time patch, and under the architecture already required by one-parent covariance, the answer is:

\[
\boxed{
\text{AUXILIARY LEGENDRE--DIRAC RANK THROUGH }O_2:\ \mathrm{PASS}.
}
\]

The essential reason is stronger than a flat-background accident.

The `y^A` dependence that comes from moving the parent state to the York/CMC section is a **parameter-dependent canonical gauge transport**.  Therefore it can change the symplectic potential only by a term **linear** in `dot y^A`,

\[
\boxed{
\Theta(U_{-y}z)\frac{d}{d\tau}(U_{-y}z)
=\Theta(z)\dot z+\mathscr K_A(z,y)\dot y^A+\frac{dF}{d\tau}.
}
\]

It cannot generate a regular `dot y^A dot y^B` Hessian.

For each KG sector, the outer common gauge lift must co-transport the matter field with its metric.  Exact diffeomorphism covariance gives

\[
\boxed{
S_{KG}[G_y^*g,G_y^*\phi]=S_{KG}[g,\phi]
}
\]

modulo the fixed boundary prescription.  Thus the pure frame part of `y` produces no independent matter kinetic term.  In an undressed canonical chart the same statement appears as an additional term linear in `dot y`, whose coefficient is the KG diffeomorphism/Hamiltonian constraint current.

The first-order Holst parent behaves in the same way: a parameter-dependent parent gauge transformation contributes only its canonical generator to the one-form and hence only linearly in `dot y`.

The nonlinear York--CMC section term is instantaneous in the canonical variables.  Its derivative with respect to the section descriptor is the elliptic FP operator

\[
\boxed{
M_{AB}=D_y\chi_A,
}
\]

with flat common principal block

\[
\boxed{
M_0=
\operatorname{diag}(+\Delta,-\Delta I_3)
}
\]

(up to the sign convention for `Delta`).

Therefore the full auxiliary velocity Hessian is zero:

\[
\boxed{
\frac{\partial^2L}{\partial\dot y^A\partial\dot y^B}
=\frac{\partial^2L}{\partial\dot y^A\partial\dot\lambda_B}
=\frac{\partial^2L}{\partial\dot\lambda_A\partial\dot\lambda_B}=0.
}
\]

The eight primary constraints may be written

\[
\boxed{
\varphi_A:=p_{yA}-\mathscr K_A(z,y)\approx0,
\qquad
\pi^A_\lambda:=p_\lambda^A\approx0.
}
\]

Preservation gives eight secondaries,

\[
\boxed{
\chi_A(z,y)\approx0,
}
\]

and

\[
\boxed{
\eta_A
=M^\dagger_{AB}\lambda^B+\mathcal V_A
\approx0,
}
\]

where `mathcal V_A` is a combination of the transported parent equations/constraints and lower-order readout terms.  It does not alter the principal bracket with `p_lambda`.

The principal second-class brackets are

\[
\boxed{
\{\varphi_A,\chi_B\}
=-M_{BA}+\text{lower order},
\qquad
\{\pi_\lambda^A,\eta_B\}
=-M^\dagger_{BA}.
}
\]

For the sixteen constraints `(varphi,chi,pi_lambda,eta)`, the principal Dirac matrix therefore has determinant

\[
\boxed{
\det\mathbb C_{aux}
=|\det M|^4
}
\]

independently of the starred lower-order cross blocks.  At the common flat point,

\[
\det M_0\sim |k|^8,
\]

hence

\[
\boxed{
\det\sigma(\mathbb C_{aux})(k)
\sim |k|^{32}\neq0
\qquad(k\neq0).
}
\]

Thus the auxiliary rank is sixteen and

\[
\boxed{
16\text{ auxiliary phase dimensions}
-16\text{ second-class constraints}
=0\text{ auxiliary physical phase dimensions}.
}
\]

The two KG sectors do not change this conclusion.  They alter `mathscr K_A`, `mathcal V_A`, and lower-order coefficients in `M`, but do not create a quadratic auxiliary velocity Hessian when the required metric/matter co-transport is respected.  For sufficiently weak deformation of a regular patch,

\[
M=M_0+\delta M
\]

remains invertible by the usual bounded-inverse/Neumann criterion.

This closes the **auxiliary rank question through the same local `O_2` regime** already used for the parent HDA calculation.

It does **not** yet prove that an arbitrary manifest 4D Cartan/Holst ansatz has this structure.  It gives a hard diagnostic for the 4D action: after its `3+1` split it must reduce, up to a parameter-dependent canonical transformation, to the rank pattern derived here.  If its KG/readout coupling generates a nondegenerate `dot y^2` block, or if its section FP block loses ellipticity, that candidate is refuted.

---

## 1. Canonical first-order parent used in the rank test

After the standard Holst torsion/simplicity reduction on a regular canonical patch, write schematically

\[
\boxed{
S_H
=\int d\tau\int_\Sigma
\left[
\frac1{\kappa\gamma}E^a_i\dot A_a^i
-NC_H-N^aD_a-\Lambda^iG_i
\right].
}
\]

Status: `KNOWN_THEOREM` for the standard Holst/Ashtekar--Barbero canonical form; the Born--Janus architecture uses only this one gravitational canonical pair.

No second Einstein--Hilbert/Holst kinetic block is introduced.

Status: architectural requirement / previous `PROVED_HERE` count.

Let

\[
z=(A,E;\phi_+,\Pi_+;\phi_-,\Pi_-)
\]

denote the parent variables before section localization.

---

## 2. The two canonical KG sectors

For each sheet `sigma=+,-`, the canonical KG action in its own induced spatial metric is

\[
\boxed{
S_{KG,\sigma}
=\int d\tau d^3x
\left[
\Pi_\sigma\dot\phi_\sigma
-N_\sigma\mathcal H_\sigma
-N_\sigma^i\mathcal H_{i\sigma}
\right],
}
\]

with

\[
\boxed{
\mathcal H_\sigma
=\frac{\Pi_\sigma^2}{2\sqrt{q_\sigma}}
+\frac{\sqrt{q_\sigma}}2
\left(q_\sigma^{ij}\partial_i\phi_\sigma\partial_j\phi_\sigma
+m_\sigma^2\phi_\sigma^2\right),
}
\]

\[
\boxed{
\mathcal H_{i\sigma}
=\Pi_\sigma\partial_i\phi_\sigma.
}
\]

Status: `KNOWN_THEOREM` / standard minimally coupled KG canonical decomposition.

`N_sigma,N_sigma^i` are not independent gravitational lapses/shifts: they are the sheet descriptors obtained from the single parent descriptor through the already-constructed pull-over map.

Status: Born--Janus completion architecture; descriptor closure through the tested order is previous `PROVED_HERE`.

---

## 3. Section coordinate as a parameter-dependent canonical transport

Let

\[
U_y
\]

be the local canonical parent gauge transport from the reference York/CMC section along the four section coordinates `y^A`.

Define the sectioned parent state

\[
\boxed{s=U_{-y}z.}
\]

Status: definition on the regular local gauge patch.

Because `U_y` is canonical, there exists locally a generating boundary functional `F` and a Hamiltonian connection `mathscr K_A` such that

\[
\boxed{
\Theta(s)\dot s
=\Theta(z)\dot z
+\mathscr K_A(z,y)\dot y^A
+\frac{dF}{d\tau}.
}
\]

Status: `KNOWN_THEOREM` for parameter-dependent canonical transformations; application to this section map is `PROVED_HERE` locally.

Therefore

\[
\boxed{
\frac{\partial^2L}{\partial\dot y^A\partial\dot y^B}=0
}
\]

for the gauge-transport contribution exactly.

Status: `PROVED_HERE`.

At the reference section,

\[
\boxed{
\mathscr K_A(0,z)=C_A^{tot}(z)
}
\]

up to the chosen Gauss/spatial representative, where the total parent generators contain the Holst and both KG contributions.

Status: `PROVED_HERE` at leading connection order from the canonical gauge transport.

For the normal coordinate the previous HDA calculation gives

\[
\boxed{
\mathscr K_T[\epsilon]
=C_{tot}[\epsilon]
+\frac12D_{tot}\!\left[
q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)
\right]
+O(T^2),
}
\]

modulo Gauss and the same boundary prescription.

Status: previous `PROVED_HERE`.

---

## 4. Exact matter co-dressing lemma

For a minimally coupled scalar,

\[
S_{KG}[g,\phi]
=-\frac12\int\sqrt{-g}
\left(g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi+m^2\phi^2\right)d^4x.
\]

Let `G_y` be the common parent spacetime gauge lift.  Then

\[
\boxed{
S_{KG}[G_y^*g,G_y^*\phi]
=S_{KG}[g,\phi]
}
\]

for compact-support transformations or fixed transformed boundary data.

Status: `KNOWN_THEOREM` / diffeomorphism covariance, applied here exactly.

This holds separately for `sigma=+` and `sigma=-` even though their physical readout metrics differ.

Therefore the **outer pure-frame lift** of the two readouts does not generate a physical `y` dependence or an auxiliary kinetic Hessian.

Status: `PROVED_HERE`.

If one uses undressed matter variables instead, the parameter-dependent canonical change of matter variables produces only the one-form term

\[
\boxed{
\mathscr K_A^{m,\sigma}\dot y^A,
}
\]

where, at the reference section,

\[
\mathscr K_0^{m,\sigma}[\epsilon]=H_\sigma^m[\epsilon],
\qquad
\mathscr K_i^{m,\sigma}[v^i]=D_\sigma^m[v^i].
\]

Status: `PROVED_HERE` from the canonical generator of KG diffeomorphisms.

Again this is linear, not quadratic, in `dot y`.

---

## 5. What would go wrong without matter co-transport

If one changes a metric by a finite gauge lift but leaves its matter field inert, then

\[
S_{KG}[G_y^*g,\phi]
\]

is not equal off shell to the original KG action.  Expanding the pulled metric can generate spurious terms involving time derivatives of the gauge descriptor.

This is precisely the wrong variable choice for the one-parent equivariant readout.

Therefore:

\[
\boxed{
\texttt{REFUTED as an admissible completion step: dress }g_\sigma\texttt{ by the section Diff while keeping }\phi_\sigma\texttt{ inert and then infer auxiliary DOF from the resulting Hessian.}
}
\]

The correct test must either co-dress metric and matter or use the canonically equivalent hatted matter variables.

---

## 6. Nonlinear York--CMC section block

Use the section functions from the previous pass,

\[
\boxed{
\chi_i^V
=-\frac12q^+_{ij}q_-^{kl}
\left(\Gamma[q_-]^j{}_{kl}-\Gamma[q_+]^j{}_{kl}\right),
}
\]

\[
\boxed{
\chi^S=-\frac12(K_- -K_+).
}
\]

Let

\[
\boxed{M_{AB}:=D_y\chi_A.}
\]

At the common flat time-symmetric point,

\[
\boxed{
M_0=
\begin{pmatrix}
+\Delta&0\\
0&-\Delta I_3
\end{pmatrix}.
}
\]

Status: previous `PROVED_HERE`.

At generic weak regular data,

\[
\boxed{M=M_0+\delta M}
\]

where the principal symbol remains scalar/vector Laplace type and curvature, extrinsic-curvature, matter-dressed descriptor and nonlinear readout effects are lower-order/small-coefficient deformations on the chosen patch.

Status: `PROVED_HERE` at principal-symbol level; smallness is a declared local perturbative assumption.

---

## 7. No descriptor time derivative in the section FP principal block

The exact first variation of mean curvature under a hypersurface deformation with normal descriptor `f` has Jacobi/lapse form

\[
\boxed{
\delta_fK
=-\Delta f+\text{zeroth/first spatial derivative terms},
}
\]

and a tangential deformation gives a spatial Lie derivative.

Status: `KNOWN_THEOREM`.

Thus the FP derivative of the CMC condition depends on spatial derivatives of the section descriptor, not on `dot y`.

Similarly the DeTurck/York vector variation is a vector spatial Laplacian plus lower-order terms.

Status: `KNOWN_THEOREM` / previous `PROVED_HERE` normalization.

At second perturbative order the HDA composition of two normal section displacements produces a tangential descriptor

\[
q^{ij}(N\partial_jM-M\partial_jN),
\]

again involving spatial derivatives only.

Status: `KNOWN_THEOREM` HDA / application `PROVED_HERE`.

Therefore the section functional remains instantaneous in the canonical section coordinates through the tested `O_2` construction.

Status: `PROVED_HERE` in the current perturbative canonical class.

---

## 8. Auxiliary first-order Lagrangian

After the parameter-dependent canonical transformation, the relevant auxiliary dependence has the universal form

\[
\boxed{
L_{aux}
=\mathscr K_A(z,y)\dot y^A
+\lambda^A\chi_A(z,y)
-L_{0,aux}(z,y),
}
\]

where `L_{0,aux}` contains no `dot y` or `dot lambda` and any residual `y` dependence is instantaneous.

Equivalently the total first-order action may be written

\[
\boxed{
S
=\int d\tau
\left[
\Theta(z)\dot z
+\mathscr K_A\dot y^A
-H_{tot}(z,y)
+\lambda^A\chi_A(z,y)
\right].
}
\]

The exact sign of `mathscr K_A` depends on whether `s=U_{-y}z` or `U_yz`; all rank statements below are sign independent.

Status: `PROVED_HERE` for the canonical section-transport class.

---

## 9. Auxiliary velocity Hessian

Since `mathscr K_A` is independent of `dot y` and `lambda` has no derivative,

\[
\boxed{
W_{aux}
:=
\frac{\partial^2L}
{\partial(\dot y,\dot\lambda)^2}
=0_{8\times8}.
}
\]

Status: `PROVED_HERE`.

Thus there are eight auxiliary primary constraints.

Define

\[
\boxed{
\varphi_A
:=p_{yA}-\mathscr K_A(z,y)\approx0,
}
\]

\[
\boxed{
\pi_\lambda^A:=p_\lambda^A\approx0.
}
\]

Status: `PROVED_HERE`.

The vanishing Hessian is not itself the zero-DOF theorem; the secondary constraint rank must still be checked.

---

## 10. First secondary block

Preservation of `pi_lambda` gives

\[
\dot\pi_\lambda^A
=\{\pi_\lambda^A,H_T\}
\approx-\chi_A.
\]

Therefore

\[
\boxed{\chi_A\approx0}
\]

are four secondary constraints.

Status: `PROVED_HERE`.

Their bracket with the section-momentum primaries is

\[
\boxed{
\{\varphi_A,\chi_B\}
=-\nabla_A^{(y)}\chi_B
}
\]

where the covariant derivative includes the Hamiltonian connection terms induced by `mathscr K_A`.

At principal spatial order this is exactly

\[
\boxed{
\{\varphi_A,\chi_B\}
=-M_{BA}+\text{lower order}.
}
\]

Status: `PROVED_HERE`.

---

## 11. Second secondary block

Preservation of `varphi_A` gives

\[
\boxed{
\eta_A
:=\mathcal V_A(z,y)
+M^\dagger_{AB}\lambda^B
+\text{lower-order }\lambda\text{ terms}
\approx0.
}
\]

Here `mathcal V_A` is the covariant derivative of the transported canonical Hamiltonian along the section direction.

Because the `y` transport is generated by the single parent gauge algebra, `mathcal V_A` is a combination of transported parent constraints/equations on the one-parent constraint surface through the order where that algebra has already been checked.

Status: `PROVED_HERE` through the current local `O_2` HDA patch; no all-order claim.

For the auxiliary rank, the decisive derivative is independent of that detail:

\[
\boxed{
\{\pi_\lambda^A,\eta_B\}
=-M^\dagger_{BA}+\text{lower order}.
}
\]

Status: `PROVED_HERE`.

Thus `eta_A=0` fixes `lambda_A` uniquely on the same regular FP patch, modulo the already-existing parent first-class constraints.

---

## 12. Exact block-determinant lemma

Order the sixteen auxiliary constraints as

\[
\boxed{
(\varphi_A,\chi_A,\pi_\lambda^A,\eta_A).
}
\]

At the principal auxiliary level their antisymmetric bracket matrix has the form

\[
\mathbb C_{aux}
=
\begin{pmatrix}
* & -M^T & 0 & A\\
M & * & 0 & B\\
0 & 0 & 0 & -M^\dagger\\
-A^T & -B^T & M & *
\end{pmatrix},
\]

where the stars and `A,B` may contain lower-order field-dependent terms.

The special zero column coupling of `pi_lambda` to `(varphi,chi)` follows because `varphi` and `chi` are independent of `p_lambda,lambda` before `eta` is imposed.

If `M` is invertible, the lower-right `(pi_lambda,eta)` block is invertible.  Its inverse has vanishing `eta-eta` block.  Hence the Schur complement generated by the `A,B` columns does not modify the `(varphi,chi)` block determinant.

Therefore

\[
\boxed{
\det\mathbb C_{aux}
=(\det M)^2(\det M^\dagger)^2
=|\det M|^4
}
\]

for real fields/operators with the fixed elliptic boundary realization.

Status: `PROVED_HERE`.

This is stronger than a principal-symbol argument: within the stated block structure, invertibility of `M` is sufficient for full auxiliary second-class rank even in the presence of the starred cross terms.

---

## 13. Flat Fourier witness

On the common flat time-symmetric patch and a nonzero spatial Fourier mode `k`, take

\[
\Delta\mapsto-|k|^2.
\]

Then the four FP eigenvalues have magnitude `|k|^2` and

\[
\boxed{|\det M_0(k)|=|k|^8.}
\]

Therefore

\[
\boxed{
|\det\mathbb C_{aux}(k)|
=|k|^{32}
\qquad(k\neq0).
}
\]

Status: `PROVED_HERE`.

Thus the auxiliary matrix has rank sixteen mode by mode away from the fixed zero/boundary sector.

---

## 14. Perturbative stability of the rank

Let

\[
M=M_0+\delta M.
\]

If the chosen functional realization satisfies

\[
\boxed{
\|M_0^{-1}\delta M\|<1,
}
\]

then

\[
M^{-1}
=(I+M_0^{-1}\delta M)^{-1}M_0^{-1}
\]

exists by the Neumann series.

Status: `KNOWN_THEOREM`.

Therefore the full auxiliary second-class rank persists throughout a sufficiently weak regular neighborhood of the common reference point.

Status: `PROVED_HERE` in that perturbative neighborhood.

The two KG stress tensors may change `delta M` through the state-dependent descriptor/readout coefficients, but cannot change this conclusion continuously until an elliptic eigenvalue crosses zero.

Status: `PROVED_HERE` under the same regular/common-time assumptions.

---

## 15. Auxiliary DOF count

There are eight auxiliary configuration fields,

\[
(y^A,\lambda_A),
\]

hence sixteen auxiliary phase-space dimensions.

The sixteen constraints

\[
(\varphi_A,\chi_A,\pi_\lambda^A,\eta_A)
\]

are second-class wherever `M` is invertible.

Therefore

\[
\boxed{
N^{aux}_{phase,phys}
=16-16=0.
}
\]

Equivalently

\[
\boxed{N^{aux}_{config,phys}=0.}
\]

Status: `PROVED_HERE` on the regular patch.

No scalar, vector or TT homogeneous auxiliary datum is added.

---

## 16. The two KG sectors do not secretly add a relative gauge pair

The two KG variables remain independent canonical sectors:

\[
\{\phi_+,\Pi_-\}=0,
\qquad
\{\phi_-,\Pi_+\}=0.
\]

Their common section transport contributes additively to the connection generator,

\[
\boxed{
\mathscr K_A
=\mathscr K_A^H
+\mathscr K_A^{m+}
+\mathscr K_A^{m-}
+\mathscr K_A^{FP/readout}.
}
\]

Status: `PROVED_HERE` by additivity of the canonical one-form/generators.

There is still only one section coordinate `y^A` and one parent descriptor.  No independent `y_+^A,y_-^A` are introduced.

Thus this rank PASS does not recreate `Diff_+ x Diff_-`.

Status: `PROVED_HERE`.

---

## 17. Chain-rule source after elimination

Solving the section constraints gives

\[
\boxed{y_*(z)=M^{-1}S+\cdots.}
\]

The local action reduced on the second-class graph therefore contains the same nonlocal section response as the previous canonical parent.

Differentiating the graph gives

\[
\boxed{
Dy_*[\delta z]
=M^{-1}\left(DS[\delta z]-(DM[\delta z])y_*\right)+\cdots.
}
\]

Status: previous/current `PROVED_HERE`.

Hence the inverse FP operator appearing in the Born--Janus cross-source remains a **Dirac-reduction chain rule**, not an independent propagating field.

Status: `PROVED_HERE`.

---

## 18. Hard falsifier for a manifest 4D action

Any proposed source--target Cartan/Holst 4-form intended to realize this canonical parent must pass the following `3+1` test.

After field redefinitions/canonical transvections, its auxiliary velocity Hessian must have no regular `dot y^2` or `dot lambda^2` block, and the resulting primary/secondary constraints must contain an invertible pair equivalent to

\[
\boxed{
\{\varphi_A,\chi_B\}\sim-M_{BA},
\qquad
\{\pi_\lambda^A,\eta_B\}\sim-M^\dagger_{BA}.
}
\]

If instead

\[
\boxed{
\operatorname{rank}
\frac{\partial^2L}{\partial\dot y^A\partial\dot y^B}>0
}
\]

in a direction not removed by an independently demonstrated first-class identity, the candidate is `REFUTED` as the minimal zero-DOF section completion.

Likewise, if `M` loses invertibility on the local weak-field nonzero-mode patch, the candidate fails the regular local test.

---

## 19. What this pass does and does not establish

### Established

The **actual one-Holst + two-KG canonical content** does not obstruct the zero-DOF York/CMC auxiliary sector through the current `O_2` local construction.  The rank is sixteen and stable on a sufficiently weak regular patch.

### Not established

This is not yet the complete manifestly 4D Born--Janus action.  In particular, not yet proved are:

- an explicit all-component Cartan/coframe formula for both readouts before `3+1` splitting;
- equality of the candidate 4D symplectic potential with the canonical section-transformed one beyond the tested perturbative order;
- global/zero-mode/boundary rank;
- all-order parent HDA;
- QFT consistency.

The next P0 is now narrower: construct the **4D differential-form representative whose `3+1` split realizes exactly the canonical one-form `Theta+mathscr K_A dy^A` and the nonlinear York--CMC section functions above**.

---

## 20. Status ledger for this pass

### `PROVED_HERE`

1. A parameter-dependent canonical parent gauge transport produces a term linear in `dot y` and no regular `dot y^2` Hessian.
2. Exact metric+KG co-dressing removes the outer pure-frame `y` dependence of each minimally coupled KG action; in an undressed canonical chart it reappears only as the corresponding canonical gauge-generator one-form term.
3. The one Holst parent likewise contributes only its existing canonical gauge generator to the section-transport connection.
4. The nonlinear York--CMC section FP block is instantaneous through the tested `O_2` canonical construction and has `M_0=diag(+Delta,-Delta I_3)` at the common flat point.
5. The auxiliary Hessian in `(dot y,dot lambda)` vanishes in the admissible canonical section chart.
6. The eight primaries are `varphi_A=p_yA-mathscr K_A` and `pi_lambda^A=p_lambda^A`.
7. Their preservation gives `chi_A` and `eta_A=M^dagger lambda+V_A`.
8. The sixteen-constraint Dirac matrix has determinant `|det M|^4` in the stated block structure.
9. On a nonzero flat Fourier mode, `|det C_aux|~|k|^32`, so the auxiliary rank is sixteen.
10. The auxiliary sector carries zero physical phase/configuration DOF on the regular patch.
11. Two independent KG sectors change only the total section connection and lower-order coefficients; they do not create a second section coordinate or a second Diff gauge group.
12. Eliminating the section auxiliaries reproduces the inverse-FP chain-rule response rather than a new propagating source field.

### `KNOWN_THEOREM`

1. Standard Holst/Ashtekar--Barbero first-order canonical form after regular torsion/simplicity reduction.
2. Standard canonical KG Hamiltonian and momentum densities.
3. Diffeomorphism covariance of minimally coupled KG theory.
4. Parameter-dependent canonical transformation adds the Hamiltonian connection linearly to the symplectic potential.
5. Jacobi/lapse operator principal part for mean-curvature variation.
6. Neumann bounded-inverse criterion.

### `REFUTED`

1. In an admissible one-parent completion, one may dress a sheet metric by the section Diff while leaving the corresponding matter field inert and then interpret the resulting spurious gauge-velocity Hessian as physical auxiliary dynamics.
2. The two independent KG sectors necessarily spoil the zero-DOF section-localizer rank already at quadratic/`O_2` order.

### `CONJECTURE`

1. There exists a manifest source--target Cartan/Holst differential-form action whose `3+1` split is canonically equivalent to the rank pattern proved here through `O_2` and ultimately all orders.

### `OPEN`

1. Explicit 4D differential-form representative for `Theta+mathscr K_A dy^A`.
2. All-order nonlinear readout/coframe formula in that representative.
3. Zero/boundary/Gribov sectors where `M` can lose invertibility.
4. All-order parent HDA and global rank.
