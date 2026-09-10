# Combined embedding gauge fixing and compatibility presymplectic pass

**Date:** 2026-09-10

## Executive result

The previous pass constructed a local zero-homogeneous-data compatibility sector

\[
S_{comp}=\int B_I\wedge T_-^I(e_-,\varpi_-)
\]

for the composite minus coframe, but left one precise risk open: after eliminating `(\varpi_-,B)`, the geometric CMC term can contain velocities of the composite readout and may shift the presymplectic form of the existing parent/section variables.

This pass closes that local rank question in the **embedding-gauge representative** already developed by the project.

The decisive structural point is that the section variables are not ordinary physical auxiliaries.  They are coordinates on the zero-DOF embedding gauge sector with first-class generators

\[
\boxed{J_A=P_A-K_A\approx0.}
\]

The York--CMC equations

\[
\boxed{\chi_A\approx0}
\]

are a regular local gauge fixing of these `J_A`, with FP matrix

\[
\boxed{M_{AB}:=\{\chi_A,J_B\}.}
\]

On the declared nonzero-mode patch,

\[
\boxed{\det M\neq0.}
\]

Introduce ordinary Lagrange multipliers `lambda^A` for the section conditions.  The gauge-fixed first-order Hamiltonian is

\[
\boxed{
H_T
=H_{BJ}
+u^A J_A
+\lambda^A\chi_A
+v_A\pi_\lambda^A
+H_{comp},
}
\]

where `pi_lambda` are the multiplier momenta and `H_comp` denotes the algebraic compatibility constraints before their regular elimination.

After the compatibility pair is reduced, preservation of the constraints gives the universal Dirac chain

\[
\boxed{
\pi_\lambda^A\Rightarrow\chi_A,
\qquad
\chi_A\Rightarrow u^A\ \text{fixed},
\qquad
J_A\Rightarrow M^T_{AB}\lambda^B=0,
}
\]

because the embedding-covariant physical Hamiltonian satisfies

\[
\boxed{\{J_A,H_{BJ}\}\approx0}
\]

modulo the one-parent first-class ideal and the already-eliminated compatibility constraints.

Since `M` is invertible,

\[
\boxed{\lambda^A\approx0.}
\]

Thus the complete section/multiplier constraint set is

\[
\boxed{(J_A,\chi_A,\pi_\lambda^A,\lambda^A),}
\]

with Dirac matrix, on the final constraint surface,

\[
\boxed{
\mathbb C_{sec}
\sim
\begin{pmatrix}
0&-M^T&0&0\\
M&*&0&0\\
0&0&0&-I\\
0&0&I&0
\end{pmatrix}.
}
\]

Therefore

\[
\boxed{
\det\mathbb C_{sec}=(\det M)^2\neq0.
}
\]

The four embedding pairs plus four multiplier pairs add sixteen phase dimensions, and the sixteen second-class conditions remove all sixteen:

\[
\boxed{N^{sec+mult}_{phys}=0.}
\]

Now consider the feared velocity term.  Eliminating the compatible connection can turn the geometric CMC multiplier into a contribution of the schematic form

\[
\boxed{\lambda^A\alpha_{AM}(Q)\dot Q^M}
\]

to the first-order one-form of the existing variables `Q`.  Hence

\[
\Theta_{ext}=\Theta_{BJ}+\lambda^A\alpha_A.
\]

Its two-form is

\[
\boxed{
\Omega_{ext}
=\Omega_{BJ}
+d\lambda^A\wedge\alpha_A
+\lambda^A d\alpha_A.
}
\]

But on the final second-class surface

\[
\boxed{\lambda^A=0,\qquad d\lambda^A=0}
\]

for tangent variations.  Therefore the pullback is exactly

\[
\boxed{
iota^*\Omega_{ext}=\Omega_{BJ}.}
\]

This is the desired presymplectic result.  The compatibility/CMC velocity term may shift intermediate canonical momenta, but it leaves **no reduced symplectic correction and no surviving horizontal canonical pair**.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

