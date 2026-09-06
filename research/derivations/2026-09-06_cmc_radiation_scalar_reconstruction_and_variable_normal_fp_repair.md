# CMC radiation scalar reconstruction and variable-normal FP repair

**Date:** 2026-09-06

## Purpose

The previous pass tried to use radiation pressure as a direct selector of the spatial-volume parity of a bare pointwise sheet map.  That argument is too strong once the normal/lapse pull-over `Phi_z` is state-dependent.

The correct parent variation contains two terms:

\[
\boxed{
D_z C_m^-[\Phi_z u,g_-[z]][\delta z]
=
\left(Dg_-\right)^\dagger T_-[\delta z]
+
C_m^-[(D_z\Phi_z[\delta z])u].
}
\]

The second `descriptor-reaction` term is generally source-visible because the individual matter Hamiltonian/momentum densities do not vanish.  Therefore spatial metric parity alone does not determine the full scalar source sign.

This pass then performs the promised linear CMC/spatial-harmonic scalar benchmark with two independent radiation sectors.  The result is a restricted but genuine PASS:

- all scalar gravitational variables are elliptically reconstructed from matter difference data;
- there is no independent scalar graviton pair;
- a fully odd scalar spacetime metric tangent fixes a nontrivial relative-normal perturbation;
- neither bare pointwise DeWitt inversion branch gives that scalar normal perturbation;
- nevertheless a generalized full-FP tilt repairs the normal-normal HDA structure function on the time-symmetric gauge slice for an arbitrary configuration-dependent normal scale.

Thus the hard DeWitt inversion should not be extended unchanged to the constrained scalar block.

---

## 1. Scope correction to the previous radiation sign selector

For a matter sector whose intrinsic generator is linear in its descriptor,

\[
C_m^-[u_-;g_-,\psi_-],
\qquad
u_- = \Phi_z u,
\]

the parent gravitational variation at fixed parent descriptor `u` is

\[
\begin{aligned}
D_z\big(C_m^-[\Phi_z u;g_-[z],\psi_-]\big)[\delta z]
&=
D_g C_m^-[\Phi_z u]\,[Dg_-[\delta z]]\\
&\quad+
C_m^-[(D_z\Phi_z[\delta z])u].
\end{aligned}
\]

The first term is the usual stress/readout chain rule.  The second is present whenever the relative normal/lapse/shift map depends on the gravitational state.

Status: `PROVED_HERE` by the ordinary chain rule and linearity of the canonical generator in the descriptor.

Therefore the earlier inference

\[
\text{radiation pressure}\Rightarrow \gamma_V=-1
\]

from the spatial metric term alone is valid only in a frozen-descriptor subcase where

\[
D_z\Phi_z[\delta z]=0
\]

for the tested variation.

Verdict:

\[
\boxed{
\texttt{REFUTED: spatial-volume parity alone universally fixes the full radiation source sign when the normal pull-over is state-dependent.}
}
\]

The special frozen-descriptor pressure witness remains valid in its restricted class.

---

## 2. Linear scalar benchmark and conventions

Work on a flat, time-symmetric parent slice with nonzero spatial Fourier modes and boundary conditions that make `Delta^{-1}` unique.

Use the scalar spatial metric decomposition

\[
\boxed{
h_{ij}=2\psi\,\delta_{ij}+2\partial_i\partial_jE.
}
\]

Use the spatial harmonic gauge functional

\[
L_i(h)
:=\partial^jh_{ij}-\frac12\partial_i h.
\]

Then

\[
L_i(h)=\partial_i(\Delta E-\psi).
\]

On nonzero modes the gauge condition `L_i(h)=0` gives

\[
\boxed{\Delta E=\psi.}
\]

Status: `PROVED_HERE`.

The trace is therefore

\[
\boxed{h=6\psi+2\Delta E=8\psi.}
\]

---

## 3. Linear Hamiltonian constraint

At `K_{ij}=0` background, the ADM Hamiltonian constraint is

\[
R^{(1)}=16\pi G\,\delta\rho_D,
\]

where the one-parent difference-source benchmark is

\[
\boxed{\delta\rho_D:=\delta\rho_+-\delta\rho_-.}
\]

For the scalar decomposition,

\[
R^{(1)}
=\partial_i\partial_jh^{ij}-\Delta h
=-4\Delta\psi.
\]

