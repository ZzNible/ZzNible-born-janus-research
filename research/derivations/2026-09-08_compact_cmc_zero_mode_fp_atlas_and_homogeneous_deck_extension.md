# Compact CMC zero-mode FP atlas and homogeneous anti-symplectic deck extension

**Date:** 2026-09-08

## Purpose

Nearly all previous reference-leaf calculations deliberately worked on a regular nonzero-spatial-mode patch because the flat York operator contains `Delta^{-1}`.  This leaves a structurally important hole: Janus cosmology is dominated by homogeneous modes, while the current local completion had not yet shown that its gauge-even / physical-odd readout grading can be extended through the scalar zero mode without introducing another gravitational pair.

This note addresses that hole for **compact CMC cosmological slices**.  The result is positive but local:

1. the scalar FP operator admits an exact constant/nonconstant block decomposition;
2. if the nonzero-mode block and one scalar Schur complement are invertible, the full scalar FP inverse exists, including the homogeneous lapse mode;
3. on homogeneous flat FLRW the scalar Schur complement reduces to
   \[
   m_0=\frac{3\kappa}{2}(\rho+p),
   \]
   so the CMC clock is regular for ordinary non-vacuum fluids with `rho+p != 0` and fails for a pure `w=-1` source;
4. a volume clock is complementary and is regular whenever `H != 0`, covering de Sitter-type CMC degeneracy;
5. the reduced homogeneous gravitational pair admits the same local anti-symplectic grading `Q_0 odd / P_0 even` as the inhomogeneous physical modes;
6. this gives the Janus linear source sign on a homogeneous physical tangent **without** imposing an exact reciprocal FLRW relation such as `a_- a_+ = const`.

The exact Minkowski/static stabilizer and asymptotic-boundary charge sectors remain separate global problems.

---

## 1. Scope and boundary convention

Take a compact spatial slice `Sigma` without boundary, or a periodic box used as a cosmological regulator.  Constant lapse is then part of the parent scalar gauge descriptor rather than an asymptotic time-translation charge.

Status: setup / boundary convention.

This distinction is essential.  On an asymptotically flat slice a lapse approaching a nonzero constant at infinity generates an asymptotic symmetry with an ADM boundary term; it must not automatically be inserted into the bulk FP gauge projector.

Status: `KNOWN_THEOREM` in ADM Hamiltonian gravity.

Therefore all zero-mode inversion statements below are **compact/periodic cosmological statements** unless explicitly noted otherwise.

---

## 2. Coupled York FP operator with the project normalization

Use

\[
C[N]=\int_\Sigma d^3x\,N(\mathcal C_G+\kappa\mathcal C_m),
\qquad
\kappa=16\pi G.
\]

On a CMC/maximal gauge patch, divide the previously derived density-valued York FP operator by `sqrt(q)` and write

\[
\boxed{
\widehat{\mathcal M}_Y
=-2D^2+U(x),
}
\]

with

\[
\boxed{
U(x)
=2K_{ij}K^{ij}+\frac\kappa2(\rho+S).
}
\]

Status: previous `PROVED_HERE`, with the project `kappa` normalization restored explicitly.

For canonical KG,

\[
\rho+S
=2\left[\left(\frac{\pi_\phi}{\sqrt q}\right)^2-V(\phi)\right].
\]

Status: previous `PROVED_HERE`.

---

## 3. Constant/nonconstant decomposition

Define the volume

\[
\boxed{V:=\int_\Sigma\sqrt q\,d^3x}
\]

and the normalized average

\[
\boxed{
\langle f\rangle
:=\frac1V\int_\Sigma\sqrt q\,f\,d^3x.
}
\]

Let

\[
P_0f:=\langle f\rangle,
\qquad
P_\perp:=I-P_0.
\]

Status: definition.

Then

\[
L^2(\Sigma)=\operatorname{Ran}P_0\oplus\operatorname{Ran}P_\perp
\]

with the first summand one-dimensional on a connected compact slice.

