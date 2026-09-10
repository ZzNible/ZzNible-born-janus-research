# Mixed mass–spin HDA residual: polarization corollary and boundary frontier

**Date:** 2026-09-10

## Executive result

The previous pass isolated the candidate mixed residual

\[
\mathcal R_{mj}[N,M]
:=P_H\left(
\{C[N],C[M]\}_D
-D[q^{ij}(N\partial_jM-M\partial_jN)]
\right)_{mj}
\]

for an odd mass/configuration direction `m` and an even spin/momentum direction `j`.

A new explicit component calculation of this **local bulk `O(mj)` coefficient is not needed**: it is already contained in the reference-leaf second-order PASS proved at commit

`2f094b6d689f6d2f2c85569197a1f6c325355825`.

The reason is polarization.

Let `V_ref` be the tangent space of the declared regular local completion class:

1. nonzero-mode fixed-boundary FP patch;
2. one parent ADM/Holst gravitational pair;
3. physical spatial readouts configuration-only on the reduced slice;
4. two independent canonical KG sectors;
5. descriptor pull-over from the same parent spacetime vector;
6. closure-independent reference-leaf equivariant extension;
7. fixed zero/boundary prescription;
8. no direct cross-matter density and no new canonical pair.

The previous theorem proves for **every** allowed first-order tangent `X in V_ref`

\[
\boxed{
\mathcal O_2^{ref}[N,M;X]=0
}
\]

modulo Gauss/spatial Diff and the fixed structure-function representative.

Status: previous `PROVED_HERE`.

Because `O_2^{ref}` is the homogeneous quadratic coefficient of the scalar-bracket defect around the common reference point, define its polarization

\[
\boxed{
\mathcal B_2^{ref}[N,M;X,Y]
:=\frac12\left(
\mathcal O_2^{ref}[X+Y]
-\mathcal O_2^{ref}[X]
-\mathcal O_2^{ref}[Y]
\right).
}
\]

For all `X,Y in V_ref`, each term on the right vanishes. Therefore

\[
\boxed{
\mathcal B_2^{ref}[N,M;X,Y]=0.
}
\]

Status: `PROVED_HERE`.

Now take

\[
X=X_m
\]

to be any allowed local mass/Coulomb-like configuration tangent, and

\[
Y=X_j
\]

to be any allowed local spin/current-like momentum tangent. For the two-parameter first-order perturbation

\[
\delta z=mX_m+jX_j,
\]

the quadratic defect expands as

\[
\mathcal O_2^{ref}[mX_m+jX_j]
=m^2\mathcal O_{mm}
+2mj\mathcal B_{mj}
+j^2\mathcal O_{jj}.
\]

Hence

\[
\boxed{
\mathcal R_{mj}^{bulk}[N,M]
=2\mathcal B_2^{ref}[N,M;X_m,X_j]
=0.
}
\]

Status: `PROVED_HERE` **for the regular local nonzero-mode fixed-boundary reference-leaf class**.

This remains true when the spin direction is primarily a momentum/extrinsic-curvature tangent rather than a spatial-metric tangent. The second-order theorem was explicitly not restricted to time-symmetric perturbations: it included non-time-symmetric parent normal transport and the full FP descriptor/lift repair. The assumption

\[
q_\sigma=q_\sigma(Q)
\]

means only that the **physical spatial readout itself** has no horizontal momentum dependence. It does not forbid the parent tangent `X_j` from having `delta P != 0`, nor does it remove momentum dependence from reconstructed `K_sigma` or normal descriptors.

Status: `PROVED_HERE` as a scope inference from the hypotheses of the previous theorem.

Therefore the mixed mass–spin compatibility pass and the old general `O_2` HDA theorem fit together consistently:

\[
\boxed{
\text{compatibility block contributes zero reduced symplectic defect}
}
\]

and

\[
\boxed{
\text{the remaining local bulk }O(mj)\text{ scalar/HDA coefficient also vanishes}.}
\]

Status: previous/current `PROVED_HERE`.

So the proposed local quantity `R_mj` is **not a new independent P0 falsifier** inside the already-tested function space.

\[
\boxed{
\texttt{REFUTED: the compact-support/nonzero-mode }O(mj)\texttt{ coefficient is an untested new obstruction.}
}
\]

The important limitation is global.

The physical Kerr mass and angular-momentum directions are asymptotic charge/Coulomb modes. Schematically,

\[
h_M\sim \frac{M}{r},
\qquad
K_J\sim \frac{J}{r^3},
\]

and their ADM charges live in surface terms. These directions are **not** automatically elements of the fixed-boundary/nonzero-mode function space for which the local `O_2` theorem was proved.

