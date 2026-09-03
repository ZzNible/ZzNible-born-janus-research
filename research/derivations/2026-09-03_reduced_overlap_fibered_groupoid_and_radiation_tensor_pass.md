# Reduced-sector overlap: fibered groupoid formulation and exact radiation tensor PASS

**Date:** 2026-09-03

## Executive result

The current reduced Born-Janus program has several apparently different deck rules:

- hard radiative TT data: anti-symplectic folded rule `Q_-=-Q_+`, `P_-=+P_+`;
- stationary Coulomb charges: `M->-M`, `J->+J`;
- radiation FLRW charge: `D->-D`;
- gauge/frame directions: even after the physical quotient/lift is restored.

A naive attempt to place all of these blocks inside one globally nondegenerate symplectic manifold with one uniform symplectic character is wrong. Earlier hard/soft work had already shown that the hard radiative block is anti-symplectic while the canonical Coulomb/soft block is symplectic.

The correct reduced object is therefore not a single uniform symplectic product. It is naturally a **fibered / groupoid-like family of reduced phase spaces over boundary/charge labels**.

This pass proves three new points.

1. The exact mathematical compatibility conditions for such a fibered deck are simple:

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b,\qquad J_{j_Bb}\circ J_b=I.}
\]

2. The radiation zero-mode pair `(D,tau)` derived previously belongs to the **coupled gravity+fluid reduced phase space**, not to the pure gravitational hard phase space. Treating it as an extra gravitational canonical block is a category error. In a one-graviton Layer-I geometry, `D` is instead a boundary/coupled charge label (or base coordinate), while the homogeneous pure-gravity vertical fiber is trivial modulo time-origin gauge.

3. Most importantly, the first real overlap test between the radiation zero mode and an inhomogeneous gravitational TT fiber **passes exactly at linear tensor order**. For a constant-w open FLRW background, the canonical tensor potential is

\[
\boxed{
\frac{a''}{a}
=1+\sigma\frac{1-3w}{2}C a^{-1-3w}.
}
\]

Radiation is uniquely special:

\[
\boxed{w=1/3\quad\Longrightarrow\quad a''/a=1}
\]

on **both signed sheets**, independently of `D`. Consequently the two canonical TT operators are identical in their own conformal times, and the exact anti-symplectic hard rule

\[
\boxed{Q_-=-UQ_+,\qquad P_-=+UP_+}
\]

extends over the full radiation charge family without any `D`-dependent correction at this order.

Thus the first nontrivial zero-mode/TT overlap of Layer I is a genuine **PASS**.

Dust does not share this simplification: `a''/a=1+sigma C/(2a)`. A dust-sector fiber map, if it exists, must therefore be a nontrivial background-dependent cross-Moller map rather than the same constant hard involution.

---

## 1. Inputs from previous passes

### 1.1 Hard radiative phase space

On the reduced helicity-2 phase space

\[
(\mathcal P_h,\Omega_h),
\qquad
\Omega_h=\langle\delta P\wedge\delta Q\rangle,
\]

the folded physical Janus map is

\[
\boxed{J_h(Q,P)=(-UQ,+UP),}
\]

with `U` the orthogonal PT/antipodal relabeling of mode labels.

Therefore

\[
\boxed{J_h^*\Omega_h=-\Omega_h.}
\]

Status: prior `PROVED_HERE`.

This rule is the combination of the time-normal reversing PT lift and the symplectic physical fiber oddness. It is not the naive map `(Q,P)->(-Q,-P)`.

### 1.2 Coulomb/JSG charge grading

The stationary benchmark uses

\[
\boxed{M\mapsto-M,\qquad J\mapsto+J.}
\]

Status: prior `PROVED_HERE` as the Schwarzschild/Kerr benchmark and `SOURCE_JANUS` for the corresponding JSG energy/angular grading.

Previous boundary work also proved that if the Coulomb/soft variables are promoted to an ordinary nondegenerate canonical block, their sheet map has a different symplectic character from the hard block. Therefore a uniform product symplectic/anti-symplectic deck is impossible.

Status: prior `PROVED_HERE` / uniform full-canonical map `REFUTED`.

### 1.3 Radiation zero mode

For the boundary-matched radiation branch,

\[
\boxed{q_\pm=(u^2\pm D)\gamma.}
\]

In the canonical gravity+fluid minisuperspace benchmark the physical reduced pair is

\[
\boxed{(D,\tau),}
\]

with

\[
\boxed{\Omega_{rad,red}=-\frac3\kappa dD\wedge d\tau.}
\]

The reduced radiation sheet map

