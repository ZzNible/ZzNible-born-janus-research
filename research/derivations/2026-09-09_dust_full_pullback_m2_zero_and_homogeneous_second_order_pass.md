# Dust full pullback: `[m_2]=0` and homogeneous second-order Janus PASS

**Date:** 2026-09-09

## Purpose

The preceding pass reduced the homogeneous second-order Janus dust benchmark to one scalar question.  Around the common Milne branch, the ordinary one-parent FLRW gravitational constraint gives exactly the published Janus common forcing provided the effective homogeneous dust/descriptor block has no nontrivial quadratic class:

\[
\boxed{[m_2]=0.}
\]

The remaining task was therefore to compute that class from the **actual strict two-own-sheet/reference-leaf dust pullback**, rather than assume it.

For the source-audited matter-era benchmark the result is positive:

> in the common chronological gauge used by the 2021 Janus dust solution, homogeneous comoving pressureless dust has an own-sheet scalar Hamiltonian equal to its conserved rest-energy charge; it is independent of the spatial scale factor, the published dust compatibility factor is `V=W=1`, the homogeneous shift vanishes, and the lapse pull-over is the identity.  After the already-selected orientation of the minus scalar block, the complete homogeneous parent dust contribution is exactly the signed affine charge `E_+-E_-`.  Hence its quadratic coefficient vanishes identically.

Thus the open class computed in the previous note closes:

\[
\boxed{[m_2]_{dust}=0.}
\]

Combining this with the previously derived gravitational second jet gives a genuine homogeneous `O(E^2)` PASS for the strict common-time pressureless-dust specialization of the one-parent construction.

This does **not** settle the radiation sector, inhomogeneous dust perturbations, the mixed zero/nonzero HDA beyond the already proved reference-leaf class, or higher orders.

---

## 1. Source-audited Janus dust data

The 2021 Janus matter/radiation paper introduces a **common chronological marker** `x^0` and writes the two homogeneous metrics in the form

\[
\boxed{
 ds_+^2=-(dx^0)^2+a^2(x^0)\,d\Sigma_k^2,
}
\]

\[
\boxed{
 ds_-^2=-(dx^0)^2+b^2(x^0)\,d\Sigma_{\bar k}^2.
}
\]

Status: `SOURCE_JANUS`.

Therefore, in this published comparison gauge, the two metric lapses have equal magnitude:

\[
\boxed{N_+=N_-=1}
\]

in `x^0` units.

Status: `SOURCE_JANUS` / direct reading of the displayed metric ansatz.

For the pressureless matter era, the compatibility conditions of the published coupled equations give

\[
\boxed{V=W=1.}
\]

Status: `SOURCE_JANUS` (2021 dust compatibility equation).

The same compatibility calculation gives the generalized conserved dust energy

\[
\boxed{
E_{cos}
=\rho_+c_+^2a^3
+\rho_-c_-^2b^3
=\mathrm{const},
}
\]

where the negative-sector density is signed in the Janus convention.

Status: `SOURCE_JANUS`.

Equivalently, writing a positive magnitude for the negative-sector own-sheet rest-energy,

\[
\mathcal E_-:=-\rho_-c_-^2b^3>0,
\]

and

\[
\mathcal E_+:=\rho_+c_+^2a^3>0,
\]

one has

\[
\boxed{E_{cos}=\mathcal E_+-\mathcal E_-.}
\]

Status: `PROVED_HERE` as the dictionary between the signed Janus density and positive own-sheet canonical energy magnitude.

---

## 2. Homogeneous canonical pressureless dust

For a standard canonical dust model, after imposing the homogeneous comoving sector so that the dust momentum density vanishes, the scalar dust Hamiltonian reduces to

\[
\boxed{H_d[N]=N\,\mathcal E_d,}
\]

where `mathcal E_d` is the conserved comoving rest-energy charge.

Status: `KNOWN_THEOREM` / standard homogeneous reduction of canonical pressureless dust (Brown--Kuchar/Schutz-type dust representatives give the same comoving scalar block).

The crucial property is

\[
\boxed{\partial_a\mathcal E_d=0}
\]

when `mathcal E_d` is used as the conserved canonical charge.  Equivalently `rho a^3=const.` and pressure is zero.

Status: `KNOWN_THEOREM` / pressureless-dust conservation law.

Thus for each own-sheet sector,

\[
\boxed{
H_{d,+}[N_+]=N_+\mathcal E_+,
\qquad
H_{d,-}[N_-]=N_-\mathcal E_-.
}
\]

Status: `PROVED_HERE` specialization of the standard dust block.

No Taylor coefficient of the spatial metric readout enters these homogeneous comoving dust Hamiltonians.

Status: `PROVED_HERE`.

In particular, the metric jets `f_1,f_2,...` that are essential for KG/radiation volume response do not generate an intrinsic homogeneous dust `m_2` term.

Status: `PROVED_HERE`.

---

## 3. Oriented minus scalar block

The Born--Janus architecture keeps the minus own-sheet matter phase space healthy and positive-energy in its own physical time, but embeds its **normal parent generator** with the already-selected opposite time/orientation sign.

