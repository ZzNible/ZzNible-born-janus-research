# Full Wald-Zoupas Lorentz flux: the mixed soft defect is an exact corner coboundary

**Date:** 2026-09-01

## Purpose

The previous hard/soft pass proved the cross-boundary Poincare balance law only for the leading fixed-soft hard flux and left the **full Wald-Zoupas Lorentz flux** as a P0 test. Earlier work had also shown that the raw Bondi angular-momentum aspect cannot be universally even when the BMS Goldstone mode is kept.

This note performs the full Wald-Zoupas flux parity audit in a Bondi conformal frame while retaining the mixed grading already forced by BMS equivariance:

\[
\boxed{
\text{soft vacuum shear }s_{AB}:\ +,
\qquad
\text{hard radiative shear }h_{AB}:\ -,
\qquad
N_{AB}:\ +.
}
\]

The result is sharper than either a PASS or a no-go:

> The only obstruction to strict cross-sheet oddness of the full Wald-Zoupas Lorentz flux is the term in which the news contracts the Lorentz action on the **time-independent soft vacuum shear**. This defect is exactly a cut-to-cut boundary difference. It is therefore a **corner coboundary**, not a bulk radiative obstruction.

Equivalently, a base-dependent half-corner dressing of the Lorentz charge removes the defect and leaves a strictly odd flux on each fixed soft leaf. This does **not** repair the previously proved hard/soft symplectic-sign mismatch; it repairs only the moment-map/charge gluing.

This is a result for the Born-Janus completion candidate, not `SOURCE_JANUS`.

---

## 1. Primary GR input: Wald-Zoupas flux

Use Grant, Prabhu and Shehzad, *The Wald-Zoupas prescription for asymptotic charges at null infinity in general relativity*, Class. Quantum Grav. **39** 085002 (2022), arXiv:2105.05919.

In their Bondi conformal frame, with `tau_A=0`, a BMS generator is

\[
\boxed{
\xi^a=\beta n^a+X^a,
\qquad
\beta=f+\frac12(u-u_0)D_AX^A,
}
\]

where `X^A` is a sphere conformal Killing field. This is their Eqs. (6.13)--(6.16), equivalent to the covariant BMS conditions of Sec. 4.

**Status:** `KNOWN_THEOREM`.

Their full vacuum Wald-Zoupas flux is, Eq. (5.56),

\[
\boxed{
\mathcal F_{WZ}[\xi;\Delta\mathscr I]
=-\frac1{16\pi}
\int_{\Delta\mathscr I}\varepsilon_3\,N^{AB}
\left[
\frac12\beta N_{AB}
+D_AD_B\beta
+\pounds_X\sigma_{AB}
-\frac12(D_CX^C)\sigma_{AB}
\right].
}
\]

Since `N_AB` is tracefree, the STF projection on `D_AD_B beta` is implicit in this contraction.

**Status:** `KNOWN_THEOREM`.

In the same Bondi coordinates they have

\[
\boxed{
\sigma_{AB}=-\frac12C_{AB},
\qquad
N_{AB}=-\partial_uC_{AB}=2\partial_u\sigma_{AB}.
}
\]

This is Eq. (6.10).

**Status:** `KNOWN_THEOREM`.

Wald-Zoupas use the sign convention

\[
\boxed{
\mathcal F_{WZ}[\xi;S_i\to S_f]
=\mathcal Q[\xi;S_f]-\mathcal Q[\xi;S_i].
}
\]

**Status:** `KNOWN_THEOREM`, Eq. (5.27).

The project's earlier positive-loss-flux convention differs by an overall sign. All parity/coboundary statements below are invariant after that simultaneous convention change.

---

## 2. Soft/hard split and Lorentz representation

Choose a soft base representative `s_AB(Omega)` independent of retarded time and write

\[
\boxed{
\sigma_{AB}(u,\Omega)=s_{AB}(\Omega)+h_{AB}(u,\Omega),
\qquad
\partial_us_{AB}=0.
}
\]

Then

\[
\boxed{N_{AB}=2\partial_uh_{AB}.}
\]

**Status:** `PROVED_HERE` from the split and the standard news relation.

Define the conformal Lorentz action on a shear tensor

\[
\boxed{
(\rho_X t)_{AB}
:=\pounds_Xt_{AB}-\frac12(D_CX^C)t_{AB}.
}
\]

