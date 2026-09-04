# Dust+radiation scalar transition: regular active block for the healthy `mu>3/2` family

**Date:** 2026-09-04

## Executive result

The pure-radiation scalar test identified a healthy reduced common-Hessian family

\[
\boxed{\mu>3/2}
\]

for the quadratic readout

\[
\boxed{c^{(2)}_{\mu\nu}=\mu h_{\mu\alpha}\bar g^{\alpha\beta}h_{\beta\nu}.}
\]

This note adds pressureless dust in a fully variational way and tests the active sheet-difference scalar block through the radiation-to-dust transition.

Use:

- radiation: `P(X)=lambda X^2`, with positive conformal weight `B=8 pi G a^4 p_r`;
- dust: irrotational clock dust with positive one-sector background density `rho_m`, and

\[
\boxed{Y:=8\pi G\,a^4\bar\rho_m=3A_ma>0;}
\]

- `X:=a^2>0`;
- one scalar harmonic `-D^2Q=Lambda Q`, `Lambda>1` on the hard/subcurvature patch.

The full active difference block has two physical matter pairs: one radiation pair and one dust pair. Scalar gravity remains auxiliary.

The key results are:

1. For every `mu>3/2`, the lapse/shift auxiliary matrix is invertible for all `a>0`, `B>0`, `Y>0`, `Lambda>0`.

2. Including the dust density multiplier, the full algebraic auxiliary Hessian remains invertible for all `a>0`. Hence there is no hidden scalar constraint bifurcation anywhere through the transition.

3. After eliminating all auxiliaries, the two-variable reduced velocity Hessian has exactly one positive and one negative eigenvalue for all `a>0`. This signature is constant and matches the healthy radiation-plus-dust clock convention. The negative dust-clock sign is already present in standard one-sector GR dust and is not by itself a ghost criterion.

4. The primitive asymptotic characteristic polynomial factorizes exactly as

\[
\boxed{
(s^2-1)\left(s^2+\omega_-^2\right)=0,
}
\]

with

\[
\boxed{
\omega_-^2
=\frac{\Lambda}{3}
\frac{(2\mu+1)(4\mu-5)}{(2\mu-3)(4\mu-1)}>0
}
\]

for `mu>3/2`. Thus the past modes are exactly one healthy radiation oscillator plus the expected dust growing/decaying pair.

5. The future asymptotic characteristic polynomial is independent of `mu` and factorizes as

\[
\boxed{
(s^2+\Lambda/3)(s+1)^2=0.
}
\]

Thus the future contains one radiation oscillator and the repeated dust root `s=-1`. The repeated dust root is the clock-variable form of the previously derived secular/Dollard dust asymptotic; it does not introduce a new pair.

6. Since the reduced coefficients are smooth for all finite `a>0`, there is a finite symplectic transfer matrix through the ordinary dust/radiation crossover. The only long-range modification is the already-known dust Dollard shear at the future end.

Therefore:

\[
\boxed{
\texttt{PASS: the }\mu>3/2\texttt{ reduced scalar active block crosses a neutral dust+radiation transition without a scalar constraint pole, kinetic-sign crossing, or extra canonical pair.}
}
\]

This is a Layer-I reduced result. It does **not** prove a local Diff/HDA Layer-II lift, nor does it prove absence of finite Jeans-like amplification of the physical dust mode.

---

## 1. Matter representatives

### Radiation

Use

\[
\boxed{P(X)=\lambda X^2,\qquad \lambda>0,}
\]

so

\[
w=c_s^2=1/3.
\]

Status: `KNOWN_THEOREM` / direct calculation.

Define

\[
\boxed{B:=8\pi G\,a^4\bar p_r>0.}
\]

On a Milne parent background `B` is constant.

### Dust

Use the irrotational dust action

\[
\boxed{
S_d=-\frac12\int d^4x\sqrt{-g}\,ho
\left(g^{\mu\nu}\partial_\mu T\partial_\nu T+1\right).
}
\]

Variation in `rho` imposes the unit-timelike clock condition, and the stress tensor is

\[
T_{\mu\nu}=\rho\,\partial_\mu T\partial_\nu T.
\]

Status: `KNOWN_THEOREM`.

