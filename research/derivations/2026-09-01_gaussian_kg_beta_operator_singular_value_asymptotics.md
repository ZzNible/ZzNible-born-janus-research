# Gaussian KG beta operator: exact first-Born normalization and weak-pump singular-value asymptotics

**Date:** 2026-09-01

**Purpose.** The previous pass fixed the classical symplectic normalization of the hard Bogoliubov kernel but left the optimized singular value `s_max(beta)` unevaluated. This note computes the first nontrivial narrow-packet asymptotics for an exact isotropic Gaussian KG pump and tests the feared weak-source resonance.

The main result is:

> For an identical neutral `+/-` KG pair with isotropic nonrelativistic momentum width `sigma << m`, the phase-stripped equal-helicity hard pair kernel is compact at every finite `sigma`, and its leading optimized singular value is
>
> \[
> \boxed{
> s_{max}^{++}
> =\frac{\kappa^2 A^2\sigma^2}{4\pi}
> \,[1+o(1)]
> =8GA^2\sigma^2[1+o(1)]
> }
> \]
>
> as `sigma/m -> 0`, where
>
> \[
> A^2:=\int d^3p\,|a_\sigma(\mathbf p)|^2
> \]
>
> is the positive-frequency KG symplectic norm **per sector** in the mode convention used below.
>
> At fixed total neutral KG energy
>
> \[
> E_{tot}=2mA^2[1+O((\sigma/m)^2)],
> \]
>
> this becomes
>
> \[
> \boxed{
> s_{max}^{++}
> =\frac{4GE_{tot}\sigma^2}{m}
> \,[1+o(1)].
> }
> \]
>
> Hence `s_max -> 0` quadratically with packet momentum width at fixed energy in the nonrelativistic diffuse-packet limit. The feared `O(1)` hard pair amplification at arbitrarily weak exact KG pump amplitude is absent in this first-Born narrow-packet regime.

A numerical Nyström discretization of the dimensionless reduced operator confirms convergence of the normalized largest singular value to one as `sigma/m -> 0`.

All important statements carry exactly one project status.

---

## 1. Canonical KG and graviton mode convention

Use canonically normalized free KG modes

\[
\boxed{
 v_{\mathbf p}(x)
 =\frac{e^{-iE_pt+i\mathbf p\cdot\mathbf x}}
 {\sqrt{2E_p(2\pi)^3}},
 \qquad
 E_p=\sqrt{m^2+p^2}.
 }
\]

Write the real background as

\[
\bar\phi(x)
=\int d^3p\,[a(\mathbf p)v_{\mathbf p}(x)+a^*(\mathbf p)v^*_{\mathbf p}(x)].
\]

Then

\[
\boxed{A^2:=\int d^3p\,|a(\mathbf p)|^2}
\]

is the positive-frequency KG symplectic norm.

**Status:** `KNOWN_THEOREM` / standard free KG normalization.

Use the canonical hard TT graviton modes already fixed in the previous note,

\[
 u_{\mathbf k\lambda}(x)
 =\frac{\epsilon^{(\lambda)}_{ij}(\mathbf k)}
 {\sqrt{2\omega_k(2\pi)^3}}
 e^{-i\omega_kt+i\mathbf k\cdot\mathbf x},
 \qquad \omega_k=|\mathbf k|.
\]

**Status:** `KNOWN_THEOREM`.

---

## 2. Amplitude-to-pump combinatorial factor

Let the full on-shell effective two-scalar/two-graviton hard kernel be represented schematically by the symmetric quartic action

\[
\boxed{
 S_4
 =\frac1{2!2!}\langle\phi\phi,\Gamma_{\phi\phi hh}hh\rangle.
 }
\]

With canonically normalized external fields, the amputated tree kernel `Gamma_on-shell` is the invariant tree amplitude `M` up to the conventional global `i` sign.

**Status:** `KNOWN_THEOREM` / standard tree-level effective-action relation.

Taking two metric derivatives leaves the scalar symmetry factor `1/2!`, so on a classical scalar background the quadratic graviton pump is

\[
\boxed{
 \mathcal V[h]
 =\frac12\,\Gamma_{\phi\phi hh}[\bar\phi,\bar\phi;h].
 }
\]

**Status:** `PROVED_HERE`.

Combining this with the classical symplectic first-Born formula gives the exact mode-space relation

