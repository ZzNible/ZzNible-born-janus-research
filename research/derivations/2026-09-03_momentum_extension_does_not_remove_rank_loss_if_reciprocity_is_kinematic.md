# Momentum extension does not remove the FLRW rank loss if reciprocal geometry is imposed kinematically on the whole phase space

**Date:** 2026-09-03

## Main result

The previous note found a rank loss at

\[
\Omega=\frac12
\]

for every q/lapse-only off-shell FLRW readout that:

- has physical reciprocal geometry `b=A_*^2/a`, `L=(b/a)N`;
- reproduces both Janus dust and radiation source scalings through the lapse chain rule.

A natural escape was to enlarge the map with the already-existing homogeneous canonical momentum. This note shows that this does **not** help if reciprocal metric/lapse relations are imposed as kinematic identities for every momentum value.

Therefore a successful momentum escape must be stronger:

\[
\boxed{
\text{the physical metric/lapse readout itself must depend on }p/K,
}
\]

or reciprocal geometry must hold only on a constraint/solution submanifold, not as an identity on the full parent phase space.

---

## 1. Canonical variables

Set

\[
q:=\ln(a/A_*),
\qquad p:=p_q.
\]

Then

\[
a=A_*e^q.
\]

The reciprocal spatial rule is

\[
\boxed{q_-=-q}
\]

because

\[
b=A_*e^{q_-}=A_*e^{-q}=A_*^2/a.
\]

The lapse magnitude is

\[
\boxed{L:=|N_-|=e^{-2q}N}.
\]

Let the enlarged off-shell map be

\[
\boxed{
F:(N,q,p)\mapsto(L,Q,P),
}
\]

with `Q=q_-` and `P=p_-`.

---

## 2. Strong kinematic reciprocity hypothesis

Assume that on the parent gauge slice `N=1`, for **all** `(q,p)`,

\[
\boxed{L(1,q,p)=e^{-2q}},
\]

\[
\boxed{Q(1,q,p)=-q}.
\]

This is the strongest reading of the reciprocal global geometry: the physical minus metric is fixed by the plus configuration independently of the parent momentum.

Status: hypothesis under test.

It immediately implies tangentially along the `N=1` slice

\[
\boxed{L_p=0,\qquad Q_p=0},
\]

\[
\boxed{L_q=-2e^{-2q},\qquad Q_q=-1}.
\]

Status: `PROVED_HERE`.

The dust+radiation source matching from the previous note fixes the transverse lapse derivatives

\[
\boxed{L_N=1},
\]

and, since `B=A_*e^Q`,

\[
\boxed{Q_N=e^{2q}-1}.
\]

Status: prior/current `PROVED_HERE`.

---

## 3. Full 3x3 Jacobian

On the physical slice the Jacobian has the form

\[
DF=
\begin{pmatrix}
1&-2e^{-2q}&0\\[1mm]
e^{2q}-1&-1&0\\[1mm]
P_N&P_q&P_p
\end{pmatrix}.
\]

Its determinant is independent of the entire momentum-output row except for the factor `P_p`:

\[
\det DF
=P_p\left[
-1+2e^{-2q}(e^{2q}-1)
\right].
\]

Hence

\[
\boxed{
\det DF=P_p\left(1-2e^{-2q}\right).
}
\]

Since

\[
\Omega=e^{-2q},
\]

\[
\boxed{
\det DF=P_p(1-2\Omega).
}
\]

Status: `PROVED_HERE`.

At

\[
\boxed{\Omega=\frac12},
\]

one has

\[
\boxed{\det DF=0}
\]

for every finite `P_p`, regardless of `P_N` or `P_q`.

Status: `PROVED_HERE`.

Thus merely adding a momentum output does not repair the rank loss.

---

## 4. Anti-symplectic canonical sheet map makes the conclusion stronger

For the homogeneous canonical pair,

\[
\Omega_{can}=dq\wedge dp.
\]

The natural Janus reflection

\[
(q,p)\mapsto(-q,+p)
\]

satisfies

\[
\boxed{F^*\Omega_{can}=-\Omega_{can}}.
\]

Status: `PROVED_HERE`.

If the full physical canonical map on `N=1` is exactly

\[
Q=-q,
\qquad P=p,
\]

then

\[
P_p=1,
\]

and therefore

\[
\boxed{\det DF=1-2\Omega}.
\]

It still vanishes at `Omega=1/2`.

Status: `PROVED_HERE`.

Hence anti-symplecticity cannot repair the problem while `L,Q` remain momentum-independent on the physical slice.

---

## 5. General theorem

Consider any smooth enlarged readout

\[
F:(N,q,p^A)\mapsto(L,Q,P^A)
\]

with any finite number of pre-existing canonical momentum coordinates `p^A`.

If on `N=1`

\[
L=e^{-2q},
\qquad Q=-q
\]

for every `p^A`, then

\[
L_{p^A}=Q_{p^A}=0.
\]

The first two rows of `DF` therefore have support only in the `(N,q)` columns. If the dust+radiation matching makes those two rows linearly dependent at `Omega=1/2`, no additional rows `P^A` can restore the rank of `DF`: the first two output differentials themselves are dependent.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

So the obstruction persists for any finite enlargement by momentum outputs as long as the physical metric/lapse readout is kinematically configuration-only.

---

## 6. Minimal escape theorem

To remove the rank loss while retaining exact dust+radiation source matching, at least one of the following must occur at/near the problematic point:

1. `L_p != 0` on the physical domain;
2. `Q_p != 0` on the physical domain;
3. reciprocal relations `Q=-q`, `L=e^{-2q}N` hold only on a lower-dimensional constraint/solution submanifold rather than for all parent phase-space states;
4. the physical domain never contains `Omega=1/2`;
5. exact dust or radiation Janus matching is abandoned.

Status: `PROVED_HERE` as exhaustive alternatives under the smooth finite-dimensional minisuperspace assumptions.

Options 1--3 are the only ones compatible with preserving the intended phenomenology over a generic finite range of scale factors.

---

## 7. Interpretation for the full Born-Janus program

This homogeneous result aligns with the earlier 2PM/HDA conclusion:

> `K` dependence is not merely an optional technical repair; if the reciprocal zero-mode branch is to survive exact matter matching globally, the physical readout must become genuinely phase-space/history dependent.

Status: `PROVED_HERE` for the homogeneous necessity under current assumptions; full 3+1 extrapolation is `CONJECTURE`.

Importantly, this does **not** add a second gravitational DOF. Dependence on the parent `K` or canonical momentum uses the one existing gravitational phase space.

Status: `PROVED_HERE` for DOF counting.

---

## 8. New precise target

Do not try another q-only lapse ansatz.

Instead define the reciprocal relation as an **on-shell benchmark**, not a kinematic identity:

\[
\boxed{
Q(N,q,p)\big|_{\mathcal C=0,\,N=1}=-q,
}
\]

\[
\boxed{
L(N,q,p)\big|_{\mathcal C=0,\,N=1}=e^{-2q}.
}
\]

Off the constraint surface allow genuine `p` dependence.

Then impose:

1. dust+radiation parent lapse-source matching;
2. anti-symplecticity of the reduced `(q,p)` deck;
3. `F^2=I` on the doubled sheet structure;
4. scalar-constraint intertwining;
5. nonsingular full Jacobian.

The next calculation should solve this first-jet system around a generic point and determine whether the required `p` dependence is compatible with the one-parent scalar constraint or reproduces the earlier Legendre/Dirac obstruction.
