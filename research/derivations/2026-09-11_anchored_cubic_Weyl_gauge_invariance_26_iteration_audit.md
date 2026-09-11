# Anchored cubic Weyl selector — gauge-invariance audit, 26 iterations

**Date:** 2026-09-11

## Executive result

A previous pass proposed using the cubic Weyl/radiative response to select the HDA-invisible ultralocal `TTT -> T` modulus once the parent spatial metric/coframe anchor is fixed. This pass checks the gauge issue carefully.

Let two candidate metric readouts on the same fixed parent geometric chart have expansions

\[
g(\epsilon)=g_0+\epsilon h_1+\frac{\epsilon^2}{2}h_2+\frac{\epsilon^3}{6}h_3+O(\epsilon^4),
\]

\[
\tilde g(\epsilon)=g_0+\epsilon h_1+\frac{\epsilon^2}{2}h_2+\frac{\epsilon^3}{6}\tilde h_3+O(\epsilon^4).
\]

They agree through second order and differ only by

\[
\Delta h_3:=\tilde h_3-h_3.
\]

For any local curvature tensor `C[g]` with Taylor expansion about a flat background,

\[
C[g]=\epsilon C_1[h_1]
+\frac{\epsilon^2}{2}\bigl(C_1[h_2]+C_2[h_1,h_1]\bigr)
+\frac{\epsilon^3}{6}\bigl(C_1[h_3]+3C_2[h_1,h_2]+C_3[h_1,h_1,h_1]\bigr)+\cdots.
\]

Hence, because the lower jets coincide,

\[
\boxed{
\Delta C^{(3)}=C_1[\Delta h_3].
}
\]

For the Weyl tensor on Minkowski, a pure cubic-order diffeomorphism preserving the lower jets changes

\[
\Delta h_3\mapsto \Delta h_3+\mathcal L_{\xi_3}g_0,
\]

and linearized Weyl annihilates `L_{xi_3}g_0`. Therefore

