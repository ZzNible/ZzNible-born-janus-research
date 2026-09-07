# Matter-dressed York FP operator and stress-polarization witness

**Date:** 2026-09-07

## Purpose

The corrected normal-atlas benchmark established the vacuum York/FP operator

\[
\mathcal M_0=-2\Delta
\]

and the hard-TT correction

\[
\mathcal M_h[N]=2h^{ij}\partial_i\partial_jN.
\]

The current P0 requires the **full matter-dressed** normal FP operator, because the surviving Born--Janus architecture explicitly allows the FP clock/descriptor to depend on the complete coupled state while keeping the physical spatial readout configuration-only on the reduced slice.

This note derives the canonical Klein--Gordon contribution exactly at a time-symmetric slice and gives a source-rich stress-polarization witness.  The result is structurally clean:

\[
\boxed{
\mathcal M_Y[N]
=-2\Delta_qN
+\frac12NR
+\frac\kappa2N S
+\text{gravitational momentum terms},
}
\]

where `S=q^{ij}T_{ij}` is the spatial stress trace and `kappa=16 pi G` in the normalization used here.  On a maximal/time-symmetric constraint surface,

\[
R=\kappa\rho,
\]

so

\[
\boxed{
\mathcal M_Y[N]
=-2\Delta_qN
+\frac\kappa2N(\rho+S).
}
\]

For canonical KG matter the spatial-gradient energy cancels from `rho+S`:

\[
\boxed{
\rho+S
=2\left[\left(\frac{\pi_\phi}{\sqrt q}\right)^2-V(\phi)\right].
}
\]

Thus two KG states with the same `(rho,j_i)` but different stress polarization can have different normal FP operators.  This is an explicit proof that a universal gravity-only York clock cannot describe arbitrary source-rich matter, while the **full coupled FP clock** survives and simply becomes matter-dressed.

---

## 1. Canonical normalization

Use the gravitational scalar constraint density

\[
\mathcal C_G
=\frac1{\sqrt q}\left(\pi^{ij}\pi_{ij}-\frac12p^2\right)
-\sqrt q\,R,
\]

and canonical scalar matter

