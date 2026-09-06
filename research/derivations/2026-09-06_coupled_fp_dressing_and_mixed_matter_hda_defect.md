# Coupled Faddeev-Popov dressing and the mixed-matter HDA defect

**Date:** 2026-09-06

## Purpose

The previous passes produced a vacuum/gravitational York-type clock and a state-dependent minus descriptor map that repairs the normal-normal HDA structure-function mismatch on a normalized gauge slice.

This pass asks the next unavoidable question: what happens when **both independent matter sectors backreact**?

The answer has two parts.

1. The simplest vacuum-only York pull-over develops a definite mixed `(+ matter stress) x (- matter momentum density)` term in the scalar-scalar bracket at quartic order in matter amplitudes.  That term cannot belong to a geometric one-HDA bracket with matter-independent structure functions.  Thus the vacuum-only pull-over is not an exact coupled completion.
2. The same term is canceled, in the fixed-coefficient benchmark, by the first **source-dressed correction of the gauge clock / Faddeev-Popov connection**.  This identifies the minimal surviving repair: the gauge connection must be built from the **full coupled constraints**, not frozen at the vacuum gravitational operator.

The matter dependence of this corrected connection is allowed only if it remains vertical/pure-gauge in the physical metric readout; otherwise it would collide with the earlier own-sheet minimality no-go.

---

## 1. Matter-amplitude grading

Scale the two matter fields schematically by independent bookkeeping parameters

\[
\psi_+\mapsto\lambda_+\psi_+,
\qquad
\psi_-\mapsto\lambda_-\psi_-.
\]

For canonical quadratic matter systems,

\[
H_m^\sigma,D_m^\sigma=O(\lambda_\sigma^2).
\]

The scalar-bracket audit naturally separates into:

\[
O(1):\quad \text{pure gravity HDA},
\]

\[
O(\lambda_\sigma^2):\quad
\text{linear-in-stress covariance / descriptor morphism},
\]

and

\[
O(\lambda_\sigma^2\lambda_\tau^2):\quad
\text{backreaction of state-dependent readouts/descriptors on the other matter sector}.
\]

Status: `PROVED_HERE` as bookkeeping.

The previous descriptor-level PASS controls the `O(lambda^2)` layer on the tested gauge slice.  It does **not** by itself control the quartic mixed layer.

---

## 2. Current vacuum York benchmark

Take the plus ADM variables `(q,p)` as parent canonical coordinates on a flat/local patch.  On the normalized York slice

\[
T_0=0,
\qquad
T_0:=-\frac12\Delta^{-1}p,
\]

with

\[
p:=q_{ab}p^{ab}.
\]

Let

\[
D^{ij}:=q_-^{ij}-q_+^{ij}.
\]

For pure parent lapse `N`, the current minus matter descriptor is

\[
N_- = \eta N,
\]

\[
\boxed{
s_N^i=N D^{ij}\partial_jT_0,}
\]

so the minus matter contribution is

\[
M_-^{(2)}[N]
=H_-^{(2)}[\eta N]
+D_-^{(2)}[s_N].
\]

On the slice `T_0=0`, the value of the shift term vanishes, but its derivative with respect to the parent momentum does not.

The plus matter contribution is taken in the simplest parent frame,

\[
M_+^{(2)}[N]=H_+^{(2)}[N],
\]

with no parent-momentum dependence in the benchmark.

These assumptions are exactly the simplest candidate constructed in the immediately preceding passes; they are not asserted as the most general completion.

---

## 3. Functional derivative of the York shift term

Write the Green kernel of `Delta^{-1}` as `G(y,x)`:

\[
T_0(y)
=-\frac12\int d^3x\,G(y,x)\,q_{ab}(x)p^{ab}(x).
\]

At `p=0`,

\[
\boxed{
\frac{\delta T_0(y)}{\delta p^{ab}(x)}
=-\frac12G(y,x)q_{ab}(x).
}
\]

Let the minus matter diffeomorphism density be