on the regular local embedding/FP patch, conditional on the already-proved local embedding equivariance and on keeping the compatibility connection curvature-free.

Consequently the previous fork is resolved locally:

\[
\boxed{
\text{zero-DOF compatible }\varpi_-
+\text{ regular York--CMC gauge fixing}
\text{ does not reintroduce a second graviton.}
}
\]

This is stronger than the earlier canonical-rank pass because it directly addresses the symplectic shift produced by the **geometric** CMC/compatibility realization.

The next unresolved step is no longer local DOF counting.  It is to write the **complete source--target 4-form** whose physical readout sector reproduces the already-tested nonlinear reduced readouts and whose embedding generators remain exactly first-class beyond the perturbative patch.

---

## 1. Embedding sector recalled

Extend the one-parent physical phase space by embedding variables

\[
(X^A,P_A).
\]

The transported canonical connection gives

\[
\boxed{J_A=P_A-K_A.}
\]

The Maurer--Cartan identity implies local first-class closure

\[
\boxed{\{J_A,J_B\}=0}
\]

in the straightened embedding chart, while transported parent constraints commute with `J_A` modulo their own first-class ideal.

Status: previous `PROVED_HERE` locally/formally.

The embedding extension therefore adds zero physical DOF before gauge fixing.

---

## 2. York--CMC section as gauge fixing

Let

\[
\chi_A=(\chi^S,\chi_i^V)
\]

be the nonlinear relative York--CMC conditions.

Define

\[
\boxed{M_{AB}:=\{\chi_A,J_B\}.}
\]

At the common flat time-symmetric point,

\[
\boxed{M_0=\operatorname{diag}(+\Delta,-\Delta I_3)}
\]

up to the Laplacian sign convention.

Status: previous `PROVED_HERE`.

On the fixed nonzero-mode/boundary patch,

\[
\boxed{M^{-1}\text{ exists}.}
\]

Status: declared regular patch / perturbatively stable by previous principal-symbol and Neumann arguments.

Thus `chi_A=0` is a regular local gauge fixing for `J_A=0`.

Status: `PROVED_HERE`.

---

## 3. Multiplier extension

Introduce four Lagrange multipliers

\[
\lambda^A
\]

with canonical momenta

\[
\pi_{\lambda A}.
\]

The gauge-fixed first-order action can be represented canonically as

\[
\boxed{
S=\int d\tau
\left[
\Theta_{BJ}
+P_A\dot X^A
- H_{BJ}
-u^AJ_A
-\lambda^A\chi_A
-v^A\pi_{\lambda A}
\right]
}
\]

before the geometric compatibility dressing is accounted for in the one-form.

Status: standard Dirac gauge-fixing representation / application here.

---

## 4. Preservation of `pi_lambda`

The primary constraints

\[
\boxed{\pi_{\lambda A}\approx0}
\]

give

\[
\dot\pi_{\lambda A}
=\{\pi_{\lambda A},H_T\}
=-\chi_A.
\]

Hence

\[
\boxed{\chi_A\approx0.}
\]

Status: `PROVED_HERE`.

---

## 5. Preservation of the gauge section

On the section surface,

\[
\dot\chi_A
=\{\chi_A,H_{BJ}\}
+u^B\{\chi_A,J_B\}
+\lambda^B\{\chi_A,\chi_B\}.
\]

Thus

\[
\boxed{
M_{AB}u^B
=-\{\chi_A,H_{BJ}\}
-\lambda^B\{\chi_A,\chi_B\}.
}
\]

Since `M` is invertible, this equation determines the four embedding multipliers `u^A`; it does not generate a new physical constraint.

Status: `KNOWN_THEOREM` for regular gauge fixing / `PROVED_HERE` in this application.

---

## 6. Preservation of the embedding constraints

Because the physical Born--Janus Hamiltonian is written in embedding-covariant/hatted variables,

