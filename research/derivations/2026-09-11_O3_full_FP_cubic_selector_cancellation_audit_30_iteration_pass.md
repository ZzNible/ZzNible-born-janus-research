# `O_3` full-FP cubic-selector cancellation audit — 30-iteration pass

**Date:** 2026-09-11

## Executive result

This pass audits the recent claim that the new cubic physical readout jet `f_3` is selected at `O_3` by the source-visible lapse commutator

\[
N[L_{Q_1,Q_2},M]\,\mathbb G P_3
-M[L_{Q_1,Q_2},N]\,\mathbb G P_3.
\]

That formula is algebraically correct for the **frozen physical-slice extension** in which the cubic configuration functional is differentiated directly along a parent normal gauge velocity.  It is **not** the full reference-leaf/full-FP result.

The project had already corrected the identical structural mistake at first momentum order: for an exact reference-leaf equivariant extension,

\[
D\mathscr E=DF_S\,H+KQ,
\qquad
HR_0[u]=0,
\qquad
QR_0[u]=u,
\]

so on every pure parent gauge tangent

\[
\boxed{D\mathscr E[R_0[u]]=K[u].}
\]

The nonlocal physical-slice Jacobian does not act directly on a vertical normal tangent.  Its frozen contribution is replaced by the target gauge variation plus the full descriptor/FP companions.

At cubic order the same theorem applies to the **linear part in the newly appearing slice jet `f_3`**.  Equivalently, introduce a separate bookkeeping parameter `theta` multiplying only `f_3`.  The `theta`-linear contribution to `C_3` is mathematically the same first variation problem as the already-proved arbitrary first-order readout cocycle, with its independently induced descriptor variation.  Hence

\[
\boxed{\delta_0 C_{3,new}[f_3]=0}
\]

modulo the parent Diff/Gauss representative, in the exact regular reference-leaf/full-FP class.

For the normal-normal structure function this cancellation can be seen without abstraction.  On the normalized slice the exact same-source-vector descriptor has

\[
\mathcal D^{ij}=\lambda^2 q_-^{ij}-q_+^{ij},
\qquad
s^i[N]=N\mathcal D^{ij}\partial_jT.
\]

Using `T=0`, `partial T=0`, `X_NT=N`,

\[
X_Ns^i[M]-X_Ms^i[N]
=-\mathcal D^{ij}w_j,
\qquad
w_j=N\partial_jM-M\partial_jN.
\]

The intrinsic minus normal-normal bracket contributes `lambda^2 q_-^{ij}w_j`. Therefore exactly

\[
\boxed{
\lambda^2 q_-^{-1}w
+\bigl(X_Ns[M]-X_Ms[N]\bigr)
=q_+^{-1}w.
}
\]

Every Taylor coefficient of the new metric jet, including the coefficient linear in `f_3`, cancels from this combination.

The metric-source version of the same statement follows from differentiated equivariance/Noether: the isolated `Q^2P` metric commutator is one term in the derivative of a vertical Ward identity and is canceled by the target-gauge/source/descriptor companion.

Therefore the previous interpretation

\[
\boxed{\text{“the }Q^2P\text{ lapse commutator is the physical }O_3\text{ selector of }f_3\text{”}}
\]

is **REFUTED in the exact reference-leaf/full-FP class**.  It remains a correct diagnostic for a deliberately frozen/trivial off-slice extension and, usefully, measures the vertical completion that the full-FP lift must supply.

This does **not** prove a complete `O_3` PASS.  It sharpens the problem in the opposite direction.  Splitting

\[
C_3=C_{3,new}[f_3]+C_{3,forced}[f_1,f_2;\phi_1,\phi_2;\text{deformed FP data}],
\]

the Maurer-Cartan equation becomes

\[
\boxed{
\delta_0 C_{3,forced}
=-[C_1,C_2]_{def},
}
\]

because the new physical slice jet is a homogeneous reference cocycle.  Thus `f_3` cannot be tuned to repair a genuine lower-jet `O_3` obstruction.  The true next calculation is the **forced lower-jet/deformed-FP projectability residual**, not a reconstruction of `B_3` from the frozen commutator.

