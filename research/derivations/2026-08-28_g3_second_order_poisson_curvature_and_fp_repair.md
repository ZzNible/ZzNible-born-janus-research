# G3 second-order Poisson curvature, 3PM readout tradeoff, and local FP repair

Date: 2026-08-28

## 1. Purpose

The current Route-A frontier is the first hard compact-support scalar-scalar order beyond the already-cancelled leading `G_{3,pp}` cross-Hessian term.

Two items on the immediate falsifier list are tightly related:

1. the `O(G_3^2)` mutual readout bracket;
2. the `q`-dependence of `G_3`, i.e. the `G_{3,pq}` terms.

This note isolates those terms on the reduced hard TT phase space and shows that they assemble into a single antisymmetric **Poisson curvature**

\[
\omega^{AB}:=\{K^A,K^B\},
\qquad
K^A:=\frac{\delta G_3}{\delta p_A}.
\]

The result has three parts.

1. A self-canonical BCH completion of the two metric readouts forces an unavoidable mutual `2 omega` term at the next order.
2. More generally, a 3PM relative correction can move this curvature between self-sector and cross-sector metric brackets but cannot remove it from both simultaneously unless `omega=0`.
3. On the regular nonzero-mode York clock patch, the isolated cross-sector `2 omega` scalar residue is cancelled by the next clock/FP counterterm, with no new canonical pair.

This is therefore a **local hard-sector PASS for the pure `G_3^2/G_{3,pq}` cross-curvature channel**, not a proof of the full Route-A scalar algebra. Spatial descriptor terms, York scalar/longitudinal terms, nonlinear matter/lapse structure, and the Route-B Legendre square remain separate.

## 2. Conventions and order counting

Use condensed DeWitt indices `A,B,...` for TT tensor labels and spatial points/momenta. On the reduced hard gravitational phase space,

\[
\{q^A,p_B\}=\delta^A{}_B.
\]

Define

\[
\operatorname{ad}_{G_3}F:=\{F,G_3\}.
\]

Let

\[
K^A:=\operatorname{ad}_{G_3}q^A
=\frac{\delta G_3}{\delta p_A}.
\]

The perturbative orders are

\[
q,p=O(\epsilon),
\qquad
G_3=O(\epsilon^3),
\qquad
K=O(\epsilon^2),
\]

\[
G_{3,pp}=O(\epsilon),
\qquad
\omega=\{K,K\}=O(\epsilon^2).
\]

A book-keeping parameter `lambda` will count insertions of the `G_3` dressing independently of the physical field order.

Status: `PROVED_HERE` / project conventions.

## 3. Minimal self-canonical BCH completion

A natural way to continue the known 2PM common graph while keeping each sheet metric coordinate inside a canonical polarization is

\[
\boxed{
Q_+^A(\lambda)
=e^{+\lambda\operatorname{ad}_{G_3}}q^A,
\qquad
Q_-^A(\lambda)
=-e^{-\lambda\operatorname{ad}_{G_3}}q^A.
}
\]

This is a **readout construction**, not a claim that either map is a stationary symmetry of the Einstein Hamiltonian. Hence it does not evade or contradict the previously proved hard five-graviton no-go against an exact stationary reversing symmetry.

Define

\[
J^A:=\operatorname{ad}_{G_3}K^A
=\{K^A,G_3\}.
\]

Then

\[
\boxed{
Q_+^A
=q^A+\lambda K^A
+\frac{\lambda^2}{2}J^A
+O(\lambda^3),
}
\]

\[
\boxed{
Q_-^A
=-q^A+\lambda K^A
-\frac{\lambda^2}{2}J^A
+O(\lambda^3).
}
\]

Thus the same construction gives

- odd 1PM;
- common/even 2PM `K`;
- relative/odd 3PM `J/2`;

with no new free datum.

Status: `PROVED_HERE` as the BCH expansion; using it as the physical nonlinear readout remains `CONJECTURE`.

## 4. Exact self-commutativity of the BCH sheet coordinates

Because `exp(lambda ad_G3)` is a canonical transformation,

