# Dispersive KG: no secular Born--Janus growth, and the periodic-resonance boundary

**Date:** 2026-09-08

## Purpose

The preceding pass proved a finite-time estimate for the current reference-leaf Born--Janus truncation,

\[
\|U_{BJ}(t,0)-U_{ref}(t,0)\|=O(\kappa\eta^2 t)
\]

on fixed regular time intervals for a weak canonical-KG source of field amplitude `eta`.  That estimate is deliberately crude: it treats the source-dependent lower-order coefficient as if it remained of constant size forever.

For a smooth localized free massive KG packet in 3+1 dimensions, this is false.  The field disperses.  Its stress and every currently constructed source-dependent Born--Janus coefficient decay in time.

This note proves that, under standard localized-data and reference-stability assumptions, the Born--Janus perturbation is **integrable in time**.  Consequently the interaction-picture propagator converges and the relative Born--Janus correction remains `O(kappa eta^2)` for arbitrarily long times; it does not accumulate as `eta^2 t`.

This closes the obvious secular-instability route for the localized dispersive KG benchmark.

The note then computes a complementary non-dispersive periodic toy channel.  It has the expected Mathieu resonance at `|k|~m`, showing exactly what kind of persistent coherent background would be needed before a true long-time parametric test becomes relevant.  That toy resonance is not itself a Born--Janus no-go.

---

## 1. Relative evolution problem

Let `U_ref(t,s)` denote the linearized propagator of a specified stable reference evolution on the same gauge-fixed/reduced regular patch.  The Born--Janus truncation is written

\[
\boxed{
\partial_tU
=\bigl(A_{ref}(t)+B_{BJ}(t)\bigr)U,
}
\]

where `B_BJ` contains only the **completion-specific difference** relative to the chosen own-sheet/reference evolution.

Status: definition / corrected relative-stability setup.

Assume

\[
\boxed{
\|U_{ref}(t,s)\|_{H^s\to H^s}\le M_s
}
\]

for all `t,s>=0` on the tested linearized reference background.

Status: assumption defining the stable reference class.

This assumption is intentionally stronger than local well-posedness.  It is the hypothesis needed for an all-time relative scattering statement.

---

## 2. Three-dimensional massive-KG dispersive estimate

Let `Phi` solve the free massive KG equation

\[
\boxed{
(\partial_t^2-\Delta+m^2)\Phi=0,
\qquad m>0,
}
\]

with sufficiently smooth localized initial data.  For every finite number of derivatives needed below,

\[
\boxed{
\|\partial^\alpha\Phi(t)\|_{L^\infty}
\le C_\alpha(1+|t|)^{-3/2}.
}
\]

Status: `KNOWN_THEOREM` / standard 3+1 dimensional massive-KG dispersive estimate for localized smooth data.

The corresponding high Sobolev norms are uniformly bounded by the conserved free KG energy hierarchy:

\[
\boxed{
\|\Phi(t)\|_{H^{r+1}}+\|\partial_t\Phi(t)\|_{H^r}\le C_r.
}
\]

Status: `KNOWN_THEOREM`.

Scale the field amplitude by

\[
\phi_{bg}=\eta\Phi.
\]

Status: definition.

---

## 3. Stress decays in Sobolev norm at an integrable rate

Canonical KG stress coefficients are quadratic combinations of

\[
\phi,\quad\partial_t\phi,\quad\nabla\phi.
\]

For `r>3/2`, standard product/Moser estimates give schematically

\[
\|fg\|_{H^r}
\le C_r\left(
\|f\|_{L^\infty}\|g\|_{H^r}
+\|g\|_{L^\infty}\|f\|_{H^r}
\right).
\]

Status: `KNOWN_THEOREM`.

Combining the dispersive `L^infinity` decay with the uniform Sobolev bound yields

\[
\boxed{
\|T_{\mu\nu}(t)\|_{H^r}
\le C_r\eta^2(1+t)^{-3/2}.
}
\]

