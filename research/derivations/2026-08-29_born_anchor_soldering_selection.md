# Born anchor theorem, inverse-soldering selection, and the Lorentzian complex no-go

**Date:** 2026-08-29

This pass asks whether Born/para-Hermitian geometry actually removes the remaining arbitrariness in the midpoint sheet map. It produces a useful answer:

- a block Born/generalized metric really does encode two inverse metric blocks from one metric;
- however, converting the dual block into a second ordinary spacetime metric requires an anchor/soldering;
- the canonical generalized-metric exchange gives back an isometric metric, not a Janus-conjugate one;
- a fixed soldering fails the 2PM vacuum scalar benchmark;
- a **dynamic symmetric midpoint soldering** exactly absorbs the required York common term without adding a new Cauchy pair;
- an antisymmetric/symplectic soldering cannot have a real Lorentzian common fixed point.

This strongly favors the dynamic midpoint/Born-soldering branch and demotes the real spacetime-complex/symplectic branch.

---

## 1. Block Born theorem

Let

\[
E=L\oplus \widetilde L
\]

with a neutral pairing which, in a dual frame, has matrix

\[
\eta=
\begin{pmatrix}
0&I\\
I&0
\end{pmatrix}.
\]

Take a block-diagonal generalized metric

\[
\mathcal H=
\begin{pmatrix}
g&0\\
0&h
\end{pmatrix}.
\]

The Born/generalized-metric compatibility condition

\[
\boxed{\mathcal H\eta^{-1}\mathcal H=\eta}
\]

gives

\[
gh=I,
\qquad
hg=I.
\]

Hence

\[
\boxed{h=g^{-1}.}
\]

**Status:** `PROVED_HERE`.

Thus, in the block-diagonal sector, one metric determines both blocks. There is no second spin-2 degree of freedom at this kinematic level.

The variation is

\[
\boxed{\delta h=-g^{-1}(\delta g)g^{-1}.}
\]

**Status:** `PROVED_HERE`.

This is the clean Born origin of the opposite linear Jacobian, but note carefully that `h` is a bilinear form on the **dual block** `L~`, not yet a second covariant metric on another ordinary tangent bundle.

---

## 2. The anchor/soldering is exactly the missing map

To interpret the dual block as an ordinary physical metric on a second spacetime tangent bundle `TM_-`, one needs an invertible anchor

\[
\rho:\widetilde L\longrightarrow TM_-.
\]

Equivalently, its inverse

\[
s:=\rho^{-1}:TM_-\longrightarrow \widetilde L\simeq L^*
\]

is a soldering map.

The physical minus metric is the pushforward of `h=g^{-1}`:

\[
\boxed{
g_-=s^Tg_+^{-1}s.}
\]

**Status:** `PROVED_HERE`.

Therefore the previously derived inverse-soldering formula is not an extra accident: it is precisely what is required to turn the Born dual metric into a metric on a second ordinary tangent space.

### Consequence

Pure Born block compatibility determines the inverse metric on the dual bundle, but it does **not** by itself determine the physical second-spacetime anchor.

So the selection problem for the sheet map becomes the selection problem for `s`.

**Status:** `PROVED_HERE`.

---

## 3. The canonical generalized-metric exchange is physically trivial

The canonical generalized-metric endomorphism is

\[
\mathcal J:=\eta^{-1}\mathcal H
=
\begin{pmatrix}
0&g^{-1}\\
g&0
\end{pmatrix},
\qquad
\mathcal J^2=I.
\]

Its restriction from `L` to `L~` is just the musical map

\[
\mathcal J|_L=g^\flat.
\]

If one uses this canonical exchange itself as the anchor/soldering, then pulling the dual metric back gives

\[
(g^\flat)^*g^{-1}=g.
\]

Therefore

\[
\boxed{
\text{canonical Born exchange}\quad\Rightarrow\quad g_-=g_+
}
\]

as ordinary physical metrics after identification.

**Status:** `PROVED_HERE`.

So the generalized metric alone cannot produce a nontrivial Janus conjugation on two ordinary spacetime tangent bundles. A distinct soldering/anchor is required.

This is the Born analogue of the earlier `pure deck = isometry` no-go.

---

## 4. Fixed inverse soldering is an exact involution

For a fixed invertible soldering `s`, define

\[
\boxed{F_s(g)=s^Tg^{-1}s.}
\]

