# Neutral spherical tensor stability and the static-KG benchmark no-go

**Date:** 2026-09-01

**Purpose.** The previous neutral-pair Hessian pass showed that a compensated source `j_+=j_-` has zero linear parent background but changes the graviton Jacobi operator according to

\[
P_{neutral}=D+U_++U_- -2B(C,\cdot),
\qquad
C=G_Sj.
\]

The immediate next step was to choose a compact static KG source and search for a tensor zero mode. A first falsification check shows that this benchmark, if interpreted as a free asymptotically flat stationary KG lump on Minkowski, does not exist. We therefore replace it by the cleanest exact tensor proxy: a compact conserved spherical external source / weak perfect-fluid ball, while keeping the distinction from a genuine KG calculation explicit.

The main result is:

> In the frozen-source neutral spherical benchmark, the first-order exterior graviton operator is exactly the ordinary GR Jacobi operator around a weak Schwarzschild field of **effective mass twice the mass carried by one sector**. The Regge-Wheeler axial potential is positive outside the source for `l>=2`, and the weak uniform-density interior axial potential is also positive. Hence there is no infinitesimal axial zero/unstable hard graviton mode in this benchmark. Any instability must enter through the polar/matter-coupled sector, higher Moller orders, strong compactness, nonspherical/time-dependent structure, or unresolved soft/Coulomb modes.

A second candidate-specific consequence is that a neutral `+/-` pair can be invisible to the linear plus-metric background while remaining visible to high-frequency gravitational-wave propagation. This is a derived property of the completion candidate, **not** a published Janus claim.

All important claims carry exactly one project status.

---

## 1. Exact stationary localized free KG benchmark does not exist

Take a real free massive KG field on Minkowski,

\[
(\Box-m^2)\phi=0,
\]

with `m>0`.

For a static finite-energy configuration `phi(x)`, the equation is

\[
(-\Delta+m^2)\phi=0.
\]

Multiply by `phi`, integrate over `R^3`, and use decay sufficient to remove the boundary term:

\[
\int_{\mathbb R^3}
\left(|\nabla\phi|^2+m^2\phi^2\right)d^3x=0.
\]

Therefore

\[
\boxed{\phi=0.}
\]

**Status:** `KNOWN_THEOREM` / elementary positivity argument.

For a complex or two-real-component time-harmonic ansatz

\[
\phi(t,x)=e^{-i\omega t}f(x),
\]

the spatial equation is

\[
(-\Delta+m^2-\omega^2)f=0.
\]

If `omega^2<m^2`, the same positivity argument gives `f=0` for a regular decaying solution. If `omega^2>m^2`, the asymptotic equation is oscillatory and has no nonzero square-integrable localized solution. At threshold `omega^2=m^2`, an `L^2` harmonic function is again trivial.

**Status:** `KNOWN_THEOREM`.

Hence:

\[
\boxed{
\text{nontrivial globally regular asymptotically localized stationary free KG lump on Minkowski}
}
\]

is absent.

**Status:** `REFUTED` as an exact benchmark assumption.

This does **not** exclude self-gravitating boson stars, self-interacting scalar solitons, cavity modes, wave packets, or time-dependent KG configurations.

**Status:** `PROVED_HERE` as a scope statement.

Therefore the project must not fake a compact static free-KG density merely to obtain a convenient spectral potential.

---

## 2. Clean replacement benchmark: compact conserved spherical source

For the tensor stability calculation, take a static compact conserved source with total one-sector mass parameter `M` and support `r<=R`. It may be viewed as an external conserved source or, to first weak-field order, as the stress of a weak spherical fluid ball whose hydrostatic pressure is higher order in compactness.

**Status:** definition of the benchmark.

The source is used only to test the Moller graviton Hessian. It is not claimed to be a fundamental KG state.

**Status:** `PROVED_HERE` as a scope statement.

Impose the neutral pairing

\[
\boxed{j_+=j_-=j.}
\]

Then the linear parent field vanishes:

\[
\boxed{\bar h_1=-G_S(j_+-j_-)=0.}
\]

**Status:** prior `PROVED_HERE`.

