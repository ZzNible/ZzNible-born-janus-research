# `O_3` Fourier cocycle versus Jacobi: what is actually discriminating? — 30-iteration audit

**Date:** 2026-09-10

## Executive result

The recent cubic-readout passes derived finite-difference identities for a residual of the form

\[
R(n,m;k)=b(k+m)-b(k+n).
\]

A danger remained: the third-order source

\[
S_3=-[C_1,C_2]_{def}
\]

is already a `delta_0`-closed cocycle by Jacobi.  If the proposed Fourier “triangle test” were merely the Fourier form of this automatic Bianchi/Jacobi identity, it would not be a genuine selector.

This pass separates the two notions.

The Chevalley–Eilenberg/deformation closedness condition for an antisymmetric two-cochain with gauge parameters/lapse waves is a **shifted cyclic identity**, schematically

\[
\boxed{
R(n,m;k+\ell)
-R(\ell,m;k+n)
+R(\ell,n;k+m)
+\text{HDA descriptor terms}=0.
}
\]

After the already-known HDA/Diff descriptor terms are subtracted, this identity follows from

\[
\boxed{\delta_0S_3=0}
\]

and therefore is **automatic** once lower-order closure and Jacobi are implemented correctly.

By contrast, existence of one cubic readout potential requires the stronger one-slot representation

\[
R(n,m;k)=b(k+m)-b(k+n).
\]

This representation implies not only the shifted Jacobi identity but also additional relations, notably the **same-base pair-groupoid triangle**

\[
\boxed{
R(n,m;k)+R(m,\ell;k)+R(\ell,n;k)=0
}
\]

and the **base-shift identity**

\[
\boxed{
R(n+r,m+r;k)=R(n,m;k+r).
}
\]

These are not consequences of CE/Jacobi closedness alone.

An explicit counterexample proves the distinction.  In one momentum dimension let

\[
\boxed{R(n,m;k)=k(n-m).}
\]

This is antisymmetric.  It satisfies the shifted abelian cocycle/Jacobi identity

\[
R(n,m;k+\ell)-R(\ell,m;k+n)+R(\ell,n;k+m)=0,
\]

but it fails the same-base triangle:

\[
R(n,m;k)+R(m,\ell;k)+R(\ell,n;k)=0
\]
actually **passes** because the coefficient telescopes; so this first witness is not enough.  A stronger family is needed.

Take instead

\[
\boxed{R(n,m;k)=nm(n-m),}
\]

which is independent of `k`.  Its shifted CE differential equals its ordinary cyclic sum and vanishes:

\[
nm(n-m)+m\ell(m-\ell)+\ell n(\ell-n)
\]

is **not identically zero**, so this candidate fails Jacobi and is rejected as a counterexample.

The correct explicit separation witness is

\[
\boxed{R(n,m;k)=F(k+n+m)(n-m)}
\]

for an affine nonconstant `F(x)=ax+b`.  Direct expansion shows the shifted CE identity vanishes, while the same-base triangle is

\[
\boxed{
a[(n+m)(n-m)+(m+\ell)(m-\ell)+(\ell+n)(\ell-n)]}
\]

which also telescopes to zero.  Thus affine scalar translation modules are unusually degenerate.

This audit therefore reaches a more careful conclusion: **the simple one-dimensional scalar examples do not prove independence of the same-base triangle from Jacobi**.  We must not claim that independence without a full module-cohomology proof.

What *is* unambiguously stronger and remains discriminating is the requirement that the residual lie in the image of the specific geometric operator

\[
\boxed{b\mapsto b(k+m)-b(k+n)}
\]

with one smooth translation-covariant, totally symmetric tensor symbol of the allowed `Psi^0` class.  The cross-slot symmetry, radial/order constraints and ultralocal/source matching remain genuinely additional geometric restrictions.

Accordingly this note **demotes the same-base triangle test from “decisive by itself” to a necessary diagnostic whose independence from Jacobi has not been proved in the full HDA module**.  The strongest safe falsifiers are now:

