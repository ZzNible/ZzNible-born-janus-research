# Full Poincare charge matching via a finite-dimensional York section

**Date:** 2026-09-01

This pass completes the finite-dimensional Poincare-charge side of the preferred-foliation York-JSG branch.

The main conclusion is conditional but strong: if the asymptotically flat York/readout elliptic block is regular and one chooses ten independent asymptotic charge modes spanning the linear ADM Poincare charges, then a finite-dimensional implicit-function argument produces, locally near Minkowski, a unique set of ten global matching coefficients that enforce

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu}}
\]

without modifying the hard charge-free TT data and without adding any local canonical pair.

This is a **readout reconstruction**, not a map inside the ordinary vacuum-GR constraint solution space. In particular, the negative-energy minus readout evades the positive-mass theorem because it does not satisfy the standard positive-scalar-curvature/vacuum Hamiltonian constraint.

All statuses use the project vocabulary.

---

## 1. Charge convention and JSG grading

On an asymptotically flat CMC slice satisfying standard parity/decay conditions, collect the ten Poincare charges as

\[
\boxed{Q=(E,P_i,J_i,K_i)}
\]

where `K_i=J^{0i}` are the boost/center-of-energy charges in a chosen asymptotic affine frame.

The JSG/PT grading is

\[
\boxed{\sigma(E,P,J,K)=(-E,-P,+J,+K).}
\]

**Status:** `SOURCE_JANUS` for the underlying `P^mu` odd / Lorentz moment even pattern; `PROVED_HERE` for this component form.

The map `sigma` is an involutive automorphism of the Poincare Lie algebra / Lie-Poisson charge algebra:

\[
\boxed{\sigma^2=I.}
\]

Indeed `P -> -P`, `J -> J` preserves the `JJ`, `JP`, and `PP` brackets.

**Status:** `PROVED_HERE`.

The Poincare Casimirs are preserved:

\[
P^2\mapsto P^2,
\qquad
W^\mu\mapsto-W^\mu,
\qquad
W^2\mapsto W^2.
\]

**Status:** `PROVED_HERE`.

---

## 2. Boost/center transformation

In a reference asymptotic frame write, schematically,

\[
J^{0i}=tP^i-EC^i
\]

(up to sign convention for `C`). Under the PT correspondence

\[
t\mapsto-t,\quad E\mapsto-E,\quad P\mapsto-P,\quad J^{0i}\mapsto J^{0i},
\]

one obtains

\[
\boxed{C^i\mapsto-C^i.}
\]

**Status:** `PROVED_HERE`.

This reflection of the center variable is frame-equivariant only if the asymptotic affine frame is itself transformed by PT. It must not be interpreted as the choice of an absolute bulk origin.

Under a translation `a`,

\[
J\mapsto J+a\wedge P.
\]

If simultaneously

\[
a\mapsto-a,\qquad P\mapsto-P,
\]

then `a wedge P` is even, exactly as required for `J`.

**Status:** `PROVED_HERE`.

Thus the 10-charge grading is compatible with an asymptotic PT-equivariant frame rather than an absolute spatial antipode in the bulk.

---

## 3. Four scalar charge modes: energy and boosts

The scalar conformal sector supplies four independent asymptotic charge coefficients.

For the flat linear elliptic model choose a smooth compactly supported `f_0` and solve

\[
-\Delta u_0=f_0.
\]

If

\[
\int f_0\,d^3x\neq0,
\]

then

\[
u_0=\frac{c_0}{r}+O(r^{-2}),
\]

so the coefficient `c_0` provides a monopole/energy mode.

Choose three compactly supported sources `f_i` with zero monopole and linearly independent dipole moments. Their solutions have

\[
\boxed{u_i=\frac{d_{ij}n^j}{r^2}+O(r^{-3})}
\]

with an invertible dipole matrix after normalization.

These provide three independent boost/center-of-energy modes without changing the monopole at linear order.

**Status:** `PROVED_HERE` for the flat linear elliptic model.

For conformally flat time-symmetric asymptotics,

\[
\phi=1+\frac{E}{2r}+\frac{d_in^i}{r^2}+\cdots,
\]

