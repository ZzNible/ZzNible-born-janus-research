# Combined homogeneous strict one-pair no-go

**Date:** 2026-09-08

## Purpose

Two independent homogeneous results obtained earlier on 2026-09-08 can now be composed into a stronger theorem.

1. **Cross-sheet KG determinant theorem:** in the strict additive one-parent class with one reduced homogeneous gravitational canonical pair, two independent minimally coupled canonical KG sectors, one geometric matter-independent minus lapse pull-over, and no direct cross-matter term, scalar closure for arbitrary KG polarizations forces

\[
\boxed{\{a,b\}=0.}
\]

Hence the two positive homogeneous scale-factor readouts have rank at most one.

2. **Fixed-`E` involutive dust theorem:** on the published Janus dust branch with `E<0`, no real smooth positive-scale-factor involution `F` on an open interval can simultaneously satisfy

\[
F\circ F=I
\]

and dynamically exchange the two published dust vector fields.

Taken together, these results close the last rank-one/rank-two loophole **inside the strict one-pair exact-deck class**.

The conclusion is:

> a strict one-parent completion whose reduced homogeneous gravitational sector contains only one canonical pair, whose two physical FLRW readouts are exchanged by an exact anti-symplectic same-readout deck, and whose two matter sectors are generic independent minimally coupled KG fields cannot reproduce the published finite-amplitude Janus dust branch on a nontrivial open time interval.

This is a no-go for a clearly specified class, not for every conceivable one-parent completion and not for the published Janus equations themselves.

---

## 1. Assumptions

Work on a compact regular homogeneous/reference gauge patch with one reduced gravitational canonical pair

\[
\boxed{\{Q,P\}=1.}
\]

Assume positive physical scale-factor readouts

\[
\boxed{a=a(Q,P)>0,\qquad b=b(Q,P)>0.}
\]

and an involutive reduced anti-symplectic deck

\[
\boxed{j(Q,P)=(-Q,+P),\qquad j^2=I,}
\]

such that the physical readouts are exchanged exactly,

\[
\boxed{a\circ j=b,\qquad b\circ j=a.}
\]

Status: assumptions of the current exact-deck homogeneous class.

Assume also:

1. one pure gravitational scalar block with no direct matter dependence;
2. two independent canonical KG sectors;
3. each KG sector is minimally coupled to its own physical metric/readout;
4. the minus normal descriptor on the normalized slice differs by a nonzero **geometric, matter-independent** factor `lambda(Q,P)` common to the entire minus KG Hamiltonian;
5. no direct plus-minus matter density;
6. the normalized FP gauge coordinate and its horizontal derivatives vanish on the slice, so the witness below is a physical horizontal bracket rather than a vertical FP artifact;
7. the completion is required to reproduce the published Janus matter-era dust branch with one fixed conserved `E<0` on a nontrivial open interval of the chronological marker.

Status: theorem assumptions.

---

## 2. Imported theorem A: generic KG closure forces rank at most one

For canonical KG on an FLRW spatial metric, the metric powers multiplying kinetic, gradient and potential terms are

\[
\boxed{a^{-3},\qquad a,\qquad a^3.}
\]

Status: `KNOWN_THEOREM`.

The previous cross-sheet witness used two independent matter polarizations.

Gradient-gradient gives the necessary condition

\[
\boxed{\{a,\lambda b\}=0.}
\]

Status: previous `PROVED_HERE`.

Gradient-kinetic gives

\[
\boxed{\{a,\lambda b^{-3}\}=0.}
\]

Status: previous `PROVED_HERE`.

Expanding the two conditions,

\[
b\{a,\lambda\}+\lambda\{a,b\}=0,
\]

\[
b\{a,\lambda\}-3\lambda\{a,b\}=0.
\]

Since `lambda != 0`, subtraction yields

\[
\boxed{\{a,b\}=0.}
\]

Status: previous `PROVED_HERE`.

In a two-dimensional canonical phase space,

\[
\boxed{\{a,b\}=\det\frac{\partial(a,b)}{\partial(Q,P)}.}
\]

Therefore

\[
\boxed{\operatorname{rank}D(a,b)\le1.}
\]

Status: previous `PROVED_HERE`.

---

## 3. Rank one implies a local functional relation

Consider a regular point on the target cosmological branch where

\[
da\ne0
\]

and both scale factors vary.

Because the map `(Q,P) -> (a,b)` has rank one, the constant-rank theorem implies that locally there exists a smooth function `F` such that

\[
\boxed{b=F(a).}
\]

Status: `KNOWN_THEOREM` / constant-rank theorem applied to the current rank-one map; the displayed conclusion is `PROVED_HERE` under `da != 0`.

The published dust expanding branch has nonzero `v_+` and `v_-` on its regular domain, so this is the relevant nondegenerate case.

