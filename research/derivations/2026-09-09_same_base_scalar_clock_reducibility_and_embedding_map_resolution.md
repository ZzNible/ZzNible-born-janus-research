# Same-base scalar clock reducibility and embedding-map resolution

**Date:** 2026-09-09

## Executive result

The one-clock canonical Stueckelberg extension survives formally to all orders in the local constraint algebra, but a further distinction is necessary before claiming a manifest 4D realization.

Suppose one tries to represent the canonical clock by an **ordinary spacetime scalar field** `T(x)` living on the same base manifold as the gravitational and matter fields and transforming tensorially under the unique parent Diff.

Let the parent Diff act as

\[
\delta_D(\xi)T=\mathcal L_\xi T=\xi^\mu\partial_\mu T,
\qquad
\delta_D(\xi)Z=\mathcal L_\xi Z,
\]

where `Z` denotes all ordinary spacetime tensor fields.

Now demand the observer/Stueckelberg transformation suggested by the canonical construction,

\[
\delta_O(\alpha)T=\alpha,
\qquad
\delta_O(\alpha)Z=\mathcal L_{\xi_\alpha}Z,
\]

with a local vector field chosen so that

\[
\boxed{\xi_\alpha^\mu\partial_\mu T=\alpha.}
\]

On a patch where `dT` is nonzero this always has local solutions; if `dT` is timelike one may choose

\[
\boxed{
\xi_\alpha^\mu
=\alpha\,\frac{\nabla^\mu T}{\nabla T\cdot\nabla T}.
}
\]

But then, identically,

\[
\boxed{
\delta_O(\alpha)T
=\delta_D(\xi_\alpha)T,
\qquad
\delta_O(\alpha)Z
=\delta_D(\xi_\alpha)Z.
}
\]

Therefore the putative observer transformation is merely a field-dependent representative of the already-existing parent Diff orbit.  Field dependence of the descriptor does not create a new tangent direction in the local gauge distribution and does not increase the independent Noether-identity rank.

Hence

\[
\boxed{
\texttt{REFUTED: an ordinary same-base scalar }T\texttt{, transforming as a scalar under the unique parent Diff,}\
\texttt{can simultaneously provide an independent Stueckelberg gauge }\delta T=\alpha\texttt{ whose compensation on physical fields is only that same parent Diff.}
}
\]

This is the scalar analogue of the reducibility found for the BF observer completion.  Adding topological/internal auxiliaries does not change the conclusion if their observer transformation differs only by their already-existing internal gauge symmetry and variationally trivial Euler-derivative terms.

The canonical construction avoids the no-go because its `T` is **not** an ordinary spacetime scalar charged under the original parent constraints.  On the extended canonical phase space one first adds a separate gauge coordinate `(T,P_T)` with

\[
\boxed{
\{T,C_T[N]\}=0,
\qquad
\{T,D_T[v]\}=0,
}
\]

while the independent constraint

\[
\boxed{J_T[\alpha]=P_T[\alpha]-K_T[\alpha]}
\]

satisfies

\[
\boxed{
\{T,J_T[\alpha]\}=\alpha.
}
\]

Thus `T` is a **section/embedding coordinate**.  A geometric spacetime diffeomorphism on the enlarged description is represented by a diagonal combination of the transported parent constraints and the embedding/section constraint; it is not represented by the original parent HDA acting tensorially on `T` alone.

This points directly to the standard source--target embedding language of parametrized field theory.  Introduce a source/reference manifold with coordinates `sigma^A` and an embedding map

\[
\boxed{X^\mu(\sigma):\mathcal S\to M.}
\]

A target metric is pulled back as

\[
\boxed{
(g^X)_{AB}(\sigma)
=\partial_AX^\mu\partial_BX^\nu
 g_{\mu\nu}(X(\sigma)).
}
\]

The embedding variables have canonical momenta and, in parametrized field theory, enter first-class embedding constraints schematically of the form

\[
\boxed{P_\mu+H_\mu\approx0.}
\]

Status of that general statement: `KNOWN_THEOREM` in the Isham--Kuchar parametrized-field-theory framework.  Its Born--Janus realization remains `CONJECTURE`.

Locally, four embedding components do **not** contradict the previous one-clock result.  On a regular embedding patch one may impose a spatial embedding gauge

\[
\boxed{
X^i(\sigma)=\sigma^i,
\qquad
X^0(\sigma)=\sigma^0+T(\sigma),
}
\]

leaving one normal section variable.  Tangential embedding changes are represented by the already-existing spatial Diff constraints.  Therefore:

\[
\boxed{
\text{four components for a manifest embedding map}\neq
\text{four new physical or independent local clock modes.}
}
\]

This reconciles the two previous results:

1. `PROVED_HERE`: the HDA does not force four new independent embedding pairs; one normal clock plus existing `D_i` is locally sufficient canonically.
2. `KNOWN_THEOREM`: a manifest spacetime embedding map naturally has four coordinate components before spatial gauge fixing.

The source--target formulation also evades the exact same-base finite-jet pullback no-go in the correct sense.  The expression `g_{mu nu}(X(sigma))` is geometrically local as a pullback on the enlarged source--target field space; it is not being represented as a finite-order differential operator acting on `g(x)` at the same base point `x`.  This does **not** yet prove a local Born--Janus action: the elliptic York/CMC section-fixing sector, independent Noether rank, and zero extra physical DOF still require a full Legendre--Dirac analysis.

The immediate frontier therefore changes once more.  Trying to write the one-clock canonical extension as an ordinary scalar-tensor action on one spacetime base is the wrong manifest-covariantization target.  The clean target is a **parametrized source--target Cartan/Holst extension**, at least perturbatively, whose spatial embedding gauge reduces to the already-proved one-clock canonical parent.

---

## 1. Declared class: ordinary same-base scalar clock

Let `M` be the spacetime base and let

\[
T:M\to\mathbb R
\]

be an ordinary scalar field.

Let `Z` denote the parent Cartan/Holst variables, matter fields, and any tensorial auxiliary fields, all living on the same base `M`.

Assume there is only one physical parent Diff gauge group, acting conventionally:

\[
\boxed{
\delta_D(\xi)T=\xi^\mu\partial_\mu T,
}
\]

\[
\boxed{
\delta_D(\xi)Z=\mathcal L_\xi Z.
}
\]

Status: declared candidate class / standard tensorial Diff action.

We work on a local patch where

\[
dT\neq0.
\]

For the intended time function one further assumes timelike gradient when a normalized normal is needed.

---

## 2. Candidate independent observer transformation

The canonical one-clock extension suggests an arbitrary scalar gauge parameter `alpha(x)` with

\[
\boxed{\delta_OT=\alpha.}
\]

To compensate the change of section, suppose all physical/tensorial fields are transported by the parent Diff vector `xi_alpha`:

\[
\boxed{\delta_OZ=\mathcal L_{\xi_\alpha}Z.}
\]

Demand

\[
\boxed{i_{\xi_\alpha}dT=\alpha.}
\]

If `dT` is timelike,

\[
\boxed{
\xi_\alpha^\mu
=\alpha\frac{\nabla^\mu T}{\nabla_\rho T\nabla^\rho T}
}
\]

is one explicit local choice.

Status: `PROVED_HERE` local existence on the regular nonnull-gradient patch.

Tangential pieces `v` satisfying `v(T)=0` may be added; they are already ordinary spatial/tangential Diff directions and do not affect the argument.

---

## 3. Exact reducibility to parent Diff

For the same vector field,

\[
\delta_D(\xi_\alpha)T
=\xi_\alpha^\mu\partial_\mu T
=\alpha.
\]

Thus

\[
\boxed{\delta_OT=\delta_D(\xi_\alpha)T.}
\]

On every other tensorial field,

\[
\boxed{\delta_OZ=\delta_D(\xi_\alpha)Z}
\]

by construction.

Therefore

\[
\boxed{
\delta_O(\alpha)=\delta_D(\xi_\alpha[T,g,\ldots])
}
\]

on the full same-base tensorial field set.

Status: `PROVED_HERE`.

The descriptor is field dependent, but this does not create a new gauge vector independent of the parent Diff gauge distribution: at each regular field point it is literally one of the parent Diff tangent vectors.

Status: `PROVED_HERE` as a statement about local gauge-distribution rank.

---

## 4. Noether-rank consequence

Let the ordinary parent Diff Noether identity be schematically

\[
\boxed{
\mathcal N_\mu(E)=0.
}
\]

Smearing by a field-dependent vector `xi_alpha^mu` produces

\[
\boxed{
\xi_\alpha^\mu\mathcal N_\mu(E)=0,
}
\]

possibly supplemented after integrations by parts by terms coming from derivatives of the field-dependent smearing.

Those terms remain differential consequences/combinations of the same parent Diff identity; the number of arbitrary independent gauge functions has not increased.

Status: `PROVED_HERE` at the local module/rank level.

Equivalently, the observer gauge vector belongs pointwise to the module generated by the parent Diff gauge vectors.

Thus no new independent first-class generator with an additional canonical momentum component can be inferred from this transformation.

