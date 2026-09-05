# Nonlocal off-shell second-jet nonuniqueness and predictivity obstruction

**Date:** 2026-09-05

## Executive result

The regular finite-jet same-slice route is now closed under the project assumptions. The remaining serious branch is nonlocal/relational/history-based. This note tests whether the reduced Moller/Peierls deck plus one Diff and ordinary variationality select a unique nonlinear backreaction.

They do not.

Let `E[z]=0` denote the parent gravitational equations (after a regular gauge fixing or on a quotient patch), and let `J_0[z]` be any off-shell extension of the desired reduced sheet map. For any smooth symmetric bilinear tensor functional `B_z`, define

\[
\boxed{
J_B[z]=J_0[z]+B_z(E[z],E[z]).
}
\]

At every on-shell point `z_bar` with `E[z_bar]=0`, one has

\[
\boxed{J_B[z_bar]=J_0[z_bar],}
\]

and

\[
\boxed{DJ_B|_{z_bar}=DJ_0|_{z_bar}.}
\]

But the second derivative is

\[
\boxed{
D^2J_B[u,v]
=D^2J_0[u,v]
+2B_{z_bar}(DE[u],DE[v]).
}
\]

up to terms proportional to `E[z_bar]`, which vanish.

Therefore all on-shell reduced data and the complete first jet can be held fixed while the normal-normal second jet — precisely the jet entering nonlinear matter backreaction and the scalar common-Hessian parameter `mu` — is changed.

This was known abstractly in weaker form in the project. The new point is that the surviving **nonlocal symmetric Green construction can realize the ambiguity explicitly at order zero in the physical perturbation**, without reintroducing the local finite-jet obstruction.

Let `P=DE|_{z_bar}` be the gauge-fixed linearized gravitational operator and let `G_S` be a self-adjoint symmetric Green/parametrix on a regular complement of gauge zero-modes,

\[
\boxed{G_SP=P G_S=I}
\]

on that complement.

Define the nonlocal residual coordinate

\[
\boxed{R[z]:=G_S E[z].}
\]

Then

\[
R[z_bar]=0,
\qquad
DR|_{z_bar}=I
\]

on the chosen gauge-fixed normal directions.

For any real dimensionless `lambda`, define a common metric correction

\[
\boxed{
C_\lambda[z]
=\lambda\,R[z]\,\bar g^{-1}R[z]
}
\]

(or its covariant symmetrized version on the chosen tensor bundle), and set

\[
\boxed{
g_\pm^{(\lambda)}[z]
=g_\pm^{(0)}[z]+C_\lambda[z].
}
\]

Then at the base solution:

\[
\boxed{g_\pm^{(\lambda)}=g_\pm^{(0)},}
\]

\[
\boxed{Dg_\pm^{(\lambda)}=Dg_\pm^{(0)},}
\]

but on a gauge-fixed physical/normal perturbation `h`,

\[
\boxed{
D^2g_\pm^{(\lambda)}[h,h]
=D^2g_\pm^{(0)}[h,h]
+2\lambda\,h\bar g^{-1}h.
}
\]

Thus the scalar common-Hessian coefficient shifts as

\[
\boxed{\mu\mapsto\mu+\lambda.}
\]

In particular one may move continuously from the strict reciprocal/exponential value

\[
\mu=\frac12
\]

into the tested healthy region

\[
\mu>\frac32
\]

without changing the on-shell deck or the linear Janus source sign.

Hence:

\[
\boxed{
\texttt{PROVED_HERE: reduced Moller/Peierls data + one Diff + ordinary variationality do not select the healthy scalar second jet.}
}
\]

And therefore:

\[
\boxed{
\texttt{REFUTED: the currently surviving nonlocal reduced architecture is already a predictive nonlinear completion once the on-shell deck and linear source sign are fixed.}
}
\]

The ambiguity is not removed by the following requirements:

