# Moment-map anti-symplectic sign theorem: no uniform lift of the JSG charge grading, and the graded repair

**Date:** 2026-09-01

## Purpose

The asymptotic charge analysis has now isolated a clean finite-dimensional target:

\[
\boxed{\Gamma_{JSG}:\quad P^\mu\mapsto-P^\mu,\qquad J^{\mu\nu}\mapsto+J^{\mu\nu}.}
\]

The hard cross-Moller deck, however, is anti-symplectic on the reduced radiative block. The next question is therefore sharper than “can one lift the charge map?”:

> Can a single anti-symplectic Poincare-equivariant phase-space map induce the JSG coadjoint grading on the Hamiltonian Poincare moment map?

The answer is **no**. There is an unavoidable extra minus sign for moment maps under an anti-symplectic intertwiner. For the spacetime PT automorphism, this produces precisely the *opposite* charge parity: `P even / J odd`.

This is not a no-go for the current Born-Janus architecture, because the architecture already allows the physical readout to have different symplectic characters on different blocks. It is a no-go for the stronger hypothesis that the entire physical asymptotic deck is one anti-symplectomorphism of a single Hamiltonian Poincare phase space.

The minimal surviving structure is therefore forced to be **graded**:

- Poincare/coadjoint charge block: symplectic/Poisson under the JSG/PT automorphism;
- hard radiative Moller fiber: anti-symplectic;
- soft/forced blocks: their already-derived separate characters.

This note turns the earlier empirical hard/soft sign split into a moment-map theorem.

This is our completion analysis, not `SOURCE_JANUS` except for the target JSG grading.

---

## 1. Standard Hamiltonian input

Let `(M_+,Omega_+)` and `(M_-,Omega_-)` be Hamiltonian `G`-spaces with Lie algebra `g`. For each `xi in g`, let the infinitesimal action be `xi_+` and `xi_-`, with moment maps

\[
\mu_\pm:M_\pm\to\mathfrak g^*
\]

in the convention

\[
\boxed{d\langle\mu_\pm,\xi\rangle=\iota_{\xi_\pm}\Omega_\pm.}
\]

**Status:** `KNOWN_THEOREM` / definition of a Hamiltonian group action.

For equivariant moment maps, the components reproduce the Lie algebra under the Poisson bracket.

**Status:** `KNOWN_THEOREM`.

Primary standard reference for the anti-symplectic compatibility pattern:

- L. O'Shea and R. Sjamaar, *Moment maps and Riemannian symmetric pairs*, Math. Ann. 317 (2000) 415-457, arXiv:math/9902059.

In their compatible real-structure setting, an anti-symplectic involution intertwining a group involution induces a **minus-twisted** transformation of the moment map. The theorem below is the elementary two-space differential version needed here.

---

## 2. General cross-space sign theorem

Let

\[
J:M_+\to M_-
\]

be a diffeomorphism satisfying

\[
\boxed{J^*\Omega_-=\varepsilon\,\Omega_+,\qquad \varepsilon=\pm1.}
\]

Let

\[
\alpha:\mathfrak g\to\mathfrak g
\]

be a Lie-algebra automorphism such that the symmetry vector fields intertwine:

\[
\boxed{J_*\xi_+=(\alpha\xi)_-.}
\]

Then

\[
\begin{aligned}
d\big(\langle\mu_-,\alpha\xi\rangle\circ J\big)
&=J^*d\langle\mu_-,\alpha\xi\rangle\\
&=J^*\iota_{(\alpha\xi)_-}\Omega_-\\
&=\iota_{\xi_+}J^*\Omega_-\\
&=\varepsilon\,\iota_{\xi_+}\Omega_+\\
&=\varepsilon\,d\langle\mu_+,\xi\rangle.
\end{aligned}
\]

Hence

\[
\boxed{
\langle\mu_-\circ J,\alpha\xi\rangle
=\varepsilon\langle\mu_+,\xi\rangle+c_\xi,
}
\]

where `c_xi` is constant on each connected component.

