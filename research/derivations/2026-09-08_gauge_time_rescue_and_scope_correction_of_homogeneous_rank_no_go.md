# Gauge-time rescue and scope correction of the homogeneous rank no-go

**Date:** 2026-09-08

## Purpose

The preceding homogeneous passes progressively built a strong-looking chain:

1. generic two-KG scalar closure in the strict additive one-pair class forces the two **horizontal reduced** homogeneous readouts to Poisson-commute, hence to have rank at most one;
2. rank one was then identified locally with a time-independent relation `b=F(a)`;
3. exact deck was taken to imply `F^2=I`;
4. the published Janus dust histories were shown not to be dynamically conjugate by such a positive involution.

The crucial issue is step 2 as applied to the **published FLRW time histories**.  It suppresses the parent gauge-time coordinate.

In a generally covariant one-parent theory the reduced physical deck acts on the horizontal variables, while the published FLRW scale factors are functions along a chosen common chronological/gauge marker.  The reference-leaf construction already distinguishes exactly these directions:

\[
\boxed{\text{gauge time }T\text{ even under the deck},\qquad Q\text{ physical and odd}.}
\]

Once this distinction is kept, rank-one horizontal readouts do **not** imply a time-independent algebraic relation between the two FLRW histories.  In fact, any two smooth positive target histories can be embedded kinematically into a single gauge-time-dependent exact-deck family with only one deck-odd physical coordinate.

Therefore the previous combined homogeneous one-pair no-go is **downgraded to a conditional theorem** requiring the extra assumption that the reduced slice relation descends to a time-independent algebraic relation between the common-marker FLRW scale factors.

The cross-sheet KG determinant theorem itself remains a valid conditional statement about horizontal reduced readouts under its declared assumptions.  What is refuted here is the inference that rank two of the horizontal `(a,b)` map is necessary to reproduce two finite-amplitude cosmological histories.

---

## 1. Source-versus-completion distinction

The published Janus FLRW construction introduces a **common chronological marker** `x^0` and two scale factors `a(x^0)` and `b(x^0)` associated with two FLRW metrics.

Status: `SOURCE_JANUS`.

The 2021/2022 dust solutions describe two distinct scale-factor histories; the later presentation states that both scale factors tend asymptotically to linear functions of the common chronological marker.

Status: `SOURCE_JANUS`.

These are coordinate/gauge-time histories of metric components.  They are not, by themselves, coordinates on the reduced gravitational phase space.

Status: `PROVED_HERE` as a canonical distinction.

The Born--Janus reference-leaf construction instead starts from a gauge slice and reduced physical coordinates, then extends the readouts along parent gauge leaves.

Status: previous `PROVED_HERE`.

---

## 2. Correct local canonical chart

Use a local Abelianized reference chart

\[
\boxed{(T,\Pi;Q,P)}
\]

with symplectic form

\[
\boxed{\Omega=d\Pi\wedge dT+dP\wedge dQ.}
\]

Status: standard local constraint chart / previous construction.

The reduced anti-symplectic lift is

\[
\boxed{\mathcal J_0(T,\Pi;Q,P)=(T,-\Pi;-Q,+P).}
\]

Status: previous `PROVED_HERE`.

Thus the gauge coordinate `T` is even while the physical configuration `Q` is odd.

Status: `PROVED_HERE`.

On the normalized slice

\[
\boxed{S:\ T=0,}
\]

the physical readouts are boundary data.  Their full off-slice values are fixed by reference-leaf gauge transport,

\[
\boxed{
\mathfrak s_0(F_S)(G_0(T)\cdot s)
=G_0(T)\cdot F_S(s).
}
\]

Status: previous `PROVED_HERE`.

Consequently the same reduced physical state carries a one-parameter gauge family of metric components.

---

## 3. Why horizontal rank one does not imply `b(x^0)=F(a(x^0))`

Suppose the scalar-closure theorem gives, on each normalized physical slice,

\[
\boxed{\{a_S,b_S\}_{red}=0.}
\]

In one physical canonical pair this implies locally that the two **slice boundary values** are functionally dependent.

Status: `KNOWN_THEOREM` / constant-rank theorem.

But after gauge transport the physical metric components are functions

\[
\boxed{a=a(T,Q,P),\qquad b=b(T,Q,P).}
\]

Status: `PROVED_HERE`.

Even if for each fixed `T` and on a rank-one horizontal sector one may write

\[
\boxed{b=F_T(a),}
\]

the function `F_T` need not be independent of `T`.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\{a_S,b_S\}_{red}=0
\not\Rightarrow
\exists F\text{ independent of }T\text{ such that }b(T)=F(a(T)).
}
\]

Status: `PROVED_HERE`.

The fixed-`E` involutive-flow no-go derived earlier applies only if this additional `T`-independence/common-marker descent assumption is imposed.

Status: scope correction.

---

## 4. Exact-deck gauge-time ansatz

The correct scalar analogue of the reference-leaf deck is

\[
\boxed{
a_+(T,Q)=C(T,Q)+R(T,Q),}
\]

