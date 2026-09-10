# `O_3` physical ultralocal modulus + affine-`X` selector no-go — 28 iterations

**Date:** 2026-09-10

## Executive result

The preceding pass showed that the multiplication-type cubic kernel invisible to the normal-normal HDA must first be quotiented by nonlinear gauge/section freedom.  A natural hope remained: perhaps after this quotient the entire ultralocal kernel is vertical, or perhaps the simplest Born/exponential prescription `X_3=0` fixes whatever remains.

This pass gives two sharp answers.

First, **the ultralocal kernel is not purely gauge in general**.  There are rotationally natural symmetric cubic multiplication tensors whose output has a nonzero TT/horizontal projection on explicit physical TT inputs.  A very simple witness is obtained from the symmetrized matrix product.  For a TT plane wave along `z`,

\[
H=\mathrm{diag}(1,-1,0),
\qquad H^3=H,
\]

so a cubic map with diagonal restriction

\[
B_3(H,H,H)=H^3
\]

produces another TT perturbation at the tripled wavevector.  Its TT projection is nonzero.  Therefore

\[
\boxed{
\ker\mathcal A_3^{ultra}/\mathcal V_3^{ultra}\neq0
}
\]

for the general local tensor class: HDA invisibility leaves genuine horizontal cubic reconstruction freedom.

Second, the simplest way to remove that freedom — impose an affine odd logarithmic/Born coordinate

\[
X(\epsilon)=\epsilon H,
\qquad X_3=0
\]

in the symmetric exponential/inverse-soldering representation — is **not compatible with exact Schwarzschild benchmarks** in standard fixed coordinate representatives.

Write

\[
g_\pm=s^{1/2}e^{\pm X}s^{1/2},
\qquad
s=I+\frac{\epsilon^2}{2}S+O(\epsilon^4),
\qquad
X=\epsilon H+\frac{\epsilon^3}{6}X_3+O(\epsilon^5).
\]

Then

\[
\boxed{
B=H^2+S
}
\]

and

\[
\boxed{
C=H^3+X_3+\frac32(SH+HS).
}
\]

For commuting Schwarzschild radial/isotropic coefficients this is

\[
C=H^3+X_3+3SH.
\]

In isotropic Schwarzschild spatial metric,

\[
H=4aI,
\qquad B=12a^2I,
\qquad C=24a^3I,
\qquad a=G/(2r).
\]

Hence

\[
S=B-H^2=-4a^2I
\]

and the exact benchmark requires

\[
\boxed{X_3=8a^3I\neq0.}
\]

In Kerr–Schild Schwarzschild, the metric is affine in `M`, so `B=C=0`; inverse-soldering gives `S=-H^2`, and the exact benchmark requires

\[
\boxed{X_3=2H^3\neq0.}
\]

(with the displayed Taylor convention).

Thus

\[
\boxed{
\texttt{REFUTED: the minimal nonlinear selector can generically be }X_3=0
\texttt{ while retaining exact Schwarzschild in a fixed source-target section.}
}
\]

The numerical value of `X_3` is itself section dependent, but that is exactly the point: the nonlinear logarithmic coordinate needs a **geometric selection law**, not a silent “straight line in `X`” convention.

The project therefore reaches a genuine structural fork:

\[
\boxed{
\text{HDA can select the nonlocal cubic derivative part, but not the full horizontal ultralocal part.}
}
\]

A complete theory requires one additional selector for the latter.  Candidate selectors include a source-target Born connection/geodesic law with nonzero curvature, a curvature-based invariant condition, or boundary/history data.  The trivial flat affine-`X` choice is now excluded by the exact Schwarzschild regression in the fixed representatives tested here.

---

# Iteration 1 — Re-state the unresolved quotient

After all three HDA slot commutators are used, the unresolved cubic kernel is a totally symmetric multiplication-type tensor, modulo nonlinear vertical gauge terms.

Denote its physical quotient by

\[
\boxed{
\mathcal M_{3,H}^{ultra}
:=\ker\mathcal A_3^{ultra}/\mathcal V_3^{ultra}.
}
\]

**Status:** definition based on previous `PROVED_HERE` decomposition.

---

# Iteration 2 — Need an explicit horizontal witness

To prove that `M_{3,H}^{ultra}` can be nonzero, it is enough to exhibit one rotationally natural symmetric trilinear multiplication tensor and one set of horizontal physical inputs whose output has nonzero horizontal projection.

**Status:** `PROVED_HERE` reduction.

---

# Iteration 3 — Symmetric matrix-product cubic map