Status: `PROVED_HERE`.

---

## 5. Same-base scalar no-go

Under assumptions:

1. `T` is an ordinary scalar on the same spacetime base;
2. there is only one parent Diff;
3. parent Diff acts tensorially on `T` and all physical fields;
4. the candidate observer transformation has `delta T=alpha`;
5. its action on physical fields is only the parent Diff with `xi_alpha(T)=alpha`;
6. no additional independent gauge action exists on the physical variables;

one obtains

\[
\boxed{
\texttt{REFUTED: the observer transformation supplies an independent Stueckelberg gauge direction.}
}
\]

It is the same parent Diff direction written with a field-dependent scalar parameterization.

This is a local statement.  It does not depend on global topology.

---

## 6. Internal/topological auxiliaries do not automatically evade reducibility

Suppose extra auxiliaries `A` transform under

\[
\delta_OA
=\delta_D(\xi_\alpha)A
+\delta_{int}(\Lambda_\alpha)A
+\delta_{triv}A,
\]

where `delta_int` is an already-existing internal/topological gauge symmetry and `delta_triv` is proportional antisymmetrically to Euler derivatives.

Then the observer transformation class modulo trivial symmetries satisfies

\[
\boxed{
[\delta_O]
=[\delta_D(\xi_\alpha)]+[\delta_{int}(\Lambda_\alpha)].
}
\]

Status: `PROVED_HERE` as a gauge-identity rank statement.

Therefore it adds no independent observer identity beyond the already-counted parent and internal identities.

This is exactly the structure encountered in the previous BF pass.

---

## 7. Why the canonical `J_T` is genuinely different

The already-constructed local canonical extension starts from

\[
\Gamma_D\times T^*\mathcal T
\]

and a trivial clock constraint

\[
P_T\approx0.
\]

After the parameter-dependent canonical section transport `U_T`, define

\[
C_T=U_TC,
\qquad
D_T=U_TD,
\qquad
\theta_{I,T}=U_T\theta_I.
\]

The transported parent constraints act on the parent canonical variables but leave the new clock coordinate inert:

\[
\boxed{
\{T,C_T[N]\}=0,
\qquad
\{T,D_T[v]\}=0,
\qquad
\{T,G_T[\lambda]\}=0.
}
\]

Status: `PROVED_HERE` by construction of the direct-product extension and subsequent canonical transport on the parent factor.

The independent clock constraint is

\[
\boxed{
J_T[\alpha]=P_T[\alpha]-K_T[\alpha].
}
\]

It acts as

\[
\boxed{
\{T,J_T[\alpha]\}=\alpha.
}
\]

Status: previous/current `PROVED_HERE`.

Because only `J_T` contains the new momentum `P_T`, its gauge vector has a nonzero component in the new clock direction that cannot be generated by `C_T,D_T,G_T`.

Therefore `J_T` is independent on the extended phase space.

Status: `PROVED_HERE`.

---

## 8. Geometric spacetime Diff becomes a diagonal combination

Once an embedding/section coordinate is added, the phrase “spacetime diffeomorphism” must be distinguished from the original parent-HDA action on the old variables.

A geometric transformation that moves both the target fields and the embedding/section label can be represented schematically by a combination

\[
\boxed{
\mathcal G_{geom}[\xi]
=\mathcal G_{parent,T}[\xi]
+J_T[\alpha_\xi]
}
\]

with `alpha_xi` determined by the normal change of the embedding.

Status: `CONJECTURE` at the full Born--Janus 4D action level; its canonical section-chart analogue is `PROVED_HERE`.

The important structural point is that the independent `J_T` must exist **before** identifying such a diagonal geometric combination.  If `T` is simply declared to transform as an ordinary scalar under the original parent Diff from the start, the two gauge directions collapse into one and the extra Noether rank is lost.

Status: `PROVED_HERE` as the rank distinction established above.

---

## 9. Source--target embedding map

Introduce a reference/source manifold `S` with coordinates

\[
\sigma^A,
\qquad A=0,1,2,3,
\]

and a target spacetime `M` with coordinates `x^mu`.

An embedding is a map

\[
\boxed{
X:M_{source}=\mathcal S\to M_{target},
\qquad
\sigma\mapsto X^\mu(\sigma).
}
\]

Status: definition / standard parametrized-field-theory language.

For a target scalar,

\[
\boxed{\phi^X(\sigma)=\phi(X(\sigma)).}
\]

For a target metric,

\[
\boxed{
(g^X)_{AB}(\sigma)
=\partial_AX^\mu(\sigma)\partial_BX^\nu(\sigma)
 g_{\mu\nu}(X(\sigma)).
}
\]

