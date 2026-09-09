# BF observer linear Dirac PASS and exact gauge completion

**Date:** 2026-09-09

## Executive result

The previous pass proved a no-go for a manifestly Lorentz-covariant metric/coframe-only multiplier section fixer: if it is spatially invertible on an open momentum set, Lorentz covariance forces normal/time derivatives and the auxiliary multiplier sector propagates.

This note tests the minimal escape: supply the spatial projector with an additional one-form `u`, but make `u` topological rather than physical by adjoining a BF sector

\[
\boxed{S_{BF}[u,B]=\int B\wedge du,}
\]

with `B` a two-form.

The result is encouraging and considerably sharper than the previous state:

1. There is an explicit **fixed-normal first-order section gauge** whose FP operator is exactly the spatial Laplacian on all four relative Diff descriptors:
   \[
   \boxed{\mathcal M=\operatorname{diag}(-\Delta,\Delta I_3)}
   \]
   at the flat time-symmetric point.
2. The corresponding multiplier/compensator sector is zero-DOF by a regular second-class count on the nonzero-mode elliptic patch.
3. The Abelian BF observer sector has zero local propagating DOF by an explicit canonical count.
4. Around the common Minkowski fixed point, the BF observer **decouples from the section-fixer at quadratic order**: dependence on `delta u` starts one order higher. Therefore the full linearized coupled observer+section auxiliary system has zero local DOF.
5. More strongly, any local Diff-covariant section action `S_ref[Z,u]` can be completed with `B wedge du` to possess an exact local scalar observer gauge. If
   \[
   i_{\xi_\alpha}u=\alpha,
   \]
   then, with variational derivative `E_u` defined by `delta S_ref = int delta u wedge E_u + ...`, the transformations
   \[
   \boxed{\delta_\alpha u=d\alpha,}
   \]
   \[
   \boxed{\delta_\alpha Z=\mathcal L_{\xi_\alpha}Z,}
   \]
   \[
   \boxed{\delta_\alpha B=-i_{\xi_\alpha}E_u}
   \]
   leave
   \[
   S_ref[Z,u]+\int B\wedge du
   \]
   invariant off shell up to boundary terms.
6. The `B` equation is exactly
   \[
   \boxed{du=0.}
   \]
   Hence on a contractible patch `u=dT`. The scalar observer gauge moves between exact representatives `u -> u+d alpha`, so a regular timelike solution can locally be gauge-fixed to the chosen reference normal.

Thus the **linear full Dirac test of the BF observer escape PASSES**.

The observer one-form is not a khronon/aether mode at this order, and the scalar observer gauge acts on the physical fields only through the already existing parent Diff orbit. It does not generate a second sheet-specific Diff.

The nonlinear all-order DOF statement is not yet promoted to `PROVED_HERE`, because the exact observer transformation of `B` is equation-of-motion dependent and the complete field-dependent gauge algebra / Dirac rank has not yet been computed. The exact variational symmetry and local gauge-fixing property are proved; the all-order canonical regularity is still `CONJECTURE`.

The frontier therefore moves again. The principal obstacle is no longer “how can a pure-gauge normal exist locally?” The BF construction supplies a viable mechanism. The next hard problem is to embed the **already-known spatial York/CMC section operator and Born--Janus readout** into a nonlinear local Cartan/Holst functional `S_ref[e,omega,y,lambda,u]` so that the fixed gauge `u=dt` reproduces the canonical local parent through `O_2`.

---

## 1. Linear one-parent relative variables

Work at the common Minkowski, time-symmetric reference point

\[
\bar g_{\mu\nu}=\eta_{\mu\nu},
\qquad
\bar K_{ij}=0,
\qquad
\bar u=dt
\]

on a contractible local patch with fixed zero/boundary prescription.

Status: declared perturbative patch.

Let `h_{mu nu}` be the unique gravitational perturbation and let `y_mu` be the local compensator descriptor. Define

\[
(Ry)_{\mu\nu}=\partial_\mu y_\nu+\partial_\nu y_\mu.
\]

Under the unique parent linear Diff,

\[
\boxed{\delta_\epsilon h=R\epsilon,}
\qquad
\boxed{\delta_\epsilon y=\epsilon.}
\]

Define the diagonal-gauge invariant relative tensor