Status: `KNOWN_THEOREM`.

Write the scalar FP operator in blocks,

\[
\boxed{
\widehat{\mathcal M}_Y
=\begin{pmatrix}
M_{00}&M_{0\perp}\\
M_{\perp0}&M_{\perp\perp}
\end{pmatrix}
}
\]

relative to this decomposition.

Status: definition.

Because the integral of a Laplacian vanishes on a compact boundaryless slice,

\[
\langle D^2f\rangle=0.
\]

Status: `KNOWN_THEOREM` / divergence theorem.

Let

\[
U_\perp:=U-\langle U\rangle.
\]

For a constant scalar `c`,

\[
\boxed{
M_{00}c=\langle U\rangle c,
\qquad
M_{\perp0}c=U_\perp c.
}
\]

Status: `PROVED_HERE`.

For a zero-mean scalar `f`,

\[
\boxed{
M_{0\perp}f=\langle Uf\rangle,
\qquad
M_{\perp\perp}f=P_\perp(-2D^2+U)f.
}
\]

Status: `PROVED_HERE`.

---

## 4. Exact zero-mode Schur complement

Assume

\[
\boxed{M_{\perp\perp}^{-1}\text{ exists on the zero-mean subspace}.}
\]

Status: regular nonzero-mode FP-patch assumption.

The full scalar FP operator is invertible iff its one-dimensional Schur complement is nonzero,

\[
\boxed{
m_0
:=M_{00}-M_{0\perp}M_{\perp\perp}^{-1}M_{\perp0}\ne0.
}
\]

Status: `KNOWN_THEOREM` / block-operator Schur complement under the stated domain assumptions.

Using Section 3,

\[
\boxed{
 m_0
=\langle U\rangle
-\left\langle
U_\perp,
M_{\perp\perp}^{-1}U_\perp
\right\rangle.
}
\]

Status: `PROVED_HERE`.

Thus failure of the bare Laplacian inverse on constants is **not** by itself an obstruction to a full coupled York FP inverse.  The source/extrinsic-curvature potential `U` lifts the constant mode generically.

Therefore

\[
\boxed{
\texttt{REFUTED: the appearance of }\Delta^{-1}\texttt{ in the flat nonzero-mode clock automatically makes the homogeneous scalar gauge direction noninvertible on every cosmological background.}
}
\]

Status: `REFUTED` in the compact regular CMC class.

---

## 5. Homogeneous background simplification

On an exactly homogeneous slice,

\[
U(x)=U_0=\text{constant}.
\]

Then

\[
U_\perp=0,
\]

so the off-diagonal blocks vanish and

\[
\boxed{m_0=U_0.}
\]

Status: `PROVED_HERE`.

Consequently the constant lapse mode is CMC-FP regular iff

\[
\boxed{
2K_{ij}K^{ij}+\frac\kappa2(\rho+S)\ne0.
}
\]

Status: `PROVED_HERE` on the homogeneous compact patch.

---

## 6. Flat FLRW zero-mode formula

Take

\[
q_{ij}=a^2(t)\gamma_{ij},
\qquad
K_{ij}=Hq_{ij},
\qquad
K=3H,
\]

with spatially flat `gamma_ij` and a perfect-fluid stress

\[
S=3p.
\]

Status: homogeneous benchmark definition.

Then

\[
K_{ij}K^{ij}=3H^2,
\]

so

\[
U_0=6H^2+\frac\kappa2(\rho+3p).
\]

Status: `PROVED_HERE`.

The time-symmetric-sign-convention Hamiltonian constraint is

\[
R+K^2-K_{ij}K^{ij}=\kappa\rho.
\]

Status: `KNOWN_THEOREM` in the project ADM convention.

For spatially flat FLRW,

\[
R=0,
\qquad
K^2-K_{ij}K^{ij}=6H^2,
\]

therefore

\[
\boxed{6H^2=\kappa\rho.}
\]

