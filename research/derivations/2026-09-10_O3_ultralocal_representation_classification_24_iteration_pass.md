# `O_3` ultralocal cubic readout moduli: `O(3)` representation classification — 24 iterations

**Date:** 2026-09-10

## Executive result

The previous passes proved that the normal-normal HDA commutator leaves a genuine horizontal multiplication-type cubic readout modulus.  This pass classifies that modulus at an isotropic flat spatial background before any extra momentum dependence is introduced.

Let

\[
V:=\mathrm{Sym}(3)
\]

be the space of spatial metric perturbations at one point.  Under `O(3)`,

\[
\boxed{V=\mathbf1\oplus\mathbf5}
\]

(trace scalar plus traceless symmetric spin-2).

A rotation-covariant ultralocal cubic readout jet is a symmetric equivariant trilinear map

\[
B_3\in\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3V,V).
\]

Using the standard angular-momentum decomposition,

\[
\boxed{
\mathrm{Sym}^3V
=3\cdot\mathbf1
\oplus3\cdot\mathbf5
\oplus2\cdot\mathbf9
\oplus\mathbf7_{ax/pseudo}
\oplus\mathbf{13}
}
\]

where only the multiplicities of the scalar and spin-2 output irreps matter for maps back to `V`.  Consequently

\[
\boxed{
\dim\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3V,V)=6.
}
\]

Equivalently, the six ultralocal cubic channels may be organized by trace/traceless input type:

\[
\boxed{
SSS\to S:1,
\quad
SST\to T:1,
\quad
STT\to S,T:2,
\quad
TTT\to S,T:2.
}
\]

This is a major reduction of the raw tensor freedom.

For **three traceless inputs**, the symmetric cube of the spin-2 representation contains the spin-2 output with multiplicity exactly one.  Therefore the pure-TT **horizontal TT output modulus is one-dimensional**:

\[
\boxed{
\dim\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3\mathbf5,\mathbf5)=1.
}
\]

A convenient representative is

\[
\boxed{
B_{3,TTT\to T}(A,B,C)
\propto
\mathrm{STF}\,\mathrm{Sym}(ABC).
}
\]

The polarized Cayley–Hamilton identity in three dimensions implies that this is equivalent to the trace-pair form

\[
\boxed{
\mathrm{STF}\sum_{\pi\in S_3}A_{\pi1}A_{\pi2}A_{\pi3}
=
\mathrm{STF}\bigl[
\mathrm{tr}(AB)C+
\mathrm{tr}(AC)B+
\mathrm{tr}(BC)A
\bigr]
}
\]

for traceless symmetric `A,B,C`.

On the diagonal `A=B=C=H`,

\[
\boxed{
\mathrm{STF}(H^3)=\frac12\mathrm{tr}(H^2)H.
}
\]

Thus the explicit TT witness found in the previous pass is not one member of a huge uncontrolled family: at an isotropic point it spans the **unique** rotation-covariant pure-TT cubic horizontal channel, up to one scalar coefficient.

This sharpens the predictivity problem considerably.  HDA does not determine that coefficient, but only **one additional hard-TT scalar datum** is required to fix the pure-TT ultralocal cubic sector at flat background.  The hard Møller residual-intertwining condition is a natural candidate because it selects the on-shell cubic hard readout.

---

# Iteration 1 — Split metric perturbations into irreducible pieces

At a flat spatial background,

\[
V=\mathrm{Sym}(3).
\]

Write

\[
A=\frac13(\mathrm{tr}A)I+A^{TF}.
\]

Under rotations,

\[
\boxed{V=\mathbf1\oplus\mathbf5.}
\]

**Status:** `KNOWN_THEOREM`.

---

# Iteration 2 — Cubic ultralocal map space

A smooth third Fréchet derivative is symmetric in its three tangent slots.  Rotation covariance therefore requires

\[
\boxed{B_3\in\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3V,V).}
\]

**Status:** `PROVED_HERE` formulation.

---

# Iteration 3 — Expand the symmetric cube of `1+5`

Use

