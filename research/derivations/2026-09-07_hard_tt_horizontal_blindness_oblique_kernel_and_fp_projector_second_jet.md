# Hard-TT horizontal blindness, oblique dynamical kernel, and FP-projector second jet

**Date:** 2026-09-07

## Purpose

The current P0 is the one-chart fixed-boundary strict extension problem for the horizontal second-order residual

\[
[\mathcal R_2^{strict}]_H.
\]

The obvious next idea is to project this residual onto the reduced hard-TT canonical pair.  Before doing a large source-rich calculation, one must check that the benchmark is actually sensitive to the horizontal symplectic structure.

This note shows:

1. the strictly time-symmetric hard-TT benchmark used repeatedly so far is **symplectically blind** to the relevant TT-horizontal second-order source;
2. a nonblind benchmark requires nonzero TT momentum and nonconstant lapse;
3. the simplest orthogonal TT--scalar geometry is still dynamically blind because its mixed second-fundamental-form coefficient is independent of the TT frequency;
4. an **oblique** scalar mode gives a nonzero antisymmetrized raw kernel;
5. for a simple integer witness this kernel equals `-3/340`, reproducing the same rational magnitude that previously appeared in a frozen off-slice commutator;
6. projector identities show why such a raw first-order state-dependent-projector commutator cannot by itself define a horizontal obstruction: the first projector variation is purely off-diagonal, while the horizontal-horizontal second jet is fixed quadratically by the first variation;
7. therefore `3/340` remains a diagnostic for a missing full-FP second jet, not a Layer-II no-go.

The practical outcome is a sharply defined **minimal nonblind P0 benchmark**:

\[
\boxed{
\Pi_{TT}\neq0
+\text{nonconstant lapses}
+\text{oblique scalar/source mode}
+\text{full FP second jet}.
}
\]

---

## 1. Reduced hard-TT canonical pair

On the normalized physical slice, let

\[
(h_{ij}^{TT},\Pi_{TT}^{ij})
\]

be a reduced hard-TT canonical pair, with the usual reduced Poisson bracket schematically

\[
\{F,G\}_{TT}
=\int d^3x\left(
\frac{\delta F}{\delta h_{ij}^{TT}}
\frac{\delta G}{\delta\Pi_{TT}^{ij}}
-
\frac{\delta F}{\delta\Pi_{TT}^{ij}}
\frac{\delta G}{\delta h_{ij}^{TT}}
\right).
\]

Status: `KNOWN_THEOREM` after regular gauge reduction / TT projection on the local flat patch.

The strict physical spatial readout currently being tested is configuration-only on the normalized slice.  Momentum dependence is allowed only in the vertical FP return.

Status: architecture definition / current surviving class.

---

## 2. First deformation is TT-momentum blind on the normalized hard-TT slice

For the hard-TT canonical-KG benchmark, the explicit first deformation is

\[
C_{1,-}[N]
=C_{1,-}^{metric}[N]+C_{1,-}^{FP}[N],
\]

with

\[
\boxed{
C_{1,-}^{metric}[N]
=\int d^3x\,N\,h^{ij}\partial_i\phi_-\partial_j\phi_-
}
\]

(up to the already fixed orientation/normalization convention), and

\[
\boxed{
C_{1,-}^{FP}[N]
=D_-^m[2Nh^{ij}\partial_jT_0],
\qquad
T_0=-\frac12\Delta^{-1}p.
}
\]

Status: previous `PROVED_HERE`.

The clock `T_0` depends on the **trace** gravitational momentum `p`, not on the reduced TT momentum `Pi_TT`.  Therefore

\[
\boxed{
\frac{\delta C_1[N]}{\delta\Pi_{TT}^{ij}}=0
}
\]

on this normalized hard-TT slice in the declared configuration-only physical-readout class.

Status: `PROVED_HERE`.

Consequently,

\[
\boxed{
\{C_1[N],C_1[M]\}_{grav,TT}=0.
}
\]

Status: `PROVED_HERE`.

This does **not** assert that the full second-order bracket vanishes: intrinsic matter, scalar/constraint, vertical FP and other channels exist.  It says only that the reduced hard-TT **gravitational symplectic** contribution sourced by `{C_1,C_1}` is absent on this benchmark.

---

## 3. Why the strictly time-symmetric TT slice is blind also to `{C_0,C_2}` in this sector

On the tested physical slice, the already determined strict hard-TT `C_2` coefficient is configuration-only with respect to the reduced TT pair: its physical metric Taylor terms depend on `h`, `f_2`, matter variables and the trace/FP clock, but do not introduce an independent horizontal `Pi_TT` dependence.

Thus

\[
\boxed{
\frac{\delta C_2^{strict}}{\delta\Pi_{TT}}=0
}
\]