If

\[
s^T=\varepsilon s,
\qquad
\varepsilon=\pm1,
\]

then

\[
\boxed{F_s^2=I.}
\]

**Status:** `PROVED_HERE`.

At a fixed point `g=F_s(g)`, let

\[
A=g^{-1}s.
\]

Then

\[
I=g^{-1}s^Tg^{-1}s=\varepsilon A^2,
\]

so

\[
\boxed{A^2=\varepsilon I.}
\]

**Status:** `PROVED_HERE`.

Thus:

- symmetric soldering (`epsilon=+1`) gives a product/involution structure;
- antisymmetric soldering (`epsilon=-1`) gives an almost-complex structure.

This unifies the symmetric/para and complex/symplectic candidates in one algebraic formula.

---

## 5. Lorentzian no-go for antisymmetric/symplectic soldering at the common fixed point

Take `s` antisymmetric. At a fixed point,

\[
J:=g^{-1}s,
\qquad
J^2=-I.
\]

Because `s` is antisymmetric,

\[
g(JX,Y)=-g(X,JY).
\]

Using `J^2=-I`,

\[
g(JX,JY)=g(X,Y).
\]

So `J` is a `g`-orthogonal complex structure.

A real pseudo-Riemannian metric admitting such a complex structure has positive and negative indices occurring in pairs: every nondegenerate `J`-invariant real 2-plane contributes either `(2,0)`, `(0,2)` or a paired neutral block after suitable decomposition. In particular the metric index is even.

A real Lorentzian four-metric has index `1` (or `3`), which is odd.

Therefore

\[
\boxed{
\text{no real Lorentzian common fixed point exists for a nondegenerate antisymmetric soldering.}
}
\]

**Status:** `PROVED_HERE`.

### Interpretation

A complex/symplectic soldering may still exist after complexification or in split signature, but it cannot directly be the real Lorentzian common midpoint structure of the desired Janus completion.

So the real-Lorentzian minimal branch is pushed toward **symmetric dynamic soldering**, not a spacetime symplectic form.

---

## 6. Fixed symmetric soldering fails the explicit 2PM vacuum benchmark

Take the spatial benchmark with background `I` and fixed symmetric soldering

\[
s=I,
\qquad
q_-=q_+^{-1}.
\]

Write

\[
q_+=I+\epsilon h+\epsilon^2 c+O(\epsilon^3).
\]

Then

\[
q_-=I-\epsilon h+\epsilon^2(h^2-c)+O(\epsilon^3).
\]

For the TT benchmark

\[
h_{xx}=H(z),
\qquad
h_{yy}=-H(z),
\qquad
p=0,
\]

the previous explicit curvature calculation gives

