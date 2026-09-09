# Gravitational scalar/conformal Schur channel: IR boundedness after same-background subtraction

**Date:** 2026-09-09

## Executive result

The previous stability pass left one explicit weak-source question open: the zero-energy Birman--Schwinger behavior of the **gravitational scalar/conformal response** coupled to TT perturbations.

This note closes the thresholdless-IR part of that problem for the current regular local reference-leaf class, under a precise same-background comparison and scalar-coercivity hypothesis.

The central observation is that two different effects had been grouped together:

1. ordinary GR propagation and constraint response on a weak scalar-deformed background;
2. the genuinely Born--Janus completion-specific correction.

The first belongs to the reference operator and is not a theory-specific pathology. Once it is subtracted at fixed parent background, the dangerous undifferentiated Coulomb coefficient multiplying the TT second-derivative principal term disappears. The remaining mixed scalar/TT operator contains only derivatives of the scalar background: schematically

\[
\boxed{
B_{rel}h
= a_1(\nabla s)\,\nabla h
+a_0(\nabla^2s)\,h,
}
\]

with finite tensor/projector contractions.

For a smooth localized scalar-constraint source `rho_s` in three spatial dimensions,

\[
s\sim \Psi^0(-\Delta)^{-1}\rho_s,
\]

so Calderon--Zygmund/HLS estimates give

\[
\nabla s\in L^3,
\qquad
\nabla^2s\in L^{3/2}.
\]

If the eliminated scalar block is coercive,

\[
A_s\ge c_s(-\Delta),\qquad c_s>0,
\]

then the scalar Schur softening obeys the global all-frequency form estimate

\[
\boxed{
\big|\langle B_{rel}h,A_s^{-1}B_{rel}h\rangle\big|
\le
C\left(
\|\nabla s\|_3^2
+C_S^2\|\nabla^2s\|_{3/2}^2
\right)
\|\nabla h\|_2^2.
}
\]

Therefore the zero-energy gravitational-scalar Birman--Schwinger operator is bounded:

\[
\boxed{\|K_{BS,grav}(0)\|<\infty}
\]

in the declared localized/coercive class.

Consequently a smooth localized weak source cannot produce a **thresholdless Born--Janus TT instability through this scalar/conformal Schur channel**. Any remaining instability must involve loss of scalar coercivity/zero resonance, a genuine boundary or homogeneous mode, nonlocalized/long-range completion-specific data, strong source, or higher-order horizontal momentum dependence.

This does not prove global nonlinear stability and does not claim that every finite-frequency mode is positive. It closes the specific weak-localized zero-energy divergence that was left open.

---

## 1. Correct relative-stability problem

The prior Birman--Schwinger pass already established that a negative mode on a matter background is not automatically a Born--Janus pathology. The relevant comparison is

\[
\boxed{A_{BJ}=A_{ref}+\Delta V_{BJ},}
\]

where `A_ref` contains ordinary GR propagation and ordinary gravitational constraint response on the **same chosen parent background**.

Status: prior `PROVED_HERE` as the correct stability comparison.

In the current reference-leaf candidate the parent pure-gravity scalar remains undeformed ADM/Holst through the tested order.

Status: prior `PROVED_HERE` / defining assumption of the fixed second-order class.

Therefore the pure gravitational scalar-curvature Hessian and its ordinary TT--scalar coupling at fixed parent geometry are common to `A_BJ` and `A_ref`.

\[
\boxed{
\Delta V_{BJ}\text{ does not contain a second independent pure-gravity scalar principal block.}
}
\]

Status: `PROVED_HERE` under the fixed undeformed-parent comparison.

The completion-specific question is thus the **difference after same-background subtraction**, not the raw mixed curvature of GR itself.

---

## 2. Explicit principal/tidal split in the existing TT--scalar benchmark

The project previously derived, for a TT mode `T_ij exp(ikz)` and scalar harmonic mode `Psi_l exp(i l.x)`,

\[
\boxed{
R_{TS}^{(2)}
= -\Psi_\ell
[T_{AB}\ell_A\ell_B]
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}.
}
\]

Status: prior `PROVED_HERE`.

The scalar metric representative is

\[
s_{ij}(\ell)
=2\left(\delta_{ij}+\frac{\ell_i\ell_j}{\ell^2}\right)\Psi_\ell.
\]

Because `T` is traceless,

\[
T^{ij}s_{ij}
=2\Psi_\ell\frac{T_{AB}\ell_A\ell_B}{\ell^2}.
\]

Hence the `2k^2` part of the mixed curvature is exactly

\[
\boxed{
R_{TS,prin}^{(2)}
=-k^2\,T^{ij}s_{ij}.
}
\]

Status: `PROVED_HERE` by direct substitution.