for the reduced TT-horizontal slice coefficient in the current class.

Status: `PROVED_HERE` relative to `C_geom^strict`.

For the undeformed ADM TT sector,

\[
\frac{\delta C_0[N]}{\delta h^{TT}}
\sim N\,\mathcal K h^{TT}+\cdots,
\qquad
\frac{\delta C_0[N]}{\delta\Pi_{TT}}
\sim 2N\Pi_{TT}+\cdots,
\]

where `K` is the standard spatial TT operator in the chosen linearized normalization.

Status: `KNOWN_THEOREM` / linearized ADM TT Hamiltonian structure.

At

\[
\boxed{\Pi_{TT}=0,}
\]

we have

\[
\frac{\delta C_0}{\delta\Pi_{TT}}=0.
\]

Together with `delta C_2/delta Pi_TT=0`, both canonical terms in the TT bracket vanish:

\[
\boxed{
\{C_0[N],C_2^{strict}[M]\}_{TT}=0
}
\]

on the strictly time-symmetric reduced TT slice, modulo the already separated non-TT/vertical sectors.

Status: `PROVED_HERE` in the declared reduced TT-horizontal class.

Therefore

\[
\boxed{
P_{TT,H}\mathcal R_2^{strict}=0
}
\]

on this benchmark **for kinematic reasons**, before the genuinely nontrivial phase-space lift is tested.

Status: `PROVED_HERE` as a benchmark-blindness statement, not as a full parent-scalar PASS.

Hence:

\[
\boxed{
\texttt{REFUTED: the purely time-symmetric hard-TT benchmark is a decisive test of the horizontal phase-space P0.}
}
\]

---

## 4. Minimal way to make the TT-horizontal test nonblind

Set

\[
\boxed{\Pi_{TT}\neq0.}
\]

Then the undeformed normal flow moves the TT configuration:

\[
\boxed{
\delta_N h_{ij}^{TT}=2N\Pi_{ij}^{TT}
}
\]

at the flat linearized point and with the project ADM normalization.

Status: `PROVED_HERE` from the canonical ADM equation `dot q=2N(pi-qp/2)/sqrt q` projected to TT.

Therefore state-dependent geometric coefficients built from `h` can now be probed by two different lapse profiles.  Nonconstant lapse is essential: constant equal lapses do not sample different shifted Fourier momenta.

A minimally sensitive benchmark must therefore contain

\[
\boxed{\Pi_{TT}\neq0,\qquad \nabla N\neq0,\qquad \nabla M\neq0.}
\]

Status: `PROVED_HERE` as a necessary condition for the particular dynamical kernel derived below.

---

## 5. Oblique TT--scalar mixed common coefficient

Take a plus-polarized TT configuration mode with wavevector along `z`,

\[
h_{ij}=A\,\operatorname{diag}(1,-1,0)e^{iKz},
\]

and a scalar constrained mode with

\[
\ell=(L,0,Z),
\qquad
\Psi_\ell e^{i\ell\cdot x}.
\]

The previously derived mixed common scalar coefficient is

\[
\chi(K;\ell)=A\Psi_\ell\,\mathscr B(K,\ell)e^{i(K\hat z+\ell)\cdot x},
\]

where

\[
\boxed{
\mathscr B(K,\ell)
=\frac{L^2}
{4\left[(K+Z)^2+L^2\right]}
\frac{2K^2+KZ+2(L^2+Z^2)}{L^2+Z^2}.
}
\]

Status: `PROVED_HERE` by specialization of the previously proved generic `B_2^{TT,S}` Fourier symbol.

For a purely orthogonal scalar mode, `Z=0`, this collapses to

\[
\boxed{\mathscr B(K;(L,0,0))=\frac12}
\]

for all nonzero allowed `K,L`.

Status: `PROVED_HERE` by direct simplification.

Thus the familiar orthogonal benchmark

\[
\chi=\frac12H\psi
\]

is **frequency independent** in the hard-TT direction.

This means that even after turning on `Pi_TT`, the simplest antisymmetrized frequency-shift test below vanishes for the orthogonal geometry.

Hence:

\[
\boxed{
\texttt{REFUTED: the orthogonal TT--scalar benchmark is generically sufficient for the dynamical horizontal P0.}
}
\]

It remains a valid static mixed-curvature benchmark, but it is dynamically blind to this channel.

---

## 6. Nonzero TT momentum and shifted frequencies

Take a TT momentum mode

\[
\boxed{
\Pi_{ij}^{TT}
=P\,\operatorname{diag}(1,-1,0)e^{ikz}.
}
\]

Let the two lapses carry `z`-momenta `a` and `b`:

\[
N=N_a e^{iaz},
\qquad
M=M_b e^{ibz}.
\]

The normal flow gives

\[
\delta_N h^{TT}_{ij}
=2N_aP\,\operatorname{diag}(1,-1,0)e^{i(k+a)z},
\]

and similarly with `a->b` for `delta_M h`.

Status: `PROVED_HERE`.

Applying the mixed geometric map `chi[h,s]` to the shifted TT mode, and then antisymmetrizing the two lapse transports, gives the raw frozen-slice coefficient

\[
\boxed{
\mathcal K_{raw}
=2P\Psi_\ell N_aM_b
\left[
\mathscr B(k+a,\ell)-\mathscr B(k+b,\ell)
\right]
}
\]

at total spatial momentum

\[
(k+a+b)\hat z+\ell.
\]

Status: `PROVED_HERE` for the displayed raw transport of the slice mixed coefficient.  It is **not yet** the full FP-equivariant parent residual.

For an oblique scalar with `Z neq 0`, `B(K,ell)` is generically frequency dependent, so

\[
\boxed{\mathcal K_{raw}\neq0}
\]

for generic `a neq b`.

Status: `PROVED_HERE`.

---

## 7. Explicit rational witness: `-3/340`

Choose

\[
L=1,\qquad Z=1,\qquad k=1,\qquad a=1,\qquad b=2.
\]

Then the shifted TT frequencies are

\[
K_a=2,
\qquad
K_b=3.
\]

The kernel values are

\[
\boxed{
\mathscr B(2;(1,0,1))=\frac7{40},
}
\]

and

\[
\boxed{
\mathscr B(3;(1,0,1))=\frac{25}{136}.
}
\]

Status: `PROVED_HERE` by exact rational substitution.

Therefore

\[
\boxed{
\mathscr B(2)-\mathscr B(3)
=-\frac3{340}.
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\mathcal K_{raw}
=-\frac{3}{170}P\Psi_\ell N_aM_b
}
\]

for this normalization of the two normal-flow factor.

Status: `PROVED_HERE`.

The canonical `STATUS.md` already records an older nonzero frozen off-slice witness of magnitude `3/340`, and also records that full FP-equivariant extension cancels that restricted channel.  The recurrence of the same rational here is therefore a **warning**, not evidence for a physical obstruction.

Status: `PROVED_HERE` only for the arithmetic recurrence; identification of every intermediate operator with the historical frozen calculation is not required and is not claimed.

---

## 8. Projector identity: first state dependence is off-diagonal

Let `H(z)` be a smooth projector onto the physical/horizontal tangent:

\[
\boxed{H^2=H.}
\]

Differentiate once in any state-space direction:

\[
(\delta H)H+H(\delta H)=\delta H.
\]

Multiplying by `H` on the left and right gives

\[
\boxed{H(\delta H)H=0.}
\]

Status: `PROVED_HERE`.

Hence the first variation of a projector has no horizontal-horizontal block.  It only mixes horizontal and vertical subspaces (and similarly has no vertical-vertical block when projected with `1-H`).

This is precisely the algebraic situation in which a **frozen** extension can manufacture an apparent horizontal commutator by neglecting the compensating vertical connection term.

Status: `PROVED_HERE` as projector algebra; application to the full FP field theory remains within the declared regular local patch.

---

## 9. Second projector jet is fixed by the first off-diagonal variation

Differentiate `H^2=H` twice along the same parameter:

\[
(\delta^2H)H+2(\delta H)(\delta H)+H(\delta^2H)=\delta^2H.
\]

Project left and right with `H`.  One obtains

\[
\boxed{
H(\delta^2H)H
=-2H(\delta H)(\delta H)H.
}
\]

Status: `PROVED_HERE`.

Thus the first genuinely horizontal-horizontal state-dependent projector correction appears at second order and is **not free**: it is fixed quadratically by the first horizontal-vertical mixing.

Equivalently, for the reflection

\[
\Gamma=I-2H,
\]

the first derivative is off-diagonal relative to the `+/-` eigensplitting, while the diagonal second jet is constrained by `Gamma^2=I`.

Status: `PROVED_HERE`.

This gives a clean algebraic reason why a first-order frozen-projector commutator is not a legitimate final obstruction: the exact projector/FP family carries a forced second jet that must be included before taking the horizontal quotient.

---

## 10. Relation to the full FP extension

The project already established the local full-FP differential form

\[
\boxed{
D\mathscr E
=DF_{\mathcal S}H+KQ,
}
\]

where the second term is the vertical gauge return.  The old frozen extension effectively held this vertical response fixed while varying the physical state.

Status: previous `PROVED_HERE` in the regular local FP class.

