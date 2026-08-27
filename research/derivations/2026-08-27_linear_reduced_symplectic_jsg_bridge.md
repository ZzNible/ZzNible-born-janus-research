# Linear reduced symplectic bridge from PT/deck + fiber oddness to the JSG charge grading

Date: 2026-08-27

## 1. Purpose

The preceding pass isolated an operator-valued fiber grading, but left a potential tension:

- on the physical radiative Cauchy block, the folded Janus relation is

\[
q_-^{TT}=-q_+^{TT},\qquad p_-^{TT}=+p_+^{TT},
\]

which is anti-symplectic;

- the JSG asymptotic grading requires

\[
P^\mu\mapsto-P^\mu,\qquad J^{\mu\nu}\mapsto+J^{\mu\nu}.
\]

A naive anti-symplectic implementation of the PT automorphism gives the **opposite** grading on the standard moment map. This note shows that the opposite time/symplectic orientation of the minus sheet supplies exactly one additional minus sign, converting the standard anti-symplectic moment-map law into the JSG grading.

This is a genuine compatibility result at the **linear reduced phase-space level**. It is not yet a nonlinear Born-Janus completion.

## 2. Reduced radiative phase space

After quotienting pure gauge directions, write the linear helicity-2 phase space abstractly as

\[
(\mathcal P_{rad},\Omega),
\]

with real canonical coordinates `(Q,P)` standing collectively for the two helicities and wavevectors,

\[
\boxed{\Omega=\langle\delta P\wedge\delta Q\rangle.}
\]

Status: `KNOWN_THEOREM` / standard reduced Fierz-Pauli radiative phase space.

Let `U` denote the orthogonal involution induced on the reduced mode labels by the PT/deck antipodal map (spatial momentum/helicity relabeling is kept abstract because it is convention-dependent):

\[
U^2=I,
\qquad
\langle UX,UY\rangle=\langle X,Y\rangle.
\]

## 3. Deck and fiber maps separately

The Cauchy lift of the PT/deck reverses the time normal. On reduced canonical data it has the form

\[
\boxed{T_{PT}(Q,P)=(UQ,-UP).}
\]

Therefore

\[
\boxed{T_{PT}^*\Omega=-\Omega.}
\]

Status: `PROVED_HERE` directly.

Now let the **physical fiber Janus oddness** act symplectically as

\[
\boxed{S_{fib}(Q,P)=(-Q,-P).}
\]

Then

\[
S_{fib}^*\Omega=+\Omega.
\]

Status: `PROVED_HERE`.

The combined physical sheet map is

\[
\boxed{\mathcal J_1:=S_{fib}\circ T_{PT}},
\]

hence

\[
\boxed{\mathcal J_1(Q,P)=(-UQ,+UP),}
\]

and

\[
\boxed{\mathcal J_1^*\Omega=-\Omega.}
\]

Status: `PROVED_HERE`.

After folding the PT/deck labels back to the same Cauchy chart (`U -> I` at the level of the compared mode labels), this is exactly

\[
\boxed{Q_-=-Q_+,\qquad P_-=+P_+.}
\]

Thus the old oriented TT graph is the folded expression of

\[
\boxed{\text{PT/deck anti-symplectic lift} + \text{symplectic fiber oddness}.}
\]

Status: `PROVED_HERE`.

## 4. One-pair DOF count on the oriented graph

Introduce the auxiliary oriented two-sheet symplectic form

\[
\boxed{\Omega_o=\Omega_+-\Omega_-.}
\]

Restrict it to the graph

\[
z_-=\mathcal J_1 z_+.
\]

Because `J_1` is anti-symplectic,

\[
\iota^*\Omega_o
=\Omega-\mathcal J_1^*\Omega
=\Omega-(-\Omega)
=\boxed{2\Omega}.
\]

Status: `PROVED_HERE`.

Therefore the oriented graph carries exactly one nondegenerate radiative symplectic pair. No second graviton pair is created by the two-sheet readout.

## 5. Moment-map transformation under an anti-symplectic involution

Let a Lie algebra `g` act Hamiltonianly on `(P_rad,Omega)` with moment map

\[
\mu:\mathcal P\to\mathfrak g^*,
\qquad
 d\mu_\xi=\iota_{X_\xi}\Omega.
\]

Let `alpha:g->g` be an involutive Lie-algebra automorphism implemented by `J_1` on vector fields:

\[
\boxed{(\mathcal J_1)_*X_\xi=X_{\alpha\xi}.}
\]

Assume the charges vanish on the reference vacuum so no additive constants occur.

Then

\[
\begin{aligned}
 d(\mu_{\alpha\xi}\circ\mathcal J_1)
&=\mathcal J_1^*d\mu_{\alpha\xi}\\
&=\mathcal J_1^*(\iota_{X_{\alpha\xi}}\Omega)\\
&=\iota_{X_\xi}(\mathcal J_1^*\Omega)\\
&=-d\mu_\xi.
\end{aligned}
\]