- **off-shell involution at quadratic order:** a map `F(x)=-x+1/2 B(x,x)+...` satisfies `F^2=I+O(x^3)` for arbitrary even quadratic `B` on the odd physical block;
- **generalized inverse-soldering:** the reconstructed even soldering simply changes with the chosen common second jet;
- **ordinary variationality:** composing the matter action with any smooth `g_\pm^{(lambda)}[z]` still defines an ordinary variational functional;
- **one parent Diff:** on a regular quotient/gauge-dressed patch the construction can be lifted equivariantly; Diff alone does not fix `lambda`.

A regular local covariant choice `B(E,E)` is strongly disfavored because on a nonzero matter background it produces higher-derivative quadratic terms schematically

\[
T\,(DE\,h)^2,
\]

which are fourth order in derivatives for Einstein `E` and generically create extra high-frequency roots. This recovers the local no-go pressure.

But the nonlocal choice `R=G_SE` cancels that derivative order at the base point because `G_SP=I`. It therefore shows that **nonlocality can preserve the required low-order second jet while leaving an arbitrary completion parameter**.

The immediate research consequence is severe: the preferred benchmark

\[
\boxed{g_\pm=\bar g\exp(\pm X+\tfrac32X^2)}
\]

is still a useful healthy representative, but `nu=3/2` / `mu=2` is not dynamically derived. It is one member of an infinite off-shell family compatible with the same reduced first-order Janus data.

The project should therefore no longer treat `mu=2` as more than a benchmark unless a new selection principle is supplied.

Possible selectors that would genuinely change the situation are:

1. a fundamental local parent action — now ruled out in the regular finite-jet same-slice class;
2. an independently motivated nonlocal kernel/prescription fixed by geometry or boundary conditions;
3. an exact published Janus off-shell principle strong enough to determine the normal jet;
4. an additional symmetry/integrability condition that fixes the common Hessian;
5. a phenomenological parameter `mu` accepted as new completion data, with predictions made conditional on it.

Without one of these, the nonlocal branch is mathematically viable but underdetermined.

---

## 1. Setup: solution manifold and off-shell extension

Let

\[
\boxed{\mathcal E[z]=0}
\]

be the parent gravitational equations on a regular gauge-fixed patch or quotient chart.

Let

\[
\boxed{\mathcal S:=\{z\mid \mathcal E[z]=0\}}
\]

be the local solution manifold.

Status: setup.

Assume the reduced/history construction gives a sheet map