\[
\boxed{H_{\mu\nu}=h_{\mu\nu}-(Ry)_{\mu\nu}.}
\]

Then

\[
\boxed{\delta_\epsilon H=0.}
\]

Status: `PROVED_HERE`.

The linear metric readouts remain

\[
\boxed{h_+=h,}
\]

\[
\boxed{h_-=h-2H=-h+2Ry.}
\]

Status: prior/current `PROVED_HERE`.

A relative compensator shift `delta y=zeta` at fixed `h` gives

\[
\delta_\zeta H=-R\zeta.
\]

The section condition must remove this relative gauge while preserving the diagonal parent Diff.

---

## 2. Explicit spatial vector section condition

On the reference slice define

\[
\boxed{
\chi_i^{V}(H)
=\partial^jH_{ij}-\frac12\partial_iH^j{}_j.
}
\]

Status: explicit fixed-normal section condition.

For a pure relative gauge deformation

\[
H_{ij}=-(\partial_i\zeta_j+\partial_j\zeta_i),
\]

one obtains

\[
\begin{aligned}
\delta_\zeta\chi_i^V
&=-\partial^j(\partial_i\zeta_j+\partial_j\zeta_i)
+\partial_i\partial^j\zeta_j\\
&=-\Delta\zeta_i.
\end{aligned}
\]

Hence

\[
\boxed{\delta_\zeta\chi_i^V=-\Delta\zeta_i.}
\]

Status: `PROVED_HERE`.

This fixes all three spatial relative descriptors on the declared nonzero-mode elliptic patch.

---

## 3. Explicit scalar/normal section condition from mean curvature

At the flat time-symmetric point, the linearized trace of extrinsic curvature of a metric deformation `H` relative to the fixed reference normal is

\[
\boxed{
\chi^S(H)
:=K^{(1)}[H]
=\frac12\left(\partial_0H^i{}_i-2\partial^iH_{0i}\right)
}
\]

in unit-lapse, zero-shift reference coordinates.

Status: `PROVED_HERE` from the linear ADM definition of `K_ij`; in first-order Cartan/Holst this quantity is represented by the corresponding connection/extrinsic-curvature component and does not need to be treated as a metric velocity.

For a pure relative gauge deformation

\[
H_{\mu\nu}=-(R\zeta)_{\mu\nu},
\]

one finds

\[
\begin{aligned}
\delta_\zeta\chi^S
&=-\frac12\left[
\partial_0(2\partial^i\zeta_i)
-2\partial^i(\partial_0\zeta_i+\partial_i\zeta_0)
\right]\\
&=+\Delta\zeta_0.
\end{aligned}
\]

Therefore

\[
\boxed{\delta_\zeta\chi^S=+\Delta\zeta_0.}
\]

Status: `PROVED_HERE`.

The cancellation of `partial_0 zeta_i` is the key CMC/York mechanism: the normal descriptor is fixed elliptically by a spatial Laplacian rather than by a hyperbolic operator.

---

## 4. Full linear FP operator

Order the four relative descriptors as

\[
\zeta_A=(\zeta_0,\zeta_i).
\]

Order the four section functions as

\[
\chi_A=(\chi^S,\chi_i^V).
\]

Then

\[
\boxed{
\delta_\zeta\chi_A
=\mathcal M_A{}^B\zeta_B,
\qquad
\mathcal M
=\begin{pmatrix}
+\Delta&0\\
0&-\Delta I_3
\end{pmatrix}.
}
\]

The overall signs depend on the convention for `H=h-Ry`; the principal operator is

\[
\boxed{|\mathcal M|\sim\Delta I_4.}
\]

Status: `PROVED_HERE`.

On the fixed nonzero-mode or fixed-boundary patch, `M` is invertible.

Status: declared elliptic regularity assumption, identical in spirit to the already-used FP/York patch.

This explicit four-component operator is the linear covariant-normal representative of the canonical section fixer sought in the previous passes.

---

## 5. First-order section multiplier and zero auxiliary DOF

Introduce four multipliers `lambda^A` and the local section action

\[
\boxed{
S_{sec}^{(2)}
=\int d^4x\;\lambda^A\chi_A(H).
}
\]

In a second-order metric representation `chi^S` contains `dot h`; for canonical counting the intended realization is the first-order Cartan/Holst one in which the extrinsic-curvature/connection component is an independent first-order variable. The compensator `y_A` has no normal derivative in the FP combination because the `partial_0 y_i` terms cancel as shown above.