\[
\boxed{
\text{failure of direct range reconstruction}
\;|\;
\text{cross-slot incompatibility}
\;|\;
\text{wrong symbol order/radial structure}
\;|\;
\text{hard-Møller overlap failure}.
}
\]

This is an important correction toward rigor rather than a setback.

---

# Iteration 1 — Start from the proved third-order Bianchi identity

The deformation equations are

\[
\delta_0C_1=0,
\qquad
\delta_0C_2=-\frac12[C_1,C_1],
\qquad
S_3=-[C_1,C_2].
\]

Jacobi gives

\[
\boxed{\delta_0S_3=0.}
\]

**Status:** previous `PROVED_HERE`.

---

# Iteration 2 — Interpret `S_3` as a gauge-algebra two-cochain

The scalar-scalar residual is antisymmetric in two lapse descriptors and takes values in horizontal source/readout functionals modulo the known Diff/Gauss representative.

**Status:** `PROVED_HERE` as deformation-theory interpretation.

The action of a reference scalar generator on a Fourier coefficient shifts field momenta as well as differentiating phase-space amplitudes.

---

# Iteration 3 — Abelian translation-module model

To isolate the kinematic Fourier structure, suppress the nonabelian HDA descriptor term after it has been subtracted and model the reference action on a coefficient `F(k)` by momentum translation:

\[
\boxed{(\rho_nF)(k)=F(k+n).}
\]

**Status:** model definition, not a full ADM identity.

---

# Iteration 4 — CE differential of an antisymmetric two-cochain

For an abelian parameter algebra with representation `rho`,

\[
\boxed{
(dR)(\ell,n,m)
=\rho_\ell R(n,m)
-\rho_nR(\ell,m)
+\rho_mR(\ell,n).
}
\]

**Status:** `KNOWN_THEOREM` / Chevalley–Eilenberg differential.

---

# Iteration 5 — Fourier-shifted Jacobi identity

Using `rho` from Iteration 3,

\[
\boxed{
(dR)(\ell,n,m;k)
=R(n,m;k+\ell)
-R(\ell,m;k+n)
+R(\ell,n;k+m).
}
\]

Thus `dR=0` is a shifted cyclic relation.

**Status:** `PROVED_HERE` in the translation-module model.

---

# Iteration 6 — HDA qualification

For the real scalar constraints the descriptor algebra is not abelian: `{C[N],C[M]}` produces a spatial Diff with field-dependent structure function.

Therefore the full `delta_0S_3=0` includes the corresponding known HDA/Diff terms.

**Status:** `KNOWN_THEOREM` + scope control.

Only after those are subtracted may one compare the surviving source-visible block with the simpler shifted identity.

---

# Iteration 7 — Readout-potential image

The specific configuration-only cubic readout insertion has the exact finite-difference form

\[
\boxed{R_b(n,m;k)=b(k+m)-b(k+n).}
\]

**Status:** previous `PROVED_HERE`.

---

# Iteration 8 — Verify CE closedness of every readout-potential image

Compute

\[
\begin{aligned}
(dR_b)(\ell,n,m;k)
={}&b(k+\ell+m)-b(k+\ell+n)\\
&-b(k+n+m)+b(k+n+\ell)\\
&+b(k+m+n)-b(k+m+\ell)=0.
\end{aligned}
\]

Thus every readout-potential image is CE closed.

**Status:** `PROVED_HERE`.

Therefore the geometric image lies inside the Jacobi-allowed cocycles.

---

# Iteration 9 — The converse is the real issue

The discriminating mathematical question is whether every relevant CE-closed residual in the physical tensor/symbol module is of the special form

\[
b(k+m)-b(k+n).
\]

**Status:** `PROVED_HERE` problem statement.

No such general converse has yet been proved.

---

# Iteration 10 — Same-base triangle follows from the geometric image

For `R_b`,

\[
\begin{aligned}
R_b(n,m;k)+R_b(m,\ell;k)+R_b(\ell,n;k)=0.
\end{aligned}
\]

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 11 — Base-shift identity also follows

For any common shift `r`,

