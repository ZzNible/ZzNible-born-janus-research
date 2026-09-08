# Reduced TT Schur-complement UV stability and the remaining IR frontier

**Date:** 2026-09-08

## Purpose

The previous pass established, in the explicit reference-leaf/configuration-only/canonical-KG class,

\[
\boxed{\mathcal O_2^{ref}=0}
\]

on a regular local nonzero-mode patch, together with preservation of local constraint rank and equality of the **primary TT kinetic Hessian** with the undeformed parent gravity scalar.

That does **not** prove reduced Hamiltonian stability.  After solving constraints and eliminating the scalar/matter response, the physical TT Hessian is a Schur complement and can in principle acquire a negative finite-frequency mode even when the primary kinetic block is healthy.

This note asks the next question in the required order:

> can the fixed reference-leaf completion generate a UV TT ghost/gradient instability at weak source, or is any possible instability necessarily an infrared/finite-frequency phenomenon?

The result is a local UV stability theorem under explicit operator assumptions.  The remaining stability problem is narrowed to the finite-frequency/IR spectrum and possible loss of invertibility of the eliminated scalar block.

---

## 1. Quadratic reduced system

Consider a source-rich background in the regular reference-leaf class and expand the gauge-fixed quadratic Hamiltonian in physical TT variables `h` and collectively eliminated scalar/non-TT variables `s`:

\[
\boxed{
H^{(2)}
=\frac12\langle \Pi_h,K_h\Pi_h\rangle
+\frac12\langle h,A_h h\rangle
+\langle h,Bs\rangle
+\frac12\langle s,A_s s\rangle.
}
\]

Here:

- `K_h` is the physical TT momentum Hessian;
- `A_h` is the direct TT configuration Hessian;
- `A_s` is the scalar/non-TT constrained response operator after gauge fixing;
- `B` is the TT--scalar/source mixing operator.

Status: definition / standard quadratic block decomposition.

From the preceding reference-leaf rank/kinetic pass,

\[
\boxed{K_h=K_{GR}}
\]

on the normalized slice through the tested order.

Status: previous `PROVED_HERE` in the declared class.

Thus any new instability at this stage must come from the reduced configuration/frequency operator, not from a second negative TT kinetic direction.

---

## 2. Schur complement

Assume `A_s` is invertible on the declared nonzero-mode domain with the fixed boundary prescription.  Eliminating `s` gives

\[
\boxed{s_*=-A_s^{-1}B^\dagger h.}
\]

Substitution yields the reduced TT operator

\[
\boxed{
A_{eff}=A_h-BA_s^{-1}B^\dagger.
}
\]

Status: `KNOWN_THEOREM` / standard Schur complement for a quadratic form.

If `A_s` is positive on the eliminated sector, then

\[
\boxed{BA_s^{-1}B^\dagger\ge0,}
\]

so the Schur correction is negative semidefinite:

\[
\boxed{A_{eff}\le A_h.}
\]

Status: `KNOWN_THEOREM` for positive self-adjoint `A_s`.

This is important: scalar relaxation can only soften the direct TT restoring operator in this sign convention.  Therefore positivity of the **direct** TT block alone is not enough.

---

## 3. Principal-order counting in the current class

On the hard TT sector the undeformed GR configuration operator is second order elliptic/hyperbolic-in-time with spatial principal symbol

\[
\boxed{\sigma_2(A_{GR})(x,k)=|k|^2\,I_{TT}}
\]

up to lapse/background normalization.

Status: `KNOWN_THEOREM` for the gauge-fixed GR TT principal operator on a regular Lorentzian background.

The current Born--Janus physical readout corrections are spatially pseudodifferential of order zero in the mixed TT--scalar channel: the common second metric jet contains an inverse Laplacian compensating the two derivatives in the scalar-curvature source.

Status: previous `PROVED_HERE` on the nonparallel mixed benchmark.

The direct source/readout correction to the TT configuration Hessian therefore has order at most zero relative to the GR hard operator:

\[
\boxed{A_h=A_{GR}+V_{TT},\qquad V_{TT}\in\Psi^0}
\]

on the declared hard patch.

Status: `PROVED_HERE` in the current perturbative/source-rich class, conditional on the previously fixed elliptic readout prescription.

For the eliminated scalar block, the regular gauge-fixed scalar operator has second-order elliptic principal part,

\[
\boxed{A_s\in\Psi^2,\qquad A_s^{-1}\in\Psi^{-2}}
\]

on a patch where its inverse exists.

Status: `KNOWN_THEOREM` for elliptic pseudodifferential inversion under the stated regularity/boundary assumptions.

The TT--scalar mixing comes from at most first derivatives of the canonical perturbations in the reduced quadratic Hessian,

\[
\boxed{B\in\Psi^1}
\]

for standard minimally coupled KG plus the current order-zero readout.

Status: `PROVED_HERE` by derivative counting in the declared ADM+KG class.

Hence

\[
\boxed{BA_s^{-1}B^\dagger\in\Psi^0.}
\]

Status: `PROVED_HERE` by pseudodifferential order composition `1+(-2)+1=0`.

Therefore