Status: scope declaration.

At the auxiliary level the variables are

\[
(y_A,\lambda_A),
\]

namely eight configuration variables and sixteen phase-space dimensions.

There are primary constraints

\[
\boxed{p_y^A\approx0,}
\qquad
\boxed{p_\lambda^A\approx0.}
\]

Preservation gives the four section equations

\[
\boxed{\chi_A=0}
\]

and the four adjoint multiplier equations

\[
\boxed{\mathcal M^\dagger\lambda+\cdots=0.}
\]

where the omitted terms are sources from the parent variables but do not alter the auxiliary principal block.

On the regular elliptic patch, the Dirac matrix contains the invertible blocks `M` and `M^dagger`, so these sixteen constraints are second class.

Hence

\[
\boxed{16\text{ auxiliary phase dimensions}-16\text{ second-class constraints}=0.}
\]

Status: `PROVED_HERE` for the linear first-order fixed-normal section sector.

There are no independent homogeneous Cauchy data for `y` or `lambda` once the spatial zero/boundary prescription is fixed.

Status: `PROVED_HERE`.

---

## 6. BF observer sector: 3+1 canonical count

Take

\[
\boxed{S_{BF}=\int B\wedge du}
\]

with `u` a one-form and `B` a two-form.

Write spatially

\[
\pi^i:=\frac12\epsilon^{ijk}B_{jk}.
\]

Up to conventional numerical factors and a boundary term, the action has the canonical form

\[
\boxed{
S_{BF}=\int dt\,d^3x\left[
\pi^i\dot u_i
+u_0\,\partial_i\pi^i
+B_{0i}\,\epsilon^{ijk}\partial_j u_k
\right].
}
\]

Status: `PROVED_HERE` by direct `3+1` decomposition.

The local dynamical phase space is the three canonical pairs

\[
(u_i,\pi^i),
\]

with six phase dimensions.

The constraints are

\[
\boxed{G:=\partial_i\pi^i\approx0}
\]

and

\[
\boxed{F^i:=\epsilon^{ijk}\partial_j u_k\approx0.}
\]

They have vanishing mutual Poisson brackets in the Abelian theory.

Status: `PROVED_HERE`.

The three `F^i` satisfy the differential reducibility identity

\[
\boxed{\partial_iF^i\equiv0,}
\]

so only two are locally independent on a nonzero Fourier mode.

Thus there are

\[
1+2=3
\]

independent first-class constraints acting on six phase dimensions.

Therefore

\[
\boxed{6-2\times3=0}
\]

local physical phase dimensions.

Status: `PROVED_HERE` on the local nonzero-mode patch.

Global cohomology/zero modes are not included in this count.

---

## 7. Why the BF observer decouples at quadratic order

Let `Z` denote the parent gravity/matter/section variables other than `u,B`. Consider a local covariant section functional of the schematic form

\[
S_{sec}[Z,y,\lambda;u]
=\int\lambda^A\left[
\mathcal L_A{}^B(u,Z)y_B-S_A(u,Z)
\right].
\]

Assume the common fixed point obeys

\[
y_0=0,
\qquad
\lambda_0=0,
\qquad
S_A(u, Z_0)=0
\]

for every regular constant timelike reference `u` in the local patch.

Status: declared fixed-point condition.

Expand

\[
u=\bar u+\delta u,
\qquad
Z=Z_0+\delta Z,
\qquad
y=\delta y,
\qquad
\lambda=\delta\lambda.
\]

The quadratic section action is

\[
\boxed{
S_{sec}^{(2)}
=\int\delta\lambda^A
\left[
\mathcal L_A{}^B(\bar u,Z_0)\delta y_B
-(D_ZS_A)_0\delta Z
\right].
}
\]

Terms containing `delta u` are at least cubic:

\[
\delta\lambda\,(D_u\mathcal L)_0\delta u\,\delta y
\]

or

\[
\delta\lambda\,(D_uD_ZS)_0\delta u\,\delta Z.
\]

There is no term linear in `delta u` alone because `S_A(u,Z_0)=0` identically on the fixed-point family.

Therefore

\[
\boxed{\delta u\text{ does not enter }S_{sec}^{(2)}.}
\]