Define

\[
C:=G_Sj.
\]

For the frozen-source benchmark,

\[
\boxed{P_{neutral}=D-2B(C,\cdot).}
\]

**Status:** prior `PROVED_HERE`.

---

## 3. Effective background mass is doubled, not cancelled

For an ordinary plus-only source `j`, the same project convention gives

\[
\boxed{h_{GR}[j]=-G_Sj=-C.}
\]

**Status:** `PROVED_HERE` from the linear source convention.

The neutral Hessian was shown to satisfy

\[
D-2B(C,\cdot)
=P_{GR}[\eta-2C]+O(C^2).
\]

Since `-C=h_GR[j]`,

\[
\boxed{
\eta-2C
=\eta+2h_{GR}[j].
}

**Status:** `PROVED_HERE`.

Outside a compact spherical source, `h_GR[j]` is the weak Schwarzschild field of mass `M`. By linearity, `2h_GR[j]` is the weak Schwarzschild field of

\[
\boxed{M_{eff}=2M.}
\]

**Status:** `PROVED_HERE` to first source order.

Thus:

- parent background response of the neutral pair: zero at linear order;
- graviton principal/Jacobi background seen by hard perturbations: weak positive-mass Schwarzschild with mass `2M` at first source order.

**Status:** `PROVED_HERE` in the frozen hard candidate.

This sum/difference separation is a new Born-Janus completion result derived here, not `SOURCE_JANUS`.

---

## 4. Exterior odd-parity tensor equation

For odd-parity perturbations of a Schwarzschild geometry of mass `M_eff`, the Regge-Wheeler master field `Z_l` obeys

\[
\boxed{
\frac{d^2Z_l}{dr_*^2}
+\left[\omega^2-V_{RW}(r)\right]Z_l=0,
}
\]

with

\[
\boxed{
V_{RW}(r)
=\left(1-\frac{2M_{eff}}r\right)
\left[
\frac{l(l+1)}{r^2}
-\frac{6M_{eff}}{r^3}
\right].
}
\]

**Status:** `KNOWN_THEOREM` (Regge-Wheeler 1957).

For `l>=2` and `r>2M_eff`, the first factor is positive. The second factor satisfies

\[
l(l+1)r-6M_{eff}
\ge 6(r-M_{eff})>0.
\]

Therefore

\[
\boxed{V_{RW}(r)>0}
\]

throughout an exterior source region with `r>=R>2M_eff`.

**Status:** `PROVED_HERE`.

In the perturbative Born-Janus neutral benchmark, this implies exterior axial positivity for any weak compact source with

\[
\boxed{R>4M}
\]

because `M_eff=2M`.

**Status:** `PROVED_HERE` within the first-order effective-background identification.

The condition is much weaker than the actual intended perturbative regime `M/R<<1`.

---

## 5. Weak uniform-density interior axial potential

For a static spherically symmetric perfect-fluid star, Chandrasekhar-Ferrari axial perturbations obey a one-dimensional wave equation with interior potential

\[
\boxed{
V_l(r)
=\frac{e^{2\nu}}{r^3}
\left[
 l(l+1)r
 +4\pi r^3(\rho-p)
 -6m(r)
\right].
}
\]

**Status:** `KNOWN_THEOREM` (Chandrasekhar-Ferrari 1991).

Use this only as the ordinary-GR reference operator whose first weak-field expansion realizes the effective background `eta+2h_GR[j]`.

**Status:** `PROVED_HERE` as a benchmark identification.

For a uniform-density reference star of effective mass `M_eff` and radius `R`,

\[
\rho=\frac{3M_{eff}}{4\pi R^3},
\qquad
m(r)=M_{eff}\frac{r^3}{R^3}.
\]

Therefore the sign-controlling bracket is

\[
\boxed{
\frac{l(l+1)}{r^2}
-\frac{3M_{eff}}{R^3}
-4\pi p(r).
}
\]

**Status:** `PROVED_HERE`.

In the weak-field regime,

\[
p/\rho=O(M_{eff}/R),
\]

so the pressure term is one compactness order smaller than `rho`.

**Status:** `KNOWN_THEOREM` from weak-field hydrostatic balance / TOV expansion.

For `l>=2`, the centrifugal term is minimized at `r=R`, giving at leading compactness order

\[
V_l>0
\quad\text{whenever}\quad
l(l+1)-3\frac{M_{eff}}R+O((M_{eff}/R)^2)>0.
\]

For `l=2`,

\[
\boxed{
6-3\frac{M_{eff}}R+O((M_{eff}/R)^2)>0
}
\]

throughout a sufficiently weak field.

**Status:** `PROVED_HERE` perturbatively.

With `M_eff=2M`, a neutral source with `M/R<<1` therefore has a positive interior axial potential at the controlled first order.

**Status:** `PROVED_HERE` under the weak spherical frozen-source assumptions.

---

## 6. Positive-potential energy argument

A putative exponentially growing axial mode has

\[
\omega^2=-\gamma^2<0.
\]

For a regular-center solution matched to a decaying exterior solution, multiply the master equation by `conj(Z)` and integrate over the radial tortoise domain. Boundary terms vanish for the instability eigenfunction, giving

\[
\boxed{
\int
\left(
|Z'|^2+V|Z|^2
\right)dr_*
=\omega^2\int |Z|^2dr_*.
}
\]

**Status:** `KNOWN_THEOREM` / standard Sturm-Liouville energy identity.

If `V>=0`, the left-hand side is nonnegative while the right-hand side would be negative for `omega^2<0`, a contradiction.

Therefore:

\[
\boxed{
\text{no exponentially growing axial hard mode}
}
\]

for the weak neutral spherical frozen-source benchmark.

**Status:** `PROVED_HERE` under the effective-background and positivity assumptions above.

Likewise, if the potential is strictly positive except at asymptotic infinity, a normalizable zero-boundary static mode is excluded by the same integral identity.

**Status:** `PROVED_HERE`.

---

## 7. Exterior even-parity sector

Outside the compact source, even-parity Schwarzschild perturbations obey the Zerilli equation.

**Status:** `KNOWN_THEOREM` (Zerilli 1970).

With

\[
\lambda=\frac{(l-1)(l+2)}2>0,
\]

the Zerilli potential can be written as

\[
\boxed{
V_Z
=\left(1-\frac{2M_{eff}}r\right)
\frac{
2\lambda^2(\lambda+1)r^3
+6\lambda^2M_{eff}r^2
+18\lambda M_{eff}^2r
+18M_{eff}^3
}{
r^3(\lambda r+3M_{eff})^2
}.
}

**Status:** `KNOWN_THEOREM`.

Every displayed numerator coefficient is positive for `M_eff>0`, `r>2M_eff`, and `l>=2`. Hence

\[
\boxed{V_Z>0}
\]

in the exterior neutral benchmark.

**Status:** `PROVED_HERE`.

Therefore an instability cannot be supported purely in the exterior even-parity gravitational region either.

**Status:** `PROVED_HERE`.

The **interior polar sector remains open**, because real matter perturbations/seagulls and the Moller composite readout couple nontrivially there.

**Status:** `CONJECTURE` / open problem.

---

## 8. First tensor stability conclusion

Within the spherical frozen-source hard benchmark and to the first controlled source order:

\[
\boxed{
\text{no infinitesimal axial hard-graviton instability.}
}
\]

**Status:** `PROVED_HERE`.

Also:

\[
\boxed{
\text{no instability localized entirely in the vacuum exterior polar sector.}
}
\]

**Status:** `PROVED_HERE`.

This is stronger than the previous scalar square-well proxy, whose attractive sign was deliberately generic and could support a threshold. The actual tensor sign inherited from the positive-mass effective GR background is stabilizing in the controlled spherical axial/exterior benchmark.

**Status:** `PROVED_HERE` as a comparison of the two benchmarks.

The scalar proxy is therefore retained only as a generic warning that a nonlocal Hessian can have spectral thresholds; it is **not evidence** that the actual neutral tensor kernel has the dangerous sign.

**Status:** `PROVED_HERE`.

---

## 9. Candidate-specific propagation effect: neutral matter is not wave-invisible

For a neutral pair,

\[
\bar h_1=0,
\]

so the plus physical metric is Minkowski at this linear source order in the hard benchmark.

**Status:** `PROVED_HERE`.

At the same order, high-frequency hard gravitational perturbations have principal propagation governed by the effective metric

\[
\boxed{
g_{GW,eff}
=\eta+2h_{GR}[M]
= g_{Schw}^{lin}(2M).
}

**Status:** `PROVED_HERE` under the previous Hessian/principal-symbol assumptions.

Thus a plus-sector photon propagating in `g_+` and a high-frequency graviton need not see the same first-order geometry in this neutral background.

**Status:** `PROVED_HERE` as a property of the candidate hard expansion.

In the eikonal limit, any weak Schwarzschild deflection/time-delay term for the gravitational wave is the ordinary GR term evaluated at `M_eff=2M`, while the plus-metric optical term cancels at the same source order.

**Status:** `CONJECTURE` as a full observable statement, because a gauge-invariant asymptotic calculation including soft/Coulomb completion and source preparation is still required.

For example, if the usual weak-field Schwarzschild ray deflection `4GM/b` is applicable to the effective principal metric, the candidate would give

\[
\boxed{
\alpha_{GW}\simeq \frac{8GM}{b},
\qquad
\alpha_{light,+}\simeq0
}
\]

for the idealized exactly neutral pair at this order.

**Status:** `CONJECTURE` / phenomenological extrapolation, not yet a project theorem.

This is potentially a very strong discriminator of the Moller completion and must be tested rather than advertised prematurely.

---

## 10. What the benchmark does not prove

The present pass does not prove full classical stability.

Remaining possibilities include:

1. interior even-parity/matter-coupled modes;
2. a time-dependent genuine KG background;
3. higher-order Moller terms `D^2J,D^3J,...`;
4. sufficiently strong compactness;
5. nonspherical backgrounds;
6. Coulomb/BMS/memory zero modes;
7. nonperturbative two-boundary resonances.

**Status:** `CONJECTURE` / open research space.

In particular the positivity theorem above must not be promoted to a statement that the complete Born-Janus model is stable.

---

## 11. Correct next KG benchmark

Because the static free-KG lump is unavailable, the next genuine KG test should use one of the following exact classes:

- a finite-energy **time-dependent KG wave packet** on the hard scattering patch;
- a stationary mode in a specified reflecting cavity, with the cavity treated as part of the boundary problem;
- a self-gravitating/self-interacting scalar solution, after explicitly enlarging the dynamical assumptions;
- an asymptotic KG scattering state and a Floquet/sideband stability calculation for the induced time-dependent graviton Hessian.

**Status:** research program.

The least assumption-heavy continuation is the first/last option: a small exact free KG scattering wave packet, because it remains inside the existing two-matter minimal action and Moller history-space framework.

**Status:** `CONJECTURE` as the preferred next benchmark.

---

## 12. Primary references used for the standard perturbation equations

- T. Regge and J. A. Wheeler, **Stability of a Schwarzschild Singularity**, *Phys. Rev.* **108** (1957) 1063-1069, DOI `10.1103/PhysRev.108.1063`.
- S. Chandrasekhar and V. Ferrari, **On the non-radial oscillations of a star**, *Proc. R. Soc. Lond. A* **432** (1991) 247-279, DOI `10.1098/rspa.1991.0016`.
- S. Chandrasekhar and V. Ferrari, **On the non-radial oscillations of a star III. A reconsideration of the axial modes**, *Proc. R. Soc. Lond. A* **434** (1991) 449-457.
- F. J. Zerilli, **Effective Potential for Even-Parity Regge-Wheeler Gravitational Perturbation Equations**, *Phys. Rev. Lett.* **24** (1970) 737-738, DOI `10.1103/PhysRevLett.24.737`.

The standard axial stellar potential and Schwarzschild Regge-Wheeler/Zerilli equations are `KNOWN_THEOREM`; all identifications with the Born-Janus Moller Hessian are our derived completion results.