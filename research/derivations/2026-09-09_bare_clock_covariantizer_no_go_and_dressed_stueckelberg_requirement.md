# Bare `n(T)` clock covariantizer no-go and dressed Stueckelberg requirement

**Date:** 2026-09-09

## Executive result

The previous pass proved that a scalar clock can be added with zero physical DOF only if it is a genuine Stueckelberg/embedding redundancy with a first-class constraint

\[
J_T=P_T-K_T\approx0,
\]

not merely as an ordinary covariant scalar.  This note tests the most obvious manifestly 4D candidate: use

\[
n_\mu(T)=-\frac{\nabla_\mu T}{\sqrt{-X}},
\qquad
X:=g^{\mu\nu}\nabla_\mu T\nabla_\nu T<0,
\]

and the spatial projector

\[
h^{\mu\nu}=g^{\mu\nu}+n^\mu n^\nu
\]

to rewrite the elliptic localizer covariantly.

The result is negative for the **bare-clock** candidate.

A local action which depends on `T` only through `n(T)` is automatically invariant under monotone relabellings

\[
T\mapsto f(T),
\]

but this is only a relabelling of the same leaves.  It is not the arbitrary local section change required by the canonical Stueckelberg constraint `J_T(x)`.

For an arbitrary local shift `delta T=epsilon(x)` at fixed other fields,

\[
\boxed{
\delta n_\mu
=-\frac1{\sqrt{-X}}h_\mu{}^\nu\nabla_\nu\epsilon .
}
\]

Hence any nontrivial spatial projector localizer varies under local changes of the foliation.

The simplest self-adjoint local elliptic block already gives an explicit witness.  Take

\[
\boxed{
S_{ell}[g,T,a,\lambda]
=-\int d^4x\sqrt{-g}\;h^{\mu\nu}(T)
\nabla_\mu\lambda\nabla_\nu a.
}
\]

The clock Euler--Lagrange equation is

\[
\boxed{
E_T
=-\nabla_\rho
\left[
\frac{2}{\sqrt{-X}}
 h^{\rho\nu}n^\mu
 \nabla_{(\mu}\lambda\nabla_{\nu)}a
\right].
}
\]

This equation is not a Noether consequence of the auxiliary equations.  On Minkowski with `T=t`, let

\[
a=\lambda=tA(x,y),
\qquad
A=x^2-y^2.
\]

Then

\[
\Delta a=\Delta\lambda=0,
\]

so both auxiliary equations hold, but

\[
\boxed{
E_T=-8t(x^2+y^2)\neq0.
}
\]

Thus the bare projected localizer gives an independent foliation equation.  It does **not** realize the desired local first-class clock redundancy.

Therefore:

\[
\boxed{
\texttt{REFUTED: bare manifestly Diff-covariant }n(T)\texttt{ localization alone realizes }J_T=P_T-K_T.
}
\]

This does not refute the Stueckelberg route.  It identifies what is missing: the local clock shift must be accompanied by the **inverse parent gauge transport of all fields**, so that only dressed combinations are used.

If `U_T` is the canonical section transport and

\[
\widehat Z:=U_T Z,
\]

then the Stueckelberg transformation is

\[
\delta_\epsilon T=\epsilon,
\qquad
\delta_\epsilon Z=-\epsilon X_{K_T}Z+\cdots,
\]

and by construction

\[
\boxed{\delta_\epsilon\widehat Z=0.}
\]

The canonical generator is exactly

\[
\boxed{J_T=P_T-K_T.}
\]

At any fixed perturbative order, the corresponding spacetime dressing can be written as a finite Lie series and is finite-jet local.  Through the current `O_2` patch,

\[
\widehat\Phi
=\Phi+\mathcal L_{\xi_1[T]}\Phi
+\frac12\mathcal L_{\xi_1[T]}^2\Phi
+\mathcal L_{\xi_2[T]}\Phi
+O(\epsilon^3).
\]