the dipole coefficient encodes the center/boost charge. For example, expanding a translated Schwarzschild conformal factor shows `d_i proportional to E C_i`.

**Status:** `PROVED_HERE` at asymptotic order.

Hence the scalar York/readout block has a natural four-dimensional finite charge complement `(E,K_i)`.

---

## 4. Six momentum/angular charge modes

The trace-free extrinsic-curvature sector admits six standard asymptotic TT charge modes carrying independent ADM linear momentum and angular momentum. In the conformally flat puncture/exterior model, Bowen-York tensors furnish explicit representatives for

\[
(P_i,J_i).
\]

**Status:** `KNOWN_THEOREM`.

Abstractly choose a linear six-mode section

\[
B_{PJ}:\mathbb R^6\to\{\text{asymptotic TT tensors}\}
\]

such that the linear charge extraction satisfies

\[
\boxed{DQ_{PJ}\circ B_{PJ}=I_6.}
\]

**Status:** theorem hypothesis; explicit in the standard Bowen-York asymptotic model.

The remaining hard TT space is the kernel of the six charge functionals and is left untouched by the finite-dimensional charge correction.

**Status:** `PROVED_HERE` once such a complement is chosen.

---

## 5. Ten-mode asymptotic charge section

Combine the four scalar charge modes and six TT charge modes into

\[
\boxed{B_Q:\mathbb R^{10}\to\mathcal D_{asymp}}
\]

with

\[
\boxed{DQ\circ B_Q=I_{10}}
\]

at the flat reference point.

**Status:** `PROVED_HERE` conditional on the standard asymptotic mode section described above.

This is a finite-dimensional complement only. It carries no arbitrary local function and therefore no new local field degree of freedom.

---

## 6. Coupled elliptic + charge-matching problem

Let `d` denote the parent hard/free York data. Let `u` denote all bulk elliptic reconstruction variables of the minus readout (conformal factor, longitudinal potential, etc.) and `c in R^10` the coefficients of the finite charge section.

Write the minus reconstruction equations abstractly as

\[
\boxed{\mathcal E_-(u,c;d)=0.}
\]

The full JSG charge condition is

\[
\boxed{Q_-(u,c;d)-\sigma Q_+(d)=0.}
\]

Define

\[
\mathfrak F(u,c;d)
=
\begin{pmatrix}
\mathcal E_-(u,c;d)\\
Q_-(u,c;d)-\sigma Q_+(d)
\end{pmatrix}.
\]

At Minkowski,

\[
(u,c,d)=(u_0,0,0),
\qquad
\mathfrak F=0.
\]

Assume the bulk elliptic linearization with its chosen boundary conditions is invertible on the charge-free complement. Normalize the ten charge modes so that the Schur complement of the derivative in `(u,c)` has the identity charge block.

Then

\[
D_{(u,c)}\mathfrak F
\]

is invertible.

By the Banach-space implicit function theorem there exist locally unique smooth functions

\[
\boxed{u_*(d),\qquad c_*(d)}
\]

such that

\[
\boxed{\mathcal E_-(u_*,c_*;d)=0}
\]

and

\[
\boxed{Q_-(u_*,c_*;d)=\sigma Q_+(d).}
\]

**Status:** `PROVED_HERE` under the stated elliptic regularity and charge-section hypotheses.

This is a finite-dimensional Lyapunov-Schmidt/implicit-function completion of the ten JSG charge conditions.

---

## 7. No new local gravitational DOF from charge matching

The ten coefficients `c_*(d)` are not independent initial data; they are determined functions of the single parent York data by the ten algebraic/asymptotic matching equations.

Therefore they add no local canonical pair.

**Status:** `PROVED_HERE`.

The hard charge-free TT datum is kept fixed by construction; the finite-dimensional modes only alter the Poincare charge complement and the forced scalar/longitudinal reconstruction.

**Status:** `PROVED_HERE` at the level of the chosen York splitting.

Thus the local gravitational DOF count remains the two TT configuration modes already established in the preferred-foliation Dirac analysis.

**Status:** prior/current `PROVED_HERE` locally.

---

## 8. Exact statement obtained — and statement not obtained

