# `O_3` ultralocal cubic modulus — gauge/benchmark tomography, 26 iterations

**Date:** 2026-09-10

## Executive result

The preceding HDA passes left one unavoidable kernel: a common symmetric multiplication-type cubic tensor is invisible to the normal-normal lapse commutator.  A tempting next move would be to fix that modulus by matching exact Schwarzschild or Kerr.

This pass shows why that must be done with much more care.

The key result is an explicit gauge/section comparison of Schwarzschild.  In standard Kerr–Schild coordinates the Schwarzschild metric is **exactly linear in `M`**,

\[
\boxed{g_{\mu\nu}=\eta_{\mu\nu}+2H\ell_\mu\ell_\nu,
\qquad H=GM/r,}
\]

so every pure-mass metric Taylor coefficient beyond first order vanishes in that representative.

In isotropic coordinates, by contrast,

\[
ds^2
=-\left(\frac{1-u}{1+u}\right)^2dt^2
+(1+u)^4\delta_{ij}dx^idx^j,
\qquad u=\frac{GM}{2r},
\]

and the cubic coefficients are nonzero:

\[
g_{tt}
=-1+4u-8u^2+12u^3+O(u^4),
\]

\[
g_{ij}
=\left(1+4u+6u^2+4u^3+O(u^4)\right)\delta_{ij}.
\]

Thus the **same exact Schwarzschild geometry** has either zero or nonzero cubic metric coefficient depending on the source-target section/coordinate representative.

Therefore:

\[
\boxed{
\texttt{REFUTED: exact Schwarzschild alone fixes a gauge-independent ultralocal }B_3.
}
\]

The remaining HDA-invisible cubic modulus must be quotiented by nonlinear parent gauge/section transformations before any part of it is interpreted as physical reconstruction data.

In FP language the relevant object is not `B_3` itself but its horizontal equivalence class

\[
\boxed{[B_3]_{phys}=B_3\mod \mathcal V_3,}
\]

where `V_3` contains the third-order vertical Lie-transport term **plus the lower-order gauge-composition companions** forced by nonlinear equivariance.

This is a genuine simplification: part — and on the exact pure-Schwarzschild benchmark potentially all — of the apparent ultralocal cubic modulus is section/gauge representation, not new physical Born–Janus freedom.

A second result follows from curvature.  The Schwarzschild Weyl/Coulomb invariant is linear in `M` at the level of `Psi_2` in a principal tetrad, while scalar polynomial invariants such as the Kretschmann scalar begin at `M^2`; there is no independent gauge-invariant “cubic mass charge” to be matched.  Thus a pure-mass `M^3` metric coefficient is not by itself new physical data.

The correct selector hierarchy becomes:

\[
\boxed{
\text{HDA fixes non-ultralocal horizontal part}
\;
+\;
\text{gauge/section quotient removes vertical ultralocal part}
\;
+\;
\text{only residual horizontal ultralocal modulus needs physical benchmarks.}
}
\]

Kerr cannot safely fix the generic regular `B_3` at Minkowski using independent `(M,J)` derivatives because the exact Kerr relation `J=Ma` makes that chart singular at `M=0`.  FLRW homogeneous benchmarks live in the zero-mode sector and likewise do not determine the nonzero-mode cubic kernel.

So the next task is not to “fit `B_3` to Schwarzschild”.  It is to compute the **third-order FP-horizontal quotient of the multiplication kernel** and ask whether any source-visible/gauge-invariant local modulus survives at all.

---

# Iteration 1 — Identify the unresolved kernel correctly

The cubic HDA commutator sees spatial non-ultralocality through

\[
N[L,M]V-M[L,N]V.
\]

Any multiplication-type component satisfies `[L,M]=0` and is therefore invisible.

After all three tangent-slot tests, the unresolved component is one common totally symmetric momentum-independent trilinear tensor at the reference point, modulo gauge/boundary null pieces.

**Status:** previous `PROVED_HERE`.

