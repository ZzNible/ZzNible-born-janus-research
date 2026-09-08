# Energy-generator scope correction and lower-order well-posedness

**Date:** 2026-09-08

## Purpose

The preceding pass replaced an incorrect positive conformal Schur test by the correct constraint-manifold Hessian.  A further scope correction is necessary before interpreting any source-rich quadratic form as a physical stability criterion.

In canonical general relativity, the bulk scalar and momentum constraints are gauge generators.  A physical energy requires a specified evolution generator, including the relevant boundary term or an explicit reduced-time gauge.  Therefore an instantaneous Hessian of the bulk scalar constraint on a generic time-dependent KG snapshot is not, by itself, a physical conserved energy.

This note does two things:

1. it states the precise energy-generator requirement and removes a potential false no-go based on an unspecified bulk Hessian;
2. it proves a genuine local PDE result that *is* available without stationarity: the current Born--Janus reference-leaf corrections are spatially lower order, so they preserve the strongly hyperbolic principal part of the reference evolution and admit the standard finite-time energy estimate on every regular perturbative patch.

The result is a local well-posedness PASS for the truncated linearized system under explicit assumptions.  It is not a proof of global boundedness or asymptotic stability.

---

## 1. Canonical generator and boundary term

For ADM gravity with matter, a canonical deformation generator has the form

\[
\boxed{
H_\xi
=\int_\Sigma d^3x\,
\left(N\mathcal C+N^i\mathcal C_i+\lambda^a\mathcal G_a\right)
+B_\xi,
}
\]

where `B_xi` is the boundary term required by the chosen asymptotics and `G_a` denotes possible Lorentz/Gauss constraints in first-order variables.

Status: `KNOWN_THEOREM` in canonical GR/Hamiltonian gauge theory.

On the constraint surface,

\[
\mathcal C=0,
\qquad
\mathcal C_i=0,
\qquad
\mathcal G_a=0,
\]

so

\[
\boxed{H_\xi|_{constraint}=B_\xi.}
\]

Status: `KNOWN_THEOREM`.

For asymptotically flat evolution with `xi` approaching a time translation, the appropriate boundary generator is the ADM energy.  On a compact slice without physical boundary, the unreduced canonical Hamiltonian is a combination of constraints and becomes pure gauge until a time gauge/deparametrization is selected.

Status: `KNOWN_THEOREM`.

Therefore a bulk Hessian of `C[N]` is not automatically the physical energy Hessian.

---

## 2. Scope correction to the previous relative Jacobi wording

The previous note introduced schematically

\[
\Delta A_{BJ}^{(1)}
=\Delta(\partial_\beta H_{hh})
+\Delta((\partial_\beta H_y)\circ D^2Y_0)
\]

as a source-linear constrained TT Jacobi form.

That formula is mathematically valid for the Hessian of a **specified functional `H` restricted to a constraint graph**.  But it becomes a physical stability operator only after `H` has been identified as the actual reduced/asymptotic time-evolution generator for the chosen background and boundary conditions.

Status: `PROVED_HERE` as a scope correction.

Hence

\[
\boxed{
\texttt{REFUTED: an unspecified bulk scalar-constraint Hessian can be interpreted directly as the physical Born--Janus energy Hessian.}
}
\]

No earlier algebraic closure result is affected by this correction.

---

## 3. Stationary versus time-dependent backgrounds

For a stationary background with a chosen asymptotic/Killing time generator, the second variation of the corresponding Hamiltonian/canonical energy on constraint-preserving perturbations modulo gauge is the correct object for energetic linear-stability tests, subject to the standard degeneracy/boundary hypotheses.

Status: `KNOWN_THEOREM` / canonical-energy framework.

A smooth localized real free-KG Gaussian snapshot is generically time dependent and has no exact timelike Killing field.  Therefore it does not furnish a conserved quadratic canonical energy merely by freezing the coefficients at one time.

Status: `PROVED_HERE` as an immediate consequence of the benchmark definition plus the energy-generator requirement.

Thus

\[
\boxed{
\texttt{REFUTED: a negative eigenvalue of an instantaneous Gaussian-snapshot Hessian would by itself constitute a theory-level instability no-go.}
}
\]

It may signal transient growth or a useful local diagnostic, but interpretation requires the actual evolution problem.

---

## 4. What can be tested without stationarity: hyperbolicity and finite-time energy control

Let the gauge-fixed/reduced reference linearized gravitational-matter evolution be written as a first-order pseudodifferential system

\[
\boxed{
\partial_tU
=\mathcal A_1(t,x,D)U
+\mathcal B_{ref,0}(t,x,D)U,
}
\]

where `A_1` carries the first-order principal symbol and the reference problem is strongly hyperbolic on the selected patch.

