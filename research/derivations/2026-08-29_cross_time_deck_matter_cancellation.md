# Cross-time deck, matter exchange, and exact cancellation of the matter transport defect

**Date:** 2026-08-29

This pass attacks the matter-coupled transported-readout problem directly. The key point is that the difficulty depends on how the sheet involution is represented on Cauchy data.

A same-slice transported anti-symplectic involution generically becomes matter-dependent under the interacting flow. By contrast, an **orientation-reversing cross-time deck** that exchanges the two matter sectors has an exact algebraic cancellation: the matter Hamiltonian drops out of the deck-transport defect. This is the first clean matter-coupled mechanism found that preserves a gravitational-only sheet map.

All statuses follow the project convention.

---

## 1. Full reduced phase space

Take

\[
\mathcal P
=\mathcal P_G\times\mathcal P_{m,+}\times\mathcal P_{m,-},
\]

with

\[
\Omega=\Omega_G+\Omega_{m,+}+\Omega_{m,-}.
\]

Let the two matter sectors have the same local matter model, but independent Cauchy data. This does **not** identify their states.

Let `Theta_m` be the ordinary time-reversal map of one matter sector, assumed anti-symplectic and Hamiltonian invariant:

\[
\Theta_m^*\Omega_m=-\Omega_m,
\qquad
H_m[g]\circ\Theta_m=H_m[g].
\]

For a real Klein-Gordon field this is the usual `phi -> phi`, `pi -> -pi` action on Cauchy data.

**Status:** `KNOWN_THEOREM` for standard time-reversal-invariant classical matter; extension to intrinsically T-violating matter is not assumed.

---

## 2. Matter-sector sheet exchange

Define

\[
\boxed{
S_m(m_+,m_-)
=(\Theta_m m_-,\Theta_m m_+).
}
\]

Then

\[
\boxed{S_m^2=I}
\]

and

\[
\boxed{S_m^*(\Omega_{m,+}+\Omega_{m,-})
=-(\Omega_{m,+}+\Omega_{m,-}).}
\]

**Status:** `PROVED_HERE`.

The sectors remain independent: `S_m` is a map of the state space, not a constraint `m_+=m_-`.

---

## 3. Same-slice gravitational fold

At a reference slice, let

\[
R_0:\mathcal P_G\to\mathcal P_G
\]

be an anti-symplectic involution with physical tangent

\[
D R_0(\delta Q,\delta P)=(-\delta Q,+\delta P)
\]

at the common vacuum.

The full reference sheet map is

\[
\boxed{J_0=R_0\times S_m.}
\]

Since both factors are anti-symplectic,

\[
\boxed{J_0^*\Omega=-\Omega.}
\]

**Status:** `PROVED_HERE`.

---

## 4. Why equal-time conjugation is bad with matter

Suppose one insists that at every coordinate time `t` there is a same-slice involution

\[
J_t^2=I
\]

obtained by ordinary conjugation with the full interacting symplectic flow,

\[
J_t=\Phi_t J_0\Phi_t^{-1}.
\]

This preserves involutivity and anti-symplecticity. Its infinitesimal evolution is

\[
\boxed{
\partial_tJ_t
=X_H\circ J_t-DJ_t\,X_H.
}
\]

For an anti-symplectic `J` and a `J`-invariant Hamiltonian block `H_a`,

\[
DJ\,X_{H_a}=-X_{H_a}\circ J.
\]

Hence that block contributes

\[
\boxed{2X_{H_a}\circ J}
\]

to the equal-time conjugation velocity.

The matter Hamiltonian does gravitate, so its Hamiltonian vector field has a nonzero gravitational component whenever the matter stress is nonzero. Therefore the gravitational component of `J_t` generically acquires dependence on the matter state.

Thus a same-slice exact transport by the full interacting flow is generically incompatible with the strict architecture

\[
\boxed{g_\pm=g_\pm[z]\ \text{with }z\in\mathcal P_G\text{ only}.}
\]