At flat background identify a symmetric perturbation with the mixed tensor

\[
H^i{}_j=\delta^{ik}H_{kj}.
\]

Define the totally symmetrized cubic product

\[
\boxed{
\mathcal C(A,B,C)
:=\frac1{6}\sum_{\pi\in S_3}
A_{\pi1}A_{\pi2}A_{\pi3}
}
\]

followed by taking the symmetric spatial tensor part if needed.

On the diagonal `A=B=C=H`,

\[
\boxed{\mathcal C(H,H,H)=H^3.}
\]

**Status:** `PROVED_HERE` by definition.

The construction uses only the background metric for index contraction and is rotation covariant.

---

# Iteration 4 — Explicit TT input

Take a plane wave with spatial momentum along `z` and plus polarization

\[
\boxed{
H_{ij}
=\begin{pmatrix}
1&0&0\\
0&-1&0\\
0&0&0
\end{pmatrix}
 e^{ikz}.
}
\]

Then

\[
\partial^iH_{ij}=0,
\qquad
H^i{}_i=0.
\]

Thus it is TT with respect to the nonzero wavevector `k zhat`.

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Cube of the polarization

For the polarization matrix

\[
P=\mathrm{diag}(1,-1,0),
\]

\[
P^2=\mathrm{diag}(1,1,0),
\qquad
P^3=P.
\]

Therefore