\[
R^{(2)}[h,h]
=2HH''+\frac32(H')^2,
\]

\[
R^{(1)}[h^2]
=-4\left[(H')^2+HH''\right].
\]

If both `q_+` and `q_-` are to satisfy the vacuum scalar constraint, elimination of `R^(1)[c]` requires

\[
R^{(1)}[h^2]+2R^{(2)}[h,h]=0.
\]

But

\[
\boxed{
R^{(1)}[h^2]+2R^{(2)}[h,h]
=-(H')^2\neq0
}
\]

generically.

Therefore

\[
\boxed{
\text{fixed }s=I\text{ inverse-soldering}
+\text{two vacuum Einstein scalar constraints}
}
\]

is `REFUTED` already at 2PM on this TT benchmark.

**Status:** `REFUTED` for the stated class.

This is distinct from the earlier no-go for exact Janus-2015 inverse-metric bivariation; both fixed nonlinear relations fail, with different forced common terms.

---

## 7. Dynamic soldering exactly restores an arbitrary allowed common 2PM

Now let the soldering itself have an even, reconstructed correction:

\[
\boxed{s=I+\epsilon^2\sigma+O(\epsilon^3).}
\]

Demand the corrected one-phase-space readouts

\[
q_+=I+\epsilon h+\epsilon^2c+O(\epsilon^3),
\]

\[
q_-=I-\epsilon h+\epsilon^2c+O(\epsilon^3).
\]

Using

\[
q_-=s^Tq_+^{-1}s
\]

with symmetric `s`, one obtains

\[
q_-
=I-\epsilon h
+\epsilon^2\left(h^2-c+2\sigma\right)
+O(\epsilon^3).
\]

Equality with the desired minus readout fixes

\[
\boxed{
\sigma=c-\frac12h^2.
}
\]

**Status:** `PROVED_HERE`.

Therefore the dynamic soldering is not an additional free field at this order. Once the common metric correction `c` is fixed by the York/constraint/invariant-graph reconstruction, `sigma` is algebraically fixed.

For the York common scalar,

\[
R^{(1)}[c]
=p_{TT}^2-R^{(2)}[h,h],
\]

so the soldering correction is completely slaved to the same parent Cauchy data.

**Status:** `PROVED_HERE`.

This is the explicit 2PM realization of the project slogan **dynamic soldering, not a second metric DOF**.

---

## 8. Unique positive spatial soldering once the two readouts are known

On a Cauchy slice, `q_+` and `q_-` are positive-definite spatial metrics. The equation

\[
q_-=s q_+^{-1}s
\]

has a unique positive-definite symmetric solution

\[
\boxed{
s
=q_+^{1/2}
\left(q_+^{-1/2}q_-q_+^{-1/2}\right)^{1/2}
q_+^{1/2}.
}
\]

This is the matrix/geometric mean

\[
\boxed{s=q_+\#q_-.}
\]

**Status:** `KNOWN_THEOREM` for positive-definite matrices; `PROVED_HERE` as the identification with the Born-Janus spatial soldering equation.

Thus no additional soldering ambiguity remains once both spatial readouts have been reconstructed.

The remaining issue is not `s` itself but the rule that reconstructs `q_-` from the single parent state.

---

## 9. Hard 2PM selection is already much less arbitrary than previously stated

For nonzero hard modes, the project has already fixed:

1. the odd linear physical tangent by the Janus/JSG grading;
2. scalar/longitudinal common 2PM by the ADM/York constraints;
3. common TT 2PM by the homological/invariant-graph equation, once independent homogeneous TT data are forbidden;
4. the time dependence by cross-time transport;
5. the dynamic soldering algebraically by `sigma=c-h^2/2`.

Therefore at hard 2PM there is **not** an arbitrary infinite-dimensional family of midpoint sheet maps once all current architectural conditions are imposed.

Modulo gauge and the excluded homogeneous solution, the hard 2PM map is fixed by the parent state and boundary prescription.

**Status:** `PROVED_HERE` as a synthesis of the previously proved blocks plus Section 7 above.

The genuine unresolved arbitrariness is concentrated in:

- zero modes / charges / memory / soft sector;
- global choice/existence of the CMC/York midpoint;
- boundary conditions selecting the homogeneous pieces.

---

## 10. Born geometry does not remove the boundary problem

If one stays on the abstract dual bundle `L~ ~= L*`, the inverse block is canonical. If one wants a second ordinary spacetime leaf, an anchor is needed. If one instead uses a genuinely doubled para-Hermitian manifold where both `L` and `L~` are integrable tangent distributions, the anchor can be geometrized by the doubled manifold itself.

However a one-section/one-phase-space restriction then faces a simple tension: if fields depend only on the `L` coordinates in a trivial split, the dual-leaf metric coefficients carry no independent variation along the dual coordinates; allowing generic dependence on both sets of coordinates would enlarge the local field content.

Therefore a genuinely doubled completion would still need a nontrivial section/flux/deck mechanism to give both sectors nontrivial geometry without doubling the gravitational Cauchy data.

**Status:** `PROVED_HERE` for the trivial split/section statement; a nontrivial para-Hermitian/doubled implementation remains `CONJECTURE`.

---

## 11. Revised minimal real-Lorentzian target

The most economical surviving structure is now

\[
\boxed{
\text{one GR phase space}
+\text{CMC/York midpoint}
+\text{symmetric dynamic soldering}
+\text{cross-time transported deck}
+\text{two matter sectors}
+\text{boundary/charge completion}.
}
\]

At 2PM,

\[
\boxed{
s=I+\epsilon^2\left(c-\frac12h^2\right)+\cdots}
\]

with `c` fixed by the ordinary GR constraint/reconstruction problem.

This is a concrete mathematical bridge between:

- inverse soldering;
- exponential midpoint language;
- York common backreaction;
- and the transported readout picture.

The next true frontier is therefore the **DC/soft/boundary block**, not another hard 2PM local correction.