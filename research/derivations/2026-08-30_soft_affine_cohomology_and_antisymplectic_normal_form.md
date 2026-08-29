# Soft affine cohomology correction and anti-symplectic midpoint normal form

**Date:** 2026-08-30

This pass red-teams the immediately preceding soft-affine note. The earlier algebra for

\[
R_b(C)=\mathcal A^*C+b
\]

was correct, but the interpretation was too strong: the allowed offsets `b` were counted before quotienting by changes of affine origin / supertranslation conjugacy.

Once that quotient is performed, the apparent infinite-dimensional modulus disappears. This materially improves the Born-Janus boundary picture.

The same cleanup has a hard-sector analogue: a smooth anti-symplectic involution has a standard local symplectic normal form near its fixed Lagrangian. Therefore much of the apparent nonlinear arbitrariness of the midpoint fold is coordinate/readout packaging rather than an invariant new structure.

All statuses use the canonical project vocabulary.

---

## 1. Soft Goldstone space as a torsor

Let `V` denote the real vector space of nontrivial supertranslation Goldstone directions, e.g. the scalar potential space modulo the ordinary translation kernel when desired.

Let

\[
A:=\mathcal A^*,\qquad A^2=I.
\]

The BMS vacuum sector is an affine space/torsor `T` modeled on `V`, not a canonically based vector space.

**Status:** `KNOWN_THEOREM` in the standard BMS spontaneous-vacuum-degeneracy interpretation.

Choosing a coordinate `C in V` on `T` already means choosing an affine origin.

---

## 2. Correct classification of affine PT/deck involutions

In a chosen affine coordinate, write

\[
\boxed{R_b(C)=AC+b.}
\]

The same algebra as in the preceding note gives

\[
R_b^2=I
\quad\Longleftrightarrow\quad
\boxed{(I+A)b=0.}
\]

Thus

\[
b\in V_-:=\ker(I+A),
\]

the `A=-1` eigenspace.

**Status:** `PROVED_HERE`.

Now change affine origin by the translation

\[
S_c(C)=C+c.
\]

Conjugating the involution gives

\[
S_cR_bS_c^{-1}(C)
=AC+b+(I-A)c.
\]

Hence