\[
\mathcal D_i^-(y),
\qquad
D_-^{(2)}[s]
=\int d^3y\,s^i(y)\mathcal D_i^-(y).
\]

Then

\[
\boxed{
\frac{\delta D_-^{(2)}[s_M]}{\delta p^{ab}(x)}
=-\frac12q_{ab}(x)
\int d^3y\,
M(y)D^{ij}(y)\mathcal D_i^-(y)
\partial_{y^j}G(y,x).
}
\]

Status: `PROVED_HERE`.

---

## 4. Mixed `+/-` quartic defect

Define the plus spatial metric response density at the gauge slice by

\[
\Sigma_+^{ab}(x)
:=\frac{\delta H_+^{(2)}[1]}{\delta q_{ab}(x)},
\]

so for canonical minimally coupled matter with no spatial derivatives of `q` in the Hamiltonian density,

\[
\frac{\delta H_+^{(2)}[N]}{\delta q_{ab}(x)}
=N(x)\Sigma_+^{ab}(x).
\]

Define its parent-trace contraction

\[
\Theta_+(x):=q_{ab}(x)\Sigma_+^{ab}(x).
\]

The cross parent-gravity Poisson bracket at order

\[
O(\lambda_+^2\lambda_-^2)
\]

contains

\[
\mathcal X_{+-}[N,M]
:=\{H_+^{(2)}[N],D_-^{(2)}[s_M]\}_{q,p}
-(N\leftrightarrow M).
\]

Substituting the functional derivatives gives, up to the declared overall ADM Poisson-sign convention,

\[
\boxed{
\mathcal X_{+-}[N,M]
=-\frac12
\int d^3x\,d^3y\,
\Theta_+(x)
\mathcal D_i^-(y)D^{ij}(y)
\partial_{y^j}G(y,x)
\big[N(x)M(y)-M(x)N(y)\big].
}
\]

Status: `PROVED_HERE` under the stated benchmark assumptions.

### Generic non-vanishing

For an inverse-Laplacian Green kernel, `partial_j G(y,x)` has off-diagonal support.  Choose smooth source-rich matter configurations with `Theta_+` supported near one point/region and `D_i^-` supported near another region where the kernel is nonzero.  Choose lapses `N,M` whose values distinguish the two supports.  Then the antisymmetric factor

\[
N(x)M(y)-M(x)N(y)
\]

is nonzero and so is the integral for generic `D^{ij}`.

Hence

\[
\boxed{\mathcal X_{+-}\neq0}
\]

for generic independent matter data.

Status: `PROVED_HERE` as a source-rich witness statement.

---

## 5. Why the defect is fatal for the **vacuum-frozen** pull-over

The geometric parent HDA has a scalar-scalar bracket of the form

\[
\{H[N],H[M]\}
=D_{tot}[\beta(q;N,M)]
+\text{Gauss/Lorentz terms},
\]

where, in the one-parent matter-independent geometry class being tested, the structure function `beta` depends on the parent gravitational state and the smearings, not on products of independent matter stresses.

The term `X_+-` is instead proportional to the independent monomial

\[
\boxed{
\Theta_+\,\mathcal D_-.
}
\]

No pure-gravity bracket can produce a `(+ matter) x (- matter)` monomial.  The fixed-z matter brackets of the two sectors vanish mutually because their canonical variables are independent.  Under the benchmark assumptions there is no direct cross-matter counterterm.

Therefore `X_+-` has no cancellation partner in the vacuum-frozen candidate.

Verdict:

\[
\boxed{
\texttt{REFUTED: the vacuum-only York clock / pull-over is an exact full-coupled one-HDA completion for arbitrary independent matter.}
}
\]

Status: `REFUTED` **only for the frozen-vacuum connection benchmark**.

This does **not** refute the elliptic gauge-connection route itself.

---

## 6. Why this defect was invisible in the previous PASS

The previous descriptor calculation kept only the gravitational/vacuum anchor acting on the state-dependent map.  That is exactly the `O(lambda^2)` consistency layer.

