# Preferred-foliation JSG escape and minimal Born datum classification

**Date:** 2026-09-01

This pass asks for the smallest gauge-invariant datum capable of defining a charge/Coulomb versus radiative split without adding a second spin-2 pair.

The result is a classification plus a concrete escape from several previous no-go theorems: the minimal new structure is not a second metric or a pointwise Born tensor, but a **preferred codimension-one foliation / timelike line field**. If this foliation is treated as physical rather than pure gauge, the arbitrary-lapse refoliation requirement is relaxed. Then a JSG grading defined leafwise can evade both the q-only normal-equivariance counterexample and the separable two-matter HDA obstruction, while the ADM gravitational phase space can still carry only two physical configuration DOF if the scalar constraint and foliation condition form a second-class pair.

The price is precise: full refoliation invariance / a first-class Hamiltonian constraint is no longer retained in the minimal unitary-gauge formulation. A fully Diff-covariant zero-local-DOF clock completion remains open and nontrivial.

All statuses use the project vocabulary.

---

## 1. No metric-only natural timelike or null direction around Minkowski

Suppose a rule assigns to each metric a vector field

\[
U[g]\in\Gamma(TM)
\]

and is Diff-natural:

\[
U[\varphi^*g]=\varphi_*^{-1}U[g]
\]

(up to active/passive convention).

At Minkowski space, every Lorentz transformation fixing a point is an isometry of `eta`. Naturality therefore requires

\[
U[\eta]_p=\Lambda U[\eta]_p
\qquad\forall\Lambda\in SO^+(1,3).
\]

The only Lorentz-invariant vector is zero.

Hence

\[
\boxed{U[\eta]=0.}
\]

A unit timelike or nonzero null vector cannot therefore be selected smoothly and naturally from the metric alone at the flat common vacuum.

**Status:** `PROVED_HERE`.

The same isotropy argument applies to any unique metric-only nonlocal selection that remains Poincare-natural at exact Minkowski: without extra boundary/spontaneous data there is no preferred nonzero timelike line.

**Status:** `PROVED_HERE`.

Therefore a Coulomb/radiation split requiring a timelike/null reference direction necessarily uses additional structure.

---

## 2. A discrete time orientation is insufficient

A choice of time orientation distinguishes future from past cones but does not select one timelike line/congruence inside the cone.

Therefore the JSG `Z2` antichronous grading alone cannot define the local electric/magnetic or SVT/Coulomb decomposition needed by the candidate metric readout.

**Status:** `PROVED_HERE`.

The minimal continuous geometric datum is at least a timelike line distribution. If hypersurface-orthogonal, by Frobenius it is locally equivalent to a codimension-one foliation/time function up to monotone reparametrization.

**Status:** `KNOWN_THEOREM` + `PROVED_HERE` interpretation.

---

## 3. Classification of possible foliation data

Let `T` or `u` denote the extra foliation datum.

### 3.1 Pure gauge / embedding label

If `T` is pure gauge and its only physical effect is a Diff dressing, the project already proved that a nonzero physical normal/Maurer-Cartan residue is merely conjugated, not cancelled.

**Status:** prior `REFUTED` as a rescue mechanism.

More generally, if changing `T` is declared gauge but changes a gauge-invariant physical minus metric by more than a Diff, then `T` was not actually pure gauge.

**Status:** `PROVED_HERE` by definition of gauge reduction.

### 3.2 Fixed nondynamical `u`

A fixed preferred timelike field supplies the split but is absolute background structure. It violates the current background-free one-parent refoliation assumption.

For a formally Diff-covariant spurionic action `S[g,psi;u]`, the Noether identity contains the Euler derivative with respect to `u`; if `u` is not varied, Bianchi consistency is not automatic for a nontrivial `u`-dependent coupling.

**Status:** `PROVED_HERE` structurally.

### 3.3 Regular algebraic auxiliary `u`

If `u` is varied but carries no derivatives and its auxiliary Hessian is regular, its equation locally solves

\[
u=u[g,\psi_+,\psi_-].
\]

Hence the foliation becomes matter/state dependent and the auxiliary introduces no independent selection law.

**Status:** `PROVED_HERE` under regularity.

### 3.4 Hyperbolic dynamical `u/T`

A standard kinetic scalar adds a scalar physical mode. A generic Einstein-aether unit timelike vector coupled to gravity has, in addition to the two tensor modes, extra coupled aether-metric modes.

**Status:** `KNOWN_THEOREM` for the standard scalar / Einstein-aether examples.

This is outside the current one-graviton-only target unless further degeneracy constraints remove the extra modes.

### 3.5 Degenerate/elliptic foliation sector

