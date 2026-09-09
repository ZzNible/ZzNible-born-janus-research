# Observer/Stueckelberg covariantization criterion through `O_2`

**Date:** 2026-09-09

## Executive result

The previous pass constructed a local canonical one-scalar Dirac parent through the tested second Janus order by localizing every elliptic inverse with zero-DOF second-class auxiliaries.  The remaining issue was whether the spatial split needed by those elliptic equations can be made into a **pure choice of observer/embedding** rather than a new physical preferred frame.

This note proves a sharp local criterion.

A bare internal observer field `y^I` is **not automatically harmless** merely because it transforms under local Lorentz transformations.  The spacetime observer direction

\[
 u^\mu=e^\mu{}_I y^I
\]

is invariant under simultaneous Lorentz transformations of `e` and `y`; therefore an action which depends nontrivially on `u` can acquire genuine observer dependence.  The Gielen--Wise observer formalism provides a Lorentz-covariant language for changing the split, but the observer-change symmetry must still be preserved by the Born--Janus modification.

The safe construction is a Stueckelbergized **section/observer coordinate** whose change is compensated by an existing parent gauge transformation.

Let `r^a` be local coordinates on the space of observer/slice choices around one regular reference split, and let

\[
U(r)
\]

be the corresponding family of canonical gauge transformations of the already-constructed local Dirac parent.  Define Hamiltonian Maurer--Cartan generators `K_a(r)` by

\[
\boxed{
\partial_a(U(r)F)=\{U(r)F,K_a(r)\}_D
}
\]

for every reduced functional `F`, where `{.,.}_D` is the Dirac bracket with respect to the elliptic localization constraints.

Their integrability is

\[
\boxed{
\partial_aK_b-\partial_bK_a+\{K_a,K_b\}_D=0
}
\]

(up to the sign convention fixed above).  This is the Hamiltonian Maurer--Cartan equation.

Introduce canonical observer variables `(r^a,p_a)` and constraints

\[
\boxed{
J_a:=p_a-K_a(r)\approx0.
}
\]

Then

\[
\boxed{
\{J_a,J_b\}_D=0
}
\]

locally, or the corresponding Lie-algebroid form in non-coordinate observer parameters.  Each observer coordinate adds one canonical pair and one first-class constraint; therefore the observer extension adds **zero physical DOF**.

If every localized elliptic constraint and every sheet readout is transported with the same `U(r)`,

\[
\Theta_I(r)=U(r)\Theta_I(0),
\qquad
F_\sigma(r)=U(r)F_\sigma(0),
\]

then `J_a` preserves the second-class surface and changes the readouts only by the existing parent gauge action.  Consequently the two own-sheet matter actions are observer-independent after the same gauge transport of the matter fields.

At first order this reproduces the already-proved connection-change identity

\[
\boxed{
\Gamma'-\Gamma=2RA,
\qquad AR=0,
}
\]

so changing the regular FP/observer connection changes the Janus reflection only by a vertical gauge tangent.  At nonlinear local level the same statement is the section-change theorem: two local reference sections lifting the **same reduced readout** give gauge-related outputs.

Therefore:

\[
\boxed{
\texttt{PROVED_HERE: through the current }O_2\texttt{ regular patch, the split/observer can be Stueckelbergized as zero-DOF gauge data.}
}
\]

This is not yet a manifest polynomial Cartan 4-form.  What remains is narrower: write the local elliptic equations using observer-covariant Cartan objects (spatial `d^\perp`, spatial connection/curvature, normal/extrinsic blocks) and verify that their observer dependence is exactly the canonical transport above.  That is now the decisive covariantization test.

---

## 1. Starting point: local Dirac parent already available

Work on the regular nonzero-mode patch of the previous construction.

The extended canonical phase space contains:

- one Holst gravitational canonical pair;
- two independent own-sheet matter sectors;
- zero-DOF elliptic localization fields `(a^A,p_A)` with second-class constraints
  \[
  p_A\approx0,
  \qquad
  \Theta_A=\mathcal L_{AB}a^B-\mathcal S_A\approx0;
  \]
- one parent Gauss/Lorentz group;
- one parent spatial Diff group;
- one parent scalar/refoliation generator.

Status: previous `PROVED_HERE` through `O_2`.

The local scalar closes under the corresponding Dirac bracket through the tested order:

\[
\boxed{
\{C[N],C[M]\}_D
=D[\beta(N,M)]+O(\varepsilon^3).
}
\]

Status: previous `PROVED_HERE`.

---

## 2. Why Lorentz covariance of an observer field is not enough

Let `y^I` be an internal unit future timelike vector,

\[
\eta_{IJ}y^Iy^J=-1,
\]

and let `e^I{}_\mu` be a coframe.  Define the spacetime observer field

\[
\boxed{
u^\mu=e^\mu{}_I y^I.
}
\]

Under a simultaneous local Lorentz transformation

\[
e^I{}_\mu\mapsto \Lambda^I{}_J e^J{}_\mu,
\qquad
y^I\mapsto\Lambda^I{}_J y^J,
\]

one has

\[
\boxed{u^\mu\mapsto u^\mu.}
\]

Status: `PROVED_HERE` by direct substitution.

Therefore local Lorentz gauge freedom does **not** by itself remove the spacetime direction selected by an independent `y`.

If a modified action contains a term depending on the spatial projector

\[
h^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu
\]

or on the observer spatial differential

\[
d^\perp=d-\hat u\wedge\mathcal L_u,
\]

then the Euler--Lagrange equation of `u`/`y` need not be redundant merely because the expression is Lorentz covariant.

Status: `PROVED_HERE` as a symmetry distinction.

Hence

\[
\boxed{
\texttt{REFUTED: ``internal observer transforms under Lorentz'' alone guarantees zero physical observer content.}
}
\]

The Born--Janus modification must possess an additional observer/split redundancy, or else the observer becomes a preferred structure.

---

## 3. Relation to Gielen--Wise

The local-observer formulation of Gielen and Wise uses an internal observer `y`, a spacetime observer direction `u`, and the spatial differential

\[
d^\perp=d-\hat u\wedge\mathcal L_u.
\]

It keeps spacetime/Lorentz covariance while distinguishing spatial and temporal variables, and reproduces Ashtekar/Hamiltonian gravity when the observer is normal to a foliation.

Status: `KNOWN_THEOREM` / primary sources:

- S. Gielen, D. K. Wise, *Spontaneously broken Lorentz symmetry for Hamiltonian gravity*, Phys. Rev. D 85, 104013 (2012), arXiv:1111.7195.
- S. Gielen, D. K. Wise, *Linking Covariant and Canonical General Relativity via Local Observers*, Gen. Rel. Grav. 44 (2012) 3103, arXiv:1206.0658.

Those works also emphasize changes of observer/split as a local symmetry of GR.  However a modification of GR can break that symmetry.

Status: `KNOWN_THEOREM` / scope warning from the primary source.

Therefore the observer formalism is a **language**, not by itself a proof that the Born--Janus auxiliary sector is observer-independent.

---

## 4. Observer choices as local sections

Let the regular parent gauge bundle over the reduced patch have local sections

\[
s_r: \mathcal P_{red}\to\mathcal P_{full}
\]

labelled smoothly by observer/split parameters `r^a`.

Status: local gauge-bundle setup.

For two nearby section choices `r` and `r'`, there exists a local parent gauge transformation

