# Two-boundary Lagrangian graph: exact data count and resonance criterion for hidden modes

**Date:** 2026-08-31

**Purpose.** The Moller branch has now passed four nontrivial tests on the hard perturbative quotient: exact two-sheet involution, correct linear matter sign, first mixed KG kernel, and off-shell residual intertwining with uniqueness modulo Diff inside the Moller class. The remaining classical concern is whether the time-symmetric/two-boundary formulation secretly doubles gravitational data or introduces extra homogeneous modes.

This note separates two questions that must not be conflated:

1. **boundary data count:** does a two-boundary variational formulation require twice the physical gravitational data?
2. **dynamical kernel:** can the nonlocal matter-coupled Hessian acquire extra zero modes even if the vacuum data count is correct?

The results are:

> A scattering boundary condition defined by the graph of a symplectomorphism is a Lagrangian submanifold of the doubled boundary phase space. Its dimension is exactly one ordinary phase space, not two. Therefore the two-boundary Moller formulation does **not** double the hard graviton data merely because it refers to both asymptotic ends.

and

> Around the vacuum, the gravitational Hessian is the ordinary GR operator and carries only the two standard radiative polarizations. Around a small nonzero matter/background configuration, the nonlocal Hessian can be written schematically as `P=P0+K`. With the Moller boundary prescription fixed, extra homogeneous solutions are absent whenever `I+G_S K` is invertible. The sharp perturbative falsifier is therefore a zero mode of `I+G_S K`, equivalently a nontrivial solution of `P h=0` with zero allowed Moller boundary datum.

Thus **data doubling is refuted**, but **global absence of nonlocal resonance modes is not yet proved**.

All statuses use the project vocabulary.

---

## 1. Boundary phase space

Let

\[
(\mathcal P_{as},\Omega)
\]

be the hard asymptotic gravitational phase space on the chosen perturbative scattering patch. It contains the two usual GR radiative polarizations, with one canonical pair per polarization/momentum mode after gauge reduction.

**Status:** `KNOWN_THEOREM` for the reduced hard asymptotic GR phase space.

Introduce independent incoming and outgoing copies only as boundary bookkeeping:

\[
\boxed{
\mathcal B
:=\mathcal P_{in}\times\mathcal P_{out}.
}
\]

The natural oriented boundary symplectic form is

\[
\boxed{
\Omega_\partial
=-\Omega_{in}+\Omega_{out}.
}
\]

**Status:** `KNOWN_THEOREM` / standard Hamilton-Jacobi boundary orientation convention.

If the one-boundary phase space has local dimension `2N`, then

\[
\dim\mathcal B=4N.
\]

This doubling is only the unconstrained space of arbitrary pairs `(a,b)`; it is not yet the physical scattering data space.

---

## 2. The scattering graph is Lagrangian

Let

\[
S:\mathcal P_{in}\to\mathcal P_{out}
\]

be the classical scattering map on the patch and assume

\[
\boxed{S^*\Omega_{out}=\Omega_{in}.}
\]

**Status:** `KNOWN_THEOREM` for a regular Hamiltonian scattering map / prior Moller assumption.

Define its graph

\[
\boxed{
\Lambda_S
:=\{(a,Sa)\;|\;a\in\mathcal P_{in}\}
\subset\mathcal B.
}
\]

Let

\[
\iota_S(a)=(a,Sa).
\]

Then

\[
\begin{aligned}
\iota_S^*\Omega_\partial
&=-\Omega_{in}+S^*\Omega_{out}\\
&=0.
\end{aligned}
\]

Therefore `Lambda_S` is isotropic.

Since

\[
\dim\Lambda_S=2N=\frac12\dim\mathcal B,
\]

it is Lagrangian.

\[
\boxed{\Lambda_S\text{ is Lagrangian in }(\mathcal B,\Omega_\partial).}
\]

**Status:** `KNOWN_THEOREM`, rederived here.

This immediately gives the correct data count:

\[
\boxed{
\dim\Lambda_S=\dim\mathcal P_{as}.
}
\]

**Status:** `PROVED_HERE`.

Thus using both asymptotic ends does not double the physical hard gravitational data when the two ends are constrained to lie on the scattering graph.

