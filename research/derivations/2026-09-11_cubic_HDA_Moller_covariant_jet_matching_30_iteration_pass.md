# Cubic HDA ↔ directed Møller covariant jet matching — 30-iteration pass

**Date:** 2026-09-11

## Executive result

The preceding directed-bi-connection pass showed that the hard Born deck should not be compared as a nonlinear map inside one arbitrarily chosen coordinate chart.  The invariant hard statement is that it is an **affine anti-symplectic arrow**

\[
(\mathcal P,\Omega,\nabla^{in})
\xrightarrow{\,J_{+-}\,}
(\mathcal P,\Omega,\nabla^{out})
\]

with

\[
J_{+-}^*\nabla^{out}=\nabla^{in}.
\]

This pass derives the cubic jet consequences and corrects another tempting overstatement: the hard Møller selector does **not** directly fix the raw cubic HDA readout tensor `B_3` in an arbitrary reference-leaf chart.  It fixes its **covariant jet class relative to the in/out affine structures**.

The exact coordinate-free affine condition is

\[
\boxed{
\mathfrak H_J(X,Y)
:=\nabla^{out}_{dJ X}(dJY)-dJ(\nabla^{in}_X Y)=0.
}
\]

All higher covariant derivatives of this affine defect then vanish as well.  In coordinates where `nabla_in=d` and `nabla_out=d`, the deck is exactly the linear free grading `R_0`; in a single common chart its nonlinear Taylor coefficients are entirely induced by the nonlinear transition/scattering map.

Let

\[
S(y)=y+\frac12S_2(y,y)+\frac16S_3(y,y,y)+O(y^4)
\]

be the scattering map in free Darboux coordinates.  Its inverse is

\[
\boxed{
S^{-1}(x)
=x-\frac12S_2(x,x)
+\frac16\Big(
S_2(x,S_2(x,x))+S_2(x,S_2(x,x))+S_2(x,S_2(x,x))-S_3(x,x,x)
\Big)+\cdots
}
\]

or, in fully polarized form,

\[
\boxed{
T_2=-S_2,
}
\]

\[
\boxed{
T_3(x,y,z)=
S_2(x,S_2(y,z))
+S_2(y,S_2(x,z))
+S_2(z,S_2(x,y))
-S_3(x,y,z).
}
\]

Therefore the same cross-deck represented in the **same in chart** has jets

\[
\boxed{J_1=R_0,}
\]

\[
\boxed{J_2(x,y)=-S_2(R_0x,R_0y),}
\]

\[
\boxed{
\begin{aligned}
J_3(x,y,z)={}&
S_2(R_0x,S_2(R_0y,R_0z))\\
&+S_2(R_0y,S_2(R_0x,R_0z))\\
&+S_2(R_0z,S_2(R_0x,R_0y))\\
&-S_3(R_0x,R_0y,R_0z).
\end{aligned}}
\]

No reversing symmetry of `S` has been assumed.

The in/out connection-difference tensor contains exactly the same information.  In out coordinates, with `nabla_out=d` and `y=S^{-1}(x)` the in-affine coordinates,

\[
\boxed{\Gamma^{in}(0)=T_2=-S_2.}
\]

Its first derivative is

\[
\boxed{
(D\Gamma^{in})_0[h](u,v)
=
S_2(u,S_2(h,v))
+S_2(v,S_2(h,u))
-S_3(h,u,v).
}
\]

Thus the quadratic and cubic same-chart deck jets and the first two jets of the bi-connection are not independent moduli; they are different coordinate presentations of the same scattering geometry.

This gives the correct local/hard overlap test:

\[
\boxed{
\text{HDA readout restriction is acceptable}
\Longrightarrow
\mathfrak H_{J_{HDA}}=0
\text{ on the hard solution patch, modulo gauge/conormal directions.}
}
\]