Use

\[
\boxed{
\widehat H_{d,-}[N]:=-H_{d,-}[N]
}
\]

for the oriented scalar block, while the spatial-diffeomorphism block retains its standard orientation convention.

Status: completion convention already used throughout the one-parent construction.

This does not change the positive own-sheet canonical charge `mathcal E_-`; it changes how the antichronous sheet normal is represented in the single parent scalar generator.

Status: `PROVED_HERE` as a distinction between own-sheet energy and parent orientation.

At the constraint-algebra level the sign is compatible with the standard matter HDA:

\[
\{ -H[N],-H[M]\}=\{H[N],H[M]\}=D[v],
\]

and

\[
\{D[V],-H[N]\}=-H[\mathcal L_VN].
\]

Status: `PROVED_HERE` by direct Poisson-sign bookkeeping.

Thus the orientation is not equivalent to introducing a second negative kinetic gravitational mode.

Status: `PROVED_HERE` as a scope statement.

---

## 4. Homogeneous descriptor pull-over in the source gauge

The exact reference-leaf normal descriptor on the normalized slice has the form

\[
\Phi(N,0)
=\left(\lambda N,0\right)
\]

in a homogeneous configuration: all spatial-gradient/shift terms vanish.

Status: previous `PROVED_HERE` specialized to the homogeneous zero mode.

The source-audited Janus dust metrics use the same chronological marker with equal lapse magnitudes.  To compare to that target in the same common-marker gauge, the oriented relative lapse is therefore fixed to

\[
\boxed{\lambda_{dust}=1.}
\]

Status: `PROVED_HERE` as the descriptor identification required by the displayed `SOURCE_JANUS` common-time metric gauge; not asserted in arbitrary gauges or in the radiation variable-constant regime.

Hence

\[
\boxed{\ell_1=\ell_2=\cdots=0}
\]

for the homogeneous pressureless-dust descriptor in this source comparison gauge.

Status: `PROVED_HERE`.

The published compatibility result `V=W=1` in the dust era is an independent source-level consistency check that no additional scale-factor-dependent cross-weight is required in this homogeneous matter regime.

Status: `SOURCE_JANUS` for `V=W=1`; interpretation as consistency with the one-parent descriptor is `PROVED_HERE` at the benchmark level, not an identification of `V,W` with `lambda` as tensors in the full theory.

---

## 5. Exact homogeneous parent dust pullback

The strict one-parent matter contribution is

\[
C_{m,dust}^{hom}[N]
=H_{d,+}[N]
+\widehat H_{d,-}[\Phi(N)].
\]

Status: specialization of the strict completion candidate.

Using Sections 2--4,

\[
H_{d,+}[N]=N\mathcal E_+,
\]

\[
\widehat H_{d,-}[\Phi(N)]
=-N\mathcal E_-.
\]

Therefore

\[
\boxed{
C_{m,dust}^{hom}[N]
=N(\mathcal E_+-\mathcal E_-)
=N E_{cos}.
}
\]

Status: `PROVED_HERE`.

This equality is exact in the homogeneous comoving dust block; it is not merely its first-order Taylor approximation.

Status: `PROVED_HERE`.

Consequently there is no dependence on the relative scale-factor readout `a/b` in this block and no nonlinear dust Taylor correction generated by `f_1`, `f_2`, or homogeneous `phi_1,phi_2`.

Status: `PROVED_HERE`.

---

## 6. Vanishing of the quadratic effective matter/descriptor class

Write the normalized homogeneous matter/descriptor contribution in the notation of the preceding note,

\[
\mathfrak C_m
=E\,m_1(T)+E^2m_2(T;r,\pi)+O(E^3).
\]

Status: definition.

Section 5 shows that the complete homogeneous dust pullback is exactly affine in the signed conserved charge.  Therefore

\[
\boxed{m_2=0}
\]

in the common-marker representative.

Status: `PROVED_HERE`.

A fortiori its class modulo the first-order constraint ideal vanishes:

\[
\boxed{
[m_2]_{dust}=0
\quad\text{in}\quad
\mathcal F/\langle\mathfrak C^{(1)}\rangle.
}
\]

Status: `PROVED_HERE`.

This closes the open scalar test from `2026-09-09_milne_dust_parent_constraint_second_jet_exact_match.md` for the homogeneous comoving pressureless-dust specialization.

---

## 7. Homogeneous second-order Janus PASS

The previous gravitational calculation proved

\[
\mathfrak C_G^{(2)}
=-2(S'+S)+4r^2-2r\pi-\pi^2.
\]

Status: previous `PROVED_HERE`.

The full second-order parent constraint is

\[
\mathfrak C_G^{(2)}+m_2=0.
\]

Since

\[
[m_2]_{dust}=0,
\]

we obtain

\[
\boxed{
S'+S
=2r^2-r\pi-\frac12\pi^2.
}
\]

Status: `PROVED_HERE`.

But the 2021 Janus dust target independently satisfies exactly

\[
\boxed{
(\partial_T+1)S_2^{Janus}
=2r^2-r\pi-\frac12\pi^2.
}
\]

Status: previous `PROVED_HERE` from `SOURCE_JANUS` first integrals.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: the strict common-time one-parent pressureless-dust pullback reproduces the source-audited Janus homogeneous common forcing through }O(E^2),
}
\]

