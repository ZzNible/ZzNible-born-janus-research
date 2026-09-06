# HDA obstruction to a frozen common metric and the elliptic second-class repair

**Date:** 2026-09-06

## Aim

The previous pass found a useful spatial benchmark in which the common TT sector is determined elliptically,

\[
C^{TT}\sim \Delta^{-1}J_C^{TT},
\]

with no independent common TT momentum.  This pass asks whether such a field can itself be an unreduced gauge-carrying metric variable in a theory with one full hypersurface-deformation algebra (HDA).

The answer is **no if its normal deformation is frozen**.  However, a local second-class graph constraint can repair the problem: the common field may have no independent canonical pair while still acquiring the required normal transformation from consistency of the graph constraint.  This sharpens the surviving Born--Janus architecture.

---

## 1. Linearized HDA witness

Around a flat spatial background, the standard hypersurface-deformation algebra gives, for two normal deformations with lapses `N,M`,

\[
[\delta_N,\delta_M]=\delta_{\beta},
\qquad
\beta^i=\delta^{ij}(N\partial_jM-M\partial_jN).
\]

Status: `KNOWN_THEOREM`.

Let `C_{ij}` be the common spatial metric perturbation.  Because it carries the diagonal spatial Diff, at the flat background

\[
\delta_\beta C_{ij}=2\partial_{(i}\beta_{j)}.
\]

Assume instead that the putative common auxiliary is frozen under every normal deformation,

\[
\delta_N C_{ij}=0
\quad\text{for all }N.
\]

Then

\[
[\delta_N,\delta_M]C_{ij}=0.
\]

But choose, for example,

\[
N=1,\qquad M=\frac12(x^1)^2.
\]

Then

\[
\beta^1=x^1,\qquad \beta^{2,3}=0,
\]

and therefore

\[
\delta_\beta C_{11}=2\partial_1\beta_1=2\neq0.
\]

Contradiction.

Hence

\[
\boxed{
\text{a field carrying the spatial metric gauge transformation cannot be invariant under all normal deformations in a one-HDA realization.}
}
\]

Status: `PROVED_HERE`.

This immediately refutes the interpretation of the previous purely spatial elliptic common benchmark as an **unreduced full-Diff parent metric variable** if its Hamiltonian action is simply zero.

---

## 2. Canonical version of the obstruction

Suppose `C` is introduced with canonical momentum `P_C` and the scalar generator has no `P_C` dependence, so that strongly

\[
\{C,H[N]\}=0.
\]

Then the commutator of two Hamiltonian gauge transformations on `C` is zero.  A standard HDA would require instead

\[
\{C,\{H[N],H[M]\}\}
\sim
\{C,D[\beta]\}
=\mathcal L_\beta C
\]

plus the inhomogeneous background term in perturbation variables.  The explicit flat witness above makes the mismatch nonzero.

Thus a common metric-like field with `P_C=0` may be nondynamical, but it **cannot remain normally frozen** if it participates in the one spacetime Diff.

Status: `PROVED_HERE` under the stated ADM-like assumptions.

---

## 3. The correct zero-DOF mechanism: a graph auxiliary

The obstruction does **not** imply that a common field must carry an independent propagating pair.

Consider an enlarged phase space consisting of the true parent variables `z` plus an auxiliary canonical pair `(C,P_C)`.  Impose

\[
\chi_1=P_C\approx0,
\qquad
\chi_2=C-F[z]\approx0.
\]

Then

\[
\{\chi_1,\chi_2\}=-1
\]

in the simplest finite-dimensional normalization.  The two constraints are second-class and remove exactly the auxiliary pair.

Status: `PROVED_HERE`.

Let the extended Hamiltonian be

\[
H_{ext}=H[z]+u_C P_C.
\]

Preservation of `\chi_2` gives

\[
0\approx \dot\chi_2
=u_C-\{F[z],H[z]\},
\]

hence

\[
\boxed{u_C=\{F,H\}.}
\]

Therefore

\[
\boxed{
\dot C=u_C=\{F[z],H[z]\},
}
\]