---

## Iteration 1 — Re-state the previous isolated metric result

The corrected cubic-readout note considered a cubic physical slice functional

\[
F_3[Q]=\frac16B_3(Q,Q,Q)
\]

and used the flat ADM normal velocity

\[
\delta_NQ\sim N\mathbb GP.
\]

This gives

\[
\delta_NF_3
\sim\frac12B_3(Q,Q,N\mathbb GP).
\]

Antisymmetrizing two lapses produces the stored commutator formula.

**Status:** `PROVED_HERE` for the frozen physical-slice calculation.

---

## Iteration 2 — Identify its hidden extension assumption

The calculation in Iteration 1 differentiates `F_3(Q)` as if it were the complete off-slice readout functional on the unreduced phase space.

But the current architecture defines `F_S` only on the gauge-fixed physical slice and extends it equivariantly using the full FP splitting.

Therefore the computation silently uses a frozen/trivial off-slice extension.

**Status:** `PROVED_HERE` by comparison with the stored full-FP construction.

---

## Iteration 3 — Recall the exact first differential of the equivariant extension

On the normalized reference slice,

\[
Q=M^{-1}D\chi,
\qquad
H=I-R_0Q,
\]

with

\[
QR_0=I,
\qquad
HR_0=0.
\]

The exact reference-leaf extension has first differential

