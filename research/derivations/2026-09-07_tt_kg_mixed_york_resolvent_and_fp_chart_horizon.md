# TT--KG mixed York resolvent and matter-dependent FP chart regularity

**Date:** 2026-09-07

## Purpose

The preceding pass derived the full time-symmetric canonical-KG York operator

\[
\mathcal M_Y[N]
=-2\Delta_qN+\frac\kappa2(\rho+S)N
\]

on the constraint surface, together with the hard-TT vacuum variation

\[
\mathcal M_h[N]=2h^{ij}\partial_i\partial_jN.
\]

The next question is whether a genuinely new local `TT x matter-stress` term appears in the normal FP operator and, if not, where the mixed hard/source dependence actually lives.

The answer is sharper than expected:

1. for canonical KG matter, the **direct explicit** first TT variation of the matter potential `rho+S` vanishes exactly;
2. therefore the direct TT variation of the full York FP operator remains just `2 h^{ij} partial_i partial_j`, even on a nonzero KG background, within the controlled time-symmetric/frozen-background class;
3. nevertheless the **inverse** FP operator has a nonzero TT--matter mixed term because the TT differential operator and the matter multiplication potential are composed through the elliptic Green operator;
4. the exact matter-dressed hard-TT clock correction can be written with the resolvent of a Schrödinger-type operator
   \[
   L_W=-2\Delta+\frac\kappa2W,
   \qquad W:=\rho+S;
   \]
5. the regularity of the York chart itself becomes matter dependent.  For constant negative `W` on `R^3`, the frozen Fourier symbol crosses zero at finite momentum.  This is a **gauge-chart singularity**, not a physical instability or a no-go for the one-parent theory.

This pass further reduces the space in which a genuine Layer-II obstruction can hide: the direct canonical-KG TT--stress block of the York FP operator is absent; the surviving mixed clock effect is a forced nonlocal resolvent composition plus the already-known indirect matter-induced metric backreaction.

---

## 1. Controlled class and notation

Work on a time-symmetric/maximal local ADM patch with canonical scalar matter and fixed nonzero-mode boundary prescription.

The full York FP operator on the constraint surface is

\[
\boxed{
\mathcal M_Y[N]
=-2\Delta_qN+\frac\kappa2W N,
\qquad
W:=\rho+S.
}
\]

Status: previous `PROVED_HERE` for canonical KG in the displayed normalization.

For KG,

\[
\boxed{
W
=2\left[
\left(\frac{\pi_\phi}{\sqrt q}\right)^2
-V(\phi)
\right].
}
\]

Status: previous `PROVED_HERE`.

Let the physical hard perturbation be TT at the flat reference point,

\[
q_{ij}=\delta_{ij}+\epsilon h_{ij},
\qquad
\partial^ih_{ij}=0,
\qquad
h^i{}_i=0.
\]

The canonical matter variables `(phi,pi_phi)` are held fixed when taking the **explicit metric variation** below.  Matter-induced changes of the gravitational scalar metric are a separate indirect channel and are not discarded; they belong to the already-computed TT--scalar second fundamental form.

Status: scope definition.

---

## 2. Direct TT variation of `rho` and `S`

Write

\[
u:=\frac{\pi_\phi}{\sqrt q},
\qquad
g^2:=q^{ij}\partial_i\phi\partial_j\phi.
\]

Then

\[
\rho=\frac12u^2+\frac12g^2+V,
\]

\[
S=\frac32u^2-\frac12g^2-3V.
\]

Status: previous `PROVED_HERE`.

For a TT metric variation,

\[
\delta_h\sqrt q
=\frac12\sqrt q\,q^{ij}h_{ij}=0,
\]

hence

\[
\boxed{\delta_h u^2=0.}
\]

Status: `PROVED_HERE`.

The gradient term varies as

\[
\delta_h g^2
=-h^{ij}\partial_i\phi\partial_j\phi.
\]

Therefore

\[
\boxed{
\delta_h\rho
=-\frac12h^{ij}\partial_i\phi\partial_j\phi,
}
\]

while

\[
\boxed{
\delta_hS
=+\frac12h^{ij}\partial_i\phi\partial_j\phi.
}
\]

Status: `PROVED_HERE`.

They cancel exactly in the York potential:

\[
\boxed{
\delta_h(\rho+S)=0.
}
\]

Status: `PROVED_HERE`.

Thus the tracefree anisotropic-gradient contraction appears separately in `delta rho` and `delta S` but drops out of the direct normal FP potential.

---