exactly the evolution of the composite `F[z]`.

The auxiliary common field has **no independent Cauchy datum** but still transforms nontrivially under the scalar/Hamiltonian generator.

Status: `PROVED_HERE`.

This is the key repair of the frozen-common HDA obstruction.

---

## 4. Local elliptic graph constraint and nonlocal reduced readout

To avoid putting a nonlocal `F=A^{-1}J` directly into the fundamental action, use the local graph constraint

\[
\chi_2=\mathcal A C-J[z]\approx0,
\]

where `A` is a local spatial differential operator, elliptic and invertible on the chosen physical/horizontal sector after boundary conditions.

Together with

\[
\chi_1=P_C\approx0,
\]

one has schematically

\[
\{\chi_1,\chi_2\}=-\mathcal A.
\]

On the sector where `A` is invertible, the pair is second-class and removes `(C,P_C)`.

Solving gives

\[
\boxed{C=\mathcal A^{-1}J[z].}
\]

Thus a **local constrained parent** can generate a pseudodifferential/nonlocal reduced common readout.

Status: `PROVED_HERE` under invertibility/boundary assumptions.

This is precisely the mechanism needed to reconcile:

- the finite-jet same-slice no-go;
- the appearance of `\Delta^{-1}` in the gauge connection/reflection;
- the requirement of no additional common canonical pair.

---

## 5. Consistency fixes the normal response

Assume for clarity that `A` can depend on the parent state `z` but not on `P_C`.  Preservation of

\[
\chi_2=\mathcal A[z]C-J[z]
\]

gives

\[
0\approx \dot\chi_2
=\mathcal A\,u_C
+(\dot{\mathcal A})C
-\dot J.
\]

Therefore

\[
\boxed{
u_C
=\mathcal A^{-1}
\left(\dot J-(\dot{\mathcal A})C\right).
}
\]

The normal transformation is generically nonzero and nonlocal **after reduction**, even though the constraint itself is local.

This is exactly what the HDA witness requires: `C` must not be frozen, but it need not have an independent momentum mode.

Status: `PROVED_HERE`.

---

## 6. Gauge kernel versus physical invertibility

A subtlety is essential.  If `C` carries diagonal spatial Diff, a covariant elliptic operator cannot generally be invertible on the complete symmetric-tensor space because gauge directions belong to a kernel or must be treated with gauge fixing.

The correct statement is therefore not

\[
\mathcal A^{-1}:\mathrm{Sym}^2\to\mathrm{Sym}^2
\]

on the full space, but invertibility on a chosen horizontal/reduced sector, or invertibility modulo gauge and boundary zero modes.

For the TT benchmark,

\[
\mathcal A_{TT}\sim-\Delta
\]

is invertible after excluding the harmonic/boundary kernel.

The gauge part is handled by the first-class spatial Diff; the physical common part can be second-class auxiliary.

Status: `PROVED_HERE` as the correct constraint-counting distinction.

---

## 7. Relation to the gauge connection `Q`

A standard way to construct a horizontal splitting is to choose a gauge-fixing operator `L` and gauge generator `K`.  The Faddeev--Popov-type operator is

\[
\mathcal M=L K.
\]

Where `M` is invertible with the declared boundary prescription,

\[
\boxed{Q=\mathcal M^{-1}L}
\]

satisfies

\[
QK=I.
\]

The reflection

\[
\Gamma=2KQ-I
\]

therefore contains the same inverse elliptic operator produced by the second-class reduction.

This gives a concrete bridge:

\[
\boxed{
\text{local gauge/graph equations}
\longrightarrow
\mathcal M^{-1}
\longrightarrow
Q
\longrightarrow
\Gamma
\longrightarrow
T_+-T_-.
}
\]

Status: `PROVED_HERE` at the linear operator level.

The reflection theorem itself has been separately formalized in Lean; its current CI status must be checked before attaching `kernel-checked` to the new file.

---

## 8. Important correction to the naive nonlinear-integrability target

At a fixed background `z_0` with `F(z_0)=z_0`, the linear reflection may be written

