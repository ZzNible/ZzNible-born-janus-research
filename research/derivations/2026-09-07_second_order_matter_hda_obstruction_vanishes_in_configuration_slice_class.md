# Second-order matter-HDA obstruction vanishes in the configuration-slice class

**Date:** 2026-09-07

## Purpose

The preceding pass reformulated the next Layer-II test as a second-order deformation/cohomology problem for the parent scalar constraint.  Before attempting a brute-force `O_2` calculation, one must determine which part of that obstruction can actually be nontrivial in the current preferred architecture.

This note proves a restricted but important result:

> on the reduced physical/gauge-fixed slice, if the two physical spatial metric readouts are configuration-only and each matter sector is an independent standard minimally coupled canonical sector, then the complete second-order **matter self/cross** contribution to the horizontal HDA obstruction class vanishes.  The would-be `{C_1,C_1}` matter obstruction is the second Taylor coefficient of the exact own-metric matter HDA and is therefore vertically exact; cross-sheet terms vanish by canonical independence and by the absence of physical gravitational momentum dependence.

Thus the immediately preceding proposal to search for a decisive second-order no-go in the raw matter `{C_1,C_1}` block is too broad.  The remaining second-order obstruction must involve the off-slice parent lift / gravity-readout equivariance / allowed `C_2` lift, not the intrinsic canonical matter HDA itself.

---

## 1. Restricted class

Work on a regular local gauge-fixed/reduced gravitational patch with Darboux coordinates

\[
(Q^A,P_A),
\qquad
\{Q^A,Q^B\}_{red}=0.
\]

Assume:

1. the physical spatial metric readouts are smooth functions of reduced configuration only,
   \[
   q_\sigma=q_\sigma(Q;\epsilon),\qquad \sigma=\pm;
   \]
2. no physical horizontal dependence on `P` is present in `q_\sigma`;
3. the two matter canonical sectors are independent;
4. each matter sector is standard own-metric minimally coupled matter and, at fixed `q_\sigma`, its scalar/momentum constraints obey the ordinary matter hypersurface-deformation algebra;
5. state-dependent FP lapse/shift pieces are treated as vertical descriptor/gauge-return terms and are quotiented in the horizontal obstruction class, as in the previous full-FP projection;
6. zero/boundary modes are excluded or fixed by the declared local boundary prescription.

Status: assumptions defining a restricted theorem.

---

## 2. Sheet-parity expansion of the spatial metrics

Use a straightened physical sheet coordinate so that the abstract sheet deck is

\[
X\mapsto -X.
\]

Write the physical metric embedding through second order as

\[
\boxed{
q_\sigma
=q_0+\sigma\epsilon h
+\frac{\epsilon^2}{2}c
+O(\epsilon^3),
\qquad \sigma=\pm1,
}
\]

where

- `h` is the odd first physical tangent;
- `c=B_2(h,h)` is the common even second jet, possibly elliptic/pseudodifferential and source-dependent.

Status: `PROVED_HERE` from the previously established straightened-deck embedding expansion.

Let indices on `h,c` be raised with `q_0` and write composition in matrix notation.  The inverse metrics are

\[
\boxed{
q_\sigma^{-1}
=q_0^{-1}
-\sigma\epsilon\,q_0^{-1}h q_0^{-1}
+\epsilon^2\left(
q_0^{-1}h q_0^{-1}h q_0^{-1}
-\frac12q_0^{-1}c q_0^{-1}
\right)
+O(\epsilon^3).
}
\]

Status: `PROVED_HERE` by direct inverse-matrix expansion.

Thus the first inverse-metric structure-function jet is odd,

\[
\boxed{\beta_{1,-}=-\beta_{1,+},}
\]

while the second is common/even,

\[
\boxed{\beta_{2,-}=\beta_{2,+}.}
\]

Status: `PROVED_HERE`.

This is the HDA structure-function counterpart of the common-even metric second jet.

---

## 3. Exact own-metric matter HDA

For one canonical matter sector on a fixed spatial metric `q_\epsilon`, denote the normal and spatial generators by

\[
H_\epsilon[N],
\qquad
D_\epsilon[\xi].
\]

For standard generally covariant minimally coupled matter,

\[
\boxed{
\{H_\epsilon[N],H_\epsilon[M]\}_{matter}
=D_\epsilon\!\left[
q_\epsilon^{ij}
(N\partial_jM-M\partial_jN)
\right].
}
\]

Status: `KNOWN_THEOREM` for ordinary canonical minimally coupled matter on a fixed ADM geometry.

Set

\[
w_j:=N\partial_jM-M\partial_jN.
\]

