# Dust-radiation transition: exact conformal background and TT cross-Moller PASS

**Date:** 2026-09-03

## Executive result

This pass tests whether the reduced Layer-I tensor deck can be continued through a homogeneous background containing both dust and radiation.

Use the signed open-FLRW benchmark

\[
\boxed{
\dot a_\sigma^2
=1+\sigma\frac{A}{a_\sigma}
+\sigma\frac{B}{a_\sigma^2},
\qquad \sigma=\pm1,
}
\]

on a connected expanding branch with `a_sigma>0` and with no turning/singularity crossing of the interval under study.

The results are:

1. The mixed dust+radiation background is exactly integrable in conformal time.

2. For the canonical TT variable `mu=a h`,

\[
\boxed{
\frac{a_\sigma''}{a_\sigma}
=1+\sigma\frac{A}{2a_\sigma}.
}
\]

The radiation coefficient `B` cancels **exactly** from the tensor potential except through the background function `a_sigma(eta)` itself. The sign-sensitive canonical TT potential is controlled only by dust.

3. At late conformal time,

\[
\frac{A}{a_\sigma(\eta)}=O(e^{-\eta}),
\]

so the TT perturbation is short-range in conformal time even though the background proper-time dust asymptotics require a logarithmic Dollard subtraction.

4. Standard hard-mode wave/Moller operators therefore exist on the late-time patch under the usual no-threshold-resonance assumptions. The cross map

\[
\boxed{
J_{+-}(A,B)
=W_{-,A}(A,B)\,R_0\,W_{+,R}(A,B)^{-1}
}
\]

is anti-symplectic and its reverse is its inverse.

5. The family is smooth through the dynamical radiation-to-dust crossover `a~B/A`; that crossover is not a singular point of the ODE. No new canonical datum is introduced.

6. In the radiation limit `A->0`, the tensor potential becomes exactly constant and

\[
\boxed{J_{+-}(0,B)=R_0,}
\]

recovering the exact radiation overlap PASS.

7. In the dust limit `B->0`, the background still needs Dollard synchronization in proper time, but the hard TT potential remains short-range in conformal time. Thus the dust tensor deck can be constructed as a background-dependent cross-Moller map without adding a second graviton pair.

This gives a conditional but genuine

\[
\boxed{
\texttt{PASS: hard TT reduced deck across a dust+radiation transition.}
}
\]

The pass is limited to linear TT modes on a regular expanding branch. Scalar perturbations, supercurvature/threshold modes, and global evolution through singular/turning points remain open.

---

## 1. Mixed signed background

Consider

\[
\boxed{
\dot a_\sigma^2
=1+\sigma\frac{A}{a_\sigma}
+\sigma\frac{B}{a_\sigma^2}.
}
\]

This is a benchmark with conserved dust-like and radiation-like amplitudes. It is not asserted here that the full published Janus dust-to-radiation transition is uniquely represented by this two-constant normalization.

Status: `PROVED_HERE` as the standard open-FLRW mixed scaling benchmark.

Introduce conformal time on each sheet,

\[
\boxed{d\eta_\sigma=dt/a_\sigma.}
\]

Then

