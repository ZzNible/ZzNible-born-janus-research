# Conformal-radiation scalar constraint pole and affine-readout ghost

**Date:** 2026-09-04

## Executive result

The previous dust scalar benchmark showed that an exactly neutral two-sector Milne background is highly sensitive to relative dust perturbations near `a->0`. The obvious question was whether a primitive radiation era stabilizes the active sheet-difference scalar mode.

A naive fluid+Poisson approximation is not sufficient to answer that question because, in the neutral Born-Janus benchmark, the two large positive radiation backgrounds cancel only in the **first** gravitational source. Their metric Hessians add in the scalar constraint. Those terms are of the same order as the radiation density precisely in the early regime of interest.

This note therefore uses a fully variational radiation representative:

\[
\boxed{P(X)=\lambda X^2,\qquad \lambda>0,}
\]

which has

\[
\boxed{w=c_s^2=1/3}
\]

and is conformally invariant in four dimensions on a timelike homogeneous background.

For two independent identical radiation sectors on an exactly neutral Milne parent background, use the minimal ADM-affine physical scalar readout

\[
\boxed{
N_\pm=a(1\pm\alpha),\qquad
N^i_\pm=\pm D^i\beta,\qquad
q^\pm_{ij}=a^2\gamma_{ij}
}
\]

in spatially-flat scalar gauge, with `gamma_ij` the unit `K=-1` metric.

This is a **completion benchmark derived here**, not `SOURCE_JANUS`. It deliberately sets the source-visible common quadratic scalar readout Hessian to zero in these ADM variables.

For a scalar harmonic

\[
-D^2Q=\Lambda Q,\qquad \Lambda>0,
\]

the lapse/shift quadratic constraint matrix is

\[
\boxed{
M=
\begin{pmatrix}
12B-3a^2 & a^2\Lambda\\
a^2\Lambda & a^2\Lambda
\end{pmatrix},
}
\]

where the positive one-sector radiation charge is

\[
\boxed{B=8\pi G\,a^4\bar p
=\frac{8\pi G}{3}a^4\bar\rho.}
\]

Its determinant is

\[
\boxed{
\det M
=a^2\Lambda\,[12B-a^2(\Lambda+3)].
}
\]

Therefore the scalar constraint loses invertibility at the finite scale

\[
\boxed{
a_J^2=\frac{12B}{\Lambda+3}.}
\]

At the pole, the null auxiliary direction is proportional to `(alpha,beta)=(1,-1)` and generic difference-mode matter data source it. The compatibility condition is

