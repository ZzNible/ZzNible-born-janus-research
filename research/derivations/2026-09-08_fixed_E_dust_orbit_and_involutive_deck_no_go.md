# Fixed-E dust orbit and involutive-deck no-go

**Date:** 2026-09-08

## Purpose

The previous homogeneous pass proved that a universal matter-independent configuration-only map `b=F(a)` cannot reproduce the full published Janus dust/radiation family for an open interval of the conserved global energy `E`.  It left open a narrower escape:

\[
F\longrightarrow F_E,
\]

with `E` treated as a conserved global/Casimir-like label rather than a new local field.

This note tests that escape against the **exact reduced anti-symplectic deck** of the current one-parent architecture.

The result is negative in the dust benchmark:

> even at one fixed `E<0`, the two published dust scale-factor vector fields cannot be exchanged on a positive scale-factor interval by a single real smooth involution `F_E` that is simultaneously an exact deck and a dynamical conjugacy.

Thus a global-charge label alone does not rescue the exact same-readout homogeneous deck.  The next minimal local escape is genuine homogeneous phase-space dependence `a,b=A(Q,P)` or a weakening of the exact same-readout involution.

This note also corrects a sign transcription in the immediately preceding universality note.  The universality no-go survives unchanged because it used only the opposite coefficients of `E`; the fixed-`E` analysis below uses the source signs reconstructed from the published acceleration equations, avoiding OCR ambiguity in the first-order square-root formulas.

---

## 1. Primary-source sign audit

The 2025 Janus continuation writes, for the matter-dominated regime and common chronological marker `x^0`, two FLRW metrics with scale factors `a` and `\bar a`, spatial curvatures `k=\bar k=-1`, generalized conserved energy

\[
\boxed{
E=\rho c^2a^3+\bar\rho\,\bar c^2\bar a^3=\mathrm{const},
}
\]

and opposite acceleration equations

\[
\boxed{
a^2\frac{d^2a}{d(x^0)^2}=-K_+E,}
\qquad
\boxed{\bar a^2\frac{d^2\bar a}{d(x^0)^2}=+K_-E,}
\]

with `K_+,K_->0` collecting the positive `4 pi G/c^2` factors used in that paper.

Status: `SOURCE_JANUS`.

The 2021 paper likewise gives a conserved dust energy and first-order Friedmann equations with **opposite `E` signs** in the two sectors, and states that the observationally relevant branch has global `E<0`.

Status: `SOURCE_JANUS`.

Set

\[
\boxed{E=-|E|.}
\]

Then the positive-sector scale factor accelerates and the negative-sector scale factor decelerates:

\[
\boxed{a''>0,\qquad b''<0.}
\]

Status: `SOURCE_JANUS` / direct consequence of the displayed source equations.

---

## 2. First integrals derived from the acceleration equations

To avoid relying on OCR-sensitive signs in the square-root equations, integrate the acceleration equations directly.

Write

\[
a''=\frac{\Gamma_+}{a^2},
\qquad
b''=-\frac{\Gamma_-}{b^2},
\qquad
\Gamma_\pm>0.
\]

Status: `PROVED_HERE` from the source equations with `E<0`.

Multiplying by the corresponding velocity and integrating gives

