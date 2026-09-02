# Quadratic readout jet and mean-curvature safe channel

**Date:** 2026-09-02

This pass analyzes the most general regular preferred-foliation readout near Minkowski at the first order where explicit momentum dependence can matter. It isolates a safe class in which the minus spatial metric depends on the mean curvature `K` but not on the physical TT momentum.

The main result is constructive: dependence on `K` is sufficient to reproduce the homogeneous `H` dependence of the FLRW decks, while it is invisible to TT momentum perturbations and therefore does not directly renormalize the physical graviton kinetic term. By contrast, a generic quadratic dependence on TT momentum makes the graviton kinetic energy matter-pressure dependent and is incompatible with global positivity for arbitrary canonical Klein-Gordon backgrounds.

All important statements use the project status vocabulary.

---

## 1. Setup and linear grading

Work on the preferred foliation around

\[
q_{ij}=\delta_{ij},\qquad \pi^{ij}=0.
\]

Let the composite minus spatial metric be

\[
q^-_{ij}=F_{ij}[q,\pi],
\]

with `F` spatial-Diff equivariant and `C^2` in a local York/slice chart.

At linear order impose the JSG-inspired mixed grading

\[
\boxed{D_qF|_0=\Gamma_J}
\]

with

- gauge/spatial-Diff directions even;
- constrained scalar/Coulomb direction odd;
- radiative TT direction even.

Status: `CONJECTURE` as a field-theoretic completion rule; the corresponding flat projectors and involution properties were previously `PROVED_HERE`.

If the readout is also even under reversal of the oriented extrinsic-curvature momentum at the time-symmetric vacuum,

\[
F[q,-\pi]=F[q,\pi]
\]

after factoring the explicit base PT action, then

\[
\boxed{D_\pi F|_0=0.}
\]

Status: `PROVED_HERE` conditional on this time-reversal parity assumption.

The regular Taylor expansion is therefore

\[
\boxed{
F
=q_0+\Gamma_J h
+\frac12 A[h,h]
+\frac12 B[\pi,\pi]
+O(3),
}
\]

with no bilinear `h-pi` term under the same parity assumption.

Status: `PROVED_HERE`.

---

## 2. Vacuum/matter perturbative consequence

Expand two canonical matter sectors around the zero-field Minkowski vacuum. A matter stress tensor is quadratic in the matter perturbation,

\[
T=O(\epsilon^2),
\]

while `h,pi=O(epsilon)`.

The cubic one-graviton/two-matter vertex therefore depends only on the linear readout `Gamma_J`. The quadratic maps `A` and `B` first enter the action together with matter stress at quartic order.

Hence through the quadratic Hamiltonian and cubic matter-graviton vertex:

1. no explicit momentum-reaction vertex comes from `F`;
2. the TT graviton couples with the common sign because `Gamma_J|_TT=+I`;
3. the constrained scalar/lapse response can carry the Janus odd sign.

Status: `PROVED_HERE` by perturbative order counting.

This is why the previously established healthy quadratic spectrum is not spoiled merely by allowing regular nonlinear momentum dependence beginning at second order.

---

## 3. Matter-background test of the quadratic momentum jet

Now expand the gravitational perturbations around a background with nonzero minus-sector matter stress but with

\[
q=\delta,\qquad \pi=0
\]

for the gravitational background.

Because `D_pi F|_0=0`, the second variation of the minus matter Hamiltonian in a momentum perturbation `delta pi` contains

\[
\boxed{
\delta^2_{\pi}H_m^-
=\left\langle \bar E_-^{ij},\,B_{ij}[\delta\pi,\delta\pi]\right\rangle,
}
\]

where `bar E_-^{ij}` is the matter variation covector conjugate to the spatial metric.

Status: `PROVED_HERE`.

For an isotropic matter background,

\[
\bar E_-^{ij}\propto \bar p_-\,\delta^{ij},
\]

so the physical TT kinetic form receives a correction proportional to

\[
\boxed{
\bar p_-\,\operatorname{tr}B[\delta\pi^{TT},\delta\pi^{TT}].
}
\]

Status: `PROVED_HERE`.

Canonical Klein-Gordon matter can realize arbitrarily large positive and negative isotropic pressure while retaining positive energy density:

\[
\rho=\frac12\dot\phi^2+\frac12m^2\phi^2,
\qquad
p=\frac12\dot\phi^2-\frac12m^2\phi^2.
\]

Status: `PROVED_HERE` for homogeneous KG data.

Therefore, if for some TT momentum mode

\[
\operatorname{tr}B[\delta\pi^{TT},\delta\pi^{TT}]\neq0,
\]

the matter pressure can be chosen with sign and magnitude such that the correction overwhelms the positive GR TT kinetic coefficient and drives it through zero.

Hence global positivity for arbitrary homogeneous KG backgrounds requires

\[
\boxed{
\operatorname{tr}B|_{TT\times TT}=0.
}
\]

Status: `PROVED_HERE` under the stated global-stability requirement.

---

## 4. Stronger anisotropic KG test

At a point, the spatial stress of a canonical scalar has the schematic form

\[
S_{ij}=v_i v_j+\lambda\,\delta_{ij},
\]

where the spatial gradient `v_i`, kinetic term and potential can be varied independently enough to generate arbitrary isotropic pressure and rank-one anisotropic additions.

The linear span of `delta_ij` and `v_i v_j` for arbitrary `v` is all of `Sym^2`.

Status: `PROVED_HERE`.

Let

\[
X_{ij}:=B_{ij}[\delta\pi^{TT},\delta\pi^{TT}].
\]

If `X` has nonzero trace, an arbitrarily large isotropic KG pressure can make `S:X` negative with arbitrarily large magnitude. If `X` is nonzero and traceless, it has eigenvalues of both signs, and a sufficiently large scalar gradient aligned with a negative-eigenvalue direction makes `S:X` arbitrarily negative.