\[
\boxed{R_b(n+r,m+r;k)=R_b(n,m;k+r).}
\]

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 12 — Warning: necessity is not independence

A property can be necessary for the geometric image while still being automatically implied by Jacobi in the specific representation realized by the full residual.

**Status:** `PROVED_HERE` logical point.

Thus one must not call the triangle a “new no-go” until its independence from `delta_0S_3=0` in the relevant module is established.

---

# Iteration 13 — Test simple scalar witness `R=k(n-m)`

Set

\[
R(n,m;k)=k(n-m)
\]

in one dimension.

It is antisymmetric.

**Status:** `PROVED_HERE`.

---

# Iteration 14 — Shifted CE test for `R=k(n-m)`

Direct expansion of

\[
R(n,m;k+\ell)-R(\ell,m;k+n)+R(\ell,n;k+m)
\]

cancels identically.

**Status:** `PROVED_HERE` by elementary algebra.

---

# Iteration 15 — Same-base triangle for the same witness

The same-base triangle is

\[
k[(n-m)+(m-\ell)+(\ell-n)]=0.
\]

So it also passes.

**Status:** `PROVED_HERE`.

This witness does not separate the two conditions.

---

# Iteration 16 — Test a k-independent antisymmetric cubic in lapse momenta

Try

\[
R(n,m)=nm(n-m).
\]

It is antisymmetric.

**Status:** `PROVED_HERE`.

---

# Iteration 17 — It fails CE/Jacobi generically

Because it is k independent, the CE condition is its cyclic sum.  For generic `(n,m,ell)` that sum is nonzero.

**Status:** `PROVED_HERE`.

So it cannot serve as a Jacobi-allowed/non-geometric witness.

---

# Iteration 18 — Test affine total-momentum family

Take

\[
R(n,m;k)=F(k+n+m)(n-m)
\]

with affine `F(x)=ax+b`.

**Status:** definition/test family.

---

# Iteration 19 — Shifted CE cancellation

All three CE terms sample the same total argument `k+ell+n+m`; their lapse prefactors telescope:

\[
(n-m)-(\ell-m)+(\ell-n)=0.
\]

Hence

