# Linearized Z2 sheet deck and the second fundamental form of the metric readout

**Date:** 2026-09-06

## Purpose

Several recent calculations appeared to put incompatible requirements on the nonlinear sheet map:

- the hard TT / DeWitt benchmark prefers a geodesic-midpoint type coefficient on the physical graviton directions;
- the reduced scalar stability calculation needs a different common second jet;
- the full CMC scalar reconstruction makes that second jet source- and EOS-dependent;
- nevertheless no second gravitational canonical pair is allowed.

The tension is largely a consequence of conflating two geometrically distinct objects:

1. the abstract `Z_2` **sheet deck on reduced physical data**;
2. the nonlinear **embedding/readout** of those reduced data into a spacetime metric.

This pass separates them.

The central result is that, locally around a fixed point, the physical sheet involution can be straightened to the exact linear reflection

\[
\boxed{X\mapsto -X,}
\]

while all nonlinear common corrections live in the metric embedding

\[
\boxed{g_\pm=\mathcal E(\pm X).}
\]

The even second jet of `mathcal E` is then naturally the second fundamental form of the gauge-fixed constraint/solution manifold inside ambient metric space. Its normal component is fixed by the nonlinear constraints; its tangential component is a coordinate choice.

This gives a precise mathematical interpretation of the repeatedly observed `common but no new homogeneous data` sector.

---

## 1. Local sheet involution on reduced physical configuration space

Let `C_phys` denote a local reduced physical configuration patch and let

\[
J:C_{phys}\to C_{phys}
\]

be a smooth sheet involution with a symmetric fixed point `0`:

\[
J(0)=0,
\qquad
J^2=I.
\]

Assume on the physical tangent

\[
\boxed{DJ_0=-I.}
\]

This is the reduced Janus odd grading; gauge directions are not part of this reduced tangent.

Status: setup / completion hypothesis.

In finite dimension, a smooth action of the compact group `Z_2` is locally linearizable near a fixed point.

Status: `KNOWN_THEOREM` (Bochner linearization for compact group actions).

For the field-theory application we only require the formal perturbative statement below; no global infinite-dimensional Bochner theorem is assumed.

---

## 2. Explicit second-order straightening

Write in some local physical coordinate `x`

\[
\boxed{
J(x)=-x+B(x,x)+O(x^3),
}
\]

where `B` is symmetric bilinear because it is the Hessian of a smooth map.

The involution condition does not constrain `B` at quadratic order: inserting the expansion into `J(J(x))` gives cancellation of the two quadratic terms.

Status: `PROVED_HERE`.

Now define a new coordinate

\[
\boxed{
y=\Phi(x):=x-\frac12B(x,x)+O(x^3).}
\]

Its inverse is

\[
x=y+\frac12B(y,y)+O(y^3).
\]

A direct substitution gives

\[
\boxed{
\Phi\circ J\circ\Phi^{-1}(y)
=-y+O(y^3).
}
\]

Status: `PROVED_HERE`.

Thus the quadratic even piece of an abstract physical involution is not invariant data; it can be removed by a local reparametrization of the reduced physical configuration space.

Iterating the finite-group linearization formally removes the higher nonlinear deck terms order by order whenever the local regularity assumptions hold.

Status: `KNOWN_THEOREM` in finite dimension; formal field-space use is `CONJECTURE` beyond perturbative charts.

---

## 3. Put the nonlinearity in the metric embedding

Choose a straightened physical coordinate `X` in which

\[
\boxed{JX=-X.}
\]

Let one metric embedding/readout be

\[
\mathcal E:C_{phys}\to Met,
\qquad
\mathcal E(0)=\bar g.
\]

Define the two sheets by

\[
\boxed{
g_+(X)=\mathcal E(X),
\qquad
g_-(X)=\mathcal E(-X).
}
\]

Status: `CONJECTURE` as a full nonlinear completion ansatz; locally it is the natural representation once the reduced deck has been straightened.

Expand

\[
\boxed{
\mathcal E(X)
=\bar g
+L X
+\frac12\mathcal B_2(X,X)
+\frac16\mathcal B_3(X,X,X)
+O(X^4).
}
\]

Then

\[
\boxed{
\begin{aligned}
g_+(X)
&=\bar g+LX
+\frac12\mathcal B_2(X,X)
+\frac16\mathcal B_3(X,X,X)+\cdots,\\
g_-(X)
&=\bar g-LX
+\frac12\mathcal B_2(X,X)
-\frac16\mathcal B_3(X,X,X)+\cdots.
\end{aligned}
}
\]

Therefore

\[
\boxed{
\frac{g_++g_-}{2}
=\bar g+\frac12\mathcal B_2(X,X)+O(X^4),
}
\]

while

\[
\boxed{
\frac{g_+-g_-}{2}
=LX+\frac16\mathcal B_3(X,X,X)+O(X^5).
}
\]

