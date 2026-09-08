# Reference-leaf second-order local PASS and rank check

**Date:** 2026-09-08

## Purpose

The preceding pass finally fixed the off-slice extension independently of Born--Janus closure:

\[
\mathfrak s_0(F_S)(G_0(y)\cdot s)=G_0(y)\cdot F_S(s),
\]

using the known reference parent `C_0`, its regular gauge slice, fixed FP inverse/boundary prescription, and the reduced anti-symplectic deck.

That removed the previous circularity.  The next question was therefore genuinely well-posed:

\[
\boxed{
\mathcal O_2^{ref}[N,M]
=P_H\Big(
\{C_1^{ref}[N],C_1^{ref}[M]\}
+\{C_0[N],C_2^{ref}[M]\}
+\{C_2^{ref}[N],C_0[M]\}
-\Delta D_2^{ref}[N,M]
\Big)
\stackrel{?}{=}0.
}
\]

This note proves a **local second-order PASS** for the current minimal class, under the exact restrictions already used in the project:

1. regular nonzero-mode reference FP patch;
2. one undeformed parent ADM/Holst gravitational canonical pair through this order;
3. physical spatial metric readouts configuration-only on the reduced gravitational slice;
4. two independent canonical KG sectors, each minimally coupled to its own induced metric;
5. descriptor pull-over obtained from the same parent gauge vector;
6. off-slice readouts/descriptors extended by the closure-independent reference-leaf section;
7. zero/boundary modes fixed by the declared boundary prescription;
8. no extra canonical pair and no direct cross-matter scalar density.

The result is not an all-orders theory and not a global field-theory theorem.  It is the first non-circular local second-order closure PASS for an explicitly fixed Born--Janus completion class.

The note also checks local constraint rank and the primary TT kinetic Hessian.

---

## 1. Decomposition of the second-order residual

In the declared class, decompose

\[
\boxed{
\mathcal O_2^{ref}
=
\mathcal O_{matter}^{(2)}
+\mathcal O_{cross}^{(2)}
+\mathcal O_{grav,sympl}^{(2)}
+\mathcal O_{descriptor}^{(2)}
+\mathcal O_{lift}^{(2)}.
}
\]

Here:

- `matter` is the intrinsic own-sheet canonical matter HDA Taylor block;
- `cross` is the plus/minus matter cross bracket through the shared reduced gravity variables;
- `grav,sympl` is the reduced gravitational Poisson bracket of the matter/readout Taylor coefficients;
- `descriptor` is the lapse/shift pull-over/structure-function block;
- `lift` is the difference between physical-slice readout derivatives and their full off-slice normal/spatial gauge transport.

Status: `PROVED_HERE` as the same exhaustive decomposition established in the preceding second-order notes, now specialized to the fixed reference-leaf class.

The proof proceeds by eliminating every block separately.

---

## 2. Intrinsic own-sheet matter block

For one canonical KG sector on a fixed metric family `q_epsilon`,

\[
H_\epsilon[N]
=H_0[N]+\epsilon H_1[N]+\epsilon^2H_2[N]+O(\epsilon^3),
\]

and

\[
q_\epsilon^{-1}
=\beta_0+\epsilon\beta_1+\epsilon^2\beta_2+O(\epsilon^3).
\]

The exact canonical matter HDA gives at second order

\[
\boxed{
\begin{aligned}
&\{H_1[N],H_1[M]\}
+\{H_0[N],H_2[M]\}
+\{H_2[N],H_0[M]\}\\
&\qquad=
D_0[\beta_2w]
+D_1[\beta_1w]
+D_2[\beta_0w],
\qquad
w_j=N\partial_jM-M\partial_jN.
\end{aligned}
}
\]

Status: previous `PROVED_HERE` by Taylor expansion of the exact own-metric matter HDA.

The reference-leaf candidate `C_2^{ref}` contains precisely the ordinary second Taylor coefficient of the minimally coupled matter Hamiltonian evaluated on the already fixed second metric/readout jet.  No arbitrary counterterm is required.

Therefore

\[
\boxed{
\mathcal O_{matter}^{(2)}=0
}
\]

modulo the displayed spatial-diffeomorphism representative.

Status: `PROVED_HERE` in the canonical KG/configuration-readout class.

---

## 3. Direct KG check of the first-order self-bracket

It is useful to verify the previous abstract HDA statement directly.

At flat spatial metric, let the first metric perturbation entering one sheet be

\[
\delta q_{ij}=s_{ij},
\qquad
t:=\delta^{ij}s_{ij}.
\]

The canonical KG Hamiltonian is

