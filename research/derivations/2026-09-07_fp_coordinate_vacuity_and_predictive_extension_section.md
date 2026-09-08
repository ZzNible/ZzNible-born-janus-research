# FP-coordinate vacuity and the missing predictive extension section

**Date:** 2026-09-07

## Purpose

The preceding pass proposed the fixed-boundary first-normal-jet curvature

\[
\Omega_{AB}^{(2),geom}
=N_{AB}^{geom}-N_{BA}^{geom}
-\{h_A^{(1)},h_B^{(1)}\}_{phys}|_{\mathcal S}
\]

as the next local selector for the strict second-order Born--Janus extension.

That proposal is only predictive if the first normal jet

\[
N_{AB}^{geom}
=\partial_A h_B^{(2),geom}|_{\mathcal S}
\]

is fixed by a geometric prescription **independently of the very closure equation being tested**.

This note proves that the current rule

> off-slice dependence is generated only by normalized FP coordinates `Y=M^{-1}chi`, equivariant extension, and the geometric descriptor map `Phi`

is not, by itself, such a restriction.  In the local Abelianized normal form used to prove unrestricted formal closure, the normalized FP coordinates are exactly the gauge coordinates.  Therefore arbitrary homotopy repairs are already arbitrary functions of `Y`.

The consequence is not an existence no-go.  It is a **predictivity/no-circularity theorem**: before the second-order relative class can be used as a genuine discriminator, the project must specify a closure-independent extension section (or an equally restrictive functional class) that fixes the off-slice first jet.

This partially supersedes the interpretation of Section 10 of `2026-09-07_bigraded_fp_order_correction_and_fixed_boundary_normal_jet_curvature.md`: the displayed `Omega_AB` remains a valid necessary residual for any **pre-specified** strict extension, but is not yet an independent selector when `N_AB` is itself obtained from an arbitrary full-FP extension of the unknown deformed parent.

---

## 1. Local Abelianized reference system

Use the already established regular finite-dimensional local normal form

\[
(T^A,P_A;Q^a,P_a)
\]

with reference first-class constraints

\[
\boxed{C_A^{(0)}=P_A.}
\]

A deformed family is written

\[
\boxed{
C_A=P_A+h_A(T,Q,P;\varepsilon),
}
\]

where the notation `P` inside `h_A(T,Q,P)` denotes the **physical** momenta `P_a`; by construction `h_A` is independent of the gauge momenta `P_A`.

Status: `KNOWN_THEOREM` for the local Abelianization normal form under the regular finite-dimensional hypotheses; the displayed deformation notation is the previous project construction.

The strong Abelian closure equation is

\[
\boxed{
\partial_Ah_B-\partial_Bh_A
=\{h_A,h_B\}_{phys}.
}
\]

Status: previous `PROVED_HERE`.

---

## 2. Choose the canonical gauge slice

Take the local gauge conditions

\[
\boxed{\chi^A=T^A.}
\]

The gauge slice is therefore

\[
\mathcal S:\quad T^A=0.
\]

Status: construction / admissible canonical local gauge choice in the Abelianized chart.

The exact FP matrix of the **deformed** constraints is

\[
\mathcal M^A{}_B
:=\{\chi^A,C_B\}
=\{T^A,P_B+h_B\}.
\]

Because `h_B` has no dependence on the gauge momenta `P_A`,

\[
\{T^A,h_B\}=0,
\]

while

\[
\{T^A,P_B\}=\delta^A{}_B.
\]

Hence

\[
\boxed{\mathcal M^A{}_B=\delta^A{}_B}
\]

**exactly**, not merely perturbatively.

Status: `PROVED_HERE` by direct canonical calculation.

---

## 3. FP-coordinate collapse lemma

The normalized FP coordinates are defined by

\[
Y^A=(\mathcal M^{-1})^A{}_B\chi^B.
\]

Using `M=I` and `chi=T`,

\[
\boxed{Y^A=T^A.}
\]

Status: `PROVED_HERE` exactly in the regular Abelianized chart.

Therefore the condition

\[
\boxed{
\text{``off-slice dependence occurs only through }Y\text{''}
}
\]

is, in this chart, simply the condition

\[
\boxed{
\text{``off-slice dependence may be an arbitrary smooth function of }T\text{''.}
}
\]

Status: `PROVED_HERE`.

