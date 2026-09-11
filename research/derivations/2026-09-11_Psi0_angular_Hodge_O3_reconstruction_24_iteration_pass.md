# `Psi^0` angular Hodge reconstruction for the `O_3` cubic readout — 24-iteration pass

**Date:** 2026-09-11

## Executive result

After fixed descriptor subtraction, the infinitesimal lapse-commutator image of a classical order-zero cubic readout symbol `b(q_1,q_2;k)` is controlled by the momentum derivative

\[
\mathcal B_a(k)=\partial_{k_a}b(k).
\]

For a homogeneous order-zero principal symbol,

\[
b(\lambda k)=b(k),
\]

Euler gives

\[
\boxed{k^a\mathcal B_a=0,}
\]

so the principal repair one-form is tangent to the momentum sphere. Restricting to `|k|=1`, denote this tangent one-form by `beta`.

The exact principal-symbol reconstruction problem is then the Hodge problem

\[
\boxed{\beta=d_{S^2}b_0.}
\]

Because

\[
H^1_{dR}(S^2)=0,
\]

there is no harmonic one-form obstruction. The only local/global obstruction is the coexact part, equivalently the surface curl:

\[
\boxed{d_{S^2}\beta=0.}
\]

For each fixed tensor/polarization channel, `d beta=0` is necessary and sufficient for a smooth principal potential `b_0` on `S^2`, unique up to an angular constant. That constant is precisely the principal-symbol shadow of the HDA-invisible ultralocal modulus.

Thus the principal `Psi^0` test admits an orthogonal decomposition:

\[
\boxed{\beta=d b_0 + *d\psi}
\]

with no harmonic term. The coexact piece `*d psi` is a direct no-go witness for a configuration-only `Psi^0` cubic readout in the tested channel.

This is stronger and cleaner than merely checking a componentwise momentum curl in `R^3`: the relevant geometry lives on the momentum-direction sphere after homogeneity is imposed.

---

# Iteration 1 — Start from the infinitesimal commutator coefficient

For small lapse momentum `m`,

\[
b(k+m)-b(k)=m^a\partial_{k_a}b(k)+O(m^2).
\]

Define

\[
\boxed{\mathcal B_a(k):=\partial_{k_a}b(k).}
\]

**Status:** previous `PROVED_HERE`.

---

# Iteration 2 — Classical order-zero homogeneity

For a homogeneous principal symbol of a classical `Psi^0` operator,

\[
\boxed{b_0(\lambda k)=b_0(k),\qquad \lambda>0.}
\]

**Status:** `KNOWN_THEOREM` / standard classical pseudodifferential symbol structure.

---

# Iteration 3 — Euler identity

Differentiate in `lambda` at `lambda=1`:

\[
k^a\partial_{k_a}b_0=0.
\]

Hence

\[
\boxed{k^a\mathcal B_a^{(-1)}=0.}
\]

**Status:** `PROVED_HERE`.

The leading commutator coefficient is tangential to momentum spheres.

---

# Iteration 4 — Homogeneity of the derivative

Since `b_0` has degree zero,

\[
\partial_{k_a}b_0
\]

has degree `-1`.

**Status:** `KNOWN_THEOREM` / Euler scaling.

This matches the expected order drop `Psi^0 -> Psi^-1` under commutation with multiplication.

---

# Iteration 5 — Restrict to the unit sphere

Set

\[
\hat k=k/|k|,
\qquad |k|=1.
\]

The tangential coefficient defines a one-form

\[
\boxed{\beta=\mathcal B_a^{tan}(\hat k)d\hat k^a}
\]

on `S^2` for each fixed spectator momentum/tensor polarization.

**Status:** definition.

---

# Iteration 6 — The principal reconstruction equation

Because `b_0` is radially constant,

