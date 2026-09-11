# Relative generalized-gauge kernel no-go and inverse-coframe instability invariant

**Date:** 2026-09-11

## Executive result

The corrected generalized-gauge weights allow a sharper conditional theorem.

If, before coupling, each Janus sector is invariant under the same one-parameter generalized-gauge scaling, then the infinitesimal scaling tangent is a zero mode of each own-sheet linearized equation.

If the cross-coupling is also invariant under the two sector scalings **separately**, the relative tangent `(v,-v)` remains a zero mode of the coupled linearization. Therefore no spontaneous relative exponential instability can arise in that class.

Hence a source-compatible primordial instability requires a term that breaks the product of two generalized-gauge scalings down to a diagonal/common scaling, while preserving the deck exchange.

The existing inverse-coframe separation supplies a minimal deck-even relative invariant without a new canonical pair.## 1. Abstract kernel theorem

Let `F(y)=0` denote the own-sheet equations and let the generalized-gauge action be

\[
y\mapsto g_s y.
\]

Assume exact covariance/invariance in the form

\[
F(g_s y)=R_sF(y)
\]

for an invertible representation `R_s`. At a solution `y_0`, differentiating at `s=0` gives

\[
DF[y_0]v=0,
\qquad
v:=\left.\frac d{ds}g_sy_0\right|_{s=0}.
\]

Thus the generalized-gauge tangent is a Jacobi zero mode of the uncoupled equations.

**Status:** `KNOWN_THEOREM` / direct differentiation.## 2. Two-sector relative zero mode

For the uncoupled pair `(y_+,y_-)`, the symmetric background is `(y_0,y_0)` and the relative tangent is

\[
V_{rel}=(v,-v).
\]

The block-diagonal own-sheet Jacobi operator annihilates it.

Now add cross terms `C_+(y_+,y_-)`, `C_-(y_+,y_-)`. If these are separately invariant under `g_{s_+}` and `g_{s_-}`, then their derivatives along `(v,0)` and `(0,v)` vanish at the symmetric solution. Hence

\[
\boxed{D E_{coupled}[V_{rel}]=0.}
\]

**Status:** `PROVED_HERE` under the stated separate-invariance hypotheses.

Therefore separate generalized-gauge invariance gives a neutral relative Jacobi direction, not a growing one.## 3. Necessary symmetry breaking of the gauge product

A physical relative instability therefore requires at least one coupling for which only the diagonal scaling survives:

\[
(s_+,s_-)=(s,s).
\]

Equivalently, the coupling must depend on a relative generalized-gauge invariant such as a ratio of sheet scales, while remaining even under sheet exchange.

This is structurally compatible with the one-parent program: one parent gauge group is retained, while the two readouts are not endowed with independent gauge redundancies.

**Status:** `PROVED_HERE` as a necessary condition in the theorem class; identification with the actual Janus primordial mechanism `CONJECTURE`.

## 4. Inverse-coframe supplies the minimal relative variable

In isotropy write

\[
e_+=AI\,e^{q},\qquad e_-=AI\,e^{-q}.
\]

The projective inverse-coframe separation is

\[
\mathcal K=e_+^{-1}-e_-^{-1}=-2A^{-1}\sinh q\,I.
\]

Hence the dimensionless deck-even scalar

\[
\boxed{\mathcal I:=\frac1{12}A^2\operatorname{tr}(\mathcal K^T\mathcal K)=\sinh^2q}
\]

(up to the chosen internal trace normalization) satisfies

\[
\mathcal I=q^2+O(q^4).
\]

**Status:** `PROVED_HERE` algebraically.## 5. Minimal algebraic instability channel

Any smooth deck-even relative potential built from this invariant has local form

\[
U_{rel}=\mu(\mathcal C)\,\mathcal I+O(\mathcal I^2)
=\mu(\mathcal C)q^2+O(q^4),
\]

where `mathcal C` denotes deck-even background controls such as density/temperature data.

Therefore

\[
\boxed{U_{rel}''(0)=2\mu(\mathcal C).}
\]

A negative `mu` would provide the required negative potential curvature while the readout variable `mathcal K` remains a zero-DOF reconstruction. A positive `mu` stabilizes the symmetric point; `mu=0` leaves the relative scaling neutral at quadratic order.

**Status:** algebraic classification `PROVED_HERE`; existence/sign of such a term in the actual parent `CONJECTURE`.

Crucially, inverse-coframe kinematics does **not** choose the sign of `mu`. Any claim that it predicts the instability without deriving the source-target action coefficient is refuted.