The projector identities above imply that at the next order the compensating connection/projector terms are constrained, not arbitrary.  Therefore the raw oblique kernel of Section 6 must be combined with:

\[
\boxed{
\delta H,\quad \delta K,\quad \delta Q,\quad \delta^2H,
\quad \text{and the corresponding canonical momentum transport}.
}
\]

Status: `PROVED_HERE` as the required second-jet content of differentiating the full FP extension; the explicit combined numerical cancellation/noncancellation remains `OPEN`.

Consequently:

\[
\boxed{
\texttt{REFUTED: the raw oblique }-3/340\texttt{ kernel alone is a Layer-II no-go.}
}
\]

This is consistent with the previously recorded demotion of the frozen `3/340` witness.

---

## 11. What has actually become more discriminating

Although the raw `-3/340` is not a no-go, this pass is useful because it identifies the first benchmark that is **not trivially blind**.

The following cases are insufficient:

- `Pi_TT=0`: TT horizontal symplectic bracket is kinematically blind;
- constant/equal lapses: no differential frequency probe;
- scalar wavevector exactly orthogonal to TT propagation (`ell_z=0`): `B=1/2` is frequency independent in this channel;
- frozen projector/off-slice extension: creates a known spurious horizontal remainder.

Status: `PROVED_HERE` for these benchmark limitations.

The minimal nonblind controlled test is therefore

\[
\boxed{
\Pi_{TT}\neq0,
\qquad a\neq b,
\qquad \ell_z\neq0,
\qquad \ell_\perp\neq0,
\qquad \text{full FP second jet included}.
}
\]

Status: `PROVED_HERE` as the minimal conditions for the specific oblique mixed-frequency channel derived here.

---

## 12. Revised P0 calculation

The next calculation should **not** recompute the whole parent bracket from scratch.  It should isolate precisely the terms that can cancel or preserve the raw kernel:

\[
\boxed{
\mathcal K_{full}
=
\mathcal K_{raw}
+\mathcal K_{\delta H/K/Q}
+\mathcal K_{\delta^2H}
+\mathcal K_{momentum\ lift}
+\mathcal K_{descriptor/structure}.
}
\]

The last descriptor/structure sector is strongly constrained by the exact full-FP descriptor identity; the intrinsic matter sector is already controlled.  The real unknown is the horizontal part of the **gravity/FP second jet plus canonical momentum lift**.

Status: `OPEN`.

For the rational witness

\[
(L,Z,k,a,b)=(1,1,1,1,2),
\]

the falsification target can be normalized to

\[
\boxed{
\mathcal K_{full}/(2P\Psi N_aM_b)
\stackrel{?}{=}0,
}
\]

with raw contribution

\[
\boxed{-3/340.}
\]

If the forced full-FP second-jet terms cancel it, this is a nontrivial dynamical PASS.  If a compact-support/wave-packet analogue leaves a nonzero horizontal remainder after all allowed terms are included, that is a genuine Layer-II candidate no-go.

Status: `OPEN`.

---

## 13. Claim-status summary

- `PROVED_HERE`: `delta C_1/delta Pi_TT=0` on the normalized configuration-only hard-TT physical slice.
- `PROVED_HERE`: the reduced gravitational TT contribution `{C_1,C_1}_{TT}` vanishes there.
- `PROVED_HERE`: at `Pi_TT=0`, the configuration-only strict `C_2` gives no reduced TT-horizontal `{C_0,C_2}` contribution.
- `REFUTED`: the purely time-symmetric hard-TT benchmark is decisive for the horizontal phase-space P0.
- `PROVED_HERE`: with `Pi_TT!=0`, normal flow gives `delta_N h_TT=2N Pi_TT` at the flat linearized point.
- `PROVED_HERE`: the oblique mixed kernel `B(K,ell)` displayed above follows from the previously proved mixed second fundamental form.
- `PROVED_HERE`: for `ell_z=0`, `B=1/2`, so the orthogonal benchmark is dynamically blind to this frequency-shift channel.
- `REFUTED`: the orthogonal TT--scalar benchmark is generically sufficient for the dynamical horizontal P0.
- `PROVED_HERE`: generic oblique modes give a nonzero raw antisymmetrized kernel.
- `PROVED_HERE`: `(L,Z,k,a,b)=(1,1,1,1,2)` gives exactly `B(2)-B(3)=-3/340`.
- `PROVED_HERE`: for any smooth projector `H`, `H(delta H)H=0`.
- `PROVED_HERE`: `H(delta^2H)H=-2H(delta H)(delta H)H`.
- `REFUTED`: the raw oblique `-3/340` alone is a Layer-II no-go.
- `OPEN`: full-FP second-jet plus canonical-momentum correction to the oblique non-time-symmetric kernel.