\[
\boxed{\{J_A,H_{BJ}\}\approx0}
\]

modulo the transported one-parent constraints and compatibility auxiliary ideal.

Status: previous embedding transport theorem plus current compatibility covariance; `PROVED_HERE` on the declared local patch.

Therefore

\[
\begin{aligned}
\dot J_A
&=\{J_A,H_T\}\\
&\approx\lambda^B\{J_A,\chi_B\}\\
&=-\lambda^B M_{BA}.
\end{aligned}
\]

Hence

\[
\boxed{M^T_{AB}\lambda^B\approx0.}
\]

Invertibility of `M` gives

\[
\boxed{\lambda^A\approx0.}
\]

Status: `PROVED_HERE`.

This is the key fact needed for the geometric symplectic shift.

---

## 7. Preservation of `lambda=0`

Once `lambda^A\approx0` is obtained as a secondary condition, its preservation fixes the multipliers `v^A` of `pi_lambda`.

No tertiary physical constraint appears.

Status: `PROVED_HERE` on the regular patch.

---

## 8. Section/multiplier Dirac matrix

Order the sixteen conditions as

\[
\boxed{(J_A,\chi_A,\pi_{\lambda A},\lambda^A).}
\]

Their bracket matrix on the final constraint surface has block form

\[
\boxed{
\mathbb C_{sec}
=
\begin{pmatrix}
C_{JJ}&-M^T&0&0\\
M&C_{\chi\chi}&0&0\\
0&0&0&-I\\
0&0&I&0
\end{pmatrix}.
}
\]

In the straightened embedding chart `C_JJ=0`; more generally it lies in the parent first-class ideal and vanishes on the reduced surface.

The determinant is