Status: `PROVED_HERE` under the declared fixed-point condition.

Hence the quadratic auxiliary action factorizes as

\[
\boxed{
S_{aux}^{(2)}
=S_{sec}^{(2)}[Z,y,\lambda;\bar u]
+S_{BF}^{(2)}[\delta u,B].
}
\]

The first block has zero auxiliary DOF by Section 5; the second has zero local DOF by Section 6.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: the full linearized BF-observer + section-fixer auxiliary sector has zero local physical DOF.}
}
\]

This is the requested linear Dirac PASS.

---

## 8. Diffeomorphism-covariant `u`-dependent section action

Now go beyond the quadratic count abstractly.

Let

\[
S_{ref}[Z,u]
\]

be any local action functional satisfying ordinary parent Diff covariance when all fields, including the one-form `u`, are transformed tensorially.

Status: declared class.

Write its first variation as

\[
\boxed{
\delta S_{ref}
=\int\left[
\delta u\wedge\mathcal E_u
+\mathcal E_Z\cdot\delta Z
\right]
+\text{boundary}.
}
\]

Here `E_u` is a three-form Euler--Lagrange derivative.

Status: definition.

Ordinary Diff covariance gives, for every vector field `xi`, the off-shell Noether identity in integrated form

\[
\boxed{
\int\left[
\mathcal L_\xi u\wedge\mathcal E_u
+\mathcal E_Z\cdot\mathcal L_\xi Z
\right]
=\text{boundary}.
}
\]

Status: `KNOWN_THEOREM` / Noether second theorem for a Diff-covariant local action.

---

## 9. Exact BF-observer gauge completion lemma

Assume `u` is nowhere null on the local patch. For any scalar parameter `alpha`, choose a local vector field `xi_alpha` satisfying

\[
\boxed{i_{\xi_\alpha}u=\alpha.}
\]

For timelike `u`, one explicit choice is

\[
\boxed{
\xi_\alpha^\mu
=\alpha\frac{u^\mu}{u^2}.
}
\]

Status: `PROVED_HERE`.

Define the observer transformation

\[
\boxed{\delta_\alpha u=d\alpha,}
\]

\[
\boxed{\delta_\alpha Z=\mathcal L_{\xi_\alpha}Z,}
\]

\[
\boxed{\delta_\alpha B=-i_{\xi_\alpha}\mathcal E_u.}
\]

Status: definition of the completed gauge transformation.

Using Cartan's identity

\[
\boxed{\mathcal L_\xi u=i_\xi du+d(i_\xi u),}
\]

and `i_xi u=alpha`, one has

\[
\boxed{d\alpha-\mathcal L_{\xi_\alpha}u=-i_{\xi_\alpha}du.}
\]

Status: `PROVED_HERE`.

By Diff covariance,

\[
\begin{aligned}
\delta_\alpha S_{ref}
&=\int\left[
d\alpha\wedge\mathcal E_u
+\mathcal E_Z\cdot\mathcal L_{\xi_\alpha}Z
\right]\\
&=\int(d\alpha-\mathcal L_{\xi_\alpha}u)\wedge\mathcal E_u
+\text{boundary}\\
&=-\int(i_{\xi_\alpha}du)\wedge\mathcal E_u
+\text{boundary}.
\end{aligned}
\]

Because `E_u` is a three-form in four dimensions,

\[
0=i_\xi(\mathcal E_u\wedge du)
=(i_\xi\mathcal E_u)\wedge du
-\mathcal E_u\wedge i_\xi du.
\]

Reordering the one- and three-forms gives

\[
\boxed{
-(i_\xi du)\wedge\mathcal E_u
=(i_\xi\mathcal E_u)\wedge du.
}
\]

Hence

\[
\boxed{
\delta_\alpha S_{ref}
=\int(i_{\xi_\alpha}\mathcal E_u)\wedge du
+\text{boundary}.
}
\]

The BF term varies only through `B`, because

\[
d(\delta_\alpha u)=d^2\alpha=0.
\]

Thus

\[
\delta_\alpha S_{BF}
=\int\delta_\alpha B\wedge du
=-\int(i_{\xi_\alpha}\mathcal E_u)\wedge du.
\]

Therefore