\[
\boxed{D\mathscr E=DF_S H+KQ.}
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 4 — Pure normal gauge tangent

For `R_0[N]`,

\[
HR_0[N]=0,
\qquad
QR_0[N]=N.
\]

Hence

\[
\boxed{D\mathscr E[R_0[N]]=K[N].}
\]

The spatially pseudodifferential `DF_S` is absent from the pure vertical derivative.

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 5 — Direct analogy with the old frozen `[J,N]V` correction

The project previously found a nonzero frozen lapse commutator `[J,N]V` and then proved that full-FP vertical return replaces `J[NV]` by the target gauge variation `K[N]`.

The cubic expression `B_3(Q,Q,N\mathbb GP)` has exactly the same structural origin: it is a physical-slice derivative evaluated on a reference normal gauge velocity before horizontal projection.

**Status:** `PROVED_HERE` as structural identification.

This does not yet establish coefficient cancellation; the remaining iterations do.

---

## Iteration 6 — Separate a new-jet bookkeeping parameter

Write the physical readout family as

\[
F_{S,\epsilon}
=F_{S,<3}
+\epsilon^3 f_3+O(\epsilon^4).
\]

To isolate only the linear dependence on `f_3`, introduce an auxiliary parameter `theta`:

\[
F_{S,\theta}=F_{S,0}+\theta f_3+O(\theta^2).
\]

At coefficient order `epsilon^3`, every occurrence of the **new** jet `f_3` is linear, so its reference-gauge consistency is identical to the `theta`-linear first-variation problem.

**Status:** `PROVED_HERE` by perturbative coefficient bookkeeping.

---

## Iteration 7 — The first-order cocycle theorem was not special to the reflection value

The stored first-parent-deformation proof uses a general metric perturbation `f_1` and the descriptor coefficient induced from

\[
\mathcal D_1
=2\ell_1 q^{-1}-q^{-1}f_1q^{-1}.
\]

The normal-normal cancellation is algebraic in `f_1,ell_1`; it does not require the special hard-TT value except for later simplifications.

Therefore the same proof applies to an arbitrary infinitesimal physical slice variation `delta F_S=f_3` with its induced infinitesimal descriptor variation.

**Status:** `PROVED_HERE` by inspection/reuse of the already-proved generic first-order theorem.

---

## Iteration 8 — New cubic jet gives a homogeneous reference cocycle

Let `C_{3,new}` denote all terms in `C_3` linear in the new slice jet and in the corresponding linear descriptor/FP variation.

By Iterations 6–7,

\[
\boxed{\delta_0C_{3,new}=0}
\]

modulo the parent spatial/Gauss structure-function representative.

**Status:** `PROVED_HERE` in the regular reference-leaf/full-FP class.

This is the central local result.

---

## Iteration 9 — Exact same-vector normal descriptor

For the exact own-sheet decomposition of the same source evolution vector, write

\[
\mathcal D^{ij}=\lambda^2q_-^{ij}-q_+^{ij}.
\]

The normalized FP normal coordinate satisfies

\[
T|_S=0,
\qquad
\partial_iT|_S=0,
\qquad
X_NT|_S=N.
\]

The shift component of the sheet descriptor is

\[
\boxed{s^i[N]=N\mathcal D^{ij}\partial_jT.}
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 10 — Differentiate the shift along a normal gauge vector

On `S`,

\[
X_Ns^i[M]
=X_N\left(M\mathcal D^{ij}\partial_jT\right).
\]

Terms containing `X_N\mathcal D` multiply `partial T` and vanish on the normalized slice. Thus

\[
X_Ns^i[M]|_S
=M\mathcal D^{ij}\partial_jN.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 11 — Antisymmetrize

With

\[
w_j=N\partial_jM-M\partial_jN,
\]

one obtains

\[
\boxed{
X_Ns^i[M]-X_Ms^i[N]
=-\mathcal D^{ij}w_j.
}
\]

**Status:** `PROVED_HERE`.

No perturbative expansion has been used.

---

## Iteration 12 — Exact cancellation of the metric-dependent structure function

The intrinsic own-sheet scalar-scalar bracket contributes

\[
\lambda^2q_-^{ij}w_j.
\]

Adding the descriptor reaction gives

\[
\lambda^2q_-^{ij}w_j
-\left(\lambda^2q_-^{ij}-q_+^{ij}\right)w_j
=q_+^{ij}w_j.
\]

Therefore

\[
\boxed{
\lambda^2q_-^{-1}w
+X_Ns[M]-X_Ms[N]
=q_+^{-1}w.
}
\]

**Status:** `PROVED_HERE` exactly on the normalized regular slice.

---

## Iteration 13 — All Taylor coefficients cancel in this combination

Because the identity in Iteration 12 is exact for the smooth variables `q_-,lambda`, differentiating it any number of times with respect to any readout-deformation parameter gives zero variation of the left-minus-right defect.

In particular, the coefficient linear in the new cubic spatial metric jet `f_3` cancels exactly against the corresponding third descriptor coefficient.

**Status:** `PROVED_HERE`.

---

## Iteration 14 — Explicit linear `f_3` inverse-metric contribution

At the common reference point, the part of the third inverse-metric Taylor coefficient linear in a newly appearing `f_3` is

\[
\delta_{f_3}q_-^{-1}
=-q^{-1}f_3q^{-1}
\]

in the no-hidden-factorial coefficient convention.

The exact descriptor mismatch contains the same term inside `delta mathcal D` with the same magnitude and opposite contribution to the parent structure-function defect.

**Status:** `PROVED_HERE` by matrix differentiation and Iteration 12.

---

## Iteration 15 — Lapse-scale new-jet terms cancel too

A possible new `ell_3` contribution appears in `lambda^2q_-^{-1}` as

\[
2\ell_3q^{-1}
\]

plus lower-jet products.

The descriptor correction contains the same variation through `mathcal D`; its normalized `T X_N ell_3` lapse-return term supplies the corresponding state-dependent lapse-basis compensation exactly as at first order.

**Status:** `PROVED_HERE` for the linear new-jet/lapse-scale part by differentiation of the exact descriptor identity; lower-jet forced products are treated separately below.

---

## Iteration 16 — The `Q^2P` frozen term is therefore not a surviving structure-function selector

The `Q^2P` metric term generated by direct differentiation of `F_3` is not present by itself in the exact same-vector descriptor representation.

The full new-jet normal-normal coefficient has zero parent structure-function defect.

**Status:** `PROVED_HERE`.

---

## Iteration 17 — Source-stress form of the same cancellation

For a generally covariant matter action pulled back by the exact reference-leaf extension,

\[
\widehat S_m=S_{m,S}\circ\pi_0.
\]

Hence it is independent of the reference gauge coordinate.

Differentiating the vertical Ward identity along a physical variation `h` gives

\[
D^2\widehat S_m[h,R_0(N)]
=-D\widehat S_m[DR_0[h]N].
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 18 — Differentiate the Ward identity again in a second physical direction

Let `h_1,h_2` be horizontal physical variations. Differentiating the identity of Iteration 17 along `h_2` gives a sum containing

\[
D^3\widehat S_m[h_1,h_2,R_0(N)]
\]

plus the derivatives of the gauge anchor and of the source covector/target gauge action.

Their sum is zero because it is the second derivative of the exact identity `R_0(N) Shat_m=0`.

**Status:** `PROVED_HERE` by differentiation of an exact identity.

---

## Iteration 19 — Locate the old cubic metric commutator inside that identity

The isolated term

\[
B_3(Q_1,Q_2,N\mathbb GP_3)
\]

is precisely of the type obtained by retaining only the physical-slice metric derivative inside the first term of Iteration 18 while dropping the anchor/source/descriptor derivatives required by equivariance.

Therefore it is not separately gauge invariant and cannot be used as the full horizontal source obstruction.

**Status:** `PROVED_HERE` in the strict reference-leaf interpretation.

---

## Iteration 20 — Full source-visible new-jet contribution is Ward-trivial

When all differentiated target-gauge/source/descriptor companions are restored, the linear `f_3` contribution to a pure reference normal gauge variation is Noether-trivial modulo the standard spatial constraint/boundary terms.

Thus

\[
\boxed{\mathcal A_{3,total}[f_3]=0}
\]

for the new-jet contribution in the source-visible reference normal-normal block.

**Status:** `PROVED_HERE` under the exact equivariant extension assumptions.

---

## Iteration 21 — Scope correction to the Fourier potential theorem

The mathematics of the frozen operator

\[
R_b(n,m;k)=b(k+m)-b(k+n)
\]

remains correct.

What changes is its physical role: it classifies the lapse commutator of a **frozen physical-slice operator**, not the full-FP `O_3` obstruction of the current completion class.

**Status:** `PROVED_HERE` scope correction.

---

## Iteration 22 — Scope correction to triangle/base-shift/Hodge tests

The same-base triangle, base-shift and `S^2` Hodge tests remain valid necessary/sufficient diagnostics for membership in that frozen one-slot image.

They are **not** presently the P0 physical `O_3` selector once the exact full-FP companion is included.

**Status:** `REFUTED` for their previous interpretation as the immediate physical P0-A test; underlying mathematics remains `PROVED_HERE`.

---

## Iteration 23 — Do not infer that `O_3` now closes

The Maurer-Cartan source is

\[
S_3=-[C_1,C_2]_{def}.
\]

The result `delta_0 C_{3,new}=0` only says that the **new free physical slice jet** cannot alter this source.

It does not prove that the forced third coefficient already satisfies

\[
\delta_0C_{3,forced}=S_3.
\]

**Status:** `PROVED_HERE` scope control.

---

## Iteration 24 — Split `C_3` correctly

Write

\[
\boxed{
C_3
=C_{3,new}[f_3,\ell_3]
+C_{3,forced}[f_1,f_2,\ell_1,\ell_2;Q_1,Q_2;\text{lower FP/anchor jets}].
}
\]

Here `C_{3,new}` contains only terms linear in genuinely new physical-slice coefficients; `C_{3,forced}` contains the third Taylor products generated by already-fixed lower data and by the deformation of the FP/gauge anchor.

**Status:** `PROVED_HERE` as perturbative decomposition.

---

## Iteration 25 — Correct `O_3` equation after the audit

Using Iteration 8,

\[
\delta_0C_{3,new}=0.
\]

Therefore

\[
\boxed{
\delta_0C_{3,forced}
=-[C_1,C_2]_{def}.
}
\]

**Status:** `PROVED_HERE` in the reference deformation bookkeeping.

This is the new local P0 equation.

---

## Iteration 26 — Important consequence: `f_3` cannot rescue a lower-jet obstruction

If the forced lower-jet residual has a nonzero relative-geometric cohomology class,

\[
[S_3-\delta_0C_{3,forced}]_{geom}\neq0,
\]

changing `f_3` cannot remove it because the new-jet variation is homogeneous.

**Status:** `PROVED_HERE`.

This makes any future genuine `O_3` no-go sharper, not weaker.

---

## Iteration 27 — The physical cubic readout remains a predictivity modulus

Because HDA does not select `f_3` through the audited new-jet block, the physical cubic slice readout remains to be fixed by independent geometry/anchoring/scattering data if local consistency passes.

This is consistent with the already-proved dynamic-soldering non-predictivity theorem and the anchored Weyl selector program.

**Status:** `PROVED_HERE` as consequence within the current architecture.

---

## Iteration 28 — Identify the genuinely missing coefficient family

The unknown is no longer `B_3` itself. It is the coefficient-complete forced third prolongation arising from:

- known `f_1,f_2`;
- known `phi_1,phi_2`;
- the lower-product part of `phi_3`;
- first and second variations of the FP matrix/inverse;
- first and second variations of the parent gauge anchor generated by `C_1,C_2`;
- the already-fixed embedding/compatibility transport.

**Status:** `PROVED_HERE` as exhaustive bookkeeping target inside the declared class.

---

## Iteration 29 — Minimal next falsifier

Compute the deformed FP data

\[
M_\epsilon=D\chi\,R_\epsilon
=M_0+\epsilon M_1+\epsilon^2M_2+\cdots,
\]

\[
Q_\epsilon=M_\epsilon^{-1}D\chi,
\qquad
H_\epsilon=I-R_\epsilon Q_\epsilon,
\]

with `R_1=X_{C_1}`, `R_2=X_{C_2}` already fixed by the O1/O2 construction.

Then calculate the forced `O_3` projectability defect. A compact-support horizontal remainder outside Diff/Gauss/vertical ideal is the genuine current no-go witness.

**Status:** `PROVED_HERE` as corrected computational protocol.

---

## Iteration 30 — Net result

The cubic problem has changed character:

\[
\boxed{
\text{old: solve HDA for }f_3
}
\]

is replaced by

\[
\boxed{
\text{new: test lower-jet/deformed-FP projectability; }f_3\text{ is homogeneous at this order.}
}
\]

The frozen `Q^2P` commutator remains a useful unit test: the exact full-FP implementation must generate its negative companion in the vertical/descriptor sector. It is no longer the physical selector itself.

**Status:** `PROVED_HERE` within the exact reference-leaf/full-FP class.

---

## Status ledger

### `PROVED_HERE`

1. The isolated cubic `Q^2P` lapse commutator is the frozen physical-slice contribution.
2. Exact full-FP extension annihilates the physical slice Jacobian on pure reference gauge tangents and replaces it by target gauge transport.
3. The exact identity `lambda^2 q_-^-1 w + X_N s[M]-X_M s[N]=q_+^-1 w` cancels every new readout Taylor coefficient in the normal-normal structure function.
4. The contribution linear in a genuinely new `f_3` plus its induced descriptor/full-FP companion is a homogeneous reference cocycle: `delta_0 C_{3,new}=0`.
5. The source-stress version follows from the twice-differentiated vertical Ward identity.
6. The true `O_3` equation is `delta_0 C_{3,forced}=-[C_1,C_2]_def`; a new `f_3` cannot repair a nonzero lower-jet relative obstruction.

### `REFUTED`

1. The frozen `Q^2P` lapse commutator is by itself the physical full-FP `O_3` selector of the cubic slice readout.
2. Triangle/base-shift/Hodge reconstruction of that frozen metric operator is the immediate physical P0-A test in the exact reference-leaf class.
3. HDA at `O_3` has already been shown to determine the non-ultralocal part of `B_3` in the current full-FP architecture.

### `OPEN`

1. The coefficient-complete lower-jet/deformed-FP `O_3` projectability residual.
2. Whether `C_{3,forced}` built solely from allowed geometric lower data satisfies the MC equation.
3. Whether the exact 4D multiplier/Legendre representative realizes the same cancellation.
4. Physical selection of `f_3` after consistency, via anchored geometry/Weyl/Møller data.
