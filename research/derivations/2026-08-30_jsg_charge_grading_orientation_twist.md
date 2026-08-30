# JSG charge grading, anti-symplectic moment maps, and the orientation-twist escape

**Date:** 2026-08-30

This pass tests the asymptotic Poincare/JSG charge block against the cross-time anti-symplectic sheet map. It finds a sharp sign obstruction if one naively identifies the JSG charges with the ordinary intrinsic moment map on both sheets, and a minimal algebraic escape using the opposite orientation of the minus sheet.

The result is important because it distinguishes three notions that had been partially conflated:

1. the intrinsic canonical symplectic structure used for own-future dynamics on each sheet;
2. the parent-oriented symplectic structure used to compare the two sheets through the deck;
3. the JSG coadjoint charge convention.

No new local canonical pair is required by the orientation twist. Whether this bookkeeping has a fully satisfactory global ADM/Bondi realization remains open.

All statuses follow the project convention.

---

## 1. Poincare automorphism induced by spacetime PT

Let `alpha_PT` be the Lie-algebra automorphism induced by the spacetime inversion/PT element on the Poincare algebra. In the conventions used by the project,

\[
\boxed{
\alpha_{PT}(P_\mu)=-P_\mu,
\qquad
\alpha_{PT}(J_{\mu\nu})=+J_{\mu\nu}.
}
\]

This is exactly the grading stated in the Janus Symplectic Group source for the coadjoint charges.

**Status:** `SOURCE_JANUS` for the JSG grading; the fact that `alpha_PT` is a Lie-algebra automorphism is `KNOWN_THEOREM`.

---

## 2. Anti-symplectic moment-map transformation theorem

Let

\[
J:(\mathcal P_+,\Omega_+)\to(\mathcal P_-,\Omega_-)
\]

be anti-symplectic,

\[
\boxed{J^*\Omega_-=-\Omega_+.}
\]

Suppose the Poincare action is intertwined by `alpha`:

\[
DJ\,X_\xi^+
=X_{\alpha\xi}^-\circ J.
\]

Let the intrinsic moment maps satisfy

\[
dQ_+^\xi=\iota_{X_\xi^+}\Omega_+,
\qquad
 dQ_-^{\alpha\xi}=\iota_{X_{\alpha\xi}^-}\Omega_-.
\]

Then

\[
\begin{aligned}
d(Q_-^{\alpha\xi}\circ J)
&=J^*\iota_{X_{\alpha\xi}^-}\Omega_-\\
&=\iota_{X_\xi^+}J^*\Omega_-\\
&=-\iota_{X_\xi^+}\Omega_+\\
&=-dQ_+^\xi.
\end{aligned}
\]

Therefore, after fixing the additive constants on the common vacuum,

\[
\boxed{
Q_-^{\alpha\xi}\circ J=-Q_+^\xi.
}
\]

Equivalently, in coadjoint notation,

\[
\boxed{
\mu_-\circ J=-\alpha^*\mu_+.
}
\]

**Status:** `PROVED_HERE`.

---

## 3. Direct collision with the JSG grading

Apply Section 2 to `alpha_PT`.

For translations,

\[
\alpha_{PT}(P)=-P.
\]

The anti-symplectic prefactor supplies a second minus, so the intrinsic Poincare momentum is **even**:

\[
\boxed{P_-^{\rm intr}\circ J=+P_+^{\rm intr}.}
\]

For Lorentz generators,

\[
\alpha_{PT}(J)=+J,
\]

so the intrinsic Lorentz charge is **odd**:

\[
\boxed{J_-^{\rm intr}\circ J=-J_+^{\rm intr}.}
\]

This is exactly the opposite of the JSG coadjoint grading

\[
P\mapsto-P,
\qquad
J\mapsto+J.
\]

Therefore the package

\[
\boxed{
\text{intrinsic anti-symplectic deck}
+\text{geometric PT automorphism}
+\text{JSG charges = ordinary intrinsic Poincare moment map}
}
\]

is inconsistent.

**Status:** `REFUTED` for this identification.

This is a sharper statement than the earlier hard/soft sign observations: it already appears on the finite-dimensional asymptotic Poincare charge block.

---

## 4. Why this is not a contradiction with ordinary time reversal

For ordinary classical time reversal, an anti-symplectic map leaves the positive Hamiltonian energy invariant while reversing the direction of the Hamiltonian vector field. The even intrinsic energy found above is therefore the standard behavior of time reversal.

**Status:** `KNOWN_THEOREM` / standard Hamiltonian time-reversal structure.

The JSG rule `P^0 -> -P^0` is not the ordinary intrinsic time-reversal transformation of a positive-energy Hamiltonian moment map. It is an oriented/coadjoint sheet grading.

