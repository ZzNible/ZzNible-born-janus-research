# Two-KG `O_2` metric Taylor block and scalar-versus-TT sign-channel audit

**Date:** 2026-09-10

## Executive result

This pass performs the explicit two-Klein--Gordon metric Taylor expansion needed by the flat York normal-source calculation and, in doing so, isolates a sign issue that must not be hidden inside the notation for the minus lapse/orientation.

For one canonical KG sector on a spatial metric

\[
q_{ij}(\epsilon)=\delta_{ij}+\epsilon s_{ij}+\epsilon^2c_{ij}+O(\epsilon^3),
\]

with

\[
A:=\pi^2,\qquad
u_i:=\partial_i\phi,\qquad
U:=\nu_i\nu_i,\qquad
V:=V(\phi),
\]

the matter scalar density

\[
\mathcal H_m(q)
=\frac{\pi^2}{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\nu_i\nu_j
+\sqrt q\,V
\]

has the exact coefficient expansion

\[
\boxed{
\mathcal H_m
=\mathcal H_0
+\epsilon\mathcal H_1[s]
+\epsilon^2\bigl(\mathcal H_1[c]+\mathcal Q_2[s,s]\bigr)
+O(\epsilon^3)
}
\]

with

\[
\boxed{
\mathcal H_0=\frac12(A+U)+V,
}
\]

\[
\boxed{
\mathcal H_1[s]
=\frac{\operatorname{tr}s}{4}(-A+U+2V)
-\frac12s^{ij}\nu_i\nu_j,
}
\]

and

\[
\boxed{
\begin{aligned}
\mathcal Q_2[s,s]
={}&\frac{A+U+2V}{16}(\operatorname{tr}s)^2
+\frac{A-U-2V}{8}s_{ij}s^{ij}\\
&-\frac14(\operatorname{tr}s)s^{ij}\nu_i\nu_j
+\frac12(s^2)^{ij}\nu_i\nu_j.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

For the symmetric Born--Janus physical-slice readouts

\[
\boxed{
q_+=\delta+\epsilon h+\epsilon^2c+O(\epsilon^3),
\qquad
q_-=\delta-\epsilon h+\epsilon^2c+O(\epsilon^3),
}
\]

the metric Taylor parity is therefore exact:

\[
\boxed{
\mathcal H_{m,+}^{(1)}=+\mathcal H_{1,+}[h],
\qquad
\mathcal H_{m,-}^{(1)}=-\mathcal H_{1,-}[h],
}
\]

while

\[
\boxed{
\mathcal H_{m,\sigma}^{(2),metric}
=\mathcal H_{1,\sigma}[c]+\mathcal Q_{2,\sigma}[h,h]
}
\]

is sheet-even in the readout sign.

Status: `PROVED_HERE`.

Thus the independent matter sectors do **not** cancel at second metric order.  Their second metric Hessians add, exactly as required by the already-proved second-chain-rule/HDA result.

Status: `PROVED_HERE`.

This is an exact regression of the older hard-TT formula: with the convention used there, `s=-2h`, `tr h=0`, the present `Q_2[-2h,-2h]` reproduces its displayed `h^2`, `(h^2)^{ij}`, kinetic and potential coefficients term by term.

Status: `PROVED_HERE`.

The geometric energy and momentum densities are also explicit.  With

\[
\rho(q)
=\frac{\pi^2}{2q}+\frac12q^{ij}\nu_i\nu_j+V,
\qquad
\sqrt q\,j_i=\pi\nu_i
\]

in the declared sign convention,

\[
\boxed{
\rho
=\rho_0+\epsilon\rho_1[s]
+\epsilon^2(\rho_1[c]+Q_\rho[s,s])+O(\epsilon^3),
}
\]

where

\[
\boxed{
\rho_0=\frac12(A+U)+V,
\qquad
\rho_1[s]=-rac12A\,\operatorname{tr}s-\frac12s^{ij}\nu_i\nu_j,
}
\]

\[
\boxed{
Q_\rho[s,s]
=\frac A4\Bigl((\operatorname{tr}s)^2+s_{ij}s^{ij}\Bigr)
+\frac12(s^2)^{ij}\nu_i\nu_j.
}
\]

Also

\[
\boxed{
\begin{aligned}
j_i={}&\pi\nu_i
-\frac\epsilon2(\operatorname{tr}s)\pi\nu_i\\
&+\epsilon^2\left[
-\frac12\operatorname{tr}c
+\frac18(\operatorname{tr}s)^2
+\frac14s_{ab}s^{ab}
\right]\pi\nu_i+O(\epsilon^3).
\end{aligned}
}
\]

Status: `PROVED_HERE` for the stated ADM density convention.

These formulas supply the missing explicit **metric part** of `rho_eff^(2),j_eff^(2)` for each sheet.  Descriptor/FP and common-readout-normal terms still have to be added before calling the result the full Born--Janus `J_2`.

Status: `PROVED_HERE` as a scope statement.

A second, important result is a sign-channel audit.  Let

\[
w_-:=\varepsilon_-\eta
\]

be the coefficient multiplying the isolated minus own-sheet scalar Hamiltonian in a chosen folded canonical representation, and let the physical spatial readout sign be

\[
\gamma=-1.
\]

The earlier orientation-square condition for the **hard horizontal metric response** was

\[
\varepsilon_-\eta\gamma=-1.
\]

Therefore on the Janus physical branch

\[
\boxed{w_-=+1.}
\]

The isolated KG scalar block consequently has the parity sequence

\[
\boxed{
C_{m}^{(0)}=H_{0,+}+H_{0,-},
}
\]

\[
\boxed{
C_{m}^{(1),metric}=H_{1,+}[h]-H_{1,-}[h],
}
\]

\[
\boxed{
C_{m}^{(2),metric}
=H_{1,+}[c]+Q_{2,+}[h,h]
+H_{1,-}[c]+Q_{2,-}[h,h].
}
\]

Status: `PROVED_HERE` in that isolated folded scalar block.

This means the orientation square is **not by itself a theorem about the sign of the unreduced normal-normal energy-density term**.  It fixes the sign of the horizontal metric response.  In particular, under `gamma=-1` and the square, the isolated zeroth metric coefficient is a sum while the hard-TT first response is a difference.

Therefore:

\[
\boxed{
\texttt{REFUTED: }\varepsilon_-\eta\gamma=-1
\texttt{ alone is sufficient to establish the full tensor/Newtonian Janus source sign in the parent scalar constraint.}
}
\]

This does **not** refute the orientation identity in its original scope.  It refutes an overextension of it.

The full source sign must be checked after the off-slice FP/readout/embedding response is included.  This is especially important because the full gauge-connection reflection theorem gives, for a conserved stress covector,

\[
\boxed{T\circ\Gamma=-T,}
\]

whereas the isolated canonical coefficient `w_- H_-` does not encode the whole off-slice action of `Gamma` on lapse/shift/spatial components.

Status: previous `PROVED_HERE` plus current scope correction.

The next regression should therefore be a **linear static scalar/Newtonian full-FP test** before any claim that the canonical sign package reproduces `rho_+-rho_-` in the physical Poisson observable.

---

## 1. Determinant and inverse-metric expansion

Write

\[
t:=\operatorname{tr}s,
\qquad
c:=\operatorname{tr}c,
\qquad
s^2:=s_{ij}s^{ij}.
\]

Then

\[
\boxed{
\sqrt q
=1+\frac\epsilon2t
+\epsilon^2\left(
\frac12c+\frac18t^2-\frac14s^2
\right)+O(\epsilon^3).
}
\]

Status: `PROVED_HERE` by `log det` expansion.

Hence

\[
\boxed{
\frac1{\sqrt q}
=1-\frac\epsilon2t
+\epsilon^2\left(
-\frac12c+\frac18t^2+\frac14s^2
\right)+O(\epsilon^3),
}
\]

and

\[
\boxed{
q^{ij}
=\delta^{ij}-\epsilon s^{ij}
+\epsilon^2\bigl((s^2)^{ij}-c^{ij}\bigr)+O(\epsilon^3).
}
\]

Status: `PROVED_HERE`.

---

## 2. Canonical KG Hamiltonian density through second order

Use

\[
\mathcal H_m
=\frac A{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\nu_i\nu_j
+\sqrt q\,V.
\]

Substitution of Section 1 gives

\[
\mathcal H_0=\frac12(A+U)+V.
\]

Status: `KNOWN_THEOREM` / direct zeroth-order specialization.

At first order,

\[
\boxed{
\mathcal H_1[s]
=-\frac14tA
+\frac14tU
-\frac12s^{ij}\nu_i\nu_j
+\frac12tV.
}
\]

Status: `PROVED_HERE`.

At second order, all terms linear in `c` collect into the same first derivative evaluated on `c`:

\[
\boxed{
\mathcal H_2[s,c]
=\mathcal H_1[c]+\mathcal Q_2[s,s],
}
\]

with

\[
\boxed{
\begin{aligned}
\mathcal Q_2[s,s]
={}&\frac{A+U+2V}{16}t^2
+\frac{A-U-2V}{8}s^2\\
&-\frac14t\,s^{ij}\nu_i\nu_j
+\frac12(s^2)^{ij}\nu_i\nu_j.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

This is the coefficient convention with **no factorial hidden** in the `epsilon^2 c` term.

---

## 3. Hessian normalization

If `D_q^2H[s,s]` denotes the ordinary second Fréchet derivative, then the Taylor convention implies

\[
\boxed{
\mathcal Q_2[s,s]
=\frac12D_q^2\mathcal H|_{\delta}[s,s].
}
\]

Status: `PROVED_HERE`.

Thus for

\[
q_\sigma=\delta+\epsilon\gamma_\sigma h+\epsilon^2c,
\qquad
\gamma_+=+1,
\quad
\gamma_-=-1,
\]

one has

\[
\boxed{
\mathcal H_{2,\sigma}^{metric}
=D_q\mathcal H_\sigma[c]
+\frac12D_q^2\mathcal H_\sigma[h,h].
}
\]

Status: `PROVED_HERE`.

The second term is independent of `gamma_sigma` because `gamma_sigma^2=1`.

---

## 4. Regression against the 2026-09-07 hard-TT formula

The older hard-TT note used

\[
q_\epsilon
=\delta-2\epsilon h+\epsilon^2f_2,
\qquad
\operatorname{tr}h=0.
\]

Set

\[
s=-2h,
\qquad
c=f_2.
\]

Then

\[
\mathcal Q_2[-2h,-2h]
=\frac12(A-U-2V)h_{ij}h^{ij}
+2(h^2)^{ij}\nu_i\nu_j.
\]

Status: `PROVED_HERE`.

Adding `H_1[f_2]` gives

\[
\begin{aligned}
\mathcal H_2={}&
\frac A2\left(-\frac12f_2+h^2\right)\\
&+\frac12\left[
\left(\frac12f_2-h^2\right)\delta^{ij}
+4(h^2)^{ij}-f_2^{ij}
\right]\nu_i\nu_j\\
&+\left(\frac12f_2-h^2\right)V,
\end{aligned}
\]

exactly the formula already stored in `2026-09-07_fixed_boundary_geometric_extension_and_explicit_phi2.md`.

Status: `PROVED_HERE` exact algebraic regression.

---

## 5. Energy-density expansion

Use the geometric ADM normal energy density associated with the canonical scalar,

\[
\boxed{
\rho
=\frac{A}{2q}
+\frac12q^{ij}\nu_i\nu_j+V.
}
\]

Here `pi` is the canonical density, so `A/q` is the scalar normal kinetic term.

Status: convention / standard canonical KG relation.

Since

\[
\boxed{
\frac1q
=1-\epsilon t
+\epsilon^2\left(
-c+\frac12t^2+\frac12s^2
\right)+O(\epsilon^3),
}
\]

one obtains

\[
\boxed{
\rho_1[s]
=-\frac12At
-\frac12s^{ij}\nu_i\nu_j,
}
\]

and

\[
\boxed{
\rho_2[s,c]
=\rho_1[c]
+\frac A4(t^2+s^2)
+\frac12(s^2)^{ij}\nu_i\nu_j.
}
\]

Status: `PROVED_HERE`.

For the two opposite spatial readout tangents, `rho_1` is odd and the quadratic term is even.

Status: `PROVED_HERE`.

---

## 6. Momentum-density expansion

Fix the momentum-density sign convention by

\[
\boxed{D_m[v]=\int d^3x\,v^i\pi\partial_i\phi}
\]

and

\[
\boxed{\sqrt q\,j_i=\pi\partial_i\phi.}
\]

Then

\[
\boxed{
\begin{aligned}
j_i={}&\pi\nu_i
-\frac\epsilon2t\,\pi\nu_i\\
&+\epsilon^2\left(
-\frac12c+\frac18t^2+\frac14s^2
\right)\pi\nu_i+O(\epsilon^3).
\end{aligned}
}
\]

Status: `PROVED_HERE` in this sign convention.

The densitized momentum generator itself remains metric independent.

Status: `KNOWN_THEOREM` for canonical scalar matter.

---

## 7. Two independent sheets

Let

\[
q_\pm=\delta\pm\epsilon h+\epsilon^2c.
\]

Because `phi_+` and `phi_-` are independent fields, write separate quantities

\[
(A_+,U_+,V_+),
\qquad
(A_-,U_-,V_-).
\]

There is no algebraic cancellation between the two second-order Hessians unless the matter data are specially correlated, which is forbidden as a generic assumption in the own-sheet-independent architecture.

Status: `PROVED_HERE`.

Thus the physical-slice matter metric coefficients are

\[
\boxed{
C_{1,m}^{metric}[N]
=H_{1,+}[N;h]-w_-H_{1,-}[N;h],
}
\]

\[
\boxed{
C_{2,m}^{metric}[N]
=H_{1,+}[N;c]+Q_{2,+}[N;h,h]
+w_-\bigl(H_{1,-}[N;c]+Q_{2,-}[N;h,h]\bigr),
}
\]

where `w_-` is the folded canonical scalar-block orientation coefficient.

Status: `PROVED_HERE` by Taylor expansion.

---

## 8. Sign-square scope audit

The 2026-09-06 orientation note defined

\[
\gamma=-1,
\qquad
\eta=N_-/N_+,
\qquad
\varepsilon_-\in\{\pm1\},
\]

and proved, for the **horizontal metric-source coefficient in that canonical representation**,

\[
\boxed{
\varepsilon_-\eta\gamma=-1.
}
\]

Status: previous `PROVED_HERE` in its stated scope.

Set

\[
\boxed{w_-:=\varepsilon_-\eta.}
\]

Then `gamma=-1` implies

\[
\boxed{w_-=+1.}
\]

Status: `PROVED_HERE`.

Therefore the isolated own-sheet scalar Hamiltonian block has

\[
\boxed{C_m^{(0)}=H_{0,+}+H_{0,-}}
\]

while its first hard horizontal metric response is

\[
\boxed{C_m^{(1),metric}=H_{1,+}[h]-H_{1,-}[h].}
\]

Status: `PROVED_HERE`.

The second metric coefficient is correspondingly even:

\[
\boxed{C_m^{(2),metric}=H_{2,+}^{metric}+H_{2,-}^{metric}.}
\]

Status: `PROVED_HERE`.

This is exactly the parity expected from the general chain rule:

\[
\boxed{\text{first readout derivative odd; second readout Hessian even}.}
\]

Status: previous/current `PROVED_HERE`.

---

## 9. Why this does not yet prove the Newtonian scalar sign

The quantity

\[
H_{0,+}+H_{0,-}
\]

is the value of the **isolated own-sheet matter scalar block** at the common metric in the sign-square representation.

The physical linear gravitational source, however, is the derivative of the **fully reduced/readout-composed action** with respect to the parent gravitational field.  The full-FP reflection theorem gives

\[
\boxed{
T_-\circ\Gamma=-T_-
}
\]

for conserved stress covectors.

Status: previous `PROVED_HERE`.

These are not the same statement because a parent lapse/normal variation is an off-slice deformation: the full readout response can contain induced lapse, shift and spatial gauge-return pieces that are not visible in the isolated coefficient `w_-H_-`.

Status: `PROVED_HERE` as a distinction of variables/scopes.

Therefore one must not infer either `rho_++rho_-` or `rho_+-rho_-` for the **physical Newtonian observable** from `w_-` alone.

Status: `PROVED_HERE` as a methodological consequence.

---

## 10. New precise no-overclaim result

The condition

\[
\varepsilon_-\eta\gamma=-1
\]

is a necessary sign relation for the hard horizontal metric response in the representation where it was derived.

It is **not sufficient** to establish the sign of every component of the parent gravitational equation or the reduced Newtonian Poisson observable.

Therefore

\[
\boxed{
\texttt{REFUTED: the orientation square alone closes the full tensor source-sign problem.}
}
\]

This is a scope correction, not a rejection of the algebraic orientation identity itself.

---

## 11. Consequence for the explicit flat normal source

The normal-source note used

\[
J_H^{(2)}
=J_H^{(2),grav}-2\kappa\rho_{eff}^{(2)},
\]

\[
J_{M,i}^{(2)}
=J_{M,i}^{(2),grav}-\kappa j_{i,eff}^{(2)}.
\]

The present pass supplies the explicit metric-Taylor pieces of each sheet's `rho^(2)` and `j_i^(2)`.

For the symmetric spatial readout, those direct second-order pieces are even in the sheet tangent sign.

Status: `PROVED_HERE`.

What remains in `rho_eff^(2),j_eff^(2)` is:

- descriptor/lapse/shift reaction;
- full-FP off-slice return;
- common normal readout `c_2`;
- any forced tangential common response required by the evolution equations.

Status: decomposition / `OPEN` completion.

---

## 12. Next hard regression

Before interpreting the `O_2` source physically, test the **linear static scalar/Newtonian channel with the full gauge reflection**, not only the physical spatial readout.

Take a compact static conserved dust source and a concrete regular linear gauge connection `Q` (de Donder or the equivalent York scalar block), compute

\[
\Gamma=2RQ-I,
\]

and verify directly that:

1. the parent source covector is `T_+-T_-`;
2. a harmonic-gauge Newtonian solution is horizontal and hence maps `h_-=-h_+`;
3. the resulting plus/minus geodesic accelerations give like-like attraction and unlike repulsion;
4. the result is independent of whether the folded canonical chart is labeled by the same-normal or opposite-normal representation, provided the full readout/embedding transformation is retained.

A failure of item 1 or 2 would be a **linear phenomenological no-go** and would supersede the current `O_2` work.

---

## 13. Status ledger for this pass

### `PROVED_HERE`

1. The full canonical KG metric Taylor coefficient through second order is the displayed `H_0,H_1,Q_2` formula for arbitrary first spatial perturbation `s` and common second perturbation `c`.
2. For opposite spatial readout tangents, the first metric response is odd and the direct second metric Hessian is even.
3. The formula exactly reproduces the prior hard-TT `s=-2h` expression.
4. The displayed `rho_1,rho_2` and `j_i` expansions give the direct metric part of the two-sheet flat normal source in the stated canonical convention.
5. Independent plus/minus KG data do not generically cancel their even second-order metric Hessians.
6. In the 2026-09-06 sign-square representation, `gamma=-1` and `varepsilon_- eta gamma=-1` imply `w_-=varepsilon_-eta=+1`; the isolated metric Taylor sequence is zeroth-order sum, first-response difference, second-response sum.
7. The orientation-square statement and the full conserved-source reflection theorem concern different projections of the readout problem; the former alone does not determine the reduced Newtonian scalar observable.

### `KNOWN_THEOREM`

1. Canonical KG Hamiltonian, normal energy density and spatial momentum generator in ADM variables.
2. Standard determinant/inverse-metric Taylor identities.

### `REFUTED`

1. The orientation condition `varepsilon_- eta gamma=-1` by itself is sufficient to establish the complete tensor/Newtonian Janus source sign.
2. Opposite first readout tangent signs imply opposite second metric Hessians; the Hessian is even.

### `CONJECTURE`

1. After the full FP/readout/embedding terms are included, the physical static scalar observable reproduces the Janus source difference consistently with the covariant reflection theorem.

### `OPEN`

1. Full static scalar/Newtonian full-FP regression.
2. Descriptor/FP completion of `rho_eff^(2),j_eff^(2)` in the same convention.
3. Coefficient-level comparison of the completed `J_2` with the already-proved canonical `C_2`.
