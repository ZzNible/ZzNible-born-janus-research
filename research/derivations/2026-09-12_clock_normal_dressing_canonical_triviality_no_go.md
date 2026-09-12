# SUPERSEDED — clock-normal dressing canonical triviality inference and the first-class/second-class fork

**Date:** 2026-09-12

## Executive result

**SUPERSESSION NOTE.** The algebraic reduction in this note is retained, but its original physical interpretation is refuted by `2026-09-12_correction_clock_triviality_source_reaction_h_minus_hv.md`. The canonical scalar `C_can=P_T+h(1)` must be read together with `Pi=P_T+h_v(1)`. Therefore the original gravitational scalar sees `h-h_v`; the projective radiation source reaction is not erased.

For the adapted homogeneous block

\[
L_T=\Pi(\dot T-N)-N h(v,z,\psi),\qquad v:=\dot T/N,
\]

the canonical momentum is

\[
P_T=\Pi-h_v.
\]

On a regular block `h_vv != 0`, preservation of the primary constraint `p_\Pi\approx0` imposes exactly `v=1`. The reduced scalar is therefore

\[
\boxed{C_{red}=P_T+h(1,z,\psi).}
\]

Thus the derivatives `h_v,h_vv,...` of a pure clock-direction extension do not alter the physical reduced matter source. Status: `PROVED_HERE` in the declared adapted first-class clock block.## 1. Exact canonical reduction

The momentum conjugate to `T` is

\[
P_T=\frac{\partial L_T}{\partial\dot T}=\Pi-h_v.
\]

Assume locally `h_{vv}\neq0`, so

\[
v=v(\Pi-P_T,z,\psi).
\]

The canonical Hamiltonian is

\[
H_T=N\left[P_T+h(v)+(1-v)h_v(v)\right].
\]

Because `\Pi` has no velocity,

\[
p_\Pi\approx0
\]

is primary. Using `\partial v/\partial\Pi=1/h_{vv}`, its preservation gives

\[
\dot p_\Pi=-\partial_\Pi H_T=N(v-1)\approx0.
\]

Hence `v=1` on the constraint surface and `C_red=P_T+h(1)`. Status: `PROVED_HERE`.## 2. Affine radiation block gives the same result

For radiation in the projective extension,

\[
h_r(v)=\frac{Q_r}{a}(1-yv)=\alpha+\beta v,
\]

with `\alpha=Q_r/a` and `\beta=-Q_r y/a`. Then

\[
L_T=(\Pi-\beta)\dot T-N(\Pi+\alpha).
\]

The canonical momentum is

\[
P_T=\Pi-\beta,
\]

so `\Pi=P_T+\beta` and therefore

\[
H_T=N(P_T+\alpha+\beta)=N[P_T+h_r(1)].
\]

Since the physical slice satisfies `b(1)=b`,

\[
\boxed{h_r(1)=Q_r/b.}
\]

Thus the intermediate rewriting `NQ_r/b=NQ_r/a-Q_r\dot\chi` does **not** convert the reduced physical source from `Q_r/b` to `Q_r/a`; the simultaneous clock-momentum shift restores the original own-sheet value. Status: `PROVED_HERE`.## 3. First-class versus second-class zero-DOF

This separates two notions that had been conflated.

A first-class clock/embedding/Stueckelberg variable is pure gauge. Its normal-velocity dressing can change an ambient representative but cannot by itself create a new reduced physical source once the gauge constraint is fully imposed.

By contrast, an algebraic/elliptic compatibility or dynamic-soldering variable can carry zero propagating DOF through a regular second-class block

\[
p_s\approx0,\qquad \mathcal F[s;z]\approx0,
\]

while still changing the reduced readout because `s=s[z]` is forced rather than quotiented as gauge.

For regular `\mathcal F_s`,

\[
Ds=-\mathcal F_s^{-1}\mathcal F_z,
\]

and

\[
D^2s=-\mathcal F_s^{-1}\left[\mathcal F_{zz}+2\mathcal F_{zs}Ds+\mathcal F_{ss}(Ds,Ds)\right].
\]

Status: `PROVED_HERE` by the implicit-function theorem; viability of a Janus soldering law is `CONJECTURE`.## 4. New homogeneous soldering target

For isotropic dynamic soldering `s_sp=ab`, the source-audited radiation benchmark requires the normal source-Jacobian correction previously written as

\[
D_n\log s_{sp}=1-b/a.
\]

SUPERSEDED by `2026-09-12_correction_clock_triviality_source_reaction_h_minus_hv.md`: this inference confused the coupled Darboux momentum `P_T` with the original gravitational momentum `Pi`. The exact adapted reduction retains the source reaction as `Pi+h-h_v=0`.

For `\mathcal F(s,z)=0`,

\[
D_ns=-\mathcal F_s^{-1}D_n\mathcal F,
\]

so the homogeneous target becomes

\[
\boxed{-\frac1s\mathcal F_s^{-1}D_n\mathcal F=1-\frac ba.}
\]

This is a genuine selection equation for the zero-DOF dynamic soldering law rather than a choice of gauge-coordinate extension. Status: target `PROVED_HERE`; existence of an admissible `\mathcal F` is `OPEN`.

## 5. No-go statement

Within the adapted first-class clock block above,

\[
\boxed{\texttt{REFUTED: the canonical form }C_{can}=P_T+h(1)\texttt{ alone proves that the projective source reaction is physically trivial.}}
\]

A second-class soldering/localizer remains a useful reconstruction/selector candidate, but it is not forced by clock triviality. The projective canonical transvection remains viable and is HDA-covariant conditional on a base first-class parent.## Claim-status summary

- `PROVED_HERE`: `P_T=Pi-h_v` and, on a regular nonlinear clock block, preservation of `p_Pi≈0` imposes `v=1`.
- `PROVED_HERE`: the reduced adapted scalar is `C_red=P_T+h(1)`; pure off-shell clock derivatives do not change the physical reduced matter source.
- `PROVED_HERE`: the affine radiation case obeys the same theorem directly; the apparent `Q_r/a` term is cancelled by the simultaneous clock-momentum shift, leaving `Q_r/b` after reduction.
- `REFUTED`: the inference that `C_can=P_T+h(1)` removes the projective source reaction; the corrected source in the original gravitational variable is `h-h_v`.
- `PROVED_HERE`: a regular second-class auxiliary `F(s,z)=0` has forced first and second jets from the implicit-function theorem without adding a canonical pair.
- `CONJECTURE`: the minimal surviving radiation-source completion is a Diff/Lorentz-equivariant second-class dynamic-soldering/localizer law satisfying the homogeneous target and the mixed zero/nonzero-mode HDA tests.