Status: previous `PROVED_HERE` for the source-audited dust first integrals.

---

## 4. Exact deck forces the rank-one relation to be involutive

Use

\[
a\circ j=b,
\qquad
b\circ j=a,
\]

and the local relation

\[
b=F(a).
\]

Applying the deck to the latter gives

\[
b\circ j=F(a\circ j).
\]

Therefore

\[
a=F(b)=F(F(a)).
\]

Hence

\[
\boxed{F\circ F=I}
\]

on the corresponding open scale-factor interval.

Status: `PROVED_HERE`.

Thus the generic-KG closure theorem plus the exact-deck requirement automatically reduce the homogeneous dynamics to the involutive rank-one class already tested in the fixed-`E` dust note.

Status: `PROVED_HERE`.

---

## 5. Dynamical preservation forces conjugacy of the dust vector fields

The published/source-audited matter-era branch with `E<0` has first integrals of the form

\[
\boxed{
\dot a=v_+(a)=C_+\sqrt{1-\frac{A}{a}},
\qquad a>A,
}
\]

\[
\boxed{
\dot b=v_-(b)=C_-\sqrt{1+\frac{B}{b}},
\qquad b>0,
}
\]

with

\[
A,B,C_+,C_->0.
\]

Status: previous `PROVED_HERE` from the `SOURCE_JANUS` acceleration equations.

If the relation

\[
b(t)=F(a(t))
\]

is dynamically preserved on a nontrivial open time interval, differentiation gives

