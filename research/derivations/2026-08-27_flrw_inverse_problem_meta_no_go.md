# FLRW inverse problem: useful benchmark but structurally non-discriminating

Date: 2026-08-27

## Source basis

The published Janus FLRW system uses two metrics with scale factors `a(x0)` and `b(x0)`, a common chronological marker `x0`, and generalized energy conservation. In the dust era the 2021 JCM paper gives `V=W=1` and

\[
\rho c^2 a^3+\bar\rho\bar c^2 b^3=E=\mathrm{const},
\]

with separate first-order Friedmann-type equations for `a` and `b` and opposite-sign acceleration equations. This is `SOURCE_JANUS`.

## 1. Local Hamiltonization lemma

Consider any decoupled autonomous two-variable system

\[
\dot a=f(a),\qquad \dot b=g(b),
\]

on a patch where `f g != 0`.

Define

\[
Q(a)=\int^a\frac{du}{f(u)},\qquad
P(b)=\int^b\frac{dv}{g(v)}.
\]

Then

\[
\dot Q=1,\qquad \dot P=1.
\]

With

\[
\Omega=dQ\wedge dP,
\qquad
H=P-Q,
\]

Hamilton's equations reproduce the flow.

Status: `PROVED_HERE`.

## 2. Infinite non-uniqueness

Let

\[
I=P-Q.
\]

For any nonzero function `mu(I)`, define

\[
\Omega_\mu=\mu(I)dQ\wedge dP,
\qquad
H_\mu(I)=\int^I\mu(s)ds.
\]

For the vector field `X=partial_Q+partial_P`,

\[
\iota_X\Omega_\mu=\mu(I)dI=dH_\mu.
\]

Thus the same reduced FLRW trajectories admit infinitely many local Hamiltonian structures.

Status: `PROVED_HERE`.

Consequence: the earlier construction `Omega=dQ wedge dP`, `H=P-Q` is mathematically correct but **does not provide evidence for the unique Born-Janus parent symplectic structure**. It is a generic local Hamiltonization.

## 3. Parametrized scalar constraint is also generic

Adding a clock pair `(T,P_T)` gives

\[
\mathcal C=P_T+H(Q,P)\approx0.
\]

Gauge fixing `T=t` reproduces the reduced Hamiltonian evolution. Therefore obtaining a single scalar constraint in minisuperspace by this parametrization is not evidence that the full Cartan/Holst scalar constraint closes.

Status: `PROVED_HERE` as a standard parametrization construction.

## 4. Why FLRW cannot test the central HDA obstruction

In homogeneous minisuperspace the lapse has no spatial dependence. The hypersurface-deformation bracket

\[
\{H[N],H[M]\}=D[q^{ij}(N\partial_jM-M\partial_jN)]
\]

has vanishing structure-function term because

\[
\partial_iN=\partial_iM=0.
\]

The spatial diffeomorphism sector is also frozen by homogeneity. Hence a successful FLRW scalar constraint cannot test the nontrivial refoliation/HDA closure that is central to the full theory.

Status: `PROVED_HERE` as the homogeneous specialization of the standard HDA (`KNOWN_THEOREM`).

## 5. What FLRW can still test

FLRW remains useful for:

- source signs and determinant factors;
- generalized conservation and the `V,W` factors;
- deck/time-orientation conventions;
- existence of two Cauchy readouts from one state;
- whether a candidate reconstruction can reproduce the published `a,b` trajectories.

It cannot establish:

- the unique parent symplectic form;
- full scalar-scalar closure with spatially varying lapses;
- the number of local gravitational DOF;
- stability or QFT consistency.

## 6. Momentum-dependence insight: restricted status

If both `a` and `b` are to be independent local coordinates on a single two-dimensional parent phase space, at least one of them must generically depend on the conjugate direction. The `Q(a),P(b)` chart realizes this explicitly.

However this does **not** prove that the full `g_-` must depend on extrinsic curvature: the relative integration constant could in principle be fixed by boundary/topological data or the published solution family could impose an additional relation.

Status: `CONJECTURE` for full field theory; `PROVED_HERE` only for the chosen local phase-space chart.

## 7. Methodological consequence

Do not use the FLRW inverse problem as the primary go/no-go for the one-phase-space architecture. It is too underdetermined and its HDA is degenerate.

Return priority to an inhomogeneous Cauchy-readout test:

\[
z\mapsto(q_+[z],K_+[z];q_-[z],K_-[z]),
\]

with spatially varying lapse and two independent matter sectors. The next decisive benchmark should test the normal evolution of `K_-` in an inhomogeneous TT+KG configuration.

Status: `CONJECTURE` strategic priority based on the proved degeneracy above.
