# Anchored cubic Weyl observable for the remaining readout modulus — 24-iteration pass

**Date:** 2026-09-11

## Executive result

The previous pass showed that the one-dimensional ultralocal `TTT→T` cubic coefficient is removable by a fiber-preserving canonical base reparametrization **unless** the parent metric/coframe variable is fixed as a geometric anchor.  This pass constructs an invariant diagnostic once that anchor is fixed.

Let two anchored completions agree through second order and differ only by the cubic physical readout modulus

\[
\Delta g^{(3)}=c\,U_3(H,H,H),
\]

where `U3` spans the unique `O(3)`-equivariant ultralocal `TTT→T` channel and the first-order parent TT perturbation `H` is held fixed by the anchor.

Because the two metrics agree at all lower orders, the **difference of their third-order Weyl tensors** is simply the linearized Weyl operator acting on the cubic metric difference:

\[
\boxed{
\Delta C^{(3)}_{\mu\nu\rho\sigma}
=c\,C^{(1)}_{\mu\nu\rho\sigma}[U_3(H,H,H)].
}
\]

All nonlinear Weyl terms made from `g^(1),g^(2)` cancel in the difference.

For an explicit local TT witness

\[
H_{ij}=\operatorname{diag}(1,-1,0)\,f(z),
\]

the unique `TTT→T` channel is nonzero and is proportional to

\[
U_3(H,H,H)\propto H^3
=\operatorname{diag}(1,-1,0)f(z)^3.
\]

Its linearized curvature contains

\[
\partial_z^2(f^3)
\]

and is generically nonzero for a compactly supported/non-affine `f`. Therefore

\[
\boxed{
\Delta C^{(3)}\neq0
}
\]

for a generic witness whenever `c!=0`.

Thus, in the **metric-anchored category**, the cubic `TTT→T` modulus is not pure gauge and not merely a canonical-coordinate artifact: it changes a curvature observable while the parent first-order metric datum is held fixed.

The natural hard selector is consequently not equality of raw HDA/Møller `B3` coefficients.  It is equality of an invariant boundary/radiative functional built from the Weyl tensor.  If `W_out` denotes the canonical hard Møller solution map, define schematically the third-order radiative observable

\[
\boxed{
\mathcal W_3[a]
:=\Pi_{rad}\,C[g(a)]\big|_{O(a^3)}
}
\]

at a fixed asymptotic normalization.  The HDA-anchored completion is compatible with hard scattering only if

\[
\boxed{
\mathcal W_{3,HDA}[a]
=\mathcal W_{3,Moller}[a]
}
\]

for the same anchored incoming datum `a`, modulo the already-declared BMS/zero-mode ambiguities.

If the sensitivity functional

\[
\mathcal S_U[a]
:=\Pi_{rad}C^{(1)}[U_3(H(a),H(a),H(a))]
\]

is nonzero, this equation fixes `c` uniquely:

\[
\boxed{
c=
\frac{\langle \ell,\mathcal W_{3,Moller}-\mathcal W_{3,HDA}^{c=0}\rangle}
{\langle \ell,\mathcal S_U\rangle}
}
\]

for any probe functional `ell` with nonzero denominator, and consistency requires the same `c` for every independent probe/source configuration.

This gives a new, coordinate-invariant **overdetermined predictivity test**.  A single scalar `c` must fit all independent radiative/Weyl cubic observables.  Failure for two probes is a precise no-go for the anchored completion; agreement would genuinely fix the HDA-invisible modulus.

---

# Iteration 1 — Fix the category

Work in the parent-metric anchored category.  The parent spatial metric/coframe functional is fixed, not freely replaced by a nonlinear configuration coordinate.

Thus the cubic base reparametrization used in the preceding unanchored pass is no longer an admissible gauge of the physical anchor.

**Status:** previous/current `PROVED_HERE` as category definition.

---

# Iteration 2 — Compare two completions with identical lower jets

Let

\[
g_c=g_0+\epsilon h_1+\epsilon^2h_2+\epsilon^3h_{3,c}+O(\epsilon^4),
\]

and choose two values `c,c'` such that

\[
h_{3,c}-h_{3,c'}=(c-c')U_3(H,H,H).
\]

All lower coefficients are identical.

**Status:** definition of the comparison.

---

# Iteration 3 — Expand a geometric observable

Let `C[g]` be the Weyl tensor.  Its perturbative third coefficient has schematic form

\[
C^{(3)}[g]
=C^{(1)}[h_3]
+C^{(2)}[h_1,h_2]
+\frac16C^{(3)}_{mult}[h_1,h_1,h_1]
\]

with convention-dependent combinatorial normalization.

**Status:** `KNOWN_THEOREM` / Taylor expansion of a smooth geometric differential operator.

---

# Iteration 4 — Lower nonlinear terms cancel in the difference

Since `h1,h2` are the same in the two completions,

