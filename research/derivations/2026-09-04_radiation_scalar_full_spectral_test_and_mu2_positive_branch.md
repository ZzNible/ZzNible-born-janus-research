# Radiation scalar full finite-Lambda test and a healthy `mu>3/2` branch

**Date:** 2026-09-04

## Executive result

The previous scalar-common-Hessian note showed that the metric-component affine choice `mu=0` removes the finite scalar constraint pole and the early kinetic ghost of the ADM-affine benchmark. That was only a **pole/kinetic PASS**; finite-`Lambda` spectral stability was left open.

This note closes that test.

For the one-parameter reduced common-Hessian family

\[
\boxed{
c_{\mu\nu}^{(2)}
=\mu\,h_{\mu\alpha}\bar g^{\alpha\beta}h_{\beta\nu},
}
\]

the active radiation-difference reduced Lagrangian for one scalar harmonic can be written, up to a boundary term, as

\[
\boxed{
L_{red}=K_\mu(\eta)\,q'^2-U_\mu(\eta)\,q^2.
}
\]

The results are:

1. `mu=0` has `K_0>0` and no constraint pole for all subcurvature modes, but

\[
\boxed{U_0/K_0\to-5\Lambda/9}
\]

as `a->0`. Thus the primitive radiation scalar is asymptotically hyperbolic/tachyonic. The earlier `mu=0` result is **not** a full stability PASS.

2. For every

\[
\boxed{\mu>3/2,}
\]

the scalar constraint determinant is nonzero for all `a>0`, the reduced kinetic coefficient is positive for all `a>0`, and the full Sturm-Liouville potential is positive for all `a>0` and every subcurvature scalar harmonic `Lambda>1`.

3. Therefore the quadratic canonical Hamiltonian after a time-dependent momentum shear is positive:

\[
\boxed{
H=\frac{p^2}{4K_\mu}+U_\mu q^2>0.
}
\]

4. Both primitive and future asymptotics are oscillatory and differ from constant-frequency systems only by exponentially decaying coefficients. Standard two-sided symplectic wave/Moller maps therefore exist on the linear hard/subcurvature patch.

5. The especially simple choice

\[
\boxed{\mu=2}
\]

gives manifestly positive polynomials:

\[
\boxed{
K_2
=6B\frac{(\Lambda+3)x^2+24x+21}
{(\Lambda+3)x^2+12x+9}>0,
}
\]

and

\[
\boxed{
U_2
=\frac{2B\Lambda\,P_2(x)}{[(\Lambda+3)x^2+12x+9]^2}>0,
}
\]

with

\[
\boxed{
P_2(x)
=(\Lambda+3)^2x^4
+60(\Lambda+3)x^3
+[54(\Lambda+3)+288]x^2
+540x+405.
}
\]

Thus the pure-radiation reduced scalar Layer-I problem has an explicit healthy quadratic family. This is a genuine **Layer-I scalar PASS** on the stated patch. It is not yet a local Diff/HDA Layer-II completion.

---

## 1. Starting reduced Lagrangian

Use the neutral two-sector conformal-radiation benchmark

\[
P(X)=\lambda X^2,
\qquad
B=8\pi G\,a^4\bar p>0,
\]

and a scalar harmonic

\[
-D^2Q=\Lambda Q.
\]

For open `H^3`, ordinary subcurvature harmonics satisfy

\[
\boxed{\Lambda>1}
\]

with the threshold `Lambda=1` belonging to the zero/supercurvature corner.

Status: `KNOWN_THEOREM`.

Define

\[
\boxed{x:=a^2/B>0,}
\]

and

\[
\boxed{A:=\Lambda+3>4.}
\]

The common-Hessian family gives an auxiliary determinant polynomial

\[
\boxed{
D_\mu(x)
=-Ax^2+6(4-3\mu)x
+3(5-4\mu)(2\mu-3),
}
\]

and kinetic numerator

\[
\boxed{
N_\mu(x)
=-Ax^2+6(2-3\mu)x
+3(2\mu-3)(1-4\mu).
}
\]

The determinant is

\[
\boxed{\det M_\mu=B^2\Lambda D_\mu(x),}
\]

and

\[
\boxed{K_\mu=6B\frac{N_\mu}{D_\mu}.}
\]

Status: prior `PROVED_HERE`.

---

## 2. Remove the mixed `q q'` term

Before the boundary shear, write

\[
L=K_\mu q'^2+C_\mu q q'+V_\mu q^2.
\]

The exact coefficients may be represented with

