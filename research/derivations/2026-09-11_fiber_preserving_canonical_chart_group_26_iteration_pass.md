# Fiber-preserving canonical chart group and the cubic `TTT→T` modulus — 26-iteration pass

**Date:** 2026-09-11

## Executive result

The preceding covariant Møller/HDA matching pass reduced P0-B to the classification of admissible chart transfers preserving the current completion class. This pass performs that classification locally.

Let `(Q^A,P_A)` be reduced Darboux coordinates and require that the transformed physical configuration coordinate remains configuration-only,

\[
Q'=f(Q).
\]

Then every local symplectomorphism covering `f` is, up to a locally exact fiber translation, the cotangent lift:

\[
\boxed{
P'=(Df_Q^{-1})^T\bigl(P+dF(Q)\bigr).
}
\]

If the common fixed point and zero-momentum section are required to remain fixed, one may set `dF(0)=0`; if in addition the normalized time-symmetric slice `P=0` is mapped to itself for all nearby `Q`, then `dF(Q)=0`, leaving the pure cotangent lift.

This has an important consequence for the HDA-invisible ultralocal cubic `TTT→T` coefficient.  A configuration reparametrization

\[
Q'=Q+\frac16A_3(Q,Q,Q)+O(Q^4)
\]

with identity linear jet and no quadratic term is canonical after cotangent lift and preserves configuration-only readouts.  If a sheet readout has

\[
g(Q)=g_0+LQ+\frac12B_2(Q,Q)+\frac16B_3(Q,Q,Q)+\cdots,
\]

then, expressed in `Q'`,

\[
\boxed{
B_3' = B_3-L\circ A_3
}
\]

when `A_2=0` in the displayed convention.

On the physical TT block `L` is nondegenerate (indeed the normalized first Janus tangent is `±I` after identification), so the unique `O(3)`-equivariant ultralocal `TTT→T` coefficient can be shifted arbitrarily by choosing `A_3` in the same channel.

Therefore:

\[
\boxed{
\texttt{PROVED_HERE: the one-dimensional ultralocal }TTT\to T\texttt{ coefficient is not invariant under the full fiber-preserving canonical chart group.}
}
\]

This corrects the previous idea that hard Møller affine matching might directly determine that coefficient as a physical scalar.  Under unrestricted canonical reparametrization it is a coordinate modulus.

However, this does **not** make every nonlinear readout coefficient unphysical.  The project often fixes `Q` geometrically as the parent spatial metric/coframe variable.  Once that **metric anchor** is imposed, transformations with nonzero `A_3` are no longer allowed as mere relabelings of the anchored parent metric. In the anchored category the coefficient may again be meaningful and must be selected by a geometric observable/benchmark rather than by bare affine-chart matching.

Thus P0-B splits cleanly into two categories:

\[
\boxed{
\text{unanchored canonical category: cubic ultralocal }TTT\to T\text{ modulus is chart gauge};
}
\]

\[
\boxed{
\text{parent-metric anchored category: the same coefficient can be physical and needs an invariant selector.}
}
\]

The correct next selector in the anchored category must therefore be an observable functional of the induced metrics/charges/scattering, not a coordinate choice on phase space.

---

# Iteration 1 — Define the allowed fiber-preserving class

Take a reduced symplectic patch

\[
\Omega=dP_A\wedge dQ^A.
\]

Require

