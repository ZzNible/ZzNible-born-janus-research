# Reduced geodesic-reflection completion candidate

**Date:** 2026-08-29

This pass deliberately stops the sequence of increasingly local coefficient checks and asks a bigger question:

> Can one write an explicit classical Born-Janus model with one gravitational phase space, two physical metric readouts, the Janus linear source sign, no second graviton and no quadratic ghost — even before proving the existence of a fully covariant parent lift?

The answer is **yes at the reduced Hamiltonian level**, under standard local regularity assumptions. This does not yet solve the refoliation/covariant-lift problem, but it is a genuine construction rather than another repair term.

---

## 1. Reduced gravitational phase space

Work locally in a regular gauge-fixed/reduced chart of GR around a common background. Denote the physical gravitational configuration manifold by `Q_red` and its cotangent phase space by

\[
\mathcal P_{red}=T^*\mathcal Q_{red},
\]

with local coordinates

\[
z=(Q^A,P_A).
\]

For GR, `A` labels the two physical gravitational polarizations per spatial point after solving/fixing the first-class constraints.

A local reduced chart is enough for the construction. Globally, Gribov/slice/zero-mode issues remain.

**Status:** `KNOWN_THEOREM` in the regular local constrained-system setting; its global validity for full GR is not assumed.

---

## 2. Local geodesic reflection on reduced configuration space

Choose:

- a base point `Q0` representing the common background;
- a smooth affine connection `nabla` on `Q_red`;
- a normal neighborhood where `exp_Q0` is invertible.

Define

\[
\boxed{
r_{Q_0}(Q)
:=\exp_{Q_0}\!\left[-\exp_{Q_0}^{-1}(Q)\right].
}
\]

Then locally

\[
\boxed{r_{Q_0}^2=I,}
\]

\[
\boxed{r_{Q_0}(Q_0)=Q_0,}
\]

and

\[
\boxed{Dr_{Q_0}|_{Q_0}=-I.}
\]

**Status:** `PROVED_HERE`.

This is a local geodesic reflection. It need not be an isometry of the reduced-space metric; only the local involution property is used.

---

## 3. Anti-cotangent lift: exact `(Q,P)->(-Q,+P)` tangent

Let `T^*r` be the ordinary cotangent lift,

\[
T^*r(Q,P)
=\left(r(Q),(Dr_Q^{-1})^*P\right),
\]

which is symplectic. Let `J(Q,P)=(Q,-P)` be fiber momentum reversal, which is anti-symplectic.

Define

\[
\boxed{
\mathcal R:=J\circ T^*r.
}
\]

Explicitly,

\[
\boxed{
\mathcal R(Q,P)
=\left(r(Q),-(Dr_Q^{-1})^*P\right).
}
\]

Because `J` commutes with cotangent lifts and `r^2=I`,

\[
\boxed{\mathcal R^2=I.}
\]

For the canonical symplectic form `Omega_red`,

\[
\boxed{\mathcal R^*\Omega_{red}=-\Omega_{red}.}
\]

At the background point `(Q0,0)`, since `Dr=-I`,

\[
\boxed{
D\mathcal R_{(Q_0,0)}(\delta Q,\delta P)
=(-\delta Q,+\delta P).
}
\]

**Status:** `PROVED_HERE`.

This is exactly the reduced fold already suggested by the JSG/deck analysis:

\[
Q_-=-Q_+,
\qquad
P_-=+P_+
\]

at linear order, but now realized as the tangent of an explicit local involution.

Important: `R` is a **readout involution**, not a stationary symmetry of the gravitational Hamiltonian. It is therefore not subject to the earlier hard five-graviton reversing-symmetry no-go.

---

## 4. Two metric readouts from one state

Let

\[
\mathscr E:\mathcal P_{red}\to \mathrm{Met}
\]

be a metric/Cauchy reconstruction map in the chosen reduced gauge. It may be spatially nonlocal, as York/TT reconstruction generically is.

Define

\[
\boxed{
\widehat g_+[z]=\mathscr E[z],
\qquad
\widehat g_-[z]=\mathscr E[\mathcal R z].
}
\]

There is still only one gravitational state `z`.

At the common background,

\[
D\widehat g_-
=D\mathscr E\circ D\mathcal R.
\]

Hence on the reduced configuration-like tangent,

\[
\boxed{D_Q\widehat g_-=-D_Q\widehat g_+,}
\]

while on the conjugate-momentum tangent at the time-symmetric base point,

