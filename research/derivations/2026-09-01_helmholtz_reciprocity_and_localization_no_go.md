# Helmholtz reciprocity and localization no-go for the causal history branch

**Date:** 2026-09-01

This pass tests whether the surviving oriented-history idea can be turned back into a standard one-history variational theory with one gravitational phase space.

The result is negative under precise assumptions.

A standard `C^2` single-history action has a symmetric Jacobi/Hessian kernel. A genuinely retarded nonlocal response kernel is triangular in time and therefore not symmetric. On a causal spacetime, the only kernel that is both retarded and symmetric is supported on the diagonal (hence local, up to derivatives of delta distributions). Therefore a genuinely causal nonlocal reconstruction cannot arise as the closed equation of motion of an ordinary one-history action without additional response/CTP variables or a nonstandard two-boundary prescription.

If one localizes the history reconstruction by a hyperbolic response field and a Lagrange multiplier, the TT kinetic matrix is nondegenerate and indefinite; the auxiliary localization contains extra canonical TT pairs when interpreted as an ordinary Cauchy theory. Boundary conditions can remove their homogeneous solutions, but then the construction is intrinsically a two-boundary/history theory rather than a one-phase-space Hamiltonian completion.

All statuses use the project vocabulary.

---

## 1. Single-history variational reciprocity

Let `Phi^A(x)` denote bosonic fields and let

\[
S[\Phi]
\]

be a real `C^2` action functional. Define

\[
E_A(x)=\frac{\delta S}{\delta\Phi^A(x)}.
\]

Its linearized Jacobi kernel is

\[
\boxed{
J_{AB}(x,y)
:=\frac{\delta E_A(x)}{\delta\Phi^B(y)}
=\frac{\delta^2S}{\delta\Phi^B(y)\delta\Phi^A(x)}.
}
\]

For commuting bosonic variables and regular functional derivatives,

\[
\boxed{
J_{AB}(x,y)=J_{BA}(y,x).
}
\]

**Status:** `KNOWN_THEOREM` (Helmholtz/second-variation reciprocity).

Boundary terms may change the differentiable domain/polarization, but for a standard variational problem the Jacobi operator on the chosen domain remains formally symmetric with the corresponding Green identity.

**Status:** `KNOWN_THEOREM`.

---

## 2. Retarded + variational implies local support

Assume now that the closed field equation is strictly causal in a chosen time orientation in the following sense:

\[
\boxed{
J_{AB}(x,y)=0
\quad\text{unless}\quad y\in J^-(x).
}
\]

**Status:** theorem hypothesis.

By variational reciprocity,

\[
J_{AB}(x,y)\neq0
\]

also implies

\[
J_{BA}(y,x)\neq0,
\]

and therefore, by retarded support applied after exchanging `x,y`,

\[
x\in J^-(y).
\]

On a causal/globally-hyperbolic spacetime, for distinct points one cannot have simultaneously

\[
y\in J^-(x),\qquad x\in J^-(y).
\]

Hence

\[
\boxed{
\operatorname{supp}J\subset\{x=y\}
}
\]

(up to the usual distributional diagonal and its derivatives).

**Status:** `PROVED_HERE`.

Therefore a genuinely time-nonlocal strictly retarded kernel cannot be the Jacobi kernel of an ordinary single-history `C^2` action.