Status: `KNOWN_THEOREM` / definition of pullback.

This is local as a geometric map on the enlarged source--target field space.

It is not a finite-order same-base differential operator taking `g(x)` to `g(x+xi)` at the same `x`, so it is not excluded by the finite-jet same-base translation no-go.

Status: `PROVED_HERE` as a scope distinction.

---

## 10. Canonical embedding constraints

In parametrized field theory, embeddings `X^mu(sigma)` have conjugate momenta `P_mu(sigma)`, and reparametrization/embedding constraints take schematically the form

\[
\boxed{
H_\mu(\sigma)
=P_\mu(\sigma)+h_\mu[\text{pulled-back fields};X](\sigma)
\approx0.
}
\]

Status: `KNOWN_THEOREM` in the Isham--Kuchar parametrized-field-theory framework.

Primary sources:

- C. J. Isham and K. V. Kuchar, *Representations of spacetime diffeomorphisms. I. Canonical parametrized field theories*, Ann. Phys. **164** (1985) 288--315, DOI `10.1016/0003-4916(85)90018-1`.
- C. J. Isham and K. V. Kuchar, *Representations of spacetime diffeomorphisms. II. Canonical geometrodynamics*, Ann. Phys. **164** (1985) 316--333, DOI `10.1016/0003-4916(85)90019-3`.

The exact form and rank of such constraints for the Born--Janus localized Cartan/Holst parent are not inherited automatically from those papers.

Status of the Born--Janus embedding realization: `CONJECTURE`.

---

## 11. Four embedding components versus one local clock

A manifest embedding map has four component functions `X^mu`.

This does **not** imply four new physical configuration DOF.

On a regular local patch choose a spatial embedding gauge

\[
\boxed{
X^i(\sigma)=\sigma^i.
}
\]

Then write the remaining normal/time embedding as

\[
\boxed{
X^0(\sigma)=\sigma^0+T(\sigma).
}
\]

Status: local gauge choice / `PROVED_HERE` kinematically where the embedding Jacobian is nondegenerate.

Tangential deformations are already represented by the spatial Diff constraints `D_i` of the parent canonical theory.

The HDA relation

\[
\{C,C\}\subset D
\]

shows that the noncommutativity of normal changes closes into precisely this existing tangential stabilizer.

Status: previous/current `PROVED_HERE`.

Thus

\[
\boxed{
\text{one normal clock after spatial embedding gauge fixing is compatible with a four-component manifest embedding map.}
}
\]

Status: `PROVED_HERE` locally at the gauge/kinematic level.

---

## 12. No contradiction with the previous HDA result

Two statements must be kept separate.

### Canonical gauge-rank statement

\[
\boxed{
\text{One additional normal clock pair is sufficient locally once the existing }D_i\text{ are retained.}
}
\]

Status: `PROVED_HERE` formally in the local canonical power series.

### Manifest embedding-coordinate statement

\[
\boxed{
\text{A spacetime embedding map }X^\mu\text{ has four coordinate components before gauge fixing.}
}
\]

Status: `KNOWN_THEOREM` / definition.

There is no contradiction because the three tangential embedding components are gauge/reparametrization coordinates whose role is already supplied canonically by the spatial Diff sector.

---

## 13. Why this is the natural resolution of exact locality

The previous pullback no-go proved that, for generic finite transport,

\[
\phi(x+\xi)
\]

cannot be represented by a universal finite-order differential operator acting only on jets of `phi` at the same point `x`.

In an embedding formulation one instead keeps

\[
\phi(X(\sigma))
\]

as the primitive local source--target pullback.

No infinite Taylor expansion is required to define the action on the enlarged geometry.

Status: `PROVED_HERE` as a representation/locality distinction.

This makes an embedding formulation a natural candidate for exact locality, but not a completed Born--Janus theory.

---

## 14. Minimal Born--Janus embedding target

The desired local action class is now schematically

\[
\boxed{
S_{BJ}^{emb}
=S_H[e,\omega]
+S_m^+[g_+^{X_+},\psi_+]
+S_m^-[g_-^{X_-},\psi_-]
+S_{sec}^{emb}
+S_{top/aux}
}
\]

with the strong restriction that there is still **one fundamental gravitational phase space and one physical parent Diff/Lorentz gauge content**.

Status: `CONJECTURE` ansatz only.

The embedding variables must be gauge/auxiliary, not a second gravitational sector.

After a suitable diagonal/source spatial gauge, the action must reduce to the already-proved local canonical one-clock parent through `O_2`.

Required canonical signature:

\[
\boxed{
J_T=P_T-K_T,
\qquad
K_T[\epsilon]
=C[\epsilon]
+\frac12D[q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)]
+\cdots.
}
\]

Status: required target from previous `PROVED_HERE` canonical result.

---

## 15. Minimal no-go statement

The present pass does **not** refute all one-clock 4D completions.

It refutes the narrower and tempting identification:

\[
\boxed{
\text{canonical section clock}
\equiv
\text{ordinary same-base spacetime scalar transforming under the original parent Diff}.
}
\]

Status: `REFUTED`.

The minimal assumption that must change is therefore not “one clock”.  It is **same-base ordinary-scalar realization of that clock**.

The clock must instead be represented as a section/embedding coordinate, or by another field structure with an independent Noether identity of equal canonical rank.

Status: `PROVED_HERE` as the logical consequence of the no-go.

---

## 16. Global caveat

The construction remains local/patchwise.

Torre showed that for closed-universe vacuum GR the GR constraint surface cannot generally be globally identified with that of an already-parametrized field theory.

Status: `KNOWN_THEOREM`.

Primary source:

- C. G. Torre, *Is general relativity an "already parametrized" theory?*, Phys. Rev. D **46** (1992) R3231, DOI `10.1103/PhysRevD.46.R3231`.

Therefore no global Born--Janus embedding atlas is inferred from the local construction.

---

## 17. New frontier

The nearest constructive target is now **not** a conventional scalar-tensor covariantization.

It is a perturbative parametrized Cartan/Holst action on source--target variables whose spatial gauge yields the one-clock canonical parent.

The hard test is:

1. introduce embedding variables with no physical DOF;
2. construct the local pulled-back York/CMC section operator;
3. derive the embedding momenta by Legendre transform;
4. show an independent first-class normal constraint reducing to `J_T=P_T-K_T`;
5. show the tangential embedding constraints are gauge-equivalent/reducible to the existing parent `D_i`, not a second physical Diff;
6. gauge-fix `X^i=sigma^i` and recover the explicit one-clock HDA connection;
7. gauge-fix `T=0` and recover the local Born--Janus Dirac parent through `O_2`;
8. verify zero extra TT/vector/scalar homogeneous data.

A failure at steps 4--5 would refute this minimal embedding resolution.

---

## 18. Status ledger for this pass

### `PROVED_HERE`

1. On a regular `dT != 0` patch, for arbitrary `alpha` one can choose `xi_alpha` with `xi_alpha(T)=alpha`.
2. If `T` is an ordinary same-base scalar and all physical fields are compensated only by `L_{xi_alpha}`, the putative observer transformation equals a field-dependent parent Diff exactly.
3. Field dependence of the Diff descriptor does not create an independent local gauge-distribution/Noether rank.
4. The canonical `J_T` avoids this reducibility because the transported parent constraints leave the independent section coordinate `T` inert while `J_T` alone shifts it.
5. A source--target pullback is outside the class excluded by the same-base finite-jet translation no-go.
6. A regular spatial embedding gauge `X^i=sigma^i` leaves one normal clock coordinate, consistent with the HDA result that existing spatial Diff absorbs tangential deformation algebra.
7. The minimal assumption invalidated is the identification of the canonical clock with an ordinary same-base spacetime scalar under the original parent Diff, not the one-clock canonical construction itself.

### `REFUTED`

1. An ordinary same-base scalar `T`, transforming conventionally under the unique parent Diff, can supply an independent Stueckelberg gauge `delta T=alpha` when its compensation on physical fields is only that same parent Diff.
2. The canonical one-clock PASS implies that one may obtain a manifest 4D action merely by promoting `T` to a standard scalar field on the same spacetime base.

### `KNOWN_THEOREM`

1. Pullback of tensors by an embedding map.
2. Isham--Kuchar parametrized-field-theory embedding variables and embedding constraints.
3. Torre global obstruction for closed-universe vacuum GR.

### `CONJECTURE`

1. A source--target parametrized Cartan/Holst Born--Janus action exists whose spatial gauge reduces to the one-clock local canonical parent through `O_2` and whose embedding sector has zero physical DOF.
2. Such an enlarged geometric formulation can give an exact-local representative without violating the same-base finite-jet pullback no-go.

### `OPEN`

1. Explicit parametrized Cartan/Holst differential-form action.
2. Full Legendre--Dirac embedding constraint rank.
3. Identification/reducibility of tangential embedding constraints with the single parent spatial Diff sector.
4. York/CMC elliptic section localizer in source--target variables.
5. Global/zero-mode/boundary/caustic sectors.