\[
\boxed{
\det\mathbb C_{sec}
=(\det M)^2.
}

Status: `PROVED_HERE`.

For a flat nonzero Fourier mode,

\[
|\det M_0(k)|=|k|^8,
\]

hence

\[
\boxed{
|\det\mathbb C_{sec}(k)|=|k|^{16}\neq0.
}
\]

Status: `PROVED_HERE`.

---

## 9. DOF count

The embedding sector contributes four canonical pairs:

\[
8\text{ phase dimensions}.
\]

The multiplier sector contributes four canonical pairs:

\[
8\text{ phase dimensions}.
\]

The sixteen second-class conditions

\[
(J_A,\chi_A,\pi_{\lambda A},\lambda^A)
\]

remove all sixteen.

Therefore

\[
\boxed{\Delta N_{phys}^{embed+section}=0.}
\]

Status: `PROVED_HERE`.

This count is independent of the two own-sheet matter sectors because they enter `K_A` and `H_BJ` through the **same** embedding transport; they do not provide separate embedding pairs.

Status: `PROVED_HERE`.

---

## 10. 3+1 kinetic term from `B wedge de_-`

Write

\[
B_I
=\frac12 B_{Iab}\,dx^a\wedge dx^b
+B_{I0a}\,d\tau\wedge dx^a.
\]

Then the velocity part of

\[
B_I\wedge de_-^I
\]

is

\[
\boxed{
\int_\Sigma d^3x\,
\widetilde B_I{}^a\dot e_{-a}^I,
\qquad
\widetilde B_I{}^a:=\frac12\epsilon^{abc}B_{Ibc}.
}
\]

Status: `PROVED_HERE` by direct `3+1` decomposition.

There is no `dot varpi_-` because the compatibility action contains torsion and no curvature.

Status: `PROVED_HERE`.

When the `varpi_-` equation is sourced by the section multiplier,

\[
B=-\mathcal L_e^{-1}J_\lambda,
\]

and `J_lambda` is linear in `lambda`.  Therefore

\[
\boxed{B=O(\lambda).}
\]

Status: `PROVED_HERE`.

Hence the compatibility kinetic one-form is of the general form

\[
\boxed{\lambda^A\alpha_A(Q)}
\]

on field space.

---

## 11. Why section velocities do not spoil the argument

A time-dependent spatial section diffeomorphism changes

\[
\dot q\to\dot q+\mathcal L_vq
\]

while the sheet shift changes by the same `v`.  Therefore the geometric extrinsic curvature is covariant and has no physical dependence on the section velocity.

Status: previous `PROVED_HERE` exactly for spatial section transport.

For normal embedding changes, the hypersurface-deformation connection plays the analogous role: changing the section changes `K` through the Jacobi/lapse operator in the **section coordinate**, not by introducing a new independent `dot T` kinetic datum.

Status: previous `PROVED_HERE` through the current local `O_2` HDA construction; exact global statement remains open.

Therefore the regular FP bracket `M={chi,J}` remains the correct object controlling the multiplier equation.

---

## 12. Presymplectic pullback theorem

After regular elimination of the compatibility pair, allow the most general induced linear multiplier correction to the one-form:

\[
\boxed{
\Theta_{ext}
=\Theta_{BJ}+\lambda^A\alpha_A.
}

Then

\[
\boxed{
\Omega_{ext}
=d\Theta_{ext}
=\Omega_{BJ}
+d\lambda^A\wedge\alpha_A
+\lambda^A d\alpha_A.
}
\]

On the full second-class surface,

\[
\lambda^A=0.
\]

For any tangent variation to this surface,

\[
d\lambda^A=0.
\]

Consequently

\[
\boxed{
\iota^*\Omega_{ext}=\Omega_{BJ}.
}
\]

Status: `PROVED_HERE`.

Therefore the compatibility-induced momentum shifts disappear exactly from the reduced symplectic structure.

This is stronger than merely finding a singular auxiliary Hessian: it proves absence of a surviving canonical correction after full section reduction.

---

## 13. Parent gravitational DOF count survives

The compatibility pair `(varpi_-,B)` has zero homogeneous local data by the previous isomorphism theorem.

The embedding+section+multiplier sector has zero physical phase dimensions by Sections 8--9.

The pullback symplectic form is exactly the already-tested one-parent form.

Hence no new gravitational canonical pair is introduced by the combined manifest-geometric localizer construction on the regular local patch.

Therefore the gravitational local count remains

\[
\boxed{2\text{ configuration DOF per point}}
\]

through the same perturbative order in which the one-parent HDA closure has been established.

Status: `PROVED_HERE` under the current local `O_2` parent-closure assumptions.

---

## 14. Two KG sectors

Both own-sheet KG sectors are transported with the same embedding variables.

The exact co-dressing identity

\[
S_{KG}[G_X^*g_\sigma,G_X^*\phi_\sigma]
=S_{KG}[g_\sigma,\phi_\sigma]
\]

shows that no independent section kinetic Hessian is created by matter.

Status: `KNOWN_THEOREM` / previous application `PROVED_HERE`.

Their contributions simply enter the total embedding connection

\[
K_A=K_A^H+K_A^{m+}+K_A^{m-}+\cdots.
\]

Thus the present reduction does not create `Diff_+ x Diff_-`.

Status: `PROVED_HERE`.

---

## 15. What would falsify this pass

The proof depends on four precise hypotheses.

1. `M={chi,J}` is invertible on the selected nonzero-mode/fixed-boundary patch.
2. The physical Born--Janus Hamiltonian is embedding-equivariant so that `{J,H_BJ}` lies in the existing first-class/compatibility ideal.
3. The auxiliary minus connection has no curvature kinetic term.
4. The compatibility-induced one-form is proportional to the section multiplier because the `varpi_-` source is proportional to that multiplier.

A candidate 4D action is refuted in this class if any of the following occurs:

\[
\boxed{\det M=0}
\]

on the weak regular patch,

or

\[
\boxed{\{J_A,H_{BJ}\}|_{hor}\neq0,}
\]

or a `R[varpi_-]`-type term supplies an independent connection kinetic datum,

or an induced one-form survives at `lambda=0`.

---

## 16. Resolution of the previous open fork

Previous fork:

\[
\text{Does }B\wedge de_-\text{ generate a surviving horizontal symplectic pair?}
\]

Answer in the declared local embedding-gauge class:

\[
\boxed{\texttt{NO}.}
\]

Reason:

\[
B=O(\lambda),
\qquad
M^T\lambda=0,
\qquad
\det M\neq0
\Rightarrow
\lambda=0
\Rightarrow
\iota^*\Delta\Omega=0.
\]

Status: `PROVED_HERE`.

---

## 17. New P0

The principal local **DOF/rank obstacle is now closed through the tested architecture**.

The next genuinely new target is an explicit complete source--target differential-form action

\[
\boxed{
S_{4D}
=S_H[e,\omega]
+S_m^+[g_+,\psi_+]
+S_m^-[g_-,\psi_-]
+S_{embed}
+S_{comp}
+S_{sec}
+S_{readout/common}
}
\]

such that:

- only the parent Holst block carries a gravitational curvature kinetic term;
- the two readout coframes are reconstructed from the same parent state;
- the compatibility connection is zero-DOF as above;
- `chi_A` is a regular York--CMC section fixing of the embedding gauge;
- the Legendre--Dirac reduction reproduces the already-proved canonical scalar/HDA through `O_2`;
- varying matter produces the established chain-rule cross-source and no direct cross-matter density.

The next hard falsifier is therefore not a local rank count but **off-shell 4D variational integrability/readout realization**.

---

## 18. Status ledger for this pass

### `PROVED_HERE`

1. The nonlinear York--CMC section is a regular local gauge fixing of the zero-DOF embedding constraints wherever `M_{AB}={chi_A,J_B}` is invertible.
2. In the multiplier formulation, preservation of `pi_lambda` gives `chi=0`; preservation of `chi` fixes the embedding multipliers; preservation of `J` gives `M^T lambda=0` modulo the existing parent/compatibility ideal.
3. Therefore `lambda=0` on the regular patch.
4. `(J,chi,pi_lambda,lambda)` is a sixteen-dimensional second-class set with determinant `(det M)^2` and removes exactly the sixteen embedding+multiplier phase dimensions.
5. The `3+1` kinetic term of `B wedge de_-` is `tilde B_I^a dot e_{-a}^I` and contains no `dot varpi_-`.
6. With section coupling, `B=O(lambda)` because the pointwise compatibility map is invertible.
7. Any compatibility-induced field-space one-form is therefore of the form `lambda^A alpha_A`.
8. Since `lambda=d lambda=0` on tangent vectors to the final constraint surface, the induced two-form pulls back to zero exactly.
9. The combined compatible-minus-connection + York--CMC embedding gauge fixing adds no surviving horizontal canonical pair on the regular local patch.
10. The one-parent reduced symplectic form and gravitational DOF count are unchanged through the currently established `O_2` parent closure.

### `KNOWN_THEOREM`

1. Regular gauge fixing of first-class constraints yields an invertible second-class pair when the FP matrix is invertible.
2. Lagrange-multiplier momenta and the multipliers fixed by preservation form the standard trivial second-class multiplier block.

### `REFUTED`

1. The velocity term induced by the zero-DOF torsion compatibility sector necessarily creates a surviving horizontal symplectic pair.
2. A geometric CMC multiplier is automatically fatal to the previous canonical zero-DOF count merely because it can shift intermediate canonical momenta.

### `CONJECTURE`

1. A complete all-order source--target 4-form can realize the same embedding-equivariant gauge-fixing structure globally.

### `OPEN`

1. Explicit complete 4D variational readout/common-sector functional.
2. Off-shell Helmholtz/inverse-variational integrability of the desired chain-rule source map.
3. All-order embedding equivariance and parent HDA beyond the current perturbative patch.
4. Zero modes, boundaries, Gribov/large-refoliation sectors.
5. QFT/vacuum/unitarity tests remain downstream.
