# One-pair inverse-frame reconstruction through 2PM and exact Cayley/exponential bridge

**Date:** 2026-09-09

## Executive result

The previous pass isolated the inverse-coframe variables

\[
\mathfrak m=\frac12(e_+^{-1}+e_-^{-1}),
\qquad
\mathcal K=e_+^{-1}-e_-^{-1},
\]

with `mathfrak m` sheet-even and `mathcal K` sheet-odd.  The next falsifier was whether these objects can actually be reconstructed from **one** Cartan/Holst phase space without introducing a new canonical pair, while simultaneously carrying the Janus odd first tangent and an arbitrary forced common 2PM correction.

This note answers that kinematic/reconstruction question positively through 2PM on every regular reduced Darboux/reference-leaf patch where the forced common coefficient is already fixed as a functional of the one parent state.

The result is exact at the level of local readout geometry and deliberately does **not** prove the unique parent scalar/HDA.

The key facts are:

1. Given one reduced parent state `z=(Q,P)` and one local anti-symplectic deck
   \[
   j(Q,P)=(-Q,+P),
   \]
   any single coframe embedding `e(z)` defines
   \[
   e_+(z)=e(z),\qquad e_-(z)=e(jz).
   \]
   Then `mathfrak m[z]` and `mathcal K[z]` are automatically functionals of the same parent state, with no extra data.

2. They obey the exact parities
   \[
   \boxed{\mathfrak m\circ j=\mathfrak m,\qquad \mathcal K\circ j=-\mathcal K.}
   \]

3. If
   \[
   e_\pm=e_0\pm\varepsilon h+\varepsilon^2 c+O(\varepsilon^3),
   \]
   then with `u=e_0^{-1}` one has
   \[
   \boxed{\mathcal K=-2\varepsilon uhu+O(\varepsilon^3),}
   \]
   and
   \[
   \boxed{\mathfrak m=u+\varepsilon^2\left(uhuhu-ucu\right)+O(\varepsilon^4).}
   \]
   Therefore **any** preselected forced common coframe coefficient `c[z]` is encoded uniquely in the even inverse-midpoint coefficient
   \[
   \boxed{\mathfrak m_2=u(hu h-c)u.}
   \]

4. Consequently, if the 2PM common piece `c[z]` is fixed by the already-established elliptic/pseudodifferential constraint solve plus boundary/zero-mode prescription, then `mathfrak m_2[z]` carries no independent homogeneous datum.  It is a composite of the same `(Q,P)`.

5. The map from the one parent phase space into `(mathfrak m,mathcal K)` has rank at most the parent rank.  The readout pair cannot create an additional canonical pair by itself.  On the physical odd tangent, `D mathfrak m=0` at the common point while `D mathcal K` carries exactly the original physical tangent.

6. The inverse-frame variables have an exact **Cayley** relation to the relative frame.  Define
   \[
   \boxed{A:=\frac12\mathfrak m^{-1}\mathcal K.}
   \]
   Then
   \[
   e_\pm^{-1}=\mathfrak m(I\pm A),
   \]
   and the relative frame endomorphism is
   \[
   \boxed{\Lambda:=e_-e_+^{-1}=(I-A)^{-1}(I+A).}
   \]
   Hence
   \[
   \boxed{A=(\Lambda-I)(\Lambda+I)^{-1}.}
   \]

7. On the positive polar branch, if
   \[
   \Lambda=e^X,
   \]
   then exactly
   \[
   \boxed{A=\tanh(X/2),\qquad X=2\operatorname{artanh}A.}
   \]
   Thus the earlier exponential language and the new projective/inverse-soldering language are the same local nonlinear geometry written in logarithmic versus Cayley coordinates.

This gives a concrete PASS for the **one-pair reconstruction test through 2PM**:

\[
\boxed{\texttt{PROVED_HERE: no second Cartan/Holst pair is required to encode the odd relative first jet and an arbitrary forced common second jet.}}
\]

