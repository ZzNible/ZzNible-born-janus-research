# `O_3` cubic readout commutator — 24-iteration correction and sharper falsifier

**Date:** 2026-09-10

## Why this pass was necessary

The preceding 30-iteration reduction correctly isolated the new cubic physical readout jet `f_3`, but its final proposed benchmark used three purely configuration tangents. That is **too blind** at a time-symmetric reference point.

This pass corrects that point and derives the principal form of the actual source-visible cubic operator.

The key result is:

\[
\boxed{
\text{after the intrinsic KG block is removed, a configuration-only cubic readout enters }\delta_0 C_3
\text{ through a }Q^2P\text{ channel, not a pure }Q^3\text{ channel.}
}
\]

Thus a pure time-symmetric `P=0` three-configuration benchmark cannot determine the cubic readout and cannot provide a decisive `O_3` no-go.

Even more sharply, if the cubic readout operator is ultralocal in space, its source-visible scalar-bracket contribution cancels under lapse antisymmetrization. The first useful `O_3` selector is therefore a **commutator with lapse multiplication** of the spatially derivative/pseudodifferential part of the cubic readout.

Schematically, with

\[
L_{Q,Q}:P\mapsto f_3(Q,Q,P),
\]

the new cubic contribution has the form

\[
\boxed{
\mathcal A_3[N,M]
\sim
N\,L_{Q,Q}(M\,\mathbb G P)
-M\,L_{Q,Q}(N\,\mathbb G P),
}
\]

plus the required symmetric permutations and known source/descriptor companions.

Equivalently,

\[
\boxed{
\mathcal A_3[N,M]
\sim
N[L_{Q,Q},M]\mathbb G P
-M[L_{Q,Q},N]\mathbb G P.
}
\]

Therefore the correct next benchmark must contain **two independent configuration tangents and one independent momentum/extrinsic-curvature tangent**, together with source-rich KG polarization.

The previous “three-Q benchmark” recommendation is `REFUTED` as a decisive selector.

---

# Iteration 1 — Re-open only the questionable step

The previous pass established the structural equation

\[
\mathcal A_3[f_3]+\mathcal X_{section}^{(3)}=-\mathcal R_{known}^{(3)}.
\]

The only point needing re-audit is how `f_3(Q,Q,Q)` enters `delta_0 C_3` at a flat/time-symmetric reference point.

No earlier PASS is reopened.

**Status:** `PROVED_HERE` scope control.

---

# Iteration 2 — Reference ADM normal velocity

At a flat time-symmetric point,

\[
q_{ij}=\delta_{ij},\qquad \pi^{ij}=0.
\]

For the standard ADM scalar constraint,

\[
\boxed{
\{q_{ij}(x),C_0[N]\}
=\frac{2N}{\sqrt q}
\left(\pi_{ij}-\frac12q_{ij}\pi\right)(x)
}
\]

up to the fixed sign convention for `pi/K`.

Status: `KNOWN_THEOREM`.

Thus exactly at the reference point,

\[
\{q,C_0[N]\}|_{\pi=0}=0,
\]

but to first perturbative order it is linear in the momentum tangent.

**Status:** `PROVED_HERE` application.

---

# Iteration 3 — Homogeneous cubic configuration functional

Let the new source-visible cubic readout term be represented schematically by

\[
F_3[Q]=\frac16B_3(Q,Q,Q),
\]

where `B_3` is symmetric in its three physical configuration arguments.

Then