Status: `PROVED_HERE` / standard Friedmann constraint in the displayed normalization.

Substitution gives the exact homogeneous CMC-FP zero-mode coefficient

\[
\boxed{
 m_0
=\frac{3\kappa}{2}(\rho+p).
}
\]

Status: `PROVED_HERE`.

For an equation of state `p=w rho`,

\[
\boxed{
m_0=\frac{3\kappa}{2}(1+w)\rho.}
\]

Status: `PROVED_HERE`.

Hence ordinary dust/radiation-type homogeneous backgrounds with positive density are CMC-zero-mode regular, while a pure `w=-1` source makes this clock degenerate.

Status: `PROVED_HERE` as the direct implication of the formula; no claim is made about exotic/Janus effective-fluid signs.

The `w=-1` degeneracy is geometrically natural: the CMC value is unchanged along the corresponding homogeneous de Sitter evolution, so CMC alone cannot select the global time translation along that family.

Status: `PROVED_HERE` as interpretation of the gauge degeneracy.

---

## 7. Complementary volume clock

The total spatial volume satisfies, for a normal deformation with lapse `N`,

\[
\boxed{
\{V,C[N]\}
=\int_\Sigma N\sqrt q\,K\,d^3x
}
\]

up to the vanishing spatial-divergence contribution on the compact slice.

Status: `PROVED_HERE` from `dot q_ij=2NK_ij+L_{\vec N}q_ij` in the fixed ADM convention.

On homogeneous FLRW with constant lapse,

\[
\boxed{
\{V,C[N_0]\}=3HVN_0.
}
\]

Status: `PROVED_HERE`.

Thus a local volume-time gauge is regular whenever

\[
\boxed{H\ne0.}
\]

Status: `PROVED_HERE`.

In particular a de Sitter-type background for which the CMC clock has `m_0=0` still has a regular volume clock in an expanding or contracting patch.

Status: `PROVED_HERE`.

Conversely, near a turning point `H=0`, the CMC clock may remain regular when `m_0 != 0`.

Therefore CMC and volume clocks form a natural **two-chart global-time atlas** over a broad homogeneous cosmological domain.

Status: `PROVED_HERE` locally; global coverage of every possible background is `OPEN`.

---

## 8. Exact static Minkowski stabilizer

For flat vacuum on a compact torus,

\[
H=0,
\qquad
\rho=p=0,
\]

so

\[
\boxed{m_0=0,
\qquad
\{V,C[1]\}=0.}
\]

Status: `PROVED_HERE`.

At the exact flat-vacuum point, the constant-lapse Hamiltonian vector field vanishes on the homogeneous canonical data: it is a stabilizer/isotropy direction of that background.

Status: `PROVED_HERE` by the ADM evolution equations with constant lapse, `q=delta`, `pi=0`.

Thus no phase-space gauge condition can provide a regular local coordinate along a group orbit whose tangent itself vanishes at that point.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: the exact Minkowski constant-lapse FP zero necessarily signals an extra physical scalar degree of freedom.}
}
\]

It signals isotropy of the gauge action.  A quotient by the stabilizer or a different nearby background is required.

Status: `PROVED_HERE` / standard slice-theorem interpretation.

This does not solve asymptotic ADM-time charges; that is a distinct boundary problem.

---

## 9. Homogeneous canonical volume pair

On the pure homogeneous conformal sector define

\[
P:=\int_\Sigma p\,d^3x,
\qquad
p:=q_{ij}\pi^{ij}.
\]

For a homogeneous conformal variation,

\[
\delta q_{ij}=2\delta\sigma\,q_{ij},
\qquad
\delta V=3V\delta\sigma.
\]

Status: `PROVED_HERE`.

The ADM symplectic potential restricted to this sector is

\[
\int\pi^{ij}\delta q_{ij}
=2P\delta\sigma
=\frac{2P}{3V}\delta V.
\]

Hence

\[
\boxed{
P_V:=\frac{2P}{3V}
}
\]

