# Born-Janus handoff after beta0=+4 Milne/Weyl duality

**Date:** 2026-09-03

## CURRENT FRONTIER

The global/local scalar split now has a distinguished global homogeneous candidate.

Local/nonzero scalar sector remains:

\[
\beta_{loc}=-4
\]

for the static Newtonian Janus sign.

Global homogeneous sector:

\[
\boxed{ab=A_*^2}
\]

with antichronous lapse

\[
\boxed{N_-=-\frac ba N_+}
\]

or equivalently, since `b=u_0^4a`,

\[
\boxed{N_-=-u_0^4N_+.}
\]

This corresponds to

\[
\boxed{\beta_0=+4.}
\]

See latest derivation:

`research/derivations/2026-09-03_global_milne_inversion_beta4_and_barotropic_duality.md`

commit `5ef4350ff4abb3807e1b5e1cf65710543db27de7`.

---

## IMPORTANT NORMALIZATION CORRECTION

Previous note used

\[
\zeta=\frac16\ln(V/V_*).
\]

For FLRW this is

\[
\zeta=\frac12\ln(a/A_*).
\]

Reflection `zeta -> -zeta` gives

\[
b=A_*^2/a,
\qquad
x:=\ln u_0=-\zeta.
\]

Therefore

\[
\boxed{dx/d\zeta=-1}
\]

not `-1/2`.

The older `-1/2` is valid only for the alternative displacement

\[
\delta=\ln(a/A_*),
\qquad dx/d\delta=-1/2.
\]

Do not mix these variables again.

Status: `PROVED_HERE`; previous `dx/dzeta=-1/2` is `REFUTED`.

---

## WHY beta0=+4 IS NOW DISTINGUISHED

Three independent selection arguments converge on `+4`.

### 1. Full-spacetime conformal reflection

Spatially,

\[
q_-=u_0^8q_+.
\]

If the full homogeneous spacetime metric is required to carry the same Weyl factor,

\[
g_-=u_0^8g_+,
\]

then

\[
N_-^2=u_0^8N_+^2.
\]

Choosing the antichronous orientation gives

\[
N_-=-u_0^4N_+.
\]

Hence `beta0=+4`.

Status: `PROVED_HERE` conditional on this completion principle.

### 2. Exact Milne vacuum inversion

For

\[
ds_+^2=-dt^2+t^2dH_3^2,
\]

choose

\[
b=A_*^2/t,
\qquad
N_-=-A_*^2/t^2.
\]

With

\[
\tau_-=A_*^2/t,
\]

the minus metric is exactly

\[
ds_-^2=-d\tau_-^2+\tau_-^2dH_3^2.
\]

Thus Minkowski/Milne maps exactly to Minkowski/Milne with reversed orientation.

Status: `PROVED_HERE`.

### 3. Radiation self-duality

For a barotrope `w`, the global reciprocal readout induces

\[
\boxed{w_* = \frac23-w.}
\]

for `beta0=+4`.

More generally for a power lapse slope `beta0`,

\[
w_* = \frac{\beta_0}{6}-w.
\]

Demanding radiation `w=1/3` be self-dual uniquely gives

\[
\beta_0=4.
\]

Status: `PROVED_HERE`.

---

## JANUS 2021 COMPARISON

Primary 2021 Janus source:

- dust: `V=W=1`;
- radiation: `V=b/a`, `W=a/b`;
- common chronological marker in published FLRW metrics.

The reciprocal global readout has

\[
\frac{|N_-|}{N_+}=\frac ba.
\]

Therefore its full four-volume Jacobian is

\[
\sqrt{|g_-|/|g_+|}=(b/a)^4.
\]

This equals the published radiation cross coefficient

\[
V(b/a)^3=(b/a)^4.
\]

Status: `PROVED_HERE` formula comparison; Janus formulas are `SOURCE_JANUS`.

Do NOT say the paper interprets `V` as a lapse ratio. That is our completion interpretation.

---

## GENERATED BAROTROPIC DYNAMICS

For positive minus-sector barotropic energy `E_->0`,

\[
H_-^{bare}=E_-b^{-3w}.
\]

The global candidate gives

\[
U_-=-\mu E_-A_*^{2-6w}a^{3w-2}.
\]

The plus-sector first integral is

\[
\boxed{\dot a^2=1-D_wa^{-3(1-w)}}
\]