\[
\boxed{\Lambda q_D-3q_D'=0}
\]

(up to the harmless shift-sign convention).

Thus generic scalar Cauchy data do not pass smoothly through the pole in this affine benchmark.

Away from the pole, eliminating lapse and shift gives the exact reduced kinetic coefficient of the active sheet-difference radiation mode:

\[
\boxed{
K_D(a,\Lambda)
=6B\,
\frac{a^2(\Lambda+3)}{a^2(\Lambda+3)-12B}.
}
\]

Hence

\[
K_D>0\qquad(a>a_J),
\]

but

\[
\boxed{K_D<0\qquad(0<a<a_J).}
\]

The sheet-sum radiation block remains the ordinary healthy `P(X)=lambda X^2` mode. The pathology is therefore specific to the gravitationally active sheet-difference block after scalar constraints are reduced.

Result:

\[
\boxed{
\texttt{REFUTED: the minimal ADM-affine odd scalar readout gives a healthy neutral radiation Layer-I patch all the way to }a\to0.
}
\]

This is **not yet** a no-go for every reduced Born-Janus Layer-I geometry. A nonzero source-visible common quadratic scalar readout Hessian changes the auxiliary matrix. A viable non-affine deck must therefore remove the null eigenvalue and the kinetic sign flip without introducing a new independent scalar gravitational pair.

That condition is now a concrete nonlinear-readout target.

---

## 1. Why the naive radiation-fluid argument is insufficient

On an identical neutral background,

\[
\bar T_+=\bar T_-,
\]

and the odd linear readout makes the first parent source vanish:

\[
\boxed{\bar T_+-\bar T_-=0.}
\]

Status: prior `PROVED_HERE`.

But the quadratic matter action contains

\[
\boxed{U_++U_-}
\]

in the scalar gravitational Hessian.

Status: prior `PROVED_HERE` from the neutral-pair Hessian / full scalar reduction.

For radiation,

\[
a^2\bar\rho\propto a^{-2},
\]

so these Hessian terms become large toward `a->0` relative to the Einstein scalar-gradient block at fixed comoving harmonic.

Therefore a Poisson equation retaining only the difference density source but omitting the matter metric Hessian is not uniformly controlled in the primitive-radiation regime.

Status: `PROVED_HERE` by scaling.

The present note computes that Hessian explicitly in one canonical radiation realization.

---

## 2. Canonical conformal-radiation matter model

Take

\[
S_m[g,\phi]=\int d^4x\sqrt{-g}\,P(X),
\]

\[
X=-\frac12g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi,
\]

with

\[
\boxed{P(X)=\lambda X^2,\quad\lambda>0.}
\]

For timelike `X>0`,

\[
p=P,
\]

\[
\rho=2XP_X-P=3\lambda X^2=3p,
\]

so

\[
\boxed{w=1/3.}
\]

Also

\[
c_s^2=\frac{P_X}{P_X+2XP_{XX}}=\frac13.
\]

Status: `KNOWN_THEOREM` for k-essence / direct calculation `PROVED_HERE`.

The no-ghost conditions are

\[
P_X=2\lambda X>0,
\]

\[
P_X+2XP_{XX}=6\lambda X>0.
\]

Thus each isolated radiation sector is healthy.

Status: `PROVED_HERE`.

---

## 3. Conformal simplification on Milne

Write the open Milne background as

\[
\boxed{ds^2=a^2(\eta)(-d\eta^2+\gamma_{ij}dx^idx^j),\qquad a=a_0e^\eta,}
\]

with `K=-1`.

For `P=lambda X^2`, under `g=a^2 \tilde g`,

\[
\sqrt{-g}X^2
=\sqrt{-\tilde g}\,\tilde X^2.
\]

Therefore the matter action is conformally invariant.

Status: `PROVED_HERE`.

For a homogeneous background field,

\[
\bar\phi'=v=\text{constant}
\]

solves the matter equation.

Status: `PROVED_HERE`.

Define the constant conformal pressure density

\[
\boxed{\Pi:=a^4\bar p=\frac{\lambda v^4}{4}.}
\]

Then

\[
\bar\rho=3\Pi a^{-4}.
\]

With reduced Planck mass convention

\[
M_P^2=(8\pi G)^{-1},
\]

define

\[
\boxed{B:=\frac{\Pi}{M_P^2}=8\pi G\Pi.}
\]

Then

\[
\boxed{\frac{8\pi G}{3}a^2\bar\rho=\frac{B}{a^2}.}
\]

Status: `PROVED_HERE`.

---

## 4. Spatially-flat scalar gauge and minimal odd ADM readout

Use the parent scalar gauge

\[
q_{ij}=a^2\gamma_{ij}
\]

for nonzero scalar harmonics.

The remaining scalar gravitational auxiliaries are lapse and longitudinal shift.

The benchmark physical readouts are

\[
\boxed{
N_+=a(1+\alpha),
\qquad
N_-=a(1-\alpha),
}
\]

\[
\boxed{
N_+^i=+D^i\beta,
\qquad
N_-^i=-D^i\beta,
}
\]

\[
\boxed{q^+_{ij}=q^-_{ij}=a^2\gamma_{ij}}
\]

on this gauge slice.

This realizes the physical scalar odd tangent in lapse/shift and has no source-visible common quadratic ADM readout correction.

Status: definition of the tested affine subclass.

It is not claimed to be the unique realization of the reduced deck.

---

## 5. One-sector quadratic radiation action

Let

\[
\phi=\bar\phi+\pi,
\qquad
u:=\frac{\pi'}{v}.
\]

Define

\[
r:=\frac{D_i\pi D^i\pi}{v^2},
\qquad
w_\beta:=\frac{D_i\beta D^i\pi}{v}.
\]

Expanding

\[
N\sqrt q\,\lambda X^2
\]

to quadratic order gives, after dropping the background and first-order total derivative pieces,

\[
\boxed{
\mathcal L_m^{(2)}
=\Pi\left[
6\nu^2
-12\alpha\nu
+6\alpha^2
-4w_\beta
-2r
\right].
}
\]

Status: `PROVED_HERE` by direct ADM expansion.

For the minus readout, substitute

\[
(\alpha,\beta)\mapsto(-\alpha,-\beta).
\]

---

## 6. Sheet sum/difference matter variables

Define normalized field perturbations

\[
\boxed{
q_D:=\frac{\pi_+-\pi_-}{\sqrt2\,v},
\qquad
q_S:=\frac{\pi_++\pi_-}{\sqrt2\,v}.
}
\]

The quadratic two-sector matter action separates into a free sum block plus a metric-coupled difference block.

The sum block is

\[
\boxed{
\mathcal L_S^{(2)}
=\Pi\left[6(q_S')^2-2(Dq_S)^2\right].
}
\]

Status: `PROVED_HERE`.

The difference block before eliminating lapse/shift is

\[
\boxed{
\mathcal L_{m,D}^{(2)}
=\Pi\left[
6(q_D')^2-2(Dq_D)^2
+12\alpha^2
-12\sqrt2\alpha q_D'
-4\sqrt2D_i\beta D^iq_D
\right].
}
\]

Status: `PROVED_HERE`.

The sheet-sum block is therefore manifestly healthy and decoupled from scalar gravity at this order.

---

## 7. Exact scalar Einstein-Hilbert auxiliary action on open Milne

Use

\[
S_G=\frac{M_P^2}{2}\int d\eta d^3x\,
N\sqrt q\left[{}^{(3)}R+K_{ij}K^{ij}-K^2\right].
\]

On the spatially-flat scalar gauge slice,

\[
{}^{(3)}R=-\frac6{a^2},
\qquad
\mathcal H=1.
\]

For

\[
N=a(1+\alpha),
\qquad
N_i=a^2D_i\beta,
\]

the quadratic scalar auxiliary part is

\[
\boxed{
S_{G,sc}^{(2)}
=\frac{M_P^2}{2}\int a^2\sqrt\gamma\,
\left[
(D_iD_j\beta)^2-(D^2\beta)^2
-4\alpha D^2\beta
-6\alpha^2
\right].
}
\]

Status: `PROVED_HERE` by direct ADM expansion.

For a normalized harmonic

\[
-D^2Q=\Lambda Q,
\]

the integrated Bochner identity on unit `H^3`, whose Ricci tensor is

\[
R_{ij}=-2\gamma_{ij},
\]

gives

\[
\boxed{
\int\sqrt\gamma\left[(D_iD_j\beta)^2-(D^2\beta)^2\right]
=2\Lambda\,\beta^2.
}
\]

Status: `KNOWN_THEOREM` / direct constant-curvature application `PROVED_HERE`.

---

## 8. Mode auxiliary matrix

For one real harmonic amplitude, divide the total quadratic action by `M_P^2` and use

\[
\Pi=M_P^2B.
\]

The difference-mode Lagrangian is

\[
\boxed{
\begin{aligned}
L_D/M_P^2
={}&B\left[6(q_D')^2-2\Lambda q_D^2\right]\\
&+(12B-3a^2)\alpha^2
+2a^2\Lambda\alpha\beta
+a^2\Lambda\beta^2\\
&-12\sqrt2B\alpha q_D'
-4\sqrt2B\Lambda\beta q_D.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Write

\[
L_D/M_P^2
=L_0+x^TMx+2j^Tx,
\qquad
x=(\alpha,\beta)^T,
\]

with

\[
\boxed{
M=
\begin{pmatrix}
12B-3a^2 & a^2\Lambda\\
a^2\Lambda & a^2\Lambda
\end{pmatrix},
}
\]

and

\[
\boxed{
j=
\begin{pmatrix}
-6\sqrt2Bq_D'\\
-2\sqrt2B\Lambda q_D
\end{pmatrix}.}
\]

Status: `PROVED_HERE`.

---

## 9. Finite-scale constraint pole

The determinant is

\[
\boxed{
\det M
=a^2\Lambda\left[12B-a^2(\Lambda+3)\right].
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

For every finite nonzero scalar harmonic and every `B>0`, it vanishes at

\[
\boxed{
a_J^2=\frac{12B}{\Lambda+3}.}
\]

Status: `PROVED_HERE`.

At the pole,

\[
M\binom{1}{-1}=0.
\]

Status: `PROVED_HERE`.

The null direction is not a residual scalar Diff on the chosen nonzero-mode spatially-flat gauge slice; the time/space scalar gauge freedom has already been fixed.

Status: `PROVED_HERE` for the regular nonzero-mode gauge patch.

---

## 10. Generic source compatibility fails at the pole

The auxiliary equations are

\[
Mx=-j.
\]

At the pole, a solution exists only if `j` is orthogonal to the null vector. This gives

\[
\boxed{
-6\sqrt2Bq_D'
+2\sqrt2B\Lambda q_D=0,
}
\]

or

\[
\boxed{
\Lambda q_D-3q_D'=0.
}
\]

Status: `PROVED_HERE` in the shift-sign convention used above.

This is a codimension-one condition on the active matter Cauchy data and is not an identity of the free radiation equations.

Status: `PROVED_HERE`.

Therefore generic difference-mode data do not admit a regular auxiliary solution exactly at `a=a_J` in this affine benchmark.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 11. Exact reduced kinetic coefficient

Away from the pole,

\[
x_*=-M^{-1}j
\]

and

\[
L_{D,red}=L_0-j^TM^{-1}j.
\]

Direct inversion yields the coefficient multiplying `(q_D')^2`:

\[
\boxed{
K_D(a,\Lambda)
=6B+\frac{72B^2}{a^2(\Lambda+3)-12B}.
}
\]

Equivalently,

\[
\boxed{
K_D(a,\Lambda)
=6B\frac{a^2(\Lambda+3)}{a^2(\Lambda+3)-12B}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Since `B>0` and `Lambda>0`,

\[
\boxed{K_D>0\quad\text{for }a>a_J,}
\]

while

\[
\boxed{K_D<0\quad\text{for }0<a<a_J.}
\]

Status: `PROVED_HERE`.

Thus the reduced active scalar acquires a wrong-sign kinetic term on the primitive side of the constraint pole.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

within the tested affine ADM readout.

This conclusion does not rely on the detailed potential term.

---

## 12. Full reduced quadratic form away from the pole

For completeness,

\[
\boxed{
L_{D,red}/M_P^2
=K_D(q_D')^2
-\frac{48B^2\Lambda}{a^2(\Lambda+3)-12B}\,q_Dq_D'
+V_D(a,\Lambda)q_D^2,
}
\]

where

\[
\boxed{
V_D
=-2B\Lambda\,
\frac{a^4(\Lambda+3)-48B^2}
{a^2[a^2(\Lambda+3)-12B]}.
}
\]

Status: `PROVED_HERE` by Schur complement.

The mixed `q_Dq_D'` term may be shifted into the potential by integration by parts; it does not change the kinetic-sign statement.

Status: `PROVED_HERE`.

---

## 13. The sheet-sum block remains healthy

The sum mode never couples to `(alpha,beta)` at quadratic order on the exact neutral background:

\[
\boxed{
L_S/M_P^2
=B[6(q_S')^2-2\Lambda q_S^2].
}
\]

Hence

\[
\boxed{c_s^2=1/3}
\]

and the kinetic coefficient remains positive for all `a>0`.

Status: `PROVED_HERE`.

The pathology is therefore not an intrinsic ghost of the positive-sign `P(X)=lambda X^2` matter sector. It is induced specifically in the **gravitationally active sheet-difference reduced block** by the opposite-readout scalar constraint.

Status: `PROVED_HERE`.

---

## 14. Relation to the earlier dust instability

The dust calculation found a large early amplification of the active difference mode but retained a standard positive matter kinetic sign in the hard/Newtonian reduction.

The conformal-radiation affine benchmark is more severe:

\[
\boxed{
\text{constraint invertibility is lost at finite }a_J,
}
\]

and the formal reduced kinetic term changes sign on the earlier side.

Status: `PROVED_HERE` within their respective benchmarks.

Therefore ordinary radiation pressure does **not** automatically regularize the neutral scalar difference sector of the minimal affine odd readout.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

for this explicit canonical radiation realization.

---

## 15. Relation to the TT radiation PASS

For tensor modes the same radiation background gave

\[
\boxed{a''/a=1}
\]

on both sheets, so the canonical TT operator was sheet-sign transparent and the reduced TT overlap passed exactly.

Status: prior `PROVED_HERE`.

The present scalar result shows that this tensor transparency does **not** extend to the constrained scalar sector.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is precisely why scalar perturbations were the correct next falsification test.

---

## 16. Scope: why this is not yet a no-go for all Layer I

The benchmark readout was intentionally minimal/affine in the scalar ADM variables:

\[
N_\pm=a(1\pm\alpha),
\qquad
N_\pm^i=\pm D^i\beta,
\]

with no source-visible common quadratic scalar correction.

A general reduced deck has

\[
\boxed{
\mathscr E_\pm
=\bar g\pm L[y]+C_2[y,y]+O(y^3),
}
\]

where the common Hessian `C_2` is forced/reconstructed rather than a new independent mode.

The background radiation stress contracts with `C_2` in the quadratic matter action and therefore changes the auxiliary scalar Hessian.

Status: `PROVED_HERE` by second variation / chain rule.

Thus the matrix `M` above is not universal over all possible non-affine reduced readouts.

Status: `PROVED_HERE`.

Consequently the correct global statement is **not**

\[
\text{“Layer I is refuted.”}
\]

The correct statement is

\[
\boxed{
\texttt{REFUTED: the minimal affine scalar odd readout is a globally healthy radiation completion.}
}
\]

---

## 17. Necessary repair condition for a non-affine deck

Let the common quadratic readout add a symmetric auxiliary correction

\[
\boxed{\Delta M(a,\Lambda)}
\]

to the scalar constraint matrix.

At the affine pole the null vector is

\[
\boxed{n=(1,-1)^T.}
\]

A necessary condition for a regular repaired constraint is

\[
\boxed{
n^T\Delta M(a_J,\Lambda)n\neq0
}
\]

unless the matter source is simultaneously constrained to the nongeneric compatibility subspace.

Status: `PROVED_HERE` by first-order eigenvalue perturbation / invertibility.

In addition, after the repair the reduced kinetic coefficient must remain positive on both sides:

\[
\boxed{K_D^{repaired}>0.}
\]

Status: necessary condition.

The repair must arise from the same one-graviton reduced reconstruction and may not introduce a new independent scalar gravitational pair.

Status: architecture requirement.

---

## 18. New decisive target

The next scalar calculation is now sharply defined:

> Compute the source-visible common scalar Hessian `C_2` forced by the reduced Moller/residual-intertwining deck on the conformal-radiation background, project it onto the affine null direction `n=(1,-1)`, and test whether it removes the constraint pole while preserving positive reduced kinetic energy.

There are only three possible outcomes:

1. `n^T Delta M n` is fixed nonzero with the healthy sign: scalar Layer I obtains a genuine nonlinear PASS;
2. it vanishes or has the wrong sign: the reduced one-graviton branch acquires a precise scalar no-go;
3. it is not fixed by on-shell/reduced data: Layer I remains underdetermined until an additional off-shell/reduced variational selection principle is specified.

This is now a substantially sharper frontier than asking generically whether “radiation pressure stabilizes dust.”