Expand smoothly

\[
H_\epsilon
=H_0+\epsilon H_1+\epsilon^2H_2+O(\epsilon^3),
\]

\[
D_\epsilon
=D_0+\epsilon D_1+\epsilon^2D_2+O(\epsilon^3),
\]

and

\[
q_\epsilon^{-1}
=\beta_0+\epsilon\beta_1+\epsilon^2\beta_2+O(\epsilon^3).
\]

No convention-dependent factor `1/2` is hidden in `H_2`; `H_2` denotes the actual coefficient of `epsilon^2` in this section.

---

## 4. First-order Taylor identity

Expanding the exact matter HDA at order `epsilon` gives

\[
\boxed{
\{H_0[N],H_1[M]\}
+\{H_1[N],H_0[M]\}
=
D_0[\beta_1 w]
+D_1[\beta_0 w].
}
\]

Status: `PROVED_HERE` by Taylor expansion of the exact HDA identity.

The right-hand side is entirely a spatial-diffeomorphism generator (including its first metric/readout deformation if the matter momentum generator itself depends on the geometry).

Therefore the first-order matter deformation is automatically compatible with its own HDA.

---

## 5. Second-order Taylor identity

At order `epsilon^2` the exact identity gives

\[
\boxed{
\begin{aligned}
&\{H_1[N],H_1[M]\}
+\{H_0[N],H_2[M]\}
+\{H_2[N],H_0[M]\}\\
&\qquad=
D_0[\beta_2 w]
+D_1[\beta_1 w]
+D_2[\beta_0 w].
\end{aligned}
}
\]

Status: `PROVED_HERE` by Taylor expansion.

Equivalently,

\[
\boxed{
\{H_1[N],H_1[M]\}
= -\delta_0H_2[N,M]
+\text{spatial-Diff terms},
}
\]

where

\[
\delta_0H_2[N,M]
:=\{H_0[N],H_2[M]\}
+\{H_2[N],H_0[M]\}.
\]

Status: `PROVED_HERE`.

Therefore the would-be second-order self-obstruction `{H_1,H_1}` is a first-order coboundary modulo spatial Diff.

In the horizontal quotient used throughout the project,

\[
\boxed{
[\{H_1,H_1\}]_H=0.
}
\]

Status: `PROVED_HERE` for the intrinsic matter-sector deformation complex.

---

## 6. The explicit second-order counterterm already exists

The previous identity is not merely an abstract cohomology statement.  The required `H_2` is explicitly supplied by the second Taylor coefficient of the exact minimally coupled matter Hamiltonian evaluated on

\[
q_\epsilon=q_0+\epsilon h+\frac{\epsilon^2}{2}c+\cdots.
\]

Thus on the reduced slice one does not have to invent a new scalar interaction to cancel `{H_1,H_1}`.

It is already contained in

\[
\boxed{
H_m[q_\epsilon,\psi]
}

through the chain rule and the common embedding jet `c=B_2(h,h)`.

Status: `PROVED_HERE`.

No new gravitational canonical pair is introduced by this second-order counterterm because `c` is reconstructed/forced data, not an independent coordinate.

Status: `PROVED_HERE` under the declared elliptic reconstruction hypothesis.

---

## 7. Cross-sheet matter brackets

Let the two matter sectors have independent canonical variables

\[
(\psi_+,\pi_+),
\qquad
(\psi_-,\pi_-).
\]

Then for functionals depending on their own matter sectors,

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{matter}=0
}
\]

at every perturbative order `r,s`.

Status: `PROVED_HERE` by canonical independence.

Now include the shared reduced gravitational phase space.  Because the physical metric readouts are configuration-only,

\[
H_+^{(r)}=H_+^{(r)}(Q,\psi_+,\pi_+),
\qquad
H_-^{(s)}=H_-^{(s)}(Q,\psi_-,\pi_-),
\]

with

\[
\frac{\delta H_\sigma^{(r)}}{\delta P_A}=0.
\]

Hence the reduced gravitational cross bracket is also zero:

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{grav,red}=0.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{red}=0
}
\]

for all orders in the physical configuration-only readout class, before reintroducing vertical FP descriptor terms.

Status: `PROVED_HERE`.

---

## 8. FP descriptor terms do not restore a horizontal matter obstruction on the normalized slice

The full parent readout contains vertical momentum dependence through the FP extension

\[
D\mathscr E=DF_SH+KQ
\]

and the state-dependent descriptor map `Phi`.

Previous passes established on the normalized gauge slice:

- the FP lapse reaction cancels the field-dependent relative-lapse defect;
- the FP shift reaction cancels the metric structure-function mismatch;
- the frozen `[J,N]V` momentum commutator is replaced by the correct vertical gauge variation in the full equivariant extension.

Statuses: previous `PROVED_HERE` results.

These pieces change the unreduced representative of the constraint bracket, but by construction they are vertical/gauge-return terms in the present restricted class.

Therefore the horizontal obstruction class can be represented by the reduced physical calculation of Sections 5--7.

Status: `PROVED_HERE` under the regular-reduction/full-FP assumptions.

---

## 9. Second-order matter obstruction theorem

Let the first Janus deformation of the parent scalar generator in the present class be denoted schematically by

\[
C_1=C_{1,+}^{m}+C_{1,-}^{m}
+\text{vertical FP representative terms}.
\]

Then the horizontal second-order source built only from the matter/readout block satisfies

\[
\boxed{
P_H\{C_1[N],C_1[M]\}_{matter+readout}
\in
\operatorname{Im}\delta_0,
}
\]

where `delta_0` is the linearized action of the symmetric parent constraint on an allowed second-order reduced matter/readout counterterm.

Equivalently, the quotient class vanishes:

\[
\boxed{
[\mathcal O_2^{matter}] =0.
}
\]

Status: `PROVED_HERE` under assumptions 1--6.

An explicit representative of the required second-order term is the second Taylor coefficient of the own-sheet minimally coupled matter Hamiltonians together with the common second metric/readout jet.

---

## 10. Scope correction to the previous proposed falsifier

The previous note proposed the broad second-order quantity

\[
P_H\{C_1,C_1\}
\]

as the next candidate obstruction source.

The present theorem shows that in the preferred configuration-slice/minimal-matter class its intrinsic matter contribution is automatically trivial.

Therefore:

\[
\boxed{
\texttt{REFUTED: the intrinsic second-order matter self/cross bracket }\{C_1,C_1\}
\texttt{ can by itself provide the decisive Layer-II no-go in the current configuration-only slice class.}
}
\]

Status: `REFUTED`.

This does **not** prove the full parent second-order deformation exists.  It removes only the intrinsic matter/readout part of the obstruction class.

---

## 11. Where a genuine second-order obstruction can still live

After the preceding cancellation, a nontrivial second-order class must involve at least one ingredient not present in the intrinsic reduced matter HDA:

1. failure to lift the reduced `H_2` / common embedding jet to a regular full phase-space FP-equivariant readout;
2. failure of the full normal/spatial descriptor map to integrate beyond its currently proved gauge-slice morphism;
3. a genuinely horizontal physical momentum dependence introduced by the required `C_2` lift;
4. gravity--readout terms that cannot be represented as the gauge variation of the full equivariant readout;
5. zero-mode/corner obstructions to the inverse elliptic operators;
6. loss of regularity/invertibility of the coupled constraint/gauge Jacobian.

Status: `PROVED_HERE` as an exhaustion statement relative to assumptions 1--6; actual occurrence of any item is `OPEN`.

---

## 12. All-order intrinsic matter corollary

The argument is not special to second order.

For each sheet, the **exact** minimally coupled matter Hamiltonian on the exact induced metric satisfies its own exact matter HDA.  Therefore every Taylor coefficient of the intrinsic same-sheet matter self-bracket is recursively canceled by higher Taylor coefficients of that same exact matter Hamiltonian and by the Taylor expansion of its own spatial structure function.

Cross-sheet matter brackets remain zero on the reduced configuration-only slice because the canonical matter sectors are independent and the readouts carry no physical `P` dependence.

Hence:

\[
\boxed{
\text{intrinsic canonical matter HDA does not generate a horizontal deformation obstruction at any perturbative order in the reduced configuration-only readout class.}
}
\]

Status: `PROVED_HERE` under assumptions 1--4 for the reduced intrinsic matter/readout algebra.

This is not an all-order proof of the **parent** HDA because the off-slice FP/gravity lift remains nontrivial.

---

## 13. Consequence for the role of the common second fundamental form

The common second metric jet

\[
c=\mathcal B_2(h,h)
\]

is not an arbitrary counterterm added to rescue the matter algebra.

It is independently fixed in its constraint-normal projection by the nonlinear gravitational constraint/gauge manifold:

\[
P_N\mathcal B_2
=-A_N^{-1}P_{RanA}F_{gg}^{(2)}.
\]

Status: previous `PROVED_HERE`.

The intrinsic matter HDA then automatically **uses** this same `c` in its second Taylor coefficient.

Therefore the real compatibility test is no longer

> can `c` cancel `{H_1,H_1}`?