modulo the allowed unforced common synchronization mode in the kernel of `partial_T+1`.

This is the first point in the project where the linear Janus sign, the absolute dust normalization, and the nonlinear common second-order forcing are all reproduced by the **same one-parent homogeneous canonical structure** without inserting an independent even mode.

Status: `PROVED_HERE` within the declared homogeneous dust scope.

---

## 8. Why this is not a dust-specific sleight of hand

The vanishing of `m_2` is not obtained by choosing a quadratic counterterm to cancel the gravitational mismatch.  It follows from three independently fixed facts:

1. comoving pressureless dust carries a conserved rest-energy scalar Hamiltonian independent of the scale factor;
2. the source-audited dust solution uses a common chronological marker with equal lapse magnitudes;
3. the published dust compatibility conditions give `V=W=1` and an affine conserved signed energy.

Statuses: item 1 `KNOWN_THEOREM`; items 2--3 `SOURCE_JANUS`; their combination in the one-parent pullback `PROVED_HERE`.

Thus the nonlinear `E^2` common response comes entirely from the curvature of the **one gravitational constraint**, not from a hidden second gravitational coordinate.

Status: `PROVED_HERE`.

---

## 9. Important limitation: dust is maximally degenerate for the volume/readout test

For pressureless dust,

\[
\boxed{p=0.}
\]

Status: definition.

Therefore the homogeneous own-sheet Hamiltonian loses precisely the volume dependence that made the radiation scalar sector a strong discriminator in earlier passes.

Status: `PROVED_HERE` / standard thermodynamic Hamiltonian relation.

The present PASS must therefore **not** be generalized silently to radiation or arbitrary `w`.

Status: scope discipline.

Indeed the 2021 source itself changes the compatibility factor in the radiation era to

\[
\boxed{V=b/a,\qquad W=a/b,}
\]

and the conserved energy changes to fourth powers of the scale factors.

Status: `SOURCE_JANUS`.

Hence radiation is the natural next homogeneous nonlinear falsifier: unlike dust, its matter/descriptor block has a nontrivial second jet and can test whether the strict one-parent volume/readout reconstruction has the correct coefficient rather than merely the correct parity.

Status: `PROVED_HERE` as research prioritization from the displayed source structure.

---

## 10. Revised frontier

### Closed in the homogeneous common-time dust benchmark

- linear odd source mode: `PROVED_HERE`;
- equal-magnitude sign lock: `PROVED_HERE`;
- absolute coefficient `8 pi G/(3c^4)`: `PROVED_HERE`;
- generalized signed dust charge dictionary: `PROVED_HERE`;
- source-audited common second-order forcing target: `PROVED_HERE`;
- gravitational second constraint jet: `PROVED_HERE`;
- full homogeneous dust pullback class `[m_2]=0`: `PROVED_HERE`;
- resulting one-parent `O(E^2)` match: `PROVED_HERE`.

### Still open

1. homogeneous radiation second-order coefficient;
2. inhomogeneous canonical dust/radiation mixed `0 x k` closure with the actual fluid variables;
3. zero/boundary/ADM-charge implementation outside the compact common-marker benchmark;
4. higher Janus orders in dust;
5. nonlinear full-field constraint rank and analytic well-posedness;
6. physical stationary energy / long-time stability in non-dispersive backgrounds;
7. QFT/vacuum/unitarity/soft-graviton consistency.

---

## Claim-status summary

- `SOURCE_JANUS`: the 2021 dust branch uses a common chronological marker for the two FLRW metrics.
- `SOURCE_JANUS`: dust compatibility gives `V=W=1` and conserved signed generalized energy `E_cos=rho_+ c_+^2 a^3+rho_- c_-^2 b^3`.
- `KNOWN_THEOREM`: homogeneous comoving pressureless dust has scalar Hamiltonian `H_d[N]=N E_d` with conserved rest-energy charge independent of the scale factor.
- `PROVED_HERE`: with positive own-sheet charges `E_+,E_->0` and the already-selected minus normal orientation, the strict parent dust block is `N(E_+-E_-)`.
- `PROVED_HERE`: in the source common-marker gauge the homogeneous descriptor has `lambda=1`, zero shift and `ell_n=0`.
- `PROVED_HERE`: metric readout jets do not contribute to the homogeneous comoving dust scalar block.
- `PROVED_HERE`: the complete homogeneous dust matter/descriptor coefficient is exactly affine, hence `m_2=0` and `[m_2]=0` modulo the first-order constraint ideal.
- `PROVED_HERE`: combining this with the ordinary FLRW ADM gravitational second jet reproduces the synchronization-independent Janus dust common forcing exactly through `O(E^2)`.
- `REFUTED`: an independent second gravitational mode is required merely to reproduce the published dust common `E^2` response.
- `OPEN`: radiation second order, inhomogeneous fluid HDA, higher orders, strong-field/global and quantum tests.
