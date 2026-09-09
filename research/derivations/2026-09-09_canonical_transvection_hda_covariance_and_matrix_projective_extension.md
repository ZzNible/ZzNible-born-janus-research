# Canonical transvection HDA covariance and matrix projective extension

**Date:** 2026-09-09

## Executive result

The homogeneous projective construction has now been reduced exactly and shown to generate the isotropic source map through a matter-dependent momentum transvection.  The next question was whether this transvection itself creates a new nonhomogeneous scalar-bracket obstruction.

There is an exact answer.

Let a parent first-class constraint set `(C_0,D_{0i})` satisfy the standard hypersurface-deformation algebra on a regular patch.  Let

\[
\boxed{
G=\int d^3x\,T(x)F(x)
}
\]

be a well-defined phase-space generator, with `T` a spatial scalar clock coordinate and `F` a spatial scalar density.  Define the canonical automorphism

\[
\boxed{U:=e^{\operatorname{ad}_G},\qquad \operatorname{ad}_G A:=\{A,G\}.}
\]

Then

\[
\boxed{
C:=UC_0,\qquad D_i:=UD_{0i}
}
\]

is first class **exactly**, because canonical transformations preserve Poisson brackets.

If `G` is spatial-Diff invariant, then

\[
\boxed{UD_{0i}=D_{0i}}
\]

(up to the usual boundary assumptions), and the transformed scalar bracket is

\[
\boxed{
\{C[N],C[M]\}
=D\!\left[(Uq^{ij})(N\partial_jM-M\partial_jN)\right].
}
\]

On the physical reference slice `T=0`, the transformation is the identity on the physical configuration variables while shifting the clock/gauge momentum by `-F`:

\[
\boxed{
U\Pi|_{T=0}=\Pi-F.
}
\]

Therefore the projective matter source reaction `h -> h-h_v` can be implemented as a **constraint-normal canonical transvection** with

\[
\boxed{F=h_v|_{v=1}.}
\]

This proves an important conditional statement:

> **If** the pre-transvection parent constraints with the selected physical slice readouts close, then the projective source transvection cannot spoil the HDA; its complete nonhomogeneous bracket contribution is a canonical image of the old one.

In particular, any perturbative HDA PASS already established for a base reference-leaf parent is inherited to the same perturbative order after the transvection, provided the entire constraint set and structure functions are transformed consistently.

This does **not** by itself prove the existence of the required base first-class parent.  It removes the projective source reaction itself as an independent scalar-bracket obstruction.

The note also constructs a natural anisotropic/matrix generalization of the FLRW projective extension.  For positive spatial metrics define the relative positive endomorphism `Omega` by

\[
q_-=\Omega^Tq_+\Omega.
\]

Set

\[
Y=I-\Omega^{-1},\qquad
E(v)=(I-vY)^{-1},
\]

and

\[
\boxed{
q_-(v)=E(v)^Tq_+E(v).
}
\]

Then `q_-(0)=q_+`, `q_-(1)=q_-`, and at the physical slice

\[
\boxed{
A:=E_vE^{-1}|_{v=1}=\Omega-I.
}
\]

For minimally coupled matter,

\[
\boxed{
h_v
=-\sqrt{q_-}\,S^i{}_j(\Omega^j{}_i-\delta^j{}_i).}
\]

Thus the normal gravitational source becomes

\[
\boxed{
h-h_v
=\sqrt{q_-}\left[\rho+S^i{}_j(\Omega^j{}_i-\delta^j{}_i)\right].}
\]

The isotropic case `Omega=omega I` reduces exactly to

\[
\sqrt q[\rho+(\omega-1)S].
\]

This gives a concrete 3x3 matrix candidate for the anisotropic extension of the projective normal source reaction.  The full spatial-stress pullback, Diff-equivariant construction of `Omega`, and nonlocal normal-weight completion remain `OPEN`.

---

## 1. Parent HDA setup

Assume a regular canonical parent with scalar and spatial momentum constraints

\[
\boxed{C_0[N],\qquad D_0[\xi].}
\]

Assume

\[
\boxed{
\{D_0[\xi],D_0[\eta]\}
=D_0[[\xi,\eta]],
}
\]

\[
\boxed{
\{D_0[\xi],C_0[N]\}
=C_0[\mathcal L_\xi N],
}
\]

and

\[
\boxed{
\{C_0[N],C_0[M]\}
=D_0[\beta_0(N,M)],
}
\]

with

\[
\boxed{
\beta_0^i(N,M)
=q^{ij}(N\partial_jM-M\partial_jN).
}
\]

