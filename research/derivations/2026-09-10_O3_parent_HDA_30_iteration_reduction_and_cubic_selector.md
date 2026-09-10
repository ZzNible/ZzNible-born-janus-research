# `O_3` parent scalar/HDA — 30-iteration reduction and cubic readout selector

**Date:** 2026-09-10

## Executive result

This pass continues from the exact mixed Cartan-compatibility elimination and attacks the new local P0:

\[
\boxed{\text{the first complete parent scalar/HDA coefficient not yet closed, }O_3.}
\]

The result is **not** a full `O_3` PASS and **not** a no-go.  It is a substantial reduction of what can still fail.

In the current strict local class

- one parent ADM/Holst pair;
- two independent canonical KG sectors;
- physical spatial readouts configuration-only in reduced Darboux coordinates;
- full-FP/reference-leaf gauge return;
- same-parent descriptor/embedding transport;
- zero-DOF compatibility/localizer auxiliaries;
- fixed nonzero-mode/boundary prescription;
- no direct cross-matter scalar density;

all of the following `O_3` sectors are either already exact or reducible to previously proved identities:

\[
\boxed{
\text{intrinsic own-sheet KG}
+\text{fixed-descriptor cross-sheet}
+\text{compatibility}
+\text{embedding Maurer--Cartan}
+\text{pure vertical FP/Noether}
+\text{physical }P\text{-jet channels}
}
\]

under the assumptions stated precisely below.

The genuinely unclosed local horizontal coefficient can be reduced to a **pure configuration cubic readout/section problem**.  Schematically,

\[
\boxed{
\mathcal A_3[f_3]
+\mathcal X^{(3)}_{section}
=-\mathcal R^{(3)}_{known},
}
\]

where

- `f_3` is the symmetric trilinear third jet of the physical reduced spatial readout;
- `A_3` is the linear map by which this jet enters the horizontal third-order scalar-bracket defect;
- `X_section^(3)` is the possible horizontal leakage of the source-foliated localizer if it is not truly only a gauge-section choice;
- `R_known^(3)` is completely determined by lower jets `f_1,f_2`, lower descriptor coefficients, parent GR/Holst data and the two minimal KG sectors.

The deck/Born kinematics do **not** fix `f_3`: for a symmetric dynamic midpoint the inverse-soldering identity cancels the cubic readout coefficient completely.  Thus `O_3` is the first place where HDA can genuinely act as a **cubic readout selector** without contradicting inverse-soldering kinematics.

A second sharp result is that the potentially dangerous physical mixed `QP` branch channel is absent in the current class.  Deck parity allows a mixed `QP` Hessian to appear at cubic branch order, but configuration-only reduced readouts set that horizontal Hessian to zero; any remaining `QP` dependence is the already-proved vertical FP/clock return and is Noether-trivial in the pulled-back matter action.

The next hard computation is therefore no longer “calculate all of `O_3`”.  It is:

\[
\boxed{
\text{compute the source-visible symmetric }QQQ\text{ operator }\mathcal A_3
\text{ and the section-leak term }\mathcal X^{(3)}_{section}
}
\]

on a nonzero-total-momentum, compact-support/source-rich benchmark.

If the resulting known source has a component outside

\[
\operatorname{Ran}\mathcal A_3
+\operatorname{Ran}\mathcal X^{(3)}_{section,allowed},
\]

the current one-parent class is `REFUTED`.  If it lies in the range, a cubic readout can be reconstructed without a new canonical pair.

---

# Iteration 1 — Fix the deformation convention

Use the same coefficient convention as the preceding cohomology notes:

\[
C=C_0+\epsilon C_1+\epsilon^2C_2+\epsilon^3C_3+O(\epsilon^4).
\]

Absorb the already-fixed HDA structure-function representative into the deformation differential/bracket notation.  Then the Maurer--Cartan equations through third order are

\[
\boxed{\delta_0C_1=0,}
\]

\[
\boxed{\delta_0C_2=-\frac12[C_1,C_1]_{def},}
\]

and

\[
\boxed{\delta_0C_3=-[C_1,C_2]_{def}.}
\]

The first two equations have already passed in the declared local reference-leaf class.

**Status:** `PROVED_HERE` for the coefficient bookkeeping, using the previously established deformation convention.

---

# Iteration 2 — Define the genuine third-order source

Set

\[
\boxed{
S_3:=-[C_1,C_2]_{def}.
}
\]

Then the only question at this order is whether

\[
\boxed{S_3\in\delta_0(C_{geom}^{(3)})}
}
\]