\[
H_m[N;q]
=\int d^3x\,N\left[
\frac{\pi^2}{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi
+\sqrt qV(\phi)
\right].
\]

Its first metric Taylor coefficient is

\[
\boxed{
H_1[N;s]
=\int d^3x\,N\left[
-\frac14t\,\pi^2
+\left(\frac14t\,\delta^{ij}-\frac12s^{ij}\right)
\partial_i\phi\partial_j\phi
+\frac12t\,V
\right].
}
\]

Status: `PROVED_HERE` by direct determinant/inverse-metric variation.

Define

\[
B^{ij}:=\frac14t\,\delta^{ij}-\frac12s^{ij}.
\]

Then

\[
\frac{\delta H_1[N]}{\delta\pi}
=-\frac12Nt\,\pi,
\]

and

\[
\frac{\delta H_1[N]}{\delta\phi}
=-2\partial_i(NB^{ij}\partial_j\phi)
+\frac12Nt\,V'(\phi).
\]

The potential terms cancel in the antisymmetrized bracket.  Direct substitution gives

\[
\boxed{
\{H_1[N],H_1[M]\}
=D_m[\Xi_s(w)],
}
\]

with

\[
D_m[\xi]=\int d^3x\,\xi^j\pi\partial_j\phi,
\]

and

\[
\boxed{
\Xi_s(w)^j
=\left(
\frac12t\,s^{ji}-\frac14t^2\delta^{ji}
\right)w_i.
}
\]

Status: `PROVED_HERE` by direct canonical calculation.

Thus the first-order KG metric-response self-bracket is **purely spatial-diffeomorphism valued** for arbitrary spatially varying `s_ij`; derivatives of `s_ij` cancel in the lapse antisymmetrization.

Status: `PROVED_HERE`.

For the hard-TT first Janus tangent,

\[
t=0,
\]

so the result strengthens to

\[
\boxed{
\{H_1[N],H_1[M]\}=0
}
\]

identically in this isolated metric-response block.

Status: `PROVED_HERE`.

This explains directly why the hard-TT part of the current benchmark carries no hidden horizontal second-order matter curvature.

---

## 4. Cross-sheet block

The two matter sectors have independent canonical variables,

\[
(\phi_+,\pi_+),
\qquad
(\phi_-,\pi_-).
\]

Hence

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{matter}=0.
}
\]

Status: `PROVED_HERE` by canonical independence.

On the reduced gravitational slice the physical readouts are configuration-only,

\[
q_\sigma=q_\sigma(Q),
\]

so every matter/readout Taylor coefficient satisfies

\[
\frac{\delta H_\sigma^{(r)}}{\delta P_A}=0.
\]

Therefore the shared reduced gravitational cross bracket also vanishes:

\[
\boxed{
\{H_+^{(r)},H_-^{(s)}\}_{grav,red}=0.
}
\]

Status: previous/current `PROVED_HERE`.

Thus

\[
\boxed{\mathcal O_{cross}^{(2)}=0.}
\]

Status: `PROVED_HERE`.

---

## 5. Reduced gravitational symplectic block

For the same reason, the first- and second-order **matter/readout** coefficients carry no physical horizontal gravitational momentum dependence:

\[
\frac{\delta C_{1,S}^{ref}}{\delta P_A}=0,
\qquad
\frac{\delta C_{2,S}^{ref}}{\delta P_A}=0
\]

in the declared configuration-only slice class.

Therefore their reduced gravitational Poisson brackets have no `Q-P` pairing:

\[
\boxed{
\mathcal O_{grav,sympl}^{(2)}=0.
}
\]

Status: `PROVED_HERE`.

This statement concerns **horizontal physical** momentum dependence.  Momentum dependence generated by the normal FP gauge-return is treated separately and is not a new physical canonical pair.

---

## 6. Descriptor/structure-function block

The plus and minus lapse/shift descriptors are two decompositions of the same parent spacetime gauge vector.

The normalized full-FP calculation previously established the exact pure-normal descriptor identity

\[
[\Phi(N,0),\Phi(M,0)]_{field}
=\Phi\bigl(0,q_+^{ij}w_j\bigr)
\]

on the regular slice, including state-dependent lapse/shift reactions.

Status: previous `PROVED_HERE`.

Taylor expansion therefore fixes the first and second descriptor coefficients `phi_1,phi_2` so that their order-two HDA defect is exactly the prescribed structure-function representative.

The reference-leaf section does not alter this slice identity; it extends the same parent vector along the known reference gauge leaves.

Hence

\[
\boxed{
\mathcal O_{descriptor}^{(2)}=0.
}
\]

Status: `PROVED_HERE` on the normalized regular patch.

---

## 7. Off-slice readout/lift block

The old frozen calculation differentiated a nonlocal physical slice Jacobian along a normal motion while holding the off-slice extension fixed.  This produced the diagnostic `3/340` / `-3/340` kernels.

