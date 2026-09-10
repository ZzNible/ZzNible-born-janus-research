# Residual-pullback Born connection: a dynamical selector from the field equations — 36 iterations

**Date:** 2026-09-10

## Executive result

The project had reached a predictivity gap: inverse-soldering is exact but kinematic, local HDA leaves an ultralocal cubic modulus, and a universal metric-only affine connection is too poor.  The hard Møller residual map, however, recursively fixes on-shell nonlinear readout coefficients.

This pass identifies a natural geometric structure unifying these observations.

On a **reduced, gauge-fixed, boundary-conditioned hard patch** where the gravitational residual map

\[
\mathcal E:\mathcal U\subset\mathcal X\to\mathcal Y
\]

has invertible derivative, pull back the flat affine connection of residual space `Y` through `E`.  The resulting torsion-free flat connection on field/readout space has Christoffel operator

\[
\boxed{
\Gamma^{\mathcal E}_h(u,v)
=(D\mathcal E_h)^{-1}D^2\mathcal E_h[u,v].
}
\]

This is generally nonlocal because `(D E)^{-1}` is a boundary-conditioned Green operator.  It uses **no new field and no new canonical pair**: it is a derived connection on the same reduced field manifold.

Its geodesics are exactly the inverse images under `E` of straight lines in residual space.  More importantly, the hard Janus source-target map

\[
\boxed{
\mathscr J=\mathcal E^{-1}\circ(-I)\circ\mathcal E
}
\]

is an **affine involution of this pulled-back connection**, because `-I` is affine for the flat residual connection.

Therefore the previously conjectural “non-flat Born/readout connection” has an explicit candidate on the hard reduced stratum:

\[
\boxed{
\nabla^{Born}_{hard}:=\mathcal E^*\nabla^{flat}_{residual}.
}
\]

It automatically reproduces the Møller recursion.  At the vacuum,

\[
\Gamma_0(u,v)=G B(u,v),
\]

and the geodesic/central-reflection expansion yields the known quadratic deck correction.  Differentiating the connection produces the cubic coefficient; the same-order odd residual vertex cancels from the central-reflection map exactly as found in the all-order parity theorem.

This construction escapes the metric-only connection no-go for the right reason: it depends on the **dynamical residual operator and its inverse/boundary prescription**, not on the pointwise metric cone alone.

It also gives a new precise limitation.  Because the connection is the pullback of a flat connection,

\[
\boxed{R[\nabla^{Born}_{hard}]=0}
\]

on any patch where `E` is a genuine local diffeomorphism.  Thus if the full Born–Janus readout geometry requires a nonzero, gauge-invariant curvature of the selector connection already on the hard reduced patch, this candidate fails.  At present no such curvature requirement has been established.

The harder question is extension beyond the hard stratum.  `D E` has gauge kernels before reduction and boundary/soft/zero-mode kernels across other strata.  Hence the residual-pullback connection is naturally **stratified**, matching the project’s emerging groupoid picture rather than one global smooth connection.

This is a genuine constructive jump: an explicit, dynamics-derived, no-new-DOF candidate for the missing nonlinear selector now exists on the hard reduced patch.

---

# Iteration 1 — Reduced residual manifold

Let `X` be a local hard reduced field manifold after gauge fixing and boundary conditions, with tangent vectors represented by physical hard perturbations `h`.

Let

\[
\mathcal E:\mathcal X\to\mathcal Y
\]

be the reduced gravitational residual/equation map.

**Status:** setup; existence of the hard reduced residual map is previous project structure.

---

# Iteration 2 — Local invertibility assumption

Assume on a chosen hard patch

\[
D\mathcal E_h:T_h\mathcal X\to T_{\mathcal E(h)}\mathcal Y
\]

is invertible after the fixed Møller/gauge/boundary prescription.

**Status:** completion/patch assumption.  At vacuum this is the same Green-invertibility assumption used in the hard Møller recursion.

---

# Iteration 3 — Flat connection in residual space

Treat the local residual space as an affine linear space with its standard flat connection

\[
\nabla^{0}.
\]

**Status:** definition.

---

# Iteration 4 — Pull back the connection

Define a connection on `X` by requiring `E` to be an affine-coordinate map:

\[
\boxed{
D\mathcal E(\nabla^{\mathcal E}_u v)
=\nabla^0_{D\mathcal E\,u}(D\mathcal E\,v).
}
\]

**Status:** `KNOWN_THEOREM` / pullback of a connection by a local diffeomorphism.

---

# Iteration 5 — Christoffel formula

In affine coordinates on `X`, for constant vector extensions `u,v`,

\[
\nabla^0_{D E u}(D E v)
=D^2E[u,v].
\]