modulo Gauss/Diff, vertical constraints, the fixed boundary prescription and admissible field redefinitions.

This is the correct relative-geometric formulation.  A generic unrestricted counterterm is not enough.

**Status:** `PROVED_HERE` as the precise `O_3` obstruction equation.

---

# Iteration 3 — Jacobi makes `S_3` a cocycle

Using the graded Jacobi identity,

\[
\delta_0S_3
=-\delta_0[C_1,C_2]
\]

reduces to terms involving `delta_0 C_1=0` and

\[
\delta_0C_2=-\frac12[C_1,C_1].
\]

Therefore

\[
\delta_0S_3
\propto
[C_1,[C_1,C_1]]=0.
\]

Hence

\[
\boxed{\delta_0S_3=0.}
\]

So failure at `O_3` cannot be a failure of the elementary consistency/Jacobi condition once `O_1` and `O_2` close.

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Unrestricted `O_3` closure is again too flexible

In regular local Abelianized gauge coordinates

\[
(T^A,\Pi_A;Q^a,P_a),
\qquad C_A^{(0)}=\Pi_A,
\]

the differential `delta_0` is the gauge-coordinate de Rham differential on the constraint-connection coefficients.

Since `S_3` is closed, the local Poincare homotopy on a star-shaped gauge-coordinate patch provides a formal primitive

\[
\boxed{C_3^{hom}=hS_3}
\]

up to the usual cohomology/zero-mode projection.

Therefore an **unrestricted** local first-class repair exists formally at `O_3` on the same regular Abelianized patch.

This does not solve Born--Janus because `hS_3` need not be representable by readout/descriptor/embedding geometry.

**Status:** `PROVED_HERE` in the same finite/local Abelianized sense as the previous homotopy theorem.

**Consequence:** `REFUTED` as a research strategy — “failure to find an arbitrary `C_3` counterterm” is not the sharp test.  The test must remain relative to `C_geom^(3)`.

---

# Iteration 5 — Exact third chain-rule coefficient for one matter sector

Let one sheet have

\[
q_\epsilon=q_0+\epsilon f_1+\epsilon^2f_2+\epsilon^3f_3+O(\epsilon^4),
\]

and descriptor

\[
\Phi_\epsilon u
=u+\epsilon\phi_1u+\epsilon^2\phi_2u+\epsilon^3\phi_3u+O(\epsilon^4).
\]

For a minimally coupled canonical matter scalar `H_m[q;u]`, linear in its descriptor `u`, the coefficient of `epsilon^3` is

\[
\boxed{
\begin{aligned}
C_{3,m}^{geom}[u]
={}&D_qH_m[u][f_3]
+D_q^2H_m[u][f_1,f_2]
+\frac16D_q^3H_m[u][f_1,f_1,f_1]\\
&+D_qH_m[\phi_1u][f_2]
+\frac12D_q^2H_m[\phi_1u][f_1,f_1]\\
&+D_qH_m[\phi_2u][f_1]
+H_m[\phi_3u].
\end{aligned}}
\]

Any parent-gravity/full-FP/localizer third-order term is to be added separately as `C_{3,G/FP}`.

**Status:** `PROVED_HERE` by ordinary Taylor expansion.

This formula is the minimal explicit `C_geom^(3)` chain-rule ansatz needed later.

---

# Iteration 6 — Intrinsic KG `O_3` block is automatically HDA-valued

For a canonical KG field on an arbitrary smooth spatial metric family `q_epsilon`, the exact matter identity is

\[
\boxed{
\{H_m[N;q_\epsilon],H_m[M;q_\epsilon]\}
=D_m[q_\epsilon^{ij}(N\partial_jM-M\partial_jN)].
}
\]

Status of the exact identity: `KNOWN_THEOREM` / standard canonical minimally-coupled scalar HDA.

Taking the coefficient of `epsilon^3` gives the complete cubic Taylor relation among `H_0,H_1,H_2,H_3` and the third inverse-metric coefficient.  Therefore every term in the **intrinsic one-sheet matter self-bracket**, including the `H_1-H_2` cross terms, is already accounted for by the ordinary third Taylor coefficient of the same minimally coupled Hamiltonian plus its spatial-Diff representative.

Hence

\[
\boxed{\mathcal O_{matter,intrinsic}^{(3)}=0}
\]

modulo the own-sheet Diff term.

**Status:** `PROVED_HERE` by Taylor expansion of the exact KG HDA.

No special equation of state or background is used.

---

# Iteration 7 — Fixed-descriptor cross-sheet brackets vanish to all orders

The two matter sectors have independent canonical variables.  On the reduced physical slice,