**Status:** `PROVED_HERE`.

---

## 3. Janus exchange preserves the scattering graph

The boundary Janus exchange constructed previously is

\[
\boxed{
\mathbb J_\partial(a,b)
=\left(R_0S^{-1}b,\;SR_0a\right).
}
\]

**Status:** prior `PROVED_HERE`.

On the graph `b=Sa`,

\[
\mathbb J_\partial(a,Sa)
=(R_0a,SR_0a).
\]

Therefore

\[
\boxed{
\mathbb J_\partial(\Lambda_S)=\Lambda_S.
}
\]

**Status:** `PROVED_HERE`.

The induced action on the graph parameter is simply

\[
\boxed{a\mapsto R_0a.}
\]

**Status:** `PROVED_HERE`.

Hence the sheet exchange adds only a discrete `Z2` label/action and no continuous canonical pair.

**Status:** `PROVED_HERE`.

---

## 4. Local generating functional and well-posed variational boundary term

Choose local symplectic potentials

\[
\Omega_{in}=d\theta_{in},
\qquad
\Omega_{out}=d\theta_{out}.
\]

On the graph,

\[
\alpha_S
:=S^*\theta_{out}-\theta_{in}.
\]

Then

\[
\begin{aligned}
d\alpha_S
&=S^*\Omega_{out}-\Omega_{in}\\
&=0.
\end{aligned}
\]

Therefore locally, on a simply connected chart,

\[
\boxed{
\alpha_S=dF_S
}
\]

for a generating functional `F_S`.

**Status:** `KNOWN_THEOREM` / local exact-Lagrangian statement.

For the bulk Hamilton action

\[
I_{bulk}=\int(\theta(\dot z)-H)dt,
\]

the on-shell variation is

\[
\boxed{
\delta I_{bulk}|_{EOM}
=\theta_{out}\delta b-\theta_{in}\delta a.
}
\]

**Status:** `KNOWN_THEOREM`.

Restricting variations to the scattering graph gives

\[
\delta I_{bulk}|_{\Lambda_S}
=\delta F_S.
\]

Therefore

\[
\boxed{
I_{2B}:=I_{bulk}-F_S
}
\]

has vanishing on-shell boundary variation for variations tangent to `Lambda_S`.

**Status:** `PROVED_HERE` locally.

Thus the two-boundary formulation admits an ordinary variational interpretation without treating incoming and outgoing data as independent physical variables.

**Status:** `PROVED_HERE` locally on the exact-Lagrangian chart.

Global exactness can fail by topology/monodromy and is not asserted.

**Status:** `CONJECTURE / OPEN` globally.

---

## 5. Mode-by-mode sanity check

Take one real physical linear graviton oscillator mode with canonical phase space

\[
(q,p)\in\mathbb R^2.
\]

The doubled boundary bookkeeping space has four real coordinates

\[
(q_{in},p_{in};q_{out},p_{out}).
\]

A symplectic scattering relation

\[
(q_{out},p_{out})=S(q_{in},p_{in})
\]

imposes two independent relations and leaves two real free parameters.

Therefore one physical oscillator still carries exactly one canonical pair.

**Status:** `PROVED_HERE`.

For the two physical GR polarizations this gives two canonical pairs per spatial momentum before imposing the standard reality relation between `k` and `-k`, exactly as in ordinary linearized GR.

**Status:** `KNOWN_THEOREM` / direct count.

No second hard spin-2 field is generated by the two-boundary representation.

**Status:** `PROVED_HERE`.

---

## 6. Time-symmetric inverse does not itself create a homogeneous mode

On the hard reduced linear block let

\[
P_0h=f
\]

and let

\[
G_S=\frac12(G_R+G_A)
\]

be the fixed time-symmetric inverse on the chosen nonzero-mode scattering patch.

A particular solution is

\[
\boxed{h_p=G_Sf.}
\]

The general solution remains

\[
\boxed{h=h_{hom}+G_Sf,\qquad P_0h_{hom}=0.}
\]

**Status:** `KNOWN_THEOREM`.

The Green prescription chooses a particular forced solution; it does not add a second copy of the homogeneous kernel.

