# Refoliation / York-clock HDA pass — 2026-08-26

## Goal

Test the first genuinely nontrivial refoliation identity for the preferred architecture

\[
g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z]
\]

with one parent ADM phase space and no stationary phase-space antipode.

The previous pass showed that a spatial TT grading is necessarily foliation-dependent and that a configuration-only shared-normal implementation fails the HDA structure-function test. The question here is whether the missing HDA term can be supplied **without a new field**, by a relational clock already contained in the gravitational canonical variables.

The answer is **yes at the first nontrivial TT order around Minkowski**.

---

## 1. ADM conventions

Work around a flat Cauchy slice with

\[
q_{ij}=\delta_{ij}+h_{ij},\qquad \pi^{ij}=p^{ij},
\]

and canonical bracket

\[
\{q_{ij}(x),\pi^{kl}(y)\}
=\delta_{(i}^k\delta_{j)}^l\,\delta^3(x-y).
\]

Use the standard ADM scalar and momentum constraints (overall `16 pi G` factors suppressed):

\[
\mathcal H
=\frac1{\sqrt q}
\left(\pi_{ij}\pi^{ij}-\frac12\pi^2\right)
-\sqrt q\,R[q],
\]

\[
\mathcal H_i=-2q_{ij}D_k\pi^{jk}.
\]

At the flat background `q=delta`, `pi=0`, a normal descriptor `N` generates

\[
\delta_N h_{ij}=0,
\]

\[
\boxed{
\delta_N\pi^{ij}
=\partial^i\partial^jN-\delta^{ij}\Delta N
}
\]

in the sign convention adopted here. Therefore for the trace

\[
\pi:=\delta_{ij}\pi^{ij},
\]

\[
\boxed{\delta_N\pi=-2\Delta N.}
\]

A spatial descriptor `v^i` gives

\[
\boxed{
\delta_v h_{ij}=\partial_i v_j+\partial_jv_i,
\qquad
\delta_v\pi^{ij}=0
}
\]

at the background.

Status: `KNOWN_THEOREM` (linearized ADM gauge action; signs fixed by the declared convention).

---

## 2. Gravitational gauge coordinates with no new fields

For nonzero spatial momentum modes define

\[
\boxed{
\tau_Y:=-\frac12\Delta^{-1}\pi
}
\]

and

\[
\boxed{
X_i:=\Delta^{-1}
\left(\partial^jh_{ij}-\frac12\partial_i h\right),
\qquad
h=\delta^{ij}h_{ij}.
}
\]

Then the transformations above give

\[
\boxed{\delta_N\tau_Y=N,}
\]

\[
\boxed{\delta_vX_i=v_i,}
\]

while the crossed variations vanish at the flat background:

\[
\delta_v\tau_Y=0,
\qquad
\delta_NX_i=0.
\]

Thus `(tau_Y,X_i)` provide a linear gravitational gauge-coordinate chart for the four local Diff directions, away from the zero modes of `Delta`.

Status: `PROVED_HERE`.

### Interpretation

`tau_Y` is a nonlocal York-time potential. It is **not** an additional clock field: it is a functional of the trace of the existing ADM momentum. `X_i` are the corresponding spatial gauge coordinates built from the metric perturbation.

The inverse Laplacian means that boundary conditions/zero modes must be treated separately; this is consistent with the already isolated ADM/Bondi soft-charge sector.

---

## 3. Linear gauge dressing of the two readouts

Define the spatial gauge-invariant representative

\[
\widehat h_{ij}
:=h_{ij}-2\partial_{(i}X_{j)}.
\]

Under a spatial Diff, `X_i -> X_i+v_i` and therefore

\[
\delta_v\widehat h_{ij}=0.
\]

Let `J_phys` be the block grading on the gauge-invariant/constrained physical data (scalar odd, stationary vector even, chosen TT odd, with asymptotic charges graded separately). Then a linear spatial readout can be written

\[
\boxed{
h^-_{ij}
=2\partial_{(i}X_{j)}
+J_{phys}\widehat h_{ij},
}
\]

while

\[
h^+_{ij}=2\partial_{(i}X_{j)}+\widehat h_{ij}.
\]

Both metrics therefore acquire the **same gauge piece**, while only the gauge-invariant physical blocks are graded.

