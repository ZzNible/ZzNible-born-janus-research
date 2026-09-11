# Symplectic augmented Born connection — 30-iteration pass

**Date:** 2026-09-11

## Executive result

The previous long pass proposed an equation/boundary-derived affine connection

\[
\Gamma^{\mathfrak E}=(D\mathfrak E)^{-1}D^2\mathfrak E,
\qquad
\mathfrak E=(\mathcal E,\mathcal B),
\]

where the boundary/Cauchy component `B` repairs the obvious non-invertibility of the pure equation residual on a solution family.

This pass finds the next necessary refinement.

A generic augmented residual chart may define a flat torsion-free affine connection, but it does **not** automatically define a connection compatible with the parent symplectic form, and a constant sign involution on the augmented-data coordinates does **not** automatically pull back to an anti-symplectic Born/Janus deck.

The exact criterion is simple. Let

\[
\mathfrak E:(\mathcal P,\Omega)\to \mathcal Y
\]

be a local diffeomorphism and let `A:Y->Y` be the desired linear/affine data involution. Transport the symplectic form to data space by

\[
\boxed{
\Omega_{\mathfrak E}:=(\mathfrak E^{-1})^*\Omega.
}
\]

Then

\[
\boxed{
\mathscr J:=\mathfrak E^{-1}\circ A\circ\mathfrak E
}
\]

is anti-symplectic **if and only if**

\[
\boxed{
A^*\Omega_{\mathfrak E}=-\Omega_{\mathfrak E}.
}
\]

Likewise the flat pullback connection `Gamma^E` is symplectic **if and only if** the components of `Omega_E` are constant in the `mathfrak E` affine coordinates.

Therefore:

\[
\boxed{
\texttt{REFUTED: arbitrary augmented equation+boundary coordinates are sufficient by themselves as a canonical Born selector.}
}
\]

The robust replacement is a **symplectic/canonical augmented-data chart**, or a pair of such charts related by the Møller maps. In a canonical data chart with constant `Omega_0`, if `A^*Omega_0=-Omega_0`, then the induced deck is exactly anti-symplectic and the pulled-back flat connection is torsion-free, flat and symplectic.

This produces an explicit diagnostic tensor for every future Born-connection proposal:

\[
\boxed{
\mathcal K^{\mathfrak E}:=\nabla^{\mathfrak E}\Omega.
}
\]

`K^E=0` is the canonicality/symplectic-connection test. It is independent of the HDA closure test and therefore adds a genuinely new filter to P0-B.

---

# Iteration 1 — Start from the augmented chart, not the pure residual

The pure map `h -> E(h)` is constant on an exact solution family and cannot be a local coordinate chart there. Retain the corrected augmentation

\[
\boxed{
\mathfrak E(z)=(\mathcal E(z),\mathcal B(z)),
}
\]

where `B` contains enough Cauchy/Møller/asymptotic data to make `D mathfrak E` invertible on the chosen reduced hard patch.

**Status:** previous `PROVED_HERE` as a necessary correction; actual global invertibility `CONJECTURE`.

---

# Iteration 2 — Define the affine pullback connection

Let `Y` carry its coordinate-flat connection `d`. Define

\[
\boxed{
\nabla^{\mathfrak E}:=\mathfrak E^*d.
}
\]

For tangent vector fields `X,Y` on `P`,

\[
D\mathfrak E\bigl(\nabla_X^{\mathfrak E}Y\bigr)
=D_X(D\mathfrak E\,Y)
\]

in affine data coordinates.

**Status:** `PROVED_HERE` / standard pullback connection construction.

---

# Iteration 3 — Christoffel formula

Along a curve `z(t)`, affine straightness in data space is

\[
\frac{d^2}{dt^2}\mathfrak E(z(t))=0.
\]

Expanding,

\[
D\mathfrak E\,\ddot z+D^2\mathfrak E[\dot z,\dot z]=0.
\]

Therefore

\[
\ddot z+\Gamma^{\mathfrak E}_z(\dot z,\dot z)=0
\]

with