is canonically conjugate to `V` in the homogeneous minisuperspace sector:

\[
\boxed{\Theta_{hom}=P_V\,\delta V.}
\]

Status: `PROVED_HERE`.

For FLRW,

\[
p=-2\sqrt q\,K=-6H\sqrt q,
\]

so

\[
P=-6HV
\]

and

\[
\boxed{P_V=-4H.}
\]

Status: `PROVED_HERE` in the project convention.

Now define a logarithmic homogeneous coordinate around a reference volume `V_*`,

\[
\boxed{
Q_0:=\frac13\log\frac{V}{V_*},
\qquad
P_0:=3VP_V=2P.
}
\]

Then

\[
\boxed{\Theta_{hom}=P_0\,\delta Q_0.}
\]

Status: `PROVED_HERE`.

Thus `(Q_0,P_0)` is an explicit homogeneous canonical pair contained in the **single existing gravitational phase space**; no new field has been introduced.

---

## 10. Homogeneous anti-symplectic deck

Define the reduced homogeneous deck by

\[
\boxed{
j_0(Q_0,P_0)=(-Q_0,+P_0).}
\]

Then

\[
\boxed{j_0^*(dP_0\wedge dQ_0)=-dP_0\wedge dQ_0.}
\]

Status: `PROVED_HERE`.

This is the exact same local anti-symplectic grading already used for every other physical canonical block:

\[
Q\text{ odd},
\qquad
P\text{ even}.
\]

Status: `PROVED_HERE`.

A full local lift including the global gauge coordinate has the same canonical form as before,

\[
\boxed{
\mathcal J_{0,global}
(T_0,\Pi_0;Q_0,P_0)
=(T_0,-\Pi_0;-Q_0,+P_0),
}
\]

where `T_0` is supplied by whichever regular global-time chart (CMC, volume, or another declared clock) is active.

Status: `PROVED_HERE` algebraically, conditional on existence of the chosen regular global gauge chart.

The global gauge-orbit tangent is even while the homogeneous reduced physical tangent is odd.

Status: `PROVED_HERE`.

---

## 11. Homogeneous Janus source sign without reciprocal FLRW

Let the homogeneous physical metric readouts be reconstructed from the single reduced coordinate by

\[
\boxed{
g_+(Q_0)=\mathcal E_0(Q_0),
\qquad
g_-(Q_0)=\mathcal E_0(-Q_0).}
\]

Status: local construction / same architecture as the inhomogeneous sector.

At the common point,

\[
\boxed{
Dg_-|_{Q_0=0}
=-Dg_+|_{Q_0=0}
}
\]

on the homogeneous physical tangent.

Status: `PROVED_HERE`.

For any on-shell homogeneous source covector whose gauge component vanishes by the parent diffeomorphism identity, the chain rule therefore gives the same linear parent source difference

\[
\boxed{T_+-T_-}
\]

for the physical homogeneous gravitational coordinate.

Status: `PROVED_HERE` on the regular compact gauge patch, using the previously proved source-reflection theorem.

Crucially, this local deck does **not** require an exact nonlinear relation

\[
a_-a_+=\text{constant}.
\]

To see this, let the physical logarithmic scale readout have Taylor series

\[
\boxed{
\alpha_\pm(Q_0)
=\bar\alpha
\pm a_1Q_0
+a_2Q_0^2
\pm a_3Q_0^3+\cdots.
}
\]

Then

\[
\alpha_++\alpha_-
=2\bar\alpha+2a_2Q_0^2+2a_4Q_0^4+\cdots,
\]

which is generically not constant.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: extending the anti-symplectic deck to the homogeneous physical mode forces the previously excluded exact reciprocal-FLRW branch.}
}
\]

It forces only the **odd first physical tangent**; common even nonlinear reconstruction terms remain available and are in fact required by the constraint geometry.

Status: `REFUTED` / `PROVED_HERE` local Taylor statement.

---

## 12. What this closes and what it does not

The previous blanket item