because any exact metric Taylor expansion does so internally.

The real test is

\[
\boxed{
\text{is the }c\text{ forced by the one-parent gravitational constraint manifold liftable to a full FP-equivariant parent readout without new physical momentum dependence or extra DOF?}
}
\]

Status: `PROVED_HERE` as the revised mathematical target; existence is `OPEN`.

---

## 14. Revised obstruction object

Let

\[
C_2^{red}
\]

be the explicit reduced second-order term obtained from:

- the common metric second fundamental form;
- the second Taylor coefficient of both minimally coupled matter sectors;
- the reduced second-order relative-normal/descriptor data.

The next nontrivial quantity is the **lift defect**

\[
\boxed{
\mathfrak L_2
:=
\text{failure of }C_2^{red}
\text{ to admit a regular full phase-space extension }C_2^{ext}
\text{ satisfying the parent scalar/spatial algebroid equations.}
}
\]

Status: definition / `CONJECTURE` as the next falsifier.

A useful concrete form is to compare mixed second derivatives of the candidate equivariant extension along one horizontal physical tangent `h` and one normal gauge tangent `R[N]`:

\[
\boxed{
\mathfrak I_2(h,N)
:=
D^2\mathscr E[h,R[N]]
-D\bigl(K_-[Q R[N]]\bigr)[h]
-\text{required descriptor-reaction terms}.
}
\]

Its vertical component is adjustable by FP/gauge return.  A nonzero horizontal component for compact-support data would be a genuine obstruction to integrating the reduced second fundamental form into one parent Diff/HDA readout.

Status: `CONJECTURE` / next calculation.

---

## 15. Immediate practical next step

The most economical next calculation is therefore not a full `{C_1,C_1}` matter bracket.

Use the already explicit nonparallel mixed TT--scalar common jet

\[
\mathcal B_2^{TT,S}
\]

and compute its **normal derivative under the full FP horizontal/vertical splitting**.

Concretely:

1. keep the physical slice `B_2^{TT,S}` already derived;
2. differentiate the elliptic Green operator, scalar-harmonic projector and source-dependent CMC normal data along a parent normal gauge deformation;
3. include the induced variation of the FP inverse `M^{-1}` through
   \[
   \delta M^{-1}=-M^{-1}(\delta M)M^{-1};
   \]
4. subtract the exact gauge-return terms fixed by `Q` and `Phi`;
5. project the remainder horizontally.

If that horizontal mixed lift-curvature vanishes, the second-order parent lift passes on this benchmark.  If not, it gives the desired Layer-II no-go without confusing intrinsic matter HDA with the true obstruction.

---

## Claim-status summary

- `PROVED_HERE`: for `q_\pm=q_0\pm epsilon h+epsilon^2 c/2+...`, the first inverse-metric structure-function jet is odd and the second is common/even.
- `KNOWN_THEOREM`: a standard own-metric minimally coupled canonical matter sector satisfies the fixed-background matter HDA.
- `PROVED_HERE`: Taylor expansion of that exact HDA gives the displayed first- and second-order identities.
- `PROVED_HERE`: modulo spatial Diff, the intrinsic matter `{H_1,H_1}` term is a `delta_0`-exact second-order deformation and has zero horizontal class.
- `PROVED_HERE`: the required reduced `H_2` is explicitly the second Taylor coefficient of the exact own-sheet matter Hamiltonian evaluated on the common second metric/readout jet.
- `PROVED_HERE`: independent plus/minus matter sectors have zero direct cross matter bracket at all orders.
- `PROVED_HERE`: configuration-only physical readouts give zero reduced gravitational plus/minus matter cross bracket at all orders.
- `PROVED_HERE`: under the previously established full-FP vertical projection, descriptor/gauge-return representatives do not restore an intrinsic horizontal matter obstruction on the normalized slice.
- `PROVED_HERE`: the restricted second-order intrinsic matter/readout obstruction class vanishes, `[O_2^{matter}]=0`.
- `REFUTED`: the intrinsic second-order matter self/cross `{C_1,C_1}` block alone can furnish the decisive Layer-II no-go in the current configuration-slice/minimal-matter class.
- `PROVED_HERE`: the same intrinsic reduced matter-HDA cancellation extends recursively to all perturbative orders inside the exact own-metric canonical matter sector.
- `OPEN`: lift the reduced common second fundamental form and its matter Taylor coefficients to a regular full phase-space parent scalar generator.
- `CONJECTURE`: the first useful remaining second-order falsifier is the horizontal mixed lift-curvature of `B_2^{TT,S}` under a full normal FP deformation.