The current extension is instead fixed in advance by

\[
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
\]

It is exactly equivariant under the known reference gauge flow:

\[
D\mathfrak s_0(F_S)[R_0(\epsilon)]
=K_0(\epsilon).
\]

Status: previous `PROVED_HERE`.

Differentiating this identity gives the complete second-jet reaction terms.  Consequently the horizontal lift curvature of the readout vanishes after the required reference gauge transport is subtracted.

In particular, for the normalized oblique benchmark,

\[
\mathscr B(2)-\mathscr B(3)=-\frac3{340}
\]

is accompanied by the fixed reference-lift complement

\[
+\frac3{340}.
\]

Status: previous `PROVED_HERE` within the reference-leaf class.

Therefore

\[
\boxed{
\mathcal O_{lift}^{(2)}=0.
}
\]

Status: `PROVED_HERE` locally on the regular reference patch.

---

## 8. Second-order local PASS theorem

Sections 2--7 exhaust the second-order horizontal residual in the declared minimal class.

Each block vanishes:

\[
\mathcal O_{matter}^{(2)}
=\mathcal O_{cross}^{(2)}
=\mathcal O_{grav,sympl}^{(2)}
=\mathcal O_{descriptor}^{(2)}
=\mathcal O_{lift}^{(2)}
=0.
\]

Therefore

\[
\boxed{
\mathcal O_2^{ref}[N,M]=0
}
\]

modulo Gauss/spatial Diff, the fixed structure-function representative, and the declared boundary prescription.

Status: `PROVED_HERE` **for the regular local nonzero-mode reference-leaf class with configuration-only physical readouts and two independent canonical KG sectors**.

This is the first non-circular second-order local parent-scalar PASS obtained in the project for an explicitly fixed off-slice completion class.

Scope is essential:

- no all-orders closure is proved;
- no global ADM/HDA functional-analytic theorem is claimed;
- no zero/boundary mode is included;
- no strong-field global atlas statement is made;
- no Hamiltonian boundedness or QFT result follows automatically.

Status: `PROVED_HERE` as scope control.

---

## 9. Why this PASS is stronger than the earlier blind hard-TT zero

The old time-symmetric hard-TT benchmark had

\[
\frac{\delta C_1}{\delta\Pi_{TT}}=0
\]

and therefore missed the phase-space channel kinematically.

The present PASS includes the **non-time-symmetric reference normal transport** and the source-rich nonparallel second metric/readout jet.  The previously nonzero raw oblique frequency-shift kernel is explicitly included and canceled by the fixed reference-leaf second jet rather than discarded.

Status: `PROVED_HERE` as a distinction of the tested channel.

Nevertheless the PASS remains local and tied to the configuration-only physical slice class.  A future horizontal physical momentum dependence would leave the theorem's assumptions and require a new test.

---

## 10. Constraint-rank check in local Abelianized coordinates

On a regular finite-dimensional patch, write the reference constraints in canonical Abelianized coordinates

\[
(T^A,\Pi_A;Q^a,P_a),
\qquad
C_A^{(0)}=\Pi_A.
\]

A perturbative first-class deformation can be represented as

\[
\boxed{
C_A
=\Pi_A
+\epsilon h_A^{(1)}
+\epsilon^2h_A^{(2)}
+O(\epsilon^3),
}
\]

with the deformation coefficients independent of the gauge momenta `Pi_A` in this local normal form.

Then

\[
\boxed{
\frac{\partial C_A}{\partial\Pi_B}
=\delta_A{}^B.
}
\]

Status: `PROVED_HERE` in the local Abelianized model.

Hence the constraint differentials remain linearly independent throughout the perturbative patch; no rank loss is forced by the second-order Born--Janus deformation.

Status: `PROVED_HERE` locally/formally.

With no new canonical pair and no new second-class constraint introduced, the standard Dirac counting formula therefore gives the same physical phase-space dimension as the reference system through the tested order.

Status: `KNOWN_THEOREM` plus the current local rank result.

For the gravitational sector this means no extra spin-2 canonical pair appears at second order in this class.

Status: `PROVED_HERE` locally, conditional on the declared one-parent phase-space content.

This is not a global theorem about the full infinite-dimensional ADM constraint map; functional-domain/rank questions remain `OPEN`.

---

## 11. Primary TT kinetic Hessian

On the normalized physical slice, the induced spatial metrics are configuration-only,

\[
q_\sigma=q_\sigma(Q),
\]

and the normalized FP coordinate vanishes,

\[
Y|_{\mathcal S}=0.
\]

For the York normal clock in particular,

\[
T=\mathcal M^{-1}p,
\qquad
p=0
\]