\[
\boxed{
\Gamma^{\mathfrak E}_z(X,Y)
=(D\mathfrak E_z)^{-1}D^2\mathfrak E_z[X,Y].
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Torsion vanishes

Because the flat target connection has zero torsion and `mathfrak E` is a local diffeomorphism,

\[
\boxed{T^{\nabla^{\mathfrak E}}=0.}
\]

Equivalently `D^2 mathfrak E[X,Y]` is symmetric in `X,Y`.

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Curvature vanishes

Curvature is natural under pullback by a local diffeomorphism. Since the data connection `d` is flat,

\[
\boxed{R^{\nabla^{\mathfrak E}}=0.}
\]

**Status:** `PROVED_HERE`.

Thus every invertible augmented coordinate map defines a locally flat torsion-free affine structure. This alone is too weak to select the physical Born geometry.

---

# Iteration 6 — Transport the parent symplectic form to data space

Let the reduced one-parent phase space carry

\[
\Omega.
\]

Define on the image of `mathfrak E`

\[
\boxed{
\Omega_{\mathfrak E}:=(\mathfrak E^{-1})^*\Omega.
}
\]

Then exactly

\[
\boxed{\mathfrak E^*\Omega_{\mathfrak E}=\Omega.}
\]

**Status:** `PROVED_HERE` by definition.

---

# Iteration 7 — Generic data coordinates are not Darboux coordinates

Nothing in invertibility of `D mathfrak E` implies that the components

\[
(\Omega_{\mathfrak E})_{AB}(y)
\]

are constant functions of the data coordinates `y`.

Therefore a generic residual+boundary chart is not automatically canonical.

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Symplecticity defect of the flat connection

In the affine `y=mathfrak E(z)` coordinates, the connection coefficients vanish. Hence

\[
(\nabla^{\mathfrak E}\Omega)_{ABC}
\leftrightarrow
\partial_A(\Omega_{\mathfrak E})_{BC}.
\]

Define

\[
\boxed{
\mathcal K^{\mathfrak E}:=\nabla^{\mathfrak E}\Omega.
}
\]

Then

\[
\boxed{
\mathcal K^{\mathfrak E}=0
\iff
\partial_A(\Omega_{\mathfrak E})_{BC}=0
}
\]

on the connected coordinate patch.

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Exact criterion for a flat symplectic connection

The affine pullback connection is symplectic precisely when

\[
\nabla^{\mathfrak E}\Omega=0.
\]

From Iteration 8 this is equivalent to `Omega_E` having constant components in the augmented coordinates.

Therefore

\[
\boxed{
\Gamma^{\mathfrak E}\text{ is flat+t.f.+symplectic}
\iff
\mathfrak E\text{ is Darboux-affine for }\Omega.
}
\]

**Status:** `PROVED_HERE` locally.

---

# Iteration 10 — Introduce the desired data involution

Let

\[
A:\mathcal Y\to\mathcal Y
\]

be an involution,

\[
A^2=I,
\]

representing the desired residual/boundary grading. The intended hard example is schematically

\[
A:(r,b)\mapsto(-r,R_0b),
\]

but no special block form is needed below.

Define

\[
\boxed{
\mathscr J=\mathfrak E^{-1}A\mathfrak E.
}
\]

**Status:** definition.

---

# Iteration 11 — Involution is automatic

Because `A^2=I`,

\[
\mathscr J^2
=\mathfrak E^{-1}A^2\mathfrak E
=I.
\]

Hence

\[
\boxed{\mathscr J^2=I.}
\]

**Status:** `PROVED_HERE` whenever the same local data chart is used on source and target.

For directed in/out Møller charts this single-object statement will be replaced by a two-arrow groupoid statement in the next pass.

---

# Iteration 12 — Exact pullback of the symplectic form

Compute

\[
\begin{aligned}
\mathscr J^*\Omega
&=(\mathfrak E^{-1}A\mathfrak E)^*\Omega\\
&=\mathfrak E^*A^*(\mathfrak E^{-1})^*\Omega\\
&=\mathfrak E^*A^*\Omega_{\mathfrak E}.
\end{aligned}
\]

Therefore

\[
\boxed{
\mathscr J^*\Omega
=\mathfrak E^*(A^*\Omega_{\mathfrak E}).
}
\]

**Status:** `PROVED_HERE` exact.

---

# Iteration 13 — Necessary and sufficient anti-symplectic criterion

Because `mathfrak E^*` is invertible on tensors on the local image,

\[
\mathscr J^*\Omega=-\Omega
\]

if and only if

\[
\boxed{
A^*\Omega_{\mathfrak E}=-\Omega_{\mathfrak E}.
}
\]

**Status:** `PROVED_HERE` exact.

This is the central theorem of the pass.

---

# Iteration 14 — A constant sign matrix is not enough

Suppose `A` is a constant linear sign/grading matrix in the augmented coordinates. If `Omega_E(y)` depends on `y`, then

\[
A^*\Omega_E(y)
=A^T\Omega_E(Ay)A
\]

need not equal `-Omega_E(y)`.

Hence constant linearity of `A` does not imply anti-symplecticity of `J`.

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Refutation of the naive augmented-connection claim

Thus

\[
\boxed{
\texttt{REFUTED: }D\mathfrak E\texttt{ invertible + constant data sign involution automatically yields an anti-symplectic Born deck.}
}
\]

One must additionally control the transported symplectic form.

**Status:** `REFUTED`.

---

# Iteration 16 — Canonical augmented chart solves the problem

Assume instead that `mathfrak E` is a local symplectomorphism to a fixed data symplectic vector space `(Y,Omega_0)`:

\[
\boxed{\mathfrak E^*\Omega_0=\Omega.}
\]

Then

\[
\Omega_{\mathfrak E}=\Omega_0
\]

is constant.

If

\[
\boxed{A^*\Omega_0=-\Omega_0,}
\]

then Iteration 13 gives

\[
\boxed{\mathscr J^*\Omega=-\Omega.}
\]

**Status:** `PROVED_HERE` exact.

---

# Iteration 17 — The connection is then symplectic

In the same canonical augmented chart,

\[
\partial\Omega_0=0.
\]

Therefore

\[
\boxed{\nabla^{\mathfrak E}\Omega=0.}
\]

Combined with Iterations 4-5,

\[
\boxed{
\nabla^{\mathfrak E}\text{ is torsion-free, flat and symplectic.}
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 18 — Affine character of the deck

If `A(y)=Ay+a_0` is affine in the augmented coordinates, then it preserves the flat target connection:

\[
A^*d=d.
\]

Consequently

\[
\boxed{\mathscr J^*\nabla^{\mathfrak E}=\nabla^{\mathfrak E}.}
\]

**Status:** `PROVED_HERE`.

Thus in a canonical augmented chart the desired deck can simultaneously be affine and anti-symplectic.

---

# Iteration 19 — Geodesics are straight data lines

A `nabla^E` geodesic satisfies

\[
\mathfrak E(z(t))=y_0+t v.
\]

Hence the connection makes the augmented data, not the raw metric components, affine.

**Status:** `PROVED_HERE`.

This is precisely the sort of non-ultralocal geometry needed to evade the metric-cone connection no-go: the nonlocality/boundary prescription lives in `mathfrak E`.

---

# Iteration 20 — No new canonical DOF is introduced

`nabla^E` is a derived connection on the existing reduced phase space. Its coefficients are functionals of the chosen coordinate map and do not introduce a new configuration variable or momentum.

Therefore

\[
\boxed{\Delta N_{phys}=0}
\]

merely from adopting this connection.

**Status:** `PROVED_HERE` as DOF bookkeeping.

---

# Iteration 21 — Boundary/Cauchy data are structurally necessary

On an exact solution family `E(z)=0`, so a pure residual coordinate has degenerate derivative along solution tangents. The extra data `B` are not decorative: they are what can make `D mathfrak E` invertible along the physical solution directions.

**Status:** previous/current `PROVED_HERE`.

Therefore any candidate connection that omits Cauchy/scattering/boundary data cannot cover the radiative solution phase space by this construction.

---

# Iteration 22 — But boundary data must be canonical, not merely separating

A set of data may separate solutions while still carrying a state-dependent pulled-back symplectic form.

Therefore “complete boundary data” and “canonical boundary data” are distinct requirements.

**Status:** `PROVED_HERE`.

This sharpens P0-B to a two-part test:

\[
\boxed{D\mathfrak E\text{ invertible}}
\]

and

\[
\boxed{\mathcal K^{\mathfrak E}=0.}
\]

---

# Iteration 23 — Møller coordinates are the natural hard candidate

On a hard scattering patch where an in/out Møller map is a symplectomorphism between free radiative data and the interacting reduced phase space, the free data are Darboux coordinates for the interacting symplectic form.

Status: standard scattering symplecticity `KNOWN_THEOREM` under existence of the Møller maps; applicability to the controlled hard GR patch is the same assumption already used in the project.

Therefore the previously constructed Møller charts are natural candidates satisfying the canonicality condition of Iteration 16.

**Status:** `PROVED_HERE` conditional on that standard Møller assumption.

---

# Iteration 24 — Residual coordinates and Møller coordinates play different roles

The residual map `E` is useful off shell because it exposes equations and vertices. Møller/Cauchy data are useful on shell because they coordinatize physical solutions canonically.

A single naive object should not be forced to do both jobs.

The natural augmented structure is therefore a source-target atlas containing both:

\[
\boxed{\text{off-shell residual coordinates}}
\]

and

\[
\boxed{\text{on-shell canonical boundary/scattering coordinates}.}
\]

**Status:** `PROVED_HERE` as architectural distinction; existence of a smooth combined global atlas `CONJECTURE`.

---

# Iteration 25 — Symplectic defect as a falsifier

Given any explicit proposed augmented Born chart, compute

\[
\mathcal K^{\mathfrak E}=\nabla^{\mathfrak E}\Omega.
\]

If

\[
\mathcal K^{\mathfrak E}\neq0,
\]

then its affine connection is not symplectic. If the proposal also insists that a constant anti-symplectic data involution is the parent deck, it fails unless the weaker exact criterion

\[
A^*\Omega_E=-\Omega_E
\]

still happens to hold.

**Status:** `PROVED_HERE`.

---

# Iteration 26 — Anti-symplecticity does not require flat symplecticity

It is possible that `Omega_E(y)` is state-dependent yet satisfies

\[
A^*\Omega_E=-\Omega_E.
\]

Then the induced deck is anti-symplectic even though `nabla^E Omega !=0`.

Therefore

\[
\boxed{\mathscr J\text{ anti-symplectic}}
\]

and

\[
\boxed{\nabla^E\text{ symplectic}}
\]

are logically distinct tests.

**Status:** `PROVED_HERE`.

For a Born **connection** intended to transport canonical data geometrically, the stronger `K^E=0` condition remains preferable, but it is an additional completion criterion rather than a theorem forced by the deck alone.

---

# Iteration 27 — Relation to the ultralocal metric-connection no-go

The four-parameter `GL(3)` metric-cone connection failed because its coefficients are pointwise algebraic in the metric and cannot encode the already-required elliptic/boundary reconstruction.

Here

\[
\Gamma^E=(DE)^{-1}D^2E
\]

inherits every nonlocal/boundary feature of the canonical data map `E`.

Therefore the new candidate lies outside that refuted class without adding a propagating field.

**Status:** `PROVED_HERE` as class separation.

---

# Iteration 28 — Relation to HDA

Symplecticity of the augmented connection does not prove HDA closure. HDA tests whether the induced scalar/Diff constraints form the one parent first-class algebra; `K^E=0` tests whether the chosen selector geometry respects the parent symplectic form.

These are independent filters.

Thus the correct intersection problem is now

\[
\boxed{
\text{restricted Maurer-Cartan/HDA}
\cap
\text{symplectic augmented-data selector}
\cap
\text{Born/JSG grading}.
}
\]

**Status:** `PROVED_HERE` as logical decomposition.

---

# Iteration 29 — Minimal strong candidate

The strongest currently justified local selector candidate is not an arbitrary `Gamma^E`, but:

\[
\boxed{
\Gamma^{Born}_{can}
=(D\mathfrak E_{can})^{-1}D^2\mathfrak E_{can},
}
\]

where `mathfrak E_can` is a canonical augmented Cauchy/Møller/source-target chart and the desired data grading `A` is anti-symplectic for its constant data form.

**Status:** `CONJECTURE` as a Born-Janus completion selector; the mathematical implication if such a chart exists is `PROVED_HERE`.

---

# Iteration 30 — New frontier generated by this pass

The next test must determine whether the already-constructed hard in/out Møller charts produce **one** such affine symplectic connection or naturally produce **two directed connections** related by the Born deck.

This question is not semantic: requiring one common connection is stronger and may reintroduce the old scattering-reversibility condition.

The next pass therefore computes the exact in/out bi-connection/groupoid structure.

**Status:** `PROVED_HERE` as the next logical fork.

---

## Status ledger

### `PROVED_HERE`

- Every invertible augmented chart defines `Gamma^E=(DE)^-1D2E`, a flat torsion-free affine connection.
- Its symplectic defect is `K^E=nabla^E Omega`; it vanishes iff the transported symplectic form has constant components in the affine data coordinates.
- For `J=E^-1 A E`, exact anti-symplecticity is equivalent to `A^*Omega_E=-Omega_E`.
- A canonical augmented chart plus an anti-symplectic affine data involution gives an exact affine anti-symplectic deck and a flat torsion-free symplectic connection.
- Completeness/separation of boundary data is distinct from canonicality of those data.
- The connection is derived and adds no canonical pair.

### `REFUTED`

- An arbitrary invertible residual+boundary chart with a constant sign involution automatically gives an anti-symplectic Born deck.
- Invertibility of the augmented coordinate map alone is enough to justify the proposed connection as a canonical Born selector.

### `KNOWN_THEOREM`

- Pullback of a flat connection by a local diffeomorphism is flat and torsion-free.
- Symplectic Møller/scattering maps provide canonical asymptotic coordinates when they exist on the chosen hard patch.

### `CONJECTURE`

- A canonical augmented source-target chart satisfying all HDA/readout constraints exists on the relevant Born-Janus hard patch.
- Its affine connection is the correct nonlinear physical selector for the HDA-invisible readout moduli.

### `OPEN`

- Explicit `K^E` for a coefficient-complete Born-Janus augmented chart.
- Whether one common connection exists or a directed in/out bi-connection is unavoidable.
- Extension across zero modes, corners and BMS strata.