Equivalently,

\[
\boxed{
\mu_-\circ J
=\varepsilon\,\alpha^{-*}\mu_+ + c,
}
\]

with `alpha^{-*}:=(alpha^{-1})^*`.

**Status:** `PROVED_HERE`.

For an anti-symplectic map,

\[
\boxed{
\mu_-\circ J
=-\alpha^{-*}\mu_+ + c.
}
\]

**Status:** `PROVED_HERE`.

This is the precise extra minus sign that must be tracked. It is not a convention-dependent “orientation factor” that may be assigned separately to selected generators; it follows from one common symplectic form and one Hamiltonian moment map.

**Status:** `PROVED_HERE`.

---

## 3. The constant ambiguity vanishes for Poincare

A moment map can in general be shifted by a coadjoint-invariant constant.

For the Poincare algebra

\[
\mathfrak{iso}(1,3)=\mathbb R^{1,3}\rtimes\mathfrak{so}(1,3),
\]

there is no nonzero covector invariant under the full coadjoint action.

To see this, write a covector schematically as `(p_mu,j_munu)`.

- Lorentz invariance forces `p_mu=0`, since no nonzero Lorentz vector is invariant.
- With `p=0`, Lorentz invariance also forces `j_munu=0`, since no nonzero antisymmetric rank-two Lorentz tensor is invariant under the full Lorentz group.

Thus

\[
\boxed{(\mathfrak{iso}(1,3)^*)^{ISO(1,3)}=\{0\}.}
\]

**Status:** `PROVED_HERE`.

Therefore the Poincare moment-map relation has no useful additive escape:

\[
\boxed{
\mu_-\circ J
=\varepsilon\alpha^{-*}\mu_+.
}
\]

**Status:** `PROVED_HERE`.

---

## 4. Apply the theorem to spacetime PT

The spacetime PT/deck pushforward on Poincare generators is

\[
\boxed{
\alpha_{PT}(P_\mu)=-P_\mu,
\qquad
\alpha_{PT}(J_{\mu\nu})=+J_{\mu\nu}.
}
\]

**Status:** prior `PROVED_HERE` geometrically; the same finite grading is `SOURCE_JANUS` on the JSG side.

Because `alpha_PT` is involutive, the dual has the same block signs.

### Symplectic case

If

\[
J^*\Omega_-=+\Omega_+,
\]

then

\[
\mu_-\circ J=+\alpha_{PT}^{-*}\mu_+,
\]

so

\[
\boxed{P\mapsto-P,\qquad J\mapsto+J.}
\]

**Status:** `PROVED_HERE`.

Thus the JSG finite charge grading is naturally **symplectic/Poisson** on its Poincare moment-map carrier.

**Status:** `PROVED_HERE`.

### Anti-symplectic case

If instead

\[
J^*\Omega_-=-\Omega_+,
\]

then

\[
\mu_-\circ J=-\alpha_{PT}^{-*}\mu_+.
\]

Therefore

\[
\boxed{P\mapsto+P,\qquad J\mapsto-J.}
\]

**Status:** `PROVED_HERE`.

This is exactly the opposite of the required JSG grading.

---

## 5. Main no-go

The package

\[
\boxed{
\begin{array}{l}
\text{one nondegenerate Hamiltonian Poincare phase space},\\
\text{one anti-symplectic physical sheet map},\\
\text{Poincare equivariance under the spacetime PT automorphism},\\
\text{ordinary Hamiltonian moment-map charges},\\
P\text{ odd and }J\text{ even}
\end{array}
}
\]

is inconsistent.

Indeed the first four assumptions force

\[
P\text{ even},\qquad J\text{ odd}.
\]

Hence

\[
\boxed{
\text{uniform anti-symplectic Poincare-equivariant lift of the JSG moment-map grading}
}
\]

is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `REFUTED`.

This is a strictly classical Hamiltonian no-go. It does not use QFT, spectral positivity, Weinberg's soft theorem, or the five-graviton normal-form obstruction.

---

