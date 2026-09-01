# Quadratic Dirac test and corrected preferred-foliation lapse

**Date:** 2026-09-01

This pass performs the promised scalar/vector/TT quadratic test around Minkowski with two Klein-Gordon sectors and corrects two points from the previous preferred-foliation sketch.

The main results are:

1. the exact exponential choice `N_+=e^alpha`, `N_-=e^{-alpha}` does **not** preserve a scalar constraint if the same `alpha` is meant to be the canonical multiplier; it generically makes `alpha` auxiliary and changes the constraint rank;
2. a corrected bounded relative-lapse parameterization `N_+=1+tanh(alpha)`, `N_-=1-tanh(alpha)` keeps both physical lapses positive **and** leaves `alpha` multiplying one alpha-independent scalar constraint;
3. with maximal/CMC foliation, the scalar constraint and foliation condition form an elliptic second-class pair around Minkowski, eliminating the gravitational scalar while the momentum constraints eliminate the vector sector;
4. the reduced quadratic Hamiltonian contains only the usual positive GR TT graviton plus two positive free KG Hamiltonians;
5. when the spatial constrained scalar readout is also odd, the weak-field lapse-fixing operator contains a **sum** of the two `(rho+S)` sectors, while its source is their difference. This corrects the previous provisional sign assignment;
6. the common-TT JSG branch necessarily changes the published Janus full-tensor source law in the radiative sector: same-sign matter plus an even TT readout gives a **sum** of TT stresses, not a difference.

All statuses use the project vocabulary.

---

## 1. Exact exponential lapse as a multiplier is not viable

Consider the direct nonlinear ansatz

\[
N_+=e^\alpha,
\qquad
N_-=e^{-\alpha},
\]

with the parent gravitational lapse taken to be `e^alpha` so that the linear alpha variation produces the desired Janus source sign.

The lapse-dependent Hamiltonian has the schematic form

\[
H(\alpha)=e^\alpha A+e^{-\alpha}B,
\]

where

\[
A=\mathcal H_G+\mathcal H_+,
\qquad
B=\mathcal H_-.
\]

Variation gives

\[
\boxed{
C_\alpha=e^\alpha A-e^{-\alpha}B=0.
}
\]

But

\[
\partial_\alpha C_\alpha
=e^\alpha A+e^{-\alpha}B.
\]

On `C_alpha=0`, generically

\[
\partial_\alpha C_\alpha
=2e^{-\alpha}B
\neq0.
\]

Thus `C_alpha=0` locally solves for `alpha`; it is not an alpha-independent scalar constraint on the gravitational/matter phase variables.

In an extended Dirac treatment, `p_alpha` and `C_alpha` therefore form a second-class pair which removes the auxiliary `(alpha,p_alpha)` pair but does not remove a gravitational scalar canonical pair.

**Status:** `PROVED_HERE` under regularity.

Therefore the previous claim that exact `N_+N_-=1` can be used directly as the canonical preferred-foliation scalar multiplier is

\[
\boxed{\texttt{REFUTED}}.
\]

This does **not** refute the exponential relation as a kinematic parametrization; it refutes using the same nonlinear alpha directly as the unique multiplier that must impose the Janus scalar constraint.

---

## 2. Corrected positive relative-lapse parametrization

Let

\[
f(\alpha)=\tanh\alpha,
\]

and define

\[
\boxed{
N_+=1+f(\alpha),
\qquad
N_-=1-f(\alpha),
\qquad
N_G=1+f(\alpha).
}
\]

Both physical matter lapses are strictly positive for finite alpha.

Moreover

\[
\frac{N_+}{N_-}
=\frac{1+\tanh\alpha}{1-\tanh\alpha}
=e^{2\alpha}.
\]

Thus alpha remains an exact logarithmic **relative** lapse even though `N_+N_-` is no longer fixed to one.

**Status:** `PROVED_HERE`.

Because ADM and minimally coupled matter Hamiltonians are linear in their lapse arguments, the total Hamiltonian decomposes exactly as

\[
\boxed{
H=H_0+C_J[f(\alpha)]+H_i[\beta^i]+\chi[\mu],
}
\]