\[
\boxed{A_{eff}=A_{GR}+V_{eff},\qquad V_{eff}\in\Psi^0.}
\]

Status: `PROVED_HERE` under the regular invertible-scalar-block assumptions.

---

## 4. No UV change of the TT principal symbol

Because `V_eff` is order zero,

\[
\boxed{\sigma_2(A_{eff})=\sigma_2(A_{GR}).}
\]

Status: `PROVED_HERE`.

Consequently the Born--Janus second-order reference-leaf correction does not change the high-frequency TT characteristic cone or create a new high-frequency TT gradient sign.

Status: `PROVED_HERE` in the declared local class.

Combined with

\[
K_h=K_{GR}>0
\]

on the physical TT pair, this gives

\[
\boxed{
\text{no new UV TT kinetic ghost and no new UV TT gradient instability through the tested order.}
}
\]

Status: `PROVED_HERE` under the declared weak-field/local regularity assumptions.

This is a principal-symbol statement only.  It does not exclude finite-frequency tachyonic/negative modes.

---

## 5. Quantitative hard-mode positivity bound

Let the physical TT domain be restricted to Fourier/wave-packet support

\[
|k|\ge k_* >0.
\]

Suppose the undeformed TT quadratic form satisfies

\[
\boxed{\langle h,A_{GR}h\rangle\ge c_0 k_*^2\|h\|^2}
\]

for some `c_0>0` on the selected regular hard patch.

Status: `KNOWN_THEOREM` / standard coercive estimate once zero modes and low-frequency spectrum are excluded.

Let

\[
\boxed{\|V_{eff}\|_{op}\le \Lambda_{src}}
\]

on that packet space.

Then

\[
\langle h,A_{eff}h\rangle
\ge(c_0k_*^2-\Lambda_{src})\|h\|^2.
\]

Status: `PROVED_HERE` by the operator norm inequality.

Hence

\[
\boxed{
c_0k_*^2>\Lambda_{src}
\quad\Longrightarrow\quad
A_{eff}>0
}
\]

on the hard packet space.

Status: `PROVED_HERE`.

Thus any instability in a sufficiently weak source background is excluded above the explicit frequency threshold

\[
\boxed{k_{crit}=\sqrt{\Lambda_{src}/c_0}.}
\]

Status: `PROVED_HERE` as a sufficient bound.

---

## 6. Weak-source scaling

Let the background matter amplitude scale as

\[
\psi_{bg}\mapsto\eta\psi_{bg}.
\]

The stress/source is quadratic in the KG amplitude,

\[
T_{bg}=O(\eta^2).
\]

Status: `PROVED_HERE` for canonical KG.

The induced first background metric response and the source-dependent TT Hessian correction are therefore

\[
V_{eff}=O(\eta^2)
\]

at first nontrivial source order.

Status: `PROVED_HERE` in the perturbative weak-source class.

Accordingly

\[
\boxed{\Lambda_{src}=O(\eta^2),\qquad k_{crit}=O(|\eta|).}
\]

Status: `PROVED_HERE`.

So at arbitrarily weak source amplitude, the potentially dangerous spectral region collapses toward the infrared rather than extending to finite UV momentum.

Status: `PROVED_HERE`.

This agrees with the earlier Gaussian hard-pump result in which the first-Born TT amplification scaled as `O(eta^2)` rather than remaining order one at vanishing matter amplitude.

Status: consistency check with previous `PROVED_HERE` / `NUMERICAL_EVIDENCE` results; no new theorem inferred from the numerical calculation.

---

## 7. Relation to the previous neutral-source factor two

An earlier hard-background calculation found, for two identical neutral KG backgrounds and the same scalar response prescription,

\[
\boxed{P_{N,eff}-D=2(P_{1,eff}-D).}
\]

Status: previous `PROVED_HERE` in that benchmark.

This doubles the source-induced order-zero correction at **fixed background per sector** but does not alter its pseudodifferential order.

Therefore the current hard positivity criterion becomes schematically

\[
\boxed{c_0k_*^2>2\Lambda_{1,src}}
\]

for that neutral two-sector comparison.

Status: `PROVED_HERE` as direct substitution of the previous factor-two relation into the coercive bound.

At fixed **total** matter pump energy rather than fixed per-sector amplitude, the earlier normalization analysis showed that this factor two is not an invariant enhancement.

Status: previous `PROVED_HERE`.

Hence no universal instability claim follows from the factor two alone.

---

## 8. Scalar-block invertibility is now a genuine stability boundary

The Schur complement exists only while

\[
\boxed{A_s^{-1}\text{ exists on the declared domain}.}
\]

Status: logical necessity / `KNOWN_THEOREM`.

The project has already encountered the analogous York/FP chart horizon: an elliptic scalar operator can lose invertibility when a low mode crosses zero.

This is not automatically a physical instability; it may be a gauge-chart singularity if it occurs only in the FP gauge operator.  But for the **physical eliminated scalar Hessian** `A_s`, loss of positivity/invertibility can make the Schur complement singular and is therefore dynamically relevant.

Status: `PROVED_HERE` as the distinction between gauge FP singularity and physical scalar Hessian singularity.

