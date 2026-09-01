# i0 anchor gluing, beta-odd red-team, and Beig-Schmidt resolution route

**Date:** 2026-09-01

## Purpose

The previous asymptotic passes produced two apparently compatible ingredients:

1. at null infinity, the Janus Lorentz-flux parity defect is an exact soft-hard corner coboundary and can be removed on a fixed soft leaf by the half-corner dressing

\[
\boxed{
Q_X^\sharp=Q_{WZ,X}+k_X,
\qquad
k_X[h;s]=\frac1{8\pi}\int_{S^2}h^{AB}(\rho_Xs)_{AB};
}
\]

2. at spatial infinity, the Ashtekar-Hansen Lorentz charge is carried by a reflection-odd subleading magnetic field `beta_ab`, and the standard Prabhu-Shehzad theorem matches this charge to the null-infinity BMS/Wald-Zoupas charge in a restricted asymptotic class.

This note performs the missing red-team check. It finds an important correction:

> The Prabhu-Shehzad reflection-odd `beta_ab` class is **not generic even among reflection-even/null-regular electric Coulomb data**. An explicit null-regular `ell=2` electric mode produces a nonzero even quadratic source in the `beta_ab` equation, so a purely reflection-odd full `beta_ab` cannot solve the equation for that datum.

However this does **not** produce a Janus no-go. A more general Beig-Schmidt treatment due to Capone-Nguyen-Parisini keeps the nonlinear sourced subleading fields and proves that these source terms do not affect the large-hyperboloid-time homogeneous data that determine the angular-momentum aspect and global Lorentz charge. This strongly favors grading the **homogeneous charge-carrying quotient**, not the raw full subleading tensor.

The note also closes the explicit WZ-to-`i0` anchor gluing for the Janus half-corner charge on the restricted matching patch: choosing the soft base to be the `i0` endpoint shear makes `k_X=0` at the anchor, so `Q^sharp` coincides there with the standard WZ charge and hence with the spatial-infinity charge.

This is a completion result derived here. It is not `SOURCE_JANUS` except for the target JSG grading.

---

## 1. Primary spatial-infinity input

Use the timelike unit hyperboloid `H` with metric

\[
\boxed{
h_{ab}dx^adx^b
=-d\tau^2+\cosh^2\tau\,d\Omega_2^2.
}
\]

The Ashtekar-Hansen electric field is represented by the scalar `E`:

\[
\boxed{
E_{ab}=-\frac14(D_aD_bE+h_{ab}E).
}
\]

Because `E_ab` is tracefree,

\[
\boxed{(D^2+3)E=0.}
\]

**Status:** `KNOWN_THEOREM` in the Ashtekar-Hansen/Prabhu conventions.

In the `B_ab=0`, `K_ab=0` frame used by Prabhu-Shehzad, the subleading magnetic field obeys

\[
\boxed{D^b\beta_{ab}=0,}
\]

\[
\boxed{
(D^2-2)\beta_{ab}
=-\epsilon_{cd(a}E^c{}_{b)}D^dE.
}
\]

**Status:** `KNOWN_THEOREM`, Prabhu-Shehzad 2022, Eqs. (2.19a,b).

Define

\[
\boxed{S_{ab}[E]:=-\epsilon_{cd(a}E^c{}_{b)}D^dE.}
\]

The null-regular electric sector may be chosen reflection-even under

\[
\Upsilon:(\tau,\Omega)\mapsto(-\tau,-\Omega).
\]

**Status:** `KNOWN_THEOREM` under the null-regular/log-translation gauge conditions of Prabhu 2019 and Prabhu-Shehzad 2022.

Prabhu-Shehzad then **add** the condition that `beta_ab` itself is reflection-odd in the Lorentz-matching class. They explicitly restrict the remainder of their analysis to reflection-odd `beta_ab`; they note that the reflection-even homogeneous `ell=1` sector diverges at the null boundaries and expect the corresponding even sector of the full sourced equation to remain pathological.

**Status:** `KNOWN_THEOREM` / explicit scope assumption and observation in Sec. 5 of Prabhu-Shehzad 2022.

---

## 2. Parity implication of a fully reflection-odd beta

If

\[
\Upsilon^*E=+E,
\]

then the reflection isometry preserves the hyperboloid volume form in these conventions, so

\[
\boxed{\Upsilon^*S[E]=+S[E].}
\]

**Status:** `PROVED_HERE`.

If simultaneously

\[
\boxed{\Upsilon^*\beta=-\beta,}
\]

then, because `D^2-2` commutes with the reflection,

\[
\Upsilon^*[(D^2-2)\beta]=-(D^2-2)\beta.
\]

The equation

