# Exact KG wavepacket: transient graviton resonance, not a Floquet vacuum instability

**Date:** 2026-09-01

**Purpose.** The previous spherical pass showed that a static localized free KG lump on Minkowski does not exist, so the next matter benchmark must use an exact time-dependent KG state. This note constructs that benchmark and asks the sharp stability question:

> Can an exact finite-energy neutral `+/-` KG wavepacket generate a genuine exponentially growing Floquet graviton mode in the Moller completion?

The answer separates two physically distinct situations.

1. A **generic finite-energy KG wavepacket is not periodic**, so Floquet theory is not the correct asymptotic stability test. Under the standard local-decay/hyperbolicity assumptions on the hard block, its time-dependent graviton Hessian has zero asymptotic exponential Lyapunov exponent. It can produce finite scattering/amplification, but not an eternal Floquet instability.
2. An **eternal monochromatic/coherent pump** does possess exact parametric resonance kinematics. The quadratic KG stress contains a harmonic with four-momentum `Q=P+P'`; for two future massive KG momenta this `Q` is future timelike, and therefore can split into two future null graviton momenta. In the identical neutral pair the first Hessian correction is twice the ordinary one-sector GR+KG correction, so the generic nonzero scalar-graviton coupling is enhanced rather than cancelled. This is a pump resonance, not a vacuum ghost.

The finite packet therefore turns the apparent Floquet danger into a **finite Bogoliubov/scattering problem**, exactly matching the two-boundary architecture.

All important statements carry exactly one project status.

---

## 1. Exact finite-energy free KG packet

Work on the common Minkowski hard patch and take a real free massive scalar,

\[
(\Box+m^2)\phi=0,
\qquad m>0.
\]

An exact real solution is

\[
\boxed{
\phi(t,\mathbf x)
=\int\frac{d^3p}{(2\pi)^3\sqrt{2\omega_{\mathbf p}}}
\left[
 a(\mathbf p)e^{-i\omega_{\mathbf p}t+i\mathbf p\cdot\mathbf x}
 +\overline{a(\mathbf p)}e^{+i\omega_{\mathbf p}t-i\mathbf p\cdot\mathbf x}
\right],
}
\]

with

\[
\omega_{\mathbf p}=\sqrt{|\mathbf p|^2+m^2}.
\]

For `a` smooth and sufficiently rapidly decaying, the solution has finite KG energy and smooth localized initial data.

**Status:** `KNOWN_THEOREM`.

Take identical sector states after the sheet/frame identification,

\[
\boxed{
\phi_+=\phi_-:=\phi.
}
\]

Then their flat-background stress covectors agree,

\[
\boxed{j_+=j_-=:j[\phi].}
\]

**Status:** `PROVED_HERE` from identical minimally coupled matter actions/readout frames at the common background.

Consequently the parent metric has no linear Janus source,

\[
\boxed{j_+-j_-=0.}
\]

**Status:** prior `PROVED_HERE`.

---

## 2. Exact frequency content of the KG stress

The flat KG stress is quadratic in `phi` and its first derivatives. Substituting the Fourier representation gives terms with phases

\[
\boxed{
\exp\{-i[(\omega_{\mathbf p}\pm\omega_{\mathbf q})t
-(\mathbf p\pm\mathbf q)\cdot\mathbf x]\}.
}
\]

**Status:** `PROVED_HERE` by direct bilinear expansion.

Thus the stress spectrum contains both difference and sum channels:

\[
Q_-:=P-P',
\qquad
Q_+:=P+P',
\]

where

\[
P=(\omega_{\mathbf p},\mathbf p),
\qquad
P'=(\omega_{\mathbf q},\mathbf q)
\]

are future timelike KG momenta.

**Status:** `PROVED_HERE`.

A generic localized packet contains a continuum of such frequencies. Unless the Fourier support is specially discrete/commensurate, the resulting stress and graviton Hessian are **not periodic in time**.

**Status:** `PROVED_HERE`.

Therefore applying a single Floquet exponent to a generic finite-energy KG packet is mathematically inappropriate.

**Status:** `REFUTED` for the generic packet benchmark.

---

## 3. Neutral-pair graviton Hessian for genuine KG matter

The previous neutral-pair derivation gave

\[
\boxed{
P_{neutral}
=D+U_++U_- -2B(C,\cdot),
\qquad
C=G_Sj.
}
\]

**Status:** prior `PROVED_HERE`.

For identical KG states,

\[
U_+=U_-=:U[\phi],
\]

so

\[
\boxed{
P_{neutral}
=D+2U[\phi]-2B(C[\phi],\cdot).
}
\]

