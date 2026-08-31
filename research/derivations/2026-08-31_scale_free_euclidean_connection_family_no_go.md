# Scale-free Euclidean pure-metric horizontal connections: classification and quadratic no-go

**Date:** 2026-08-31

This pass continues the quadratic failure of the de Donder/York slice reflection and asks the natural next question:

> Was that failure an accident of the de Donder/York projector, or does it persist for the full scale-free Euclidean-covariant family of pure-metric horizontal connections around the flat common background?

The answer is stronger than in the previous pass.

Under translation invariance, rotation covariance, scale covariance, configuration-only dependence and the exact gauge right-inverse condition, the linear horizontal connection is a **one-parameter family**. The de Donder/York choice is only one point of that family. An exact finite Fourier certificate shows that **no value of the parameter** admits a quadratic nonlinear Hessian capable of satisfying the normal-equivariance equation, even allowing an arbitrary regular gravity/embedding-only lapse reaction and arbitrary shifts.

Thus the entire scale-free Euclidean pure-metric connection family is `REFUTED` at quadratic normal order.

This does **not** yet refute a genuinely relational `F_X`: a surviving connection must use additional embedding/boundary/Born data, introduce a scale/spectral datum, or otherwise leave the pure-metric Euclidean scale-free class.

All statuses use the project vocabulary.

---

## 1. Setup

Work around the flat common spatial background

\[
q_0=\delta
\]

on nonzero Fourier modes. Let

\[
(L_k\xi)_{ij}=k_i\xi_j+k_j\xi_i
\]

be the Fourier symbol of an infinitesimal spatial Diff, with irrelevant factors of `i` suppressed.

A linear connection is a map

\[
\omega_k:\operatorname{Sym}^2\to\mathbb R^3
\]

satisfying the exact gauge right-inverse condition

\[
\boxed{\omega_kL_k=I.}
\]

Define

\[
P_G=L\omega,
\qquad
P_H=I-P_G,
\qquad
\Gamma=2P_G-I.
\]

Then automatically

\[
P_G^2=P_G,
\qquad
\Gamma^2=I,
\]

and

\[
\Gamma L_\xi\delta=+L_\xi\delta,
\qquad
\Gamma h_H=-h_H
\]

for `h_H in ker omega`.

**Status:** `PROVED_HERE` / prior `PROVED_HERE`.

The current Born-Janus sign lock requires the same background bulk lapse sign in both matter terms. An extra minus sign in the minus scalar generator would cancel the odd metric Jacobian and give a source sum instead of `T_+-T_-`.

**Status:** prior `PROVED_HERE`.

---

## 2. Classification of scale-free Euclidean-covariant linear connections

Assume `omega_k` is:

1. translation invariant;
2. parity-even rotation covariant;
3. linear in the metric perturbation;
4. homogeneous of Fourier order `-1` with no external length scale;
5. regular for `k != 0`;
6. a right inverse of `L_k` on all gauge directions.

The most general parity-even Euclidean symbol from one vector `k` and a symmetric tensor `h` is

\[
\omega_i
=A(k^2)k^jh_{ij}
+B(k^2)k_i h
+C(k^2)k_i k^jk^lh_{jl}.
\]

Scale covariance forces

\[
A=\frac a{k^2},
\qquad
B=\frac b{k^2},
\qquad
C=\frac c{k^4}
\]

with constants `a,b,c`.

For a pure gauge tensor

\[
h=L_k\xi,
\]

one has

\[
k^jh_{ij}=k^2\xi_i+k_i(k\cdot\xi),
\]

\[
h=2k\cdot\xi,
\]

\[
k^jk^lh_{jl}=2k^2(k\cdot\xi).
\]

Therefore

\[
\omega(L_k\xi)
=a\xi+
\bigl(a+2b+2c\bigr)\frac{k(k\cdot\xi)}{k^2}.
\]

The condition `omega L=I` gives

\[
\boxed{a=1,\qquad 1+2b+2c=0.}
\]

Write `t=c`. Then every connection in the stated class is

\[
\boxed{
\omega_i^{(t)}(h;k)
=
\frac{k^jh_{ij}-\frac12k_i h}{k^2}
+t\,\frac{k_i}{k^4}
\left(k^jk^lh_{jl}-k^2h\right).
}
\]

**Status:** `PROVED_HERE`.

The second term is the unique scale-free scalar-gradient deformation of the de Donder/York right inverse. It vanishes identically on pure gauge tensors, so it changes the horizontal complement without changing the gauge action.

**Status:** `PROVED_HERE`.

The de Donder/York point is

\[
\boxed{t=0.}
\]

---

## 3. Relation to ultralocal mechanical / DeWitt-type connections

Consider the ultralocal configuration-space bilinear form

\[
\langle h,k\rangle_\lambda
=\int
\left(h_{ij}k^{ij}-\lambda hk\right).
\]

Orthogonality to a gauge tangent gives the horizontal condition

