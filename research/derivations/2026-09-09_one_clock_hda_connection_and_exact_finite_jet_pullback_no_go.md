# One-clock HDA connection and exact finite-jet pullback no-go

**Date:** 2026-09-09

## Executive result

The previous pass showed that a lone BF normal does not by itself provide an independent nonlinear observer Stueckelberg gauge. The next question was whether the hypersurface-deformation algebra (HDA) itself forces a full set of four embedding variables, or whether a single local clock field is enough when the already-existing spatial Diff constraints are retained.

The answer is twofold.

First, **one clock is locally sufficient at the canonical level**.  The noncommutativity of two normal deformations is not an obstruction because their commutator lands in the already-existing spatial Diff stabilizer.  The required one-clock connection automatically acquires a tangential Diff compensator at first nonlinear order.  Writing

\[
G[T]=C[T]
\]

and using the formal canonical section map

\[
U_T=e^{\operatorname{ad}_{G[T]}},
\qquad
\operatorname{ad}_G F:=\{F,G\},
\]

the observer connection defined by

\[
\delta_\epsilon(U_TF)=\{U_TF,K_T[\epsilon]\}
\]

is

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12\{C[\epsilon],C[T]\}
+O(T^2).
}
\]

Using the HDA,

\[
\{C[N],C[M]\}
=D\!\left[q^{ij}(N\partial_jM-M\partial_jN)\right],
\]

this becomes

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12D\!\left[
q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)
\right]
+O(T^2).
}
\]

The second term is precisely the tangential correction required by refoliation geometry.  The independent clock constraint

\[
\boxed{J_T[\epsilon]=P_T[\epsilon]-K_T[\epsilon]}
\]

is Abelian in the clock-coordinate chart to the tested order because the functional Maurer--Cartan identity cancels the nonzero `\{C,C\}` bracket.  Thus the HDA does **not** force four new embedding scalars locally: one normal coordinate per point plus the pre-existing spatial Diff gauge is enough.

Second, this local canonical success does **not** solve exact all-order 4D finite-jet locality.  A finite nontrivial diffeomorphism pullback cannot be represented exactly by a finite-order differential operator on same-base fields.  For a scalar and constant displacement `xi`,

\[
(e^{\mathcal L_\xi}\phi)(x)=\phi(x+\xi).
\]

Any finite-jet linear local operator has polynomial Fourier symbol `P(k)`, whereas translation has symbol

\[
\boxed{e^{ik\cdot\xi},}
\]

which is not a polynomial for `xi != 0`.  Hence

\[
\boxed{
\texttt{REFUTED: an exact finite nontrivial same-base diffeomorphism pullback can be represented by a finite-jet local differential map on generic fields.}
}
\]

At every fixed perturbative order the exponential truncates and is finite-jet local, so the current `O_2` construction is unaffected.  The obstruction is specifically **exact all-order finite-jet same-base locality**.

Therefore the current frontier bifurcates cleanly:

1. **Perturbative/local canonical completion:** one clock is enough locally; no four-embedding necessity from HDA.
2. **Exact manifest 4D finite-jet completion:** one must add extra geometric structure capable of representing finite transport locally (for example an explicit embedding-map formulation on distinct source/target manifolds or an equivalent topological/connection unfolding), or else relax strict finite-jet locality.

This is a stronger and more precise statement than simply saying “four embeddings may be needed.”  The HDA does not force them; exact locality may.

---

## 1. Parent HDA conventions

Let the parent constraints be

\[
C[N]
\]

and

\[
D[\vec v].
\]

Use the standard local HDA form

\[
\boxed{
\{C[N],C[M]\}
=D[\beta(N,M)],
}
\]

with

\[
\boxed{
\beta^i(N,M)=q^{ij}(N\partial_jM-M\partial_jN).
}
\]

Also

\[
\boxed{
\{D[\vec v],C[N]\}=C[\mathcal L_vN],
}
\]

and

\[
\boxed{
\{D[\vec v],D[\vec w]\}=D[[v,w]].
}
\]

Status: `KNOWN_THEOREM` for canonical GR/Holst after the standard reduction, modulo Gauss terms in first-order variables.

The Born--Janus completion currently uses this **single** parent HDA.

---

## 2. One-clock section coordinate