The mixed term `X_+-` is `O(lambda_+^2 lambda_-^2)`.  It is therefore beyond the order tested previously.

So there is no contradiction between:

\[
\boxed{\texttt{PASS: descriptor/HDA structure at first source order}}
\]

and

\[
\boxed{\texttt{FAIL: frozen-vacuum pull-over at mixed quartic source order}.}
\]

Status: `PROVED_HERE` as an order-of-expansion correction.

---

## 7. The correct clock must be normalized against the **full coupled scalar flow**

Let

\[
C[N]=G[N]+M_+[N]+M_-[N]+\cdots
\]

be the full parent scalar constraint, with `G` the vacuum/gravitational part.

A normalized gauge clock on the chosen gauge slice should satisfy schematically

\[
\boxed{
\{T,C[N]\}=N
}
\]

for the scalar gauge direction, together with the spatial gauge coordinates in the full four-component Faddeev-Popov system.

Expand

\[
T=T_0+T_2+T_4+\cdots,
\]

where `T_0` is the vacuum York clock and `T_2` is quadratic in matter amplitudes.

At the first matter order,

\[
\{T_0,G[N]\}=N
\]

and normalization of the full flow requires

\[
\boxed{
\{T_2,G[N]\}
=-\{T_0,M_+^{(2)}[N]+M_-^{(2)}[N]\}.
}
\]

Status: `PROVED_HERE` by perturbative expansion of the normalization condition.

This is the scalar component of the statement that the gauge connection must use the **full coupled Faddeev-Popov operator**.

---

## 8. Coupled Faddeev-Popov inverse

Let `chi_alpha` be four gauge-fixing functionals and `C_beta` the four parent Diff/HDA constraints.  Define

\[
\mathcal M_{\alpha\beta}
:=\{\chi_\alpha,C_\beta\}.
\]

Split

\[
\mathcal M=\mathcal M_0+\delta\mathcal M_m,
\]

where `M_0` is the vacuum gravitational operator and `delta M_m` starts at quadratic matter order.

On a regular patch with fixed boundary conditions and invertible `M_0`, the inverse has the Neumann expansion

\[
\boxed{
\mathcal M^{-1}
=\mathcal M_0^{-1}
-\mathcal M_0^{-1}(\delta\mathcal M_m)\mathcal M_0^{-1}
+O(\lambda^4).
}
\]

Hence the full gauge connection

\[
Q=\mathcal M^{-1}D\chi
\]

necessarily acquires a matter-dependent, source-dressed correction already at `O(lambda^2)`.

Status: `PROVED_HERE` algebraically; invertibility/domain assumptions are explicit.

For a CMC-type scalar gauge, the fact that the lapse/Faddeev-Popov operator acquires matter energy/stress terms is `KNOWN_THEOREM` in the ADM initial-value formulation, with coefficients convention dependent.

---

## 9. Explicit cancellation of the mixed defect in the fixed-coefficient benchmark

The cancellation mechanism can be shown without guessing the detailed CMC coefficients.

Let the shift functional be linear in the clock,

\[
s_N=B_N T,
\]

where `B_N` denotes the fixed spatial operator

\[
(B_NT)^i=N D^{ij}\partial_jT
\]

on the benchmark slice.

Let `T_2^+` denote the part of `T_2` sourced by plus matter, so

\[
\boxed{
\{T_2^+,G[N]\}
=-\{T_0,H_+^{(2)}[N]\}.
}
\]

The source-dressed scalar constraint contains the quartic correction

\[
\boxed{
C_{+-}^{(4)}[N]
:=D_-^{(2)}[B_NT_2^+].
}
\]

The mixed quartic defect from the vacuum clock is

\[
\mathcal X_{+-}[N,M]
=\{H_+^{(2)}[N],D_-^{(2)}[B_MT_0]\}
-(N\leftrightarrow M).
\]