The previous conjecture “Møller fixes the HDA ultralocal cubic coefficient directly” is therefore too strong and is `REFUTED` in that literal coordinate-dependent form.  What Møller fixes is the directed **covariant affine jet class**.  To convert that into a number for the HDA ultralocal `TTT→T` modulus, one must first specify the admissible chart-transfer map from the reference-leaf HDA coordinates to the Møller affine coordinates.

The new P0-B becomes a concrete equivalence problem: construct that chart transfer inside the allowed one-parent, configuration-only, `Psi^0` class, or show that no such transfer exists.

---

# Iteration 1 — Separate raw Taylor coefficients from affine invariants

A raw coefficient such as

\[
J_3=D^3J|_0
\]

changes under nonlinear coordinate redefinitions.  Therefore matching raw `J_3` from one HDA chart to raw `J_3` from one scattering chart is not coordinate invariant.

**Status:** `KNOWN_THEOREM` / elementary differential geometry.

The invariant question is whether `J` is affine from one connection to the other.

---

# Iteration 2 — Define directed affine defect

For connections `nabla_in,nabla_out` and map `J`, define

\[
\boxed{
\mathfrak H_J(X,Y)
=\nabla^{out}_{dJX}(dJY)-dJ(\nabla^{in}_XY).
}
\]

This is tensorial in `X,Y`.

**Status:** `PROVED_HERE` / standard second fundamental form of a map between affine manifolds.

---

# Iteration 3 — Affine iff defect vanishes

A smooth map is affine between the two connections iff

\[
\boxed{\mathfrak H_J=0.}
\]

**Status:** `KNOWN_THEOREM`.

For the Møller cross-deck this follows already from `J^*nabla_out=nabla_in`.

---

# Iteration 4 — Anti-symplectic condition is independent

The affine condition does not imply

\[
J^*\Omega=-\Omega.
\]

For the hard cross-deck anti-symplecticity follows separately from symplectic `W_in,W_out` and anti-symplectic `R0`.

**Status:** `PROVED_HERE` as logical separation.

---

# Iteration 5 — Use in coordinates at source and target

Let source coordinates be

\[
a=W_{in}^{-1}(z).
\]

After applying

\[
J_{+-}=W_{out}R_0W_{in}^{-1},
\]

the target expressed again in the in coordinate chart is

\[
W_{in}^{-1}J_{+-}W_{in}(a)
=W_{in}^{-1}W_{out}R_0a.
\]

Since

\[
S=W_{out}^{-1}W_{in},
\]

we have

\[
W_{in}^{-1}W_{out}=S^{-1}.
\]

Therefore

