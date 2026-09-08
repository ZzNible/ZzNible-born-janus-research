# Birman--Schwinger IR test and weak localized KG stability

**Date:** 2026-09-08

## Purpose

The preceding pass proved that, in the fixed reference-leaf/configuration-only/canonical-KG class,

\[
A_{eff}=A_{GR}+V_{eff},\qquad V_{eff}\in\Psi^0,
\]

with the same positive TT kinetic Hessian and the same UV principal symbol as the undeformed parent.  The remaining question was a possible finite-frequency / infrared negative mode.

This note sharpens that frontier in two ways.

1. It replaces the loose statement "look for `lambda_min(A_eff)<0`" by the exact **Birman--Schwinger criterion** for the negative Schur-complement channel.
2. It proves that a smooth localized weak canonical-KG background cannot generate an arbitrarily weak TT instability through the ordinary KG fluctuation-relaxation channel.  The dangerous coupling is form-small in three spatial dimensions, with an explicit sufficient bound and an explicit Gaussian benchmark.

The result is deliberately limited.  It does **not** yet control the complete gravitational scalar/conformal response, boundary/zero modes, or a strong/nonlocalized background.

---

## 1. First scope correction: a negative mode is not automatically a theory-level no-go

A source-rich background can be dynamically unstable already in ordinary GR+matter (for example through collapse/Jeans-type physics or an unstable self-gravitating equilibrium).  Therefore a finite-frequency negative eigenvalue of a quadratic operator is not by itself a Born--Janus pathology.

Status: `KNOWN_THEOREM` / standard background-stability logic.

The completion-specific question should compare the Born--Janus reduced TT operator to a **reference stable own-sheet operator** containing the ordinary GR propagation on the same chosen background:

\[
\boxed{
A_{BJ}=A_{ref}+\Delta V_{BJ}.
}
\]

Here `A_ref` contains the ordinary background geometry and matter effects one would already have without the Janus cross/readout deformation; `Delta V_BJ` is the additional completion-specific reduced correction.

Status: definition / corrected comparison problem.

A theory-level local falsifier is therefore a negative mode created by `Delta V_BJ` on a background/domain where `A_ref` is already known to be stable, or an unbounded/high-frequency negative direction.  The latter has already been excluded through the tested order in the current class.

Status: `PROVED_HERE` as the appropriate relative-stability criterion in the present perturbative program.

---

## 2. Exact Birman--Schwinger form of the Schur instability test

Start from the quadratic block

\[
Q[h,s]
=\frac12\langle h,A_hh\rangle
+\langle h,Bs\rangle
+\frac12\langle s,A_ss\rangle,
\]

with

\[
A_s>0
\]

on the tested scalar/non-TT subspace.

Eliminating `s` gives

\[
\boxed{
A_{eff}=A_h-B A_s^{-1}B^\dagger.
}
\]

Status: `KNOWN_THEOREM`.

Define

\[
C:=A_s^{-1/2}B^\dagger,
\qquad
S:=C^\dagger C=B A_s^{-1}B^\dagger\ge0.
\]

Then

\[
A_{eff}=A_h-C^\dagger C.
\]

Status: `PROVED_HERE` by factorization.

Assume `A_h>=0` on the tested TT domain.  For `mu>0`, define the scalar-space Birman--Schwinger operator

\[
\boxed{
K_{BS}(\mu)
:=C(A_h+\mu)^{-1}C^\dagger
=A_s^{-1/2}B^\dagger(A_h+\mu)^{-1}B A_s^{-1/2}.
}
\]

Status: definition.

Then

\[
\boxed{
-\mu\in\operatorname{spec}(A_{eff})
\quad\Longleftrightarrow\quad
1\in\operatorname{spec}(K_{BS}(\mu))
}
\]

with matching multiplicity under the standard compactness/domain hypotheses.

Status: `KNOWN_THEOREM` (Birman--Schwinger principle).

Thus the correct finite-frequency spectral observable is not the raw size of `B`, but the largest eigenvalue of the **dimensionless sandwiched operator** `K_BS(mu)`.

Status: `PROVED_HERE` as a direct consequence of the theorem.

---

## 3. Weak-source threshold theorem

Let the background source amplitude be `eta` and suppose

\[
B(\eta)=\eta B_1+O(\eta^2),
\qquad
A_s(\eta)=A_{s0}+O(\eta),
\qquad
A_h(\eta)=A_{h0}+O(\eta^2),
\]

with `A_s0>0` and `A_h0>=0`.