Hence

\[
\boxed{\Delta\psi=-4\pi G\,\delta\rho_D.}
\]

Status: `PROVED_HERE` under the declared one-parent linear difference-source benchmark.

Thus `psi` is elliptically determined by matter; it is not independent Cauchy data.

---

## 4. Linear momentum constraint

Impose CMC at the time-symmetric background,

\[
K=0.
\]

Write the scalar traceless extrinsic-curvature component as

\[
\boxed{
K_{ij}^{S}
=
\left(\partial_i\partial_j-\frac13\delta_{ij}\Delta\right)\kappa.
}
\]

Let the scalar matter momentum difference be

\[
\delta j_D^i=\partial^iJ_D.
\]

The linear momentum constraint

\[
\partial_jK^{ij}=8\pi G\,\delta j_D^i
\]

gives

\[
\frac23\partial^i\Delta\kappa
=8\pi G\partial^iJ_D.
\]

Therefore

\[
\boxed{
\Delta\kappa=12\pi G\,J_D.
}
\]

Status: `PROVED_HERE` on nonzero modes.

Again the scalar momentum is fixed by matter; there is no independent scalar gravitational momentum datum.

---

## 5. CMC lapse preservation

The standard CMC lapse equation at a time-symmetric flat point is

\[
\Delta\alpha
=4\pi G\,(\delta\rho_D+\delta S_D),
\]

where `N_+=1+alpha` and

\[
S=q^{ij}T_{ij}.
\]

Status: `KNOWN_THEOREM` / standard linearized ADM CMC gauge-preservation equation, with the overall sign tied to the stated ADM convention.

For radiation

\[
p=\rho/3,
\qquad
S=3p=\rho,
\]

hence

\[
\boxed{
\Delta\alpha=8\pi G\,\delta\rho_D.
}
\]

Combining with

\[
\Delta\psi=-4\pi G\,\delta\rho_D
\]

gives

\[
\boxed{\alpha=-2\psi}
\]

for the declared boundary prescription.

Status: `PROVED_HERE` within this linear CMC radiation benchmark.

---

## 6. Spatial-harmonic shift preservation

Using the convention

\[
\dot q_{ij}=2NK_{ij}+\mathcal L_\beta q_{ij},
\]

preservation of

\[
L_i(h)=0
\]

gives at the flat point

\[
0=2L_i(K)+\Delta\beta_i.
\]

For the scalar traceless `K_ij` above,

\[
L_i(K)=\frac23\partial_i\Delta\kappa.
\]

Therefore

\[
\boxed{
\beta_i=-\frac43\partial_i\kappa
}
\]

up to the declared zero/boundary modes.

Status: `PROVED_HERE` in the stated sign convention.

The sign flips if the opposite convention for `K_ij` is adopted; the absence of an independent scalar shift datum does not.

---

## 7. Scalar gravitational DOF count on the benchmark

The scalar gravitational variables are now:

\[
\psi= -4\pi G\Delta^{-1}\delta\rho_D,
\]

\[
E=\Delta^{-1}\psi,
\]

\[
\kappa=12\pi G\Delta^{-1}J_D,
\]

\[
\alpha=-2\psi,
\]

\[
\beta_i=-\frac43\partial_i\kappa.
\]

With the boundary/zero modes fixed, every scalar metric/momentum/lapse/shift quantity is a functional of matter data.

Therefore

\[
\boxed{
\text{no independent scalar gravitational canonical pair appears at linear order.}
}
\]

Status: `PROVED_HERE` for this time-symmetric CMC/spatial-harmonic nonzero-mode benchmark.

This is a real Layer-II scalar linear PASS, but not yet nonlinear closure.

---

## 8. Required relative-normal perturbation for a fully odd scalar spacetime tangent

Let the plus signed lapse be

\[
N_+=1+\alpha.
\]

Choose the opposite-normal background on the minus sheet and write

\[
N_-=-1+\alpha_-.
\]

Let the relative normal coefficient be

\[
\boxed{a=-1+A}
\]

with `A` first order.

The same-vector descriptor relation is

\[
N_-=a^{-1}N_+.
\]

Since

\[
a^{-1}=-1-A+O(A^2),
\]

we obtain

