# General lapse-midpoint function and an explicit homogeneous rank-avoidance family

**Date:** 2026-09-02

This pass studies the full involutive lapse-midpoint class

\[
N_-=-\ell(u)N,
\qquad
\ell(u)>0,
\]

with

\[
\ell(u)\ell(u^{-1})=1.
\]

Writing

\[
x:=\ln u,
\qquad
\ell(e^x)=e^{g(x)},
\]

this is equivalent to

\[
\boxed{g(-x)=-g(x)}.
\]

The weak-field Newtonian sign fixes only

\[
\boxed{g'(0)=-4}.
\]

The main result is that the Legendre-rank loss found for the simple reciprocal choice `g=-4x` is not universal. There exists a concrete odd family with the same weak-field derivative for which the homogeneous pure-potential KG Legendre factor stays positive in the tested physical branch.

All important statements use the project status vocabulary.

---

## 1. Homogeneous KG Hamiltonian for general lapse midpoint

Keep the spatial Yamabe readout

\[
q_-=u^8q.
\]

For homogeneous KG matter define

\[
A:=\frac{p_\phi^2}{2V},
\qquad
C:=\frac{V}{2}m^2\phi^2.
\]

The minus KG Hamiltonian seen by the single parent lapse is

\[
\boxed{
M_-
=e^{g(x)}\left(e^{-12x}A+e^{12x}C\right),
\qquad x=\ln u.
}
\]

Status: `PROVED_HERE`.

For the Yamabe midpoint on homogeneous hyperbolic CMC data,

\[
\boxed{e^{-4x}=\frac{a^2K^2}{9}=:y.}
\]

Status: prior `PROVED_HERE`.

At fixed `V`,

\[
\frac{dx}{dK}=-\frac1{2K}.
\]

Status: `PROVED_HERE`.

---

## 2. Second K derivative for a general term

For a term of the form

\[
T=e^{h(x)}Q,
\]

with `Q` independent of `K`, one finds

\[
\boxed{
K^2\frac{T_{,KK}}{T}
=\frac14\left(h'^2+h''\right)+\frac12h'.
}
\]

Status: `PROVED_HERE`.

Therefore for the KG kinetic term, where

\[
h_A=g-12x,
\]

one gets

\[
\boxed{
Q_A
:=K^2\frac{T_{A,KK}}{T_A}
=\frac14\left[g'^2-22g'+g''+120\right].
}
\]

For the KG potential term, where

\[
h_C=g+12x,
\]

one gets

\[
\boxed{
Q_C
:=K^2\frac{T_{C,KK}}{T_C}
=\frac14\left[g'^2+26g'+g''+168\right].
}
\]

Status: `PROVED_HERE`.

At the weak-field point `x=0`, oddness gives `g''(0)=0` and the Janus lapse sign gives `g'(0)=-4`, hence

\[
\boxed{Q_A(0)=56,\qquad Q_C(0)=20.}
\]

Status: `PROVED_HERE`.

Thus every admissible nonlinear completion shares the same local quadratic K-response at the exact midpoint; nonlinear freedom only enters away from `x=0`.

---

## 3. Pure-potential geometric auxiliary constraint

Consider the clean certificate

\[
A=0,
\qquad C>0.
\]

Then

\[
M_-=e^{g(x)+12x}C.
\]

Define

\[
p(x):=g'(x).
\]

Since

\[
KM_{,K}=-\frac12(p+12)M,
\]

the geometric auxiliary scalar constraint becomes

\[
\boxed{
-\frac13K^2+\frac3{a^2}+c(x)\epsilon_-=0,
}
\]

with

\[
\boxed{
c(x):=-7-\frac12p(x),}
\]

and

\[
\epsilon_-:=\mu M_-/V>0.
\]

Status: `PROVED_HERE`.

Using

\[
y=e^{-4x}=\frac{a^2K^2}{9},
\]

the constraint gives

\[
\boxed{
\frac{\epsilon_-}{K^2}
=\frac{y-1}{3yc(x)}.
}
\]

Status: `PROVED_HERE`.

On the sub-Milne branch `x>0`, hence `0<y<1`, positivity of `epsilon_-` requires

\[
\boxed{c(x)<0\iff p(x)>-14.}
\]

Status: `PROVED_HERE`.

---

## 4. General Legendre factor

For pure potential matter,

\[
\boxed{
Q_C(x)
=\frac14\left[p^2+26p+p'+168\right].
}
\]

The auxiliary Legendre factor is

\[
D_K
=\frac23-\frac{\mu}{V}M_{,KK}.
\]

Using the constraint,

\[
\boxed{
D_K(x)
=\frac23
-Q_C(x)\frac{y-1}{3yc(x)},
\qquad y=e^{-4x}.
}
\]

Status: `PROVED_HERE`.

For the simple reciprocal power

\[
g(x)=-4x,
\]

this reproduces the previously found finite-field rank-loss surface.

Status: prior/current `PROVED_HERE`.

---

## 5. Explicit involutive family with the same weak-field jet

Consider

\[
\boxed{
g_a'(x)=-14+10e^{-ax^2},\qquad a>0.}
\]

Since `g_a'` is even, the primitive with `g_a(0)=0` is odd:

\[
\boxed{
g_a(-x)=-g_a(x).}
\]

Also

\[
\boxed{g_a'(0)=-4,}
\]

so the weak-field Janus lapse sign is unchanged.

Status: `PROVED_HERE`.

For every finite `x`,

\[
g_a'(x)>-14,
\]

so the pure-potential positive-energy branch condition `c<0` is satisfied.

Status: `PROVED_HERE`.

For this family,

\[
c(x)=-5e^{-ax^2},
\]

and the potential Hessian factor simplifies exactly to

\[
\boxed{
Q_C(x)
=5e^{-ax^2}\left[-1+5e^{-ax^2}-ax\right].
}
\]

Status: `PROVED_HERE`.

Therefore the Legendre factor becomes the closed expression

\[
\boxed{
D_K^{(a)}(x)
=\frac23
+\frac{e^{4x}-1}{3}
\left[1-5e^{-ax^2}+ax\right].
}
\]

Status: `PROVED_HERE`.

This expression is regular at `x=0`, where

\[
D_K^{(a)}(0)=\frac23.
\]

Status: `PROVED_HERE`.

---

## 6. Numerical rank-avoidance certificate

A direct high-resolution scan on

\[
0\le x\le2
\]

for the exact closed expression above gives:

\[
\begin{array}{c|c|c}
a & x_{min} & \min D_K^{(a)}\\
\hline
8 & 0.1483 & 0.12495\\
9 & 0.1354 & 0.18250\\
10 & 0.1248 & 0.22840\\
12 & 0.1082 & 0.29727\\
15 & 0.0908 & 0.36649\\
20 & 0.0721 & 0.43664
\end{array}
\]

Status: `NUMERICAL_EVIDENCE`.

For these tested values, no Legendre-rank zero occurs on the scanned physical pure-potential branch.

Status: `NUMERICAL_EVIDENCE`.

Because the exact expression tends positive and rapidly large at large `x` for this family, the numerics strongly suggest that sufficiently large `a` avoids the rank loss globally on the pure-potential branch. A rigorous analytic lower bound for all `x>=0` has not yet been proved.

Status: `CONJECTURE`.

---

## 7. Consequence for the branch

The proposition

> every odd lapse-midpoint function with `g'(0)=-4` necessarily develops the same homogeneous potential-KG Legendre-rank zero as `g=-4x`

is

\[
\boxed{\texttt{REFUTED}}
\]

by the explicit functional freedom plus the rank-avoidance numerical certificate.

Strictly, the logical refutation of inevitability is not yet global analytic until positivity is proved for all `x`; however the previous claim of an already established universal no-go is definitely unsupported and must be withdrawn.

Status: universal-no-go claim `REFUTED`; global all-x avoidance for the family `CONJECTURE` supported by `NUMERICAL_EVIDENCE`.

Thus the finite-field obstruction refutes the simplest reciprocal choice

\[
g=-4x
\]

but not the whole involutive lapse-midpoint class.

Status: `PROVED_HERE`.

---

## 8. New rigidity question

The price of avoiding rank loss is functional freedom in `g`. Without an independent Born/JSG principle selecting `g`, the theory risks becoming underdetermined.

The mathematically sharp next task is therefore twofold:

1. prove or disprove global positivity of `D_K^{(a)}` for an explicit family such as `g_a`;
2. simultaneously test the kinetic-dominated KG endpoint and mixed `A/C` backgrounds, because avoiding the pure-potential rank zero is not sufficient.

Status: `CONJECTURE` / next task.

A genuine completion should ideally reduce the lapse-midpoint functional freedom to a finite set of parameters or to a unique function by an additional symmetry, variational, or Born-geometry principle.