**Status:** `PROVED_HERE` as a distinction between the two transformation laws, using `SOURCE_JANUS` for the JSG rule.

---

## 5. Minimal orientation twist

The Janus/topological picture gives the two sheets opposite time orientations. Use this as an explicit orientation character in the covariant/canonical symplectic form.

Let

\[
\Omega_-^{\rm own}
\]

be the ordinary intrinsic symplectic form defined using the minus sheet's own future orientation.

Define instead the **parent-oriented** comparison form

\[
\boxed{
\Omega_-^{\rm par}:=-\Omega_-^{\rm own}.
}
\]

On the plus sheet take

\[
\Omega_+^{\rm par}:=\Omega_+^{\rm own}.
\]

**Status:** `PROVED_HERE` as a definition; the geometric motivation from opposite sheet orientations is compatible with `SOURCE_JANUS`, but the present symplectic implementation is our completion proposal.

If the cross-time deck is anti-symplectic for the two intrinsic forms,

\[
J^*\Omega_-^{\rm own}=-\Omega_+^{\rm own},
\]

then relative to the parent-oriented forms

\[
\boxed{
J^*\Omega_-^{\rm par}=+\Omega_+^{\rm par}.
}
\]

Thus the same geometric sheet map is **symplectic as a map between parent-oriented phase spaces**.

**Status:** `PROVED_HERE`.

---

## 6. Parent-oriented moment maps reproduce the JSG grading exactly

Let `Q_-^{par}` be the moment map for the target Poincare action with respect to `Omega_-^{par}`. Since

\[
\Omega_-^{par}=-\Omega_-^{own},
\]

for the same geometric vector field,

\[
\boxed{Q_-^{par,\xi}=-Q_-^{own,\xi}}
\]

up to the same zero normalization.

**Status:** `PROVED_HERE`.

Because `J` is symplectic relative to the parent-oriented forms and intertwines `alpha_PT`,

\[
\boxed{
Q_-^{par,\alpha\xi}\circ J=Q_+^{par,\xi}.
}
\]

Equivalently,

\[
\boxed{
\mu_-^{par}\circ J=\alpha_{PT}^*\mu_+^{par}.
}
\]

Therefore

\[
\boxed{
P_-^{par}\circ J=-P_+^{par},
\qquad
J_-^{par}\circ J=+J_+^{par}.
}
\]

This is exactly the JSG grading.

**Status:** `PROVED_HERE` as the orientation-twisted canonical realization of the `SOURCE_JANUS` grading.

No additional local degree of freedom is introduced: the extra datum is the already-required sheet orientation character.

---

## 7. Intrinsic positive-energy dynamics and parent-oriented negative charge are different notions

The preceding construction permits two simultaneously useful charge conventions on the minus sheet:

\[
\boxed{
\mu_-^{own}
}
\]

for own-future Hamiltonian dynamics, and

\[
\boxed{
\mu_-^{par}=-\mu_-^{own}
}
\]

for parent-oriented/JSG comparison.

This distinction is purely orientation bookkeeping at the level of the symplectic form and moment map.

**Status:** `PROVED_HERE`.

It explains how a parent-oriented charge can carry the Janus/JSG negative sign without inserting a negative kinetic term into the local matter or graviton Hamiltonian.

**Status:** `PROVED_HERE` as sign bookkeeping; positivity/boundedness of the complete nonlinear own-future Hamiltonian remains `CONJECTURE` / open.

---

## 8. Check against a cross-time future generator

Let `T_+` denote the plus-sheet future time-translation generator. Because the deck reverses time orientation, its pushforward `alpha_PT(T_+)` is past-directed relative to the minus sheet's own future generator. Write

\[
\boxed{
T_-^{own}=-\alpha_{PT}(T_+).
}
\]

**Status:** `PROVED_HERE` as the definition of opposite own-future orientation under the cross-time deck.

The parent-oriented/JSG charge obeys

\[
Q_-^{par,\alpha T_+}(Jx)=Q_+^{par,T_+}(x).
\]

Hence

\[
Q_-^{par,T_-^{own}}(Jx)
=-Q_+^{par,T_+}(x).
\]

But the intrinsic minus-sheet moment map has the opposite symplectic orientation,

\[
Q_-^{own,T_-^{own}}
=-Q_-^{par,T_-^{own}},
\]

so

\[
\boxed{
Q_-^{own,T_-^{own}}(Jx)
=Q_+^{own,T_+}(x).
}
\]

Thus the own-future energies of the paired states have the same sign/magnitude even though the parent-oriented JSG energy component is sign-reversed.

**Status:** `PROVED_HERE` within the orientation-twisted moment-map conventions.