with

\[
D_w=\frac{\mu E_-}{3}A_*^{2-6w}>0.
\]

And

\[
\boxed{\ddot a=\frac32(1-w)D_wa^{-3(1-w)-1}}.
\]

Thus for `w<1` the minus sector repels/accelerates the plus branch.

Status: `PROVED_HERE`.

### Radiation w=1/3

\[
\dot a^2=1-D_R/a^2,
\qquad
\ddot a=D_R/a^3.
\]

This matches exactly the internally consistent 2021 **plus-radiation** Janus branch up to normalization.

Status: `PROVED_HERE` comparison with `SOURCE_JANUS`.

### Dust w=0

\[
\dot a^2=1-D_M/a^3,
\qquad
\ddot a=3D_M/(2a^4).
\]

Published Janus dust has `1/a` correction and `1/a^2` acceleration.

Therefore exact published dust equivalence is `REFUTED` for this completion.

The sign is still repulsive but the falloff is faster.

---

## EXACT OPPOSITE PROPER-TIME ACCELERATION

With

\[
b=A_*^2/a,
\qquad
N_-=-A_*^2a^{-2}N_+,
\]

oriented normal derivatives satisfy

\[
D_-b=D_+a,
\]

and

\[
\boxed{D_-^2b=-(a/b)D_+^2a.}
\]

Thus physical proper-time acceleration signs are exactly opposite wherever nonzero.

Status: `PROVED_HERE`.

This statement is EOS-independent inside the reciprocal global map.

---

## ERA TRANSITION

At the self-dual point

\[
a=b=A_*,
\]

radiation-to-dust continuity of the plus velocity gives

\[
\boxed{E_R=E_MA_*.}
\]

This is exactly the ordinary equality-of-density condition

\[
E_R/A_*^4=E_M/A_*^3.
\]

Status: `PROVED_HERE` under sharp-transition assumptions.

Whether primeval Janus physics selects this self-dual event is `CONJECTURE`.

---

## CURRENT ARCHITECTURE

Alive candidate:

\[
\boxed{
\text{ONE gravitational phase space}
+\text{common TT}
+\text{local scalar odd reflection}
+\text{finite-dimensional global scalar inversion}
}
\]

Local lapse slope:

\[
\boxed{\beta_{loc}=-4}
\]

Global homogeneous lapse slope:

\[
\boxed{\beta_0=+4}
\]

selected by Milne/Weyl reciprocity hypothesis.

No new local canonical field is introduced.

The global volume/York pair is already part of the parent GR phase space.

---

## DO NOT OVERCLAIM

- `beta0=+4` is **not SOURCE_JANUS**. It is `PROVED_HERE` only conditional on the new global completion principle.
- Exact published dust FLRW is not reproduced.
- Exact published minus-radiation common-time ODE is not reproduced.
- Full inhomogeneous 3+1 field-space involution remains open.
- The scale `A_*` is not yet physically determined.
- JSG full Poincare charge grading has not yet been derived from this global inversion.

---

## NEXT HIGH-VALUE TESTS

1. **Phenomenology/falsification of modified dust**: test whether
   \[
   \dot a^2=1-D_M/a^3
   \]
   can remotely reproduce the late-time acceleration benchmark that motivated Janus. If it cannot, the elegant global inversion may be physically useless despite its mathematical properties.

2. **JSG charge grading**: derive how the antichronous reciprocal global inversion acts on `(E,P,J,K_boost)` and compare with
   \[
   E,P\text{ odd};\quad J,K_{boost}\text{ even}.
   \]

3. **Fix A_***: test whether the self-dual transition, global volume normalization, JSG charge data, or a Born/Maslov invariant can select `A_*` without arbitrary synchronization freedom.

4. Only after 1--3 pass, attempt a full 3+1 inhomogeneous extension of the global projector.

---

## RESTART PROMPT

“Reprends Born-Janus depuis `research/checkpoints/2026-09-03_handoff_after_beta4_milne_duality.md` dans le repo canonique. Continue exactement au CURRENT FRONTIER. Preserve the normalization correction `x=-zeta` for `zeta=(1/6)ln(V/V*)`. Treat `beta_loc=-4` and the global candidate `beta0=+4` separately. First falsify the modified dust law against the required Janus late-time acceleration; then test JSG charge grading. Do not claim exact published Janus dust equivalence.”