Therefore a **perturbatively local 4D Stueckelbergized representative exists through the tested order**, provided the already-localized FP/elliptic descriptor fields are used to determine `xi[T]`.

The exact all-order locality question remains sharper.  Exponentiating the section transport naturally gives a diffeomorphism-valued dressing.  Written as an actual pullback by a finite field-dependent diffeomorphism, it evaluates the original field at the image point; this is not automatically a standard same-base finite-jet local action.  A genuinely exact local completion therefore appears to require either

1. an independent embedding/diffeomorphism Stueckelberg field with its own zero-DOF gauge redundancy, or
2. a local first-order Cartan connection/current formulation that represents the section transport without finite pullback evaluation.

A necessary first-order Lagrangian signature of the desired clock constraint is also isolated.  If a local 4D first-order action is to produce

\[
P_T-K_T(Z)\approx0
\]

as a primary constraint with `K_T` independent of `dot T`, its derivative dependence on the clock must be affine.  In differential-form language the clock-dependent part must have the local form

\[
\boxed{
\mathbf L_T=dT\wedge\mathbf K_3[Z]+\mathbf L_0[Z,T]
}
\]

up to terms independent of `dT` and total derivatives.  The spatial pullback of `K_3` is then the canonical momentum density conjugate to `T`.

Thus the next Cartan target is no longer an arbitrary `n(T)` action.  It is:

\[
\boxed{
\text{construct a local covariant 3-form }\mathbf K_3
\text{ representing the section-transport Hamiltonian current,}
}
\]

such that the full action has the clock Noether identity equivalent to `J_T` first-class and reduces in `T=0` gauge to the already-tested local Dirac parent.

A natural primary-source bridge is the Isham--Kuchar embedding-variable representation of spacetime diffeomorphisms and the Iyer--Wald covariant Noether-current 3-form.  Those results do not solve Born--Janus automatically; they provide the correct mathematical language for the missing `K_3`.

---

## 1. Scope

We test only the minimal candidate in which the clock enters a 4D local action through the normalized hypersurface normal and projector,

\[
n_\mu(T),\qquad h^{\mu\nu}(T),
\]

with no independent embedding compensator and no extra gauge connection beyond ordinary Diff/Lorentz.

Status: declared candidate class.

The gravitational/matter architecture remains the established one-parent architecture.  The present note concerns only the covariantization/localization sector.

---

## 2. Bare scalar normal and projector

Define

\[
X=g^{\mu\nu}\nabla_\mu T\nabla_\nu T<0,
\]

\[
\boxed{
n_\mu=-\frac{\nabla_\mu T}{\sqrt{-X}},
\qquad
h_{\mu\nu}=g_{\mu\nu}+n_\mu n_\nu.
}
\]

Status: definition.

The projector satisfies

\[
h_\mu{}^\nu n_\nu=0.
\]

Status: `PROVED_HERE` algebraically.

A spatial elliptic operator can then be written covariantly in divergence form, schematically

\[
\mathcal L_T a
=\nabla_\mu(h^{\mu\nu}\nabla_\nu a)+\cdots.
\]

Status: candidate localization language.

---

## 3. Exact leaf-relabel invariance is too small

Let

\[
T' = f(T),
\qquad f'(T)>0.
\]

Then

\[
\nabla_\mu T'=f'(T)\nabla_\mu T,
\]

and

\[
X'=f'(T)^2X.
\]

Therefore