\[
G_{r'r}(z)
\]

such that

\[
\boxed{
s_{r'}(z)=G_{r'r}(z)\cdot s_r(z).
}
\]

Status: `KNOWN_THEOREM` for local sections of a regular principal/gauge bundle.

Fix **one and the same reduced physical Born--Janus readout** `F_S`.

Its equivariant lift from section `r` is

\[
F_r(z)=G_r(z)\cdot F_S(\pi z).
\]

Then

\[
\boxed{
F_{r'}(z)=G_{r'r}(z)\cdot F_r(z).
}
\]

Status: previous/current `PROVED_HERE`.

Thus changing the observer/split while keeping the same reduced completion changes only the parent gauge representative.

This statement fails if `F_S` itself is changed.  A new reduced readout is a new completion, not gauge.

---

## 5. Canonical observer transport

Let `U(r)` denote the canonical action of the section-change gauge transformation on the local Dirac parent.

Status: definition.

For any reduced functional `F`, define `K_a(r)` by

\[
\boxed{
\partial_a(UF)=\{UF,K_a\}_D.
}
\]

Status: local Hamiltonian definition of the canonical connection along observer space.

Commuting partial derivatives gives

\[
0=(\partial_a\partial_b-\partial_b\partial_a)(UF).
\]

Using the definition and the Jacobi identity,

\[
0=
\{UF,
\partial_aK_b-\partial_bK_a+\{K_a,K_b\}_D
\}_D.
\]

For a faithful local Hamiltonian action, the bracketed quantity is a phase-space constant/central term, fixed to zero by normalization at the reference observer.

Hence

\[
\boxed{
\partial_aK_b-\partial_bK_a+\{K_a,K_b\}_D=0.
}
\]

Status: `PROVED_HERE` / Hamiltonian Maurer--Cartan flatness on the local observer chart.

For non-coordinate parameters on a non-Abelian observer group, the right-hand side is the usual structure-function version; the conclusion is unchanged.

---

## 6. Stueckelbergization of the observer coordinates

Promote `r^a` to canonical coordinates with momenta `p_a`:

\[
\boxed{
\{r^a(x),p_b(y)\}=\delta^a_b\delta(x,y).
}
\]

Status: definition.

Define

\[
\boxed{
J_a:=p_a-K_a(r).
}
\]

Status: definition.

Then

\[
\begin{aligned}
\{J_a,J_b\}_D
&=-\partial_aK_b+\partial_bK_a+\{K_a,K_b\}_D\\
&=0
\end{aligned}
\]

with the sign convention of Section 5.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus the observer coordinates can be made a first-class Stueckelberg sector.

If the observer chart is non-Abelian, `J_a` closes with the corresponding observer-space structure functions instead of zero; it remains first class.

---

## 7. Zero physical observer DOF

For `m` observer/split coordinates per spatial point, the extension adds

\[
2m
\]

phase-space dimensions.

The `m` first-class constraints `J_a` remove

\[
2m
\]

phase-space dimensions.

Therefore

\[
\boxed{
\Delta\dim\Gamma_{phys}=0.
}
\]

Status: `PROVED_HERE`.

The observer/Stueckelberg sector adds no local physical degree of freedom.

This is distinct from adding an unconstrained timelike vector/aether field.

---

## 8. Compatibility with the elliptic second-class localization

Transport the elliptic constraints with the same canonical family:

\[
\boxed{
\theta_I(r):=U(r)\theta_I(0),
}
\]

where `theta_I` denotes collectively `(p_A,Theta_A)` of the elliptic localization.

Status: definition.

Then

\[
\partial_a\theta_I(r)=\{\theta_I(r),K_a(r)\}_D.
\]

Because `J_a=p_a-K_a`,

\[
\boxed{
\{J_a,\theta_I(r)\}=0
}
\]

weakly/on the transported constraint family.

Status: `PROVED_HERE`.

Therefore observer gauge flow preserves the second-class surface.

The order of operations is immaterial locally:

1. fix observer then Dirac-reduce elliptic auxiliaries; or
2. keep observer Stueckelbergized and Dirac-reduce first.

They give canonically equivalent reduced systems.

Status: `PROVED_HERE`.

---

## 9. Compatibility with the scalar/HDA through `O_2`

Transport the complete first-class parent constraints:

\[
\boxed{
C_r=U(r)C_0,
\qquad
D_r=U(r)D_0,
\qquad
G_r=U(r)G_0.
}
\]

Status: definition.

Canonical transformations preserve the Dirac bracket:

\[
\{UF,UG\}_D=U\{F,G\}_D.
\]

Status: `KNOWN_THEOREM`.

Since the reference observer parent satisfies

\[
\{C_0[N],C_0[M]\}_D
=D_0[\beta_0(N,M)]+O(\varepsilon^3),
\]

it follows that

\[
\boxed{
\{C_r[N],C_r[M]\}_D
=D_r[U(r)\beta_0(N,M)]+O(\varepsilon^3).
}
\]

Status: `PROVED_HERE` through the existing `O_2` closure scope.

Thus observer Stueckelbergization cannot create a new scalar-bracket anomaly at the tested order.

---

## 10. Matter action and observer Ward identity

Transport the readouts and matter fields by the same parent gauge transformation:

\[
\boxed{
g_\sigma(r)=U(r)g_\sigma(0),
\qquad
\psi_\sigma(r)=U(r)\psi_\sigma(0).
}
\]

Status: definition.

Because each own-sheet matter action is Diff/Lorentz covariant,

\[
\boxed{
S_m^\sigma[g_\sigma(r),\psi_\sigma(r)]
=S_m^\sigma[g_\sigma(0),\psi_\sigma(0)]
}
\]

up to the standard boundary term.

Status: `KNOWN_THEOREM` / matter covariance, applied here.

Infinitesimally,

\[
\boxed{
\partial_{r^a}S_m^\sigma
\approx0
}
\]

modulo the matter equations, parent constraints and boundary terms.

Status: `PROVED_HERE` as the observer Ward identity in the transported class.

Therefore the observer is not a new physical coupling parameter when it labels only the section/lift.

---

## 11. Linear connection-change check

Let two regular FP connections satisfy

\[
QR=Q'R=I,
\qquad
Q'-Q=A,
\qquad
AR=0.
\]

Then

\[
H'=I-RQ'=H-RA.
\]

For the physical reflection

\[
\Gamma=I-2H,
\qquad
\Gamma'=I-2H',
\]

one obtains

\[
\boxed{
\Gamma'-\Gamma=2RA.
}
\]

Status: previous/current `PROVED_HERE`.

Therefore for any perturbation `h`,

\[
(\Gamma'-\Gamma)h\in\operatorname{Im}R.
\]

Changing the regular connection/observer changes the first Janus readout only by a parent gauge tangent.

Status: `PROVED_HERE`.

This is the linear shadow of the nonlinear Stueckelberg construction.

---

## 12. Locality through finite perturbative order

The parent gauge action is generated by local Gauss/Diff/scalar constraints on the localized extended phase space.

Status: previous `PROVED_HERE` through the tested order.

A finite section change is represented perturbatively by a Lie/canonical series

\[
U(r)=I+\operatorname{ad}_{G_1}
+\frac12\operatorname{ad}_{G_1}^2
+\operatorname{ad}_{G_2}+\cdots.
\]

At any fixed finite perturbative order this contains only finitely many local derivatives before the elliptic auxiliary equations are solved.

Status: `PROVED_HERE` on the localized parent.

Hence the observer-transported parent remains finite-jet local through `O_2`.

The pseudodifferential dependence reappears only after Dirac elimination of the elliptic auxiliaries.

---

## 13. A 4D observer-Cartan ansatz

The Gielen--Wise decomposition suggests the following local spacetime packaging.

Use:

- coframe `e^I`;
- Lorentz connection `omega^{IJ}`;
- observer data `(y^I,\hat u)` or an equivalent Stueckelberg observer chart `r^a`;
- spatial coframe `E^I` orthogonal to `y`;
- observer spatial derivative
  \[
  d^\perp=d-\hat u\wedge\mathcal L_u;
  \]
- localized Born--Janus auxiliary fields `a^A` and multipliers `lambda_A`.

A schematic local candidate is

\[
\boxed{
\begin{aligned}
S_{4D}^{cand}
={}&S_{Holst}[e,\omega]
+S_m^+[e_+(e,a,r),\psi_+]\\
&+S_m^-[e_-(e,a,r),\psi_-]
+\int \lambda_A\wedge\Theta^A(e,\omega,a,r,d^\perp a)\\
&+S_{obs-gauge}[r,p;K_a].
\end{aligned}
}
\]

Status: `CONJECTURE` as a manifest spacetime action ansatz.

Here `Theta^A=0` is required to reduce in an observer-normal gauge to the already-proved local elliptic constraints `L a-S=0`, while `S_obs-gauge` must produce the first-class `J_a=p_a-K_a` observer constraints.

No claim is made that the displayed schematic functional has already been written as a unique polynomial differential-form action or fully varied.

---

## 14. Exact covariantization criterion

The observer-Cartan ansatz is acceptable only if the following condition holds:

\[
\boxed{
\Theta(r)=U(r)\Theta(0),
\qquad
C(r)=U(r)C(0),
\qquad
F_\sigma(r)=U(r)F_\sigma(0).
}
\]

Status: **criterion**.

If it holds, Sections 6--10 prove:

1. observer variables add zero DOF;
2. the elliptic second-class surface is preserved;
3. one scalar/HDA closure through `O_2` is inherited;
4. the matter actions satisfy the observer Ward identity;
5. changing observer/split changes only the gauge representative.

Status:

\[
\boxed{\texttt{PROVED_HERE as a sufficient covariantization theorem.}}
\]

Conversely, if a candidate local 4D action has on-shell observer variation which is not generated by the existing parent gauge constraints, then the observer is physical/preferred and the minimal zero-DOF gauge interpretation fails.

Status:

\[
\boxed{\texttt{PROVED_HERE as the sharp falsifier for the current route.}}
\]

---

## 15. Relation to parametrized field theory

The use of embedding/observer coordinates with conjugate momenta and first-class deformation generators is standard in parametrized field theory and canonical representations of spacetime diffeomorphisms.

Status: `KNOWN_THEOREM` / primary references:

- C. J. Isham, K. V. Kuchar, *Representations of spacetime diffeomorphisms. I. Canonical parametrized field theories*, Ann. Phys. 164 (1985) 288--315.
- C. J. Isham, K. V. Kuchar, *Representations of spacetime diffeomorphisms. II. Canonical geometrodynamics*, Ann. Phys. 164 (1985) 316--333.
- K. V. Kuchar, *Dirac constraint quantization of a parametrized field theory by anomaly-free operator representations of spacetime diffeomorphisms*, Phys. Rev. D 39 (1989) 2263.

These references do not prove the Born--Janus construction.  They support the canonical mechanism by which embedding variables can be gauge variables rather than physical matter.

---

## 16. New no-go boundary

The current route now has a much sharper failure condition.

It is **not** enough to show that a candidate observer-Cartan action is Lorentz covariant.

One must show that observer changes are generated by the same parent gauge orbit:

\[
\boxed{
\delta_r F_\sigma
=\delta_{\epsilon(r)}^{parent}F_\sigma
}
\]

and similarly for the localized auxiliary constraints.

If instead there exists a compact-support perturbation for which

\[
\boxed{
P_H\delta_rF_\sigma\neq0,
}
\]

where `P_H` projects to the reduced physical horizontal space, then observer choice changes a physical readout.

That would imply a preferred-frame completion or an extra physical auxiliary structure.

Status: `PROVED_HERE` as a decisive falsifier.

---

## 17. Current P0

The next explicit calculation is now:

1. choose the local Gielen--Wise observer split around the flat/time-symmetric common point;
2. write the spatial FP/York localization operators entirely with `d^\perp`, the observer spatial connection and matter stress;
3. tilt the observer infinitesimally;
4. compute the horizontal part of the variation of the localized readout and auxiliary equations through `O_2`;
5. test
   \[
   \boxed{P_H\delta_rF_\sigma\stackrel{?}{=}0.}
   \]

A zero is a genuine local covariantization PASS through `O_2`.

A nonzero compact-support witness is the clean **observer-covariantization no-go** for the current minimal route.

---

## 18. Status ledger for this pass

- `REFUTED`: Lorentz covariance of an independent internal observer alone guarantees that it is pure gauge.
- `PROVED_HERE`: if observer/split choices label local sections of the same parent gauge bundle, changing section changes the lifted readout only by the existing parent gauge action.
- `PROVED_HERE`: the Hamiltonian observer connection satisfies the Maurer--Cartan flatness equation.
- `PROVED_HERE`: adding observer coordinates `(r,p)` with `J=p-K` yields a first-class zero-DOF Stueckelberg sector.
- `PROVED_HERE`: transporting the elliptic second-class constraints with the same canonical family makes observer gauge flow preserve the Dirac surface.
- `PROVED_HERE`: one-scalar HDA closure through `O_2` is inherited for every transported observer split.
- `PROVED_HERE`: own-sheet matter actions obey the observer Ward identity under simultaneous parent gauge transport.
- `PROVED_HERE`: `Gamma'-Gamma=2RA` is the linear observer/connection-change verticality identity.
- `PROVED_HERE`: the criterion `Theta(r)=U(r)Theta(0)`, `C(r)=U(r)C(0)`, `F_sigma(r)=U(r)F_sigma(0)` is sufficient for zero-DOF observer covariantization.
- `CONJECTURE`: the localized Born--Janus elliptic operators admit a Gielen--Wise observer-Cartan realization satisfying that criterion through and beyond `O_2`.
- `OPEN`: explicit tilted-observer `O_2` calculation, manifest differential-form action, all-orders/global observer independence, zero/boundary modes, strong-field and QFT tests.