\[
\boxed{
H^3=P\,e^{i3kz}.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 6 — Output remains TT

The output momentum is `3k zhat`.  The matrix `P` is still transverse to `z` and tracefree.

Therefore

\[
\boxed{P_{TT}(3k\hat z)H^3=H^3\neq0.}
\]

**Status:** `PROVED_HERE`.

Hence this ultralocal cubic tensor has nonzero horizontal physical content.

---

# Iteration 7 — First major theorem

\[
\boxed{
\mathcal M_{3,H}^{ultra}\neq0
}
\]

for the general rotationally natural local cubic tensor class on the regular TT quotient.

**Status:** `PROVED_HERE` by explicit witness.

This does not state that every multiplication tensor is physical; only that the quotient is not identically zero.

---

# Iteration 8 — Why the HDA cannot remove this witness

The cubic map in Iteration 3 is ultralocal in the normal-velocity slot, so it commutes with multiplication by any lapse:

\[
[\mathcal C_{H,H},N]=0.
\]

Therefore the source-visible normal-normal HDA selector annihilates it despite its nonzero TT projection.

**Status:** `PROVED_HERE`.

Thus HDA closure alone cannot uniquely determine the full physical cubic readout.

---

# Iteration 9 — This is a genuine underdetermination theorem

Even if the nonlocal `O_3` commutator residual passes and uniquely determines the derivative/pseudodifferential part modulo its kernel, one may still add a sufficiently small multiple of the TT witness cubic tensor without changing that HDA commutator channel.

It changes the physical readout at cubic order.

Therefore

\[
\boxed{
\text{local }O_3\text{ HDA closure cannot be a unique nonlinear completion principle.}
}
\]

**Status:** `PROVED_HERE` in the tested configuration-only class.

---

# Iteration 10 — Candidate minimal selector: affine logarithmic coordinate

A tempting additional rule is to use the symmetric exponential/Born language

\[
\boxed{
g_\pm=s^{1/2}e^{\pm X}s^{1/2}}
\]

and require the odd logarithmic coordinate to be affine along a physical one-parameter ray:

\[
\boxed{X(\epsilon)=\epsilon H,\qquad X_3=0.}
\]

**Status:** `CONJECTURE` candidate selector before testing.

This is not a published Janus condition.

---

# Iteration 11 — Expand the midpoint square root

Let

\[
s=I+\frac{\epsilon^2}{2}S+O(\epsilon^4).
\]

Then

\[
\boxed{s^{1/2}=I+\frac{\epsilon^2}{4}S+O(\epsilon^4).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Expand the odd exponential

Let

\[
X=\epsilon H+\frac{\epsilon^3}{6}X_3+O(\epsilon^5).
\]

Then

\[
\boxed{
e^X
=I+\epsilon H+rac{\epsilon^2}{2}H^2
+\frac{\epsilon^3}{6}(H^3+X_3)+O(\epsilon^4).}
\]

**Status:** `PROVED_HERE` because `X_3` first enters linearly at this order.

---

# Iteration 13 — Full symmetric exponential expansion

Multiply

\[
g_+=s^{1/2}e^Xs^{1/2}.
\]

The quadratic coefficient is

\[
\boxed{B=H^2+S.}
\]

The cubic coefficient is

\[
\boxed{
C=H^3+X_3+\frac32(SH+HS).
}
\]

**Status:** `PROVED_HERE` by direct multiplication in the Taylor convention

\[
g_+=I+\epsilon H+\frac{\epsilon^2}{2}B+\frac{\epsilon^3}{6}C+\cdots.
\]

For commuting `H,S`,

\[
\boxed{C=H^3+X_3+3SH.}
\]

---

# Iteration 14 — Inverse-soldering is automatic in this representation

With

\[
g_-=s^{1/2}e^{-X}s^{1/2},
\]

one has

\[
g_+^{-1}=s^{-1/2}e^{-X}s^{-1/2},
\]

and hence

\[
\boxed{g_-=s\,g_+^{-1}s.}
\]

**Status:** `PROVED_HERE`.

Thus the candidate exponential parameterization is fully compatible with inverse-soldering kinematics.

---

# Iteration 15 — Isotropic Schwarzschild spatial coefficients

Use

\[
q_{ij}=(1+u)^4\delta_{ij},
\qquad
u=aM,
\qquad
a=G/(2r).
\]

Then

\[
q=I+4aMI+6a^2M^2I+4a^3M^3I+\cdots.
\]

In Taylor-derivative convention,

\[
\boxed{H=4aI,
\qquad B=12a^2I,
\qquad C=24a^3I.}
\]

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 16 — Isotropic midpoint coefficient

From

\[
B=H^2+S,
\]

\[
H^2=16a^2I.
\]

Thus

\[
\boxed{S=-4a^2I.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 17 — Isotropic exact benchmark requires nonzero `X_3`

Since `H,S` commute,

\[
24a^3
=64a^3+X_3+3(-4a^2)(4a).
\]

Therefore

\[
24a^3=16a^3+X_3,
\]

so

\[
\boxed{X_3=8a^3I.}
\]

**Status:** `PROVED_HERE`.

Thus `X_3=0` misses exact isotropic Schwarzschild in this fixed representative.

---

# Iteration 18 — Kerr–Schild Schwarzschild is affine

In Kerr–Schild coordinates the full metric has

\[
g=\eta+M H
\]

with `H` independent of `M` on the fixed background chart.

Thus

\[
\boxed{B=0,
\qquad C=0.}
\]

**Status:** `KNOWN_THEOREM` plus direct Taylor consequence.

---

# Iteration 19 — Kerr–Schild midpoint coefficient

From

\[
B=H^2+S=0,
\]

one gets

\[
\boxed{S=-H^2.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 20 — Kerr–Schild benchmark also requires nonzero `X_3`

Since `S=-H^2` commutes with `H`,

\[
C=H^3+X_3+3SH
=H^3+X_3-3H^3
=X_3-2H^3.
\]

Exact Kerr–Schild affine dependence requires `C=0`, hence

\[
\boxed{X_3=2H^3.}
\]

**Status:** `PROVED_HERE`.

Again `X_3=0` fails.

---

# Iteration 21 — Second major refutation

\[
\boxed{
\texttt{REFUTED: }X_3=0\texttt{ is a generic exact-Schwarzschild-compatible nonlinear selector in a fixed source-target coordinate section.}
}
\]

It fails in both isotropic and Kerr–Schild representatives, although the required nonzero `X_3` differs between them.

**Status:** `REFUTED`.

---

# Iteration 22 — Why the two required `X_3` values differ

The logarithmic coordinate `X` is itself defined relative to the chosen midpoint/soldering and source-target representative.

A nonlinear coordinate/section transformation changes `H,B,C,S` and therefore changes the extracted `X_3`.

Thus the mismatch between isotropic and Kerr–Schild values is not a contradiction; it is further evidence that `X_3` is not a scalar physical invariant by itself.

**Status:** `PROVED_HERE`.

---

# Iteration 23 — Exact commuting scalar formula

When the plus/minus readouts commute pointwise, the symmetric exponential coordinate is

\[
\boxed{X=\frac12\log(g_-^{-1/2}g_+g_-^{-1/2})}
\]

up to equivalent commuting rearrangements, while the midpoint is the geometric mean.

For an affine pair `g_\pm=I\pm\epsilon H` with commuting `H`, one obtains

\[
X=\operatorname{artanh}(\epsilon H)
=\epsilon H+\frac{\epsilon^3}{3}H^3+O(\epsilon^5).
\]

Therefore, in Taylor convention,

\[
\boxed{X_3=2H^3,}
\]

exactly matching Iteration 20.

**Status:** `PROVED_HERE`.

This gives an independent check of the Kerr–Schild algebra.

---

# Iteration 24 — The required selector is a curved connection, not a flat affine chart

Since exact physically relevant solution families generally have nonzero `X_3`, a viable geometric principle cannot simply decree that the odd logarithmic coordinate follows straight affine rays through the vacuum.

A more plausible structure would be a connection/geodesic law on the readout/Born bundle whose connection coefficients generate the required higher jets.

**Status:** `CONJECTURE` as a completion direction; the refutation of the flat affine rule is `PROVED_HERE/REFUTED` above.

---

# Iteration 25 — HDA and Born geometry have complementary jobs

The results now separate two roles:

\[
\boxed{
\begin{array}{ll}
\text{HDA} & \text{tests/selects non-ultralocal spatial commutator structure},\\
\text{Born/readout connection} & \text{must select horizontal multiplication-type higher jets}.
\end{array}}
\]

**Status:** `PROVED_HERE` as a logical decomposition of the demonstrated kernels; existence of the second selector is `CONJECTURE`.

---

# Iteration 26 — Minimal requirements on a future Born/readout connection

A viable selector connection must at least:

- be Diff/Lorentz equivariant after source-target lifting;
- preserve the one-parent/no-new-pair architecture;
- reproduce the known linear odd tangent;
- allow the already-required even midpoint `S`;
- generate nonzero cubic odd `X_3` when exact benchmarks require it;
- be compatible with the HDA-determined pseudodifferential derivative part;
- not secretly impose autonomous Einstein equations on both readouts.

**Status:** `PROVED_HERE` as necessary requirements assembled from existing results.

---

# Iteration 27 — Strong uniqueness consequence

Even a future full `O_3` HDA PASS would establish **consistency**, not a unique Born–Janus nonlinear theory, because the explicit TT multiplication witness survives the HDA selector.

Therefore any claim of a unique nonlinear completion must name an additional physical/geometric selection principle and test it separately.

\[
\boxed{
\texttt{REFUTED: local HDA closure through }O_3\texttt{ would by itself uniquely determine the nonlinear readout.}
}
\]

**Status:** `REFUTED`.

---

# Iteration 28 — Updated research fork

There are now two genuinely independent local problems:

\[
\boxed{
\text{A. CONSISTENCY: compute }R_{known}^{(3)}\text{ and test/reconstruct the nonlocal commutator symbol},
}
\]

\[
\boxed{
\text{B. PREDICTIVITY: construct/falsify an additional equivariant Born/readout connection selecting the horizontal ultralocal cubic modulus.}
}
\]

A failure of A refutes the current class.  A success of A without B yields a mathematically consistent but underdetermined family, not yet a predictive completion.

**Status:** `PROVED_HERE` as the sharpened conceptual frontier.

---

## Status ledger

### `PROVED_HERE`

- There exist rotation-covariant symmetric ultralocal cubic tensors with nonzero TT/horizontal output; explicit witness `H=diag(1,-1,0)e^{ikz}`, `H^3=H e^{i3kz}`.
- Hence the HDA-invisible ultralocal quotient is not identically pure gauge in the general local cubic tensor class.
- The symmetric exponential representation gives `B=H^2+S` and `C=H^3+X_3+(3/2)(SH+HS)`.
- Isotropic Schwarzschild requires nonzero `X_3=8(G/2r)^3 I` in its spatial commuting representative.
- Affine Kerr–Schild Schwarzschild requires `X_3=2H^3`; this also follows from `artanh(epsilon H)`.
- HDA consistency and nonlinear-readout predictivity are distinct problems from cubic order onward.

### `KNOWN_THEOREM`

- Exact Schwarzschild isotropic and Kerr–Schild representatives.
- TT projection properties on flat nonzero momentum.
- Matrix/exponential/logarithmic series used above.

### `REFUTED`

- “The entire HDA-invisible ultralocal cubic kernel is gauge.”
- “Set the odd logarithmic coordinate affine, `X_3=0`, as a generic exact-Schwarzschild-compatible selector.”
- “An `O_3` HDA PASS alone would uniquely determine the nonlinear Born–Janus readout.”

### `CONJECTURE`

- A non-flat equivariant connection on the source-target/Born readout bundle can select the horizontal ultralocal cubic jets while remaining zero-new-DOF and compatible with exact benchmarks.

### `OPEN`

- Explicit nonlocal `R_known^(3)` consistency test.
- Construction/no-go for the additional Born/readout connection.
- Whether curvature or boundary conditions uniquely select the surviving multiplication tensor.