Status: assumption identifying the reference regular evolution class; strong hyperbolicity of standard gauge-fixed Einstein--matter systems is `KNOWN_THEOREM` for standard admissible gauges.

The Born--Janus correction through the currently tested order adds

\[
\boxed{
\partial_tU
=\mathcal A_1U
+(\mathcal B_{ref,0}+\mathcal B_{BJ,0})U,
\qquad
\mathcal B_{BJ,0}\in\Psi^0
}
\]

on the nonzero-mode reference-leaf patch.

The remainder of this note justifies the `Psi^0` claim for the current completion class.

---

## 5. Order of the direct matter/readout TT Hessian

On the physical slice, the two metric readouts are configuration-only and differ by the reduced deck,

\[
g_\pm(Q)=\mathcal E(\pm Q).
\]

Let `M[g]` denote a fixed own-sheet matter Hamiltonian at fixed matter canonical data.  At the common point `Q=0`, write

\[
D\mathcal E(0)=L,
\qquad
D^2\mathcal E(0)=\mathcal B_2.
\]

Then

\[
\boxed{
D^2(M\circ\mathcal E(\pm\cdot))_0[h,h]
=D^2M_{\bar g}[Lh,Lh]
+DM_{\bar g}[\mathcal B_2(h,h)].
}
\]

Status: `PROVED_HERE` by the second chain rule; the two minus signs in the first term cancel and the even embedding jet is common.

Therefore the direct quadratic own-sheet matter response is sheet-even at the common background.

Status: `PROVED_HERE`.

For canonical KG, after TT transversality all coefficients in this direct Hessian are multiplication by smooth background fields and/or order-zero contractions of `h`; no extra TT spatial derivative beyond the reference GR principal operator is generated.

Status: `PROVED_HERE` by the explicit KG Hessians derived in the preceding passes.

Hence the direct source/readout contribution is at most `Psi^0` relative to the second-order TT wave operator.

---

## 6. Order of the constrained common second-fundamental-form term

At vacuum the TT pair sources the constrained scalar/common correction through an elliptic equation schematically

\[
\boxed{
(-\Delta)\,Y_0^{(2)}[h_1,h_2]
=S_2[h_1,h_2],
}
\]

where `S_2` contains two spatial derivatives distributed over the TT inputs.

Status: previous `PROVED_HERE` in the local ADM constraint calculations.

Therefore on the declared nonzero-total-momentum patch,

\[
\boxed{D^2Y_0\in\Psi^0\text{ as a bilinear TT map}.}
\]

Status: `PROVED_HERE` by pseudodifferential order count `(-2)+2=0`.

Pairing this common second fundamental form with a smooth source normal gradient does not increase spatial order.

Thus the source-linear constrained-Hessian correction

\[
(\partial_\beta H_y)\circ D^2Y_0
\]

is also at most order zero on the regular patch.

Status: `PROVED_HERE`.

The excluded `K=0`/charge/memory sector remains a separate boundary/zero-mode problem.

---

## 7. Order of the mixed source conformal resolver

The preceding conformal-resolvent pass proved

\[
u[h]
=-\frac14(-\Delta)^{-1}(V_{ij}h^{ij}),
\qquad
V_{ij}=\kappa\left(\mathcal R_i\mathcal R_j\rho+\frac12G_{ij}\right).
\]

Here `V` is order zero in source momentum and multiplication/Riesz type in the TT variable.

Status: previous `PROVED_HERE`.

Thus

\[
\boxed{u:\dot H^1_{TT}\to\dot H^1_{scalar}}
\]

is bounded for localized `rho,G in L^(3/2)`.

Status: previous `PROVED_HERE`.

Moreover this mixed first derivative of the constraint embedding does not enter the reduced TT Hessian at source-linear order under the flat-reference orthogonality assumptions; its feedback begins at quadratic source order.

Status: previous `PROVED_HERE`.

Hence it cannot modify the principal symbol through the currently tested source order.

---

## 8. Physical KG fluctuation relaxation is even lower order after TT transversality

For the time-symmetric free massive KG subchannel,

\[
C_\Phi h=h^{ij}\partial_i\partial_j\Phi
\]

is order zero in `h`, and the positive physical KG fluctuation Hessian is

\[
A_\phi=-\Delta+m^2.
\]

The exact quadratic relaxation term is

\[
-\frac\kappa2C_\Phi^\dagger A_\phi^{-1}C_\Phi.
\]

Therefore, when the fixed background coefficients are treated as multipliers,

\[
\boxed{
C_\Phi^\dagger A_\phi^{-1}C_\Phi\in\Psi^{-2}
}
\]

microlocally away from coefficient-frequency convolution singularities.

Status: `PROVED_HERE` for this explicit KG subchannel.

Thus the previous generic bound `Psi^0` was conservative; the ordinary physical KG relaxation cannot alter the TT principal symbol.

---

