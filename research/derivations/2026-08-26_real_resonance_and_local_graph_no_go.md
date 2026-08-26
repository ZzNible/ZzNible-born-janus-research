# Real resonance test and local finite-jet graph no-go — 2026-08-26

## Goal

Test the quadratic invariant-graph condition for the common TT sector,

\[
\mathcal L_{A,B}F_2=S_2,
\]

on the real three-wave resonance surface, then decide whether the absence of a real resonant obstruction is enough to permit a **local** one-phase-space reconstruction.

It is not. The real radiative resonance test passes, but the non-trivial complex three-graviton amplitude gives a stronger no-go for any finite-jet local bilinear reconstruction.

---

## 1. Setup

Around Minkowski, let

\[
g_\pm=\eta\pm\epsilon h+\epsilon^2 k+O(\epsilon^3),
\]

with \(h\) a free linearized TT graviton. The even Einstein equation at second order is

\[
\boxed{
G^{(1)}[k]+G^{(2)}[h,h]=0.
}
\]

Polarizing the quadratic source for two free modes gives

\[
G^{(1)}[k_{12}]+2G^{(2)}[h_1,h_2]=0
\]

(up to the convention used for the bilinearization factor).

For a diagonalized phase-space mode, the homological denominator is

\[
\Phi_{\sigma_1\sigma_2\sigma}
=\sigma_1\omega_1+\sigma_2\omega_2-\sigma\omega_K,
\qquad
\omega_a=|\mathbf k_a|,
\quad
\mathbf K=\mathbf k_1+\mathbf k_2.
\]

The equivalent second-order wave denominator is

\[
D=(\sigma_1\omega_1+\sigma_2\omega_2)^2-|\mathbf K|^2.
\]

---

## 2. Real nonzero resonances are necessarily collinear

Let \(p=|\mathbf k_1|\), \(q=|\mathbf k_2|\), and

\[
c=\hat{\mathbf k}_1\cdot\hat{\mathbf k}_2.
\]

For equal frequency signs,

\[
D=(p+q)^2-(p^2+q^2+2pq c)
=2pq(1-c).
\]

Hence a nonzero resonance requires

\[
\boxed{c=1.}
\]

For opposite frequency signs,

\[
D=(p-q)^2-(p^2+q^2+2pq c)
=-2pq(1+c),
\]

so a nonzero resonance requires

\[
\boxed{c=-1.}
\]

Equivalently: if the sum/difference of two real null four-momenta is again a nonzero null four-momentum, the three real null momenta are collinear.

Status: `KNOWN_THEOREM` / elementary null kinematics.

---

## 3. Direct two-wave TT calculation

A direct expansion of the Einstein tensor was performed with signature \((-+++ )\),

\[
\mathbf k_1=p\hat z,
\qquad
\mathbf k_2=q(\sin\theta,0,\cos\theta),
\qquad c=\cos\theta,
\]

and independent \(+\) and \(\times\) TT polarizations for each input wave.

Let

\[
L=|\mathbf K|=\sqrt{p^2+q^2+2pq c}.
\]

For equal positive frequency signs, the nonzero output TT polarization coefficients of the cross term \(G^{(2)}[h_1,h_2]\) are, in the chosen normalized output basis,

\[
A_{++\to +}
=\frac{(c-1)(c+1)}{4L^2}\,P_{++}(p,q,c),
\]

where

\[
\begin{aligned}
P_{++}={}&-c^2p^2q^2+2cp^3q+2cp^2q^2+2cpq^3\\
&+2p^4+2p^3q+5p^2q^2+2pq^3+2q^4,
\end{aligned}
\]

\[
A_{+\times\to\times}
=
\frac{q(c-1)(c+1)}{2L}(2p^2+pq+q^2),
\]

\[
A_{\times+\to\times}
=
\frac{p(c-1)(c+1)}{2L}(p^2+pq+2q^2),
\]