Status: `PROVED_HERE` for the gauge-equivariant construction; the particular physical block characters remain those recorded in the grading ledger.

---

## 4. The old TT structure-function mismatch

Now specialize to a pure TT perturbation on the relational gauge slice

\[
X_i=0,\qquad \tau_Y=0,
\qquad \pi^{ij}=0,
\]

with

\[
\partial^ih_{ij}=0,\qquad h^i{}_i=0.
\]

Take the radiative completion choice

\[
q^+_{ij}=\delta_{ij}+\epsilon h_{ij},
\qquad
q^-_{ij}=\delta_{ij}-\epsilon h_{ij}.
\]

Then

\[
(q_+)^{ij}=\delta^{ij}-\epsilon h^{ij}+O(\epsilon^2),
\]

\[
(q_-)^{ij}=\delta^{ij}+\epsilon h^{ij}+O(\epsilon^2).
\]

For two pure normal parent deformations `N,M`, define

\[
\beta_j=N\partial_jM-M\partial_jN.
\]

The parent HDA demands the tangential descriptor

\[
\boxed{
v_+^i=(\delta^{ij}-\epsilon h^{ij})\beta_j.}
\]

A frozen minus-branch HDA would instead give

\[
\boxed{
v_{-,\mathrm{intr}}^i
=(\delta^{ij}+\epsilon h^{ij})\beta_j.}
\]

The mismatch is

\[
\boxed{
v_+^i-v_{-,\mathrm{intr}}^i
=-2\epsilon h^{ij}\beta_j.}
\]

This reproduces the earlier shared-normal/configuration-only obstruction.

Status: `PROVED_HERE`.

---

## 5. Relational time generates exactly the missing shift

Use a common relational time coordinate locally of the form

\[
T=t-\tau_Y.
\]

For a metric whose spatial inverse is `q_sigma^{ij}`, changing from the `T`-adapted slicing back to the coordinate `t` produces, to first order in the clock gradient, a shift proportional to

\[
N_\sigma^i\sim q_\sigma^{ij}\partial_j\tau_Y.
\]

Therefore the **relative** shift between the minus and plus readouts for a parent normal deformation `N` is, to the first state order at which it matters,

\[
\boxed{
b_N^i
=2\epsilon N h^{ij}\partial_j\tau_Y+O(3).}
\]

On the gauge slice `tau_Y=0` this shift itself vanishes,

\[
b_N^i=0,
\]

but its variation under a subsequent normal deformation does not, because

\[
\delta_N\tau_Y=N.
\]

Hence

\[
\delta_N b_M^i
=2\epsilon M h^{ij}\partial_jN,
\]

\[
\delta_M b_N^i
=2\epsilon N h^{ij}\partial_jM.
\]

Their antisymmetrized field-dependence term is

\[
\boxed{
(\delta_N b_M-\delta_M b_N)^i
=-2\epsilon h^{ij}\beta_j.}
\]

This is exactly the missing structure-function term.

Status: `PROVED_HERE` for the TT/time-symmetric benchmark.

---

## 6. Explicit HDA algebroid morphism PASS

The correct state-dependent deformation-map identity is

\[
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
\]

On the gauge slice, the spatial part of the map is the identity for tangential descriptors because there is one diagonal spatial Diff. For two parent normal descriptors `N,M`, the right-hand side gives

\[
(q_-)^{ij}\beta_j
+(\delta_N b_M-\delta_M b_N)^i.
\]

Using the previous section,

\[
\begin{aligned}
(\delta^{ij}+\epsilon h^{ij})\beta_j
-2\epsilon h^{ij}\beta_j
&=(\delta^{ij}-\epsilon h^{ij})\beta_j\\
&=(q_+)^{ij}\beta_j.
\end{aligned}
\]

Therefore

\[
\boxed{
\Phi_-([(N,0),(M,0)]_+)
=[\Phi_-(N,0),\Phi_-(M,0)]_-^{\rm modified}
}
\]

through the first nontrivial TT order.

Status: `PROVED_HERE — FIRST REFOLIATION / NORMAL-NORMAL HDA PASS`.

### Meaning