## 3. Direct hard-TT variation of the full York operator

At the flat TT reference point,

\[
\delta_h(\Delta N)
=-h^{ij}\partial_i\partial_jN
\]

because

\[
\delta^{ij}\delta_h\Gamma^k{}_{ij}=0
\]

for TT `h`.

Status: previous `PROVED_HERE`.

Using Section 2,

\[
\delta_h\left[\frac\kappa2WN\right]=0.
\]

Hence

\[
\boxed{
\delta_h\mathcal M_Y[N]
=2h^{ij}\partial_i\partial_jN.
}
\]

Status: `PROVED_HERE` in the declared time-symmetric canonical-KG class.

This is independent of the local KG stress polarization **at the level of the direct operator variation**.

Important scope statement: this does not remove the indirect `h x matter` geometry generated because matter first deforms the constrained metric and the hard TT mode then couples to that scalar metric correction.  That channel is the previously nonzero mixed second fundamental form `B_2^{TT,S}`.

---

## 4. Exact matter-dressed resolvent form

Define the background matter-dressed York operator

\[
\boxed{
L_W:=-2\Delta+\frac\kappa2W
}
\]

on a regular FP patch with fixed boundary prescription.

Let a prescribed trace-gauge displacement be `rho_g` and define the full background clock

\[
\boxed{
T_W:=L_W^{-1}\rho_g.
}
\]

Status: definition / exact FP normalization on the stated patch.

The first hard-TT operator perturbation is

\[
\boxed{
A_h:=2h^{ij}\partial_i\partial_j.
}
\]

Since the direct TT variation of `W` vanishes, the first TT correction to the **matter-dressed** clock is simply the resolvent identity

\[
\boxed{
\delta_hT_W
=-L_W^{-1}A_hT_W.
}
\]

Status: `PROVED_HERE` by differentiating `L_W T_W=rho_g` at fixed gauge displacement.

This is stronger than the earlier vacuum formula: the same expression is exact in the background KG dressing `W` as long as the FP inverse exists and the stated direct-TT assumptions hold.

For `W=0`,

\[
L_0^{-1}=-\frac12\Delta^{-1},
\]

so

\[
\delta_hT_0
=\Delta^{-1}(h^{ij}\partial_i\partial_jT_0),
\]

recovering the previous hard-TT result.

Status: `PROVED_HERE` consistency check.

---

## 5. Weak-matter expansion: the mixed TT--matter clock term

Let

\[
L_W=L_0+U_W,
\qquad
L_0=-2\Delta,
\qquad
U_W=\frac\kappa2W
\]

and treat `h` and `W` as independent bookkeeping parameters around flat vacuum.

The Neumann expansion is

\[
(L_0+A_h+U_W)^{-1}
=G-G(A_h+U_W)G
+G(A_h+U_W)G(A_h+U_W)G+\cdots,
\]

with

\[
G=L_0^{-1}=-\frac12\Delta^{-1}.
\]

Status: `KNOWN_THEOREM` on a regular perturbative operator patch.

The bilinear `h x W` contribution to the clock is

\[
\boxed{
T_{hW}
=G A_h G U_W T_0
+G U_W G A_h T_0.
}
\]

Status: `PROVED_HERE` by collecting the mixed terms in the inverse expansion.

Substituting `G,A_h,U_W`,

\[
\boxed{
\begin{aligned}
T_{hW}
=\frac\kappa4\Big[&
\Delta^{-1}h^{ij}\partial_i\partial_j
\Delta^{-1}(WT_0)\\
&+\Delta^{-1}\Big(
W\,\Delta^{-1}(h^{ij}\partial_i\partial_jT_0)
\Big)
\Big].
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\text{direct mixed operator coefficient}=0,
\qquad
\text{mixed inverse/clock coefficient}\neq0\ \text{generically}.
}
\]

Status: `PROVED_HERE`.

The nonzero effect is a forced composition of already-existing geometric pieces; no new counterterm or canonical pair has been introduced.

---

## 6. General Fourier triad symbol

Take

\[
h_{ij}=T_{ij}e^{ikz},
\qquad
T_{zi}=0,
\]

\[
W=W_\ell e^{i\ell\cdot x},
\qquad
T_0=t_s e^{is\cdot x}.
\]

Define

\[
K:=k\hat z+\ell+s,
\]

and for any vector `v`

\[
Q_v:=T_{ij}v_iv_j.
\]

Direct Fourier evaluation of Section 5 gives