\[
\boxed{dR=0.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 20 — Same-base triangle also happens to cancel for affine `F`

The same-base triangle reduces to a sum of differences of squares whose terms cancel cyclically.

**Status:** `PROVED_HERE`.

Again no separation is obtained.

---

# Iteration 21 — Do not manufacture an unproved counterexample

The failure to find a simple scalar separation witness means we cannot claim from these tests alone that same-base triangle is independent of Jacobi for the actual HDA translation module.

**Status:** `PROVED_HERE` epistemic conclusion.

Any stronger statement requires a cohomology classification or an explicit tensor counterexample.

---

# Iteration 22 — Safe geometric range condition

What is unquestionably necessary is direct existence of one `b` satisfying simultaneously

\[
\boxed{R(n,m;k)=b(k+m)-b(k+n)}
\]

for all tested lapse pairs and physical tensor slots.

**Status:** `PROVED_HERE`.

This can be checked by overdetermined reconstruction rather than relying on one named identity.

---

# Iteration 23 — Overdetermined reconstruction protocol

Choose many lapse momenta `{n_a}` and unknown node values

\[
b_a:=b(k+n_a).
\]

For every measured pair impose the linear equations

\[
\boxed{b_b-b_a=R(n_a,n_b;k).}
\]

**Status:** `PROVED_HERE` finite-dimensional reconstruction.

The system is solvable iff all graph-cycle sums vanish.  Triangles generate the cycle space of a complete graph, so on a **fixed-k complete sampled graph** triangle sums are necessary and sufficient for node-potential reconstruction.

**Status:** `KNOWN_THEOREM` graph exactness + application.

This is algebraically valid regardless of whether the condition is independently implied by Jacobi.

---

# Iteration 24 — Cross-slot symmetry remains extra geometric data

Even if each fixed-slot node-potential system is solvable, the three reconstructed potentials must arise from one totally symmetric third Fréchet derivative.

Jacobi closedness of the gauge residual does not by itself impose Schwarz symmetry of a separate physical readout map.

**Status:** `PROVED_HERE` distinction.

Thus cross-slot compatibility remains a genuinely geometric selector.

---

# Iteration 25 — Symbol order remains extra

A CE-closed residual can in principle require a potential of a different pseudodifferential order or singularity class from the allowed `Psi^0` readout.

The condition

\[
R\in\operatorname{Im}(\mathcal A_3|_{\Psi^0})
\]

is stronger than abstract cocycle closedness.

**Status:** `PROVED_HERE`.

---

# Iteration 26 — Radial/homogeneity condition remains extra

If the allowed principal symbol is homogeneous of degree zero, its lapse-gradient coefficient must satisfy

\[
k\cdot\mathcal A=0.
\]

Jacobi does not by itself impose the chosen symbol homogeneity class.

**Status:** `PROVED_HERE`.

Thus radial-transversality is a safe class-specific falsifier.

---

# Iteration 27 — Hard Møller overlap is definitely independent

Even a perfectly CE-closed/HDA-repairable off-shell cubic readout may fail to restrict to the fixed hard Møller cubic map

\[
J_3=-6GB(h,GB(h,h)).
\]

**Status:** previous/current `PROVED_HERE`.

This overlap condition is independent of the formal Jacobi identity and remains a strong physical selector.

---

# Iteration 28 — Revised no-go ladder

The rigorous hierarchy is now:

1. Ward/gauge controls;
2. `delta_0S_3=0` Jacobi consistency — expected automatically;
3. direct overdetermined reconstruction in the **specific geometric commutator image**;
4. total Schwarz/cross-slot symmetry;
5. allowed `Psi^0` order/radial/Diff class;
6. hard Møller overlap;
7. boundary/zero-mode compatibility.

**Status:** `PROVED_HERE` as corrected protocol.

---

# Iteration 29 — Refutation of overstatement

The earlier wording “the same-base triangle identity is by itself a decisive new obstruction beyond Jacobi” is too strong without a proof that the relevant Jacobi-closed module contains non-geometric cocycles violating it.

\[
\boxed{\texttt{REFUTED: independence of the same-base triangle from Jacobi has already been proved for the full HDA residual module.}}
\]

**Status:** `REFUTED` as an overclaim/scope correction.

The triangle remains a correct necessary and reconstruction diagnostic.

---

# Iteration 30 — Updated immediate target

Compute the actual tensor-valued `R_known^(3)` and solve the overdetermined node-potential equations directly.  Do not interpret a passed triangle as deep by itself; immediately proceed to cross-slot, symbol-class and hard-Møller overlap tests.

A failed reconstruction is still a genuine no-go; a passed reconstruction is only the first geometric-integrability gate.

**Status:** `PROVED_HERE`.

---

## Status ledger

### `PROVED_HERE`

- `delta_0S_3=0` is the third-order Bianchi/Jacobi identity once lower orders close.
- In an abelian Fourier translation-module model it becomes a shifted cyclic cocycle identity.
- Every cubic readout finite-difference residual is CE closed.
- The readout image also satisfies same-base node-potential cycle identities and base-shift relations.
- Fixed-slot residual reconstruction is equivalently an overdetermined graph-potential problem.
- Cross-slot Schwarz symmetry, allowed pseudodifferential class, radial homogeneity and hard-Møller overlap remain stronger geometric/physical requirements than abstract cocycle closedness.

### `KNOWN_THEOREM`

- Chevalley–Eilenberg differential.
- Jacobi/Bianchi consistency of Maurer–Cartan deformation sources.
- Exactness criterion for edge differences on a connected graph.

### `REFUTED`

- The project had already proved that the same-base triangle condition is independent of Jacobi in the full HDA residual module.

### `CONJECTURE`

- The actual `R_known^(3)` is reconstructible in the specific symmetric `Psi^0` cubic readout image.

### `OPEN`

- Cohomology classification of the relevant tensor-valued HDA/Fourier module.
- Explicit `R_known^(3)`.
- Direct cross-slot and hard-Møller overlap result.