\[
A_{\times\times\to+}
=-\frac{pq(c-1)(c+1)}{2L^2}
(2cpq+2p^2+pq+2q^2).
\]

(The overall sign changes with the convention for the Einstein operator/source; the angular factor is the invariant point of the test.)

Every physical TT coefficient contains

\[
\boxed{(1-c^2)}.
\]

Since the equal-sign wave denominator contains \(1-c\), all nonzero real resonant TT sources vanish and the quotient by the wave denominator is finite as \(c\to1\).

Repeating the calculation with opposite frequency signs gives the same global factor \((1-c^2)\). The corresponding wave denominator contains \(1+c\), so the nonzero mixed-sign resonance at \(c=-1\) also has vanishing TT source.

Status: `PROVED_HERE` by direct second-order Einstein-tensor calculation in TT gauge.

### Gauge-invariant interpretation

This is the classical field-equation version of the standard fact that an on-shell three-graviton amplitude with **real** Minkowski momenta vanishes: real massless three-point kinematics is collinear and the physical three-point matrix element vanishes.

Benincasa–Cachazo explicitly note that on-shell massless three-particle amplitudes vanish for real Minkowski momenta, while they can be nonzero for complex momenta.

---

## 4. Result of the real resonance test

For nonzero radiative output momentum,

\[
\boxed{
S_2^{TT}\big|_{\Phi=0,\ \mathrm{real}}=0.
}
\]

Therefore the specific falsifier proposed in the previous pass does **not** kill the invariant-graph route at 2PM.

Status: `PROVED_HERE`.

This agrees with the known absence of resonant three-wave gravitational-wave interactions in weak-wave analyses.

---

## 5. Stronger locality test: complexified three-graviton amplitude

The real-resonance pass is not sufficient for locality.

Assume there exists a **finite-jet local bilinear differential operator** \(F_2\) such that for every free linearized solution

\[
\boxed{
G^{(1)}[F_2(h,h)]+G^{(2)}[h,h]
=\text{pure gauge/constraint}
}
\]

in the physical TT sector.

Polarize in \(h_1,h_2\), contract with a third free TT solution \(h_3\), and integrate. The linearized Einstein operator is formally self-adjoint, hence

\[
\langle h_3,G^{(1)}F_2(h_1,h_2)\rangle
=
\langle G^{(1)}h_3,F_2(h_1,h_2)\rangle
=0
\]

modulo boundary terms.

Therefore the trilinear on-shell Einstein vertex would have to obey

\[
\boxed{
\langle h_3,G^{(2)}(h_1,h_2)\rangle=0
}
\]

for all on-shell modes.

A finite-order local differential identity with real coefficients analytically complexifies, so this conclusion must also hold for complex on-shell momenta.

But Einstein gravity has a nonzero complex three-graviton amplitude. For spin \(s=2\), the general massless three-point formula gives, for example,

\[
\boxed{
\mathcal M_3(1^-,2^-,3^+)
=\kappa
\left(
\frac{\langle12\rangle^3}{\langle23\rangle\langle31\rangle}
\right)^2
=\kappa\frac{\langle12\rangle^6}{\langle23\rangle^2\langle31\rangle^2},
}
\]

which is nonzero on the appropriate complex three-point branch.

Contradiction.

Therefore:

\[
\boxed{
\text{No finite-jet local bilinear }F_2
\text{ can reconstruct the generic common TT response.}
}
\]

Status: `PROVED_HERE`, using the `KNOWN_THEOREM` that Einstein gravity has the standard nonzero complex three-graviton amplitude.

### Scope

The no-go assumes:

- expansion about Minkowski;
- finite-order local differential/phase-space reconstruction (no inverse derivatives);
- analytic extension of the local identity to complexified linear solutions;
- reconstruction of the physical TT part for arbitrary free linearized data.

It does **not** exclude a pseudodifferential, elliptic, boundary-defined or global/deck reconstruction.

---

## 6. Normal-form interpretation of the surviving route

For real nonresonant modes one may formally define