\[
\mathrm{Sym}^3(U\oplus W)
=\mathrm{Sym}^3U
\oplus\mathrm{Sym}^2U\otimes W
\oplus U\otimes\mathrm{Sym}^2W
\oplus\mathrm{Sym}^3W.
\]

With `U=1`, `W=5`,

\[
\boxed{
\mathrm{Sym}^3V
=\mathbf1
\oplus\mathbf5
\oplus\mathrm{Sym}^2\mathbf5
\oplus\mathrm{Sym}^3\mathbf5.
}
\]

**Status:** `KNOWN_THEOREM` algebraic identity.

---

# Iteration 4 — Symmetric square of spin two

For the `l=2` representation,

\[
\boxed{
\mathrm{Sym}^2\mathbf5
=\mathbf1\oplus\mathbf5\oplus\mathbf9.
}
\]

**Status:** `KNOWN_THEOREM` from angular momentum addition with even exchange parity.

---

# Iteration 5 — Symmetric cube of spin two

The 35-dimensional symmetric cube decomposes under `SO(3)` as

\[
\boxed{
\mathrm{Sym}^3\mathbf5
=\mathbf{13}\oplus\mathbf9\oplus\mathbf7\oplus\mathbf5\oplus\mathbf1.
}
\]

The dimensions sum to

\[
13+9+7+5+1=35.
\]

**Status:** `KNOWN_THEOREM` / standard plethysm; only the scalar and spin-2 multiplicities are used below.  Under full `O(3)` the parity label on the `l=3` piece is immaterial for maps to the even scalar/spin-2 output.

---

# Iteration 6 — Count scalar output multiplicity

Scalar `l=0` appears in:

- `Sym^3 1`: once;
- `1 tensor Sym^2 5`: once;
- `Sym^3 5`: once.

Therefore