## 6. No alternative Poincare automorphism fixes the sign

Could one keep the map anti-symplectic but choose a different Lie-algebra automorphism `alpha` so that

\[
-\alpha^{-*}=\Gamma_{JSG}
\]

on charges?

This would require, on the corresponding algebra splitting,

\[
\boxed{
\alpha(P)=+P,
\qquad
\alpha(J)=-J
}
\]

up to dual identification.

But the translation algebra is the radical/maximal abelian ideal of the Poincare algebra, so any automorphism preserves it and induces an automorphism of the quotient

\[
\mathfrak{iso}(1,3)/\mathbb R^{1,3}\simeq\mathfrak{so}(1,3).
\]

The required induced map on the Lorentz quotient would be

\[
X\mapsto-X.
\]

For a nonabelian Lie algebra this is not an automorphism:

\[
[-X,-Y]=[X,Y],
\]

while

\[
-([X,Y])\neq[X,Y]
\]

for generic `X,Y`.

Therefore no Poincare automorphism supplies the missing sign.

\[
\boxed{
\nexists\alpha\in\operatorname{Aut}(\mathfrak{iso}(1,3))
\text{ with }-\alpha^{-*}=\Gamma_{JSG}.
}
\]

**Status:** `PROVED_HERE`.

Thus the obstruction is not an artifact of having chosen the wrong discrete Poincare automorphism.

---

## 7. Why a blanket orientation sign does not solve it

One may formally replace the target symplectic form by

\[
\widetilde\Omega_-:=-\Omega_-.
\]

Then an anti-symplectic `J` becomes symplectic relative to `tilde Omega_-`. But the Hamiltonian moment map for the same target symmetry vector fields also changes sign:

\[
\boxed{\widetilde\mu_-=-\mu_-}
\]

up to the nonexistent Poincare invariant constant.

**Status:** `PROVED_HERE`.

Therefore this operation is merely a uniform redefinition of all target Hamiltonian charges. It cannot selectively preserve the already-established physical metric grading `(P odd,J even)` without reintroducing the previously identified double-sign/orientation problem.

**Status:** `PROVED_HERE`.

This is the moment-map version of the project's earlier `blanket orientation minus` no-go.

---

## 8. Consequence for the hard Moller deck

The hard cross-Moller map satisfies

\[
\boxed{J_h^*\Omega_h=-\Omega_h.}
\]

**Status:** prior `PROVED_HERE`.

Therefore the **same** anti-symplectic block cannot also be the Hamiltonian carrier of the JSG Poincare moment map with `P odd/J even` under ordinary PT equivariance.

**Status:** `PROVED_HERE`.

This does not invalidate the hard Moller construction. It says that the Poincare charge block cannot be folded into that hard anti-symplectic block as if the full asymptotic phase space had one scalar symplectic character.

**Status:** `PROVED_HERE`.

This is exactly consistent with the already-proved hard/soft/canonical sign mismatch.

---

## 9. The charge block is naturally symplectic

The JSG map

\[
\Gamma_{JSG}(P,J)=(-P,+J)
\]

is a Lie-algebra automorphism / coadjoint Poisson automorphism on the finite Poincare charge space.

**Status:** prior `PROVED_HERE`.

For a coadjoint orbit `O_mu` equipped with the Kirillov-Kostant-Souriau form `omega_KKS`, a Lie-algebra automorphism maps coadjoint orbits symplectically to the corresponding transformed orbits:

\[
\boxed{
\Gamma_{JSG}^*\omega_{KKS,\Gamma\mu}
=+\omega_{KKS,\mu}.
}
\]

**Status:** `KNOWN_THEOREM` for coadjoint orbits + `PROVED_HERE` application.

Because `P->-P` may exchange positive- and negative-time-orientation components, the natural object is generally a **paired union of coadjoint orbits**, not necessarily one connected proper-orthochronous orbit.

**Status:** `PROVED_HERE`.

This is a classical charge-space statement only; no common-time negative-energy Hilbert-space interpretation is being asserted.

---