Introduce one scalar section coordinate

\[
T(x)
\]

with conjugate momentum

\[
P_T(x).
\]

Status: auxiliary Stueckelberg extension.

At the reference section `T=0`, take the infinitesimal normal transport generator to be the parent scalar constraint

\[
\boxed{G[T]=C[T].}
\]

Status: local reference choice.

Define the formal canonical transport

\[
\boxed{
U_T=e^{\operatorname{ad}_{G[T]}}
}
\]

with

\[
\operatorname{ad}_G F:=\{F,G\}.
\]

Status: definition of a formal local canonical section chart.

No claim of exact finite-jet spacetime locality is made here.

---

## 3. Derivation of the observer connection

Expand

\[
U_TF
=F+\{F,G\}
+\frac12\{\{F,G\},G\}
+O(T^3).
\]

For an infinitesimal clock-coordinate variation

\[
\delta T=\epsilon,
\qquad
\delta G=C[\epsilon],
\]

one obtains

\[
\begin{aligned}
\delta(U_TF)
={}&\{F,\delta G\}
+\frac12\{\{F,\delta G\},G\}
+\frac12\{\{F,G\},\delta G\}
+O(T^2\epsilon).
\end{aligned}
\]

Seek `K_T[epsilon]` such that

\[
\boxed{
\delta(U_TF)=\{U_TF,K_T[\epsilon]\}.
}
\]

Let

\[
K_T[\epsilon]
=\delta G+K_1+O(T^2\epsilon).
\]

Then

\[
\{U_TF,K_T\}
=\{F,\delta G\}
+\{F,K_1\}
+\{\{F,G\},\delta G\}
+O(T^2\epsilon).
\]

Comparison gives

\[
\{F,K_1\}
=\frac12\left[
\{\{F,\delta G\},G\}
-\{\{F,G\},\delta G\}
\right].
\]

By Jacobi,

\[
\{\{F,\delta G\},G\}
-\{\{F,G\},\delta G\}
=\{F,\{\delta G,G\}\}.
\]

Hence

\[
\boxed{
K_1=\frac12\{\delta G,G\}.
}
\]

Therefore

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12\{C[\epsilon],C[T]\}
+O(T^2).
}
\]

Status: `PROVED_HERE`.

---

## 4. Explicit HDA tangential compensator

Using

\[
\{C[\epsilon],C[T]\}
=D\!\left[
q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)
\right],
\]

we obtain

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12D\!\left[
q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)
\right]
+O(T^2).
}
\]

Status: `PROVED_HERE`.

The crucial fact is that the obstruction to commuting normal deformations is **vertical with respect to the normal-coset coordinate**: it lies in the existing spatial Diff algebra.

Therefore a one-clock connection can absorb it without introducing three additional physical or auxiliary embedding coordinates.

Status: `PROVED_HERE` locally at the first nonlinear HDA order.

---

## 5. Maurer--Cartan cancellation

Define the independent clock constraint

\[
\boxed{
J_T[\epsilon]
=P_T[\epsilon]-K_T[\epsilon].
}
\]

Use

\[
\{T(x),P_T(y)\}=\delta(x,y).
\]

Then

\[
\{J_T[\epsilon],J_T[\beta]\}
=
\delta_\epsilon K_T[\beta]
-
\delta_\beta K_T[\epsilon]
+
\{K_T[\epsilon],K_T[\beta]\}.
\]

Status: `PROVED_HERE` in the declared sign convention.

At `T=0`,

\[
\delta_\epsilon K_T[\beta]
=\frac12\{C[\beta],C[\epsilon]\},
\]

and

\[
\delta_\beta K_T[\epsilon]
=\frac12\{C[\epsilon],C[\beta]\}.
\]

Hence

\[
\begin{aligned}
\delta_\epsilon K_T[\beta]
-
\delta_\beta K_T[\epsilon]
&=\{C[\beta],C[\epsilon]\},\\
\{K_T[\epsilon],K_T[\beta]\}_{T=0}
&=\{C[\epsilon],C[\beta]\}.
\end{aligned}
\]

They cancel:

\[
\boxed{
\{J_T[\epsilon],J_T[\beta]\}=0+O(T).
}
\]

Status: `PROVED_HERE`.