Hence

\[
\boxed{\mu_{\alpha\xi}(\mathcal J_1 z)=-\mu_\xi(z).}
\]

Equivalently,

\[
\boxed{\mu\circ\mathcal J_1=-\alpha^*\mu.}
\]

Status: `PROVED_HERE`.

This theorem is the source of the apparent grading tension.

## 6. What the standard moment map would give

For the spacetime inversion/PT automorphism of the Poincare algebra,

\[
\boxed{\alpha(P_\mu)=-P_\mu,\qquad \alpha(J_{\mu\nu})=+J_{\mu\nu}.}
\]

Status: `KNOWN_THEOREM` / adjoint action of the central Lorentz inversion `-I` on the Poincare algebra.

Using the anti-symplectic moment-map law:

- translations satisfy

\[
\mu_{P_\mu}(\mathcal J_1 z)=+\mu_{P_\mu}(z),
\]

- Lorentz charges satisfy

\[
\mu_{J_{\mu\nu}}(\mathcal J_1 z)=-\mu_{J_{\mu\nu}}(z).
\]

Status: `PROVED_HERE`.

Thus a **standard** moment map evaluated on the anti-symplectic image gives

\[
P^\mu\ \text{even},\qquad J^{\mu\nu}\ \text{odd},
\]

which is the opposite of the JSG grading.

Therefore the statement

> "the JSG grading follows directly from an anti-symplectic PT sheet map using the same symplectic orientation on both sheets"

is

\[
\boxed{\texttt{REFUTED}.}
\]

## 7. Opposite sheet orientation supplies the missing minus sign

The minus sheet is antichronous. In the oriented two-sheet formalism its contribution carries the opposite symplectic orientation `-Omega_-`.

For the same geometric Hamiltonian action, reversing the symplectic form reverses the moment map:

\[
 d\mu_\xi=\iota_{X_\xi}\Omega
\quad\Longrightarrow\quad
 d(-\mu_\xi)=\iota_{X_\xi}(-\Omega).
\]

Status: `PROVED_HERE`.

Therefore define the **oriented physical minus charge readout** by

\[
\boxed{\mu_-^{or}(z):=-\mu(\mathcal J_1 z).}
\]

Using Section 5,

\[
\boxed{\mu_-^{or}=\alpha^*\mu_+.}
\]

Status: `PROVED_HERE`.

For the Poincare automorphism above this gives exactly

\[
\boxed{P_-^\mu=-P_+^\mu,}
\]