\[
\boxed{
\text{single-history variationality}
+\text{strict retarded causality}
+\text{genuine temporal nonlocality}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under the stated assumptions.

The advanced version is identical with time orientation reversed.

---

## 3. Correction to the “advanced readout gives retarded backreaction” toy argument

Let

\[
g_-=F_A[g]
\]

have an advanced linearized kernel in parent time. For a minus matter action

\[
S_m^-[F_A[g],\psi_-],
\]

the first gravitational variation at fixed matter source is

\[
\boxed{
E_g^-=(DF_A)^\dagger\Pi_-.
}
\]

Since an advanced operator has retarded adjoint, this term is retarded **when `Pi_-` is treated as an externally fixed source**.

**Status:** `PROVED_HERE` / prior toy result.

However the full closed system has dynamical matter and a second variation. Schematically,

\[
\delta E_g^-
=
(D^2F_A[\delta g,\cdot])^\dagger\Pi_-
+(DF_A)^\dagger H_m(DF_A\,\delta g)
+\cdots .
\]

The middle term has the structural form

\[
\boxed{
R\,H_m\,A
}
\]

with `A=DF_A` advanced and `R=A^\dagger` retarded. It is generically two-sided/nonlocal rather than strictly retarded. The remaining terms restore the full Hessian symmetry required by Section 1.

**Status:** `PROVED_HERE` structurally.

Therefore the earlier statement

> “advanced minus readout implies a retarded closed gravitational backreaction”

is valid only at the fixed-source/first-variation level and must **not** be promoted to a theorem about the full coupled causal system.

**Status:** prior stronger interpretation `REFUTED`; fixed-source statement retained as `PROVED_HERE`.

---

## 4. Consequence for the Møller two-arrow construction

The on-shell arrows

\[
F_{-+}=\Omega_AJ\Omega_R^{-1},
\qquad
F_{+-}=\Omega_RJ\Omega_A^{-1}
\]

may form an exact inverse groupoid on solution spaces.

**Status:** prior `PROVED_HERE` conditional on local invertibility of the Møller maps.

But a single off-shell action that hard-wires one of these arrows as a genuinely advanced/retarded nonlocal functional cannot simultaneously produce a strictly one-sided causal closed equation through an ordinary one-history variational Hessian.

**Status:** `PROVED_HERE` from Sections 1--3.

Thus the Møller groupoid remains a valid kinematics/scattering construction, but it is not by itself a one-history causal variational completion.

**Status:** `PROVED_HERE`.

---

## 5. Localizing a hyperbolic reconstruction

Suppose a forced common/relative metric correction `c` is intended to satisfy

\[
\boxed{
Lc=S[r]
}
\]

where `L` has the Einstein/TT hyperbolic principal part and `r` denotes the parent graviton.

If `c` is introduced as an ordinary local field with a quadratic term

\[
\frac12\langle c,Lc\rangle,
\]

then `c` carries its own TT kinetic pair.

**Status:** `PROVED_HERE` at principal-symbol/canonical level.

To impose the relation without such a direct term, introduce a response multiplier `lambda`:

\[
\boxed{
S_{resp}
=\langle\lambda,Lc-S[r]\rangle.
}
\]

After integration by parts, the TT time-derivative part contains

\[
\boxed{
L_{kin}^{TT}\propto \dot\lambda^{TT}\dot c^{TT}.
}
\]

The velocity Hessian in `(c^{TT},lambda^{TT})` is proportional to

\[
\begin{pmatrix}
0&1\\
1&0
\end{pmatrix}
\]

and has nonzero determinant.

**Status:** `PROVED_HERE`.

With

\[
a=\frac{c+\lambda}{\sqrt2},
\qquad
b=\frac{c-\lambda}{\sqrt2},
\]

it diagonalizes to opposite kinetic signs,

\[
\boxed{
L_{kin}^{TT}\propto
\frac12\dot a^2-\frac12\dot b^2.
}
\]

**Status:** `PROVED_HERE`.

Thus a local response-field representation, interpreted as an ordinary Cauchy theory, contains additional TT canonical pairs and an indefinite kinetic sector.

\[
\boxed{
\text{local hyperbolic response localization as fundamental Cauchy theory}
}
\]

is `REFUTED` for the current “one healthy graviton pair” architecture.

---

## 6. Why two-boundary conditions do not contradict the localization no-go

If `c` is assigned a future/advanced boundary condition and `lambda` the conjugate past/retarded boundary condition, their homogeneous amplitudes can be fixed rather than freely specified.

Then the response system can serve as a representation of a nonlocal two-boundary problem with no extra freely choosable bulk homogeneous data.

**Status:** prior `PROVED_HERE` in the linear hyperbolic toy problem.

But this is **not** an ordinary one-surface Cauchy phase space: the removal of the extra homogeneous solutions is imposed by data at opposite temporal boundaries.

**Status:** `PROVED_HERE`.

Hence there is no contradiction between:

- extra canonical pairs in the local Cauchy interpretation;
- no extra free amplitudes in the constrained two-boundary interpretation.

They are different mathematical problems.

---

## 7. Local covariant two-metric relation trilemma

Suppose one seeks a local Diff-covariant relation

\[
\mathcal R[g_-,g_+]=0
\]

whose TT linearization contains an invertible hyperbolic operator on the reconstructed relative/common metric component, so that a retarded/advanced Green operator can determine it.

Then:

1. if the reconstructed component has its own quadratic hyperbolic term, it carries an extra TT pair;
2. if the hyperbolic relation is imposed by a multiplier, the cross kinetic matrix is nondegenerate and supplies response TT pairs of opposite signature;
3. if no local variational field enforces the relation, the construction is nonlocal/non-variational after elimination and needs a separate Bianchi/consistency principle;
4. if opposite temporal boundary conditions are used to remove homogeneous modes, the result is a two-boundary history theory rather than a one-phase-space Cauchy theory.

**Status:** `PROVED_HERE` at the linear TT principal-symbol level.

Therefore the causal-history branch cannot be “localized back” into the current one-phase-space Hamiltonian architecture without paying one of these prices.

---

## 8. Consequence for the project frontier

The history/Møller line remains mathematically meaningful as an alternative two-boundary or doubled-history formalism, but it no longer qualifies as a minimal completion of the project's current target:

\[
\boxed{
\text{one instantaneous GR/Holst phase space}
+\text{one parent scalar constraint/HDA}
+\text{no second TT pair}.
}
\]

**Status:** `PROVED_HERE` under the assumptions above.

It should therefore be **frozen rather than erased** and kept as an archived alternative architecture.

The next local question should return to the Cartan/Holst frontier and ask whether first-order connection/coframe variables provide any escape not already reducible to:

- pure metric/configuration dependence;
- momentum/extrinsic-curvature dependence;
- Lorentz gauge dressing;
- genuine torsion/new relational structure.

If the first three are exhausted by the accumulated no-gos, then a scoped first-order master no-go can be stated, and the minimal assumption that must change can be identified precisely.
