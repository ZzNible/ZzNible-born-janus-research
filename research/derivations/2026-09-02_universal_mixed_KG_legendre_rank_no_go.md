# Universal mixed-KG Legendre-rank no-go for the lapse-midpoint class

**Date:** 2026-09-02

This pass closes the loophole left by pure-potential rank avoidance. Even though nonlinear lapse-midpoint functions `g(x)` can avoid the Legendre zero on the homogeneous pure-potential KG branch, **no regular involutive lapse-midpoint with the required weak-field Janus derivative can keep the geometric auxiliary-K Legendre map nondegenerate for all positive-energy homogeneous canonical KG states near the weak-field midpoint**.

The obstruction uses mixed KG states with both kinetic and potential energy. It is analytic and local in `x=ln u`, but it occurs at finite matter amplitude.

All important statements use the project status vocabulary.

---

## 1. General lapse-midpoint class

Keep

\[
q_-=u^8q,
\qquad
N_-=-e^{g(x)}N,
\qquad
x=\ln u,
\]

with

\[
\boxed{g(-x)=-g(x)},
\qquad
\boxed{g'(0)=-4}.
\]

Status: candidate class `CONJECTURE`; involution and weak-field conditions `PROVED_HERE`.

For homogeneous canonical KG matter define

\[
A:=\frac{p_\phi^2}{2V}\ge0,
\qquad
C:=\frac{V}{2}m^2\phi^2\ge0.
\]

The parent-weighted minus Hamiltonian splits into

\[
\boxed{
M_-=T_A+T_C
}
\]

with

\[
\boxed{
T_A=e^{g(x)-12x}A,
\qquad
T_C=e^{g(x)+12x}C.
}
\]

Status: `PROVED_HERE`.

Define positive normalized amplitudes

\[
r_A:=\mu T_A/(VK^2),
\qquad
r_C:=\mu T_C/(VK^2).
\]

Status: definition.

---

## 2. Constraint coefficients

Let

\[
p(x):=g'(x),
\qquad
p'(x)=g''(x).
\]

For the kinetic term,

\[
KT_{A,K}=-\frac12(p-12)T_A,
\]

so its coefficient in the geometric auxiliary scalar constraint is

\[
\boxed{
d_A(x)=5-\frac12p(x).}
\]

For the potential term,

\[
KT_{C,K}=-\frac12(p+12)T_C,
\]

so

\[
\boxed{
d_C(x)=-7-\frac12p(x).}
\]

Status: `PROVED_HERE`.

The homogeneous geometric constraint divided by `K^2` is therefore

\[
\boxed{
-\frac13+\frac1{3y}
+d_A r_A+d_C r_C=0,
\qquad
y=e^{-4x}.
}
\]

Equivalently,

\[
\boxed{
d_A r_A+d_C r_C=c_0(x),}
\]

with

\[
\boxed{
c_0(x)=\frac{y-1}{3y}.}
\]

On the sub-Milne side `x>0`, one has `c_0<0`.

Status: `PROVED_HERE`.

At the weak-field midpoint,

\[
p(0)=-4,
\]

so

\[
\boxed{d_A(0)=7>0,
\qquad d_C(0)=-5<0.}
\]

By continuity, there exists `delta>0` such that for all `0<x<delta`,

\[
\boxed{d_A>0,\qquad d_C<0.}
\]

Status: `PROVED_HERE`.

Thus kinetic and potential KG contributions enter the corrected geometric scalar constraint with opposite signs near the midpoint.

---

## 3. General Legendre Hessian coefficients

The dimensionless second-K derivatives are

\[
\boxed{
Q_A
=\frac14\left[p^2-22p+p'+120\right],
}
\]

\[
\boxed{
Q_C
=\frac14\left[p^2+26p+p'+168\right].
}
\]

Status: prior/current `PROVED_HERE`.

The auxiliary Legendre factor is

\[
\boxed{
D_K
=\frac23-Q_A r_A-Q_C r_C.
}
\]

Status: `PROVED_HERE`.

At `x=0`, oddness gives `p'(0)=g''(0)=0`, so

\[
\boxed{Q_A(0)=56,\qquad Q_C(0)=20.}
\]

Status: `PROVED_HERE`.

---

## 4. Parameterize all positive mixed KG states on the constraint

For `0<x<delta`, set

\[
z:=\frac{r_A}{r_C}\ge0.
\]

The scalar constraint gives

\[
\boxed{
r_C(z)=\frac{c_0}{d_Az+d_C}.}
\]

Because `c_0<0`, positivity `r_C>0` requires

\[
0\le z<z_{max},
\]

where

\[
\boxed{z_{max}:=-\frac{d_C}{d_A}>0.}
\]

Status: `PROVED_HERE`.

As

\[
z\to z_{max}^{-},
\]

the denominator tends to zero from below and therefore

\[
\boxed{r_C\to+\infty,\qquad r_A\to+\infty.}
\]

Status: `PROVED_HERE`.

This corresponds to arbitrarily large positive kinetic and potential KG energies whose **constraint contributions almost cancel** because `d_A` and `d_C` have opposite signs.

Status: `PROVED_HERE`.

Canonical homogeneous KG initial data can realize arbitrary positive ratios `A/C` and arbitrary common amplitude by choosing `(p_phi,phi)` appropriately.

Status: `PROVED_HERE`.

Thus the entire interval `0<=z<z_max` is physically realizable by positive-energy canonical KG data at the level of homogeneous initial data.

Status: `PROVED_HERE`.

---

## 5. Sign controlling the high-amplitude limit

Along the constraint,

\[
D_K(z)
=\frac23
-c_0\frac{Q_Az+Q_C}{d_Az+d_C}.
\]

Status: `PROVED_HERE`.

At the cancellation endpoint `z=z_max`, the numerator tends to

\[
Q_Az_{max}+Q_C
=Q_C-Q_A\frac{d_C}{d_A}
=\frac{S}{d_A},
\]

where

\[
\boxed{S:=Q_Cd_A-Q_Ad_C.}
\]

Direct algebra gives the exact simplification

\[
\boxed{
S(x)
=-3\left[p(x)^2+4p(x)-p'(x)-140\right].
}

Status: `PROVED_HERE`.

At the midpoint,

\[
p(0)=-4,
\qquad p'(0)=0,
\]

hence

\[
\boxed{S(0)=420>0.}
\]

Status: `PROVED_HERE`.

Therefore, by continuity, after shrinking `delta` if necessary,

\[
\boxed{S(x)>0}
\]

for every `0<x<delta`.

Status: `PROVED_HERE`.

Since `d_A>0`, the numerator `Q_Az+Q_C` has a strictly positive limit at `z_max`.

Status: `PROVED_HERE`.

But the denominator `d_Az+d_C` tends to zero from below, so

\[
\boxed{
\frac{Q_Az+Q_C}{d_Az+d_C}
\to-\infty.
}
\]

Because `c_0<0`,

\[
\boxed{D_K(z)\to-\infty}
\]

as `z->z_max^-`.

Status: `PROVED_HERE`.

---

## 6. Existence of a rank-loss state for every admissible g

For fixed sufficiently small `x>0`, at the pure-potential endpoint `z=0`,

\[
D_K(0)\to\frac23
\]

as `x->0+`.

Therefore, after possibly shrinking `delta` again,

\[
\boxed{D_K(0)>0}
\]

for every `0<x<delta`.

Status: `PROVED_HERE`.

On the same fixed `x`, Section 5 shows

\[
D_K(z)\to-\infty
\]

as `z->z_max^-`.

By continuity in `z`, there exists

\[
\boxed{z_*(x)\in(0,z_{max})}
\]

such that

\[
\boxed{D_K(z_*)=0.}
\]

Status: `PROVED_HERE`.

The corresponding state has finite positive `r_A,r_C` because the root occurs strictly before `z_max`.

Status: `PROVED_HERE`.

Thus for **every** regular odd lapse-midpoint function satisfying

\[
g'(0)=-4,
\]

there exist positive-energy homogeneous canonical KG data arbitrarily close in geometry to the weak-field midpoint for which the geometric auxiliary-K Legendre block loses rank.

\[
\boxed{
\text{uniform Legendre rank on all positive KG states}
=\texttt{REFUTED}.
}

Status: `PROVED_HERE` / `REFUTED`.

---

## 7. What this no-go does and does not say

The geometry can be chosen arbitrarily close to the weak-field midpoint (`x>0` arbitrarily small), but the matter amplitudes required by the near-cancellation construction become large as `x->0` and/or `z->z_max`.

Status: `PROVED_HERE`.

Therefore this theorem does **not** refute the small-geometry **and small-matter** perturbative completion previously established.

Status: `PROVED_HERE`.

It refutes the stronger ambition that the current CMC-Yamabe spatial reflection plus any matter-independent involutive lapse-midpoint `g(x)` can define a regular geometric Legendre map for **all** positive-energy canonical KG states.

Status: `REFUTED`.

The obstruction is not an EOS label issue and cannot be removed by merely changing the nonlinear shape of `g` while preserving the same matter-independent weak-field readout.

Status: `PROVED_HERE`.

---

## 8. Minimal assumptions that can be changed

At least one of the following assumptions must be relaxed to evade the theorem:

1. **all positive KG states are admissible** — impose a bound on matter amplitude/composition so the near-cancellation region is excluded;
2. **the lapse readout is matter-independent** — allow `g` or the midpoint to react explicitly to matter state, at the cost of weakening the gravity-only reconstruction principle;
3. **the spatial midpoint is the vacuum CMC-Yamabe condition** `Rbar=-(2/3)K^2` — modify the midpoint equation so kinetic and potential matter do not enter the geometric Legendre relation with opposite signs;
4. **K is an auxiliary geometric mean curvature entering the matter readout** — choose a different nonpropagating scalar Born variable;
5. **canonical KG is the required universal matter test class** — restrict the completion to a narrower matter theory.

Status: logical exits `PROVED_HERE`.

Among these, modifying the spatial midpoint/Born scalar is the cleanest route if one wants to preserve both ordinary canonical matter and a gravity-only readout.

Status: `CONJECTURE`.

---

## 9. Consequence for the explicit rank-avoidance family

The family

\[
g_a'(x)=-14+10e^{-ax^2}
\]

can avoid the pure-potential rank zero and remains useful as a diagnostic.

Status: prior `NUMERICAL_EVIDENCE`.

However the universal mixed-KG theorem applies to it as well because it has

\[
g_a'(0)=-4,
\qquad g_a''(0)=0.
\]

Therefore no choice of parameter `a` makes this family uniformly regular for all mixed positive-energy homogeneous KG states.

Status: `PROVED_HERE`.

The pure-potential escape was real but insufficient.

---

## 10. Updated frontier

The lapse function `g` is no longer the highest-value freedom to optimize. The obstruction is rooted in the **vacuum CMC-Yamabe midpoint plus geometric-K matter dependence**.

The next decisive question is whether there exists a modified elliptic midpoint condition

\[
\boxed{
\mathcal Y_{Born}[q,K,u]=0
}

which simultaneously:

- has the same flat linear scalar reflection `Gamma_J`;
- leaves TT data common;
- is spatial-Diff natural;
- depends on no new propagating field;
- yields a regular auxiliary Legendre map for arbitrary canonical KG states;
- and retains an involutive or otherwise uniquely selected Born pairing.

Existence is `CONJECTURE`.

If no such midpoint exists under reasonable locality/ellipticity assumptions, the entire preferred-foliation CMC/Born completion would acquire a much stronger no-go.