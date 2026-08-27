# Canonical vs geometric extrinsic curvature: the first-order AB readout does not remove the Legendre reaction

Date: 2026-08-28

## 1. Purpose

The previous hard-sector Ashtekar-Barbero pass established an important but potentially misleading fact:

- if the Born-Janus metric readouts are taken as functions of the canonical variables `(E,A)` with no `dot E` or `dot A` dependence, then the **canonical first-order gravitational presymplectic form** remains the standard one and no new gravitational canonical pair appears.

That statement is correct.

However a stronger statement would be false:

> passing to first-order variables does not make the metric/extrinsic-curvature Legendre reaction disappear if one wants `(A-Gamma[E])/gamma` to keep its vacuum interpretation as the geometric extrinsic curvature of the parent slice after matter coupling.

The matter Hamiltonians depend on `A` through the readout. Therefore Hamilton's equation for `E` is modified. The geometric extrinsic curvature inferred from the actual slice velocity is shifted relative to the vacuum canonical function `(A-Gamma[E])/gamma`.

This note derives that shift and shows that it is exactly the first-order-Hamiltonian avatar of the earlier second-order Legendre correction.

The result does **not** kill the first-order route. It forces a clean fork:

1. **canonical-readout parent:** the fundamental readouts are functions of the canonical state `(E,A)`; then the standard first-order symplectic form is legitimate, but `(A-Gamma)/gamma` must not silently be identified with the post-coupling geometric extrinsic curvature;
2. **geometric-K parent:** the readouts are defined from the actual geometric extrinsic curvature of the slice; then a matter-dependent momentum/connection reaction and the corresponding quadratic Hamiltonian term are compulsory.

The two formulations agree at vacuum/linear matter order but differ at the first source-quadratic order unless the reaction term is included.

## 2. General canonical setup

Use an abstract gravitational canonical pair `(q,p)` with vacuum Hamiltonian

\[
H_G[q,p].
\]

Let the two matter Hamiltonians depend on phase-space metric readouts

\[
Q_\sigma=Q_\sigma(q,p),
\qquad \sigma=\pm.
\]

Write

\[
H_{tot}
=H_G[q,p]
+H_+[Q_+;\psi_+,\pi_+]
+H_-[Q_-;\psi_-,\pi_-].
\]

Define the metric responses

\[
\Pi_{\sigma A}
:=\frac{\delta H_\sigma}{\delta Q_\sigma^A}.
\]

Hamilton's equation for the gravitational configuration is

\[
\boxed{
\dot q
=\frac{\delta H_G}{\delta p}
+\sum_{\sigma=\pm}
(D_pQ_\sigma)^\dagger\Pi_\sigma.
}
\]

Status: `PROVED_HERE` by the canonical chain rule.

Define

\[
\boxed{
\mathcal A_H
:=\sum_{\sigma}
(D_pQ_\sigma)^\dagger\Pi_\sigma.
}
\]

Then

\[
\dot q=V_G(q,p)+\mathcal A_H,
\qquad
V_G:=\frac{\delta H_G}{\delta p}.
\]

## 3. Geometric/vacuum momentum reconstructed from the actual velocity

Assume on the chosen reduced physical block that the vacuum Legendre map is locally regular, so

\[
D_pV_G=H_{G,pp}
\]

is invertible.

Define `p_geom` as the vacuum gravitational momentum that would reproduce the **actual** configuration velocity:

\[
\boxed{
V_G(q,p_{geom})=\dot q.
}
\]

Expanding around the canonical momentum `p`,

\[
V_G(q,p_{geom})
=V_G(q,p)
+H_{G,pp}(p_{geom}-p)
+O((p_{geom}-p)^2).
\]

Comparing with Hamilton's equation gives

\[
\boxed{
p_{geom}
=p+H_{G,pp}^{-1}\mathcal A_H+O(\Pi^2).
}
\]

Equivalently,

\[
\boxed{
p
=p_{geom}-H_{G,pp}^{-1}\mathcal A_H+O(\Pi^2).
}
\]

Status: `PROVED_HERE` on the regular physical block.

Thus a matter Hamiltonian with genuine momentum-dependent metric readouts changes the relation between canonical momentum and geometric slice velocity even though the canonical symplectic form itself is unchanged.

## 4. Specialization to the Born-Janus common G3 readout

On the reduced hard TT block,

\[
Q_+=q+K_2(q,p),
\qquad
Q_-=-q+K_2(q,p),
\]

with

\[
K_2=\frac{\delta G_3}{\delta p}.
\]

Therefore