**Status:** definition, directly matching the shear term in the WZ flux.

The flux becomes

\[
\boxed{
\mathcal F_{WZ}
=-\frac1{16\pi}\int\varepsilon_3\,N^{AB}
\left[
\frac12\beta N_{AB}+D_AD_B\beta
+\rho_Xh_{AB}+\rho_Xs_{AB}
\right].
}
\]

**Status:** `PROVED_HERE` by substitution into the `KNOWN_THEOREM` formula.

---

## 3. PT/BMS cross-boundary data

Use the BMS-equivariant Janus fold already established in the project. After pulling the minus sphere back by the antipodal map `A` and pairing the reversed histories `u=-v`,

\[
\boxed{
s_- =+\mathcal A^*s_+,
\qquad
h_-(v)=-\mathcal A^*h_+(-v),
\qquad
N_-(v)=+\mathcal A^*N_+(-v).
}
\]

**Status:** prior `PROVED_HERE`.

For BMS parameters,

\[
\boxed{
f_-=-\mathcal A^*f_+,
\qquad
X_-=\mathcal A_*X_+.
}
\]

**Status:** prior `PROVED_HERE` for the PT-conjugated BMS map.

Choose paired reference cuts `v_0=-u_0`. Then

\[
\boxed{
\beta_-(v)=-\mathcal A^*\beta_+(-v).
}
\]

**Status:** `PROVED_HERE` from the standard formula `beta=f+(u-u0)D.X/2`.

Because the antipodal map is an isometry of the unit sphere,

\[
D_AD_B\beta_-=-\mathcal A^*(D_AD_B\beta_+),
\]

\[
\rho_{X_-}h_-=-\mathcal A^*(\rho_{X_+}h_+),
\]

but

\[
\boxed{
\rho_{X_-}s_+=\text{after pullback }+\mathcal A^*(\rho_{X_+}s_+).
}
\]

More precisely,

\[
\boxed{
\rho_{X_-}s_- =+\mathcal A^*(\rho_{X_+}s_+).
}
\]

**Status:** `PROVED_HERE`.

Thus every term in the WZ bracket is odd except the Lorentz action on the soft vacuum shear.

---

## 4. Exact full-flux parity defect

Define the plus-sheet WZ bracket

\[
\mathcal B^+_{AB}
:=\frac12\beta_+N^+_{AB}
+D_AD_B\beta_+
+\rho_Xh^+_{AB}
+\rho_Xs^+_{AB}.
\]

The pulled-back minus bracket is

\[
\boxed{
\mathcal B^-_{AB}
=-\mathcal A^*\mathcal B^+_{AB}
+2\mathcal A^*(\rho_Xs^+)_{AB}.
}
\]

**Status:** `PROVED_HERE`.

Using the matched interval orientation convention already fixed by the hard-fold analysis, the full WZ fluxes satisfy

\[
\boxed{
\mathcal F^-_{WZ}[\Gamma\xi]
+\mathcal F^+_{WZ}[\xi]
=-\frac1{8\pi}
\int_{\Delta\mathscr I^+}\varepsilon_3\,
N^{AB}(\rho_Xs)_{AB}.
}
\]

**Status:** `PROVED_HERE` in the stated Bondi/PT convention.

This is the complete vacuum WZ-flux defect. There is no additional Coulomb/aspect term in Eq. (5.56): the flux is entirely radiative and the soft dependence enters here only through the shear origin.

**Status:** `PROVED_HERE` from the primary WZ formula.

### Immediate corollary: all supertranslation fluxes

For a pure supertranslation, `X=0`, so

\[
\boxed{
\mathcal F^-_{WZ}[\alpha f]
=-\mathcal F^+_{WZ}[f]
}
\]

exactly at the flux level, including the `D_AD_B f` / memory term.

**Status:** `PROVED_HERE`.

This does **not** reinstate a uniform JSG-like odd grading on the full supertranslation **charge** algebra; that stronger statement was already refuted on the extended soft phase space. The flux equation determines cut-to-cut changes, not the absolute soft moment-map origin.

**Status:** `PROVED_HERE` as a scope/reconciliation statement.

---

## 5. The Lorentz defect is an exact corner difference

Since

\[
N_{AB}=2\partial_uh_{AB}
\]

and `rho_X s` is independent of `u`,

