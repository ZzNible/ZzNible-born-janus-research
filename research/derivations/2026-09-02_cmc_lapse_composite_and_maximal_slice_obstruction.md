# Composite CMC lapse, JSG K parity, and maximal-slice obstruction

**Date:** 2026-09-02

This pass completes the kinematic 3+1 lapse reconstruction for the CMC-Yamabe midpoint readout

\[
q^-_{ij}=u[q,K]^8 q_{ij},
\]

where `u` solves

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0.
\]

The main result is mixed:

- on every open branch with `K != 0`, a single parent lapse is enough; the minus lapse is a uniquely reconstructed composite and no second scalar multiplier is needed;
- the JSG/PT-compatible choice is naturally `K_-=-K`, not `K_-=K`, because it makes the radiative TT momentum odd while keeping the TT metric even;
- at a maximal slice `K=0`, the same construction is generically obstructed by time-dependent TT data: a finite minus lapse cannot enforce `K_-=0` unless the Yamabe midpoint is instantaneously stationary;
- in static `K=0` configurations the opposite problem occurs: the `K` relation does not determine the minus lapse at all, so the Newtonian lapse reflection requires an additional readout principle;
- in FLRW the composite lapse has a zero at finite `s`, where the reconstructed spacetime metric becomes degenerate on the common manifold.

All important statements use the project status vocabulary.

---

## 1. One spatial Diff and convective time derivative

Keep one parent spatial shift `beta^i` and define

\[
\mathcal D_t:=\partial_t-\mathcal L_\beta.
\]

Use the ADM sign convention

\[
\boxed{
\mathcal D_t q_{ij}=-2N_+K^+_{ij}.
}
\]

Let

\[
K:=q^{ij}K^+_{ij}
\]

be spatially constant on each preferred CMC leaf.

Status: `KNOWN_THEOREM` / convention.

Because the Yamabe midpoint map is spatial-Diff natural,

\[
\mathcal D_t q^-=
D_q\mathscr R_K[\mathcal D_t q]
+D_K\mathscr R_K[\mathcal D_tK]
\]

with no independent shift reaction.

Status: `PROVED_HERE`.

Thus one common spatial shift is sufficient for both spatial readouts.

---

## 2. Exact trace identity

For

\[
q^-_{ij}=u^8q_{ij},
\qquad
(q_-)^{ij}=u^{-8}q^{ij},
\]

one has exactly

\[
\boxed{
(q_-)^{ij}\mathcal D_tq^-_{ij}
=q^{ij}\mathcal D_tq_{ij}+24\mathcal D_t\ln u.
}
\]

Since

\[
q^{ij}\mathcal D_tq_{ij}=-2N_+K,
\]

this gives

\[
\boxed{
(q_-)^{ij}\mathcal D_tq^-_{ij}
=-2N_+K+24\mathcal D_t\ln u.
}
\]

Status: `PROVED_HERE`.

---

## 3. Composite lapse for `K_- = sigma K`

Let the minus extrinsic curvature be defined kinematically from the minus metric readout and a signed minus lapse `N_-`:

\[
K^-_{ij}:=-\frac1{2N_-}\mathcal D_tq^-_{ij}.
\]

Impose the parity relation

\[
\boxed{K_-:=q_-^{ij}K^-_{ij}=\sigma K,\qquad \sigma=\pm1.}
\]

Then the exact trace identity gives, for `K != 0`,

\[
\boxed{
N_-=\sigma\left(
N_+-\frac{12}{K}\mathcal D_t\ln u
\right).
}
\]

Status: `PROVED_HERE`.

This is the full 3+1 generalization of the FLRW lapse formula obtained in the previous pass.

The unconditional statement made previously that “same `K` fixes the minus lapse” must therefore be scoped to `K != 0` and to a chosen parity `sigma`.

Status: previous unconditional statement `REFUTED`; corrected conditional statement `PROVED_HERE`.

---

## 4. `dot u` is fixed by the same elliptic block

Differentiate the midpoint equation

\[
\mathcal Y(q,K,u)
=-8\Delta_q u+R[q]u+\frac23K^2u^5=0
\]

along the parent evolution.

The linearized operator in `u` is

\[
\boxed{
L_Y
=-8\Delta_q+R[q]+\frac{10}{3}K^2u^4.
}
\]

Therefore

\[
\boxed{
L_Y(\mathcal D_tu)
=-D_q\mathcal Y[\mathcal D_tq]
-\frac43Ku^5\mathcal D_tK.
}
\]

Status: `PROVED_HERE`.

Where the Yamabe linearization is invertible, `mathcal D_tu` is uniquely determined by `(q,K,N_+,beta,dot K)` and the parent phase-space data.

Status: `PROVED_HERE` conditional on elliptic invertibility.

In the preferred-foliation Dirac system, the parent lapse `N_+` is already fixed by preservation of the scalar foliation condition

\[
\chi=K-\tau(t)\approx0.
\]

Schematically,

\[
\boxed{\mathcal L_JN_+=\dot\tau+\text{known phase-space terms}}
\]

