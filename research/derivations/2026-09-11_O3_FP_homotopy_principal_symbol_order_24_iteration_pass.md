# `O_3` FP radial homotopy — York/CMC principal-symbol order audit

**Date:** 2026-09-11

## Executive result

The preceding pass proved a local formal `O_3` gauge-connection PASS in Abelianized/normalized FP coordinates:

\[
C_{3}^{forced}=K S_3,
\qquad
(KS_3)_A(T)=\int_0^1 ds\;sT^B S_{3,BA}(sT),
\]

with `S_3=-[C_1,C_2]_{def}` and `C_3^{forced}|_{T=0}=0`.

The immediate question is whether this forced off-slice primitive becomes an inadmissibly high-order/nonlocal object when expressed in the actual York--CMC/ADM variables.  This pass performs the **principal-symbol** test around the flat time-symmetric regular patch.

The result is positive but limited:

\[
\boxed{
\texttt{PROVED_HERE: the normalized York/CMC gauge homotopy has principal net spatial order }\le0
}
\]

on the gauge-return channels tested here.

The reason is an exact order balance.  At the flat reference point the relative/full-FP operator has principal order `+2`, so its inverse has order `-2`.  The normalized spatial gauge coordinates have

\[
Y^i\sim \Delta^{-1}
\left(\partial^jh_{ij}-\frac12\partial_i h\right),
\]

of order `-1` in a configuration perturbation, while the normalized normal coordinate has

\[
T=Y^0\sim -\frac12\Delta^{-1}p
\]

of order `-2` in the trace momentum.

The corresponding gauge anchors have principal spatial orders

\[
R_V:\xi^i\mapsto \mathcal L_\xi q
\quad\text{of order }+1,
\]

and, in the normal block relevant to the FP normalization,

\[
R_N:N\mapsto \delta_N p
\quad\text{of order }+2
\]

through the Hessian/Laplacian of the lapse.  Therefore the dimensionless gauge-return combinations obey

\[
\boxed{Y^iR_{V,i}: -1+1=0,}
\]

\[
\boxed{TR_N: -2+2=0.}
\]

Consequently each radial Lie/anchor insertion `T^A R_A` is principal order zero.  The Poincare homotopy integrates powers/derivatives along this dimensionless gauge radial vector and does **not** introduce a new positive-order principal symbol beyond that already present in the source `S_3`.

In particular, if the lower-order source `S_3` is in the declared classical order-zero/elliptic completion class after the standard HDA/Diff derivatives are factored into the descriptor representative, then the principal symbol of `KS_3` remains order `<=0`.

This is a **principal-symbol PASS**, not a full `Psi^0` theorem.  Subprincipal terms, derivatives of the nonlinear FP inverse, composition with the field-dependent ADM/Holst canonical chart, boundaries/zero modes, and the exact 4D Legendre representative remain open.

The pass also produces a sharper falsifier: a positive-order horizontal principal symbol in the pulled-back `C_3^{forced}` cannot come from the normalized radial FP mechanism itself.  It must arise from a subprincipal/nonlinear chart term, an incorrectly subtracted HDA/Diff representative, or a genuine failure of the proposed geometric realization.

---

## Iteration 1 — Fix the linear York spatial gauge coordinate

At the flat reference point use the stored York coordinate