\[
\boxed{(D,\tau)\mapsto(-D,\tau)}
\]

is anti-symplectic.

Status: prior `PROVED_HERE`.

But `tau` is the relational fluid-clock phase. It is not a pure-gravity homogeneous canonical variable.

Status: prior `PROVED_HERE`.

---

## 2. Correction to the naive Layer-I target

A previous formulation proposed a single map

\[
\mathscr E_-:\mathcal P_{red}^{grav}\to\mathrm{Met}(M)
\]

and listed the radiation pair `(D,tau)` alongside hard graviton data as if all belonged to one pure-gravity reduced phase space.

That formulation is too naive.

For open vacuum FLRW,

\[
\dot a^2=1,
\]

so after quotienting the time-origin gauge there is no nontrivial homogeneous pure-gravity canonical pair.

Status: prior `PROVED_HERE`.

In the radiation benchmark,

\[
D=-\frac\kappa3P_{fluid},
\]

and its conjugate `tau` is a fluid clock phase.

Therefore:

\[
\boxed{
\texttt{REFUTED: }(D,\tau)\texttt{ is an additional canonical block of the pure gravitational reduced phase space.}
}
\]

The correct interpretation compatible with one gravitational phase space is:

\[
\boxed{
D=\text{coupled/boundary charge label of the FLRW solution stratum},
}
\]

while the nonzero-mode TT graviton directions form the vertical gravitational symplectic fiber.

Status: `PROVED_HERE` as a classification statement in the canonical benchmark.

---

## 3. Fibered reduced geometry

Let

\[
\boxed{\pi:\mathfrak P\to\mathcal B}
\]

be a family of reduced gravitational radiative phase spaces over a base `B` of boundary/asymptotic/coupled charge labels and boundary-condition strata.

For each base point `b`, let

\[
\boxed{(\mathcal P_b,\Omega_b)=\pi^{-1}(b)}
\]

be the vertical radiative phase space.

The base may contain, on the appropriate strata, labels such as

\[
M,\ J,\ D,\ \ldots
\]

without asserting that every such label is a new gravitational canonical coordinate.

Status: definition of the candidate Layer-I object.

Let

\[
\boxed{j_B:\mathcal B\to\mathcal B}
\]

be a base involution. Relevant benchmark actions are

\[
\boxed{M\mapsto-M,\qquad J\mapsto J,\qquad D\mapsto-D.}
\]

The first two match the established Kerr/JSG grading; the last is the radiation fold.

Status: mixed prior `PROVED_HERE` / `SOURCE_JANUS` where explicitly associated with the JSG charge action.

---

## 4. Definition of a fibered anti-symplectic deck

A reduced sheet deck over `j_B` is a family

\[
\boxed{J_b:\mathcal P_b\to\mathcal P_{j_Bb}}
\]

such that

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b}
\]

and

\[
\boxed{J_{j_Bb}\circ J_b=I_{\mathcal P_b}.}
\]

Status: definition.

The total map is

\[
\boxed{\mathfrak J(b,x)=(j_Bb,J_bx).}
\]

Then

\[
\mathfrak J^2=I
\]

iff the second condition above holds.

Status: `PROVED_HERE`.

For fixed `b`, the graph

\[
\Gamma_{J_b}\subset\mathcal P_b\times\mathcal P_{j_Bb}
\]

is Lagrangian with respect to

\[
\boxed{\Omega_b\oplus\Omega_{j_Bb}}
\]

because

\[
\iota^*(\Omega_b\oplus\Omega_{j_Bb})
=\Omega_b+J_b^*\Omega_{j_Bb}=0.
\]

Status: `PROVED_HERE`.

This is the clean canonical-relation/groupoid formulation of the earlier fibered repair.

---

## 5. Fixed-base eigenspace theorem

If `b` is a fixed point of the base involution,

\[
j_Bb=b,
\]

then `J_b` is an anti-symplectic involution of one symplectic fiber.

Let

\[
V_+=\ker(DJ_b-I),
\qquad
V_-=\ker(DJ_b+I)
\]

at a fixed point of `J_b` in the fiber.

For `x,y in V_+`,

\[
\Omega(x,y)
=-\Omega(DJx,DJy)
=-\Omega(x,y),
\]

so

\[
\Omega(x,y)=0.
\]

The same holds for `V_-`.

Nondegeneracy then implies that, when the splitting is complete,

\[
\boxed{V_+,V_-\text{ are complementary Lagrangian subspaces}.}
\]

Status: `KNOWN_THEOREM` / explicit proof `PROVED_HERE`.

Thus an anti-symplectic deck cannot make both members of a canonical pair odd. The previously derived hard rule