Status: `KNOWN_THEOREM` / standard HDA assumption for the base parent.

No statement is made here that the currently sought Janus parent has already been constructed exactly.  This section is a conditional theorem about the projective transvection.

---

## 2. Exact canonical automorphism theorem

Let

\[
\boxed{
U=e^{\operatorname{ad}_G},
\qquad
\operatorname{ad}_GA:=\{A,G\}.
}
\]

For every pair of phase-space functionals,

\[
\boxed{
\{UA,UB\}=U\{A,B\}.
}
\]

Status: `KNOWN_THEOREM` / canonical transformations are Poisson automorphisms.

Define

\[
\boxed{
C[N]:=U C_0[N],
\qquad
D[\xi]:=U D_0[\xi].
}
\]

Then

\[
\boxed{
\{C[N],C[M]\}
=U D_0[\beta_0(N,M)].
}
\]

Status: `PROVED_HERE` by direct application of the automorphism theorem.

Since the smearing fields are external descriptors and `U` acts only on phase-space variables,

\[
\boxed{
U D_0[q^{ij}w_j]
=D[(Uq^{ij})w_j],
\qquad
w_j:=N\partial_jM-M\partial_jN.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\{C[N],C[M]\}
=D[(Uq^{ij})(N\partial_jM-M\partial_jN)].
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus the HDA is preserved exactly, with the canonically transformed spatial structure metric.

---

## 3. Spatial-Diff invariant transvection

Take

\[
\boxed{
G=\int d^3x\,T F
}
\]

with

- `T` a spatial scalar;
- `F` a scalar density of weight one.

Then `TF` is a scalar density and

\[
\boxed{
\{D_0[\xi],G\}=0
}
\]

for compact support or standard boundary conditions.

Status: `KNOWN_THEOREM` / spatial covariance of the integral; `PROVED_HERE` in the declared tensor weights.

Therefore

\[
\boxed{UD_0[\xi]=D_0[\xi].}
\]

Status: `PROVED_HERE`.

Hence the spatial momentum constraint can remain unchanged while the scalar is transvected.

---

## 4. Adapted clock momentum shift on the physical slice

Use local adapted variables with

\[
\boxed{\{T(x),\Pi(y)\}=\delta(x,y).}
\]

Assume `F` is independent of `T,Pi` on the selected slice chart.

Then

\[
\{\Pi(x),G\}=-F(x).
\]

Higher commutators contain at least one explicit factor of `T` if `F` has nontrivial self-brackets but no `T,Pi` dependence.

Status: `PROVED_HERE`.

Therefore on

\[
\boxed{T=0}
\]

one has exactly

\[
\boxed{
U\Pi=\Pi-F.
}
\]

Status: `PROVED_HERE`.

For any physical configuration variable `Q` commuting with `T`,

\[
\{Q,G\}=T\{Q,F\},
\]

so

\[
\boxed{UQ|_{T=0}=Q.}
\]

Status: `PROVED_HERE`.

Thus the transvection changes the constraint-normal momentum while leaving the physical slice configuration readouts unchanged.

---

## 5. Exact source reaction from a direct own-sheet base block

Suppose locally the base scalar contains

\[
\boxed{C_0=\Pi+h+\cdots}
\]

with `h` the direct own-sheet matter Hamiltonian density and the ellipsis denoting the other parent blocks.

Status: adapted local form / conditional setup.

Choose

\[
\boxed{F=h_v|_{v=1}.}
\]

Then on `T=0`,

\[
\boxed{
UC_0
=\Pi+h-F+\cdots
}
\]

because all higher terms from repeated brackets with `G` carry at least one factor of `T` on the slice under the declared adapted-coordinate assumptions.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
C|_{T=0}
=\Pi+h-h_v+\cdots.
}
\]

Status: `PROVED_HERE`.

This is exactly the source reaction obtained independently from the Dirac/Legendre reduction.

Status: `PROVED_HERE` consistency check.

---

## 6. Why the scalar-bracket correction from the transvection cannot be an independent anomaly

Expand to first order in an infinitesimal canonical generator `G`:

\[
C=C_0+\{C_0,G\}+O(G^2).
\]

Then

\[
\begin{aligned}
\delta_G\{C_0[N],C_0[M]\}
={}&\{\{C_0[N],G\},C_0[M]\}\\
&+\{C_0[N],\{C_0[M],G\}\}.
\end{aligned}
\]

By Jacobi,

\[
\boxed{
\delta_G\{C_0[N],C_0[M]\}
=\{\{C_0[N],C_0[M]\},G\}.
}
\]

