# JSG-graded linear projector: Bianchi pass and instantaneous normal no-go

**Date:** 2026-09-01

This pass corrects an over-strong assumption used in several previous no-go tests. The 2024 Janus Symplectic Group does **not** implement a uniform antipode on every physical quantity. Its coadjoint action gives the PT pattern `P^mu` odd while Lorentz moment/angular momentum is even. Therefore the previously tested branch `Gamma=-I on every physical metric direction` is only one subcase.

The new question is whether one can keep the free radiative graviton in the PT-related common sector while adding an extra minus sign only on the constrained/Coulomb response.

The result is twofold:

1. a linear source grading of this type is compatible with linear Bianchi/conservation and reproduces the JSG charge parity;
2. a purely instantaneous **spatial configuration-only** realization fails the arbitrary-lapse normal-equivariance test already around flat space. Restoring the full 4D grading requires momentum/descriptor/history/relational information. Under the existing two-matter HDA result, the needed nonlocal momentum correction cannot be inserted naively.

Thus the JSG reopening is real but does not yet provide a canonical completion.

All statuses use the project vocabulary.

---

## 1. Primary-source correction

The Janus Symplectic Group coadjoint action gives, for the torsor variables `(l,g,p,E,q)`,

\[
(C^\eta P^\nu T^\lambda)\cdot
\{\ell,g,p,E,q\}
=
\{\ell,(-1)^{\lambda+\nu}g,(-1)^\nu p,(-1)^\lambda E,(-1)^\eta q\}.
\]

Hence for `PT` (`lambda=nu=1`),

\[
\boxed{P^\mu\mapsto-P^\mu}
\]

while the Lorentz moment/angular momentum part is even.

**Status:** `SOURCE_JANUS`.

Therefore the earlier working hypothesis

\[
\Gamma|_{physical}=-I
\]

is not forced by the JSG source.

**Status:** `PROVED_HERE` as a source-audit correction.

---

## 2. Linear SVT decomposition and allowed grading

Fix a Minkowski background and a reference foliation. For every nonzero spatial momentum, the metric perturbation decomposes linearly as

\[
\boxed{
\operatorname{Sym}^2
=
G\oplus C_S\oplus C_V\oplus TT,
}
\]

where:

- `G` is the linear Diff/gauge image;
- `C_S` is the gauge-invariant constrained scalar sector;
- `C_V` is the gauge-invariant constrained vector sector;
- `TT` is the two-dimensional radiative tensor sector.

Let the corresponding projectors be `P_G,P_S,P_V,P_T`.

**Status:** `KNOWN_THEOREM` (linear scalar-vector-tensor decomposition).

A first JSG-inspired grading may therefore be written schematically as

\[
\Gamma_0
=P_G+P_T-P_S-P_V.
\]

It is an involution,

\[
\boxed{\Gamma_0^2=I.}
\]

**Status:** `PROVED_HERE`.

However the field-theoretically correct PT lift should include the base PT pullback `tau^*`. The natural linear candidate is therefore

\[
\boxed{
\Gamma_J
=\tau^*\bigl(P_G+P_T-P_S-P_V\bigr).
}
\]

Assuming the background projectors commute with PT,

\[
\boxed{\Gamma_J^2=I.}
\]

**Status:** `PROVED_HERE`.

On gauge directions,

\[
\Gamma_J(\mathcal L_\xi\eta)
=\mathcal L_{\tau_*\xi}\eta,
\]

so this is compatible with **one** parent Diff whose descriptor is pushed through the deck rather than with an independent `Diff_+ x Diff_-`.

**Status:** `PROVED_HERE` at linear order.

---

## 3. Conserved source sectors may carry different signs

A conserved stress tensor admits the corresponding spatial SVT decomposition. In Fourier language,

\[
T_{00}=\rho,
\]

\[
T_{0i}=ik_iq+q_i^T,
\]

and

\[
T_{ij}
=p\delta_{ij}
+\left(-k_ik_j+\frac13\delta_{ij}k^2\right)\pi
+ik_{(i}\pi^T_{j)}
+\pi^{TT}_{ij}.
\]

The conservation equations split into independent scalar and vector equations; the spatial TT piece is separately divergence-free.

Therefore multiplying the full scalar sector, vector sector and tensor sector by independent constant signs preserves conservation.

**Status:** `PROVED_HERE`.