This is the central observation of the pass.

It does **not** mean that all other Born--Janus geometric restrictions are vacuous.  It means specifically that the `Y-only` clause adds no restriction to the arbitrary gauge-coordinate dependence already present in the unrestricted Abelianized deformation problem.

Status: `PROVED_HERE`.

---

## 4. The unrestricted homotopy repair is already an FP-coordinate repair

At Janus order `n`, the Abelianized closure equation has the form

\[
\boxed{d_T h^{(n)}=S^{(n)},}
\]

with

\[
d_TS^{(n)}=0
\]

once lower orders close.

Status: previous `PROVED_HERE` in the formal finite-dimensional model.

On a star-shaped gauge-coordinate patch the radial Poincare homotopy gives

\[
\boxed{
(KS^{(n)})_A(T,Q,P)
=\int_0^1 ds\,s\,T^B S_{BA}^{(n)}(sT,Q,P).
}
\]

Status: `KNOWN_THEOREM` / previous project use of the Poincare homotopy formula.

Since

\[
Y=T,
\]

this may be written identically as

\[
\boxed{
(KS^{(n)})_A(Y,Q,P)
=\int_0^1 ds\,s\,Y^B S_{BA}^{(n)}(sY,Q,P).
}
\]

Status: `PROVED_HERE` by substitution.

Thus every unrestricted local homotopy repair is already a smooth function of the normalized FP coordinates and the physical variables.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: requiring only normalized-FP-coordinate dependence excludes the unrestricted local homotopy repair.}
}
\]

---

## 5. General fixed-boundary solution and its ambiguity

Let the physical geometry prescribe a boundary value

\[
\bar h_A^{(n)}(Q,P)
:=h_A^{(n)}(0,Q,P).
\]

One solution of

\[
d_Th^{(n)}=S^{(n)}
\]

with that boundary value is

\[
\boxed{
h_A^{(n)}
=\bar h_A^{(n)}+(KS^{(n)})_A.
}
\]

Status: previous `PROVED_HERE`.

If `h` and `h'` are two solutions with the same source and the same boundary value, their difference

\[
a_A:=h'_A-h_A
\]

satisfies

\[
\boxed{d_Ta=0,\qquad a|_{T=0}=0.}
\]

Status: `PROVED_HERE` by subtraction.

On a contractible patch, Poincare's lemma gives locally

\[
\boxed{a_A=\partial_A G}
\]

for some scalar `G(T,Q,P)`.  Preserving the boundary value requires

\[
\partial_A G|_{T=0}=0.
\]

Status: `KNOWN_THEOREM` plus the displayed boundary condition.

Thus the local fixed-boundary solution space is an affine family

\[
\boxed{
h_A^{(n)}
=\bar h_A^{(n)}+(KS^{(n)})_A+\partial_A G,
\qquad
\partial_A G|_0=0.
}
\]

Status: `PROVED_HERE` in the regular finite-dimensional Abelianized model.

Because `T=Y`, the entire ambiguity may again be written as an arbitrary admissible function of the normalized FP coordinates.

Status: `PROVED_HERE`.

---

## 6. What closure fixes at the first normal jet

Define

\[
N_{AB}^{(n)}
:=\left.\partial_Ah_B^{(n)}\right|_{T=0}.
\]

Restricting

\[
\partial_Ah_B^{(n)}-\partial_Bh_A^{(n)}=S_{AB}^{(n)}
\]

to the boundary gives

\[
\boxed{
N_{AB}^{(n)}-N_{BA}^{(n)}
=S_{AB}^{(n)}|_{T=0}.
}
\]

Status: `PROVED_HERE`.

Hence closure fixes the **antisymmetric** part of the first normal jet.

The ambiguity `partial_A G` changes the first jet by

\[
\delta N_{AB}
=\partial_A\partial_B G|_0,
\]

which is symmetric in `A,B`.

Therefore

\[
\boxed{
N_{(AB)}^{(n)}
\text{ remains arbitrary under closure, while }
N_{[AB]}^{(n)}
\text{ is fixed by }S_{AB}^{(n)}.
}
\]

Status: `PROVED_HERE` in the Abelianized model.

This is useful conceptually: the second-order closure equation itself can always manufacture the required antisymmetric normal jet through the homotopy term.  The normal-jet curvature becomes predictive only when the geometric construction fixes `N_AB` **before** the closure equation is imposed.

