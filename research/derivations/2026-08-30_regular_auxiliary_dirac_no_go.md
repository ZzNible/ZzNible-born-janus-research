# Regular pure-gravity auxiliary Dirac no-go at 2PM

**Date:** 2026-08-30

This pass tests the least destructive escape left by `2026-08-30_separable_two_matter_2pm_no_go.md`:

> Can one add a nonpropagating first-order soldering/embedding auxiliary sector, impose only pure-gravity second-class constraints, and use the resulting Dirac bracket to remove the mixed two-matter Poisson obstruction without adding a propagating gravitational degree of freedom?

The answer is negative for the regular perturbative class defined below.

The proof has two parts:

1. a pure-gravity second-class auxiliary sector can indeed change the reduced gravitational symplectic form without adding physical DOF; therefore this escape is not vacuous;
2. nevertheless, if that Dirac deformation is smooth at the Minkowski/linear-GR background, the **symmetric nonlocal part** of the mixed readout bracket at the first nonlinear order is invariant. For a quadratic common momentum correction, the algebraic symmetry of its bilinear kernel then forces any nonlocal momentum-dependent piece to vanish if two-matter HDA closure is to hold. This contradicts the 2PM vacuum scalar constraint, which requires an inverse-differential momentum-squared common correction.

Thus a regular matter-independent pure-gravity auxiliary Dirac sector does not rescue the separable two-matter Einstein-readout class.

This is still a conditional no-go. Singular/nonlocal linear symplectic structures, matter-dependent second-class constraints, non-separable matter constraints, or modified vacuum equations lie outside the theorem.

All statuses follow the project vocabulary.

---

## 1. Auxiliary graph constraints can change the reduced symplectic form

Start from a gravitational phase space `(P,Omega_0)` with local coordinates `z^A`. Add auxiliary canonical pairs

\[
(u^I,v_I),
\qquad
\Omega_{aux}=\delta v_I\wedge\delta u^I.
\]

Impose pure-gravity graph constraints

\[
\boxed{
\chi_1^I=u^I-F^I(z)=0,
\qquad
\chi_{2I}=v_I-G_I(z)=0.
}
\]

When the constraint matrix is invertible, these are second-class.

**Status:** `KNOWN_THEOREM` / standard Dirac reduction.

Pulling the extended symplectic form to the graph gives

\[
\boxed{
\Omega_{red}
=\Omega_0+\delta G_I\wedge\delta F^I.
}
\]

**Status:** `PROVED_HERE`.

Thus auxiliary second-class variables can alter the reduced symplectic form while adding no physical DOF.

Indeed each auxiliary canonical pair contributes two phase-space dimensions and each pair of second-class constraints removes two.

**Status:** `KNOWN_THEOREM`.

Locally, with enough auxiliary pairs, any exact symplectic deformation

\[
\Omega_0+\delta\alpha
\]

can be represented in graph form, e.g. by choosing `F^A=z^A` and `G_A=alpha_A(z)` in a coordinate patch.

**Status:** `PROVED_HERE` locally.

So the auxiliary-Dirac escape is kinematically real; it must be tested rather than dismissed.

---

## 2. Pure-gravity constraints leave the matter brackets independent

Let the two matter sectors have canonical variables `m_+,m_-`, and let all second-class auxiliary constraints depend only on gravitational/auxiliary variables.

Then

\[
\{m_\sigma,\chi_A\}=0.
\]

The Dirac bracket therefore leaves

\[
\boxed{
\{m_+,m_-\}_D=0,
}
\]

and the individual canonical matter brackets unchanged.

**Status:** `PROVED_HERE` from the Dirac-bracket formula.

Hence a pure-gravity auxiliary can only cure the two-matter obstruction by changing the **gravitational** bracket of the two metric readouts.

---

## 3. Regular linear limit

Assume the reduced Dirac Poisson tensor is smooth around the common linear background:

\[
\boxed{
\Pi_D(z)=\Pi_0+\Pi_1(z)+O(z^2),
}
\]

where `Pi_0` is the standard local nondegenerate linearized GR Poisson tensor after a local Darboux transformation.

**Status:** assumption defining the regular auxiliary class.

This excludes an auxiliary sector whose reduced bracket is singular or already pseudodifferential at the vacuum background.

Such a singular/nonlocal linear theory is not automatically impossible, but it no longer belongs to the current Fierz-Pauli/Holst linear benchmark and is treated as a separate modification of hypothesis.

**Status:** scope statement.

Let `V` denote the source-relevant physical linear gravitational configuration space after quotienting the one parent gauge, and let `W` denote the space of physical metric components seen by the matter stress pairing.

The linear odd Janus readout is an injective local map