\[
\boxed{F'(a)v_+(a)=\sigma v_-(F(a)),}
\]

where `sigma=+/-1` allows the orientation/antichronous convention.

Status: `PROVED_HERE`.

Squaring removes `sigma`:

\[
\boxed{F'(a)^2v_+^2(a)=v_-^2(F(a)).}
\]

Status: `PROVED_HERE`.

Thus any exact-deck rank-one realization of the published dust branch is precisely a positive smooth involutive dynamical conjugacy of the type excluded by the previous theorem.

---

## 6. Imported theorem B: no positive dust involution exists

The previous fixed-`E` calculation defined

\[
R^2(x)=\frac{v_+^2(x)}{v_-^2(x)}
=s\frac{x-A}{x+B},
\qquad
s=\frac{C_+^2}{C_-^2}>0.
\]

Status: previous `PROVED_HERE`.

Involutivity plus dynamical conjugacy forces

\[
\boxed{R^2(F(x))=\frac1{R^2(x)}.}
\]

The unique Möbius candidate was found explicitly.  Substituting it into the absolute velocity-conjugacy equation produces a quartic polynomial identity whose leading and constant coefficients imply

\[
\boxed{s=1,\qquad A=B.}
\]

Status: previous `PROVED_HERE`.

The candidate then collapses to

\[
\boxed{F(x)=-x.}
\]

Status: previous `PROVED_HERE`.

Since physical scale factors satisfy `x>0`, this does not map the physical interval to itself.

Therefore

\[
\boxed{
\texttt{REFUTED: a real smooth positive involution dynamically exchanges the two fixed-}E<0\texttt{ Janus dust flows on an open interval.}
}
\]

Status: previous `REFUTED`.

---

## 7. Combined contradiction

Assume all hypotheses in Section 1.

Generic two-KG scalar closure gives

\[
\{a,b\}=0.
\]

Hence locally

\[
b=F(a).
\]

Exact readout exchange under the anti-symplectic deck gives

\[
F^2=I.
\]

Reproducing the published dust branch on a nontrivial open interval gives

\[
F'v_+=\sigma v_-\circ F.
\]

But the fixed-`E` dust theorem proves that no positive smooth `F` satisfies these conditions.

Contradiction.

Therefore

\[
\boxed{
\texttt{REFUTED: the strict one-pair exact-deck two-generic-KG one-parent class reproduces the published finite-amplitude Janus dust branch on a nontrivial open interval.}
}
\]

Status: `REFUTED` / `PROVED_HERE` under the explicit assumptions above.

This is the strongest homogeneous no-go obtained so far for the current strict architecture.

---

## 8. Why this closes both previous homogeneous escapes

### Configuration-only escape

Already rank one, hence already inside `b=F(a)`.  The exact-deck dust theorem kills it.

Status: previous/current `REFUTED`.

### One-pair phase-space rank-two escape

It attempted to avoid `b=F(a)` through

\[
\{a,b\}\ne0.
\]

Generic two-KG closure kills precisely that determinant.

Status: previous/current `REFUTED`.

Thus there is no remaining homogeneous escape **within the simultaneous assumptions**:

\[
\boxed{
\begin{array}{c}
\text{one reduced homogeneous gravitational pair}\\
+\ \text{exact same-readout anti-symplectic deck}\\
+\ \text{two generic independent minimally coupled KG sectors}\\
+\ \text{geometric matter-independent descriptor}\\
+\ \text{no direct cross-matter term}\\
+\ \text{published finite-amplitude dust branch}
\end{array}
}
\]

Status: `PROVED_HERE` as the combined no-go class.

---

## 9. What the theorem does NOT refute

The result does not refute:

1. the published Janus cosmological equations themselves (`SOURCE_JANUS`);
2. the already-proved weak-field/reference-leaf configuration-only local construction around the common point;
3. the linear source sign `T_+-T_-`;
4. a completion that reproduces only the linear/perturbative Janus limit but not the full finite-amplitude published dust family;
5. a completion that weakens the **exact finite-amplitude same-readout deck** while retaining its odd tangent at the common point;
6. a completion with matter-dependent descriptors/readouts;
7. a completion with direct cross-matter terms;
8. a theory restricted to a special fluid class rather than generic canonical matter;
9. a theory with extra auxiliary gravitational phase-space variables removed by explicit second-class constraints so that no extra propagating spin-2 survives.

Statuses: outside theorem scope / `OPEN` unless already classified elsewhere.

---

## 10. Minimal assumption to relax

The theorem tells us that at least one of the following must be changed if full finite-amplitude Janus dust matching is retained:

### Option A -- weaken exact finite-amplitude deck

Keep one physical gravitational pair and generic own-sheet matter, but require only the **linear odd tangent**

\[
Dg_-|_{phys}=-Dg_+|_{phys}
\]

near the common point, not a global involutive same-readout relation at finite amplitude.

Status: `CONJECTURE` as the minimal modification.

This is structurally the cheapest escape because all successful local weak-field results already require only the tangent grading, while the failed homogeneous involution is a stronger nonlinear assumption.

### Option B -- introduce constrained auxiliary gravitational variables

Use two gravitational configuration/readout directions before reduction but impose anti-symplectic second-class conjugation constraints that remove exactly the extra canonical copy.

Status: finite-dimensional constraint-count mechanism previously `PROVED_HERE`; full field-theory realization `OPEN`.

This is more expensive but preserves an exact nonlinear two-readout relation without leaving two physical gravitons.

### Option C -- abandon generic independent own-sheet matter

Restrict matter to a special fluid equation of state or introduce matter-dependent/cross-matter structure.

Status: `OPEN`, strategically disfavored because it weakens the field-theory/QFT target.

---

## 11. Recommended next branch

The mathematically cheapest branch to test is Option A.

Construct a finite-amplitude homogeneous one-pair readout pair

\[
\boxed{a=a(Q,P),\qquad b=b(Q,P)}
\]

subject to:

1. generic-KG closure condition
   \[
   \{a,b\}=0,
   \]
   so rank one locally;
2. the **linear** common-point Janus tangent
   \[
   Db|_*=-Da|_*\quad\text{on the physical odd direction};
   \]
3. no requirement that `b=F(a)` be involutive globally;
4. allow a global conserved label/synchronization condition if needed;
5. ask whether one selected published dust trajectory can be reproduced.

Status: `OPEN`.

At fixed `E`, a non-involutive orbit embedding `F_E` is already known to exist locally from the time-of-flight equation.  The new question is whether that `F_E` can have the required **local Janus odd tangent** at one common/reference point while remaining compatible with the strict source/closure structure.

Status: `OPEN`.

If even this weakened-deck branch fails, then the case for constrained auxiliary gravitational variables becomes substantially stronger.

---

## Claim-status summary

- `PROVED_HERE`: generic two-KG scalar closure in the strict one-pair class forces `{a,b}=0`.
- `KNOWN_THEOREM` / `PROVED_HERE`: at a regular rank-one point this implies a local relation `b=F(a)`.
- `PROVED_HERE`: exact readout exchange under the involutive anti-symplectic deck forces `F o F=I`.
- `PROVED_HERE`: dynamical preservation along the published dust branch forces `F' v_+ = sigma v_- o F`.
- `REFUTED`: the source-audited fixed-`E<0` dust vector fields admit such a positive smooth involutive conjugacy.
- `REFUTED`: therefore the strict one-pair exact-deck two-generic-KG one-parent completion reproduces the published finite-amplitude Janus dust branch on a nontrivial open interval.
- `PROVED_HERE`: this closes both the configuration-only and rank-two one-pair homogeneous escapes inside the same strict class.
- `CONJECTURE`: the minimal surviving modification is to keep only the linear odd Janus tangent and abandon exact finite-amplitude involutivity of the readouts.
- `OPEN`: weakened-deck rank-one selected-orbit completion; constrained auxiliary-variable realization; matter-restricted/cross-matter alternatives.
