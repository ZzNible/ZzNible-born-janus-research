# Angle-dependent Bondi/Coulomb decomposition and BMS equivariance

**Date:** 2026-08-30

This pass continues the sphere-integrated Bondi/Coulomb gluing test and restores the full angular dependence of the Bondi mass aspect and pure supertranslations.

Main result:

> If the Coulomb integration data are anchored on a nonradiative reference cut (or equivalently at the appropriate asymptotic end under the usual matching assumptions), the full angle-dependent Bondi mass aspect admits a BMS-equivariant split into a time-independent Coulomb datum plus a radiatively reconstructed functional. No new Janus-specific soft function is required at this level.

The result is narrower than a full BMS completion. It does **not** restore a uniform odd grading of all supertranslation generators; that remains refuted by the previously established hard/soft charge-sign mismatch. The new statement concerns the geometric mass-aspect evolution and its Coulomb integration data, not the full canonical BMS generator.

All statuses follow the project vocabulary.

---

## 1. Standard Bondi equations and pure-supertranslation transformations

Work at future null infinity in Bondi gauge with round unit-sphere metric `q_AB`. In vacuum,

\[
\boxed{
\partial_u m
=\frac14D_AD_BN^{AB}
-\frac18N_{AB}N^{AB},
\qquad
N_{AB}=\partial_uC_{AB}.
}
\]

**Status:** `KNOWN_THEOREM`.

For a pure supertranslation `f(\Omega)` the standard transformation laws are

\[
\boxed{
\delta_fC_{AB}
=fN_{AB}
-2\left(D_AD_Bf\right)^{TF},
}
\]

\[
\boxed{
\delta_fN_{AB}
=f\,\partial_uN_{AB},
}
\]

and

\[
\boxed{
\delta_fm
=f\,\partial_um
+\frac14N^{AB}D_AD_Bf
+\frac12D_Af\,D_BN^{AB}.
}
\]

**Status:** `KNOWN_THEOREM`.

Primary/standard references include the Bondi/BMS transformation formulas used by Flanagan-Nichols and related Bondi-gauge derivations. The same formula is reproduced in modern BMS reviews; coefficients here use the displayed Bondi convention.

The project already established separately that at `I-` the PT-conjugated parameter is

\[
\boxed{\alpha f=-\mathcal A^*f}
\]

and that BMS equivariance requires the soft Goldstone shear to be fiber-even while the hard radiative shear is fiber-odd.

**Status:** prior `PROVED_HERE`.

---

## 2. Define the local Bondi evolution functional

Let

\[
\boxed{
\mathcal B[N]
:=\frac14D_AD_BN^{AB}
-\frac18N_{AB}N^{AB}.
}
\]

Then

\[
\partial_um=\mathcal B[N].
\]

Choose a reference cut `u=u_*` lying in a nonradiative neighborhood,

\[
\boxed{N_{AB}(u_*)=0}
\]

and hence, in vacuum,

\[
\boxed{\partial_um(u_*)=0.}
\]

Define the angle-dependent Coulomb integration datum

\[
\boxed{
\mathcal M(\Omega):=m(u_*,\Omega)
}
\]

and the reconstructed dynamical part

\[
\boxed{
m_{dyn}(u,\Omega)
:=\int_{u_*}^{u}ds\,\mathcal B[N](s,\Omega).
}
\]

Then

\[
\boxed{
m(u,\Omega)=\mathcal M(\Omega)+m_{dyn}(u,\Omega).}
\]

**Status:** `PROVED_HERE` directly from the Bondi equation.

No new boundary variable has been introduced: `Mcal` is simply the integration data already contained in the Bondi solution.

---

## 3. The Coulomb integration datum is supertranslation-invariant on a nonradiative reference cut

Evaluate the standard mass-aspect transformation on the reference cut. Since

\[
N_{AB}=0,
\qquad
\partial_um=0,
\]

there,

\[
\boxed{
\delta_f\mathcal M=0.
}
\]

**Status:** `PROVED_HERE` from the `KNOWN_THEOREM` transformation law.

Thus the inhomogeneous supertranslation shift of the vacuum shear does **not** require a compensating shift of the Coulomb mass integration data.

This is the first useful difference between the shear Goldstone and the Coulomb mass datum:

\[
\boxed{
\delta_fC_{vac}\neq0,
\qquad
\delta_f\mathcal M=0.
}
\]

**Status:** `PROVED_HERE`.

---

## 4. Exact covariance identity for the dynamical mass functional

The central calculation is to verify that the radiatively reconstructed `m_dyn` carries exactly the nontrivial BMS transformation of the full mass aspect.

From

\[
\delta_fN_{AB}=f\dot N_{AB},
\]

we get

\[
\delta_f\mathcal B
=\frac14D_AD_B(f\dot N^{AB})
-\frac14fN^{AB}\dot N_{AB}.
\]

Expand the first term:

\[
\begin{aligned}
\delta_f\mathcal B
={}&f\left(
\frac14D_AD_B\dot N^{AB}
-\frac14N^{AB}\dot N_{AB}
\right)\\
&+\frac12D_Af\,D_B\dot N^{AB}
+\frac14\dot N^{AB}D_AD_Bf.
\end{aligned}
\]