\[
DF_3[Q]\cdot\delta Q
=\frac12B_3(Q,Q,\delta Q).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 4 — `delta_0 F_3` is `Q^2P`

Using Iteration 2,

\[
\delta_0F_3[N]
:=\{F_3,C_0[N]\}
\]

has leading perturbative form

\[
\boxed{
\delta_0F_3[N]
\propto
B_3(Q,Q,N\,\mathbb G P),
}
\]

where `mathbb G` denotes the flat DeWitt map from the momentum perturbation to the normal metric velocity.

Therefore

\[
\boxed{
\delta_0F_3=O(Q^2P).
}
\]

**Status:** `PROVED_HERE`.

This is the correct phase-space grading of the new cubic configuration readout under the reference normal differential.

---

# Iteration 5 — Pure `Q^3` data are blind to `f_3`

Take a three-parameter polarization with

\[
P_1=P_2=P_3=0.
\]

Then the `alpha beta gamma` coefficient of `delta_0F_3` vanishes at the time-symmetric reference point because every term requires one momentum insertion.

Hence

\[
\boxed{
\mathcal A_3[f_3](Q_1,Q_2,Q_3)=0
}
\]

for the pure configuration polarization at that reference point.

**Status:** `PROVED_HERE`.

Thus the previous recommendation to use three pure configuration tangents as the decisive selector was incorrect.

---

# Iteration 6 — Precise correction

\[
\boxed{
\texttt{REFUTED: a pure time-symmetric }(Q,Q,Q)\texttt{ polarization is a decisive probe of the cubic readout operator }\mathcal A_3.
}
\]

It may test lower-jet/source/section pieces of `R_known^(3)`, but it cannot determine whether a configuration-only `f_3` can repair them.

**Status:** `REFUTED`.

---

# Iteration 7 — Correct minimal polarization

The minimal source-visible cubic readout test is instead

\[
\boxed{(Q_1,Q_2,P_3)}
\]

plus its full symmetric polarization over which tangent carries the momentum component.

The two `Q` tangents may be chosen nonparallel/nonzero-mode. The `P` tangent should be independent and not pure gauge.

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Matter contraction

For one KG sheet, the cubic readout enters the scalar Hamiltonian through a metric source covector

\[
\tau^{ij}[\phi,\pi_\phi]
:=\frac{\delta H_m}{\delta q_{ij}}
\]

contracted with `F_3`.

After subtracting the exact intrinsic KG HDA Taylor identity, the source-visible new piece can be represented as

\[
C_{3,f}[N]
=\int d^3x\,N\,\tau^{ij}\,F_{3,ij}[Q]
\]

modulo already-known lower-jet terms.

**Status:** `PROVED_HERE` as the isolated source-visible representative.

---

# Iteration 9 — Bracket with parent gravity

The relevant new gravitational bracket is

\[
\{C_0^G[M],C_{3,f}[N]\}-(N\leftrightarrow M).
\]

The variation of `F_3` produces

\[
\frac12B_3(Q,Q,\{Q,C_0^G[M]\}).
\]

Thus, suppressing source-variation terms already assigned to the exact KG/lower-jet blocks,

\[
\boxed{
\mathcal A_3[N,M]
\sim
\int \tau:\left[
N B_3(Q,Q,M\mathbb G P)
-M B_3(Q,Q,N\mathbb G P)
\right].
}
\]

**Status:** `PROVED_HERE` for the principal new `f_3` insertion.

---

# Iteration 10 — Define the linearized cubic operator

For fixed two configuration tangents define

\[
\boxed{
L_{Q,Q}(V):=B_3(Q,Q,V).
}
\]

Then

\[
\boxed{
\mathcal A_3[N,M]
\sim
\int\tau:\left[
N L_{Q,Q}(M\mathbb GP)
-M L_{Q,Q}(N\mathbb GP)
\right].
}
\]

**Status:** `PROVED_HERE`.

The symmetry of `B_3` means that after full polarization the same operator is obtained from the permutations of the two `Q` slots and the normal-velocity slot.

---

# Iteration 11 — Ultralocal cubic readout is invisible

Suppose `L_{Q,Q}` is ultralocal and contains no spatial derivatives/inverse derivatives acting on its last argument. Then

\[
L_{Q,Q}(M\mathbb GP)=M L_{Q,Q}(\mathbb GP).
\]

Therefore

\[
NML_{Q,Q}(\mathbb GP)-MNL_{Q,Q}(\mathbb GP)=0.
\]

Hence

\[
\boxed{\mathcal A_3^{ultralocal}=0.}
\]

**Status:** `PROVED_HERE`.

This is a strong new restriction: HDA cannot select or use an ultralocal `f_3` through this source-visible normal-normal channel at the time-symmetric reference point.

---

# Iteration 12 — The selector is a lapse commutator

For a general spatial differential/pseudodifferential `L_{Q,Q}`,

\[
L(MV)=M L(V)+[L,M]V.
\]

The multiplication pieces cancel in lapse antisymmetrization, leaving

\[
\boxed{
\mathcal A_3[N,M]
\sim
\int\tau:\left[
N[L_{Q,Q},M]\mathbb GP
-M[L_{Q,Q},N]\mathbb GP
\right].
}
\]

**Status:** `PROVED_HERE`.

Therefore the cubic HDA selector probes precisely the **non-ultralocal spatial structure** of the cubic readout.

---

# Iteration 13 — Differential operator order

If `L` is a differential operator of order `m`, then `[L,M]` is a differential operator of order at most `m-1` in the dynamical argument and contains at least one derivative of the lapse `M`.

Status: `KNOWN_THEOREM` / elementary commutator property.

Hence an `O_3` residual with a given spatial differential order constrains the possible order of the cubic readout operator.

**Status:** `PROVED_HERE` application.

---

# Iteration 14 — Pseudodifferential principal symbol

For a classical pseudodifferential operator with principal symbol `ell(x,k)`, the leading symbol of the commutator with multiplication by `M(x)` is

\[
\boxed{
\sigma([L,M])
=\frac1{i}\,\partial_{k_a}\ell\,\partial_aM
+\text{lower symbol order}
}
\]

up to the symbol convention.

Status: `KNOWN_THEOREM`.

Thus the leading cubic HDA correction determines only the `k`-gradient of the relevant cubic symbol, not its `k`-independent part.

**Status:** `PROVED_HERE` consequence.

---

# Iteration 15 — New kernel: spatially ultralocal modulus

Because the lapse commutator annihilates multiplication operators, `A_3` has an unavoidable kernel containing the spatially ultralocal part of `f_3`.

\[
\boxed{
\ker\mathcal A_3\supset\{f_3\text{ ultralocal in the normal-velocity slot}\}.
}
\]

**Status:** `PROVED_HERE`.

Therefore even a successful `O_3` HDA equation cannot uniquely select the entire cubic readout. It can at best determine its source-visible non-ultralocal part, modulo gauge/boundary and additional kernel pieces.

---

# Iteration 16 — This matches the earlier finite-jet squeeze

Earlier no-go results already showed that a regular same-slice finite-jet/local construction cannot realize the full gauge-even/physical-odd readout structure generically; the surviving physical slice uses an elliptic/pseudodifferential projector.

The present result is consistent with that architecture: the HDA cubic selector is blind to a purely algebraic cubic correction but can constrain the pseudodifferential part.

**Status:** `PROVED_HERE` as consistency relation, not a new no-go.

---

# Iteration 17 — Source-rich KG polarization remains valid

Use the descriptor-blind KG family with

\[
\Pi=0,
\qquad
\phi=\text{fixed},
\qquad
v_i=\partial_i\phi\text{ variable}.
\]

Then the standard matter-dressed FP descriptor inputs remain fixed while the spatial metric source covector spans `Sym^2` by polarization of `v_iv_j`.

Status: previous `PROVED_HERE`.

Therefore `tau^{ij}` can probe every source-visible tensor component of the commutator operator in Iteration 12 without simultaneously changing the known FP descriptor block.

**Status:** `PROVED_HERE`.

---

# Iteration 18 — Tensor-valued range condition

Because `tau^{ij}` spans the symmetric source space, closure for the whole KG polarization family requires the tensor kernel itself to satisfy

\[
\boxed{
N[L_{Q_1,Q_2},M]\mathbb GP
-M[L_{Q_1,Q_2},N]\mathbb GP
= -R_{Q_1Q_2P}^{known}[N,M]
}
\]

modulo the section witness and vertical/spatial constraints.

The source contraction cannot hide a nonzero tensor component.

**Status:** `PROVED_HERE`.

---

# Iteration 19 — Necessary commutator-form criterion

A residual repairable by a configuration-only cubic readout must be expressible, in the principal source-visible `Q^2P` channel, as an antisymmetrized lapse commutator of one spatial operator `L_{Q_1,Q_2}`:

\[
\boxed{
R[N,M]
=N[L,M]V-M[L,N]V
}
\]

with `V=mathbb GP`, plus allowed section terms.

This is stronger than the previous abstract “range of A_3” statement.

**Status:** `PROVED_HERE` as a necessary condition.

A residual outside this commutator image is a direct no-go for the current configuration-only cubic readout class.

---

# Iteration 20 — Exact one-derivative lapse pattern

For first-order differential `L=a^i(x)partial_i+b(x)`,

\[
[L,M]V=a^i(\partial_iM)V.
\]

Hence

\[
\boxed{
N[L,M]V-M[L,N]V
=a^i(N\partial_iM-M\partial_iN)V.
}
\]

This is exactly the standard HDA antisymmetric lapse-gradient pattern.

**Status:** `PROVED_HERE`.

Thus a first-order spatial part of the cubic readout is kinematically capable of matching an ordinary HDA vector-like principal residual.

This is an existence-of-shape statement, not a proof that the required `a^i` comes from a valid symmetric readout jet.

---

# Iteration 21 — Order-zero pseudodifferential readout gives order-minus-one commutator

If `L` is pseudodifferential of order zero, then `[L,M]` is order `-1` in the dynamical argument at principal symbol level.

Status: `KNOWN_THEOREM`.

Therefore an order-zero elliptic projector type cubic readout can only repair an `O_3` residual whose source-visible `Q^2P` principal piece has the corresponding softened nonlocal order after all local GR/descriptor pieces are subtracted.

**Status:** `PROVED_HERE` as an order-matching criterion.

This gives a very cheap falsifier before any full kernel inversion.

---

# Iteration 22 — Section leakage has a different diagnostic

The source-foliated localizer witness

\[
\mathcal X_{section}^{(3)}
=P_H\delta_\tau E|_{O_3}
\]

is a physical variation under change of section label. It need not have the same lapse-commutator form as `A_3[f_3]`.

Therefore it must be computed **before** declaring a cokernel obstruction for `A_3` alone.

However, if the localizer is proved to be a genuine family of sections at this order, then

\[
\mathcal X_{section}^{(3)}=0
\]

and the commutator criterion becomes decisive.

**Status:** `PROVED_HERE` scope ordering.

---

# Iteration 23 — Correct benchmark specification

The next explicit symbol calculation should use:

- two independent nonparallel compact-support/nonzero-mode configuration tangents `Q_1,Q_2`;
- one independent physical momentum/extrinsic-curvature tangent `P_3`;
- two independent lapse waves `N,M` so that `w_i=Npartial_iM-Mpartial_iN` is nonzero;
- the descriptor-blind KG stress family;
- nonzero total Fourier momentum, avoiding the unresolved zero/boundary corner.

Then fully symmetrize over which tangent carries `P`.

**Status:** `PROVED_HERE` as the minimal nonblind setup.

---

# Iteration 24 — Final sharpened falsifier

After subtracting the exact intrinsic KG, fixed-descriptor cross-sheet zero block, vertical FP/clock terms, compatibility, embedding and section terms, define the source-visible polarized residual

\[
R^{vis}_{Q_1Q_2P_3}[N,M].
\]

The current configuration-only one-parent class passes `O_3` in this channel only if there exists a symmetric cubic readout operator `B_3` such that

\[
\boxed{
R^{vis}_{Q_1Q_2P_3}[N,M]
+\mathcal X_{section,Q_1Q_2P_3}^{(3)}[N,M]
=
-\Big(
N[L_{Q_1,Q_2},M]\mathbb GP_3
-M[L_{Q_1,Q_2},N]\mathbb GP_3
\Big)
}
\]

plus the two tangent permutations required by total symmetry.

A compact-support source-rich residual with a tensor/symbol component outside this **symmetric lapse-commutator image** is a precise `REFUTED` result for the current class.

If it lies in the image, integrate the commutator symbol to reconstruct the non-ultralocal part of `B_3`; the ultralocal part remains a modulus to be fixed by a different benchmark/physical principle.

**Status:** `PROVED_HERE` as the sharpened necessary-and-reconstruction criterion; actual existence remains `OPEN`.

---

## Status ledger for this pass

### `PROVED_HERE`

1. At a time-symmetric ADM reference point, the reference normal differential of a cubic configuration readout is `Q^2P` at leading perturbative order.
2. A pure `(Q,Q,Q)` polarization is blind to the new cubic readout operator.
3. The minimally nonblind test is `(Q,Q,P)` plus tangent permutations.
4. The source-visible new cubic term enters through `N L(M mathbb G P)-M L(N mathbb G P)`.
5. The multiplication/ultralocal part cancels exactly under lapse antisymmetrization.
6. The cubic selector is therefore a lapse-commutator operator.
7. An ultralocal cubic readout lies in a nontrivial kernel of this HDA selector.
8. Descriptor-blind KG polarization upgrades the condition from a contracted source equation to a tensor-valued one.
9. A repairable principal residual must lie in the symmetric lapse-commutator image.
10. A first-order spatial `L` produces exactly the standard `N partial M-M partial N` HDA pattern.
11. Pseudodifferential symbol order gives an immediate order-matching falsifier.

### `KNOWN_THEOREM`

1. ADM normal velocity is linear in momentum at a time-symmetric point.
2. `[differential operator of order m, multiplication]` has order at most `m-1`.
3. For classical pseudodifferential operators, the leading commutator symbol is the Poisson bracket with the multiplication symbol.

### `REFUTED`

1. “Three pure configuration tangents at the time-symmetric reference point are a decisive probe of `A_3`.”
2. “An ultralocal cubic readout can be selected by the source-visible normal-normal HDA bracket at this reference point.”

### `CONJECTURE`

1. The actual known `Q^2P` residual lies in the symmetric commutator image of an allowed elliptic/pseudodifferential cubic readout.
2. The source-foliated localizer remains section-only at cubic order.

### `OPEN`

1. Explicit Fourier symbol of `R_known,Q^2P^(3)`.
2. Explicit symmetric integration for `B_3` if the symbol curl/integrability test passes.
3. Cubic section witness `X_section^(3)`.
4. The ultralocal cubic modulus and its physical selector.

---

## Updated immediate next task

Compute only the `Q_1 Q_2 P_3` source-visible principal symbol of `S_3=-[C_1,C_2]` in a nonparallel Fourier benchmark. Before solving for `B_3`, test whether the residual symbol has the required commutator form and order. This is cheaper and more falsifiable than constructing a full `C_3` blindly.