\[
\boxed{Q'=f(Q)}
\]

with `f` a local diffeomorphism.

This is the most general chart change that preserves the statement “physical spatial readout is configuration-only” at the level of base/fiber polarization.

**Status:** definition.

---

# Iteration 2 — Canonical one-form condition

Let

\[
\theta=P_A\,dQ^A,
\qquad
\theta'=P'_A\,dQ'^A.
\]

A local symplectomorphism satisfies

\[
d(\theta'-\theta)=0.
\]

On a simply connected local chart,

\[
\boxed{\theta'-\theta=dF}
\]

for some generating function.

**Status:** `KNOWN_THEOREM` / local Poincare lemma.

---

# Iteration 3 — Fiber preservation forces `F=F(Q)` up to an irrelevant constant

Since `Q'=f(Q)` contains no `P`, the coefficient of `dP` in `theta'-theta` vanishes. Hence the local primitive can be chosen independent of `P`:

\[
F=F(Q).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Exact momentum transformation

Using

\[
dQ'=Df_Q\,dQ,
\]

we have

\[
P'^T Df_Q\,dQ-P^T dQ=dF(Q).
\]

Thus

\[
Df_Q^T P'=P+dF(Q)
\]

and

\[
\boxed{
P'=(Df_Q^{-1})^T(P+dF(Q)).
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Cotangent lift plus exact translation

The transformation decomposes into the cotangent lift of `f` and a fiber translation by the exact one-form `dF`.

**Status:** `KNOWN_THEOREM` / current explicit derivation.

No new phase-space DOF appears.

---

# Iteration 6 — Fixed-point condition

To preserve

\[
(Q,P)=(0,0)
\]

require

\[
f(0)=0,
\qquad
dF(0)=0.
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Time-symmetric zero section condition

If the entire local zero section `P=0` must map to `P'=0`, then from Iteration 4

\[
P'|_{P=0}=(Df^{-1})^T dF(Q).
\]

Invertibility of `Df` implies

\[
\boxed{dF(Q)=0.}
\]

Thus the normalized time-symmetric zero section eliminates the exact fiber translation.

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Remaining admissible group

Under this stronger normalization,

\[
\boxed{Q'=f(Q),\qquad P'=(Df^{-1})^TP.}
\]

This is exactly the cotangent lift group of local configuration diffeomorphisms.

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Perturbative configuration map

Write

\[
\boxed{
f(Q)=Q+\frac12A_2(Q,Q)+\frac16A_3(Q,Q,Q)+O(Q^4).}
\]

Take identity linear derivative so the established linear Janus normalization is unchanged.

**Status:** definition.

---

# Iteration 10 — Cubic-only reparametrization

To isolate the cubic modulus choose

\[
A_2=0.
\]

Then

\[
Q'=Q+\frac16A_3(Q,Q,Q)+O(Q^4).
\]

The inverse is

\[
\boxed{
Q=Q'-\frac16A_3(Q',Q',Q')+O(Q'^4).
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 11 — Transform the physical readout

Let

\[
g(Q)=g_0+LQ+\frac12B_2(Q,Q)+\frac16B_3(Q,Q,Q)+O(Q^4).
\]

Substitute Iteration 10:

\[
\begin{aligned}
g(Q')={}&g_0+LQ'\\
&+\frac12B_2(Q',Q')\\
&+\frac16\left[B_3(Q',Q',Q')-L A_3(Q',Q',Q')\right]+O(4).
\end{aligned}
\]

Therefore

\[
\boxed{B_3'=B_3-LA_3.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Lower jets stay fixed

For `A2=0`,

\[
L'=L,
\qquad
B_2'=B_2.
\]

Thus the cubic chart change does not reopen the already-proved `O_2` result.

**Status:** `PROVED_HERE`.

---

# Iteration 13 — TT block

At the normalized flat reference point, the physical odd TT first readout derivative is nondegenerate:

\[
L|_{TT}=\pm I
\]

under the established identification of parent TT tangent and sheet TT metric tangent.

**Status:** previous `PROVED_HERE` normalization.

---

# Iteration 14 — Unique equivariant `TTT→T` channel

The previous representation-theory pass established

\[
\dim\operatorname{Hom}_{O(3)}(\operatorname{Sym}^3\mathbf5,\mathbf5)=1.
\]

Let `U_3` span this channel.

**Status:** previous `PROVED_HERE` using `KNOWN_THEOREM` representation theory.

---

# Iteration 15 — Arbitrary shift of the coefficient

If

\[
B_3^{TTT\to T}=c\,U_3
\]

choose

\[
A_3^{TTT\to T}=a\,U_3.
\]

Then

\[
B_3'=(c\mp a)U_3.
\]

Since `a` is arbitrary,

\[
\boxed{c\text{ can be shifted to any desired value}.}
\]

**Status:** `PROVED_HERE` in the unanchored canonical category.

---

# Iteration 16 — The ultralocal modulus is chart gauge in that category

Hence

\[
\boxed{
\text{the HDA-invisible one-dimensional ultralocal }TTT\to T\text{ modulus is not a canonical-coordinate invariant.}
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 17 — Refute the direct-scalar selector idea

\[
\boxed{
\texttt{REFUTED: hard Møller matching can determine the raw numerical }TTT\to T\texttt{ coefficient before fixing a canonical configuration chart.}
}
\]

It can determine only an equivalence class or an anchored value.

**Status:** `REFUTED`.

---

# Iteration 18 — Why this does not erase physical nonlinear geometry

The physical metric `g` is unchanged by a mere reparametrization `Q↔Q'`; only its coordinate Taylor coefficients change.

Curvature, geodesics, asymptotic charges and scattering observables constructed from `g` are unchanged.

**Status:** `KNOWN_THEOREM` / coordinate invariance.

Therefore physical selection must ultimately be formulated in those invariant quantities.

---

# Iteration 19 — Parent-metric anchor changes the category

In the canonical ADM/Holst architecture, `Q` is often not just an arbitrary coordinate: it is identified with the parent spatial metric/coframe configuration.

If that identification is declared part of the physical/geometric structure, then an arbitrary nonlinear `Q'=f(Q)` changes the meaning of the parent metric coordinate rather than merely relabeling an abstract phase space.

**Status:** `PROVED_HERE` as categorical distinction.

---

# Iteration 20 — Anchored transformations

Define the **metric-anchored category** by requiring the parent metric/coframe functional itself to remain fixed:

\[
\boxed{q_{parent}'=q_{parent}.}
\]

Then on that anchored variable

\[
f(Q)=Q
\]

and in particular

\[
A_3=0.
\]

The cubic coefficient can no longer be removed by the transformation of Iteration 15.

**Status:** `PROVED_HERE` by definition of the anchored category.

---

# Iteration 21 — Two different notions of modulus

Thus distinguish:

\[
\boxed{\text{canonical-coordinate modulus}}
\]

from

\[
\boxed{\text{anchored geometric readout modulus}.}
\]

The same raw coefficient may be pure chart freedom in the first category and physical in the second.

**Status:** `PROVED_HERE`.

---

# Iteration 22 — HDA itself does not choose the anchor

The first-class constraint algebra is invariant under canonical transformations. Therefore HDA closure alone cannot distinguish two canonically equivalent base reparametrizations.

**Status:** `KNOWN_THEOREM` / previous projective-canonical transvection lesson.

Hence the parent-metric anchor is additional geometric structure, not a consequence of closure.

---

# Iteration 23 — Møller affine matching also does not choose the anchor by itself

The directed Møller bi-connection is defined on the abstract hard reduced phase space. It is likewise invariant under simultaneous coordinate change.

Therefore it cannot by itself declare which abstract configuration coordinate is “the parent metric”.

**Status:** `PROVED_HERE`.

---

# Iteration 24 — What can select the anchored coefficient

A valid selector must compare **physical metric functionals**, for example:

- a gauge-invariant curvature/multipole observable;
- a fixed asymptotic metric normalization and scattering observable;
- a source-response relation derived from the action;
- a strong-field benchmark expressed in invariant charges/geometry.

These are logical candidate classes, not claimed solutions.

**Status:** `CONJECTURE` as selector routes.

---

# Iteration 25 — New no-go criterion for the anchored category

Suppose HDA closure fixes the non-ultralocal part of `B3` and leaves anchored scalar `c`. If two invariant physical benchmarks require incompatible values of `c` in the same anchored gauge/boundary prescription, no chart redefinition preserving the anchor can repair the conflict.

Then the current anchored one-parent completion is refuted.

**Status:** `PROVED_HERE` as a conditional falsifier.

---

# Iteration 26 — Updated P0-B

The predictivity problem is now sharply split:

1. **abstract canonical completion:** quotient `B3` by the fiber-preserving cotangent-lift group; the `TTT→T` scalar is removable there;
2. **geometrically anchored completion:** fix the parent metric/coframe identification first, then determine the remaining invariant readout coefficient from physical observables.

The next useful calculation should not try to fix a raw coefficient from Møller coordinates. It should construct an **anchored invariant cubic observable** sensitive to the readout modulus, preferably in weak-field scattering or asymptotic multipoles where the same boundary normalization is available.

**Status:** `PROVED_HERE` as the revised research target.

---

## Status ledger

### `PROVED_HERE`

- Every local symplectomorphism with configuration-only base map is a cotangent lift plus a locally exact fiber translation.
- Preserving the normalized zero-momentum section removes the fiber translation.
- A cubic base reparametrization changes `B3` by `-L A3` while leaving `L,B2` unchanged if `A2=0`.
- Because `L|TT` is invertible, the unique equivariant ultralocal `TTT→T` coefficient can be shifted arbitrarily in the unanchored canonical category.
- The coefficient becomes meaningful only after an additional geometric parent-metric anchor is imposed.

### `REFUTED`

- The raw HDA ultralocal `TTT→T` coefficient is invariant under all configuration-preserving canonical chart changes.
- Directed Møller matching by itself fixes its raw numerical value without an anchor.

### `KNOWN_THEOREM`

- Local fiber-preserving symplectomorphisms are cotangent lifts plus closed/exact one-form translations.
- Canonical transformations preserve first-class closure.

### `CONJECTURE`

- An anchored curvature/multipole/scattering observable can select the remaining geometric cubic readout modulus.

### `OPEN`

- Which parent metric/coframe anchor is physically preferred by the full source-target action.
- Explicit invariant cubic observable sensitive to the anchored modulus.
- Compatibility of such a value with HDA and hard scattering.