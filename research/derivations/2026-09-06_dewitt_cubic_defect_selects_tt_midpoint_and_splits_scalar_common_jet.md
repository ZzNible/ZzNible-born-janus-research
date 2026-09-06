# DeWitt cubic defect selects the TT midpoint value and splits the scalar common jet

**Date:** 2026-09-06

## Purpose

The previous pass reduced the opposite-normal anti-symplectic branch to a sharp kinetic-anchor condition:

\[
\boxed{F^*G_{DW}=G_{DW}}
\]

for the physical configuration reflection `F` on the reduced gravitational configuration slice.

This pass tests the simplest universal local representative currently used in Layer I,

\[
q_\pm=\bar q\pm X+\mu X\bar q^{-1}X+O(X^3),
\]

or equivalently, on the commuting/self-adjoint benchmark,

\[
q_\pm=\bar q\exp(\pm X+\nu X^2)+O(X^3),
\qquad \mu=\nu+\frac12.
\]

The result is a precise fork:

1. on a fixed flat TT chart, DeWitt isometry through the first nonlinear odd order forces
   \[
   \boxed{\mu_{TT}=\frac12,\qquad \nu_{TT}=0;}
   \]
2. the scalar cosmological stability benchmark previously found an explicit healthy region
   \[
   \boxed{\mu_{scalar}>\frac32;}
   \]
3. therefore one **universal scalar coefficient** `mu` cannot simultaneously be the TT DeWitt-isometric coefficient and the healthy constrained-scalar common coefficient.

This does not refute the one-parent completion.  It refutes the use of the same bare local matrix-square coefficient in all physical sectors and points toward an operator/projector-valued common second jet.

---

## 1. Spatial DeWitt metric

Around a flat spatial background set

\[
\bar q=I.
\]

Use the standard ADM DeWitt bilinear form on metric velocities, up to an irrelevant positive overall normalization,

\[
\boxed{
G_q(u,v)
=\int d^3x\,\sqrt q\,
\left[
\operatorname{tr}(q^{-1}u\,q^{-1}v)
-\operatorname{tr}(q^{-1}u)\operatorname{tr}(q^{-1}v)
\right].
}
\]

Status: `KNOWN_THEOREM` / standard ADM kinetic geometry.

The calculation below is local in field amplitude; spatial integrations are retained only to allow genuine TT Fourier witnesses.

---

## 2. Candidate chart and sheet reflection

Take

\[
\boxed{
q(X)=I+X+\mu X^2+O(X^3).
}
\]

The sheet reflection is represented by

\[
\boxed{r(X)=-X,}
\]

so

\[
q_+(X)=q(X),
\qquad
q_-(X)=q(-X).
\]

For the dressed exponential

\[
q(X)=\exp(X+\nu X^2),
\]

its Taylor expansion gives

\[
q(X)=I+X+\left(\nu+\frac12\right)X^2+O(X^3),
\]

hence

\[
\boxed{\mu=\nu+\frac12.}
\]

Status: `PROVED_HERE`.

---

## 3. Differential of the chart

For a tangent variation `Y`,

\[
Dq_X[Y]
=Y+\mu(XY+YX)+O(X^2Y).
\]

Also

\[
q^{-1}=I-X+O(X^2).
\]

Therefore

\[
\boxed{
q^{-1}Dq_X[Y]
=Y+(\mu-1)XY+\mu YX+O(X^2Y).
}
\]

Status: `PROVED_HERE`.

Likewise

\[
\sqrt{\det q}
=1+\frac12\operatorname{tr}X+O(X^2).
\]

---

## 4. Pullback of the DeWitt metric to X-space

Let

\[
\mathcal G_X(Y,Z)
:=G_{q(X)}(Dq_X[Y],Dq_X[Z]).
\]

Using the preceding expansions, the part linear in the base point `X` is

\[
\boxed{
\begin{aligned}
\mathcal G_X(Y,Z)
=&\int d^3x\Big[
\operatorname{tr}(YZ)-\operatorname{tr}Y\operatorname{tr}Z
\\
&+(2\mu-1)
\big(
\operatorname{tr}(XYZ)+\operatorname{tr}(YXZ)
-\operatorname{tr}(XY)\operatorname{tr}Z
-\operatorname{tr}(XZ)\operatorname{tr}Y
\big)
\\
&+\frac12\operatorname{tr}X
\big(
\operatorname{tr}(YZ)-\operatorname{tr}Y\operatorname{tr}Z
\big)
\Big]
+O(X^2).
\end{aligned}
}
\]