with `mathcal L_J` the parent CMC lapse-fixing operator.

Thus, wherever both elliptic blocks are invertible and `K != 0`, the sequence is

\[
(q,\pi,\psi_\pm)
\to N_+
\to u
\to \mathcal D_tu
\to N_-.
\]

No second scalar multiplier or second scalar canonical pair is introduced.

Status: `PROVED_HERE` under the stated invertibility hypotheses.

This answers the previous “one parent lapse versus two physical lapses” question positively on the open `K != 0` branch.

---

## 5. Exact tracefree extrinsic-curvature transformation

From the definition,

\[
K^-_{ij}
=u^8\left[
\frac{N_+}{N_-}K^+_{ij}
-\frac4{N_-}(\mathcal D_t\ln u)q_{ij}
\right].
\]

Decompose

\[
K^+_{ij}=A^+_{ij}+\frac13Kq_{ij}.
\]

Using the lapse relation of Section 3, the isotropic terms cancel exactly in the tracefree projection and one obtains

\[
\boxed{
A^-_{ij}
=u^8\frac{N_+}{N_-}A^+_{ij}.
}
\]

Status: `PROVED_HERE`.

For the tracefree ADM momentum,

\[
\pi^{ij}_{TT}\propto\sqrt q\,A^{ij},
\]

one consequently finds

\[
\boxed{
\pi_{-,TT}^{ij}
=u^4\frac{N_+}{N_-}\pi_{+,TT}^{ij}
}
\]

up to the fixed ADM normalization.

Status: `PROVED_HERE`.

Near a common weak-field midpoint where `u -> 1` and `mathcal D_tu -> 0`,

\[
N_-\to\sigma N_+,
\]

so

\[
\boxed{
q^-_{TT}\to +q^+_{TT},
\qquad
\pi^-_{TT}\to\sigma\pi^+_{TT}.
}
\]

Status: `PROVED_HERE`.

---

## 6. JSG/PT favors `sigma=-1`

The project previously established that the anti-symplectic lift of the common TT grading has

\[
q^{TT}\to+q^{TT},
\qquad
p^{TT}\to-p^{TT}.
\]

Status: prior `PROVED_HERE`.

The CMC-Yamabe spacetime reconstruction reproduces this linear TT parity precisely for

\[
\boxed{\sigma=-1,\qquad K_-=-K.}
\]

Status: `PROVED_HERE`.

This is also the geometrically natural sign under time reversal: the extrinsic curvature is odd under reversal of the oriented unit normal.

Status: `KNOWN_THEOREM`.

Therefore the currently preferred JSG-compatible branch is

\[
\boxed{
(q,K)\mapsto(\mathscr R_K(q),-K),
}
\]

not the earlier ad hoc `K_-=K` choice.

Status: `CONJECTURE` as the completion choice; its parity advantages are `PROVED_HERE`.

Because the midpoint equation depends only on `K^2`,

\[
\mathscr R_{-K}=\mathscr R_K,
\]

and hence

