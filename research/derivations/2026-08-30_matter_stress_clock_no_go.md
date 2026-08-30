# Matter-stress no-go for gravity-only intrinsic normal clocks

**Date:** 2026-08-30

This pass sharpens the matter-dressed clock residue first seen in `2026-08-26_clock_connection_hda_cartan_seed.md`.

The old York/clock-connection repair worked in vacuum because a gravity-only clock `T[z_G]` could be normalized so that

\[
R_N T=N.
\]

With arbitrary independent matter, the full normal generator changes the gravitational momentum through the **spatial stress**, whereas the Hamiltonian and momentum constraints on a Cauchy slice see only the matter energy density and momentum density. This creates a degeneracy: two matter states can share the same admissible gravitational Cauchy data and nevertheless drive a gravity-only clock differently.

The result below is a conditional but sharp no-go:

> In the standard ADM common-background / minimally-coupled KG class, a universal **gravity-only intrinsic clock** cannot satisfy `R_N T=N` for all independent matter states while the descriptor pull-over remains a function only of the gravitational readout geometry.

The minimal clean escape is the parametrized-embedding route developed later in the project: introduce pure-gauge embedding clocks with one first-class constraint per clock, so no physical DOF are added. A matter-dependent intrinsic clock or specifically tuned cross terms are other logical possibilities, but then the pull-over is no longer purely a functional of the gravitational geometry unless an additional cancellation is proved.

All statuses follow the project convention.

---

## 1. Scope and assumptions

Work in an ADM chart near a common-background slice with canonical gravitational variables

\[
(q_{ij},\pi^{ij})
\]

and two independent minimally coupled Klein-Gordon sectors.

Assume:

1. **One parent Diff:** on a pure gauge/embedding direction, the two physical metric readouts have the same tangent. Thus the matter contribution to the gauge-clock backreaction is the same-sign sum of the two sector stresses. This is distinct from the odd physical source block, where the chain rule gives `T_+-T_-`.
2. **Gravity-only intrinsic clock:** `T=T[q,\pi]` contains no explicit matter variables.
3. **Geometric pull-over:** at fixed gravitational Cauchy state the lapse/shift pull-over is fixed by the two readout geometries, not by arbitrary extra information about the matter microstate.
4. **Standard leading KG coupling:** at the common background and at the order tested, the matter Hamiltonian depends on the gravitational spatial configuration but not on the gravitational momentum. Momentum/K-dependence of a proposed physical readout that already contributes at this order is outside this theorem and must be tested separately.
5. The clock is required to be a genuine local embedding coordinate on the gauge slice, i.e.

\[
\boxed{\{T(x),H_{BJ}[N]\}=N(x)}
\]

for arbitrary compact-support lapse `N`, at least to the perturbative order under consideration.

**Status:** assumptions defining the no-go class.

---

## 2. Standard ADM normalization

Use

\[
\mathcal H_G
=\frac{2\kappa}{\sqrt q}
\left(\pi^{ij}\pi_{ij}-\frac12\pi^2\right)
-\frac{\sqrt q}{2\kappa}R.
\]

**Status:** `KNOWN_THEOREM`.

At a flat time-symmetric background

\[
q_{ij}=\delta_{ij},\qquad \pi^{ij}=0,
\]

the normal variation of the trace momentum is

\[
\boxed{
\delta_N\pi\big|_G
=-\frac1\kappa\Delta N
}
\]

in these conventions.

**Status:** `KNOWN_THEOREM` / standard ADM evolution equation.

Therefore the linear York clock

\[
\boxed{
T_Y=-\kappa\Delta^{-1}\pi
}
\]

satisfies

\[
\boxed{\delta_NT_Y\big|_G=N}
\]

on nonzero spatial modes.

**Status:** `PROVED_HERE` from the displayed normalization; this is the convention-adjusted form of the earlier project York clock.

---

## 3. KG spatial-stress contribution

For one minimally coupled scalar,

\[
H_{KG}[N]
=\frac12\int d^3x\,N\left[
\frac{\Pi^2}{\sqrt q}
+\sqrt q\left(q^{ij}\partial_i\phi\partial_j\phi+m^2\phi^2\right)
\right].
\]

**Status:** `KNOWN_THEOREM`.

Its variation with respect to the spatial metric is

\[
\boxed{
\frac{\delta H_{KG}[N]}{\delta q_{ij}}
=-\frac12N\sqrt q\,S^{ij}
}
\]

where `S^{ij}` is the spatial stress measured by the slice normal.

**Status:** `KNOWN_THEOREM`; also verified directly here.

At the flat background,

\[
S^i{}_i
=\frac32\Pi^2
-\frac12|\nabla\phi|^2
-\frac32m^2\phi^2.
\]

Hence

\[
\boxed{
\delta_N\pi\big|_{KG}
=\frac N2S^i{}_i
=\frac N4\left(
3\Pi^2-|\nabla\phi|^2-3m^2\phi^2
\right).
}
\]

**Status:** `PROVED_HERE`.

For the York clock this gives

\[
\boxed{
\delta_NT_Y
=N
-\frac\kappa2\Delta^{-1}\left[N S^i{}_i\right]
}
\]