But

\[
\partial_u\mathcal B
=\frac14D_AD_B\dot N^{AB}
-\frac14N^{AB}\dot N_{AB}.
\]

Therefore

\[
\boxed{
\delta_f\mathcal B
=\partial_u\left[
 f\mathcal B
+\frac14N^{AB}D_AD_Bf
+\frac12D_Af\,D_BN^{AB}
\right].
}
\]

**Status:** `PROVED_HERE`.

Integrating from the nonradiative reference cut, where the dynamical part vanishes, gives

\[
\boxed{
\delta_fm_{dyn}
=f\,\partial_um
+\frac14N^{AB}D_AD_Bf
+\frac12D_Af\,D_BN^{AB}.
}
\]

Since `delta_f Mcal=0`, this is exactly the standard transformation of `m`.

Hence

\[
\boxed{
 m=\mathcal M+m_{dyn}[N]
}

is a **BMS-equivariant decomposition** on this domain.

**Status:** `PROVED_HERE`.

---

## 5. The soft Goldstone shift is already sufficient; no new mass compensator is required

The inhomogeneous BMS term in the shear,

\[
-2(D_AD_Bf)^{TF},
\]

is `u`-independent. It therefore drops out of the news:

\[
\delta_fN_{AB}=f\dot N_{AB}.
\]

Consequently the mass evolution functional depends on the existing hard news and its transport, not on a new independent Goldstone-like mass field.

**Status:** `PROVED_HERE`.

Thus, within the standard Bondi solution space and with a nonradiative anchoring cut,

\[
\boxed{
\text{no additional Janus-specific soft function is needed to make }m_B
\text{ supertranslation-covariant.}
}
\]

**Status:** `PROVED_HERE` for the angle-dependent mass-aspect decomposition.

This does not say that the extended BMS phase space has no soft mode; the already-known shear Goldstone/memory pair remains present.

---

## 6. Janus/PT grading of the Coulomb integration data is compatible with BMS equivariance

At the paired nonradiative ends choose the physical Coulomb readout condition

\[
\boxed{
\mathcal M_-(\Omega)
=-\mathcal A^*\mathcal M_+(\Omega).
}
\]

**Status:** `CONJECTURE` as the angle-dependent Born-Janus Coulomb completion rule; its `l=0` stationary specialization is exactly realized by the `+M/-M` Schwarzschild benchmark.

Because both `Mcal_+` and `Mcal_-` are invariant under their respective pure supertranslations on the nonradiative reference cuts,

\[
\mathcal J(\delta_f\mathcal M_+)=0
=\delta_{\alpha f}\mathcal M_-.
\]

Therefore the odd Coulomb integration-data rule is BMS-equivariant under the PT parameter automorphism

\[
\alpha f=-\mathcal A^*f.
\]

**Status:** `PROVED_HERE` conditionally on the displayed Coulomb sheet rule.

So the BMS Goldstone obstruction that forced the soft **shear** to be even does not force the Coulomb mass integration datum to be even.

**Status:** `PROVED_HERE`.

---

## 7. First two perturbative orders of the local mass aspect

Write

\[
N=\epsilon N_1+\epsilon^2N_2+\cdots,
\]

\[
m=\epsilon m_1+\epsilon^2m_2+\cdots.
\]

Then

\[
\partial_um_1
=\frac14D_AD_BN_1^{AB},
\]

and

\[
\partial_um_2
=\frac14D_AD_BN_2^{AB}
-\frac18N_{1AB}N_1^{AB}.
\]

Under the hard folded relation already tested,

\[
N^-_1(v)=+\mathcal A^*N^+_1(-v),
\]

and the corresponding past Bondi equation gives

\[
\boxed{
m^-_{dyn,1}(v)
=-\mathcal A^*m^+_{dyn,1}(-v),
}
\]

while the positive news-square term forces

\[
\boxed{
m^-_{dyn,2}(v)
=+\mathcal A^*m^+_{dyn,2}(-v)
}
\]

for the paired zero choice at the reference cuts.

**Status:** prior `PROVED_HERE`, now embedded in the angle-dependent split.

Therefore the full mass aspect contains

\[
\boxed{
\text{odd independent Coulomb data}
+\text{odd linear radiative Coulomb response}
+\text{even quadratic flux response}.
}
\]

**Status:** `PROVED_HERE` through 2PM in the fixed hard/soft grading already established.

---

## 8. Why this does not revive a uniform odd supertranslation charge law

The previous soft-BMS analysis proved that the canonical supertranslation generators have schematic form

\[
T_+(f)=H_+(f)-S_+(f),
\]

\[
T_-(g)=H_-(g)+S_-(g),
\]

with the hard and soft pieces transforming differently under the PT/fiber map.

For generic `l>=2`,

\[
\boxed{
T_-(\alpha f)\neq\pm T_+(f).
}
\]

**Status:** prior `PROVED_HERE`.

The Coulomb integration functional

\[
\int d^2\Omega\,f\,\mathcal M
\]

is therefore **not to be identified with the entire canonical BMS generator** in a radiative extended phase space.

**Status:** `PROVED_HERE` as a necessary scope distinction.

Hence the new angle-dependent mass decomposition does not contradict the existing no-go

\[
\boxed{
\text{uniform JSG-like odd grading on all supertranslations}
}
\]

which remains

\[
\boxed{\texttt{REFUTED}}.
\]

For ordinary translations `l=0,1`, the soft tracefree-Hessian term vanishes and the finite Poincare/JSG grading survives exactly as before.

---

## 9. Reference-cut dependence and the real global caveat

The clean decomposition relied on a reference cut in a nonradiative neighborhood.

If one instead anchors at a radiative cut, then

\[
N_{AB}(u_*)\neq0
\]

and the mass transformation gives

\[
\delta_fm(u_*)
=f\dot m
+\frac14N^{AB}D_AD_Bf
+\frac12D_AfD_BN^{AB}
eq0
\]

generically.

Then the would-be integration datum is not invariant and its transformation mixes with the instantaneous hard radiation.

**Status:** `PROVED_HERE`.

Therefore a cut-independent physical Coulomb datum requires one of:

1. a nonradiative asymptotic region/reference cut;
2. anchoring through spatial infinity/ADM matching;
3. an equivalent covariant boundary prescription.

**Status:** `PROVED_HERE` as the minimal alternatives implied by the calculation.

A completion that assumes a globally preferred arbitrary radiative cut as its Coulomb origin is not BMS-canonical.

**Status:** `REFUTED` for that anchoring prescription.

Spacetimes with persistent radiation and no suitable asymptotic nonradiative regime remain outside the proved domain.

**Status:** `CONJECTURE` / open for the global Born-Janus completion.

---

## 10. Affine soft-origin ambiguity does not reappear as a new Coulomb modulus

The project has already proved that the soft-vacuum affine offset

\[
R_b(C)=\mathcal A^*C+b
\]

with involutive allowed `b` is translation-conjugate to the zero-offset representative; its apparent odd-harmonic family is not an invariant theory modulus.

**Status:** prior `PROVED_HERE` / prior stronger inequivalence claim `REFUTED`.

The present mass decomposition depends on `N=\dot C`, so a time-independent affine shift of the shear vacuum does not alter the news or the reconstructed `m_dyn`.

**Status:** `PROVED_HERE`.

Therefore the mass-aspect decomposition does **not** convert the soft affine-origin ambiguity into a new Coulomb function or coupling.

**Status:** `PROVED_HERE`.

---

## 11. Boundary data count through the tested order

Once one fixes

- the existing hard radiative history `N_AB`;
- the existing BMS soft Goldstone/memory sector;
- one Coulomb integration datum `Mcal(Omega)` at the chosen asymptotic anchor;

then the Bondi equation reconstructs the cut-dependent mass aspect.

No additional sheet-specific homogeneous function is needed to generate the common `N^2` correction.

**Status:** `PROVED_HERE`.

In particular, the two sheets do **not** require independent Coulomb integration functions if the Born-Janus sheet condition

\[
\mathcal M_-=-\mathcal A^*\mathcal M_+
\]

is imposed.

**Status:** `PROVED_HERE` conditionally on that completion rule.

This is consistent with the one-gravitational-phase-space objective at the boundary-data level through the tested Bondi order.

---

## 12. What remains open after this pass

The angle-dependent **mass** block itself is no longer the immediate boundary obstruction on the nonradiative-anchored domain.

The next unresolved boundary block is the coupled angular-momentum/super-Lorentz aspect, because its evolution contains

\[
D_Am,
\]

plus bilinears `C N`, and because angular momentum is supertranslation-frame dependent.

This is exactly where the Kerr/JSG requirement

\[
\boxed{J^{\mu\nu}\ \text{even}}
\]

must coexist with

- odd Coulomb momentum;
- even soft Goldstone;
- hard radiative oddness;
- center-of-mass/boost charges;
- and the known supertranslation ambiguity of angular momentum.

**Status:** `CONJECTURE` as the next construction problem.

The most discriminating next boundary test is therefore the **angular-momentum aspect / Lorentz-charge gluing**, not another mass-aspect calculation.

---

## 13. Strategic conclusion

On the asymptotically nonradiative domain,

\[
\boxed{
m_B(u,\Omega)
=\mathcal M(\Omega)+m_{dyn}[N;u,\Omega]
}
\]

is a BMS-equivariant decomposition.

**Status:** `PROVED_HERE`.

The sheet can consistently assign an odd PT/Janus character to `Mcal` while the radiatively forced mass response carries the order-dependent parity required by the Bondi equation.

**Status:** `PROVED_HERE` conditionally on the odd Coulomb completion rule.

No new Janus-specific soft compensator is required for the mass aspect.

**Status:** `PROVED_HERE`.

The full BMS generator still has the previously established hard/soft sign mismatch, so no uniform odd extension beyond the Poincare translation block is claimed.

The next boundary falsifier is the **Lorentz/angular-momentum aspect with supertranslation-frame dependence**.