\[
\int_{u_i}^{u_f}du\int_{S^2}\varepsilon_2\,
N^{AB}(\rho_Xs)_{AB}
=2\left[
\int_{S^2}\varepsilon_2\,
h^{AB}(\rho_Xs)_{AB}
\right]_{u_i}^{u_f}.
\]

**Status:** `PROVED_HERE`.

Define the cut functional

\[
\boxed{
K_X[h;s]
:=\frac1{4\pi}
\int_{S^2}\varepsilon_2\,
h^{AB}(\rho_Xs)_{AB}.
}
\]

Then the full flux relation is

\[
\boxed{
\mathcal F^-_{WZ}[\Gamma\xi]
+\mathcal F^+_{WZ}[\xi]
=-\Delta K_X.
}
\]

**Status:** `PROVED_HERE`.

Therefore the mixed hard-soft WZ Lorentz parity failure is **not a bulk obstruction**. It is a pure endpoint/corner coboundary.

**Status:** `PROVED_HERE`.

This sharpens the earlier raw-`N_A` soft-hard no-go: raw local aspects fail, but the full flux failure integrates to a corner term.

---

## 6. Half-corner dressed Lorentz charge

Define on each soft leaf

\[
\boxed{
k_X[h;s]:=\frac12K_X[h;s]
=\frac1{8\pi}
\int_{S^2}\varepsilon_2\,
h^{AB}(\rho_Xs)_{AB}.
}
\]

and the dressed cut charge

\[
\boxed{
\mathcal Q_X^{\sharp}
:=\mathcal Q_{WZ,X}+k_X.
}
\]

This is a **Janus/fiber dressing candidate**. It is not asserted to be the unique Wald-Zoupas charge, nor is it `SOURCE_JANUS`.

**Status:** definition.

Its flux is

\[
\boxed{
\mathcal F_X^{\sharp}
=\mathcal F_{WZ,X}+\Delta k_X.
}
\]

**Status:** `PROVED_HERE`.

Under the fold, `h` is odd while `rho_Xs` is even, hence the paired cut functional is odd:

\[
\boxed{k_X^-=-k_X^+}
\]

at corresponding reversed cuts.

Consequently, on matched reversed intervals,

\[
\Delta k_X^- =+\Delta k_X^+.
\]

Combining with the WZ defect gives

\[
\boxed{
\mathcal F_X^{\sharp,-}
=-\mathcal F_X^{\sharp,+}.
}
\]

**Status:** `PROVED_HERE`.

Thus a single half-corner term on each sheet restores the strict Lorentz flux grading required by an even JSG Lorentz charge.

**Status:** `PROVED_HERE` as a mathematical charge dressing on a fixed soft leaf.

If the dressed Lorentz charge is matched evenly on one nonradiative/stationary anchor cut, the strict odd flux law propagates