Because the plus and minus matter canonical variables are independent, the displayed cross bracket acts only through the parent dependence of `T_0`.  Therefore

\[
\mathcal X_{+-}[N,M]
=-D_-^{(2)}\!\left[B_M\{T_0,H_+^{(2)}[N]\}\right]
+(N\leftrightarrow M),
\]

up to the fixed Poisson-sign convention.

Meanwhile the gravitational bracket with the dressed quartic correction gives

\[
\mathcal Y_{+-}[N,M]
:=\{G[N],C_{+-}^{(4)}[M]\}
-(N\leftrightarrow M)
\]

and its clock-normalization piece is

\[
\mathcal Y_{+-}[N,M]
=+D_-^{(2)}\!\left[B_M\{T_0,H_+^{(2)}[N]\}\right]
-(N\leftrightarrow M).
\]

Hence

\[
\boxed{
\mathcal X_{+-}+\mathcal Y_{+-}=0
}
\]

for the fixed-coefficient benchmark.

Status: `PROVED_HERE` for this mixed quartic clock piece.

This is the central constructive result of the pass: **the exact defect created by the vacuum York clock is exactly of the form canceled by the first source-dressing required to renormalize that clock against the full scalar flow.**

---

## 10. What is not yet canceled by this benchmark proof

The calculation above freezes the operator `B_N` and isolates the clock-normalization contribution.  In the full system, additional quartic pieces arise from:

- state dependence of `D^{ij}=q_-^{ij}-q_+^{ij}`;
- matter correction to the spatial-harmonic block of the four-component gauge connection;
- variation of the spatial Green/Faddeev-Popov operator itself;
- minus-matter contribution to `T_2`;
- possible lapse rescaling `a[z]`;
- vector/scalar mixing away from the normalized slice;
- the `O(lambda_-^4)` and `O(lambda_+^4)` self-sector pieces.

Thus the exact full quartic HDA closure is still `OPEN`.

But the simplest mixed obstruction is no longer an unexplained failure: it points directly to the missing full-coupled FP dressing.

---

## 11. Matter dependence of the connection: why it need not violate physical minimality

The earlier matter-dependent-readout no-go excluded generic source-visible dependence.  It explicitly left open matter dependence that is pure gauge / EOM-proportional.

Suppose the matter dependence of the source-dressed readout is vertical:

\[
\boxed{
D_{\psi}g_-[\delta\psi]
=\mathcal L_{\Xi[\delta\psi]}g_-.
}
\]

Then the extra contribution to the matter variation is

\[
\delta_\psi S_m
\supset
\frac12\int\sqrt{-g}\,T^{\mu\nu}
\mathcal L_\Xi g_{\mu\nu}.
\]

Integrating by parts gives

\[
\boxed{
\frac12\int\sqrt{-g}\,T^{\mu\nu}\mathcal L_\Xi g_{\mu\nu}
=-\int\sqrt{-g}\,(\nabla_\mu T^{\mu}{}_{\nu})\Xi^\nu
+\text{boundary}.
}
\]

For a diffeomorphism-invariant matter action, the Noether identity expresses `nabla_mu T^{mu}{}_nu` as a linear combination of the matter Euler-Lagrange equations.

Therefore vertical matter dependence changes the matter equations only by EOM-proportional/gauge terms.  It vanishes on the original matter shell.

Status:

- integration-by-parts identity: `PROVED_HERE`;
- matter Noether identity: `KNOWN_THEOREM`;
- exact equality of solution spaces after the source-dressed field-dependent redefinition requires invertibility of the resulting Euler-operator multiplier and remains `CONJECTURE` until checked in the canonical scalar benchmark.

This is precisely the narrow loophole that keeps the coupled FP repair compatible with the project's exact-minimality requirement.

---

## 12. New coupled-connection fixed-point problem

The actual object to solve for is now the **full coupled gauge connection**

\[
\boxed{
Q[z,\psi_+,\psi_-]
=\mathcal M[z,\psi_+,\psi_-]^{-1}D\chi,
}
\]

