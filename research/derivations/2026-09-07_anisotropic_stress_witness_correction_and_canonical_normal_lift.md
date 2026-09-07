# Anisotropic-stress witness correction and canonical normal lift

**Date:** 2026-09-07

## Purpose

The preceding source-rich note isolated an important physical mechanism: at second weak-field/source order, a hard TT perturbation can couple to the **orientation** of canonical-KG spatial stress even when the scalar York potential `W=rho+S` does not see that orientation directly.

However, its simplest Section-11 `x-gradient versus y-gradient` presentation was only a **pointwise/local algebraic witness**.  Taken literally as one global Fourier benchmark with the same scalar source profile and the same first scalar metric response, it was too strong: rotating the gradient of a single scalar generally changes the spatial profile of `rho` unless one constructs the two configurations more carefully.

This note corrects that point and then performs the canonical normal-gauge lift.  The main conclusions are:

1. the old naive global `constant x-gradient versus constant y-gradient` witness is **not** a valid nonzero-mode Fourier/compact-support proof of identical scalar source geometry;
2. an exact local canonical-KG replacement exists, using a harmonic-conjugate pair of massless scalar configurations with identical `rho`, `j`, `S`, and `W` but different traceless stress orientation;
3. under a normal York-chart transition, that stress-orientation difference appears automatically in the **vertical canonical momentum** through the standard matter stress term in the Hamiltonian vector field;
4. therefore a raw difference between two distinct physical stress-polarization states is **not** itself a candidate gauge obstruction;
5. a genuine atlas no-go must compare two gauge representatives of the **same physical state**, after transporting both `q` and `pi` by the full coupled Hamiltonian flow.

This corrects the falsification protocol before the project mistakes a physical source response for a gauge anomaly.

---

## 1. What is corrected from the preceding note

The preceding note considered, schematically,

\[
\nabla\phi_X\parallel \hat x,
\qquad
\nabla\phi_Y\parallel \hat y,
\]

with equal gradient magnitude, and stated that the two configurations could be used as a global benchmark with identical `(rho,j,S,W)` and identical first scalar gravitational response.

At a **single point**, the algebraic statement is correct: for canonical KG at fixed `phi`, fixed `pi_phi`, and equal `|grad phi|`, the scalars `rho`, `S`, and `W` agree while the traceless stress can differ.

But for a single globally defined scalar field, choosing `phi_X=F(x)` and `phi_Y=F(y)` generally rotates the **spatial source profile** itself.  Their `rho(x)` functions are then not identical in the same coordinates, so the corresponding scalar metric responses need not coincide.

Therefore:

\[
\boxed{
\texttt{REFUTED: the naive x-gradient/y-gradient construction by itself is a global nonzero-mode proof of identical first scalar metric response.}
}
\]

The pointwise stress-polarization algebra survives; the global representative must be improved.

Status: `REFUTED` / correction of scope.

---

## 2. Exact local replacement: harmonic-conjugate massless KG pair

Take a massless canonical scalar

\[
V(\phi)=0
\]

and set

\[
\pi_\phi=0.
\]

On a local simply connected Euclidean patch define

\[
\boxed{
\phi_c(x,y)=a e^{\ell x}\cos(\ell y),
\qquad
\phi_s(x,y)=a e^{\ell x}\sin(\ell y).
}
\]

They are harmonic conjugates and satisfy

\[
\Delta\phi_c=0,
\qquad
\Delta\phi_s=0.
\]

Status: `PROVED_HERE` by direct differentiation.

Their gradients are

\[
\nabla\phi_c
=a\ell e^{\ell x}(\cos\ell y,-\sin\ell y,0),
\]

\[
\nabla\phi_s
=a\ell e^{\ell x}(\sin\ell y,\cos\ell y,0).
\]

Hence

\[
\boxed{
|\nabla\phi_c|^2
=|\nabla\phi_s|^2
=a^2\ell^2e^{2\ell x}.
}
\]

Status: `PROVED_HERE`.

Since `pi_phi=V=0`, both configurations have exactly the same local scalar source functions

