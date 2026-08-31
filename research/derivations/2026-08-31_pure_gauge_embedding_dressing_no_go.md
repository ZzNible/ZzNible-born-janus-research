# Pure-gauge embedding dressing cannot remove a physical normal/HDA defect

**Date:** 2026-08-31

This pass tests the most conservative surviving escape after the pure-metric connection no-go:

\[
\boxed{
X^A(\sigma)\ \text{pure-gauge embedding/reference labels}
\;\Longrightarrow\;
\omega_X
\;\Longrightarrow\;
F_X(q).
}
\]

The question is whether a pure-gauge parametrized embedding can genuinely change the physical normal-equivariance/Maurer-Cartan obstruction, or whether it only changes the representative/section of the same reduced construction.

The result is a no-go for the latter possibility:

> If the embedding variables carry no target tensor, scale or other gauge-invariant structure and enter only by reparametrizing the spatial frame, then every Diff-equivariant readout is locally just a gauge dressing of a unitary-gauge readout. The physical projection of the normal-equivariance defect and of the Maurer-Cartan curvature is conjugated, not cancelled. Therefore a pure-gauge embedding alone cannot rescue a physical obstruction already present in unitary gauge.

Combined with the previous quadratic no-go for the full scale-free Euclidean pure-metric connection family, this closes the minimal “embedding labels only” rescue.

A surviving relational branch must therefore use genuine additional structure beyond labels: e.g. a target pairing/tensor, boundary data, Born/deck fiber structure, or another gauge-invariant relational object. Such structure need not be a propagating graviton, but it is not “pure gauge only” and must undergo a fresh constraint/DOF analysis.

All statuses follow the project vocabulary.

---

## 1. Extended configuration space and diagonal Diff action

Let

\[
\mathcal Q_{ext}=\mathrm{Met}(\Sigma)\times\mathrm{Emb}(\Sigma,\mathcal L),
\]

where the reference-label map

\[
X:\Sigma\to\mathcal L
\]

is locally invertible on the patch of interest.

Spatial diffeomorphisms act diagonally by pullback:

\[
\boxed{
(q,X)\mapsto(\varphi^*q,\varphi^*X),
}
\]

where for scalar labels `X^A`,

\[
(\varphi^*X)^A=X^A\circ\varphi.
\]

**Status:** `KNOWN_THEOREM` / standard parametrized-field-theory transformation law.

Assume the `X^A` are introduced only as gauge/reference labels, with no target metric, target connection, preferred scale, potential, or independent physical observable attached to `\mathcal L`.

**Status:** theorem hypothesis.

---

## 2. Local unitary gauge for invertible labels

Choose a fixed reference labeling

\[
X_0:\Sigma\to\mathcal L.
\]

On a patch where `X` and `X_0` are locally invertible and have the same image, there is a unique local diffeomorphism `phi_X` such that

\[
\boxed{
X=\phi_X^*X_0.
}
\]

**Status:** `PROVED_HERE` locally by invertibility of the label maps.

Define the relational/unitary-gauge metric

\[
\boxed{
\widehat q:=\phi_X^{-1*}q.
}
\]

Then

\[
(q,X)=\phi_X^*(\widehat q,X_0).
\]

**Status:** `PROVED_HERE`.

Thus the pure-label extended configuration space is locally a principal-Diff dressing of the unitary-gauge slice `X=X0`.

**Status:** `PROVED_HERE` locally on the free-action patch.

---

## 3. Dressing theorem for an equivariant metric readout

Let

\[
\mathscr F:\mathcal Q_{ext}\to\mathrm{Met}(\Sigma)
\]

be spatial-Diff equivariant:

\[
\boxed{
\mathscr F(\varphi^*q,\varphi^*X)
=\varphi^*\mathscr F(q,X).
}
\]

Define its unitary-gauge representative

\[
\boxed{
\widehat F(\widehat q):=\mathscr F(\widehat q,X_0).
}
\]

Using Section 2 and equivariance,

\[
\begin{aligned}
\mathscr F(q,X)
&=\mathscr F\bigl(\phi_X^*\widehat q,\phi_X^*X_0\bigr)\\
&=\phi_X^*\mathscr F(\widehat q,X_0).
\end{aligned}
\]

Therefore

\[
\boxed{
\mathscr F(q,X)
=\phi_X^*\widehat F(\phi_X^{-1*}q).
}
\]

**Status:** `PROVED_HERE`.

This is exact and local; no perturbative expansion is used.