\[
N_-=-1-\alpha-A+O(2).
\]

Hence

\[
\boxed{\alpha_-=-\alpha-A.}
\]

Status: `PROVED_HERE`.

The Lorentzian metric component is

\[
g_{00}=-N^2
\]

on the zero-shift instantaneous slice.

Thus

\[
\delta g^+_{00}=-2\alpha,
\qquad
\delta g^-_{00}=+2\alpha_-.
\]

A fully odd scalar horizontal metric tangent requires

\[
\delta g^-_{00}=-\delta g^+_{00},
\]

so

\[
\alpha_-=\alpha.
\]

Combining with the descriptor relation gives

\[
\boxed{A=-2\alpha.}
\]

For radiation in CMC gauge,

\[
\alpha=-2\psi,
\]

therefore

\[
\boxed{A=4\psi.}
\]

Status: `PROVED_HERE` under the stated gauge and odd-full-scalar-tangent target.

This fixes the **linear scalar normal response**; it is not an independent field.

---

## 9. The two bare pointwise DeWitt anchors fail this scalar normal test

### Full inversion branch

For a linear spatial reflection

\[
q_-=I-h+O(h^2),
\]

the spatial determinant ratio is

\[
J_3
=\sqrt{\frac{\det q_-}{\det q_+}}
=1-\operatorname{tr}h+O(h^2).
\]

On the spatial-harmonic scalar slice,

\[
\operatorname{tr}h=8\psi.
\]

The pointwise DeWitt-conformal anti-cotangent anchor gave

\[
a=-J_3^{-1}.
\]

Hence

\[
\boxed{
a=-1-8\psi+O(\psi^2),}
\]

so

\[
\boxed{A_{full}=-8\psi.}
\]

But the fully odd CMC radiation scalar tangent requires

\[
\boxed{A_{scalar}=+4\psi.}
\]

Therefore the full-inversion hard anchor does not extend unchanged to this constrained scalar direction.

Status: `PROVED_HERE` on the benchmark.

### Unimodular branch

The pointwise unimodular inversion has

\[
a=-1,
\]

so

\[
\boxed{A_{uni}=0,}
\]

again incompatible with

\[
A_{scalar}=4\psi
\]

for generic nonzero radiation source.

Status: `PROVED_HERE`.

Thus:

\[
\boxed{
\texttt{REFUTED: either bare pointwise DeWitt normal anchor can be extended unchanged to the full constrained CMC radiation scalar readout.}
}
\]

This does **not** refute the hard TT DeWitt results, because the constrained scalar directions are not independent graviton configuration directions.

---

## 10. Why the mismatch is geometrically acceptable

The anti-cotangent DeWitt anchor was derived by demanding kinetic compatibility for arbitrary physical momenta in the corresponding configuration direction.

The scalar CMC sector above has no arbitrary gravitational scalar momentum:

\[
\kappa=12\pi G\Delta^{-1}J_D.
\]

Therefore the hypothesis used to force the DeWitt conformal anchor is absent in this constrained scalar block.

The scalar normal factor may be reconstructed from the constraint/gauge equations without contradicting the hard physical-graviton isometry.

Status: `PROVED_HERE` as a logical scope distinction.

---

## 11. Generalized HDA repair for variable normal magnitude

The earlier exact gauge-slice repair assumed

\[
a=\eta=\pm1.
\]

Now allow a nonzero state-dependent scalar

\[
a[z].
\]

Define

\[
\lambda:=a^{-1}.
\]

For two pure-normal descriptors, the intrinsic minus HDA shift carries

\[
\lambda^2 q_-^{ij}w_j,
\qquad
w_j:=N\partial_jM-M\partial_jN.
\]

Define the generalized structure-function mismatch

\[
\boxed{
\mathcal D_a^{ij}
:=\lambda^2q_-^{ij}-q_+^{ij}.
}
\]

Let `T` be the full FP-normalized scalar gauge coordinate satisfying on the gauge slice

\[
T=0,
\qquad
\{T,C[N]\}=N.
\]

Choose the relative tilt

\[
\boxed{
b^i=-a\,\mathcal D_a^{ij}\partial_jT.}
\]

Then the exact same-vector descriptor map becomes

\[
\boxed{
N_-=\lambda N,
\qquad
V_-^i=V^i+N\mathcal D_a^{ij}\partial_jT.
}
\]

