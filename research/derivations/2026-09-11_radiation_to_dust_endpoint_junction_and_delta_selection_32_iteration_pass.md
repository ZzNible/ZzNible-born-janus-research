# Radiation-to-dust endpoint junction and conditional selection of the radiation modulus

**Date:** 2026-09-11

## Executive result

This pass tests whether the explicit one-parent radiation endpoint family

\[
a_R^2=\tau^2+K,\qquad b_R^2=(\tau+\delta)^2-K,\qquad K>0,
\]

can be joined to the published Janus dust/matter-dominated branch without introducing a new independent gravitational Cauchy datum.

The 2021/2022 Janus corpus gives the dust source law

\[
V=W=1
\]

and, for negative total energy, an accelerating positive-sector Bonnor branch.  From the explicit Bonnor parameterization quoted by Petit--d'Agostini one obtains the first integral

\[
\boxed{\dot a_D^2=c^2\left(1-\frac{L}{a_D}\right)},\qquad L>0,
\]

while the opposite-sign companion acceleration gives

\[
\boxed{\dot b_D^2=c^2\left(1+\frac{L}{b_D}\right)}.
\]

Here `L` is the positive dust energy length scale.  These equations are written in a sign convention chosen so that the published Bonnor positive branch has `ddot a>0`.  They are the dust analogues of the already audited radiation equations

\[
\dot a_R^2=c^2\left(1-\frac{K}{a_R^2}\right),\qquad
\dot b_R^2=c^2\left(1+\frac{K}{b_R^2}\right).
\]

Now impose a sharp transition at a common chronological marker `tau_*` with no distributional surface layer in either FLRW metric, i.e. require continuity of both scale factors and their first proper-time derivatives:

\[
a_R=a_D=:a_*,\quad \dot a_R=\dot a_D,
\]

\[
b_R=b_D=:b_*,\quad \dot b_R=\dot b_D.
\]

Velocity matching gives independently

\[
\boxed{L=\frac{K}{a_*}},
\qquad
\boxed{L=\frac{K}{b_*}}.
\]

For nonzero `K,L`, therefore

\[
\boxed{a_*=b_*}. 
\]

This is the central result of the pass.

It has three consequences.

First, the source coefficient itself matches continuously:

\[
V_R=\frac{b_*}{a_*}=1=V_D.
\]

Thus the same condition that is forced by `C^1` geometric matching also removes the discontinuity between the radiation and dust source factors.

Second, the radiation modulus is no longer arbitrary once the physical transition scale is specified.  Since

\[
a_*^2=\tau_*^2+K
\]

and `a_*=b_*`, the radiation common-point equation gives

\[
2\delta\tau_*+\delta^2=2K.
\]

On the expanding positive-time branch,

\[
\boxed{\delta_*=\sqrt{a_*^2+K}-\sqrt{a_*^2-K}}.
\]

Using `a_*=K/L`, this can equivalently be written

\[
\boxed{\delta_*=\sqrt{(K/L)^2+K}-\sqrt{(K/L)^2-K}},
\]

whenever the square roots are real.

Third, this is only a **conditional selector**.  The Janus papers distinguish radiative and matter-dominated regimes, but they do not derive in the passages audited here a microscopic junction law that fixes the transition scale `a_*` or a relation between the radiation constant `K` and the dust constant `L`.  Therefore the current result is:

\[
\boxed{
\texttt{PROVED_HERE: }C^1\texttt{ no-shell matching fixes }a_*=b_*\texttt{ and then fixes }\delta\texttt{ from the transition scale.}
}
\]

but

\[
\boxed{
\texttt{CONJECTURE: the physical Janus radiation-to-matter transition supplies that scale without a new gravitational datum.}
}
\]

If no matter/thermodynamic law fixes the transition surface, `delta` is merely traded for `a_*`; predictivity is not yet gained.

A useful falsifier now appears.  If the published/desired Janus cosmology requires a sharp no-shell radiation-to-dust transition while maintaining `a_* != b_*`, then the present one-parent endpoint matching is impossible under the audited first integrals.

---

## Iteration 1 — Source audit: dust and radiation are genuinely different regimes