\[
\boxed{
E:V\hookrightarrow W,
}
\]

with

\[
\boxed{
q_+^{(1)}=+E Q,
\qquad
q_-^{(1)}=-E Q.
}
\]

**Status:** prior `PROVED_HERE` for the source-relevant linear grading; injectivity is the regularity assumption that the physical graviton actually changes the metric readout.

The common second-order piece is

\[
\boxed{
q_\pm
=q_0\pm E Q+C_2[Q,P]+O(3).
}
\]

---

## 4. First nonlinear cross bracket under a general regular Dirac deformation

Define

\[
A:=D_PC_2.
\]

At first nonlinear order, the mixed readout bracket has contributions from

1. the canonical background bracket `Pi_0` acting between the linear readout and `C_2`;
2. the first correction `Pi_1` acting between the two linear readouts.

All other terms are higher order.

**Status:** `PROVED_HERE` by perturbative degree counting.

The `Pi_0` contribution is

\[
\boxed{
\Pi_{+-}^{(1)}\big|_{C_2}
=E A^*+A E^*,
}
\]

up to the fixed overall sign convention for the canonical pairing.

**Status:** `PROVED_HERE`.

The `Pi_1` contribution uses only the configuration-configuration block of the Poisson correction because the linear readouts have no momentum derivative. Write that block as `B` on `V`.

Since every Poisson tensor is antisymmetric,

\[
\boxed{B^*=-B.}
\]

Its contribution is

\[
\boxed{-E B E^*.}
\]

which is antisymmetric as an operator on `W`.

**Status:** `PROVED_HERE`.

Therefore the symmetric part of the mixed readout bracket is independent of **every regular first-order pure-gravity Dirac deformation**:

\[
\boxed{
\operatorname{Sym}\Pi_{+-}^{(1)}
=E A^*+A E^*.
}
\]

**Status:** `PROVED_HERE`.

For `E=I` this reduces to

\[
\operatorname{Sym}\Pi_{+-}^{(1)}=A+A^*.
\]

This is the key invariant of the pass.

---

## 5. Stress polarization forces the nonlocal symmetric cross bracket to vanish

The previous two-matter stress-polarization theorem remains valid after a pure-gravity Dirac reduction because the matter brackets are unchanged and the descriptor remains matter-independent.

For arbitrary independent KG stress variations at fixed `(rho_\pm,j_\pm)`, one obtains

\[
\boxed{
N\Pi_{+-}M-M\Pi_{+-}N=0
}
\]

on the full symmetric-stress test space.

**Status:** prior `PROVED_HERE`, now applied to the Dirac-reduced pure-gravity class.

Consequently the nonlocal/pseudodifferential part of the symmetric operator must vanish:

\[
\boxed{
\operatorname{Nonlocal}
\left(E A^*+A E^*\right)=0.
}

**Status:** `PROVED_HERE`.

The antisymmetric `Pi_1` correction cannot affect this condition.

---

## 6. Decomposition relative to the linear graviton image

Choose any local nondegenerate stress pairing on `W` and decompose

\[
W=E(V)\oplus W_\perp.
\]

Because `E` is injective, identify `E(V)` locally with `V`.

Decompose

\[
A=A_\parallel+A_\perp,
\]

where

\[
A_\parallel:V\to E(V),
\qquad
A_\perp:V\to W_\perp.
\]

Then, in block form,

\[
E A^*+A E^*
=\begin{pmatrix}
A_\parallel+A_\parallel^* & A_\perp^*\\
A_\perp & 0
\end{pmatrix}.
\]

**Status:** `PROVED_HERE`.

Hence vanishing of the **nonlocal** symmetric part implies separately

\[
\boxed{
\operatorname{Nonlocal}A_\perp=0,
}
\]

and

\[
\boxed{
\operatorname{Nonlocal}
(A_\parallel+A_\parallel^*)=0.
}
\]

**Status:** `PROVED_HERE`.

Thus any surviving nonlocal momentum derivative would have to lie entirely in the linear graviton image and be skew-adjoint there.

---

## 7. Quadratic-kernel symmetry lemma

Now isolate the momentum-quadratic part of the common readout:

\[
\boxed{
C_{PP}(P,P)=\frac12\,\mathcal B(P,P),
}
\]

where the bilinear kernel may always be chosen symmetric in its two momentum arguments:

\[
\boxed{
\mathcal B(u,v)=\mathcal B(v,u).
}
\]

**Status:** `PROVED_HERE` because only the symmetric part of a bilinear kernel contributes to the quadratic map.

Its momentum derivative is

\[
\boxed{
A_P(u)=\mathcal B(u,P).
}
\]

(up to the conventional factor two absorbed in `B`).

**Status:** `PROVED_HERE`.

Consider the nonlocal part. Section 6 already implies that its component into `W_perp` vanishes, so the only possible nonlocal part is a map `V->V`.

The remaining HDA condition says that for every background `P`,

\[
\boxed{
\mathcal B(\cdot,P)^*
=-\mathcal B(\cdot,P)
}
\]

on `V`.

In components, after lowering the output index with the local pairing,

\[
B_{abc}=B_{acb}
\]

from symmetry of the two momentum inputs, while skew-adjointness gives

\[
B_{abc}=-B_{bac}.
\]

These two symmetries force

\[
\boxed{B_{abc}=0.}
\]

Indeed,

\[
B_{abc}
=B_{acb}
=-B_{cab}
=-B_{cba}
=+B_{bca}
=+B_{bac}
=-B_{abc}.
\]

**Status:** `PROVED_HERE`.

Therefore:

\[
\boxed{
\operatorname{Nonlocal}\mathcal B=0.
}
\]

Equivalently, **a nonlocal quadratic momentum correction cannot hide entirely in the skew part of `D_PC_2`**.

**Status:** `PROVED_HERE`.

This closes the main loophole left in the previous principal-symbol argument.

---

## 8. Vacuum scalar constraint requires a nonlocal `P^2` common correction

On the tested TT vacuum branch,

\[
q_\pm=\delta\pm\epsilon h+\epsilon^2c,
\qquad
p_-^{(1)}=p_+^{(1)}=p^{TT},
\]

and both scalar constraints reduce to

\[
\boxed{
R^{(1)}[c]
=p^{ij}p_{ij}-R^{(2)}[h,h].
}
\]

**Status:** prior `PROVED_HERE`.

Set the `h^2` source aside and isolate the momentum-quadratic part:

\[
\boxed{
R^{(1)}[C_{PP}(p,p)]
=p^{ij}p_{ij}.
}

**Status:** `PROVED_HERE` by polarization of the known 2PM equation.

The operator

\[
R^{(1)}[c]
=\partial_i\partial_jc^{ij}-\Delta c^i{}_i
\]

is second order.

**Status:** `KNOWN_THEOREM`.

For arbitrary high-frequency compact-support momentum data, a finite-order/order-zero quadratic kernel `B` cannot solve this equation: the principal symbol of `R^(1)` raises differential order by two, whereas the source `p:p` has differential order zero.

A nontrivial inverse second-order/pseudodifferential component is therefore required in `C_PP` on the nonzero-mode sector.

**Status:** `PROVED_HERE` by principal-symbol scaling; equivalent to the explicit `Delta^-1(p^2)` benchmark already found earlier.

Hence

\[
\boxed{
\operatorname{Nonlocal}\mathcal B\neq0
}
\]

generically.

**Status:** `PROVED_HERE` for the tested generic 2PM vacuum branch.

This contradicts Section 7.

---

## 9. Main theorem

### Theorem — regular pure-gravity auxiliary Dirac rescue fails

Assume:

1. one physical gravitational phase space with the standard local linearized GR/Holst symplectic structure up to a smooth local Darboux transformation;
2. any number of nonpropagating **pure-gravity** auxiliary canonical pairs eliminated by regular second-class constraints;
3. two independent minimally coupled matter sectors with no direct `m_+m_-` scalar interaction;
4. matter-independent geometric descriptor/pull-over;
5. linear source-relevant readouts `q_+^(1)=+EQ`, `q_-^(1)=-EQ` with `E` injective;
6. a common quadratic 2PM metric correction `C_2`, including its momentum-quadratic part `C_PP`;
7. the tested vacuum Einstein scalar constraint for both readouts;
8. one-parent HDA closure for arbitrary independent KG stress variations.

Then requirements 1--8 are mutually inconsistent.

**Status:** `PROVED_HERE`.

Therefore the completion class

\[
\boxed{
\begin{array}{c}
\text{one regular GR/Holst phase space}\\
+\text{pure-gravity nonpropagating second-class auxiliaries}\\
+\text{two separable independent matter sectors}\\
+\text{matter-independent pull-over}\\
+\text{both tested vacuum Einstein readout constraints}
\end{array}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

at the first common momentum-dependent nonlinear order.

---

## 10. Why the auxiliary freedom is insufficient

The intuitive reason is now transparent.

A regular second-class auxiliary can add an arbitrary **antisymmetric** first-order correction to the reduced Poisson tensor.

But the two independent matter sectors probe the **symmetric** part of the mixed readout bracket generated by the common nonlinear reconstruction.

At the first nonlinear order,

\[
\boxed{
\operatorname{Sym}\{q_+,q_-\}_D
}
\]

is insensitive to the auxiliary Poisson correction and depends only on the momentum derivative of the common readout.

The vacuum scalar constraint forces that derivative to contain inverse spatial derivatives.

The quadratic-kernel symmetry lemma prevents those inverse derivatives from being hidden in a purely skew map.

This is the structural core of the no-go.

---

## 11. Relation to previous anti-symplectic graph reductions

Earlier in the project, anti-symplectic conjugation constraints between two auxiliary gravitational copies were shown to be second-class and to remove exactly the second gravitational copy.

**Status:** prior `PROVED_HERE`.

That result remains correct as a **DOF reduction mechanism**.

The new theorem says something different: if after reduction the surviving nonlinear physical readouts satisfy the present assumptions, second-classness alone does not guarantee matter-coupled HDA closure.

**Status:** `PROVED_HERE`.

Thus

\[
\boxed{
\text{“second-class removes the second graviton”}
\not\Rightarrow
\text{“second-class repairs the nonlinear two-matter scalar algebra”.}
}

**Status:** `PROVED_HERE`.

---

## 12. Escapes that remain logically open

The theorem closes the preferred **pure-gravity regular auxiliary** escape, but not every imaginable completion.

### A. Matter-dependent second-class structure

Allow the auxiliary constraints or reduced Dirac tensor to depend explicitly on the matter stresses.

**Status:** `CONJECTURE`.

Cost: the gravitational gauge/readout structure becomes matter-microstate dependent and must be checked against independent geodesic sectors and equivalence-principle interpretation.

### B. Non-separable scalar constraint

Add a joint term

\[
H_{cross}[m_+,m_-;z]
\]

whose bracket cancels the mixed stress polarization.

**Status:** `CONJECTURE`.

Generic direct cross-matter dynamics was already disfavored/refuted; only constraint-trivial or specially degenerate terms remain plausible.

### C. Singular or nonlocal linear symplectic structure

Permit the reduced Dirac bracket to be pseudodifferential or singular already at the common vacuum background.

**Status:** `CONJECTURE`.

Cost: this abandons the current standard local Fierz-Pauli/Holst linear benchmark and requires a new stability/causality/quantization audit from the beginning.

### D. Relax the second vacuum Einstein readout equation

Keep one parent Einstein/Holst scalar as fundamental but allow the second metric readout to obey a reconstructed modified equation rather than `S_-(g_-)=0` separately in vacuum.

**Status:** `CONJECTURE`.

Cost: this is a genuine departure from the published 2007 Janus vacuum pair and must be labeled as a new completion.

### E. Weaken arbitrary independent matter sectors

Restrict the allowed matter stresses so the polarization theorem no longer spans the full symmetric test space.

**Status:** `CONJECTURE`.

Cost: this conflicts with the current goal of two independent ordinary matter sectors and would require a new physical principle selecting the restricted states.

---

## 13. Minimal surviving modification

Among the remaining escapes, the mathematically smallest is no longer a pure-gravity auxiliary Dirac repair.

The cleanest remaining branch is now:

\[
\boxed{
\text{ONE parent Einstein/Holst constraint}
+\text{TWO physical metric readouts}
+\text{do not require the minus readout to satisfy an independent vacuum Einstein constraint}.}
\]

**Status:** `CONJECTURE` as the next completion class.

In that architecture the common `P^2` correction need not solve a second copy of

\[
R^{(1)}[c]=P^2-\cdots
\]

as an independent geometric constraint. It is instead whatever composite response is generated by the one parent constraint and the readout map.

This is a substantive change relative to published Janus vacuum equations, but it preserves

- one gravitational kinetic pair;
- one parent Diff/Lorentz;
- two independent matter sectors;
- opposite linear source response through the readout Jacobians;
- no second graviton.

Whether this weaker completion can reproduce the published symmetric vacuum solutions as a **solution subset** rather than as two independent field equations is the next precise question.

---

## 14. Verdict

The branch proposed at the end of the previous pass,

\[
\boxed{
\text{“use a pure-gravity nonpropagating second-class auxiliary to repair the mixed Dirac bracket”}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

for every **regular perturbative auxiliary reduction with the standard local linear GR/Holst limit** under the theorem assumptions.

The obstruction is not DOF counting. It is the invariant symmetric nonlocal cross-readout bracket forced by the momentum-quadratic common response.

The next pass should therefore stop trying to save the second independent vacuum Einstein readout equation by canonical engineering and test the minimal weaker hypothesis:

> Can one parent Einstein/Holst equation plus a composite minus readout reproduce the Janus Schwarzschild/Kerr/FLRW benchmarks without demanding `G[g_-]=0` as an independent equation?