Status: `PROVED_HERE` by substitution into

\[
V_-=V-a^{-1}Nb.
\]

---

## 12. Normal-normal HDA cancellation on the time-symmetric slice

On the gauge slice,

\[
T=0,
\qquad
\partial_iT=0,
\]

so the instantaneous shift correction vanishes.

The intrinsic minus normal-normal bracket gives

\[
\lambda^2q_-^{ij}w_j
=
(q_+^{ij}+\mathcal D_a^{ij})w_j.
\]

The state derivative of the shift correction gives

\[
X_N\left(M\mathcal D_a^{ij}\partial_jT\right)
-X_M\left(N\mathcal D_a^{ij}\partial_jT\right)
\]

and all terms containing `partial T` vanish on the slice.  Exact FP normalization leaves

\[
M\mathcal D_a^{ij}\partial_jN
-N\mathcal D_a^{ij}\partial_jM
=-\mathcal D_a^{ij}w_j.
\]

Therefore

\[
\boxed{
(q_+^{ij}+\mathcal D_a^{ij})w_j
-\mathcal D_a^{ij}w_j
=q_+^{ij}w_j.
}
\]

Status: `PROVED_HERE`.

There is in addition a possible field-dependent **lapse** correction

\[
M X_N\lambda-NX_M\lambda.
\]

On the present time-symmetric witness, if `lambda` is configuration-only in the gravitational variables,

\[
X_Nq_{ij}=2NK_{ij}=0,
\]

so

\[
X_N\lambda=0
\]

and this lapse defect vanishes.

Status: `PROVED_HERE` under the time-symmetric/configuration-only-normal-scale assumptions.

Hence an arbitrary configuration-dependent scalar normal scale is compatible with the normal-normal descriptor structure function on this slice once the tilt uses `D_a` rather than the older `q_-^{-1}-q_+^{-1}`.

---

## 13. Linear value of the generalized mismatch on the radiation scalar solution

Take

\[
q_+=I+h,
\qquad
q_-=I-h
\]

on the gauge-fixed scalar horizontal tangent.

With

\[
a=-1+A,
\qquad
\lambda^2=1+2A+O(2),
\]

we have

\[
q_-^{-1}=I+h+O(2),
\qquad
q_+^{-1}=I-h+O(2).
\]

Therefore

\[
\boxed{
\mathcal D_a
=2h+2A I+O(2).
}
\]

For the CMC radiation odd-metric condition

\[
A=4\psi,
\]

and

\[
h_{ij}=2\psi\delta_{ij}+2\partial_i\partial_jE,
\qquad
\Delta E=\psi,
\]

this gives

\[
\boxed{
(\mathcal D_a)_{ij}
=12\psi\,\delta_{ij}
+4\partial_i\partial_jE
+O(2).
}
\]

Status: `PROVED_HERE`.

The instantaneous tilt is zero on `T=0`, but its state derivative is nonzero and carries exactly this structure-function mismatch into the descriptor reaction.

---

## 14. What has actually passed

Under the declared restricted benchmark:

- flat neutral/time-symmetric background;
- nonzero spatial modes with fixed elliptic boundary prescription;
- two independent radiation sectors entering through the linear difference combinations `delta rho_D`, `J_D`;
- CMC + spatial harmonic gauge;
- horizontal scalar spatial reflection `q_-^{(1)}=-q_+^{(1)}`;
- opposite normal at the symmetric point;
- scalar normal perturbation chosen from the full odd-spacetime-metric condition;
- full FP-normalized gauge clock;

we obtain:

\[
\boxed{\texttt{PASS: linear scalar gravitational variables are fully reconstructed, with no scalar graviton pair.}}
\]

and

\[
\boxed{\texttt{PASS: a variable-normal full-FP descriptor map repairs the normal-normal HDA structure function on the time-symmetric slice.}}
\]

Statuses: `PROVED_HERE` under the stated assumptions.

This is not yet a proof that the complete parent scalar constraint is first-class away from the slice or at nonlinear order.

---

## 15. Important correction to the orientation-square usage

The earlier compact rule

\[
\varepsilon_-\eta\gamma=-1
\]

was derived for a normalized linear source calculation in which the descriptor reaction was frozen at the tested tangent.

