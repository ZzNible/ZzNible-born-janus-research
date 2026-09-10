# Correction: Born connection requires an augmented residual + boundary chart — 35 iterations

**Date:** 2026-09-10

## Executive result

The preceding residual-pullback connection pass constructed

\[
\Gamma^{\mathcal E}=(D\mathcal E)^{-1}D^2\mathcal E
\]

and wrote the hard source-target map suggestively as

\[
\mathscr J=\mathcal E^{-1}(-\mathcal E).
\]

This is incomplete on a genuine hyperbolic scattering problem.  The equation residual `E(h)` alone is not locally invertible on a space that contains physical homogeneous/radiative solutions: all exact solutions satisfy `E(h)=0`, while their free in/out boundary data are different.

The previous derivations avoided an algebraic contradiction only because they repeatedly invoked a **fixed Green/Møller boundary prescription**.  That prescription must be promoted explicitly into the coordinate map.

The corrected object is an **augmented residual-boundary chart**

\[
\boxed{
\mathfrak E(h)
:=\bigl(\mathcal E(h),\mathcal B(h)\bigr),
}
\]

where `B(h)` denotes enough gauge-fixed Cauchy/incoming/asymptotic boundary data to make the nonlinear boundary-value map locally invertible.

On a well-posed local hard patch,

\[
\boxed{
D\mathfrak E_h=(D\mathcal E_h,D\mathcal B_h)
}
\]

can be an isomorphism even though `D E_h` alone has physical homogeneous kernels.

The correct Born/readout connection is therefore

\[
\boxed{
\Gamma^{\mathfrak E}_h(u,v)
=(D\mathfrak E_h)^{-1}D^2\mathfrak E_h[u,v].
}
\]

For a linear boundary coordinate, `D^2 B=0`; nevertheless the boundary component is essential in the inverse because it fixes the homogeneous solution.

The source-target involution is likewise

\[
\boxed{
\mathscr J
=\mathfrak E^{-1}\circ\mathcal A\circ\mathfrak E,
}
\]

where `A` acts linearly on the augmented target.  The minimal hard choice is schematically

\[
\boxed{
\mathcal A(r,a)=(-r,R_0a)
}
\]

with `R_0` the free hard grading/boundary map appropriate to the chosen in/out chart.

On shell `r=0`, this gives

\[
\boxed{
\mathscr J|_{sol}
=\mathfrak E^{-1}(0,R_0a),
}
\]

which is nontrivial and exactly expresses the Møller/source-target map.  The earlier residual-only formula would instead map every solution to the undifferentiated point `E^{-1}(0)` and is therefore not a complete global/on-shell definition.

Accordingly:

\[
\boxed{
\texttt{REFUTED: the equation residual alone is an invertible coordinate chart on a hard solution/scattering neighborhood containing physical homogeneous modes.}
}
\]

and the previous connection note must be read with `E^{-1}` meaning **boundary-conditioned inverse on a fixed affine fiber**.  Its local recursion formulas remain valid under that interpretation; the corrected augmented chart makes the logic exact.

This is a significant improvement: the missing “boundary dependence” is not an external afterthought but one leg of the geometric coordinate system defining the hard Born connection.

---

# Iteration 1 — Identify the physical kernel of the residual

For a hyperbolic linearized gravitational equation

\[
D h=0,
\]

there exist nonzero radiative homogeneous solutions.

**Status:** `KNOWN_THEOREM`.

Therefore

\[
\boxed{\ker D\neq0}
\]

before full Cauchy/scattering boundary data are fixed.

---

# Iteration 2 — Nonlinear residual has a solution manifold

For the nonlinear residual

\[
\mathcal E(h)=0,
\]

different incoming hard data generally produce different solutions.

**Status:** `KNOWN_THEOREM` / standard well-posed scattering/Cauchy structure locally where the problem exists.

Thus the entire physical solution manifold maps to residual value zero.

---

# Iteration 3 — Residual-only injectivity fails on solutions

If `h_1 != h_2` are two solutions with distinct physical hard boundary data,

\[
E(h_1)=E(h_2)=0.
\]

Hence