\[
\partial^jh_{ij}-\lambda\partial_i h=0.
\]

Solving for the gauge vector that moves an arbitrary perturbation into this horizontal space yields a connection of the family above with

\[
\boxed{
t=\frac{2\lambda-1}{2(1-\lambda)}
}
\]

for `lambda != 1`.

**Status:** `PROVED_HERE` by direct Fourier inversion.

At `lambda=1` the longitudinal vertical operator is singular and does not define a regular mechanical connection on the tested flat Fourier block.

**Status:** `PROVED_HERE`.

Thus the theorem below automatically covers every regular scale-free ultralocal DeWitt-family mechanical connection, not merely de Donder gauge.

---

## 4. General quadratic normal-equivariance equation

Let the nonlinear configuration-only readout have expansion

\[
\boxed{
F(q_0+h)
=q_0+\Gamma_t h+\frac12B(h,h)+O(h^3).
}
\]

Assume spatial-Diff equivariance and involution.

For horizontal `h,k`, involution implies

\[
\boxed{B(h,k)\in\ker\omega_t.}
\]

**Status:** `PROVED_HERE`.

Differentiating Diff equivariance in one horizontal and one gauge direction gives

\[
\boxed{
B(h,L_\xi q_0)
=-L_\xi h-\Gamma_t(L_\xi h)
=-2P_G^{(t)}(L_\xi h).
}
\]

Hence the mixed horizontal/gauge Hessian is fixed and purely gauge. The only free nonlinear metric datum is the horizontal-horizontal Hessian `B_HH`.

**Status:** `PROVED_HERE`.

For horizontal extrinsic curvature `K` and lapse `N`, define

\[
\boxed{
\xi_N=\omega_t(NK),
\qquad
w_N=P_H^{(t)}(NK).
}
\]

Allow an arbitrary regular first-order scalar lapse reaction `nu_N[h]` and an arbitrary second-order shift. After the linear shift has been used, the horizontal quadratic normal-equivariance condition is

\[
\boxed{
P_H^{(t)}\left[
B(h,w_N)
-NB(h,K)
+2L_{\xi_N}h
+\nu_N[h]K
\right]=0.
}
\]

**Status:** `PROVED_HERE`.

This is the homological equation to be solved. The previous de Donder/York no-go was the special case `t=0`.

---

## 5. Translation equivariance reduces the problem to exact finite Fourier algebra

No additional relational datum is allowed in the present theorem. Since `q0=delta` is translation invariant, Diff equivariance implies translation equivariance of the Hessian:

\[
\boxed{
B(h_a,K_b)
\text{ has momentum }a+b.
}
\]

**Status:** `PROVED_HERE` under the theorem assumptions.

Use the fixed TT seed

\[
a=b_0=(0,0,1),
\qquad
h_{xy}=h_{yx},
\]

and define

\[
b_x=(1,0,1),
\qquad
b_y=(0,1,1).
\]

Test the four lapse momenta

\[
\pm n_x=\pm(1,0,0),
\qquad
\pm n_y=\pm(0,1,0).
\]

For each nonzero momentum `k`, choose any regular basis of

\[
H_k^{(t)}:=\ker\omega_k^{(t)}.
\]

Write the three linear maps

\[
B_{b}:H_b^{(t)}\to H_{a+b}^{(t)}
\]

in those bases. The full homological system is linear in the matrix entries of `B_b` and in the four arbitrary lapse-reaction coefficients.

The contradiction can be isolated in two seven-equation subsystems containing no lapse-reaction coefficient at all.

**Status:** `PROVED_HERE` by exact substitution.

---

## 6. Exact certificate A

Use the six unknown Hessian entries

\[
x=B_{b_0,02},\quad
y=B_{b_0,12},\quad
u=B_{b_x,02},\quad v=B_{b_x,12},\quad
w=B_{b_y,01},\quad z=B_{b_y,21}.
\]

A seven-equation consequence of the four normal-equivariance tests is, after harmless row rescalings,

\[
\begin{aligned}
&16xt^2+48xt+20x+16yt^2+40yt+(50t+25)v-64t^2-32t=0,\\
&16xt-16yt-50y-25w+64t+40=0,\\
&(8t+20)x-(8t+20)y-25z+32t=0,\\
&(4t+2)x-4t\nu+(8t+5)v=0,\\
&y+\nu+(t+1)v=0,\\
&2x+2w-3z=0,\\
&y+w+(t+1)z=0.
\end{aligned}
\]

**Status:** `PROVED_HERE`.

For the normalized system used in the Fourier calculation, the determinant of the `7 x 7` augmented matrix is

\[
\boxed{
D_A(t)
=-\frac{(2t+5)(8t^2+40t+25)}{625}.
}
\]

Therefore consistency requires

\[
\boxed{(2t+5)(8t^2+40t+25)=0.}
\]

**Status:** `PROVED_HERE`.