For a genuinely state-dependent `Phi_z`, the full source is instead

\[
\boxed{
\text{metric Jacobian term}
+
\text{descriptor-reaction term}.
}
\]

Therefore the sign square remains correct in its frozen-descriptor scope but must not be applied component-by-component to a constrained scalar readout without the second term.

Status: `PROVED_HERE` scope correction.

This prevents the previous radiation-volume argument from being promoted as a general scalar sign theorem.

---

## 16. Revised scalar architecture

The clean split is now:

### Hard physical shape block

The pointwise unimodular/inverse DeWitt geometry remains a useful exact benchmark for the true graviton configuration directions.

### Constrained scalar block

The scalar spatial metric, scalar momentum, lapse and shift are all reconstructed from the parent constraints and gauge-preservation equations.  Their normal scale `a[z,psi]` is not required to equal the hard DeWitt conformal anchor.

### HDA descriptor block

Use

\[
\boxed{
\mathcal D_a^{ij}=a^{-2}q_-^{ij}-q_+^{ij}
}
\]

and

\[
\boxed{
b^i=-a\mathcal D_a^{ij}\partial_jT
}
\]

with the full coupled FP clock.

Status of this complete nonlinear architecture: `CONJECTURE`.

---

## 17. Next nonlinear falsifier

The next calculation should stay on this same controlled CMC/spatial-harmonic chart and go to **second order in the constrained scalar sector**.

The required tasks are:

1. solve the second-order Hamiltonian constraint for the even scalar common metric correction;
2. solve CMC preservation for the second-order normal scale `A_2`;
3. construct the induced sheet-even second jet rather than inserting a universal bare `mu`;
4. compare its reduced kinetic coefficient with the previously healthy scalar region;
5. evaluate the horizontal HDA defect `R_H` with the generalized `D_a` descriptor map.

A failure before step 4 would be a classical scalar no-go for the current constrained-normal rescue.  A pass through step 4 but failure of `R_H=0` would isolate the obstruction specifically to nonlinear refoliation closure.

---

## Claim-status summary

- `PROVED_HERE`: a state-dependent descriptor pull-over contributes an additional matter-constraint term to the parent gravitational variation.
- `REFUTED`: spatial-volume parity alone universally fixes the full radiation source sign when `D_z Phi != 0`.
- `PROVED_HERE`: in linear spatial harmonic gauge, `Delta E=psi` and `tr h=8 psi`.
- `PROVED_HERE`: linear Hamiltonian constraint gives `Delta psi=-4 pi G delta rho_D`.
- `PROVED_HERE`: linear scalar momentum constraint gives `Delta kappa=12 pi G J_D`.
- `KNOWN_THEOREM`: standard CMC lapse-preservation equation.
- `PROVED_HERE`: for radiation, `alpha=-2 psi` on the chosen boundary patch.
- `PROVED_HERE`: spatial-harmonic preservation fixes `beta_i=-(4/3) partial_i kappa` in the declared extrinsic-curvature convention.
- `PROVED_HERE`: no independent scalar gravitational canonical pair appears on this linear benchmark.
- `PROVED_HERE`: a fully odd scalar spacetime tangent with opposite normal requires `A=-2 alpha`, hence `A=4 psi` for radiation CMC.
- `PROVED_HERE`: the bare full-inversion DeWitt anchor gives `A=-8 psi`, while the unimodular anchor gives `A=0`; neither extends unchanged to the constrained scalar block.
- `REFUTED`: either bare pointwise DeWitt normal anchor can be used unchanged as the complete CMC radiation scalar normal readout.
- `PROVED_HERE`: the generalized mismatch `D_a^{ij}=a^{-2}q_-^{ij}-q_+^{ij}` is exactly canceled on the time-symmetric gauge slice by the FP tilt `b^i=-a D_a^{ij} partial_j T`.
- `PROVED_HERE`: the additional field-dependent lapse defect vanishes on the time-symmetric witness for configuration-only `a[z]`.
- `PROVED_HERE`: the earlier orientation-square rule must be restricted to frozen-descriptor source variations; full scalar source bookkeeping requires the descriptor-reaction term.
- `CONJECTURE`: the second-order constrained scalar/normal reconstruction can realize the healthy even second jet while preserving `R_H=0` and no extra gravitational pair.