\[
\boxed{D_P\widehat g_-=+D_P\widehat g_+.}
\]

**Status:** `PROVED_HERE`.

This is more precise than an all-directions `Dg_-=-Dg_+`, which was already refuted on gauge and momentum directions.

---

## 5. Gauge lift

On a regular local gauge slice, reconstruct full gauge-related fields by

\[
g_\sigma=F_X^*\widehat g_\sigma.
\]

The same gauge/frame variable `X` is used for the diagonal parent Diff action. Therefore pure gauge tangents are even in the two readouts, while the physical reduced configuration tangent is odd.

**Status:** `PROVED_HERE` locally, conditional on the regular slice/reconstruction.

This realizes the previously derived operator-valued grading without adding a new field.

---

## 6. Explicit reduced Born-Janus Hamiltonian

Add two independent matter phase spaces `(psi_+,pi_+)` and `(psi_-,pi_-)`. Define

\[
\boxed{
H_{BJ}^{red}
=H_G^{red}[z]
+H_m^+[\widehat g_+[z],\psi_+,\pi_+]
+H_m^-[\widehat g_-[z],\psi_-,\pi_-].
}
\]

The symplectic form is simply

\[
\boxed{
\Omega_{tot}
=\Omega_{red}
+\Omega_{m,+}
+\Omega_{m,-}.
}
\]

This is an ordinary Hamiltonian system on

\[
\boxed{
\mathcal P_{red}\times\mathcal P_{m,+}\times\mathcal P_{m,-}.
}
\]

No second gravitational canonical pair exists anywhere in the definition.

**Status:** `PROVED_HERE` as a reduced Hamiltonian construction.

This is **not yet** claimed to be the reduction of a full Diff-covariant Born-Janus parent. That lift remains the main unsolved theorem.

---

## 7. Chain-rule source sign

Vary the reduced gravitational coordinates. The matter force on `z` is

\[
\delta_z H_m
=(D\widehat g_+)^\dagger T_+
+(D\widehat g_-)^\dagger T_-.
\]

At the background, on a physical configuration perturbation `delta Q`,

\[
D_Q\widehat g_-=-D_Q\widehat g_+.
\]

Therefore

\[
\boxed{
\delta_Q H_m
\propto
(D_Q\widehat g_+)^\dagger(T_+-T_-).
}
\]

**Status:** `PROVED_HERE`.

Thus the Janus source difference is obtained with two standard-sign matter Hamiltonians and no negative-kinetic spin-2.

---

## 8. Matter geodesics/readout dynamics

Each matter sector appears only in its own standard Hamiltonian,

\[
H_m^+[\widehat g_+],
\qquad
H_m^-[\widehat g_-].
\]

Therefore its Hamilton equations are the usual minimally coupled matter equations in its own readout metric, subject to the usual assumptions of the chosen matter model.

**Status:** `PROVED_HERE` for minimally coupled classical matter in the reduced model.

There is no direct `psi_+ psi_-` interaction term. Cross-interaction occurs only because both Hamiltonians depend on the same `z`.

---

## 9. Quadratic stability around the common vacuum

Around a vacuum background with vanishing matter fields,

\[
T_\pm=O(\psi_\pm^2).
\]

The gravitational-matter interaction `h T` is cubic in perturbations. Hence the quadratic Hamiltonian is

\[
\boxed{
H_2
=H_{G,2}^{red}
+H_{m,+,2}
+H_{m,-,2}.
}
\]

If the standard reduced GR radiative Hamiltonian and the two standard matter Hamiltonians are positive at quadratic order, then the Born-Janus reduced model has no linear ghost or negative matter kinetic mode.

**Status:** `PROVED_HERE` under the standard positivity assumptions around Minkowski/common vacuum.

This is only a quadratic statement. Nonlinear boundedness remains open.

---

## 10. Newtonian Hamiltonian benchmark

In the weak static limit define the effective gravitational charge density

\[
\boxed{\rho_g=\rho_+-\rho_-.}
\]

The Poisson field obeys

\[
\Delta\Phi=4\pi G\rho_g.
\]

For point particles with positive inertial masses but gravitational charges

\[
q_a=+m_a\quad(+\text{ sector}),
\qquad
q_a=-m_a\quad(-\text{ sector}),
\]

the pair potential is

\[
\boxed{
U_{ab}=-\frac{Gq_aq_b}{r_{ab}}.
}
\]

Therefore:

- `++` is attractive;
- `--` is attractive;
- `+-` is repulsive.