**Status:** `PROVED_HERE` under the stated same-slice conjugation prescription and nonzero matter backreaction.

### No-go statement

The package

\[
\boxed{
\text{same-slice involution}
+\text{full-flow conjugation}
+\text{anti-symplectic sheet map}
+\text{gravitational-only readout}
}
\]

is `REFUTED` generically once matter backreaction is nonzero.

This is not a no-go against all one-phase-space completions; it identifies the hypothesis that must change.

---

## 5. PT suggests the minimal change: map opposite-oriented slices

The JSG/deck input is PT-like: it reverses the time orientation rather than acting as a purely internal equal-time sign. Therefore the natural Cauchy representation is not necessarily

\[
J_t:\mathcal P_{\Sigma_t}\to\mathcal P_{\Sigma_t},
\]

but rather

\[
\boxed{
J_t:\mathcal P_{\Sigma_t}\to\mathcal P_{\Sigma_{-t}}.
}
\]

The involution law then becomes

\[
\boxed{J_{-t}\circ J_t=I,}
\]

not `J_t^2=I` on a single oriented slice.

**Status:** `PROVED_HERE` as the correct algebraic form of an involution that reverses the slice label; identifying this with the physical Janus deck globally remains `CONJECTURE`.

This distinction was hidden by the earlier same-slice folding notation.

---

## 6. Cross-time Born-Janus Hamiltonian family

Let the gravitational part of the cross-time deck be

\[
R_t:\mathcal P_{G,t}\to\mathcal P_{G,-t},
\qquad
R_{-t}R_t=I.
\]

Define at slice `t`

\[
\boxed{
H_t
=H_G[z]
+M(E_t[z],m_+)
+M(E_{-t}[R_tz],m_-),
}
\]

where `M(g,m)` is the standard matter Hamiltonian in metric readout `g`.

The full cross-time deck is

\[
\boxed{
J_t(z,m_+,m_-)
=(R_tz,\Theta_m m_-,\Theta_m m_+).
}
\]

**Status:** `CONJECTURE` as the reduced Born-Janus dynamical ansatz; the identities below are exact consequences of it.

---

## 7. Exact matter exchange identity

Evaluate the Hamiltonian at the opposite slice on the deck-transformed state:

\[
H_{-t}(J_tx)
=H_G[R_tz]
+M(E_{-t}[R_tz],\Theta_m m_-)
+M(E_t[R_{-t}R_tz],\Theta_m m_+).
\]

Using

\[
R_{-t}R_t=I
\]

and matter time-reversal invariance,

\[
M(g,\Theta_m m)=M(g,m),
\]

we obtain

\[
\boxed{
H_{-t}\circ J_t-H_t
=H_G\circ R_t-H_G.
}
\]

All matter terms cancel **exactly**, to all nonlinear orders in the matter Hamiltonians and readout dependence.

**Status:** `PROVED_HERE`.

This is the central result of the pass.

---

## 8. Cross-time reversing transport equation

For an anti-symplectic map between the two oriented phase spaces,

\[
(J_t)_*X_{H_t}
=-X_{H_t\circ J_t^{-1}}.
\]

The correct cross-time covariance condition is

\[
\boxed{
\partial_tJ_t
+DJ_t\,X_{H_t}
=-X_{H_{-t}}\circ J_t.
}
\]

The minus sign is the derivative of the target slice label `-t`.

Substituting anti-symplecticity gives

\[
\boxed{
\partial_tJ_t
=X_{H_t\circ J_t^{-1}-H_{-t}}\circ J_t.
}
\]

By the exact identity of the previous section, the Hamiltonian difference is purely gravitational. Therefore

\[
\boxed{
\partial_tJ_t
\text{ has no independent matter-sector driving term.}
}
\]