\[
\boxed{J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]

Status: `PROVED_HERE`.

This is precisely the JSG charge grading (`SOURCE_JANUS`) reconstructed from:

\[
\boxed{
\text{anti-symplectic PT/deck sheet map}
+\text{physical fiber oddness}
+\text{opposite sheet symplectic/time orientation}.
}
\]

## 8. Poincare algebra still closes with one parent group

Since `alpha` is a Lie-algebra automorphism,

\[
[\alpha\xi,\alpha\eta]=\alpha[\xi,\eta].
\]

The oriented minus charges, pulled back to the single parent phase space, are

\[
\mu^-_\xi=\mu^+_{\alpha\xi}.
\]

Therefore

\[
\begin{aligned}
\{\mu^-_\xi,\mu^-_\eta\}
&=\{\mu^+_{\alpha\xi},\mu^+_{\alpha\eta}\}\\
&=\mu^+_{[\alpha\xi,\alpha\eta]}\\
&=\mu^+_{\alpha[\xi,\eta]}\\
&=\boxed{\mu^-_{[\xi,\eta]}}.
\end{aligned}
\]

Status: `PROVED_HERE`.

The two charge readouts therefore do **not** define two independent Poincare groups. They are two related moment-map readouts of one parent algebra.

Status: `PROVED_HERE`.

Their cross brackets are likewise fixed rather than zero:

\[
\boxed{\{\mu^+_\xi,\mu^-_\eta\}=\mu^+_{[\xi,\alpha\eta]}.}
\]

Status: `PROVED_HERE`.

This is exactly the expected behavior for one parent symmetry rather than `Poincare_+ x Poincare_-`.

## 9. Folded negative energy versus own-future positive Hamiltonian

Let the free radiative Hamiltonian be

\[
\boxed{H_0=\frac12\left(\langle P,P\rangle+\langle Q,\omega^2Q\rangle\right)\ge0.}
\]

Assume `U` commutes with the free dispersion relation. Then

\[
\boxed{H_0\circ\mathcal J_1=H_0.}
\]

Status: `PROVED_HERE`.

The oriented minus charge associated with the **plus-oriented** time translation `P_0` is

\[
\boxed{P^0_-=-H_0.}
\]

But the future-directed time translation of the antichronous minus sheet is `-P_0`. Its oriented charge is

\[
\boxed{\mu^-_{-P_0}=+H_0\ge0.}
\]

Status: `PROVED_HERE` in the linear free model.

Hence:

\[
\boxed{
\text{negative folded }P^0
\neq
\text{negative own-time kinetic energy}.
}
\]

Status: `PROVED_HERE` at the quadratic reduced level.

This is an important ghost/stability distinction. It does **not** prove nonlinear boundedness or QFT vacuum stability; those remain open.

## 10. Reversing flow at the quadratic level

Because `J_1` is anti-symplectic and leaves `H_0` invariant,

\[
(\mathcal J_1)_*X_{H_0}=-X_{H_0}.
\]

Therefore

\[
\boxed{\mathcal J_1\circ\Phi_t=\Phi_{-t}\circ\mathcal J_1}
\]

for the free radiative flow.

Status: `PROVED_HERE`.

This is the legitimate linear antichrony benchmark. The attempt to extend it to an exact **stationary** nonlinear reversing symmetry was already `REFUTED` by the hard five-graviton obstruction.

The history-level Green route avoids demanding such an all-order stationary involution.

## 11. Gauge directions

The construction above is deliberately performed **after reduction by pure gauge directions**.

On the unreduced presymplectic space, gauge directions lie in the kernel of the presymplectic form. Therefore their fiber sign does not affect the reduced anti-symplectic theorem.

One may choose the raw readout lift to act with `+1` on pure gauge directions, as required by one-parent Diff equivariance, while using `-1` on the reduced physical radiative configuration tangent.

Status: `PROVED_HERE` as a quotient/lift statement.

However, the earlier local-projector no-go still forbids interpreting this split as a regular local metric-only projector on the null cone.

Status: prior `PROVED_HERE`.

Thus the grading is naturally a reduced/asymptotic/fiber object, not a local covariant projector on raw metric components.

## 12. Relation to the operator-valued `i0` grading

The correct linear structure is now a **triple**, not one universal `Gamma` acting identically on all objects:

\[
\boxed{(\mathcal J_1,\alpha,\mathrm{orientation\ sign})}.
\]

- `J_1` is the anti-symplectic Cauchy/readout lift;
- `alpha` is the Poincare/deck automorphism;
- the opposite minus-sheet orientation reverses the moment map.

The operator-valued `i0` grading derived previously acts on reduced source/readout blocks and remains useful, but it should not be conflated with a single canonical automorphism of the parent phase space.

Status: `PROVED_HERE` as a structural refinement.

Therefore the earlier target

> "choose one `Gamma_1` that is symplectic or anti-symplectic block by block and simultaneously equals the JSG charge grading"

is too crude and is `REFUTED` as a necessary formulation.

## 13. What has actually passed

At the **linear reduced classical level**, the following set is mutually compatible:

\[
\boxed{
Q_-^{TT}=-Q_+^{TT},\qquad P_-^{TT}=+P_+^{TT};
}
\]

\[
\boxed{\Omega_o=\Omega_+-\Omega_-;}
\]

\[
\boxed{\text{one radiative canonical pair};}
\]

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu};}
\]

\[
\boxed{\text{positive own-future quadratic Hamiltonian on each orientation}.}
\]

Status: `PROVED_HERE` under the stated reduced/oriented assumptions.

This is stronger than merely observing the JSG sign pattern: the sign pattern now has an explicit symplectic origin compatible with the one-pair graph.

## 14. What remains open

The result does not establish:

- a nonlinear extension of `J_1` as an instantaneous canonical/reversing symmetry (indeed that route is refuted);
- a unique nonlinear fiber grading;
- the full BMS/soft charge algebra;
- the scalar constraint with two matter sectors;
- nonlinear energy boundedness;
- QFT unitarity/vacuum stability.

All of those remain `CONJECTURE`/open as appropriate.

## 15. Next falsifier

The next strongest test should extend the moment-map argument from finite Poincare charges to the **linearized BMS/Bondi radiative phase space**:

1. use the Ashtekar-Streubel radiative symplectic form at null infinity;
2. implement the future/past antipodal/PT map;
3. include the fiber oddness on the Bondi shear/news;
4. derive the oriented Bondi four-momentum and Lorentz/superrotation charge transformation;
5. check the Bondi mass-loss/flux equation under opposite retarded-time orientation.

The particularly sharp identity to test is whether

\[
M_-=-M_+,
\qquad
u_-=-u_+,
\qquad
\mathcal F_-=\mathcal F_+
\]

turns the two own-future mass-loss equations into each other without a negative radiative flux norm.

Failure would expose a boundary/soft obstruction even though the finite Poincare block passes.