\[
\boxed{
\delta_\alpha\left(S_{ref}+S_{BF}\right)=\text{boundary}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is an exact off-shell local variational symmetry. The price is that the `B` transformation contains the Euler--Lagrange derivative `E_u`; consequently the nonlinear gauge algebra may be open/equation-dependent and still requires a full Dirac/BRST analysis.

---

## 10. `B` equation and local pure-gauge nature of the normal

Variation of `B` gives

\[
\boxed{du=0.}
\]

Status: `PROVED_HERE` exactly, because `B` appears nowhere else in the minimal candidate.

On a contractible patch, the Poincare lemma gives

\[
\boxed{u=dT}
\]

for some local scalar `T`.

Status: `KNOWN_THEOREM` / Poincare lemma.

The observer gauge shifts

\[
\boxed{u\mapsto u+d\alpha.}
\]

Hence, locally and within a fixed cohomology/timelike patch, every closed `u` can be moved to the chosen reference representative `\bar u` whenever

\[
u-\bar u=d\alpha.
\]

Status: `PROVED_HERE` locally.

Thus the one-form normal is not frozen as a physical aether by the BF equation. It is a locally pure-gauge representative of a foliation one-form.

This does **not** establish a global statement in the presence of nontrivial `H^1`, boundary data, zeros, or changes of causal character.

---

## 11. Relation to the single parent Diff

On the BF shell

\[
du=0,
\]

Cartan's identity gives

\[
\boxed{d\alpha=\mathcal L_{\xi_\alpha}u.}
\]

Therefore the observer transformation acts on `(Z,u)` exactly as the parent diffeomorphism generated by `xi_alpha` on shell:

\[
\delta_\alpha Z=\mathcal L_{\xi_\alpha}Z,
\qquad
\delta_\alpha u=\mathcal L_{\xi_\alpha}u.
\]

Status: `PROVED_HERE` on the BF constraint surface.

Hence the observer scalar gauge does not act as an independent sheet-specific diffeomorphism on the physical sectors. Its action on `g_+` and `g_-` is the same parent Diff action.

Status: `PROVED_HERE` provided both readouts are parent-Diff equivariant, as already required by the architecture.

Modulo a parent Diff, the residual action of the observer gauge on `u` is proportional to `du` and therefore vanishes on the BF constraint surface.

Status: `PROVED_HERE`.

Thus this construction does **not** recreate the previously excluded `Diff_+ x Diff_-` mechanism.

---

## 12. What is proved and what is not

The following statement is now proved locally:

\[
\boxed{
\text{A topological one-form normal can coexist with the explicit spatial elliptic section fixer}\
\text{without adding linearized local physical DOF.}
}
\]

Status: `PROVED_HERE`.

Also proved:

\[
\boxed{
S_{ref}[Z,u]+\int B\wedge du
}
\]

admits the exact observer variational symmetry of Section 9 for every local Diff-covariant `S_ref`.

Status: `PROVED_HERE`.

Not yet proved:

- that the completed observer symmetry has a globally regular closed first-class Dirac algebra at nonlinear order;
- that the rank of the full coupled BF+section constraint matrix stays constant beyond the common fixed point;
- that the equation-dependent `delta B` can be represented by a simple polynomial Cartan gauge symmetry without enlarging the field content;
- that the nonlinear Born--Janus readout/section bundle admits the required finite-jet local `S_ref` to all orders.

These remain `OPEN` / `CONJECTURE` as specified below.

---

## 13. Linear Dirac verdict

On the declared nonzero-mode, contractible, timelike patch:

- section compensator/multiplier block: zero local DOF by 16 second-class constraints;
- BF observer block: zero local DOF by three independent first-class constraints on three canonical pairs;
- the two blocks decouple at quadratic order;
- parent gravitational symplectic content is unchanged at the auxiliary principal level;
- no second TT pair appears;
- no scalar clock/aether wave appears;
- no independent relative `Diff_-` survives because the section condition is elliptically invertible.

Therefore

\[
\boxed{
\texttt{LINEAR BF-OBSERVER DIRAC TEST: PASS.}
}
\]

Status: `PROVED_HERE` under the declared patch assumptions.

---

## 14. Cartan/Holst interpretation

The explicit scalar condition `chi^S` should not be implemented as a second-order metric term that treats `K` as `dot q`. In the intended first-order Cartan/Holst parent, the extrinsic-curvature data are components of the Lorentz connection relative to the observer normal.

Status: `KNOWN_THEOREM` for first-order gravity / observer split.

With a timelike one-form `u`, define the normalized normal and spatial projector

\[
\boxed{
n_\mu=\frac{u_\mu}{\sqrt{-u^2}},
\qquad
q_{\mu\nu}=g_{\mu\nu}+n_\mu n_\nu.
}
\]

The vector section condition is the spatial harmonic/York condition on the projected relative coframe/metric.

The scalar section condition is the trace of the relative extrinsic-curvature/boost-connection block.

At the flat time-symmetric point their relative-gauge variations are exactly the four spatial Laplacians derived above.

Status: `PROVED_HERE` at linear order; nonlinear Cartan implementation is `CONJECTURE` until written explicitly.

---

## 15. New frontier

The topological-normal problem has passed its first serious test.

The new P0 is:

\[
\boxed{
\text{construct an explicit nonlinear local Cartan/Holst }S_{ref}[e,\omega,y,\lambda,u]
}
\]

such that:

1. it is ordinary parent Diff/Lorentz covariant when `u` transforms as a one-form;
2. its gauge `u=dt` reproduces the already-proved canonical elliptic section pair through `O_2`;
3. the vector part reduces to the spatial harmonic/York operator;
4. the scalar part reduces to the CMC/mean-curvature operator;
5. the relative compensator Diff is broken by an invertible spatial FP operator;
6. the unique parent Diff remains diagonal on both readouts;
7. adjoining `B wedge du` preserves the zero-DOF observer structure;
8. the full nonlinear Dirac rank remains constant on a regular patch;
9. no new homogeneous TT/scalar/vector auxiliary data appear.

A failure of the nonlinear Dirac rank or of observer-gauge closure would refute the BF escape. A PASS would give the first genuinely local 4D zero-DOF normal/section mechanism compatible with the current one-parent Born--Janus architecture.

---

## 16. Status ledger for this pass

### `PROVED_HERE`

1. The fixed-normal vector section condition `chi_i^V=d^jH_ij-1/2 d_iH^j_j` has relative FP operator `-Delta I_3`.
2. The fixed-normal scalar mean-curvature condition has relative FP operator `+Delta` on the normal descriptor at the flat time-symmetric point.
3. The combined linear FP block is spatially elliptic and diagonal up to signs: `M ~ Delta I_4`.
4. The first-order compensator/multiplier section sector has zero local auxiliary DOF on the regular elliptic patch.
5. The Abelian BF observer sector has zero local physical DOF on the nonzero-mode local patch by explicit canonical count.
6. Under the common fixed-point assumptions, observer fluctuations `delta u` do not enter the quadratic section action; BF and section auxiliary blocks decouple to this order.
7. Therefore the full linearized BF-observer + section-fixer auxiliary sector has zero local physical DOF.
8. The exact local observer variational symmetry `delta u=d alpha`, `delta Z=L_xi Z`, `delta B=-i_xi E_u`, with `i_xi u=alpha`, leaves `S_ref+B wedge du` invariant off shell up to a boundary term.
9. The `B` equation is `du=0`; locally `u=dT` and can be shifted within its exact class by the observer gauge.
10. On the BF constraint surface the observer gauge acts on the physical fields through the existing parent Diff orbit, not a relative sheet Diff.

### `KNOWN_THEOREM`

1. Poincare lemma on contractible patches.
2. Noether identity for ordinary Diff covariance.
3. First-order Cartan/Holst observer split interprets extrinsic curvature as a connection component rather than an independent second-order metric velocity.

### `CONJECTURE`

1. The nonlinear Cartan/Holst section functional can be written finite-jet locally so that its fixed-`u` gauge reproduces the existing canonical localizer through and beyond `O_2`.
2. The exact observer variational symmetry corresponds to a regular nonlinear first-class Dirac/BRST structure with constant rank on the full coupled patch.
3. The BF observer remains zero-DOF after all nonlinear Born--Janus readout couplings permitted by that symmetry.

### `OPEN`

1. Full nonlinear Dirac matrix and gauge algebra of the coupled BF observer + section fixer.
2. Explicit differential-form Cartan/Holst realization of the vector York and scalar CMC section conditions.
3. Boundary, zero-mode and nontrivial cohomology sectors.
4. Strong-field loss of timelike `u` or elliptic FP rank.
