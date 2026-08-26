# Common-sector multiplier no-go — 2026-08-26

## Goal

Test the most direct local implementation of the current common-sector idea:

\[
E_{\rm even}[s,X]=0,
\]

with the even/common metric reconstructed by a differential equation but with no independent Cauchy pair.

The question is whether an ordinary local Lagrange multiplier can impose the driven hyperbolic equation for the common TT sector without reintroducing extra propagating spin-2 data.

The answer for the naive local multiplier implementation is **no**.

---

## 1. Perturbative common equation

Around a background, write

\[
g_\pm
=\bar g\pm\epsilon h+\epsilon^2 k+O(\epsilon^3).
\]

The odd equation at first order has the usual graviton operator

\[
\mathcal E h = \text{relative source},
\]

while the common/even response has the schematic second-order equation

\[
\boxed{
\mathcal E k = J_2[h,h],
}
\]

where \(\mathcal E\) is the linearized Einstein/Fierz–Pauli operator and \(J_2\) is the quadratic source.

After gauge reduction to the physical TT sector,

\[
\mathcal E_{TT}\sim \partial_t^2-\Delta.
\]

The previous ADM analysis established that the right-hand side has a generic TT driven component, even though special waves can make that projection vanish.

---

## 2. Naive local multiplier

Try to impose the reconstruction equation by a symmetric multiplier \(\lambda\):

\[
\boxed{
S_{rec}[k,\lambda;h]
=
\int d^4x\;\lambda\cdot
\big(\mathcal E k-J_2[h,h]\big).
}
\]

Variation with respect to \(\lambda\) gives

\[
\mathcal E k=J_2[h,h].
\]

Because \(\mathcal E\) is formally self-adjoint, variation with respect to \(k\) gives the **adjoint homogeneous equation**

\[
\boxed{
\mathcal E\lambda=0.
}
\]

Thus the multiplier is not algebraically determined. It carries homogeneous wave data.

Status: `PROVED_HERE`.

---

## 3. TT canonical count

The problem is already visible after solving all gauge constraints and retaining one TT component symbolically. The principal part is

\[
S_{rec}^{TT}
\sim
\int d^4x\;\lambda^{TT}
(\partial_t^2-\Delta)k^{TT}.
\]

After one integration by parts in time,

\[
L_{kin}^{TT}\sim-\dot\lambda^{TT}\dot k^{TT}
\]

(up to the overall metric/sign convention).

The velocity Hessian in the variables \((k^{TT},\lambda^{TT})\) has the off-diagonal form

\[
W\propto
\begin{pmatrix}
0&I\\
I&0
\end{pmatrix}
\]

and is non-degenerate on the TT sector.

Therefore no primary constraint removes either variable. For the two TT polarizations, \(k\) and \(\lambda\) together add four propagating configuration components, i.e. two additional massless spin-2 TT sectors.

Status: `PROVED_HERE`.

---

## 4. Explicit ghost diagonalization

Define

\[
u=\frac{k+\lambda}{\sqrt2},
\qquad
v=\frac{k-\lambda}{\sqrt2}.
\]

Using self-adjointness of \(\mathcal E\), modulo boundary terms,

\[
\boxed{
\int \lambda\mathcal E k
=
\frac12\int u\mathcal E u
-
\frac12\int v\mathcal E v.
}
\]

Hence the naive multiplier sector diagonalizes into two copies of the same linearized spin-2 kinetic operator with opposite signs.

The quadratic source couples to

\[
-\lambda J_2
=-\frac{u-v}{\sqrt2}J_2.
\]

So the negative-sign mode is not generically a harmless decoupled spectator once nonlinear interactions are included.

Status: `PROVED_HERE`.

### Consequence

The proposal

> “make the common TT a local hyperbolic reconstruction and remove its homogeneous solutions by an ordinary multiplier”

is not a one-graviton completion. The multiplier itself restores an adjoint hyperbolic sector and an indefinite kinetic direction.

Status: `REFUTED` for the naive local multiplier implementation.

---

## 5. Keeping the equation without the adjoint mode requires boundary information

One may try to impose

\[
\lambda=0
\]

by boundary/initial conditions. Then \(\mathcal E\lambda=0\) keeps \(\lambda=0\), while variation of \(\lambda\) still formally determines \(k\).

However, the driven equation

\[
\mathcal E k=J_2
\]

itself has

\[
k=k_{particular}+k_{hom}.
\]

Removing \(k_{hom}\) requires another choice such as a retarded/advanced/scattering boundary condition.

Therefore the resulting relation

\[
k=G_{ret}J_2[h,h]
\]

is **nonlocal in time**. It is not an ordinary local Markovian phase-space reconstruction.

Status: `PROVED_HERE`.

This is not necessarily fatal to a global/two-sheet/boundary formulation, but it is fatal to the claim that the same construction is a local auxiliary field theory with no extra state variables.

---

## 6. First-order evolution does not solve the count