Status: `PROVED_HERE` under the declared localized free-KG assumptions.

The same estimate holds for the canonical combinations used repeatedly in the project,

\[
\rho,\qquad j_i,\qquad S,\qquad G_{ij}=\partial_i\phi\partial_j\phi,
\]

with possibly different constants.

Status: `PROVED_HERE`.

Since

\[
\int_0^\infty(1+t)^{-3/2}dt=2,
\]

the stress is integrable in time in these Sobolev norms.

Status: `PROVED_HERE`.

---

## 4. Nonlocal reference-leaf coefficients do not spoil the time decay

The current nonlocal spatial ingredients are elliptic/pseudodifferential operators of order zero or negative order on the declared nonzero-mode patch, including:

- the horizontal/reference FP projectors after the fixed boundary prescription;
- Riesz-transform combinations such as
  \[
  \partial_i\partial_j(-\Delta)^{-1}\rho;
  \]
- the mixed conformal constraint resolver;
- the common second fundamental form `D^2Y_0`;
- the physical KG relaxation resolvent `(-Delta+m^2)^-1`.

Statuses: previous `PROVED_HERE` in their declared local classes.

Order-zero Fourier/Riesz operators are bounded on `H^r`; negative-order resolvents improve spatial regularity.

Status: `KNOWN_THEOREM` in pseudodifferential/Calderon--Zygmund theory under the fixed-domain assumptions.

Therefore applying these fixed spatial operators to the source coefficients does not weaken the `t^-3/2` Sobolev decay:

\[
\boxed{
\|\mathcal P[T(t)]\|_{H^r}
\le C_{\mathcal P,r}\eta^2(1+t)^{-3/2}
}
\]

for every source-linear coefficient map `P` currently present in the reference-leaf truncation.

Status: `PROVED_HERE`.

This statement excludes the zero/boundary/ADM-charge sector, where the fixed inverse prescription is not represented by a bounded translation-invariant order-zero operator.

Status: scope condition.

---

## 5. Integrable Born--Janus lower-order perturbation

Assume the standard tame pseudodifferential symbol bounds needed to convert the source-coefficient Sobolev estimates into operator bounds on the chosen `H^s` evolution space.  Then

\[
\boxed{
\|B_{BJ}(t)\|_{H^s\to H^s}
\le C_{BJ,s}\kappa\eta^2(1+t)^{-3/2}
+O(\eta^4).
}
\]

Status: `PROVED_HERE` under the stated symbol/tame estimates and the current source-linear truncation.

Consequently

\[
\boxed{
\int_0^\infty
\|B_{BJ}(t)\|_{H^s\to H^s}dt
\le
2C_{BJ,s}\kappa\eta^2+O(\eta^4)
<\infty.
}
\]

Status: `PROVED_HERE`.

This is the crucial improvement over the previous `O(eta^2 T)` finite-time estimate.

---

## 6. Interaction-picture convergence

Define the relative/interacting propagator

\[
\boxed{
W(t):=U_{ref}(0,t)U_{BJ}(t,0).
}
\]

Then

\[
\boxed{
\partial_tW(t)
=\widetilde B(t)W(t),
\qquad
\widetilde B(t)
:=U_{ref}(0,t)B_{BJ}(t)U_{ref}(t,0).
}
\]

Status: `PROVED_HERE` by differentiation.

The uniform reference bound implies

\[
\boxed{
\|\widetilde B(t)\|
\le M_s^2\|B_{BJ}(t)\|.
}
\]

Status: `PROVED_HERE`.

Thus

\[
\int_0^\infty\|\widetilde B(t)\|dt<\infty.
\]

Status: `PROVED_HERE`.

Standard Volterra/Gronwall estimates give

\[
\boxed{
\|W(t)\|
\le
\exp\left(
\int_0^t\|\widetilde B(\tau)\|d\tau
\right),
}
\]

and for `t_2>t_1`,