\[
\boxed{
Y_i=X_i
=\Delta^{-1}
\left(\partial^jh_{ij}-\frac12\partial_i h\right).
}
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 2 — Spatial order of `Y_i`

The numerator contains one spatial derivative and `Delta^-1` has order `-2`.

Hence

\[
\boxed{\operatorname{ord}(Y_i[h])=-1.}
\]

**Status:** `PROVED_HERE` at principal-symbol level.

---

## Iteration 3 — Fix the linear CMC normal coordinate

At the same flat time-symmetric point,

\[
\boxed{T=Y^0=-\frac12\Delta^{-1}p}
\]

in the project convention, where `p` is the trace momentum variable entering the linearized CMC clock.

**Status:** previous `PROVED_HERE`.

---

## Iteration 4 — Spatial order of `T`

There is no spatial derivative in the numerator and `Delta^-1` has order `-2`.

Therefore

\[
\boxed{\operatorname{ord}(T[p])=-2.}
\]

**Status:** `PROVED_HERE` at principal-symbol level.

---

## Iteration 5 — Spatial gauge anchor order

For a spatial descriptor `xi^i`,

\[
\delta_\xi q_{ij}=\partial_i\xi_j+\partial_j\xi_i+\cdots.
\]

Thus

\[
\boxed{\operatorname{ord}(R_V)=+1}
\]

on the configuration component.

**Status:** `KNOWN_THEOREM` / infinitesimal spatial Diff, with principal-order application `PROVED_HERE`.

---

## Iteration 6 — Normal gauge anchor order in the FP block

At the flat time-symmetric ADM point the normal deformation of the momentum contains the principal lapse-Hessian combination

\[
\delta_Np^{ij}\supset
\partial^i\partial^jN-\delta^{ij}\Delta N
\]

up to conventional constants/signs.

Hence its trace/CMC FP channel has principal order `+2` in `N`.

\[
\boxed{\operatorname{ord}(R_N)=+2}
\]

for the block inverted by the CMC FP operator.

**Status:** `KNOWN_THEOREM` / standard ADM normal deformation principal part.

---

## Iteration 7 — Recover the principal FP order

Composing the spatial gauge condition (one derivative) with the spatial anchor (one derivative) yields

\[
\operatorname{ord}(M_V)=+2.
\]

The CMC gauge condition composed with the normal anchor likewise yields the scalar Jacobi/lapse operator of order `+2`.

Therefore

\[
\boxed{\operatorname{ord}(M_{FP})=+2,\qquad
\operatorname{ord}(M_{FP}^{-1})=-2.}
\]

**Status:** previous/current `PROVED_HERE` at principal-symbol level on the regular nonzero-mode patch.

---

## Iteration 8 — Spatial radial gauge generator has net order zero

The combination entering a radial gauge displacement is schematically

\[
Y^iR_{V,i}.
\]

Its principal order is

\[
-1+1=0.
\]

Thus

\[
\boxed{\operatorname{ord}(Y^iR_{V,i})=0.}
\]

**Status:** `PROVED_HERE` at principal-symbol level.

---

## Iteration 9 — Normal radial gauge generator also has net order zero

Similarly

\[
TR_N
\]

has order

\[
-2+2=0.
\]

Hence

\[
\boxed{\operatorname{ord}(TR_N)=0.}
\]

**Status:** `PROVED_HERE` at principal-symbol level.

---

## Iteration 10 — Combined radial gauge vector

Define the normalized radial gauge vector in field space

\[
\boxed{\mathcal R_Y:=Y^AR_A.}
\]

The two principal blocks found above give

\[
\boxed{\operatorname{ord}(\mathcal R_Y)\le0.}
\]

**Status:** `PROVED_HERE` for the displayed flat York/CMC principal blocks.

---

## Iteration 11 — Interpretation of the Poincare homotopy

The homotopy

\[
(KS)_A(Y)=\int_0^1ds\;sY^BS_{BA}(sY)
\]

is contraction with the radial vector followed by integration in the dimensionless gauge-coordinate parameter `s`.

The `s` integration changes no spatial differential order.

**Status:** `PROVED_HERE`.

---

## Iteration 12 — Gauge-coordinate differentiation is generated by the anchor

Changing `Y` at fixed reduced physical data moves along the gauge orbit.  Therefore derivatives of a covariant phase-space functional with respect to `Y^A` are represented by the corresponding gauge anchor `R_A`, plus the already-declared descriptor-basis terms.

**Status:** `PROVED_HERE` in the local normalized gauge chart.

---

## Iteration 13 — Every paired radial derivative has net order nonpositive

A factor `Y^A` paired with its gauge derivative/anchor has principal order zero in both the spatial and normal blocks.

Thus repeated Taylor transport along the radial gauge direction produces iterates of an order-zero operator at principal level.

\[
\boxed{\operatorname{ord}(\mathcal R_Y^n)\le0.}
\]

**Status:** `PROVED_HERE` for the principal flat model, assuming standard pseudodifferential composition.

---

## Iteration 14 — Consequence for `KS_3`

Let the reduced lower-data source `S_3` have principal spatial order `m` in its physical external slots after standard HDA/Diff descriptor derivatives have been separated.

Radial transport does not increase that principal order:

\[
\boxed{\operatorname{ord}(KS_3)\le m.}
\]

**Status:** `PROVED_HERE` at principal-symbol level under the displayed regular composition assumptions.

---

## Iteration 15 — Specialize to the declared order-zero readout class

If

\[
\operatorname{ord}(S_3)\le0
\]

in the reduced physical/readout slot convention, then

\[
\boxed{\operatorname{ord}(C_3^{forced})\le0.}
\]

**Status:** `PROVED_HERE` conditionally at principal-symbol level.

This is the first positive compatibility result between the radial FP primitive and the `Psi^0` design target.

---

## Iteration 16 — Why `Delta^-1` does not make the repair worse by itself

The normalized gauge coordinates are nonlocal because of `Delta^-1`, but each inverse elliptic factor is paired with the corresponding differential gauge anchor when one computes off-slice gauge transport.

Therefore the relevant quantity is the **net order** `Y^AR_A`, not the order of `Y^A` in isolation.

**Status:** `PROVED_HERE` scope clarification.

---

## Iteration 17 — The scalar and vector blocks are balanced differently but consistently

Spatial block:

\[
\Delta^{-1}\partial\;\times\;\partial
\sim\Psi^0.
\]

Normal CMC block:

\[
\Delta^{-1}\;\times\;\partial^2
\sim\Psi^0.
\]

Thus both normalized gauge returns are principal order zero despite different individual clock orders.

**Status:** `PROVED_HERE`.

---

## Iteration 18 — Matter does not alter this principal gauge-order balance in the descriptor-blind family

The stored descriptor-blind KG polarization holds the CMC matter combination controlling the normal FP operator fixed while varying the spatial stress tensor.

Therefore the principal `+2/-2` FP balance survives that source-polarization benchmark.

**Status:** previous/current `PROVED_HERE` under the descriptor-blind KG assumptions.

---

## Iteration 19 — Lower curvature and matter coefficients are subprincipal for the FP inverse

On a generic regular York/CMC slice, curvature, mean-curvature and connection-difference terms enter the FP operator below its Laplace-type principal symbol.

Therefore they do not change the principal inverse order `-2`.

**Status:** `KNOWN_THEOREM` for elliptic Laplace-type operators + previous project principal-symbol result.

---

## Iteration 20 — What is not proved by the order count

The argument does not prove that the full pulled-back `C_3^{forced}` is a **classical** `Psi^0` operator with a polyhomogeneous symbol expansion.

Products and field derivatives of nonlinear elliptic inverses can generate nontrivial subprincipal symbols, and boundaries can introduce Green/boutet-type structure outside the simplest closed-manifold calculus.

**Status:** scope control `PROVED_HERE`; full classification remains `OPEN`.

---

## Iteration 21 — Canonical-chart transformation is another independent issue

The Abelianized/FP normal coordinates must be related to the original ADM/Holst canonical variables by an admissible canonical chart.

Even if the gauge-coordinate homotopy has net principal order zero, a chart transformation with uncontrolled derivative loss could spoil the final class.

Therefore

\[
\boxed{\text{normal-form principal PASS}\not\Rightarrow\text{full ADM/Holst }Psi^0\text{ PASS}.}
\]

**Status:** `PROVED_HERE` scope statement.

---

## Iteration 22 — New principal-symbol falsifier

Suppose an explicit pullback calculation of `C_3^{forced}` to the original variables produces an unavoidable **horizontal** principal symbol of positive order after all standard HDA/Diff representative pieces have been removed.

The normalized radial FP homotopy cannot account for such an increase, because its own principal radial generator has order `<=0`.

Therefore that positive-order piece is a genuine obstruction to the current `Psi^0` geometric realization unless an already-declared chart term cancels it.

**Status:** `PROVED_HERE` conditional falsifier.

---

## Iteration 23 — Updated hierarchy of tests

The corrected hierarchy is now:

1. local formal MC/HDA existence — **PASS in normalized FP normal form**;
2. principal York/CMC symbol order of forced radial extension — **PASS conditionally if reduced `S_3` is order `<=0`**;
3. subprincipal/classical-symbol pullback to ADM/Holst — `OPEN`;
4. full Legendre--Dirac rank of a localized 4D representative — `OPEN`;
5. physical readout predictivity/source-law/hard/global matching — `OPEN`.

**Status:** `PROVED_HERE` as research-state classification.

---

## Iteration 24 — Net result

The feared immediate pathology

\[
\boxed{\text{“the forced FP homotopy necessarily raises spatial derivative order”}}
\]

is not present at principal level on the flat York/CMC patch.

\[
\boxed{\texttt{REFUTED at principal level.}}
\]

The next meaningful local test is therefore **subprincipal/canonical pullback**, not another principal-order reconstruction of `B_3`.

---

# Status ledger

## `PROVED_HERE`

- `Y^i` has principal order `-1` in the spatial metric perturbation; `T` has order `-2` in the CMC momentum trace.
- The corresponding spatial and normal gauge anchors have principal orders `+1` and `+2` in the FP blocks.
- `Y^iR_{V,i}` and `TR_N` have net principal order zero.
- The normalized radial gauge generator `Y^AR_A` is principal order `<=0` on the tested flat York/CMC patch.
- Radial Poincare homotopy therefore does not increase the principal physical-slot order of `S_3`.
- If the reduced `S_3` is order `<=0`, the forced cubic FP primitive is also order `<=0` at principal level.

## `REFUTED`

- The elliptic inverse in the normalized FP clock automatically forces the cubic radial repair outside the order-zero class at principal level.

## `CONJECTURE`

- The coefficient-complete ADM/Holst pullback of `C_3^{forced}` is a classical `Psi^0`/admissible elliptic-pseudodifferential functional on the nonzero-mode patch.

## `OPEN`

- Subprincipal symbol and nonlinear inverse-FP terms.
- Canonical chart derivative loss.
- Boundaries/zero modes.
- Exact 4D localized Legendre--Dirac realization.