The all-order formal statement is the functional Maurer--Cartan flatness of the coordinate connection induced by the canonical family `U_T`.

Status: previous/current `PROVED_HERE` formally on the local canonical section chart.

---

## 6. Why the HDA does not force four clocks

The infinitesimal deformation of a hypersurface decomposes into:

- one normal descriptor per point;
- three tangential descriptors per point.

The tangential descriptors are already generated by the existing parent spatial Diff constraint `D_i`.

The HDA relation

\[
\{C,C\}\subset D
\]

means precisely that the failure of two normal deformations to commute lies in that existing stabilizer algebra.

Thus the local quotient of spacetime deformations by spatial reparametrizations has one normal direction per point.

Status: `PROVED_HERE` as a local algebraic consequence of the HDA.

Therefore:

\[
\boxed{
\texttt{REFUTED: the HDA alone forces introduction of four new embedding scalar pairs.}
}
\]

A single clock pair is sufficient for the local **normal section coordinate**, provided its connection contains the field-dependent spatial-Diff compensator.

This statement is local/patchwise and does not address global embedding topology or caustics.

---

## 7. Explicit one-clock canonical parent

Let `z` denote the already-localized Born--Janus parent phase-space variables, including the elliptic second-class auxiliaries.

Start from the trivial extension

\[
\Gamma_{triv}=\Gamma_D\times T^*\mathcal T
\]

with

\[
P_T\approx0.
\]

Apply the `T`-dependent canonical family `U_T` to all parent constraints and readouts:

\[
\boxed{
C_T=U_TC,
\qquad
D_T=U_TD,
\qquad
\theta_{I,T}=U_T\theta_I,
\qquad
g_{\pm,T}=U_Tg_\pm.
}
\]

Define

\[
\boxed{J_T=P_T-K_T.}
\]

Then a canonical first-order action is

\[
\boxed{
S_{1clk}
=\int dt\Big[
\Theta_D(z)\dot z
+P_T\dot T
-C_T[N]
-D_T[\vec N]
-J_T[\mu]
-\nu^I\theta_{I,T}
\Big].
}
\]

Status: `PROVED_HERE` as a local canonical construction.

Because this is obtained from the original local Dirac parent plus a trivial gauge pair by a parameter-dependent canonical transformation, it has exactly the same physical DOF count.

\[
\boxed{\Delta N_{phys}^{clock}=0.}
\]

Status: previous/current `PROVED_HERE`.

Gauge `T=0` recovers the reference parent exactly.

Status: `PROVED_HERE`.

---

## 8. Distinction between canonical locality and spacetime finite-jet locality

The formal canonical map

\[
U_T=e^{\operatorname{ad}_{C[T]}}
\]

is local order-by-order in `T` because each finite truncation contains only finitely many nested local brackets.

Status: `PROVED_HERE` perturbatively.

But the corresponding spacetime action on a tensor field is a finite diffeomorphism pullback,

\[
\Phi\mapsto\varphi_T^*\Phi,
\]

which is not generically a finite-order differential operator on fields living on the same base manifold.

Status: statement to be proved below.

---

## 9. Exact finite-jet pullback no-go: scalar proof

It is enough to test a scalar field on a flat local patch.

Take a constant nonzero displacement vector `xi` and the finite translation

\[
\boxed{
(\tau_\xi\phi)(x)=\phi(x+\xi).
}
\]

This is the finite diffeomorphism generated by the constant vector field `xi`.

Suppose there existed a finite-jet linear local differential operator of order `m`,

\[
\boxed{
L_\xi
=\sum_{|\alpha|\le m}a_\alpha(\xi,x)\partial^\alpha,
}
\]

that equals `tau_xi` on all smooth scalar fields in a translation-invariant flat patch.

For constant `xi` and constant background coefficients, test plane waves

\[
\phi_k(x)=e^{ik\cdot x}.
\]

Then

\[
L_\xi\phi_k
=P_\xi(k)e^{ik\cdot x},
\]

where `P_xi(k)` is a polynomial of degree at most `m`.

But

\[
\tau_\xi\phi_k
=e^{ik\cdot\xi}e^{ik\cdot x}.
\]

Thus equality on all plane waves would require

