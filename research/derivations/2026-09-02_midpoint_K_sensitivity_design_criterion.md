# Midpoint K-sensitivity design criterion from the mixed-KG no-go

**Date:** 2026-09-02

The universal mixed-KG Legendre-rank no-go identifies the failure mechanism of the vacuum CMC-Yamabe midpoint. This note extracts a local design criterion for a modified Born midpoint.

The key quantity is not primarily the nonlinear lapse-midpoint function `g`, but the logarithmic sensitivity of the spatial conformal factor `u` to geometric mean curvature `K`:

\[
\boxed{
r:=\frac{d\ln u}{d\ln|K|}=K\,\partial_K\ln u.}
\]

For the current homogeneous vacuum CMC-Yamabe midpoint,

\[
u^4\propto K^{-2},
\]

so

\[
\boxed{r=-\frac12.}
\]

This large negative sensitivity is what makes KG kinetic and potential energies enter the corrected geometric scalar constraint with opposite signs.

All important statements use the project status vocabulary.

---

## 1. General homogeneous spatial midpoint sensitivity

Keep a general matter-independent spatial readout

\[
q_-=u^8q
\]

and an involutive lapse midpoint

\[
N_-=-e^{g(x)}N,
\qquad x=\ln u,
\]

with

\[
g(-x)=-g(x),
\qquad g'(0)=-4.
\]

Status: candidate class `CONJECTURE`; displayed parity/weak-field conditions prior `PROVED_HERE`.

Do **not** assume the vacuum CMC-Yamabe relation `u^4 propto K^{-2}`. Instead define locally

\[
\boxed{r=Kx_K.}
\]

Status: definition.

For a KG term

\[
T_A=e^{g(x)-12x}A,
\qquad
T_C=e^{g(x)+12x}C,
\]

one has