\[
\boxed{m_{l=0}=3.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Count spin-2 output multiplicity

Spin two appears in:

- `Sym^2 1 tensor 5`: once;
- `1 tensor Sym^2 5`: once;
- `Sym^3 5`: once.

Therefore

\[
\boxed{m_{l=2}=3.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Six-dimensional total ultralocal cubic family

The target `V` contains one copy each of scalar and spin two.  Schur's lemma therefore gives

\[
\boxed{
\dim\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3V,V)
=3+3=6.
}
\]

**Status:** `PROVED_HERE` using standard representation theory.

---

# Iteration 9 — Input-type organization

Denote trace/scalar input by `S` and traceless input by `T`.

The six channels are:

\[
\boxed{
SSS\to S,
}
\]

\[
\boxed{
SST\to T,
}
\]

\[
\boxed{
STT\to S,
\quad
STT\to T,
}
\]

\[
\boxed{
TTT\to S,
\quad
TTT\to T.
}
\]

**Status:** `PROVED_HERE` from the irrep decomposition.

---

# Iteration 10 — Pure-TT spin-2 multiplicity is one

Restrict all inputs to the traceless spin-2 representation `5` and project the output to traceless spin two.

Since `Sym^3 5` contains exactly one `5`,

\[
\boxed{
\dim\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3\mathbf5,\mathbf5)=1.
}
\]

**Status:** `PROVED_HERE`.

Thus one scalar coefficient controls the entire rotation-covariant pure-TT ultralocal cubic TT output at an isotropic point.

---

# Iteration 11 — Pure-TT scalar-output multiplicity is also one

The same decomposition contains exactly one scalar.

Therefore

\[
\boxed{
\dim\mathrm{Hom}_{O(3)}(\mathrm{Sym}^3\mathbf5,\mathbf1)=1.
}
\]

**Status:** `PROVED_HERE`.

A representative is the fully symmetrized cubic trace.

---

# Iteration 12 — Construct a TT-output representative

For symmetric matrices define the fully symmetrized product

\[
\mathrm{Sym}(ABC)
:=\frac16\sum_{\pi\in S_3}A_{\pi1}A_{\pi2}A_{\pi3}.
\]

Then

\[
\boxed{
\mathcal T(A,B,C)
:=\mathrm{STF}[\mathrm{Sym}(ABC)]
}
\]

is a symmetric rotation-covariant trilinear map from three traceless symmetric inputs to a traceless symmetric output.

**Status:** `PROVED_HERE`.

Since the channel has multiplicity one, every other such map is proportional to `T`.

---

# Iteration 13 — Cayley–Hamilton for a traceless `3x3` matrix

For traceless `H`, the characteristic identity is

\[
\boxed{
H^3
-\frac12\mathrm{tr}(H^2)H
-\frac13\mathrm{tr}(H^3)I
=0.
}
\]

**Status:** `KNOWN_THEOREM`.

Taking the traceless part gives

\[
\boxed{
\mathrm{STF}(H^3)
=\frac12\mathrm{tr}(H^2)H.
}
\]

**Status:** `PROVED_HERE` consequence.

---

# Iteration 14 — Polarize the Cayley–Hamilton identity

Set

\[
H=xA+yB+zC
\]

with traceless symmetric `A,B,C`, and extract the coefficient of `xyz` from the traceless Cayley–Hamilton identity.

The coefficient of `H^3` is

\[
\sum_{\pi\in S_3}A_{\pi1}A_{\pi2}A_{\pi3}.
\]

The coefficient of `(1/2)tr(H^2)H` is

\[
\mathrm{tr}(AB)C
+\mathrm{tr}(AC)B
+\mathrm{tr}(BC)A.
\]

The identity term disappears after STF projection.

Thus

\[
\boxed{
\mathrm{STF}\sum_{\pi\in S_3}A_{\pi1}A_{\pi2}A_{\pi3}
=\mathrm{STF}\bigl[
\mathrm{tr}(AB)C+
\mathrm{tr}(AC)B+
\mathrm{tr}(BC)A
\bigr].
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Equivalent normalized form

Dividing by six,

\[
\boxed{
\mathrm{STF}[\mathrm{Sym}(ABC)]
=\frac16\mathrm{STF}\bigl[
\mathrm{tr}(AB)C+
\mathrm{tr}(AC)B+
\mathrm{tr}(BC)A
\bigr].
}
\]

**Status:** `PROVED_HERE`.

This explicitly exhibits why apparently different pure-TT cubic tensor structures reduce to one channel in 3D.

---

# Iteration 16 — Recover the explicit plus-polarization witness

For

\[
H=\mathrm{diag}(1,-1,0),
\]

\[
\mathrm{tr}(H^2)=2.
\]

Therefore

\[
\mathrm{STF}(H^3)
=\frac12(2)H=H.
\]

**Status:** `PROVED_HERE`.

This reproduces the previous explicit nonzero TT multiplication witness.

---

# Iteration 17 — TT projector does not add another ultralocal coefficient

For a pure TT plane-wave input with common propagation direction, the unique traceless output channel above is already transverse in the explicit plus-polarization diagonal witness.

More generally the spatial TT projection may remove longitudinal components generated by non-collinear products, but it cannot create a second rotation-covariant **ultralocal tensor-map coefficient** at the pointwise level.

**Status:** `PROVED_HERE` representation-counting scope statement.

Momentum-dependent TT projection belongs to the nonlocal part treated separately by HDA.

---

# Iteration 18 — Source coupling of the unique TT modulus

Let the pure-TT ultralocal cubic coefficient be `alpha_TTT`:

\[
\boxed{
B_{3,H}^{TTT\to T}
=\alpha_{TTT}\,\mathcal T(A,B,C).
}
\]

The cubic chain-rule source contains a term proportional to

\[
\boxed{
\alpha_{TTT}\,\mathcal T(A,B,C):
(T_+-T_-)
}
\]

at the corresponding odd readout order.

**Status:** `PROVED_HERE` from the chain-rule parity theorem.

Thus `alpha_TTT` is physically source-visible even though HDA normal-normal commutators do not determine it.

---

# Iteration 19 — Descriptor-blind KG can measure the coefficient

The established KG polarization family spans arbitrary symmetric spatial source covectors while holding the standard matter-dressed descriptor inputs fixed.

Therefore, for a chosen TT triple with `T(A,B,C)!=0`, one source polarization suffices in principle to isolate `alpha_TTT` once all nonlocal/gauge pieces are fixed.

**Status:** `PROVED_HERE` as identifiability statement.

---

# Iteration 20 — Hard Møller provides an independent candidate selector

The previous hard-Møller pass derived the fixed-boundary hard cubic map

\[
\boxed{
J_3=-6GB(h,GB(h,h)).
}
\]

on the odd hard reduced scattering stratum.

Projecting its local/horizontal overlap onto the unique `TTT->T` ultralocal channel determines at most one scalar coefficient — exactly the number `alpha_TTT` left by the representation classification.

**Status:** `PROVED_HERE` as dimension matching; actual coefficient extraction remains `OPEN`.

This makes the hard/local overlap test computationally much smaller than a generic tensor matching problem.

---

# Iteration 21 — Scalar and mixed sectors remain larger

The full six-parameter ultralocal family contains additional scalar/TT-mixed channels not determined by a pure radiative TT benchmark.

Specifically:

\[
SSS\to S:1,
\quad
SST\to T:1,
\quad
STT\to S,T:2,
\quad
TTT\to S,T:2.
\]

**Status:** `PROVED_HERE`.

They require scalar/source/cosmological or mixed TT-scalar benchmarks in addition to hard pure-TT scattering.

---

# Iteration 22 — HDA/nonlocal and ultralocal representation sectors should not be mixed

The six-parameter count applies only to pointwise momentum-independent cubic tensors at an isotropic background.

Once momentum dependence is allowed, infinitely many scalar form factors of rotational invariants appear; those are the pseudodifferential channels constrained by the HDA finite-difference/curl tests.

**Status:** `PROVED_HERE` scope control.

Thus the finite six-dimensional classification is precisely the part HDA leaves invisible, not the whole cubic readout.

---

# Iteration 23 — Predictivity consequence

At flat isotropic background, completing the cubic readout predictively requires at most six independent ultralocal scalar selector functions/numbers before further physical symmetries and sector restrictions are imposed, rather than an arbitrary rank-six tensor.

For pure TT-to-TT, only one coefficient remains.

**Status:** `PROVED_HERE` under the ultralocal `O(3)`-equivariant assumption.

This makes systematic benchmark tomography feasible.

---

# Iteration 24 — Updated benchmark program

A minimal cubic ultralocal tomography can be organized by irreducible channels:

1. hard TT scattering/Møller for `TTT->T`;
2. curvature/scalar constraint or source response for `TTT->S`;
3. one scalar + two TT benchmark for the two `STT` channels;
4. two scalar + one TT for `SST->T`;
5. homogeneous/scalar local benchmark for `SSS->S`, with zero-mode scope handled separately.

**Status:** `PROVED_HERE` as a complete channel decomposition; existence of a unique physical selector across all channels remains `CONJECTURE`.

---

## Status ledger

### `PROVED_HERE`

- The `O(3)`-equivariant symmetric ultralocal cubic map space `Sym^3 Sym(3) -> Sym(3)` has dimension six at an isotropic point.
- The six channels decompose as `SSS->S`, `SST->T`, two `STT`, and two `TTT` channels.
- The pure-traceless `TTT->T` channel has multiplicity one.
- The polarized traceless Cayley–Hamilton identity gives the explicit equivalence between symmetrized matrix-product and trace-pair representatives.
- The unique TT modulus is source-visible and can in principle be isolated by descriptor-blind KG polarization.
- Hard Møller cubic selection has exactly the right one-dimensional target to constrain the pure-TT ultralocal coefficient.

### `KNOWN_THEOREM`

- `O(3)` decomposition of symmetric tensors.
- Standard angular-momentum tensor-product/plethysm decompositions used above.
- Cayley–Hamilton identity for traceless `3x3` matrices.

### `REFUTED`

- No new route is refuted beyond prior passes; this pass reduces the dimension of the remaining ultralocal ambiguity.

### `CONJECTURE`

- The hard Møller overlap fixes the unique `TTT->T` coefficient without conflict with the local `O_3` HDA reconstruction.

### `OPEN`

- Actual value of the pure-TT ultralocal coefficient in the canonical source-target section.
- The five remaining scalar/mixed ultralocal coefficients.