Status: `PROVED_HERE`.

---

## 7. Scope correction to the fixed-boundary normal-jet curvature

The previous pass defined

\[
\Omega_{AB}^{(2),geom}
=N_{AB}^{geom}-N_{BA}^{geom}
-F_{AB}^{(2)}|_{\mathcal S},
\]

where

\[
F_{AB}^{(2)}=\{h_A^{(1)},h_B^{(1)}\}_{phys}.
\]

For any **pre-specified** geometric extension, the condition

\[
\boxed{\Omega_{AB}^{(2),geom}=0}
\]

is a valid necessary second-order closure test.

Status: `PROVED_HERE`; previous result retained with clarified hypothesis.

But if `N_AB^{geom}` is obtained by saying only

> choose a full FP-equivariant extension of the final deformed first-class parent,

then the test is circular.  Once the parent is already first class, the leafwise equivariant extension theorem supplies the required off-slice transport; in Abelianized coordinates the same freedom is precisely the arbitrary `Y=T` dependence displayed above.

Status: `PROVED_HERE` by combining the FP-coordinate collapse lemma with the previous conditional equivariant-extension theorem.

Therefore

\[
\boxed{
\texttt{REFUTED: the fixed-boundary normal-jet curvature is an independent selector when its normal jet is defined only through an arbitrary full-FP extension of the unknown final parent.}
}
\]

The residual is still meaningful for a **fixed extension prescription chosen independently of closure**.

Status: `PROVED_HERE`.

---

## 8. Rule 7 of `C_geom^strict` is insufficient by itself

The current strict-class rule says, schematically,

\[
\boxed{
\text{off-slice dependence only through }Y=M^{-1}\chi,
\text{ equivariant extension, and }\Phi.
}
\]

In the canonical Abelianized gauge,

\[
Y=T,
\]

so this rule allows the full local gauge-coordinate functional freedom unless additional restrictions are imposed on the allowed functions of `Y` or on how the equivariant extension is selected.

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\texttt{REFUTED: the current FP-coordinate clause alone makes }\mathcal C_{geom}^{strict}\texttt{ a predictive subset of }\mathcal C_{unres}.
}
\]

Important scope: other rules of `C_geom^strict` -- exact own-sheet minimal matter, fixed `f_1`, geometrically constrained `f_2`, no new pair, fixed pure-gravity sector -- can still be restrictive.  The statement is only that **the off-slice FP clause itself does not eliminate the homotopy freedom**.

Status: `PROVED_HERE`.

---

## 9. The missing mathematical datum is a section of the restriction map

Let

\[
r:\mathcal C_{off}\to\mathcal C|_{\mathcal S}
\]

be restriction to the normalized slice.

The physical reduced construction gives

\[
c_S\in\mathcal C|_{\mathcal S}.
\]

A genuinely predictive off-slice prescription must provide a **section**

\[
\boxed{
\mathfrak s_{ext}:\mathcal C|_{\mathcal S}\to\mathcal C_{off}
}
\]

such that

\[
\boxed{r\circ\mathfrak s_{ext}=\mathrm{id}.}
\]

Status: definition.

Crucially, `s_ext` must be specified independently of the equation

\[
\delta_0C_2=S_2
\]

whose solvability is being tested.

Status: `PROVED_HERE` as the no-circularity requirement implied by Sections 3--8.

Once such a section is given, the second-order residual becomes a real selector:

\[
\boxed{
\mathcal O_2
:=\delta_0\,\mathfrak s_{ext}(c_{2,S}^{geom})-S_2.
}
\]

Status: definition / proposed corrected obstruction object.

A compact-support physical component

\[
\boxed{P_H\mathcal O_2\neq0}
\]

cannot then be removed by an arbitrary new FP-clock homotopy without leaving the declared extension prescription.

Status: `PROVED_HERE` as the logical falsification criterion once `s_ext` is fixed.

Without such a section, the local unrestricted homotopy theorem shows that the existence question can be repaired by choosing the off-slice dependence after seeing `S_2`.

Status: `PROVED_HERE` in the Abelianized model.

---

## 10. Equivalent formulation: restrict the kernel of the boundary map

Instead of specifying a unique section, one may specify an allowed ambiguity space

\[
\mathcal K_{adm}\subset\ker r.
\]