\[
\boxed{b\mapsto b'=b+(I-A)c.}
\]

**Status:** `PROVED_HERE`.

For `b in V_-`, choose

\[
\boxed{c=-\frac12 b.}
\]

Since `Ac=-c`,

\[
(I-A)c=2c=-b,
\]

and therefore

\[
\boxed{b'=0.}
\]

Thus **every affine involution with linear part `A` is translation-conjugate to the representative**

\[
\boxed{R_0(C)=AC.}
\]

**Status:** `PROVED_HERE`.

---

## 3. Group-cohomology statement

For the `Z2` module `(V,A)`, affine lifts are classified by the first cohomology group

\[
H^1(\mathbb Z_2,V_A).
\]

Here

\[
Z^1=\ker(I+A)=V_-,
\]

while

\[
B^1=\operatorname{im}(I-A)=V_-
\]

because multiplication by `2` is invertible over the reals.

Therefore

\[
\boxed{H^1(\mathbb Z_2,V_A)=0.}
\]

**Status:** `PROVED_HERE` by the explicit calculation above; equivalently a standard finite-group cohomology fact over characteristic zero.

This is the precise correction to the previous interpretation.

---

## 4. What the previous note got wrong

The preceding note correctly found infinitely many coordinate expressions

\[
b_{\ell m},\qquad \ell=3,5,7,\ldots
\]

satisfying the involution equation.

However those `b` all lie in the `A=-1` eigenspace, and therefore all are removed by the affine-origin shift `c=-b/2`.

Consequently the statement

> “the odd-ell offsets define an infinite-dimensional family of inequivalent PT/BMS sheet laws”

is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `REFUTED`.

What survives is only the weaker statement that **BMS symmetry does not itself choose an absolute origin on the Goldstone torsor**.

That is true but it is not the same as a function-valued modulus in the theory.

---

## 5. No canonical BMS-invariant vacuum point — the true soft no-go

Let the supertranslation group act freely on the vacuum torsor `T`.

Suppose a construction using only BMS-invariant data selected a distinguished point

\[
C_*\in T.
\]

BMS naturality would require

\[
C_*=C_*+v
\]

for every supertranslation displacement `v` in the modeled orbit, impossible for nonzero `v` because the torsor action is free.

Hence

\[
\boxed{
\text{there is no BMS-invariant distinguished Goldstone origin on a nontrivial soft torsor.}
}
\]

**Status:** `PROVED_HERE`.

This is the correct no-go.

It only says that an **absolute preferred vacuum** would require BMS-breaking/reference data. It does **not** imply that a Janus sheet map requires an extra function-valued coupling.

---

## 6. Fixed points of the deck are not unique, but that is not an obstruction

For

\[
R_b(C)=AC+b,
\]

a fixed point satisfies

\[
(I-A)C=b.
\]

Decompose

\[
V=V_+\oplus V_-,
\qquad
A|_{V_+}=+I,
\qquad
A|_{V_-}=-I.
\]

Then

\[
\boxed{C_-=\frac12b,}
\]

while `C_+` is arbitrary.

Therefore the fixed set is the affine space

\[
\boxed{\operatorname{Fix}R_b=\frac12b+V_+.}
\]

**Status:** `PROVED_HERE`.

For antipodal `A`, `V_+` contains the even spherical harmonics.

So the deck alone does not choose one preferred soft vacuum. But a theory with spontaneously degenerate BMS vacua does not need to choose one: the soft state can remain part of the ordinary parent gravitational boundary data.

**Status:** `PROVED_HERE` for the mathematical distinction; the physical Born-Janus interpretation is `CONJECTURE`.

---

## 7. Revised soft conclusion: one affine deck class, not an extra soft field

The correct minimal soft architecture is therefore:

\[
\boxed{
\text{one parent BMS soft torsor}
+\text{one PT/deck affine }\mathbb Z_2\text{ lift}
}
\]

with linear action `A=A^*` on the Goldstone coordinate.

Because

\[
H^1(\mathbb Z_2,V_A)=0,
\]

there is no affine-cohomology obstruction and no invariant offset modulus.

**Status:** `PROVED_HERE`.

One may choose the convenient representative

\[
\boxed{R(C)=A C}
\]

in a chosen soft frame, provided one remembers that `C=0` is a frame choice rather than a BMS-invariant physical vacuum.

This is fully compatible with the earlier hard/soft Poisson-sign result because the physical sheet readout is not required to be a canonical automorphism of the full minimal BMS phase space.

---

## 8. Local hard analogue: anti-symplectic involutions have a standard normal form

A classical theorem due to Meyer, closely related to the Weinstein Lagrangian neighborhood theorem, states that if

\[
R^*\Omega=-\Omega,
\qquad
R^2=I,
\]

and the fixed locus `L=Fix R` is nonempty, then `L` is Lagrangian and a neighborhood of `L` is equivariantly symplectomorphic to a neighborhood of the zero section of `T^*L`, with `R` represented as fiber reversal

\[
\boxed{(q,p)\mapsto(q,-p).}
\]

**Status:** `KNOWN_THEOREM` (Meyer, *Hamiltonian systems with a discrete symmetry*, J. Differential Equations 41 (1981) 228--238; equivariant Weinstein normal form).

The Born-Janus hard tangent is written instead as

\[
\boxed{(Q,P)\mapsto(-Q,+P).}
\]

These are canonically equivalent by exchanging configuration and momentum roles locally, e.g. a linear canonical rotation/swap.

**Status:** `PROVED_HERE`.

Therefore an anti-symplectic midpoint fold with the required tangent carries no local invariant nonlinear modulus merely because one coordinate expression contains nonlinear terms.

---

## 9. Readout reparameterization theorem

Let `S` be a local symplectomorphism of the reduced gravitational phase space and suppose

\[
R'=SRS^{-1}.
\]

Transform the reconstruction map simultaneously as

\[
\boxed{E'=E\circ S^{-1}.}
\]

Then for the reparameterized state `z'=Sz`,

\[
E'[z']=E[z],
\]

and

\[
E'[R'z']
=E[S^{-1}SRS^{-1}Sz]
=E[Rz].
\]

Thus the physical pair of metric readouts is unchanged.

\[
\boxed{
(E,R)\sim(E\circ S^{-1},SRS^{-1})
}
\]

is a pure reduced-phase-space reparameterization.

**Status:** `PROVED_HERE`.

### Consequence

The earlier “connection choice in the reduced geodesic reflection” is not by itself a physical ambiguity. Only the **composite geometric readout pair modulo canonical reparameterization** can carry invariant content.

The blanket statement

> “different reduced-space connections automatically give inequivalent Born-Janus theories”

is therefore

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `REFUTED`.

A difference becomes physical only if the metric reconstruction is held fixed while the involution is changed, or if the choices are not related by an allowed canonical reparameterization respecting the boundary/charge structure.

---

## 10. What still has to be selected physically

The normal-form theorem does **not** make the whole problem disappear.

The invariant data include:

1. which Lagrangian/midpoint submanifold is the fixed locus of the cross-time fold;
2. how the reduced parent state is reconstructed into the actual physical metric/coframe;
3. how the hard reconstruction is glued to the soft/charge boundary data;
4. whether the construction exists globally beyond one regular reduced chart.

These cannot be removed by saying “Darboux coordinates.”

**Status:** `PROVED_HERE` as a scope distinction.

In the current architecture, CMC/York midpoint data and the boundary/deck orientation are the leading candidates to specify the physical fixed locus.

**Status:** `CONJECTURE`.

---

## 11. Revised selection problem

The previous question

\[
\text{“can Born/deck select }b=0\text{?”}
\]

was not invariantly posed.

The correct questions are now:

### Soft

\[
\boxed{
\text{Does the global deck define an affine }Z_2\text{ lift between the two BMS soft torsors?}
}
\]

There is no local algebraic/cohomological obstruction; different affine offsets are conjugate.

**Status:** `PROVED_HERE` locally/algebraically; global geometric realization is `CONJECTURE`.

### Hard

\[
\boxed{
\text{Can CMC/York + Born/soldering identify the physical midpoint Lagrangian and reconstruction }E?
}
\]

The local form of the anti-symplectic involution is standard; the physical content is in the reconstruction and global gluing.

**Status:** `CONJECTURE` as the remaining construction problem.

---

## 12. Strategic consequence

This pass removes two pieces of artificial arbitrariness:

1. the apparent soft offset `b` is not an invariant modulus;
2. the local nonlinear coordinate form of an anti-symplectic midpoint involution is not an invariant modulus either.

The program should therefore **not add a boundary field merely to choose `b`**, and should **not spend time choosing arbitrary field-space connections for `R_0` in isolation**.

The next high-value calculation should operate on invariant composite data:

\[
\boxed{
\text{CMC/York midpoint fixed locus}
+\text{ordinary GR reconstruction }E
+\text{cross-time transport}
+\text{dynamic soldering}
+\text{affine BMS deck lift}.
}
\]

The decisive remaining classical question is whether this composite object can be lifted to one globally consistent Diff/Lorentz parent scalar generator, or whether its hard/soft gluing leaves a compact-support/refoliation obstruction.