The 2021 manuscript gives

\[
V=W=1
\]

for dust, while in the radiation dominated era

\[
V=\frac ba,\qquad W=\frac ab.
\]

**Status:** `SOURCE_JANUS`.

The same manuscript explicitly states that the generalized variable-constant gauge process cannot describe the matter-dominated era and that a transition to a regime of absolute constants must occur.

**Status:** `SOURCE_JANUS`.

---

## Iteration 2 — Dust positive-sector equation from the published Bonnor branch

The 2022 paper writes, for dust and negative global energy,

\[
a^2\ddot a+\frac{8\pi G}{3}E=0,
\qquad E<0,
\]

so

\[
\ddot a=\frac{\mu}{a^2},\qquad \mu>0.
\]

Integrating once gives

\[
\dot a^2=C-\frac{2\mu}{a}.
\]

The quoted Bonnor parameterization has asymptotic speed `c`, fixing `C=c^2`.  Define

\[
L:=\frac{2\mu}{c^2}>0.
\]

Then

\[
\boxed{\dot a_D^2=c^2(1-L/a_D).}
\]

**Status:** `PROVED_HERE` from the displayed `SOURCE_JANUS` dust equation and its quoted Bonnor branch.

---

## Iteration 3 — Direct check from the Bonnor parameterization

Write

\[
a_D=A\cosh^2u,
\]

\[
t-t_a=\frac A c(\sinh u\cosh u+u).
\]

Then

\[
\frac{da}{du}=2A\sinh u\cosh u,
\qquad
\frac{dt}{du}=\frac{2A}{c}\cosh^2u,
\]

hence

\[
\dot a=c\tanh u.
\]

Since `A/a=sech^2 u`,

\[
\boxed{\dot a^2=c^2(1-A/a).}
\]

Thus `L=A` in this normalization.

**Status:** `PROVED_HERE`.

---

## Iteration 4 — Positive dust acceleration sign

Differentiating

\[
\dot a^2=c^2(1-L/a)
\]

gives on a non-turning branch

\[
\boxed{\ddot a=\frac{c^2L}{2a^2}>0.}
\]

**Status:** `PROVED_HERE`.

This matches the intended accelerating Bonnor sector.

---

## Iteration 5 — Negative-sector dust companion

The coupled Janus dust equations have the opposite acceleration sign on the negative metric.  Using the same positive scale `L`, take

\[
\ddot b=-\frac{c^2L}{2b^2}.
\]

Integration with the same hyperbolic asymptotic speed gives

\[
\boxed{\dot b_D^2=c^2(1+L/b_D).}
\]

**Status:** `PROVED_HERE` once the opposite-sign `SOURCE_JANUS` dust acceleration equation and common asymptotic normalization are adopted.

---

## Iteration 6 — Exact parametric dust companion

Set

\[
b_D=A\sinh^2v.
\]

Then the first integral is solved by

\[
\boxed{t-t_b=\frac A c(\sinh v\cosh v-v).}
\]

Indeed

\[
\dot b=c\coth v
\]

and

\[
\coth^2v=1+\frac{A}{b}.
\]

**Status:** `PROVED_HERE`.

Thus the dust pair also contains a relative time-origin parameter `t_b-t_a` before matching.

---

## Iteration 7 — Radiation branch recalled

The audited radiation first integrals are

\[
\boxed{\dot a_R^2=c^2(1-K/a_R^2)},
\]

\[
\boxed{\dot b_R^2=c^2(1+K/b_R^2)},
\qquad K>0.
\]

**Status:** `SOURCE_JANUS` after the positive scale abbreviation.

---

## Iteration 8 — Radiation quadrature recalled

On expanding branches,

\[
a_R^2=\tau^2+K,
\]