Then the admissible extensions form

\[
\boxed{
\mathfrak s_{ext}(c_S)+\mathcal K_{adm}.
}
\]

Status: definition.

Predictivity requires

\[
\boxed{
\mathcal K_{adm}
\text{ to be strictly smaller than the arbitrary smooth }Y\text{-dependent kernel.}
}
\]

Status: `PROVED_HERE` as a necessary condition for avoiding the unrestricted-homotopy collapse.

Possible restrictions include, separately or jointly:

- a fixed spatial pseudodifferential order/principal symbol;
- a fixed elliptic Green operator and boundary prescription;
- a pre-specified field-space/Ehresmann connection;
- a fixed Born/soldering/complex-structure reconstruction rule;
- a variational/Helmholtz condition derived before closure;
- a fixed causal/two-boundary prescription;
- strict matter-minimality plus absence of direct cross-matter kernels;
- no new canonical pair and no new homogeneous data.

Status: `CONJECTURE` as candidate ways to define `K_adm`; no uniqueness claim is made for any item here.

---

## 11. A minimal closure-independent candidate: reference connection data

The least radical next move is not to invent another physical field.  It is to select a geometric connection from the already existing parent variables and boundary prescription **before** solving the Janus deformation equation.

Abstractly let

\[
\boxed{Q_*}
\]

be such a pre-specified field-space connection on the one-parent phase space, with horizontal projector

\[
\boxed{H_*=I-R_*Q_* .}
\]

Status: `CONJECTURE` as a completion datum.

A candidate `Q_*` may be elliptic/pseudodifferential and built from the ordinary gravity variables, gauge conditions and fixed boundary data; it must not be a new canonical pair.

Status: `CONJECTURE`.

Then the physical slice readout can be extended by a fixed rule

\[
\boxed{\mathscr E_*:=\mathfrak s_{Q_*}(F_S)}
\]

and its normal jet is computed from `Q_*`, rather than chosen retrospectively to cancel the deformed HDA residual.

Status: `CONJECTURE` / proposed architecture repair.

The parent scalar is then asked to satisfy simultaneously

\[
\boxed{
X_{C_{BJ}}\text{ is Hamiltonian/first-class}
}
\]

and

\[
\boxed{
D\mathscr E_*[X_{C_{BJ}}]
=K_{\Phi_*}(\mathscr E_*)
}
\]

with the already required physical source sign and matter minimality.

Status: `CONJECTURE` / corrected inverse problem.

This is non-circular because `E_*` is fixed before `C_BJ` is adjusted for closure.

Status: `PROVED_HERE` as a logical distinction, conditional on actually specifying `Q_*` independently.

---

## 12. Why this does not force a preferred physical foliation

A pre-specified connection is not automatically a preferred physical slicing.  A gauge connection is a rule for choosing representatives/horizontal lifts; different regular local choices may describe the same physical quotient if their transition maps are canonical and the resulting physical construction glues equivariantly.

Status: `KNOWN_THEOREM` in ordinary gauge-bundle geometry; full ADM/HDA implementation remains `CONJECTURE`.

Therefore the next requirement on `Q_*` is not "choose CMC as fundamental physics".  It is rather:

\[
\boxed{
\text{choose a geometrically controlled local connection and then prove atlas/gluing independence of physical results.}
}
\]

Status: `CONJECTURE` as the field-theory implementation target.

This respects the earlier `REFUTED` result that CMC/York cannot be a universal fundamental foliation of all globally hyperbolic GR spacetimes.

---

## 13. Minimal hitting set for a predictive second-order test

The preceding argument isolates the assumptions that are insufficient:

1. physical slice data alone;
2. arbitrary normalized FP-coordinate dependence off slice;
3. equivariant extension defined only after assuming the final parent first-class flow.

Together these do not select a unique or sufficiently narrow second-order off-slice coefficient.

Status: `PROVED_HERE` in the local Abelianized model plus the conditional equivariant-extension theorem.

At least one additional independent restriction is required.  The minimal abstract addition is

\[
\boxed{
\text{a closure-independent extension section }\mathfrak s_{ext}
\text{ (or a strictly restricted }\mathcal K_{adm}\text{).}
}
\]

Status: `PROVED_HERE` as a logical necessity for this relative-cohomology program to be predictive.