\[
\boxed{
\mathcal Q_X^{\sharp,-}(v)
=+\mathcal Q_X^{\sharp,+}(-v)
}

through the connected interval.

**Status:** `PROVED_HERE` conditional on the anchor relation.

Whether `Q^sharp` is exactly equivalent, after full Coulomb/reference terms, to a standard improved Lorentz charge such as the CWY observable is

**Status:** `CONJECTURE`.

Previous direct CWY rotation and boost audits already passed through their tested first nonlinear/memory order; the present result supplies the all-radiative-order WZ **flux** mechanism behind why a soft-frame improvement can work.

---

## 7. Why this strongly supports the fibered hard-leaf picture

At fixed soft base `s`, changing from the total shear coordinate `sigma` to the relative hard coordinate

\[
h=\sigma-s
\]

is an affine translation of the radiative shear. Along that fixed leaf `delta s=0`, the Ashtekar-Streubel/WZ hard symplectic form

\[
\Omega_h\propto\int du\,\delta N^{AB}\wedge\delta h_{AB}
\]

is unchanged by this translation.

**Status:** `PROVED_HERE`.

The WZ paper proves, under its decay assumptions, that the total BMS flux is a Hamiltonian generator on radiative phase space.

**Status:** `KNOWN_THEOREM`.

Therefore moving the shear origin by a fixed soft base label changes the corresponding Lorentz moment map only by an affine/corner term while preserving the Hamiltonian algebra on that leaf.

**Status:** `PROVED_HERE` by symplectic naturality of moment maps under affine symplectic reparameterization.

This is exactly the structure expected for a symplectic fibration

\[
\boxed{
\pi:\mathfrak P\to\mathcal B_{soft},
}
\]

whose fibers are hard radiative phase spaces and whose Lorentz moment maps have base-dependent affine transition functions.

**Status:** `PROVED_HERE` as a local/fixed-base mathematical realization.

That this fibration extends to the complete Coulomb/BMS boundary phase space and through spatial infinity is still

**Status:** `CONJECTURE`.

---

## 8. BMS equivariance as a morphism of the fibration

The previously established infinitesimal supertranslation action is schematically

\[
\delta_fs=-2\mathcal Df,
\qquad
\delta_fh=fN,
\]

with the minus parameter

\[
\alpha f=-\mathcal A^*f.
\]

**Status:** prior `PROVED_HERE` from the standard BMS transformation law.

Let `U_f` denote the BMS transport between the hard fibers over `s` and `s-2Df`. Earlier BMS equivariance is precisely the commuting relation

\[
\boxed{
J_{s-2\mathcal Df}\circ U_f
=U_{\alpha f}\circ J_s
}
\]

on the hard radiative data, with the appropriate antipodal pullback understood.

**Status:** `PROVED_HERE` as a repackaging of the earlier hard/soft equivariance theorem.

Thus the Janus fold is naturally not one canonical map on a direct-product hard+soft phase space, but a **fiberwise anti-symplectic morphism covering an affine BMS map on the soft base**.

**Status:** `PROVED_HERE` in the standard linear/finite-radiative BMS setting already tested.

The nonlinear/global groupoid realization remains open.

---

## 9. This does not repair the full hard/soft symplectic no-go

The charge dressing

\[
Q\to Q+k_X
\]

changes a moment map / cut observable. It does not change the bulk/extended symplectic two-form.

In particular, the established mixed grading remains

\[
J_h^*\Omega_h=-\Omega_h,
\qquad
J_s^*\Omega_s=+\Omega_s.
\]

**Status:** prior `PROVED_HERE`.

Therefore the previous result remains:

\[
\boxed{
\text{no uniform standard product sign makes the full hard+canonical-soft deck graph Lagrangian.}
}
\]

**Status:** prior `PROVED_HERE` / no-go unchanged.

The new corner term solves the **Lorentz charge-flux naturality problem**, not the **full canonical-soft graph problem**.

**Status:** `PROVED_HERE`.

This separation is important: a successful charge improvement must not be mistaken for a repair of the underlying symplectic-sign mismatch.

---

## 10. What is now closed and what remains

### Closed at WZ-flux level

1. Full vacuum WZ supertranslation flux parity under the PT-conjugated generator: `PROVED_HERE`.
2. Full vacuum WZ Lorentz flux parity defect: exactly one soft-hard term: `PROVED_HERE`.
3. That defect is a pure corner difference: `PROVED_HERE`.
4. Half-corner dressing produces a strictly odd Lorentz flux on each fixed soft leaf: `PROVED_HERE`.
5. The construction is compatible with the fiberwise anti-symplectic interpretation: `PROVED_HERE` locally/on the tested radiative BMS phase space.

### Still open

1. Identify `Q^sharp` with a fully standard improved physical Lorentz charge (CWY or another covariant prescription) beyond the perturbative checks already completed: `CONJECTURE`.
2. Include the Coulomb charge/base variables and spatial-infinity matching in the same fibered moment-map bundle: `CONJECTURE`.
3. Prove nonlinear/global existence of the symplectic fibration/groupoid: `CONJECTURE`.
4. Resolve or reinterpret the nondegenerate canonical soft symplectic block; the corner dressing does not solve it: `CONJECTURE`.
5. Extend from global BMS to any generalized-BMS/superrotation structure only if needed; this project currently does not assume such an extension: `CONJECTURE`.

---

## 11. Main conclusion

The previous P0 question

\[
\text{“Do the full Wald-Zoupas Lorentz terms destroy the Janus cross-boundary grading?”}
\]

has the answer

\[
\boxed{
\textbf{No at the flux level: the sole mixed-soft defect is an exact corner coboundary.}
}
\]

**Status:** `PROVED_HERE` under the Bondi-frame/PT/BMS assumptions stated above.

The asymptotic frontier is therefore narrower. The dangerous object is no longer the full Lorentz flux itself. It is the global realization of the **soft/Coulomb base + hard symplectic fibers + affine moment maps** through spatial infinity and in the nonlinear two-boundary problem.