\[
\|W(t_2)-W(t_1)\|
\le
\sup_{\tau\ge t_1}\|W(\tau)\|
\int_{t_1}^{t_2}\|\widetilde B(\tau)\|d\tau.
\]

Statuses: `KNOWN_THEOREM` / standard integral-equation estimate and `PROVED_HERE` application.

Hence `W(t)` is Cauchy in operator norm and admits a limit

\[
\boxed{
W_+:=\lim_{t\to\infty}W(t).
}
\]

Status: `PROVED_HERE` under the all-time reference bound.

Moreover

\[
\boxed{
\|W_+-I\|
\le
\exp\left(
2M_s^2C_{BJ,s}\kappa\eta^2+O(\eta^4)
\right)-1
=O(\kappa\eta^2).
}
\]

Status: `PROVED_HERE`.

Thus the Born--Janus evolution is asymptotically related to the stable reference evolution by a finite `O(kappa eta^2)` scattering/dressing operator rather than an ever-growing secular factor.

Status: `PROVED_HERE`.

---

## 7. No `eta^2 t` secular accumulation for a localized free KG packet

The previous fixed-time Duhamel estimate allowed

\[
O(\kappa\eta^2 t).
\]

The dispersive estimate improves this to

\[
\boxed{
\sup_{t\ge0}
\|U_{ref}(0,t)U_{BJ}(t,0)-I\|
=O(\kappa\eta^2)
}
\]

for sufficiently weak source amplitude in the declared class.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: a smooth localized freely dispersing massive-KG source generically accumulates a Born--Janus }O(\eta^2t)\texttt{ secular correction out to }t\sim\eta^{-2}.
}
\]

Status: `REFUTED` under the all-time reference-stability and regular nonzero-mode assumptions.

The natural weak-source timescale `eta^-2` is not dangerous for this benchmark merely because the perturbation starts at `O(eta^2)`; the coefficient disperses too fast for the integral to grow linearly.

Status: `PROVED_HERE`.

---

## 8. No Floquet mechanism for a genuinely dispersive localized packet

Floquet/Mathieu instability requires a coefficient with persistent approximately periodic amplitude over parametrically many cycles.

Status: `KNOWN_THEOREM` / basic hypothesis of Floquet theory.

For the localized free massive-KG packet above,

\[
\|B_{BJ}(t)\|=O((1+t)^{-3/2}),
\]

so the modulation amplitude is integrable and cannot remain periodic with nonzero asymptotic amplitude.

Status: `PROVED_HERE`.

Hence the strict Floquet mechanism is absent in this benchmark.

Status: `PROVED_HERE` under the localized free-dispersive assumptions.

Transient narrow-band amplification remains possible, but its total relative amplitude is bounded by the finite scattering estimate of Section 6.

Status: `PROVED_HERE`.

---

## 9. Complementary non-dispersive periodic toy: homogeneous massive KG

To identify the boundary of the preceding theorem, consider the deliberately nonlocalized flat-space toy

\[
\boxed{
\phi(t)=\eta\cos(mt),
\qquad
\pi_\phi(t)=-\eta m\sin(mt),
}
\]

with zero spatial gradient.

Status: exact solution of the **nongravitating homogeneous free KG equation**; use here is a toy benchmark, not an asymptotically flat self-consistent gravitational background.

For a TT metric perturbation `h_ij`,

\[
\sqrt q
=1-\frac14h_{ij}h^{ij}+O(h^3),
\qquad
\frac1{\sqrt q}
=1+\frac14h_{ij}h^{ij}+O(h^3).
\]

Status: `PROVED_HERE` for traceless `h`.

The homogeneous canonical KG Hamiltonian density is

\[
\mathcal H_m
=\frac{\pi_\phi^2}{2\sqrt q}
+\frac12\sqrt q\,m^2\phi^2.
\]

Its TT quadratic coefficient is

\[
\boxed{
\mathcal H_{m,TT}^{(2)}
=\frac18
\left(\pi_\phi^2-m^2\phi^2\right)
 h_{ij}h^{ij}.
}
\]