Status: assumptions defining the weak-source theorem; canonical KG mixing below satisfies the first scaling.

Then, whenever the zero-energy sandwiched operator is bounded,

\[
\boxed{
K_{BS}(0;\eta)
=\eta^2 K_1+o(\eta^2)
}
\]

in operator norm.

Status: `PROVED_HERE` by the displayed factorization and norm-continuity assumptions.

If

\[
\boxed{\|K_1\|<\infty,}
\]

there is therefore a nonzero weak-source interval

\[
\boxed{
|\eta|<\eta_c,
\qquad
\eta_c\ge \|K_1\|^{-1/2}+o(1),
}
\]

on which the Schur channel cannot create a negative TT eigenvalue.

Status: `PROVED_HERE` as a sufficient weak-source stability statement.

Therefore a **thresholdless** instability at arbitrarily small source amplitude requires failure of at least one regularity hypothesis, e.g.

- an unbounded zero-energy Birman--Schwinger operator;
- a zero resonance / loss of positivity of `A_s`;
- a nondecaying or sufficiently long-range attractive channel;
- a boundary/zero mode omitted from the regular patch.

Status: `PROVED_HERE` as exhaustion relative to the theorem's assumptions.

This is stronger than the previous hard-mode estimate: boundedness of `K_BS(0)` controls the entire gapless IR domain, not merely `|k|>k_*`.

Status: `PROVED_HERE`.

---

## 4. Canonical KG instantaneous benchmark

Now evaluate one physical matter-fluctuation channel explicitly.

Take flat reference spatial metric and a time-symmetric canonical free massive KG background

\[
\pi_\Phi=0,
\qquad
V(\Phi)=\frac12m^2\Phi^2,
\]

with smooth rapidly decaying `Phi(x)`.

Let

\[
q_{ij}=\delta_{ij}+\lambda h_{ij},
\qquad
\partial_jh^{ij}=0,
\qquad
h^i{}_i=0,
\]

and

\[
\phi=\Phi+\zeta\varphi.
\]

Status: benchmark definition.

The project normalization is

\[
C=C_G+\kappa C_m,
\qquad
\kappa=16\pi G.
\]

Status: project convention.

---

## 5. Direct TT matter quadratic term

For TT `h`,

\[
\sqrt q
=1-\frac{\lambda^2}{4}|h|^2+O(\lambda^3),
\]

\[
q^{ij}
=\delta^{ij}-\lambda h^{ij}
+\lambda^2(h^2)^{ij}+O(\lambda^3),
\]

so

\[
\sqrt q\,q^{ij}
=\delta^{ij}-\lambda h^{ij}
+\lambda^2\left[(h^2)^{ij}-\frac14|h|^2\delta^{ij}\right]
+O(\lambda^3).
\]

Status: `PROVED_HERE` by determinant and inverse-metric expansion.

The coefficient of `lambda^2` in the background KG energy is therefore

\[
\boxed{
Q_{dir}[h]
=\kappa\int d^3x\left[
\frac12(h^2)^{ij}\Phi_i\Phi_j
-\frac18|h|^2|\nabla\Phi|^2
-\frac18m^2\Phi^2|h|^2
\right].
}
\]

Status: `PROVED_HERE` by direct expansion.

Since

\[
(h^2)^{ij}\Phi_i\Phi_j=|h\nabla\Phi|^2\ge0,
\]

we obtain the lower bound

\[
\boxed{
Q_{dir}[h]
\ge
-\frac\kappa8
\int d^3x\,
\left(|\nabla\Phi|^2+m^2\Phi^2\right)|h|^2.
}
\]

Status: `PROVED_HERE`.

---

## 6. Exact TT--KG fluctuation mixing

The coefficient bilinear in `lambda*zeta` is

\[
\boxed{
b_\Phi(h,\varphi)
=-\kappa\int d^3x\,
h^{ij}\Phi_i\partial_j\varphi.
}
\]

Status: `PROVED_HERE`.

Because `h` is transverse and boundary terms vanish,

\[
\begin{aligned}
b_\Phi(h,\varphi)
&=\kappa\int d^3x\,\varphi\,\partial_j(h^{ij}\Phi_i)\\
&=\kappa\int d^3x\,\varphi\,h^{ij}\Phi_{ij}.
\end{aligned}
\]

Hence

\[
\boxed{
b_\Phi(h,\varphi)
=\kappa\langle \varphi,C_\Phi h\rangle,
\qquad
C_\Phi h:=h^{ij}\partial_i\partial_j\Phi.
}
\]