\[
\boxed{
\mathcal C_m
=\frac{\pi_\phi^2}{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi
+\sqrt q\,V(\phi).
}
\]

Take the parent scalar

\[
\boxed{
C[N]=\int d^3x\,N(\mathcal C_G+\kappa\mathcal C_m),
\qquad
\kappa=16\pi G.
}
\]

The canonical trace momentum is

\[
\boxed{p=q_{ij}\pi^{ij}.}
\]

Status: `KNOWN_THEOREM` / standard ADM+KG Hamiltonian in the displayed normalization.

At `p=0`, the Hamiltonian constraint is

\[
\boxed{
-R+\kappa\rho=0
}
\]

at a time-symmetric point, where

\[
\rho=\frac{\mathcal C_m}{\sqrt q}.
\]

Status: `KNOWN_THEOREM`.

---

## 2. `p` is the local conformal generator

Smear

\[
p[\omega]=\int d^3x\,\omega q_{ij}\pi^{ij}.
\]

Then

\[
\boxed{
\{q_{ij},p[\omega]\}=\omega q_{ij}.
}
\]

Status: `PROVED_HERE` by the canonical bracket.

Therefore

\[
\boxed{
\{p[\omega],F[q]\}=-\delta_\omega F[q]
}
\]

for a configuration functional `F`, where `delta_omega q_ij=omega q_ij`.

Status: `PROVED_HERE`.

This makes the matter contribution to the York FP operator a simple conformal-weight calculation.

---

## 3. Exact KG contribution to `{p,H_m[N]}`

Write

\[
A:=\frac{\pi_\phi^2}{2\sqrt q},
\qquad
B:=\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi,
\qquad
C:=\sqrt q\,V(\phi).
\]

Thus

\[
\mathcal C_m=A+B+C.
\]

Under

\[
\delta_\omega q_{ij}=\omega q_{ij},
\]

in three spatial dimensions,

\[
\delta_\omega\sqrt q=\frac32\omega\sqrt q,
\qquad
\delta_\omega q^{ij}=-\omega q^{ij}.
\]

Hence

\[
\boxed{
\delta_\omega A=-\frac32\omega A,
\qquad
\delta_\omega B=+\frac12\omega B,
\qquad
\delta_\omega C=+\frac32\omega C.
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\{p[\omega],H_m[N]\}
=\int d^3x\,\omega N
\left(
\frac32A-\frac12B-\frac32C
\right).
}
\]

Status: `PROVED_HERE`.

For canonical KG matter the spatial stress trace satisfies

\[
\boxed{
\sqrt q\,S=3A-B-3C.
}
\]

Status: `PROVED_HERE` by direct contraction of the KG stress tensor.

Thus

\[
\boxed{
\{p(x),H_m[N]\}
=\frac12N\sqrt q\,S.
}
\]

Status: `PROVED_HERE`.

Including the gravitational coupling in the parent constraint gives the matter contribution

\[
\boxed{
\mathcal M_m[N]
=\frac\kappa2N\sqrt q\,S.
}
\]

In density-normalized local coordinates around `sqrt(q)=1`, this is simply `(kappa/2) N S`.

---

## 4. Full York FP operator at the time-symmetric slice

The gravitational trace-momentum evolution derived in the corrected normal-atlas note is

\[
\boxed{
\mathcal M_G[N]
=-2\Delta_qN+\frac12NR
}
\]

at `pi^{ij}=0`, modulo the displayed density convention.

Status: previous `PROVED_HERE` / standard canonical ADM trace evolution.

Adding the exact KG term gives

\[
\boxed{
\mathcal M_Y[N]
=-2\Delta_qN
+\frac12NR
+\frac\kappa2NS.
}
\]

Status: `PROVED_HERE` for canonical KG at the time-symmetric slice.

On the Hamiltonian constraint surface,

\[
R=\kappa\rho,
\]

so

\[
\boxed{
\mathcal M_Y[N]
=-2\Delta_qN
+\frac\kappa2N(\rho+S).
}
\]

Status: `PROVED_HERE`.

This is the canonical maximal/York lapse operator in the normalization used here.

---

## 5. KG simplification of `rho+S`

In local orthonormal variables,

\[
\rho
=\frac12\left(\frac{\pi_\phi}{\sqrt q}\right)^2
+\frac12|\nabla\phi|^2
+V,
\]

while

\[
S
=\frac32\left(\frac{\pi_\phi}{\sqrt q}\right)^2
-\frac12|\nabla\phi|^2
-3V.
\]

Status: `PROVED_HERE`.

Adding gives

\[
\boxed{
\rho+S
=2\left[
\left(\frac{\pi_\phi}{\sqrt q}\right)^2
-V(\phi)
\right].
}
\]

Status: `PROVED_HERE`.

The scalar spatial-gradient energy cancels exactly from the maximal-lapse potential.

This does **not** mean spatial gradients are dynamically irrelevant; they remain in `rho`, the momentum constraint, the spatial stress tensor and the matter evolution.  It is a special cancellation in the trace-normal FP operator.

---

## 6. Stress-polarization witness with equal `(rho,j)`

At one point choose the same field value `phi_0`, hence the same

\[
V_0:=V(\phi_0).
\]

Let `E>0`.

### State A: pure normal kinetic polarization

Choose

\[
\frac12\left(\frac{\pi_\phi}{\sqrt q}\right)^2=E,
\qquad
\nabla_i\phi=0.
\]

Then

\[
\rho_A=E+V_0,
\qquad
j_i^A=0,
\]

and

\[
S_A=3E-3V_0.
\]

### State B: pure spatial-gradient polarization

Choose

\[
\pi_\phi=0,
\qquad
\frac12|\nabla\phi|^2=E.
\]

Then

\[
\rho_B=E+V_0,
\qquad
j_i^B=0,
\]

but

\[
S_B=-E-3V_0.
\]

All displayed statements are `PROVED_HERE` by substitution.

Therefore

\[
\boxed{
(\rho_A,j_A)=(\rho_B,j_B),
\qquad
S_A-S_B=4E\neq0.
}
\]

Status: `PROVED_HERE`.

The York FP operators differ by

\[
\boxed{
(\mathcal M_Y^A-\mathcal M_Y^B)[N]
=2\kappa E\,N.
}
\]

Status: `PROVED_HERE`.

Thus the normal gauge response is sensitive to stress polarization beyond `(rho,j)`.

---

## 7. Sharpened no-go for a gravity-only normal clock

Suppose one demands a universal local normal clock built only from the gravitational canonical variables and whose normalization is required to hold for arbitrary canonical KG states sharing the same gravitational data.

The witness above keeps the same local gravitational state and the same matter `(rho,j)` but changes `S`, hence changes the exact FP operator by a nonzero multiplication term.

Therefore one common gravity-only inverse operator cannot normalize both states:

\[
\boxed{
\texttt{REFUTED: a universal gravity-only York/normal FP clock can remain correctly normalized for arbitrary KG stress polarizations.}
}
\]

Status: `REFUTED` in the displayed ADM+KG class.

This sharpens the earlier gravity-only-clock no-go: the obstruction is explicitly the spatial-stress trace in the normal FP operator.

It does **not** refute the current one-parent architecture, because that architecture already promotes

\[
\boxed{T=(\mathcal M_{full}^{-1}\chi)^0}
\]

with the **full coupled** FP matrix.

---

## 8. First matter correction to the FP clock

Around flat vacuum write schematically

\[
\mathcal M_Y
=\mathcal M_0+U_m+\cdots,
\]

with

\[
\mathcal M_0=-2\Delta,
\qquad
U_m=\frac\kappa2(\rho+S)
\]

as a multiplication operator at the time-symmetric constrained slice.

The inverse expansion gives

\[
\mathcal M_Y^{-1}
=\mathcal M_0^{-1}
-\mathcal M_0^{-1}U_m\mathcal M_0^{-1}
+\cdots.
\]

Status: `KNOWN_THEOREM` / Neumann-resolvent expansion on a regular perturbative operator patch.

For a gauge-condition displacement `p`,

\[
T=\mathcal M_Y^{-1}p=T_0+T_m^{(1)}+\cdots,
\]

with

\[
T_0=-\frac12\Delta^{-1}p
\]

and

\[
\boxed{
T_m^{(1)}
=\frac\kappa4\Delta^{-1}\left[(\rho+S)T_0\right].
}
\]

Status: `PROVED_HERE`.

For KG this becomes

\[
\boxed{
T_m^{(1)}
=\frac\kappa2\Delta^{-1}\left[
\left(
\left(\frac{\pi_\phi}{\sqrt q}\right)^2-V
\right)T_0
\right].
}
\]

Status: `PROVED_HERE`.

This is spatially pseudodifferential and matter-dressed, but it is still a **gauge-coordinate/descriptor correction**, not a new gravitational canonical coordinate.

---

## 9. Add the hard-TT correction

To first order in both a hard-TT perturbation and weak matter dressing,

\[
\mathcal M_Y
=-2\Delta
+2h^{ij}\partial_i\partial_j
+\frac\kappa2(\rho+S)
+\cdots.
\]

Status: `PROVED_HERE` by combining the independent first operator variations.

Therefore

\[
\boxed{
T_1^{full}
=\Delta^{-1}(h^{ij}\partial_i\partial_jT_0)
+\frac\kappa4\Delta^{-1}[(\rho+S)T_0]
}
\]

at the displayed linearized operator order.

Status: `PROVED_HERE` under the perturbative separation assumptions.

Mixed `h x matter` corrections to `M` itself begin at the next operator order and remain to be computed when needed for the full second-order source-rich residual.

---

## 10. Matter-dressed normal atlas transition

Let two nearby trace-momentum gauges differ by a prescribed small displacement

\[
\delta p=\varrho.
\]

The normal gauge parameter is determined by

\[
\boxed{
\mathcal M_Y[\tau]=\varrho.
}
\]

Hence

\[
\boxed{
\tau=\mathcal M_Y^{-1}\varrho.
}
\]

Status: `PROVED_HERE` by FP normalization.

Thus the explicit vacuum relation

\[
\tau=T_0[\varrho]
\]

extends canonically to

\[
\boxed{
\tau=T_{full}[\varrho]
}
\]

with the matter-dressed clock.

Status: `PROVED_HERE` on a regular invertible FP patch.

This means that the stress dependence of the normal atlas transition is not an arbitrary new interaction.  It is forced by gauge fixing of the coupled Einstein--matter system.

---

## 11. Own-sheet matter minimality is not violated by this dressing

The full FP operator depends on matter because the **gauge orbit of the gravitational trace condition** depends on the coupled scalar constraint.  No matter field has been inserted into the physical spatial metric readout as an independent nonminimal coupling.

On the normalized slice, for matter-independent gauge conditions `chi`,

\[
Y=\mathcal M^{-1}\chi=0,
\]

so

\[
\boxed{D_{\psi}Y|_{\mathcal S}=0.}
\]

Status: previous `PROVED_HERE` and immediate differentiation of `chi=0`.

Off the slice and in the descriptor response, however, `M^{-1}` is matter-dependent, as the present calculation makes explicit.

Therefore

\[
\boxed{
\text{matter-dressed FP descriptor}
\neq
\text{matter-dependent physical metric readout}.
}
\]

Status: `PROVED_HERE` as a distinction within the declared architecture.

No fifth-force conclusion follows from the FP dressing alone.

---

## 12. What remains of the source-rich second-order test

The present calculation removes one ambiguity from the next P0 benchmark.  The matter-dressed clock is no longer schematic: its leading operator is fixed by `rho+S`, and a stress-polarization witness is explicit.

However this still does **not** evaluate the strict second-order parent residual.  The remaining calculation must include simultaneously:

1. the mixed `h x matter` correction to the full coupled FP operator;
2. the source-dependent second fundamental form `f_2` forced by the coupled gravitational constraint manifold;
3. the relative normal-scale coefficient `ell_2` if the two metric readouts induce different normal normalizations;
4. the already known `phi_2`, now with explicit hard-TT and leading matter pieces of `T_1`;
5. the exact second Taylor coefficient of own-sheet matter;
6. the phase-space normal-atlas transport of both `q` and `pi`.

Status: `OPEN`.

A nonzero compact-support remainder after all six pieces are included would be a genuine strict Layer-II obstruction.  Before those pieces are included, a raw stress-dependent term is not yet a no-go.

---

## 13. Claim-status summary

- `KNOWN_THEOREM`: canonical ADM+KG constraint in the displayed normalization.
- `PROVED_HERE`: local trace momentum generates conformal scaling of the spatial metric.
- `PROVED_HERE`: exact KG contribution
  \[
  \{p,H_m[N]\}=\frac12N\sqrt q\,S.
  \]
- `PROVED_HERE`: at a time-symmetric maximal constrained slice,
  \[
  \mathcal M_Y[N]=-2\Delta_qN+\frac\kappa2N(\rho+S).
  \]
- `PROVED_HERE`: for canonical KG,
  \[
  \rho+S=2[(\pi_\phi/\sqrt q)^2-V].
  \]
- `PROVED_HERE`: equal-`(rho,j)` stress-polarization states can have `Delta S=4E` and therefore different York FP operators.
- `REFUTED`: a universal gravity-only York/normal FP clock is correctly normalized for arbitrary KG stress polarizations.
- `PROVED_HERE`: leading matter clock correction
  \[
  T_m^{(1)}=(\kappa/4)\Delta^{-1}[(\rho+S)T_0].
  \]
- `PROVED_HERE`: combined hard-TT + matter first correction
  \[
  T_1^{full}=\Delta^{-1}(h^{ij}\partial_i\partial_jT_0)+(\kappa/4)\Delta^{-1}[(\rho+S)T_0].
  \]
- `PROVED_HERE`: the matter-dressed normal atlas parameter is `tau=M_Y^{-1} varrho` on a regular FP patch.
- `PROVED_HERE`: matter-dressed FP descriptor dependence is distinct from a matter-dependent physical metric readout.
- `OPEN`: full source-dressed second-order phase-space residual in the strict one-parent Born--Janus class.