\[
\boxed{
a_-(T,Q)=C(T,Q)-R(T,Q),}
\]

with

\[
\boxed{C(T,-Q)=C(T,Q),\qquad R(T,-Q)=-R(T,Q).}
\]

Status: construction.

Then exactly

\[
\boxed{a_-(T,Q)=a_+(T,-Q).}
\]

Status: `PROVED_HERE`.

This is an exact deck at each gauge time `T`, while the common chronological evolution is carried by the even coordinate `T`.

No time-independent algebraic involution between the two histories at a fixed nonzero physical state follows.

Status: `PROVED_HERE`.

---

## 5. Kinematic interpolation lemma

Let

\[
\boxed{A_+(T)>0,\qquad A_-(T)>0}
\]

be any two smooth target scale-factor histories on a time interval `I`, and choose one fixed physical branch label

\[
\boxed{q_0\ne0.}
\]

Status: setup.

Define

\[
\boxed{C(T,Q):=\frac{A_+(T)+A_-(T)}2.}
\]

This is even in `Q`.

Status: `PROVED_HERE`.

Choose any smooth desired deck-odd tangent `L(T)` and define the odd cubic interpolation

\[
\boxed{
R(T,Q)
=L(T)Q
+\left[
\frac{A_+(T)-A_-(T)}2-L(T)q_0
\right]\left(\frac{Q}{q_0}\right)^3.
}
\]

Status: construction.

Then

\[
\boxed{R(T,-Q)=-R(T,Q),}
\]

and

\[
\boxed{R(T,q_0)=\frac{A_+(T)-A_-(T)}2.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{a_+(T,q_0)=A_+(T),}
\]

\[
\boxed{a_-(T,q_0)=A_-(T).}
\]

Status: `PROVED_HERE`.

At the deck-fixed physical point,

\[
\boxed{\partial_Qa_-|_{Q=0}=-\partial_Qa_+|_{Q=0}=-L(T).}
\]

Status: `PROVED_HERE`.

Thus any two smooth target histories can be embedded into one gauge-time-dependent exact-deck family while independently prescribing the linear Janus odd tangent.

Status: `PROVED_HERE` as a purely kinematic interpolation theorem.

Positivity holds on the physical branch by construction and on a sufficiently small neighborhood of that branch by continuity.

Status: `PROVED_HERE` locally.

---

## 6. Immediate consequence for the previous rank-two claim

The previous reduced time-of-flight construction used

\[
\boxed{\operatorname{rank}D_{(Q,P)}(a,b)=2}
\]

to reproduce two arbitrary autonomous histories without an explicit gauge coordinate.

Status: previous `PROVED_HERE`.

The interpolation lemma above shows that once the gauge coordinate already present in the generally covariant parent is restored, rank two in the **horizontal physical variables** is not necessary.

Therefore

\[
\boxed{
\texttt{REFUTED: reproducing two finite-amplitude Janus FLRW scale-factor histories necessarily requires rank two of the reduced physical readout }(a,b).
}
\]

Status: `REFUTED`.

This does not invalidate the reduced time-of-flight model; it invalidates its use as evidence that physical momentum dependence is necessary.

Status: scope correction.

---

## 7. Consequence for the cross-sheet KG determinant theorem

The KG determinant theorem established, under its declared strict additive assumptions,

\[
\boxed{\{a_S,b_S\}_{red}=0.}
\]

for the horizontal homogeneous readout.

Status: previous `PROVED_HERE` conditional theorem.

That result is now seen to be **compatible**, rather than incompatible, with two distinct common-marker cosmological histories: the difference can reside in the common gauge-time transport of two distinct deck-related metrics.

Status: `PROVED_HERE`.

Therefore the theorem no longer forces a contradiction with finite-amplitude Janus cosmology by itself.

Status: scope correction.

The explicit rank-two phase-space readout `a=e^{P+Q}, b=e^{P-Q}` remains excluded from that strict two-KG class under the determinant theorem assumptions, but it is no longer needed as the unique escape.

Status: `PROVED_HERE`.

---

## 8. Consequence for the fixed-`E` involutive-flow no-go

The earlier fixed-`E` calculation proved that no positive **time-independent** involution

\[
\boxed{b=F(a),\qquad F^2=I}
\]

conjugates the two source-audited dust vector fields on an open interval.

Status: previous `PROVED_HERE` / `REFUTED` conditional class.

That theorem remains mathematically correct.

However an exact deck on the full parent state implies only

\[
\boxed{a_-(T,Q)=a_+(T,-Q),}
\]

not a `T`-independent `F` between the two histories at one fixed `Q=q_0`.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: the fixed-}E\texttt{ time-independent involution no-go by itself rules out an exact reference-leaf deck in the generally covariant parent.}
}
\]

Status: `REFUTED` as an inference; the original conditional theorem itself is retained.

---

## 9. Why this is not a free solution

The interpolation lemma is intentionally only kinematic.  In the actual project the `T` dependence is **not arbitrary**: it must be generated by one first-class parent scalar constraint and the fixed reference-leaf/descriptor transport.

Status: architecture requirement.

Thus the real dynamical question becomes:

\[
\boxed{
\partial_Tg_\pm
=\mathcal L_{\xi_\pm[T,z]}g_\pm
}
\]

with both `xi_pm` derived from one parent descriptor and with the scalar HDA closed.

Status: `OPEN` in the full finite-amplitude homogeneous problem.

The interpolation theorem proves only that there is no rank/counting obstruction at this stage.

Status: `PROVED_HERE`.

---

## 10. Common-marker velocity does not equal the deck tangent

This distinction is especially important near a deck-fixed point.

The Janus linear source requirement concerns a physical variation

\[
\boxed{\delta_Qg_-=-\delta_Qg_+.}
\]

Status: previous `PROVED_HERE`.

The cosmological time derivatives instead contain the gauge direction,

\[
\boxed{\dot g_\pm=(\partial_Tg_\pm)\dot T+(D_Qg_\pm)\dot Q+(D_Pg_\pm)\dot P.}
\]

Status: `PROVED_HERE`.

On a gauge orbit in an Abelianized chart the reduced variables may be held fixed while `T` changes.

Status: `KNOWN_THEOREM` / definition of reduced variables.

Hence two scale factors can both increase with the common chronological marker even though their **physical deck tangent** with respect to `Q` has opposite sign.

Status: `PROVED_HERE`.

Therefore identifying

\[
F'(a_*)=-1
\]

with

\[
\dot b/\dot a=-1
\]

was an invalid step unless the cosmological trajectory itself is assumed to lie purely in the deck-odd physical direction.

Status: `REFUTED` as a general identification.

---

## 11. Revised status of the combined homogeneous no-go

The file

`2026-09-08_combined_homogeneous_strict_one_pair_no_go.md`

must be read as a **conditional no-go** with an additional hypothesis:

\[
\boxed{
\text{the horizontal rank-one relation descends to one time-independent algebraic relation between the published common-marker scale factors.}
}
\]

Status: scope correction.

Without that hypothesis the contradiction does not follow.

Therefore the broad claim

\[
\boxed{
\texttt{REFUTED: strict one-pair + exact deck + generic two-KG cannot reproduce finite-amplitude Janus cosmology}
}
\]

is itself **refuted as presently proved**.

Status: `REFUTED` as an overclaim, not as a statement about the eventual theory.

The narrower claims survive:

- horizontal rank-two phase-space readout is obstructed in the declared two-KG determinant class;
- time-independent positive involutive conjugacy of the two dust vector fields does not exist;
- neither result, separately or together, eliminates gauge-time-dependent exact-deck transport.

Statuses: previous `PROVED_HERE` / `REFUTED` conditional results.

---

## 12. Revised homogeneous frontier

The minimal surviving finite-amplitude architecture returns to the original reference-leaf philosophy:

\[
\boxed{
\text{one parent gravitational phase space}
+\text{rank-one horizontal physical deck}
+\text{even gauge-time direction}
+\text{two gauge-transported metric histories}.
}
\]

Status: `CONJECTURE` as full completion architecture.

The next genuine test is no longer an algebraic `b=F(a)` test.  It is to derive the **homogeneous scalar gauge-flow equations** produced by the strict parent and ask whether their two metric readouts satisfy the published Janus FLRW equations.

Concretely, with a normalized slice `T=0`, compute

\[
\boxed{
\left.\partial_Ta_+\right|_S,
\qquad
\left.\partial_Ta_-\right|_S
}
\]

and their second `T` derivatives from

\[
C_G+C_+^m+\widehat C_-^m,
\]

using the already-fixed reference-leaf descriptor.

Status: `OPEN`.

This comparison is gauge-consistent because the published equations themselves are written with a common chronological marker.

Status: `PROVED_HERE` as the correct comparator.

---

## Claim-status summary

- `SOURCE_JANUS`: the published cosmology uses a common chronological marker and two scale-factor histories; later presentation states that both asymptote to linear functions of that common marker.
- `PROVED_HERE`: the reduced deck acts on horizontal physical coordinates while common-marker evolution contains the even gauge-time direction.
- `PROVED_HERE`: horizontal rank one implies at most a relation `b=F_T(a)` at fixed gauge time, not a universal time-independent `F`.
- `PROVED_HERE`: any two smooth positive target histories admit a local exact-deck embedding `a_+(T,Q)=C(T,Q)+R(T,Q)`, `a_-(T,Q)=C(T,Q)-R(T,Q)` with `C` even, `R` odd and independently prescribed odd tangent at `Q=0`.
- `REFUTED`: two finite-amplitude FLRW histories necessarily require rank two of the reduced physical `(a,b)` readout.
- `REFUTED`: the fixed-`E` time-independent involution no-go alone eliminates an exact generally covariant reference-leaf deck.
- `REFUTED`: the broad combined homogeneous strict-one-pair no-go was established without an additional time-independent-descent hypothesis.
- `PROVED_HERE`: the earlier determinant and involutive-flow theorems remain valid in their narrower declared classes.
- `OPEN`: whether the single strict parent scalar gauge flow actually produces the published Janus FLRW histories at finite amplitude.