\[
(D^2-2)\beta=S[E]
\]

therefore equates a reflection-odd tensor to a reflection-even tensor. Hence each side must vanish separately:

\[
\boxed{
S[E]=0,
\qquad
(D^2-2)\beta=0.
}
\]

**Status:** `PROVED_HERE`.

Thus the `beta`-odd matching class implicitly restricts the electric data to the nonlinear submanifold

\[
\boxed{S[E]=0.}
\]

This is stronger than reflection-even/null-regular `E` alone.

**Status:** `PROVED_HERE`.

---

## 3. Explicit null-regular electric quadrupole with nonzero beta source

Consider

\[
\boxed{
E(\tau,\theta,\phi)
=\operatorname{sech}^3\tau\,\sin^2\theta\cos2\phi.
}
\]

The angular factor is a real `ell=2` spherical harmonic. Direct substitution gives

\[
\boxed{(D^2+3)E=0.}
\]

Indeed, if `F=sech^3 tau`, then

\[
-F''-2\tanh\tau F'-6\operatorname{sech}^2\tau F+3F=0.
\]

**Status:** `PROVED_HERE`.

Under the hyperboloid reflection,

\[
\tau\mapsto-\tau,
\qquad
(\theta,\phi)\mapsto(\pi-\theta,\phi+\pi),
\]

both the time profile and the `ell=2` harmonic are even. Hence

\[
\boxed{\Upsilon^*E=E.}
\]

**Status:** `PROVED_HERE`.

This is precisely of the reflection-even `ell>=2` branch identified as null-regular in Prabhu 2019.

**Status:** `KNOWN_THEOREM` for the regularity class; identification of the displayed representative is `PROVED_HERE`.

At `tau=0`,

\[
E=\sin^2\theta\cos2\phi,
\qquad
\partial_\tau E=0,
\qquad
\partial_\tau^2E=-3E.
\]

Using

\[
E_{ab}=-\frac14(D_aD_bE+h_{ab}E)
\]

and

\[
S_{ab}=-\epsilon_{cd(a}E^c{}_{b)}D^dE,
\]

a direct sphere/hyperboloid calculation gives, at

\[
\tau=0,
\qquad
\theta=\frac\pi4,
\qquad
\phi=0,
\]

\[
\boxed{
S_{\tau\phi}=\pm\frac{9\sqrt2}{32}\neq0,
}
\]

where the overall sign depends only on the orientation convention for `epsilon_abc`.

**Status:** `PROVED_HERE`.

Therefore this perfectly regular reflection-even electric mode does **not** belong to the full reflection-odd-`beta` matching submanifold.

**Status:** `PROVED_HERE`.

---

## 4. Correction to the previous spatial-infinity note

The previous project note proposed the local parity decomposition

\[
\beta=\beta^{ev}+\beta^{odd},
\]

with

\[
(D^2-2)\beta^{ev}=S[E],
\qquad
(D^2-2)\beta^{odd}=0.
\]

This decomposition is algebraically correct.

**Status:** `PROVED_HERE`.

However, the stronger interpretation

> the reflection-even sourced `beta` block can simply be retained as a globally null-regular Coulomb base **while simultaneously invoking the standard Prabhu-Shehzad Lorentz matching theorem**

is

\[
\boxed{\texttt{REFUTED}}
\]

under the hypotheses of that theorem, because the theorem explicitly restricts to reflection-odd `beta` and does not establish regular null-boundary behavior for the even sourced block.

**Status:** `REFUTED`.

The correct current status is:

- local even/odd projection of the field equation: `PROVED_HERE`;
- finite/global null-regular realization of the forced even `beta` sector in the same Ashtekar-Hansen gauge: `CONJECTURE` / open;
- standard Prabhu-Shehzad charge matching: `KNOWN_THEOREM` only on their restricted `beta`-odd class.

---

## 5. A broader primary result: Beig-Schmidt nonlinear source terms do not obstruct the charge asymptotics

Capone, Nguyen and Parisini 2023 use a Beig-Schmidt expansion adapted to gravitational scattering. Their leading fields satisfy homogeneous hyperboloid equations and source the subleading field `j_ab`:

\[
\boxed{(D^2-2)j_{ab}=2i_{ab}+S_{ab},}
\]

with nonlinear constraints on the trace/divergence.

**Status:** `KNOWN_THEOREM`.

Crucially, they do **not** discard the nonlinear source terms. Using the explicit Bondi-to-Beig-Schmidt dictionary they show that these source terms do not affect the large-`|tau|` behavior of `j_ab` relevant to the angular-momentum aspect; the latter remains governed by homogeneous solutions.

**Status:** `KNOWN_THEOREM`, Capone-Nguyen-Parisini 2023, Sec. 5.

