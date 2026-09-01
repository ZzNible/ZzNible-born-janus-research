# Neutral-pair graviton Hessian: principal cone shift and Birman-Schwinger falsifier

**Date:** 2026-09-01

**Purpose.** The two-boundary Moller branch has passed the hard data-count test: the scattering graph is Lagrangian and carries exactly one ordinary GR hard phase space. That does **not** by itself prove stability on nonzero matter backgrounds. This note performs the first explicit background-Hessian test and isolates a particularly sharp benchmark: a `+/-` matter pair whose linear Janus gravitational source cancels.

The result is nontrivial.

> Even when `j_+=j_-` so that the parent metric has zero linear response, the nonlinear Moller readout changes the quadratic graviton operator. In the frozen-stress benchmark,
>
> \[
> \boxed{
> P_{neutral}=D-2B(C,\cdot),\qquad C=G_Sj,
> }
> \]
>
> and for genuine minimally coupled matter the ordinary sector-local seagulls add `U_++U_-`.
>
> To first order in the neutral source, the derivative part is exactly the ordinary GR Jacobi operator evaluated on an **effective background perturbation** `-2C`:
>
> \[
> \boxed{
> D-2B(C,\cdot)=P_{GR}[\eta-2C]+O(C^2).
> }
> \]
>
> Therefore a source-neutral pair can be invisible in the linear parent background while remaining visible to graviton propagation. For small `C` the principal operator is still normally hyperbolic and carries no extra local spin-2 polarization. The remaining danger is a global low-frequency resonance/negative mode, not a high-derivative Ostrogradsky mode.

A scalar static proxy makes the global danger explicit: a compact neutral source produces a Schrödinger-type potential with an exact square-well threshold. Above the threshold a zero-boundary mode appears and then becomes exponentially unstable. This does **not** prove such an instability in full GR; it supplies a precise falsifier for the full tensor benchmark.

All statuses use the project vocabulary.

---

## 1. Reduced hard action and normalization

On the gauge-reduced hard gravitational block, write

\[
\boxed{
S_G[h]
=\frac12\langle h,Dh\rangle
+\frac16V_3(h,h,h)
+O(h^4),
}
\]

with

\[
\boxed{
\langle k,B(u,v)\rangle:=V_3(k,u,v).
}
\]

`V_3` is symmetric modulo the controlled boundary assumptions, hence `B(C,\cdot)` is formally self-adjoint with respect to the reduced pairing.

**Status:** `KNOWN_THEOREM` / project normalization.

The off-shell Moller deck derived previously is

\[
\boxed{
\widehat J(h)
=-h-G_SB(h,h)+O(h^3),
}
\]

where

\[
G_S=\frac12(G_R+G_A),\qquad G_S^\dagger=G_S.
\]

**Status:** prior `PROVED_HERE` on the hard Green patch.

---

## 2. Matter expansion to quadratic order in the parent graviton

For each minimally coupled matter sector, expand the metric dependence at the common background:

\[
\boxed{
S_{m,\sigma}[\eta+k,\psi_\sigma]
=S_{m,\sigma}^{(0)}
+\langle j_\sigma,k\rangle
+\frac12\langle k,U_\sigma k\rangle
+O(k^3).
}
\]

Here

\[
j_\sigma=\frac{\delta S_{m,\sigma}}{\delta g}\Big|_{\eta},
\qquad
U_\sigma=\frac{\delta^2S_{m,\sigma}}{\delta g^2}\Big|_{\eta}.
\]

**Status:** `KNOWN_THEOREM` / definition of first and second metric variations.

For ordinary minimally coupled KG matter, `U_sigma` contains no derivatives of the metric perturbation because the matter Lagrangian contains the metric algebraically but no derivatives of the metric.

**Status:** `KNOWN_THEOREM`.

For the plus sector, `k=h`. For the minus sector,

\[
k=\widehat J(h)
=-h-G_SB(h,h)+O(h^3).
\]

Therefore, through quadratic order in `h`,

\[
\begin{aligned}
S_m^+
&=S_{m,+}^{(0)}
+\langle j_+,h\rangle
+\frac12\langle h,U_+h\rangle
+O(h^3),\\
S_m^-
&=S_{m,-}^{(0)}
-\langle j_-,h\rangle
-\langle j_-,G_SB(h,h)\rangle
+\frac12\langle h,U_-h\rangle
+O(h^3).
\end{aligned}
\]

**Status:** `PROVED_HERE`.