The HDA mismatch is not repaired by a new propagating field. It is repaired by the **state dependence of the gauge/frame map**, specifically by the momentum-dependent York clock already contained in the parent phase space.

This is precisely the term that a frozen-projector calculation misses.

---

## 7. Why the earlier configuration-only no-go remains correct

If the branch map depends only on the instantaneous spatial configuration and carries no momentum/history/clock dependence, then on the time-symmetric slice

\[
\delta_N q_{ij}=0
\]

at the background, so

\[
(R_N\Phi)M-(R_M\Phi)N=0.
\]

The mismatch

\[
-2\epsilon h^{ij}\beta_j
\]

then survives.

Thus the present PASS does **not** invalidate the earlier no-go. It identifies the minimal assumption that had to be changed:

\[
\boxed{
\text{the refoliation map must depend on momentum/extrinsic-curvature or equivalent history/boundary data.}
}
\]

The York-clock construction supplies exactly such dependence without adding a new canonical pair.

Status: `PROVED_HERE`.

---

## 8. Matter consequence at this order

A minimally coupled matter sector on `g_-` represents the branch HDA with structure function `(q_-)^{ij}`. Pulling its lapse/shift descriptors back through the state-dependent map above adds the same field-dependence term that repaired the geometric HDA.

Therefore, at this TT benchmark order, arbitrary independent minus matter does **not** require a relation to plus matter in order to share the parent tangential descriptor.

The plus matter sector uses the parent descriptor directly; the minus sector uses the relationally corrected descriptor.

Status: `PROVED_HERE` for the HDA structure-function/morphism test. Full matter-backreacting scalar-constraint closure beyond this benchmark remains `OPEN`.

---

## 9. No new gravitational DOF

The quantities

\[
\tau_Y=-\frac12\Delta^{-1}\pi,
\qquad
X_i=\Delta^{-1}(\partial^jh_{ij}-\tfrac12\partial_i h)
\]

are functions of the existing ADM variables. They are gauge coordinates, not new dynamical variables.

The branch shift `b_N` is therefore also a functional of the same one-graviton phase space.

Hence the refoliation repair above adds

\[
\boxed{0}
\]

new local canonical pairs.

Status: `PROVED_HERE`.

---

## 10. Formal extension as a relational gauge chart

At the flat nonzero-mode background, the Faddeev-Popov map from gauge descriptors `(N,v^i)` to the clock variations `(delta tau_Y, delta X_i)` is the identity. Therefore it is invertible there.

By the standard local gauge-fixing / implicit-function construction, one can perturbatively correct the clocks order by order,

\[
\tau_Y\to\tau[z],
\qquad
X_i\to X_i[z],
\]

so that they continue to define a local relational gauge chart as long as the gauge-fixing operator remains invertible.

This gives a formal route to a nonlinear frame without introducing extra fields.

Status: `KNOWN_THEOREM` for the local gauge-fixing construction; `PROVED_HERE` that the Born-Janus nonzero-mode seed satisfies the required invertibility at Minkowski.

---

## 11. What is NOT solved

The PASS is deliberately narrow. It does not yet prove the full scalar constraint.

Still open:

1. extend the calculation away from `pi=0` and beyond pure TT;
2. include the scalar/Newtonian odd block and stationary vector/J-even block in the same relational frame;
3. include the second-order common kernels `c2` and relative completion `r2`;
4. calculate the normal-spatial and full normal-normal brackets with matter backreaction;
5. control the zero mode of `Delta^{-1}` using ADM/Bondi charges and boundary conditions;
6. translate the relational clocks into a Lorentz-covariant Cartan/Holst description.

The important result is that **there is no first TT refoliation no-go once the state-dependent relational clock is included**.

---

## 12. Revised minimal architecture

The most economical Route A is now:

\[
\boxed{
\text{one ADM/Cartan phase space}
+\text{gravitational relational clocks/frame}
+\text{two fiber readouts}
}
\]

with no additional clock matter and no second EH/Holst kinetic term.

The price is explicit pseudodifferential/nonlocal gauge dressing on a Cauchy slice, plus a separate boundary treatment of zero modes.

The next decisive calculation is the **scalar/Newtonian + TT combined HDA morphism** with the same clock system. If that passes, the next step is the full second-order `c2,r2` matter-coupled scalar bracket.