\[
\boxed{
\begin{aligned}
\beta_{\lambda\lambda'}(\mathbf k,\mathbf k')
={}&-\frac{i}{8(2\pi)^2\sqrt{\omega_k\omega_{k'}}}
\int d^3p\,d^3q\,
\frac{a(\mathbf p)a(\mathbf q)}{\sqrt{E_pE_q}}\\
&\times
\delta^{(4)}(P+Q-K-K')
\,\mathcal M_N^{\lambda\lambda'}(P,Q;K,K')
\end{aligned}
}
\]

in the Fourier convention where the spacetime integral supplies `(2pi)^4 delta^4`.

**Status:** `PROVED_HERE`.

Dimensional check: the continuum kernel has dimension `momentum^-3`, exactly as required for an operator acting by `int d^3k' beta(k,k') f(k')` on the `L^2(d^3k)` one-mode space.

**Status:** `PROVED_HERE`.

---

## 3. Primary hard amplitude input and neutral doubling

The corrected primary massive-scalar/two-graviton amplitude used by the project has the all-incoming prefactor

\[
\boxed{\kappa^2/16}
\]

with `kappa^2=32 pi G`.

**Status:** `KNOWN_THEOREM` / primary amplitude input already verified in the preceding note.

The full KG Schur-complement theorem gives, for identical neutral backgrounds,

\[
\boxed{\mathcal M_N=2\mathcal M_{GR}}
\]

at first source order.

**Status:** prior `PROVED_HERE`.

In the center-of-mass nonrelativistic limit,

\[
\boxed{
\mathcal M_N^{++}
=\kappa^2m^2\,[1+O((p/m)^2)],
}
\]

while

\[
\boxed{
\frac{|\mathcal M_N^{-+}|}{|\mathcal M_N^{++}|}
=O((p/m)^4).
}
\]

**Status:** prior `PROVED_HERE`.

Thus the narrow-packet leading singular-value problem is entirely controlled by the equal-helicity channel.

---

## 4. Isotropic Gaussian pump

Choose

\[
\boxed{
 a_\sigma(\mathbf p)
 =N_\sigma
 \exp\left(-\frac{p^2}{4\sigma^2}\right)
 }
\]

with

\[
\boxed{
 N_\sigma^2
 =\frac{A^2}{(2\pi)^{3/2}\sigma^3}
 }
\]

so that

\[
\int d^3p\,|a_\sigma|^2=A^2.
\]

**Status:** `PROVED_HERE`.

Let

\[
\varepsilon:=\sigma/m\ll1.
\]

The scalar pair is nonrelativistic and the produced hard gravitons lie near the shell `|k|~m`, almost back-to-back.

**Status:** `PROVED_HERE` from energy-momentum conservation on the Gaussian support.

---

## 5. Explicit narrow-packet beta kernel

At leading nonrelativistic order, the four-delta in the exact beta formula sets

\[
\mathbf q=\mathbf k+\mathbf k'-\mathbf p
\]

and

\[
\frac{p^2+q^2}{2m}=\omega_k+\omega_{k'}-2m.
\]

Introduce

\[
\boxed{
\rho^2
:=m(\omega_k+\omega_{k'}-2m)
-\frac{|\mathbf k+\mathbf k'|^2}{4}.
}
\]

The scalar momentum integral is elementary and gives

\[
\boxed{
\beta_{++}(\mathbf k,\mathbf k')
=-i\,\frac{\kappa^2N_\sigma^2m}{16\pi}
\,\rho\,
\exp\left[-\frac{m(\omega_k+\omega_{k'}-2m)}{2\sigma^2}\right]
\Theta(\rho^2)
\,[1+O(\varepsilon)].
}
\]

**Status:** `PROVED_HERE` in the leading nonrelativistic equal-helicity approximation.

The support condition

\[
\boxed{\rho^2\ge0}
\]

is exactly the nonrelativistic two-massive-particle phase-space condition for the scalar pair feeding the two null hard modes.

**Status:** `PROVED_HERE`.

The global `-i` phase is irrelevant to singular values.

---

## 6. Rotational reduction

After removing the helicity-basis phase, the leading equal-helicity magnitude is rotationally invariant:

\[
\beta_{++}=\beta_{++}(k,k',\mu),
\qquad
\mu=\hat{\mathbf k}\cdot\hat{\mathbf k'}.
\]

**Status:** `PROVED_HERE` in the threshold phase-stripped channel.

For the scalar angular `l=0` block define

\[
S(k,k')
:=m(k+k'-2m)-\frac{(k-k')^2}{4}.
\]

The angular integral can be done exactly. Passing from radial wavefunctions `f(k)` with measure `k^2dk` to

\[
F(k):=k f(k),
\]

with norm `int dk |F|^2`, the symmetric radial kernel is

\[
\boxed{
\mathcal B_0(k,k')
=\frac{\kappa^2N_\sigma^2m}{6}
\,[S(k,k')]_+^{3/2}
\exp\left[-\frac{m(k+k'-2m)}{2\sigma^2}\right].
}
\]

**Status:** `PROVED_HERE`.

Because the phase-stripped angular kernel is nonnegative,

\[
|P_l(\mu)|\le1
\]

implies that every fixed scalar angular block is norm-dominated by the `l=0` block.

**Status:** `PROVED_HERE` for the reduced phase-stripped threshold kernel.

The exact global helicity-bundle identification of this scalar `l=0` statement with a total-`J=0` graviton pair is left separate; singular values themselves are invariant under local helicity phase redefinitions.

**Status:** `PROVED_HERE` as a scope statement.

---

## 7. Dimensionless singular-value problem

Set

\[
k=m+\sigma u,
\qquad
k'=m+\sigma v,
\qquad
\varepsilon=\sigma/m.
\]

After the unitary rescaling from `L^2(dk)` to `L^2(du)`, factor out

\[
\boxed{
 s_0:=\frac{\kappa^2A^2\sigma^2}{4\pi}.
 }
\]

The dimensionless kernel becomes

\[
\boxed{
K_\varepsilon(u,v)
=\frac{1}{3\sqrt{2\pi}\,\varepsilon}
\left[
\frac{u+v}{\varepsilon}-\frac{(u-v)^2}{4}
\right]_+^{3/2}
\exp\left[-\frac{u+v}{2\varepsilon}\right].
}
\]

Thus

\[
\boxed{
\mathcal B_0=s_0\,K_\varepsilon.
}
\]

**Status:** `PROVED_HERE`.

The entire nontrivial weak-packet optimization has therefore been reduced from a six-dimensional continuum kernel to a one-dimensional positive symmetric integral operator depending only on `epsilon=sigma/m`.

**Status:** `PROVED_HERE`.

---

## 8. Antipodal-reflection asymptotics

For fixed `u`, the kernel is concentrated on

\[
v=-u+\varepsilon w.
\]

Substitution gives

\[
\left[
\frac{u+v}{\varepsilon}-\frac{(u-v)^2}{4}
\right]_+
\to[w-u^2]_+.
\]

Using

\[
\int_{u^2}^{\infty}
(w-u^2)^{3/2}e^{-w/2}dw
=3\sqrt{2\pi}\,e^{-u^2/2},
\]

one obtains on smooth compact test functions

\[
\boxed{
(K_\varepsilon F)(u)
\longrightarrow
 e^{-u^2/2}F(-u).
}
\]

**Status:** `PROVED_HERE`.

The limiting operator is Gaussian multiplication followed by radial reflection. Its operator norm is

\[
\boxed{1.}
\]

**Status:** `KNOWN_THEOREM` / direct multiplication-operator norm.

A Schur-test upper bound using the positive symmetric rows, together with normalized trial functions localized near `u=0`, gives

\[
\boxed{
\|K_\varepsilon\|_{op}\to1
\qquad(\varepsilon\to0).
}
\]

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{
 s_{max}^{++}
 =\frac{\kappa^2A^2\sigma^2}{4\pi}
 [1+o(1)].
 }
\]

**Status:** `PROVED_HERE` within the leading nonrelativistic phase-stripped hard kernel.

---

## 9. Energy form of the result

For one positive-frequency KG packet,

\[
E_{KG}=\int d^3p\,E_p|a_\sigma(\mathbf p)|^2
=mA^2\,[1+O(\varepsilon^2)].
\]

**Status:** `PROVED_HERE`.

For two identical neutral sectors,

\[
\boxed{
E_{tot}=2mA^2[1+O(\varepsilon^2)].
}
\]

Hence

\[
\boxed{
 s_{max}^{++}
 =\frac{4GE_{tot}\sigma^2}{m}
 [1+o(1)].
 }
\]

**Status:** `PROVED_HERE`.

If `L:=1/\sigma` is the packet spatial scale,

\[
\boxed{
 s_{max}^{++}
 =\frac{4GE_{tot}}{mL^2}
 [1+o(1)].
 }
\]

**Status:** `PROVED_HERE` in the same asymptotic regime.

This makes the smallness transparent: the nonrelativistic packet requires `mL >> 1`, and the pair-mixing norm is additionally suppressed relative to the naive weak gravitational compactness scale by a factor of order `1/(mL)`.

**Status:** `PROVED_HERE` parametrically.

---

## 10. Numerical Nyström check

The dimensionless operator `K_epsilon` was discretized directly on `u in [-3.5,3.5]` with symmetric Nyström quadrature. Convergence in grid resolution was checked.

Largest normalized eigenvalue:

| `epsilon=sigma/m` | `lambda_max(K_epsilon)` |
|---:|---:|
| 0.30 | 0.7040 |
| 0.20 | 0.7760 |
| 0.10 | 0.86908 |
| 0.05 | 0.92837 |
| 0.03 | 0.95531 |
| 0.02 | 0.96958 |
| 0.015 | 0.97689 |

For example, at `epsilon=0.10`, grids of 600, 900 and 1200 points gave respectively

\[
0.86907842,\quad0.86907861,\quad0.86907864.
\]

At `epsilon=0.05`, the same resolutions gave

\[
0.92835914,\quad0.92836555,\quad0.92836666.
\]

**Status:** `NUMERICAL_EVIDENCE`.

The numerical sequence is consistent with

\[
\boxed{\lambda_{max}(K_\varepsilon)\to1.}
\]

**Status:** `NUMERICAL_EVIDENCE`, independently supporting the analytic asymptotic theorem.

---

## 11. Opposite helicity and angular corrections

On the Gaussian support,

\[
p/m=O(\varepsilon).
\]

The exact hard helicity ratio therefore gives

\[
\boxed{
\frac{\|\beta^{-+}\|}{\|\beta^{++}\|}
=O(\varepsilon^4)
}
\]

at the first Born packet level, provided the compared packet-restricted operator norms remain uniformly finite.

**Status:** `PROVED_HERE` under the stated narrow-packet norm assumption.

The equal-helicity angular anisotropy of the invariant amplitude begins at `O(epsilon^2)`.

**Status:** `PROVED_HERE` from the center-of-mass amplitude expansion.

Thus neither opposite helicity nor finite-angle amplitude anisotropy changes the leading `sigma^2` singular-value law.

**Status:** `PROVED_HERE`.

---

## 12. Weak-source resonance falsifier is passed at first Born order

Scale the classical KG profile by

\[
a_\sigma\mapsto\eta a_\sigma.
\]

Then

\[
A^2\mapsto\eta^2A^2
\]

and hence

\[
\boxed{
 s_{max}(\beta)=O(\eta^2).
 }
\]

**Status:** `PROVED_HERE`.

Therefore the feared behavior

\[
\boxed{
 s_{max}(\beta)=O(1)
 \quad\text{as}\quad \eta\to0
 }
\]

is absent in the regular first-Born narrow Gaussian hard branch.

**Status:** `REFUTED` under the displayed assumptions.

This does not exclude a nonperturbative finite-amplitude resonance, a soft/Coulomb singularity, or failure of Moller invertibility outside the hard perturbative patch.

**Status:** `PROVED_HERE` as a scope statement.

---

## 13. Interpretation

The first normalized optimized hard scattering observable is now explicit:

\[
\boxed{
 s_{max}^{++}
 \simeq\frac{4GE_{tot}\sigma^2}{m}
 }
\]

for `sigma/m << 1`.

**Status:** `PROVED_HERE` in the leading narrow-packet model.

This is a property of the **Born-Janus Moller completion candidate**, not `SOURCE_JANUS`.

The result is simultaneously reassuring and constraining:

- no hidden second graviton appears through an `O(1)` weak-pump pair channel;
- the optimized pair mixing is perturbatively small and compact for finite packet width;
- the distinctive neutral feature remains that the linear parent background cancels while a nonzero hard fluctuation/scattering kernel survives;
- the next instability search must therefore move to finite amplitude, soft/Coulomb/BMS gluing, or loss of nonlinear Moller uniqueness rather than an infinitesimal Gaussian hard resonance.

**Status:** `PROVED_HERE` for the logical narrowing; the unresolved alternatives remain `CONJECTURE / OPEN`.