A constrained or degenerate clock can in principle select a preferred foliation without a freely propagating local wave mode. Cuscuton-like models are an existence template, but their canonical DOF statements are subtle: later Hamiltonian analysis shows that the generic covariant theory is not automatically a zero-local-DOF scalar in every frame.

**Status:** `KNOWN_THEOREM` / literature caution.

Thus the genuinely open minimal class is not “add a cuscuton” but:

\[
\boxed{\text{a degenerate/elliptic physical foliation sector with verified zero local DOF}.}
\]

**Status:** `CONJECTURE`.

---

## 4. Why a physical foliation changes the normal-equivariance problem

Let `T` be a scalar whose level sets define the physical foliation, with unit normal

\[
u_\mu=-\frac{\nabla_\mu T}{\sqrt{-\nabla T\cdot\nabla T}}.
\]

Construct the leaf metric

\[
h_{\mu\nu}=g_{\mu\nu}+u_\mu u_\nu
\]

and any spatial elliptic SVT/York projector `P_C[T,g]` from the induced geometry.

Because `T` transforms as a spacetime scalar, the combined projector is Diff-equivariant:

\[
P_C[\varphi^*T,\varphi^*g](\varphi^*\delta g)
=\varphi^*P_C[T,g](\delta g).
\]

**Status:** `PROVED_HERE` for a geometrically constructed leaf projector.

Differentiating gives

\[
D_gP_C[\mathcal L_\xi g]
+D_TP_C[\mathcal L_\xi T]
=\mathcal L_\xi(P_C\cdot)-P_C(\mathcal L_\xi\cdot)
\]

schematically.

Therefore the physical residual found for the q-only projector under arbitrary lapse is precisely missing a possible `D_T` reaction when the foliation is part of the state/structure.

**Status:** `PROVED_HERE` kinematically.

This is not in contradiction with the prior pure-gauge embedding no-go: here the foliation must be physical/non-pure-gauge if its choice changes the charge/radiation grading.

---

## 5. Minimal unitary-gauge realization: preferred foliation and second-class scalar pair

There is an even simpler canonical realization that does not add any new canonical field in unitary gauge.

Start with the ADM gravitational phase space

\[
(q_{ij},\pi^{ij}),
\]

with 12 phase-space components per point.

Keep the three momentum constraints `H_i` first-class, but replace unrestricted refoliation by a foliation condition

\[
\boxed{\chi[q,\pi;t]\approx0}
\]

paired second-class with the scalar constraint

\[
\boxed{\mathcal H\approx0.}
\]

If the Dirac matrix

\[
\{\chi(x),\mathcal H(y)\}
\]

is invertible with the chosen boundary conditions, the DOF count is

\[
\frac{12-2\times3-2}{2}=2.
\]

Thus

\[
\boxed{\text{preferred foliation does not by itself require a second graviton}.}
\]

**Status:** `PROVED_HERE` by Dirac counting under regularity.

The price is equally explicit:

\[
\boxed{\text{the Hamiltonian constraint is no longer an arbitrary-lapse first-class generator after the physical foliation is imposed}.}
\]

**Status:** `PROVED_HERE`.

---

## 6. CMC/maximal slicing as the clean local benchmark

Take, for example,

\[
\chi=K-\tau(t)\approx0
\]

with `K` the mean extrinsic curvature.

Preservation of `chi` determines the lapse through an elliptic equation. Around flat vacuum with `K=0`,

\[
\boxed{\dot K=-\Delta N}
\]

(up to convention), so maximal-slicing preservation gives

\[
\Delta N=0.
\]

With asymptotically flat normalization `N -> 1`,

\[
\boxed{N=1}
\]

on the flat benchmark.

**Status:** `PROVED_HERE` at the linear flat benchmark.

Therefore the previous arbitrary-lapse counterexample

\[
K^{TT}e^{iz},\qquad N=e^{ix}
\]

is simply **not an allowed normal deformation** in the preferred-foliation theory.

**Status:** `PROVED_HERE`.

This is the precise mechanism by which the JSG leaf projector escapes the instantaneous q-only normal-equivariance no-go: the no-go assumed arbitrary first-class refoliations, while this branch fixes the lapse elliptically.

---

## 7. Why the mixed two-matter HDA no-go is also bypassed

The previous mixed matter obstruction required closure of

\[
\{H[N],H[M]\}
\]

for arbitrary independent lapse smearings `N,M` in a first-class scalar HDA.

In the preferred-foliation branch, `H` and `chi` are a second-class pair and the lapse is determined by constraint preservation. The theory is therefore **not required** to realize the old arbitrary-lapse scalar-scalar HDA.

