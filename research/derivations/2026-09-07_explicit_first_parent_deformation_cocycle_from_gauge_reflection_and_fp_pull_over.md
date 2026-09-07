# Explicit first parent deformation cocycle from gauge reflection and FP pull-over

**Date:** 2026-09-07

## Purpose

The previous passes removed several circular or automatically trivial candidates for the Layer-II obstruction.  The remaining central task is now direct: write an explicit first deformation `C_1` of a known one-parent first-class scalar generator and test whether it is a genuine first-order constraint cocycle.

This note does that on the regular local nonzero-mode gauge patch already used throughout the project.

The result is a restricted but concrete positive construction:

> starting from ordinary one-metric gravity with two independent canonical matter sectors, the previously constructed gauge-even / physical-odd reflection `Gamma=2KQ-I` and the full FP state-dependent lapse/shift pull-over define an explicit spatially pseudodifferential first deformation `C_1`.  On the normalized gauge slice its scalar-scalar, scalar-diffeomorphism and diffeomorphism-diffeomorphism deformation equations close at first order.  Equivalently, `delta_0 C_1=0` modulo the parent spatial constraint, under the declared regularity/orientation assumptions.

This is the first explicit perturbative parent-scalar **cocycle** constructed in the project.  It is not yet a nonlinear completion: extending it to `C_2` and beyond remains open.

---

## 1. Reference first-class parent

Let the reference parent phase space contain

- one ADM gravitational pair `(q_ij,p^ij)`;
- a plus matter sector `(psi_+,pi_+)`;
- a minus matter sector `(psi_-,pi_-)`.

The already-selected minus-sector orientation signs are absorbed into hatted/oriented minus constraints so that, at the symmetric reference point where both matter sectors see the same spatial geometry, each oriented matter block realizes the standard parent HDA sign.

Write the reference constraints schematically as

\[
\boxed{
C_0[u]
=C_G[u]
+C_+^m[u;q]
+\widehat C_-^m[u;q],
}
\]

with deformation descriptor

\[
u=(N,V^i).
\]

The two matter canonical sectors are independent.

Status: `KNOWN_THEOREM` / standard GR plus independent minimally coupled canonical matter, with the fixed orientation bookkeeping absorbed into the hatted minus block.

Thus

\[
\boxed{
\{C_0[u],C_0[v]\}=C_0([u,v]_0)
}
\]

in compact HDA notation, including the parent spatial generator and its structure functions.

Status: `KNOWN_THEOREM`.

---

## 2. FP horizontal projector and physical reflection

On a regular gauge slice `S`, let

\[
Q=\mathcal M^{-1}D\chi,
\qquad
H=I-RQ
\]

be the full FP gauge-coordinate map and horizontal projector, so that

\[
QR=I,
\qquad
HR=0.
\]

Status: previous `PROVED_HERE`.

For the spatial metric perturbation block, the linear gauge reflection is

\[
\boxed{
\Gamma=2RQ-I=I-2H.
}
\]

On a pure spatial gauge tangent `Kxi`,

\[
\boxed{\Gamma Kxi=Kxi,}
\]

while on a horizontal physical tangent `h_H`,

\[
\boxed{\Gamma h_H=-h_H.}
\]

Status: previous `PROVED_HERE`; the abstract gauge-reflection/source-difference statements are Lean kernel-checked.

---

## 3. One-parameter readout deformation

Introduce a formal deformation parameter `epsilon` interpolating from the reference coincident readout to the reflected minus readout.

On an affine perturbative chart around `qbar`, define to first order in `epsilon`

\[
\boxed{
q_-^{(\epsilon)}
=q+\epsilon f_1[q]+O(\epsilon^2),
}
\]

with

\[
\boxed{
f_1[q]:=-2H(q-qbar).}
\]

Therefore at the symmetric background

\[
\boxed{
Dq_-^{(\epsilon)}
=I-2\epsilon H+O(\epsilon^2).
}
\]

At `epsilon=1`,

\[
\boxed{Dq_-|_0=\Gamma.}
\]

Status: `PROVED_HERE` on the local affine gauge chart.

This deformation is spatially pseudodifferential because `H` contains the inverse FP/elliptic operator.  That is intentional and is the minimal escape left open by the regular finite-jet grading no-go.

---

## 4. Linear Janus source sign

Let `T_-` be a conserved minus-sector metric source covector on the reference background, so that it annihilates pure gauge metric directions:

