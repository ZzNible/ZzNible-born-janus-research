# Projective normal-velocity readout: exact dust/radiation minisuperspace PASS

**Date:** 2026-09-09

## Executive result

The preceding pass left only a conservation-assisted / normal-redressed Route-B type construction as a plausible source of the published Janus dust/radiation cross factors while keeping one gravitational phase space and own-sheet minimal matter.

This note finds a concrete homogeneous construction that passes a nontrivial subset of those requirements exactly.

Take a common-time FLRW plus metric

\[
ds_+^2=-N^2dt^2+a^2d\Sigma^2,
\]

and define the minus scale factor by the **projective normal-velocity readout**

\[
\boxed{
 b=\frac{a}{1-y},
 \qquad
 y:=a\,D_n\chi=\frac{a\dot\chi}{N},
}
\]

with

\[
\boxed{M=N.}
\]

Here `chi` is **not** introduced as a new propagating field.  At this stage it is a candidate reconstructed relational/soldering functional.  The existence of such a reconstruction is `OPEN`; treating it as an independent field would leave the intended architecture.

Define

\[
\Omega:=\frac ba=\frac1{1-y}.
\]

Then, treating `chi,dot chi` as independent of the lapse and scale factor in the local FLRW chain-rule partial derivatives, the exact stress Jacobian is

\[
\boxed{(A,B,C,D)=(1,1-\Omega,0,\Omega),}
\]

which is precisely the unique dust+radiation target derived previously.

Consequently:

- dust is transported with only the determinant factor;
- radiation receives exactly the additional factor `Omega=b/a`;
- the pressure component receives the same radiation factor;
- no EOS label is inserted into the gravitational readout.

Even more importantly, for a homogeneous constant-`w` own-sheet matter charge `Q_w`,

\[
H_w^-[N]
=NQ_wb^{-3w}
=NQ_wa^{-3w}\left(1-\frac{a\dot\chi}{N}\right)^{3w}.
\]

This is affine in an arbitrary homogeneous lapse `N` for nonzero `a dot chi` **iff**

\[
\boxed{3w=0\quad\text{or}\quad3w=1.}
\]

Thus dust and radiation are exactly the two nontrivial constant-EOS cases selected by lapse projectability in this minimal ansatz.

For radiation,

\[
\boxed{
H_r^-
=\frac{NQ_r}{a}-Q_r\dot\chi.
}
\]

The second term is lapse-independent.  In the standard cyclic-charge fluid reduction it is a symplectic/canonical one-form term:

\[
Q_r\dot\theta-H_r^-
=Q_r(\dot\theta+\dot\chi)-\frac{NQ_r}{a}.
\]

Hence the shift