\[
q_\sigma=F_\sigma(Q)
\]

has no horizontal gravitational momentum dependence.

At fixed external descriptors every Taylor coefficient of the sheet matter Hamiltonian is therefore a functional of

\[
(Q;\psi_\sigma,\pi_\sigma)
\]

but not of the reduced gravitational momentum `P`.

Thus for all orders `r,s`,

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{matter}=0,
}
\]

and

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{grav,red}=0.
}
\]

**Status:** `PROVED_HERE` in the configuration-only reduced-slice / fixed-descriptor class.

State-dependent descriptor terms are not included in this statement; they are treated below.

---

# Iteration 8 — The fixed-descriptor reduced gravitational matter bracket also vanishes to all orders

For the same reason, for any two fixed-descriptor matter/readout Taylor coefficients `H_m^(r),H_m^(s)`,

\[
\frac{\delta H_m^{(r)}}{\delta P}=0,
\qquad
\frac{\delta H_m^{(s)}}{\delta P}=0.
\]

Therefore their reduced gravitational Poisson bracket has no `Q-P` pairing:

\[
\boxed{
\{H_m^{(r)},H_m^{(s)}\}_{grav,red}=0.
}
\]

**Status:** `PROVED_HERE`.

This extends the structural reason behind the old `O_2` symplectic block cancellation to arbitrary Taylor order at fixed descriptors.

---

# Iteration 9 — Third-derivative deck selection rule

In the straightened reduced Darboux chart use

\[
j(Q,P)=(-Q,+P).
\]

For a deck-odd relative variable `A`,

\[
A\circ j=-A.
\]

Differentiating three times at a fixed point gives

\[
\boxed{
D^3A[Jx,Jy,Jz]=-D^3A[x,y,z].
}
\]

If `x,y,z` have deck eigenvalues `lambda_x,lambda_y,lambda_z`, a nonzero trilinear component requires

\[
\boxed{\lambda_x\lambda_y\lambda_z=-1.}
\]

Therefore the only parity-allowed third derivatives are of type

\[
\boxed{QQQ\quad\text{and}\quad QPP.}
\]

while

\[
\boxed{QQP=0,\qquad PPP=0}
\]

for the odd relative functional at the fixed point.

**Status:** `PROVED_HERE`.

---

# Iteration 10 — Why a mixed `QP` Hessian can nevertheless enter cubic branch order

Deck parity also permits

\[
D^2_{QP}A\neq0.
\]

On a one-parameter deck-symmetric branch,

\[
Q(\epsilon)=\epsilon Q_1+\epsilon^3Q_3+\cdots,
\]

\[
P(\epsilon)=P_0+\epsilon^2P_2+\cdots.
\]

Therefore

\[
D^2_{QP}A[Q(\epsilon),P(\epsilon)-P_0]
=\epsilon^3D^2_{QP}A[Q_1,P_2]+O(\epsilon^5).
\]

So the mixed Hessian is a genuine potential `O_3` branch channel even though it is not an `A_2` coefficient.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 11 — Configuration-only physical readout kills the horizontal `QP` channel

The current surviving class imposes on the **reduced physical slice**

\[
\boxed{F_S=F_S(Q).}
\]

Hence

\[
D_PF_S=0,
\qquad
D^2_{QP}F_S=0,
\qquad
D^3_{QPP}F_S=0,
\]

and similarly for every derivative containing at least one physical reduced `P` argument.

Therefore the cubic branch term

\[
D^2_{QP}F_S[Q_1,P_2]
\]

is absent horizontally.

**Status:** `PROVED_HERE` directly from the completion assumption.

This is important: `O_3` does **not** force us to reopen a physical `q(Q,P)` readout merely because deck parity allows one.

---

# Iteration 12 — All remaining `P` dependence from the exact reference-leaf extension is vertical

For the exact reference-leaf extension,

\[
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
\]

The pulled-back generally covariant matter action factorizes exactly as

\[
\boxed{
\widehat S_m=S_{m,S}\circ\pi_0,
}
\]

and is independent of the reference gauge coordinate `y`.

Status: previous `PROVED_HERE`.

Therefore every apparent unreduced `Q-P`, `Q-Q-P`, etc. derivative produced only because the FP projector/gauge coordinate depends on the original canonical momenta is a gauge-return term.  Its complete contribution to the matter variation is canceled by the differentiated Ward identities.

Thus no source-visible **horizontal** cubic `P`-jet can be generated by exact reference-leaf transport alone.

**Status:** `PROVED_HERE` as the third-order corollary of the exact factorization/Noether theorem, within the strict reference-leaf class.