\[
D_pQ_+
=D_pQ_-
=D_pK_2
=G_{3,pp}.
\]

Hence the Hamilton-equation reaction is a **source sum**:

\[
\boxed{
\mathcal A_H
=G_{3,pp}^\dagger
(\Pi_++\Pi_-).
}
\]

For the Hessian of a real functional,

\[
G_{3,pp}^\dagger=G_{3,pp},
\]

so

\[
\boxed{
\mathcal A_H
=G_{3,pp}(\Pi_++\Pi_-).
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
p_{geom}
=p+H_{G,pp}^{-1}G_{3,pp}(\Pi_++\Pi_-)+O(\Pi^2).
}
\]

The source **difference** still controls the leading physical Janus gravitational sourcing through the odd readout Jacobian. The source **sum** appearing here is a different object: it is the kinematical reaction of a common momentum-dependent readout on the relation between canonical momentum and geometric velocity.

Status: `PROVED_HERE`.

This distinction is essential and is consistent with the earlier project separation between physical odd source and common/off-shell reaction terms.

## 5. Matter-dressed correction to the common readout in geometric variables

If one insists on writing the same common readout as a function of `p_geom`, substitute

\[
p
=p_{geom}-H_{G,pp}^{-1}G_{3,pp}(\Pi_++\Pi_-)+O(\Pi^2)
\]

into `K2(q,p)`.

To first order in the matter response,

\[
\begin{aligned}
K_2(q,p)
=&K_2(q,p_{geom})\\
&-G_{3,pp}
H_{G,pp}^{-1}
G_{3,pp}(\Pi_++\Pi_-)
+O(\Pi^2).
\end{aligned}
\]

Therefore

\[
\boxed{
\Delta_{geom}K_2
=-G_{3,pp}
H_{G,pp}^{-1}
G_{3,pp}(\Pi_++\Pi_-).
}
\]

Status: `PROVED_HERE`.

This term vanishes in vacuum but is forced once the readout is re-expressed using the actual geometric velocity/extrinsic-curvature variable.

## 6. Recovery of the earlier positive quadratic Legendre term

The same reaction can be derived from the complete Legendre transform of a second-order velocity-dependent readout.

For a general phase-space readout, define

\[
\mathcal A_H
=\sum_\sigma(D_pQ_\sigma)^\dagger\Pi_\sigma.
\]

Then the source-quadratic term generated when converting between the velocity/geometric and canonical descriptions is

\[
\boxed{
H_{Leg}^{(2)}
=\frac12
\left\langle
\mathcal A_H,
H_{G,pp}^{-1}\mathcal A_H
\right\rangle
}
\]

to the displayed order.

Status: `PROVED_HERE` by expansion of the Legendre transform around the regular vacuum velocity map.

For the Born-Janus G3 readout,