Thus one may not conclude

\[
\boxed{\mathcal R_{MJ}^{global}=0}
\]

from the local polarization theorem alone.

Status: `PROVED_HERE` as scope control.

The mixed Kerr test has therefore exposed not a new local bulk problem but the precise missing sector of the existing theorem:

\[
\boxed{
\text{zero modes + ADM boundary generators + corners/asymptotic orientation}.
}
\]

This is a useful reduction of the research frontier.

---

## 1. Why polarization is legitimate

Let the full residual be expanded around the reference configuration `z_0`:

\[
\mathfrak R[z_0+\epsilon X]
=\epsilon\mathfrak R_1[X]
+\epsilon^2\mathcal O_2[X]
+O(\epsilon^3).
\]

The coefficient `O_2[X]` is homogeneous quadratic in the first tangent together with the corresponding second Taylor jets of the fixed smooth readout/descriptor construction.

For a smooth two-parameter family

\[
z(m,j)=z_0+mX_m+jX_j+O(m^2,mj,j^2),
\]

the mixed coefficient is precisely the symmetric bilinear polarization of the second Fréchet derivative:

\[
\boxed{
\partial_m\partial_j\mathfrak R|_0
=D^2\mathfrak R_{z_0}[X_m,X_j].
}
\]

Status: `KNOWN_THEOREM` for smooth Fréchet/Taylor expansion; application here `PROVED_HERE`.

The reference-leaf `O_2` theorem is an identity on the declared tangent class, not a result for one specially chosen TT direction. Therefore its polarization vanishes identically.

---

## 2. The mass and spin directions do not violate the local hypotheses

A local mass-like direction may be represented by a scalar/Coulomb configuration perturbation with compact support or fixed-boundary representative:

\[
X_m=(\delta Q_m,\delta P_m,\delta\psi_m),
\]

with generally `delta Q_m != 0`.

A local spin-like direction may be chosen with

\[
X_j=(\delta Q_j,\delta P_j,0),
\]

where in a convenient exterior/spatial gauge the leading physical spin information is carried primarily by `delta P_j`, `K_j`, and the normal/shift sector.

The configuration-only readout condition is

\[
D_Pq_\sigma|_{phys}=0,
\]

not

\[
\delta P=0.
\]

Status: `PROVED_HERE` as a distinction already established in the Kerr/JSG passes.

Hence `X_j` remains an allowed parent tangent of the local second-order theorem.

---

## 3. Blockwise interpretation

The old `O_2` theorem decomposed the residual as

\[
\mathcal O_2
=\mathcal O_{matter}
+\mathcal O_{cross}
+\mathcal O_{grav,sympl}
+\mathcal O_{descriptor}
+\mathcal O_{lift}.
\]

Each block vanished independently in the declared class.

Status: previous `PROVED_HERE`.

Polarization therefore yields the stronger statement that the **mixed coefficient of each block** also vanishes:

\[
\boxed{
\mathcal B_{matter}(X_m,X_j)=0,
}
\]

\[
\boxed{
\mathcal B_{cross}(X_m,X_j)=0,
}
\]

\[
\boxed{
\mathcal B_{grav,sympl}(X_m,X_j)=0,
}
\]

\[
\boxed{
\mathcal B_{descriptor}(X_m,X_j)=0,
}
\]

\[
\boxed{
\mathcal B_{lift}(X_m,X_j)=0.
}
\]

Status: `PROVED_HERE`.

This is important because it shows there is no hidden cancellation requiring a special equality between a mass and spin coefficient: each structural source of the local second-order defect is already absent in the general theorem.

---

## 4. Compatibility sector cannot reopen the result

The mixed Cartan compatibility pass proved

\[
\iota^*\Omega_{comp}=0
\]

exactly on the final regular graph.

Status: previous `PROVED_HERE`.

Therefore the reduced Dirac/Poisson tensor relevant to the old `O_2` theorem is unchanged by activating the mixed compatible connection.

Thus there is no extra term of the form

\[
\Delta\{C[N],C[M]\}_{comp,mj}
\]

after reduction.

Status: `PROVED_HERE`.

This closes a possible loophole in applying the polarization theorem after the Cartan compatibility sector is switched on.

---

## 5. What the theorem does not say about exact Kerr

The exact Kerr family has nontrivial asymptotic charges and is not a compact-support perturbation family.

Moreover the standard ADM Hamiltonian is differentiable only after the appropriate boundary term is included:

\[
H_{ADM}[N,N^i]
=\int_\Sigma(NC+N^iC_i)+Q_{\partial\Sigma}[N,N^i].
\]

Status: `KNOWN_THEOREM`.