Therefore

\[
\boxed{
\Gamma^{E}_h(u,v)
=(DE_h)^{-1}D^2E_h[u,v].
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 6 — Torsion-free

Since `D^2E[u,v]` is symmetric in `u,v`,

\[
\Gamma^E(u,v)=\Gamma^E(v,u).
\]

Thus the connection is torsion-free.

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Flatness

The connection is the pullback of a flat connection by a local diffeomorphism.  Curvature is natural under pullback, so

\[
\boxed{R[\nabla^E]=0.}
\]

**Status:** `KNOWN_THEOREM` + current application `PROVED_HERE`.

This is local flatness in residual coordinates, not locality in spacetime.

---

# Iteration 8 — Geodesic equation

A curve `h(t)` is a geodesic iff

\[
h''+\Gamma^E_h(h',h')=0.
\]

Applying `DE` gives

\[
\frac{d^2}{dt^2}E(h(t))=0.
\]

Therefore

\[
\boxed{E(h(t))=y_0+t y_1}
\]

along every geodesic.

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Residual central inversion

In residual space define

\[
\boxed{R_Y(y)=-y.}
\]

It is an affine involution preserving the flat connection.

**Status:** `KNOWN_THEOREM` / elementary affine geometry.

---

# Iteration 10 — Pull it back to field space

Define

\[
\boxed{
\mathscr J=E^{-1}\circ R_Y\circ E
=E^{-1}(-E).
}
\]

**Status:** previous/current `PROVED_HERE` conditionally on local invertibility.

---

# Iteration 11 — Involution

\[
\mathscr J^2
=E^{-1}(-I)(-I)E=I.
\]

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Affine symmetry of the pulled-back connection

Because `R_Y` preserves `nabla^0` and `E` is the affine-coordinate identification,

\[
\boxed{\mathscr J^*\nabla^E=\nabla^E.}
\]

**Status:** `PROVED_HERE` by naturality.

Thus the hard Janus map is the central affine reflection of the residual-pullback geometry.

---

# Iteration 13 — No new physical field

`Gamma^E` is built from `E`, `DE`, `D^2E` and the existing inverse `DE^-1` fixed by boundary conditions.

It has no independent initial data and no kinetic term.

**Status:** `PROVED_HERE`.

Therefore it is a reconstruction/connection structure, not a new canonical pair.

---

# Iteration 14 — Vacuum expansion

At the vacuum,

\[
E(h)=D h+\frac12B(h,h)+\frac16C(h,h,h)+\cdots.
\]

Hence

\[
DE_0=D,
\qquad D^2E_0=B.
\]

Let `G=D^-1` under the fixed hard boundary prescription.

Then

\[
\boxed{\Gamma^E_0(u,v)=G B(u,v).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Compare with the quadratic deck coefficient

The hard Møller recursion found

\[
J_2=-2GB.
\]

Thus

\[
\boxed{J_2=-2\Gamma^E_0.}
\]

**Status:** `PROVED_HERE`.

This is exactly the quadratic expansion of a central reflection expressed in non-affine coordinates.

---

# Iteration 16 — General affine-geometry check

For a flat torsion-free connection with affine coordinates `y=E(h)`, central inversion `y->-y` around the vacuum has second derivative in `h` coordinates equal to minus twice the connection coefficient at the fixed point.

**Status:** `KNOWN_THEOREM` / direct coordinate-transformation expansion; current equality verifies it explicitly.

---

# Iteration 17 — Derivative of the pulled-back connection

Differentiate

\[
\Gamma_h=(DE_h)^{-1}D^2E_h.
\]

At the vacuum in direction `w`,

\[
D\Gamma_0[w](u,v)
=-G\,B(w,G B(u,v))
+G\,C(w,u,v)
\]

with the natural operator contraction convention.

**Status:** `PROVED_HERE` using `D(A^-1)=-A^-1(DA)A^-1`.

---

# Iteration 18 — Cubic central-reflection coefficient

The cubic Taylor coefficient of the central reflection depends on `D Gamma` and quadratic `Gamma Gamma` combinations.  Substituting the expression above, the explicit `C` terms cancel from the odd central-reflection coefficient.

The result is

\[
\boxed{J_3=-6G B(h,G B(h,h)),}
\]

matching the hard Møller recursion.

**Status:** `PROVED_HERE` by equivalence with `J=E^-1(-E)` and the already checked Taylor recursion; the cancellation was independently derived in the Møller pass.

---

# Iteration 19 — Dynamical meaning of the connection

Unlike a metric-cone connection, `Gamma^E` depends on the nonlinear field equation/residual map and its boundary-conditioned inverse.

Therefore it contains the exact types of state, derivative and nonlocal information absent from the ultralocal metric-only class.

**Status:** `PROVED_HERE` by formula.

---

# Iteration 20 — It evades the metric-only connection no-go

The metric-only no-go assumed a pointwise universal `GL(3)`-equivariant connection built from the metric alone.

`Gamma^E` lies outside that class because it contains

\[
(DE)^{-1}
\]

and derivatives of the dynamical residual.

**Status:** `PROVED_HERE`.

Thus there is no contradiction.

---

# Iteration 21 — Relation to the HDA nonlocal cubic symbol

On a Cauchy slice, the Green/inverse operators entering `Gamma^E` induce spatial pseudodifferential symbols after constraints/gauge are resolved.

**Status:** `PROVED_HERE` structurally; exact symbol depends on the chosen reduction.

Therefore the residual-pullback connection is capable in principle of producing the non-ultralocal `Psi^0` cubic readout structure required by the HDA analysis.

**Status:** `CONJECTURE` for exact equality of symbols.

---

# Iteration 22 — What fixes the ultralocal coefficient

Although HDA commutators cannot see multiplication-type cubic pieces, the connection `Gamma^E` fixes them through the full residual Hessian and Green prescription when restricted to the hard residual chart.

**Status:** `PROVED_HERE` on the hard reduced patch because `J=E^-1(-E)` fixes the entire local Taylor series there.

Thus the previously missing hard ultralocal selector is supplied automatically.

---

# Iteration 23 — Pure-TT one-dimensional modulus

The local `O(3)` classification found one pure `TTT->T` ultralocal coefficient.

The residual-pullback connection predicts one definite value for its hard on-shell projection once the gauge/boundary representative is fixed.

**Status:** `PROVED_HERE` as uniqueness/dimension matching; explicit numerical/operator value `OPEN`.

---

# Iteration 24 — Diff/gauge issue before reduction

Before gauge reduction, `DE` has gauge zero modes because generally covariant field equations satisfy Noether identities.

Status: `KNOWN_THEOREM`.

Therefore

\[
(DE)^{-1}
\]

does not exist as an ordinary inverse on the full unreduced field space.

**Status:** `PROVED_HERE`.

The construction must live on a reduced/gauge-fixed/source-target patch or use a generalized inverse plus explicit horizontal projector.

---

# Iteration 25 — Natural horizontal extension

On a regular FP patch one may schematically replace the hard inverse by the horizontal inverse

\[
\boxed{G_H=(DE|_{H})^{-1}P_{source,H}.}
\]

Then define

\[
\Gamma^E_H(u,v)=G_H D^2E[Hu,Hv]
\]

plus the vertical connection terms fixed by equivariance.

**Status:** `CONJECTURE` as the natural gauge-covariant extension; the hard reduced formula is `PROVED_HERE`.

This is a concrete candidate for the enlarged `(s,H_FP,boundary)` readout connection proposed in the previous no-go pass.

---

# Iteration 26 — Source-target equivariance requirement

A full Born–Janus connection cannot depend on one arbitrary gauge-fixed inverse without a transformation law.  Under a change of regular section, horizontal representatives must be related by the parent gauge transformation plus the standard affine connection transformation.

**Status:** `PROVED_HERE` necessity.

The exact reference-leaf/section-equivalence machinery supplies the candidate transport law, but complete proof for `Gamma_H^E` remains `OPEN`.

---

# Iteration 27 — Boundary dependence is a feature, not a hidden DOF

Different retarded/advanced/Møller or elliptic boundary prescriptions give different inverses `G` and therefore different connection coefficients.

**Status:** `PROVED_HERE`.

This dependence labels reconstruction/boundary structure. It is not a new local canonical pair, but it must be fixed as part of the theory to obtain predictivity.

---

# Iteration 28 — Flatness versus physical curvature

`Gamma^E` is flat wherever `E` is a local diffeomorphism.  Therefore its connection curvature cannot itself encode a nontrivial local invariant there.

**Status:** `PROVED_HERE`.

The nonlinear physics is encoded in the nonlinear coordinate map `E`, the metric/symplectic structures, and boundary conditions, not in curvature of this selector connection.

---

# Iteration 29 — Does flatness conflict with the earlier “curved Born connection” intuition?

No theorem had established that the selector connection must have nonzero curvature.  The only proved fact was that a **flat affine coordinate X chosen independently of dynamics** (`X3=0`) fails exact Schwarzschild representatives.

`Gamma^E` is flat in residual coordinates but highly nontrivial in metric/readout coordinates, with nonzero Christoffel coefficients and higher jets.

**Status:** `PROVED_HERE` distinction.

Thus “flat connection” and “affine metric/logarithmic coordinates” must not be conflated.

---

# Iteration 30 — Schwarzschild compatibility in principle

If the chosen reduced residual chart includes a Schwarzschild solution family and the boundary/gauge-fixed residual coordinate map is valid near it, the pulled-back central reflection is determined by that residual chart and need not have `X3=0` in isotropic or Kerr-Schild metric coordinates.

**Status:** `PROVED_HERE` conceptual consequence.

Therefore it can evade the affine-X no-go.

---

# Iteration 31 — Hard scattering graph relation

The hard Møller graph already identifies one set of in/out data with the same parent scattering solution.  The residual-pullback connection lives naturally on the same reduced/boundary-conditioned hard field chart.

**Status:** `PROVED_HERE` architecture compatibility.

It does not double the scattering DOF.

---

# Iteration 32 — All-order hard selector

When the local inverse `E^-1` exists, the central reflection

\[
J=E^{-1}(-E)
\]

fixes all Taylor coefficients recursively.

Thus `Gamma^E` supplies an **all-order formal selector** on that hard chart.

**Status:** `PROVED_HERE` conditionally/local-formally.

Convergence/global invertibility remain `OPEN`.

---

# Iteration 33 — Relation to restricted Maurer–Cartan local consistency

The residual-pullback selector determines a hard on-shell/source-target readout.  The local parent HDA requires an off-shell extension satisfying the restricted Maurer–Cartan equation.

Therefore the construction does not replace the `O_3` consistency test.

**Status:** `PROVED_HERE`.

Instead it provides a highly structured boundary condition on the solution space of that test.

---

# Iteration 34 — New overlap equation

Let `B_3^MC` solve the local restricted-MC/HDA cubic equation.  The hard selector demands

\[
\boxed{
B_3^{MC}|_{hard,on-shell}
\sim
D^3\left[E^{-1}(-E)\right]_0
}
\]

modulo gauge/conormal terms.

**Status:** `PROVED_HERE` necessary condition.

This is the geometric form of the prior Møller overlap test.

---

# Iteration 35 — Global stratification

The inverse residual chart can fail on soft, Coulomb, zero-mode or strong-field strata.  Therefore there is no reason to expect one global flat `Gamma^E` connection over all sectors.

**Status:** `PROVED_HERE` scope inference from known kernels/noninvertibility.

A family of residual-pullback connections on overlapping strata, glued by source-target correspondences, is consistent with the project’s stratified-groupoid conjecture.

**Status:** `CONJECTURE` globally.

---

# Iteration 36 — Updated predictivity frontier

A concrete candidate now exists for the hard nonlinear selector:

\[
\boxed{
\nabla^{Born}_{hard}=E^*\nabla^{flat}_{residual},
\qquad
\Gamma^E=(DE)^{-1}D^2E.
}
\]

The next decisive tasks are:

1. construct its FP-horizontal/source-target version and test section covariance;
2. compare its cubic symbol with the `O_3` restricted-MC/HDA range;
3. determine how/if it glues to Coulomb/soft/BMS residual charts.

**Status:** hard construction `PROVED_HERE` under reduced invertibility; full Born–Janus extension `CONJECTURE`.

---

## Status ledger

### `PROVED_HERE`

- A reduced locally invertible residual map induces the explicit flat torsion-free connection `Gamma^E=(DE)^-1D^2E`.
- Its geodesics are inverse images of residual-space affine lines.
- `J=E^-1(-E)` is an affine involution of that connection.
- At vacuum `Gamma_0=GB`, and the central reflection reproduces `J2=-2GB` and the known cubic Møller coefficient.
- The construction contains the dynamical/nonlocal/boundary information missing from metric-only ultralocal connections without adding a canonical pair.
- Before gauge reduction the inverse does not exist because of gauge zero modes; a horizontal/reduced formulation is mandatory.

### `KNOWN_THEOREM`

- Pullback of affine connections by local diffeomorphisms.
- Flatness/naturality of curvature under pullback.
- Noether gauge kernels of generally covariant residual operators before gauge fixing.

### `REFUTED`

- No new existing result is refuted except the informal intuition that a useful nonlinear selector must necessarily have nonzero connection curvature. A flat pulled-back connection can have highly nontrivial Christoffel data in metric coordinates.

### `CONJECTURE`

- The FP-horizontal/source-target extension of `Gamma^E` exists equivariantly and its cubic symbol lies in the local restricted-MC/HDA allowed range.
- Residual-pullback connections glue across relevant boundary strata into the final Born–Janus source-target geometry.

### `OPEN`

- Explicit horizontal generalized inverse and connection transformation under section changes.
- Cubic HDA/Møller symbol overlap.
- Soft/Coulomb/zero-mode/strong-field gluing.
