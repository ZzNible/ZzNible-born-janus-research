# Constraint-normal first jet is not fixed by the FLRW charge family

**Date:** 2026-09-08

## Purpose

The preceding pass separated the scalar gauge-leaf direction from the constraint-normal direction.  In a local Abelianized chart,

\[
(T,\Pi;\ldots),\qquad C_0=\Pi,
\]

the reference gauge flow changes `T` while leaving `Pi` fixed.  Therefore the fixed reference-leaf construction does not by itself determine an arbitrary off-constraint jet `partial_Pi g`.

An attractive next idea was to use the open Janus FLRW charge family to determine that missing jet: because the target histories depend nontrivially on the conserved cosmological label `E`, perhaps the scalar constraint bends the gravitational shell in the `Pi` direction and the observed `E` response fixes `Dg[partial_Pi]`.

This note tests that idea carefully.  The conclusion is negative and useful:

> the nontrivial FLRW `E`-response is an **on-shell tangential response of the total constrained system**, not a coordinate-free constraint-normal datum.  A constraint-normal readout jet can be changed arbitrarily by adding a constraint-proportional off-shell term while leaving every on-shell metric history unchanged.  Even an exact deck can preserve this ambiguity.

Therefore the published/open FLRW family cannot select `partial_Pi g` by itself.  The missing normal jet must be fixed, if at all, by an independent off-shell principle such as the declared reference-leaf/normal-extension prescription, HDA closure, a variational action, or another genuine completion datum.

The note also computes the first relational `E` response of the source-audited dust target.  That response is nonzero, but it constrains only the on-shell pullback of the readout, not its ambient normal derivative.

---

## 1. One regular scalar constraint and its solution hypersurface

Let `M` denote the total canonical phase space, including gravity and matter, and let

\[
\boxed{C:M\to\mathbb R}
\]

be one regular scalar constraint on the local homogeneous patch,

\[
\boxed{dC\neq0.}
\]

Status: setup.

The constraint surface is

\[
\boxed{\mathcal S=C^{-1}(0).}
\]

Status: definition.

At `s in S`,

\[
\boxed{T_s\mathcal S=\ker dC_s.}
\]

Status: `KNOWN_THEOREM` / regular level-set theorem.

Choose any local transverse vector `n` satisfying

\[
\boxed{dC(n)=1.}
\]

Status: choice of a normalized transverse direction.

This `n` is not unique: for every tangent vector `w in T S`,

\[
\boxed{n'=n+w}
\]

is equally normalized because `dC(w)=0`.

Status: `PROVED_HERE`.

Thus there is no coordinate-free distinguished constraint normal without extra structure.

---

## 2. First normal jet of an off-shell readout is arbitrary from on-shell data

Let

\[
\boxed{G:U\subset M\to\mathcal Y}
\]

be any smooth ambient metric/readout extension, and let `A` be any smooth `Y`-valued function of the appropriate tensor type.

Define

\[
\boxed{G_A:=G+C A.}
\]

Status: construction.

On the constraint surface,

\[
\boxed{G_A|_{\mathcal S}=G|_{\mathcal S}.}
\]

Status: `PROVED_HERE`.

For every tangent `v in T S`,

\[
D(CA)[v]=dC(v)A+C\,DA[v]=0,
\]

so

\[
\boxed{DG_A[v]=DG[v].}
\]

Status: `PROVED_HERE`.

Hence the complete on-shell value and tangential first jet are unchanged.

But along a normalized transverse vector,

\[
D(CA)[n]=dC(n)A=A,
\]

and therefore

\[
\boxed{DG_A[n]=DG[n]+A.}
\]

Status: `PROVED_HERE`.

Since `A` is arbitrary locally,

\[
\boxed{
\texttt{PROVED_HERE: the constraint-normal first jet of a metric readout is not determined by its on-shell value and tangential first jet.}
}
\]

This is the first-jet analogue of the already documented higher-order off-shell extension ambiguity.

---

## 3. The proposed shell-bending factor is not separately invariant

Consider a one-parameter deformation

\[
\boxed{C_\epsilon=C_0+\epsilon C_1+O(\epsilon^2)}
\]

and an embedding of the deformed shell into the ambient phase space,

\[
\boxed{s_\epsilon=s+\epsilon V+O(\epsilon^2),\qquad C_0(s)=0.}
\]

Status: setup.

The constraint equation gives

\[
\boxed{dC_0(V)+C_1(s)=0.}
\]

Status: `PROVED_HERE` by differentiation.

Choose `n` with `dC_0(n)=1` and decompose

\[
\boxed{V=V_\parallel-C_1 n,\qquad V_\parallel\in T_s\mathcal S_0.}
\]

Status: `PROVED_HERE`.

For an undeformed ambient readout `G_0`, the induced shell variation contains

\[
\boxed{DG_0[V]=DG_0[V_\parallel]-C_1DG_0[n].}
\]

Status: `PROVED_HERE`.

It is tempting to interpret

\[
C_1DG_0[n]
\]

as an invariant shell-bending observable.  It is not.

Replace

\[
n\mapsto n+w,
\qquad w\in T\mathcal S_0.
\]

Then the same geometric displacement is represented by

\[
V_\parallel\mapsto V_\parallel+C_1w.
\]

The two induced changes cancel:

\[
DG_0[V_\parallel+C_1w]-C_1DG_0[n+w]
=DG_0[V_\parallel]-C_1DG_0[n].
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: }C_1DG[n]\texttt{ by itself is a coordinate-free shell-bending observable.}
}
\]