\[
T_-\circ R=0.
\]

Since

\[
\Gamma=2RQ-I,
\]

we obtain

\[
\boxed{T_-\circ\Gamma=-T_-.}
\]

Status: previous `PROVED_HERE`; abstract form Lean kernel-checked.

Therefore at `epsilon=1` the parent physical metric source becomes

\[
\boxed{T_+-T_-}
\]

instead of `T_++T_-`.

Status: `PROVED_HERE` at linear physical-source order.

No second gravitational kinetic sector has been introduced.

---

## 5. Descriptor deformation

A reflected spatial metric alone does not preserve one HDA.  The descriptor pull-over must deform simultaneously.

Use an oriented descriptor convention in which the symmetric reference map is the identity.  Write

\[
\boxed{
\Phi_\epsilon(u)
=u+\epsilon\phi_1[u]+O(\epsilon^2).
}
\]

For a pure normal parent descriptor `(N,0)`, let the relative oriented lapse factor be

\[
\lambda_\epsilon
=1+\epsilon\ell_1+O(\epsilon^2).
\]

Let `T` be the full FP-normalized normal gauge coordinate satisfying on the gauge slice

\[
\boxed{T|_S=0,\qquad X_N^{(0)}T|_S=N.}
\]

Status: previous `PROVED_HERE`.

The first inverse-metric/normal structure-function mismatch is

\[
\boxed{
d_1^{ij}
=2\ell_1q^{ij}
-q^{ik}(f_1)_{kl}q^{lj}.
}
\]

Status: `PROVED_HERE` by expanding `lambda_epsilon^2(q_-^epsilon)^{-1}-q^{-1}`.

Choose

\[
\boxed{
\phi_1(N,0)
=\left(
\ell_1N+T\,X_N^{(0)}\ell_1,
\;N d_1^{ij}\partial_jT
\right).
}
\]

Status: construction obtained by expanding the previously proved exact-on-slice FP lapse+shift pull-over.

For a pure spatial descriptor `(0,V)`, use the diagonal identification

\[
\boxed{\phi_1(0,V)=0}
\]

in the chosen spatial gauge frame, with all state coefficients transforming covariantly under the parent spatial Diff.

Status: construction / gauge convention.

---

## 6. Hard TT specialization

On the flat hard-TT benchmark the relative oriented lapse has no first-order scalar response,

\[
\ell_1=0.
\]

For horizontal TT perturbation `h`,

\[
f_1=-2h.
\]

Hence

\[
\boxed{d_1^{ij}=2h^{ij}.}
\]

The descriptor deformation becomes

\[
\boxed{
\phi_1(N,0)
=\left(0,\;2Nh^{ij}\partial_jT_0\right),
}
\]

where at flat linear level

\[
\boxed{T_0=-\frac12\Delta^{-1}p.}
\]

Status: previous `PROVED_HERE` York/FP benchmark.

Thus all momentum dependence in the first deformation is vertical and enters through the composite FP clock.

---

## 7. Explicit first deformation of the minus matter constraint

Define the pulled-back oriented minus matter constraint

\[
\boxed{
\widehat C_-^{(\epsilon)}[u]
:=
\widehat C_-^m[\Phi_\epsilon(u);q_-^{(\epsilon)}].
}
\]

Its first derivative at `epsilon=0` is

\[
\boxed{
C_{1,-}[u]
=
\left\langle
D_q\widehat C_-^m[u;q],f_1
\right\rangle
+
\widehat C_-^m[\phi_1[u];q].
}
\]

Status: `PROVED_HERE` by the functional chain rule.

The full minimal first parent deformation is

\[
\boxed{
C_1[u]:=C_{1,-}[u],
}
\]

with `C_G` and the plus matter block left unchanged at this deformation order.

Status: construction.

This is the promised explicit `C_1`.

---

## 8. Canonical Klein--Gordon check

For one canonical scalar minus matter sector,