\[
\boxed{
\Delta C^{(3)}_{Weyl}
=C^{(1)}_{Weyl}[\Delta h_3]
}

is invariant under such third-order gauge changes.

This proves that, **after fixing the parent metric/coframe anchor and requiring the two candidates to share the same lower-order geometric jets**, the cubic Weyl difference is not a raw-coordinate artifact. It is a genuine gauge-invariant discriminator modulo the kernel of the linearized Weyl operator.

For the ultralocal TT witness

\[
U_3(H,H,H)=H^3,
\qquad
H=\mathrm{diag}(1,-1,0)f(z),
\]

one has `H^3=diag(1,-1,0)f^3(z)` and nonzero linearized Weyl whenever `partial_z^2(f^3)` is nonzero. Thus the one-dimensional `TTT->T` anchored modulus is not in the linearized-Weyl kernel on generic wave packets.

The resulting physical selector is overdetermined: multiple incoming data and multiple Weyl/radiative probes must infer the same scalar modulus `c`. Failure of universality is a precise no-go for the anchored one-parameter cubic completion.

---

# Iteration 1 — Fix the comparison category

The comparison is not between arbitrary canonical coordinates. It is between two physical metric readouts expressed relative to the same fixed parent metric/coframe anchor.

**Status:** completion assumption / category definition.

---

# Iteration 2 — Match lower jets

Assume

\[
h_1=\tilde h_1,
\qquad
h_2=\tilde h_2.
\]

Only the cubic metric jet differs.

**Status:** benchmark definition.

---

# Iteration 3 — Taylor-expand a curvature functional

For a smooth local curvature functional `C[g]`, write its Fréchet expansion about `g0`.

At cubic order,

\[
C^{(3)}=C_1[h_3]+3C_2[h_1,h_2]+C_3[h_1,h_1,h_1].
\]

**Status:** `PROVED_HERE` by Taylor expansion, with factorial convention as displayed.

---

# Iteration 4 — Difference of two candidates

Since lower jets coincide, all nonlinear lower-jet terms cancel in the difference:

\[
\boxed{\Delta C^{(3)}=C_1[\Delta h_3].}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Apply to Weyl on flat background

Take `g0=eta` on the local hard patch. The background Weyl vanishes.

**Status:** `KNOWN_THEOREM`.

The relevant linear map is the ordinary linearized Weyl operator.

---

# Iteration 6 — Cubic-order gauge transformation preserving lower jets

A diffeomorphism whose generator starts at third perturbative order acts as

\[
\boxed{\delta h_3=\mathcal L_{\xi_3}g_0.}
\]

It leaves `h1,h2` unchanged by construction.

**Status:** `KNOWN_THEOREM` / perturbative gauge transformation rule.

---

# Iteration 7 — Linearized curvature of a pure background diffeomorphism

For any natural tensor `T[g]`, linearization along a pure gauge direction satisfies

\[
D T_{g_0}[\mathcal L_\xi g_0]=\mathcal L_\xi T[g_0].
\]

For flat background Weyl,

\[
T[g_0]=0,
\]

so

\[
\boxed{C_W^{(1)}[\mathcal L_\xi g_0]=0.}
\]

**Status:** `KNOWN_THEOREM` from diffeomorphism naturality.

---

# Iteration 8 — Gauge invariance of the cubic difference

Therefore

\[
\Delta h_3\mapsto\Delta h_3+\mathcal L_{\xi_3}g_0
\]

leaves

\[
\boxed{\Delta C_W^{(3)}=C_W^{(1)}[\Delta h_3]}
\]

unchanged.

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Qualification about lower-order gauge changes

A gauge transformation with nonzero `xi1` or `xi2` generally changes the lower jets and generates additional nonlinear terms in `h3`.

Therefore the simple invariance statement applies only after the lower-order anchor/section has been matched.

**Status:** `PROVED_HERE` scope control.

---

# Iteration 10 — Why the parent anchor matters

Without fixing the parent geometric variable, a nonlinear canonical reparametrization `Q -> f(Q)` can move the raw cubic coefficient while also changing the map from canonical coordinates to the physical metric.

The anchored comparison instead holds the geometric meaning of the parent `q/e` fixed.

**Status:** previous/current `PROVED_HERE` distinction.

---

# Iteration 11 — Residual kernel of the Weyl selector

The Weyl discriminator sees only

\[
\Delta h_3\mod\ker C_W^{(1)}.
\]

Pure gauges lie in this kernel; on flat background conformal/trace sectors may also be invisible to Weyl depending on the perturbation.

**Status:** `KNOWN_THEOREM` / scope statement.

Thus Weyl alone is not a universal selector for every cubic channel.

---

# Iteration 12 — Restrict to the TT ultralocal modulus

The HDA-invisible physical modulus previously identified has a pure `TTT->T` component. On this channel the output is TT and therefore not a generic conformal trace perturbation.

**Status:** previous `PROVED_HERE`.

---

# Iteration 13 — Explicit TT witness

Take

\[
H_{ij}=\mathrm{diag}(1,-1,0)f(z).
\]

It is transverse and traceless for dependence only on `z`.

**Status:** `PROVED_HERE` by direct divergence/trace check.

---

# Iteration 14 — Cubic ultralocal image

Pointwise,

\[
H^3=\mathrm{diag}(1,-1,0)f^3(z).
\]

This is again TT.

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Linearized Ricci on a static TT spatial perturbation

For a time-independent TT spatial perturbation with only `z` dependence,

\[
R^{(1)}_{ij}=-\frac12\partial_z^2 h_{ij}
\]

in the simple flat gauge representative.

Thus

\[
R^{(1)}_{xx}[H^3]=-rac12\partial_z^2(f^3),
\]

\[
R^{(1)}_{yy}[H^3]=+\frac12\partial_z^2(f^3).
\]

**Status:** `PROVED_HERE` for this benchmark.

---

# Iteration 16 — Nonzero Weyl

Because the perturbation is TT and anisotropic, nonzero second derivatives generate nonzero traceless tidal curvature; for generic `f`,

\[
\boxed{C_W^{(1)}[H^3]\neq0.}
\]

**Status:** `PROVED_HERE` on the displayed benchmark whenever `partial_z^2(f^3) != 0`.

---

# Iteration 17 — Anchored scalar modulus

Let

\[
\Delta h_3=c\,U_3(H,H,H)
\]

with the unique isotropic ultralocal `TTT->T` tensor structure normalized as `U3`.

Then

\[
\boxed{\Delta C_W^{(3)}=c\,C_W^{(1)}[U_3(H,H,H)].}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 18 — One nonblind probe determines `c`

For a linear Weyl/radiative functional `ell` such that

\[
\langle\ell,C_W^{(1)}[U_3]\rangle\neq0,
\]

one obtains

\[
\boxed{
c=
\frac{\langle\ell,\Delta C_W^{(3)}\rangle}
{\langle\ell,C_W^{(1)}[U_3]\rangle}.
}
\]

**Status:** `PROVED_HERE` algebraically.

---

# Iteration 19 — Overdetermined universality test

If `c` is a true universal cubic coefficient, every admissible incoming packet/polarization and every nonblind probe must give the same value.

**Status:** `PROVED_HERE` consequence of a one-parameter universal ansatz.

---

# Iteration 20 — Precise no-go

If two valid anchored probes produce

\[
c_1\neq c_2,
\]

then no single universal coefficient `c` in that anchored `TTT->T` completion can reproduce both.

**Status:** `PROVED_HERE` conditional no-go.

---

# Iteration 21 — Relation to Møller data

The hard Møller construction supplies the physical on-shell scattering/radiative target. The HDA completion supplies a local off-shell readout family. The Weyl observable provides a common coordinate-invariant comparison object after the parent anchor is fixed.

**Status:** `PROVED_HERE` architectural statement.

---

# Iteration 22 — This does not equate raw jets

No equality such as

\[
B_3^{HDA}=S_3^{Moller}
\]

is asserted. Only the resulting anchored curvature/radiative observables are compared.

**Status:** `PROVED_HERE` scope correction.

---

# Iteration 23 — Compatibility with the directed bi-connection picture

The in/out bi-connection remains the correct invariant description of hard scattering geometry. The Weyl selector is not a replacement for it; it is an observable used to compare an anchored local HDA representative with that hard geometry.

**Status:** `PROVED_HERE`.

---

# Iteration 24 — Stronger benchmark with time-dependent waves

For genuine radiative TT packets, one may project onto Newman-Penrose/tidal radiative components or asymptotic TT curvature rather than the static witness used above.

**Status:** `CONJECTURE` as the next practical benchmark; no coefficient-complete packet calculation here.

---

# Iteration 25 — Minimal hierarchy of selectors

The correct order is now:

\[
\boxed{
\text{HDA relative-range PASS}
\to
\text{fix parent geometric anchor}
\to
\text{quotient pure gauge Weyl kernel}
\to
\text{hard radiative/Weyl matching}.
}
\]

**Status:** `PROVED_HERE` as logical organization.

---

# Iteration 26 — Net result

The anchored cubic Weyl idea survives the gauge audit in the `TTT->T` channel:

\[
\boxed{
\Delta C_W^{(3)}=C_W^{(1)}[\Delta h_3]
}
\]

is gauge invariant under cubic-order diffeomorphisms preserving the matched lower jets, and the explicit TT witness is nonblind.

Therefore the modulus is physically testable once the anchor is fixed, though Weyl does not select channels lying in its linearized kernel.

**Status:** `PROVED_HERE` under the stated flat-background/lower-jet-matching assumptions.

---

## Status ledger

### `PROVED_HERE`
- For two anchored candidate readouts agreeing through `O_2`, their cubic curvature difference is the linearized curvature of the cubic metric difference.
- On flat background, the cubic Weyl difference is invariant under gauge transformations starting at cubic order and preserving lower jets.
- The displayed `H^3` TT witness has nonzero linearized Weyl for generic profile.
- A universal one-parameter anchored `TTT->T` modulus is overdetermined by multiple nonblind Weyl/radiative probes.

### `KNOWN_THEOREM`
- Diffeomorphism naturality of curvature and gauge invariance of linearized curvature about a flat zero-curvature background.

### `CONJECTURE`
- A practical radiative packet/Møller computation yields a unique universal anchored coefficient after the local HDA range problem passes.

### `OPEN`
- Actual coefficient from hard scattering data.
- Extension to cubic channels in the kernel of the linearized Weyl operator.
- Strong-field/nonflat-background version where lower background curvature makes pure-gauge linearized curvature equal a Lie derivative rather than zero.