This is currently a smaller modification than introducing a new dynamical field or relaxing own-sheet matter minimality.

Status: `CONJECTURE` as an architectural preference, not a theorem of uniqueness.

---

## 14. Revised P0

The immediate P0 should therefore be split into two sequential questions.

### P0-A -- select the off-slice extension class

Construct a concrete, closure-independent

\[
\boxed{\mathfrak s_{ext}}
\]

or equivalently `Q_* + boundary/Green prescription + admissible kernel class`, satisfying:

- one parent gravitational phase space;
- one Diff/Lorentz gauge structure;
- spatial pseudodifferentiality allowed but controlled;
- no new canonical pair;
- exact own-sheet matter minimality;
- the known gauge-even / physical-odd first tangent;
- atlas/gluing covariance on overlaps.

Status: `OPEN`.

### P0-B -- only then compute the strict second-order obstruction

With `s_ext` fixed independently, evaluate

\[
\boxed{
\mathcal O_2
=\delta_0\mathfrak s_{ext}(c_{2,S}^{geom})
+\frac12[C_1,C_1]_{def}
}
\]

and project modulo Gauss/Diff, boundary terms and admissible canonical redefinitions.

Status: `OPEN`.

A nonzero compact-support horizontal remainder is then a genuine Layer-II no-go **for that explicit completion class**.

Status: `PROVED_HERE` as the falsification logic.

If every geometrically admissible closure-independent section in a clearly stated class fails, one obtains a class-level no-go.  If one passes, the project proceeds to constraint rank/DOF and Hamiltonian stability.

Status: `PROVED_HERE` as research logic; actual existence/failure is `OPEN`.

---

## 15. Relation to the current architecture

Nothing in this pass refutes the robust core:

\[
\boxed{
\text{one gravitational phase space}
+\text{two induced metrics}
+\text{two own-sheet matters}
+\text{one parent Diff/HDA}.
}
\]

Status: `CONJECTURE` as the global architecture, unchanged.

What is refuted is a methodological shortcut:

\[
\boxed{
\texttt{REFUTED: ``full FP dependence'' by itself is restrictive enough to turn the local formal closure problem into a predictive nonlinear completion.}
}
\]

The missing information is an **off-shell/off-slice geometric selection rule**.

This dovetails with an earlier independent result: an on-shell/scattering deck does not uniquely determine gravitational backreaction because ambient extensions can differ by conormal terms.  The present theorem is the local FP-coordinate version of the same underdetermination.

Status: `PROVED_HERE` as a structural connection between the two previously derived ambiguity mechanisms.

---

## Claim-status summary

- `KNOWN_THEOREM`: regular finite-dimensional first-class systems admit a local Abelianized canonical normal form under standard hypotheses.
- `PROVED_HERE`: with `C_A=P_A+h_A` and `h_A` independent of gauge momenta, choosing `chi^A=T^A` gives the exact deformed FP matrix `M^A_B=delta^A_B`.
- `PROVED_HERE`: the normalized FP coordinates are exactly `Y^A=T^A` in that chart.
- `PROVED_HERE`: every unrestricted Poincare-homotopy repair is therefore already a smooth normalized-FP-coordinate-dependent repair.
- `REFUTED`: normalized-FP-coordinate dependence alone excludes unrestricted local homotopy freedom.
- `PROVED_HERE`: with fixed boundary value, local solutions differ by `partial_A G` with `partial_A G|_0=0`; closure fixes the antisymmetric first normal jet and leaves the symmetric part free.
- `PROVED_HERE`: the normal-jet residual `Omega_AB` is a valid necessary selector only after its extension/normal jet is fixed independently of closure.
- `REFUTED`: `Omega_AB` is an independent selector when `N_AB` is defined only through an arbitrary full-FP equivariant extension of the unknown final first-class parent.
- `REFUTED`: the current `Y + equivariant extension + Phi` clause alone makes the off-slice strict class predictive.
- `PROVED_HERE`: the missing abstract datum is a closure-independent section of the restriction map, or equivalently a strictly smaller admissible kernel of off-slice ambiguities.
- `CONJECTURE`: a pre-specified geometric field-space connection plus fixed elliptic/boundary prescription is the minimal surviving way to supply that datum without adding a new physical field.
- `OPEN`: construct such a closure-independent extension section in the one-parent Born--Janus architecture and only then evaluate its second-order residual.