\[
\boxed{J_{red}:\mathcal S\to\mathcal S'}
\]

with the already-tested hard/cosmological properties on its domain.

Status: prior `PROVED_HERE` on the corresponding reduced patches; global existence `CONJECTURE`.

Choose one smooth ambient extension

\[
\boxed{J_0:U\to U'}
\]

from a neighborhood `U` of `S`.

Status: choice; not unique.

---

## 2. Quadratic equation-of-motion ambiguity

Let

\[
\boxed{B_z:\mathcal F\times\mathcal F\to T_{J_0(z)}\mathcal M}
\]

be any smooth symmetric bilinear functional from the equation bundle to the readout metric tangent bundle.

Define

\[
\boxed{J_B[z]=J_0[z]+B_z(\mathcal E[z],\mathcal E[z]).}
\]

At an on-shell point `z_bar`,

\[
\mathcal E[z_bar]=0,
\]

so

\[
\boxed{J_B[z_bar]=J_0[z_bar].}
\]

Status: `PROVED_HERE`.

Differentiate once:

\[
D\big(B(E,E)\big)[u]
=(DB[u])(E,E)+2B(DE[u],E).
\]

At `E=0`,

\[
\boxed{DJ_B[u]=DJ_0[u].}
\]

Status: `PROVED_HERE`.

Differentiate twice and set `E=0`. All terms carrying an explicit factor `E` vanish, leaving

\[
\boxed{
D^2J_B[u,v]
=D^2J_0[u,v]+2B(DE[u],DE[v]).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the complete first jet is fixed while the second normal jet is arbitrary up to the image of `B`.

---

## 3. Tangential versus normal directions

If `u` is tangent to the solution manifold,

\[
\boxed{DE[u]=0.}
\]

Therefore for two tangent variations,

\[
\boxed{D^2J_B[u,v]=D^2J_0[u,v].}
\]

Status: `PROVED_HERE`.

Hence all purely on-shell second-order reduced data can remain unchanged.

But for a normal/off-shell variation with

\[
DE[u]\neq0,
\]

the second jet changes.

Status: `PROVED_HERE`.

This is exactly the distinction between:

- reduced Moller/scattering geometry;
- source-visible off-shell backreaction.

---

## 4. Why the matter sector sees the ambiguity

Let

\[
S_m[g[z],\psi]
\]

be a minimally coupled matter action composed with a metric readout.

Its second variation with respect to the parent gravitational variable contains

\[
\boxed{(Dg)^\dagger U(Dg)+T\cdot D^2g,}
\]

where `U` is the matter metric Hessian and `T` the background stress tensor.

Status: prior `PROVED_HERE` / elementary chain rule.

The first term is unchanged when `Dg` is unchanged.

The second term shifts by

\[
\boxed{2T\cdot B(DE[u],DE[v]).}
\]

Status: `PROVED_HERE`.

Therefore two readouts with identical on-shell deck and identical first jet can yield different quadratic stability operators and different nonlinear backreaction on a matter background.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 5. Explicit symmetric-Green realization

Let

\[
\boxed{P:=DE|_{z_bar}}
\]

be the regular gauge-fixed linearized gravitational operator on a complement of gauge zero-modes.

Assume a symmetric Green/parametrix

\[
\boxed{G_S^\dagger=G_S}
\]

with

\[
\boxed{G_SP=P G_S=I}
\]

on that complement.

Status: `KNOWN_THEOREM` on a regular Green-hyperbolic/elliptic patch with chosen boundary prescription.

Define

\[
\boxed{R[z]=G_S\mathcal E[z].}
\]

At the base solution,

\[
\boxed{R[z_bar]=0.}
\]

Status: `PROVED_HERE`.

Moreover,

\[
DR[h]=G_SP h=h
\]

on the chosen complement.

Thus

\[
\boxed{DR|_{z_bar}=I.}
\]

Status: `PROVED_HERE` on that complement.

---

## 6. Explicit shift of the common Hessian

Take a metric-valued quadratic correction

\[
\boxed{
C_\lambda[z]
=\lambda\,R[z]\,\bar g^{-1}R[z],
}
\]

with the obvious index symmetrization if required by conventions.

Status: definition.

At the base solution,

\[
C_\lambda[z_bar]=0,
\]

and

\[
DC_\lambda|_{z_bar}=0.
\]

Status: `PROVED_HERE`.

The second derivative is

\[
\boxed{
D^2C_\lambda[h,h]
=2\lambda\,DR[h]\bar g^{-1}DR[h].
}
\]

On the regular complement,

\[
DR[h]=h,
\]

so

\[
\boxed{
D^2C_\lambda[h,h]
=2\lambda\,h\bar g^{-1}h.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Now add the same common correction to both readouts:

\[
\boxed{g_\pm^{(\lambda)}=g_\pm^{(0)}+C_\lambda.}
\]

Then the opposite linear Janus tangent is unchanged, while the common second jet shifts.

If the original expansion is

\[
g_\pm^{(0)}
=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3),
\]

then

\[
\boxed{
g_\pm^{(\lambda)}
=\bar g\pm h+(\mu+\lambda)h\bar g^{-1}h+O(h^3).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 7. Consequence for the healthy scalar branch

The scalar radiation/dust tests gave a healthy region

\[
\boxed{\mu>\frac32.}
\]

Status: prior `PROVED_HERE` in the tested Layer-I family.

Strict midpoint reciprocity/exponential gives

\[
\boxed{\mu=\frac12,}
\]

which failed the primitive scalar kinetic test.

Status: prior `REFUTED` for that dynamical representative.

But the nonlocal ambiguity permits

\[
\lambda>1
\]

so that

\[
\mu=\frac12+\lambda>\frac32.
\]

In particular

\[
\lambda=\frac32
\]

moves `mu=1/2` to the benchmark

\[
\boxed{\mu=2.}
\]

Status: `PROVED_HERE`.

Therefore the healthy coefficient is not selected by the reduced deck.

---

## 8. Involution does not fix the quadratic common jet

On a pure odd physical coordinate `x`, consider

\[
\boxed{F(x)=-x+\frac12B(x,x)+O(x^3).}
\]

Then

\[
\begin{aligned}
F(F(x))
&=-\left[-x+\frac12B(x,x)\right]
+\frac12B(-x,-x)+O(x^3)\\
&=x-\frac12B(x,x)+\frac12B(x,x)+O(x^3)\\
&=x+O(x^3).
\end{aligned}
\]

Thus quadratic involutivity imposes no condition on the even bilinear `B`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

So exact sheet exchange/involution does not select `mu` at second order on the odd physical block.

---

## 9. Generalized inverse-soldering does not fix it either

For the family

\[
g_\pm=\bar g\exp(\pm X+\nu X^2),
\qquad
\mu=\nu+\frac12,
\]

the exact reconstructed soldering is

\[
\boxed{s=\bar g\exp(\nu X^2).}
\]

Status: prior `PROVED_HERE` on the commuting/self-adjoint reduced patch.

Changing `nu` simply changes the reconstructed even soldering.

Therefore generalized inverse-soldering is compatible with a continuous family of common second jets and does not select the healthy value.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 10. Ordinary variationality does not fix it

Take any smooth readouts

\[
g_\pm^{(\lambda)}[z]
\]

and define

\[
S[z,\psi_+,\psi_-]
=S_G[z]
+S_m^+[g_+^{(\lambda)}[z],\psi_+]
+S_m^-[g_-^{(\lambda)}[z],\psi_-].
\]

This is an ordinary differentiable functional whenever the readouts and chosen Green prescription are differentiable on the patch.

Status: `PROVED_HERE`.

Its Euler-Lagrange variation automatically contains the corresponding chain-rule terms.

Thus variationality alone does not remove the `lambda` family.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The earlier retarded-versus-symmetric obstruction still applies to the causal prescription: ordinary single-history variationality naturally favors a self-adjoint/two-boundary kernel such as `G_S`.

Status: prior `PROVED_HERE`.

---

## 11. Diff equivariance does not fix it on a regular quotient patch

If `E[z]` is a covariant equation tensor and the Green/reconstruction prescription is defined equivariantly after quotienting proper gauge directions, then `R[z]` transforms covariantly on the selected patch.

Status: standard gauge-dressed construction / `CONJECTURE` globally, `PROVED_HERE` perturbatively under the equivariance assumption.

Then

\[
R\bar g^{-1}R
\]

is also tensorial.

Hence one parent Diff is compatible with the `lambda` ambiguity.

Status: `PROVED_HERE` conditional on the regular equivariant Green patch.

So Diff covariance is not a selector of `lambda`.

---

## 12. Why the analogous local ambiguity is dangerous

Suppose instead one tries a local covariant correction

\[
C_{loc}\sim \ell^4\,E\,g^{-1}E.
\]

At the linearized level,

\[
DE[h]\sim \partial^2h.
\]

On a nonzero stress background, the matter Hessian receives

\[
\boxed{T\cdot D^2C_{loc}[h,h]\sim T\,\ell^4(\partial^2h)^2.}
\]

This is fourth order in derivatives.

Status: `PROVED_HERE` at principal-symbol level.

Generically a quadratic action with both `k^2` and nondegenerate `k^4` physical terms has an enlarged characteristic polynomial and extra roots/poles unless the coefficient is degenerate or constrained.

Status: `KNOWN_THEOREM` / standard higher-derivative principal-symbol reasoning.

Therefore the local EOM-squared ambiguity is strongly constrained by the no-new-DOF requirement.

This is consistent with the newly proved regular finite-jet same-slice no-go.

---

## 13. Why the Green-dressed ambiguity evades that derivative-order argument

For

\[
R=G_SE,
\]

with

\[
G_SP=I,
\]

we have at the base point

\[
DR[h]=h
\]

on the regular complement.

Hence

\[
D^2C_\lambda[h,h]
=2\lambda h\bar g^{-1}h
\]

is order zero in `h`, despite being generated from the equations of motion.

Status: `PROVED_HERE`.

Thus the nonlocal inverse cancels the derivative order that made the local `E^2` extension dangerous.

This does **not** prove global ghost-freedom of an arbitrary nonlocal completion; it proves only that the second-jet ambiguity cannot be eliminated by the simple principal-order argument.

Status: scope statement.

---

## 14. Predictivity theorem

### Theorem

On a regular gauge-fixed/quotient patch admitting a symmetric inverse `G_S` of the linearized parent operator, the following data do not determine a unique nonlinear metric readout:

1. the on-shell reduced Moller/Peierls sheet map;
2. the complete first jet of the readout at the base solution;
3. one parent Diff equivariance on the patch;
4. ordinary single-history variationality with the symmetric Green prescription;
5. absence of a second independent readout field.

There exists at least a one-parameter family `lambda` of nonlocal readouts with all these same data and with different common normal-normal second jets.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The family can shift the tested scalar parameter `mu` continuously.

Therefore:

\[
\boxed{
\texttt{REFUTED: those reduced/variational principles uniquely determine the nonlinear Born-Janus backreaction.}
}
\]

---

## 15. Interpretation of the dressed exponential

The benchmark

\[
\boxed{
g_\pm=\bar g\exp(\pm X+\tfrac32X^2)}
\]

remains valuable because it is:

- algebraically regular;
- globally nonsingular as a matrix exponential for finite real self-adjoint `X`;
- in the tested healthy scalar region;
- compatible with reconstructed even soldering;
- free of a second independent readout pair.

Status: prior `PROVED_HERE` properties.

But the coefficient

\[
\boxed{\nu=\frac32\quad(\mu=2)}
\]

is not derived by the current principles.

Its status as the preferred nonlinear coefficient must therefore remain

\[
\boxed{\texttt{CONJECTURE / benchmark choice}.}
\]

It must not be presented as a prediction of Janus or of the reduced completion.

---

## 16. Minimal ways to restore predictivity

At least one additional selector is required.

### Selector A — fundamental local parent

A local parent action could in principle determine the normal jet uniquely.

But the regular finite-jet same-slice one-graviton/one-Diff class has just been `REFUTED`.

Status: currently unavailable in the tested class.

### Selector B — geometrically distinguished nonlocal kernel

A boundary condition, complex structure, Born structure, or canonical scattering prescription might uniquely determine both `G` and the off-shell normal extension.

Status: `OPEN`.

### Selector C — published Janus off-shell law

If the primary Janus corpus contains an off-shell principle stronger than the historical reduced source factors, it could fix the normal jet.

Status: `OPEN`; must be source-audited.

### Selector D — additional symmetry/integrability

A genuine condition on the ambient readout, stronger than involution and generalized inverse-soldering, could constrain `lambda`.

Status: `OPEN`.

### Selector E — accept `mu` as a new completion parameter

Then the theory is a family rather than a unique completion. The scalar tests constrain

\[
\boxed{\mu>3/2}
\]

on the tested patch.

Status: logically viable `CONJECTURE`, but less predictive.

---

## 17. Research decision

The nonlocal branch is **not refuted**.

But it is now clear that nonlocality solves the local grading obstruction only by opening a genuine off-shell ambiguity.

Therefore the project should not continue generating arbitrary nonlocal readouts.

The next and final useful question for this branch is:

\[
\boxed{
\text{Does the Janus/Souriau/Born source material contain, or does a natural geometric principle provide, an independent selector of the off-shell normal jet?}
}
\]

If no such selector exists, the mathematically honest endpoint is:

\[
\boxed{
\text{regular local completion: no-go in the tested broad class; nonlocal reduced completion: viable but underdetermined.}
}
\]

That would already be a precise and potentially useful result to communicate to Jean-Pierre Petit.