Status: `PROVED_HERE`.

Therefore the transvection correction is exactly the canonical variation of the already-existing right-hand side of the HDA.

It cannot generate an independent scalar-bracket residue if the complete constraint set is transformed consistently.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the perturbative version of Section 2.

---

## 7. Perturbative inheritance theorem

Suppose the base constraints close through order `epsilon^n`:

\[
\boxed{
\{C_0[N],C_0[M]\}
-D_0[\beta_0(N,M)]
=O(\epsilon^{n+1}).
}
\]

Let `U` be a regular canonical transformation with a perturbative expansion on the same patch.

Then

\[
\boxed{
\{UC_0[N],UC_0[M]\}
-U D_0[\beta_0(N,M)]
=O(\epsilon^{n+1}).
}
\]

Status: `PROVED_HERE` because `U` is linear on the residual and regular order by order.

Therefore every established reference-leaf HDA PASS is inherited to the same tested order after the projective transvection, if the momentum constraint and structure functions are transformed consistently.

Status: `PROVED_HERE` conditional on the scope of the earlier PASS.

In particular, the transvection does not reopen a previously closed second-order HDA residual by itself.

Status: `PROVED_HERE`.

---

## 8. What this does NOT prove

The theorem does not establish that the pre-transvection direct own-sheet parent `C_0` exists globally or closes exactly.

Status: `OPEN`.

It also does not prove that the chosen `F` is a globally Diff-equivariant local density for the full Born--Janus readout.

Status: `OPEN`.

Therefore the conclusion is deliberately conditional:

\[
\boxed{
\texttt{PROVED_HERE: projective canonical transvection is HDA-covariant and cannot be the source of a new bracket anomaly once a base first-class parent is given.}
}
\]

The remaining obstruction must lie in the base physical readout/constraint itself or in the existence/covariance of the generator.

---

## 9. Positive spatial relative endomorphism

Let `q_+` and `q_-` be positive-definite spatial metrics on the same tangent space.

Define the positive `q_+`-self-adjoint endomorphism

\[
\boxed{
L:=q_+^{-1}q_-
}
\]

and its positive square root

\[
\boxed{
\Omega:=L^{1/2}.
}
\]

Status: `KNOWN_THEOREM` / positive square root of a positive self-adjoint endomorphism.

Because `Omega` is `q_+` self-adjoint,

\[
\boxed{
q_-=\Omega^Tq_+\Omega.
}
\]

Status: `PROVED_HERE`.

In the isotropic case,

\[
q_-=\omega^2q_+,
\]

so

\[
\boxed{\Omega=\omega I.}
\]

Status: `PROVED_HERE`.

---

## 10. Matrix projective interpolation

Define

\[
\boxed{
Y:=I-\Omega^{-1}
}
\]

and, on a regular interval where `I-vY` is invertible,

\[
\boxed{
E(v):=(I-vY)^{-1}.
}
\]

Status: definition.

Then

\[
\boxed{E(0)=I}
\]

and

\[
\boxed{
E(1)=(I-Y)^{-1}=\Omega.
}
\]

Status: `PROVED_HERE`.

Define the off-slice spatial metric readout

\[
\boxed{
q_-(v):=E(v)^Tq_+E(v).
}
\]

Status: candidate matrix projective extension, not `SOURCE_JANUS`.

Then

\[
\boxed{q_-(0)=q_+,\qquad q_-(1)=q_-.}
\]

Status: `PROVED_HERE`.

---

## 11. Exact matrix normal derivative

Since `E(v)` is a function of `Y`, it commutes with `Y`.

Differentiate:

\[
\boxed{
E_v=EYE.
}
\]

Status: `PROVED_HERE`.

Define

\[
\boxed{A(v):=E_vE^{-1}=EY.}
\]

Status: `PROVED_HERE`.

At `v=1`,

\[
\boxed{
A_*:=A(1)=\Omega Y=\Omega-I.
}
\]

Status: `PROVED_HERE`.

The metric derivative is

\[
\boxed{
\partial_vq_-
=A^Tq_-+q_-A.
}
\]

Status: `PROVED_HERE`.

At the physical slice,

\[
\boxed{
\partial_vq_-|_*
=(\Omega-I)^Tq_-+q_-(\Omega-I).
}
\]

Status: `PROVED_HERE`.

---

## 12. Matter stress contraction

For minimally coupled matter at fixed canonical matter variables, the spatial metric variation of the Hamiltonian density is