\[
\boxed{P_\xi(k)=e^{ik\cdot\xi}}
\]

for all `k` in an open set.

No finite polynomial can equal the nonconstant exponential on an open set when `xi != 0`.

Therefore

\[
\boxed{
\texttt{REFUTED: exact nontrivial finite translation is representable by a finite-order differential operator on generic scalar fields.}
}
\]

Status: `PROVED_HERE` no-go.

Since translations are a subclass of diffeomorphisms, this already excludes a universal finite-jet same-base representation of arbitrary finite diffeomorphism pullbacks.

---

## 10. Extension to nonlinear finite-jet readout maps

Suppose a nonlinear same-base finite-jet map

\[
\mathcal F[\phi,\xi](x)
\]

were claimed to equal

\[
\phi(x+\xi)
\]

for every scalar field `phi` in a neighborhood.

Linearize `mathcal F` with respect to `phi` about any regular background.  Its Frechet derivative with respect to `phi` is still a finite-order differential operator because `mathcal F` is finite-jet.

But the Frechet derivative of the exact pullback with respect to `phi` is again the translation operator `tau_xi`.

Section 9 excludes this for nonzero `xi`.

Hence

\[
\boxed{
\texttt{REFUTED: a nonlinear finite-jet same-base map can reproduce exact finite translation on generic fields.}
}
\]

Status: `PROVED_HERE`.

The same argument applies componentwise to generic tensor fields after fixing a trivial frame; tensor Jacobian factors do not remove the translated argument.

---

## 11. Why finite perturbative order survives

Expand

\[
\phi(x+\xi)
=e^{\xi\cdot\partial}\phi(x)
=\sum_{n=0}^{\infty}\frac1{n!}(\xi\cdot\partial)^n\phi(x).
\]

At fixed order `N`, truncate:

\[
\boxed{
\phi(x+\xi)
=\sum_{n=0}^{N}\frac1{n!}(\xi\cdot\partial)^n\phi(x)
+O(\xi^{N+1}).
}
\]

This is a finite-jet local expression of derivative order `N`.

Status: `PROVED_HERE`.

Therefore the existing fixed-order Born--Janus construction through `O_2` is fully compatible with local finite-jet Stueckelberg transport at that order.

The obstruction appears only when demanding a single exact all-order finite-jet same-base formula.

---

## 12. Consequence for exact manifest 4D locality

The canonical one-clock construction is exact as a formal canonical gauge extension, but its finite spacetime transport is generically infinite-jet when written solely in terms of fields at one base point.

Thus the following conjunction is excluded for generic finite transport:

\[
\boxed{
\text{same base}
+\text{exact all order}
+\text{nontrivial finite Diff pullback}
+\text{finite jet}.
}
\]

Status: `REFUTED` by Sections 9--10.

At least one assumption must change.

Possible changes:

1. allow formal/infinite-jet locality;
2. keep only perturbative finite-order locality;
3. introduce explicit embedding maps between a source manifold and target spacetime so the pullback is geometrically local in the embedding formulation;
4. introduce an equivalent local topological/connection unfolding that carries transport without representing it as a finite-order operator on the original same-base fields.

Only item 2 is already constructed in the present project.  Items 3--4 are `CONJECTURE` routes.

---

## 13. Do four embedding scalars solve the exact-locality problem automatically?

No automatic claim is made.

In a parametrized field theory one introduces embedding maps

\[
X^\mu:\Sigma\times\mathbb R\to M,
\]

and pulls target-space fields back along `X`.

Status: `KNOWN_THEOREM` / standard parametrized-field-theory language.

This makes finite transport geometric rather than a finite differential operator on same-base target fields.

However:

- it enlarges the field description;
- the first-class constraint rank must still be checked;
- the Born--Janus section localizer must still be embedded consistently;
- Torre's global obstruction forbids assuming global equivalence for closed-universe GR;
- one must show no new physical embedding modes survive.

Therefore a four-embedding realization is only a candidate exact-locality mechanism, not a result.

Status: `CONJECTURE` for Born--Janus.

---

## 14. Minimal interpretation of one clock versus four embeddings

The result of this pass is:

\[
\boxed{
\text{HDA algebraic closure: one clock locally suffices.}
}
\]

but