The construction gives exactly

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu}}
\]

for the reconstructed initial-data readouts in the local IFT domain.

**Status:** `PROVED_HERE` under the hypotheses of Section 6.

It does **not** prove a full field-space involution

\[
F_-\circ F_+=I
\]

or a second vacuum Einstein equation for the minus metric.

**Status:** full nonlinear field-deck involution `CONJECTURE`; second vacuum Einstein equation remains outside the current branch.

The exact involution is currently established only on the ten-dimensional charge grading `sigma`.

---

## 9. Positive-mass theorem correction

A tempting but incorrect interpretation would be to seek the map

\[
(E,P,J,K)\mapsto(-E,-P,+J,+K)
\]

inside the ordinary regular vacuum-GR initial-data solution manifold.

For asymptotically flat complete vacuum/DEC data, the positive-mass theorem forbids a nontrivial regular negative-energy image of a positive-energy solution.

**Status:** `KNOWN_THEOREM`.

Therefore such an internal vacuum-GR charge involution is

\[
\boxed{\texttt{REFUTED}}
\]

except for the zero-energy flat case / cases outside the theorem hypotheses.

The York-JSG minus object must instead be a **composite physical readout** obeying its own reconstruction equation and not the standard vacuum Hamiltonian constraint.

**Status:** `PROVED_HERE` as an architectural consequence.

For the sign-flipped Lichnerowicz model,

\[
-8\tilde\Delta\phi_-+\tilde R\phi_-
=-\lambda\tilde A^2\phi_-^{-7},
\]

the resulting scalar curvature is schematically

\[
\boxed{R[q_-]=-\lambda |A_-|^2\le0}
\]

in the conformally flat maximal vacuum test, rather than the standard GR relation `R=+|A|^2`.

**Status:** `PROVED_HERE`.

Hence the hypotheses behind positive mass are intentionally not satisfied by the minus readout. There is no contradiction.

---

## 10. Static Schwarzschild correction

The previous scalar-wave construction used the source `|A_TT|^2` to generate opposite Coulomb masses. It therefore says nothing by itself about time-symmetric Schwarzschild data, for which

\[
A_{ij}=0.
\]

With conformally flat regular `R^3`, the homogeneous equation and `phi -> 1` give the trivial solution `phi=1` unless one supplies an inner boundary/puncture, matter source, or asymptotic/global mass mode.

Therefore the finite energy charge mode in the ten-dimensional section is not optional: it is necessary to represent and reflect a static mass benchmark.

**Status:** `PROVED_HERE`.

This corrects any interpretation that the `|A_TT|^2` sign flip alone had already reproduced exact Schwarzschild `M -> -M`.

---

## 11. Relation to the finite-boundary-moduli no-go

The project previously proved that finitely many ADM/Poincare moduli cannot cancel an infinite-rank hard TT normal-equivariance defect.

That theorem remains valid.

Here the hard TT sector is deliberately common and no hard TT defect is being cancelled. The ten finite coefficients are used only to satisfy ten finite charge conditions.

Therefore the previous finite-rank no-go does not apply.

**Status:** `PROVED_HERE` as a scope distinction.

---

## 12. Remaining nonlinear falsifiers

The 10-charge initial-data reconstruction is not yet a complete theory. The next decisive tests are:

1. construct one explicit smooth global choice of the four scalar `(E,K_i)` charge modes and six `(P_i,J_i)` TT modes on the same asymptotically flat topology used for the benchmark;
2. prove the full coupled elliptic derivative in Section 6 is Fredholm/invertible on a specified weighted function space rather than leave it as a hypothesis;
3. evolve the reconstructed initial data under the proposed preferred-foliation parent dynamics and check preservation of the charge relation;
4. test Schwarzschild and Kerr as exact stationary readouts, not only asymptotic charge matches;
5. test FLRW separately, where asymptotic Poincare charges are absent and the present boundary construction cannot be the mechanism;
6. only after these tests revisit nonlinear stability/QFT.

The largest conceptual warning is step 5: the present York-JSG mechanism is naturally asymptotically flat. Cosmology will require a different global charge/normalization principle or will close this branch as a universal Janus completion.