Only the complete pullback variation is invariant under the change of transverse splitting.

---

## 4. Exact constraint-proportional ambiguity of an entire family of shells

The previous result can be made stronger without perturbation theory.

Let `C_epsilon=0` be any smooth family of constraint surfaces and let `G_epsilon` be a family of ambient readouts.  For an arbitrary smooth tensor-valued `A_epsilon`, define

\[
\boxed{G'_\epsilon=G_\epsilon+A_\epsilon C_\epsilon.}
\]

Status: construction.

Then exactly, for every `epsilon`,

\[
\boxed{G'_\epsilon|_{C_\epsilon=0}=G_\epsilon|_{C_\epsilon=0}.}
\]

Status: `PROVED_HERE`.

Thus **all on-shell cosmological histories for the entire parameter family are identical**, not merely their first perturbative coefficient.

Status: `PROVED_HERE`.

Nevertheless the ambient first derivative transverse to `C_epsilon=0` shifts by `A_epsilon` after normalization.

Status: `PROVED_HERE` by the same calculation as Section 2.

Hence no amount of exact on-shell FLRW data can determine this off-shell normal first jet without an additional completion principle.

Status: `PROVED_HERE`.

---

## 5. Perturbative cancellation under a constraint-proportional change

Expand

\[
G_\epsilon=G_0+\epsilon G_1+O(\epsilon^2),
\qquad
A_\epsilon=A_0+O(\epsilon).
\]

Then

\[
G'_0=G_0+A_0C_0,
\]

and on the reference shell,

\[
\boxed{G'_1|_{\mathcal S_0}=G_1|_{\mathcal S_0}+A_0C_1.}
\]

Status: `PROVED_HERE` by expanding `A_epsilon C_epsilon`.

At the same time,

\[
\boxed{DG'_0[n]=DG_0[n]+A_0.}
\]

Status: `PROVED_HERE`.

The first shell pullback variation is

\[
\delta\bar G
=G_1|_{\mathcal S_0}
+DG_0[V_\parallel]
-C_1DG_0[n].
\]

Status: `PROVED_HERE`.

For the primed representative the extra `+A_0C_1` from `G'_1` cancels exactly the extra `-C_1A_0` from the normal derivative.

Therefore

\[
\boxed{\delta\bar G'=\delta\bar G.}
\]

Status: `PROVED_HERE`.

This is the precise invariant statement that replaces the proposed isolated shell-bending product.

---

## 6. Deck-compatible normal-jet ambiguity

Assume now a local involutive deck `J` and an odd scalar constraint,

\[
\boxed{\mathcal J^2=I,\qquad C\circ\mathcal J=-C.}
\]

Status: completion hypothesis; the anti-symplectic realization of such a local grading has been constructed in earlier passes, while its full global existence remains `CONJECTURE`.

Let one universal readout `G` generate the two sheets,

\[
\boxed{g_+=G,\qquad g_-=G\circ\mathcal J.}
\]

Status: construction.

Choose a deck-even tensor functional

\[
\boxed{A\circ\mathcal J=A}
\]

and define

\[
\boxed{G_A=G+CA.}
\]

Status: construction.

Then

\[
G_A\circ\mathcal J
=G\circ\mathcal J-(CA),
\]

so the exact same-function sheet-exchange construction is preserved.

Status: `PROVED_HERE`.

On `C=0`, both physical metric readouts are unchanged.

Status: `PROVED_HERE`.

At a deck-fixed point, choose a deck-odd normalized transverse vector `n` when such a local choice is available,

\[
\boxed{\mathcal J_*n=-n.}
\]

Status: local grading choice / `PROVED_HERE` in the standard Abelianized normal form `J(T,Pi)=(T,-Pi)` with `n=partial_Pi`.

Then the constraint-proportional correction shifts the two normal jets oppositely:

\[
\boxed{
Dg_+^A[n]-Dg_+[n]=+A,
}
\]

\[
\boxed{
Dg_-^A[n]-Dg_-[n]=-A.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: exact deck covariance does not by itself fix the odd constraint-normal metric jet.}
}
\]

The linear Janus tangent on physical tangential directions is unchanged because `C A` has zero tangential derivative on the constraint surface.

Status: `PROVED_HERE`.

---

## 7. Matter-charge variation is tangent to the total constraint surface

The most important conceptual point is easiest to see before eliminating the matter charge.

Let `E` denote a matter/integration coordinate or a smooth coordinate on the matter-reduced sector, and write locally

\[
\boxed{C=C(z_g,E,\ldots).}
\]

Status: setup.

A one-parameter family of physical states labelled by `E` satisfies

\[
\boxed{C(z_g(E),E)=0.}
\]

Status: definition of the on-shell family.

Differentiate:

\[
\boxed{
D_{z_g}C\,[z_g'(E)]+\partial_EC=0.
}
\]

Status: `PROVED_HERE`.

If `E` is retained as a coordinate of the **total** constrained phase space, the total variation

\[
\boxed{V_E=(z_g'(E),\partial_E)}
\]

satisfies

\[
\boxed{dC(V_E)=0.}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{V_E\in T\mathcal S.}
\]

Status: `PROVED_HERE`.

So the physical change from one conserved-charge solution to a neighboring one is intrinsically tangent to the total constraint surface.

The gravitational component alone can look transverse after the matter coordinate is projected out or after the scalar constraint is solved as

\[
E=\mathcal E_G(z_g),
\]

but that is a property of the chosen projection, not a coordinate-free normal displacement of the total constrained system.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: nontrivial dependence of the physical Janus family on the conserved charge }E\texttt{ proves that the fundamental metric readout has a nonzero total constraint-normal }\partial_\Pi\texttt{ jet.}
}
\]

Status: `REFUTED` as an inference.

---

## 8. Gravitational charge pullback is a projected description

Suppose the scalar constraint can be solved locally for the matter charge,

\[
\boxed{E=\mathcal E_G(a,p).}
\]

Status: local solvability assumption, used in the earlier homogeneous charge-pullback construction.

Then the on-shell family

\[
\boxed{b=F_E(a)}
\]

can be represented gravitationally as

\[
\boxed{b=F_{\mathcal E_G(a,p)}(a).}
\]

Status: previous `PROVED_HERE` at constrained-mechanics level.

The momentum derivative

\[
\partial_pb
=(\partial_EF_E)\,\partial_p\mathcal E_G
\]

is real and can be nonzero.

Status: previous/current `PROVED_HERE`.

But Section 7 shows that this does **not** imply that the original total-space readout fundamentally depends on a constraint-normal gravitational momentum.  The dependence can arise because the matter-labelled tangent family has been projected onto gravitational coordinates after solving the constraint.

Status: `PROVED_HERE`.

Thus the charge-pullback is a valid reduced representation, but its momentum dependence must not automatically be classified as either a horizontal physical momentum jet or a constraint-normal off-shell jet without specifying the total canonical chart and extension.

Status: `PROVED_HERE`.

---

## 9. Source-audited relational Janus target

For two positive FLRW histories define

\[
\boxed{x_+=\log a,\qquad x_-=\log b}
\]

and

\[
\boxed{
T=\frac{x_++x_-}{2},
\qquad
R=\frac{x_+-x_-}{2}.
}
\]

Status: definition.

Let the logarithmic target velocities be

\[
\boxed{u_+(a,E)=\frac{v_+(a,E)}a,
\qquad
u_-(b,E)=\frac{v_-(b,E)}b.}
\]

Status: definition.

The target relational slope is

\[
\boxed{
\frac{dR}{dT}
=F(T,R,E)
:=\frac{u_+-u_-}{u_++u_-}.
}
\]

Status: previous `PROVED_HERE` from the source-audited target flows.

Assume a common reference branch at

\[
\boxed{E=0,\qquad R=0,\qquad u_+=u_-=u_0(T).}
\]

Status: regular benchmark assumption.

Define the first charge response

\[
\boxed{r(T):=\left.\partial_ER(T,E)\right|_{E=0}.}
\]

Status: definition.

Linearizing the relational ODE gives

\[
\boxed{
r'(T)=F_R(T,0,0)r(T)+F_E(T,0,0).
}
\]

Status: `PROVED_HERE` by ordinary ODE linearization.

Writing `x=e^T`, direct differentiation yields

\[
\boxed{
F_R(T,0,0)
=\frac{x\left[\partial_a u_++\partial_bu_-\right]_0}{2u_0},
}
\]

and

\[
\boxed{
F_E(T,0,0)
=\frac{\left[\partial_Eu_+-\partial_Eu_-\right]_0}{2u_0}.
}
\]

Status: `PROVED_HERE`.

This is an on-shell relational datum: lapse rescaling has already canceled in `dR/dT`.

Status: `PROVED_HERE`.

---

## 10. Explicit dust linearization around the common Milne-type branch

Use a small positive branch parameter `e` and write the source-audited first integrals in the normalized form

\[
\boxed{
v_+^2=C^2\left(1-\frac{\alpha e}{a}\right),
\qquad
v_-^2=C^2\left(1+\frac{\beta e}{b}\right),
}
\]

with

\[
\boxed{\alpha>0,\qquad\beta>0.}
\]

Status: normalized rewrite of the previously source-audited fixed-charge dust branch; the proportionality of `alpha e`, `beta e` to the published conserved charge is convention-dependent.

At `e=0`,

\[
\boxed{u_0=Ce^{-T}.}
\]

Status: `PROVED_HERE`.

Differentiating at the common branch gives

\[
\boxed{F_R=-1}
\]

and

\[
\boxed{F_e=-\frac{\alpha+\beta}{4}e^{-T}.}
\]

Status: `PROVED_HERE` by direct differentiation.

Therefore the first relative response satisfies

\[
\boxed{
r'(T)+r(T)
=-\frac{\alpha+\beta}{4}e^{-T}.
}
\]

Status: `PROVED_HERE`.

Its solution is

\[
\boxed{
r(T)
=e^{-T}\left[
C_0-\frac{\alpha+\beta}{4}T
\right],
}
\]

where `C_0` is fixed by the synchronization/boundary condition.

Status: `PROVED_HERE`.

This nonzero `r(T)` is a precise target for the completed theory, but by Sections 2--8 it is **not** a measurement of an ambient `partial_Pi` metric jet.

Status: `PROVED_HERE`.

---

## 11. Why the dust response is not new evidence for a second gravitational datum

The response `r(T)` is first order in the conserved dust-family parameter around the common branch.

Status: `PROVED_HERE`.

The project already has a one-parent linear mechanism in which physical metric tangents are opposite and the parent source is the chain-rule difference

\[
\boxed{T_+-T_-.}
\]

Status: previous `PROVED_HERE`.

Consequently a nonzero first `E` response of the two FLRW histories is exactly the kind of on-shell linear source response that the one-parent architecture was designed to carry.  It does not by itself demand a new homogeneous gravitational canonical pair or a new off-constraint momentum jet.

Status: `PROVED_HERE` as a scope statement; equality of the full numerical dust coefficient with the strict field-theory candidate remains `OPEN`.

---

## 12. Relation to the horizontal KG determinant theorem

The cross-sheet KG determinant theorem proved a constraint on **horizontal/reduced physical gravitational coordinates** under its explicit assumptions.

Status: previous `PROVED_HERE` conditional theorem.

A constraint-normal coordinate `Pi` in

\[
C_0=\Pi
\]

is not one of those horizontal reduced coordinates.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED: the horizontal KG determinant theorem can be applied without modification to eliminate an arbitrary constraint-normal }\partial_\Pi g\texttt{ extension.}
}
\]

Status: `REFUTED` as an inference; the original theorem remains valid in its stated horizontal class.

Conversely, Sections 2--8 show that the FLRW target cannot be used to **force** such a normal extension either.

Status: `PROVED_HERE`.

The normal extension is therefore a genuine off-shell completion question.

---

## 13. Minimal normal-flat representative

A mathematically economical representative in the local Abelianized chart is to impose

\[
\boxed{
\partial_\Pi g_\pm\big|_{\Pi=0}=0
}
\]

in addition to the already-fixed reference-leaf transport along `T`.

Status: `CONJECTURE` / proposed completion convention, not a theorem.

This introduces no new source-visible normal datum by hand.

Status: `PROVED_HERE` as a property of the convention.

The recent mixed zero/nonzero-mode theorem already gives

\[
\boxed{\mathcal O^{ref}_{2,0\times k}=0}
\]

for the pure reference-leaf/configuration-slice class on a compact regular FP patch.

Status: previous `PROVED_HERE`.

Therefore the normal-flat representative is the least expensive branch to test first against the source-audited homogeneous target.

Status: research recommendation / `CONJECTURE`.

If it reproduces the Janus relational dust response, no independent constraint-normal jet is needed.

Status: `OPEN`.

If it fails, adding `partial_Pi g` is a genuine enlargement of the completion class and its full HDA/matter-minimality consequences must be computed rather than inferred from minisuperspace.

Status: `OPEN`.

---

## 14. Correct current P0

The decisive comparison is now:

\[
\boxed{
\text{fixed normal-flat + reference-leaf parent response}
\quad\stackrel{?}{=}\quad
r_{Janus}(T)
}
\]

with

\[
\boxed{
r_{Janus}(T)
=e^{-T}\left[
C_0-\frac{\alpha+\beta}{4}T
\right]
}
\]

for the normalized dust benchmark.

Status: `OPEN` comparison; target side `PROVED_HERE` from the source-audited branch.

This must be computed in the actual declared geometric clock (compact CMC where regular, volume clock where necessary) using the same one-parent scalar/readout jets already fixed by the nonzero-mode architecture.

Status: research plan.

If the equality holds, the homogeneous open-family response and the mixed `0 x k` second-order HDA PASS coexist in one minimal class.

Status: conditional implication / `PROVED_HERE`.

If the equality fails, the next test is not to fit an arbitrary minisuperspace momentum dependence.  It is to determine the **minimal constraint-normal extension class** compatible with deck parity and then recompute the mixed scalar algebra with generic two-KG polarizations.

Status: research plan.

---

## Claim-status summary

- `KNOWN_THEOREM`: for a regular scalar constraint `C=0`, the tangent space is `ker dC`.
- `PROVED_HERE`: `G -> G + C A` leaves the on-shell readout and every tangential first derivative unchanged while shifting the normalized constraint-normal first derivative by arbitrary `A`.
- `REFUTED`: the isolated product `C_1 DG[n]` is a coordinate-free shell-bending observable.
- `PROVED_HERE`: the complete pullback variation is invariant under changes of transverse splitting and under exact constraint-proportional changes `G_epsilon -> G_epsilon + A_epsilon C_epsilon`.
- `PROVED_HERE`: under an odd deck-covariant scalar constraint, a deck-even `A` preserves exact same-function sheet exchange while shifting the two normal metric jets oppositely.
- `PROVED_HERE`: varying a conserved matter charge along a family of physical solutions is tangent to the **total** constraint surface.
- `REFUTED`: nontrivial FLRW `E` dependence proves a nonzero total constraint-normal `partial_Pi g` jet.
- `PROVED_HERE`: solving the constraint for `E=E_G(a,p)` can make this tangential total-space variation appear as gravitational momentum dependence after projection.
- `PROVED_HERE`: the source-audited relational dust response obeys `r'=F_R r+F_E`; in the normalized small-charge branch `r'+r=-(alpha+beta)e^{-T}/4` and `r=e^{-T}[C_0-(alpha+beta)T/4]`.
- `REFUTED`: the horizontal KG determinant theorem automatically eliminates a constraint-normal `Pi` extension.
- `CONJECTURE`: the normal-flat `partial_Pi g=0` representative is the minimal completion convention to test first.
- `OPEN`: compute the normal-flat/reference-leaf dust response in the actual CMC/volume parent and compare it with the target `r_Janus(T)`.