\[
\boxed{
\rho_c=\rho_s
=\frac12a^2\ell^2e^{2\ell x},
}
\]

\[
\boxed{j_i^{(c)}=j_i^{(s)}=0,}
\]

\[
\boxed{
S_c=S_s=-\rho,
\qquad
W_c=W_s=\rho+S=0.
}
\]

Status: `PROVED_HERE`.

Thus the Hamiltonian scalar source and the explicit York matter potential are pointwise identical in the same coordinates.

This is a legitimate exact **local** source-polarization witness.  It is not claimed to be compactly supported or a global asymptotically-flat solution.

---

## 3. Their traceless spatial stresses differ

For a massless scalar with `pi_phi=0`,

\[
S_{ij}
=\partial_i\phi\partial_j\phi
-\frac12\delta_{ij}|\nabla\phi|^2.
\]

Because the scalar trace term is identical for the two configurations, their stress difference is just the difference of gradient dyads.

Let

\[
C(x):=a^2\ell^2e^{2\ell x},
\qquad
\theta:=\ell y.
\]

Then

\[
\boxed{
\Delta S_{ij}:=S^{(c)}_{ij}-S^{(s)}_{ij}
=C(x)
\begin{pmatrix}
\cos2\theta & -\sin2\theta & 0\\
-\sin2\theta & -\cos2\theta & 0\\
0&0&0
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

Its trace vanishes:

\[
\boxed{\delta^{ij}\Delta S_{ij}=0.}
\]

Status: `PROVED_HERE`.

For the plus TT polarization

\[
H_{ij}=A\,\mathrm{diag}(1,-1,0),
\]

the anisotropic contraction differs by

\[
\boxed{
H^{ij}\Delta S_{ij}
=2AC(x)\cos(2\ell y).
}
\]

Status: `PROVED_HERE`.

Thus the two states have identical `(rho,j,S,W)` functions but genuinely different traceless stress orientation relative to the same TT polarization.

---

## 4. Same first scalar constrained geometry

At first weak-source order, the time-symmetric Hamiltonian constraint is

\[
R^{(1)}[s_m]=\kappa\rho.
\]

Because

\[
\rho_c(x)=\rho_s(x)
\]

pointwise, the two configurations have the **same** first scalar constraint source.

With the same spatial gauge and the same boundary/zero-mode prescription, the selected scalar constrained metric response therefore satisfies

\[
\boxed{s_m^{(c)}=s_m^{(s)}.}
\]

Status: `PROVED_HERE` conditionally on uniqueness of the fixed elliptic scalar representative on the declared local regular patch.

This repairs the logical gap in the naive rotated-gradient construction.

---

## 5. Canonical normal Hamiltonian vector field

On the gravitationally time-symmetric slice, the normal Hamiltonian flow generated by lapse `tau` has

\[
\boxed{
\delta_\tau q_{ij}
=\frac{2\tau}{\sqrt q}
\left(\pi_{ij}-\frac12q_{ij}p\right).
}
\]

Status: `KNOWN_THEOREM` / canonical ADM equation in the project convention.

At `pi^{ij}=0`,

\[
\boxed{\delta_\tau q_{ij}=0}
\]

to first order in the normal displacement.

Status: `PROVED_HERE`.

The canonical momentum transforms as

\[
\boxed{
\begin{aligned}
\delta_\tau\pi^{ij}
={}&\sqrt q\left(D^iD^j\tau-q^{ij}D^2\tau\right)\\
&-\tau\sqrt q\left(R^{ij}-\frac12q^{ij}R\right)
+\frac\kappa2\tau\sqrt q\,S^{ij}
+O(\pi^2).
\end{aligned}
}
\]

Status: `KNOWN_THEOREM` / standard ADM+matter momentum evolution in the normalization fixed by the previously verified trace equation.

Taking the trace gives

\[
\boxed{
\delta_\tau p
=-2D^2\tau+\frac12\tau R+\frac\kappa2\tau S.
}
\]

On the constraint surface `R=kappa rho`,

\[
\boxed{
\delta_\tau p
=\left[-2D^2+\frac\kappa2(\rho+S)\right]\tau,
}
\]

which is exactly the matter-dressed York FP operator derived previously.

Status: `PROVED_HERE` consistency check.

---

## 6. The stress-orientation information lives in the tracefree vertical momentum

Take the tracefree part of the normal momentum flow:

\[
\boxed{
(\delta_\tau\pi^{ij})^{TF}
=
\sqrt q(D^iD^j\tau)^{TF}
-\tau\sqrt q(R^{ij})^{TF}
+\frac\kappa2\tau\sqrt q(S^{ij})^{TF}
+O(\pi^2).
}
\]

Status: `PROVED_HERE` from Section 5.

For the harmonic-conjugate pair, the first scalar metric response is the same, hence the gravitational terms in the difference agree at the controlled source order.  Also `W_c=W_s=0`, so a fixed York trace displacement selects the same first normal gauge parameter `tau` for both configurations.

Therefore

\[
\boxed{
\Delta(\delta_\tau\pi^{ij})^{TF}
=\frac\kappa2\tau\,\Delta S^{ij}
}
\]

at the displayed source order.

Status: `PROVED_HERE`.

Using Section 3,

\[
\boxed{
\Delta(\delta_\tau\pi^{ij})^{TF}
=\frac{\kappa\tau C(x)}{2}
\begin{pmatrix}
\cos2\ell y & -\sin2\ell y & 0\\
-\sin2\ell y & -\cos2\ell y & 0\\
0&0&0
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

This is a **vertical normal-gauge momentum response** generated by the full coupled scalar constraint.  No extra momentum readout rule is needed.

---

## 7. Important distinction: physical state difference versus gauge difference

The two scalar configurations `phi_c` and `phi_s` are distinct physical matter states.  They are not related merely by a gauge transformation of one fixed state.

Their second-order constrained metric responses can therefore differ physically through the TT--anisotropic-stress source

\[
\delta_h\rho
=-\frac12h^{ij}\partial_i\phi\partial_j\phi.
\]

That difference is expected source response, not a gauge anomaly.

Accordingly:

\[
\boxed{
\texttt{REFUTED: a nonzero raw X/Y stress-polarization difference is by itself a candidate atlas no-go.}
}
\]

Status: `REFUTED` as a falsification protocol.

A gauge-atlas test must instead fix **one physical state** and compare two gauge representatives of that same state.

---

## 8. Correct phase-space atlas test

Let `z` be one coupled gravity+matter physical state and let `alpha,beta` be two regular York/normal charts related by the full coupled gauge flow.

The correct comparison is

\[
\boxed{
z_\beta=\exp(X_{C[\tau_{\beta\alpha}]})z_\alpha}
\]

with the same state on both sides.

Status: `KNOWN_THEOREM` locally for the Hamiltonian gauge flow of a regular first-class system.

For the gravitational canonical variables, both pieces must be transported:

\[
\boxed{
(q_\beta,\pi_\beta)
=G_{\beta\alpha}\cdot(q_\alpha,\pi_\alpha).
}
\]

The previous normal-atlas metric calculation verified part of this explicitly.  Section 6 now shows that source anisotropy necessarily modifies the `pi` component even when it leaves the trace FP potential `W` unchanged.

Thus a configuration-only atlas quotient is insufficient in the source-rich sector.

Status: `PROVED_HERE`.

---

## 9. Consequence for the proposed phase-space residual

The atlas-quotiented strict residual must compare, for each fixed state,

\[
\mathcal R_{2,\alpha}^{strict}
\]

and

\[
G_{\beta\alpha}^*\mathcal R_{2,\beta}^{strict},
\]

including the induced source-dependent momentum transformation.

A valid candidate obstruction is therefore

\[
\boxed{
\left[
\mathcal R_{2,\alpha}^{strict}
-G_{\beta\alpha}^*\mathcal R_{2,\beta}^{strict}
\right]_{horizontal}
\neq0
}
\]

for the **same physical state**, after quotienting Gauss/spatial Diff, admissible canonical redefinitions, and the complete normal FP return.

Status: `PROVED_HERE` as the corrected operational definition of the local atlas falsifier.

By contrast, subtracting residuals of two physically different stress-polarization states is not required to vanish and cannot diagnose gauge inconsistency.

---

## 10. What this means for the previous anisotropic-stress result

The preceding result that anisotropic stress enters the mixed constrained metric geometry remains valid in scope:

\[
\boxed{
\text{TT--anisotropic stress affects the forced constrained metric response.}
}
\]

Status: `PROVED_HERE`.

What changes is its interpretation as a potential no-go probe:

- the source-polarization difference is a useful way to **isolate a kernel**;
- it is not itself an atlas residual;
- the corresponding normal gauge transition also carries a source-polarized canonical momentum term fixed by the same standard coupled Hamiltonian.

Status: `PROVED_HERE`.

Thus the current one-parent architecture survives this correction.

---

## 11. New restriction on any strict completion

A strict Born--Janus parent completion using the full FP gauge return cannot specify only the trace clock equation

\[
\mathcal M_Y\tau=\delta p.
\]

It must use the **entire Hamiltonian gauge vector field**, because the trace equation loses the traceless stress information while the momentum lift retains it:

\[
\boxed{
W=\rho+S\ \text{fixes the trace-normal FP equation but does not determine the full vertical }\delta\pi^{TF}.
}
\]

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: the scalar inverse FP operator alone is sufficient data for the full source-rich normal phase-space lift.}
}
\]

The minimal surviving object is

\[
\boxed{
(\mathcal M^{-1},\,X_{C[\tau]})
}

or equivalently the normalized FP coordinate together with the full parent Hamiltonian gauge flow.

Status: `PROVED_HERE` as an architectural requirement.

---

## 12. Current P0 after the correction

The source-rich geometry no longer suggests a no-go merely from stress-polarization dependence.  The actual unresolved object is narrower:

\[
\boxed{
[\mathcal R_2^{strict}]_{atlas}^{phase}
}

computed for **one fixed physical source state at a time**, with the full normal Hamiltonian transport of `(q,pi)`.

A decisive next benchmark should therefore use one explicit smooth KG state, two nearby regular normal gauges, and the same hard TT phase-space data `(h,pi_TT)`.  One should compute both chart representatives and compare the strict parent-scalar bracket after full canonical pullback.

A nonzero compact-support horizontal remainder would be a genuine Layer-II candidate.  A raw difference between different matter states would not.

Status: `OPEN` / corrected P0.

---

## Claim-status summary

- `REFUTED`: the naive x-gradient/y-gradient construction alone is a global nonzero-mode proof of identical first scalar geometry.
- `PROVED_HERE`: the harmonic-conjugate massless pair `a e^{ell x} cos(ell y)`, `a e^{ell x} sin(ell y)` has identical `rho`, `j`, `S`, and `W` on the same local patch.
- `PROVED_HERE`: the pair has a nonzero traceless stress-orientation difference and opposite/local TT anisotropic contractions.
- `PROVED_HERE`: with fixed elliptic gauge/boundary prescription, identical `rho` gives the same first scalar constrained metric response.
- `KNOWN_THEOREM`: full ADM normal Hamiltonian flow for `(q,pi)` with canonical matter stress.
- `PROVED_HERE`: its trace reproduces the matter-dressed York FP operator.
- `PROVED_HERE`: the stress-orientation difference enters the vertical tracefree canonical momentum as `Delta(delta_tau pi^TF)=(kappa/2) tau Delta S^TF`.
- `REFUTED`: a nonzero difference between two distinct physical stress-polarization states is by itself an atlas no-go.
- `PROVED_HERE`: a valid normal-atlas obstruction must compare two gauge representatives of the same physical state after full `(q,pi)` transport.
- `REFUTED`: the scalar York inverse FP operator alone is sufficient data for the full source-rich normal phase-space lift.
- `OPEN`: same-state two-chart source-rich Born--Janus parent-scalar residual after full canonical pullback.