where schematically

\[
H_0=H_G[1]+H_+[1]+H_-[1],
\]

and

\[
\boxed{
C_J=\mathcal H_G+\mathcal H_+-\mathcal H_-.
}
\]

Variation in alpha gives

\[
\operatorname{sech}^2\alpha\,C_J=0,
\]

hence exactly

\[
\boxed{C_J=0.}
\]

**Status:** `PROVED_HERE`.

More generally any smooth `f(alpha)` with `f' != 0` and the affine lapse pair `N_\pm=1\pm f` has this property. `tanh` is useful because it preserves lapse positivity.

---

## 3. Linear gravitational scalar/vector/TT decomposition

Around Minkowski,

\[
q_{ij}=\delta_{ij}+h_{ij},
\qquad
\pi^{ij}=0+p^{ij}.
\]

Use the standard spatial SVT/York decomposition. After quotienting spatial diffeomorphisms, the gravitational data split into:

- one constrained scalar configuration/momentum pair;
- no physical vector pair;
- one TT canonical pair `(h_TT,p_TT)` carrying two local configuration DOF.

**Status:** `KNOWN_THEOREM`.

Choose maximal slicing for the local benchmark,

\[
\boxed{\chi=K\approx0.}
\]

At linear order

\[
\chi^{(1)}\propto \operatorname{tr}p.
\]

The matter KG stress starts at quadratic order around the zero-field vacuum, so the linear Janus scalar constraint is simply

\[
\boxed{C_J^{(1)}=\mathcal H_G^{(1)}.}
\]

For a scalar spatial metric perturbation

\[
h_{ij}=2\psi\,\delta_{ij}
\]

one has

\[
R^{(1)}=-4\Delta\psi.
\]

**Status:** `PROVED_HERE`.

The linear Dirac matrix is

\[
\boxed{
\Delta_\chi(x,y)
=\{\chi^{(1)}(x),C_J^{(1)}(y)\}
\propto -\Delta\,\delta(x-y).
}
\]

**Status:** `PROVED_HERE` (equivalently the standard maximal-slicing lapse operator around flat space).

For nonzero Fourier momentum it is invertible. On asymptotically flat data, the remaining harmonic zero mode is fixed by the lapse normalization at infinity.

Therefore `(C_J,chi)` is a regular second-class scalar pair in a perturbative neighbourhood of Minkowski.

**Status:** `PROVED_HERE` locally.

The three momentum constraints remain first-class under spatial Diff and remove the gravitational vector sector.

**Status:** `PROVED_HERE` assuming the leafwise readouts are spatial-Diff equivariant.

The local gravitational DOF count is consequently

\[
\boxed{
\frac{12-2\times3-2}{2}=2.
}
\]

**Status:** `PROVED_HERE`.

---

## 4. Two Klein-Gordon sectors at quadratic order

For each sector sigma = plus/minus, expand around

\[
\phi_\sigma=0,
\qquad
p_\sigma=0.
\]

Because the KG stress tensor is quadratic in the KG perturbation, the metric-matter couplings begin at cubic order in the joint perturbative counting.

Thus the quadratic matter Hamiltonians are simply

\[
\boxed{
H^{(2)}_{KG,\sigma}
=\frac12\int d^3x
\left[
 p_\sigma^2
 +(\nabla\phi_\sigma)^2
 +m_\sigma^2\phi_\sigma^2
\right].
}
\]

Both have the same positive sign.

**Status:** `PROVED_HERE`.

At this order the matter fields do not enter the linear Dirac matrix, so the KG canonical brackets are unchanged by the scalar gravitational reduction.

**Status:** `PROVED_HERE`.

---

## 5. Reduced quadratic Hamiltonian

The scalar gravitational pair is removed by `(C_J,chi)`, and the vector pieces by the spatial momentum constraints.

For the TT variables, at the flat background

\[
\{h^{TT},C_J^{(1)}\}=0,
\qquad
\{h^{TT},\chi^{(1)}\}=0,
\]

and similarly for `p_TT`.

Hence their Dirac bracket equals their ordinary GR Poisson bracket at leading order:

\[
\boxed{
\{h^{TT}_{ij}(x),p^{TT}_{kl}(y)\}_D
=\{h^{TT}_{ij}(x),p^{TT}_{kl}(y)\}.
}
\]

**Status:** `PROVED_HERE`.

The reduced quadratic Hamiltonian is therefore

\[
\boxed{
H^{(2)}_{red}
=H^{(2)}_{GR,TT}
+H^{(2)}_{KG,+}
+H^{(2)}_{KG,-},
}
\]

with

\[
H^{(2)}_{GR,TT}
=\int d^3x
\left[
16\pi G\,p^{TT}_{ij}p_{TT}^{ij}
+\frac{1}{64\pi G}
\partial_kh^{TT}_{ij}\partial^kh_{TT}^{ij}
\right]
\]

in standard ADM normalization.

**Status:** `KNOWN_THEOREM` for the GR TT Hamiltonian + `PROVED_HERE` for its survival under this reduction.

Therefore the preferred-foliation branch has, around the flat zero-matter vacuum:

\[
\boxed{
2\ \text{gravitational DOF},
\qquad
\text{no linear gravitational scalar mode},
\qquad
\text{no TT ghost},
\qquad
\text{two healthy KG sectors}.
}
\]

**Status:** `PROVED_HERE` locally/quadratically.

This is not yet a nonlinear stability theorem.

---

## 6. Linear scalar readout and Janus Newtonian limit

Choose spatial gauge so that the constrained scalar metric is represented by

\[
q^{(+)}_{ij}=(1+2\psi)\delta_{ij},
\]

and impose the JSG-inspired leafwise scalar reflection

\[
\boxed{
q^{(-)}_{ij}=(1-2\psi)\delta_{ij}
}
\]

while the homogeneous TT perturbation is common.

At weak field let

\[
f(\alpha)=n+O(n^3).
\]

Then

\[
N_+=1+n,
\qquad
N_-=1-n.
\]

The scalar constraint gives

\[
-4\Delta\psi
=16\pi G(\rho_+-\rho_-),
\]

or

\[
\boxed{
\Delta\psi=-4\pi G(\rho_+-\rho_-).
}
\]

**Status:** `PROVED_HERE` in the linear weak-field branch.

For slowly moving matter, maximal-slicing preservation gives at leading order

\[
\boxed{
\Delta n=4\pi G(\rho_+-\rho_-),
}
\]

so with asymptotically vanishing perturbations

\[
\boxed{\psi=-n.}
\]

**Status:** `PROVED_HERE`.

Thus

\[
g^{(+)}_{00}=-(1+2n),
\qquad
q^{(+)}_{ij}=(1-2n)\delta_{ij},
\]

while

\[
g^{(-)}_{00}=-(1-2n),
\qquad
q^{(-)}_{ij}=(1+2n)\delta_{ij}.
\]

A slow test particle therefore has

\[
\boxed{
\mathbf a_+=-\nabla n,
\qquad
\mathbf a_-=+\nabla n.
}
\]

**Status:** `PROVED_HERE`.

---

## 7. Corrected lapse-fixing operator: source difference, potential sum

The previous provisional note treated the matter contribution to the lapse-fixing operator as a difference. That is incorrect once the **spatial constrained scalar readout is also odd**.

Let

\[
\Sigma_\sigma:=\rho_\sigma+S_\sigma,
\]

where `S` is the spatial stress trace in the corresponding physical metric.

At linear order in the gravitational potentials but allowing the matter source in the maximal-slicing equation, the plus sector contributes with spatial Jacobian `+1`, while the minus sector contributes with spatial Jacobian `-1`.

Because its physical lapse is `1-n`, the weak-field `K`-preservation equation has the structure

\[
0=-\Delta n
+4\pi G\left[
(1+n)\Sigma_+
-(1-n)\Sigma_-
\right].
\]

Therefore

\[
\boxed{
\left[-\Delta
+4\pi G(\Sigma_++\Sigma_-)
\right]n
=-4\pi G(\Sigma_+-\Sigma_-)
}
\]

up to the overall ADM sign convention for `K`.

