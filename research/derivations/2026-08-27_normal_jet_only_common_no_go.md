# Normal-jet-only common no-go for an instantaneous spatial graph

Date: 2026-08-27

## 1. Purpose

The previous locality squeeze left an apparently attractive escape:

- keep the physical spatial metric readout `q_-` local/fiber/configuration-only so that the scalar HDA is not spoiled by a nonlocal `DF`;
- put the nonlinear forced common response entirely into the normal jet/extrinsic-curvature readout `K_-`.

This note tests that escape. The result is negative for an **instantaneous spatial graph preserved by the parent evolution**.

## 2. Kinematic graph-preservation lemma

Let the two spatial metrics be related on every Cauchy slice by an instantaneous graph

\[
\boxed{q_-=F[q_+]}
\]

on the physical hatted variables, with no independent minus spatial datum.

Use a common hatted slicing with lapse `N=1` and shift zero at the point of the calculation. Up to the global sign convention for extrinsic curvature,

\[
\dot q_{\pm\,ij}=2K_{\pm\,ij}.
\]

Differentiating the graph constraint gives

\[
\boxed{
K_- = DF_{q_+}[K_+]
}
\]

in this local frame, with the obvious additional lapse/shift/frame terms in a general descriptor.

Status: `PROVED_HERE`.

Thus once the spatial graph is fixed, the normal-jet graph is **not independent**. A common correction cannot be stored freely in `K_-` while leaving the spatial relation unchanged.

## 3. Perturbative expansion

On the radiative TT block write

\[
q_+
=q_0+\epsilon h+\frac{\epsilon^2}{2}a_2+O(\epsilon^3),
\]

and assume the Janus odd tangent

\[
F(q_0)=q_0,
\qquad
DF_{q_0}=-I
\]

on this physical block.

Let `F_2` be the quadratic Taylor coefficient of the spatial graph. Then

\[
q_-
=q_0-\epsilon h
+\frac{\epsilon^2}{2}
\left[-a_2+F_2(h,h)\right]
+O(\epsilon^3).
\]

Therefore the second-order common spatial coefficient is

\[
\boxed{
C_2^{(q)}
:=\frac12\left(q_{+,2}+q_{-,2}\right)
=\frac12F_2(h,h).
}
\]

Status: `PROVED_HERE`.

A crucial consequence is that the full second-order piece `a_2` already present in the plus metric cancels from the common. One cannot hide the required common TT response in the nonlinear evolution of `q_+` and recover it through a local odd graph: the common is controlled solely by the quadratic Taylor coefficient of the sheet relation.

## 4. The common normal jet is the time derivative of the same graph

Differentiate the common coefficient. If `F_2` is symmetric bilinear,

\[
\partial_t C_2^{(q)}
=F_2(h,\dot h).
\]

At linear order `dot h` is an invertible local linear image of the TT momentum `p` in the standard GR kinetic block. Hence the common extrinsic-curvature coefficient satisfies schematically

\[
\boxed{
C_2^{(K)}
=\mathcal L_{kin}\,F_2(h,p)
+\text{local kinematic/frame terms}.
}
\]

Status: `PROVED_HERE`.

In particular, if the spatial graph is order-zero or finite-jet local, its induced normal-jet graph is also finite-jet local at this order. It cannot contain an independent pseudodifferential radiative remainder.

## 5. Collision with the hard Einstein 2PM graph

The project already established:

- `BJ-C058 — PROVED_HERE`: no bilinear finite-jet local `F_2` reconstructs the generic forced common TT response of Einstein gravity;
- `BJ-C059 — PROVED_HERE`: on real nonresonant modes the invariant hard-TT graph is formally

\[
\boxed{F_2^{TT}=-S_2^{TT}/D}
\]

and is pseudodifferential/nonlocal on a Cauchy slice.

Combining these with the kinematic graph-preservation lemma gives:

\[
\boxed{
\text{local instantaneous }q_-\text{ graph}
\Longrightarrow
\text{local induced }K_-\text{ graph},
}
\]

whereas generic Einstein hard-2PM invariance requires a nonlocal common TT graph.

Therefore the missing hard common TT response cannot be moved entirely into `K_-` while keeping an instantaneous local/fiber spatial graph valid on every slice.

Status: `REFUTED` for the normal-jet-only escape under these assumptions.

## 6. Initial-slice loophole and why it is different

One may impose a simple spatial relation only on one initial slice, for example an odd/local `q_-` graph, while choosing a reconstructed `K_-` with the required common part. The parent evolution will then immediately generate a nonlocal/common correction in `q_-`:

\[
\dot q_-\sim K_-.
\]

This is mathematically allowed, but after the first instant `q_-` is no longer the original instantaneous local function of `q_+`.

Status: `PROVED_HERE`.

Thus this escape is not an instantaneous readout theory. It is a **history/solution-level reconstruction** specified by initial graph data plus propagated normal jet.

## 7. No-new-DOF statement for a history-level reconstruction

If the initial minus Cauchy data `(q_-,K_-)` are completely fixed functionals of the one parent Cauchy datum and the subsequent minus readout is obtained by deterministic propagation with no homogeneous solution added, then no additional gravitational Cauchy pair is introduced.

Status: `PROVED_HERE` kinematically.

However, as a functional of the instantaneous parent state, such a propagated readout is generally history-dependent unless an invariant instantaneous phase-space graph exists.

Status: `PROVED_HERE`.

## 8. Variational consequence

If matter is coupled to a history-defined `g_-[z]` inside an ordinary single-history action, the project retarded-adjoint result applies whenever the reconstruction is causal/retarded: the variation contains the adjoint advanced kernel.

Thus

\[
\boxed{
\text{history-level retarded readout}
+\text{ordinary action}
+\text{purely retarded backreaction}
}
\]

remains `REFUTED` under the standard assumptions.

This does not exclude time-symmetric/boundary-value/in-in formulations or an extended local constrained parent.

## 9. Updated trilemma for the spatial readout

For the generic hard radiative sector, the surviving choices are now:

1. **instantaneous configuration-only graph:** squeezed to local/fiber by HDA, then incompatible with generic hard 2PM (`REFUTED` under the current assumptions);
2. **instantaneous phase-space graph `q_-[q,p]`:** can encode the required common TT graph, but full 3+1 scalar/HDA closure with independent matter is still open; the 1+1 velocity-readout theorem is a strong warning, not yet a 3+1 theorem;
3. **history/solution-level readout:** can propagate the forced common without new homogeneous data, but ordinary causal variational implementation hits the retarded/advanced adjoint problem.

Status: `PROVED_HERE` as a logical trilemma within the accumulated assumptions.

## 10. Strategic consequence

The proposal

> keep `q_-` local/fiber on every slice and put all nonlinear common physics into `K_-`

is not a viable escape from the locality squeeze.

The next genuinely unresolved minimal class is the **instantaneous phase-space Cauchy graph**

\[
\boxed{
(q_-,K_-)=\mathscr J(q_+,K_+)
}

with no independent homogeneous TT data, where `q_-` itself may depend on the parent momentum through the hard common graph. The decisive task is now to test its 3+1 scalar bracket modulo Diff/Gauss rather than infer failure from the 1+1 proxy.