\[
\boxed{
\delta h_m
=-\frac12\sqrt q\,S^{ij}\delta q_{ij}.
}
\]

Status: `KNOWN_THEOREM` / canonical stress variation; previously checked explicitly for KG.

Therefore

\[
\boxed{
h_v
=-\frac12\sqrt{q_-}\,S_-^{ij}\partial_vq^-_{ij}.}
\]

Status: `PROVED_HERE`.

Using the matrix derivative,

\[
\boxed{
h_v
=-\sqrt{q_-}\,S_-^i{}_jA^j{}_i.}
\]

Status: `PROVED_HERE`.

At the physical slice,

\[
\boxed{
h_v
=-\sqrt{q_-}\,S_-^i{}_j(\Omega^j{}_i-\delta^j{}_i).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

---

## 13. Anisotropic normal-source candidate

Since

\[
h=\sqrt{q_-}\rho_-,
\]

the original gravitational normal source after the projective transvection is

\[
\boxed{
h-h_v
=\sqrt{q_-}\left[
\rho_-+S_-^i{}_j(\Omega^j{}_i-\delta^j{}_i)
\right].}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the matrix generalization of the isotropic energy-source map generated by the projective normal velocity.

It is a candidate **normal component** of the full anisotropic source pullback.  No claim is made yet that the spatial stress components obey a closed matrix projector law under arbitrary variations of `q_+` and `Omega`.

Status: `OPEN` for the full anisotropic source tensor.

---

## 14. Isotropic reduction

For

\[
\Omega=\omega I,
\]

one has

\[
S^i{}_j(\Omega^j{}_i-\delta^j{}_i)
=(\omega-1)S.
\]

Therefore

\[
\boxed{
h-h_v
=\sqrt q[\rho+(\omega-1)S].}
\]

Status: `PROVED_HERE`.

This agrees exactly with the homogeneous isotropic projector derived and realized in the previous passes.

Status: `PROVED_HERE` consistency check.

---

## 15. Diff covariance of the matrix objects

If `q_+` and `q_-` are spatial tensors on the same parent slice, then

\[
L=q_+^{-1}q_-
\]

is a `(1,1)` tensor endomorphism, and its positive functional calculus `Omega=L^(1/2)` is tensorial on a regular positive branch.

Status: `KNOWN_THEOREM` / naturality of functional calculus under conjugation.

Therefore `A=Omega-I` is a spatial `(1,1)` tensor and

\[
\boxed{
F_\Omega
:=-\sqrt{q_-}\,S_-^i{}_j(\Omega^j{}_i-\delta^j{}_i)
}
\]

is a spatial scalar density.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
G_\Omega=\int T F_\Omega
}
\]

is spatial-Diff invariant if `T` is a scalar.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is exactly the tensor-weight condition needed by Section 3.

---

## 16. First nonhomogeneous bracket conclusion

Assume a base first-class parent with the selected physical slice metrics `q_+,q_-` and direct own-sheet matter Hamiltonians exists on a regular patch.

Choose the matrix projective transvection generator

\[
\boxed{
G_\Omega
=-\int d^3x\,
T\sqrt{q_-}\,S_-^i{}_j(\Omega^j{}_i-\delta^j{}_i).
}
\]

Status: candidate definition.

Then `G_Omega` is spatial-Diff invariant and canonical.

Status: `PROVED_HERE`.

Therefore the complete transformed constraint set satisfies exactly the canonical image of the base HDA.

Status: `PROVED_HERE` conditional on the base parent.

Thus:

\[
\boxed{
\texttt{PROVED_HERE: the projective source transvection itself passes the first nonhomogeneous scalar-bracket test; it generates no independent HDA anomaly.}
}
\]

The statement is **conditional** because the base parent is still the unsolved object.

---

## 17. Consequence for the already-tested reference-leaf second-order passes

Earlier project notes established second-order HDA PASS results for restricted reference-leaf classes, including the local regular configuration-only nonzero-mode block and a mixed compact CMC zero/nonzero benchmark.

Status: prior `PROVED_HERE` in their stated scopes.

Applying a regular canonical transvection to the complete tested constraint set maps the residual to its canonical image and cannot change zero into nonzero at the same perturbative order.

Status: Section 7 `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{PROVED_HERE: adding the projective source transvection does not spoil those previously established O(epsilon^2) HDA PASSes, provided the whole constraint set is transformed consistently.}
}
\]

This is stronger than merely checking one new bracket term in isolation.

It still does not supply an exact all-orders base scalar.

---

## 18. Relation to the old nonlocal Route-B projectability obstruction

The old Route-B no-go concerned deriving a canonical Hamiltonian from a **bare spatially nonlocal velocity kernel** whose momentum reaction contains lapse ratios `N(x)/N(y)`.

Status: prior `REFUTED` class.

The present construction instead starts from a lapse-independent phase-space generator `G` and transforms an affine canonical constraint set.

Therefore affine lapse dependence and first-classness are automatic **if** the canonical transformation exists as a well-defined phase-space map.

Status: `PROVED_HERE`.

This does not prove that the transformed canonical theory is the Legendre image of a bare nonlocal geometric-velocity Lagrangian.  In general it need not be.

Status: `PROVED_HERE` distinction.

Hence the current route should be classified as a **canonical relational/pseudodifferential completion**, not as a resurrection of the already-refuted bare nonlocal Route B.

Status: `PROVED_HERE` classification.

If a spacetime Lagrangian realization is demanded, the corresponding normal-weight/nonlocal Legendre kernel still has to be reconstructed and checked.

Status: `OPEN`.

---

## 19. Physical-equivalence caveat

A canonical transformation of a complete theory does not by itself create new reduced physics if all observables are transformed along with the constraints.

Status: `KNOWN_THEOREM`.

In the Born--Janus program the physical content resides not only in the parent phase space but also in the two operational metric readouts `g_+[z],g_-[z]` and their matter couplings.

Status: project architecture.

The transvection is used here as a change of the **constraint-normal embedding/off-shell extension** while the selected physical slice metric readouts are held fixed.

Status: construction choice.

Therefore the source reaction should not be advertised as new physics generated by a canonical coordinate change alone.  The physical Janus content must still come from the nontrivial pair of readouts and the associated matter geodesics.

Status: `PROVED_HERE` conceptual constraint.

---

## 20. Revised frontier

The projective transvection itself is no longer the main HDA suspect.

The remaining exact P0 is now:

1. construct one **base first-class parent scalar** compatible with the two fixed physical readouts on a regular 3+1 patch;
2. prove that the relative matrix `Omega=(q_+^{-1}q_-)^(1/2)` is generated by a Diff-equivariant one-phase-space reconstruction with the required Janus odd tangent;
3. determine the full anisotropic adjoint source map, not only its normal component;
4. reconcile the canonical relational/pseudodifferential transvection with the old spatially nonlocal normal-weight condition if a covariant Lagrangian realization is required;
5. verify no new canonical data in the nonlocal reconstruction;
6. only after that revisit energy and QFT.

Status: `OPEN`.

A sharp next falsifier is to compute the **full anisotropic spatial source Jacobian** of the matrix projective extension and test whether its dust/radiation/isotropic limits, Diff covariance, and sheet reciprocity are mutually compatible without introducing an independent `Omega` field.

---

## Claim-status summary

- `KNOWN_THEOREM`: canonical transformations are Poisson automorphisms and preserve first-classness/HDA when the complete constraint set is transformed.
- `PROVED_HERE`: a spatial-Diff invariant generator `G=int T F` leaves the momentum constraint invariant.
- `PROVED_HERE`: on the physical slice `T=0`, the transvection shifts the clock momentum by `-F` while leaving physical configuration variables unchanged.
- `PROVED_HERE`: choosing `F=h_v` reproduces the exact Legendre source reaction `h-h_v`.
- `PROVED_HERE`: the transvection contribution itself cannot generate an independent scalar-bracket anomaly; its bracket correction is the canonical image of the old HDA.
- `PROVED_HERE`: perturbative HDA PASSes of the base parent are inherited to the same tested order.
- `KNOWN_THEOREM`: positive relative spatial endomorphism `Omega=(q_+^-1 q_-)^(1/2)` exists on a positive branch.
- `PROVED_HERE`: the matrix projective interpolation `E(v)=(I-v(I-Omega^-1))^-1` joins `q_+` to `q_-`.
- `PROVED_HERE`: at the physical slice its normal logarithmic deformation is `A=Omega-I`.
- `PROVED_HERE`: the corresponding matter normal source reaction is `sqrt(q_-)[rho+S^i_j(Omega^j_i-delta^j_i)]`.
- `PROVED_HERE`: the matrix transvection generator is spatial-Diff invariant.
- `PROVED_HERE` conditional: the projective transvection passes the first nonhomogeneous scalar-bracket test if a base first-class parent exists.
- `OPEN`: exact base parent, full anisotropic source Jacobian, nonlocal/Lagrangian realization, and global one-phase-space reconstruction of `Omega`.