The opposite linear sign comes from the readout Jacobian, not from a wrong-sign matter action.

---

## 3. Neutral-pair benchmark

Define the neutral benchmark by

\[
\boxed{j_+=j_-=j.}
\]

For identical matter configurations after the sheet/frame identification one also has, at the common background,

\[
\boxed{U_+=U_-=U,}
\]

although the frozen-stress benchmark below does not require this second equality.

**Status:** definition / conditional equality for identical sector states.

The linear source cancels:

\[
\boxed{j_+-j_-=0.}
\]

Thus `h=0` is the zeroth/linear parent gravitational background on this benchmark.

**Status:** `PROVED_HERE` at the order considered; an all-order exact neutral solution requires the full matter/deck equations and is not asserted here.

Define

\[
\boxed{C:=G_Sj.}
\]

Using self-adjointness of `G_S` and symmetry of `V_3`,

\[
\begin{aligned}
-\langle j,G_SB(h,h)\rangle
&=-\langle C,B(h,h)\rangle\\
&=-V_3(C,h,h).
\end{aligned}
\]

**Status:** `PROVED_HERE`.

Hence the complete quadratic parent-graviton action on the neutral benchmark is

\[
\boxed{
S_{neutral}^{(2)}[h]
=\frac12\langle h,Dh\rangle
+\frac12\langle h,(U_++U_-)h\rangle
-V_3(C,h,h).
}
\]

Because

\[
V_3(C,h,h)=\langle h,B(C,h)\rangle,
\]

this becomes

\[
\boxed{
S_{neutral}^{(2)}[h]
=\frac12\left\langle h,
\big[D+U_++U_- -2B(C,\cdot)\big]h
\right\rangle.
}
\]

Therefore

\[
\boxed{
P_{neutral}
=D+U_++U_- -2B(C,\cdot).
}
\]

**Status:** `PROVED_HERE` on the hard perturbative benchmark.

For identical KG states,

\[
\boxed{
P_{neutral}=D+2U-2B(C,\cdot).
}
\]

**Status:** `PROVED_HERE`.

For the frozen-stress/external-source truncation, `U_\pm=0`, so

\[
\boxed{
P_{neutral}^{frozen}=D-2B(C,\cdot).
}
\]

**Status:** `PROVED_HERE`.

---

## 4. Sum-source versus difference-background effect

For general frozen sources, the previous field equation was

\[
Dh+\frac12B(h,h)+j_+-j_- -2B(h,G_Sj_-)=0+O(3).
\]

The linear background is

\[
\boxed{
\bar h_1=-G_S(j_+-j_-).
}
\]

Define

\[
A:=G_Sj_+,\qquad C:=G_Sj_-.
\]

Then

\[
\bar h_1=-A+C.
\]

Linearizing the field equation around `bar h_1` gives

\[
\begin{aligned}
P_{\bar h_1}
&=D+B(\bar h_1,\cdot)-2B(C,\cdot)+O(j^2)\\
&=D-B(A+C,\cdot)+O(j^2).
\end{aligned}
\]

Thus

\[
\boxed{
P_{\bar h_1}^{frozen}
=D-B\!\left(G_S(j_++j_-),\cdot\right)+O(j^2).
}
\]

**Status:** `PROVED_HERE`.

This is a sharp structural result:

- the **background parent field** is controlled linearly by the source difference `j_+-j_-`;
- the **first correction to graviton propagation** is controlled by the source sum `j_++j_-`.

**Status:** `PROVED_HERE` in the frozen-stress hard benchmark.

For `j_+=j_-`, the first quantity vanishes while the second doubles.

This is the first explicit `neutral but propagation-active` prediction of the Moller completion candidate.

**Status:** `PROVED_HERE` as a property of the candidate; physical phenomenological interpretation remains `CONJECTURE`.

---

## 5. Geometric interpretation of the neutral Hessian

The ordinary GR Jacobi operator around a weak background perturbation `b` has the expansion

