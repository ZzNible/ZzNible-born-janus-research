# Tangential common readout modulus and normal-graph minimality at `O_2`

**Date:** 2026-09-10

## Executive result

The preceding passes closed the standard own-sheet matter + descriptor block at `O_2` and made the flat York normal solve explicit.  The remaining question was phrased as whether the nonlinear dynamics **forces** a common tangential/TT readout correction in addition to the constraint-normal piece.

In the current one-parent architecture, the answer is more precise:

\[
\boxed{
\text{the parent constraint geometry fixes the common second readout jet only modulo the tangent space of the constraint surface.}
}
\]

Let `A` be the linearized one-parent constraint map at the common point and let the common quadratic readout coefficient be `c_2`.  The second-fundamental-form equation has the form

\[
\boxed{A c_2+J_2(H,H)=0.}
\]

If `c_{2,N}` is one particular normal solution, then the full solution set is

\[
\boxed{
c_2=c_{2,N}+k_2,
\qquad
A k_2=0.
}
\]

Status: `PROVED_HERE`.

On the flat time-symmetric York patch,

\[
A=(L,M),
\qquad
Lh=\partial_i\partial_jh_{ij}-\Delta h,
\qquad
(Mk)_i=\partial^jk_{ij}-\partial_i k.
\]

A purely spatial transverse-traceless tensor `t_{ij}^{TT}` with zero momentum component satisfies

\[
Lt^{TT}=0,
\qquad
M(0)=0.
\]

Hence the tangent kernel contains a TT sector:

\[
\boxed{(t^{TT},0)\in\ker A.}
\]

Status: `PROVED_HERE`.

Therefore the scalar/vector constraints alone do **not** determine a common TT Hessian of the readout.

More importantly, the already-proved reference-leaf `O_2` HDA cancellation does not remove this ambiguity in the declared configuration-only class.  If one changes the common second readout coefficient by a fixed symmetric bilinear map

\[
\boxed{k_2(H,H)\in\ker A}
\]

that is configuration-only, spatial-Diff equivariant and lifted off the section by the same reference-leaf/full-FP rule, then:

1. the exact own-sheet matter HDA Taylor identity remains true because the second matter coefficient and the second inverse-metric/descriptor coefficient change together;
2. the plus/minus matter cross bracket remains zero because the matter phase spaces are independent and the readout remains configuration-only;
3. the reduced gravitational matter/readout bracket still has no horizontal `Q-P` pairing;
4. the descriptor block remains the Taylor expansion of the same geometric ADM pull-over;
5. the off-slice lift block remains vertical/equivariant by construction.

Thus the same `O_2` closure proof goes through for this family.

\[
\boxed{
\texttt{PROVED_HERE: local O2 HDA closure does not by itself select the tangential common readout Hessian within the declared class.}
}
\]

This is a **predictivity gap**, not an extra degree of freedom.  `k_2(H,H)` is a fixed bilinear reconstruction functional, not a new initial datum or canonical pair.

\[
\boxed{
\texttt{PROVED_HERE: tangential common readout freedom }\neq\texttt{ second graviton DOF.}
}
\]

However, it is generally not removable by one common nonlinear reparametrization of the parent physical coordinate.  If

\[
\mathscr E_\sigma(z)
=\bar g+\sigma Lz+\frac12B_2(z,z)+O(z^3)
\]

and one changes parent coordinates by

\[
z=z'+\frac12C(z',z')+O(z'^3),
\]

then