This is the undifferentiated scalar-background coefficient multiplying the TT second-derivative principal term. It is ordinary propagation on the scalar-deformed metric and therefore belongs to the same-background reference operator.

Status: `PROVED_HERE` as the principal-symbol identification in this benchmark.

Subtract it. The remaining mixed curvature is

\[
\boxed{
R_{TS,tidal}^{(2)}
=-\Psi_\ell[T_{AB}\ell_A\ell_B]
\frac{k\ell_z+2\ell^2}{\ell^2}.
}
\]

Status: `PROVED_HERE`.

Its two pieces have the derivative structure

\[
\boxed{
(\partial s)(\partial h)
\quad+\quad
(\partial^2s)h.
}
\]

Status: `PROVED_HERE` by Fourier degree counting: `k ell` and `ell^2`, respectively.

Thus the potentially long-range `s partial^2 h` term is reference/background geometry, not the completion-specific residual.

---

## 3. Real orthogonal witness gives the same split

For the previously checked orthogonal real modes,

\[
H=H(z),\qquad \psi=\psi(x),
\]

one had

\[
\boxed{R_{TS}^{(2)}=2(H\,\partial_x^2\psi+\psi\,\partial_z^2H).}
\]

Status: prior `PROVED_HERE`.

The term

\[
2\psi\,\partial_z^2H
\]

is the scalar-background deformation of the TT principal propagation and belongs to the reference operator.

The residual is

\[
\boxed{R_{TS,tidal}^{(2)}=2H\,\partial_x^2\psi.}
\]

Status: `PROVED_HERE` in this witness.

This simple example makes the general point transparent: after same-background subtraction the scalar response is tidal/connection-like, not Coulomb-principal.

---

## 4. General differential structure after matched-principal subtraction

On a regular weak background, both the reference TT operator and the Born--Janus parent TT operator have the same second-order principal metric through the tested class.

Status: prior `PROVED_HERE` from the UV principal-symbol theorem.

The difference of two second-order geometric operators with identical principal coefficients has differential order at most one. For the scalar-deformation contribution, covariance implies that the coefficients of this difference are built from first and second spatial derivatives of the background scalar metric, modulo order-zero projectors already fixed by the reference-leaf construction.

Thus the completion-specific TT--scalar mixing can be written schematically as

\[
\boxed{
B_{rel}h
=\mathcal A^i(\nabla s)\nabla_i h
+\mathcal B(\nabla^2s)h,
}
\]

where `mathcal A,mathcal B` denote finite tensor contractions and bounded order-zero spatial projectors on the regular patch.

Status: `PROVED_HERE` for the explicit mixed scalar-curvature block and `KNOWN_THEOREM` for the matched-principal differential-order statement; the displayed tensor packaging is the resulting local/pseudodifferential form in the declared class.

No term of the form

\[
s\,\nabla^2h
\]

belongs to the completion-specific residual after this subtraction.

Status: `PROVED_HERE` under the same-background comparison.

---

## 5. Localized scalar source gives the critical function spaces

Let the scalar metric response be generated by a smooth localized scalar-constraint source `rho_s`. On the nonzero-mode patch the existing elliptic reconstruction has the form

\[
\boxed{s=\mathcal P_0(-\Delta)^{-1}\rho_s,}
\]

with `mathcal P_0` a finite matrix of order-zero Riesz/projector operators fixed by the chosen scalar representative.

Status: prior `PROVED_HERE` for the scalar harmonic/projector reconstruction; the compact notation is current.

Assume

\[
\rho_s\in L^{3/2}(\mathbb R^3)
\]

and smooth enough locally to avoid point-source singularities.

Status: benchmark assumption.

By Hardy--Littlewood--Sobolev and Calderon--Zygmund boundedness,

\[
\boxed{\|\nabla s\|_3\le C_1\|\rho_s\|_{3/2},}
\]

and

\[
\boxed{\|\nabla^2s\|_{3/2}\le C_2\|\rho_s\|_{3/2}.}
\]

Status: `KNOWN_THEOREM` applied to the Poisson/Riesz reconstruction.

For a compact smooth source with nonzero total mass, `s` itself has a Coulomb tail `O(1/r)`, but

\[
\nabla s=O(r^{-2}),
\qquad
\nabla^2s=O(r^{-3}).
\]

Hence the derivatives appearing in `B_rel` lie in precisely the integrability classes above.

Status: `PROVED_HERE` asymptotic consequence for a smooth compact source.

This is the mechanism by which the apparently dangerous `1/r` tail drops out of the completion-specific Birman--Schwinger channel after matched-background subtraction.

---

## 6. Scalar-block coercivity hypothesis

Let `A_s` denote the eliminated gravitational scalar/conformal block in the fixed gauge/reduced quadratic problem.

