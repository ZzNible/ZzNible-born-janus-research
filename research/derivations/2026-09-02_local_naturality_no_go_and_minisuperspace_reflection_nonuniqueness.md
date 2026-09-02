# Local-naturality no-go and minisuperspace reflection nonuniqueness

**Date:** 2026-09-02

This pass refines the previous claim that exact Janus dust would require a new physical length scale. The correct statement is narrower and stronger in the right place:

1. an exact dust reflection is locally easy to construct in a one-degree-of-freedom Hamiltonian system and is therefore not, by itself, evidence for a viable field completion;
2. what fails is its realization as one boundary-condition-independent, finite-jet/local, spatially natural, `C^1` readout that extends through the flat-slice Minkowski vacuum;
3. the apparent length `L_*` in the FLRW jet is better interpreted as a synchronization/section parameter unless an independent physical principle fixes it;
4. anti-symplecticity does not remove this synchronization freedom.

All important statements use the project status vocabulary.

---

## 1. Homogeneous restriction of a local natural `F[q,K]`

Let a preferred-foliation readout be a finite-jet spatially natural tensor functional

\[
q^-_{ij}=\mathscr F_{ij}[q,K_{kl}]
\]

which is `C^1` in a neighbourhood of flat data and carries no external background tensor.

On homogeneous/isotropic hyperbolic CMC data

\[
q_{ij}=a^2\gamma_{ij},
\qquad
{}^{(3)}R=-\frac6{a^2},
\qquad
K_{ij}=-\frac va q_{ij},
\qquad
K=-\frac{3v}{a},
\]

isotropy forces

\[
\boxed{q^-_{ij}=B(a,v)^2 q_{ij}}
\]

for a scalar `B`; equivalently `b=aB`.

Status: `PROVED_HERE` by isotropy/naturality.

All spatial derivatives of the homogeneous curvature/extrinsic-curvature invariants vanish. Therefore the homogeneous restriction of a finite-jet local natural readout depends only on scalar combinations of `R`, `K` and their algebraic contractions.

Status: `PROVED_HERE`.

---

## 2. Scale-free local-natural theorem

Assume first that the readout contains no dimensionful coupling/scale. Since `B=b/a` is dimensionless, on homogeneous data it can depend only on dimensionless ratios such as

\[
\frac{K^2}{-{}^{(3)}R}=\frac32v^2
\]

and the orientation sign of `K`.

Hence on one oriented expanding branch

\[
\boxed{B=B(v),\qquad b=a f(v).}
\]

Status: `PROVED_HERE` under the scale-free/local-natural assumptions.

The previous exact-dust calculation proved that no `C^1` map `b=a f(v)` with `f(1)=1` can satisfy

\[
\dot b^2=1+\frac{a(1-v^2)}{b}
\]

while the plus branch obeys

\[
\dot a=v,
\qquad
\dot v=\frac{1-v^2}{2a}.
\]

Therefore

\[
\boxed{
\text{finite-jet local natural}
+\text{scale-free}
+\text{regular}
+\text{exact Janus dust}
}
\]

is

\[
\boxed{\texttt{REFUTED}}.
\]

Status: `PROVED_HERE` / `REFUTED`.

This is the genuine 3+1 meaning of the earlier scale-free FLRW no-go.

---

## 3. Allowing a fixed length does not give a `C^1` extension to flat-slice Minkowski

Allow one fixed length `L`. A local dimensionless homogeneous coefficient may then be written schematically

\[
B=\mathcal B(x,y,\ldots),
\qquad
x=L^2{}^{(3)}R,
\qquad
y=LK,
\]

where omitted homogeneous finite-jet invariants are algebraic functions of the same small quantities.

For the exact dust reflection, write

\[
s=1-v^2.
\]

The previously derived regular FLRW jet is

\[
\boxed{
B(a,v)=1+s\ln\frac{a}{L_*}+O(s^2).
}
\]

Thus