Consequently the source grading adjoint to `Gamma_J`,

\[
\boxed{
T\mapsto
\tau^*\left(T_{TT}-T_S-T_V\right),
}
\]

maps conserved sources to conserved sources.

Hence the linear Bianchi identity does **not** force the TT source sign to equal the Coulomb/constraint sign.

**Status:** `PROVED_HERE`.

This is the central reason the mixed JSG grading is not killed by the old uniform-antipode argument.

---

## 4. JSG Poincare-charge parity from the constrained grading

For a localized source on a reference slice, define the folded constrained-sector action as `-P` (minus spatial parity) on the energy/momentum-carrying scalar/vector pieces. The TT anisotropic stress carries no total `P^mu` charge.

Then

\[
\boxed{P^\mu\mapsto-P^\mu.}
\]

The angular momentum integral contains one explicit factor of position, so the additional spatial parity gives a second minus sign:

\[
\boxed{J^{\mu\nu}\mapsto+J^{\mu\nu}.}
\]

**Status:** `PROVED_HERE` for localized linear sources.

Thus the JSG coadjoint grading can be reproduced without making the free TT graviton an antipodal field.

**Status:** `PROVED_HERE` at linear/source level.

---

## 5. Linear action and Bianchi consistency

Let `E` be the linearized Einstein/Jacobi operator and suppose `Gamma_J` is self-adjoint with respect to the metric-stress pairing on the chosen linear domain. Consider

\[
S^{(2)}
=\frac12\langle h,Eh\rangle
+S_m^+[h,\psi_+]
+S_m^-[\Gamma_Jh,\psi_-].
\]

Since

\[
\Gamma_J\mathcal L_\xi\eta
=\mathcal L_{\tau_*\xi}\eta,
\]

the two matter sectors transform under the same parent Diff, with the minus descriptor pushed by the fixed PT deck.

**Status:** `PROVED_HERE` at linear order.

The parent metric equation contains

\[
\boxed{T_++\Gamma_J^\dagger T_-.}
\]

Its constrained scalar/vector part has the relative JSG minus sign after folding, while its TT part has the common PT sign.

Because `Gamma_J^dagger` preserves source conservation sector by sector, the linear Bianchi identity is satisfied.

**Status:** `PROVED_HERE`.

This is a **new completion ansatz**, not a published Janus field equation.

**Status:** `CONJECTURE` beyond linear order.

---

## 6. Linearized Schwarzschild/Kerr benchmark

For the stationary mass perturbation,

\[
h_{00}\sim M/r,
\]

PT pullback leaves the radial profile even and the extra constrained-sector minus yields

\[
\boxed{M\mapsto-M.}
\]

For the gravitomagnetic spin perturbation,

\[
h_{0i}\sim \frac{(J\times x)_i}{r^3},
\]

spatial parity reverses the profile, while the extra constrained-sector minus reverses it again:

\[
\boxed{J\mapsto+J.}
\]

**Status:** `PROVED_HERE` at linearized Kerr order.

This agrees with the exact benchmark already found in the project, `M -> -M`, `J -> J`.

---

## 7. Why `Gamma = I-2 P_C` on the spatial metric alone is not enough

Now test the simplest instantaneous implementation on an ADM slice after factoring out the exact PT base map.

For the spatial metric let

\[
\boxed{
\Gamma_C=I-2P_C,
}
\]

where, for nonzero spatial Fourier momentum `r`,

\[
(P_CS)_{ij}
=\frac12\pi_{ij}\pi^{kl}S_{kl},
\qquad
\pi_{ij}=\delta_{ij}-\frac{r_ir_j}{r^2}.
\]

It leaves TT tensors even and flips only the transverse scalar metric direction.

Take the TT extrinsic-curvature mode

\[
K=\operatorname{diag}(1,-1,0)e^{iz}
\]

and an arbitrary lapse mode

\[
N=e^{ix}.
\]

The output momentum is

\[
r=(1,0,1).
\]

For this `r`,

\[
\pi=
\begin{pmatrix}
1/2&0&-1/2\\
0&1&0\\
-1/2&0&1/2
\end{pmatrix}.
\]

The scalar transverse projection of `NK` is nonzero:

\[
\pi^{ij}K_{ij}=-\frac12,
\]

hence

\[
\boxed{P_C(NK)=-\frac14\pi\neq0.}
\]