\[
\boxed{\theta'=\theta+\chi}
\]

puts the reduced radiation action into the target canonical form without changing the number of matter or gravitational degrees of freedom.  If `Q_r` is already Routh-reduced to a fixed conserved charge, the same term is a boundary term.

Therefore the homogeneous dust+radiation sector gives the first explicit **Route-B source/projectability PASS** found after the radiation no-go sequence.

The result is deliberately limited:

1. it is a minisuperspace / isotropic PASS, not a 3+1 HDA proof;
2. generic constant `w` matter makes the lapse non-affine;
3. canonical scalar/KG matter is therefore not yet covered;
4. a Diff-equivariant, no-new-DOF construction of `chi` is still `OPEN`;
5. reciprocal sheet exchange and the all-component scalar constraint remain to be checked.

---

## 1. Candidate readout

Work in the common chronological gauge used by the source-audited Janus FLRW benchmark,

\[
\boxed{
 ds_+^2=-N^2dt^2+a^2d\Sigma^2,
 \qquad
 ds_-^2=-M^2dt^2+b^2d\Sigma^2.
}
\]

Status: benchmark definition.

Take

\[
\boxed{M=N.}
\]

Status: candidate condition matching the displayed common-time lapse magnitude.

Introduce a relational quantity `chi` with dimensions chosen so that

\[
\boxed{y:=aD_n\chi=\frac{a\dot\chi}{N}}
\]

is dimensionless.

Status: candidate definition.

Define

\[
\boxed{
 b=\frac{a}{1-y}.
}
\]

Status: invented Born--Janus completion ansatz, **not** `SOURCE_JANUS`.

On the regular patch

\[
1-y\neq0,
\]

set

\[
\boxed{
\Omega:=\frac ba=\frac1{1-y}.
}
\]

Status: `PROVED_HERE`.

The common branch is

\[
y=0\Longleftrightarrow b=a.
\]

Status: `PROVED_HERE`.

---

## 2. Why the form is natural from the source Jacobian equation

The exact dust+radiation source-Jacobian theorem obtained previously requires

\[
\boxed{
B:=\frac Nb\frac{\partial b}{\partial N}=1-\Omega
}
\]

and

\[
\boxed{
D:=\frac ab\frac{\partial b}{\partial a}=\Omega
}
\]

with the partial derivatives taken in the chain-rule variables appropriate to the homogeneous metric variation.

Status: previous `PROVED_HERE` target.

Suppose a dimensionless intermediate variable `y` has weights

\[
\boxed{
N\partial_Ny=-y,
\qquad
a\partial_ay=+y.
}
\]

Then the equation

\[
\Omega=(1-y)^{-1}
\]

solves both target conditions exactly.

Status: `PROVED_HERE` by differentiation.

The normal-velocity combination

\[
y=a\dot\chi/N
\]

has precisely these two weights when `dot chi` is held fixed in the local FLRW partial derivatives.

Status: `PROVED_HERE`.

Thus the projective form is not chosen by fitting dust and radiation separately; it is the simplest solution of the exact Jacobian weight equations using one geometric normal-velocity variable.

Status: `PROVED_HERE` as a minisuperspace construction.

---

## 3. Exact Jacobian entries

Use the previously defined dimensionless entries

\[
A=\frac NM M_N,
\quad
B=\frac Nb b_N,
\quad
C=\frac aM M_a,
\quad
D=\frac ab b_a.
\]

Because

\[
M=N,
\]

one has

\[
\boxed{A=1,\qquad C=0.}
\]

Status: `PROVED_HERE`.

For

\[
y=\frac{a\dot\chi}{N},
\]

at fixed `a,dot chi`,

\[
N\partial_Ny=-y.
\]

Since

\[
\ln b=\ln a-\ln(1-y),
\]

\[
B
=N\partial_N\ln b
=-\frac{y}{1-y}
=1-\frac1{1-y}.
\]

Therefore

\[
\boxed{B=1-\Omega.}
\]

Status: `PROVED_HERE`.

At fixed `N,dot chi`,

\[
a\partial_ay=y.
\]

Hence

\[
D
=a\partial_a\ln b
=1+\frac{y}{1-y}
=\frac1{1-y}.
\]

Therefore

\[
\boxed{D=\Omega.}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
(A,B,C,D)=(1,1-\Omega,0,\Omega).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is exactly the target that the zero-derivative algebraic readout could not integrate through the common branch.

---

## 4. Exact isotropic stress pullback

The homogeneous perfect-fluid chain-rule formula is

\[
\boxed{
\rho_X=J(A\rho-3Bp),
\qquad
p_X=J(Dp-C\rho/3),
}
\]

with

\[
J=\frac{Mb^3}{Na^3}.
\]

Status: prior `PROVED_HERE`.

Here

\[
\boxed{J=\Omega^3.}
\]

Status: `PROVED_HERE`.

For dust `p=0`,

\[
\boxed{\rho_X=J\rho,\qquad p_X=0.}
\]

Status: `PROVED_HERE`.

This is the source-audited dust endpoint.

For radiation `p=\rho/3`,

\[
\begin{aligned}
\rho_X
&=J[1-(1-\Omega)]\rho\\
&=J\Omega\rho,
\end{aligned}
\]

and

\[
\boxed{p_X=J\Omega p.}
\]

Therefore

\[
\boxed{
T_{rad}\longmapsto J\Omega T_{rad}.
}
\]

Status: `PROVED_HERE`.

This is exactly the source-audited Janus radiation endpoint `V=b/a` after the determinant factor is separated.

Status: `PROVED_HERE` matching a `SOURCE_JANUS` target.

No EOS parameter appears in the metric readout.

Status: `PROVED_HERE`.

---

## 5. First-order weak-branch check

For small `y`,

\[
\Omega=1+y+O(y^2).
\]

The Janus weak branch requires

\[
\Omega=1-2\varepsilon r+O(\varepsilon^2).
\]

Therefore the physical relational normal velocity must satisfy

\[
\boxed{
y=-2\varepsilon r+O(\varepsilon^2).}
\]

Status: `PROVED_HERE` as the required weak-branch matching condition.

Then

\[
B=1-\Omega=2\varepsilon r+O(\varepsilon^2),
\]

and the radiation density factor is

\[
1-B
=1-2\varepsilon r+O(\varepsilon^2),
\]

reproducing

\[
\boxed{\upsilon_1=-2r.}
\]

Status: `PROVED_HERE`.

Thus the candidate passes the split-sensitive coefficient that refuted direct common-time substitution.

---

## 6. Own-sheet barotropic Hamiltonian

For a homogeneous minimally coupled constant-`w` matter component with conserved charge magnitude `Q_w`, the own-sheet Hamiltonian is

\[
\boxed{
H_w^-[N]=NQ_wb^{-3w}.
}

Status: `KNOWN_THEOREM` in the standard homogeneous barotropic reduction.

Substituting the projective readout,

\[
\boxed{
H_w^-[N]
=NQ_wa^{-3w}
\left(1-\frac{a\dot\chi}{N}\right)^{3w}.
}
\]

Status: `PROVED_HERE`.

Set

\[
\alpha:=3w,
\qquad
z:=a\dot\chi.
\]

Then the lapse-dependent factor is

\[
\boxed{
f_\alpha(N)=N\left(1-\frac zN\right)^\alpha.}
\]

Status: definition.

---

## 7. Exact lapse-affinity selector

Differentiate twice with respect to the homogeneous lapse:

\[
\boxed{
\frac{d^2f_\alpha}{dN^2}
=\alpha(\alpha-1)
\frac{z^2}{N^3}
\left(1-\frac zN\right)^{\alpha-2}.
}
\]

Status: `PROVED_HERE` by direct differentiation.

On a regular nontrivial branch

\[
z\neq0,
\qquad
N\neq0,
\qquad
1-z/N\neq0,
\]

lapse affinity requires

\[
\boxed{
\alpha(\alpha-1)=0.
}
\]

Hence

\[
\boxed{
3w=0\quad\text{or}\quad3w=1,
}
\]

that is

\[
\boxed{
w=0\quad\text{or}\quad w=1/3.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Thus in this minimal projective normal-velocity readout, **dust and radiation are uniquely selected among constant-`w` fluids by local homogeneous lapse projectability**.

This is a property of our candidate, not a published Janus theorem.

---

## 8. Dust sector

For dust,

\[
w=0,
\]

and therefore

\[
\boxed{H_d^-[N]=NQ_d.}
\]

Status: `PROVED_HERE`.

The normal-velocity readout drops out completely from the homogeneous dust Hamiltonian.

Thus the earlier exact dust PASS remains untouched.

Status: `PROVED_HERE` within the homogeneous benchmark.

---

## 9. Radiation sector and the canonical one-form

For radiation,

\[
w=1/3,
\]

so

\[
H_r^-[N]
=\frac{NQ_r}{b}.
\]

Using

\[
\frac1b=\frac{1-y}{a},
\qquad
y=\frac{a\dot\chi}{N},
\]

one gets exactly

\[
\boxed{
H_r^-[N]
=\frac{NQ_r}{a}-Q_r\dot\chi.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The first term is precisely the source-audited Janus radiation parent coefficient.

Status: `PROVED_HERE` matching the `SOURCE_JANUS` target.

The second term is lapse independent.

Status: `PROVED_HERE`.

---

## 10. Cyclic fluid variable and canonical transformation

In a standard homogeneous perfect-fluid canonical/Routh reduction, the conserved charge `Q_r` is conjugate to a cyclic matter coordinate `theta`.

Status: `KNOWN_THEOREM` for the usual Schutz/Brown-type homogeneous fluid reduction; the detailed field-theory variable choice is representation dependent.

The first-order radiation action has the schematic form

\[
L_r^-
=Q_r\dot\theta-H_r^-.
\]

Substituting the exact projective Hamiltonian,

\[
\boxed{
L_r^-
=Q_r(\dot\theta+\dot\chi)
-\frac{NQ_r}{a}.
}
\]

Status: `PROVED_HERE`.

Define

\[
\boxed{\theta'=\theta+\chi.}
\]

Then

\[
\boxed{
L_r^-
=Q_r\dot\theta'
-\frac{NQ_r}{a}.
}
\]

Status: `PROVED_HERE` locally whenever the change of variables is invertible.

If `Q_r` has already been Routh-reduced to a fixed conserved charge, `Q_r dot chi` differs from a boundary term by the vanishing `dot Q_r` equation and is exactly a boundary term on the reduced charge sector.

Status: `PROVED_HERE`.

Therefore the velocity-dependent metric readout does not introduce a new radiation potential or an extra lapse equation in this homogeneous sector.  It becomes a matter-gravity canonical-coordinate shift.

Status: `PROVED_HERE` within the stated reduced fluid representation.

---

## 11. No new canonical pair from `chi` -- conditional statement

The intended architecture does **not** allow `chi` to be a new free field with independent Cauchy data.

Status: project requirement.

If `chi` is a fixed functional of the already-existing gravitational state and a preselected relational/boundary prescription,

\[
\boxed{\chi=\chi[z],}
\]

then no new canonical pair is introduced by the readout.

Status: `PROVED_HERE` conditionally on such a reconstruction.

The radiation one-form term

\[
Q_r\,d\chi[z]
\]

modifies the mixed matter-gravity symplectic chart but not the dimension of phase space.

Status: `PROVED_HERE` locally for a regular exact/reconstructed `chi[z]`.

However the **existence** of a Diff-equivariant/projectable `chi[z]` satisfying the required physical normal velocity is not proved here.

Status:

\[
\boxed{\texttt{OPEN}.}
\]

Introducing `chi` as an independent unconstrained scalar would instead add a new degree of freedom and would leave the current one-phase-space architecture.

Status: `PROVED_HERE` as a DOF-count warning.

---

## 12. Relational reconstruction equation

The exact scale-ratio relation is

\[
\boxed{
y=1-\Omega^{-1}.}
\]

Status: `PROVED_HERE`.

Therefore a reconstructed relational variable would have to satisfy, along the physical homogeneous normal flow,

\[
\boxed{
D_n\chi
=\frac{1-\Omega^{-1}}{a}.
}
\]

Status: `PROVED_HERE` as the necessary reconstruction equation.

With a fixed boundary condition on one reference leaf,

\[
\boxed{
\chi(\tau)
=\chi(\tau_0)
+\int_{\tau_0}^{\tau}
\frac{1-\Omega^{-1}}{a}\,d\tau'.
}
\]

Status: `PROVED_HERE` as a formal relational solution along a known normal history.

This is nonlocal in normal time unless the integral can be represented by a phase-space solution of a cohomological equation.

Status: `PROVED_HERE`.

Thus the construction lands exactly in the surviving **relational/nonlocal** class rather than reopening the local finite-jet class already refuted.

---

## 13. Hamiltonian cohomological form

If a reference parent normal generator `C_0[1]` is fixed, a phase-space realization `chi[z]` would obey schematically

\[
\boxed{
\{\chi,C_0[1]\}
=\frac{1-\Omega^{-1}}{a}
}
\]

on the homogeneous physical slice, up to the normalization of proper time and the chosen reference connection.

Status: `PROVED_HERE` as the Hamiltonian form of the reconstruction target.

Existence of a global or even patchwise regular solution with the correct Diff/HDA transformation law is

\[
\boxed{\texttt{OPEN}.}
\]

A solution fixed by a boundary/reference-leaf prescription would be a reconstructed variable, not a new canonical datum.

Status: `CONJECTURE` as the intended realization.

---

## 14. Why this evades the previous algebraic and local-`K` no-go assumptions

The previous algebraic open-set no-go assumed a zero-derivative map

\[
(N,a)\mapsto(M,b).
\]

The present candidate depends on a geometric normal velocity

\[
D_n\chi=\dot\chi/N.
\]

Therefore it lies outside that class.

Status: `PROVED_HERE`.

The later local `(a,K)` Milne no-go assumed that the **entire** minus scale readout was an instantaneous function of the local one-pair variables `(a,K)`.

The present candidate only becomes useful if `chi` is a reconstructed relational functional not reducible to such an instantaneous local function on the tested patch.

Status: `PROVED_HERE` scope distinction.

If `chi` were reduced to an ordinary local function of `(a,K)` with no additional relational structure, the earlier no-go would apply again.

Status: `PROVED_HERE`.

---

## 15. Generic EOS obstruction

For any constant equation of state

\[
w\neq0,\frac13,
\]

the exact second lapse derivative in Section 7 is nonzero on a nontrivial branch.

Therefore

\[
\boxed{
\texttt{REFUTED: the minimal projective readout above is a universal projectable parent for arbitrary constant-}w\texttt{ matter.}
}

Status: `REFUTED`.

In particular a generic canonical scalar field, whose local stress is not restricted to `w=0` or `w=1/3`, is not covered by the present homogeneous PASS.

Status: `PROVED_HERE` scope consequence.

This is a serious limitation for a fundamental completion and must not be hidden by the dust/radiation success.

---

## 16. Relation to the previous conservation-assisted source theorem

The previous pass rewrote the full homogeneous source factor as

\[
J_4\Upsilon_w\rho_-
=\frac{Q_w}{a^{3(1+w)}}.
\]

Status: prior `PROVED_HERE` inside the EOS-preserving FLRW ansatz.

For radiation, the present canonical shift turns

\[
H_r^-=\frac{NQ_r}{b}
\]

into

\[
\frac{NQ_r}{a}
\]

plus the symplectic one-form term.

Thus the same conserved own-sheet charge is indeed represented on the plus spatial scale without replacing the underlying matter action by hand.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the homogeneous radiation Routh/canonical sector.

This is the first explicit realization in the project of the earlier conserved-charge interpretation that does not simply insert the target Hamiltonian by fiat.

---

## 17. Reciprocal-sheet caveat

The source-audited plus equation is reproduced by the displayed orientation-neutral pullback after the usual external minus-sector orientation sign.

Status: `PROVED_HERE` for that one homogeneous source map.

A full Janus completion must also reproduce the reciprocal minus equation under

\[
\Omega\mapsto\Omega^{-1}
\]

using the **same parent gravitational structure**.

Status: project requirement.

The transformation law of the relational variable `chi` under sheet exchange has not yet been constructed.

Status:

\[
\boxed{\texttt{OPEN}.}
\]

Therefore this note is not a full two-sheet action.

---

## 18. 3+1 covariance caveat

The FLRW expression

\[
y=aD_n\chi
\]

uses the homogeneous scale factor directly.

A 3+1 Diff-equivariant extension needs a geometrically defined length/volume weight replacing `a`, for example a reconstructed volume scale, a nonzero-curvature radius on the `k=-1` benchmark, or another fixed reference-leaf scalar with the same conformal weight.

Status: `OPEN`.

A naive coordinate determinant factor is not acceptable as a spacetime scalar.

Status: `PROVED_HERE` covariance warning.

Thus the homogeneous PASS does not by itself evade the older finite-jet Cartan/Holst covariance no-go.

---

## 19. Immediate next falsifier

The next calculation should **not** add a free `chi` field.

It should ask whether the already-selected one-parent reference/reduced geometry contains a reconstructible relational functional `chi[z]` solving

\[
\boxed{
D_n\chi=\frac{1-\Omega^{-1}}{a}
}

with fixed boundary data and no independent homogeneous mode.

Then test the induced mixed one-form

\[
\boxed{
\Theta_{mix}^{rad}=Q_r\,d\chi[z]
}

against:

1. constraint rank;
2. affine lapse in the dust+radiation mixture;
3. the scalar/HDA bracket in 3+1;
4. reciprocal sheet exchange;
5. absence of an extra homogeneous canonical pair;
6. canonical scalar/KG stress, where the present simple EOS selector fails.

Status: `OPEN`.

A failure of the cohomological/reconstruction equation in the fixed one-parent phase space would refute this newly found homogeneous escape.  A PASS would provide the first explicit nontrivial Route-B mechanism reproducing the source-audited Janus radiation factor without a second graviton.

---

## Claim-status summary

- `CONJECTURE`: the projective normal-velocity formula `b=a/(1-a D_n chi)` is a viable completion ansatz beyond minisuperspace.
- `PROVED_HERE`: its exact FLRW stress Jacobian is `(A,B,C,D)=(1,1-Omega,0,Omega)`.
- `PROVED_HERE`: dust receives only the determinant factor and radiation receives exactly the additional `Omega=b/a` factor.
- `PROVED_HERE`: the weak coefficient is `upsilon_1=-2r` when `a D_n chi=-2 epsilon r+...`.
- `PROVED_HERE`: for constant-`w` matter, homogeneous lapse affinity of this ansatz holds on a nontrivial branch iff `w=0` or `w=1/3`.
- `PROVED_HERE`: radiation satisfies `H_r^-=NQ_r/a-Q_r dot chi` exactly.
- `PROVED_HERE`: in the cyclic-charge homogeneous fluid reduction the velocity term is absorbed by `theta'=theta+chi`, or becomes a boundary term after fixed-charge Routh reduction.
- `PROVED_HERE`: the homogeneous dust/radiation source target and lapse projectability therefore PASS for the declared reduced class.
- `REFUTED`: this minimal ansatz is projectable for arbitrary constant-`w` matter.
- `OPEN`: construct `chi` as a Diff-equivariant reconstructed functional of the existing gravitational state with fixed boundary data and no new DOF.
- `OPEN`: reciprocal two-sheet action, 3+1 HDA closure, and canonical KG matter.