\[
KT_{A,K}=r(g'-12)T_A,
\]

\[
KT_{C,K}=r(g'+12)T_C.
\]

Status: `PROVED_HERE`.

---

## 2. Matter coefficients in the corrected geometric scalar constraint

In the geometric auxiliary-K formulation, eliminating the canonical trace momentum gives matter contributions through

\[
KM_{,K}-M.
\]

Therefore the KG kinetic and potential coefficients are

\[
\boxed{
d_A=r(g'-12)-1,}
\]

\[
\boxed{
d_C=r(g'+12)-1.}
\]

Status: `PROVED_HERE`.

At the weak-field midpoint, where

\[
g'(0)=-4,
\]

these reduce to

\[
\boxed{d_A=-16r-1,}
\]

\[
\boxed{d_C=8r-1.}
\]

Status: `PROVED_HERE`.

For the vacuum CMC-Yamabe midpoint `r=-1/2`,

\[
d_A=7,
\qquad d_C=-5,
\]

reproducing exactly the opposite-sign structure responsible for the mixed-KG cancellation theorem.

Status: `PROVED_HERE`.

---

## 3. Necessary local condition to remove the cancellation mechanism

The universal rank-loss proof used the fact that positive KG kinetic and potential energies enter the geometric scalar constraint with opposite signs, permitting arbitrarily large positive energies whose constraint contributions nearly cancel.

A necessary way to remove that particular mechanism is therefore

\[
\boxed{d_Ad_C\ge0.}
\]

Status: `PROVED_HERE` as a necessary condition for eliminating the sign-cancellation mechanism.

At the weak-field midpoint,

\[
(-16r-1)(8r-1)\ge0.
\]

Solving gives

\[
\boxed{
-\frac1{16}\le r\le\frac18.
}
\]

Status: `PROVED_HERE`.

Thus any modified midpoint that hopes to evade the mixed-KG cancellation no-go while retaining the same lapse weak-field derivative must have **weak K-sensitivity**:

\[
\boxed{|r|\ll1}
\]

in the relevant weak-field regime.

Status: `PROVED_HERE` qualitatively; the exact allowed interval is above.

The current Yamabe value

\[
r=-\frac12
\]

lies far outside the safe interval.

Status: `PROVED_HERE`.

---

## 4. Distinguished point r=0

The most robust point is

\[
\boxed{r=0.}
\]

Then

\[
\boxed{d_A=d_C=-1.}
\]

Status: `PROVED_HERE`.

At first order in K-sensitivity, the KG kinetic and potential terms enter the corrected scalar constraint with exactly the same sign and no high-amplitude kinetic/potential cancellation is possible by varying their ratio.

Status: `PROVED_HERE` for the cancellation mechanism.

Moreover, `r=0` means

\[
\partial_Ku=0
\]

at that background, so the matter readout does not shift the canonical trace momentum at first order through K-dependence.

Status: `PROVED_HERE`.

This is therefore the natural target for a regular weak-field Born midpoint if one wants to preserve canonical matter without a Legendre-rank cancellation.

Status: `CONJECTURE` as a design choice.

---

## 5. Compatibility with the linear Janus scalar reflection

The weak-field spatial Janus sign fixes the response of `u` to the **scalar metric perturbation**, not its response to `K`.

For

\[
q_{ij}=(1+2\psi)\delta_{ij},
\qquad
q^-_{ij}=u^8q_{ij},
\]

requiring

\[
q^-_{ij}=(1-2\psi)\delta_{ij}+O(\psi^2)
\]

gives

\[
\boxed{\delta\ln u=-\frac12\psi.}
\]

Status: `PROVED_HERE`.

This condition constrains `D_qu`, but it does **not** force a nonzero `D_Ku` at the flat midpoint.

Status: `PROVED_HERE`.

Therefore the desired linear scalar reflection is compatible with

\[
\boxed{r=0}
\]

at weak field.

Status: `PROVED_HERE`.

This is important: the dangerous Yamabe relation `r=-1/2` is a nonlinear/geometric choice, not a consequence of the linear Janus grading.

---

## 6. Consequence for the current midpoint

The vacuum CMC-Yamabe target

\[
R[\bar q]+\frac23K^2=0
\]

forces a strong homogeneous coupling between intrinsic curvature and mean curvature. On hyperbolic FLRW this gives `r=-1/2` and therefore the mixed-KG obstruction.

Status: `PROVED_HERE`.

The project should no longer treat this exact vacuum CMC target as privileged merely because it is the standard Hamiltonian-constraint midpoint. It is mathematically natural but too K-sensitive for universal canonical matter in the current one-phase-space architecture.

Status: first sentence `PROVED_HERE`; second sentence is a research-direction conclusion `CONJECTURE`.

---

## 7. New Born-midpoint target class

The next candidate should be an elliptic spatially natural equation

\[
\boxed{\mathcal Y_B[q,K,u]=0}
\]

such that near flat weak field:

\[
\boxed{D_qu\text{ implements the Janus scalar reflection},}
\]

while

\[
\boxed{K\partial_K\ln u\in[-1/16,1/8],}
\]

preferably

\[
\boxed{K\partial_K\ln u=0+O(\text{higher order}).}
\]

Status: `CONJECTURE` as the candidate design class; interval requirement `PROVED_HERE` for avoiding the identified cancellation mechanism.

This suggests that `K` should enter only at higher nonlinear order, or through a bounded/saturated Born invariant, rather than through the exact vacuum relation `Rbar=-(2/3)K^2`.

Status: `CONJECTURE`.

---

## 8. Remaining tests

Eliminating the sign-cancellation mechanism is not sufficient for a completion. A modified midpoint must still pass:

- elliptic existence/uniqueness;
- exact or otherwise principled involution;
- spatial-Diff covariance;
- two-DOF Dirac count;
- no explicit TT-momentum instability;
- static Newtonian lapse sign;
- FLRW behavior;
- asymptotic JSG charge matching;
- and eventually QFT/stability tests.

Status: requirements `PROVED_HERE` as project criteria.

The immediate constructive problem is to find the **minimal elliptic deformation of the Yamabe midpoint** that preserves its linear scalar reflector but changes its K-sensitivity from `-1/2` to `0` at weak field.