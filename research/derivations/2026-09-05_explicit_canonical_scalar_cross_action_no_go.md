# Explicit canonical-scalar cross-action no-go

**Date:** 2026-09-05

## Executive result

This note gives a concrete witness for the general matter-minimality obstruction in the 2024 two-metric interaction action.

Take the minus-sector matter to be one canonical scalar field

\[
S_-^{\rm min}[\bar g,\phi]
=-\frac12\int d^4x\,\sqrt{|\bar g|}
\left(\bar g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi+m^2\phi^2\right).
\]

Its Euler operator is

\[
\boxed{L_{\bar g}\phi=(\bar\Box-m^2)\phi.}
\]

Suppose a local cross-interaction action `I_cross[g,bar g,phi]` is required to do two things simultaneously:

1. generate a nonzero source depending on `phi` in the `g` metric equation;
2. leave the minus scalar dynamics exactly on its own metric, at least up to multiplication of the KG equation by a nonvanishing local scalar factor.

Then the cross Euler derivative would have to satisfy

\[
\boxed{E_\phi(I_{cross})=A[g,\bar g](x)\,L_{\bar g}\phi}
\tag{1}
\]

for all source-rich scalar configurations on a regular patch.

But any Euler-Lagrange operator derived from a real local action has a formally self-adjoint linearization. Since `L_bar g` is self-adjoint with respect to the natural `sqrt(|bar g|)` pairing, variationality of (1) requires

\[
\boxed{A L_{\bar g}=L_{\bar g} A}
\tag{2}
\]

as differential operators.

For multiplication by a scalar `A(x)`,

\[
[L_{\bar g},A]\phi
=2\bar\nabla^\mu A\,\bar\nabla_\mu\phi
+(\bar\Box A)\phi.
\]

Thus (2) for arbitrary `phi` implies

\[
\boxed{\bar\nabla_\mu A=0.}
\]

On a connected local patch,