Status: `PROVED_HERE`.

This is a useful sharpening of the earlier coarse derivative count: **after TT transversality, the canonical-KG mixing is order zero in the TT perturbation**, with its derivative carried entirely by the fixed background Hessian.

Status: `PROVED_HERE` for this flat TT/time-symmetric KG subchannel.

The scalar fluctuation Hessian is

\[
\boxed{A_\phi=-\Delta+m^2>0.}
\]

Status: `KNOWN_THEOREM` for free massive KG.

Minimizing over the physical KG fluctuation is a valid positivity test because `A_phi>0`; it gives the exact Schur softening

\[
\boxed{
Q_{Schur}[h]
=-\frac\kappa2
\langle C_\Phi h,(-\Delta+m^2)^{-1}C_\Phi h\rangle.
}
\]

Status: `PROVED_HERE` by completing the square.

This operation is only a quadratic-form test; the KG fluctuation remains a physical DOF in the full theory.

Status: `PROVED_HERE` as scope control.

---

## 7. Global all-frequency form bound in three spatial dimensions

Let `C_S` be the Sobolev constant in

\[
\|u\|_{L^6}\le C_S\|\nabla u\|_{L^2}.
\]

Let `C_H` be a constant such that

\[
\langle f,(-\Delta)^{-1}f\rangle
\le C_H\|f\|_{L^{6/5}}^2.
\]

Status: `KNOWN_THEOREM` (Sobolev / Hardy--Littlewood--Sobolev).

Since

\[
(-\Delta+m^2)^{-1}\le(-\Delta)^{-1}
\]

as positive quadratic forms,

\[
\begin{aligned}
\langle C_\Phi h,(-\Delta+m^2)^{-1}C_\Phi h\rangle
&\le C_H\|C_\Phi h\|_{6/5}^2\\
&\le C_H\|\nabla^2\Phi\|_{3/2}^2\|h\|_6^2\\
&\le C_HC_S^2\|\nabla^2\Phi\|_{3/2}^2\|\nabla h\|_2^2.
\end{aligned}
\]

Status: `PROVED_HERE` by HLS, Holder and Sobolev.

Similarly,

\[
\int (|\nabla\Phi|^2+m^2\Phi^2)|h|^2
\le
C_S^2
\bigl\||\nabla\Phi|^2+m^2\Phi^2\bigr\|_{3/2}
\|\nabla h\|_2^2.
\]

Status: `PROVED_HERE`.

If the reference TT gravitational quadratic form satisfies

\[
Q_G[h]\ge c_G\|\nabla h\|_2^2,
\]

then the KG matter-gradient channel obeys