For asymptotic time translations and rotations,

\[
Q_{\partial\Sigma}=E_{ADM},\quad J_{ADM},\ldots
\]

and these are precisely the observables carrying the JSG grading in the previous passes.

Therefore the global mixed test must be formulated on the **differentiable total generator including its boundary/corner term**, not only on the bulk scalar density.

Status: `PROVED_HERE` as the correct next formulation.

---

## 6. Correct next boundary residual

For allowed asymptotic descriptors `\xi,\eta`, define the differentiable one-parent generator

\[
\boxed{
\mathcal H[\xi]
=\mathcal C_{bulk}[\xi]+Q_\partial[\xi].
}
\]

The correct global closure test is

\[
\boxed{
\mathfrak R_\partial[\xi,\eta]
:=
\{\mathcal H[\xi],\mathcal H[\eta]\}_D
-\mathcal H[[\xi,\eta]_{SD}]
-K_\partial(\xi,\eta),
}
\]

where `K_partial` denotes any allowed boundary central/cocycle term fixed by the chosen asymptotic phase space.

Status: `KNOWN_THEOREM` structure for differentiable constrained generators; precise Born–Janus application `CONJECTURE` until the asymptotic phase space is fixed.

The next Kerr/JSG question is whether the oriented sheet readout and opposite-normal/source-target reconstruction preserve this total generator relation through the `M x J` sector.

This is genuinely not contained in the old fixed-boundary theorem.

---

## 7. First genuinely new local bulk order

Once all second-order polarizations are included, the first not-yet-proved local bulk coefficient is cubic:

\[
\boxed{\mathcal O_3^{ref}.}
\]

Mixed Coulomb/current channels first become new local tests through terms such as

\[
M^2J,
\qquad
MJ^2,
\]

or, more generally, the trilinear polarization

\[
D^3\mathfrak R[X,Y,Z].
\]

Status: `PROVED_HERE` as perturbative-order bookkeeping.

Thus there are now two distinct P0 continuations, which must not be conflated:

- **global second order:** zero/boundary/corner extension, especially ADM/JSG `M J`;
- **local bulk third order:** `O_3` closure in the reference-leaf configuration-only class.

The boundary route is logically prior for claiming a Kerr/JSG completion; the cubic route is logically prior for claiming an all-order local bulk theory.

Status: `PROVED_HERE` as scope ordering.

---

## 8. Status ledger for this pass

### `PROVED_HERE`

1. Polarization of the general local `O_2` PASS forces every allowed mixed bilinear coefficient to vanish.
2. In particular the local nonzero-mode/fixed-boundary odd-mass × even-spin coefficient satisfies `R_mj^bulk=0`.
3. A momentum-dominated spin tangent is allowed by the theorem; configuration-only refers to the readout `q_sigma(Q)`, not to the parent tangent.
4. The zero-DOF compatibility connection cannot reopen the mixed result because its pulled-back symplectic form vanishes.
5. The physical Kerr `M,J` directions lie partly in the asymptotic charge sector and are outside the proven fixed-boundary scope.
6. The correct global test must use differentiable total generators including ADM/corner terms.
7. The first genuinely untested local bulk order is `O_3`.

### `KNOWN_THEOREM`

1. Polarization identity for a homogeneous quadratic map / second Fréchet derivative.
2. ADM differentiable generators require boundary charges under asymptotically nontrivial descriptors.

### `REFUTED`

1. The compact-support/nonzero-mode `O(mj)` scalar residual is a new independent obstruction not already covered by the local `O_2` theorem.
2. A fresh brute-force local component calculation of the same coefficient can provide logically new information within the identical hypotheses.

### `CONJECTURE`

1. The global ADM/JSG total-generator relation closes through the exact Kerr mixed `M J` boundary sector in the source-target completion.
2. The local reference-leaf scalar algebra closes at `O_3`.

### `OPEN`

1. Total differentiable boundary generator including source-target orientation and any corner cocycle.
2. Explicit `M J` boundary/corner closure.
3. `O_3` bulk HDA residual and its trilinear decomposition.
4. BMS/radiating extension.

---

## 9. Updated P0

Do **not** spend the next pass recomputing the already-vanishing compact-support `R_mj` coefficient component by component.

The next useful calculation should instead be one of:

\[
\boxed{
\text{A. ADM/Holst boundary generator + JSG orientation at }O(MJ)
}
\]

or

\[
\boxed{
\text{B. the first new local bulk obstruction }\mathcal O_3^{ref}.
}
\]

For the project goal of a completion useful to Janus/Kerr, route A is the more immediate continuation because it tests the exact sector excluded by the fixed-boundary `O_2` theorem.