The remaining obstruction is dynamical: construct the unique base scalar constraint whose solution/readout jets are these functionals and prove full 3+1 HDA closure.

---

## 1. Reduced one-parent patch

Work on a regular reduced gravitational Darboux patch with one physical phase space

\[
\boxed{z=(Q^A,P_A)}
\]

and symplectic form

\[
\boxed{\Omega_{red}=dP_A\wedge dQ^A.}
\]

Status: local `KNOWN_THEOREM` / Darboux theorem.

Use the local anti-symplectic deck already established in the project,

\[
\boxed{j(Q,P)=(-Q,+P).}
\]

Then

\[
\boxed{j^*\Omega_{red}=-\Omega_{red}.}
\]

Status: prior `PROVED_HERE`.

No claim is made that `j` is a stationary symmetry of the full nonlinear GR Hamiltonian; the project has already refuted that stronger statement on the hard five-graviton sector.  Here `j` is only the local reduced **sheet readout involution**.

Status: scope statement.

---

## 2. One embedding gives two sheet readouts

Let

\[
\boxed{e:\mathcal P_{red}\to\mathrm{Coframe}}
\]

be one regular coframe embedding on the selected physical slice.

Status: candidate reduced readout.

Define

\[
\boxed{e_+(z):=e(z),\qquad e_-(z):=e(jz).}
\]

Status: definition.

Both are functionals of the same state `z`.

Therefore the pair `(e_+,e_-)` adds no new Cauchy datum by definition.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is not yet a dynamics theorem: the admissible embedding `e(z)` must still be selected by the parent constraint/readout problem.

---

## 3. Exact inverse-midpoint and inverse-relative variables

Define

\[
\boxed{
\mathfrak m(z):=\frac12\left(e(z)^{-1}+e(jz)^{-1}\right),
}
\]

\[
\boxed{
\mathcal K(z):=e(z)^{-1}-e(jz)^{-1}.
}
\]

Status: definitions.

Then

\[
\boxed{
e_\pm^{-1}=\mathfrak m\pm\frac12\mathcal K.}
\]

Status: algebraic `PROVED_HERE`.

Consequently

\[
\boxed{
e_\pm=(\mathfrak m\pm\mathcal K/2)^{-1}.}
\]

Status: `PROVED_HERE` on the regular invertible patch.

---

## 4. Exact deck parity

Using `j^2=I`,

\[
\begin{aligned}
\mathfrak m(jz)
&=\frac12\left(e(jz)^{-1}+e(z)^{-1}\right)
=\mathfrak m(z),\\
\mathcal K(jz)
&=e(jz)^{-1}-e(z)^{-1}
=-\mathcal K(z).
\end{aligned}
\]

Therefore

\[
\boxed{\mathfrak m\circ j=\mathfrak m,}
\]