for one sector, and on the gauge-even common block

\[
\boxed{
\delta_NT_Y
=N
-\frac\kappa2\Delta^{-1}\left[N(S_+{}^i{}_i+S_-{}^i{}_i)\right]
+\cdots.
}
\]

**Status:** `PROVED_HERE` under the scope assumptions.

This is the explicit matter drift `chi_N` anticipated in the 2026-08-26 clock-connection note.

---

## 4. Why the drift is not fixed by the Cauchy constraints

The Einstein scalar and momentum constraints couple to the matter Cauchy densities

\[
\rho=T_{\mu\nu}n^\mu n^\nu,
\qquad
j_i=-T_{\mu\nu}n^\mu q^\nu{}_i.
\]

They do **not** fix the full spatial stress tensor

\[
S_{ij}=T_{\mu\nu}q^\mu{}_iq^\nu{}_j.
\]

**Status:** `KNOWN_THEOREM`.

For a massless KG field at a point,

\[
\rho=\frac12(\Pi^2+|v|^2),
\qquad
j_i=\Pi v_i,
\qquad
v_i:=\partial_i\phi.
\]

Consider two classes with the same positive value `rho=rho_0` and `j_i=0`.

### A. Pure time-kinetic data

\[
\Pi^2=2\rho_0,\qquad v_i=0.
\]

Then

\[
\boxed{S^i{}_i=3\rho_0.}
\]

### B. Pure gradient data

\[
\Pi=0,\qquad |v|^2=2\rho_0.
\]

Then

\[
\boxed{S^i{}_i=-\rho_0.}
\]

Thus the same Cauchy constraint sources `(rho,j)` can coexist with different spatial stress.

**Status:** `PROVED_HERE`.

Moreover, at fixed `|v|`, varying the direction of `v_i` varies the tracefree tensor

\[
v_iv_j-\frac13|v|^2q_{ij}.
\]

Rank-one projectors `v_iv_j` as `v` varies span the symmetric tensor space; combining orientation changes with the kinetic-vs-gradient trace change spans all symmetric directions locally.

**Status:** `PROVED_HERE` as a pointwise linear-span statement.

Therefore arbitrary changes of the spatial stress can be made while leaving the local values of the constraint data `rho,j` unchanged.

---

## 5. General gravity-only clock variation

Let `T(x)=T[q,pi](x)` be any regular gravity-only clock functional in the scope class. At the common background, because the leading matter Hamiltonian has no gravitational-momentum dependence,

\[
\boxed{
\{T(x),H_m[N]\}
=-\int d^3y\,
\frac{\delta T(x)}{\delta\pi^{ij}(y)}
\frac{\delta H_m[N]}{\delta q_{ij}(y)}.
}
\]

**Status:** `PROVED_HERE`.

Using the stress variation,

\[
\boxed{
\{T(x),H_m[N]\}
=\frac12\int d^3y\,
N(y)\sqrt q\,
\frac{\delta T(x)}{\delta\pi^{ij}(y)}S^{ij}(y).
}
\]

**Status:** `PROVED_HERE`.

Now compare two matter Cauchy states with the same `rho,j`, hence compatible with the same gravitational constraint data, but with a stress difference `Delta S^{ij}`.

If `T` is to satisfy the same unit-clock equation

\[
\{T,H_{BJ}[N]\}=N
\]

for both states at the same gravitational point, then

\[
\boxed{
\int d^3y\,
N(y)\sqrt q\,
\frac{\delta T(x)}{\delta\pi^{ij}(y)}
\Delta S^{ij}(y)=0
}
\]

for every compact-support `N` and for all allowed stress differences.

**Status:** `PROVED_HERE`.

By the local stress-span result of Section 4, this forces

\[
\boxed{
\frac{\delta T(x)}{\delta\pi^{ij}(y)}=0
}
\]

distributionally on the tested patch.

**Status:** `PROVED_HERE` under the stress-richness/regularity assumptions.

---

## 6. Contradiction on a time-symmetric slice

At

\[
\pi^{ij}=0
\]

the gravitational normal velocity of the spatial metric is

\[
\boxed{
\{q_{ij},H_G[N]\}=0
}
\]

for zero shift.

**Status:** `KNOWN_THEOREM`.

If the universal-matter condition forced

\[
\delta T/\delta\pi^{ij}=0,
\]

then the remaining `q`-dependence of the clock gives

\[
\boxed{
\{T,H_G[N]\}=0
}
\]

at that time-symmetric point.

**Status:** `PROVED_HERE`.

This contradicts the required embedding-clock transversality

\[
\boxed{\{T,H_{BJ}[N]\}=N.}
\]

Therefore:

\[
\boxed{
\text{no universal gravity-only intrinsic unit normal clock exists in this ADM/KG class.}
}
\]

**Status:** `PROVED_HERE` under assumptions 1--5.

---

## 7. Consequence for the old Faddeev-Popov normalization rescue

The 2026-08-26 clock note proposed

\[
\mathcal M_T:N\mapsto R_N^{full}T
=N+\chi_N
\]