\[
\boxed{
(a_\sigma')^2
=a_\sigma^2+\sigma A a_\sigma+\sigma B.
}
\]

Status: `PROVED_HERE`.

---

## 2. Exact conformal-time integration

Complete the square:

\[
\boxed{
(a_\sigma')^2
=\left(a_\sigma+\sigma\frac A2\right)^2
+\Delta_\sigma,
}
\]

where

\[
\boxed{
\Delta_\sigma:=\sigma B-\frac{A^2}{4}.
}
\]

Status: `PROVED_HERE`.

Let

\[
y_\sigma:=a_\sigma+\sigma\frac A2.
\]

Then

\[
\boxed{y_\sigma'^2=y_\sigma^2+\Delta_\sigma.}
\]

If `Delta_sigma>0`, an expanding branch is

\[
\boxed{
y_\sigma=\sqrt{\Delta_\sigma}\sinh(\eta_\sigma-\eta_{0\sigma}).}
\]

If `Delta_sigma<0`, a regular branch away from the turning point may be written

\[
\boxed{
y_\sigma=\sqrt{-\Delta_\sigma}\cosh(\eta_\sigma-\eta_{0\sigma}).}
\]

The degenerate case `Delta_sigma=0` is exponential.

Status: `PROVED_HERE`.

Therefore the mixed background is exactly solvable in conformal time on each regular branch.

---

## 3. Exact proper-time relation and Dollard logarithm

Since

\[
\frac{dt}{da}
=\frac{a}{\sqrt{a^2+\sigma Aa+\sigma B}},
\]

write `y=a+sigma A/2`. Then

\[
\boxed{
 t-c_\sigma
=\sqrt{y^2+\Delta_\sigma}
-\sigma\frac A2\,\eta_\sigma
}
\]

up to the additive normalization of `eta_sigma`.

Status: `PROVED_HERE`.

At large `a`,

\[
\boxed{
 t
=a-\sigma\frac A2\ln a
-\frac{3A^2/8-\sigma B/2}{a}
+c_\sigma+O(a^{-2}).
}
\]

Status: `PROVED_HERE`.

Thus the dust coefficient `A` alone produces the long-range logarithmic proper-time phase, while `B` contributes at subleading order.

This reproduces and sharpens the earlier generalized Dollard result.

---

## 4. Conformal time has no logarithmic long-range defect

From

\[
\frac{d\eta}{da}
=\frac1{\sqrt{a^2+\sigma Aa+\sigma B}},
\]

the large-`a` expansion is

\[
\boxed{
\eta_\sigma
=\ln a
+\sigma\frac{A}{2a}
-\left(\frac{3A^2}{16}-\sigma\frac B4\right)a^{-2}
+\eta_{0\sigma}
+O(a^{-3}).
}
\]

Status: `PROVED_HERE`.

Hence after fixing the additive conformal-time boundary synchronization, the deviation from the Milne conformal clock is short-range.

Status: `PROVED_HERE`.

This distinction is important:

\[
\boxed{
\text{background proper-time scattering: Dollard-long-range},
}
\]

while

\[
\boxed{
\text{hard TT conformal-time scattering: short-range}.
}
\]

Status: `PROVED_HERE`.

---

## 5. Exact canonical tensor potential

For a TT mode on an open FLRW background, use the canonical variable

\[
\boxed{\mu_k=a h_k.}
\]

Its equation is

\[
\boxed{
\mu_k''+
\left(\omega_k^2-\frac{a''}{a}\right)\mu_k=0,
}
\]

with the open-harmonic curvature convention absorbed into `omega_k`.

Status: `KNOWN_THEOREM`.

Differentiate the exact mixed background equation

\[
(a_\sigma')^2=a_\sigma^2+\sigma A a_\sigma+\sigma B.
\]

Then

\[
2a_\sigma'a_\sigma''
=(2a_\sigma+\sigma A)a_\sigma',
\]

so on a regular branch

\[
\boxed{
a_\sigma''=a_\sigma+\sigma\frac A2.}
\]

By continuity this holds through regular turning points where the differentiated relation is smooth.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\frac{a_\sigma''}{a_\sigma}
=1+\sigma\frac{A}{2a_\sigma}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The coefficient `B` cancels explicitly.

---

## 6. Radiation affects TT only through the background clock/scale factor

The canonical TT operator is

\[
\boxed{
L_{T,\sigma}
=\partial_{\eta_\sigma}^2
+\kappa_k^2
-\sigma\frac{A}{2a_\sigma(\eta_\sigma)},
}
\]

where

\[
\boxed{\kappa_k^2:=\omega_k^2-1.}
\]

Status: `PROVED_HERE`.

Thus the radiation coefficient `B` enters only implicitly through the exact background function `a_sigma(eta_sigma)` and boundary synchronization, not as an independent explicit tensor potential term.

Status: `PROVED_HERE`.

For `A=0`,

\[
\boxed{L_{T,+}=L_{T,-}=\partial_\eta^2+\kappa_k^2}
\]

for every `B` on the corresponding radiation branches.

Status: `PROVED_HERE`.

---

## 7. Short-range hard tensor potential

At late conformal time,

\[
a_\sigma(\eta_\sigma)\sim C_\sigma e^{\eta_\sigma}
\]

on every expanding Milne-like branch.

Therefore

\[
\boxed{
V_\sigma(\eta_\sigma)
:=\sigma\frac{A}{2a_\sigma(\eta_\sigma)}
=O(e^{-\eta_\sigma}).
}
\]

Hence

\[
\boxed{V_\sigma\in L^1([\eta_0,\infty))}
\]

on any late-time regular branch.

Status: `PROVED_HERE`.

For hard modes

\[
\boxed{\kappa_k>0,}
\]

standard one-dimensional short-range scattering theory gives asymptotic wave/Moller maps for the linear oscillator equation, absent a threshold pathology.

Status: `KNOWN_THEOREM`.

The threshold/supercurvature block `kappa_k=0` is excluded from this pass.

---

## 8. Symplectic wave maps

Write the canonical TT state for each mode as

\[
X=(\mu,\pi),
\qquad
\pi=\mu'.
\]

The evolution is Hamiltonian with symplectic form

\[
\boxed{\Omega_T=d\pi\wedge d\mu.}
\]

Therefore every finite-time transfer map and every well-defined asymptotic Moller map preserves `Omega_T`.

Status: `KNOWN_THEOREM`.

Let

\[
W_{\sigma,R}(A,B),
\qquad
W_{\sigma,A}(A,B)
\]

be the retarded/incoming and advanced/outgoing TT Moller maps relative to the free operator

\[
L_0=\partial_\eta^2+\kappa_k^2
\]

with the chosen boundary clock synchronization.

Then

\[
\boxed{W_{\sigma,R/A}^*\Omega_T=\Omega_T.}
\]

Status: `PROVED_HERE` conditional on existence of the wave operators.

---

## 9. Mixed-era cross-Moller deck

Let the free PT/fiber map be

\[
\boxed{R_0(Q,P)=(-UQ,+UP),}
\]

so

\[
\boxed{R_0^*\Omega_T=-\Omega_T.}
\]

Status: prior `PROVED_HERE`.

Define

\[
\boxed{
J_{+-}(A,B)
:=W_{-,A}(A,B)\,R_0\,W_{+,R}(A,B)^{-1}.
}
\]

Then

\[
\boxed{
J_{+-}(A,B)^*\Omega_T=-\Omega_T.
}

Status: `PROVED_HERE`.

Define the reverse arrow

\[
\boxed{
J_{-+}(A,B)
:=W_{+,R}(A,B)\,R_0^{-1}\,W_{-,A}(A,B)^{-1}.
}
\]

Then

\[
\boxed{J_{-+}=J_{+-}^{-1}.}
\]

Status: `PROVED_HERE`.

Thus the transition background admits the same fibered two-arrow/canonical-relation structure as the hard Moller branch.

---

## 10. Smoothness through the radiation-to-dust crossover

The physical radiation-to-dust crossover occurs when the two source terms are comparable,

\[
\boxed{A/a\sim B/a^2,}
\]

i.e.

\[
\boxed{a\sim B/A}
\]

when `A,B` are nonzero and the signs admit that branch.

At such a point, the exact background ODE coefficient

\[
a^2+\sigma Aa+\sigma B
\]

is smooth. The tensor potential

\[
V_\sigma=\sigma A/(2a_\sigma)
\]

is also smooth whenever `a_sigma>0`.

Therefore the first-order Hamiltonian TT system has smooth coefficients through the crossover.

Status: `PROVED_HERE`.

Standard parameter-dependent ODE theory implies that finite-time fundamental matrices depend smoothly on the background parameters and initial/boundary data on any compact interval avoiding singular/branch-changing points.

Status: `KNOWN_THEOREM`.

For the late-time wave operators, the exponential `L^1` bound may be chosen uniformly on a sufficiently small regular parameter neighborhood. The Volterra construction then gives continuous, and under the corresponding smooth coefficient bounds differentiable, dependence on `(A,B)`.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

Hence the TT cross-Moller family does not acquire a singularity merely because the dominant homogeneous equation of state changes from radiation to dust.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 11. Radiation limit

Set

\[
A=0.
\]

Then

\[
V_\sigma=0
\]

exactly, independently of `B`, and the Moller maps relative to `L_0` reduce to the identity after the conformal boundary phases are fixed:

\[
\boxed{W_{\sigma,R/A}(0,B)=I.}
\]

Therefore

\[
\boxed{J_{+-}(0,B)=R_0.}
\]

Status: `PROVED_HERE`.

This is exactly the radiation zero-mode/TT overlap map derived in the preceding pass.

Thus the mixed-era family has the correct radiation endpoint.

Status:

\[
\boxed{\texttt{PASS}}.
\]

---

## 12. Dust limit

Set

\[
B=0.
\]

The background proper-time asymptotics retain the logarithmic term

\[
 t=a-\sigma\frac A2\ln a+c_\sigma+O(a^{-1}),
\]

so the background sheet synchronization remains Dollard-type.

Status: `PROVED_HERE`.

But the canonical tensor potential is still

\[
\boxed{V_\sigma=\sigma A/(2a_\sigma)=O(e^{-\eta_\sigma}),}
\]

so it is short-range in conformal time.

Status: `PROVED_HERE`.

Therefore the dust TT fiber does **not** require a Dollard-modified tensor wave operator once the background clocks themselves have been correctly synchronized.

Status: `PROVED_HERE`.

A nontrivial background-dependent cross-Moller TT deck is therefore available on the late-time hard patch.

Status: `PROVED_HERE` conditional on the standard wave-operator hypotheses.

---

## 13. No new canonical pair at the transition

For each fixed background label `(A,B)` and each hard tensor harmonic, the vertical phase space is the ordinary two-dimensional canonical pair

\[
(\mu_k,\pi_k).
\]

The cross-Moller map is an invertible anti-symplectic map between the plus and minus fibers.

No extra solution constant is introduced by composing the two evolution/wave maps with `R_0`.

Status: `PROVED_HERE`.

The homogeneous coefficients `(A,B)` are base/coupled boundary labels in the Layer-I organization, not new TT canonical pairs.

Status: `PROVED_HERE` as the same classification used in the preceding fibered formulation.

Therefore the radiation-to-dust crossover does not by itself hide a second graviton mode.

Status: `PROVED_HERE`.

---

## 14. First-Born form near the radiation fiber

For small dust amplitude `A`, write

\[
L_{T,\sigma}
=L_0-\sigma A U_\sigma+O(A^2),
\]

with

\[
\boxed{U_\sigma(\eta)=\frac1{2a_{\sigma,rad}(\eta)}}
\]

on the `A=0` radiation backgrounds.

Then schematically

\[
W_{+,R}=I+A G_RU_++O(A^2),
\]

\[
W_{-,A}=I-A G_AU_-+O(A^2),
\]

and hence

\[
\boxed{
J_{+-}
=R_0
-A\left(G_AU_-R_0+R_0G_RU_+\right)
+O(A^2).
}
\]

Status: `PROVED_HERE` at formal first Born order, with the Green operators understood on the hard `kappa_k>0` space.

The first correction is therefore a background-dependent scattering response, not a new independent TT datum.

Status: `PROVED_HERE`.

---

## 15. What the PASS means

The result establishes compatibility of three pieces on one cosmological perturbative stratum:

\[
\boxed{
\text{homogeneous dust+radiation background labels}
}
\]

\[
\boxed{
\text{one vertical hard TT canonical pair per mode}
}
\]

\[
\boxed{
\text{anti-symplectic cross-boundary sheet map}
}
\]

through the radiation-to-dust crossover.

Status: `PROVED_HERE` under the stated regular-branch/hard-mode assumptions.

Thus the reduced Layer-I geometry survives a substantially stronger overlap test than pure radiation.

---

## 16. What the PASS does not establish

This result does not prove:

- the historical Janus local cross-source factors;
- a local Cartan/Holst parent lift;
- scalar cosmological perturbation compatibility;
- supercurvature/zero-frequency mode compatibility;
- global evolution through a branch singularity or a parameter value where the turning-point structure changes;
- nonlinear TT self-interaction compatibility;
- matter backreaction beyond the chosen homogeneous background.

Status: scope statement.

---

## 17. New frontier

The tensor sector is now sufficiently positive that the next overlap should target the sector most likely to fail: **scalar cosmological perturbations**.

Unlike TT modes, scalar perturbations mix gravity and matter constraints. They therefore directly test whether the fibered reduced deck can coexist with the physical source/constraint structure rather than only with free propagation on a solved background.

A decisive next benchmark is:

1. choose one canonical gauge-invariant scalar variable for a single perfect-fluid or scalar-field realization of the radiation/dust background;
2. derive its reduced Mukhanov-Sasaki/Jacobi symplectic form on both signed sheets;
3. test whether the cross-Moller map is anti-symplectic and smooth through the transition;
4. check whether the charge flip requires an additional entropy/isocurvature datum;
5. if two independent matter sectors are included, determine whether the scalar constraint reintroduces the local HDA/mixed-stress obstruction already found in the ambient parent analysis.

The tensor PASS therefore moves the critical Layer-I test from TT propagation to constrained scalar perturbations.