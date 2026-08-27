# Cross-Hessian clock completion and correction of the Legendre order counting

Date: 2026-08-27

## 1. Purpose

The previous pass identified a genuine cross-Hessian term when the vacuum radiative common graph

\[
K_2=\frac{\delta G_3}{\delta p}
\]

is inserted naively into two matter scalar generators. The dangerous term is

\[
\mathcal R_{G_{pp}}[N,M]
=2\iint [N(x)M(y)-M(x)N(y)]\,
\Pi_{+A}(x)G_{3,pp}^{AB}(x,y)\Pi_{-B}(y).
\]

The previous note correctly refuted the **strictly additive reduced insertion** of the vacuum `G3`, but one perturbative-order argument made there was too strong: a source-bilinear Legendre correction that is quadratic in the gravitational perturbation can bracket with the **linear unreduced scalar constraint** and contribute at the same order as the cross-Hessian residue.

This note corrects that point and then proves something more useful:

> on any regular nonzero-mode clock patch with a normalized clock `T` satisfying `R_N T=N`, the cross-Hessian residue admits an explicit off-shell clock-proportional compensation that vanishes on the gauge slice.

This is a formal bulk scalar-bracket PASS for the isolated cross-Hessian obstruction. It is **not** yet a covariant Born-Janus parent, because the new term must still be derived from a Diff/Lorentz-equivariant readout/action rather than inserted as a gauge-patch repair.

## 2. Correction: the net Legendre cross term in the source-probe toy

Consider a finite-dimensional source-probe version of a velocity-dependent common readout. Let

\[
L_G=\frac12 v^T M v-V(q),
\]

and use linear probe matter Hamiltonians so that

\[
Q_+=q+K(q,v),
\qquad
Q_-=-q+K(q,v),
\]

with source covectors `tau_+`, `tau_-`. Define

\[
D:=\tau_+-\tau_-,
\qquad
S:=\tau_++\tau_-.
\]

The Routhian for the gravitational Legendre transform is

\[
R
=\frac12v^TMv-V(q)-D\cdot q-S\cdot K(q,v).
\]

Write

\[
L_v:=D_vK(q,v_0),
\qquad
v_0=M^{-1}P.
\]

The canonical momentum is

\[
P=Mv-L_v^TS+O(S^2),
\]

hence

\[
v=v_0+M^{-1}L_v^TS+O(S^2).
\]

A complete expansion of the Legendre transform gives

\[
\boxed{
H
=\frac12P^TM^{-1}P+V+D\cdot q+S\cdot K(q,v_0)
+\frac12(L_v^TS)^TM^{-1}(L_v^TS)
+O(S^3).
}
\]

Status: `PROVED_HERE` in the linear source-probe approximation.

Therefore the source-cross term is

\[
\boxed{
H_{\rm Leg,\times}
=\left\langle
L_v^T\tau_+,M^{-1}L_v^T\tau_-
\right\rangle.
}
\]

Status: `PROVED_HERE`.

### Correction of an earlier sign interpretation

The earlier file `2026-08-27_legendre_forced_mixed_term_toy.md` displayed the kinetic contribution

\[
-\frac12 a^TM^{-1}a
\]

before expanding the matter Hamiltonians `H_\sigma(Q_\sigma(v(P)))`. That negative term is correct **as the kinetic piece alone**, but it is not the net source-quadratic Legendre term. Expansion of the velocity-dependent matter readout contributes a full `+a^TM^{-1}a`, leaving the net `+1/2` shown above in the linear-probe benchmark.

Thus the statement

> the net canonical cross term in that source-probe toy is necessarily the negative square written from the kinetic piece alone

is `REFUTED`.

The structural statement that shared velocity dependence generates canonical cross terms remains correct.

## 3. Correct perturbative order in the unreduced scalar constraint

Let `epsilon` count gravitational perturbations and `mu` matter-source strength.

For the radiative common readout,

\[
K_2=O(\epsilon^2),
\qquad
D_vK_2=O(\epsilon).
\]

Hence

\[
H_{\rm Leg,\times}=O(\epsilon^2\mu^2).
\]

The cross-Hessian term is

\[
\mathcal R_{G_{pp}}=O(\epsilon\mu^2).
\]

On the **reduced TT physical Hamiltonian**, whose free part starts at quadratic order,

\[
H_{TT}^{(2)}=O(\epsilon^2),
\]

a bracket with `H_Leg,x` indeed stays at least `O(epsilon^2 mu^2)`.

But the unreduced ADM/Holst scalar constraint contains a nonzero **linear** piece

\[
C_G^{(1)}=O(\epsilon).
\]

Therefore

\[
\boxed{
\{C_G^{(1)},H_{\rm Leg,\times}^{(2)}\}
=O(\epsilon\mu^2),
}
\]