This is the cleanest classical realization so far of the slogan

\[
\boxed{
\text{positive own-future energy}
\quad+\quad
\text{negative parent-oriented Janus charge}.
}
\]

---

## 9. Consequence for the 2PM common radiative mass tail

The York/Lichnerowicz hard-radiative reconstruction generically produces a common even second-order metric response. Under asymptotically flat boundary conditions this includes the usual nonlinear energy/backreaction tail.

**Status:** prior `PROVED_HERE` for the common 2PM reconstruction; the detailed global ADM coefficient depends on boundary conditions.

A common even metric tail does **not by itself** contradict the JSG rule `P^0 odd`, because the JSG quantity in the orientation-twisted realization is the **parent-oriented moment map**, not simply the sign of the common local metric coefficient in a single folded coordinate chart.

**Status:** `PROVED_HERE` as a logical non-contradiction.

However this does not yet prove that the exact ADM/Bondi charges of every nonlinear Janus readout have the required relation. The full boundary calculation remains open.

**Status:** `CONJECTURE` for the global ADM/Bondi completion.

---

## 10. Relation to the Kerr benchmark

The existing Kerr benchmark realizes

\[
(M,J)\mapsto(-M,+J)
\]

under the sheet/fold map in the chosen folded coordinates.

**Status:** prior `PROVED_HERE` / source-matched benchmark.

The orientation-twisted charge theorem explains the **charge grading**, but it does not by itself derive the exact Kerr coordinate parameter map. In a two-ended geometry the relation between

- the sign of the coefficient called `M` in a folded chart,
- the natural outward orientation of each asymptotic end,
- and the Hamiltonian charge associated with each end

must be checked explicitly.

**Status:** `PROVED_HERE` as a scope distinction.

Therefore the next boundary test should compute the ADM surface term on both ends with all spatial/time orientation conventions made explicit rather than inferring the answer from the folded metric coefficient alone.

---

## 11. Correction to recent blanket moment-map language

Recent notes used the useful identity

\[
\mu_{\alpha u}\circ J=-\mu_u
\]

for an anti-symplectic `J`.

This identity is correct for the **intrinsic** symplectic forms. But when comparing Janus/JSG charges between oppositely oriented sheets, the project must use the parent-oriented form on the minus sheet, for which the same geometric deck is symplectic and the comparison law is instead

\[
\boxed{
\mu_{\alpha u}^{par}\circ J=+\mu_u^{par}.
}
\]

**Status:** `PROVED_HERE`.

Thus phrases such as “all constraints/charges are sheet-odd” are too coarse. Their apparent parity depends on

1. the automorphism `alpha` acting on the generator;
2. whether one uses intrinsic or parent-oriented symplectic orientation.

**Status:** `PROVED_HERE`.

The local gauge-flow results remain valid after this refinement; the asymptotic JSG charge block specifically requires the orientation-aware convention.

---

## 12. New precise no-go and minimal escape

### Refuted class

\[
\boxed{
\text{one intrinsic anti-symplectic PT deck}
+\text{standard intrinsic Poincare moment maps on both sheets}
+\text{JSG }(P\text{ odd},J\text{ even})
}
\]

is `REFUTED`.

The intrinsic moment map necessarily gives the opposite grading.

### Minimal surviving class

\[
\boxed{
\text{intrinsic anti-symplectic cross-time deck}
+\text{opposite sheet orientation}
+\text{parent-oriented minus symplectic form}
}
\]

gives a symplectic comparison map and reproduces the JSG coadjoint grading exactly.

**Status:** `PROVED_HERE` algebraically; global ADM/Bondi realization remains `CONJECTURE`.

---

## 13. Strategic consequence

The remaining boundary problem is now highly concrete.

Do not ask merely whether the mass parameter “changes sign.” Instead compute, on an explicit two-ended asymptotically flat benchmark,

\[
\boxed{
\Omega_\pm^{own},\quad
\Omega_\pm^{par},\quad
H_\pm^{own}[\xi],\quad
H_\pm^{par}[\xi]
}
\]

including the orientations of the Cauchy slice and the asymptotic 2-sphere.

The decisive check is whether the same geometric deck simultaneously gives

\[
\boxed{
P^{par}_-=-P^{par}_+,
\qquad
J^{par}_-=+J^{par}_+,
}
\]

while the own-future Hamiltonians retain the desired classical sign and the metric readouts reproduce the already-tested Schwarzschild/Kerr mapping.

If that explicit boundary calculation fails, the minimal orientation-twist escape is dead. If it passes, the JSG grading is no longer a separate obstruction and becomes a boundary orientation theorem of the one-phase-space construction.