## 9. Principal symbol theorem for the current Born--Janus truncation

Combining Sections 5--8 with the previously fixed reference-leaf descriptor/lift, every Born--Janus correction entering the reduced/gauge-fixed linearized TT evolution through the tested order is lower than the Einstein principal part.

Therefore

\[
\boxed{
\sigma_{prin}(\mathcal L_{BJ})
=\sigma_{prin}(\mathcal L_{ref}).
}
\]

Status: `PROVED_HERE` on the regular nonzero-mode reference-leaf/configuration-only/KG class.

Consequently the characteristic cone and strong-hyperbolicity eigenstructure are unchanged at principal order.

Status: `PROVED_HERE` under the stated reference strong-hyperbolicity assumption.

This is stronger and cleaner than an instantaneous positivity claim: no arbitrarily high-frequency Hadamard instability can be introduced by the current order-zero spatial readout corrections.

Status: `PROVED_HERE`.

---

## 10. Standard symmetrizer estimate

For a strongly hyperbolic first-order system there exists, microlocally on the regular patch, a positive order-zero symmetrizer `S_0(t,x,k)` for the principal symbol.

Status: `KNOWN_THEOREM`.

Let

\[
E_s(t)
:=\langle \Lambda^sU,S_0\Lambda^sU\rangle,
\]

with `Lambda=(1-Delta)^(1/2)`.

Standard pseudodifferential energy estimates give

\[
\boxed{
\frac{d}{dt}E_s(t)
\le
C_s(t)
\left(1+\|\mathcal B_{BJ,0}(t)\|_{H^s\to H^s}\right)
E_s(t).
}
\]

Status: `KNOWN_THEOREM` applied to the present lower-order perturbation.

Hence

\[
\boxed{
E_s(t)
\le
E_s(0)
\exp\left[
\int_0^t
C_s(\tau)
\left(1+\|\mathcal B_{BJ,0}(\tau)\|\right)d\tau
\right].
}
\]

Status: `PROVED_HERE` by Gronwall from the standard estimate.

This gives local existence, uniqueness and continuous dependence for the truncated linearized system on every finite interval on which the reference coefficients, FP inverse and lower-order Janus operators remain regular.

Status: `PROVED_HERE` conditional on the standard strong-hyperbolicity/function-space hypotheses.

---

## 11. Weak-KG scaling of the extra growth bound

For a weak canonical-KG background

\[
(\phi_{bg},\pi_{bg})=\eta(\Phi,\Pi),
\]

all source-dependent stress coefficients are `O(eta^2)`.

Status: previous/current `PROVED_HERE`.

The current Born--Janus lower-order correction therefore obeys schematically

\[
\boxed{
\|\mathcal B_{BJ,0}\|_{H^s\to H^s}
\le C_{BJ,s}\kappa\eta^2
+O(\eta^4)
}
\]

on a fixed regular weak-source patch.

Status: `PROVED_HERE` under the smooth localized-background operator bounds already used in the Sobolev/Riesz estimates.

Thus on a fixed time interval `[0,T]`, the extra Born--Janus contribution to the energy-growth exponent is

\[
\boxed{O(\kappa\eta^2T).}
\]

Status: `PROVED_HERE`.

There is therefore no thresholdless **finite-time Hadamard blow-up** as `eta->0` in this class.

Status: `PROVED_HERE`.

This does not exclude a genuine finite-rate tachyonic or parametric instability on long times `T~eta^-2` or beyond.

---

## 12. Duhamel comparison with the reference evolution

Let `U_ref(t,s)` be the reference propagator and write the Born--Janus lower-order perturbation as `B_BJ(t)`.

Duhamel gives

\[
\boxed{
U_{BJ}(t,0)-U_{ref}(t,0)
=\int_0^t
U_{ref}(t,\tau)B_{BJ}(\tau)U_{BJ}(\tau,0)d\tau.
}
\]

Status: `KNOWN_THEOREM` / variation-of-constants formula.

Using the finite-time energy bounds,

\[
\boxed{
\|U_{BJ}(t,0)-U_{ref}(t,0)\|_{H^s\to H^s}
\le
C_{T,s}\kappa\eta^2 t
+O(\eta^4)
}
\]

for `0<=t<=T` on a fixed regular patch.

Status: `PROVED_HERE`.

Therefore the linearized Born--Janus evolution converges uniformly to the reference evolution on fixed finite time intervals as the source amplitude tends to zero.

Status: `PROVED_HERE`.

---

## 13. Constraint propagation in the truncated second-order parent

The project has proved closure through Janus order two in the explicit reference-leaf class:

\[
\{C_A,C_B\}
=f_{AB}{}^CC_C+O(\varepsilon^3).
\]

Status: previous `PROVED_HERE` in the declared local truncation.

For evolution generated by the same truncated parent,