\[
DF_{z_0}=2P_{V,z_0}-I.
\]

Away from the fixed point, however,

\[
DF_z:T_z\mathcal C\to T_{F(z)}\mathcal C.
\]

A formula such as

\[
DF_z=2K_zQ_z-I
\]

implicitly identifies the source and target tangent spaces and is therefore **not the geometrically correct generic nonlinear ansatz**.

For a Diff-equivariant map one instead requires

\[
DF_z\,K_z(\xi)=K_{F(z)}(\xi).
\]

Thus the earlier differential condition

\[
(D\Gamma[h])k=(D\Gamma[k])h
\]

is a valid necessary condition only after choosing an explicit common trivialization/ambient linear chart and identifying the relevant tangent spaces.  It must not be promoted to an intrinsic universal condition on the raw `2KQ-I` formula.

Status: `PROVED_HERE` (type/geometric-domain correction).

This matters because a nonlinear local slice reflection can be integrable even though the naive same-tangent projector field has nonzero connection curvature.

---

## 9. Surviving nonlinear construction target

The minimal architecture now has a more precise form.

1. A true parent gravitational phase space `z` with one first-class Diff/HDA.
2. Auxiliary common/soldering variables allowed only as zero-DOF graph variables.
3. Local constraints of the form
   \[
   \mathcal A[z]C-J[z]=0
   \]
   whose physical inverse is elliptic/pseudodifferential after boundary conditions.
4. Consistency fixes the auxiliary normal response; `C` is not frozen.
5. The reduced gauge connection `Q` and reflection `Gamma` emerge after solving the constraints.
6. The two metric readouts are functions on the **same reduced phase space**.

This is much narrower than an arbitrary bimetric action and avoids the two-independent-EH problem by construction.

---

## 10. Decisive next calculation

The next P0 test is no longer merely to write an elliptic `C` equation.  One must construct a scalar constraint `H[N]` on the extended local parent and verify, with the second-class pair included, that

\[
\boxed{
\{H[N],H[M]\}_D
=D[\beta(N,M;z)]
}
\]

with the correct single HDA and no tertiary constraint that fixes the lapse or adds a second propagating spin-2 pair.

Three failure modes are now sharply separated:

- `F1`: `P_C,chi_C` fail to remain purely second-class and generate extra modes;
- `F2`: preservation of `chi_C` fixes the physical lapse rather than only the auxiliary multiplier;
- `F3`: the Dirac bracket of two scalar constraints develops an obstruction not proportional to the diagonal spatial Diff/Gauss constraints.

A proof of any of these under minimal assumptions would be a strong no-go.  Passing all three would give the first genuine local constrained skeleton of the one-parent Born--Janus completion.

---

## Claim-status summary

- `KNOWN_THEOREM`: linearized HDA `[delta_N,delta_M]=delta_beta`.
- `PROVED_HERE`: a gauge-carrying common metric perturbation cannot be frozen under all normal deformations in a one-HDA realization; explicit flat witness given.
- `REFUTED`: the purely spatial elliptic common benchmark, interpreted as an unreduced full-Diff metric variable with zero normal response, is a complete parent mechanism.
- `PROVED_HERE`: a second-class graph pair `(P_C, C-F[z])` removes the auxiliary pair while forcing `C` to follow the parent dynamics.
- `PROVED_HERE`: a local elliptic graph constraint can produce a nonlocal reduced readout `C=A^{-1}J` without adding a canonical pair, modulo gauge/boundary kernels.
- `PROVED_HERE`: the required nonzero normal response is fixed by graph-constraint preservation.
- `PROVED_HERE`: `Q=(LK)^{-1}L` supplies the inverse operator needed by the linear reflection when the FP-type operator is invertible.
- `PROVED_HERE`: `DF_z` maps `T_z` to `T_{F(z)}`; the naive nonlinear same-tangent formula `DF_z=2K_zQ_z-I` is not intrinsically valid away from a fixed point.
- `OPEN`: closure of one scalar/Hamiltonian constraint under the Dirac bracket for the local elliptic graph parent.