## 10. Minimal graded asymptotic geometry

The preceding results force the asymptotic deck to have at least two different symplectic characters:

\[
\boxed{
\begin{array}{c|c}
\text{block} & \text{deck character}\\
\hline
\text{Poincare/coadjoint charge block} & +1\\
\text{hard radiative Moller block} & -1
\end{array}}
\]

with the soft/Goldstone/forced blocks carrying the separate characters already derived earlier.

**Status:** `PROVED_HERE` for the necessity of the first two signs.

Thus there is no globally meaningful scalar

\[
\varepsilon\in\{+1,-1\}
\]

such that

\[
J^*\Omega=\varepsilon\Omega
\]

on the full physical asymptotic data while retaining both the hard Moller fold and JSG Poincare grading.

**Status:** `PROVED_HERE`.

The correct object is an **operator-valued / graded symplectic character**.

**Status:** `PROVED_HERE` as the mathematical necessity; the full global realization remains `CONJECTURE`.

---

## 11. Local model by charge reduction / symplectic slices

A clean way to formulate the surviving geometry is to organize the physical phase space by the Poincare moment map

\[
\mu:\mathcal P\to\mathfrak{iso}(1,3)^*.
\]

At a regular charge value `lambda`, the level set

\[
\mu^{-1}(\lambda)
\]

is not itself generically symplectic. After quotient by the stabilizer action, the Marsden-Weinstein reduced space

\[
\boxed{
\mathcal R_\lambda
=\mu^{-1}(\lambda)/G_\lambda
}
\]

carries the reduced symplectic form under the standard regularity assumptions.

**Status:** `KNOWN_THEOREM` in finite-dimensional Hamiltonian reduction; field-theoretic asymptotic implementation is conditional.

The candidate Janus structure is then

\[
\boxed{
J_\lambda:\mathcal R_\lambda
\longrightarrow
\mathcal R_{\Gamma_{JSG}\lambda},
}
\]

with

\[
\boxed{J_\lambda^*\Omega_{\Gamma\lambda}=-\Omega_\lambda.}
\]

**Status:** `CONJECTURE` as the nonlinear GR/Moller realization; this is the minimal target selected by the no-go above.

The charge itself transforms separately by

\[
\boxed{\lambda\mapsto\Gamma_{JSG}\lambda.}
\]

No contradiction with the anti-symplectic moment-map theorem remains because the Hamiltonian Poincare orbit directions have been separated before imposing the hard anti-symplectic relation.

**Status:** `PROVED_HERE` as the logical escape from the theorem.

This is not the introduction of a new field. It is a decomposition/reduction of the already-existing asymptotic gravitational data.

**Status:** `PROVED_HERE` as a degree-of-freedom statement at the level of the proposed geometry.

---

## 12. Relation to the earlier graded graph form

The previous hard/soft pass introduced a formal mixed product form for which the full graph becomes Lagrangian by choosing opposite product signs on blocks of opposite symplectic character.

The present theorem explains why such a graded sign is not merely an algebraic trick.

For the charge orbit and hard reduced fiber, the natural doubled form has schematic structure

\[
\boxed{
\Omega_{gr}
=
(-\omega_{KKS,+}+\omega_{KKS,-})
+\
(\Omega_{h,+}+\Omega_{h,-}),
}
\]

where the first line is the standard graph form for a **symplectic** charge map and the second is the graph form for an **anti-symplectic** hard map.

On the graph of

\[
(\lambda,a)\mapsto(\Gamma\lambda,J_\lambda a),
\]

the two pullbacks vanish separately.

**Status:** `PROVED_HERE`.

Thus the earlier mixed-sign Lagrangian graph obtains a direct physical interpretation:

\[
\boxed{
\text{symplectic coadjoint base}
+\text{anti-symplectic hard fiber}.
}
\]

**Status:** `PROVED_HERE` locally/formally.

---

## 13. What this says about a metric/history lift

The phrase

\[
\text{“lift the JSG charge deck to the Moller phase space”}
\]

must now be sharpened.