Status: `PROVED_HERE`.

Hence:

- odd jets of the embedding feed the relative metric;
- even jets feed the common metric;
- no separate common canonical coordinate is implied.

This is the clean local mathematical form of the project's `forced common / no new homogeneous data` rule.

---

## 4. Chain-rule source parity follows automatically

Differentiate the two readouts in the same parent physical direction `Y`:

\[
Dg_+(X)[Y]
=LY+\mathcal B_2(X,Y)
+\frac12\mathcal B_3(X,X,Y)+O(X^3Y),
\]

\[
Dg_-(X)[Y]
=-LY+\mathcal B_2(X,Y)
-\frac12\mathcal B_3(X,X,Y)+O(X^3Y).
\]

For two own-sheet minimal matter sectors the parent source is

\[
\mathcal J_X(Y)
=
\langle T_+,Dg_+[Y]\rangle
+
\langle T_-,Dg_-[Y]\rangle.
\]

Therefore

\[
\boxed{
\begin{aligned}
\mathcal J_X(Y)
={}&\langle L^\dagger(T_+-T_-),Y\rangle\\
&+\langle \mathcal B_2(X,\cdot)^\dagger(T_++T_-),Y\rangle\\
&+\frac12\langle \mathcal B_3(X,X,\cdot)^\dagger(T_+-T_-),Y\rangle
+\cdots.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Thus the alternating pattern is not an extra sign rule:

\[
\boxed{
\text{linear difference}
+\text{quadratic common-reaction sum}
+\text{cubic difference}
+\cdots
}
\]

It follows directly from `g_\pm=E(\pm X)`.

This recovers, in one formula, several previously separate source-sign calculations.

---

## 5. Constraint manifold and the origin of `B_2`

Now let a gauge-fixed set of gravitational constraint/evolution conditions be written schematically as

\[
\boxed{
\mathcal F(g,m)=0,
}
\]

where `m` denotes matter data or external reduced parameters.

Around a background `(bar g,m_0)`, let

\[
A:=D_g\mathcal F|_{(\bar g,m_0)}.
\]

Choose a regular splitting of ambient metric variations into

\[
T_{\bar g}Met
=T\oplus N,
\]

where

- `T` is tangent to the reduced physical/gauge-fixed solution manifold;
- `N` is a chosen constraint-normal complement;
- `A_N:=A|_N` is invertible on the declared nonzero-mode/boundary patch.

Status: standard implicit-function setup; invertibility is a local hypothesis.

For a pure gravitational physical tangent `X`, write

\[
LX\in T,
\qquad
A(LX)=0.
\]

Differentiate

\[
\mathcal F(\mathcal E(X),m_0)=0
\]

twice in directions `X,Y`.  One obtains

\[
\boxed{
A\,\mathcal B_2(X,Y)
+D_g^2\mathcal F[LX,LY]
=0.
}
\]

Status: `PROVED_HERE`.

Projecting to the normal complement gives

\[
\boxed{
P_N\mathcal B_2(X,Y)
=-A_N^{-1}
P_{Ran A}
D_g^2\mathcal F[LX,LY].
}
\]

Status: `PROVED_HERE` under the stated splitting/invertibility assumptions.

This is precisely the second fundamental form of the local constraint/solution manifold in the chosen ambient metric variables.

---

## 6. Tangential versus normal second jet

The preceding equation fixes only the constraint-normal part of `B_2`.

If

\[
\mathcal B_2
=\mathcal B_2^T+\mathcal B_2^N,
\]

then

\[
A\mathcal B_2^T=0.
\]

The tangential component changes under a nonlinear reparametrization of the physical coordinate `X` and is therefore chart-dependent.

At quadratic order, a coordinate change

\[
X\mapsto X+\frac12C(X,X)
\]

shifts the tangential second jet by

\[
\mathcal B_2^T\mapsto
\mathcal B_2^T+L C
\]

(up to the declared sign convention for the coordinate change).

Status: `PROVED_HERE` by direct differentiation of the embedding.

Thus one may impose a normal/geodesic coordinate convention in which the tangential part is removed, while the normal part remains dynamical information.

Conclusion:

\[
\boxed{
\text{the invariant content of the common second jet is its constraint-normal / embedding-curvature component, not one bare scalar coefficient.}
}
\]

Status: `PROVED_HERE` locally under the regular splitting.

---

## 7. Coupled matter version = the previous implicit Hessian

When the reduced solution is reconstructed as

\[
Y=Y(m)
\]

from

\[
F(Y,m)=0,
\]

with

\[
\mathcal A=D_YF,
\]

the first derivative is

\[
Y_u=-\mathcal A^{-1}F_m[u],
\]

and the second derivative is

\[
\boxed{
\begin{aligned}
D^2Y[u,v]
=-\mathcal A^{-1}\Big(&
F_{YY}[Y_u,Y_v]
+F_{Ym}[Y_u,v]\\
&+F_{mY}[u,Y_v]
+F_{mm}[u,v]
\Big).
\end{aligned}
}
\]

Status: `PROVED_HERE` in the preceding CMC pass / standard implicit-function Hessian.

The present interpretation is new and useful:

\[
\boxed{
D^2Y
\text{ is the coupled second fundamental form of the gauge-fixed constraint manifold.}
}
\]

Status: `PROVED_HERE` as the geometric interpretation of the displayed Hessian formula.

Its dependence on EOS, matter source, Green operator and boundary prescription is therefore expected; it is not evidence for an additional scalar gravitational field.

---

## 8. Why a universal `mu` was too restrictive

A bare family such as

\[
g_\pm
=\bar g\pm h
+\mu h\bar g^{-1}h+O(h^3)
\]

assumes that the complete second fundamental form can be represented by one scalar multiple of one algebraic bilinear tensor in every physical/constrained direction.

The recent tests show otherwise:

- the hard TT DeWitt benchmark constrains one projection;
- the cosmological scalar stability benchmark constrains another;
- the CMC constraint Hessian is EOS/source dependent;
- zero modes and nonzero modes obey different inversion/boundary rules.

Therefore:

\[
\boxed{
\texttt{REFUTED: one universal bare scalar }\mu
\texttt{ is the geometric nonlinear invariant of the Born--Janus sheet deck.}
}
\]

Status: `REFUTED`.

The earlier `mu>3/2` result remains a genuine stability PASS for the explicitly declared reduced scalar chart.  What is refuted is promoting that chart coefficient to a universal deck invariant.

---

## 9. Relation to the hard TT DeWitt result

On the physical hard TT tangent, the previous fixed-flat-chart calculation found

\[
\mu_{TT}=\frac12
\]

for the simplest metric-component embedding whose reflection is a DeWitt isometry through the first nonlinear odd order.

This can now be read correctly:

- it is a condition on the TT projection of the **metric embedding** `E` in that chart;
- it is not a statement that the abstract deck itself has a nonlinear coefficient `mu`;
- it does not force the constrained scalar normal component of `B_2` to equal the TT component.

Status: `PROVED_HERE` scope clarification based on the prior DeWitt calculation.

The natural refined object is therefore

\[
\boxed{
\mathcal B_2:
T C_{phys}\times T C_{phys}
\to T_{\bar g}Met,
}
\]

with separate dynamically fixed projections rather than a number.

---

## 10. Explicit vacuum TT witness: the common scalar is embedding curvature

The earlier time-symmetric TT constraint benchmark used

\[
h_{xx}=H(z),
\qquad
h_{yy}=-H(z),
\qquad
p^{ij}=0.
\]

For two readouts

\[
q_\pm
=\delta\pm\epsilon h+\epsilon^2c+\cdots,
\]

the scalar ADM constraint required

\[
\boxed{
R^{(1)}[c]
=-R^{(2)}[h,h]
}
\]

for this `p=0` witness.

For

\[
H=A\cos(kz)
\]

and a conformal common ansatz

\[
c_{ij}=f\delta_{ij},
\]

the nonzero `2k` component is

\[
\boxed{
f_{2k}=\frac{7A^2}{32}\cos(2kz).}
\]

Status: prior `PROVED_HERE`.

This is exactly a nonzero constraint-normal component of `B_2(h,h)`.

It is:

- even under `X->-X`;
- forced by the nonlinear constraint;
- nonlocal once `R^(1)` is inverted with boundary conditions;
- not an independent homogeneous TT datum.

Thus the old phrase `common correction` has a precise geometric meaning:

\[
\boxed{
\text{common 2PM} = \text{second fundamental form / embedding curvature of the one-parent solution manifold}
}
\]

for the constrained projection being tested.

Status: `PROVED_HERE` on the benchmark; global geometric identification is `CONJECTURE`.

---

## 11. Gauge directions and the finite-jet no-go

The straightening `X->-X` occurs on the **reduced physical slice**.

It must not be extended as `-I` to gauge directions.

The full field-space lift still requires

\[
\boxed{
\Gamma=+I\quad\text{on vertical Diff directions},
\qquad
\Gamma=-I\quad\text{on the chosen physical horizontal tangent}.
}
\]

The regular finite-jet same-slice no-go therefore remains intact.

The physical coordinate `X` is obtained only after the nonlocal/elliptic slice extraction, or through an equivalent local constrained parent with auxiliary variables.

Status: `PROVED_HERE` consistency statement using the previous grading no-go.

---

## 12. What this changes in the preferred architecture

The preferred local language should now be written as

\[
\boxed{
\text{one parent state }z
\longrightarrow
X[z]\in C_{phys}
\longrightarrow
\bigl(g_+,g_-\bigr)
=\bigl(\mathcal E(X),\mathcal E(-X)\bigr),
}
\]

with:

- `X[z]` obtained by a gauge/constraint reduction;
- the abstract deck exactly `X->-X` on the reduced physical fibre;
- `mathcal E` carrying the even common jets;
- `mathcal B_2^N` fixed by constraints and matter backreaction;
- `mathcal B_2^T` removable/choosable by reduced coordinate convention;
- no new gravitational canonical pair.

Status of the full architecture: `CONJECTURE`.

This is more precise than treating

\[
g_- = F[g_+]
\]

as the fundamental object.

---

## 13. Immediate scalar consequence

The preceding CMC EOS pass showed that the scalar second jet is determined by the Hessian of the full coupled Hamiltonian/momentum/gauge-preservation system and is generally source-dependent.

That is now exactly what should happen: the scalar common response is a **normal embedding curvature** of the coupled constraint manifold.

Therefore it is no longer meaningful to ask whether the scalar and TT sectors must share the same local `mu`.

The correct compatibility question is instead:

\[
\boxed{
\text{do the TT, scalar and mixed projections of }\mathcal B_2^N
\text{ arise from one regular parent constraint manifold?}
}
\]

Status: `PROVED_HERE` as the revised mathematical formulation; existence is `CONJECTURE`.

---

## 14. New mixed TT--scalar target

Let the reduced physical/coupled tangent be decomposed schematically as

\[
X=(X_{TT},X_S),
\]

where `X_S` denotes constrained scalar response rather than an independent gravitational pair.

Then the second fundamental form has components

\[
\mathcal B_2^{TT,TT},
\qquad
\mathcal B_2^{TT,S},
\qquad
\mathcal B_2^{S,S}.
\]

The first is constrained by the hard/vacuum nonlinear Einstein benchmark; the last by the CMC dust/radiation constraint Hessian.

The next genuinely new quantity is

\[
\boxed{
\mathcal B_2^{TT,S}.
}
\]

Its horizontal projection is the first place where the hard DeWitt/graviton deck and the source-rich scalar reconstruction can fail to belong to one smooth parent embedding.

Status: `CONJECTURE` / next target.

A nonzero compact-support horizontal inconsistency in this mixed component would give a much sharper no-go than comparing scalar numbers `mu`.

---

## 15. Falsifiers

The present embedding picture fails if any of the following occurs:

1. the gauge-fixed constraint Jacobian loses invertibility on an arbitrarily small regular physical patch, producing an extra homogeneous mode;
2. the normal second fundamental form required by the two sheet readouts is inconsistent between TT, scalar and mixed projections;
3. the reconstructed `B_2` gives a nonzero physical horizontal HDA defect `R_H` after all FP/descriptor reactions are included;
4. the induced reduced Hamiltonian develops a genuine negative-energy or gradient direction not removable as a constrained/gauge variable.

Status: `CONJECTURE` as the current falsification program.

---

## Claim-status summary

- `KNOWN_THEOREM`: a smooth finite-dimensional `Z_2` action is locally linearizable near a fixed point.
- `PROVED_HERE`: any quadratic term in a local physical involution `J(x)=-x+B(x,x)+...` can be removed by the explicit coordinate change `y=x-B(x,x)/2+...`.
- `PROVED_HERE`: in straightened deck coordinates, `g_+=E(X)`, `g_-=E(-X)` gives even common jets and odd relative jets automatically.
- `PROVED_HERE`: the chain-rule parent source alternates `difference / sum / difference / ...` with the parity of the embedding jet.
- `PROVED_HERE`: the constraint-normal part of `B_2` is fixed by the second derivative of the gauge-fixed constraint system, `B_2^N=-A_N^{-1}F_{gg}^{(2)}` on the stated regular patch.
- `PROVED_HERE`: the tangential part of `B_2` is coordinate-dependent and can be shifted by nonlinear reparametrization of the reduced physical coordinate.
- `PROVED_HERE`: the coupled implicit-function Hessian from the CMC pass is the second fundamental form of the coupled gauge-fixed constraint manifold.
- `REFUTED`: one universal bare scalar `mu` is a geometric invariant of the Born--Janus sheet deck.
- `PROVED_HERE`: the hard TT `mu_TT=1/2` result is a statement about one TT metric-embedding chart, not about the abstract deck or the constrained scalar projection.
- `PROVED_HERE` on the explicit TT benchmark: the forced common scalar at `2k` is a nonzero normal embedding-curvature component and carries no new homogeneous TT datum.
- `CONJECTURE`: one smooth parent embedding exists whose TT, scalar and mixed second-fundamental-form projections satisfy all constraints and one-HDA closure.