\[
\boxed{
T_{hW}(K)
=-\frac{\kappa W_\ell t_s}{4|K|^2}
\left[
\frac{Q_{\ell+s}}{|\ell+s|^2}
+
\frac{Q_s}{|k\hat z+s|^2}
\right].
}
\]

Status: `PROVED_HERE` for nonzero denominators in the declared inverse-Laplacian prescription.

The kernel is non-polynomial and therefore spatially nonlocal.  It is nevertheless completely fixed by the FP resolvent composition.

---

## 7. Constant-coefficient matter background: exact hard-TT clock

Freeze

\[
W=W_0=\text{constant}.
\]

For a clock source

\[
\rho_g=\rho_s e^{is\cdot x},
\]

define the positive/indefinite frozen symbol

\[
\boxed{
D_W(p):=2|p|^2+\frac\kappa2W_0.
}
\]

Then

\[
\boxed{
T_W(s)=\frac{\rho_s}{D_W(s)}e^{is\cdot x}.
}
\]

Status: `PROVED_HERE`.

The exact first TT correction at output momentum

\[
P=k\hat z+s
\]

is

\[
\boxed{
\delta_hT_W(P)
=rac{2Q_s\,\rho_s}
{D_W(s)D_W(P)}e^{iP\cdot x}.
}
\]

Status: `PROVED_HERE`.

For `W_0=0` this reduces to

\[
\delta_hT_0(P)
=\frac{Q_s}{|P|^2}T_0(s)e^{ikz},
\]

as required.

Expanding the exact constant-`W` result to first order gives

\[
\boxed{
\delta_hT_W
=\delta_hT_0
\left[
1-\frac{\kappa W_0}{4|s|^2}
-\frac{\kappa W_0}{4|P|^2}
+O(W_0^2)
\right].
}
\]

Status: `PROVED_HERE`.

This matches the `ell=0` specialization of the general mixed kernel in Section 6.

---

## 8. Stress-polarization dependence survives through the resolvent

The preceding stress witness used two KG states with equal `(rho,j)` and common field value `phi_0`:

\[
A:\quad \frac12u^2=E,\quad |\nabla\phi|=0,
\]

\[
B:\quad u=0,\quad \frac12|\nabla\phi|^2=E.
\]

They satisfy

\[
\rho_A=\rho_B=E+V_0,
\qquad
j_A=j_B=0,
\]

but

\[
\boxed{W_A-W_B=4E.}
\]

Status: previous `PROVED_HERE`.

Although the direct TT variation of `W` is zero in either state, their background resolvents `L_{W_A}^{-1}` and `L_{W_B}^{-1}` differ.  Hence

\[
\boxed{
\delta_hT_{W_A}\neq\delta_hT_{W_B}
}
\]

generically for the same hard TT mode and the same gauge displacement.

Status: `PROVED_HERE` from the exact resolvent formula.

Thus stress polarization enters the TT normal gauge response through the **background FP Green operator**, not through a new local `h^{ij}T_{ij}` term in the York potential.

---

## 9. Matter-dependent York FP regularity

The exact dressed formulas require `L_W` to be invertible on the chosen boundary/gauge patch.

Its quadratic form is

\[
\boxed{
\langle f,L_Wf\rangle
=2\int|\nabla f|^2
+\frac\kappa2\int W f^2
}
\]

up to the declared boundary terms.

Status: `PROVED_HERE` by integration by parts.

If `W>=0`, suitable boundary conditions/nonzero-mode restrictions make this operator nonnegative, and strictly positive once the residual zero mode is removed under the usual additional hypotheses.

Status: `PROVED_HERE` conditionally on the displayed boundary/zero-mode assumptions.

If `W` is negative, positivity is not guaranteed.

For the frozen constant background on `R^3`, the Fourier eigenvalue is

\[
\boxed{
\lambda_W(k)=2|k|^2+\frac\kappa2W_0.
}
\]

If

\[
W_0<0,
\]

then

\[
\boxed{
|k|^2=-\frac\kappa4W_0
}
\]

is a zero of the frozen symbol.

Status: `PROVED_HERE`.

On `R^3` this lies in the continuous Fourier spectrum; on a compact domain an exact zero occurs only when a discrete eigenvalue hits the corresponding value.

Therefore:

\[
\boxed{
\text{a fixed York/CMC FP chart is not guaranteed to remain regular over all KG matter states.}
}
\]

Status: `PROVED_HERE` as a statement about this gauge choice/operator class.

This is **not** a physical instability theorem and **not** a no-go for the one-parent Born--Janus architecture.  It says that the gauge atlas may require a different normal chart when the York FP operator loses invertibility.