\[
\boxed{(a')^2=C_+^2\left(1-\frac{A}{a}\right),}
\]

\[
\boxed{(b')^2=C_-^2\left(1+\frac{B}{b}\right),}
\]

where `C_+,C_->0` are the positive curvature/time-normalization constants and

\[
\boxed{A>0,\qquad B>0.}
\]

Status: `PROVED_HERE`.

The exact conversion between `(A,B,C_+,C_-)` and the paper's `G,\bar G,c,\bar c,E,k,\bar k` depends only on the time convention; the sign structure is invariant and is all that is needed below.

The expanding branch is therefore

\[
\boxed{
v_+(a)=C_+\sqrt{1-\frac{A}{a}},\qquad a>A,}
\]

\[
\boxed{
v_-(b)=C_-\sqrt{1+\frac{B}{b}},\qquad b>0.}
\]

Status: `PROVED_HERE`.

---

## 3. Exact fixed-`E` time-of-flight orbit

Define

\[
\mathcal T_+(a)
:=\int^a\frac{d\alpha}{v_+(\alpha)},
\qquad
\mathcal T_-(b)
:=\int^b\frac{d\beta}{v_-(\beta)}.
\]

Direct integration yields

\[
\boxed{
\mathcal T_+(a)
=\frac1{C_+}
\left[
\sqrt{a(a-A)}
+A\,\operatorname{arcosh}\sqrt{\frac aA}
\right]
+\mathrm{const},
}
\]

for `a>A`, and

\[
\boxed{
\mathcal T_-(b)
=\frac1{C_-}
\left[
\sqrt{b(b+B)}
-B\,\operatorname{arsinh}\sqrt{\frac bB}
\right]
+\mathrm{const}.
}

Status: `PROVED_HERE` by differentiation.

Hence a fixed-`E`, fixed-synchronization Janus orbit can be written implicitly as

\[
\boxed{
\mathcal T_-(b)-\mathcal T_+(a)=\Delta\tau.
}
\]

Status: `PROVED_HERE`.

This confirms the previous local existence statement: one selected orbit can indeed be represented by a local `b=F_E(a)`.

Status: `PROVED_HERE`.

The question below is stronger: can such an `F_E` be the **exact same-readout anti-symplectic deck**, i.e. a real involution?

---

## 4. Exact-deck requirements

The homogeneous exact-deck ansatz is

\[
\boxed{a=A_0(Q),\qquad b=A_0(-Q).}
\]

Eliminating `Q` gives

\[
\boxed{b=F(a),\qquad F\circ F=I.}
\]

Status: previous `PROVED_HERE`.

For a nontrivial smooth deck on an interval of positive scale factors, `F` is orientation reversing.

Status: `KNOWN_THEOREM` for a nontrivial smooth involution on an interval; equivalently `F'(x_*)=-1` at its fixed point when nondegenerate.

To exchange the two published autonomous dust flows, allow an orientation sign `sigma=+/-1` and require

\[
\boxed{
F'(x)\,v_+(x)=\sigma\,v_-(F(x)).
}
\]

Status: definition of dynamical conjugacy.

Squaring removes the convention-dependent time-orientation sign:

\[
\boxed{
F'(x)^2v_+^2(x)=v_-^2(F(x)).
}
\]

Status: `PROVED_HERE`.

Because `F^2=I`, applying the same relation after one deck action also gives

\[
\boxed{
F'(x)^2v_-^2(x)=v_+^2(F(x)).
}
\]

Status: `PROVED_HERE`.

---

## 5. Ratio involution

Define

\[
\boxed{
R^2(x):=\frac{v_+^2(x)}{v_-^2(x)}.
}
\]

Dividing the two squared conjugacy equations gives

\[
\boxed{
R^2(F(x))=\frac1{R^2(x)}.
}
\]

Status: `PROVED_HERE`.

For the dust vector fields,

\[
\boxed{
R^2(x)
=s\,\frac{x-A}{x+B},
\qquad
s:=\frac{C_+^2}{C_-^2}>0.
}
\]

Status: `PROVED_HERE`.

Since this is a nonconstant Möbius function, the ratio condition determines `F` algebraically:

\[
\boxed{
F(x)
=
\frac{s^2A(x-A)+B(x+B)}
{(s^2-1)x-(s^2A+B)}.
}
\]

Status: `PROVED_HERE` by solving `R^2(F)=1/R^2(x)`.

This candidate is automatically an involution wherever the Möbius maps are defined, because it is the conjugate of `r -> 1/r` by `R^2`.

Status: `PROVED_HERE`.

It remains to test the **absolute** squared velocity conjugacy; ratio inversion alone is not sufficient.

---

## 6. Absolute conjugacy produces a polynomial identity

Insert the algebraic candidate of Section 5 into

\[
F'(x)^2C_+^2\left(1-\frac Ax\right)
=C_-^2\left(1+\frac B{F(x)}\right).
\]

Divide by `C_-^2` and clear the nonzero rational denominators on an open regular interval.

The result is a quartic polynomial identity

\[
\boxed{P_4(x)\equiv0.}
\]

Status: `PROVED_HERE` by exact rational algebra.

It is not necessary to display every coefficient.  Two coefficients already force the result.  With the normalization above,

\[
\boxed{
[x^4]P_4=(s-1)^3(s+1)^4,
}
\]

and

\[
\boxed{
[x^0]P_4=-s^3(A+B)^3(As-B).
}
\]

Status: `PROVED_HERE`.

Because

\[
s>0,
\]

the leading coefficient requires

\[
\boxed{s=1.}
\]

Status: `PROVED_HERE`.

Then the constant coefficient requires

\[
\boxed{A=B.}
\]

Status: `PROVED_HERE`.

Substituting `s=1` and `A=B` into the unique ratio-involution candidate gives

\[
\boxed{F(x)=-x.}
\]

Status: `PROVED_HERE`.

But physical FLRW scale factors satisfy

\[
\boxed{x>0.}
\]

Therefore `F(x)=-x` does not map the positive scale-factor domain to itself.

---

## 7. Fixed-`E` exact-deck no-go

We have proved:

\[
\boxed{
\texttt{REFUTED: for the published dust sign structure with }E<0,
\texttt{ there exists a real smooth positive-scale-factor involution }
F_E
\texttt{ that both exchanges the two dust vector fields and realizes the exact same-readout deck.}
}
\]

Status: `REFUTED` / `PROVED_HERE` under the assumptions:

1. one real homogeneous configuration coordinate;
2. exact same-readout deck `a=A_0(Q), b=A_0(-Q)`;
3. one fixed conserved `E<0`;
4. the published dust autonomous sign structure;
5. positive real scale factors;
6. smooth regular conjugacy on an open interval;
7. no physical homogeneous momentum dependence in the readout.

This is stronger than the previous universality no-go: the obstruction remains even after `E` is fixed.

---

## 8. Scope correction to the preceding universality note

The preceding file

`2026-09-08_homogeneous_one_coordinate_universality_no_go_and_charge_label_escape.md`

used an OCR-transcribed square-root sign convention in its displayed schematic formulas.  The primary-source acceleration equations show that on the observational branch `E<0`, the positive sector accelerates and the negative sector decelerates, corresponding after first integration to the sign structure used in the present note:

\[
1-A/a
\quad\text{versus}\quad
1+B/b.
\]

Status: `PROVED_HERE` / source audit.

The **universality conclusion of the previous note is unchanged**, because its coefficient-matching proof depends only on the fact that the two published Friedmann equations contain opposite coefficients of `E`.

Status: `PROVED_HERE`.

Thus only the schematic displayed branch signs require correction; the no-go itself does not.

---

## 9. Why a synchronization constant cannot repair exact involutivity

The fixed-orbit family

\[
\mathcal T_-(F_E(a))-\mathcal T_+(a)=\Delta\tau
\]

contains one synchronization constant.

Status: `PROVED_HERE`.

Choosing `Delta tau` can make a selected orbit pass through any admissible pair `(a_*,b_*)`.

Status: `PROVED_HERE`.

But exact involutivity plus dynamical exchange imposed Sections 4--6 pointwise on an open interval.  The resulting polynomial obstruction is independent of `Delta tau`.

Therefore

\[
\boxed{
\texttt{REFUTED: choosing the relative synchronization constant rescues the exact fixed-}E\texttt{ same-readout deck.}
}
\]

Status: `REFUTED`.

---

## 10. The global-charge-only escape is closed in the exact-deck class

The previous candidate

\[
\boxed{a=A(Q;E),\qquad b=A(-Q;E)}
\]

allowed the embedding to depend on the conserved global charge while retaining the exact same-readout involution.

At every fixed `E`, however, the proof above applies to the `E`-labelled function independently.

Therefore

\[
\boxed{
\texttt{REFUTED: an }E\texttt{-label alone is sufficient to recover the published finite-amplitude dust branch while retaining the exact one-coordinate anti-symplectic same-readout deck.}
}
\]

Status: `REFUTED`.

`E` could still be useful in a more general phase-space-dependent or two-readout construction, but it no longer solves the obstruction by itself.

---

## 11. Minimal local escape: one pair but momentum-dependent readouts

Allow the physical homogeneous scale factors to depend on the **same single canonical pair**:

\[
\boxed{
a=A(Q,P),
\qquad
b=A(-Q,P).}
\]

Status: `CONJECTURE` as completion ansatz.

At the deck-fixed set `Q=0`, the Jacobian from the one canonical pair to the two scale factors is

\[
\boxed{
D_{(Q,P)}(a,b)
=\begin{pmatrix}
A_Q&A_P\\
-A_Q&A_P
\end{pmatrix}_{Q=0}.
}

Status: `PROVED_HERE`.

Its determinant is

\[
\boxed{
\det D(a,b)=2A_QA_P.
}

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
A_Q\ne0,
\qquad
A_P\ne0
\quad\Longrightarrow\quad
\operatorname{rank}D(a,b)=2.
}

Status: `PROVED_HERE`.

This removes the rank-one algebraic relation `b=F(a)` while keeping **one gravitational canonical pair only**.

Status: `PROVED_HERE` kinematically.

No second homogeneous gravitational pair is required for this kinematic escape.

---

## 12. Price of the momentum escape

The previous local TT stability results relied crucially on configuration-only physical readouts.  If a physical metric depends on `P`, the matter contribution to the parent scalar acquires gravitational-momentum derivatives.

For one own-sheet homogeneous matter Hamiltonian written schematically as

\[
H_m=H_m(a(Q,P),\psi,\pi_\psi),
\]

one has

\[
\boxed{
\partial_P^2H_m
=H_{m,aa}(a_P)^2+H_{m,a}a_{PP}.
}
\]

Status: `PROVED_HERE` by the chain rule.

Hence the homogeneous gravitational kinetic Hessian becomes

\[
\boxed{
C_{PP}
=(C_G)_{PP}
+\sum_{\sigma=\pm}
\left[
H^{\sigma}_{m,aa}(a_{\sigma,P})^2
+H^{\sigma}_{m,a}a_{\sigma,PP}
\right]
+\cdots.
}
\]

Status: `PROVED_HERE` schematically in canonical homogeneous variables.

Thus the momentum escape is not free: primary kinetic positivity, constraint rank, descriptor pull-over and geodesic interpretation must all be retested.

Status: `PROVED_HERE` as required consequence.

In particular, the earlier theorem

\[
C_{P_{TT}P_{TT}}=(C_G)_{P_{TT}P_{TT}}
\]

cannot simply be imported into the homogeneous momentum-dependent class.

Status: scope correction.

---

## 13. Revised homogeneous frontier

The finite-amplitude homogeneous branches are now:

### H0 -- universal one-coordinate configuration-only

\[
a=A(Q),\quad b=B(Q).
\]

Status: `REFUTED` for reproducing the full published varying-`E` family.

### H1 -- `E`-labelled exact same-readout deck

\[
a=A(Q;E),\quad b=A(-Q;E).
\]

Status: `REFUTED` already at fixed `E` for the dust branch under the assumptions of this note.

### H2 -- one canonical pair with physical momentum dependence

\[
\boxed{a=A(Q,P),\quad b=A(-Q,P).}
\]

Status: `CONJECTURE`; kinematically viable and now the minimal local one-pair escape.

### H3 -- two independent gravitational pairs

Status: kinematically viable but strategically disfavored because it abandons the one-graviton architecture and risks reintroducing the doubled spin-2 problem.

---

## 14. Next falsification target

The next calculation should test H2 before introducing any additional gravitational pair.

A minimal homogeneous ansatz near a deck-fixed point is

\[
\boxed{
\alpha_\pm:=\log a_\pm
=C(Q,P)\pm X(Q,P),
}

with deck parity

\[
\boxed{
C(-Q,P)=C(Q,P),
\qquad
X(-Q,P)=-X(Q,P).
}

Status: construction.

The first nontrivial momentum escape requires

\[
\boxed{\partial_P C\ne0\quad\text{or}\quad\partial_PX\ne0}
\]

in such a way that `rank D(a_+,a_-)=2`.

Status: `PROVED_HERE`.

The next test is to derive the single homogeneous parent scalar constraint and ask whether there exists a lowest-order polynomial/rational `C(Q,P),X(Q,P)` that simultaneously:

1. reproduces the published dust vector fields at fixed `E`;
2. keeps one first-class homogeneous scalar constraint;
3. preserves local rank/one gravitational pair;
4. keeps the gravitational kinetic Hessian nondegenerate with acceptable sign;
5. reduces at weak field to the already-established odd physical source tangent.

Status: `OPEN`.

A proof that no such one-pair phase-space readout exists would be a major no-go for the one-parent Janus completion at finite-amplitude homogeneous level.  A successful explicit example would be equally important because it would identify the first place where genuine physical momentum dependence is mathematically required rather than optional.

---

## Claim-status summary

- `SOURCE_JANUS`: the published matter-era FLRW equations use one conserved global `E`, opposite acceleration/source signs in the two sectors, and the observational branch has `E<0`.
- `PROVED_HERE`: integrating the source acceleration equations gives dust vector fields of sign type `v_+^2=C_+^2(1-A/a)`, `v_-^2=C_-^2(1+B/b)` with `A,B>0`.
- `PROVED_HERE`: the exact fixed-`E` orbit relation is given by the displayed elementary `arcosh/arsinh` time-of-flight functions.
- `PROVED_HERE`: exact same-readout deck plus dynamical exchange implies `R^2(F)=1/R^2`, with a unique Möbius candidate `F`.
- `PROVED_HERE`: absolute velocity conjugacy forces a quartic identity whose leading and constant coefficients imply `s=1`, `A=B`.
- `PROVED_HERE`: the resulting candidate is `F(x)=-x`, outside the positive scale-factor domain.
- `REFUTED`: a real smooth positive-scale-factor involution at fixed `E` exchanges the two published dust flows while realizing the exact one-coordinate same-readout deck.
- `REFUTED`: a global charge label `E` alone rescues that exact deck.
- `PROVED_HERE`: allowing one-pair momentum-dependent readouts gives rank two whenever `A_Q A_P != 0` at the fixed set, so it removes the algebraic rank-one obstruction without adding a second gravitational pair.
- `OPEN`: homogeneous momentum-dependent parent closure, kinetic sign/rank, explicit finite-amplitude dust matching, and compatibility with the full local reference-leaf architecture.