with

\[
\mathcal M_{\alpha\beta}
=\{\chi_\alpha,
C_\beta[z,\psi_+,\psi_-;Q]\}.
\]

Because the constraints themselves use the readouts/descriptors built from `Q`, this is a perturbative fixed-point equation.

At lowest orders:

\[
Q=Q_0+Q_2+Q_4+\cdots
\]

with

\[
\boxed{
Q_2=-Q_0(\delta\mathcal M_m)Q_0
}
\]

modulo variations of `Dchi` and the chosen operator conventions.

The mixed-quartic calculation above is the first nontrivial check that this fixed-point recursion is not empty: its first correction cancels the first defect generated by freezing `Q=Q_0`.

Status: `PROVED_HERE` for the perturbative inverse formula and the isolated cancellation; full fixed-point existence is `CONJECTURE`.

---

## 13. Revised no-go / survival boundary

### Refuted now

\[
\boxed{
\texttt{vacuum-only / matter-independent York connection used unchanged at finite independent matter backreaction}
}
\]

is `REFUTED` as an exact coupled completion.

### Still alive

\[
\boxed{
\texttt{full-coupled elliptic FP connection whose matter dependence is purely vertical/gauge}
}
\]

remains `CONJECTURE` and is now the preferred P0 route.

### Minimal hypothesis change identified

Relative to the frozen-vacuum candidate, the minimal change is **not** to add a second graviton or a direct cross-matter force.  It is:

\[
\boxed{
Q_{vac}[z]
\longrightarrow
Q_{full}[z,\psi_+,\psi_-]
}
\]

with the requirement that the new matter dependence be vertical and EOM-trivial in the physical matter equations.

---

## 14. Next decisive calculation

Use two canonical scalar sectors and a flat/weakly curved CMC + spatial-harmonic patch.

Compute the full `O(lambda_+^2 lambda_-^2)` scalar-scalar bracket with

\[
Q=Q_0-Q_0(\delta\mathcal M_m)Q_0.
\]

The test has three possible outcomes:

1. **PASS:** all mixed quartic terms cancel modulo the total spatial Diff/Gauss constraints; proceed to self-quartic and nonlinear gravity orders.
2. **FAIL but vertical:** residual is a pure gauge/EOM-trivial term; inspect whether a higher connection coefficient `Q_4` removes it.
3. **FAIL physical:** a residual source-rich tensor/matter monomial survives outside the constraint ideal; record a no-go for the coupled elliptic connection class.

This is now a much sharper P0 than a generic search for a scalar correction `U`.

---

## Claim-status summary

- `PROVED_HERE`: matter-amplitude grading separates the previous descriptor PASS from quartic backreaction terms.
- `PROVED_HERE`: explicit mixed defect formula `X_+-` for the vacuum York shift on the normalized gauge slice.
- `PROVED_HERE`: `X_+-` is generically nonzero for source-rich independent matter and inverse-Laplacian kernel.
- `REFUTED`: the vacuum-frozen York pull-over is an exact full-coupled one-HDA completion for arbitrary independent matter.
- `PROVED_HERE`: a normalized clock for the full scalar flow requires a matter correction `T_2` satisfying `{T_2,G}=-{T_0,M^(2)}`.
- `PROVED_HERE`: the coupled FP inverse is `M^{-1}=M_0^{-1}-M_0^{-1}(delta M_m)M_0^{-1}+...` on an invertible patch.
- `PROVED_HERE`: in the fixed-coefficient mixed benchmark, the `T_2^+` correction cancels exactly the `Theta_+ D_-` quartic defect generated by `T_0`.
- `PROVED_HERE`: purely vertical matter dependence of the readout contributes to matter variation through `nabla_mu T^{mu}{}_nu`, hence is EOM-proportional by the standard matter Noether identity.
- `CONJECTURE`: the full source-dressed CMC + spatial-harmonic connection closes the complete quartic scalar bracket while preserving own-sheet matter solution spaces.