\[
\boxed{
F_2^{TT}(k_1,k_2)
=-\frac{S_2^{TT}(k_1,k_2)}{D(k_1,k_2)}.
}
\]

The direct calculation shows the apparent nonzero real three-wave singularity is removable because numerator and denominator share the collinear factor.

This is analogous to a quadratic **normal-form transformation**: the price is that \(F_2\) is generically a bilinear pseudodifferential operator rather than a finite-derivative local tensor.

Status: `PROVED_HERE` as a formal Fourier-space construction away from zero modes; regularity/global existence of the full kernel is `OPEN`.

This is compatible with a reduced phase-space description becoming spatially nonlocal after constraints/gauge reduction, even when an underlying parent formulation is local. It is not compatible with the old hope for a pointwise/finite-jet map between the physical metrics.

---

## 7. Zero-mode / memory exception

There is a separate resonant corner:

\[
\sigma_1=-\sigma_2,
\qquad
\mathbf k_2=-\mathbf k_1,
\qquad
p=q,
\]

for which

\[
\Omega=0,
\qquad
\mathbf K=0.
\]

The usual TT projector is undefined at \(K=0\). This is the DC/backreaction sector produced by a mode and its conjugate. It includes the familiar quadratic energy/Coulomb/memory information rather than a nonzero-momentum radiative three-wave mode.

The previous Bondi/ADM results already show that such common zero/soft sectors are nontrivial.

Status: `PROVED_HERE` as a kinematic separation; its full reconstruction is `OPEN`.

This sector may require elliptic constraints and/or boundary history even if the nonzero-momentum TT normal form is instantaneous.

---

## 8. Consequence for the Born–Janus architecture

The local options have narrowed again.

### Now refuted

- pointwise metric-only conjugation;
- algebraic Holst reconstruction;
- uniquely eliminable algebraic soldering;
- shared-normal configuration-only HDA;
- mean-connection midpoint;
- local hyperbolic multiplier reconstruction;
- **finite-jet local invariant graph for the generic common TT at 2PM**.

### Still viable

1. **Spatially nonlocal/pseudodifferential invariant graph on reduced phase space.**
2. **Elliptic constraint reconstruction on each Cauchy slice.**
3. **Boundary/scattering reconstruction** selecting the particular common solution.
4. **Global two-sheet/deck reconstruction** in which locality is restored on the covering geometry but not as a pointwise map on one sheet.
5. A topological/degenerate auxiliary sector with no local propagating pair.

The result therefore does not kill the one-phase-space program, but it kills the strongest version of its locality assumption.

---

## 9. Next decisive tasks

1. Construct the explicit bilinear **pseudodifferential normal-form kernel** \(F_2^{TT}\) in reduced ADM variables and determine its low-frequency/collinear regularity.
2. Treat \(K=0\) separately using the Hamiltonian/momentum constraints and Bondi memory/charge balance.
3. Test whether the resulting nonlocal-on-slice graph is symplectic/compatible with the Dirac reduction and JSG grading.
4. Decide whether such a nonlocal reconstruction can arise from a **local theory on a two-sheet/global parent geometry**, rather than from a nonlocal matter action on one sheet.

---

## External references

- P. Benincasa, F. Cachazo, *Consistency Conditions on the S-Matrix of Massless Particles*, arXiv:0705.4305. Their Sec. III gives the general complex three-particle amplitudes; for spin 2, Eq. (13) gives the nonzero `--+` / `++-` graviton structures, while the real Minkowski three-particle amplitude vanishes.
- J. Shatah, *Normal forms and quadratic nonlinear Klein–Gordon equations*, Commun. Pure Appl. Math. 38 (1985) 685–696, DOI 10.1002/cpa.3160380516 — reference for the normal-form viewpoint.
- S. Galtier, S. V. Nazarenko, *Turbulence of Weak Gravitational Waves in the Early Universe*, arXiv:1703.09069 — independent weak-wave analysis reporting absence of resonant three-wave interactions in its GR wave setting.