Status: `PROVED_HERE`.

The reflection `r:X->-X` is an isometry to this order iff the complete coefficient odd in `X` vanishes on the physical tangent subspace being tested.

---

## 5. TT restriction

Take `X,Y,Z` all symmetric and TT with respect to the flat background:

\[
\operatorname{tr}X
=\operatorname{tr}Y
=\operatorname{tr}Z=0.
\]

For symmetric matrices, cyclicity and transposition imply

\[
\operatorname{tr}(YXZ)=\operatorname{tr}(XYZ).
\]

Thus

\[
\boxed{
\mathcal G_X^{TT}(Y,Z)
=\int d^3x\,\operatorname{tr}(YZ)
+2(2\mu-1)
\int d^3x\,\operatorname{tr}(XYZ)
+O(X^2).
}
\]

Status: `PROVED_HERE`.

Therefore, provided there exists a TT triad with nonzero cubic invariant,

\[
\boxed{
F^*G_{DW}=G_{DW}+O(X^2)
\quad\Longrightarrow\quad
2\mu-1=0.
}
\]

Hence

\[
\boxed{
\mu_{TT}=\frac12,
\qquad
\nu_{TT}=0.
}
\]

Status: `PROVED_HERE` for the fixed-flat-TT dressed-matrix chart.

---

## 6. Explicit TT Fourier triad witness

To show that the cubic invariant is not identically zero, work on a flat 3-torus and take wavevectors

\[
k_1=(1,0,0),
\qquad
k_2=(0,1,0),
\qquad
k_3=(-1,-1,0),
\]

so

\[
k_1+k_2+k_3=0.
\]

Choose TT polarization matrices

\[
e_1=
\begin{pmatrix}
0&0&0\\
0&1&0\\
0&0&-1
\end{pmatrix},
\]

\[
e_2=
\begin{pmatrix}
1&0&0\\
0&0&0\\
0&0&-1
\end{pmatrix},
\]

and with

\[
u=\frac1{\sqrt2}(1,-1,0),
\qquad z=(0,0,1),
\]

set

\[
e_3=u\otimes u-z\otimes z
=
\begin{pmatrix}
\frac12&-\frac12&0\\
-\frac12&\frac12&0\\
0&0&-1
\end{pmatrix}.
\]

Each satisfies

\[
k_a^ie_{a,ij}=0,
\qquad
\operatorname{tr}e_a=0.
\]

A direct multiplication gives

\[
\boxed{
\operatorname{tr}(e_1e_2e_3)=-1.
}
\]

Because the three momenta sum to zero, the corresponding product of Fourier modes has nonzero spatial integral.

Hence the cubic TT invariant is genuinely present and the condition

\[
\boxed{\mu_{TT}=1/2}
\]

cannot be avoided by TT transversality.

Status: `PROVED_HERE`.

---

## 7. Interpretation of mu_TT = 1/2

The value

\[
\mu=\frac12
\]

is exactly the second-order coefficient of the undressed exponential

\[
q=\exp X
=I+X+\frac12X^2+\cdots.
\]

Equivalently

\[
\boxed{\nu=0.}
\]

So, within the tested fixed TT chart, the DeWitt kinetic geometry selects the geodesic/midpoint value rather than the scalar-stability dressed value.

This should not be confused with resurrecting strict midpoint inverse-soldering as the full theory.  The earlier scalar analysis already showed that imposing the same `mu=1/2` in the constrained cosmological scalar sector fails the primitive scalar kinetic test.

Status: `PROVED_HERE` for the comparison; full geodesic interpretation on nonlinear superspace remains `CONJECTURE` until the actual reduced Levi-Civita connection is constructed.

---

## 8. Full unreduced traceful metric space gives an even stronger mismatch

The preceding TT result is the physically relevant hard benchmark.  It is also useful to test whether one scalar `mu` could make the same bare map an isometry of the entire six-dimensional local metric space.

The general odd trilinear coefficient is

\[
\boxed{
\begin{aligned}
C_\mu(X;Y,Z)
=&(2\mu-1)
\big[
\operatorname{tr}(XYZ)+\operatorname{tr}(YXZ)
-\operatorname{tr}(XY)\operatorname{tr}Z
-\operatorname{tr}(XZ)\operatorname{tr}Y
\big]
\\
&+\frac12\operatorname{tr}X
\big[
\operatorname{tr}(YZ)-\operatorname{tr}Y\operatorname{tr}Z
\big].
\end{aligned}
}
\]