**Status:** `PROVED_HERE`.

When the asymptotic datum `a` parameterizes `h_hom`, there is still exactly one ordinary GR hard phase-space datum.

**Status:** `PROVED_HERE`.

This sharpens the earlier statement that a forced common TT term need not be a new graviton.

---

## 7. Matter-coupled Hessian around the vacuum

Take the composite action

\[
S_{BJ}[g,\psi_+,\psi_-]
=S_G[g]+S_m^+[g,\psi_+]+S_m^-[J[g],\psi_-].
\]

At the common vacuum

\[
\psi_+=\psi_-=0,
\]

standard KG matter actions begin quadratically in the matter fields. Therefore the pure gravitational second variation at the vacuum is just the GR Hessian:

\[
\boxed{
\frac{\delta^2S_{BJ}}{\delta g\,\delta g}\Big|_{0}
=P_0.
}

**Status:** `PROVED_HERE` for ordinary minimally coupled matter with vanishing background fields.

Hence the linear gravitational characteristic/DOF content at the vacuum is exactly that of GR.

**Status:** `PROVED_HERE`.

There is no extra linear ghost pole or second spin-2 pole generated by the composite readout at this background.

**Status:** `PROVED_HERE`.

---

## 8. Nonzero background: the correct hidden-mode equation

Around a small background `(g_bar,psi_bar_+,psi_bar_-)`, the gravitational Hessian of the history action is schematically

\[
\boxed{
P=P_0+K,
}

where `K` contains:

- local background corrections from the Einstein Hessian;
- sector-local matter seagulls;
- nonlocal terms coming from `DJ` and `D^2J`;
- mixed time-symmetric Green kernels fixed by the Moller prescription.

**Status:** `PROVED_HERE` structurally from the second variation of the composite action.

A hidden gravitational mode would be a nonzero solution

\[
\boxed{Ph=0}
\]

with **zero allowed Moller/asymptotic boundary datum**.

**Status:** definition of an extra homogeneous mode relative to the selected boundary problem.

Apply the fixed inverse `G_S` of `P_0` on the zero-boundary hard subspace. Then

\[
(P_0+K)h=0
\]

is equivalent to

\[
\boxed{
(I+G_SK)h=0.
}

**Status:** `PROVED_HERE` wherever `G_S` is a two-sided inverse on the selected subspace.

Therefore the exact hard perturbative hidden-mode falsifier is

\[
\boxed{
\ker(I+G_SK)\neq\{0\}.
}

**Status:** `PROVED_HERE`.

This is more precise than asking vaguely whether a time-nonlocal theory has "extra DOF".

---

## 9. Small-kernel theorem: no extra perturbative homogeneous data

### Theorem

Assume the zero-boundary hard function space is a Banach/Hilbert space on which `G_S K` is bounded and

\[
\boxed{
\|G_SK\|<1.
}

Then

\[
I+G_SK
\]

is invertible with Neumann series

\[
\boxed{
(I+G_SK)^{-1}
=\sum_{n=0}^{\infty}(-G_SK)^n.
}

**Status:** `KNOWN_THEOREM`.

Consequently

\[
\boxed{
\ker(P_0+K)=\{0\}
}

on the zero-Moller-boundary subspace.

**Status:** `PROVED_HERE` conditionally on the norm assumption.

Thus sufficiently small perturbative nonlocal matter/backreaction kernels do not introduce additional homogeneous gravitational data.

**Status:** `PROVED_HERE` under the displayed analytic assumptions.

This gives a rigorous local meaning to the project's repeated statement that the common/history-dependent correction is **forced**, not an independent canonical pair.

---

## 10. Fredholm/resonance formulation of the remaining danger

If `G_SK` is compact, or more generally belongs to a Fredholm class on the selected weighted scattering space, analytic Fredholm theory implies that invertibility can fail only at isolated spectral/resonance loci under suitable analytic parameter dependence.

**Status:** `KNOWN_THEOREM` under the standard compact/Fredholm hypotheses.

The dangerous condition is

\[
\boxed{
-1\in\operatorname{spec}(G_SK).
}

**Status:** `PROVED_HERE` as the spectral form of the hidden-mode criterion.

At such a point a nontrivial zero-boundary solution can appear even though the vacuum theory has only GR modes.

**Status:** `PROVED_HERE`.

Whether the full Born-Janus Moller kernel is compact/Fredholm on a physically appropriate asymptotically flat hard+matter space is not yet proved.

**Status:** `CONJECTURE / OPEN`.

Therefore the correct next stability question is a spectral one, not a naive field-counting one.

---

## 11. Two-boundary well-posedness versus Cauchy well-posedness

The graph formulation can be locally well posed as a boundary/scattering problem even though it is not an ordinary retarded Cauchy problem.

These are different statements.

### Two-boundary/scattering well-posedness

For one admissible asymptotic datum `a`, there exists a unique history modulo Diff satisfying the nonlinear equation and the Moller/scattering boundary relation.

**Status:** `CONJECTURE` globally / the defining local Moller assumption in the perturbative patch.

### Ordinary Cauchy well-posedness

For arbitrary allowed canonical data on one finite-time hypersurface, there exists a unique future solution determined without specifying or solving for future boundary information.

**Status:** `KNOWN_THEOREM` for ordinary GR, but `CONJECTURE / OPEN` for the nonlocal Moller composite action.

The first does not imply the second.

**Status:** `PROVED_HERE` as a logical distinction.

Thus a successful two-boundary theory need not be a standard local initial-value theory.

---

## 12. What data are actually free in the Born-Janus hard branch

On the present perturbative scattering formulation the continuously free data are:

1. one ordinary hard gravitational asymptotic datum `a_G` in the single GR phase space;
2. one independent asymptotic/Cauchy matter datum for `psi_+`;
3. one independent asymptotic/Cauchy matter datum for `psi_-`.

The following are reconstructed, not independent:

- the opposite gravitational boundary datum `S a_G`;
- the minus gravitational readout `J[g]`;
- common nonlinear TT pieces;
- higher-order Moller corrections;
- the Janus partner point on the same scattering graph.

**Status:** `PROVED_HERE` on the formal hard perturbative branch.

Therefore there is no continuous gravitational data doubling at this stage.

**Status:** `PROVED_HERE`.

The two matter sectors are intentionally independent and therefore do carry their own separate matter data.

**Status:** `PROVED_HERE` / architecture requirement.

---

## 13. Precise classical status after the count

### Passed

- scattering graph is Lagrangian: `KNOWN_THEOREM` / `PROVED_HERE` application;
- graph dimension equals one GR phase space: `PROVED_HERE`;
- Janus exchange preserves the graph: `PROVED_HERE`;
- a local boundary generating functional exists: `KNOWN_THEOREM`;
- two-boundary formulation does not double hard graviton data: `PROVED_HERE`;
- vacuum gravitational Hessian is ordinary GR: `PROVED_HERE`;
- small nonlocal deformations have no extra zero-boundary homogeneous modes when `||G_SK||<1`: `PROVED_HERE` conditional on the norm assumption.

### Not yet passed

- global nonlinear two-boundary existence/uniqueness;
- absence of resonance `-1 in spec(G_SK)` on all physically relevant backgrounds;
- standard finite-time Cauchy formulation;
- soft/Coulomb/BMS zero modes;
- nonperturbative Hamiltonian boundedness/stability.

**Status:** `CONJECTURE / OPEN` for these items.

---

## 14. New falsifier and next P0

The strongest immediate falsifier for the hard matter-coupled branch is now:

\[
\boxed{
\exists\,h\neq0:\quad
(P_0+K)h=0,
\qquad
h|_{\text{allowed Moller boundary data}}=0.
}

Equivalently,

\[
\boxed{
-1\in\operatorname{spec}(G_SK).
}

If such a mode appears perturbatively near the physical regime, the claim that the common/history sector carries no new independent gravitational data fails on that background.

**Status:** `PROVED_HERE` as the correct hidden-mode criterion.

If the kernel remains invertible throughout the controlled perturbative domain, then the next obstacle is not DOF counting but the interpretation of the intrinsically two-boundary dynamics and its extension through the BMS/Coulomb sector.

**Status:** research program / `CONJECTURE`.