\[
\boxed{E\text{ is not injective on a neighborhood containing those solution directions}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Correct the previous informal inverse notation

The notation

\[
G=D^{-1}
\]

used in perturbative recursion always meant an inverse after a boundary/Green prescription fixes the homogeneous part.

**Status:** previous project convention.

Likewise `E^-1` can only be meaningful on a fixed boundary-data fiber or after boundary variables are included explicitly.

**Status:** `PROVED_HERE` correction.

---

# Iteration 5 — Define boundary coordinate

Let

\[
\mathcal B(h)=a
\]

collect a complete reduced set of hard boundary/Cauchy/incoming data in the chosen patch.

**Status:** definition.

The precise functional space depends on whether the chart is Cauchy, retarded, advanced, or scattering/Møller.

---

# Iteration 6 — Augmented map

Define

\[
\boxed{
\mathfrak E(h)
=(\mathcal E(h),\mathcal B(h)).}
\]

**Status:** definition.

---

# Iteration 7 — Linearized augmented operator

At the vacuum,

\[
\boxed{
D\mathfrak E_0(h)=(Dh,Bh),
}
\]

where `B` is the linear boundary trace/data map.

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Well-posedness means augmented invertibility

A well-posed linear boundary/Cauchy problem states precisely that for admissible source `f` and boundary data `a`, there is a unique `h` solving

\[
Dh=f,
\qquad Bh=a,
\]

with continuous dependence in the chosen function spaces.

**Status:** `KNOWN_THEOREM` formulation of well posedness.

Therefore `(D,B)` is the correct invertible operator, not `D` alone.

---

# Iteration 9 — Nonlinear local inverse

If the nonlinear augmented map is smooth between appropriate Banach/tame spaces and its derivative `(DE,DB)` is invertible, a local inverse exists by the corresponding inverse-function theorem.

**Status:** `KNOWN_THEOREM` conditionally; Born–Janus analytic hypotheses `OPEN`.

This is a non-circular hard boundary statement, not a parent-HDA existence theorem.

---

# Iteration 10 — Correct pulled-back flat connection

Put a flat product affine connection on residual-plus-boundary data space.  Pull it back through `mathfrak E`:

\[
\boxed{
\Gamma^{\mathfrak E}
=(D\mathfrak E)^{-1}D^2\mathfrak E.
}
\]

**Status:** `PROVED_HERE` under local augmented invertibility.

---

# Iteration 11 — Linear boundary map simplification

If `B(h)` is linear in the chosen local field coordinate,

\[
D^2B=0.
\]

Then

\[
D^2\mathfrak E=(D^2E,0).
\]

**Status:** `PROVED_HERE`.

Nevertheless `(D E,D B)^{-1}` still depends on the boundary condition and selects the homogeneous completion.

---

# Iteration 12 — Boundary dependence is inside the connection

Thus even when the boundary coordinate has zero Hessian, the Christoffel map is

\[
\boxed{
\Gamma^{\mathfrak E}(u,v)
=(D E,D B)^{-1}(D^2E[u,v],0).
}
\]

**Status:** `PROVED_HERE`.

This is exactly a Green solution with **zero induced boundary variation** for the connection correction.

---

# Iteration 13 — Recover `G B`

At the vacuum, let `G_B` denote the solution operator

\[
(D,B)^{-1}(f,0).
\]

Then

\[
\boxed{
\Gamma_0^{\mathfrak E}(u,v)
=G_B E_2(u,v).
}
\]

**Status:** `PROVED_HERE`.

This is the precise meaning of the previous shorthand `Gamma_0=G B`.

---

# Iteration 14 — Define affine action on augmented target

Let

\[
\boxed{
\mathcal A(r,a)=(-r,R_0a),
}
\]

where `R_0` is an involutive linear grading/map on the chosen free hard boundary data.

**Status:** definition consistent with the earlier hard free grading.

---

# Iteration 15 — `A` is an affine involution

If

\[
R_0^2=I,
\]
then

\[
\boxed{\mathcal A^2=I.}
\]

Because `A` is linear, it preserves the flat product affine connection.

**Status:** `PROVED_HERE`.

---

# Iteration 16 — Correct hard source-target map

Define

\[
\boxed{
\mathscr J
=\mathfrak E^{-1}\mathcal A\mathfrak E.
}
\]

**Status:** `PROVED_HERE` conditionally on local augmented invertibility.

Then automatically `J^2=I` in the same source-target chart.

---

# Iteration 17 — On-shell restriction

For an exact solution with boundary data `a`,

\[
\mathfrak E(h)=(0,a).
\]

Therefore

\[
\boxed{
\mathfrak E(\mathscr Jh)=(0,R_0a).}
\]

**Status:** `PROVED_HERE`.

Thus `J` maps one physical solution to the solution with transformed boundary data.

---

# Iteration 18 — Møller interpretation

Let `W` map free boundary data to nonlinear solutions in the chosen branch:

\[
h=W(a).
\]

Then on shell,

\[
\boxed{
\mathscr J(W(a))=W(R_0a)
}
\]

for a same-boundary-chart involution.

**Status:** `PROVED_HERE`.

With distinct in/out charts this generalizes to the previously established cross-Møller maps `W_out R0 W_in^-1` and its inverse partner.

---

# Iteration 19 — Why residual-only `E^-1(-E)` is incomplete

On shell `E(h)=0`.  The expression `E^-1(0)` cannot know which boundary datum `a` was present.

Therefore it cannot represent the nontrivial scattering deck without an implicit boundary-fiber label.

**Status:** `PROVED_HERE`.

---

# Iteration 20 — Scope correction to the previous residual connection note

All formulas involving

\[
G=D^{-1}
\]
remain valid when read as `G_B`, the inverse with specified zero boundary correction.

All formulas involving `E^-1` must be read either:

- on a fixed boundary-data affine fiber; or
- as shorthand for the augmented inverse `mathfrak E^-1`.

**Status:** `PROVED_HERE` correction.

---

# Iteration 21 — Quadratic recursion survives

For a transformed solution/readout coefficient with prescribed transformed boundary data, the inhomogeneous quadratic correction still solves

\[
D J_2=-2E_2
\]

with the corresponding zero/known boundary correction.

Thus

\[
\boxed{J_2=-2G_B E_2}
\]

for the inhomogeneous part.

**Status:** `PROVED_HERE`.

---

# Iteration 22 — Cubic recursion survives

Likewise,

\[
\boxed{J_3=-6G_B E_2(h,G_B E_2(h,h))}
\]

for the inhomogeneous fixed-boundary coefficient in the same normalization, with explicit boundary-data Taylor contributions added if `R0 a` or `B(h)` is nonlinear in the chosen coordinates.

**Status:** `PROVED_HERE` under linear boundary coordinate/grading assumptions.

---

# Iteration 23 — Distinct in/out charts

For scattering, there are naturally two augmented charts

\[
\mathfrak E_{in}=(E,B_{in}),
\qquad
\mathfrak E_{out}=(E,B_{out}).
\]

The cross map is

\[
\boxed{
\mathscr J_{+-}
=\mathfrak E_{out}^{-1}\circ(-I,R_0)\circ\mathfrak E_{in}
}
\]

with the corresponding reverse map exchanging in/out.

**Status:** `PROVED_HERE` as the off-shell augmented analogue of the earlier on-shell Møller formula.

---

# Iteration 24 — Cross maps are inverse under compatible target involution

If the target operation squares to identity and the same residual/boundary conventions are used consistently,

\[
\boxed{
\mathscr J_{-+}\circ\mathscr J_{+-}=I
}
\]

on their common local domains.

**Status:** `PROVED_HERE` by composition of augmented charts.

---

# Iteration 25 — Connection between different charts

Each augmented chart pulls back the flat target connection:

\[
\nabla^{in}=\mathfrak E_{in}^*\nabla^0,
\qquad
\nabla^{out}=\mathfrak E_{out}^*\nabla^0.
\]

The cross map is affine between these two connections:

\[
\boxed{
\mathscr J_{+-}^*\nabla^{out}=\nabla^{in}.
}
\]

**Status:** `PROVED_HERE`.

This is more natural than demanding one same-chart global connection be invariant.

---

# Iteration 26 — Source-target connection picture

The hard Born geometry is therefore naturally a **pair of affine charts/connections linked by an affine source-target map**, not necessarily one global self-connection.

**Status:** `PROVED_HERE` on the augmented reduced hard construction.

This aligns with the emerging two-object/groupoid architecture.

---

# Iteration 27 — Physical boundary data are not new bulk DOF

Boundary/Cauchy data label the physical solutions of the one parent gravitational system; including them in an augmented coordinate map does not add a second bulk field.

**Status:** `PROVED_HERE`.

One must still avoid double-counting in/out data simultaneously as independent when they are linked by scattering.

---

# Iteration 28 — Scattering graph prevents doubling

The nonlinear scattering relation

\[
a_{out}=S(a_{in})
\]

makes the graph

\[
\{(a_{in},a_{out})\mid a_{out}=S(a_{in})\}
\]

carry only one independent set of hard data.

Status: previous `PROVED_HERE` in symplectic graph language.

Thus the augmented in/out charts remain compatible with one hard gravitational phase space.

---

# Iteration 29 — Relation to parent HDA

The augmented residual-boundary chart is a construction on a gauge-fixed/reduced hard boundary-value problem.  It does not itself provide the off-shell parent scalar constraint on arbitrary Cauchy data.

**Status:** `PROVED_HERE`.

The restricted Maurer–Cartan/HDA problem remains the local off-shell consistency requirement.

---

# Iteration 30 — Hard/local overlap corrected

The correct hard selector condition on an HDA-compatible readout is not merely equality with `D^3[E^-1(-E)]`.  It is equality with the third derivative of

\[
\boxed{
\mathfrak E_{out}^{-1}(-E,R_0B_{in})
}

or its same-chart specialization, modulo gauge/conormal terms.

**Status:** `PROVED_HERE` correction.

---

# Iteration 31 — Boundary nonlinearities

If the chosen asymptotic extraction map `B(h)` or free grading `R0` is nonlinear/state dependent, its Hessians contribute to the pulled-back connection and higher readout jets.

**Status:** `PROVED_HERE` by chain rule.

The simple formulas above assume linear boundary coordinates at the reference point.

---

# Iteration 32 — Soft/zero-mode lesson

In soft/Coulomb sectors, the appropriate boundary coordinate may include charges, Goldstones, memory/corner data rather than hard radiative free modes.

**Status:** `PROVED_HERE` structural inference from prior BMS decomposition.

This suggests replacing one global residual inverse by a family of augmented residual-boundary charts adapted to strata.

**Status:** `CONJECTURE` global architecture.

---

# Iteration 33 — Strong-field lesson

Loss of well-posed augmented invertibility can occur even when `DE` alone was never invertible to begin with.  The correct diagnostic is singularity of

\[
\boxed{D\mathfrak E=(DE,DB)}
\]

under the chosen boundary chart.

**Status:** `PROVED_HERE`.

This is the relevant branch/caustic/bifurcation indicator for the hard Born connection.

---

# Iteration 34 — Corrected constructive theorem

On a reduced hard patch where the augmented boundary-value map `mathfrak E` is a local diffeomorphism, pulling back the flat product connection yields a flat torsion-free no-new-DOF connection and the linear target operation `(-r,R0a)` pulls back to an affine source-target involution/isomorphism.

**Status:** `PROVED_HERE` conditionally.

This theorem is non-circular because boundary-value invertibility is a standard analytic property independent of the parent-HDA reconstruction problem.

---

# Iteration 35 — Final correction

The physically meaningful hard Born connection is

\[
\boxed{
\nabla^{Born}_{hard}
=\mathfrak E^*\nabla^{flat},
\qquad
\mathfrak E=(\text{equation residual},\text{complete hard boundary data}),
}
\]

not the residual-only pullback unless “inverse” is explicitly restricted to a fixed boundary-data fiber.

This corrected object retains the important constructive insight of the previous pass while removing its hidden injectivity flaw.

**Status:** `PROVED_HERE`.

---

## Status ledger

### `PROVED_HERE`

- Equation residual alone is not injective on a neighborhood containing distinct physical homogeneous/scattering solutions.
- The correct locally invertible hard coordinate is the augmented residual-boundary map `(E,B)`.
- The pulled-back connection is `(D mathfrak E)^-1 D^2 mathfrak E`; for linear boundary coordinates the boundary data still enter critically through the inverse.
- The correct source-target map is `mathfrak E^-1(-E,R0 B)` (or cross in/out version), and on shell it maps boundary data nontrivially.
- Previous `G=D^-1` Møller recursion formulas remain valid as boundary-conditioned inverses.
- In/out augmented charts carry naturally related pulled-back affine connections and cross maps affine between them.

### `KNOWN_THEOREM`

- Hyperbolic equations have physical homogeneous solution spaces before boundary/Cauchy data are fixed.
- Well-posed boundary/Cauchy problems are encoded by invertibility of the augmented operator `(D,B)` in suitable spaces.
- Local inverse-function theorem under analytic hypotheses.

### `REFUTED`

- The raw equation residual alone is a complete invertible coordinate on a hard scattering neighborhood with nontrivial physical free data.
- Residual-only `E^-1(-E)` without an implicit boundary-fiber label is a complete on-shell definition of the hard deck.

### `CONJECTURE`

- The required augmented maps are smooth local diffeomorphisms on a useful nonlinear hard scattering domain.
- Analogous augmented charts glue consistently to soft/Coulomb/BMS strata.

### `OPEN`

- Functional-analytic proof of augmented invertibility for the final Born–Janus hard equations.
- Explicit HDA-to-augmented-Møller cubic overlap.
- Boundary nonlinearities and soft/corner extension.