Both particle kinetic energies remain positive. The unlike pair has an ordinary Hamiltonian central repulsion, not the Bondi positive/negative-inertial-mass runaway.

**Status:** `PROVED_HERE` for this Newtonian reduction.

The Hamiltonian is not globally bounded below for point particles because like-sector gravitational collapse remains, exactly as in ordinary Newtonian gravity.

---

## 11. Nonlinear common terms arise automatically

Write local reduced normal coordinates around `Q0` as `X`. In those coordinates the geodesic reflection is exactly

\[
X\mapsto-X.
\]

But the embedding/reconstruction `E` into metric variables is nonlinear:

\[
\mathscr E(X,P)
=\bar g
+L_QX+L_PP
+\frac12B_{QQ}[X,X]
+B_{QP}[X,P]
+\frac12B_{PP}[P,P]
+\cdots.
\]

Under `(X,P)->(-X,+P)`, even terms survive in the common readout and odd terms enter the relative readout. Thus the common 2PM is generated by the Hessian/curvature of the reconstruction without adding a new homogeneous spin-2 pair.

**Status:** `PROVED_HERE` kinematically. Its numerical/dynamical value must still satisfy the ADM/Einstein reconstruction conditions already studied.

This recovers the earlier field-space-reflection result in a concrete reduced-phase-space form.

---

## 12. Why the hard five-graviton no-go does not kill this construction

The construction does **not** impose

\[
H_G^{red}(\mathcal Rz)=H_G^{red}(z)
\]

or require `R` to conjugate the parent flow into itself.

Instead, the minus metric at time `t` is simply

\[
\widehat g_-(t)=\mathscr E[\mathcal R z(t)],
\]

where `z(t)` follows the single Born-Janus reduced Hamiltonian flow.

Therefore

\[
\frac{d}{dt}\widehat g_-
=D\mathscr E_{\mathcal R z}\,D\mathcal R_z\,X_{H_{BJ}}(z),
\]

not `X_H(\mathcal R z)`.

**Status:** `PROVED_HERE`.

So the previous no-go against a stationary reversing symmetry remains valid but is irrelevant to this readout-only involution.

---

## 13. What has actually been achieved

This reduced model simultaneously has:

1. one gravitational phase space;
2. two independent matter sectors;
3. two physical metric readouts;
4. the linear Janus source difference on the reduced physical configuration tangent;
5. the fold `(Q,P)->(-Q,+P)` as the tangent of an explicit involution;
6. no second graviton;
7. positive quadratic matter/gravity kinetic blocks around the common vacuum;
8. Newtonian like-like attraction and unlike repulsion;
9. generic nonlinear common terms from the reconstruction Hessian;
10. the nonlocality required by the earlier locality no-go, naturally located in the reduced reconstruction.

**Status:** `PROVED_HERE` for the reduced Hamiltonian construction subject to the local-chart and reconstruction assumptions stated above.

This is the first point in the project where it is reasonable to say that a **classical reduced Born-Janus completion candidate exists**.

It must not be called a fully generally covariant completion yet.

---

## 14. What remains genuinely hard

The remaining decisive questions are no longer “can we write any coherent model?” They are:

### A. Covariant lift / refoliation

Does this reduced Hamiltonian arise from one parent scalar constraint with the correct full HDA? This is the central unresolved issue.

### B. Selection principle

The connection `nabla` and reconstruction `E` are not unique. A minimal candidate is CMC/York reduction plus a connection induced by the reduced DeWitt/York geometry, but this is not yet uniquely derived from Janus/Born/soldering.

### C. Boundary/JSG

The reflection must be completed on zero modes and charges so that asymptotically

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
\]

### D. Nonlinear stability

Quadratic stability passes; global/nonlinear energy bounds remain open.

### E. QFT

Still paused until A--D are resolved sufficiently.

---

## 15. Strategic decision

Do **not** continue by testing arbitrary local `K` tensors one after another.

The next work should use this reduced construction as a fixed target and ask only two high-value questions:

1. can CMC/York reconstruction provide an explicit `E` and connection realizing the required reflection and the already-derived `B_2` blocks?;
2. can that reduced Hamiltonian be lifted to a single first-class parent scalar constraint, or can one exhibit a compact-support refoliation obstruction?

If the answer to (2) is no, we obtain the desired sharp no-go: **Born-Janus exists as a reduced Hamiltonian theory but not as a generally covariant one under the chosen hypotheses.**

If the answer is yes, we have a genuine classical completion candidate with two local gravitational DOF.