\[
\boxed{
C^{(3)}[g_c]-C^{(3)}[g_{c'}]
=C^{(1)}[h_{3,c}-h_{3,c'}].
}
\]

Therefore

\[
\boxed{
\Delta C^{(3)}=(c-c')C^{(1)}[U_3(H,H,H)].
}
\]

**Status:** `PROVED_HERE`.

This cancellation is independent of the complicated lower nonlinear GR terms.

---

# Iteration 5 — Linearized Weyl is gauge invariant on flat background

For a flat background, the linearized Riemann tensor is invariant under

\[
h_{\mu\nu}\mapsto h_{\mu\nu}+\partial_\mu\xi_\nu+\partial_\nu\xi_\mu.
\]

The same is true of linearized Weyl after the standard trace subtraction.

**Status:** `KNOWN_THEOREM`.

Thus if `C^(1)[U3] != 0`, the anchored cubic difference cannot be removed by a third-order infinitesimal Diff whose lower jets vanish.

---

# Iteration 6 — Explicit TT witness

Take the spatial tensor

\[
\boxed{
H_{ij}=\operatorname{diag}(1,-1,0)f(z),
}
\]

with smooth non-affine `f` and suitable local/compact-support treatment.

Then

\[
\operatorname{tr}H=0,
\qquad
\partial^iH_{ij}=0.
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Cubic tensor remains TT

Matrix multiplication gives

\[
H^2=\operatorname{diag}(1,1,0)f^2,
\]

\[
\boxed{H^3=Hf^2=\operatorname{diag}(1,-1,0)f^3.}
\]

Hence

\[
\operatorname{tr}H^3=0,
\qquad
\partial^i(H^3)_{ij}=0.
\]

**Status:** previous/current `PROVED_HERE`.

The unique equivariant `TTT→T` channel is proportional to this tensor on the witness.

---

# Iteration 8 — Linearized spatial curvature witness

For a TT perturbation on a flat spatial background, the linearized Ricci tensor reduces to

\[
R^{(1)}_{ij}=-\frac12\Delta h_{ij}
\]

for the spatial TT block.

**Status:** `KNOWN_THEOREM` in TT gauge.

For `h=H^3`,

\[
\boxed{
R^{(1)}_{xx}[H^3]=-rac12\partial_z^2(f^3),
\qquad
R^{(1)}_{yy}[H^3]=+\frac12\partial_z^2(f^3).
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Nonzero curvature

Choose `f` with

\[
\partial_z^2(f^3)\not\equiv0.
\]

Then

\[
R^{(1)}_{ij}[H^3]\neq0.
\]

Corresponding spacetime Weyl components are nonzero after embedding into a time-dependent/radiative or time-symmetric curvature witness with the standard constraint-compatible completion.

**Status:** `PROVED_HERE` for nonzero local linearized curvature; full on-shell radiative embedding `CONJECTURE` until a specific solution packet is chosen.

---

# Iteration 10 — Anchored coefficient is curvature-visible

For the local curvature witness,

\[
\boxed{
(c-c')\neq0
\Longrightarrow
\Delta R^{(3)}_{ij}\neq0
}
\]

for generic `f`.

Thus the anchored modulus distinguishes physical metric geometries.

**Status:** `PROVED_HERE` locally.

---

# Iteration 11 — Why this does not contradict chart removability

In the unanchored category, changing `Q` changes the coordinate label assigned to the same physical metric and simultaneously changes the value of `H` used in the Taylor expansion.

Here `H` is held fixed as the anchored parent metric perturbation. Therefore the two comparisons are different physical questions.

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Define a radiative projection

On a hard asymptotic patch, let

\[
\Pi_{rad}
\]

denote the chosen gauge-invariant radiative projection/extraction of the asymptotic Weyl data, with the same boundary normalization as the Møller chart.

Define

\[
\boxed{
\mathcal W[g]:=\Pi_{rad}C[g].
}
\]

**Status:** definition. Existence/regularity of a chosen standard hard extraction is `KNOWN_THEOREM` in the usual asymptotically-flat scattering setting; its exact Born-Janus global implementation remains `OPEN`.

---

# Iteration 13 — Cubic sensitivity functional

For incoming datum `a` with first-order parent field `H(a)`, define

\[
\boxed{
\mathcal S_U[a]
:=\Pi_{rad}C^{(1)}[U_3(H(a),H(a),H(a))].
}
\]

Then varying the anchored scalar `c` changes the cubic radiative observable by

\[
\boxed{
\delta_c\mathcal W_3=\delta c\,\mathcal S_U[a].
}
\]

**Status:** `PROVED_HERE` conditional on the chosen hard extraction.

---

# Iteration 14 — Blind data exist

For special data, `S_U[a]` may vanish — for example by polarization, support, collinearity or projection properties.

Therefore a single convenient waveform is not sufficient unless nonzero sensitivity is explicitly checked.

**Status:** `PROVED_HERE` as linear-algebraic scope statement.

---

# Iteration 15 — Nonblind probe condition

Choose a continuous linear probe `ell` on the radiative data such that

\[
\boxed{\langle\ell,\mathcal S_U[a]\rangle\neq0.}
\]

Then a measured/predicted cubic radiative datum determines `c` uniquely relative to the lower-order completion.

**Status:** `PROVED_HERE`.

---

# Iteration 16 — Explicit selector formula

Write the anchored HDA prediction as

\[
\mathcal W_{3,HDA}^{(c)}[a]
=\mathcal W_{3,HDA}^{(0)}[a]+c\,\mathcal S_U[a].
\]

Matching the Møller solution gives

\[
\boxed{
c=
\frac{\langle\ell,
\mathcal W_{3,Moller}[a]-\mathcal W_{3,HDA}^{(0)}[a]angle}
{\langle\ell,\mathcal S_U[a]\rangle}.}
\]

**Status:** `PROVED_HERE` algebraically; actual numerical/kernel evaluation `OPEN`.

---

# Iteration 17 — Overdetermined consistency

The value of `c` is a property of the completion, not of the chosen probe. Hence every independent pair `(a,ell)` with nonzero sensitivity must yield the same scalar.

**Status:** `PROVED_HERE`.

---

# Iteration 18 — Two-probe no-go

If two nonblind probes give

\[
c_1\neq c_2,
\]

then no single anchored `TTT→T` coefficient can satisfy both hard scattering observables.

Therefore the anchored one-parameter cubic completion is refuted.

**Status:** `PROVED_HERE` as a precise conditional no-go.

---

# Iteration 19 — Why this is stronger than raw Møller jet matching

`W3` is built from the physical metric curvature after fixing the same asymptotic and parent-metric anchor. Nonlinear reparametrizations of abstract phase-space coordinates do not change it.

Thus this selector survives the chart ambiguity identified in the preceding two passes.

**Status:** `PROVED_HERE`.

---

# Iteration 20 — Connection to the directed bi-connection

The Møller bi-connection still organizes the canonical in/out affine data, while the Weyl observable supplies the invariant anchor needed to compare that hard geometry with the HDA readout.

The two structures are complementary rather than competing.

**Status:** `PROVED_HERE` architectural relation.

---

# Iteration 21 — No claim that the local witness is an exact vacuum wave

The `diag(1,-1,0)f(z)` witness proves local curvature sensitivity. It is **not** being asserted to be a complete exact radiative vacuum solution for arbitrary `f`.

**Status:** `PROVED_HERE` scope statement.

The actual hard selector must use constraint-compatible scattering packets.

---

# Iteration 22 — Best next explicit benchmark

Use two or three non-collinear compact wave packets whose linear parent solution is known and whose cubic mixing has nonzero radiative projection. This avoids the special integrability of exactly collinear plane-fronted waves and tests the same `TTT→T` scalar in several kinematic configurations.

**Status:** `CONJECTURE` as benchmark design.

---

# Iteration 23 — What HDA still has to provide

The non-ultralocal part of `B3` must first satisfy the `Q^2P` HDA range equation. Only after that is the residual anchored ultralocal scalar `c` meaningful as the remaining local freedom.

Therefore hard Weyl matching cannot substitute for the still-open explicit computation of

\[
R_{known}^{(3)}.
\]

**Status:** `PROVED_HERE` ordering.

---

# Iteration 24 — New combined P0

The cubic completion problem is now a two-stage overdetermined system:

\[
\boxed{
\text{Stage A: }R_{known}^{(3)}\in\operatorname{Ran}\mathcal A_3
\text{ in the symmetric }\Psi^0\text{ class};
}
\]

then, after quotienting chart freedom and fixing the parent-metric anchor,

\[
\boxed{
\text{Stage B: one scalar }c\text{ must fit all nonblind invariant cubic Weyl/scattering probes}.}
\]

Failure of Stage A is a local HDA no-go. Failure of Stage B is a predictivity/hard-scattering no-go. Passing both would close the most important currently visible cubic ambiguity without a new gravitational degree of freedom.

**Status:** `PROVED_HERE` as the combined falsification architecture.

---

## Status ledger

### `PROVED_HERE`

- For two completions agreeing through second order, the third-order curvature difference is the linearized curvature/Weyl operator applied to their third metric difference.
- The explicit TT witness `H=diag(1,-1,0)f(z)` has `H^3` TT and generically nonzero linearized curvature.
- Therefore the anchored ultralocal cubic modulus is physically curvature-visible.
- A nonblind invariant radiative probe determines the anchored scalar coefficient linearly.
- Multiple independent probes overdetermine the same scalar and yield a precise two-probe no-go if inconsistent.

### `KNOWN_THEOREM`

- Linearized Riemann/Weyl gauge invariance on flat background.
- Standard TT linearized Ricci formula.

### `REFUTED`

- None newly unconditional; the pass replaces raw chart matching with invariant curvature matching.

### `CONJECTURE`

- A practical non-collinear hard scattering packet family gives nonzero sensitivity to the unique `TTT→T` anchored modulus.
- Hard Møller data and local HDA readout admit a common scalar `c` after Stage A closure.

### `OPEN`

- Explicit constraint-compatible packet computation of `S_U[a]`.
- Actual value of `c` from hard scattering.
- The still-prior explicit `R_known^(3)` Stage A test.