**Status:** `PROVED_HERE`.

Hence the earlier theorem forcing the stress-visible `D_PF` to commute with all lapse multiplications does not apply unchanged.

**Status:** `PROVED_HERE` as a scope statement.

This is important: changing one assumption — full refoliation invariance — simultaneously removes two major no-go hypotheses without adding a second TT pair.

---

## 8. Linear JSG readout on the preferred leaves

On the physical leaves, decompose the metric/constraint data into spatial gauge, constrained scalar/vector and TT pieces.

A JSG-inspired linear grading can then be imposed as

\[
\boxed{
\Gamma_J
=P_G+P_{TT}-P_{C,S}-P_{C,V}
}
\]

with the PT base/fiber parity included in the vector/angular sector as required by the JSG charge grading.

At the flat vacuum:

- the homogeneous TT graviton is common;
- the Newtonian/Coulomb scalar response is odd;
- the linearized mass benchmark gives `M -> -M`;
- the parity-folded vector response can preserve `J`.

**Status:** prior/current `PROVED_HERE` at linear level.

Because the foliation is now part of the physical structure, the split is no longer required to be invariant under arbitrary refoliations.

---

## 9. Newtonian source and geodesic benchmark

Let the preferred-foliation scalar potential be `Phi` and define

\[
g^{(+)}_{00}=1+2\Phi,
\qquad
g^{(-)}_{00}=1-2\Phi.
\]

With same-sign minimally coupled matter actions, the linear parent constraint receives the opposite readout Jacobians and gives

\[
\boxed{\Delta\Phi=4\pi G(\rho_+-\rho_-)}
\]

under the usual Newtonian normalization.

The two accelerations are

\[
\boxed{\mathbf a_+=-\nabla\Phi,\qquad \mathbf a_-=+\nabla\Phi.}
\]

**Status:** `PROVED_HERE` at the Newtonian linear level.

Thus the preferred-foliation branch preserves the central Janus weak-field sign without a second propagating metric.

---

## 10. This is not yet a full Born-Janus theory

The branch pays a real price:

\[
\boxed{\text{full refoliation symmetry / standard first-class HDA is relaxed}.}
\]

A 4D covariant Stückelberg/clock presentation might restore formal Diff covariance, but then one must prove that the clock/foliation sector carries no additional local physical DOF and that its extra constraints close. This has **not** been proved here.

**Status:** `CONJECTURE`.

Known preferred-foliation examples illustrate the issue rather than solving it automatically:

- generic Einstein-aether theories add extra propagating modes;
- cuscuton-type claims of nondynamical behavior require careful Hamiltonian qualifications;
- two-DOF minimally modified gravity constructions often retain spatial Diff while sacrificing unrestricted time refoliation in unitary gauge.

**Status:** `KNOWN_THEOREM` as examples/scope guidance.

---

## 11. Minimal-assumption conclusion

The accumulated no-go results no longer point first to “add another Born tensor”. They identify a smaller structural modification:

\[
\boxed{\text{replace arbitrary refoliation by a physical preferred foliation}.}
\]

This modification can, at least at the canonical counting and linear benchmark level:

1. keep exactly two gravitational configuration DOF;
2. keep one spatial-Diff gauge group;
3. make the JSG Coulomb/radiation grading well-defined leafwise;
4. remove the arbitrary-lapse normal-equivariance counterexample;
5. remove the applicability of the arbitrary-lapse mixed-matter HDA no-go;
6. preserve the weak-field `rho_+-rho_-` source and opposite geodesic acceleration.

**Status:** `PROVED_HERE` under the stated preferred-foliation assumptions.

What is sacrificed is the project's previous requirement of one full parent first-class Diff/HDA realization.

Therefore the preferred-foliation branch is the first currently identified escape that changes **one precise hypothesis** while not obviously adding a second graviton.

**Status:** `CONJECTURE` as a nonlinear completion candidate.

---

## 12. Next falsifiers

The next pass should not immediately build a full action. First test the preferred-foliation branch as harshly as possible:

1. choose a concrete regular foliation condition, beginning with maximal/CMC slicing;
2. derive the lapse-fixing operator including both Janus matter sectors;
3. verify invertibility/absence of an extra scalar constraint on arbitrary matter data;
4. compute the reduced Dirac bracket and confirm the two TT canonical modes remain healthy;
5. construct the full scalar/vector JSG readout, not only `g00`;
6. test Schwarzschild/Kerr and FLRW in the **same** foliation law;
7. only then ask whether a covariant zero-local-DOF clock/Born realization exists.

A failure at steps 2--4 would close this branch without needing QFT.