\[
\{e^{\lambda ad_G}F,e^{\lambda ad_G}H\}
=e^{\lambda ad_G}\{F,H\}.
\]

Therefore

\[
\boxed{
\{Q_+^A,Q_+^B\}=0
}
\]

exactly.

Likewise

\[
\boxed{
\{Q_-^A,Q_-^B\}=0
}
\]

because the overall minus sign cancels in the self bracket and `exp(-lambda ad_G3)` is also canonical.

Status: `PROVED_HERE`.

This property is useful for Route A because it prevents the momentum-dependent metric readout from generating a new `q-q` self-sector Poisson curvature merely from the `G_3` dressing.

It does **not** imply that the full matter scalar constraint already has the standard HDA; lapse/shift and descriptor terms are still required.

## 5. Mutual bracket through the first new order

The leading mutual bracket is the already-tested cross Hessian:

\[
\{Q_+^A,Q_-^B\}
=2\lambda G_{3,pp}^{AB}+O(\lambda^2).
\]

Status: prior `PROVED_HERE`.

At the next order define

\[
\boxed{
\omega^{AB}:=\{K^A,K^B\}.
}
\]

Since `K^A=G_{3,p_A}`,

\[
\boxed{
\omega^{AB}
=G_{3,p_Aq^C}G_{3,p_Bp_C}
-G_{3,p_Ap_C}G_{3,p_Bq^C},
}
\]

with integration over repeated DeWitt indices understood.

Status: `PROVED_HERE`.

Thus the `G_{3,pq}` and `G_{3,pp}` dependence is not two unrelated effects: in the pure iterated `G_3` mutual bracket it appears in the single antisymmetric tensor `omega`.

Now differentiate

\[
J^A=\{K^A,G_3\}
\]

with respect to `p_B`:

\[
\frac{\delta J^A}{\delta p_B}
=\left\{\frac{\delta K^A}{\delta p_B},G_3\right\}
+\{K^A,K^B\}.
\]

Because

\[
\frac{\delta K^A}{\delta p_B}
=G_{3,p_Ap_B}
=\frac{\delta K^B}{\delta p_A},
\]

subtracting the equation with `A<->B` gives

\[
\boxed{
\frac{\delta J^A}{\delta p_B}
-\frac{\delta J^B}{\delta p_A}
=2\omega^{AB}.
}
\]

Status: `PROVED_HERE`.

Substituting the BCH expansion then yields

\[
\boxed{
\{Q_+^A,Q_-^B\}
=2\lambda G_{3,pp}^{AB}
+2\lambda^2\omega^{AB}
+O(\lambda^3).
}
\]

Status: `PROVED_HERE`.

The first correction beyond the known cross Hessian is therefore a genuine Poisson curvature of the common 2PM vector field `K`.

## 6. General 3PM relative correction: curvature can be moved, not deleted

Do not assume BCH for the moment. Write the most general parity-compatible next readout on the reduced hard block as

\[
Q_+^A
=q^A+\lambda K^A+\lambda^2L^A+O(\lambda^3),
\]

\[
Q_-^A
=-q^A+\lambda K^A-\lambda^2L^A+O(\lambda^3).
\]

Define the momentum-space curl

\[
\boxed{
c^{AB}[L]
:=\frac{\delta L^A}{\delta p_B}
-\frac{\delta L^B}{\delta p_A}.
}
\]

A direct Poisson-bracket expansion gives

\[
\boxed{
\{Q_+^A,Q_+^B\}
=\lambda^2(\omega^{AB}-c^{AB})
+O(\lambda^3),
}
\]

\[
\boxed{
\{Q_-^A,Q_-^B\}
=\lambda^2(\omega^{AB}-c^{AB})
+O(\lambda^3),
}
\]

and

\[
\boxed{
\{Q_+^A,Q_-^B\}
=2\lambda G_{3,pp}^{AB}
+\lambda^2(\omega^{AB}+c^{AB})
+O(\lambda^3).
}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\big(\text{self curvature}\big)
+\big(\text{new mutual curvature}\big)
=2\omega
}
\]

at this order, independently of `L`.

Status: `PROVED_HERE`.

Consequences:

1. choosing

   \[
   L=+\frac12J
   \]

   gives `c=+omega`, hence zero self curvature and mutual curvature `2 omega`; this is exactly the BCH choice;

2. choosing

   \[
   L=-\frac12J
   \]

   gives `c=-omega`, hence zero new mutual curvature but self curvature `2 omega`;

3. no parity-compatible `L` can make both self and mutual `O(lambda^2)` curvatures vanish unless

   \[
   \boxed{\omega=0.}
   \]

Status: `PROVED_HERE`.

This is a **curvature redistribution theorem**, not a no-go for the full Born-Janus constraint. FP/descriptor terms may still cancel the physical scalar residue.

It does show that the next-order problem cannot be solved merely by choosing an attractive 3PM metric coefficient and ignoring the constraint completion.

## 7. `omega=0` is not an algebraic identity for `K=G_p`

The gradient property `K=G_p` does not imply mutual involution of the components `K^A`.

For the two-pair cubic toy generator

\[
G
=a q_1p_1p_2
+\frac b2 q_2p_1^2,
\]

one finds

\[
K^1=a q_1p_2+bq_2p_1,
\qquad
K^2=a q_1p_1,
\]

and

\[
\boxed{
\omega^{12}
=a^2q_1p_2-abq_2p_1,
}
\]

which is generically nonzero.

Status: `PROVED_HERE`.

Therefore `omega=0` would be a special property of the actual Einstein `G_3`, not a consequence of the existence of a generating functional.

Whether the explicit Einstein hard-TT `G_3` has a nonzero `omega` on a concrete finite mode set remains `OPEN` and is now a sharply defined test.

## 8. Cross-sector scalar residue for arbitrary orientation character

Use the convention-neutral matter normal generator

\[
\boxed{
C_m[N]
=H_+[N;Q_+]
+\chi H_-[N;Q_-],
\qquad
\chi^2=1.
}
\]

The proper-future convention selected in the preceding pass is `chi=-1`.

Define

\[
\Pi_{\sigma A}
:=\frac{\delta H_\sigma}{\delta Q_\sigma^A}.
\]

Because the two matter phase spaces are independent, the gravitational cross bracket is obtained by the chain rule from the mutual metric bracket.

For the self-canonical BCH choice, define

\[
X_\omega[N,M]
:=\iint
[N(x)M(y)-M(x)N(y)]
\Pi_{+A}(x)
\omega^{AB}(x,y)
\Pi_{-B}(y).
\]

Then the pure `omega` part of the antisymmetrized scalar bracket is

\[
\boxed{
\mathcal R_\omega^{(\chi)}[N,M]
=2\chi\,X_\omega[N,M].
}
\]

Status: `PROVED_HERE` in the isolated TT metric-response channel.

Its physical order is

\[
\boxed{
\mathcal R_\omega
=O(\epsilon^2\mu_+\mu_-).
}
\]

This is exactly one gravitational order above the already-cancelled `G_{3,pp}` residue.

## 9. Next York-clock/FP counterterm

On the regular nonzero-mode York clock patch use the normalization already established in the project,

\[
\boxed{
\{C_G[N],T(x)\}=-N(x)
}
\]

in the current Poisson-sign convention.

At linear normal-gauge order the hard TT variables are gauge invariant, so the linear gravitational scalar does not act on `omega` in the isolated TT channel. The matter variables are also untouched by `C_G` itself. Therefore, at `O(epsilon^2 mu_+ mu_-)`, the only needed action of the linear gravitational scalar on the following term is its action on `T`.

Define

\[
\boxed{
\Delta C_\omega^{(\chi)}[M]
:=\chi\iint
[T(x)M(y)-M(x)T(y)]
\Pi_{+A}(x)
\omega^{AB}(x,y)
\Pi_{-B}(y).
}
\]

This term is

\[
O(\epsilon^3\mu_+\mu_-)
\]

as a scalar functional because `T=O(epsilon)` and `omega=O(epsilon^2)`.

Its antisymmetrized bracket with the linear gravitational scalar lowers the gravitational order by one:

\[
\boxed{
\{C_G[N],\Delta C_\omega^{(\chi)}[M]\}
-(N\leftrightarrow M)
=-2\chi X_\omega[N,M].
}
\]

Status: `PROVED_HERE` on the stated regular hard TT/York patch.

Hence

\[
\boxed{
\mathcal R_\omega^{(\chi)}
+\mathcal R_{\omega,FP}^{(\chi)}
=0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the isolated `G_3^2/G_{3,pq}` cross-curvature channel at `O(epsilon^2 mu_+ mu_-)`.

The cancellation is again independent of whether `chi=+1` or `chi=-1` if the same convention is used consistently.

## 10. Why this is not circular at the displayed deformation order

The counterterm above uses only:

1. the already-known linear/leading GR normal generator;
2. the normalized York clock on the regular patch;
3. the previously established `G_3` common graph;
4. the algebraically derived curvature `omega`.

It does **not** assume the existence of the final nonlinear Born-Janus scalar constraint.

Thus it is a legitimate next-order deformation check, in the same restricted sense as the previous leading cross-Hessian FP PASS.

Status: `PROVED_HERE` as a scope statement.

An all-order invocation of complete-observable machinery built from the desired unknown `C_BJ` would still be circular. That previous warning remains in force.

## 11. What has actually been removed from the Route-A falsifier list

The following two bullets are now partially combined and controlled:

- `O(G_3^2)` mutual readout bracket;
- the `G_{3,pq}` dependence entering that pure iterated-readout bracket.

They reduce to the curvature `omega`, and the isolated cross-sector scalar residue has a local York-clock/FP repair with no new canonical pair.

Status: `PROVED_HERE`.

What is **not** yet included:

1. spatial FP/descriptor terms, which first enter at this same gravitational order;
2. York scalar/longitudinal reconstruction at the same order;
3. nonlinear lapse/shift dependence of the full matter Hamiltonians;
4. possible source dependence of the normal-frame pull-over beyond the isolated TT calculation;
5. the Route-B quadratic Legendre square;
6. soft/zero modes and boundary charges;
7. a direct Einstein-mode test of whether `omega` is nonzero.

No full scalar-algebra PASS is claimed.

## 12. Architectural consequence

The pure hard `G_3` readout does **not** generate a new spin-2 pair at this order.

The BCH 3PM term

\[
\frac12\{K,G_3\}
\]

and the FP correction

\[
\Delta C_\omega
\]

are functionals of the same parent canonical state and matter sources; neither carries a new homogeneous TT datum.

Status: `PROVED_HERE`.

However, the FP term is explicitly source dependent off the York section. Therefore it should **not** yet be advertised as coming from the simple covariant seed

\[
S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-]
\]

until its origin is derived from one projectable Diff-equivariant readout/descriptor construction. On the York section it vanishes because `T=0`, so it does not alter the reduced physical readout there.

Status: `PROVED_HERE` as a warning about what has and has not been constructed.

This is now one of the most important remaining Route-A questions: **is the required source-dependent off-section FP completion forced by the geometric normal-frame pull-over of a matter-independent covariant readout, or is it an extra nonvariational repair?**

Existence of the former is `CONJECTURE`.

## 13. Immediate next falsifiers

The next pass should not recompute the leading `G_{3,pp}` term. It should target the remaining pieces at

\[
O(\epsilon^2\mu_+\mu_-).
\]

Priority order:

1. add the spatial clock/pull-over block and prove whether it is purely Diff/Gauss after metric+matter co-dressing;
2. add the York scalar/longitudinal reconstruction and look for a compact-support horizontal residue;
3. derive the source-dependent normal-frame reaction in Route A and compare it directly with `Delta C_omega` and the earlier leading FP term;
4. in parallel, evaluate `omega={K,K}` for one explicit finite Einstein TT mode set;
5. only if a physical residue survives, rerun the same channel in Route B including

   \[
   H_{Leg}^{(2)}
   =\frac12\langle\mathcal A_H,H_{G,pp}^{-1}\mathcal A_H\rangle.
   \]

A compact-support term surviving all five checks would be the first genuinely strong scalar-constraint no-go for the current time-local one-phase-space architecture.