### Too strong — refuted target

A single map

\[
J:\mathcal P_{full}\to\mathcal P_{full}
\]

that is simultaneously

- anti-symplectic on one full nondegenerate form;
- Poincare-equivariant;
- and induces `P odd/J even` as its ordinary moment-map action

is `REFUTED`.

### Surviving target

A physical metric/history readout may still exist as a **noncanonical graded map** on the full parent data, whose restriction to the reduced radiative slice is anti-symplectic while its induced map on the Poincare charge quotient is symplectic/Poisson.

**Status:** `CONJECTURE` for existence; `PROVED_HERE` that this is the minimal class not excluded by the sign theorem.

The readout need not preserve the full parent symplectic form. The action principle uses its Jacobian in the chain rule; global canonicity of the physical readout was never required by the one-parent action.

**Status:** `PROVED_HERE` as an architecture distinction.

---

## 14. Kerr interpretation

For a stationary Kerr charge state,

\[
\lambda=(M,J,\ldots),
\]

the charge-base map is

\[
\boxed{(M,J)\mapsto(-M,+J).}
\]

**Status:** `SOURCE_JANUS` target + prior `PROVED_HERE` benchmark compatibility.

Radiative perturbations around the paired stationary backgrounds belong to the hard reduced fibers and are mapped anti-symplectically by the Moller-type fold.

**Status:** `CONJECTURE` nonlinearly around exact Kerr; hard perturbative flat-space analogue is `PROVED_HERE`.

Thus stationary charges and radiative perturbations are predicted to have opposite symplectic characters under the same global sheet readout.

**Status:** `PROVED_HERE` as a necessary consequence if both established blocks are retained.

This is not a contradiction; it is precisely the graded architecture selected above.

---

## 15. Revised falsifier

The next lift problem is no longer

\[
\boxed{
\text{find one anti-symplectomorphism realizing everything}
}
\]

because that target has now been refuted.

The correct falsifiable question is

\[
\boxed{
\text{Does the nonlinear GR/Moller history space admit a Poincare-moment-map stratification}\
\text{for which }J_\lambda:\mathcal R_\lambda\to\mathcal R_{\Gamma\lambda}
\text{ is anti-symplectic and Diff-equivariant?}
}
\]

**Status:** `CONJECTURE` / open.

A failure of this reduced-slice construction -- for example because the Moller map does not descend to the charge-reduced quotient, or because a physical zero-boundary mode appears in the reduction -- would be a sharp classical no-go.

**Status:** `PROVED_HERE` as a falsifier statement.

---

## 16. Main conclusions

1. **`PROVED_HERE`**: for a symmetry-intertwining map with `J^*Omega_-=epsilon Omega_+`, moment maps transform as
   \[
   \mu_-\circ J=\epsilon\,\alpha^{-*}\mu_++c.
   \]
2. **`PROVED_HERE`**: Poincare admits no nonzero invariant moment-map shift `c`.
3. **`REFUTED`**: a single anti-symplectic Poincare-equivariant map can induce the JSG grading `P odd/J even` on an ordinary Hamiltonian Poincare moment map.
4. **`PROVED_HERE`**: with the actual PT generator automorphism, anti-symplecticity instead forces `P even/J odd`.
5. **`PROVED_HERE`**: no alternative Poincare automorphism can repair this while retaining anti-symplecticity.
6. **`PROVED_HERE`**: the JSG finite charge map is naturally symplectic/Poisson on Poincare coadjoint orbits.
7. **`PROVED_HERE`**: the hard radiative Moller block and finite charge block must therefore have opposite symplectic characters.
8. **`CONJECTURE`**: the minimal global completion is a graded/symplectic-slice or charge-reduced fibration in which the charge base transforms by `Gamma_JSG` and the hard reduced fibers transform anti-symplectically.

This is a significant narrowing of the classical completion: the mixed symplectic character is no longer merely tolerated. It is **forced** by Hamiltonian moment-map geometry if the JSG charge grading and hard Moller fold are both retained.