**Status:** `PROVED_HERE` at this weak-field scalar-readout order.

This has two important consequences:

1. the **source** for the relative lapse remains the Janus difference;
2. the potential controlling invertibility of the Dirac/lapse operator contains the **sum** of the two matter sectors, not the Janus difference.

Thus the earlier suggestion that a large minus density necessarily drives the lapse operator negative merely because of its Janus sign is

\[
\boxed{\texttt{REFUTED}}.
\]

For pressureless matter, `Sigma=rho>=0`, so the matter contribution to the elliptic operator is nonnegative.

For a canonical KG field on flat space,

\[
\boxed{
\rho+S=2\dot\phi^2-m^2\phi^2,
}
\]

so universal positivity still does not follow for arbitrary KG configurations. Nevertheless invertibility of `-Delta` persists for sufficiently small perturbations on standard weighted/asymptotically-flat function spaces.

**Status:** `PROVED_HERE` locally; global invertibility remains `CONJECTURE`.

---

## 8. Perturbative persistence of the two-DOF count

Let

\[
\Delta_\chi=-\Delta+V[q,\pi,\phi_\pm,p_\pm]
\]

be the exact scalar Dirac operator in the candidate theory.

At Minkowski, `V=0` and `-Delta` is invertible after fixing the standard boundary/zero-mode condition. For sufficiently small perturbations in a function space where `V` is a relatively bounded small perturbation, invertibility is open.

Hence the second-class pair and the two-gravitational-DOF count persist in an open perturbative neighbourhood of Minkowski.

**Status:** `KNOWN_THEOREM` (stability of invertibility under sufficiently small bounded perturbations) + `PROVED_HERE` application.

This establishes absence of an extra **perturbative** scalar gravitational mode. It is not a global theorem over all Janus matter configurations.

---

## 9. Radiative source-sign fork

The JSG-motivated reopening keeps the homogeneous TT metric common:

\[
\boxed{
Dq_-|_{TT}=+I.
}
\]

With same-sign matter actions, the parent TT variation therefore necessarily contains

\[
\boxed{
T^{TT}_+ + T^{TT}_-.
}
\]

**Status:** `PROVED_HERE` by the chain rule.

By contrast, the published Janus bimetric source equations use the full tensor difference

\[
T_+-T_-.
\]

**Status:** `SOURCE_JANUS`.

Therefore the common-TT JSG branch **cannot simultaneously reproduce the published full-tensor Janus source sign in the radiative TT sector** without adding another interaction/sign mechanism.

**Status:** `PROVED_HERE`.

Equivalently:

- keeping `TT` common avoids the hard TT antipode/five-graviton obstruction but gives a TT **sum** source;
- enforcing the published TT **difference** with same-sign matter requires an odd TT readout Jacobian and reopens the previously established hard-TT no-go, absent a new mechanism.

**Status:** `PROVED_HERE` as a sharp architectural fork.

Thus the preferred-foliation JSG candidate is a **new completion** that agrees with the Janus weak-field constrained sector but modifies the radiative source law. It must not be labelled as the published Janus equations.

**Status:** `CONJECTURE` as a completion candidate.

---

## 10. Next constructive route: York/source reflection

The preferred foliation suggests replacing an explicit local `P_C` reflection by an elliptic reconstruction of the constrained sector.

On a CMC leaf, the York conformal method separates:

- freely specifiable TT/conformal data;
- elliptically determined scalar/longitudinal data;
- asymptotic/global Poincare charges.

A candidate gravity-only Janus map can therefore be sought as a **source reflection in York data**:

\[
\boxed{
\text{keep the free TT data},
\qquad
\text{reflect the geometric constraint-source/charge data}.
}
\]

At linear order this reproduces `psi -> -psi` while leaving `h_TT` common.

At nonlinear order the gravitational TT energy appears inside the elliptic constraints and therefore automatically induces forced scalar corrections without introducing a new TT homogeneous pair.

**Status:** `PROVED_HERE` at linear/order-counting level; existence and uniqueness of the full nonlinear Janus York reflection is `CONJECTURE`.

This is the next high-priority construction test.