> `boundary/zero modes: OPEN`

must now be split.

### Closed locally

For compact/periodic cosmological slices on a regular CMC-or-volume atlas:

\[
\boxed{
\text{homogeneous scalar gauge mode + homogeneous physical deck}
}
\]

has a consistent one-phase-space local construction.

Status: `PROVED_HERE`.

There is no need to add a second gravitational canonical pair merely to handle the scalar zero mode.

Status: `PROVED_HERE`.

### Still open

- asymptotically flat constant-lapse/boundary-charge sector;
- exact stabilizer points and global quotient smoothness;
- global Gribov/CMC existence and chart transitions;
- noncompact FLRW infrared limit from the periodic regulator;
- the **dynamical** homogeneous Born--Janus parent Hamiltonian beyond the local source-sign/readout construction;
- matching the finite-amplitude Janus FLRW equations rather than only their local grading.

Statuses: `OPEN`.

---

## 13. Next homogeneous falsifier

The next homogeneous calculation should no longer ask whether `Delta^{-1}` exists on constants.  That issue is resolved by the FP block/clock atlas above.

The sharp question is instead:

> after using the full homogeneous gauge chart and one canonical volume pair `(Q_0,P_0)`, can the same parent scalar constraint generate two reconstructed FLRW metrics whose first physical source response is opposite and whose finite-amplitude reduced equations reproduce the desired Janus homogeneous branch **without** violating the one-pair Hamiltonian constraint or forcing the excluded reciprocal branch?

Status: `OPEN`.

A minimal benchmark is to write the homogeneous parent constraint as

\[
\boxed{
C_{hom}(Q_0,P_0;\psi_+,\psi_-)=0
}
\]

with

\[
g_\pm=\mathcal E_0(\pm Q_0),
\]

then derive the two own-sheet Hubble readouts by chain rule and compare their weak-field/finite-amplitude equations with the published Janus FLRW equations, keeping `SOURCE_JANUS` and our completion terms strictly separated.

Status: `OPEN` / next benchmark.

This is now more directly relevant to Janus phenomenology than another nonzero-mode FP inversion test.

---

## Claim-status summary

- `KNOWN_THEOREM`: compact scalar functions split into constant plus zero-mean sectors; block-operator invertibility is controlled by the Schur complement when the zero-mean block is invertible.
- `PROVED_HERE`: for `M_Y/sqrt(q)=-2D^2+U`, the exact homogeneous Schur scalar is `m_0=<U>-<U_perp,M_perp^-1 U_perp>`.
- `REFUTED`: the bare failure of `Delta^-1` on constants is automatically a cosmological zero-mode no-go.
- `PROVED_HERE`: on homogeneous flat FLRW, `m_0=(3 kappa/2)(rho+p)` in the project normalization.
- `PROVED_HERE`: CMC time is regular for `m_0 != 0`; volume time is regular for `H != 0`, giving a complementary two-clock local atlas.
- `PROVED_HERE`: exact flat vacuum has a constant-lapse stabilizer; its FP zero does not imply an extra physical scalar DOF.
- `PROVED_HERE`: the existing homogeneous ADM sector contains the canonical pair `Q_0=(1/3)log(V/V_*)`, `P_0=2 int p`, with no new gravitational field.
- `PROVED_HERE`: `j_0(Q_0,P_0)=(-Q_0,+P_0)` is anti-symplectic and extends the project's physical grading to the homogeneous mode on a regular compact gauge patch.
- `PROVED_HERE`: the homogeneous physical source tangent is opposite between `g_+` and `g_-`, giving the linear `T_+-T_-` chain-rule sign locally.
- `REFUTED`: homogeneous anti-symplectic grading forces an exact reciprocal-FLRW relation; generic even reconstruction jets prevent that implication.
- `OPEN`: asymptotic boundary charges, global stabilizer/Gribov structure, noncompact IR limit, finite-amplitude homogeneous parent constraint, and direct comparison with the published Janus FLRW branch.