---

## 7. Exact certificate B

A disjoint six-entry block

\[
x'=B_{b_0,20},\quad y'=B_{b_0,21},\quad
u'=B_{b_x,20},\quad v'=B_{b_x,21},\quad
w'=B_{b_y,10},\quad z'=B_{b_y,12}
\]

provides a second seven-equation subsystem. Its normalized augmented determinant is

\[
\boxed{
D_B(t)
=
\frac{2(5t^2+10t+1)(5t^2+13t+7)}{125(2t+1)}.
}
\]

For `t != -1/2`, consistency therefore requires

\[
\boxed{
(5t^2+10t+1)(5t^2+13t+7)=0.
}
\]

**Status:** `PROVED_HERE`.

But

\[
\gcd\left(
(2t+5)(8t^2+40t+25),
(5t^2+10t+1)(5t^2+13t+7)
\right)=1.
\]

Hence no complex, and therefore no real, `t != -1/2` can satisfy both necessary conditions.

**Status:** `PROVED_HERE`.

---

## 8. Exceptional basis point `t=-1/2`

The basis used in certificate B is singular at `t=-1/2`, but the connection `omega^(-1/2)` itself is regular.

Using a basis computed directly at this value, four equations involving only

\[
x=B_{b_0,02},
\qquad
v=B_{b_x,12},
\qquad
w=B_{b_y,01}
\]

are

\[
\frac{16x-25v-16}{50}=0,
\]

\[
-\frac{2x+w}{2}=0,
\]

\[
-x+2v=0,
\]

\[
-x-w=0.
\]

The corresponding `4 x 4` augmented determinant is

\[
\boxed{-\frac8{25}\neq0.}
\]

Therefore `t=-1/2` is inconsistent as well.

**Status:** `PROVED_HERE`.

---

## 9. Main theorem

### Theorem — scale-free Euclidean connection no-go

Assume:

1. one flat common spatial background `q0=delta`;
2. one parent Diff and the same-sign bulk lapse convention fixed by the Janus source chain rule;
3. a `C^2`, configuration-only minus metric readout;
4. involution and spatial-Diff equivariance;
5. a regular linear horizontal connection depending only on the metric perturbation;
6. translation invariance, rotation covariance and scale covariance with no extra length/relational datum;
7. arbitrary regular gravity/embedding-only lapse reaction and arbitrary shift reaction;
8. normal-equivariance for arbitrary horizontal data and lapse modes.

Then the linear connection is necessarily `omega^(t)` of Section 2, and the quadratic normal-equivariance equation has no solution for any `t`.

Therefore

\[
\boxed{
\text{scale-free Euclidean-covariant pure-metric connection readout}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

at quadratic normal order.

**Status:** `PROVED_HERE` under assumptions 1--8.

---

## 10. Consequence for mechanical / DeWitt families

Since every regular ultralocal mechanical connection generated by

\[
\langle h,k\rangle_\lambda
=\int(h:k-\lambda hk)
\]

maps to a constant `t`, the entire regular family is covered by the theorem.

Thus changing the DeWitt/York gauge parameter does not rescue the candidate.

**Status:** `REFUTED` for this family.

This is important methodologically: the failure is not a bad gauge coefficient. The pure-metric connection itself lacks enough relational structure.

---

## 11. What survives

The theorem does not cover a connection

\[
\boxed{\omega_X[q]}
\]

that uses an independent but nonpropagating relational datum `X`.

A survivor must violate at least one of the pure-metric theorem assumptions. Natural possibilities are:

- embedding/Stueckelberg reference data carrying no physical DOF;
- asymptotic/boundary charge data;
- a Born/deck bundle structure with an additional fiber pairing;
- a spectral/nonlocal scale selected by relational data rather than inserted arbitrarily.

**Status:** `CONJECTURE` as escape classes.

A mere arbitrary dynamic soldering is not enough: it was already shown to be a tautological parameterization.

**Status:** prior `PROVED_HERE`.

---

## 12. New frontier

The project can now separate two questions sharply.

### Pure-metric connection

Closed under the scale-free Euclidean hypotheses above.

### Genuine relational connection

Open:

\[
\boxed{
\omega_X:T\mathrm{Met}(\Sigma)\to\mathrm{Vect}(\Sigma),
}
\]

with `X` an embedding/boundary/Born variable that adds no propagating graviton.

The next falsification target should be the smallest nontrivial relational construction, not another gauge-parameter deformation:

\[
\boxed{
\text{parametrized embedding reference }X^A
\;\Longrightarrow\;
\omega_X
\;\Longrightarrow\;
P_{phys}\mathfrak E^{(2)}_{N}=0\ ?
}
\]

If the embedding datum only changes coordinates, the no-go is expected to reappear in gauge-invariant form. If it changes the horizontal connection genuinely while remaining pure gauge, that mechanism must be exhibited explicitly and then tested by the same finite Fourier strategy.