which is exactly the order of the cross-Hessian residue.

Status: `PROVED_HERE` by polynomial degree counting in the unreduced phase space.

Consequently the previous statement

> every `O(epsilon^2 mu^2)` Legendre term is automatically too high order to participate in cancellation of the `O(epsilon mu^2)` scalar-bracket residue

is

\[
\boxed{\texttt{REFUTED}.}
\]

The reduced TT calculation cannot decide this channel because `C_G^(1)` has already been solved away.

## 4. TT orthogonality: the pure TT Legendre term still cannot do it by itself

Around flat space the linear Hamiltonian constraint has the schematic form

\[
C_H^{(1)}[N]
\propto
\int d^3x\,
(\partial_i\partial_jN-\delta_{ij}\Delta N)\,h^{ij}.
\]

Thus

\[
\frac{\delta C_H^{(1)}[N]}{\delta h_{ij}}
\propto
L_N^{ij}
:=(\partial^i\partial^j-\delta^{ij}\Delta)N.
\]

For any TT tensor `Y_ij`,

\[
\partial^iY_{ij}=0,
\qquad
Y^i{}_i=0,
\]

and therefore

\[
\boxed{
\int L_N^{ij}Y_{ij}=0
}
\]

for compact support / appropriate boundary conditions.

Status: `PROVED_HERE` by integration by parts.

If the Legendre cross term is constructed from a **pure TT-only** extension of the reduced `G3`, then

\[
\frac{\delta H_{\rm Leg,\times}^{TT}}{\delta p^{ij}}
\]

is TT. Hence

\[
\boxed{
\{C_H^{(1)}[N],H_{\rm Leg,\times}^{TT}[M]\}=0.
}
\]

Status: `PROVED_HERE` in the linear flat benchmark.

Likewise a gauge-invariant TT functional commutes with the linear momentum constraints.

Therefore the order-counting loophole is real, but a **pure TT lift** does not exploit it. Cancellation through the unreduced linear constraints requires scalar/longitudinal or clock/frame dependence absent from the reduced `G3` data.

## 5. The normalized-clock cancellation lemma

Let a clock functional `T(x)` be FP-normalized on a regular gauge patch so that, for nonzero/gauge lapse modes,

\[
\boxed{
\{T(x),C_G^{(1)}[N]\}=N(x).
}
\]

Status: prior `PROVED_HERE` for the York clock benchmark; abstractly this is the normalized FP condition.

Consider any antisymmetric scalar-bracket residue that can be written

\[
\boxed{
\mathcal R[N,M]
=\int d^3x\,[N(x)r_M(x)-M(x)r_N(x)],
}
\]

where `r_M` is linear in the smearing `M`.

Define the clock-proportional correction

\[
\boxed{
C_{\rm clk}[M]
:=\int d^3x\,T(x)r_M(x).
}
\]

On the clock slice `T=0`, its value vanishes:

\[
\boxed{C_{\rm clk}[M]|_{T=0}=0.}
\]

Status: `PROVED_HERE`.

Using

\[
\{C_G^{(1)}[N],T(x)\}=-N(x),
\]

one obtains on the same slice

\[
\{C_G^{(1)}[N],C_{\rm clk}[M]\}|_{T=0}
=-\int N r_M.
\]

Antisymmetrizing,

\[
\boxed{
\{C_G^{(1)}[N],C_{\rm clk}[M]\}
-(N\leftrightarrow M)
=-\mathcal R[N,M]
}
\]

on `T=0`, up to terms proportional to `T` and higher perturbative order.

Status: `PROVED_HERE`.

This is the first-order gauge-unfixing/complete-observable mechanism written explicitly for the scalar bracket.

## 6. Explicit application to the `G3` cross-Hessian residue

The cross-Hessian residue is

\[
\mathcal R_{G_{pp}}[N,M]
=2\iint [N(x)M(y)-M(x)N(y)]
\Pi_{+A}(x)G_{3,pp}^{AB}(x,y)\Pi_{-B}(y).
\]

Define

\[
\boxed{
r_M(x)
:=2\Pi_{+A}(x)
\int d^3y\,M(y)
G_{3,pp}^{AB}(x,y)\Pi_{-B}(y).
}
\]

Then identically

\[
\boxed{
\mathcal R_{G_{pp}}[N,M]
=\int N r_M-\int M r_N.
}
\]

Status: `PROVED_HERE`.

Therefore the explicit compensation is

\[
\boxed{
C_{\rm clk}^{G_{pp}}[M]
=2\int d^3x\,T(x)\Pi_{+A}(x)
\int d^3y\,M(y)
G_{3,pp}^{AB}(x,y)\Pi_{-B}(y).
}
\]