\[
\boxed{
\left.\partial_sB\right|_{s=0}=\ln\frac{a}{L_*}.
}
\]

Status: `PROVED_HERE`.

Along the Milne hyperboloids as `a -> infinity`,

\[
x\to0,
\qquad
y\to0,
\]

and at fixed `a` changing `s` leaves `x` fixed while

\[
y(s)=y_0\sqrt{1-s},
\qquad
\left.\partial_s y\right|_0=-\frac12y_0=O(L/a).
\]

If `mathcal B` has a `C^1` extension at `(x,y)=(0,0)`, its first derivatives are bounded there. Hence

\[
\boxed{
\left.\partial_sB\right|_{s=0}\longrightarrow0
\quad(a\to\infty).
}
\]

But exact dust requires

\[
\left.\partial_sB\right|_{s=0}
=\ln(a/L_*)\to+\infty.
\]

Contradiction.

Therefore an exact-dust local finite-jet readout cannot extend `C^1` from the hyperbolic Milne family to the standard flat-slice Minkowski point `R=K=0`, even after adding a fixed reference length.

\[
\boxed{
\text{local finite-jet exact dust}
+\text{flat-vacuum }C^1\text{ regularity}
=\texttt{REFUTED}.
}
\]

Status: `PROVED_HERE` / `REFUTED` under the stated assumptions.

Any dependence on ratios such as `K^2/R` or logarithms such as `ln|R|` evades the bounded-derivative argument only by being non-`C^1` at `(R,K)=(0,0)`.

Status: `PROVED_HERE`.

---

## 4. Important scope correction: exact dust itself is not obstructed

The previous result must not be overinterpreted. Consider the reduced dust Hamiltonian in canonical variables

\[
\boxed{
H_M(a,p)=-\frac{p^2}{12a}+3a.
}
\]

Its Hamilton equations give

\[
\dot a=-\frac{p}{6a}=v,
\qquad
\dot v=\frac{1-v^2}{2a},
\]

and

\[
\boxed{H_M=3C,\qquad C=a(1-v^2).}
\]

Status: `PROVED_HERE`.

Near any regular point of the Milne hypersurface `C=0` with `a>0`, one has `dC != 0` and the Hamiltonian vector field is nonzero. The Hamiltonian flow-box / Darboux theorem therefore supplies local coordinates `(tau,C)` such that

\[
X_{H_M}=\partial_\tau,
\qquad
\Omega=3\,d\tau\wedge dC.
\]

Status: `KNOWN_THEOREM` + `PROVED_HERE` application.

In those coordinates define

\[
\boxed{
R_\Delta:(\tau,C)\mapsto(\tau+\Delta(C),-C).
}
\]

Then

\[
H_M\circ R_\Delta=-H_M.
\]

Status: `PROVED_HERE`.

Thus local exact reflection of the dust invariant is always possible on the reduced one-DOF system.

The earlier stronger-sounding proposition

> exact Janus dust is itself incompatible with a regular one-phase-space map

is therefore

\[
\boxed{\texttt{REFUTED}}.
\]

The correct obstruction is the **local-natural field-level extension through the flat-slice vacuum**, not reduced existence.

---

## 5. Anti-symplecticity leaves the synchronization arbitrary

For

\[
R_\Delta:(\tau,C)\mapsto(\tau+\Delta(C),-C),
\]

one has