\[
\boxed{n_\mu[T']=n_\mu[T]}
\]

and hence

\[
\boxed{h^{\mu\nu}[T']=h^{\mu\nu}[T].}
\]

Status: `PROVED_HERE`.

This symmetry relabels leaves but does not change the foliation.

The canonical Stueckelberg extension instead requires an arbitrary local gauge parameter per spatial point, represented canonically by

\[
J_T(x)=P_T(x)-K_T(x).
\]

Therefore the bare `T->f(T)` symmetry is not sufficient to account for the desired local observer/section redundancy.

Status: `PROVED_HERE` by parameter counting / locality of the gauge descriptor.

---

## 4. Arbitrary local shift changes the normal

Take

\[
\delta T=\epsilon(x)
\]

at fixed metric.

Since

\[
\delta X
=2\nabla^\mu T\nabla_\mu\epsilon,
\]

one finds

\[
\delta\sqrt{-X}=n^\mu\nabla_\mu\epsilon.
\]

Then

\[
\begin{aligned}
\delta n_\mu
&=-\frac{\nabla_\mu\epsilon}{\sqrt{-X}}
+\frac{\nabla_\mu T}{(-X)}\delta\sqrt{-X}\\
&=-\frac1{\sqrt{-X}}
\left(
\nabla_\mu\epsilon+n_\mu n^\nu\nabla_\nu\epsilon
\right).
\end{aligned}
\]

Hence

\[
\boxed{
\delta n_\mu
=-\frac1{\sqrt{-X}}h_\mu{}^\nu\nabla_\nu\epsilon.
}
\]

Status: `PROVED_HERE`.

Consequently

\[
\boxed{
\delta h^{\mu\nu}
=-\frac{2}{\sqrt{-X}}
 n^{(\mu}h^{\nu)\rho}\nabla_\rho\epsilon.
}
\]

Status: `PROVED_HERE`.

Only when `epsilon=epsilon(T)` is `n` unchanged, because then the projected gradient vanishes.

---

## 5. Explicit scalar elliptic localizer

Take the simplest self-adjoint principal block

\[
\boxed{
S_{ell}
=-\int d^4x\sqrt{-g}\;
 h^{\mu\nu}\nabla_\mu\lambda\nabla_\nu a.
}
\]

Status: explicit candidate.

Varying `lambda` gives

\[
\boxed{
\nabla_\mu(h^{\mu\nu}\nabla_\nu a)=0
}
\]

and varying `a` gives the adjoint equation

\[
\boxed{
\nabla_\mu(h^{\mu\nu}\nabla_\nu\lambda)=0.
}
\]

Status: `PROVED_HERE`.

Source/lower-order terms do not affect the following principal obstruction.

---

## 6. Clock Euler--Lagrange equation

Using the variation of the projector,

\[
\delta S_{ell}
=-\int\sqrt{-g}\;\delta h^{\mu\nu}
\nabla_\mu\lambda\nabla_\nu a.
\]

Therefore

\[
\delta S_{ell}
=\int\sqrt{-g}\;
\frac{2}{\sqrt{-X}}
 h^{\rho\nu}n^\mu
\nabla_{(\mu}\lambda\nabla_{\nu)}a
\nabla_\rho\epsilon.
\]

After integration by parts,

\[
\boxed{
E_T
=-\nabla_\rho
\left[
\frac{2}{\sqrt{-X}}
 h^{\rho\nu}n^\mu
\nabla_{(\mu}\lambda\nabla_{\nu)}a
\right].
}
\]

Status: `PROVED_HERE`.

This is generically nonzero.

---

## 7. Explicit off-shell Noether-identity witness

Work on Minkowski spacetime with

\[
T=t,
\qquad
n^\mu=(1,0,0,0),
\qquad
h^{ij}=\delta^{ij}.
\]

Let

\[
A(x,y)=x^2-y^2
\]

and choose

\[
\boxed{a=\lambda=tA.}
\]

Since

\[
\Delta A=0,
\]

one has

\[
\Delta a=0,
\qquad
\Delta\lambda=0.
\]

Thus both auxiliary Euler--Lagrange equations are satisfied.

For this configuration,

\[
J^i
:=2h^{i\nu}n^\mu
\nabla_{(\mu}\lambda\nabla_{\nu)}a
=2tA\partial_iA.
\]

Hence

\[
\partial_iJ^i
=2t|\nabla A|^2
=8t(x^2+y^2).
\]

Therefore

\[
\boxed{
E_T=-8t(x^2+y^2)\neq0.
}
\]

Status: `PROVED_HERE` local analytic witness.

So the clock equation is not an identity implied by the two auxiliary equations.

This is enough to rule out an arbitrary local `delta T=epsilon(x)` gauge identity for the bare candidate.

---

## 8. Noether/Dirac consequence

A local first-class constraint `J_T(x)` with arbitrary local gauge parameter corresponds, on the Lagrangian side, to a Noether-second-theorem identity linking the clock Euler--Lagrange equation to the equations of the fields transformed by the same gauge symmetry.

Status: `KNOWN_THEOREM` / standard Dirac--Bergmann--Noether correspondence in a regular gauge system.

The bare candidate transforms no other fields under an independent clock shift.  Section 7 gives a field configuration for which the auxiliary equations vanish while `E_T` does not.

Therefore no such local Noether identity exists in this candidate.

\[
\boxed{
\texttt{REFUTED: the bare }n(T)\texttt{ projected localizer supplies the desired first-class clock redundancy.}
}
\]

Generically its clock equation instead fixes or restricts the foliation.  Canonically this belongs to the second-class/foliation-fixing branch unless additional degeneracy or compensating fields are added.

Status: `REFUTED` for the stated candidate class; generic second-class interpretation is `CONJECTURE` until a full model-specific Dirac matrix is computed.

---

## 9. Ordinary Diff does not remove the extra clock DOF by itself

The action built from tensors `g,T,n(T),h(T)` is ordinarily Diff covariant.

But GR plus one new scalar configuration variable and only the original four Diff constraints generically has one additional physical scalar configuration DOF if the scalar Legendre sector is regular.

Status: previous `PROVED_HERE` under regularity assumptions.

The fact that one may choose a diffeomorphism whose normal component changes `T` does not create a fifth independent first-class constraint.

Therefore ordinary Diff covariance is not equivalent to the additional Stueckelberg redundancy needed to keep the clock pure gauge.

Status: `PROVED_HERE` by canonical constraint counting.

---

## 10. Correct Stueckelberg transformation

Let `U_T` be the already-constructed canonical transport from a reference section to the section labelled by `T`.

For every canonical variable `Z`, define

\[
\boxed{\widehat Z=U_TZ.}
\]

Status: definition.

Let `K_T` satisfy

\[
\frac{\delta}{\delta T(x)}U_TF
=\{U_TF,K_T(x)\}_D.
\]

Status: previous `PROVED_HERE` on the local observer chart.

Introduce

\[
\boxed{J_T=P_T-K_T.}
\]

Then the gauge transformation generated by `J_T` has

\[
\delta_\epsilon T=\epsilon,
\]

while on a basic `T`-independent canonical variable

\[
\delta_\epsilon Z
=-\int d^3x\,\epsilon(x)\{Z,K_T(x)\}_D.
\]

Status: `PROVED_HERE`.

For the dressed variable,

\[
\boxed{\delta_\epsilon\widehat Z=0.}
\]

Status: `PROVED_HERE` from the definition of `K_T`.

Thus the desired gauge is **clock shift plus inverse parent section transport**, not clock shift acting alone.

---

## 11. Fixed-order spacetime locality of the dressing

On a regular perturbative patch, represent the section transport by a field-dependent spacetime gauge transformation with descriptor

\[
\xi[T]
=\epsilon\xi_1[T]+\epsilon^2\xi_2[T]+\cdots.
\]

Then for any tensor field

\[
\widehat\Phi
=e^{\mathcal L_{\xi[T]}}\Phi
\]

formally.

At second order,

\[
\boxed{
\widehat\Phi
=\Phi
+\mathcal L_{\xi_1}\Phi
+\mathcal L_{\xi_2}\Phi
+\frac12\mathcal L_{\xi_1}^2\Phi
+O(\epsilon^3).
}
\]

Status: `PROVED_HERE` as the Lie-series expansion.

Each term contains only finitely many derivatives of `Phi` and the local auxiliary descriptors.  Since the FP/elliptic inverses have already been localized by zero-DOF fields, the **extended** expression is finite-jet local at every fixed perturbative order.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: a perturbatively local Stueckelbergized representative exists through the current }O_2\texttt{ patch.}
}
\]

This is not an exact all-order same-base locality theorem.

---

## 12. Exact finite pullback and micro-locality gap

The formal all-order dressing is a finite field-dependent gauge transformation.

Geometrically one may write

\[
\widehat\Phi=\varphi_T^*\Phi
\]

for a diffeomorphism-valued section field `varphi_T`.

Status: formal geometric representation.

But in a single-coordinate-base field theory,

\[
(\varphi_T^*\Phi)(x)
\]

contains the original field evaluated at `varphi_T(x)`.

Therefore the exact pullback is not automatically a standard finite-jet functional of the fields evaluated at the same point `x`.

Status: `PROVED_HERE` as a locality distinction.

Hence

\[
\boxed{
\text{fixed-order locality does not prove exact all-order micro-locality.}
}
\]

Status: `PROVED_HERE`.

The exact all-order Cartan parent may need an independent embedding/diffeomorphism field or an equivalent local connection formulation.

Status: `CONJECTURE`.

---

## 13. Necessary affine clock derivative for `J_T=P_T-K_T`

Consider a first-order 4D local Lagrangian for a scalar clock `T` and other fields `Z`.

Suppose its Legendre map is required to contain the primary constraint

\[
\boxed{P_T-K_T(Z)\approx0}
\]

with `K_T` independent of the normal velocity of `T`.

Then the Lagrangian must be affine in that normal velocity.  Otherwise `P_T=\partial L/\partial\dot T` depends nontrivially on `dot T` and either determines the velocity or produces a different degeneracy relation.

Status: `PROVED_HERE` under first-order regularity of the other variables.

In 4D differential-form language, the local affine dependence on `dT` can be written

\[
\boxed{
\mathbf L_T
=dT\wedge\mathbf K_3[Z]
+\mathbf L_0[Z,T]
}
\]

up to total derivatives, with `K_3` independent of `dT` in the tested minimal class.

Status: `PROVED_HERE` as local exterior-form decomposition of a term linear in the 1-form `dT`.

In a `3+1` split,

\[
dT\wedge\mathbf K_3
\supset
\dot T\,dt\wedge\iota_\Sigma^*\mathbf K_3+\cdots,
\]

so

\[
\boxed{P_T=\iota_\Sigma^*\mathbf K_3}
\]

as a density/3-form on the slice.

Status: `PROVED_HERE`.

Therefore the desired Cartan clock constraint has a clear covariant signature: find a local 3-form whose spatial pullback is the canonical section-transport generator density.

---

## 14. Covariant-current bridge

For a diffeomorphism-covariant Lagrangian `L`, Iyer--Wald associates to a vector field `xi` the local Noether current 3-form

\[
\boxed{
\mathbf J_\xi
=\mathbf\Theta(\Phi,\mathcal L_\xi\Phi)-i_\xi\mathbf L.
}
\]

Status: `KNOWN_THEOREM`.

Primary source:

- V. Iyer, R. M. Wald, *Some properties of the Noether charge and a proposal for dynamical black hole entropy*, Phys. Rev. D 50, 846 (1994), DOI `10.1103/PhysRevD.50.846`.

The Isham--Kuchar embedding-variable construction similarly extends canonical phase space by embeddings and conjugate momenta so spacetime diffeomorphisms are represented canonically.

Status: `KNOWN_THEOREM`.

Primary sources:

- C. J. Isham, K. V. Kuchar, *Representations of spacetime diffeomorphisms. I. Canonical parametrized field theories*, Ann. Phys. 164 (1985) 288--315, DOI `10.1016/0003-4916(85)90018-1`.
- C. J. Isham, K. V. Kuchar, *Representations of spacetime diffeomorphisms. II. Canonical geometrodynamics*, Ann. Phys. 164 (1985) 316--333, DOI `10.1016/0003-4916(85)90019-3`.

These theorems do **not** imply that the Born--Janus `K_3` exists.  They identify a natural candidate language: the required `K_3` should be a local covariant current/constraint 3-form associated with the section-transport vector field, including the localized auxiliary sector and the fixed boundary prescription.

Status of the Born--Janus identification:

\[
\boxed{\texttt{CONJECTURE}.}
\]

---

## 15. Global caveat

Torre proved an obstruction to globally identifying the vacuum GR constraint surface of a closed universe with that of a parametrized field theory.

Status: `KNOWN_THEOREM`.

Primary source:

- C. G. Torre, *Is general relativity an "already parametrized" theory?*, Phys. Rev. D 46, R3231 (1992), DOI `10.1103/PhysRevD.46.R3231`.

Therefore the current Stueckelberg/embedding construction remains local/patchwise.  The present note makes no global deparametrization claim.

---

## 16. Result table

### `PROVED_HERE`

1. `T->f(T)` leaves `n(T)` invariant but only relabels leaves.
2. For arbitrary `delta T=epsilon(x)`, `delta n_mu=-(1/sqrt(-X))h_mu{}^nu nabla_nu epsilon`.
3. The explicit projected elliptic localizer has a nontrivial clock Euler--Lagrange equation.
4. The Minkowski harmonic-polynomial witness satisfies the auxiliary equations while violating the clock equation.
5. Ordinary Diff covariance alone does not supply the extra first-class constraint needed to remove the clock pair.
6. The correct canonical Stueckelberg symmetry is clock shift plus inverse parent section transport, with invariant dressed variables.
7. At each fixed perturbative order, including the current `O_2` patch, the Lie-series dressing is finite-jet local on the extended auxiliary system.
8. A first-order 4D action producing `P_T-K_T(Z)=0` must be affine in the clock derivative; locally this is `dT wedge K_3` plus `dT`-independent terms.
9. Exact finite pullback locality is stronger than fixed-order locality and is not automatic.

### `REFUTED`

1. A bare manifestly Diff-covariant `n(T)` projected localizer by itself realizes the desired local Stueckelberg constraint `J_T=P_T-K_T`.
2. The exact leaf-relabel symmetry `T->f(T)` is enough to represent arbitrary local refoliation/section gauge.
3. Ordinary Diff covariance alone turns the extra clock pair into a pure gauge pair.

### `KNOWN_THEOREM`

1. Dirac--Bergmann/Noether correspondence for local first-class gauge symmetry.
2. Isham--Kuchar embedding-variable representation of spacetime diffeomorphisms on extended canonical phase space.
3. Iyer--Wald local covariant Noether-current 3-form.
4. Torre global obstruction for closed-universe vacuum GR parametrization.

### `CONJECTURE`

1. The Born--Janus canonical section-transport density admits a local covariant Cartan 3-form representative `K_3` after the zero-DOF elliptic auxiliary localization.
2. An independent embedding/diffeomorphism Stueckelberg field or equivalent flat connection can make the exact all-order dressing micro-local without adding physical DOF.

---

## 17. New P0

The immediate hard target is

\[
\boxed{
\mathbf K_3[e,\omega,a,\lambda,\psi_\pm]
}
\]

such that:

1. `iota_Sigma^* K_3` equals the canonical `K_T` already constructed on the local Dirac parent;
2. `L_T=dT wedge K_3` produces the primary `J_T=P_T-K_T`;
3. the complete clock Noether identity makes `J_T` first class, not second class;
4. the same symmetry transports every elliptic second-class constraint and both induced readouts;
5. gauge `T=0` returns exactly the local parent already proved through `O_2`;
6. no second gravitational pair and no scalar clock DOF appear;
7. the construction is manifestly Diff/Lorentz covariant and finite-jet local on the extended field space.

Failure of item 3 for every local covariant `K_3` in a clearly declared Cartan/Holst class would be the next precise no-go.