For a homogeneous Milne clock `\bar T'=a`, conservation gives

\[
\bar\rho_m\propto a^{-3}.
\]

Define

\[
\boxed{Y:=8\pi G\,a^4\bar\rho_m=3A_ma.}
\]

Status: `PROVED_HERE`.

Hence in the primitive radiation regime

\[
Y=O(a),
\]

while

\[
X=a^2=O(a^2).
\]

At late time

\[
X\gg Y\gg B
\]

for fixed positive dust/radiation charges.

---

## 2. One-sector dust quadratic action

On the spatially-flat scalar gauge slice, write for sheet sign `sigma=+/-`

\[
N_\sigma=a(1+\sigma\alpha),
\qquad
N_\sigma^i=\sigma D^i\beta,
\]

and

\[
T_\sigma=\bar T+\tau_\sigma,
\qquad
\rho_\sigma=\bar\rho_m(1+\delta_\sigma).
\]

Define

\[
u_\sigma:=\tau_\sigma'/a.
\]

A direct second-order expansion of the dust action gives

\[
\boxed{
L_{d,\sigma}^{(2)}
=\frac{a^4\bar\rho_m}{2}
\left[
(u_\sigma-\sigma\alpha)^2
-\frac{(D\tau_\sigma)^2}{a^2}
-2\sigma\frac{D_i\beta D^i\tau_\sigma}{a}
+2\delta_\sigma(u_\sigma-\sigma\alpha)
\right].
}
\]

Status: `PROVED_HERE` by direct ADM expansion.

The density perturbation is algebraic, as expected for pressureless dust.

---

## 3. Sheet-difference dust variables

Define normalized active variables

\[
\boxed{
q_m:=\frac{\tau_+-\tau_-}{\sqrt2\,a},
\qquad
\delta_m:=\frac{\delta_+-\delta_-}{\sqrt2}.
}
\]

Since `a'/a=1` on Milne,