Hence if `X` carries only gauge labels, its appearance in the readout can always be moved into a frame dressing around a unitary-gauge functional `Fhat`.

**Status:** `PROVED_HERE`.

---

## 4. Pure-label connection

For infinitesimal variations, the gauge action on the scalar labels is

\[
\delta_\xi X^A=\xi^i\partial_iX^A.
\]

If the Jacobian `E_i{}^A=\partial_iX^A` is invertible, the label sector alone defines the local right-inverse connection

\[
\boxed{
\omega_X(\delta X)^i=(E^{-1})^i{}_A\,\delta X^A.
}
\]

Up to the active/passive sign convention,

\[
\boxed{
\omega_X(\mathcal L_\xi X)=\xi.
}
\]

**Status:** `PROVED_HERE`.

Its horizontal condition is simply

\[
\boxed{\delta X=0.}
\]

**Status:** `PROVED_HERE`.

This connection is a perfectly valid gauge connection, but by itself it does not define a new map on the reduced metric degrees of freedom: that map is `Fhat` from Section 3.

**Status:** `PROVED_HERE`.

---

## 5. Change of embedding section changes vertical terms only

Let `s` and `s'` be two local choices of embedding/unitary-gauge section related by a field-dependent spatial diffeomorphism `g(q)`.

The corresponding representatives of the same equivariant readout satisfy