---

# Iteration 13 — The all-order clock connection confirms that the first unavoidable momentum term is vertical

The already-proved one-clock Maurer--Cartan connection is

\[
K_T[\epsilon]
=\sum_{n\ge0}\frac1{(n+1)!}\operatorname{ad}_{C[T]}^n C[\epsilon].
\]

Through the first state-dependent momentum term,

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12D[v]
+\frac16C[v^i\partial_iT]
+\frac16D[\Xi]
+O(T^3),
}
\]

with

\[
v^i=q^{ij}(\epsilon\partial_jT-T\partial_j\epsilon),
\]

\[
\Xi^i=\{q^{ij},C[T]\}(\epsilon\partial_jT-T\partial_j\epsilon).
\]

The `Xi` term contains extrinsic-curvature/momentum dependence but multiplies the parent spatial Diff constraint only.

Hence the first unavoidable nonlinear momentum dependence of the clock/descriptor connection is explicitly **vertical**.

**Status:** previous `PROVED_HERE`; application to the present `O_3` sorting is `PROVED_HERE`.

---

# Iteration 14 — Compatibility is absent from the `O_3` obstruction source

The preceding 22-iteration mixed Cartan pass proved, in the KG / connection-blind class,

\[
B=0,
\qquad
\varpi_-=\omega[e_-],
\]

and

\[
\boxed{
iota^*\Omega_{comp}=0,
\qquad
C^{red}_{comp}=0,
\qquad
G^{red}_{comp}=0.
}
\]

The proof is perturbatively all-order under the stated nondegeneracy/no-edge assumptions.

Therefore the compatibility connection contributes nothing to `S_3` after reduction.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 15 — Embedding/Stueckelberg sector is also formally all-order

For source-target embedding variables,

\[
J_\mu=P_\mu-K_\mu[X,z],
\]

where the canonical connection obeys the functional Maurer--Cartan identity

\[
\frac{\delta K_\nu}{\delta X^\mu}
-\frac{\delta K_\mu}{\delta X^\nu}
+\{K_\mu,K_\nu\}=0.
\]

Therefore

\[
\boxed{\{J_\mu,J_\nu\}=0}
\]

locally/formally to all orders and the embedding pairs remain zero-DOF.

Status: previous `PROVED_HERE`.

Thus an `O_3` failure cannot be blamed on a missing extra embedding pair.  The embedding connection already has the exact algebraic structure needed to transport one parent HDA.

**Status:** `PROVED_HERE` as a scope reduction.

---

# Iteration 16 — What remains of the state-dependent descriptor problem

The exact same-spacetime-vector descriptor map is

\[
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
\]

Whenever `rho_±` are actual smooth nondegenerate decompositions of the same source-target spacetime vector, the Lie bracket of spacetime vector fields implies the full field-dependent algebroid morphism identity.

Status: previous `PROVED_HERE` at the geometric descriptor level.

Therefore the **kinematic** `phi_3` is not a freely tunable counterterm: it is the third Taylor coefficient of this exact map.  Its pure HDA/clock part is already encoded by the Maurer--Cartan series in Iteration 13.

What remains unproved is not the existence of an abstract `phi_3`, but whether the localized source-foliated 4D representative reproduces it without horizontal section leakage.

**Status:** `PROVED_HERE` as a scope clarification; equality with the final 4D localizer remains `CONJECTURE`.

---

# Iteration 17 — Exact canonical extrinsic-curvature chain rule removes `K_-` as an independent unknown

For configuration-only spatial readout

\[
q_\sigma=F_\sigma[q]
\]

with spatial-Diff equivariance, the already-proved exact identity is