\[
b_R^2=(\tau+\delta)^2-K.
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 9 — Minimal no-shell junction condition

For a piecewise FLRW history with no impulsive metric layer, impose at the transition hypersurface

\[
a_R=a_D=a_*,\qquad \dot a_R=\dot a_D,
\]

and similarly for `b`.

**Status:** `CONJECTURE` as the physical junction assumption; continuity of first fundamental form plus extrinsic curvature is the standard no-thin-shell geometric criterion.

---

## Iteration 10 — Plus-sector velocity matching

Squaring the matched positive velocities gives

\[
1-\frac K{a_*^2}
=1-\frac L{a_*}.
\]

Therefore

\[
\boxed{L=K/a_*}.
\]

**Status:** `PROVED_HERE` under Iteration 9.

---

## Iteration 11 — Minus-sector velocity matching

Likewise

\[
1+\frac K{b_*^2}
=1+\frac L{b_*},
\]

so

\[
\boxed{L=K/b_*}.
\]

**Status:** `PROVED_HERE` under Iteration 9.

---

## Iteration 12 — The transition must be a common-scale point

For `K,L != 0`, Iterations 10–11 imply

\[
\boxed{a_*=b_*}. 
\]

**Status:** `PROVED_HERE` under the sharp `C^1` no-shell junction assumptions.

This is stronger than expected: the matching surface itself selects a common point of the two readouts.

---

## Iteration 13 — Source-factor continuity emerges automatically

Radiation uses

\[
V_R=b/a,
\]

while dust uses

\[
V_D=1.
\]

At the forced common point,

\[
\boxed{V_R(\tau_*)=1=V_D.}
\]

**Status:** `PROVED_HERE` combining the `SOURCE_JANUS` endpoint factors with Iteration 12.

---

## Iteration 14 — Conversely, continuity of the displayed source factor

If one independently demands continuity of `V` across a sharp switch from radiation to dust,

\[
\lim_-V=\lim_+V,
\]

then

\[
\frac{b_*}{a_*}=1.
\]

Thus

\[
\boxed{a_*=b_*}
\]

again.

**Status:** `PROVED_HERE` conditional on continuity of the displayed source coefficient.

The agreement of geometric and source matching is nontrivial and favorable to the projective route.

---

## Iteration 15 — Radiation common-point equation

At a radiation common point,

\[
a_*^2=\tau_*^2+K,
\]

\[
a_*^2=(\tau_*+\delta)^2-K.
\]

Subtracting gives

\[
\boxed{2\delta\tau_*+\delta^2=2K.}
\]

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 16 — Solve the common-point equation for the modulus

The quadratic equation gives

\[
\delta=-\tau_*\pm\sqrt{\tau_*^2+2K}.
\]

On the positive expanding branch with the positive relative shift choose

\[
\boxed{\delta_*=-\tau_*+\sqrt{\tau_*^2+2K}.}
\]

**Status:** `PROVED_HERE`; branch sign is a physical/orientation choice.

---

## Iteration 17 — Express `delta` by the transition scale

Since

\[
\tau_*=\sqrt{a_*^2-K},
\]

one has

\[
\tau_*^2+2K=a_*^2+K.
\]

Therefore

\[
\boxed{\delta_*=\sqrt{a_*^2+K}-\sqrt{a_*^2-K}.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 18 — Express the transition scale through the dust/radiation constants

Iteration 10 gives

\[
\boxed{a_*=K/L}. 
\]

Therefore

\[
\boxed{
\delta_*=\sqrt{(K/L)^2+K}-\sqrt{(K/L)^2-K}
}
\]

when the domain is real.

**Status:** `PROVED_HERE`.

---

## Iteration 19 — Reality condition

The radiation branch requires

\[
a_*^2\ge K.
\]

Using `a_*=K/L`,

\[
\frac{K^2}{L^2}\ge K.
\]

For `K,L>0`,

\[
\boxed{L^2\le K}. 
\]

The dimensional form depends on the conventions used for `K,L`; the invariant statement is `a_*^2>=K`.

**Status:** `PROVED_HERE`.

---

## Iteration 20 — Is `delta` really eliminated?

Not yet unconditionally.

If `a_*` is a free transition location, then

\[
\delta\leftrightarrow a_*
\]

is merely a change of parameterization.

**Status:** `PROVED_HERE` logical point.

Predictivity improves only if non-gravitational transition physics fixes `a_*` or relates `K` and `L`.

---

## Iteration 21 — Correct zero-DOF criterion

A transition temperature, equation-of-state threshold, conserved matter charge, or microphysical equality condition can fix `a_*` without creating a new gravitational canonical pair.

**Status:** `CONJECTURE` for Janus until such a law is supplied explicitly.

By contrast, treating `a_*` as an arbitrary new gravitational matching datum simply reintroduces the modulus under another name.

**Status:** `PROVED_HERE`.

---

## Iteration 22 — Junction of accelerations is not required by `C^1` matching

At the transition, radiation and dust accelerations generally differ:

\[
\ddot a_R=\frac{c^2K}{a_*^3},
\qquad
\ddot a_D=\frac{c^2L}{2a_*^2}.
\]

Using `L=K/a_*`,

\[
\ddot a_D=\frac12\ddot a_R.
\]

Likewise the minus-sector acceleration jumps by the same factor.

**Status:** `PROVED_HERE`.

This is compatible with a sudden change of equation of state without a delta-function thin shell: the metric can be `C^1` while the second derivative is discontinuous.

---

## Iteration 23 — Stronger `C^2` matching would fail nontrivially

If one incorrectly demanded acceleration continuity as well, then

\[
\frac{K}{a_*^3}=\frac{L}{2a_*^2}
\]

would give

\[
L=2K/a_*,
\]

in conflict with velocity matching `L=K/a_*` for `K!=0`.

Thus

\[
\boxed{\texttt{REFUTED: nontrivial sharp radiation/dust transition can be }C^2\texttt{ under these exact piecewise first integrals}.}
\]

**Status:** `REFUTED`.

This is not a physical problem by itself; equation-of-state transitions need not be `C^2`.

---

## Iteration 24 — Endpoint-map derivative at the junction

Along a one-parent relational endpoint `b=B(a)`,

\[
B'(a_*)=\frac{\dot b_*}{\dot a_*}.
\]

At `a_*=b_*`, radiation gives

\[
(B'_R)^2=\frac{1+K/a_*^2}{1-K/a_*^2},
\]

while dust gives

\[
(B'_D)^2=\frac{1+L/a_*}{1-L/a_*}.
\]

Using `L=K/a_*`, these are equal.

Hence

\[
\boxed{(B'_R)^2=(B'_D)^2}
\]

at the `C^1` junction.

**Status:** `PROVED_HERE`.

With consistent expanding branch signs, the first derivative itself matches.

---

## Iteration 25 — Therefore the physical endpoint can be `C^1`

The same conditions that match the two metrics in time also match the relational endpoint map and its first derivative:

\[
B_R(a_*)=B_D(a_*)=a_*,
\]

\[
B'_R(a_*)=B'_D(a_*).
\]

**Status:** `PROVED_HERE` on consistent monotone branches.

This is stronger than mere separate FLRW matching and is directly relevant to a one-parent readout interpretation.

---

## Iteration 26 — But the old involution no-go is not resurrected

A single common point does not imply

\[
B(B(a))=a
\]

for a one-variable endpoint map.

The radiation derivative at the common point has magnitude different from one for `K>0`, exactly as shown by the prior no-go.

**Status:** `PROVED_HERE` scope consistency.

Thus the correct deck must remain phase-space/fibered, not a scalar configuration involution.

---

## Iteration 27 — Connection to the projective normal source path

At the junction `a_*=b_*`, the inverse-coframe separation

\[
\mathcal K=e_+^{-1}-e_-^{-1}
\]

vanishes in the isotropic scale channel.

Therefore the projective normal interpolation reduces smoothly to the identity at the transition, precisely where the Janus source coefficient changes from `b/a` to `1`.

**Status:** `PROVED_HERE` in the isotropic benchmark.

This supplies a geometrically simple candidate picture: the radiation branch approaches the zero-separation fiber at transition, then the dust branch leaves it according to a different endpoint flow.

---

## Iteration 28 — Potential Born/JSG interpretation

The transition common point may be a natural place where the deck acts as a fiber reflection with coincident spatial scale but nontrivial momentum/extrinsic-curvature action, consistent with the already established JSG rule that momenta/translations can be odd while angular data are even.

**Status:** `CONJECTURE`.

No claim is made that JSG currently derives the junction.

---

## Iteration 29 — Decisive falsifier

Within the sharp, common-time, no-shell, same-`K/L` two-sheet branch considered here:

\[
\boxed{a_*\ne b_*}
\]

is incompatible with simultaneous `C^1` matching of both Janus first integrals.

**Status:** `PROVED_HERE` no-go within this junction class.

Thus a published or physically required transition with `a_*\ne b_*` would force at least one assumption to change: smoothness, common marker, shared regime constants, or the one-parent endpoint law.

---

## Iteration 30 — What would genuinely fix the modulus

The clean route is now to derive a matter-sector transition condition such as

\[
\Phi_{trans}(a_*,\rho_r,\rho_m,\ldots)=0
\]

from own-sheet matter rather than inserting `a_*` as gravitational data.

Then the chain

\[
\Phi_{trans}=0
\Longrightarrow a_*
\Longrightarrow L=K/a_*
\Longrightarrow\delta_*
\]

would select the radiation modulus without adding a gravitational pair.

**Status:** `CONJECTURE` program.

---

## Iteration 31 — Lean targets

The following statements are especially suitable for kernel checking:

1. velocity matching implies `L=K/a` and `L=K/b`;
2. with nonzero `K`, this implies `a=b`;
3. common-point radiation equation implies the quadratic modulus relation;
4. the closed form
   \[
   \delta=\sqrt{a^2+K}-\sqrt{a^2-K}
   \]
   satisfies that quadratic whenever the square-root identities hold;
5. radiation and dust endpoint derivative squares agree when `L=K/a` and `a=b`;
6. `C^2` matching plus `C^1` matching forces the trivial `K=0` case.

These are algebraic kernels and do not formalize the physical junction assumptions themselves.

---

## Iteration 32 — Updated frontier

The radiation modulus problem has narrowed substantially:

\[
\boxed{\delta\text{ is conditionally selected by a no-shell radiation-to-dust junction}.}
\]

The remaining physical question is no longer "can geometry ever fix `delta`?" but:

\[
\boxed{\text{does the Janus matter/thermodynamic transition fix }a_*\text{ without a new gravitational datum?}}
\]

That should now be tested directly from the matter conservation/gauge laws and, if possible, against the variable-constant era construction.

---

# Status ledger for this pass

## `SOURCE_JANUS`

- Dust: `V=W=1` and generalized dust energy conservation.
- Radiation: `V=b/a`, `W=a/b` and generalized radiative energy conservation.
- Positive dust Bonnor branch has accelerating expansion for negative global energy.
- The variable-constant radiative regime is stated not to fit the matter-dominated era; a transition is postulated.

## `PROVED_HERE`

- Dust Bonnor first integral `dot a_D^2=c^2(1-L/a_D)` in the accelerating sign convention.
- Opposite companion `dot b_D^2=c^2(1+L/b_D)` from the opposite acceleration equation and common asymptotic normalization.
- Sharp `C^1` no-shell matching gives `L=K/a_*` and `L=K/b_*`, hence `a_*=b_*`.
- At that point the displayed source coefficient matches automatically: `V_R=V_D=1`.
- Given a fixed transition scale, `delta` is fixed by `delta=sqrt(a_*^2+K)-sqrt(a_*^2-K)` on the selected branch.
- The relational endpoint derivative can be `C^1` across the transition.

## `REFUTED`

- Nontrivial sharp `C^2` radiation-to-dust matching under the audited piecewise first integrals.
- In the sharp common-time/no-shell/shared-regime-constant class, a transition with `a_* != b_*`.

## `CONJECTURE`

- Janus own-sheet matter/thermodynamics supplies a unique physical transition scale `a_*` and hence fixes `delta` without new gravitational Cauchy data.
- The common-scale transition has a deeper Born/JSG fiber-reflection meaning.

## `OPEN`

- Derive the transition surface from matter microphysics or conserved charges.
- Check whether radiation and dust energy constants `K,L` are linked by the published variable-constant transition.
- Build the same junction inside the source-target Cartan/Holst master and test rank/first-class continuity.
- Boundary/global/QFT implications.