---

# Iteration 2 — Do not equate HDA invisibility with physical freedom

The statement

\[
\mathcal A_3[B_3^{ultra}]=0
\]

means only that this HDA channel does not determine the term.

It does **not** imply that `B_3^ultra` is a physical modulus.  It may be a nonlinear change of gauge section.

**Status:** `PROVED_HERE` logical distinction.

---

# Iteration 3 — Kerr–Schild Schwarzschild representative

The Schwarzschild solution admits the Kerr–Schild form

\[
\boxed{
g_{\mu\nu}
=\eta_{\mu\nu}+2\frac{GM}{r}\ell_\mu\ell_\nu}
\]

with `ell` null with respect to both metrics.

Status: `KNOWN_THEOREM`.

The dependence on `M` is exactly affine.

Therefore, in this coordinate representative,

\[
\boxed{
\partial_M^n g_{\mu\nu}=0
\qquad(n\ge2).
}
\]

**Status:** `PROVED_HERE` from the exact Kerr–Schild form.

---

# Iteration 4 — Consequence for the cubic mass coefficient

Using the Taylor convention

\[
g(M)=g(0)+M g_1+\frac{M^2}{2}g_2+\frac{M^3}{6}g_3+\cdots,
\]

Kerr–Schild Schwarzschild has