\[
\mathscr E_\sigma
=\bar g+\sigma Lz'
+\frac12\left(B_2+\sigma LC\right)(z',z')+O(z'^3).
\]

The coordinate-induced correction is **sheet-odd**, whereas a common `k_2` is sheet-even.  Consequently a generic common tangential Hessian cannot be removed simultaneously from both physical readouts by a single parent reparametrization.

Status: `PROVED_HERE`.

So the ambiguity is physically relevant at the level of the reconstruction map, even though it carries no independent Cauchy data.

This requires a scope correction to an earlier shorthand:

\[
\boxed{
\texttt{REFUTED: the one-parent constraints/HDA generically force a unique nonzero common TT readout at 2PM.}
}
\]

The correct statement is:

- common TT **may** occur and can be forced once additional evolution/readout conditions are specified;
- it need not be an independent graviton datum;
- but the one-parent constraint/HDA structure by itself fixes only the normal component and leaves a tangential common reconstruction modulus.

This does **not** refute the earlier result that nonlinear evolution can generate a forced common TT particular solution in a more fully specified completion.  It corrects the word “forced” when only the current constraint/HDA architecture is assumed.

A canonical mathematical selector exists.  On a Hilbert/York patch with the `L^2` splitting

\[
\mathcal E=\overline{\operatorname{Ran}A^\dagger}\oplus\ker A,
\]

the unique minimum-norm solution of

\[
Ac_2=-J_2
\]

is

\[
\boxed{
c_{2,N}
=-A^\dagger(AA^\dagger)^{-1}J_2.
}
\]

Status: `KNOWN_THEOREM` / Moore--Penrose normal solution, specialized here to the regular elliptic patch.

Choosing

\[
\boxed{k_2=0}
\]

therefore defines the **normal-graph completion** at `O_2`.

But:

\[
\boxed{
\texttt{CONJECTURE: minimum-norm/normal-graph minimality is the physically correct Born--Janus selector.}
}
\]

It is mathematically natural, not yet derived from Janus/JSG/Born geometry.

The next discriminating step is no longer to ask whether `O_2` closure fixes `k_2`; it does not.  The useful test is to confront candidate geometric selectors with the fixed normal projection:

\[
\boxed{
A B_2^{candidate}(H,H)
\stackrel{?}{=}
-J_2(H,H).
}
\]

This can be applied to:

- inverse-soldering;
- exponential/dynamic-soldering `g_\pm=g_0\exp(\pm X)`;
- any JSG/Born-inspired midpoint prescription;
- the minimal normal-graph choice itself.

A candidate whose normal projection fails this equation is `REFUTED` in the current one-parent `O_2` class.  Candidates that pass differ only in their tangential/common reconstruction functional, which can then be tested against Kerr, weak-field lensing/cosmology or higher-order consistency.

---

## 1. Constraint-surface geometry

Let the parent constraint surface near a regular point be defined by

\[
\boxed{F(z)=0.}
\]

Let

\[
A:=DF|_{z_0}.
\]

Status: definition.

Take a physical tangent `H` with

\[
\boxed{AH=0.}
\]

and a curve on the constraint surface

\[
z(\epsilon)=z_0+\epsilon H+\epsilon^2c_2+O(\epsilon^3).
\]

With the no-factorial coefficient convention used in the project,

\[
F(z(\epsilon))
=\epsilon AH
+\epsilon^2\left(Ac_2+\frac12D^2F[H,H]\right)
+O(\epsilon^3).
\]

Hence

\[
\boxed{
Ac_2=-\frac12D^2F[H,H].
}
\]

After the previously declared range projection/source dressing this is the stored equation

\[
\boxed{Ac_2+J_2(H,H)=0.}
\]

Status: `PROVED_HERE` / ordinary second differentiation of the constraint manifold.

---

## 2. Affine solution space

Let `c_{2,N}` be one solution:

\[
Ac_{2,N}=-J_2.
\]

For any `k_2` satisfying

\[
Ak_2=0,
\]

one has

\[
A(c_{2,N}+k_2)=-J_2.
\]

Conversely, if `c_2` and `c'_2` solve the same equation,

\[
A(c_2-c'_2)=0.
\]

Thus

\[
\boxed{
\{c_2:Ac_2=-J_2\}
=c_{2,N}+\ker A.
}
\]

Status: `PROVED_HERE`.

This is the exact mathematical origin of the tangential ambiguity.

---

## 3. TT lies in the tangent kernel on the flat York benchmark

At the flat time-symmetric point,

\[
A=(L,M).
\]

Let `t^{TT}` obey

\[
\partial^jt^{TT}_{ij}=0,
\qquad
\delta^{ij}t^{TT}_{ij}=0.
\]

Then

\[
Lt^{TT}
=\partial_i\partial_jt^{TT}_{ij}
-\Delta\operatorname{tr}t^{TT}
=0.
\]

Taking zero second-order momentum correction in this particular tangent direction also gives

\[
M(0)=0.
\]

Therefore

\[
\boxed{(t^{TT},0)\in\ker A.}
\]

Status: `PROVED_HERE`.

So the constraints do not determine the TT component of a second-order tangent correction.

---

## 4. Normal solution and minimum norm

On the regular elliptic patch use the orthogonal splitting induced by the selected York `L^2` pairing.

The normal representative belongs to

\[
\operatorname{Ran}A^\dagger.
\]

Write

\[
c_{2,N}=A^\dagger u.
\]

Then

\[
AA^\dagger u=-J_2,
\]

so

\[
\boxed{
c_{2,N}=-A^\dagger(AA^\dagger)^{-1}J_2.}
\]

Status: previous/current `PROVED_HERE` on the fixed nonzero-mode elliptic patch.

The orthogonality relation

\[
\operatorname{Ran}A^\dagger\perp\ker A
\]

implies

\[
\|c_{2,N}+k_2\|^2
=\|c_{2,N}\|^2+\|k_2\|^2
\]

for `k_2 in ker A`.

Therefore `c_{2,N}` is the unique minimum-norm solution.

Status: `KNOWN_THEOREM` / direct Hilbert-space orthogonality on the declared closed-range patch.

---

## 5. Why this does not eliminate a common TT physically

The minimum-norm normal solution is a canonical mathematical representative of the constraint solve.  But the physical metrics are **readouts**, not merely coordinates on the constraint surface.

Adding a fixed map

\[
\boxed{k_2(H,H)\in\ker A}
\]

changes the average physical readout

\[
\frac12(g_++g_-)
\]

at second order.

It can therefore change curvature observables/geodesics even though it adds no canonical datum.

Status: `PROVED_HERE` at the level of the readout map.

Thus “zero DOF” and “physically irrelevant” must not be conflated.

---

## 6. One-parent coordinate reparametrization cannot generically remove the common even term

Let the two physical readouts in a reduced coordinate `z` be

\[
\boxed{
\mathscr E_\sigma(z)
=\bar g+\sigma Lz+\frac12B_2(z,z)+O(z^3).
}
\]

Make one common coordinate transformation

\[
\boxed{z=z'+\frac12C(z',z')+O(z'^3).}
\]

Substitution gives

\[
\boxed{
\mathscr E_\sigma(z')
=\bar g+\sigma Lz'
+\frac12\left[B_2(z',z')+\sigma LC(z',z')\right]
+O(z'^3).
}
\]

Status: `PROVED_HERE`.

The coordinate contribution has opposite signs on the two sheets.  Therefore a sheet-even shift

\[
B_2\mapsto B_2+k_2
\]

cannot generically be canceled in both readouts by one `C`.

Status: `PROVED_HERE`.

This is why the tangential common Hessian is a reconstruction ambiguity, not merely a trivial coordinate coefficient.

---

## 7. `O_2` HDA does not select `k_2` in the current class

Assume:

1. `k_2(H,H)` is a fixed symmetric bilinear functional;
2. it is configuration-only on the reduced slice;
3. it is spatial-Diff equivariant;
4. the sheet lapse/shift are recomputed from the changed physical readout using the same source evolution vector;
5. the off-slice extension is the same reference-leaf/full-FP equivariant lift;
6. the normal constraint equation remains satisfied, i.e. `Ak_2=0`.

Status: declared class for this theorem.

### Matter block

Each sheet remains ordinary minimally coupled matter in its own metric.  Its exact HDA therefore remains true.  Taylor expanding the new metric family changes `H_2` and the inverse-metric structure coefficient `beta_2` coherently.

Hence the second-order own-sheet matter HDA cancellation remains exact.

Status: `PROVED_HERE`.

### Cross-sheet matter block

The two matter phase spaces remain independent, so their intrinsic canonical cross bracket is zero.

Because the changed readout remains configuration-only, the shared reduced gravitational bracket between two readout/matter coefficients still has no `Q-P` pairing.

Status: `PROVED_HERE`.

### Descriptor block

The descriptor is recomputed from the same source deformation and changed sheet metric.  Therefore it remains the ADM decomposition of one parent source vector and satisfies the same exact deformation-morphism identity before Taylor expansion.

Status: `PROVED_HERE` locally.

### Lift block

The changed slice readout is extended by the same equivariant reference-leaf prescription.  Its vertical reaction is therefore fixed and the horizontal lift curvature is again removed by the differentiated equivariance identity.

Status: `PROVED_HERE` within the same regular reference-leaf assumptions as the stored `O_2` PASS.

Consequently the previous blockwise proof is insensitive to the choice of `k_2` satisfying 1--6:

\[
\boxed{\mathcal O_2^{ref}=0}
\]

still holds.

Status: `PROVED_HERE` in the declared local class.

---

## 8. What “forced common TT” can legitimately mean

There are three distinct statements:

### A. Constraint-forced normal common correction

\[
Ac_{2,N}=-J_2.
\]

This is fixed once the parent constraint surface and boundary prescription are fixed.

Status: `PROVED_HERE`.

### B. Evolution-forced tangential/common particular correction

A more fully specified readout law or independent evolution condition may yield an equation whose particular solution has a TT component.

Such a TT term can be entirely determined by the existing state and still carry no new homogeneous datum.

Status: previous `PROVED_HERE` as a possibility in the analyzed nonlinear evolution settings; its presence in the current minimal master action is not established.

### C. Independent homogeneous TT datum

This would be a new canonical gravitational pair.

It is excluded by the current one-parent completion requirements and has not appeared in the tested local Dirac counts.

Status: `PROVED_HERE` through the tested order/class.

The project must not conflate A, B and C.

---

## 9. Scope correction to previous wording

The current architecture contains one Holst kinetic gravitational sector.  The readout coframes `e_±` are graph-constrained auxiliaries and do not satisfy separate Einstein evolution equations.

Therefore there is no automatic second hyperbolic equation for the common readout TT component merely from introducing `e_±`.

Status: `PROVED_HERE` by the master-action construction.

Hence:

\[
\boxed{
\texttt{REFUTED: a nonzero common TT is generically forced by the one-parent constraints/HDA alone.}
}
\]

The surviving, correctly scoped earlier statement is:

\[
\boxed{
\text{common TT is allowed and may be forced by an additional nonlinear reconstruction/evolution law, without becoming a second graviton.}
}
\]

Status: `PROVED_HERE` as the corrected logical relation.

---

## 10. Normal-graph completion as a minimal selector

Set

\[
\boxed{k_2=0.}
\]

Then

\[
\boxed{c_2=c_{2,N}=-A^\dagger(AA^\dagger)^{-1}J_2.}
\]

This is the unique York-orthogonal/minimum-norm constraint-compatible common correction.

Status: `PROVED_HERE` mathematically on the regular patch.

Calling it the **physical** Born--Janus completion requires an additional principle.

Possible motivations include:

- minimality: no tangential common structure unless required;
- normal graph/exponential-map geometry of the constraint surface;
- a Born/soldering variational principle;
- a JSG-compatible discrete reconstruction symmetry.

None has yet selected `k_2=0` uniquely from physics.

Status: `CONJECTURE` for physical selection.

---

## 11. Candidate-selector equation

Let a proposed geometric relation predict a quadratic common coefficient

\[
B_2^{cand}(H,H).
\]

A necessary condition for compatibility with the one-parent constraint graph is

\[
\boxed{
A B_2^{cand}(H,H)=-J_2(H,H).
}
\]

Status: `PROVED_HERE`.

Equivalently,

\[
\boxed{
P_N B_2^{cand}=c_{2,N}
}
\]

with `P_N` the selected normal projector.

A failure of this equation is a real `O_2` no-go for that candidate readout relation in the current class.

Status: `PROVED_HERE`.

If it passes, the residual

\[
\boxed{k_2^{cand}:=B_2^{cand}-c_{2,N}}
\]

lies in `ker A` and is precisely the tangential/common reconstruction datum to be tested against independent physics.

Status: `PROVED_HERE`.

---

## 12. Immediate tests suggested by the selector

### Inverse-soldering

The inverse-soldering relation predicts a definite quadratic term once the first tangent and soldering jet are specified.  Its normal projection can now be tested directly with the explicit flat York `A`.

Status: `OPEN`.

### Exponential/dynamic soldering

For

\[
g_\pm=g_0\exp(\pm X),
\]

the common second term is schematically

\[
\frac12g_0X^2
\]

in the fixed-matrix chart, plus any dynamic `g_0/soldering` correction.

Its normal projection must satisfy the same selector equation.

Status: `OPEN`.

### Kerr/JSG benchmark

Candidates that survive the local constraint projection can still differ in `k_2`.  Strong-field charge/parity information such as `M->-M`, `J->J` can then act as an independent selector.

Status: `CONJECTURE` as a selection strategy.

---

## 13. Research consequence

The current one-parent program has crossed an important boundary:

\[
\boxed{
\text{consistency at }O_2\text{ is no longer the only issue; predictivity of the readout Hessian is now explicit.}
}
\]

The current local theory data determine:

- the linear physical odd readout;
- the vertical/gauge-even lift;
- the common constraint-normal quadratic correction;
- the own-sheet matter/descriptor Taylor structure;
- the local HDA closure and zero-DOF rank.

They do **not** yet determine:

\[
\boxed{k_2\in\ker A}
\]

for the common tangential readout.

Status: `PROVED_HERE`.

This is not a failure of consistency, but it prevents calling the `O_2` completion unique until an additional geometric/physical selector is supplied.

---

## 14. Claim-status summary

### `PROVED_HERE`

1. The second-fundamental constraint equation determines the common quadratic correction only modulo `ker A`.
2. On the flat time-symmetric York patch, spatial TT tensors lie in the kernel of the linear constraint operator, so scalar/vector constraints do not select a common TT Hessian.
3. A fixed tangential bilinear `k_2 in ker A` is reconstruction data, not a new canonical/Cauchy pair.
4. One common nonlinear reparametrization of the parent physical coordinate changes the quadratic readouts with opposite sheet parity and therefore cannot generically remove a sheet-even common `k_2` from both readouts.
5. Within the declared configuration-only, Diff-equivariant, same-descriptor, reference-leaf class, the existing `O_2` HDA blockwise proof remains valid after adding such a `k_2`; closure does not select it.
6. The current one-parent graph master action does not supply a separate hyperbolic Einstein equation for the auxiliary readout coframes.
7. Any candidate quadratic readout must satisfy the normal selector `A B_2^{cand}=-J_2`; if it does, its residual relative to the normal solution lies in `ker A`.
8. The unique York minimum-norm/normal solution is `c_{2,N}=-A^dagger(AA^dagger)^-1J_2` on the regular elliptic patch.

### `KNOWN_THEOREM`

1. The regular second-fundamental-form equation fixes normal acceleration modulo tangent vectors.
2. On a closed-range Hilbert patch, `Ran A^dagger` is orthogonal to `ker A`, and the Moore--Penrose/normal solution is the unique minimum-norm solution.

### `REFUTED`

1. The one-parent constraints/HDA alone generically force a unique nonzero common TT readout at `O_2`.
2. Any tangential/common readout ambiguity is automatically a second graviton degree of freedom.
3. A common sheet-even quadratic readout Hessian can generically be removed by one nonlinear reparametrization of the common parent coordinate.

### `CONJECTURE`

1. The minimum-norm normal-graph choice `k_2=0` is the physically correct minimal Born--Janus completion.
2. Kerr/JSG/Born/soldering data can supply an independent physical selector for the tangential common Hessian.

### `OPEN`

1. Test inverse-soldering and exponential/dynamic-soldering quadratic predictions against `A B_2=-J_2`.
2. Determine whether a surviving candidate fixes a nonzero `k_2` and whether it passes Kerr/weak-field/cosmological benchmarks.
3. Extend the selector to curved/strong-field patches and zero/boundary modes.
4. Higher-order and QFT consistency remain downstream.