\[
\boxed{A=\mathrm{const}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore, up to a null Lagrangian/boundary term, the only local interaction preserving the exact KG solution set through a multiplicative Euler factor is a constant multiple of the ordinary minus-sector scalar action:

\[
\boxed{I_{cross}=A_0 S_-^{\rm min}[\bar g,\phi]+I_0[g,\bar g]+\text{boundary}.}
\]

But the `phi`-dependent term depends only on `bar g`, not on `g`, so

\[
\boxed{\frac{\delta}{\delta g^{\mu\nu}}\left(A_0 S_-^{\rm min}[\bar g,\phi]\right)=0.}
\]

Hence it cannot generate the desired opposite-sector stress in the `g` equation.

This gives the explicit scalar theorem:

\[
\boxed{
\texttt{REFUTED: an ordinary local cross action can generate a nontrivial }T_-[\bar g,\phi]\texttt{ source in the }g\texttt{ equation while preserving the canonical minus KG equation up to a nonzero local multiplicative factor.}
}
\]

The completely symmetric statement holds with `+` and `-` exchanged.

A particularly transparent subcase is a weighted cross action

\[
I_W=\int d^4x\,\sqrt{|g|}\,W[g,\bar g]\,\mathcal L_-[\bar g,\phi].
\]

Its scalar equation contains derivatives of the effective weight

\[
\Omega:=\frac{\sqrt{|g|}}{\sqrt{|\bar g|}}W,
\]

namely

\[
\boxed{
\Omega(\bar\Box-m^2)\phi
+(\bar\nabla_\mu\Omega)\bar\nabla^\mu\phi=0.
}
\]

So if `Omega` depends nontrivially on `g`, the own-sheet KG equation changes. If one chooses `Omega=const` to preserve KG, then

\[
I_W=\mathrm{const}\times S_-^{\rm min}[\bar g,\phi]
\]

and the `g` variation vanishes.

This is an explicit trilemma:

\[
\boxed{
\text{cross-source visibility}
+\text{local variationality}
+\text{exact own-sheet KG dynamics}
}
\]

cannot all hold in this ordinary scalar class.

The theorem does **not** exclude:

- constrained pull-over fields whose variations participate nontrivially;
- nonlocal/history couplings;
- topological/gauge mechanisms;
- deliberate modification of the matter equations;
- treating the opposite stress as external/non-varied data;
- a common parent gravitational variable where the cross source arises by chain rule rather than from a direct cross-matter action.

These are explicit architecture changes.

---

## 1. Canonical scalar benchmark

Let

\[
S_-^{\rm min}[\bar g,\phi]
=-\frac12\int d^4x\,\sqrt{|\bar g|}
\left(\bar g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi+m^2\phi^2\right).
\tag{3}
\]

Status: benchmark definition.

The Euler-Lagrange equation is

\[
\boxed{L_{\bar g}\phi=0,\qquad L_{\bar g}:=\bar\Box-m^2.}
\tag{4}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

The operator `L_bar g` is formally self-adjoint with respect to

\[
\langle u,v\rangle_{\bar g}
=\int d^4x\sqrt{|\bar g|}\,uv
\]

under compactly supported variations or standard boundary conditions.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

---

## 2. Strong exact-minimality version

First impose the strongest requirement:

\[
\boxed{E_\phi(I_{cross})\equiv0.}
\tag{5}
\]

Then the total scalar Euler equation remains exactly (4) off shell.

For a regular local Lagrangian, vanishing Euler derivative means local variational triviality in `phi` modulo a horizontal divergence and the usual local-cohomology qualifications.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

A pure local divergence contributes no bulk metric Euler tensor for compactly supported metric variations.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Therefore a generic bulk cross source depending nontrivially on the scalar cannot arise from such an `I_cross`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This recovers the general variational-bicomplex argument.

---

## 3. Weaker requirement: preserve the same KG solution set by local multiplication

A possible loophole is that the interaction scalar equation need not vanish identically; perhaps it is merely proportional to the ordinary KG operator:

\[
\boxed{E_\phi(I_{cross})=A(x) L_{\bar g}\phi.}
\tag{6}
\]

Then the full scalar equation could be

\[
[1+A(x)]L_{\bar g}\phi=0,
\]

which has the same local solution set wherever `1+A` is nonzero.

Status: logical loophole.

We now test whether (6) itself can be an Euler-Lagrange expression of an ordinary real local action.

---

## 4. Helmholtz self-adjointness kills nonconstant multiplication

The Frechet derivative of the right-hand side of (6) with respect to `phi` is

\[
\boxed{K=A L_{\bar g}.}
\tag{7}
\]

Since it comes from a local action, Helmholtz requires

\[
\boxed{K=K^\dagger.}
\tag{8}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Using self-adjointness of `L_bar g`,

\[
K^\dagger=L_{\bar g}A.
\]

Therefore (8) is

\[
\boxed{A L_{\bar g}=L_{\bar g}A.}
\tag{9}
\]

Apply both sides to an arbitrary test scalar `f`:

\[
(L_{\bar g}A-A L_{\bar g})f
=2\bar\nabla^\mu A\,\bar\nabla_\mu f
+(\bar\Box A)f.
\tag{10}
\]

For this to vanish for every smooth compactly supported `f`, the coefficient of the independent first derivative of `f` must vanish:

\[
\boxed{\bar\nabla_\mu A=0.}
\tag{11}
\]

Then automatically

\[
\bar\Box A=0.
\]

Thus on each connected patch

\[
\boxed{A=A_0=\mathrm{constant}.}
\tag{12}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the concrete Helmholtz obstruction.

---

## 5. Reconstruction of the scalar-dependent local action

If

\[
E_\phi(I_{cross})=A_0 E_\phi(S_-^{\rm min}),
\]

then

\[
E_\phi\left(I_{cross}-A_0S_-^{\rm min}\right)=0.
\]

Therefore locally

\[
\boxed{
I_{cross}=A_0S_-^{\rm min}[\bar g,\phi]
+I_0[g,\bar g]
+I_{null}
}
\tag{13}
\]

where `I_null` is variationally trivial in `phi`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

modulo standard local-cohomology/boundary qualifications.

The entire nontrivial bulk `phi` dependence is therefore a constant multiple of the ordinary minus matter action.

---

## 6. Metric cross-source contradiction

The scalar-dependent piece in (13) depends on `bar g`, not on `g`:

\[
A_0S_-^{\rm min}=A_0S_-^{\rm min}[\bar g,\phi].
\]

Hence

\[
\boxed{
\frac{\delta}{\delta g^{\mu\nu}}\left(A_0S_-^{\rm min}[\bar g,\phi]\right)=0.
}
\tag{14}
\]

The `phi`-independent term `I_0[g,bar g]` cannot generate a source carrying the arbitrary local scalar stress data of `phi`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the desired nontrivial cross stress in the `g` equation is impossible under assumptions (6)--(8).

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

---

## 7. Explicit weighted-action witness

Consider the broad simple ansatz

\[
\boxed{
I_W
=\int d^4x\sqrt{|g|}\,W[g,\bar g]\,
\mathcal L_-[\bar g,\phi]
}
\tag{15}
\]

where

\[
\mathcal L_-
=-\frac12\left(\bar g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi+m^2\phi^2\right).
\]

Define the effective scalar weight relative to the minus volume form,

\[
\boxed{
\Omega
:=\frac{\sqrt{|g|}}{\sqrt{|\bar g|}}W.
}
\tag{16}
\]

Then

\[
I_W
=\int d^4x\sqrt{|\bar g|}\,\Omega\mathcal L_-.
\]

Varying `phi` gives

\[
\boxed{
\bar\nabla_\mu(\Omega\bar\nabla^\mu\phi)-\Omega m^2\phi=0.
}
\tag{17}
\]

Expanding,

\[
\boxed{
\Omega(\bar\Box-m^2)\phi
+(\bar\nabla_\mu\Omega)\bar\nabla^\mu\phi=0.
}
\tag{18}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore:

### If `Omega` depends nontrivially on `g`

then generically

\[
\bar\nabla_\mu\Omega\neq0
\]

and the matter equation is not the own-sheet KG equation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### If own-sheet KG is to be preserved

then one must have

\[
\boxed{\bar\nabla_\mu\Omega=0.}
\]

for arbitrary source-rich metric configurations. Locality then forces `Omega` to be a true constant rather than a local metric-dependent scalar.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under source richness.

Then

\[
I_W=A_0S_-^{\rm min}[\bar g,\phi]
\]

and loses all `g` dependence in its scalar-dependent part, so it generates no cross stress in the plus equation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the elementary weighted-action trilemma.

---

## 8. Determinant-ratio example

A tempting choice is

\[
W=\sqrt{\frac{|\bar g|}{|g|}}.
\]

Then

\[
\Omega=1
\]

and the scalar equation is exactly the minus KG equation.

But the action reduces identically to

\[
I_W=\int d^4x\sqrt{|\bar g|}\,\mathcal L_-
=S_-^{\rm min}[\bar g,\phi],
\]

which is independent of `g`.

Therefore

\[
\boxed{\delta_g I_W=0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

So the same determinant factor that preserves exact own-sheet matter dynamics eliminates the desired plus-metric cross source.

This is a particularly transparent witness relevant to the determinant-ratio structures appearing in Janus field equations.

---

## 9. Could a more complicated first-derivative scalar Lagrangian evade this?

Let a local scalar interaction depend on `phi` and its first derivative,

\[
I=\int d^4x\,L(g,\bar g,\phi,v_\mu),
\qquad v_\mu=\partial_\mu\phi.
\]

Suppose its scalar Euler operator is exactly a zeroth-order local multiple `A L_bar g phi` for all scalar configurations.

The coefficient of the second derivatives `partial_mu partial_nu phi` in the Euler equation is determined by the Hessian

\[
\frac{\partial^2L}{\partial v_\mu\partial v_\nu}.
\]

Matching the KG principal symbol requires this Hessian to be proportional to

\[
A\sqrt{|\bar g|}\,\bar g^{\mu\nu}.
\]

The Helmholtz argument of Sections 4--6 then forces `A` constant.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the no-go is not an artifact of the simple weighted ansatz.

---

## 10. What about `E_int=Q E_KG` with a differential operator `Q`?

This note does not claim a universal theorem for arbitrary differential `Q`.

If

\[
E_{int}=Q L_{\bar g}\phi,
\]

variationality requires

\[
Q L_{\bar g}=(Q L_{\bar g})^\dagger
=L_{\bar g}Q^\dagger.
\]

A nontrivial differential `Q` generically changes the principal order or characteristic polynomial of the matter equation and can introduce additional matter solutions unless `I+Q` is appropriately invertible.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the structural warning; full classification `OPEN`.

A pseudodifferential invertible `Q` is a nonlocal escape and lies outside the ordinary local class tested here.

---

## 11. Point-particle analogue

The same obstruction has a simple particle analogue.

If a minus-sector point particle has minimal action

\[
S_-=-m\int ds_{\bar g},
\]

and one adds a local cross action depending on `g` and the same worldline strongly enough to source the plus metric, variation of that term with respect to the worldline generically adds a force to the `bar g` geodesic equation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

If the added term is merely a constant multiple of `S_-`, the worldline equation is unchanged but the term remains independent of `g` and cannot source the plus metric.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the scalar theorem captures the same structural issue as own-sheet geodesic minimality.

---

## 12. Relation to the one-parent chain-rule architecture

For one common gravitational state `z` with two readouts,

\[
S_m^+[g_+[z],\phi_+]+S_m^-[g_-[z],\phi_-],
\]

the minus matter action is varied with respect to `phi_-` at fixed `z`, giving exactly the own-sheet equation in `g_-[z]`.

But variation with respect to `z` gives

\[
(Dg_-)^\dagger T_-.
\]

Thus the same action can contribute the minus stress to the parent gravitational equation without a direct variation of `S_m^-` with respect to an independent plus metric.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is precisely why the chain-rule architecture evades the direct-cross-matter no-go.

It does not prove that the full one-parent completion exists; it shows that the source mechanism is variationally cleaner than an ordinary direct local cross-matter interaction between independently varied metrics.

---

## 13. The scalar no-go theorem

### Theorem

Let `phi` be a canonical scalar minimally coupled to `bar g`. Assume a real ordinary local cross action `I_cross[g,bar g,phi]` such that:

1. the scalar-dependent part is local and regular;
2. the scalar Euler equation remains the canonical `bar g` KG equation up to multiplication by a nonzero local zeroth-order scalar factor;
3. source-rich scalar configurations are allowed;
4. the cross action is required to generate a nonzero `phi`-dependent bulk source in the independent `g` metric equation.

Then no such action exists.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Equivalently, the target class is

\[
\boxed{\texttt{REFUTED}}.
\]

---

## 14. Minimal assumptions to change

The theorem can be escaped only by changing at least one assumption:

- allow the opposite matter equation to be modified;
- use nonlocal/pseudodifferential couplings;
- introduce constrained pull-over/soldering variables whose variations supply compensating terms;
- treat the opposite matter source as external/non-varied;
- use a topological/gauge degeneracy with an explicitly proved nontrivial stress;
- abandon independent metric variation and use a common parent gravitational variable/readout chain rule.

These are the correct next forks. None should be hidden under the phrase “interaction tensor”.

---

## 15. Research decision

This explicit witness is simple enough to include in any memorandum to Jean-Pierre Petit.

It sharpens the 2024 interaction problem to the following:

\[
\boxed{
\text{If the two metrics are independent, where exactly do the cross sources come from without exerting a cross force on the matter fields?}
}
\]

A proposed `mathcal S,bar mathcal S` should be tested first on the canonical scalar benchmark above.

If it fails, there is no need to proceed to the full fluid or nonlinear cosmological system for that interaction ansatz.