Equivalently, the required transport of the gravitational sheet relation is controlled by the pure-gravity failure of `R_t` to be a stationary reversing symmetry; the two matter sectors exchange exactly under the deck.

**Status:** `PROVED_HERE` under the cross-time ansatz and time-reversal-invariant identical matter dynamics.

---

## 9. Consequence for the one-phase-space claim

The previous concern was that matter backreaction would force

\[
R=R[z,m_+,m_-]
\]

and thus destroy the strict gravitational readout architecture.

The cross-time exchange theorem shows that this is **not necessary** in the symmetric-matter case. One may consistently seek

\[
\boxed{R_t=R_t[z]\ \text{on the gravitational phase bundle only},}
\]

because the matter contribution to the reversing defect cancels by sector exchange.

**Status:** `PROVED_HERE` as an algebraic possibility; existence of a global covariant `R_t` remains `CONJECTURE`.

This is a materially stronger result than the previous generic coupled `(z,R)` equation.

---

## 10. Why this evades the five-graviton stationary no-go

If `R_t` were independent of `t`, the transport equation would reduce to the requirement that `R` be an exact reversing symmetry of nonlinear GR, which is precisely the hard-sector class already refuted by the nonzero five-graviton resonant term.

Allowing the cross-time map to evolve means that the symmetry defect

\[
H_G\circ R_t-H_G
\]

is absorbed into `partial_t R_t` rather than being required to vanish.

Therefore the five-graviton result does not disappear; it tells us

\[
\boxed{\partial_tR_t\neq0}
\]

generically beyond the orders where a stationary fold can be normalized.

**Status:** `PROVED_HERE` as the interpretation of the existing hard no-go in the transported construction.

---

## 11. York time gives a natural geometric slice label

In CMC reduction, the mean curvature/York-time variable is odd under reversal of the hypersurface normal:

\[
K\mapsto-K.
\]

Hence a PT/deck pairing naturally acts as

\[
\boxed{\tau_Y\mapsto-\tau_Y.}
\]

A maximal slice `tau_Y=0`, when it exists, is fixed by this reversal and is therefore a natural candidate for the reference slice on which the initial involution `R_0` is specified.

**Status:** `KNOWN_THEOREM` for the transformation of extrinsic curvature under normal reversal; `CONJECTURE` that a suitable global/unique maximal or CMC reference slice supplies the Born-Janus midpoint in the desired class of spacetimes.

This connects the cross-time deck directly to the York/CMC construction already surviving the 2PM constraint tests.

---

## 12. What remains unsolved

The matter-coupled local transport problem is now substantially reduced, but three hard issues remain:

1. **initial sheet-map selection:** derive `R_0` rather than choose an arbitrary radiative involution;
2. **global/covariant York pairing:** prove that the `tau <-> -tau` construction exists and is path/refoliation independent in the required spacetime class;
3. **non-T-invariant matter:** Standard Model CP/T violation means the simple `Theta_m` invariance assumption cannot be silently extrapolated to all realistic matter. One may need the JSG/CPT action on the full matter representation rather than bare time reversal.

The third item is important: this pass proves exact cancellation for identical classical T-reversal-invariant matter sectors (e.g. KG), not yet for the full Standard Model.

---

## 13. Strategic conclusion

The preferred reduced architecture is sharpened to

\[
\boxed{
\text{ONE gravitational phase space}
+\text{cross-time PT/deck }R_{-t}R_t=I
+\text{matter-sector exchange}
+\text{York/CMC slice pairing}
+\text{two independent matter states}.
}
\]

This removes the generic matter-dependence obstruction that afflicted equal-time conjugation, while preserving the Janus idea that the two sectors occupy opposite time orientations.

The next highest-value calculation is no longer an arbitrary matter benchmark. It is to build the **CMC/York cross-time transport equation explicitly to the first nonlinear order where `R_t` must depart from a stationary involution**, and check that its common 2PM term matches the already-derived York/Lichnerowicz correction without adding new Cauchy data.