Their Compere-Dehouck Lorentz charge is

\[
\boxed{
Q_{CD}[\xi]
=\frac{\cosh^2\tau}{8\pi G}
\int d\Omega\,\xi^a\delta^b_\tau
\left[-j_{ab}+\frac12i_{ab}+\frac12k^c{}_ak_{cb}+h_{ab}F\right].
}
\]

**Status:** `KNOWN_THEOREM`.

Taking `tau->+infinity`, they obtain

\[
\boxed{
Q_{CD}[\xi]
=\frac1{8\pi G}\int d\Omega\,Y^AN_A^0,
}
\]

because the explicit nonlinear shear terms combine into sphere total-derivative/CKV-orthogonal pieces that integrate to zero.

**Status:** `KNOWN_THEOREM`, their Eqs. (6.23a-c).

This result is highly relevant to Born-Janus: it gives a standard-GR example where

\[
\boxed{
\text{nonlinear forced subleading fields}
\neq
\text{homogeneous Lorentz-charge data}.
}
\]

**Status:** `PROVED_HERE` as the logical structural consequence of the cited theorem.

Therefore the project must grade the **physical charge-carrying homogeneous quotient / improved moment map**, not demand a scalar sign for the entire raw subleading field.

**Status:** `PROVED_HERE` as a necessary architecture principle if standard charge matching is to be retained.

The exact identification between the Ashtekar-Hansen `beta_ab` decomposition and the Beig-Schmidt `(j,i,k,F)` decomposition is not performed here.

**Status:** `CONJECTURE` / open bridge.

---

## 6. WZ charge is the null charge used in the spatial-infinity matching

Grant-Prabhu-Shehzad derive the covariant Wald-Zoupas charge and flux. In a Bondi conformal frame,

\[
\boxed{
\begin{aligned}
Q_{WZ}[\xi;S]
=-\frac1{8\pi}\int_S\varepsilon_2\Big[
&\beta(P+\tfrac12\sigma^{AB}N_{AB})
+X^AJ_A\\
&+X^A\sigma_{AB}D_C\sigma^{BC}
-\tfrac14\sigma^{AB}\sigma_{AB}D_CX^C
\Big].
\end{aligned}}
\]

**Status:** `KNOWN_THEOREM` (Grant-Prabhu-Shehzad 2022, Eq. 5.44 / App. A.9 in the displayed Bondi frame).

Prabhu-Shehzad use this null-infinity BMS charge and prove, under their explicit spatial/null regularity assumptions, that its Lorentz limit to the critical sets `N+/-` agrees with the Ashtekar-Hansen spatial-infinity Lorentz charge

\[
\boxed{
Q_{AH}[X;S]
=-\frac1{8\pi}
\int_S\epsilon_2u^a\beta_{ab}\,{}^\star X^b.
}
\]

**Status:** `KNOWN_THEOREM`, Prabhu-Shehzad 2022, Sec. 5.

The proof is not merely an analogy: their common Weyl integral has one limit along the hyperboloid and another along null infinity, yielding the same charge at the critical set.

**Status:** `KNOWN_THEOREM`.

---

## 7. The Janus half-corner dressing vanishes at the i0 anchor

On each null boundary choose the soft base to be the actual shear on the cut approaching spatial infinity:

\[
\boxed{s_{AB}:=\sigma_{AB}|_{N},}
\]

and define the relative hard shear

\[
\boxed{h_{AB}(u):=\sigma_{AB}(u)-s_{AB}.}
\]

Then, by construction,

\[
\boxed{h_{AB}|_N=0.}
\]

**Status:** `PROVED_HERE`.

For the Janus half-corner functional

\[
\boxed{
k_X[h;s]
=\frac1{8\pi}\int_{S^2}h^{AB}(\rho_Xs)_{AB},}
\]

we therefore have

\[
\boxed{k_X|_N=0.}
\]

**Status:** `PROVED_HERE`.

Hence

\[
\boxed{
Q_X^\sharp|_N
=Q_{WZ,X}|_N.
}
\]

**Status:** `PROVED_HERE`.

Combining with the primary matching theorem,

\[
\boxed{
Q_X^\sharp|_N
=Q_{WZ,X}|_N
=Q_{i^0,X}
}
\]

on the domain where the spatial-infinity matching theorem applies.

**Status:** `PROVED_HERE` conditional on the `KNOWN_THEOREM` matching hypotheses.

This closes the previously missing **anchor normalization** of the half-corner-dressed Janus Lorentz charge. No new boundary datum is introduced: the base `s` is the already existing endpoint soft shear.

**Status:** `PROVED_HERE`.

---

## 8. Propagation away from the anchor