Status: `PROVED_HERE` by direct expansion.

For the oscillating homogeneous solution,

\[
\boxed{
\pi_\phi^2-m^2\phi^2
=-\eta^2m^2\cos(2mt).
}
\]

Status: `PROVED_HERE`.

Thus this isolated matter block supplies a persistent TT modulation

\[
\boxed{
\kappa\mathcal H_{m,TT}^{(2)}
=-\frac{\kappa\eta^2m^2}{8}
\cos(2mt)\,h_{ij}h^{ij}.
}
\]

Status: `PROVED_HERE` for one canonical KG block in the project normalization.

---

## 10. Mathieu resonance in the isolated periodic block

Use the standard flat TT gravitational quadratic Hamiltonian normalization

\[
\boxed{
H_{G,TT}^{(2)}
=\int d^3x\left[
\pi_{TT}^{ij}\pi^{TT}_{ij}
+\frac14\partial_kh_{ij}\partial^kh^{ij}
\right].
}
\]

Status: standard project/ADM TT normalization; `KNOWN_THEOREM` at the linearized flat level.

Hamilton's equations for one Fourier-polarization amplitude `q_k(t)` then give, for the isolated one-KG modulation,

\[
\boxed{
\ddot q_k
+\left[
|k|^2
-\frac{\kappa\eta^2m^2}{2}\cos(2mt)
\right]q_k=0.
}
\]

Status: `PROVED_HERE` by direct Hamilton equations.

With `tau=mt`, this is Mathieu's equation

\[
\boxed{
q_k''+[a-2q_M\cos(2\tau)]q_k=0,
\qquad
a=\frac{|k|^2}{m^2},
\qquad
q_M=\frac{\kappa\eta^2}{4}.
}
\]

Status: `PROVED_HERE`.

For small `|q_M|`, the first instability tongue is

\[
\boxed{
|a-1|<|q_M|+O(q_M^2),
}
\]

and at exact resonance `a=1` the dimensionless Floquet exponent is

\[
\boxed{
\mu_\tau=\frac{|q_M|}{2}+O(q_M^2).
}
\]

Status: `KNOWN_THEOREM` for Mathieu's equation.

Therefore the isolated block has primary resonance near

\[
\boxed{|k|=m}
\]

with physical growth rate

\[
\boxed{
\gamma
=\frac{\kappa\eta^2m}{8}
+O(\kappa^2\eta^4m).
}
\]

Status: `PROVED_HERE` by mapping the standard Mathieu exponent to the displayed canonical KG block.

---

## 11. Why the Mathieu toy is not yet a Born--Janus no-go

The homogeneous KG toy is not localized, is not asymptotically flat, and flat space with a nonzero homogeneous energy density is not a self-consistent solution of the full gravitational constraint without additional completion/background terms.

Status: `PROVED_HERE` / immediate consistency check.

Moreover parametric amplification by an oscillating matter background is not uniquely Born--Janus; ordinary GR+matter can also contain periodic time-dependent coefficients.

Status: `KNOWN_THEOREM` / standard parametric-driving logic.

The calculation in Sections 9--10 isolates only the direct canonical matter TT Hessian.  It does not include the full constrained background geometry, descriptor response, boundary generator or the completion-specific subtraction

\[
\Delta B_{BJ}=B_{BJ}-B_{ref}.
\]

Status: `PROVED_HERE` as scope control.

Therefore

\[
\boxed{
\texttt{CONJECTURE: a persistent coherent Born--Janus-specific periodic kernel may support a Mathieu/Floquet resonance.}
}
\]

The isolated toy proves the mechanism is available, not that the full candidate realizes it.

---

## 12. Sharp boundary between safe and dangerous long-time source classes

The two calculations identify a clean functional distinction.

### Integrable-in-time source class

If

\[
\boxed{
\int_0^\infty\|B_{BJ}(t)\|dt<\infty,
}
\]

then the relative interaction propagator converges and there is no unbounded Born--Janus secular accumulation relative to the stable reference evolution.