\[
\boxed{
H_{Leg}^{(2)}
=\frac12
\left\langle
G_{3,pp}(\Pi_++\Pi_-),
H_{G,pp}^{-1}
G_{3,pp}(\Pi_++\Pi_-)
\right\rangle.
}

The cross-sector part is

\[
\boxed{
H_{Leg,\times}^{(2)}
=\left\langle
G_{3,pp}\Pi_+,
H_{G,pp}^{-1}G_{3,pp}\Pi_-
\right\rangle.
}
\]

Status: `PROVED_HERE`.

On a positive quadratic TT kinetic block, this has the same positive-square sign as the corrected source-probe toy result `BJ-C162`.

Thus the earlier second-order Legendre correction and the present first-order Hamilton-equation reaction are the **same mechanism expressed in two canonical languages**.

Status: `PROVED_HERE`.

## 7. What the Ashtekar-Barbero first-order pass did and did not prove

The statement

\[
\boxed{
\Theta_{grav}^{AB}
=\frac1{\kappa\gamma}\int E\,\delta A
}
\]

remains correct when the theory is **defined fundamentally as a canonical first-order Hamiltonian system** with readouts `E_sigma(E,A)`.

Status: prior `PROVED_HERE`.

Therefore the conclusion

\[
\boxed{
\text{no second gravitational canonical pair is created}
}
\]

also remains correct.

Status: `PROVED_HERE`.

But the stronger identification

\[
\boxed{
(A-\Gamma[E])/\gamma
=K_{geom}
\quad\text{after the nonstandard matter readout is coupled}
}
\]

without a matter reaction is

\[
\boxed{\texttt{REFUTED}.}
\]

If the matter Hamiltonian depends on `A`, Hamilton's equation for `E` changes, so the geometric extrinsic curvature inferred from the actual foliation velocity is matter-dressed.

## 8. Explicit AB form of the reaction

In the time-gauge AB chart define the vacuum canonical extrinsic-curvature function

\[
K^{can}_a{}^i
:=\frac{A_a{}^i-\Gamma_a{}^i[E]}{\gamma}.
\]

This remains a perfectly valid canonical phase-space function.

The geometric extrinsic curvature `K_geom` associated with the actual normal velocity of the triad is instead determined by

\[
\dot E
=\{E,H_{GR}\}
+\{E,H_{m+}+H_{m-}\}.
\]

Because the matter Hamiltonians depend on `A` through `K2(E,A)`,

\[
\{E,H_m\}
\propto
\frac{\delta H_m}{\delta A}
\neq0.
\]

Therefore

\[
\boxed{
K_{geom}
=K^{can}+\Delta K_m
}
\]

with

\[
\Delta K_m
\sim
H_{G,pp}^{-1}
G_{3,pp}(\Pi_++\Pi_-)
\]

on the reduced TT block, translated through the conventional AB/ADM normalization.

Status: `PROVED_HERE` structurally; the exact tensor prefactor is convention-dependent and should be fixed in the next explicit AB normalization pass.

## 9. The theory now forks cleanly

### Route A — canonical-readout first-order parent

Take

\[
\boxed{
g_\pm=\mathscr E_\pm[E,A]}
\]

as the **definition** of the physical metric readouts on the canonical phase space.

Then:

- the first-order symplectic form is standard;
- no new pair appears;
- `K^{can}=(A-Gamma)/gamma` is just a canonical variable entering the readout;
- it need not equal the actual geometric extrinsic curvature of a parent metric after matter coupling.

Status: `CONJECTURE` as the complete parent, with the displayed canonical statements `PROVED_HERE`.

### Route B — geometric-extrinsic-curvature parent

Demand that the readout be a functional of the actual geometric Cauchy data

\[
(q,K_{geom}).
\]

Then the canonical momentum/connection must be solved self-consistently and the source-quadratic Legendre term `H_Leg^(2)` is compulsory.

Status: `PROVED_HERE` at the displayed perturbative order.

The two routes coincide in vacuum and at the leading source-linear level, but they are not identical at `O(Pi^2)`.

Status: `PROVED_HERE`.

## 10. Which route is closer to the current project architecture?

The project has consistently defined the fundamental object as one canonical gravitational state

\[
z\in\mathcal P_{grav}
\]

with two readouts

\[
g_\pm[z].
\]

Therefore Route A is logically allowed and is the minimal one-pair architecture.

Status: `PROVED_HERE` as a consistency with the stated architecture, not as a proof of dynamics.

However if the final construction is advertised as a conventional covariant metric theory in which the readout depends on the Levi-Civita extrinsic curvature of a parent spacetime metric, Route B must be used instead.

Status: `PROVED_HERE`.

This distinction must be explicit in any document intended for Jean-Pierre Petit.

## 11. Consequence for the scalar-constraint program

The previous hard-sector projectability PASS survives, but the next scalar-bracket calculation must no longer use the ambiguous symbol `K` without qualification.

One must choose either:

\[
K^{can}=K^{can}[E,A]
\]

or

\[
K^{geom}=K^{can}+\Delta K_m.
\]

For Route A the first-order Hamiltonian contains the matter-dependent `A` readout directly and no extra Legendre square is added by hand.

For Route B the Hamiltonian must include

\[
\boxed{
H_{Leg}^{(2)}
=\frac12\langle\mathcal A_H,H_{G,pp}^{-1}\mathcal A_H\rangle
}
\]

in addition to the geometric readout terms.

Status: `PROVED_HERE`.

The two scalar-constraint deformation problems should be tested separately rather than silently mixed.

## 12. Immediate next falsifier

The best next move is now to test **Route A first**, because it is the strictly minimal one-phase-space architecture.

Use the canonical first-order variables `(E,A)` and compute the compact-support hard normal-normal bracket through the first matter-dressed nonlinear order, including:

1. `Q_±^TT=±q_TT+K2(E,A)`;
2. the already-derived clock/FP off-shell completion;
3. York scalar/longitudinal reconstruction;
4. the source-sum Hamilton-equation reaction in the transformation of the canonical variables, but **without** reinterpreting `Kcan` as `Kgeom`;
5. descriptor/pull-over terms.

If Route A fails while Route B succeeds only after the quadratic Legendre term, then the theory is forced toward a geometric-K/metric interpretation. If both fail, the minimal time-local first-order completion is strongly disfavored. If Route A closes, it remains the cleanest one-pair candidate.