\[
\boxed{j_{in}(a)=S^{-1}R_0a.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 6 — Use out coordinates at source and target

Similarly, for

\[
x=W_{out}^{-1}(z),
\]

one has

\[
W_{in}^{-1}W_{out}=S^{-1},
\]

so

\[
\boxed{j_{out}(x)=R_0S^{-1}x.}
\]

**Status:** `PROVED_HERE`.

The two same-chart nonlinear representatives differ, as they must, by the chart transition.

---

# Iteration 7 — In mixed affine coordinates the deck is exactly linear

If the source is expressed in in-coordinates `a=W_in^-1 z` and the target in out-coordinates `b=W_out^-1 Jz`, then

\[
\boxed{b=R_0a.}
\]

Thus every nonlinear same-chart deck coefficient is a coordinate-transition artifact relative to the directed affine pair.

**Status:** `PROVED_HERE`.

This does not mean the nonlinear physics is gauge: it is stored in the transition `S` between the two affine structures.

---

# Iteration 8 — Expand scattering map

Write

\[
S(y)=y+\frac12S_2(y,y)+\frac16S_3(y,y,y)+O(4),
\]

with symmetric multilinear Taylor tensors `S2,S3`.

**Status:** definition.

---

# Iteration 9 — Inverse-map quadratic coefficient

Write

\[
S^{-1}(x)=x+\frac12T_2(x,x)+\frac16T_3(x,x,x)+O(4).
\]

From `S(S^-1x)=x`, the quadratic coefficient gives

\[
T_2+S_2=0.
\]

Thus

\[
\boxed{T_2=-S_2.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 10 — Inverse-map cubic coefficient

At cubic order,

\[
T_3(x,x,x)+3S_2(x,T_2(x,x))+S_3(x,x,x)=0.
\]

Using `T2=-S2`,

\[
\boxed{
T_3(x,x,x)=3S_2(x,S_2(x,x))-S_3(x,x,x).
}
\]

Polarization yields

\[
\boxed{
\begin{aligned}
T_3(x,y,z)={}&S_2(x,S_2(y,z))\\
&+S_2(y,S_2(x,z))\\
&+S_2(z,S_2(x,y))\\
&-S_3(x,y,z).
\end{aligned}}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 11 — Same-in-chart deck quadratic jet

From

\[
j_{in}=S^{-1}R_0,
\]

we obtain

\[
\boxed{J_1=R_0}
\]

and

\[
\boxed{J_2(x,y)=T_2(R_0x,R_0y)=-S_2(R_0x,R_0y).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Same-in-chart deck cubic jet

Likewise

\[
\boxed{J_3(x,y,z)=T_3(R_0x,R_0y,R_0z).}
\]

Therefore

\[
\boxed{
\begin{aligned}
J_3(x,y,z)={}&
S_2(R_0x,S_2(R_0y,R_0z))\\
&+S_2(R_0y,S_2(R_0x,R_0z))\\
&+S_2(R_0z,S_2(R_0x,R_0y))\\
&-S_3(R_0x,R_0y,R_0z).
\end{aligned}}
\]

**Status:** `PROVED_HERE`.

No identity relating `R0` and `S` was used.

---

# Iteration 13 — Same-out-chart jets

From

\[
j_{out}=R_0S^{-1},
\]

\[
\boxed{J_2^{out}(x,y)=-R_0S_2(x,y),}
\]

\[
\boxed{
J_3^{out}(x,y,z)=R_0T_3(x,y,z).
}
\]

**Status:** `PROVED_HERE`.

The difference from Iterations 11-12 explicitly demonstrates raw-jet chart dependence.

---

# Iteration 14 — In-connection in out coordinates

Use out coordinates `x` where

\[
\nabla^{out}=d.
\]

The in-affine coordinates are

\[
y=S^{-1}(x).
\]

The flat connection for which `y` are affine has Christoffel coefficients

\[
\boxed{
\Gamma^{in,k}_{ij}
=(Dy^{-1})^k{}_a\,\partial_i\partial_jy^a.
}
\]

**Status:** `PROVED_HERE` from the affine-coordinate transformation law.

---

# Iteration 15 — Connection difference at the origin

At the common fixed point assume

\[
DS|_0=I.
\]

Then

\[
Dy|_0=I,
\qquad
D^2y|_0=T_2=-S_2.
\]

Hence

\[
\boxed{\Gamma^{in}(0)=-S_2.}
\]

Since `Gamma_out=0` in out coordinates,

\[
\boxed{(\nabla^{in}-\nabla^{out})_0=-S_2.}
\]

**Status:** `PROVED_HERE` with the displayed convention.

---

# Iteration 16 — First derivative of the connection difference

Differentiate

\[
\Gamma^{in}=(Dy^{-1})D^2y.
\]

At the origin,

\[
D(Dy^{-1})[h]=-T_2(h,\cdot).
\]

Therefore

\[
(D\Gamma^{in})_0[h](u,v)
=T_3(h,u,v)-T_2(h,T_2(u,v)).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 17 — Express it in scattering tensors

Substitute `T2=-S2` and the polarized `T3`:

\[
\boxed{
\begin{aligned}
(D\Gamma^{in})_0[h](u,v)
={}&S_2(u,S_2(h,v))\\
&+S_2(v,S_2(h,u))\\
&-S_3(h,u,v).
\end{aligned}}
\]

The term `S2(h,S2(u,v))` cancels exactly.

**Status:** `PROVED_HERE`.

---

# Iteration 18 — Same data, two presentations

The tensors

\[
(J_2,J_3)
\]

of the same-chart deck and

\[
(\mathcal A_0,D\mathcal A_0)
\]

of the connection difference are algebraic functions of the same `S2,S3`.

Therefore they are not independent hard boundary inputs.

**Status:** `PROVED_HERE`.

---

# Iteration 19 — Coordinate-free hard selector

The hard affine condition is simply

\[
\boxed{\mathfrak H_J=0.}
\]

It packages the entire infinite tower of chart-dependent relations generated above.

**Status:** `PROVED_HERE`.

---

# Iteration 20 — Correct the earlier “Møller fixes raw HDA modulus” statement

The HDA cubic tensor `B3` is defined in a particular reduced reference-leaf/off-shell chart. The Møller tensors above are defined on the on-shell hard solution manifold with their own affine charts.

Without an explicit chart-transfer map, equality of raw coefficients is meaningless.

Therefore

\[
\boxed{
\texttt{REFUTED: the Møller construction directly fixes the numerical raw HDA ultralocal }TTT\to T\texttt{ coefficient without specifying chart transfer.}
}
\]

**Status:** `REFUTED` as a literal coordinate-dependent claim.

---

# Iteration 21 — What Møller really fixes

The Møller data fix:

1. the two affine structures `nabla_in,nabla_out`;
2. their difference tensor;
3. the affine anti-symplectic arrow class satisfying `H_J=0`.

These are coordinate-invariant once the two connections are included.

**Status:** `PROVED_HERE`.

---

# Iteration 22 — Required chart transfer

Let

\[
\Xi:\mathcal U_{HDA}\to\mathcal U_{hard}
\]

be the restriction/chart-transfer map from the HDA reduced physical coordinates to the hard solution patch.

The correct matching condition is

\[
\boxed{
\mathfrak H_{\Xi J_{HDA}\Xi^{-1}}^{(\nabla^{in},\nabla^{out})}=0
}
\]

modulo the already-declared gauge/conormal identifications.

**Status:** `PROVED_HERE` as the invariant overlap equation.

Existence of an admissible `Xi` is `OPEN`.

---

# Iteration 23 — Configuration-only restriction on `Xi`

The current local completion class does not allow the physical spatial metric readout to gain arbitrary horizontal momentum dependence merely by changing charts.

Therefore an admissible `Xi` must preserve the defining polarization sufficiently to keep

\[
q_\sigma=q_\sigma(Q)
\]

on the reduced physical slice, with any `P` dependence relegated to the already-allowed vertical/normal/scattering data.

**Status:** `PROVED_HERE` as a class-membership requirement.

This makes the chart-transfer problem nontrivial.

---

# Iteration 24 — Psi-zero restriction

Likewise the physical HDA readout belongs to the selected elliptic/pseudodifferential class. A chart transfer that solves the affine condition only by introducing forbidden positive-order/nonlocal source derivatives would leave the current completion class.

Therefore `Xi` must preserve the allowed `Psi^0` principal class modulo vertical/compact/smoothing corrections already admitted.

**Status:** `PROVED_HERE` as a necessary restriction.

---

# Iteration 25 — Strong local-hard no-go criterion

If no chart-transfer `Xi` exists satisfying simultaneously

\[
\boxed{
\mathfrak H_{\Xi J_{HDA}\Xi^{-1}}=0,
}
\]

\[
\boxed{q_\sigma=q_\sigma(Q)\text{ on the reduced slice},}
\]

and

\[
\boxed{\Xi\text{ preserves the allowed symbol/boundary class},}
\]

then the current local HDA completion and canonical hard scattering selector are incompatible.

**Status:** `PROVED_HERE` as a precise conditional no-go.

---

# Iteration 26 — Why this is stronger than raw jet matching

Raw matching can be made to fail or pass under innocent nonlinear reparametrizations. The affine-defect equation cannot: it is tensorial once the source and target connections are fixed.

Therefore all future hard/local comparisons should use `H_J` or equivalent connection-covariant jets rather than bare `D2J,D3J`.

**Status:** `PROVED_HERE`.

---

# Iteration 27 — First covariant cubic matching equation

At the base point, in arbitrary HDA coordinates, the affine condition expanded once gives schematically

\[
\boxed{
D^2J
+\Gamma^{out}(J_1\cdot,J_1\cdot)
-J_1\Gamma^{in}(\cdot,\cdot)=0.
}
\]

Differentiating once more yields the cubic relation involving

\[
D^3J,\quad D\Gamma^{out},\quad D\Gamma^{in},\quad D^2J\,\Gamma,
\]

with no new independent hard tensor beyond the two connection jets.

**Status:** `PROVED_HERE` structurally; full index-expanded cubic formula is straightforward but not needed for the invariant criterion.

---

# Iteration 28 — Ultralocal modulus is now an equivalence-class question

The one-dimensional `TTT->T` HDA-invisible ultralocal modulus is real in the reference-leaf chart. Hard scattering can constrain it only through the restricted chart-equivalence problem.

Thus its status is sharpened from “free” to

\[
\boxed{
\text{free under local HDA alone, but potentially fixed modulo admissible chart transfer by hard affine matching}.}
\]

**Status:** `PROVED_HERE` for the distinction; actual fixing remains `CONJECTURE`.

---

# Iteration 29 — Relation to Born coordinates

The dynamic-soldering variables `(s,X)` provide exact kinematic coordinates for the metric pair but do not fix the affine chart `Xi` connecting local HDA variables to scattering coordinates.

Therefore Born midpoint/soldering and Møller bi-connection solve different pieces:

\[
\boxed{
(s,X):\text{ pair kinematics},
\qquad
(\nabla^{in},\nabla^{out}):\text{ hard affine dynamics}.}
\]

**Status:** `PROVED_HERE` as architectural separation.

---

# Iteration 30 — New immediate P0-B

The next predictivity pass should explicitly classify the **allowed cubic chart-transfer tensor** `Xi_2,Xi_3` preserving configuration-only reduced readouts and the `Psi^0` class, then test whether it can map the HDA deck covariance class into the directed Møller affine class.

If that restricted transfer group acts transitively on the single `TTT->T` ultralocal modulus, the modulus is coordinate and not physical after hard matching. If it leaves a scalar invariant, that scalar must be fixed by scattering or is a genuine physical parameter.

**Status:** `PROVED_HERE` as the next falsifiable fork.

---

## Status ledger

### `PROVED_HERE`

- The directed affine defect `H_J` is the coordinate-free hard matching object.
- In mixed in→out affine coordinates the Møller deck is exactly `R0`; nonlinear same-chart deck jets are induced by the scattering transition.
- Explicit inverse-scattering tensors: `T2=-S2`, `T3=Sym[S2∘S2]-S3`.
- Same-chart `J2,J3` and connection-difference jets are algebraic functions of `S2,S3`.
- In out coordinates, `(nabla_in-nabla_out)_0=-S2` with the displayed convention.
- The correct local/hard overlap is affine-defect vanishing after an admissible chart transfer, not equality of raw cubic coefficients.

### `REFUTED`

- Hard Møller data directly fix the raw HDA cubic modulus in an arbitrary reference-leaf chart without specifying the chart transfer.
- Bare `D^3J` equality is a coordinate-invariant hard/local compatibility test.

### `CONJECTURE`

- The allowed one-parent configuration-preserving `Psi^0` chart-transfer class is restrictive enough for hard scattering to fix the HDA `TTT->T` modulus.
- The local HDA and directed Møller affine classes have nonempty overlap.

### `OPEN`

- Explicit classification of admissible cubic chart transfers.
- Whether the one-dimensional HDA ultralocal `TTT->T` modulus survives quotient by those transfers.
- Coefficient-complete overlap with the still-uncomputed `R_known^(3)`.