Status: `PROVED_HERE` under the uniform reference bound.

### Persistent coherent class

If instead `B_BJ(t)` contains a nondecaying periodic or quasiperiodic component,

\[
B_{BJ}(t)\supset\eta^2B_\Omega e^{i\Omega t}+c.c.,
\]

then resonance must be tested on the spectral surfaces of the reference propagator; the Mathieu toy gives the simplest one-mode realization.

Status: `KNOWN_THEOREM` / standard Floquet-resonance logic; existence of such a completion-specific component is `OPEN`.

Thus the next long-time stability target is **not** a freely dispersing localized KG packet.  It is a self-consistent non-dispersive or very long-lived background.

Status: `PROVED_HERE` as research prioritization.

---

## 13. Candidate backgrounds for the next real test

A useful next background must satisfy all of:

1. solve the chosen reference/background constraints rather than being an arbitrary frozen source;
2. possess a specified time generator or a controlled periodic evolution;
3. retain a nondecaying or parametrically long-lived source coefficient;
4. allow a clean Born--Janus minus reference subtraction;
5. keep the reference FP/elliptic patch regular.

Status: `PROVED_HERE` as requirements implied by the preceding scope corrections.

Natural candidates are therefore:

- a self-gravitating complex scalar boson-star-type stationary background, if such matter content is admitted as a **benchmark extension** rather than attributed to published Janus;
- a real-scalar oscillaton/quasiperiodic weak-field background, with the caveat that it is not exactly stationary;
- a compact periodic box benchmark used only to test the Floquet algebra, not asymptotic physics.

Status: research-design options / `CONJECTURE`; none are part of published Janus by default.

The minimal next mathematical step before choosing one is to derive the **general resonant matrix element** of the order-zero completion-specific kernel in the reference TT spectral basis.  That will say exactly which background Fourier components can produce secular growth.

Status: `OPEN` / next calculation.

---

## Claim-status summary

- `KNOWN_THEOREM`: smooth localized free massive KG data in 3+1 dimensions obey `L^infinity` decay `t^-3/2` together with uniform high-Sobolev bounds.
- `PROVED_HERE`: canonical KG stress coefficients then decay as `eta^2 t^-3/2` in high Sobolev norm and are integrable in time.
- `PROVED_HERE`: the currently used order-zero/negative-order spatial reference-leaf operators preserve this time integrability on the regular nonzero-mode patch.
- `PROVED_HERE`: `||B_BJ(t)|| <= C kappa eta^2 (1+t)^-3/2+O(eta^4)` under the stated tame symbol assumptions.
- `PROVED_HERE`: for a uniformly stable reference propagator, the interaction-picture Born--Janus propagator converges to a finite operator `W_+=I+O(kappa eta^2)`.
- `REFUTED`: a localized freely dispersing massive-KG packet generically produces an `O(eta^2 t)` Born--Janus secular correction up to `t~eta^-2`.
- `PROVED_HERE`: strict Floquet growth is absent for that genuinely dispersive benchmark; only bounded transient amplification remains within the hypotheses.
- `PROVED_HERE`: an isolated homogeneous KG matter TT Hessian produces the Mathieu equation `q''+[k^2-(kappa eta^2 m^2/2)cos(2mt)]q=0` in the stated flat TT normalization.
- `KNOWN_THEOREM`: its first Mathieu instability tongue is centered at `|k|=m` with small-modulation Floquet exponent `mu_tau=|q_M|/2+...`.
- `PROVED_HERE`: the corresponding isolated physical growth rate is `gamma=kappa eta^2 m/8+O(kappa^2 eta^4 m)`.
- `PROVED_HERE`: that homogeneous toy is not a self-consistent asymptotically flat Born--Janus background and is not a theory-level no-go.
- `OPEN`: completion-specific resonant matrix element on a self-consistent persistent background; boundary/zero modes; exact stationary/periodic benchmark choice; higher orders and QFT.