Suppose instead one rewrites the common reconstruction as a first-order local evolution equation

\[
\dot k=F(k,z)
\]

and imposes it with

\[
S_{rec}=\int dt\;\lambda(\dot k-F).
\]

Then \(\lambda\) is the canonical momentum conjugate to \(k\). The pair \((k,\lambda)\) is one additional canonical pair per component.

Thus reducing the differential order removes the explicit doubled-ghost diagonalization but **still adds a new local phase-space pair**.

Status: `PROVED_HERE`.

To add zero new pairs, both the auxiliary configuration and its momentum must be fixed by second-class constraints as functions of the original parent state.

---

## 7. Correct local target: an invariant phase-space graph

Let \(z\) denote the original one-graviton parent phase-space variable and \(w\) the would-be common-sector phase-space variable (configuration plus its velocity/momentum).

Suppose the linearized parent and common dynamics are

\[
\dot z=A z+O(z^2),
\]

\[
\dot w=B w+S_2(z,z)+O(z^3,wz).
\]

A genuine **local Markovian one-phase-space reconstruction** requires an invariant graph

\[
\boxed{
w=F_2(z,z)+O(z^3),
}
\]

with no independent initial data for \(w\).

Differentiating the graph along the parent flow gives the quadratic homological equation

\[
\boxed{
F_2(Az,z)+F_2(z,Az)-B F_2(z,z)=S_2(z,z).
}
\]

Equivalently,

\[
\boxed{
\mathcal L_{A,B}F_2=S_2.
}
\]

This equation is a **necessary and sufficient condition at quadratic order** for the existence of an instantaneous bilinear invariant graph within the chosen function class.

Status: `PROVED_HERE`.

---

## 8. Fourier/resonance form of the next test

For linear wave modes with frequencies \(\sigma\omega_{\mathbf k}\), the homological operator acts schematically with denominator

\[
\boxed{
\sigma_1\omega_{\mathbf k_1}
+\sigma_2\omega_{\mathbf k_2}
-\sigma\omega_{\mathbf k_1+\mathbf k_2}.
}
\]

At a resonance where this vanishes, an instantaneous bounded bilinear reconstruction exists only if the corresponding projection of the quadratic source also vanishes (or is pure gauge/constraint).

Therefore the next decisive calculation is **not** another guessed midpoint equation. It is the resonant-cohomology test of the actual GR quadratic TT source.

Status: `PROVED_HERE` as the criterion; whether GR passes is `OPEN`.

### Caution from a simple exact check

For a single plus-polarized plane-wave ansatz

\[
h_{xx}=f(t,z),
\qquad
h_{yy}=-f(t,z),
\]

satisfying the linear wave equation, a direct second-order Einstein-tensor expansion gives

\[
G^{(2)}_{xx}-G^{(2)}_{yy}=0.
\]

So one collinear plane wave is **not** a valid counterexample for the TT resonance test. The next calculation must use a genuinely generic pair of wave modes (different directions and/or polarizations) and perform the TT projection before judging resonance.

Status: `PROVED_HERE` for this benchmark calculation.

---

## 9. Updated architecture after this no-go

The local one-phase-space options are now sharply constrained.

### Rejected

- algebraic metric-only conjugation;
- uniquely eliminable algebraic soldering;
- mean-connection midpoint;
- ordinary local multiplier enforcing a hyperbolic common equation;
- first-order auxiliary evolution treated as an independent local canonical system.

### Still viable in principle

1. **Invariant phase-space graph:**
   \[
   (k,\pi_k)=F(q,p,\partial q,\ldots)
   \]
   fixed by second-class constraints and preserved by the one parent Hamiltonian.
2. **Spatially elliptic/nonlocal-on-slice reconstruction:** no second time evolution, but possibly inverse spatial operators.
3. **Global/boundary reconstruction:** retarded/advanced/scattering/deck data select the particular common solution.
4. **Topological/degenerate auxiliary structure:** no local propagating pair, yet enough structure to define the conjugation.

The most local surviving option is (1). Its first nontrivial existence condition is the homological equation above.

---

## 10. Immediate next calculation

Take two generic linear TT plane-wave modes of GR,

\[
h^{(1)}=h_1+h_2,
\]

with independent directions/polarizations. Compute the quadratic TT projection of

\[
S_2=-G^{(2)}[h^{(1)},h^{(1)}]
\]

at momentum \(\mathbf k_1+\mathbf k_2\), and test it on the resonance surface

\[
\sigma_1|\mathbf k_1|+\sigma_2|\mathbf k_2|
=\sigma|\mathbf k_1+\mathbf k_2|.
\]

- If the resonant TT source is nonzero, a time-independent local bilinear invariant graph does not exist: this would be a strong no-go for local Markovian reconstruction.
- If it vanishes identically by the GR cubic/gauge structure, the local invariant-graph route survives to 2PM and the non-resonant kernel \(F_2\) should be constructed explicitly.

This is now the highest-value classical calculation.