It satisfies

\[
\boxed{
\{C_G^{(1)}[N],C_{\rm clk}^{G_{pp}}[M]\}
-(N\leftrightarrow M)
=-\mathcal R_{G_{pp}}[N,M]
}
\]

on the normalized clock slice, for the controlled nonzero modes.

Status: `PROVED_HERE`.

Thus the isolated `G3` cross-Hessian obstruction has an explicit **formal bulk cancellation** without introducing a new canonical pair.

## 7. Why this is not a direct cross-force interaction

`C_clk` is bilinear in the two matter responses, but it is proportional to the gauge clock `T` and vanishes on the chosen gauge slice.

For a matter canonical variable `y_+`,

\[
\{y_+,C_{\rm clk}\}
\propto T
\]

at the displayed order, apart from terms controlling gauge preservation. Therefore the direct cross-sector modification of the gauge-fixed reduced matter equation vanishes at `T=0`.

Status: `PROVED_HERE` at this perturbative/gauge-slice order.

This is categorically different from adding a nonvanishing fundamental covariant term

\[
S_{cross}[\psi_+,\psi_-]
\]

which changes the physical matter Euler equations even after gauge fixing.

The existing variational-reciprocity no-go for a direct physical cross-matter action is therefore not contradicted.

## 8. Important limitation: this can repair almost any one gauge-slice residue

The clock lemma is very general. On a regular patch, any residue of the form

\[
\int N r_M-M r_N
\]

can be canceled at first perturbative order by a clock-proportional term.

Status: `PROVED_HERE`.

Therefore **passing one scalar-scalar bracket on one chosen clock slice is not by itself evidence for a covariant completion**.

This corrects the decision criterion used in several earlier exploratory notes: a reduced/gauge-slice residual becomes a real no-go only after one has shown that no Diff/Lorentz-equivariant off-shell lift exists, not merely that the naive lift fails.

Status: `PROVED_HERE` as a methodological consequence.

The genuinely hard condition is now stronger:

\[
\boxed{
\text{the compensator must arise from the same geometric readout / symplectic / descriptor structure in every gauge,}
}
\]

not from an arbitrary chosen-clock counterterm.

## 9. Zero modes and boundary charges

The normalized York clock uses an inverse elliptic operator and does not invert the global zero mode without additional boundary data.

Thus Section 6 establishes the compensation only for the controlled bulk/nonzero-mode sector.

Status: `PROVED_HERE`.

The `K=0`/ADM/Bondi charge sector remains separate and must be matched using the already established boundary/JSG analysis.

Status: `CONJECTURE` for the full matching.

## 10. Revised status of the cross-Hessian result

The following remains valid:

\[
\boxed{
\text{vacuum }G_3+\text{strictly additive two-matter scalar}+\text{naive reduced lift}
}
\]

is `REFUTED`.

But the stronger interpretation

> the nonzero `G_{3,pp}` is by itself a no-go for the surviving one-parent pseudodifferential completion

is

\[
\boxed{\texttt{REFUTED}.}
\]

There is an explicit gauge-patch compensator.

What remains open is whether that compensator is the gauge-fixed form of a **single Diff/Lorentz-equivariant parent moment map** compatible with

\[
S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-]
\]

rather than a gauge-dependent repair added by hand.

Status: `CONJECTURE` / current frontier.

## 11. New precise parent matching problem

Let

\[
C_{BJ}[N]
=C_G[N]+C_+[N]+C_-[N]
+C_{frame}[N]+C_{Leg}[N]+C_{phys}[N].
\]

At order `O(epsilon mu^2)` the full condition is

\[
\boxed{
\mathcal R_{G_{pp}}
+\mathcal R_{frame}
+\mathcal R_{Leg}
+\mathcal R_{phys}
=0
}
\]

modulo momentum/Gauss constraints and controlled boundary terms.

A normalized-clock representation proves that at least one formal `C_phys/frame` solution exists locally. The nontrivial question is whether the solution is **geometric and equivariant** and whether it is produced automatically by the original separate-matter chain-rule action.

## 12. Immediate next calculation

The next pass should not search for another arbitrary counterterm. It should derive the first gauge-unfixed extension from the readout itself:

1. use the York/spatial gauge conditions `chi^alpha=(T,X_i)` and their FP operator `M^alpha_beta`;
2. construct the standard first-order gauge-invariant/off-shell extension of the reduced `G3` readout;
3. derive the induced scalar generator from that extension rather than prescribing `C_clk`;
4. check whether the induced term equals `C_clk^{Gpp}` in the TT x matter sector;
5. repeat in a second admissible gauge or show field-space equivariance, so that the cancellation is not a gauge artifact.

Only then does the cross-Hessian channel become a true parent-scalar PASS.