\[
\boxed{g_2^{KS}=0,
\qquad g_3^{KS}=0.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Isotropic Schwarzschild representative

In isotropic radius `r`,

\[
\boxed{
ds^2
=-\left(\frac{1-u}{1+u}\right)^2dt^2
+(1+u)^4\delta_{ij}dx^idx^j,
\qquad
u=\frac{GM}{2r}.
}
\]

Status: `KNOWN_THEOREM`.

To avoid confusion with the lapse symbol used elsewhere, call the dimensionless mass variable here `u:=GM/(2r)`.

---

# Iteration 6 — Expand the isotropic time coefficient

Use

\[
\left(\frac{1-u}{1+u}\right)^2
=1-4u+8u^2-12u^3+O(u^4).
\]

Therefore

\[
\boxed{
g_{tt}
=-1+4u-8u^2+12u^3+O(u^4).}
\]

**Status:** `PROVED_HERE` by direct series expansion.

---

# Iteration 7 — Expand the isotropic spatial coefficient

The spatial conformal factor gives

\[
(1+u)^4=1+4u+6u^2+4u^3+u^4.
\]

Thus

\[
\boxed{
g_{ij}
=(1+4u+6u^2+4u^3+O(u^4))\delta_{ij}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Explicit Taylor coefficients in `M`

Set

\[
a(r):=\frac{G}{2r},
\qquad u=aM.
\]

Then under the convention

\[
g=g_0+Mg_1+\frac{M^2}{2}g_2+\frac{M^3}{6}g_3+\cdots,
\]

one obtains

\[
\boxed{
(g_3^{iso})_{tt}=72a^3,
}
\]

and

\[
\boxed{
(g_3^{iso})_{ij}=24a^3\delta_{ij}.
}
\]

Both are nonzero.

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Same geometry, different cubic coefficient

Kerr–Schild and isotropic Schwarzschild are coordinate representations of the same Schwarzschild geometry on their common exterior domain.

Yet

\[
\boxed{g_3^{KS}=0,
\qquad g_3^{iso}\neq0.}
\]

**Status:** `KNOWN_THEOREM` for equivalence of the coordinate forms + current explicit expansion.

Therefore the raw cubic metric coefficient is not gauge invariant.

---

# Iteration 10 — Direct refutation

\[
\boxed{
\texttt{REFUTED: the exact Schwarzschild solution uniquely determines the raw cubic readout tensor }B_3
\texttt{ without first fixing/quotienting the source-target section.}
}
\]

The same geometry supplies incompatible raw answers in different regular coordinate representatives.

**Status:** `REFUTED`.

---

# Iteration 11 — Nonlinear gauge transformation structure

Let a one-parameter family of parent/source diffeomorphisms be generated perturbatively by

\[
\xi(M)=M\xi_1+M^2\xi_2+M^3\xi_3+\cdots.
\]

The transformed metric is

\[
\boxed{g'=e^{\mathcal L_{\xi(M)}}g}
\]

formally.

At cubic order, `g_3'` contains not only `L_{xi_3}g_0` but also fixed composites of

\[
\mathcal L_{\xi_1}g_2,
\quad
\mathcal L_{\xi_2}g_1,
\quad
\mathcal L_{\xi_1}^2g_1,
\quad
\mathcal L_{\xi_1}\mathcal L_{\xi_2}g_0,
\quad
\mathcal L_{\xi_1}^3g_0.
\]

**Status:** `PROVED_HERE` from expansion of the Lie-series gauge action; precise combinatorial coefficients depend on the parameter convention.

Thus a cubic vertical equivalence class cannot be defined by quotienting only `L_{xi_3}g_0`.

---

# Iteration 12 — Correct third-order vertical class

Denote by

\[
\mathcal V_3(g_1,g_2)
\]

the affine space generated by all third-order changes induced by a nonlinear parent gauge transformation while keeping the lower physical quotient fixed.

Then the physically meaningful cubic coefficient is

\[
\boxed{
[B_3]_{phys}
:=B_3\mod\mathcal V_3.
}
\]

**Status:** `PROVED_HERE` as the correct nonlinear quotient definition on a regular gauge patch.

---

# Iteration 13 — FP-horizontal representative

On a fixed regular reference section, one may choose a canonical representative by imposing the third-order continuation of the same FP/York conditions.

Equivalently, define the physical cubic content by the horizontal projection after subtracting the lower-order gauge-composition companions.

Schematically,

\[
\boxed{
B_{3,H}=P_H\left(B_3-B_{3,vertical}^{lower}\right).
}
\]

**Status:** `PROVED_HERE` as a local regular-section construction; the explicit full coefficient remains to be written.

---

# Iteration 14 — HDA kernel must be quotiented before benchmark matching

The HDA-invisible multiplication kernel therefore decomposes schematically as

\[
\boxed{
\ker\mathcal A_3^{ultra}
=
\mathcal V_3^{ultra}
\oplus
\mathcal M_{3,H}^{ultra}
}
\]

locally after choosing a complement, where `V_3` is gauge/section and `M_{3,H}` is the genuinely horizontal ultralocal modulus.

**Status:** `PROVED_HERE` as a local linearized-at-third-order decomposition once a regular FP complement is chosen.

The direct sum is section-dependent as a representative statement; the quotient is not.

---

# Iteration 15 — Weyl Coulomb information is only linear in Schwarzschild mass

For Schwarzschild, the principal Weyl scalar has the standard form

\[
\boxed{\Psi_2=-GM/r_{areal}^3}
\]

up to tetrad/sign conventions.

Status: `KNOWN_THEOREM`.

It is linear in the invariant mass parameter `M`.

Therefore there is no independent Schwarzschild cubic Coulomb charge encoded in `Psi_2`.

**Status:** `PROVED_HERE` consequence.

---

# Iteration 16 — Scalar curvature invariants do not provide an odd cubic mass charge

The Schwarzschild Kretschmann invariant is

\[
\boxed{
R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
=48G^2M^2/r_{areal}^6.
}
\]

Status: `KNOWN_THEOREM`.

It begins at even order `M^2`; it does not define an independent odd `M^3` invariant charge.

**Status:** `PROVED_HERE` consequence.

This reinforces that a raw `M^3` metric coefficient is representation data unless tied to another invariant statement.

---

# Iteration 17 — Schwarzschild can calibrate a chosen section, not the quotient uniquely

If the Born–Janus completion declares a specific source-target section — for example the nonlinear York/CMC representative — then exact Schwarzschild can be transformed into that section and its cubic coefficient can be used as a **section calibration**.

**Status:** `PROVED_HERE` methodological statement.

But without performing that transformation, importing the isotropic or Kerr–Schild cubic coefficient would be arbitrary.

---

# Iteration 18 — Why Kerr is not a generic cubic-tangent calibrator at Minkowski

Exact Kerr has

\[
J=Ma.
\]

The coordinate pair `(M,J)` is not a regular analytic chart on the exact Kerr family through `M=0` at fixed nonzero independent `J`, since `a=J/M`.

Status: previous `PROVED_HERE` scope correction.

Therefore derivatives such as a generic independent `partial_M partial_M partial_J g` at the Minkowski point cannot be inferred from the exact Kerr two-parameter submanifold by treating `(M,J)` as regular coordinates there.

**Status:** `PROVED_HERE`.

---

# Iteration 19 — Exact Kerr still supplies nonperturbative charge constraints

Although it cannot determine the generic regular cubic tangent tensor, exact Kerr remains a valid benchmark for its invariant asymptotic charges and multipole relations on `M!=0`.

Under the Janus/Kerr map

\[
(M,a)\to(-M,-a),
\]

\[
E\to-E,
\qquad J=Ma\to+J.
\]

**Status:** previous `PROVED_HERE`; standard Kerr charges `KNOWN_THEOREM`.

Thus Kerr constrains the global readout on that nonlinear solution submanifold, not the full local `B_3` tangent at Minkowski.

---

# Iteration 20 — Higher Kerr multipoles are also singular in independent `(M,J)` near Minkowski

The Kerr multipoles satisfy

\[
M_\ell+iS_\ell=M(ia)^\ell.
\]

Status: `KNOWN_THEOREM`.

Substituting `a=J/M` gives powers involving negative powers of `M` for sufficiently high independent `(M,J)` expressions, e.g. the mass quadrupole

\[
M_2=-Ma^2=-J^2/M.
\]

Therefore the exact Kerr multipole tower is not a regular polynomial-tangent chart in independent `(M,J)` at the Minkowski origin.

**Status:** `PROVED_HERE`.

It should not be used to fabricate regular local coefficients there.

---

# Iteration 21 — Homogeneous FLRW is a different stratum

A homogeneous minisuperspace with one scalar constraint satisfies

\[
\{C,C\}=0
\]

identically, so HDA closure cannot select nonlinear readout coefficients there.

Status: previous `PROVED_HERE`.

Moreover the homogeneous mode is precisely part of the zero/boundary sector excluded from the current nonzero-mode elliptic symbol patch.

**Status:** `PROVED_HERE` scope distinction.

FLRW can benchmark the zero-mode/homogeneous modulus, but it cannot directly determine the nonzero-mode cubic HDA kernel.

---

# Iteration 22 — Selector stratification

The emerging selector structure is therefore stratified:

\[
\boxed{
\begin{array}{ll}
\text{nonzero-mode derivative/pseudodiff part} & \leftarrow O_3\text{ HDA},\\
\text{vertical ultralocal part} & \leftarrow \text{FP/section quotient},\\
\text{horizontal ultralocal nonzero-mode part} & \leftarrow \text{local invariant/source benchmarks},\\
\text{homogeneous/charge part} & \leftarrow \text{FLRW/ADM/BMS boundary data}.
\end{array}}
\]

**Status:** `PROVED_HERE` as a decomposition of which already-identified mechanisms can constrain which class; existence of a complete selector remains `CONJECTURE`.

---

# Iteration 23 — Potentially stronger outcome

It is possible that after imposing the full third-order FP/York horizontal condition, the entire multiplication-type cubic kernel on the pure mass direction becomes vertical.

The Kerr–Schild versus isotropic comparison makes this plausible but does not prove it for arbitrary physical directions.

**Status:** `CONJECTURE`.

The correct next calculation is therefore the third-order horizontal projection of the multiplication kernel, not an arbitrary benchmark fit.

---

# Iteration 24 — Source-visible test of a surviving horizontal ultralocal modulus

If a horizontal ultralocal tensor `C_H(X,Y,Z)` survives the gauge quotient, the chain-rule source contains

\[
\frac12 C_{H,XX}^\dagger(T_+-T_-)
\]

at the corresponding cubic readout order.

The descriptor-blind KG stress family can detect every symmetric tensor component of such a term while leaving standard FP matter descriptors fixed.

**Status:** `PROVED_HERE` by the previously established source-polarization theorem.

Thus a surviving horizontal ultralocal modulus is physically testable even though the normal-normal HDA commutator is blind to it.

---

# Iteration 25 — Physical benchmark must be invariant or section-matched

A valid selector for the horizontal ultralocal modulus must be one of:

1. a gauge-invariant observable/curvature relation;
2. a source-response law after full FP projection;
3. an exact solution first transformed into the same declared source-target section;
4. a boundary/charge condition on the appropriate zero-mode stratum.

**Status:** `PROVED_HERE` methodological necessity.

Raw coordinate coefficients from unrelated gauges are not admissible selectors.

---

# Iteration 26 — Updated local target

The cubic problem now separates into two calculations:

\[
\boxed{
\text{A. compute/test the non-ultralocal }R_{known}^{(3)}\text{ finite-difference/curl conditions},
}
\]

and

\[
\boxed{
\text{B. compute the third-order FP-horizontal quotient of the common multiplication kernel.}
}
\]

Only if B leaves a nonzero horizontal modulus do we need an additional local physical selector for it.

**Status:** `PROVED_HERE` as the refined frontier.

---

## Status ledger

### `PROVED_HERE`

- Kerr–Schild Schwarzschild is exactly affine in `M`, so its raw pure-mass quadratic/cubic metric Taylor coefficients vanish.
- Isotropic Schwarzschild has nonzero quadratic and cubic raw metric Taylor coefficients; explicitly `(g_3)_tt=72(G/2r)^3` and `(g_3)_ij=24(G/2r)^3 delta_ij` in the stated convention.
- Therefore raw cubic metric coefficients are section/gauge dependent even on one exact geometry.
- The proper physical object is the third-order horizontal/gauge-equivalence class, including lower-order nonlinear Lie-composition companions.
- `Psi_2` is linear in Schwarzschild `M`; standard scalar curvature invariants do not supply an independent odd cubic mass charge.
- Exact Kerr does not furnish a regular independent `(M,J)` tangent chart through Minkowski.
- FLRW homogeneous coefficients belong to the separate zero-mode stratum and cannot select the nonzero-mode cubic HDA kernel.
- A surviving horizontal ultralocal cubic modulus is source-visible through the chain rule and can be probed by descriptor-blind KG stress polarization.

### `KNOWN_THEOREM`

- Schwarzschild Kerr–Schild and isotropic forms.
- Schwarzschild `Psi_2` and Kretschmann invariant.
- Kerr multipole relation `M_l+iS_l=M(ia)^l`.

### `REFUTED`

- “Exact Schwarzschild uniquely fixes a gauge-independent raw cubic `B_3`.”
- “The HDA-invisible ultralocal cubic kernel is automatically physical reconstruction freedom.”
- “Exact Kerr in independent `(M,J)` can be differentiated regularly at Minkowski to fix the generic cubic tangent.”

### `CONJECTURE`

- A substantial part, possibly all of the pure-mass ultralocal cubic kernel, is vertical after full third-order FP/York projection.
- The remaining horizontal ultralocal modulus, if any, can be selected by a gauge-invariant/source-response benchmark without adding new DOF.

### `OPEN`

- Explicit third-order nonlinear FP/York horizontal projection of the multiplication kernel.
- Whether any source-visible horizontal ultralocal cubic modulus survives.
- Section-matched Schwarzschild coefficient in the canonical York/CMC representative.
- Generic non-Schwarzschild local invariant selector.