TT triads force

\[
\mu=\frac12.
\]

But take instead

\[
X=\alpha I,
\qquad
Y=Z,
\qquad
\operatorname{tr}Y=0.
\]

Then

\[
C_\mu
=\left(4\mu-\frac12\right)
\alpha\operatorname{tr}(Y^2),
\]

which vanishes only for

\[
\boxed{\mu=\frac18.}
\]

Therefore no single `mu` makes this bare matrix-square reflection an isometry of the entire unreduced local metric space through first odd order.

Status: `PROVED_HERE`.

### Scope warning

This full-space contradiction is **not** itself a no-go for the physical one-parent completion, because trace/scalar gravitational directions are constrained/gauge rather than independent reduced graviton coordinates.  The relevant physical test is the reduced/slice metric, not the raw six-component metric space.

---

## 9. Collision with the healthy scalar common second jet

The already established scalar cosmological Layer-I benchmark uses

\[
q_\pm
=\bar q\pm h+\mu h\bar q^{-1}h+O(h^3)
\]

and has an explicit healthy region

\[
\boxed{\mu_{scalar}>\frac32.}
\]

Status of that scalar result: `PROVED_HERE` on its documented dust/radiation reduced benchmark.

The present TT DeWitt-isometry condition instead requires, for the same bare local scalar coefficient,

\[
\boxed{\mu_{TT}=\frac12.}
\]

These conditions are disjoint.

Therefore:

\[
\boxed{
\texttt{REFUTED: one universal local scalar coefficient }\mu
\texttt{ in the bare dressed-exponential/matrix-square readout simultaneously gives}
}
\]

\[
\boxed{
\texttt{(i) the TT DeWitt-isometric anti-cotangent reflection and}
\quad
\texttt{(ii) the healthy constrained-scalar common second jet.}
}
\]

Status: `REFUTED` under the explicit common-coefficient hypothesis.

For the dressed exponential this is the conflict

\[
\nu_{TT}=0
\]

versus

\[
\nu_{scalar}>1.
\]

---

## 10. This does not kill the configuration-reflection branch

The rejected hypothesis was stronger than the project actually needs.

The full reconstruction Hessian need not be

\[
D^2q_\pm[X,X]
\propto \mu X^2
\]

with one scalar coefficient on every reduced/constrained sector.

The natural general form is instead

\[
\boxed{
q_\pm
=\bar q\pm X
+\frac12\,\mathcal B_2(X,X)
+O(X^3),
}
\]

where `B_2` is an even bilinear reconstruction operator compatible with the physical-slice/constraint splitting.

The present calculation imposes only its hard TT projection:

\[
\boxed{
P_{TT}\mathcal B_2(X_{TT},X_{TT})
\text{ must reproduce the DeWitt-geodesic coefficient corresponding to }\mu_{TT}=\frac12.
}
\]

The constrained scalar projection may carry a different effective coefficient, including the previously healthy

\[
\boxed{\mu_{scalar}>\frac32,}
\]

provided that it is reconstructed/forced and carries no independent canonical pair.

Status: `CONJECTURE` for the full operator-valued completion; the necessity of abandoning one universal scalar coefficient is `PROVED_HERE` under the stated benchmarks.

---

## 11. Why the split must be implemented geometrically, not by a naive local projector

The TT/scalar decomposition is gauge-dependent before reduction.  Therefore one must not introduce a coordinate-dependent local rule such as “use `mu=1/2` on TT and `mu=2` on scalar” directly on the unreduced metric components.

The existing elliptic gauge connection provides the correct language:

\[
Q=\mathcal M^{-1}D\chi,
\qquad
P_V=KQ,
\qquad
P_H=I-P_V.
\]

The common Hessian should be defined on the physical/slice bundle and then lifted equivariantly, schematically

\[
\boxed{
\mathcal B_2
=\mathcal B_{HH}
+\mathcal B_{H\,constr}
+\mathcal B_{constr\,constr}
}
\]

with all nonphysical pieces fixed by the scalar/vector constraints and full FP connection.

Status: `CONJECTURE` as an implementation strategy.

This refinement introduces **no new field and no new canonical pair**.  It enlarges only the tensorial structure of the readout's second jet.

---

## 12. Relation to the hard nonlinear Moller result