\[
\boxed{u_m=q_m'+q_m.}
\]

The active dust block in units `M_P^2=(8\pi G)^{-1}` is

\[
\boxed{
\begin{aligned}
L_{d,D}/M_P^2
={}&\frac{Y}{2}\left[u_m^2-\Lambda q_m^2+2\delta_m u_m\right]\\
&-\sqrt2Y\alpha(u_m+\delta_m)
-\sqrt2Y\Lambda\beta q_m
+L_{d,aux}^{(\mu)}.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

The common metric Hessian contributes only to the algebraic scalar metric block through the background dust stress.

---

## 4. Dust contribution to the auxiliary matrix

Relative to the linear scalar tangent

\[
h_{00}=-2a^2\alpha,
\qquad
h_{0i}=a^2D_i\beta,
\]

the quadratic common metric term is

\[
c^{(2)}_{\mu\nu}=\mu h_{\mu\alpha}\bar g^{\alpha\beta}h_{\beta\nu}.
\]

Since dust has zero background pressure, only its timelike stress contributes to the common second-jet contraction.

Combining the direct dust ADM quadratic terms with the common correction gives the dust contribution

\[
\boxed{
\Delta M_d
=\begin{pmatrix}
2Y(1-2\mu) & 0\\
0 & \Lambda Y(\mu-1)
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

---

## 5. Full lapse/shift matrix through the transition

The pure-radiation `mu` matrix was

\[
\boxed{
M_r^{(\mu)}
=\begin{pmatrix}
(15-12\mu)B-3X & X\Lambda\\
X\Lambda & \Lambda[X+(2\mu-3)B]
\end{pmatrix}.
}
\]

Adding dust gives

\[
\boxed{
M_{mr}^{(\mu)}
=\begin{pmatrix}
(15-12\mu)B-3X+2Y(1-2\mu) & X\Lambda\\
X\Lambda & \Lambda[X+(2\mu-3)B+(\mu-1)Y]
\end{pmatrix}.
}
\]

Status: `PROVED_HERE`.

For

\[
\boxed{\mu>3/2,}
\]

the upper-left entry is strictly negative:

\[
(15-12\mu)B<0,
\]

\[
-3X<0,
\]

\[
2Y(1-2\mu)<0.
\]

The lower-right entry is strictly positive:

\[
X+(2\mu-3)B+(\mu-1)Y>0.
\]

Therefore

\[
\boxed{
\det M_{mr}^{(\mu)}
=M_{11}M_{22}-X^2\Lambda^2<0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus no lapse/shift scalar pole exists anywhere on the positive transition branch.

---

## 6. Expanded determinant certificate

Explicitly,

\[
\boxed{
\det M_{mr}^{(\mu)}=-\Lambda\,\mathcal P_M,
}
\]

where

\[
\boxed{
\begin{aligned}
\mathcal P_M={}&
(24\mu^2-66\mu+45)B^2
+(18\mu-24)BX\\
&+(20\mu^2-43\mu+21)BY
+(\Lambda+3)X^2\\
&+(7\mu-5)XY
+(4\mu^2-6\mu+2)Y^2.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

For `mu>3/2`, every displayed coefficient is strictly positive:

\[
24\mu^2-66\mu+45
=3(4\mu-5)(2\mu-3)>0,
\]

\[
18\mu-24>0,
\]

\[
20\mu^2-43\mu+21>0,
\]

\[
7\mu-5>0,
\]

\[
4\mu^2-6\mu+2=2(2\mu-1)(\mu-1)>0.
\]

Hence

\[
\boxed{\mathcal P_M>0.}
\]

This is a second independent proof of the no-pole theorem.

---

## 7. Full algebraic auxiliary Hessian including dust density

The algebraic variables are

\[
\boxed{(\alpha,\beta,\delta_m).}
\]

Their quadratic Hessian has determinant

\[
\boxed{
\det H_{aux}
=-4\Lambda Y^2
\left[X+(2\mu-3)B+(\mu-1)Y\right].
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

For `mu>3/2`, `Y>0`, `Lambda>0`, the bracket is strictly positive. Therefore

\[
\boxed{\det H_{aux}\neq0}
\]

for every finite `a>0` with nonzero dust density.

At `Y=0` the dust density multiplier simply leaves the theory and the already-proved pure-radiation `2x2` auxiliary block remains regular.

Status: `PROVED_HERE`.

Thus the transition does not hide a scalar constraint bifurcation in the dust density sector.

---

## 8. Fully reduced velocity Hessian

Eliminate all algebraic variables `(alpha,beta,delta_m)`.

Let

\[
q_r
\]

be the active radiation field variable and

\[
q_m
\]

the active dust clock variable.

The reduced velocity Hessian is

\[
\boxed{
H_v=
\begin{pmatrix}
12B & -12B\\
-12B & H_{mm}
\end{pmatrix},
}
\]

with

\[
\boxed{
H_{mm}
=-\frac{\mathcal Q}{X+(2\mu-3)B+(\mu-1)Y},
}
\]

where

\[
\boxed{
\begin{aligned}
\mathcal Q={}&
(24\mu^2-66\mu+45)B^2
+(18\mu-24)BX\\
&+(20\mu^2-41\mu+18)BY
+(\Lambda+3)X^2\\
&+(7\mu-4)XY
+(4\mu^2-5\mu+1)Y^2.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

For `mu>3/2`, every coefficient in `Q` is positive, so

\[
H_{mm}<0.
\]

The determinant is

\[
\boxed{
\det H_v
=-\frac{12B\,\mathcal P_K}
{X+(2\mu-3)B+(\mu-1)Y},
}
\]

with

\[
\boxed{
\begin{aligned}
\mathcal P_K={}&
(24\mu^2-42\mu+9)B^2
+(18\mu-12)BX\\
&+(20\mu^2-29\mu+6)BY
+(\Lambda+3)X^2\\
&+(7\mu-4)XY
+(4\mu^2-5\mu+1)Y^2.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

For `mu>3/2` all coefficients in `P_K` are positive. Hence

\[
\boxed{\det H_v<0.}
\]

Since

\[
H_{rr}=12B>0,
\]

the velocity Hessian has exactly one positive and one negative eigenvalue for all `a>0`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 9. Why the negative dust-clock direction is not an added ghost

The same irrotational dust clock variable has negative reduced kinetic coefficient already in ordinary one-sector GR after lapse/shift/density elimination.

For standard GR dust on the same open scalar harmonic, direct reduction gives

\[
\boxed{K_{dust}^{GR}=-(\Lambda+3)X<0.}
\]

Status: `PROVED_HERE` by the same dust action reduction.

Thus the sign convention of the reduced clock coordinate is not a ghost diagnostic by itself.

The physically relevant transition test is whether the number/signature of matter kinetic directions changes relative to the healthy radiation+dust benchmark.

Here it does not:

\[
\boxed{\operatorname{signature}(H_v)=(+,-)}
\]

for the whole transition.

Status: `PROVED_HERE`.

There is no additional negative kinetic direction and no kinetic eigenvalue crosses zero.

This does not eliminate the ordinary Jeans-type dust instability.

---

## 10. DOF count

Before scalar auxiliary elimination, the active matter block contains:

- one radiation scalar pair;
- one dust scalar pair.

The variables `alpha`, `beta`, and `delta_m` are algebraic in the gauge-fixed quadratic action.

Their Hessian is invertible for `mu>3/2`, so eliminating them does not change the number of physical pairs.

Therefore the active difference block carries exactly

\[
\boxed{2\text{ matter pairs}}
\]

and

\[
\boxed{0\text{ scalar gravitational pairs}.}
\]

Status: `PROVED_HERE`.

The sheet-sum block independently carries the other two matter pairs and remains gravity-neutral at quadratic order on the exact neutral background.

Status: prior `PROVED_HERE`.

Thus the complete two-sector dust+radiation scalar phase space still contains four matter pairs and no scalar graviton pair.

---

## 11. Primitive asymptotic characteristic polynomial

Use

\[
X=a^2,
\qquad
Y=3A_ma.
\]

As

\[
a\to0,
\]

both `X` and `Y` vanish, with

\[
X=O(a^2),
\qquad
Y=O(a).
\]

After exact auxiliary elimination, the constant-coefficient primitive characteristic determinant factorizes as

\[
\boxed{
\det\mathcal C_-(s)
\propto
(s-1)(s+1)
\left[
(24\mu^2-42\mu+9)s^2
+\Lambda(8\mu^2-6\mu-5)
\right].
}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{s_{dust}=\pm1}
\]

and

\[
\boxed{s_{rad}=\pm i\omega_-}
\]

with

\[
\boxed{
\omega_-^2
=\Lambda
\frac{8\mu^2-6\mu-5}
{24\mu^2-42\mu+9}.
}
\]

Equivalently,

\[
\boxed{
\omega_-^2
=\frac\Lambda3
\frac{(2\mu+1)(4\mu-5)}
{(2\mu-3)(4\mu-1)}.
}
\]

Status: `PROVED_HERE`.

For

\[
\mu>3/2,
\]

\[
\boxed{\omega_-^2>0.}
\]

Thus the primitive active system contains exactly:

\[
\boxed{
\text{one oscillatory radiation pair + one dust growing/decaying pair}.}
\]

No additional scalar mode appears.

---

## 12. Explicit `mu=2` primitive asymptotic

For

\[
\boxed{\mu=2,}
\]

\[
\boxed{\omega_-^2=5\Lambda/7.}
\]

The characteristic polynomial is

\[
\boxed{
(s^2-1)(7s^2+5\Lambda)=0.
}
\]

Status: `PROVED_HERE`.

This reproduces exactly the healthy primitive radiation oscillator found in the pure-radiation `mu=2` test, together with the ordinary dust hyperbolic pair.

---

## 13. Future asymptotic characteristic polynomial

As

\[
a\to\infty,
\]

\[
X=a^2\gg Y\sim a\gg B.
\]

After exact auxiliary elimination, the leading second-order system has coefficient matrices whose characteristic determinant is

\[
\boxed{
\det\mathcal C_+(s)
\propto
\left(s^2+\frac\Lambda3\right)(s+1)^2.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore the future modes are

\[
\boxed{s_{rad}=\pm i\sqrt{\Lambda/3}}
\]

and

\[
\boxed{s_{dust}=-1\quad\text{double}.}
\]

The result is independent of `mu` because the common-Hessian matter corrections are subleading relative to the `a^2` Einstein scalar-gradient block at late time.

Status: `PROVED_HERE`.

---

## 14. Relation of the repeated dust root to Dollard

A repeated root

\[
s=-1
\]

produces the clock-variable basis

\[
\boxed{q_m\sim e^{-\eta},\qquad q_m\sim\eta e^{-\eta}.}
\]

Status: `KNOWN_THEOREM` for a repeated constant-coefficient root.

This is the clock-variable version of the secular logarithmic dust correction already derived in the density/velocity variables:

\[
a\theta_D=-3A D_m\eta+P_m+o(1).
\]

Status: prior `PROVED_HERE`.

Thus the late transition asymptotic requires the same Dollard-type triangular canonical shear and introduces no new datum.

Status: `PROVED_HERE`.

---

## 15. Smooth finite transition transfer

For every finite interval

\[
0<a_1\le a\le a_2<\infty,
\]

the reduced coefficient matrices are rational functions of `(X,Y,B)` whose only possible denominators are the auxiliary determinants already proved nonzero.

Therefore the first-order reduced Hamiltonian system has smooth coefficients on the entire ordinary dust/radiation crossover.

Status: `PROVED_HERE`.

Standard linear ODE theory gives a unique finite invertible transfer map between any two finite Cauchy slices.

Status: `KNOWN_THEOREM`.

Because the evolution comes from a reduced quadratic variational system, its phase-space transfer is symplectic.

Status: `KNOWN_THEOREM` / application.

No new boundary datum or extra scalar pair is required at the crossover.

Status: `PROVED_HERE`.

---

## 16. Two-ended modified scattering picture

At the primitive end, the coefficient corrections to the constant characteristic system scale as positive powers of `a=e^eta` and are exponentially integrable as

\[
\eta\to-\infty.
\]

Status: `PROVED_HERE` by the `X=O(e^{2eta})`, `Y=O(e^eta)` expansion.

At the future end, radiation-dust cross couplings are suppressed relative to the dominant dust block by inverse powers of `a`, while the dust self-sector carries the previously identified resonant secular term.

After applying the dust Dollard shear, the remaining corrections are short-range in conformal time on the tested hard patch.

Status: `PROVED_HERE` at asymptotic order / `KNOWN_THEOREM` for the resulting modified-wave construction.

Therefore a two-ended modified symplectic Moller map exists on this linear reduced patch.

Status: `PROVED_HERE` conditional on the standard asymptotic ODE wave-operator hypotheses.

---

## 17. What this PASS does not prove

This result does not establish:

- absence of ordinary finite Jeans amplification of the physical dust difference mode;
- nonlinear scalar stability;
- supercurvature/threshold `Lambda<=1` behavior;
- a unique value of `mu`;
- a local Diff-equivariant spacetime readout realizing the same second jet;
- HDA/Cartan/Holst scalar closure;
- the historical Janus local nonlinear source factors.

Status: scope statement.

In particular, a physical dust growing mode is expected and is not classified as a ghost.

---

## 18. Result and new frontier

The combined pure-radiation and transition results now give a nontrivial reduced cosmological scalar patch:

\[
\boxed{
\mu>3/2
\quad\Longrightarrow\quad
\begin{cases}
\text{pure radiation: no pole, positive radiation Hamiltonian},\\
\text{dust+radiation transition: no auxiliary pole},\\
\text{constant matter kinetic signature},\\
\text{correct primitive/future mode count},\\
\text{finite symplectic crossover transfer},\\
\text{no scalar graviton pair}.
\end{cases}
}
\]

Status: `PROVED_HERE` within the stated reduced neutral hard/subcurvature benchmark.

Therefore:

\[
\boxed{
\texttt{PASS: a nontrivial multi-era cosmological scalar Layer-I patch exists in this reduced family.}
}
\]

The next meaningful falsification is no longer the homogeneous or linear transition itself. It is one of:

1. test the `Lambda->1+` threshold/supercurvature corner;
2. compute a gauge-invariant observable transfer matrix and quantify dust-difference amplification;
3. attempt a Layer-II local Diff/HDA lift of a representative `mu>3/2` second jet and see whether the one-parent scalar constraint can reproduce it.

The most decisive architectural next step is (3), because reduced/on-shell geometry alone was already proved insufficient to fix the normal-normal second jet.