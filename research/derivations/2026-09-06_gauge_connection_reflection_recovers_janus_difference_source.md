# Gauge-connection reflection recovers the Janus difference source

**Date:** 2026-09-06

## Purpose

The preceding constant-mixing analysis produced a sharp obstruction:

- with one diagonal Diff, the common direction carries the inhomogeneous gauge transformation;
- ordinary constant sheet-space mixing therefore couples the gauge-carrying massless mode to `T_+ + T_-`;
- the Janus difference `T_+ - T_-` cannot come from a constant local mixing.

This pass asks whether the already-motivated **operator-valued gauge/physical reflection** can recover the desired sign without introducing a second graviton.

The answer at linear level is yes, under a precise hypothesis.

---

## 1. Abstract gauge split

Let

\[
K:G\to E
\]

be the linearized gauge generator, so a pure gauge perturbation is `K xi`.

Choose a linear splitting / gauge connection

\[
Q:E\to G
\]

such that

\[
QK=I_G.
\]

Then

\[
P_V:=KQ
\]

is a projector onto the gauge/vertical directions:

\[
P_V^2=P_V.
\]

Define the reflection

\[
\boxed{\Gamma:=2P_V-I=2KQ-I.}
\]

Then

\[
\Gamma(K\xi)=K\xi
\]

and for every horizontal perturbation `h` satisfying `Qh=0`,

\[
\Gamma h=-h.
\]

Moreover

\[
\Gamma^2=I.
\]

Status: `PROVED_HERE`.

A concrete `Q` for metric perturbations is generically nonlocal/pseudodifferential (York/de Donder type inversion) or boundary-dependent. This is consistent with the earlier finite-jet no-go.

---

## 2. Source sign from gauge annihilation

Let `T:E->R` be the linear source covector. For a conserved matter stress tensor, linearized Diff invariance gives the Noether condition

\[
T\circ K=0
\]

(after the standard integration by parts/boundary assumptions).

Then

\[
T(\Gamma h)
=T(2KQh-h)
=2(T\circ K)(Qh)-T(h)
=-T(h).
\]

Therefore

\[
\boxed{T\circ\Gamma=-T}
\]

on every source covector that annihilates the gauge orbit.

Status: `PROVED_HERE`.

This is stronger than merely saying that `Gamma` is `-1` on TT: the source sign follows directly from the Noether/gauge-annihilation property.

---

## 3. Chain-rule Janus source

Take one parent gravitational perturbation `h` and define linear readouts

\[
g_+[h]=\bar g+h,
\qquad
 g_-[h]=\bar g+\Gamma h.
\]

The linear variation of two minimally coupled matter sectors contributes

\[
\delta S_m
=\langle T_+,\delta h\rangle
+\langle T_-,\Gamma\,\delta h\rangle.
\]

If the minus stress tensor is conserved, hence annihilates pure gauge directions,

\[
\langle T_-,\Gamma\delta h\rangle
=-\langle T_-,\delta h\rangle.
\]

Thus the parent source is

\[
\boxed{T_+-T_-.}
\]

Status: `PROVED_HERE` at the linear operator level under `QK=I` and the Noether condition `T_-K=0`.

This is exactly the mechanism desired by the one-phase-space Born-Janus architecture:

\[
\text{opposite source sign from the readout Jacobian, not from a negative-kinetic second spin-2.}
\]

---

## 4. Why this evades the constant-mixing no-go

A constant sheet-space map cannot distinguish pure gauge and physical directions. The reflection `Gamma=2KQ-I` does distinguish them:

\[
\Gamma=+I\quad\text{on gauge},
\qquad
\Gamma=-I\quad\text{on the chosen horizontal complement}.
\]

Therefore the earlier theorem

\[
\text{constant local gauge-carrying mixing}\Rightarrow T_++T_-
\]

is not violated. Its hypothesis has been abandoned in the minimal possible way: the sheet map is now an **operator-valued reflection on field space**.

Status: `PROVED_HERE`.

---

## 5. Relation to locality

The linear map `Gamma` itself need not be finite-jet local. In fact the earlier gauge-grading no-go says a regular same-slice finite-jet map cannot realize this grading near `k=0`.