Therefore, for every nonzero `X`, there exists a regular canonical KG background whose stress makes the induced TT kinetic correction negative and arbitrarily large in magnitude.

Status: `PROVED_HERE`.

Consequently, requiring TT kinetic positivity for **all** canonical KG backgrounds forces

\[
\boxed{
B[\pi^{TT},\pi^{TT}]=0
\quad\text{for all }\pi^{TT}.
}
\]

By polarization, the quadratic readout has no `TT x TT` momentum dependence.

Status: `PROVED_HERE` under the global-stability assumption.

This is a scoped no-go: small-matter local stability alone does not force this coefficient to vanish.

---

## 5. Mean curvature is a special momentum variable

The ADM trace momentum is

\[
\pi=q_{ij}\pi^{ij}
=-\frac{\sqrt q}{8\pi G}K
\]

with the standard 3+1 normalization, so

\[
\boxed{K=-8\pi G\,\frac{\pi}{\sqrt q}.}
\]

Status: `KNOWN_THEOREM` / standard ADM identity.

For a TT momentum perturbation,

\[
q_{ij}\delta\pi^{ij}_{TT}=0,
\]

therefore

\[
\boxed{D_\pi K[\delta\pi_{TT}]=0.}
\]

Status: `PROVED_HERE`.

Thus any readout of the form

\[
\boxed{q_- = \mathscr F[q,K]}
\]

is **exactly insensitive to TT momentum variations** at fixed `q`, not merely at linear order.

Status: `PROVED_HERE`.

As a result, matter coupling through such a readout cannot directly alter the physical TT momentum kinetic Hessian through `D_pi F`.

Status: `PROVED_HERE`.

This isolates `K` as a distinguished safe momentum channel.

---

## 6. Why this channel is exactly the one needed by FLRW

For FLRW on the preferred foliation,

\[
K=-3H
\]

up to the sign convention for the normal.

Status: `KNOWN_THEOREM`.

The exact dust and radiation minisuperspace reconstructions derived in the project depend on

\[
(a,\dot a)
\]

or equivalently on

\[
(a,H).
\]

Therefore they can be written schematically as

\[
\boxed{b=\mathscr F_{FLRW}(a,K)}.
\]

Status: `PROVED_HERE` on each separate FLRW branch.

Hence the same momentum dependence that was needed in homogeneous cosmology can live entirely in the trace/mean-curvature sector and need not involve the physical shear/TT momentum at all.

Status: `PROVED_HERE`.

Because `K` is the variable fixed/controlled by the physical foliation condition, this dependence does not introduce a new local canonical pair.

Status: `PROVED_HERE` under the regular second-class `(C_J,chi)` assumption.

---

## 7. Constraint-induced TT-energy dependence

The absence of explicit `pi_TT` dependence in `F` does **not** mean that the minus Coulomb/scalar readout cannot depend on gravitational-wave energy.

On the parent constraint surface, the constrained scalar part of `q` is already an elliptic functional of

\[
\pi_{TT}^2,
\qquad
(\nabla h_{TT})^2,
\qquad
T_{matter},
\]

through the Hamiltonian constraint/York reconstruction.

Status: `KNOWN_THEOREM` + prior `PROVED_HERE` application.

A configuration/mean-curvature readout can therefore reflect this already-reconstructed scalar piece without ever containing an explicit `B[pi_TT,pi_TT]` term off shell.

Status: `PROVED_HERE`.

This provides a clean way to obtain opposite Coulomb response to common TT energy while avoiding direct matter-dependent renormalization of the graviton kinetic term.

Status: `CONJECTURE` as a full nonlinear construction; the mechanism is `PROVED_HERE` at the level of constraint dependence.

---

## 8. Updated candidate class

The preferred-foliation branch is now narrowed to

\[
\boxed{
q_- = \mathscr F[q,K;\,\mathcal Q_{global}]
}
\]

where:

- `q` contains the constrained scalar reconstructed by the parent constraint;
- `K` supplies the safe homogeneous/scalar momentum dependence;
- `mathcal Q_global` denotes the finite Poincare-charge matching data in asymptotically flat sectors;
- no independent `pi_TT` dependence is allowed in the globally stable minimal branch.

Status: `CONJECTURE` as the candidate completion class.

This class:

1. retains the common TT graviton;
2. keeps two local gravitational DOF under the preferred-foliation second-class scalar pair;
3. reproduces the weak-field scalar sign through the linear grading;
4. has enough scalar momentum information to reproduce an FLRW `b(a,H)` relation;
5. avoids the explicit TT-momentum pressure instability proved above.

Status: items 1--5 are `PROVED_HERE` under the stated assumptions; existence of one nonlinear `mathscr F` satisfying all benchmarks simultaneously remains `CONJECTURE`.

---

## 9. Remaining obstruction

The earlier two-era FLRW theorem remains untouched: one regular EOS-independent instantaneous function `b=F(a,H)` cannot reproduce **both** the exact published dust flow and the internally consistent 2021 radiation flow near their common Milne regime.

Status: prior `REFUTED`.

Therefore the safe `F[q,K]` class can survive only if at least one of the following is true:

- the radiative/pressure dynamics is modified relative to the published Janus prescription;
- an additional global/matter-phase selector enters the homogeneous readout;
- the exact published time-of-flight decks are only on-shell phenomenological approximations, not restrictions of the fundamental readout.

Status: `PROVED_HERE` as logical alternatives.

The most conservative minimal route remains to keep dust/weak-field behavior and derive a new universal pressure sector from a regular `F[q,K]` rather than impose the EOS-dependent published radiative transport by hand.

Status: `CONJECTURE`.