and the possible replacement of `N` by `M_T^{-1}N`.

For the York clock,

\[
\chi_N
=-\frac\kappa2\Delta^{-1}\left[N(S_+{}^i{}_i+S_-{}^i{}_i)\right]+\cdots.
\]

**Status:** `PROVED_HERE`.

Hence `M_T` and `M_T^{-1}` depend explicitly on the spatial stresses of the independent matter sectors.

But two matter states can have the same gravitational Cauchy data and the same constraint sources `rho,j` while having different `S_ij`.

Therefore a descriptor map built from this normalization is not a functional of the gravitational readout geometry alone.

\[
\boxed{
\text{matter-dependent FP normalization of a gravity-only intrinsic clock}
\neq
\text{gravity-only geometric pull-over}.
}
\]

**Status:** `PROVED_HERE` under the scope assumptions.

Thus the old route 1 does not solve the present geometric-pull-over problem if matter-independence of `Phi` is retained.

---

## 8. Matter-dressed intrinsic clocks have the same architectural cost

One can try

\[
T_{dress}=T_G+T_m
\]

so that

\[
\{T_{dress},H_{BJ}[N]\}=N.
\]

This is not algebraically excluded.

**Status:** `CONJECTURE` as a possible construction.

However the resulting clock slices and descriptor pull-over become explicit functionals of the matter microstate unless a further theorem proves cancellation of that dependence in the final geometric `Phi`.

**Status:** `PROVED_HERE` as a logical consequence of explicit matter dependence.

This would weaken the current architecture in which

\[
\Phi_{-,z}=\rho_{-,z}^{-1}\tau_*\rho_{+,z}
\]

is determined by the gravitational readout geometry.

It is therefore not the preferred minimal completion.

---

## 9. Cross terms can still evade the theorem

The no-go does **not** cover a scalar generator with additional readout-forced gravitational-matter cross terms whose contribution to `R_N T` cancels the spatial-stress drift while the final descriptor map remains geometric.

Such a cancellation would have to hold for arbitrary independent matter states and therefore is highly constrained.

**Status:** `CONJECTURE / OPEN`.

Equivalently, a candidate can evade the theorem if the leading physical metric readout already depends on gravitational momentum/K strongly enough that the matter Hamiltonian acquires compensating gravitational-momentum derivatives at the same perturbative order.

That possibility is outside assumption 4 and must be tested directly against the source-sign and normal-equivariance conditions.

**Status:** `CONJECTURE / OPEN`.

---

## 10. Parametrized embedding clocks evade the no-go cleanly

Introduce independent embedding variables

\[
(X^\mu,P_\mu)
\]

with one first-class embedding constraint per pair, or locally a clock pair `(t,p_t)` with

\[
\mathcal C=p_t+H\approx0.
\]

Then

\[
\boxed{\{t,\mathcal C[N]\}=N}
\]

kinematically, independently of the matter spatial stress.

**Status:** `KNOWN_THEOREM` / direct canonical identity.

Because each added canonical pair is accompanied by a first-class constraint, no physical degree of freedom is added.

**Status:** `KNOWN_THEOREM`.

Therefore the parametrized-clock construction of

`2026-08-30_parametrized_clock_autonomization_of_dynamic_deck.md`

is not merely a convenient rewrite. Within the no-go class proved here, it is the **minimal clean way** to keep

- the deck embedding-dependent,
- the pull-over geometric/matter-independent,
- and the physical gravitational DOF count unchanged.

**Status:** `PROVED_HERE` within the present class.

---

## 11. Relation to the multi-fingered Maurer-Cartan test

The result changes the most economical input to the bulk curvature test.

Using an intrinsic York/CMC clock in the two-KG benchmark injects a matter-stress-dependent connection drift before the genuine Janus readout curvature is even tested.

Therefore the cleanest P0 benchmark is now:

1. use **pure-gauge parametrized embedding clocks** for the HDA base variables;
2. keep the gravitational sheet/readout map matter-independent;
3. compute the readout-forced Hamiltonian reaction `Khat_N` on the physical Holst variables;
4. test

\[
\boxed{
P_{phys}\left(
\delta_N\widehat K_M
-\delta_M\widehat K_N
+\{\widehat K_N,\widehat K_M\}
-\widehat K_\beta
\right)=0.
}
\]

**Status:** `PROVED_HERE` as the sharpened experimental design.

This removes the avoidable York-clock matter contamination from the decisive curvature test.

---

## 12. Verdict

The earlier statement

\[
\text{“York/CMC is a useful local clock chart”}
\]

remains true in vacuum and in restricted matter sectors.

But the stronger statement

\[
\boxed{
\text{“a gravity-only intrinsic York/CMC-type clock can be the universal matter-coupled embedding variable while Phi stays geometric”}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under assumptions 1--5.

The hypothesis that must be changed is minimal and explicit: either introduce pure-gauge embedding clocks, permit matter-dependent gauge clocks/pull-over, or construct compensating cross terms / leading K-dependence and prove that they restore matter-independent geometric normal transport.

The first option is currently the cleanest surviving route.