\[
\boxed{
(q,K)\mapsto(\mathscr R_K(q),-K)
}

is an exact involution wherever the elliptic midpoint is unique.

Status: `PROVED_HERE`.

---

## 7. Maximal-slice obstruction at `K=0`

At `K=0`, imposing either `K_-=K=0` or `K_-=-K=0` requires, for every finite nonzero `N_-`,

\[
(q_-)^{ij}\mathcal D_tq^-_{ij}=0.
\]

But the exact trace identity reduces to

\[
\boxed{
(q_-)^{ij}\mathcal D_tq^-_{ij}
=24\mathcal D_t\ln u.
}
\]

Therefore a necessary condition is

\[
\boxed{\mathcal D_tu=0.}
\]

Status: `PROVED_HERE`.

This condition is not an identity of the Yamabe reflection.

For maximal vacuum data, the parent Hamiltonian constraint gives schematically

\[
R[q]=A_{ij}A^{ij}.
\]

Near Minkowski, for a radiative TT perturbation of amplitude `epsilon`, the scalar-flat midpoint has

\[
u=1+\alpha^{(2)}+O(\epsilon^3)
\]

with

\[
\boxed{
-8\Delta\alpha^{(2)}+R^{(2)}[q]=0.
}
\]

Status: `PROVED_HERE` at second perturbative order.

For generic time-dependent TT data, `R^{(2)}` and equivalently the constrained `A_{TT}^2/(nabla h_{TT})^2` scalar source vary in time, so

\[
\boxed{\mathcal D_t\alpha^{(2)}\neq0}
\]

for an open set of radiative initial data.

Status: `PROVED_HERE` generically; existence follows by choosing TT data with nonstationary quadratic energy density.

Consequently there is no finite lapse `N_-` that can maintain `K_-=0` for those data.

\[
\boxed{
\text{CMC-Yamabe readout}
+K_-=\pm K
+\text{generic radiative evolution through }K=0
}
\]

is

\[
\boxed{\texttt{REFUTED}}.
\]

This is a new field-level obstruction. It is absent in the strictly linear TT theory because `u-1=O(epsilon^2)` there.

---

## 8. Static maximal slices have the opposite problem: lapse underdetermination

For a static `K=0` configuration with

\[
\mathcal D_tq=0,
\qquad
\mathcal D_tu=0,
\]

the condition `K_-=0` is satisfied for **any** finite nonzero `N_-`.

Status: `PROVED_HERE`.

Therefore the CMC parity relation alone does not determine the lapse magnitude in the static Newtonian sector.

Status: `PROVED_HERE`.

In particular, the previously established weak-field Janus requirement

\[
|N_-|=1-n+O(n^2)
\]

when

\[
N_+=1+n+O(n^2)
\]

cannot be derived from the spatial Yamabe reflection plus `K_-=\pm K` alone at `K=0`.

Status: `PROVED_HERE`.

A separate lapse-readout principle is therefore required if the completion is to include the static Newtonian benchmark in maximal slicing.

Status: `PROVED_HERE`.

---

## 9. FLRW branch and lapse-zero surface

For the hyperbolic FLRW plus branch

\[
\dot a^2=1-s,
\qquad
s=\lambda a^{-n},
\qquad
n=1+3w,
\]

the CMC-Yamabe spatial readout gives

\[
\boxed{b=\frac{a}{1-s}.}
\]

The magnitude of the composite lapse obtained from `|K_-|=|K|` is

\[
\boxed{
|N_-|
=\left|\frac{1-(n+1)s}{1-s}\right|.
}
\]

For the JSG-oriented branch `K_-=-K`, the signed lapse is the negative of the earlier same-orientation expression.

Status: `PROVED_HERE`.

At

\[
\boxed{s=\frac1{n+1}}
\]

one has

\[
N_-=0.
\]

Since the ADM determinant is

\[
\det g_-=-N_-^2\det q_-
\]

(independently of the shift), the spacetime readout is degenerate at this locus if both metrics are represented as tensors on the same common manifold chart.

Status: `PROVED_HERE`.

Thus this locus is not merely an ordinary lapse gauge choice within a nondegenerate Lorentzian metric.

Status: `PROVED_HERE`.

It may instead mark the boundary of the common-sheet domain or require a genuinely different chart/sheet groupoid interpretation.

Status: `CONJECTURE`.

The current construction is therefore only a local Lorentzian branch on intervals that do not cross the lapse-zero locus.

Status: `PROVED_HERE`.

---

## 10. What is and is not required dynamically

Because `g_-` is a composite readout rather than a second Einstein field, one must **not** separately impose the standard GR CMC lapse equation built from `(q_-,K^-_{ij},T_- )` as an independent equation.

Doing so would add a second dynamical requirement not implied by the one-phase-space parent action and would generically overconstrain the parent trajectory.

Status: `PROVED_HERE` as an architectural consequence.

The correct minimal requirement is:

1. one parent scalar constraint plus one physical foliation condition determine `N_+`;
2. the elliptic midpoint determines `u`;
3. its differentiated equation determines `dot u`;
4. the chosen JSG parity of `K` determines `N_-` kinematically where `K != 0`.

Status: `PROVED_HERE` under the elliptic regularity hypotheses.

---

## 11. Current fork

The CMC-Yamabe branch now has a precise fork.

### Branch H: nonzero-CMC / hyperboloidal physical foliation

Choose the physical foliation so that the relevant domain never contains a generic `K=0` slice. Then the composite lapse construction is well defined locally and the JSG choice `K_-=-K` gives the correct TT momentum parity.

Status: `CONJECTURE`.

This would require rebuilding the weak-field/asymptotic analysis on nonzero-CMC or hyperboloidal Minkowski slices, and replacing standard ADM charge language by the appropriate asymptotic/hyperboloidal charges where necessary.

Status: `PROVED_HERE` as a requirement of this route.

### Branch M: retain maximal/static slicing

Keep the successful maximal-slicing weak-field benchmark. Then the spatial CMC-Yamabe reflection does not determine the lapse in static configurations and is generically incompatible with `K_-=0` under nonlinear radiative evolution.

Status: `REFUTED` for using `K` parity alone as the complete lapse principle.

This route requires an independent but non-dynamical lapse reflection/readout, and that new rule must be checked against Diff covariance, Dirac counting, Newtonian sign, and radiative stability.

Status: `CONJECTURE`.

---

## 12. Highest-value next test

The next test should not impose a second Einstein lapse equation. It should ask whether there exists a **single spacetime scalar midpoint rule for the lapse**, compatible with the already constructed spatial Yamabe midpoint, such that:

\[
N_+=1+n\quad\Rightarrow\quad |N_-|=1-n+O(n^2)
\]

on static maximal weak fields,

while on `K != 0` CMC evolution it reduces to the kinematic composite lapse of Section 3 and remains finite/nonzero on the desired physical domain.

A natural candidate to test first is a multiplicative/exponential lapse midpoint (reciprocal lapse magnitude), because it gives the required linear sign without introducing a new field. Its compatibility with the CMC trace identity is not yet known.

Status: `CONJECTURE` / next falsification target.