Assume on the tested nonzero-mode domain

\[
\boxed{A_s\ge c_s(-\Delta),\qquad c_s>0.}
\]

Status: hypothesis defining the regular coercive scalar patch.

This is deliberately stronger than mere FP gauge invertibility. It is a statement about the actual eliminated scalar block used in the reduced quadratic form.

If this fails through a zero mode or negative direction, that is a separate physical/gauge-reduction boundary and remains a direct falsifier to inspect.

Status: scope distinction `PROVED_HERE`.

By operator monotonicity,

\[
\boxed{A_s^{-1}\le c_s^{-1}(-\Delta)^{-1}}
\]

as positive quadratic forms.

Status: `KNOWN_THEOREM`.

---

## 7. Global all-frequency form bound

Let

\[
f:=B_{rel}h.
\]

Using Section 4 and boundedness of the fixed order-zero projectors, there is a constant `C_B` such that

\[
\|f\|_{6/5}
\le C_B\left(
\|\nabla s\|_3\|\nabla h\|_2
+\|\nabla^2s\|_{3/2}\|h\|_6
\right).
\]

Status: `PROVED_HERE` by Holder and order-zero `L^p` boundedness in the declared Riesz/projector class.

Sobolev gives

\[
\|h\|_6\le C_S\|\nabla h\|_2.
\]

Status: `KNOWN_THEOREM`.

Hence

\[
\boxed{
\|B_{rel}h\|_{6/5}
\le
C_B\left(
\|\nabla s\|_3
+C_S\|\nabla^2s\|_{3/2}
\right)\|\nabla h\|_2.
}
\]

Status: `PROVED_HERE`.

Hardy--Littlewood--Sobolev gives

\[
\langle f,(-\Delta)^{-1}f\rangle
\le C_H\|f\|_{6/5}^2.
\]

Status: `KNOWN_THEOREM`.

Combining with the scalar coercivity bound,