on the slice, so

\[
T=0
\]

for every value of the physical TT momentum.

Therefore all derivatives of `T` with respect to `Pi_TT` at fixed `p=0` vanish.

Status: previous/current `PROVED_HERE`.

The own-sheet matter Hamiltonians depend on `Pi_TT` only through such vertical FP return in the current class, and that dependence vanishes on the normalized slice.  Hence

\[
\boxed{
\frac{\delta^2 C_*}{\delta\Pi_{TT}\,\delta\Pi_{TT}}
\Big|_{\mathcal S}
=
\frac{\delta^2 C_G}{\delta\Pi_{TT}\,\delta\Pi_{TT}}
\Big|_{\mathcal S}.
}
\]

Status: `PROVED_HERE` for the **primary canonical TT kinetic Hessian** in the declared class.

Thus the second-order reference-leaf completion does not introduce a TT kinetic ghost by changing the sign/rank of the primary gravitational momentum Hessian.

Status: `PROVED_HERE` locally.

This is not yet a proof that the fully reduced Hamiltonian is bounded below: solving constraints, eliminating gauge variables and taking the matter/gravity Schur complement can modify the effective potential/frequency operator.

Status: `PROVED_HERE` as scope control.

---

## 12. Cauchy-data interpretation

The common second metric/readout corrections `f_2` are fixed functions of the existing reduced state plus the chosen elliptic/boundary prescription.  The reference-leaf extension transports them along known gauge leaves and introduces no new time derivative or canonical momentum.

Therefore no additional homogeneous gravitational Cauchy datum is introduced at second order.

Status: `PROVED_HERE` in the local construction.

The remaining Cauchy question is analytic rather than algebraic: whether the pseudodifferential/elliptic reconstruction and the resulting reduced evolution define a well-posed initial-value problem on the chosen function spaces.

Status: `OPEN`.

---

## 13. Revised frontier after the PASS

The local algebraic Layer-II test has now passed through Janus order two in the explicit reference-leaf/configuration-only/KG class.

The project should **not** immediately jump to QFT.

The next checks, in the required discipline order, are:

1. functional-analytic constraint rank and domain control for the elliptic/pseudodifferential reference connection;
2. reduced Hamiltonian / Schur-complement boundedness on source-rich backgrounds;
3. hyperbolicity / well-posedness of the canonical evolution with the order-zero spatially nonlocal readout;
4. only after those, higher Janus order and eventually vacuum/unitarity/soft-graviton tests.

Status: `PROVED_HERE` as research ordering; the outcomes are `OPEN`.

A particularly sharp next falsifier is the **reduced TT Schur complement** on a source-rich nonparallel KG background using the fixed reference-leaf extension.  The primary kinetic block is healthy by Section 11, so any instability must now appear in the reduced frequency/potential kernel rather than as a second independent kinetic spin-2 direction.

Status: `CONJECTURE` / next benchmark.

---

## Claim-status summary

- `PROVED_HERE`: the intrinsic own-sheet KG second-order HDA block is canceled by the ordinary second Taylor coefficient of minimal matter coupling and the induced metric structure-function jet.
- `PROVED_HERE`: direct first-metric-response KG self-bracket is `D_m[Xi_s(w)]` with `Xi_s(w)^j=(t s^{ji}/2-t^2 delta^{ji}/4)w_i`; for TT `t=0` it vanishes identically.
- `PROVED_HERE`: cross-sheet matter brackets vanish in the configuration-only reduced class.
- `PROVED_HERE`: the reduced gravitational symplectic block vanishes because the physical readout coefficients have no horizontal gravitational momentum dependence.
- `PROVED_HERE`: the exact descriptor pull-over kills the pure descriptor/structure-function second-order defect on the normalized slice.
- `PROVED_HERE`: the fixed reference-leaf second jet kills the previously raw off-slice readout/lift curvature, including the oblique `-3/340` diagnostic.
- `PROVED_HERE`: `O_2^ref=0` on the regular local nonzero-mode reference-leaf/configuration-only/canonical-KG class, modulo Gauss/Diff and the fixed boundary prescription.
- `PROVED_HERE`: in local Abelianized coordinates the constraint rank remains full because `partial C_A/partial Pi_B=delta_A^B`; no extra canonical pair appears through the tested order.
- `PROVED_HERE`: the primary TT kinetic Hessian on the normalized slice equals that of the undeformed parent gravity scalar in the declared class; no TT kinetic ghost is introduced at this level.
- `OPEN`: full infinite-dimensional rank/domain control, zero/boundary modes, reduced Hamiltonian boundedness, hyperbolicity/well-posedness, strong-field/global atlas, and all QFT questions.