\[
\boxed{\mathcal K\circ j=-\mathcal K.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The exact sheet exchange is therefore automatic:

\[
\boxed{e_+(jz)=e_-(z),\qquad e_-(jz)=e_+(z).}
\]

Status: `PROVED_HERE`.

---

## 5. Common-point first jet

Let `z_0` be a fixed point of the reduced deck,

\[
jz_0=z_0,
\]

and denote

\[
e_0:=e(z_0),\qquad u:=e_0^{-1}.
\]

Status: definitions.

For a physical odd tangent `h_z` satisfying

\[
Dj[h_z]=-h_z
\]

in the `Q` directions, let

\[
\boxed{h:=De[h_z].}
\]

Status: definition.

Then

\[
De_-[h_z]
=De[Dj(h_z)]
=-h
\]

provided the first embedding jet is odd on that physical block.

Status: `PROVED_HERE` under the declared reduced embedding grading.

Using

\[
D(e^{-1})[h]=-e^{-1}he^{-1},
\]

one obtains

\[
\boxed{D\mathfrak m[h_z]=0,}
\]

and

\[
\boxed{D\mathcal K[h_z]=-2uhu.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This reproduces the first-jet condition derived independently in the previous inverse-soldering pass.

---

## 6. Gauge-even lift

The construction above lives on the reduced physical slice.  Restore the one parent Lorentz/Diff gauge action with the fixed reference-leaf extension already established in the project:

\[
\boxed{
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
}
\]

Status: prior `PROVED_HERE`.

Apply this equivariant lift to `e_\pm`, or equivalently to `(mathfrak m,mathcal K)` with the appropriate right internal action on inverse coframes.

Then a pure parent gauge tangent is transported identically on the two sheet coframes, while the reduced physical odd tangent remains encoded by `D mathcal K`.

Status: `PROVED_HERE` locally from exact equivariance plus Section 5.

Thus there is no conflict between

\[
\boxed{\text{gauge even}}
\]

and

\[
\boxed{\text{physical odd}.}
\]

Status: `PROVED_HERE` on the regular reference patch.

---

## 7. Explicit 2PM coframe expansion

Take a perturbative physical pair

\[
\boxed{
e_+=e_0+\varepsilon h+\varepsilon^2c+O(\varepsilon^3),}
\]

\[
\boxed{
e_-=e_0-\varepsilon h+\varepsilon^2c+O(\varepsilon^3).}
\]

Status: generic common/relative 2PM form in a chosen coframe gauge.

Use the inverse expansion

\[
(e_0+\delta e)^{-1}
=u-u\delta e\,u+u\delta e\,u\delta e\,u+O(\delta e^3).
\]

Status: `KNOWN_THEOREM` / Neumann expansion.

Therefore

\[
\begin{aligned}
e_+^{-1}
={}&u-\varepsilon uhu
+\varepsilon^2(uhuhu-ucu)
+O(\varepsilon^3),\\
e_-^{-1}
={}&u+\varepsilon uhu
+\varepsilon^2(uhuhu-ucu)
+O(\varepsilon^3).
\end{aligned}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\mathcal K
=-2\varepsilon uhu+O(\varepsilon^3),
}
\]

and

\[
\boxed{
\mathfrak m
=u+\varepsilon^2(uhuhu-ucu)+O(\varepsilon^4).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

The absence of an `epsilon^2` term in `mathcal K` and of an `epsilon` term in `mathfrak m` is the exact reduced deck parity.

---

## 8. Unique encoding of an arbitrary forced common 2PM coefficient

Write

\[
\mathfrak m=u+\varepsilon^2\mathfrak m_2+O(\varepsilon^4).
\]

Then Section 7 gives

\[
\boxed{
\mathfrak m_2
=u(hu h-c)u.
}
\]

Status: `PROVED_HERE`.

Conversely, for specified `h` and `mathfrak m_2`, the common coframe coefficient is

\[
\boxed{
c=hu h-e_0\mathfrak m_2e_0.}
\]

Status: `PROVED_HERE`.

Therefore there is a one-to-one algebraic relation between the even inverse-midpoint second jet and the common coframe second jet.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

No special form of `c` is required.

---

## 9. Forced pseudodifferential common sector

The project has already shown that the 2PM common geometry is generically forced and can contain TT/scalar pieces, with a spatially pseudodifferential solution after fixing the homogeneous/boundary prescription.

Status: prior `PROVED_HERE` in the declared nonzero-mode/benchmark classes.

Let

\[
\boxed{c=c_2[Q,P]}
\]

be that already-selected common coframe coefficient on such a patch.

Then

\[
\boxed{
\mathfrak m_2[Q,P]
=u\big(h[Q]u h[Q]-c_2[Q,P]\big)u.
}
\]

Status: `PROVED_HERE` by Section 8.

Thus the forced momentum-dependent/nonlocal common correction is stored in the **even reconstructed inverse-midpoint**, not in a second free frame.

Status: `PROVED_HERE` as a readout representation.

If the elliptic/pseudodifferential solve includes a fixed boundary/zero-mode prescription, `mathfrak m_2` has no independent homogeneous datum.

Status:

\[
\boxed{\texttt{PROVED_HERE conditionally on the fixed solver/boundary prescription}.}
\]

This does not prove that the full parent scalar generating that solve closes.

---

## 10. No-new-pair rank theorem

Define the composite readout map

\[
\boxed{
R:\mathcal P_{red}\to\mathcal Y,
\qquad
R(z)=(\mathfrak m[z],\mathcal K[z]).
}
\]

where `mathcal Y` is the product of the two inverse-frame readout spaces.

Since `R` is a map **from** the one parent phase space,

\[
\boxed{\operatorname{rank}DR\le \dim\mathcal P_{red}.}
\]

Status: `KNOWN_THEOREM` / rank theorem.

Hence the pair `(mathfrak m,mathcal K)` cannot carry more independent infinitesimal data than the original parent state.

Status: `PROVED_HERE`.

At the common point on the physical odd tangent,

\[
D\mathfrak m=0,
\qquad
D\mathcal K=-2u(De)u,
\]

so the relative variable carries the existing physical tangent and the midpoint adds no new first-order direction.

Status: `PROVED_HERE`.

At second order `mathfrak m_2` is a functional of the same state, so a nonzero common TT component does not constitute an independent TT canonical pair.

Status: `PROVED_HERE` conditional on functional reconstruction.

---

## 11. Distinction from the refuted auxiliary soldering pair

The earlier minimal Cartan/Holst auxiliary branch added an **independent** canonical pair `(s,pi_s)` and then tried to remove it with regular second-class constraints.

Status: prior tested class.

The present construction adds no canonical variables at all:

\[
\boxed{\mathfrak m=\mathfrak m[z],\qquad \mathcal K=\mathcal K[z].}
\]

Status: `PROVED_HERE` distinction.

Therefore the old theorem that one graph-type auxiliary pair cannot cancel the symmetric nonlocal mixed kernel does not algebraically refute this readout parameterization.

Status: `PROVED_HERE` scope statement.

The old mixed-source/HDA obstruction may still reappear when the **base scalar parent** is constructed; it is not claimed solved here.

Status: `OPEN`.

---

## 12. Exact Cayley coordinate

From

\[
e_\pm^{-1}=\mathfrak m\pm\frac12\mathcal K,
\]

factor `mathfrak m` on the left:

\[
\boxed{
e_\pm^{-1}=\mathfrak m(I\pm A),}
\]

where

\[
\boxed{A:=\frac12\mathfrak m^{-1}\mathcal K.}
\]

Status: definition.

Hence

\[
\boxed{
e_\pm=(I\pm A)^{-1}\mathfrak m^{-1}.}
\]

Status: `PROVED_HERE`.

The internal relative frame is

\[
\Lambda:=e_-e_+^{-1}.
\]

Therefore

\[
\begin{aligned}
\Lambda
&=(I-A)^{-1}\mathfrak m^{-1}\mathfrak m(I+A)\\
&=(I-A)^{-1}(I+A).
\end{aligned}
\]

Thus

\[
\boxed{
\Lambda=(I-A)^{-1}(I+A).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the matrix Cayley transform of `A`.

---

## 13. Exact inverse Cayley map

From

\[
\Lambda=(I-A)^{-1}(I+A),
\]

one has

\[
(I-A)\Lambda=I+A.
\]

Rearranging,

\[
\Lambda-I=A(\Lambda+I)
\]

in the right-oriented matrix convention inherited from the previous equation.

Hence, whenever `Lambda+I` is invertible,

\[
\boxed{
A=(\Lambda-I)(\Lambda+I)^{-1}.
}
\]

Status: `PROVED_HERE`.

Under sheet exchange `mathcal K -> -mathcal K`,

\[
A\to-A,
\]

and therefore

\[
\boxed{\Lambda\to\Lambda^{-1}.}
\]

Status: `PROVED_HERE`.

---

## 14. Bridge to the exponential dynamic-soldering language

On a regular positive polar branch, let the relative frame admit the real logarithm

\[
\boxed{\Lambda=e^X}
\]

with `X` self-adjoint in the chosen positive frame metric.

Status: `KNOWN_THEOREM` for positive-definite self-adjoint `Lambda`.

Because `A` is a rational function of `Lambda`, it commutes with `X`, and scalar functional calculus gives

\[
\boxed{
A
=(e^X-I)(e^X+I)^{-1}
=\tanh(X/2).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Conversely,

\[
\boxed{X=2\operatorname{artanh}A.}
\]

Status: `PROVED_HERE` on the spectral domain `||A||<1`.

Therefore the project's two successful nonlinear languages are equivalent locally:

\[
\boxed{
\text{exponential/log coordinate }X
\quad\longleftrightarrow\quad
\text{projective/Cayley coordinate }A.
}
\]

Status: `PROVED_HERE`.

This is a derived Born--Janus bridge, not a published Janus formula.

---

## 15. Positivity and bounded Cayley coordinate

If `Lambda` is positive self-adjoint with eigenvalues

\[
\lambda_i>0,
\]

then the eigenvalues of `A` are

\[
\boxed{a_i=\frac{\lambda_i-1}{\lambda_i+1}.}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{-1<a_i<1.}
\]

Status: `PROVED_HERE`.

Thus on the positive polar branch the Cayley coordinate is bounded and `I+Lambda` is automatically invertible.

Status: `PROVED_HERE`.

This gives a regular global coordinate on each connected positive relative-frame cone modulo the chosen polar/Lorentz gauge, although global field-space and topology issues remain.

Status: `CONJECTURE` for the full field-theory global chart; `PROVED_HERE` pointwise matrix statement.

---

## 16. Harmonic/inverse midpoint interpretation

The even variable

\[
\mathfrak m=\frac12(e_+^{-1}+e_-^{-1})
\]

is the arithmetic midpoint of the **inverse** coframes.

Its inverse

\[
\boxed{e_H:=\mathfrak m^{-1}}
\]

is therefore the matrix analogue of a harmonic-mean frame.

Status: `PROVED_HERE` terminology/identity.

In isotropic FLRW,

\[
\boxed{e_H=\frac{2ab}{a+b}.}
\]

Status: `PROVED_HERE`.

This midpoint is dynamic.  Freezing it would reintroduce the already-refuted fixed-midpoint/fixed-soldering restrictions.

Status: `PROVED_HERE` scope consequence.

---

## 17. Source chain rule through the one-pair reconstruction

Let the coframe matter covectors be `P_+` and `P_-`.  The inverse-frame variables have source covectors

\[
\boxed{
P_{\mathfrak m}
=-e_+^TP_+e_+^T-e_-^TP_-e_-^T,
}
\]

\[
\boxed{
P_{\mathcal K}
=-\frac12e_+^TP_+e_+^T
+\frac12e_-^TP_-e_-^T.
}
\]

Status: prior `PROVED_HERE`.

The actual parent source is

\[
\boxed{
J_z
=(D\mathfrak m)^\dagger P_{\mathfrak m}
+(D\mathcal K)^\dagger P_{\mathcal K}.
}
\]

Status: `PROVED_HERE` by the chain rule.

At the common point on physical odd tangents,

\[
D\mathfrak m=0,
\]

so the linear parent source is entirely carried by `D mathcal K` and therefore by the source difference.

Status: `PROVED_HERE`.

At second order, `D mathfrak m=O(epsilon)` and the sum source contributes the expected common/even reaction.

Status: `PROVED_HERE` order counting.

This is the inverse-frame form of the project's linear difference / nonlinear common-source pattern.

---

## 18. One-pair reconstruction verdict through 2PM

Assume:

1. one reduced gravitational parent state `(Q,P)`;
2. one local sheet deck `j(Q,P)=(-Q,P)`;
3. one regular physical coframe embedding `e(z)`;
4. an already-fixed 2PM forced common coframe coefficient `c_2[Q,P]` with no independent homogeneous datum;
5. reference-leaf equivariant extension for the gauge directions.

Then define

\[
e_+=e(z),\qquad e_-=e(jz),
\]

and the corresponding `(mathfrak m,mathcal K)`.

All first and second readout jets are functionals of the same parent state, the physical odd tangent is realized by `D mathcal K`, the forced common second jet is encoded in `mathfrak m_2`, and no additional canonical pair is introduced.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: the one-pair inverse-frame reconstruction test PASSES through 2PM on the declared regular reduced/reference patch.}
}
\]

This is a **kinematic/readout/DOF PASS only**.

It does not imply the existence of the full base first-class scalar parent.

---

## 19. What remains genuinely open

The current P0 remains dynamical:

1. Construct the base scalar constraint whose reduced solution/readout map is the selected `e(z)`.
2. Reconcile the momentum-dependent pseudodifferential common coefficient with the known mixed-source bracket constraints using the projective normal canonical transvection rather than a bare additive scalar.
3. Prove full 3+1 HDA closure, not merely reference-patch or canonical-image conditional closure.
4. Extend the inverse-frame/Cayley variables to the full spacetime coframe and Lorentz connection in a Cartan/Holst action or equivalent canonical principle.
5. Fix boundary/zero modes globally and prove that no hidden common homogeneous pair is introduced.
6. Then perform constraint-rank/DOF and Hamiltonian stability tests.

Status: `OPEN`.

A sharp next test is to write the most general **single-pair Cartan/Holst scalar deformation through second order in the Cayley variable `A`**, with `mathfrak m_2` fixed by the common constraint solve and the projective source transvection fixed by the matter stress, and ask whether the remaining `O_2` HDA residual vanishes or belongs to the allowed reference-leaf geometric coboundary class.

---

## Claim-status summary

- `PROVED_HERE`: one local reduced coframe embedding plus the deck `j` defines both sheet coframes from the same parent state.
- `PROVED_HERE`: `mathfrak m` is exactly deck-even and `mathcal K` exactly deck-odd.
- `PROVED_HERE`: the common-point physical tangent obeys `D mathfrak m=0`, `D mathcal K=-2e^-1 h e^-1`.
- `PROVED_HERE`: any common 2PM coframe coefficient `c` is represented uniquely by `mathfrak m_2=u(hu h-c)u`.
- `PROVED_HERE` conditional: a forced pseudodifferential `c_2[Q,P]` with fixed boundary prescription introduces no independent midpoint datum.
- `PROVED_HERE`: the composite `(mathfrak m,mathcal K)` readout cannot increase phase-space rank and introduces no new canonical pair by itself.
- `PROVED_HERE`: the inverse-frame relative coordinate is the Cayley transform `Lambda=(I-A)^-1(I+A)` with `A=(1/2)mathfrak m^-1 mathcal K`.
- `PROVED_HERE`: on the positive polar branch `A=tanh(X/2)` when `Lambda=e^X`.
- `PROVED_HERE`: the Cayley coordinate is spectrally bounded in `(-1,1)` for positive relative frames.
- `PROVED_HERE`: linear source difference is carried by the odd `mathcal K` channel while the common sum enters through the even midpoint at nonlinear order.
- `PROVED_HERE`: the one-pair inverse-frame reconstruction test passes through 2PM in the declared local class.
- `OPEN`: actual unique base scalar/HDA closure, full spacetime Cartan/Holst action, nonlocal boundary completion, global DOF and stability.