\[
\boxed{
F_{s'}=g^*\circ F_s\circ g^{-1*}.
}
\]

**Status:** `PROVED_HERE` from the dressing theorem.

Differentiating a field-dependent conjugation produces extra terms proportional to Lie derivatives generated by `delta g\,g^{-1}`.

Those terms are vertical in the spatial-Diff bundle.

**Status:** `PROVED_HERE`.

Therefore the class of the normal-equivariance defect in the quotient by spatial Diff is section-independent:

\[
\boxed{
[\mathfrak E_N(F_{s'})]
=g^*[\mathfrak E_N(F_s)].
}
\]

Here `[\cdot]` denotes the quotient/physical class modulo spatial-Diff (and, in first-order variables, modulo Gauss/frame gauge).

**Status:** `PROVED_HERE`.

In particular,

\[
\boxed{
P_{phys}\mathfrak E_N=0
}
\]

is invariant under a pure-gauge embedding/frame dressing.

**Status:** `PROVED_HERE`.

---

## 6. Maurer-Cartan curvature is likewise gauge-covariant

A connection one-form changed by a field-dependent gauge transformation obeys the standard law

\[
\omega'=\mathrm{Ad}_{g^{-1}}\omega+g^{-1}dg,
\]

and its curvature transforms as

\[
\boxed{
\mathcal F'=\mathrm{Ad}_{g^{-1}}\mathcal F.
}
\]

**Status:** `KNOWN_THEOREM` for principal-bundle connections.

The embedding-reaction/Maurer-Cartan object used in this project is the Hamiltonian/constraint analogue of this statement. Changing only the embedding section adds an inhomogeneous pure-gauge reaction to `Khat_N`, while the curvature transforms homogeneously modulo constraints.

Therefore

\[
\boxed{
[P_{phys}\widehat{\mathfrak F}_{N,M}]_{s'}
\simeq
 g^*[P_{phys}\widehat{\mathfrak F}_{N,M}]_s.
}
\]

**Status:** `PROVED_HERE` as the application of the standard curvature transformation law to the project reaction connection.

Consequently a nonzero physical compact-support curvature residue cannot be made zero by changing only the pure-gauge embedding section.

**Status:** `PROVED_HERE`.

---

## 7. Pure-gauge embedding labels alone do not evade the pure-metric connection no-go

In unitary gauge `X=X0`, a readout with no additional target structure is simply

\[
\boxed{
q_- = \widehat F[q_+].
}
\]

**Status:** `PROVED_HERE`.

Around a flat common background, if the construction preserves translation/rotation invariance and contains no independent scale, its linear horizontal connection lies in the scale-free Euclidean pure-metric class classified in

`2026-08-31_scale_free_euclidean_connection_family_no_go.md`.

**Status:** prior `PROVED_HERE`.

That entire class is `REFUTED` by the quadratic normal-equivariance Fourier certificate.

**Status:** prior `REFUTED`.

Sections 5--6 show that restoring the pure-gauge label dressing cannot change that physical failure.

Therefore

\[
\boxed{
\text{pure-gauge embedding labels only}
+\text{no additional target/relational structure}
}
\]

are

\[
\boxed{\texttt{REFUTED}}
\]

as a rescue of the present configuration-only branch under the flat scale-free hypotheses.

**Status:** `REFUTED`.

---

## 8. Parity-odd loophole inside the scale-free pure-metric class also closes

The preceding scale-free classification was presented in parity-even form. For completeness, allow full proper-rotation covariance and the Levi-Civita tensor.

The only additional scale-free vector symbol linear in a symmetric tensor is, up to normalization,

\[
\boxed{
V_i(h;k)
=\frac{1}{|k|^3}
\epsilon_i{}^{jm}k_jh_{mn}k^n.
}
\]

**Status:** `PROVED_HERE` by tensor classification from one vector `k`, one symmetric tensor `h` and one `epsilon`.

On a pure gauge tensor `h=L_k\xi`,

\[
V_i(L_k\xi;k)
=\frac{1}{|k|}(k\times\xi)_i.
\]

**Status:** `PROVED_HERE`.

On the transverse plane the gauge right-inverse condition would therefore contain

\[
I+dJ_{\hat k}=I,
\]

where `J_hatk` is the nonzero 90-degree rotation generated by `k x`.

Thus

\[
\boxed{d=0.}
\]

**Status:** `PROVED_HERE`.

So no parity-odd scale-free deformation survives the exact right-inverse condition. The one-parameter family previously classified is in fact the full regular SO(3)-covariant scale-free pure-metric family.

**Status:** `PROVED_HERE`.

---

## 9. What if the label space carries a target metric?

Suppose one equips the label space with a fixed tensor `kappa_AB`, for example `delta_AB`. Then the pullback

\[
\boxed{
f_{ij}[X]=\partial_iX^A\partial_jX^B\kappa_{AB}
}
\]

is a genuine covariant spatial tensor.

**Status:** `PROVED_HERE`.

The relative endomorphism

\[
\boxed{
C^i{}_j=q^{ik}f_{kj}
}
\]

is invariant under the diagonal spatial Diff action up to conjugation, so its eigenvalues and scalar invariants are gauge-invariant relational data.

**Status:** `PROVED_HERE`.

Therefore `kappa_AB` is not “just gauge labels”. It supplies additional physical/absolute relational structure even if the Stueckelberg presentation makes the action formally Diff-covariant.

**Status:** `PROVED_HERE` as a structural statement.

This does **not** imply a new propagating graviton. Whether the enlarged constrained theory adds physical scalar/vector modes depends on its Hamiltonian constraint structure.

**Status:** `CONJECTURE / OPEN`.

The simplest target-metric reflection

\[
q_- = f q_+^{-1}f
\]

is exactly fixed inverse soldering in unitary gauge and is already `REFUTED` as a generic normal-natural GR deck.

**Status:** prior `REFUTED`.

Thus a target metric alone does not rescue the simplest symmetric-space inversion either.

---

## 10. Minimal structural trilemma after this pass

A surviving `F_X` must now do at least one of the following:

1. use additional gauge-invariant target/Born/deck structure beyond pure embedding labels;
2. use boundary/asymptotic data that survive the spatial-Diff quotient;
3. introduce a genuine scale/spectral structure absent at the flat scale-free background.

**Status:** `PROVED_HERE` as the remaining alternatives under the accumulated no-gos.

But each option must be checked for:

- whether it introduces new physical DOF;
- whether it is compatible with one parent Diff/Lorentz;
- whether `D_PF_X=0` survives;
- whether the two independent matter sectors still close;
- whether Schwarzschild/Kerr and cosmology emerge from one law rather than family-by-family prescriptions.

**Status:** project design requirement.

---

## 11. New P0

The minimal pure-gauge embedding experiment is now closed. The next nontrivial object should not be another coordinate label field. It should be an explicit structural relational tensor/pairing with no independent propagating pair.

The least ad hoc candidate already present in the Born-Janus line is a **Born/deck fiber pairing** rather than a fixed spacetime reference metric.

The next calculation should therefore ask:

\[
\boxed{
\text{Can a nonpropagating Born/deck pairing }\eta_s
\text{ define }\omega_X\text{ on the quotient}
\text{ without reducing to fixed soldering or a free tautological }s?
}
\]

**Status:** `CONJECTURE`.

A useful first falsifier is to derive the most general variation law for such a pairing compatible with one Diff/Lorentz and zero new canonical pair, then test whether its gauge-invariant part is algebraically determined by the parent metric/readout data. If yes, it risks collapsing back to the already-refuted pure-metric class; if not, the remaining independent invariant must be counted as genuine additional structure and tested canonically.