\[
\boxed{
K_\sigma
=\frac{N}{N_\sigma}DF_\sigma[K]
+\frac1{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma.
}
\]

Thus every cubic correction to the own-sheet extrinsic curvature is determined by the same parent `K`, the cubic/configuration readout jet and the descriptor map.

No independent third-order momentum datum exists.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 18 — First possible horizontal `O_3` leakage from the source-foliated localizer

The source-foliation analysis already showed that zero auxiliary DOF is insufficient by itself.  If

\[
L_\tau a_\tau=S_\tau,
\]
then

\[
\boxed{
\dot a_\tau=L_\tau^{-1}(\dot S_\tau-\dot L_\tau a_\tau).
}
\]

For a readout `E(z,a_tau;tau)`, define the physical section-variation witness

\[
\boxed{
\mathcal X_\tau
:=P_H\left[
\partial_\tau E
+D_aE\,L_\tau^{-1}(\partial_\tau S_\tau-(\partial_\tau L_\tau)a_\tau)
\right].
}
\]

The previous tilt/full-FP pass proved `X_tau=0` through `O_2` in the tested section family.

Hence the first untested coefficient is

\[
\boxed{\mathcal X_\tau^{(3)}.}
\]

**Status:** `PROVED_HERE` as the exact definition and perturbative-order localization of the remaining section test.

---

# Iteration 19 — If the localizer is a true gauge-section family, `X_tau^(3)` must vanish

On a regular parent gauge bundle, any two genuine local sections of the same quotient differ by a unique parent gauge transformation.  An equivariant physical readout therefore changes only vertically under a section change.

Thus if the source-foliated localizer really is nothing more than a representative of that same section family,

\[
\boxed{\mathcal X_\tau^{(3)}=0.}
\]

Status: `KNOWN_THEOREM` for local section equivalence plus `PROVED_HERE` application.

Conversely a compact-support perturbation with

\[
\boxed{\mathcal X_\tau^{(3)}\neq0}
\]

would prove that the chosen localizer has introduced a genuine preferred structure at cubic order.

**Status:** `PROVED_HERE` as a falsifier.

---

# Iteration 20 — Cubic inverse-soldering calculation

Now test whether Born/inverse-soldering kinematics already fixes the physical cubic jet.

Work pointwise in a frame where the common reference metric/midpoint is the identity.  Along a pure deck-odd one-parameter direction write

\[
g_+
=I+\epsilon H+\frac{\epsilon^2}{2}B+\frac{\epsilon^3}{6}C+O(\epsilon^4),
\]

and take an even midpoint/soldering

\[
s=I+\frac{\epsilon^2}{2}S+O(\epsilon^4).
\]

The inverse is

\[
\begin{aligned}
g_+^{-1}
={}&I-\epsilon H
+\epsilon^2\left(H^2-\frac12B\right)\\
&+\epsilon^3\left(
-H^3+\frac12(HB+BH)-\frac16C
\right)+O(\epsilon^4).
\end{aligned}
\]

Using

\[
g_-=s^Tg_+^{-1}s
\]

and the deck target

\[
g_-=I-\epsilon H+\frac{\epsilon^2}{2}B-\frac{\epsilon^3}{6}C+\cdots,
\]

the quadratic equation gives

\[
\boxed{
B=H^2+S_s,
\qquad
S_s:=\frac12(S+S^T).
}
\]

At cubic order the coefficient `C` cancels from both sides.  The only remaining condition is

\[
\boxed{[S_a,H]=0,
\qquad
S_a:=\frac12(S-S^T).}
\]

In the metric/symmetric-midpoint case `S_a=0`, this is automatic.

Therefore

\[
\boxed{
\text{inverse-soldering + deck do not determine the cubic metric jet }C.
}
\]

**Status:** `PROVED_HERE`.

This is new and important: the third readout jet remains available for the HDA equation.

---

# Iteration 21 — Exponential midpoint gives the same freedom

Take the symmetric midpoint language

\[
g_\pm=s\,e^{\pm X},
\]

with

\[
X=\epsilon X_1+\frac{\epsilon^3}{6}X_3+O(\epsilon^5),
\qquad
s=I+\frac{\epsilon^2}{2}S+O(\epsilon^4).
\]

Then

\[
\begin{aligned}
g_+
={}&I+\epsilon X_1
+\frac{\epsilon^2}{2}(X_1^2+S)\\
&+\frac{\epsilon^3}{6}
\left(X_1^3+X_3+3S X_1\right)+\cdots
\end{aligned}
\]

in the stated left-midpoint convention, with the corresponding sign reversal for the cubic relative coefficient of `g_-`.

The new odd quantity `X_3` is free kinematically.

Thus the exponential and inverse-soldering languages agree on the structural point:

\[
\boxed{\text{the cubic relative readout contains a genuinely new reconstruction jet}.}
\]

**Status:** `PROVED_HERE` in the displayed local convention; different symmetric placement conventions reshuffle products but do not remove the free odd `X_3`.

---

# Iteration 22 — Chain-rule source parity at cubic order

For a straightened reduced coordinate `X` with

\[
g_\pm=\mathcal E(\pm X),
\]

write

\[
\mathcal E(X)=g_0+LX+\frac12B_2(X,X)+\frac16B_3(X,X,X)+\cdots.
\]

Then

\[
Dg_+[\delta X]
=L\delta X+B_2(X,\delta X)+\frac12B_3(X,X,\delta X)+\cdots,
\]

\[
Dg_-[\delta X]
=-L\delta X+B_2(X,\delta X)-\frac12B_3(X,X,\delta X)+\cdots.
\]

Therefore the parent source covector has the pattern

\[
\boxed{
\begin{aligned}
J_X
={}&L^\dagger(T_+-T_-)\\
&+B_{2,X}^\dagger(T_++T_-)\\
&+\frac12B_{3,XX}^\dagger(T_+-T_-)+\cdots.
\end{aligned}}
\]

Thus the cubic readout jet re-enters the **difference** source channel.

**Status:** `PROVED_HERE` by chain rule.

This is not a claim that every published Janus nonlinear coefficient follows this pattern; it is a property of the present one-parent straightened-readout completion.

---

# Iteration 23 — The `O_3` equation is linear in the new cubic jet

All appearances of the genuinely new `f_3` in `C_3^{geom}` are linear:

\[
D_qH_m[u][f_3]
\]

plus the corresponding parent/readout geometric terms.  The source `S_3=-[C_1,C_2]` is already fixed by lower-order data.

Therefore after moving known Taylor/descriptor pieces to the right-hand side, the horizontal third-order equation has the form

\[
\boxed{
\mathcal A_3[f_3]
+\mathcal X_{section}^{(3)}
=-\mathcal R_{known}^{(3)}.
}
\]

`A_3` is linear in the symmetric trilinear readout coefficient `f_3`.

**Status:** `PROVED_HERE` as a structural consequence of perturbation theory.

This converts `O_3` from an undifferentiated large calculation into a linear range/cokernel problem.

---

# Iteration 24 — All horizontal physical `P`-jet channels are excluded in the strict class

Combine Iterations 11--17:

1. the physical reduced readout has no `P` derivatives;
2. unreduced FP momentum dependence is vertical and Noether-trivial;
3. the explicit clock `Xi` correction multiplies `D[Xi]` only;
4. compatibility has zero reduced symplectic/scalar contribution;
5. own-sheet `K_sigma` is reconstructed from the one parent momentum and is not an independent readout coordinate.

Therefore, **within the strict current class**, a nonzero horizontal `O_3` term that requires a physical `QP`, `QQP`, `QPP` or `PPP` readout coefficient has nowhere admissible to come from.

Equivalently, after the known vertical pieces are subtracted, the new physical cubic unknown can be taken to be

\[
\boxed{f_3=f_3(Q,Q,Q).}
\]

**Status:** `PROVED_HERE` conditional on the defining `configuration-only physical slice + vertical-only momentum return` assumptions.

A future explicit residual requiring a horizontal `P` jet would therefore be a **direct no-go for this class**, not a reason to silently add `q(Q,P)`.

---

# Iteration 25 — Hard radiative GR has no independent quartic resonance obstruction at this order

The earlier normal-form pass proved that after removing the cubic Hamiltonian with the even generator `G_3`, the quartic effective Hamiltonian is automatically even under the linear reversing map:

\[
H_4'=H_4+\frac12\{H_3,G_3\},
\qquad
H_4'\circ R_0=H_4'.
\]

Real four-wave resonances therefore do not obstruct the reversing symmetry.  The first hard radiative resonant obstruction appears at odd Hamiltonian degree five, not at quartic degree four.

Status: previous `PROVED_HERE`.

Since the present cubic readout/HDA test lives at the corresponding pre-quintic nonlinear level, there is no known **pure hard-GR resonance theorem** forcing `A_3` to fail.

**Status:** `PROVED_HERE` as a consistency/scope inference, not as a proof of the matter-coupled `O_3` equation.

---

# Iteration 26 — Symmetry/Helmholtz test for the inferred `f_3`

A genuine third Frechet derivative of a smooth readout is totally symmetric:

\[
\boxed{
f_3(X,Y,Z)=f_3(\pi X,\pi Y,\pi Z)
}
\]

for every permutation `pi` of its three tangent arguments.

Status: `KNOWN_THEOREM` / Schwarz symmetry for smooth Frechet derivatives.

Therefore any solution inferred from HDA must lie in the symmetric-trilinear subspace.

This yields a hard integrability test:

\[
\boxed{
\mathcal R_{known}^{(3)}+\mathcal X_{section}^{(3)}
\in\operatorname{Ran}\left(
\mathcal A_3|_{\mathrm{Sym}^3T_Q}
\right).
}
\]

A required antisymmetric tangent component cannot be repaired by a true metric readout jet.

**Status:** `PROVED_HERE` as a necessary condition.

---

# Iteration 27 — Lower-jet smoothness removes the trivial permutation obstruction

The lower coefficients `f_1,f_2` and `phi_1,phi_2` used here are themselves jets of fixed smooth reference-leaf/readout/descriptor maps.  The fully polarized coefficient of a smooth three-parameter residual

\[
R(\alpha X+\beta Y+\gamma Z)
\]

at order `alpha beta gamma` is invariant under permutation of `(X,Y,Z)` because mixed parameter derivatives commute.

Thus the **pure permutation antisymmetry** of the known polarized source vanishes when all lower-jet companion terms are kept.

**Status:** `PROVED_HERE` by commutation of mixed derivatives, under the smooth-jet assumption.

This does not prove that the source lies in `Ran A_3`; it removes only the cheapest possible Helmholtz failure.

---

# Iteration 28 — Descriptor-blind KG polarization isolates the source-visible cubic readout operator

Use the KG family already constructed in the mixed-source pass:

\[
\Pi:=\pi_\phi/\sqrt q=0,
\]

fixed field value `phi` and hence fixed `V(phi)`, while varying the spatial gradient

\[
v_i=\partial_i\phi.
\]

Then

\[
j_i=0,
\qquad
\rho+S=-2V(\phi)
\]

is independent of `v_i`, whereas the spatial metric-response covectors generated by `v_iv_j` span the full symmetric-tensor space by polarization.

Status: previous `PROVED_HERE`.

Therefore one can vary the source tensor seen by `f_3` while holding the standard matter-dressed FP descriptor data fixed.

This means the source-visible part of `A_3` can be tested independently of the known descriptor reaction.

**Status:** `PROVED_HERE` application.

This is the correct source-rich benchmark for the next component calculation.

---

# Iteration 29 — Source-visible uniqueness modulo kernel

Suppose two cubic jets `f_3` and `f_3'` solve the `O_3` equation for every member of the descriptor-blind KG polarization family, with the same lower jets and section prescription.

Their difference `Delta f_3` satisfies the homogeneous source-visible equation

\[
\mathcal A_3[\Delta f_3]=0.
\]

Because the KG metric-response covectors span `Sym^2` locally, any component of `Delta f_3` that pairs nontrivially with an arbitrary symmetric source is detectable.

Therefore the ambiguity is restricted to

\[
\boxed{
\ker\mathcal A_3
=\text{source-invisible/gauge/boundary/tangential cubic modulus}
}
\]

on that benchmark.

**Status:** `PROVED_HERE` as a source-polarization statement; the actual size of the kernel remains `OPEN`.

Thus `O_3`, unlike inverse-soldering alone, has the potential to select the physically source-visible part of the cubic readout.

---

# Iteration 30 — Final reduced falsifier and next computation

Choose three independent compact-support/nonzero-mode gravitational configuration tangents

\[
X_1,X_2,X_3
\]

with nonzero total local Fourier momentum on the patch, and the descriptor-blind KG source family of Iteration 28.

Fully polarize the third-order scalar-bracket residual and subtract:

- exact intrinsic KG HDA;
- fixed-descriptor cross-sheet zero block;
- exact compatibility zero block;
- embedding Maurer--Cartan terms;
- explicit clock/FP vertical terms including `D[Xi]/6`;
- Gauss/spatial-Diff representative;
- all terms determined by `f_1,f_2,phi_1,phi_2`.

The remaining equation is

\[
\boxed{
\mathcal A_3(X_1,X_2,X_3)[f_3]
+\mathcal X_{section}^{(3)}(X_1,X_2,X_3)
=-\mathcal R_{known}^{(3)}(X_1,X_2,X_3).
}
\]

The decisive local alternatives are now:

### PASS branch

If for every source polarization

\[
\mathcal R_{known}^{(3)}+\mathcal X_{section}^{(3)}
\in\operatorname{Ran}
\mathcal A_3|_{Sym^3Q},
\]

choose a fixed-boundary/minimum-homogeneous-data solution `f_3`.  It is a reconstructed trilinear functional of the same parent configuration and adds no canonical pair.

Status: `CONJECTURE` until the operator is computed.

### NO-GO branch

If a compact-support/source-rich witness satisfies

\[
\boxed{
P_{coker\mathcal A_3}
\left(
\mathcal R_{known}^{(3)}+\mathcal X_{section}^{(3)}
\right)\neq0,
}
\]

then no configuration-only cubic physical readout can close the parent scalar algebra in the declared class.

The minimal assumptions that could then be relaxed would be visible immediately: horizontal momentum dependence, direct cross-matter interaction, an enlarged section structure, or abandonment of the local parent HDA.

Status: `PROVED_HERE` as the sharp falsification criterion.

---

## Main conclusions of the 30-iteration pass

### `PROVED_HERE`

1. With the repository coefficient convention, the third deformation equation is `delta_0 C_3=-[C_1,C_2]_def`.
2. Its source `S_3` is `delta_0`-closed by Jacobi once `O_1,O_2` pass.
3. Unrestricted local Abelianized closure at `O_3` is formally obtainable by homotopy; only the relative geometric class is discriminating.
4. The exact cubic matter/readout chain-rule coefficient is the seven-term expression in Iteration 5.
5. Exact own-sheet KG HDA removes the intrinsic matter `O_3` block.
6. Fixed-descriptor cross-sheet and reduced gravitational matter/readout brackets vanish to all orders in the configuration-only physical slice class.
7. Deck-odd third derivatives obey the selection rule `QQQ,QPP` allowed and `QQP,PPP` forbidden.
8. A mixed `QP` Hessian can first enter a deck-symmetric branch at cubic order, but the current configuration-only physical readout sets its horizontal part to zero.
9. Exact reference-leaf Noether factorization makes FP-generated momentum jets vertical/source-trivial.
10. The explicit all-order clock connection confirms the first state-dependent momentum term is vertical (`D[Xi]/6`).
11. The compatibility and embedding sectors cannot supply an independent `O_3` horizontal obstruction under their already-stated assumptions.
12. The source-foliated localizer has one precise remaining cubic physical witness `X_section^(3)`.
13. For a deck-even symmetric midpoint, inverse-soldering does not constrain the cubic metric readout jet; more generally it only requires `[S_a,H]=0` at this order and the cubic coefficient cancels.
14. The exponential midpoint likewise contains a free odd cubic reconstruction jet.
15. The new `O_3` unknown enters linearly, so closure reduces to a range/cokernel problem for a symmetric trilinear operator `A_3` plus the section witness.
16. The simple permutation/Schwarz integrability obstruction vanishes for the fully polarized source built from genuine smooth lower jets.
17. Descriptor-blind KG polarization can isolate the source-visible part of `A_3` from the matter-dressed FP descriptor response.

### `KNOWN_THEOREM`

1. Jacobi identity / local Poincare homotopy on a regular Abelianized gauge-coordinate patch.
2. Exact canonical KG hypersurface-deformation algebra.
3. Symmetry of higher Frechet derivatives for smooth maps.
4. Local equivalence of regular gauge sections in a principal-bundle patch.

### `REFUTED`

1. “At `O_3` the mixed `QP` branch term forces a physical momentum-dependent spatial readout.”  Not in the current class: its physical horizontal coefficient is zero and the surviving FP/clock momentum terms are vertical.
2. “Inverse-soldering/deck already fixes the cubic readout coefficient.”  It does not; the cubic coefficient cancels from the inverse-soldering equation in the symmetric midpoint class.
3. “The compatibility connection or embedding pair is the remaining generic `O_3` obstruction in the KG class.”  Those sectors are already exact/zero-DOF under their documented assumptions.
4. “An arbitrary `O_3` first-class counterterm would establish the Born--Janus completion.”  Unrestricted homotopy is too flexible; geometric representability remains essential.

### `CONJECTURE`

1. The source-visible `QQQ` equation admits a fixed-boundary solution `f_3` on the regular nonzero-mode patch.
2. The source-foliated localizer is section-only at cubic order, `X_section^(3)=0`.
3. With these two conditions the full local parent scalar/HDA closes through `O_3` without adding a canonical pair.

### `OPEN`

1. Explicit symbol/kernel/cokernel of `A_3` on a non-time-symmetric source-rich benchmark.
2. Explicit `X_section^(3)` for the localized York/FP source-target 4D representative.
3. Zero/boundary modes and global section changes.
4. Dirac/spin-current matter, which lies outside the connection-blind theorem.
5. `O_4` and higher local closure.
6. Global BMS/Wald--Zoupas/soft/corner completion.

---

## Updated local P0

The next calculation should **not** re-expand every old block indiscriminately.  It should compute exactly two objects:

\[
\boxed{\mathcal A_3|_{Sym^3Q}}
\]

and

\[
\boxed{\mathcal X_{section}^{(3)}}.
\]

Use a compact-support/nonzero-total-momentum three-wave gravitational polarization and the descriptor-blind KG stress family.  First test the principal/source-visible range.  Only if it passes should the cubic readout be reconstructed explicitly.

This is now the sharpest local classical falsifier of the surviving one-parent completion.