\[
Q\text{ odd},\qquad P\text{ even}
\]

is exactly the correct local symplectic pattern.

Status: `PROVED_HERE`.

---

## 6. Why Kerr/Coulomb does not contradict the hard rule

The charge labels `M,J` need not be a nondegenerate vertical canonical pair of the hard radiative fiber.

The stationary exact benchmark already showed that the Coulomb block has a different canonical character from the hard TT block if one insists on an extended soft canonical phase space.

Status: prior `PROVED_HERE`.

Therefore the statement

\[
\boxed{
\text{“one anti-symplectic deck must act uniformly on hard TT, Coulomb charges and their canonical soft partners”}
}

is already

\[
\boxed{\texttt{REFUTED}.}
\]

In the fibered formulation the charge parity belongs to `j_B`, while anti-symplecticity is a **vertical hard-fiber property**.

Status: `PROVED_HERE` as the resolution of the category mismatch.

This does not prove that all physical BMS soft modes can consistently be demoted to base labels; retaining their full Hamiltonian role remains an open issue.

Status: `CONJECTURE`.

---

## 7. Cross-Moller arrows over a background base

Suppose two background labels `b` and `j_Bb` admit reduced radiative boundary problems with symplectic Moller maps

\[
W_{b,R},\quad W_{b,A},\quad W_{j_Bb,R},\quad W_{j_Bb,A}
\]

from/to a common asymptotic free radiative model.

Let `R_0` be the free anti-symplectic PT/fiber involution on canonical radiative data.

Define the cross arrow

\[
\boxed{
J_{b\to j_Bb}
=W_{j_Bb,A}\,R_0\,W_{b,R}^{-1}.
}
\]

Since the Moller maps are symplectic and `R_0` is anti-symplectic,

\[
\boxed{J_{b\to j_Bb}^*\Omega_{j_Bb}=-\Omega_b.}
\]

Status: `PROVED_HERE` conditional on existence/invertibility/symplecticity of the indicated Moller maps.

Define the reverse arrow by

\[
\boxed{
J_{j_Bb\to b}
=W_{b,R}\,R_0^{-1}\,W_{j_Bb,A}^{-1}.
}
\]

Then

\[
\boxed{J_{j_Bb\to b}=J_{b\to j_Bb}^{-1}.}
\]

Status: `PROVED_HERE` algebraically.

Thus the cross-boundary construction naturally forms a two-arrow groupoid rather than a same-endpoint stationary symmetry.

Status: `PROVED_HERE`.

Global existence for strong-field `+M/-M` Kerr/Schwarzschild backgrounds is **not** established; different inner causal/boundary structures may obstruct a global scattering isomorphism.

Status: `CONJECTURE / OPEN`.

---

## 8. The real cosmological overlap test

The FLRW zero mode and an inhomogeneous tensor perturbation **do** live in the same cosmological solution stratum, so this is a genuine overlap test.

Take an open FLRW metric

\[
\boxed{
ds^2=-dt^2+a^2(t)\gamma_{ij}dx^idx^j,
\qquad K=-1.
}
\]

Let

\[
d\eta=dt/a
\]

be the sheet's own conformal time.

For a TT tensor harmonic, define its spatial eigenvalue `omega_k^2` by absorbing the curvature convention into the standard tensor spatial operator. Then the mode amplitude `h_k` satisfies

\[
\boxed{
h_k''+2\mathcal H h_k'+\omega_k^2h_k=0,
}
\]

where

\[
\mathcal H=a'/a.
\]

Status: `KNOWN_THEOREM` for linear TT perturbations on FLRW.

With the canonical variable

\[
\boxed{\mu_k=a h_k,}
\]

the equation is

\[
\boxed{
\mu_k''+
\left(\omega_k^2-\frac{a''}{a}\right)\mu_k=0.
}
\]

Status: `KNOWN_THEOREM`.

The precise numerical definition of `omega_k` depends on the open-harmonic convention; the comparison below does not.

---

## 9. General constant-w signed background

Use the signed open-FLRW benchmark

\[
\boxed{
\dot a_\sigma^2
=1+\sigma C a_\sigma^{-n},
\qquad
n=1+3w,
\qquad\sigma=\pm1.
}
\]

Status: prior `PROVED_HERE` as the conserved constant-w open-FLRW scaling benchmark.

Since

\[
a'=a\dot a,
\]

we have

\[
\boxed{
a'^2=a^2+\sigma C a^{2-n}.}
\]

Differentiate with respect to conformal time:

\[
2a'a''
=2aa'+\sigma C(2-n)a^{1-n}a'.
\]

Away from a turning point this gives

\[
\boxed{
a''
=a+\sigma\frac{2-n}{2}C a^{1-n}.}
\]

By continuity the relation extends across regular turning points.

Therefore

\[
\boxed{
\frac{a''}{a}
=1+\sigma\frac{2-n}{2}C a^{-n}
}
\]

or

\[
\boxed{
\frac{a''}{a}
=1+\sigma\frac{1-3w}{2}C a^{-1-3w}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 10. Radiation is uniquely tensor-transparent to the sheet sign

The signed source contribution to the canonical TT potential vanishes iff

\[
1-3w=0.
\]

Thus

\[
\boxed{
w=\frac13}
\]

is the unique constant-w EOS for which

\[
\boxed{
a''/a=1}
\]

on both signed sheets, independently of the charge magnitude.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is a new form of the radiation exceptionalism already seen in:

- the exact affine metric fold `q=a^2`;
- the conformal matter scaling;
- the two-EOS soldering tests.

No stronger universal statement is inferred from the coincidence.

---

## 11. Exact check on the published radiation pair

For the boundary-matched radiation pair

\[
\boxed{
a_+^2=u^2+D,
\qquad
a_-^2=u^2-D,
}
\]

with `D>0`, define the own conformal times on the common expanding domain.

For the plus branch,

\[
\boxed{
\eta_+
=\operatorname{arsinh}(u/\sqrt D)+\mathrm{const},
}
\]

so

\[
\boxed{
a_+=\sqrt D\cosh(\eta_+-\eta_{0+}).}
\]

For the minus branch,

\[
\boxed{
\eta_-
=\operatorname{arcosh}(u/\sqrt D)+\mathrm{const},
}
\]

so

\[
\boxed{
a_-=\sqrt D\sinh(\eta_--\eta_{0-}).}
\]

Status: `PROVED_HERE` by direct integration.

Therefore

\[
\boxed{
\frac{a_+''}{a_+}=1,
\qquad
\frac{a_-''}{a_-}=1.
}
\]

Status: `PROVED_HERE`.

The two canonical tensor operators are exactly the same:

\[
\boxed{
L_T
=\partial_\eta^2+(\omega_k^2-1)
}
\]

when each is written in its own conformal time and with the same transported tensor-harmonic label.

Status: `PROVED_HERE`.

---

## 12. Exact radiation TT deck

Because the canonical tensor operator is identical and time-translation invariant in the own conformal clocks, choose a boundary synchronization constant `Delta_eta` and define

\[
\boxed{
\mu_-(\eta_-)
=-U\,\mu_+(\Delta_\eta-\eta_-).
}
\]

Then

\[
L_T\mu_+=0
\quad\Longrightarrow\quad
L_T\mu_-=0.
\]

Status: `PROVED_HERE`.

The canonical momentum is

\[
\pi=\mu'.
\]

Therefore

\[
\boxed{
\pi_-(\eta_-)
=+U\,\pi_+(\Delta_\eta-\eta_-).
}
\]

Status: `PROVED_HERE`.

On matched endpoint data this is precisely

\[
\boxed{
Q_-=-UQ_+,
\qquad
P_-=+UP_+.
}
\]

Hence

\[
\boxed{J_{T,D}^*\Omega_T=-\Omega_T.}
\]

Status: `PROVED_HERE`.

Crucially, `J_{T,D}` has no explicit `D` dependence in the canonical tensor variable at this order because the operator itself is `D`-independent.

Therefore

\[
\boxed{\partial_DJ_{T,D}=0}
\]

for this linear radiation tensor construction, after the boundary clock convention is fixed.

Status: `PROVED_HERE`.

---

## 13. Radiation base/fiber integrability PASS

Take the radiation base involution

\[
\boxed{j_B(D)=-D.}
\]

On the TT fiber use the map of Section 12.

Since it is independent of `D` and is involutive after the cross-boundary synchronization is reversed on the return arrow,

\[
\boxed{
J_{T,-D}\circ J_{T,D}=I.
}
\]

Status: `PROVED_HERE` in the linear TT approximation.

Thus the exact radiation zero-mode fold and the anti-symplectic hard tensor grading are compatible on their first genuine overlap.

Result:

\[
\boxed{
\texttt{PASS: radiation zero-mode / linear TT reduced-overlap integrability.}
}
\]

This is the first direct positive sector-overlap result for the proposed Layer-I geometry.

---

## 14. Dust contrast

For dust,

\[
w=0,
\qquad n=1.
\]

The general formula gives

\[
\boxed{
\frac{a''}{a}
=1+\sigma\frac{C}{2a}.
}
\]

Status: `PROVED_HERE`.

Therefore the two signed dust sheets do **not** have the same canonical TT operator under the simple own-time identification.

Hence the radiation rule

\[
Q_-=-UQ_+,
\qquad
P_-=+UP_+
\]

cannot be transported unchanged through a dust background merely by flipping the homogeneous charge.

Status:

\[
\boxed{\texttt{REFUTED: the D-independent radiation TT deck is universal across constant-w eras.}}
\]

A dust map, if it exists, must be a genuinely background-dependent cross-Moller operator.

Status: `PROVED_HERE` as a requirement; existence `CONJECTURE`.

---

## 15. Why asymptotically-flat and FLRW sectors should not be forced into one chart

Asymptotically flat Kerr/Schwarzschild data and open FLRW cosmological data obey different boundary conditions and belong to different covariant/canonical phase-space problems.

Status: `KNOWN_THEOREM` as a phase-space/boundary-condition distinction.

Therefore demanding a literal smooth overlap between Kerr charges and the FLRW radiation charge inside one ordinary connected symplectic chart is ill posed.

Status: `PROVED_HERE`.

The proper global object, if it exists, is at minimum a **stratified family/groupoid of reduced phase spaces** over boundary-condition sectors.

Status: `CONJECTURE` as the Born-Janus global architecture.

The meaningful overlap tests are internal to each stratum:

- asymptotically flat: hard radiation + Coulomb/BMS charges;
- cosmological: homogeneous charges + inhomogeneous scalar/vector/tensor perturbations.

Status: `PROVED_HERE` as a research-design consequence.

---

## 16. Relation to the JSG grading

The published Janus Symplectic Group uses antichronous components and its coadjoint action reverses energy under T; for PT the four-momentum is reversed while the angular-momentum component remains even.

Status: `SOURCE_JANUS`.

The present fibered construction uses this only as a boundary/base charge grading target. It does **not** identify the full JSG group action with the gravitational phase-space deck.

Status: `PROVED_HERE` as a distinction.

This avoids the earlier mistake of demanding one scalar sign or one symplectic character on every gravitational, gauge, soft and charge direction.

---

## 17. What has and has not been integrated

### Integrated successfully

- hard TT odd/even canonical grading;
- radiation homogeneous charge flip;
- linear TT perturbations over the exact radiation background;
- stationary charge parity as a base grading;
- one-graviton DOF counting within the hard vertical fibers.

Status: `PROVED_HERE` for the stated benchmarks.

### Not yet integrated

- scalar cosmological perturbations;
- vector/vorticity modes;
- radiation-to-dust transition at the perturbation level;
- full BMS canonical soft modes as dynamical directions rather than base labels;
- strong-field global `+M/-M` Kerr scattering with compatible inner boundary conditions;
- nonlinear TT interactions on the radiation background.

Status: `OPEN / CONJECTURE` as appropriate.

---

## 18. Revised Layer-I candidate

The previous slogan

\[
\text{“one global reduced gravitational symplectic phase space + one deck”}
\]

should be replaced by the more precise candidate

\[
\boxed{
\text{a stratified/fibered reduced Born-Janus geometry}
}
\]

with

\[
\boxed{
\pi:\mathfrak P\to\mathcal B,
\qquad
\mathfrak J(b,x)=(j_Bb,J_bx),
}
\]

where

\[
\boxed{
J_b^*\Omega_{j_Bb}=-\Omega_b
}
\]

on the radiative gravitational fibers, and the charge/boundary base carries the JSG/Kerr/FLRW grading appropriate to its stratum.

Status: `CONJECTURE` as a global completion architecture; the local algebraic conditions are `PROVED_HERE`.

This candidate is strictly weaker than a local Cartan/Holst parent and strictly stronger than an isolated solution-generating map.

---

## 19. Next decisive overlap

The radiation tensor PASS is unusually clean because `w=1/3` removes the signed source from `a''/a`.

The next serious cosmological overlap is therefore the **dust/radiation transition**.

A direct test is:

1. construct the TT canonical Jacobi operator for a background containing both dust and radiation;
2. use the generalized Dollard boundary labels already derived;
3. construct the cross-Moller operator between the two signed backgrounds;
4. test whether its `D->0` / radiation limits agree with the exact radiation fiber map;
5. count whether the transition introduces any new homogeneous datum or hidden canonical pair.

If the family `J_b` fails to be differentiable through the transition, Layer I fails even before the local HDA lift.

If it passes, the reduced geometry gains a nontrivial multi-era cosmological patch.