\[
\boxed{
P_{GR}[\eta+b]
=D+B(b,\cdot)+O(b^2).
}

**Status:** `KNOWN_THEOREM` / direct second variation of the Einstein action.

Set

\[
\boxed{b_{eff}:=-2C.}
\]

Then

\[
\boxed{
D-2B(C,\cdot)
=P_{GR}[\eta+b_{eff}]+O(C^2).
}

Therefore

\[
\boxed{
P_{neutral}
=P_{GR}[\eta-2C]+U_++U_-+O(j^2).
}
\]

**Status:** `PROVED_HERE` to first order in the neutral source on the reduced hard patch.

For identical KG states:

\[
\boxed{
P_{neutral}
=P_{GR}[\eta-2C]+2U+O(j^2).
}

The matter seagull `U` is lower differential order in the metric perturbation than the Einstein principal operator.

**Status:** `KNOWN_THEOREM` for minimal KG.

Hence the principal symbol is

\[
\boxed{
\sigma_2(P_{neutral})
=\sigma_2(P_{GR}[\eta-2C])+O(j^2).
}

**Status:** `PROVED_HERE`.

---

## 6. Consequence for local DOF and characteristics

After standard hyperbolic gauge reduction, the Einstein Jacobi operator has normally hyperbolic principal symbol governed by the background Lorentz metric.

**Status:** `KNOWN_THEOREM`.

Therefore if

\[
\boxed{\eta-2C\text{ remains Lorentzian}}
\]

throughout the controlled hard region, the neutral-pair graviton operator remains normally hyperbolic at first source order.

**Status:** `PROVED_HERE` conditional on the perturbative/gauge assumptions.

The KG seagull `U` cannot change this principal cone because it is order zero in metric derivatives.

**Status:** `PROVED_HERE`.

Thus sufficiently weak neutral matter does **not** generate a new high-frequency spin-2 characteristic or an Ostrogradsky higher-derivative graviton at this order.

**Status:** `PROVED_HERE` on the reduced hard perturbative block.

However, the characteristic cone need not coincide with the common-background plus-metric cone. In the neutral benchmark the parent background can remain `eta` at linear order while graviton perturbations see the effective principal metric `eta-2C`.

**Status:** `PROVED_HERE` within the candidate expansion.

This is mathematically allowed but physically nontrivial. It is a falsifiable signature of this completion candidate and is **not** claimed as `SOURCE_JANUS`.

**Status:** `CONJECTURE` for physical interpretation.

---

## 7. Why the previous norm criterion was too crude

The preceding data-count note used the sufficient condition

\[
\|G_SK\|<1
\]

for absence of zero-boundary modes.

For a massless hyperbolic operator on asymptotically flat scattering space, `G_S` is not generically a bounded `L^2 -> L^2` operator because of its characteristic singularity.

**Status:** `KNOWN_THEOREM` / standard Green-operator behavior.

Therefore `||G_SK||<1` should be treated only as a sufficient statement on a specifically chosen weighted/off-shell function space, not as the canonical full scattering criterion.

**Status:** `PROVED_HERE` as a correction of scope.

A better static/low-frequency diagnostic is the Birman-Schwinger/Fredholm criterion after the principal metric shift is first absorbed into the reference hyperbolic operator.

---

## 8. Static scalar proxy

To isolate the global spectral mechanism without pretending to solve the full tensor problem, consider a scalar analogue whose neutral fluctuation equation is

\[
\boxed{
\ddot\chi+H\chi=0,
\qquad
H=-\Delta-V(x).
}
\]

Take

\[
\boxed{V(x)=2\lambda C(x)\ge0.}
\]

This is the scalar counterpart of a sign choice in which the neutral readout correction is attractive in the static operator.

**Status:** definition of a toy benchmark; **not** a GR/Janus field equation.

A zero-frequency hidden mode obeys

\[
\boxed{H\psi=0.}
\]

If `H` has a negative eigenvalue `-gamma^2`, then

\[
\chi(t,x)\propto e^{\gamma t}\psi(x)
\]

is exponentially unstable.

**Status:** `KNOWN_THEOREM`.

---

## 9. Birman-Schwinger criterion

For compactly supported `V>=0`, define at zero energy

\[
\boxed{
\mathcal B_0
:=V^{1/2}(-\Delta)^{-1}V^{1/2}.
}
\]

Under the standard weighted-space hypotheses, `B_0` is compact/positive and the zero-energy threshold occurs when

\[
\boxed{1\in\operatorname{spec}(\mathcal B_0).}
\]

**Status:** `KNOWN_THEOREM` (Birman-Schwinger principle / zero-energy threshold with the usual resonance caveats).

This is the static positive-operator version of the project's general condition

\[
\boxed{-1\in\operatorname{spec}(G_SK).}
\]

**Status:** `PROVED_HERE` as the identification of conventions.

The advantage is that the singular free Green operator is sandwiched by the compact source profile, yielding a well-defined spectral test in the standard setting.

---

## 10. Exact spherical square-well threshold

Choose

\[
\boxed{
V(r)=V_0\,\Theta(R-r),
\qquad V_0>0.
}

For the lowest `l=0` static mode, write

\[
\psi(r)=\frac{u(r)}r.
\]

At zero energy,

\[
\begin{cases}
u''+V_0u=0,&r<R,\\
u''=0,&r>R.
\end{cases}
\]

Regularity at the origin gives

\[
u_{in}=A\sin(\sqrt{V_0}\,r).
\]

At the first zero-energy threshold the exterior solution has `u_out=const`, so matching the derivative at `r=R` requires

\[
\cos(\sqrt{V_0}R)=0.
\]

The first threshold is therefore

\[
\boxed{
V_0R^2=\frac{\pi^2}{4}.
}
\]

**Status:** `PROVED_HERE` / elementary square-well spectral calculation.

For the scalar Moller proxy `V_0=2lambda C_0`,

\[
\boxed{
2\lambda C_0R^2=\frac{\pi^2}{4}
}
\]

is the first neutral-source zero-mode threshold.

**Status:** `PROVED_HERE` in the scalar proxy.

Below the first threshold there is no negative `l=0` bound state; at the threshold there is a zero-energy resonance; above it a negative eigenvalue appears and the wave equation has an exponential mode.

**Status:** `KNOWN_THEOREM` / standard square-well spectrum.

This demonstrates that **correct boundary-data counting does not by itself guarantee stability** of a nonlocal completion on arbitrarily strong backgrounds.

**Status:** `PROVED_HERE` in the proxy.

---

## 11. What is and is not learned from the proxy

### Established for the Born-Janus Moller hard expansion

1. `j_+-j_-` controls the first parent background response.
2. `j_++j_-` controls the first frozen-source correction to graviton propagation.
3. A neutral pair can therefore be background-invisible but propagation-active.
4. The neutral graviton principal operator equals the GR Jacobi principal operator on `eta-2C` to first source order.
5. Minimal KG seagulls do not alter that principal symbol.
6. Weak enough `C` preserving Lorentz signature introduces no new local high-frequency spin-2 polarization.

**Status:** `PROVED_HERE` under the stated hard perturbative assumptions.

### Established only in the scalar proxy

A compact attractive neutral correction can cross a finite spectral threshold and create a zero/unstable mode.

**Status:** `PROVED_HERE` for the proxy only.

### Still open in full GR

Whether the full reduced tensor operator

\[
P_{GR}[\eta-2C]+U_++U_-+\text{higher Moller terms}
\]

develops a physical zero-boundary TT mode on any relevant Janus matter background.

**Status:** `CONJECTURE / OPEN`.

---

## 12. New physical falsifier

The Moller completion predicts, already in the frozen hard benchmark, that two opposite-source sectors can satisfy

\[
\boxed{j_+=j_-}
\]

while producing

\[
\boxed{\bar h_1=0}
\]

and nevertheless

\[
\boxed{\delta P_{grav}=-2B(G_Sj,\cdot)\neq0.}
\]

**Status:** `PROVED_HERE`.

Thus a compensated `+/-` matter distribution is not generically gravitationally invisible to **wave propagation**, even when its static linear parent field cancels.

**Status:** `PROVED_HERE` in the candidate hard expansion; `CONJECTURE` as an observable statement after soft/Coulomb completion.

This could become a valuable discriminator: lensing/phase delay/scattering of gravitational perturbations probes a source-sum combination whereas the linear background probes a source-difference combination.

**Status:** `CONJECTURE` phenomenologically.

---

## 13. Revised P0 stability test

The next full-GR benchmark should no longer begin with a generic abstract norm `||G_SK||`. It should:

1. choose a compact, conserved, weak `+/-` KG stress configuration with `j_+=j_-` after sheet identification;
2. construct `C=G_Sj` with the zero/soft modes explicitly separated;
3. build the gauge-reduced tensor Hessian
   \[
   P_{neutral}=P_{GR}[\eta-2C]+2U+O(j^2);
   \]
4. verify strong hyperbolicity and the two-polarization principal symbol;
5. study the static/low-frequency Lichnerowicz-type spectral problem for a zero-boundary TT mode;
6. only then include higher-order `D^2J,D^3J` corrections and the BMS/Coulomb sector.

**Status:** research program.

A physical TT zero mode at arbitrarily small source amplitude would be a severe no-go. A finite threshold bounded away from the perturbative regime would instead support local classical viability while leaving strong-field stability open.

**Status:** falsification criterion / `CONJECTURE`.