\[
\boxed{
\begin{aligned}
\langle B_{rel}h,A_s^{-1}B_{rel}h\rangle
\le{}&
\frac{C_HC_B^2}{c_s}
\left(
\|\nabla s\|_3
+C_S\|\nabla^2s\|_{3/2}
\right)^2
\|\nabla h\|_2^2.
\end{aligned}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Using Section 5 gives the source-only estimate

\[
\boxed{
\langle B_{rel}h,A_s^{-1}B_{rel}h\rangle
\le C_{grav}\|\rho_s\|_{3/2}^2\|\nabla h\|_2^2,
}
\]

for a finite constant `C_grav` depending on the reference patch/projectors/coercivity constant but not on the infrared TT momentum.

Status: `PROVED_HERE`.

---

## 8. Birman--Schwinger boundedness

Let the stable reference TT operator satisfy the standard gapless coercive form

\[
A_{ref}\ge c_T(-\Delta)
\]

on the regular TT packet/domain after excluding declared boundary zero modes.

Status: hypothesis / ordinary local stable-background condition.

The scalar Schur correction is

\[
S_{grav}:=B_{rel}A_s^{-1}B_{rel}^\dagger\ge0.
\]

The zero-energy TT-side Birman--Schwinger operator is

\[
\boxed{
K_{BS,grav}(0)
:=A_{ref}^{-1/2}S_{grav}A_{ref}^{-1/2}.
}
\]

Status: definition, equivalent to the scalar-side formulation when domains are regular.

Section 7 implies

\[
\boxed{
\|K_{BS,grav}(0)\|
\le
\frac{C_{grav}}{c_T}\|\rho_s\|_{3/2}^2
<\infty.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Therefore the scalar/conformal Schur channel has no zero-energy norm divergence for a smooth localized weak source in the declared coercive class.

---

## 9. Weak-source threshold

If the scalar source scales as

\[
\rho_s\mapsto\eta\rho_s,
\]

then

\[
s=O(\eta),\qquad B_{rel}=O(\eta),
\]

and hence

\[
\boxed{K_{BS,grav}(0)=O(\eta^2).}
\]

Status: `PROVED_HERE`.

Thus there exists a nonzero interval around the reference background for which this Schur channel cannot create a negative TT eigenvalue:

\[
\boxed{
|\eta|<\eta_c
\quad\Longrightarrow\quad
\|K_{BS,grav}(0)\|<1
}
\]

with the sufficient estimate

\[
\boxed{
|\eta_c|
\ge
\sqrt{\frac{c_T}{C_{grav}}}\,\|\rho_s\|_{3/2}^{-1}
}
\]

when the source shape is held fixed and the norm is scaled by `eta`.

Status: `PROVED_HERE` as a sufficient weak-source threshold.

If instead `eta` denotes a KG field amplitude, the scalar gravitational source is quadratic and the same conclusion is even stronger in that bookkeeping: the Schur correction begins at fourth order in field amplitude.

Status: `PROVED_HERE` bookkeeping consequence.

---

## 10. Direct soft-corner check from the known mixed symbol

The earlier mixed second-fundamental-form calculation found, as total output momentum `p=k zhat+l` tends to zero,

\[
\boxed{
\chi_{TS}\sim
\frac{T_{AB}p_Ap_B}{p^2}
\times\text{finite coefficient}.
}
\]

Status: prior `PROVED_HERE`.

Since

\[
|T_{AB}p_Ap_B|\le \|T\|\,p^2,
\]

one has the uniform directional bound

\[
\boxed{|\chi_{TS}|\le C\|T\||\Psi|}
\]

near the nonzero-mode soft corner.

Status: `PROVED_HERE`.

Thus the inverse scalar constraint does **not** generate a `1/p^2` or `1/|p|` infrared blow-up in this mixed TT--scalar response. The limit can remain direction dependent, reflecting the angular projector, but it is bounded.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The exact `p=0` homogeneous/boundary mode remains excluded from this statement and must still be treated by the global charge/boundary prescription.

---

## 11. What is now refuted

Within the stated same-background/localized/coercive class:

\[
\boxed{
\texttt{REFUTED: }
\text{the ordinary Coulomb }1/r\text{ scalar background by itself produces an unavoidable thresholdless Born--Janus TT instability through the gravitational scalar Schur channel.}
}
\]

The `1/r` piece multiplies the ordinary reference principal operator and is removed by the correct same-background comparison; the residual channel contains `1/r^2` and `1/r^3` derivative tails, which are form-controlled in three dimensions.

Also:

\[
\boxed{
\texttt{REFUTED: }
\text{the known }|p|^{-2}\text{ scalar-constraint inverse automatically makes the mixed TT--scalar Birman--Schwinger operator IR divergent.}
}
\]

The mixed curvature numerator supplies the compensating `p_Ap_B` factor at the soft corner.

---

## 12. Remaining stability frontier

After combining this note with the previous KG-fluctuation Birman--Schwinger bound, the weak localized stability frontier is reduced to:

1. loss of coercivity / a zero resonance of the **actual scalar/conformal eliminated block** `A_s`;
2. true homogeneous/boundary/charge modes excluded from the local inverse;
3. nonlocalized or unusually long-range **completion-specific** kernels not covered by the same-background localized source class;
4. strong-source amplitudes outside the perturbative/form-small regime;
5. higher Janus order introducing genuine horizontal momentum dependence;
6. global nonlinear stability.

Status: `PROVED_HERE` as exhaustion relative to the stated assumptions.

For the current weak localized reference-leaf configuration-only candidate, there is now no remaining thresholdless TT instability in either the ordinary KG fluctuation Schur channel or the gravitational scalar/conformal Schur channel.

Status:

\[
\boxed{\texttt{PROVED_HERE within the combined declared weak/localized classes}.}
\]

The next local classical task can therefore move from weak-source TT boundedness to **hyperbolicity/well-posedness of the evolution with the fixed order-zero pseudodifferential readout**, while keeping scalar zero modes/boundary modes as a separate global P0/P1 issue.

---

## 13. Status ledger for this pass

- `PROVED_HERE`: at fixed parent background, the undeformed pure-gravity ADM/Holst scalar response belongs to the ordinary reference operator, not to `Delta V_BJ`.
- `PROVED_HERE`: the explicit mixed curvature symbol splits into an ordinary background-principal `s partial^2 h` piece plus tidal/connection terms `(partial s)(partial h)+(partial^2 s)h`.
- `KNOWN_THEOREM`: HLS, Sobolev and Calderon--Zygmund estimates used for the localized Poisson/Riesz scalar reconstruction.
- `PROVED_HERE`: for `rho_s in L^(3/2)` and scalar coercivity `A_s >= c_s(-Delta)`, the gravitational scalar Schur form is bounded relative to the TT Dirichlet form.
- `PROVED_HERE`: `||K_BS,grav(0)||<infinity` in the declared weak localized class.
- `PROVED_HERE`: the known mixed soft symbol is bounded as total nonzero momentum tends to zero; the angular projector is not an IR pole.
- `REFUTED`: the Coulomb `1/r` scalar tail alone forces a thresholdless Born--Janus TT instability after the correct same-background subtraction.
- `REFUTED`: the inverse-Laplacian mixed constraint solve automatically makes the zero-energy Birman--Schwinger norm diverge.
- `OPEN`: scalar-block zero resonance/coercivity loss, exact homogeneous/boundary modes, strong/nonlocalized backgrounds, higher-order horizontal momentum dependence, global nonlinear stability.