\[
\mathcal D_\mu
:=Ax^2+(18\mu-24)x+24\mu^2-66\mu+45
=-D_\mu.
\]

Then

\[
\boxed{
C_\mu=-\frac{48B\Lambda x}{\mathcal D_\mu},
}
\]

and

\[
\boxed{
V_\mu
=-2B\Lambda
\frac{Ax^2+(18\mu-12)x+24\mu^2-18\mu-15}
{\mathcal D_\mu}.
}
\]

Status: `PROVED_HERE` by Schur complement.

Since

\[
Cqq'=\frac12(Cq^2)'-\frac12C'q^2,
\]

we may drop the boundary term and define

\[
\boxed{
U_\mu:=\frac12C_\mu'-V_\mu.
}
\]

Thus

\[
\boxed{L\simeq K_\mu q'^2-U_\mu q^2.}
\]

Status: `PROVED_HERE`.

The Euler equation is

\[
\boxed{(K_\mu q')'+U_\mu q=0.}
\]

---

## 3. Exact positive-polynomial form of `U_mu`

Because

\[
x'=2x,
\]

direct differentiation gives

\[
\boxed{
U_\mu
=\frac{2B\Lambda\,P_\mu(A,x)}{\mathcal D_\mu^2},
}
\]

with

\[
\boxed{
\begin{aligned}
P_\mu(A,x)
={}&A^2x^4
+12A(3\mu-1)x^3\\
&+6\Big[A(8\mu^2-14\mu+5)
+54\mu^2-108\mu+48\Big]x^2\\
&+36(\mu-1)(4\mu-5)(6\mu-7)x\\
&+9(2\mu-3)(2\mu+1)(4\mu-5)^2.
\end{aligned}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This factorized coefficient form is the key to the global sign proof below.

---

## 4. Correction: `mu=0` is tachyonic at primitive radiation

For `mu=0`, the previous note proved

\[
\boxed{K_0>0}
\]

and no constraint pole for all `a>0, Lambda>1`.

But the primitive limit is

\[
\boxed{K_0\to\frac65B.}
\]

Also

\[
\boxed{C_0\to0,}
\]

and

\[
\boxed{V_0\to\frac23B\Lambda.}
\]

Therefore

\[
\boxed{U_0\to-\frac23B\Lambda.}
\]

Hence

\[
\boxed{
\frac{U_0}{K_0}
\to-\frac{5\Lambda}{9}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The primitive equation becomes

\[
\boxed{q''-\frac{5\Lambda}{9}q=0,}
\]

with solutions

\[
\boxed{q\sim e^{\pm\sqrt{5\Lambda/9}\,\eta}.}
\]

Status: `PROVED_HERE`.

Thus:

\[
\boxed{
\texttt{REFUTED: }\mu=0\texttt{ is spectrally healthy all the way to the primitive radiation asymptotic.}
}
\]

The earlier statement remains valid only as:

\[
\boxed{
\texttt{PASS: no scalar constraint pole and no kinetic ghost for }\mu=0.
}
\]

---

## 5. Primitive sign conditions for general `mu`

As `x->0`,

\[
\boxed{
K_\mu
\to
6B\frac{4\mu-1}{4\mu-5}.
}
\]

Status: `PROVED_HERE`.

Also

\[
\boxed{
U_\mu
\to
2B\Lambda\frac{2\mu+1}{2\mu-3}.
}
\]

Status: `PROVED_HERE`.

Therefore the primitive squared frequency in the `q` Sturm-Liouville variable is

\[
\boxed{
\omega_-^2
=\frac{U_-}{K_-}
=\frac\Lambda3
\frac{(2\mu+1)(4\mu-5)}{(2\mu-3)(4\mu-1)}.
}
\]

Status: `PROVED_HERE`.

A necessary primitive condition for both positive kinetic energy and oscillatory propagation is satisfied, in particular, on

\[
\boxed{\mu>3/2.}
\]

There is another primitive sign window `mu<-1/2`, but it will not be needed for the constructive theorem below.

---

## 6. Global no-pole theorem for `mu>3/2`

Assume

\[
\boxed{\mu>3/2.}
\]

Then every coefficient of `D_mu` is strictly negative:

\[
-A<0,
\]

\[
6(4-3\mu)<0,
\]

and

\[
3(5-4\mu)(2\mu-3)<0
\]

because

\[
5-4\mu<0,
\qquad
2\mu-3>0.
\]

Therefore for every `x>0`,

\[
\boxed{D_\mu(x)<0.}
\]

Hence

\[
\boxed{\det M_\mu\neq0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

No finite scalar-constraint pole exists anywhere on the positive-`a` radiation branch.

---

## 7. Global positive kinetic theorem for `mu>3/2`

For the same range, every coefficient of

\[
N_\mu(x)
=-Ax^2+6(2-3\mu)x
+3(2\mu-3)(1-4\mu)
\]

is strictly negative:

\[
-A<0,
\]

\[
2-3\mu<0,
\]

and

\[
(2\mu-3)(1-4\mu)<0.
\]

Thus

\[
\boxed{N_\mu(x)<0\quad\forall x>0.}
\]

Since `D_mu<0`,

\[
\boxed{
K_\mu=6B\frac{N_\mu}{D_\mu}>0
}
\]

for every `a>0` and every `Lambda>1`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 8. Global positive potential theorem for `mu>3/2`

Consider the coefficients of `P_mu(A,x)`.

For

\[
\mu>3/2,
\]

the `x^4` coefficient is

\[
A^2>0.
\]

The `x^3` coefficient is

\[
12A(3\mu-1)>0.
\]

The `x` coefficient is

\[
36(\mu-1)(4\mu-5)(6\mu-7)>0.
\]

The constant coefficient is

\[
9(2\mu-3)(2\mu+1)(4\mu-5)^2>0.
\]

For the `x^2` coefficient, note

\[
8\mu^2-14\mu+5
=8(\mu-1/2)(\mu-5/4)>0
\]

for `mu>3/2`, and

\[
54\mu^2-108\mu+48
=54(\mu-2/3)(\mu-4/3)>0.
\]

Therefore

\[
A(8\mu^2-14\mu+5)
+54\mu^2-108\mu+48>0.
\]

Hence **every coefficient** of `P_mu` is strictly positive.

Thus, for `x>0`,

\[
\boxed{P_\mu(A,x)>0.}
\]

Since the denominator is squared,

\[
\boxed{U_\mu>0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This proves absence of a local tachyonic sign anywhere on the radiation branch in this quadratic reduced model.

---

## 9. Positive canonical Hamiltonian

After the boundary shear removing `C_mu q q'`,

\[
L=K_\mu q'^2-U_\mu q^2.
\]

The canonical momentum is

\[
\boxed{p=2K_\mu q'.}
\]

Therefore

\[
\boxed{
H=\frac{p^2}{4K_\mu}+U_\mu q^2.
}
\]

For `mu>3/2`, both coefficients are positive:

\[
\boxed{H>0}
\]

for every nonzero scalar state at fixed `eta`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is a stronger statement than the absence of a kinetic ghost alone.

Because the Hamiltonian is time-dependent, finite parametric/Bogoliubov amplification is still possible; positivity does not imply a trivial transfer matrix.

Status: `KNOWN_THEOREM` / scope statement.

---

## 10. Two oscillatory asymptotics

As `x->infinity`,

\[
\boxed{K_\mu\to6B,}
\]

and

\[
\boxed{U_\mu\to2B\Lambda.}
\]

Therefore

\[
\boxed{\omega_+^2\to\Lambda/3.}
\]

Status: `PROVED_HERE`.

At primitive radiation,

\[
\boxed{
\omega_-^2
=\frac\Lambda3
\frac{(2\mu+1)(4\mu-5)}{(2\mu-3)(4\mu-1)}>0
}
\]

for `mu>3/2`.

Status: `PROVED_HERE`.

Since

\[
x\propto e^{2\eta},
\]

the coefficients approach their primitive constants as

\[
O(e^{2\eta})
\qquad(\eta\to-\infty),
\]

and their future constants as

\[
O(e^{-2\eta})
\qquad(\eta\to+\infty).
\]

Status: `PROVED_HERE` by rational expansion in `x` and `1/x`.

These corrections are integrable in conformal time.

Status: `PROVED_HERE`.

Standard linear Hamiltonian scattering theory therefore supplies two-sided symplectic wave/Moller maps between the asymptotic oscillator phase spaces.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application, conditional only on the standard finite-dimensional/harmonic-mode wave-operator assumptions.

No new canonical datum is needed.

Status: `PROVED_HERE`.

---

## 11. Explicit healthy representative `mu=2`

Choose

\[
\boxed{\mu=2.}
\]

Then

\[
\boxed{D_2=-Ax^2-12x-9<0,}
\]

and

\[
\boxed{N_2=-Ax^2-24x-21<0.}
\]

Therefore

\[
\boxed{
K_2
=6B\frac{Ax^2+24x+21}{Ax^2+12x+9}>0.
}
\]

Status: `PROVED_HERE`.

The potential polynomial becomes

\[
\boxed{
P_2
=A^2x^4+60Ax^3+(54A+288)x^2+540x+405.
}
\]

Every coefficient is manifestly positive, hence

\[
\boxed{
U_2
=\frac{2B\Lambda P_2}{(Ax^2+12x+9)^2}>0.
}
\]

Status: `PROVED_HERE`.

The asymptotic kinetic and frequencies are

\[
\boxed{K_{2,-}=14B,}
\]

\[
\boxed{\omega_{2,-}^2=5\Lambda/7,}
\]

and

\[
\boxed{K_{2,+}=6B,\qquad\omega_{2,+}^2=\Lambda/3.}
\]

Status: `PROVED_HERE`.

Thus `mu=2` gives an especially transparent explicit healthy scalar radiation representative.

---

## 12. An exact reduced readout realization of arbitrary `mu`

At second order it is sufficient to specify

\[
g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3).
\]

A local rational matrix function realizing this Taylor series on a reduced self-adjoint chart is

\[
\boxed{
f_\mu(X)
=[I+(1-\mu)X][I-\mu X]^{-1},}
\]

with

\[
\boxed{g_+(X)=\bar g\,f_\mu(X),
\qquad
g_-(X)=\bar g\,f_\mu(-X).}
\]

Indeed,

\[
\boxed{f_\mu(X)=I+X+\mu X^2+O(X^3).}
\]

Status: `PROVED_HERE`.

The sheet exchange `X->-X` is exact for this reduced chart.

Status: `PROVED_HERE`.

Only `mu=1/2` makes this rational family reciprocal in the strict sense

\[
f_\mu(-X)=f_\mu(X)^{-1}.
\]

Status: `PROVED_HERE`.

Therefore the healthy `mu>3/2` branch explicitly abandons strict inverse/reciprocal soldering while retaining a one-state two-readout reduced involution.

Status: `PROVED_HERE` as a kinematic distinction.

The rational realization has finite-field poles and is only asserted on a sufficiently small reduced patch.

Status: scope statement.

---

## 13. What is now refuted and what passes

### Refuted

\[
\boxed{
\texttt{REFUTED: }\mu=0\texttt{ gives a fully stable primitive-radiation scalar branch.}
}
\]

It has no ghost/pole but is tachyonic as `a->0`.

The previous exponential and exact-bivariation values `mu=1/2,1` already failed by kinetic sign.

### Passed

\[
\boxed{
\texttt{PASS: every }\mu>3/2\texttt{ has no scalar pole, positive kinetic energy and positive Sturm-Liouville potential on pure radiation for }a>0,\Lambda>1.
}
\]

Status: `PROVED_HERE`.

This closes the pure-radiation hard/subcurvature scalar stability test for this reduced family.

---

## 14. Architectural implication

The exact homogeneous radiation fold was affine in the spatial metric variable `q=a^2`, but the **inhomogeneous constrained scalar sector does not select the same quadratic coordinate**. The fully stable family requires a nonzero common scalar Hessian, and the simplest manifest representative found here is `mu=2`.

Status: `PROVED_HERE` for the benchmark; no uniqueness claim.

Therefore:

\[
\boxed{
\text{homogeneous affine fold}\not\Rightarrow\text{zero inhomogeneous scalar common Hessian}.
}

Status: `PROVED_HERE`.

This is another warning that a successful FLRW coordinate identity does not determine the full constrained perturbation readout.

---

## 15. New frontier

The pure-radiation scalar sector now has an explicit healthy reduced patch. The next decisive test is to add dust while preserving the same reduced sheet readout family.

The preferred benchmark is `mu=2` because every pure-radiation sign is manifest and no fine tuning is involved.

The target is a coupled active difference block

\[
\boxed{X_D=(q_r,p_r,q_m,p_m)}
\]

on the exact neutral dust+radiation background, with:

- primitive asymptotic equal to the healthy `mu=2` radiation oscillator;
- late dust asymptotic equipped with the previously derived Dollard momentum;
- no zero of the scalar auxiliary determinant through the transition;
- positive kinetic matrix after constraint reduction;
- no extra matter or gravitational pair;
- finite symplectic transfer matrix between the two asymptotic bases.

A failure of this `mu=2` transition would be the next precise no-go. A PASS would establish a nontrivial multi-era scalar Layer-I patch.