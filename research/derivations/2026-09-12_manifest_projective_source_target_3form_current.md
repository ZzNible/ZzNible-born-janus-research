# Manifest projective source-target 3-form current in the one-Holst graph formulation

**Date:** 2026-09-12

## Executive result

The projective canonical transvection already had an exact phase-space generator

\[
G=\int_\Sigma T\,h_v.
\]

The missing first-order geometric object can be written directly as a spatial Cartan/source-target 3-form on the physical coframe graph.

Let `e_+ , e_-` be the two reconstructed spatial coframes on one parent slice, define

\[
\Lambda:=e_-e_+^{-1},
\]

and let `tau_-` be the symmetric internal spatial stress matrix of the minus matter sector. The inverse-coframe projective interpolation gives

\[
\boxed{h_v=-\sqrt{q_-}\,\mathrm{tr}[\tau_-(\Lambda-I)].}
\]

Status: previous `PROVED_HERE`.## 1. Leaf 3-form

Let `eta_-` denote the oriented spatial volume 3-form of the minus readout coframe on the common parent leaf,

\[
\eta_-:=\sqrt{q_-}\,d^3x
\]

in an adapted chart.

Define the source-target 3-form

\[
\boxed{
\mathcal F_3
:=-\mathrm{tr}[\tau_-(\Lambda-I)]\,\eta_-.
}
\]

Then

\[
\boxed{
\int_\Sigma T\,\mathcal F_3
=\int d^3x\,T h_v
=G.
}
\]

Status: `PROVED_HERE` by the previous coframe stress identity.

Thus the canonical transvection generator already has a direct coframe-current representative; no second connection or curvature kinetic term is needed.## 2. One-parent Lorentz covariance

Under the single diagonal internal rotation/Lorentz action on the spatial frame block,

\[
e_\pm\mapsto R e_\pm,
\]

one has

\[
\Lambda\mapsto R\Lambda R^{-1},
\qquad
\tau_-\mapsto R\tau_-R^{-1}.
\]

Therefore

\[
\mathrm{tr}[\tau_-(\Lambda-I)]
\]

is invariant, while `eta_-` is the metric volume form and is also invariant.

Hence

\[
\boxed{\mathcal F_3\text{ is invariant under the single parent Lorentz/Gauss group}.}
\]

Status: `PROVED_HERE`.

This is the current-level version of the previously proved Gauss/Ward cancellation of the inverse-coframe soldering companion.## 3. Spatial Diff covariance

Let the embedding clock `T` be a spatial scalar and let both reconstructed coframes be spatial tensorial readouts on the same parent leaf. Then `mathcal F_3` is a genuine spatial 3-form, so

\[
\boxed{G=\int_\Sigma T\mathcal F_3}
\]

is invariant under compactly supported spatial diffeomorphisms (or standard boundary conditions).

Status: `KNOWN_THEOREM` for integration of a scalar times a top form; application `PROVED_HERE`.

Consequently

\[
\boxed{\{D[\xi],G\}=0}
\]

and the finite canonical transformation

\[
U=e^{\operatorname{ad}_G}
\]

leaves the momentum constraint invariant while transforming the scalar constraint canonically.

Status: previous/current `PROVED_HERE`.## 4. Covariant clock representative

On a patch where the scalar clock `T` has timelike gradient, define

\[
n_\mu=-\frac{\nabla_\mu T}{\sqrt{-g^{\alpha\beta}\nabla_\alpha T\nabla_\beta T}},
\qquad
\eta_T:=\iota_n\epsilon.
\]

The physical minus spatial coframe and stress can be pulled to this leaf by the already-used reference-leaf graph. Define the scalar

\[
f_\Omega:=-\operatorname{tr}[\tau_-(\Lambda-I)].
\]

Then a spacetime representative of the generator current is

\[
\boxed{\mathcal G_3:=T\,f_\Omega\,\eta_{-,T},}
\]

where `eta_{-,T}` is the minus-readout spatial volume 3-form on the `T=const` leaf.

Its pullback satisfies

\[
\boxed{\int_{\Sigma_T}\mathcal G_3=G.}
\]

Status: `PROVED_HERE` as a foliation-covariant representative on a regular clock patch. Global clock existence is not assumed.## 5. Exact boundary 4-form and symplectic current

The exterior derivative

\[
\boxed{d\mathcal G_3}
\]

is an exact 4-form. Adding it to a first-order source-target action changes the presymplectic potential by a field-space exact term but leaves the Euler-Lagrange equations unchanged under the corresponding fixed-boundary variational problem.

Locally,

\[
\theta\mapsto\theta+\delta\mathcal G_3,
\qquad
\omega=\delta\theta\mapsto\omega+\delta^2\mathcal G_3=\omega.
\]

Status: `KNOWN_THEOREM` for exact spacetime boundary terms / covariant phase space; application `PROVED_HERE`.

Therefore this current cannot by itself generate new physics or a new canonical pair. Its role is exactly the already-identified Layer-T role: it supplies a canonical/source-target representative of the projective transvection while the physical content remains anchored in the endpoint readouts of Layer B.

Status: `PROVED_HERE` conceptual separation.

Caveat: identifying `d mathcal G_3` with an ordinary configuration-space local Lagrangian deformation after eliminating all matter momenta is not proved; the present statement is first-order/canonical/source-target.