\[
\boxed{
\begin{aligned}
Q_{G+KG,eff}[h]
\ge\Bigg[
 c_G
&-\frac\kappa8C_S^2
\bigl\||\nabla\Phi|^2+m^2\Phi^2\bigr\|_{3/2}\\
&-\frac\kappa2C_HC_S^2
\|\nabla^2\Phi\|_{3/2}^2
\Bigg]\|\nabla h\|_2^2.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Therefore the sufficient condition

\[
\boxed{
\frac\kappa8C_S^2
\bigl\||\nabla\Phi|^2+m^2\Phi^2\bigr\|_{3/2}
+\frac\kappa2C_HC_S^2
\|\nabla^2\Phi\|_{3/2}^2
<c_G
}
\]

implies positivity of this TT+KG fluctuation quadratic channel on the **entire** `H^1(R^3)` TT domain, including arbitrarily small spatial momentum.

Status: `PROVED_HERE`.

Thus a smooth localized weak KG background does **not** force a thresholdless IR TT instability through this channel.

Status: `PROVED_HERE`.

---

## 8. Weak-amplitude consequence

Scale

\[
\Phi=\eta\Phi_0.
\]

Then

\[
\bigl\||\nabla\Phi|^2+m^2\Phi^2\bigr\|_{3/2}
=\eta^2
\bigl\||\nabla\Phi_0|^2+m^2\Phi_0^2\bigr\|_{3/2},
\]

and

\[
\|\nabla^2\Phi\|_{3/2}^2
=\eta^2\|\nabla^2\Phi_0\|_{3/2}^2.
\]

Status: `PROVED_HERE` by homogeneity of the norms.

Hence the relative form bound is `O(eta^2)` and there exists an explicit nonzero `eta_c` below which this full all-frequency KG channel is positive.

Status: `PROVED_HERE`.

This upgrades the previous statement `k_crit=O(|eta|)`: for sufficiently localized three-dimensional KG data satisfying the displayed form assumptions, the apparent danger region does not merely shrink toward `k=0`; it disappears entirely below a finite source threshold in this channel.

Status: `PROVED_HERE`.

---

## 9. Explicit Gaussian benchmark

Take

\[
\boxed{
\Phi(r)=A\exp\left(-\frac{r^2}{2R^2}\right).
}
\]

Status: benchmark definition.

The required norms can be evaluated or bounded explicitly.

First,

\[
\boxed{
\|\Phi^2\|_{3/2}
=\frac{2\pi}{3}A^2R^2.
}
\]

Status: `PROVED_HERE` by direct radial Gaussian integration.

Second,

\[
\boxed{
\||\nabla\Phi|^2\|_{3/2}
=\left(\frac{32\pi}{27}\right)^{2/3}A^2.
}
\]

Status: `PROVED_HERE`.

Therefore, by the triangle inequality,

\[
\boxed{
\bigl\||\nabla\Phi|^2+m^2\Phi^2\bigr\|_{3/2}
\le
A^2\left[
\left(\frac{32\pi}{27}\right)^{2/3}
+\frac{2\pi}{3}(mR)^2
\right].
}
\]

Status: `PROVED_HERE`.

For the Frobenius norm of the Hessian,

\[
|\nabla^2\Phi|
=\frac{|\Phi|}{R^2}
\sqrt{u^4-2u^2+3},
\qquad u=r/R,
\]

so

\[
\boxed{
\|\nabla^2\Phi\|_{3/2}
=C_{Hess}\,A,
}
\]

with

\[
\boxed{
C_{Hess}
=\left[
4\pi\int_0^\infty du\,
 u^2e^{-3u^2/4}
 (u^4-2u^2+3)^{3/4}
\right]^{2/3}
\approx9.314020915.
}
\]

Status: `PROVED_HERE`; the final decimal is `NUMERICAL_EVIDENCE` from direct high-precision quadrature of the displayed one-dimensional integral.

Using the sharp three-dimensional Sobolev quadratic constant

\[
\boxed{
C_S^2=S_3=\frac{4^{2/3}}{3\pi^{4/3}}
\approx0.1825515715,
}
\]

and the dual bound `C_H=S_3`, the sufficient Gaussian positivity condition becomes

\[
\boxed{
\kappa A^2
\left[
1.50031
+0.0477919\,(mR)^2
\right]
<c_G,
}
\]

where the decimals are rounded upward only at the shown precision.

Status: `PROVED_HERE` for the analytic bound with the displayed exact constants/integral; decimal coefficients are `NUMERICAL_EVIDENCE`.

In the standard flat TT normalization of the project scalar where the GR gradient coefficient is `c_G=1/4`, this sufficient condition reads approximately

\[
\boxed{
\kappa A^2
<
\frac{0.25}{1.50031+0.0477919(mR)^2}.
}
\]

Status: `PROVED_HERE` conditional on that standard TT normalization; the numerical decimal is `NUMERICAL_EVIDENCE`.

This is deliberately conservative: it drops the positive term `|h nabla Phi|^2/2` and uses norm inequalities rather than the exact Birman--Schwinger eigenvalue.

Status: `PROVED_HERE`.

---

## 10. Two independent matter sectors

For independent `+` and `-` KG fluctuations with positive scalar Hessians, the two ordinary KG relaxation Schur terms add as nonnegative softening operators before the overall minus sign:

\[
\boxed{
S_{KG,total}
=S_{KG,+}+S_{KG,-}\ge0.
}
\]

Status: `PROVED_HERE` by canonical independence and positivity of each scalar block.

The sufficient form bound of Section 7 therefore generalizes by summing the two sector norms.

Status: `PROVED_HERE`.

For identical backgrounds at fixed amplitude per sector this produces the expected factor two in the conservative bound.  At fixed total matter energy the factor is convention/normalization dependent and is not a universal Janus enhancement.

Status: previous/current `PROVED_HERE` scope statement.

---

## 11. What this result eliminates

For the smooth localized time-symmetric free-KG channel just analyzed,

\[
\boxed{
\texttt{REFUTED: arbitrarily weak localized KG matter necessarily creates an IR TT negative mode through scalar relaxation.}
}
\]

Status: `REFUTED` in the explicit benchmark class.

Likewise,

\[
\boxed{
\texttt{REFUTED: the gapless nature of }-\Delta\texttt{ alone implies a thresholdless weak-source instability in three spatial dimensions.}
}
\]

Status: `REFUTED` under the displayed `L^{3/2}` / HLS regularity conditions.

The reason is that the correct low-energy object is the sandwiched Birman--Schwinger operator, not `A_h^{-1}` by itself.

Status: `PROVED_HERE`.

---

## 12. What remains genuinely dangerous

The current finite-frequency/IR frontier is now smaller.  A new instability can still come from:

1. the **gravitational scalar/conformal response** rather than the ordinary physical KG fluctuation channel;
2. a nonlocalized/homogeneous or sufficiently long-range completion-specific attractive kernel for which `K_BS(0)` is unbounded;
3. an actual zero resonance or loss of positivity of the physical scalar Hessian `A_s^{phys}`;
4. zero/boundary modes excluded by the local inverse;
5. strong source amplitude beyond the form-small regime;
6. higher Janus order introducing horizontal physical momentum dependence.

Status: `PROVED_HERE` as exhaustion relative to all assumptions of this note.

The **next sharp calculation** is therefore not a blind diagonalization of arbitrary packet matrices.  It is to construct the Birman--Schwinger operator of the **gravitational scalar/conformal Schur channel** for a smooth localized source and test whether

\[
\boxed{
\|K_{BS,grav}(0)\|<\infty.
}
\]

Status: `OPEN`.

If finite, weak localized source stability follows by the same threshold argument.  If it diverges, identify the exact infrared asymptotic responsible (zero resonance, `1/r^p` tail, boundary charge, or gauge artifact) before interpreting it physically.

Status: `PROVED_HERE` as the next falsification logic; the outcome is `OPEN`.

---

## 13. Relation to Born--Janus versus ordinary GR

The explicit KG mixing derived in Sections 4--10 is a consequence of ordinary minimal matter coupling and therefore is **not itself a uniquely Janus interaction**.

Status: `PROVED_HERE` by construction.

Its value for the Born--Janus program is diagnostic: it proves that the generic physical-matter Schur softening is controllable and cannot be blamed automatically for a weak-source instability.  Any completion-specific failure must be isolated in the difference

\[
\boxed{\Delta V_{BJ}=A_{BJ}-A_{ref}}
\]

or in the gravitational constraint/readout response.

Status: `PROVED_HERE` as the corrected comparison principle.

This prevents an ordinary matter-background instability from being mislabeled as a Born--Janus no-go.

---

## Claim-status summary

- `KNOWN_THEOREM`: Birman--Schwinger converts negative eigenvalues of `A_h-C^dagger C` into unit eigenvalues of `C(A_h+mu)^-1C^dagger` under the standard operator hypotheses.
- `PROVED_HERE`: if the zero-energy sandwiched operator is bounded and `B=eta B1+...`, the Schur channel has a finite weak-source stability threshold rather than an arbitrarily weak instability.
- `PROVED_HERE`: for a flat time-symmetric free massive KG background, TT transversality reduces the `h--delta phi` mixing to `C_Phi h=h^{ij} partial_i partial_j Phi`, order zero in `h`.
- `PROVED_HERE`: the corresponding exact KG Schur softening is `-(kappa/2)<C_Phi h,(-Delta+m^2)^-1 C_Phi h>`.
- `PROVED_HERE`: Sobolev/HLS bounds give the explicit all-frequency sufficient positivity condition in Section 7.
- `PROVED_HERE`: smooth localized weak KG backgrounds therefore do not force a thresholdless IR TT instability through the ordinary KG fluctuation channel.
- `PROVED_HERE`: the Gaussian norms in Section 9 are analytic except for the displayed Hessian integral constant; its decimal value is `NUMERICAL_EVIDENCE`.
- `REFUTED`: gaplessness of the flat TT Laplacian alone implies arbitrarily weak localized-source instability in 3D.
- `REFUTED`: arbitrarily weak localized canonical-KG scalar relaxation necessarily destabilizes the TT sector.
- `PROVED_HERE`: a finite-frequency negative mode must be interpreted relative to a reference stable own-sheet background; an ordinary GR+matter background instability is not automatically a Born--Janus no-go.
- `OPEN`: boundedness / spectrum of the gravitational scalar-conformal Birman--Schwinger operator, physical scalar-block zero modes, boundary modes, strong-source regime, and higher-order momentum-dependent corrections.