\[
\boxed{
\text{exact same-base finite-jet spacetime realization: one-clock finite pullback is impossible generically.}
}
\]

These are not contradictory.

The first statement concerns local canonical gauge rank.

The second concerns exact differential locality of a finite gauge transport.

Therefore four embeddings are **not forced by the HDA**, but an explicit embedding formulation may be the minimal clean way to retain exact spacetime locality without infinite jets.

Status: `PROVED_HERE` for the distinction; embedding minimality remains `CONJECTURE`.

---

## 15. Implication for the BF branch

The BF one-form can still serve as a topological normal carrier for the spatial York/CMC projector.

But it does not supply the independent observer gauge by itself, as proved in the previous pass.

The one-clock canonical construction supplies the correct independent gauge rank, but exact finite transport is not finite-jet same-base local.

Hence a promising composite architecture is:

\[
\boxed{
\text{one independent clock Stueckelberg coordinate}
+\text{topological normal/section carrier}
}
\]

with the two tied by constraints so that:

- the clock supplies `J_T=P_T-K_T`;
- the topological normal supplies the spatial projector without physical aether modes;
- spatial Diff remains the existing parent stabilizer;
- no four additional physical embedding pairs are introduced.

Status: `CONJECTURE`.

This composite candidate must undergo a full constraint-rank analysis before promotion.

---

## 16. New P0

There are now two precise routes.

### Route A -- perturbative local 4D completion through `O_2`

Construct a first-order Cartan/Holst action whose Stueckelberg transformations are the finite Lie-series truncation implied by

\[
K_T[\epsilon]
=C[\epsilon]
+\frac12D[q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)]
+O(T^2).
\]

Required result: its `3+1` split must reproduce the already-proved canonical one-clock parent and York/CMC elliptic section pair through `O_2`.

This is the nearest constructive target.

### Route B -- exact all-order manifest locality

Construct an explicit embedding/topological transport formulation whose action is local on its enlarged geometric field space and whose reduction reproduces the same one-clock canonical theory.

Required result: prove independent Noether rank, zero extra physical DOF, one parent HDA and exact Born--Janus readout reconstruction.

If neither route exists under finite field content and finite derivative order, the minimal assumption to relax is strict exact finite-jet locality.

---

## 17. Status ledger

### `PROVED_HERE`

1. For `U_T=exp(ad_{C[T]})`, the one-clock connection is
   \[
   K_T[\epsilon]=C[\epsilon]+\frac12\{C[\epsilon],C[T]\}+O(T^2).
   \]
2. HDA gives the explicit tangential correction
   \[
   \frac12D[q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon)].
   \]
3. The clock constraint `J_T=P_T-K_T` has vanishing self-bracket at the first nontrivial order by Maurer--Cartan cancellation.
4. The HDA does not algebraically force four new embedding scalar pairs; one normal clock coordinate plus the existing spatial Diff stabilizer suffices locally.
5. Exact nontrivial finite translation/pullback cannot be represented by a finite-order same-base differential operator on generic fields.
6. The nonlinear finite-jet version is also excluded by linearization in the transported field.
7. Every fixed perturbative truncation remains finite-jet local.

### `REFUTED`

1. The HDA alone forces four new embedding variables.
2. An exact nontrivial finite diffeomorphism pullback can be represented universally by a same-base finite-jet local map.
3. Fixed-order locality through `O_2` implies exact all-order finite-jet locality.

### `KNOWN_THEOREM`

1. Standard HDA of GR/Holst modulo Gauss terms.
2. Parametrized-field-theory embedding-map language.
3. Torre global obstruction remains applicable to claims of global parametrized equivalence in closed-universe vacuum GR.

### `CONJECTURE`

1. A one-clock Stueckelberg coordinate combined with a topological normal carrier can yield the minimal exact-rank local auxiliary architecture without four independent embedding pairs.
2. A source/target embedding formulation or equivalent topological connection can restore exact geometric locality with zero extra physical DOF.

### `OPEN`

1. Explicit first-order Cartan/Holst action realizing the one-clock connection through `O_2`.
2. Full nonlinear Dirac/Noether rank of the composite clock + topological-normal candidate.
3. Exact all-order local enlarged-field-space embedding realization.
4. Global/zero-mode/boundary/caustic sectors.