But a nonlocal reduced map does not imply a nonlocal fundamental action. A local constrained parent may produce `Q` after solving elliptic constraints or fixing the gauge/relational frame.

Schematic possibility:

\[
\boxed{
\text{local ADM/Cartan parent}
\to
\text{constraint reduction}
\to
Q\sim\Delta^{-1}\partial
\to
\Gamma=2KQ-I.
}
\]

Status: `CONJECTURE` as a full covariant realization; the individual algebraic identities above are proved.

---

## 6. Important limitation: conserved-source sign is not yet a nonlinear theory

The identity

\[
T\Gamma=-T
\]

uses the linear Noether condition `TK=0`.

At nonlinear order several new terms appear:

1. the gauge generator becomes field-dependent `K_z`;
2. the connection/splitting becomes field-dependent `Q_z`;
3. `Gamma_z=2K_zQ_z-I` must satisfy integrability if it is to be the Jacobian of an actual readout;
4. matter conservation is with respect to the sector metric, not a fixed background;
5. the chain-rule adjoint contains derivatives of the nonlinear reconstruction;
6. the parent scalar/Hamiltonian constraint must close.

Therefore no nonlinear completion is claimed here.

Status: `OPEN`.

---

## 7. New integrability target

For an actual minus readout `F`, we need

\[
DF_z=\Gamma_z.
\]

Thus `Gamma_z` cannot be chosen independently at each point of field space. It must satisfy the Frobenius/Hessian integrability condition

\[
\boxed{(D\Gamma_z[h])k=(D\Gamma_z[k])h}
\]

for all tangent vectors `h,k`, modulo gauge/boundary qualifications appropriate to the reduced setting.

With

\[
\Gamma_z=2K_zQ_z-I,
\]

this becomes

\[
(DK[h])Qk+K(DQ[h])k
=
(DK[k])Qh+K(DQ[k])h.
\]

Status: `PROVED_HERE` as the formal derivative condition assuming `Gamma=DF`; existence of a `Q_z` solving it is `OPEN`.

This equation is a much sharper nonlinear target than guessing a metric relation such as `g_- = F(g_+)` directly.

---

## 8. Research consequence

The linear picture is now unusually clean:

\[
\boxed{
\begin{array}{c}
\text{one gravitational perturbation }h\\
\Gamma=2KQ-I\\
\Gamma K=K\\
\Gamma h_H=-h_H\\
T K=0\\
\Downarrow\\
T\Gamma=-T\\
\Downarrow\\
J_{parent}=T_+-T_-
\end{array}}
\]

No second negative-kinetic spin-2 is needed for the Janus sign.

The price is also clear: `Q` cannot be a regular finite-jet same-slice object in the relevant sector. The remaining question is whether it can arise from **local first-order constraints and reduction** rather than being inserted as fundamental nonlocality.

This strengthens the current preferred direction:

\[
\boxed{
\text{ONE gravitational phase space}
+
\text{two operator-valued induced metrics}
+
\text{constraint-generated gauge connection/reflection}.
}
\]

---

## Claim status summary

- `PROVED_HERE`: if `QK=I`, then `P_V=KQ` is a projector and `Gamma=2KQ-I` is an involution.
- `PROVED_HERE`: `Gamma K=K` and `Gamma h=-h` for `Qh=0`.
- `PROVED_HERE`: if `T K=0`, then `T Gamma=-T`.
- `PROVED_HERE`: two minimal matter sectors with `g_+=bar g+h`, `g_-=bar g+Gamma h` produce the parent linear source `T_+-T_-` for conserved sources.
- `PROVED_HERE`: this evades the constant-mixing sum-source obstruction because `Gamma` is operator-valued and gauge/physical selective.
- `CONJECTURE`: a local ADM/Cartan/Holst constrained parent can generate the required `Q` after reduction.
- `OPEN`: nonlinear integrability `D Gamma` symmetry, scalar/Hamiltonian closure, global/boundary sectors, and quantum consistency.

## Formalization

A Lean file `BornJanus/GaugeConnectionReflection.lean` has been added with the abstract linear-map theorems. Kernel-check status must only be attached after the corresponding CI run is green.