---

## 10. Consequence for the strict Born--Janus class

The allowed normal FP response in the current architecture is now more constrained.

For canonical KG on the tested time-symmetric patch:

- the background normal clock may depend on `W=rho+S` through `L_W^{-1}`;
- the direct hard-TT operator variation is fixed to `A_h=2h^{ij}partial_i partial_j`;
- the direct local TT variation of the KG York potential vanishes;
- the mixed TT--matter clock term is the resolvent composition of Section 5;
- additional `h x matter` dependence can still enter **indirectly** through the matter-induced scalar metric/common second fundamental form and through higher phase-space transport.

Status: `PROVED_HERE` as an exhaustion statement inside the declared direct canonical-KG/York channel.

Accordingly, an arbitrary extra local FP term proportional to

\[
h^{ij}\partial_i\phi\partial_j\phi
\]

cannot be inserted as an independent York-clock counterterm in `C_geom^strict`; in this channel its coefficient is already fixed to zero by the exact `rho+S` cancellation.

Status: `PROVED_HERE` relative to the strict class definition.

---

## 11. Revised source-rich residual split

The second-order source-rich phase-space residual should now be decomposed schematically as

\[
\boxed{
\mathcal R_2^{strict}
=
\mathcal R_{intrinsic\ matter}
+\mathcal R_{FP,resolvent}
+\mathcal R_{indirect\ metric}
+\mathcal R_{gravity/phase}
}
\]

with the following status:

- `intrinsic matter`: already `PROVED_HERE` cohomologically trivial in the reduced configuration-only class;
- `FP,resolvent`: explicit and forced through the formulas above;
- `indirect metric`: contains the already nonzero TT--scalar second fundamental form sourced by the coupled constraint geometry;
- `gravity/phase`: remains the genuinely open parent-scalar lift sector.

Status: `PROVED_HERE` as bookkeeping relative to the accumulated restricted results; vanishing of the last two combined classes is `OPEN`.

This leaves a narrower P0:

\[
\boxed{
[\mathcal R_{indirect\ metric}+\mathcal R_{gravity/phase}]_{atlas}^{phase}
\stackrel{?}{=}0.
}
\]

Status: `OPEN`.

---

## 12. Next calculation

The next useful calculation is no longer to search for an arbitrary direct TT--stress term in the York clock; that channel is fixed.

Instead, use the **matter-induced scalar metric response** `s_m` determined by the Hamiltonian constraint and insert it into the full York operator together with the hard TT mode.  Compute the mixed geometric operator coefficient

\[
\boxed{\mathcal M_{h,s_m}}
\]

and compare it with the already-known mixed metric second fundamental form `B_2^{TT,S}` and with the second descriptor coefficient `phi_2`.

That is the first place where the source-induced geometry and the normal FP lift meet in a way not already reduced to an exact intrinsic matter identity or a simple resolvent composition.

Status: `OPEN` / next P0 calculation.

---

## Claim-status summary

- `PROVED_HERE`: for canonical KG and TT `h`, `delta_h rho = -1/2 h^{ij}partial_i phi partial_j phi` and `delta_h S = +1/2 h^{ij}partial_i phi partial_j phi`.
- `PROVED_HERE`: `delta_h(rho+S)=0` and therefore the direct hard-TT York operator variation is `2h^{ij}partial_i partial_j` on the controlled time-symmetric patch.
- `PROVED_HERE`: exact matter-dressed hard-TT clock variation `delta_hT_W=-L_W^{-1}A_hT_W`.
- `PROVED_HERE`: explicit weak-matter mixed resolvent coefficient `T_hW` and its nonzero Fourier triad kernel.
- `PROVED_HERE`: exact constant-`W` hard-TT clock response `2Q rho_s/[D_W(s)D_W(P)]`.
- `PROVED_HERE`: equal-`(rho,j)` stress-polarization states have different hard-TT normal clock responses through their different FP resolvents.
- `PROVED_HERE`: constant negative `W` on `R^3` produces a zero of the frozen York FP symbol at `|k|^2=-kappa W/4`; this is a gauge-chart regularity failure, not a physical instability theorem.
- `PROVED_HERE`: no independent local `h^{ij}partial_i phi partial_j phi` York-clock counterterm is available in the strict canonical-KG channel; its direct coefficient is fixed to zero.
- `OPEN`: mixed operator coefficient induced indirectly by the matter-sourced scalar metric response and its contribution to the atlas-quotiented phase-space residual.