The hard nonlinear sector was already known not to be captured exactly by one local universal dressed exponential: the documented common hard response is nonlocal/Møller-type and forced by nonlinear Einstein propagation.

Therefore the present result is consistent with, rather than damaging, the surviving architecture:

\[
\boxed{
\text{the dressed exponential is a useful local reduced chart, not an exact universal nonlinear law across all sectors.}
}
\]

Status: `PROVED_HERE` as a consistency synthesis of existing project results.

The strongest correct no-go is thus limited to the **universal bare local coefficient** hypothesis.

---

## 13. Revised P0

The scalar-parent problem can now be split into two cleaner subproblems.

### P0-A — kinetic/DeWitt block

Construct the physical-slice reflection `F` so that its hard physical projection satisfies

\[
\boxed{F^*G_{DW}=G_{DW}}
\]

through the next nonlinear order, using the TT-geodesic second jet rather than the scalar-stability coefficient.

### P0-B — constrained scalar block

Show that the scalar common response needed for

\[
\mu_{scalar}>\frac32
\]

can arise entirely from constraint reconstruction / full FP dressing, with no new scalar gravitational pair and without feeding a forbidden horizontal momentum dependence into `q_-`.

If P0-B fails, the healthy scalar Layer-I chart cannot be lifted into the one-parent canonical theory in this form.

If P0-A fails even after allowing the correct reduced Levi-Civita/slice connection, the opposite-normal anti-cotangent configuration-reflection branch is refuted.

---

## 14. Immediate next calculation

The next calculation should no longer vary a single `nu`.

Instead:

1. derive the Levi-Civita connection of the DeWitt metric restricted to the chosen physical TT slice at the flat background;
2. identify the exact quadratic geodesic-reflection coefficient including the nonlinear slice-embedding/gauge correction;
3. compare that coefficient with the simple matrix result `mu_TT=1/2`;
4. compute the scalar constraint-induced second jet independently;
5. test the mixed TT-scalar component of `B_2` with the horizontal defect `R_H`.

This directly tests whether the operator-valued split is a genuine geometric construction or merely a restatement of the desired answer.

---

## Scope correction about nonlinear slices

The calculation `mu_TT=1/2` was performed in a fixed flat TT chart where `X,Y,Z` lie in the background TT subspace and the chart embedding is

\[
q=I+X+\mu X^2+\cdots.
\]

A genuine nonlinear Ebin-Palais/CMC-spatial-harmonic slice has an `X`-dependent horizontal tangent and may add gauge/constraint terms to the cubic pullback metric.

Therefore:

\[
\boxed{
\mu_{TT}=\frac12
}
\]

is `PROVED_HERE` for this explicit chart, not yet a coordinate-independent theorem about the exact reduced DeWitt geometry.

The coordinate-independent statement is the earlier condition

\[
\boxed{F^*G_{DW}=G_{DW}.}
\]

This scope distinction is essential.

---

## Claim-status summary

- `KNOWN_THEOREM`: the ADM kinetic term defines the DeWitt supermetric used here.
- `PROVED_HERE`: for `q(X)=I+X+mu X^2+...`, the pulled-back DeWitt metric has the displayed linear-in-X trilinear defect.
- `PROVED_HERE`: on a fixed flat TT chart the defect is `2(2mu-1) int tr(XYZ)`.
- `PROVED_HERE`: an explicit TT Fourier triad has nonzero cubic invariant, so TT DeWitt isometry in this chart forces `mu_TT=1/2`, equivalently `nu_TT=0`.
- `PROVED_HERE`: on the full unreduced traceful metric space the same bare one-parameter map cannot be DeWitt-isometric for any universal `mu`; TT and traceful witnesses demand `1/2` and `1/8` respectively.
- `REFUTED`: one universal bare local coefficient `mu` simultaneously realizes the TT DeWitt-isometric anti-cotangent reflection and the documented healthy scalar condition `mu_scalar>3/2`.
- `PROVED_HERE`: this contradiction does not by itself refute the one-parent architecture because the scalar gravitational sector is constrained and the hard nonlinear common is already nonlocal/reconstructed.
- `CONJECTURE`: the correct nonlinear readout has an operator/projector-valued even second jet whose hard TT projection is DeWitt-geodesic while the constrained scalar projection carries the healthy common response.
- `CONJECTURE`: the full FP/constraint system fixes the mixed TT-scalar Hessian without adding a canonical pair.