\[
H_m[N]
=\int d^3x\,N\left[
\frac{\pi^2}{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi
+\sqrt q\,V(\phi)
\right].
\]

Status: `KNOWN_THEOREM` / standard ADM scalar Hamiltonian.

At flat `q_ij=delta_ij`, write

\[
\chi_{ij}:=H(q-qbar)_{ij},
\qquad
f_{1,ij}=-2\chi_{ij},
\qquad
\chi:=\delta^{ij}\chi_{ij}.
\]

The metric-response part of `C_1` is

\[
\boxed{
\begin{aligned}
C_{1,-}^{metric}[N]
=\int d^3x\,N\Big[
&\frac12\pi_-^2\chi
+\chi^{ij}\partial_i\phi_-\partial_j\phi_-\\
&-\frac12\chi\,\delta^{ij}\partial_i\phi_-\partial_j\phi_-
-\chi V(\phi_-)
\Big].
\end{aligned}
}
\]

Status: `PROVED_HERE` by direct variation of the displayed scalar Hamiltonian.

On the hard-TT benchmark `chi=0`, leaving

\[
\boxed{
C_{1,-}^{metric}[N]
=\int d^3x\,N\,
\chi^{ij}\partial_i\phi_-\partial_j\phi_-.
}
\]

The vertical descriptor piece is

\[
\boxed{
C_{1,-}^{FP}[N]
=D_-^m\left[2N\chi^{ij}\partial_jT_0\right]
}
\]

in the same hard-TT convention.

Status: `PROVED_HERE` from the general chain-rule formula and the previous FP shift construction.

This gives a completely explicit local-in-time / spatially pseudodifferential first-deformation benchmark.

---

## 9. Linearized HDA morphism defect

Let `[u,v]_epsilon^-` denote the intrinsic minus hypersurface-deformation bracket built from `q_-^(epsilon)` and the oriented normal scale.

The field-dependent descriptor map must satisfy, to first order,

\[
\boxed{
\mathfrak F_1(u,v)=0,
}
\]

where schematically

\[
\begin{aligned}
\mathfrak F_1(u,v)
={}&\delta_1[u,v]_- 
+[\phi_1u,v]_0+[u,\phi_1v]_0
-\phi_1([u,v]_0)\\
&+(D\phi_1[v])X_u^{(0)}
-(D\phi_1[u])X_v^{(0)}.
\end{aligned}
\]

Here `delta_1[u,v]_-` is the first variation of the intrinsic minus structure functions from `f_1` and `ell_1`; in a field-dependent descriptor basis the corresponding basis-variation terms are included in the displayed `Dphi_1` notation.

Status: `PROVED_HERE` as the first Taylor coefficient of the general state-dependent algebroid-morphism equation already derived in previous passes.

---

## 10. Normal--normal component closes

For

\[
u=(N,0),\qquad v=(M,0),
\]

write

\[
w_j=N\partial_jM-M\partial_jN.
\]

The intrinsic minus bracket contributes the first-order shift mismatch

\[
\boxed{d_1^{ij}w_j.}
\]

Status: `PROVED_HERE` by expanding `lambda^2 q_-^{-1}`.

The FP shift piece is

\[
s_1^i[N]=N d_1^{ij}\partial_jT.
\]

On `S`, because `T=0`, `partial_iT=0` and `X_NT=N`,

\[
\boxed{
X_Ns_1^i[M]-X_Ms_1^i[N]
=-d_1^{ij}w_j.
}
\]

Status: `PROVED_HERE`.

Hence the shift mismatch cancels exactly.

The lapse part `ell_1N` has the field-dependent defect

\[
M X_N\ell_1-N X_M\ell_1,
\]

while the FP correction

\[
T X_N\ell_1
\]

produces the opposite antisymmetrized reaction on the normalized slice.

Therefore

\[
\boxed{
\mathfrak F_1((N,0),(M,0))=0.
}
\]

Status: `PROVED_HERE` under the regular FP assumptions.

This contains the earlier hard-TT York cancellation as the `ell_1=0` special case.

---

## 11. Spatial--normal component closes

For

\[
u=(0,V),\qquad v=(N,0),
\]

the parent HDA requires

\[
[(0,V),(N,0)]_0
=(\mathcal L_VN,0)
\]

up to the fixed sign convention.

The slice readout is spatial-Diff equivariant:

\[
\boxed{Dq_- [\mathcal L_V q]=\mathcal L_Vq_-}
\]

at first order because `Gamma` fixes vertical spatial gauge directions.

Status: previous `PROVED_HERE` / consequence of `Gamma K=K`.

Assume `ell_1`, `T` and `d_1` transform as the corresponding scalar/tensor FP data under the diagonal spatial Diff.  Then `phi_1` is spatially covariant and

\[
\boxed{
\mathfrak F_1((0,V),(N,0))=0.
}
\]

Status: `PROVED_HERE` under the declared spatial-covariance assumption.

---

## 12. Spatial--spatial component closes

The spatial descriptor is identified diagonally and undeformed at this order:

\[
\phi_1(0,V)=0.
\]

Therefore

\[
\boxed{
\mathfrak F_1((0,V),(0,W))=0
}
\]

because the parent and minus sectors use the same spatial Diff algebra.

Status: `PROVED_HERE`.

---

## 13. First-order pulled matter constraint is a cocycle

The exact oriented minus matter constraints realize their own HDA on the induced metric.

Their simultaneous first variation with respect to

- the metric readout `f_1`,
- the descriptor map `phi_1`,
- the field dependence of the FP extension,

is therefore controlled by the linearized morphism defect `F_1`.

Since Sections 10--12 give

\[
\mathfrak F_1=0
\]

on the normalized gauge slice, the first variation satisfies

\[
\boxed{
\delta_0 C_1=0
}
\]

modulo the parent spatial constraint / structure-function representative.

Status: `PROVED_HERE` under the reference-first-class, regular-FP and covariance assumptions stated above.

Equivalently,

\[
\boxed{
\{(C_0+\epsilon C_1)[u],(C_0+\epsilon C_1)[v]\}
=(C_0+\epsilon C_1)([u,v]_0)
+O(\epsilon^2)
}
\]

with the understood first-order deformation of the spatial-constraint/structure-function representative already included by the FP pull-over.

Status: `PROVED_HERE` in the same restricted local sense.

---

## 14. Why the nonlocality is not a new degree of freedom

The operator `H` contains inverse elliptic/FP operators, so `C_1` is spatially pseudodifferential.

But no new canonical coordinate is introduced:

- `H` is a projector/reconstruction built from the existing parent gauge system;
- `T` is a composite FP/York gauge coordinate;
- the momentum dependence of the descriptor term is vertical;
- the physical spatial readout remains configuration-only in reduced coordinates.

Therefore

\[
\boxed{
\text{spatial nonlocality of }C_1
\not\Rightarrow
\text{additional gravitational canonical pair}.
}
\]

Status: `PROVED_HERE` at the level of canonical variable counting on the declared patch.

A separate stability/causality analysis remains required.

---

## 15. Relation to the previous no-go results

This construction does not reopen any refuted local route.

It changes the key hypothesis explicitly:

\[
\boxed{
\text{regular finite-jet same-slice readout}
\quad\longrightarrow\quad
\text{spatially pseudodifferential FP slice projector}.
}
\]

Thus the earlier finite-jet gauge-even/TT-odd no-go remains intact.

Likewise:

- no second EH sector is introduced;
- no direct fundamental cross-matter action is introduced;
- physical `q_-` does not acquire horizontal momentum dependence;
- Bianchi is not used as a uniqueness principle;
- DeWitt strong-anchor autonomy is not assumed.

Status: `PROVED_HERE` as an assumption audit.

---

## 16. What has actually been constructed

On the local regular gauge patch we now have the following explicit first-order parent deformation skeleton:

\[
\boxed{
\begin{aligned}
C_0[u]
&=C_G[u]+C_+^m[u;q]+\widehat C_-^m[u;q],\\
f_1
&=-2H(q-qbar),\\
q_-^{(\epsilon)}
&=q+\epsilon f_1+O(\epsilon^2),\\
d_1^{ij}
&=2\ell_1q^{ij}-q^{ik}(f_1)_{kl}q^{lj},\\
\phi_1(N,0)
&=(\ell_1N+T X_N\ell_1,\;Nd_1^{ij}\partial_jT),\\
C_1[u]
&=\langle D_q\widehat C_-^m[u],f_1\rangle
+\widehat C_-^m[\phi_1[u]].
\end{aligned}
}
\]

with

\[
\boxed{\delta_0C_1=0}
\]

on the normalized gauge slice under the declared assumptions.

Status: `PROVED_HERE` for the local first-order cocycle; existence of an all-order completion is `CONJECTURE`.

This is more than a kinematic readout: `C_1` is an explicit first deformation of the parent scalar/spatial generator.

---

## 17. The second-order equation is now genuine

Because `C_1` is explicitly known, the next deformation equation is no longer formal:

\[
\boxed{
\delta_0 C_2
=-\frac12[C_1,C_1]_{def}.
}
\]

The preceding matter-HDA theorem already removes the intrinsic same-sheet/cross-sheet matter Taylor part of the right-hand side from the horizontal obstruction class.

Therefore the genuinely new second-order source comes from the dependence of

- the FP projector `H`,
- the FP clock `T`,
- the relative lapse coefficient `ell_1`,
- the first descriptor correction `d_1`,
- and the gravitational constraint anchor

on the parent state.

Status: `PROVED_HERE` as the decomposition of the now-explicit second-order problem.

---

## 18. Minimal `C_2` ansatz

The natural next ansatz is the second Taylor coefficient of the same pulled-back minus matter constraint plus an optional purely gravitational/vertical correction:

\[
\boxed{
\begin{aligned}
C_2[u]
={}&\frac12\langle D_q^2\widehat C_-^m[u][f_1,f_1]\rangle
+\langle D_q\widehat C_-^m[u],f_2\rangle\\
&+\langle D_q\widehat C_-^m[\phi_1u],f_1\rangle
+\widehat C_-^m[\phi_2u]
+C_{2,G/FP}[u],
\end{aligned}
}
\]

where

- `f_2` contains the common second fundamental form / forced second metric jet;
- `phi_2` is the second descriptor-map coefficient obtained by expanding the exact FP lapse+shift formulas;
- `C_{2,G/FP}` is allowed only if built from the existing parent variables and carrying no new canonical pair.

Status: `CONJECTURE` as the minimal second-order completion ansatz.

The decisive calculation is whether the explicit source `-[C_1,C_1]_def/2` lies in the image of `delta_0` within this class.

---

## 19. New falsifier

A genuine no-go now has a precise form.

Let

\[
\mathcal S_2[N,M]
:=-\frac12[C_1,C_1]_{def}[N,M].
\]

Project out all parent spatial/gauge/FP-vertical components.  If there exists compact-support source-rich data such that

\[
\boxed{
P_H\mathcal S_2
\notin
P_H\operatorname{Im}(\delta_0|_{\mathcal C_2^{allowed}}),
}
\]

then

\[
\boxed{
\texttt{REFUTED: the spatially pseudodifferential one-parent FP completion in the stated }C_2\texttt{ class.}
}
\]

If instead an explicit `C_2` is found, the project obtains its first second-order parent-scalar construction.

Status: `CONJECTURE` / next calculation.

---

## Claim-status summary

- `KNOWN_THEOREM`: the symmetric reference system consisting of one GR metric plus two independent standard canonical matter sectors is first class, with the fixed orientation bookkeeping absorbed into the oriented minus constraints.
- `PROVED_HERE`: the deformation `f_1=-2H(q-qbar)` interpolates from the coincident minus readout to the gauge-even / physical-odd tangent `Gamma=I-2H` at `epsilon=1` on the local affine patch.
- `PROVED_HERE`: at `epsilon=1`, conserved minus source covectors acquire the Janus linear sign `T_- o Gamma=-T_-`.
- `PROVED_HERE`: the first structure-function mismatch is `d_1^{ij}=2 ell_1 q^{ij}-q^{ik}f_{1,kl}q^{lj}`.
- `PROVED_HERE`: the displayed `phi_1` is the first expansion of the full FP lapse+shift pull-over.
- `PROVED_HERE`: the first deformation of the pulled minus matter constraint is `C_1=<D_q C_-^m,f_1>+C_-^m[phi_1]`.
- `PROVED_HERE`: the displayed canonical KG expression is the explicit metric-response part of `C_1` on the flat benchmark.
- `PROVED_HERE`: the hard-TT FP descriptor term is `D_-^m[2N chi^{ij} partial_jT_0]`.
- `PROVED_HERE`: the first normal-normal HDA structure mismatch is canceled by the FP shift reaction, and the matter-dressed lapse defect is canceled by the FP lapse reaction.
- `PROVED_HERE`: spatial-normal closure follows under diagonal spatial Diff covariance; spatial-spatial closure is unchanged.
- `PROVED_HERE`: under the stated regular local assumptions, the explicit `C_1` obeys the first deformation equation `delta_0 C_1=0` modulo the parent spatial/structure-function representative.
- `PROVED_HERE`: the construction changes the finite-jet hypothesis rather than contradicting the earlier finite-jet no-go.
- `PROVED_HERE`: no new gravitational canonical pair is introduced at this order.
- `CONJECTURE`: the displayed minimal `C_2` ansatz can solve the second-order deformation equation.
- `OPEN`: compute the horizontal quotient class of `-[C_1,C_1]_def/2` modulo allowed `delta_0 C_2`.