\[
\dot C_A
=M_A{}^BC_B+O(\varepsilon^3).
\]

Status: `PROVED_HERE` by insertion of the truncated closure relation.

If the initial constraints are satisfied to the retained order,

\[
C_A(0)=O(\varepsilon^3),
\]

then on every fixed regular finite interval the standard Gronwall estimate gives

\[
\boxed{C_A(t)=O(\varepsilon^3).}
\]

Status: `PROVED_HERE` perturbatively/formally.

This is not exact all-order constraint preservation; it is the correct statement for the current second-order truncation.

---

## 14. Revised interpretation of the Gaussian benchmark

The Gaussian localized KG family remains useful, but its correct role is now:

- test the boundedness of the time-dependent lower-order Born--Janus operator;
- measure finite-time amplification relative to the reference propagator;
- search for parametric/Floquet-type growth if the background is periodic or quasi-periodic;
- test boundary/zero-mode sensitivity of the elliptic readout.

Status: `PROVED_HERE` as a corrected benchmark interpretation.

It should **not** be used as a stationary canonical-energy theorem unless a genuine stationary solution and time generator are supplied.

Status: `PROVED_HERE`.

---

## 15. What remains open in the Hamiltonian/stability layer

The current class has now passed the following local checks through the tested order:

- primary TT kinetic sign/rank;
- TT principal symbol / UV gradient sign;
- localized KG physical-relaxation weak-source bound;
- localized conformal-constraint IR resolver bound;
- finite-time strong-hyperbolicity/lower-order energy estimate;
- perturbative constraint propagation through order two.

Statuses: previous/current `PROVED_HERE` under their declared assumptions.

Still `OPEN`:

1. a genuine conserved/reduced canonical energy for a specified stationary Born--Janus background;
2. long-time stability / parametric growth on time-dependent source backgrounds;
3. boundary/ADM-charge and zero-mode sectors;
4. strong-field/global invertibility of the elliptic reference connection;
5. higher Janus orders where horizontal momentum dependence may appear;
6. nonlinear well-posedness beyond the perturbative linearized truncation;
7. QFT/vacuum/unitarity/soft-graviton consistency.

---

## 16. Best next falsification target

There are now two mathematically clean routes.

### Route A -- stationary energy

Choose an actual stationary background with a specified asymptotic or reduced time generator, construct the physical canonical energy including boundary terms, and compare Born--Janus with the own-sheet reference on the constraint-preserving gauge quotient.

Status: `OPEN`.

A real free localized KG Gaussian is not suitable for this route because it is not stationary.

### Route B -- time-dependent weak source

Keep the existing localized KG packet and compute the **finite-time propagator correction** generated by the explicit order-zero Born--Janus kernel.  Search for secular/parametric growth rather than an instantaneous negative eigenvalue.

Status: `OPEN`.

Because Route B uses the matter model and source class already developed, it is the minimal next calculation.  A bounded `O(eta^2 T)` correction on `T=O(1)` is already proved here; the first genuinely new falsifier is a secular term that grows faster than allowed by the reference energy estimate on the natural weak-source time scale.

Status: `PROVED_HERE` as research logic.

---

## Claim-status summary

- `KNOWN_THEOREM`: the ADM Hamiltonian generator is bulk constraints plus the boundary term associated with the chosen deformation.
- `REFUTED`: an unspecified bulk scalar-constraint Hessian is automatically the physical Born--Janus energy Hessian.
- `PROVED_HERE`: a frozen real free-KG Gaussian snapshot is not by itself a stationary canonical-energy background.
- `PROVED_HERE`: the direct own-sheet matter quadratic response is sheet-even at the common background for `g_plus=E(Q)`, `g_minus=E(-Q)`.
- `PROVED_HERE`: the vacuum constrained common second fundamental form is bilinear pseudodifferential order zero on the declared nonzero-mode patch.
- `PROVED_HERE`: all current source/readout/constraint corrections to the TT evolution are lower order than the Einstein principal part; the principal symbol is unchanged.
- `KNOWN_THEOREM`: strongly hyperbolic first-order systems remain locally well posed under bounded order-zero pseudodifferential lower-order perturbations.
- `PROVED_HERE`: the truncated Born--Janus linearized system obeys the standard finite-time Sobolev energy estimate on every regular reference-leaf patch.
- `PROVED_HERE`: for weak canonical-KG amplitude `eta`, the extra finite-time growth exponent is `O(kappa eta^2 T)` and the propagator differs from the reference by `O(kappa eta^2 T)` on fixed intervals.
- `PROVED_HERE`: second-order constraint closure implies constraint propagation up to `O(epsilon^3)` over fixed regular finite times.
- `OPEN`: genuine stationary canonical energy, long-time/parametric stability, boundary/charge modes, strong-field/global well-posedness, higher order and QFT.