**Status:** `PROVED_HERE`.

The TT projection is also nonzero:

\[
\boxed{
P_T(NK)=
\begin{pmatrix}
3/8&0&-3/8\\
0&-3/4&0\\
-3/8&0&3/8
\end{pmatrix}
\neq0.
}
\]

**Status:** `PROVED_HERE`.

For constant lapse, `K` is TT, so any state-only minus extrinsic-curvature readout must agree with `K` on the physical TT part (modulo spatial gauge) if the radiative metric is kept even.

For nonconstant `N`, however,

\[
\Gamma_C(NK)=NK-2P_C(NK).
\]

A shift can only remove the gauge projection. Allowing a scalar lapse reaction `nu_N K`, the scalar projection requires

\[
\nu_N=-2,
\]

while the nonzero TT projection requires

\[
\nu_N=0.
\]

Contradiction.

Therefore

\[
\boxed{
\text{spatial configuration-only constrained-scalar flip}
}
\]

fails arbitrary-lapse normal equivariance already at the first nontrivial hard test.

**Status:** `REFUTED` under the flat/isotropic/q-only assumptions.

---

## 8. Why a pure-gauge embedding does not automatically remove this residual

The project previously proved that a pure-label embedding which enters only by a Diff dressing conjugates the physical normal/Maurer-Cartan residual; it cannot turn a nonzero physical residual into zero.

The residual in Section 7 has a nonzero transverse scalar component and is therefore not a spatial-Diff vertical term.

Thus merely dressing the q-only scalar projector by a pure-gauge clock does not rescue it.

**Status:** `REFUTED` for pure co-dressing, by the prior embedding theorem plus Section 7.

A surviving clock construction must alter the physical readout beyond mere conjugation, e.g. through momentum/normal/relational data.

**Status:** `CONJECTURE`.

---

## 9. The required repair and the two-matter HDA tension

To distinguish `NK` from a constant-lapse TT tensor while leaving the latter even, a repair must have access to output momentum/derivatives, normal data, or an independent relational tensor. At the flat isotropic background, a purely order-zero SO(3)-covariant map of `K` cannot vanish on every TT tensor for constant lapse and simultaneously generate the nonzero scalar projector of `NK` for variable lapse.

**Status:** `PROVED_HERE` by isotropic tensor classification.

A momentum-dependent repair therefore naturally requires a derivative/pseudodifferential projector such as `P_C`, so its momentum derivative `D_P q_-` is not multiplication/order-zero.

But the existing two-independent-matter mixed-HDA theorem requires the stress-visible `D_P q_-` to commute with arbitrary lapse multiplication; under the regularity assumptions this forces order zero.

**Status:** prior `PROVED_HERE`.

Therefore the naive instantaneous momentum repair is incompatible with the current separable two-matter HDA architecture.

**Status:** `REFUTED` for the naive pure-GR phase-space repair under the combined assumptions.

---

## 10. Precise status of the JSG reopening

### Survives

A mixed grading in which the free/radiative TT sector is PT-related while the constrained/Coulomb sector receives an additional minus sign:

- matches the primary JSG `P^mu odd / J even` pattern;
- preserves linear source conservation/Bianchi;
- reproduces linearized `M -> -M`, `J -> J`;
- avoids the old hard-TT antipode/five-graviton obstruction because it does not require `TT -> -TT`.

**Status:** `PROVED_HERE` at the stated linear/source level.

### Fails in the simplest canonical realization

A purely instantaneous spatial `q`-only projector `I-2P_C` fails arbitrary-lapse normal equivariance. A nonlocal momentum correction conflicts with the current two-matter mixed-HDA constraint.

**Status:** `REFUTED` under the documented assumptions.

### Still open

At least one genuinely new ingredient is required:

1. a non-pure-gauge relational/Born normal structure that supplies the needed refoliation reaction while adding no propagating TT pair;
2. a controlled non-separable cross-matter term in the parent scalar constraint that cancels the mixed HDA kernel;
3. a different canonical folding of the antichronous sector in which the PT normal/lapse orientation changes the constraint map without amounting to a wrong-sign matter action.

**Status:** `CONJECTURE`.

The third option is the next minimal test because the JSG source itself singles out antichronous components; the ADM fold used in the old sign-lock analysis assumed a common time orientation and must therefore be re-derived rather than reused blindly.