**Status:** `PROVED_HERE`.

Both `U[phi]` and `C[phi]` are quadratic in the KG amplitude at this order. Hence

\[
\boxed{K[\phi]:=P_{neutral}-D=O(\phi^2).}
\]

**Status:** `PROVED_HERE`.

No new higher time derivative of the graviton is introduced by the KG seagull: `U` is algebraic in the metric perturbation for minimal scalar coupling, while `B(C,.)` has the ordinary Einstein Jacobi differential order.

**Status:** `KNOWN_THEOREM` / prior principal-symbol result.

---

## 4. Exact doubling identity relative to ordinary one-sector GR+KG

This point is useful because it determines whether the neutral pairing cancels or enhances the ordinary scalar-graviton pump.

For one ordinary plus-sector scalar `phi`, the linear metric sourced by `j` is

\[
\boxed{h_{GR}=-G_Sj=-C.}
\]

**Status:** prior `PROVED_HERE` in the project source convention.

The first source-order graviton Hessian in ordinary GR+KG is

\[
\boxed{
P_{1sector}
=D+B(h_{GR},\cdot)+U
=D-B(C,\cdot)+U.
}

**Status:** `PROVED_HERE` from the second variation of `S_G+S_m`.

The neutral Born-Janus Hessian is therefore

\[
\begin{aligned}
P_{neutral}
&=D-2B(C,\cdot)+2U\\
&=D+2\left[P_{1sector}-D\right].
\end{aligned}
\]

Hence

\[
\boxed{
P_{neutral}-D
=2\left(P_{1sector}-D\right)
}
\]

at the first nontrivial source order.

**Status:** `PROVED_HERE` for identical neutral KG states on the hard perturbative patch.

Thus the neutral pairing does **not** cancel the ordinary GR+KG graviton pump kernel; it doubles its first correction.

**Status:** `PROVED_HERE`.

This is a candidate-completion result, not `SOURCE_JANUS`.

---

## 5. Hard local-decay stability criterion

Write the reduced linear graviton perturbation equation schematically as a first-order energy system

\[
\boxed{
\partial_t X=(A_0+V(t))X,
}

where `A_0` is the free reduced GR generator and `V(t)` is induced by `K[phi](t)` after the standard first-order reduction.

**Status:** `KNOWN_THEOREM` / standard reduction of a normally hyperbolic equation.

Assume the hard energy norm obeys

\[
\boxed{
\frac{d}{dt}\|X(t)\|_E
\le c(t)\|X(t)\|_E,
}

with `c(t)>=0` controlled by the relevant coefficient norms of `V(t)`.

**Status:** `KNOWN_THEOREM` under standard symmetric-hyperbolic energy estimates.

Then Gronwall gives

\[
\boxed{
\|X(t)\|_E
\le
\|X(0)\|_E
\exp\left(\int_0^t c(s)ds\right).
}

**Status:** `KNOWN_THEOREM`.

Define the upper asymptotic exponential growth rate

\[
\lambda_+
:=\limsup_{t\to\infty}
\frac1t\log\frac{\|X(t)\|_E}{\|X(0)\|_E}.
\]

Then

\[
\boxed{
\lambda_+
\le
\limsup_{t\to\infty}
\frac1t\int_0^t c(s)ds.
}

**Status:** `PROVED_HERE`.

Therefore if

\[
\boxed{c(t)\to0}
\]

on the hard local scattering region, Cesaro convergence gives

\[
\boxed{\lambda_+\le0.}
\]

**Status:** `PROVED_HERE`.

More strongly, if `c in L^1(dt)`, the total amplification factor is finite.

**Status:** `PROVED_HERE` from Gronwall.

This provides the correct theorem for a dispersing wavepacket: decay of the pump coefficients rules out a positive asymptotic Floquet/Lyapunov exponent without requiring periodicity.

---

## 6. Application to an exact finite-energy KG scattering packet

For sufficiently localized smooth data, the free massive KG field in `3+1` dimensions has dispersive local decay; in particular the field and first derivatives decay in local sup norms, and quadratic stress components decay faster.

**Status:** `KNOWN_THEOREM` for the free KG dispersive equation under standard weighted-regularity hypotheses.

The hard/nonzero-mode gravitational response to a localized scattering source also decays locally after separating the conserved Coulomb/zero-mode sector.

**Status:** `CONJECTURE` in the exact function-space formulation needed by this project; standard linear scattering theory strongly supports it, but the BMS/Coulomb split has not yet been completed here.

Under that hard-decay assumption,

\[
\boxed{c(t)\to0,}
\]

and hence

\[
\boxed{\lambda_+=0}
\]

for the asymptotic hard evolution, up to the trivial free oscillatory norm convention.

**Status:** `PROVED_HERE` conditional on the stated decay estimate.

Therefore a genuine finite-energy neutral KG packet does not produce an **eternal exponential Floquet instability** on the hard branch.

**Status:** `PROVED_HERE` under the same decay/hyperbolicity assumptions.

It can still produce a finite amount of mode conversion/amplification while the packet overlaps the graviton.

**Status:** `PROVED_HERE` as the remaining possibility allowed by the finite-time evolution operator.

---

## 7. Why an eternal monochromatic pump is different

To identify whether finite amplification can be resonantly enhanced, consider one idealized coherent Fourier component. This is a diagnostic limit, not a finite-energy asymptotically flat state.

Let

\[
P=(\omega_{\mathbf p},\mathbf p),
\qquad P^2=m^2>0
\]

in the `(+---)` momentum convention.

The quadratic KG stress has a sum harmonic with

\[
\boxed{Q=2P}
\]

for a single real monochromatic mode, and more generally `Q=P+P'` for two pump components.

**Status:** `PROVED_HERE`.

Since `P,P'` are future timelike,

\[
\boxed{Q=P+P'\text{ is future timelike}.}
\]

**Status:** `KNOWN_THEOREM` / Lorentzian cone convexity.

A future timelike four-vector can be decomposed into a sum of two future null four-vectors.

**Status:** `KNOWN_THEOREM`.

For `Q=2P`, go to the pump rest frame:

\[
Q=(2m,\mathbf0).
\]

Then for any unit vector `n`,

\[
\boxed{
K_1=(m,m\mathbf n),
\qquad
K_2=(m,-m\mathbf n)
}
\]

satisfy

\[
K_1^2=K_2^2=0,
\qquad
K_1+K_2=Q.
\]

**Status:** `PROVED_HERE`.

Thus the exact parametric pair-resonance kinematics

\[
\boxed{Q=K_1+K_2}
\]

is available.

**Status:** `PROVED_HERE`.

In a general frame this is the resonance surface

\[
\boxed{
|\mathbf k|
+|\mathbf q-\mathbf k|
=Q^0,
\qquad
\mathbf q=\mathbf Q.
}
\]

**Status:** `PROVED_HERE`.

---

## 8. Two-mode parametric system

Project the periodic part of the graviton Hessian onto two free hard modes whose momenta satisfy `K1+K2=Q`. After removing the fast free phases, the resonant rotating-wave system has the generic form

\[
\boxed{
\dot A=\mu B^*e^{+i\Delta t},
\qquad
\dot B^*=\bar\mu A e^{-i\Delta t},
}
\]

where `Delta=Q^0-|k_1|-|k_2|` is detuning and `mu` is the projected tensor pump matrix element.

**Status:** `KNOWN_THEOREM` / standard first-order averaging of a weak parametric oscillator, conditional on a nonzero projected kernel.

At exact resonance `Delta=0`,

\[
\frac{d}{dt}
\begin{pmatrix}A\\B^*\end{pmatrix}
=
\begin{pmatrix}0&\mu\\\bar\mu&0\end{pmatrix}
\begin{pmatrix}A\\B^*\end{pmatrix},
\]

whose eigenvalues are

\[
\boxed{\gamma_\pm=\pm|\mu|.}
\]

**Status:** `PROVED_HERE`.

Therefore an **eternal undepleted periodic pump** has a Floquet instability band whenever the projected coupling `mu` is nonzero.

**Status:** `PROVED_HERE` conditional on `mu != 0` and the pump approximation.

This is the ordinary parametric-amplification mechanism, not evidence of a negative-energy graviton.

**Status:** `PROVED_HERE` as a structural distinction.

---

## 9. Is the scalar-graviton pump matrix element zero?

For ordinary minimally coupled GR+KG, scalar-scalar to graviton-graviton interactions are generically nonzero: they arise from the metric Hessian/seagull and the ordinary Einstein-mediated terms.

**Status:** `KNOWN_THEOREM` / standard perturbative GR matter coupling.

The doubling identity of Section 4 shows that the first Born-Janus neutral Hessian correction is exactly twice the corresponding ordinary one-sector correction:

\[
P_{neutral}-D=2(P_{1sector}-D).
\]

Therefore any ordinary one-sector mode pair with nonzero projected coupling has

\[
\boxed{\mu_{neutral}=2\mu_{1sector}}
\]

at this first source order, in the same hard normalization.

**Status:** `PROVED_HERE`.

Hence the neutral construction does not create a mysterious new resonance channel; it **doubles a standard GR+KG pump channel while cancelling the linear parent background source**.

**Status:** `PROVED_HERE`.

The exact polarization-resolved coefficient for a specified packet remains to be computed before making numerical growth predictions.

**Status:** `CONJECTURE` / open numerical benchmark.

---

## 10. Finite packet converts exponential pump growth into finite gain

For a packet, the resonant matrix element becomes an envelope `mu(t)` rather than a constant. At exact instantaneous phase matching, the same two-mode system obeys the norm estimate

\[
\boxed{
\frac{d}{dt}\sqrt{|A|^2+|B|^2}
\le |\mu(t)|\sqrt{|A|^2+|B|^2}.
}

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{
\mathcal G
:=\frac{\sqrt{|A(+\infty)|^2+|B(+\infty)|^2}}
{\sqrt{|A(-\infty)|^2+|B(-\infty)|^2}}
\le
\exp\left(\int_{-\infty}^{+\infty}|\mu(t)|dt\right)
}

whenever the integral is finite.

**Status:** `PROVED_HERE`.

So a localized pump gives a **finite scattering gain**, not an asymptotic Floquet exponent.

**Status:** `PROVED_HERE` under integrable-envelope assumptions.

If the packet is long and quasi-monochromatic, the finite gain can be large, scaling roughly like `exp(|mu| T_coh)` within the undepleted linear approximation.

**Status:** `CONJECTURE` / standard narrow-band approximation until an explicit packet is chosen.

Backreaction and pump depletion eventually invalidate unlimited exponential growth in the fully coupled nonlinear system.

**Status:** `KNOWN_THEOREM` as a general limitation of the fixed-pump approximation; quantitative saturation here remains open.

---

## 11. Interpretation in the two-boundary Moller architecture

For a finite-energy packet, the correct object is therefore a scattering/Bogoliubov map between hard in/out graviton data:

\[
\boxed{
\begin{pmatrix}a_{out}\\a_{out}^*\end{pmatrix}
=\mathcal S_{KG}
\begin{pmatrix}a_{in}\\a_{in}^*\end{pmatrix}.
}

**Status:** `KNOWN_THEOREM` structurally for linear fields in a time-dependent classical background, conditional on asymptotic completeness of the chosen hard patch.

No new homogeneous graviton datum is introduced by this map; it transforms the same in-data into out-data.

**Status:** `PROVED_HERE`.

This is exactly the type of object naturally accommodated by the project's Lagrangian scattering graph.

**Status:** `PROVED_HERE` as an architecture match.

Thus the exact KG wavepacket benchmark **supports the two-boundary interpretation** more naturally than a Floquet/Cauchy interpretation.

**Status:** `PROVED_HERE` as a structural conclusion, not as proof of the full theory.

---

## 12. Sharp falsifiers that remain

The wavepacket pass does not prove stability of the full completion. The next falsifiers are now sharper:

1. **Hard hyperbolicity failure:** the effective principal metric leaves the Lorentzian domain for perturbatively small packet amplitude.
2. **Nonintegrable hard pump:** after correct Coulomb/BMS subtraction, the coefficient norm fails to have vanishing time average and yields a positive hard Lyapunov exponent.
3. **Physical zero-boundary mode:** the full tensor history operator develops a nontrivial kernel with zero Moller in/out datum.
4. **Polarization-resolved anomalous sign:** an explicit KG packet yields a negative-energy/ghost norm rather than an ordinary symplectic Bogoliubov mixing.
5. **Soft/Coulomb obstruction:** the hard finite-gain map cannot be glued consistently to ADM/Bondi charges and memory.

**Status:** research program / `CONJECTURE` until tested.

---

## 13. Main conclusion

For an exact finite-energy free KG packet, the proposed Floquet test must be reformulated.

\[
\boxed{
\text{localized KG packet}
\Longrightarrow
\text{transient time-dependent Hessian}
\Longrightarrow
\text{finite graviton scattering/amplification},
}
\]

not an eternal Floquet vacuum instability, provided the hard coefficients decay in the standard scattering sense.

**Status:** `PROVED_HERE` conditional on the hard local-decay estimate.

The monochromatic limit nevertheless has exact two-graviton resonance kinematics, and the identical neutral pair doubles the ordinary first-order GR+KG pump kernel:

\[
\boxed{
\mu_{neutral}=2\mu_{1sector}.
}

**Status:** `PROVED_HERE` at the first source order.

This gives a clean next calculational target: choose an explicit Schwartz KG packet, project `K[phi]` onto a pair of TT graviton wavepackets satisfying the near-resonance geometry, and compute the finite Bogoliubov coefficient rather than a Floquet exponent.