Thus the next stability calculation must keep these two operators separate:

\[
\boxed{\mathcal M_{FP}\neq A_s^{phys}.}
\]

Status: `PROVED_HERE` as a bookkeeping/interpretive distinction.

Confusing their zero modes would turn a coordinate horizon into a false tachyon, or vice versa.

---

## 9. The remaining instability problem is finite-frequency / IR

Under the assumptions above, the UV is controlled:

\[
\boxed{
K_h>0,
\qquad
\sigma_2(A_{eff})=\sigma_2(A_{GR}),
\qquad
A_{eff}>0\text{ for }|k|>k_{crit}.
}
\]

Status: `PROVED_HERE`.

Therefore any new instability through the tested order must arise from at least one of:

1. a finite-frequency negative eigenvalue of `A_eff`;
2. an actual zero/negative mode of the physical scalar block `A_s` entering the Schur complement;
3. a boundary/zero-mode sector excluded from the local elliptic inverse;
4. breakdown of the weak-source/reference-leaf perturbative patch;
5. a higher-Janus-order horizontal momentum dependence outside the current configuration-only class.

Status: `PROVED_HERE` as exhaustion relative to the stated assumptions.

The stability frontier is therefore no longer "is there a TT ghost?" but

\[
\boxed{
\lambda_{min}(A_{eff})\stackrel{?}{\ge}0
\quad\text{in the finite-frequency source-rich sector}.}
\]

Status: `OPEN` / current next spectral problem.

---

## 10. Best next benchmark

A free massive KG field has no nontrivial globally regular finite-energy stationary localized lump on Minkowski, so a literal static free-KG star is unavailable.

Status: previous `KNOWN_THEOREM`.

The cleanest next benchmark is therefore one of the following, with a fixed boundary prescription:

- a compact-support **instantaneous canonical KG data set** used only as an elliptic Hessian snapshot;
- a finite exact KG wave packet with time-dependent `A_eff(t)` and energy estimate rather than a stationary eigenvalue problem;
- a self-gravitating scalar configuration only after the background model itself is explicitly specified and checked.

Status: research-design options; no result claimed.

For the present perturbative program the first option is the smallest falsifier.  Choose nonparallel TT/source Fourier packets, build the fixed `V_eff`, and compute

\[
\boxed{\inf\operatorname{spec} A_{eff}}
\]

on the finite packet subspace.

A negative eigenvalue would be `NUMERICAL_EVIDENCE` first and should then be converted into an analytic compact-support witness if possible.

A positive spectrum over one packet family is only benchmark evidence, not a theorem for all source data.

---

## 11. Consequence for the project sequence

The current reference-leaf candidate has now passed, locally and perturbatively:

- kinematic one-phase-space grading;
- first-order source sign and first deformation cocycle;
- second-order non-circular local closure in the declared KG/configuration class;
- local constraint-rank preservation;
- primary TT kinetic-sign/rank test;
- UV TT principal-symbol stability.

Statuses: previous/current `PROVED_HERE` in their explicitly declared local classes.

It has **not** yet passed:

- finite-frequency reduced Hamiltonian positivity;
- full hyperbolicity/well-posedness with the spatial pseudodifferential readout;
- global/zero-mode/Gribov/boundary consistency;
- higher deformation order;
- QFT/vacuum/unitarity/soft-graviton tests.

Statuses: `OPEN`.

Thus the mathematically disciplined next move is a finite-frequency reduced spectral calculation, not QFT and not another attempt to modify the architecture before a failure is seen.

---

## Claim-status summary

- `KNOWN_THEOREM`: eliminating an invertible quadratic scalar block gives the Schur complement `A_eff=A_h-BA_s^{-1}B^dagger`.
- `PROVED_HERE`: in the current reference-leaf/KG class the primary TT kinetic Hessian remains that of the undeformed parent gravity scalar.
- `PROVED_HERE`: direct source/readout TT corrections are order zero relative to the GR TT operator on the previously derived mixed elliptic benchmark.
- `PROVED_HERE`: with `B in Psi^1` and regular `A_s^{-1} in Psi^-2`, the Schur correction is `Psi^0`; therefore `A_eff=A_GR+V_eff` with `V_eff in Psi^0`.
- `PROVED_HERE`: the TT principal symbol is unchanged, so no new UV TT gradient instability appears through the tested order.
- `PROVED_HERE`: if `||V_eff||<=Lambda_src`, hard modes with `c0 k_*^2>Lambda_src` remain positive.
- `PROVED_HERE`: for weak canonical-KG source amplitude `eta`, `Lambda_src=O(eta^2)` and the sufficient danger threshold scales as `k_crit=O(|eta|)`.
- `PROVED_HERE`: the earlier neutral two-sector factor two changes the size but not the order of the source correction and is not a universal instability at fixed total energy.
- `PROVED_HERE`: physical scalar Hessian zero modes and FP gauge-operator zero modes must be distinguished; only the former enter the physical Schur-complement stability problem.
- `OPEN`: finite-frequency/IR spectrum of `A_eff`, physical scalar-block positivity, boundary/zero modes, global well-posedness, higher deformation order and QFT.