\[
\boxed{\beta=d_{S^2}b_0.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Necessary curl-free condition

Apply `d_{S^2}`:

\[
\boxed{d_{S^2}\beta=0.}
\]

**Status:** `PROVED_HERE`.

This is the invariant momentum-direction curl condition.

---

# Iteration 8 — No first-cohomology obstruction

The sphere satisfies

\[
\boxed{H^1_{dR}(S^2)=0.}
\]

**Status:** `KNOWN_THEOREM`.

Hence every smooth closed one-form on `S^2` is exact.

---

# Iteration 9 — Sufficiency

If

\[
d_{S^2}\beta=0,
\]

then there exists a smooth `b_0` with

\[
\boxed{\beta=d_{S^2}b_0.}
\]

**Status:** `KNOWN_THEOREM` + direct application.

Thus at principal order the surface-curl test is necessary and sufficient, channel by channel.

---

# Iteration 10 — Uniqueness modulo constants

If `b_0` and `b_0'` have the same differential, then

\[
d(b_0-b_0')=0.
\]

On connected `S^2`,

\[
\boxed{b_0-b_0'=const.}
\]

**Status:** `KNOWN_THEOREM`.

---

# Iteration 11 — Identify the constant with the invisible modulus

A principal symbol independent of `k` commutes with lapse multiplication in the frozen coefficient channel.

Therefore the angular constant is precisely the principal-symbol component invisible to the HDA commutator selector.

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Hodge decomposition

Every smooth one-form on `S^2` admits

\[
\boxed{\beta=d f+*d\psi+h}
\]

with harmonic `h`.

Since `H^1(S^2)=0`,

\[
\boxed{h=0.}
\]

**Status:** `KNOWN_THEOREM` / Hodge decomposition.

---

# Iteration 13 — Orthogonal obstruction decomposition

Hence

\[
\boxed{\beta=d f+*d\psi.}
\]

The exact part is repairable by `b_0=f`; the coexact part cannot equal `db_0` unless it vanishes.

**Status:** `PROVED_HERE`.

---

# Iteration 14 — Surface curl measures the coexact part

For `beta=*d psi`,

\[
d\beta=d*d\psi,
\]

which is proportional to the scalar Laplacian of `psi` times the area form.

Thus nonzero surface curl detects the nonrepairable coexact component.

**Status:** `KNOWN_THEOREM` / 2D Hodge calculus + application.

---

# Iteration 15 — No hidden harmonic loophole

Because no nonzero harmonic one-forms exist on `S^2`, a curl-free tangential principal coefficient cannot hide a nontrivial global holonomy obstruction.

**Status:** `PROVED_HERE` from `H^1=0`.

This confirms and strengthens the previous topological statement.

---

# Iteration 16 — Tensor-valued symbols

Let the target be a finite-dimensional tensor space `V` after fixing the two source polarizations and output indices. Then

\[
\beta\in\Omega^1(S^2)\otimes V.
\]

Hodge decomposition applies componentwise.

**Status:** `PROVED_HERE` by linearity.

---

# Iteration 17 — Source-rich tensorization

The descriptor-blind KG source family can vary the metric source covector while keeping the relevant descriptor data fixed. Therefore a vanishing contraction for one source is insufficient; the tensor-valued coexact part itself must vanish on the spanned source subspace.

**Status:** previous `PROVED_HERE` + current consequence.

---

# Iteration 18 — Cross-slot symmetry remains independent

Even if each slot's `beta` is exact on `S^2`, the reconstructed potentials must be restrictions of one totally symmetric third Fréchet symbol.

**Status:** `PROVED_HERE`.

Hodge exactness is therefore necessary and sufficient only for one-slot principal reconstruction, not for the full cubic tensor.

---

# Iteration 19 — Subprincipal levels

A classical `Psi^0` symbol has expansion

\[
b\sim b_0+b_{-1}+b_{-2}+\cdots.
\]

The commutator similarly expands one order lower at each level.

**Status:** `KNOWN_THEOREM`.

Passing the principal Hodge test does not prove the full finite symbol passes.

---

# Iteration 20 — Recursive angular reconstruction

At each homogeneous degree, after subtracting terms generated by higher symbol levels under the full symbol composition law, the remaining tangential one-form must again lie in an exact angular class compatible with that degree.

**Status:** `CONJECTURE` as the clean recursive organization of the full classical-symbol reconstruction; detailed lower-order composition coefficients not computed here.

---

# Iteration 21 — Relation to exact finite differences

The finite-difference theorem is stronger than the infinitesimal Hodge test because it controls finite lapse shifts. Any exact finite-difference potential automatically passes the principal Hodge test.

**Status:** `PROVED_HERE`.

The converse requires the full hierarchy of finite/subprincipal consistency, not merely principal curl-free behavior.

---

# Iteration 22 — Cheap falsifier

Therefore, once the coefficient-complete `R_red^(3)` is available, a first cheap test is:

1. extract its high-frequency `Psi^-1` principal lapse-gradient coefficient;
2. project tangent to the `k` sphere;
3. compute `d_{S^2} beta`.

If nonzero for one allowed compact-support/source-rich channel, the declared `Psi^0` cubic readout class fails immediately.

**Status:** `PROVED_HERE` conditional falsifier.

---

# Iteration 23 — Reconstruction if it passes

If `d beta=0`, choose a base direction `khat_0` and reconstruct

\[
\boxed{b_0(\hat k)-b_0(\hat k_0)=\int_{\gamma}\beta.}
\]

Path independence follows from exactness.

**Status:** `KNOWN_THEOREM` + application.

The additive value `b_0(khat_0)` remains HDA-invisible.

---

# Iteration 24 — Net result

At principal classical-symbol order,

\[
\boxed{
\text{repairable }\Psi^0\text{ cubic readout}
\iff
\beta\text{ tangential and }d_{S^2}\beta=0
}
\]

for each fixed one-slot tensor channel, modulo the angular constant and before cross-slot symmetry.

This supplies a geometrically natural, very cheap prefilter before the exact finite-difference reconstruction.

**Status:** `PROVED_HERE` under the classical homogeneous principal-symbol assumption.

---

## Status ledger

### `PROVED_HERE`
- The order-zero principal readout symbol gives a tangential order-minus-one commutator coefficient on momentum spheres.
- On `S^2`, surface-curl-free is necessary and sufficient for one-slot principal reconstruction because `H^1(S^2)=0`.
- The only principal ambiguity is an angular constant, matching the HDA-invisible ultralocal modulus.
- The coexact Hodge component is a direct principal-symbol no-go witness.

### `KNOWN_THEOREM`
- Classical `Psi^0` principal symbols are homogeneous of degree zero.
- Euler homogeneity, `H^1_dR(S^2)=0`, and Hodge decomposition on `S^2`.

### `CONJECTURE`
- A recursive angular-Hodge organization extends cleanly through all subprincipal classical-symbol levels after the exact composition corrections are subtracted.

### `OPEN`
- Actual principal one-form `beta` extracted from the coefficient-complete ADM/Holst `R_red^(3)`.
- Full finite-difference and cross-slot reconstruction after a principal PASS.