\[
R_\Delta^*\Omega
=3(d\tau+\Delta'(C)dC)\wedge(-dC)
=-\Omega.
\]

Therefore every such map is anti-symplectic.

Status: `PROVED_HERE`.

It is an involution iff

\[
\boxed{\Delta(-C)=-\Delta(C).}
\]

Status: `PROVED_HERE`.

Consequently the conditions

\[
\boxed{
H\to-H,
\qquad
R^*\Omega=-\Omega,
\qquad
R^2=I
}
\]

do **not** select a unique dust deck. They leave an arbitrary odd synchronization function `Delta(C)`.

Status: `PROVED_HERE`.

This is the reduced form of a genuine completion ambiguity, not a new local degree of freedom.

---

## 6. Why the apparent `L_*` is a synchronization/section parameter

The exact time-of-flight coordinates used previously are singular as smooth flow-box coordinates at `C=0`; regularizing the physical readout required a term schematically

\[
\Delta(C)\sim C\ln|C|+\cdots.
\]

Changing the reference scale inside the logarithm changes `Delta` by a term linear in `C`.

Equivalently, the first regular dust jet

\[
F=a+a(1-v^2)\ln(a/L_*)+\cdots
\]

changes under `L_* -> e^\alpha L_*` by

\[
\delta F=-\alpha\,C+\cdots.
\]

This is precisely an orbit-dependent synchronization shift at first order.

Status: `PROVED_HERE`.

Therefore `L_*` should **not yet** be called a new fundamental physical length. It parametrizes a choice of synchronization/section unless another physical law fixes it.

Status: `PROVED_HERE` as a scope correction.

Whether Janus primeval matching fixes such a section is still

\[
\boxed{\texttt{CONJECTURE}}.
\]

---

## 7. Genericity of separate minisuperspace decks

The same argument is not special to dust. For any regular autonomous one-degree-of-freedom Hamiltonian `H_w` with `dH_w != 0`, local canonical coordinates `(tau,H_w)` exist. Hence a local anti-symplectic energy reflection

\[
(\tau,H_w)\mapsto(\tau,-H_w)
\]

can always be constructed.

Status: `KNOWN_THEOREM` + `PROVED_HERE` application.

Therefore the existence of **separate** exact one-phase-space FLRW decks for dust and radiation is not, by itself, strong evidence for a 3+1 Janus completion: such reduced reflections are generic in one DOF.

Status: `PROVED_HERE`.

What is genuinely restrictive is demanding **one and the same** matter-independent readout for more than one dynamical phase. The project already proved that no regular instantaneous `F(a,dot a)` can intertwine both the published dust and 2021 radiation flows near Milne.

Status: prior `REFUTED`.

Thus the two-era universality no-go is the meaningful minisuperspace result; the separate deck constructions are benchmarks, not validation.

---

## 8. Updated architecture

The narrow candidate class should now be written more honestly as

\[
\boxed{
q_-=\mathscr F[q,K;\mathfrak b]
}
\]

where `mathfrak b` denotes global boundary/foliation/synchronization data and is **not** a new local canonical field.

Status: `CONJECTURE`.

The local field-level requirements remain:

- spatial-Diff equivariance;
- two gravitational DOF;
- common TT sector;
- odd constrained scalar response;
- no explicit dangerous `pi_TT` momentum dependence;
- regular weak-field readout at flat-slice Minkowski.

The cosmological exact-dust branch can only be retained if the global datum `mathfrak b` supplies a nonlocal synchronization/section not representable by one regular finite-jet local formula through the flat vacuum.

Status: `PROVED_HERE` under the local-natural no-go assumptions.

This does not yet solve the radiation/pressure sector. Because the same global cosmological boundary sector applies across dust and radiation, it does not by itself evade the previously proved two-era universality no-go.

Status: `PROVED_HERE`.

---

## 9. Next high-value test

The remaining non-tautological problem is therefore to construct the **field-level scalar reflection**, not another reduced FLRW deck.

The next test should ask whether, after solving the York/CMC scalar constraint on one preferred leaf, there exists a regular spatially nonlocal but instantaneous map

\[
\mathscr F_{scalar}[q,K;\mathfrak b]
\]

whose linearization is the Janus scalar reflection, whose TT homogeneous data are untouched, and whose full phase-space adjoint source remains stable for pressure matter.

If every such elliptic scalar reflection is merely a choice of section/Green operator with unrestricted functional ambiguity, the branch becomes nonpredictive unless a Born/JSG principle selects the section.

Status: `CONJECTURE` / next falsification target.