The previous WZ pass proved on a fixed soft leaf

\[
\boxed{
\mathcal F_X^{\sharp,-}
=-\mathcal F_X^{\sharp,+}
}
\]

for the Lorentz generator transported by the PT/deck map.

**Status:** prior `PROVED_HERE`.

Suppose the spatial-infinity anchor obeys the even JSG Lorentz relation

\[
\boxed{
Q_{i^0,X}^-=+Q_{i^0,X}^+.
}
\]

**Status:** `SOURCE_JANUS` for the desired charge grading; realization at a chosen anchor is an input/benchmark unless derived from the full deck.

Because `Q^sharp=Q_i0` at the anchor and its flux is odd on the reversed history, the relation propagates to every cut in the connected interval:

\[
\boxed{
Q_X^{\sharp,-}(v)
=+Q_X^{\sharp,+}(-v).
}
\]

**Status:** `PROVED_HERE` conditional on the anchor relation and the previously proved flux identity.

Thus the null-to-spatial charge gluing itself is no longer the unresolved algebraic step. The unresolved step is the **generic global construction of the spatial-infinity deck on the full nonlinear charge phase space**.

**Status:** `PROVED_HERE` as a scope conclusion.

---

## 9. Revised asymptotic architecture

The evidence now points to the following decomposition:

\[
\boxed{
\text{soft/Coulomb base data}
+\text{forced nonlinear subleading response}
+\text{homogeneous charge-carrying quotient}
+\text{hard radiative fiber}.
}
\]

A single scalar sign on all four blocks is already excluded by several independent calculations.

**Status:** `PROVED_HERE`.

The minimal Janus deck should therefore be operator-valued at the asymptotic level:

\[
\boxed{
\Gamma_{asym}
=\Gamma_{hard}\oplus\Gamma_{soft}\oplus\Gamma_{forced}\oplus\Gamma_{charge},
}
\]

where the decomposition is geometric/constraint-defined rather than a set of new independent fields.

**Status:** `CONJECTURE` as the full nonlinear deck; necessity of non-uniform grading is `PROVED_HERE`.

The Beig-Schmidt result gives a concrete standard-GR precedent for the required distinction between forced nonlinear response and homogeneous charge data.

**Status:** `KNOWN_THEOREM` + `PROVED_HERE` interpretation.

---

## 10. New sharp falsifier

The next asymptotic test is no longer

\[
\text{“is full beta odd?”}
\]

because that is too strong and non-generic.

The correct question is:

\[
\boxed{
\text{Does the WZ half-corner transition define the same affine Lorentz moment-map bundle}
\\
\text{as the nonlinear Beig-Schmidt/Compere-Dehouck charge through }i^0\text{?}
}
\]

Concretely, one must identify the transition between

\[
Q_{WZ,X}+k_X[h;s]
\]

and

\[
Q_{CD}[\xi]
\]

modulo base-only constants and sphere coboundaries.

A nontrivial state-dependent mismatch that cannot be absorbed into a BMS affine moment-map cocycle would be a **global asymptotic no-go** for the current fibered Moller completion.

**Status:** `CONJECTURE` / open falsifier.

If the difference is an exact affine cocycle, the Poincare/BMS charge block is essentially closed without a new propagating degree of freedom.

**Status:** `CONJECTURE`.

---

## 11. Main conclusions

1. `PROVED_HERE`: the standard reflection-odd `beta` matching class implies the extra nonlinear condition `S[E]=0`.
2. `PROVED_HERE`: the explicit null-regular reflection-even quadrupole
   \[
   E=\operatorname{sech}^3\tau\sin^2\theta\cos2\phi
   \]
   has `S[E]!=0`, with `|S_{tau phi}|=9sqrt(2)/32` at a displayed point.
3. `REFUTED`: treating the forced reflection-even `beta` sector as already covered by the Prabhu-Shehzad matching theorem.
4. `KNOWN_THEOREM`: the broader Beig-Schmidt/Compere-Dehouck matching keeps nonlinear sourced subleading fields and shows that they do not alter the homogeneous large-`|tau|` Lorentz charge data.
5. `PROVED_HERE`: choosing the soft base to be the `i0` endpoint shear makes the Janus half-corner dressing vanish at the anchor, so `Q^sharp=Q_WZ=Q_i0` there under the standard matching hypotheses.
6. `CONJECTURE`: the remaining full bridge is an affine moment-map cocycle equivalence between the WZ half-corner description and the nonlinear Beig-Schmidt/CD description.

This narrows, rather than weakens, the Moller branch: the dangerous object is not a missing scalar sign for a raw field. It is the global compatibility of two **improved/composite charge descriptions** across spatial infinity.