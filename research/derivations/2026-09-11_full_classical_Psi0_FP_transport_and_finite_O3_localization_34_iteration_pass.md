# Full classical `Psi^0` FP transport and finite `O_3` localization — 34-iteration pass

**Date:** 2026-09-11

## Executive result

The preceding principal-symbol audit showed that the normalized York/CMC gauge-return pairs

\[
Y^iR_{V,i},\qquad TR_N
\]

have net principal spatial order zero.  This pass strengthens that statement on an interior/closed regular slice from a principal-symbol count to the **full classical pseudodifferential calculus**.

Assume:

1. the York/CMC FP matrix `M(z)` is a classical matrix elliptic differential operator of order `2` on the fixed nonzero-mode patch;
2. a fixed boundary-free/interior parametrix prescription is used, so `G=M^{-1}` belongs to `Psi^{-2}_{cl}` modulo smoothing operators;
3. the spatial gauge anchor has differential order `1` in its configuration block and the normal CMC anchor has order `2` in the block inverted by the scalar FP operator;
4. deformations of the anchor through the finite perturbative order considered do not increase these gauge-block orders;
5. the lower-data source `S_3` has already been reduced modulo the standard HDA/Diff derivative representative and lies in some classical `Psi^m` physical-slot class.

Then the normalized vertical projector

\[
V=RQ=R\,M^{-1}D\chi
\]

is a classical order-zero pseudodifferential operator in the appropriate block-weighted sense.  More strongly, all finite state variations of `M^{-1}` remain order `-2`:

\[
\delta G=-G(\delta M)G\in\Psi^{-2},
\]

and the `n`th variation is a finite sum of words

\[
G(\delta M)G\cdots(\delta M)G
\]

of total order `-2`.  Hence the full subprincipal tower of the normalized FP return does **not** generate positive differential order by itself.

At finite perturbative order, radial homotopy is a finite sum of contractions/derivatives along this order-zero gauge-return vector. Therefore

\[
\boxed{
S_3\in\Psi^m_{cl}
\Longrightarrow
C_3^{forced}=KS_3\in\Psi^m_{cl}
}
\]

on the interior regular patch, modulo smoothing and the declared HDA/Diff representative.

In particular, conditionally on `S_3 in Psi^0_cl`,

\[
\boxed{C_3^{forced}\in\Psi^0_{cl}.}
\]

This removes the **subprincipal symbol blow-up** as an independent local obstruction for the normalized FP mechanism in the interior classical calculus.

A second result concerns finite-order localization.  Every occurrence of the FP inverse in a finite perturbative coefficient may be localized by an auxiliary elliptic graph equation

\[
Ma=F
\]

with multiplier `lambda` and vanishing auxiliary momenta.  On an invertible FP patch the auxiliary constraints form a regular second-class block; on the solution graph

\[
a=M^{-1}F,\qquad \lambda=0,
\]

the auxiliary symplectic form pulls back to zero.  Thus **the FP inverse factors appearing in the cubic radial primitive can be localized at finite order without introducing a new canonical pair**.

This is a finite-order Hamiltonian/localizer statement, not a proof that an arbitrary physical `Psi^0` readout itself has a finite local auxiliary representation and not yet a manifest coefficient-complete 4D Cartan/Holst action.

The local classical frontier therefore moves again.  For the FP homotopy itself, neither principal nor subprincipal pseudodifferential order nor finite-order auxiliary DOF is currently an obstruction.  The remaining local hard questions are:

- whether the actual lower-data `S_3` belongs to the required reduced `Psi^0` class;
- whether the source-target/Cartan/Holst 4D representative realizes the same finite-order graph without velocity-dependent auxiliary rank failure;
- boundary/zero-mode/Gribov structure;
- physical source-law/predictivity constraints.

---

## Iteration 1 — State the calculus precisely

Work either on a closed spatial slice or in a compactly supported interior chart where standard classical pseudodifferential composition applies without boundary operators.

Let

\[
M(z):\Gamma(E_g)\to\Gamma(E_\chi)
\]

be the matrix FP operator.

Assume

\[
\boxed{M\in\Psi^2_{cl}}
\]

and elliptic on the fixed nonzero-mode patch.

**Status:** completion/regularity assumption, matching the proved York/CMC principal ellipticity.

---

## Iteration 2 — Classical parametrix order

Ellipticity gives a classical parametrix

\[
G\in\Psi^{-2}_{cl}
\]

with

\[
GM=I+R_\infty,
\qquad
MG=I+R_\infty',
\]

where the remainders are smoothing.

With the fixed zero-mode prescription, write `G=M^{-1}` modulo smoothing.

**Status:** `KNOWN_THEOREM` / classical elliptic pseudodifferential parametrix theorem.

---

## Iteration 3 — Why a full symbol statement is stronger than the principal count

The previous pass used only

\[
\operatorname{ord}G=-2.
\]

The classical theorem gives an asymptotic symbol

\[
g\sim g_{-2}+g_{-3}+g_{-4}+\cdots,
\]

so every subprincipal coefficient is controlled within the same `Psi^{-2}` class.

**Status:** `KNOWN_THEOREM`.

---

## Iteration 4 — Explicit first two inverse-symbol equations

In a Kohn--Nirenberg convention

\[
(a\# b)(x,k)
\sim\sum_\alpha\frac{1}{i^{|\alpha|}\alpha!}
\partial_k^\alpha a\,\partial_x^\alpha b,
\]

write

\[
m\sim m_2+m_1+m_0,
\qquad
g\sim g_{-2}+g_{-3}+\cdots.
\]

The equations `g#m=I` give

\[
\boxed{g_{-2}=m_2^{-1},}
\]

and

\[
\boxed{
g_{-3}
=-\left[g_{-2}m_1
+\frac1i\partial_{k_j}g_{-2}\,\partial_{x^j}m_2
\right]m_2^{-1}.
}
\]

**Status:** `PROVED_HERE` by coefficient matching in the symbol product.

This exhibits the subprincipal inverse explicitly and shows degree `-3`, not a positive-order leak.

---

## Iteration 5 — First state variation of the inverse

Differentiate

\[
GM=I.
\]

Then

\[
\boxed{\delta G=-G(\delta M)G.}
\]

**Status:** `PROVED_HERE`.

If

\[
\delta M\in\Psi^2,
\]

then

\[
\operatorname{ord}(\delta G)\le -2+2-2=-2.
\]

Thus

\[
\boxed{\delta G\in\Psi^{-2}.}
\]

**Status:** `PROVED_HERE` using standard composition order.

---

## Iteration 6 — Second state variation

Differentiate again:

\[
\boxed{
\delta_2\delta_1G
=G(\delta_2M)G(\delta_1M)G
+G(\delta_1M)G(\delta_2M)G
-G(\delta_2\delta_1M)G.
}
\]

Every term has order at most `-2` provided the first and second state variations of `M` remain order `<=2`.

**Status:** `PROVED_HERE`.

---

## Iteration 7 — All finite variations of the inverse preserve order `-2`

Inductively, `D^nG` is a finite sum over partitions of `n` of words containing `r+1` copies of `G` and `r` variations `D^{j_a}M`.

If every finite state variation of `M` through the perturbative order considered is in `Psi^2`, each word has order

\[
-2(r+1)+2r=-2.
\]

Hence

\[
\boxed{D^nG\in\Psi^{-2}}
\]

for every finite `n` in the tested perturbative range.

**Status:** `PROVED_HERE` by induction under the displayed order assumption.

---

## Iteration 8 — Spatial gauge-coordinate block

The York spatial gauge differential contains one derivative of the configuration perturbation:

\[
D\chi_V\in\mathrm{Diff}^1.
\]

Thus

\[
Q_V=G_VD\chi_V\in\Psi^{-1}.
\]

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 9 — Normal CMC gauge-coordinate block

The CMC clock differential with respect to the trace momentum is order zero in space, while the scalar FP inverse is order `-2`.

Therefore

\[
Q_N|_{p\to T}\in\Psi^{-2}.
\]

**Status:** previous/current `PROVED_HERE` in the flat/regular CMC block and by continuation of the symbol order on a regular slice.

---

## Iteration 10 — Corresponding anchor orders

The spatial Diff anchor acting on the spatial metric is differential order `1`:

\[
R_V\in\mathrm{Diff}^1.
\]

The normal ADM anchor in the momentum/CMC block contains a lapse Hessian and is differential order `2`:

\[
R_N\in\mathrm{Diff}^2.
\]

**Status:** `KNOWN_THEOREM` / ADM gauge-action structure.

---

## Iteration 11 — Full vertical projector is `Psi^0`

The normalized vertical projector is

\[
\boxed{V=RQ=RM^{-1}D\chi.}
\]

Spatial block:

\[
1+(-2)+1=0.
\]

Normal CMC block:

\[
2+(-2)+0=0.
\]

Hence

\[
\boxed{V\in\Psi^0_{cl}}
\]

in the block-weighted York/CMC sense, modulo lower off-diagonal blocks and smoothing terms.

**Status:** `PROVED_HERE` under Iterations 1 and 10.

---

## Iteration 12 — The horizontal projector is also `Psi^0`

Since

\[
H=I-V,
\]

one has

\[
\boxed{H\in\Psi^0_{cl}.}
\]

**Status:** `PROVED_HERE`.

This is stronger than the previous principal projector statement.

---

## Iteration 13 — State variations of `Q` preserve their block orders

Because every variation of `G` stays in `Psi^-2` and the gauge-condition differential is fixed or varies without increasing its differential order,

\[
D^nQ_V\in\Psi^{-1},
\qquad
D^nQ_N\in\Psi^{-2}
\]

through every finite order for which the assumptions hold.

**Status:** `PROVED_HERE` conditionally.

---

## Iteration 14 — State variations of `V=RQ` remain `Psi^0`

Leibniz expansion gives finite sums of products of variations of `R` and `Q`.

If the gauge-block variations of `R_V,R_N` remain of order at most `1,2`, respectively, every product remains order at most zero.

Thus

\[
\boxed{D^nV\in\Psi^0}
\]

at finite perturbative order.

**Status:** `PROVED_HERE` under the explicit anchor-order assumption.

---

## Iteration 15 — This controls the entire subprincipal tower of the FP return

A classical `Psi^0` operator has symbol

\[
v\sim v_0+v_{-1}+v_{-2}+\cdots.
\]

Therefore all subprincipal corrections generated by nonlinear coefficients of `M^{-1}`, `R`, or `Dchi` remain in nonpositive symbol degree.

\[
\boxed{\text{no positive-order subprincipal leak is generated by normalized FP projection itself}.}
\]

**Status:** `PROVED_HERE` in the interior classical calculus under the stated assumptions.

---

## Iteration 16 — Radial gauge transport as repeated order-zero return

At finite perturbative order, expanding a gauge-covariant quantity along the normalized radial coordinate produces finitely many applications of the gauge-return vector/operator represented infinitesimally by `R(Y)` and its state variations.

Each normalized contraction pairs a gauge coordinate of negative block order with the corresponding positive-order anchor, equivalently through the order-zero vertical projector structure.

**Status:** `PROVED_HERE` at finite Taylor order in the regular normalized chart.

---

## Iteration 17 — Radial homotopy does not raise classical order

Let

\[
S\in\Psi^m_{cl}
\]

in its physical external slots.  The finite Taylor coefficient of

\[
(KS)_A(Y)=\int_0^1ds\;sY^BS_{BA}(sY)
\]

is a finite sum of order-zero normalized gauge-return operations applied to `S`.

Therefore

\[
\boxed{KS\in\Psi^m_{cl}.}
\]

**Status:** `PROVED_HERE` for finite perturbative coefficients under Iterations 1–16.

---

## Iteration 18 — Cubic consequence

For the actual cubic source,

\[
S_3=-[C_1,C_2]_{def},
\]

if the reduced source after standard HDA/Diff extraction satisfies

\[
S_3\in\Psi^m_{cl},
\]

then

\[
\boxed{C_3^{forced}=KS_3\in\Psi^m_{cl}.}
\]

**Status:** `PROVED_HERE` conditionally.

---

## Iteration 19 — `Psi^0` corollary

If the coefficient-complete reduced source obeys

\[
S_3\in\Psi^0_{cl},
\]

then

\[
\boxed{C_3^{forced}\in\Psi^0_{cl}.}
\]

**Status:** `PROVED_HERE` conditional corollary.

The missing calculation is therefore the order/class of `S_3` itself, not the FP homotopy operator.

---

## Iteration 20 — Boundaries are explicitly outside this theorem

With a physical boundary the inverse elliptic problem generally belongs to a boundary pseudodifferential calculus and may contain Poisson/trace/singular-Green pieces.

The interior `Psi^0` theorem does not by itself control those terms.

**Status:** scope control `PROVED_HERE`; boundary extension `OPEN`.

---

## Iteration 21 — Finite perturbative coefficients contain finitely many FP inverses

At fixed perturbative order, expanding `G(z)=M(z)^{-1}` and the radial homotopy produces a finite sum of finite words in:

- local coefficient functions;
- spatial derivatives;
- a finite number of applications of `G`.

No infinite tower is required to represent one fixed coefficient such as `C_3^{forced}`.

**Status:** `PROVED_HERE` by perturbative Taylor finiteness.

---

## Iteration 22 — Localize one inverse application

For one occurrence

\[
a=G F=M^{-1}F,
\]

introduce an auxiliary field `a` and impose

\[
\boxed{Ma-F=0.}
\]

This equation is spatial elliptic on the regular patch and contains no new time derivative of `a` in the canonical representation.

**Status:** construction; ellipticity follows from the FP assumption.

---

## Iteration 23 — First-order Hamiltonian auxiliary action

Introduce a multiplier `lambda` and use schematically

\[
\boxed{H_{aux}=\langle\lambda,Ma-F\rangle.}
\]

With no kinetic terms for `a,lambda`, their canonical momenta satisfy

\[
\pi_a\approx0,
\qquad
\pi_\lambda\approx0.
\]

**Status:** standard first-order constraint construction.

---

## Iteration 24 — Secondary constraints

Preservation of `pi_lambda` gives

\[
Ma-F\approx0.
\]

Preservation of `pi_a` gives

\[
M^\dagger\lambda\approx0
\]

up to the conventional density pairing and terms proportional to already-imposed multipliers.

Since `M` is invertible with the fixed boundary prescription,

\[
\boxed{\lambda=0.}
\]

**Status:** `PROVED_HERE` on the regular FP patch.

---

## Iteration 25 — Auxiliary constraint rank

The Poisson matrix of the auxiliary primary/secondary constraints contains the invertible blocks `M` and `M^dagger`.

Therefore the auxiliary block is regular second-class.

**Status:** `PROVED_HERE` under invertibility, consistent with the previously established York/localizer rank theorem.

---

## Iteration 26 — Zero auxiliary physical DOF

The solution graph is

\[
\boxed{a=M^{-1}F,\qquad \lambda=0,\qquad \pi_a=\pi_\lambda=0.}
\]

All auxiliary canonical variables are fixed by second-class conditions.

Hence the block contributes zero physical canonical pairs.

**Status:** `PROVED_HERE`.

---

## Iteration 27 — Reduced symplectic form is unchanged

The auxiliary canonical two-form is

\[
\Omega_{aux}=d\pi_a\wedge da+d\pi_\lambda\wedge d\lambda.
\]

On the full auxiliary solution graph,

\[
\pi_a=\pi_\lambda=\lambda=0,
\]

so

\[
\boxed{\iota^*\Omega_{aux}=0.}
\]

Even though `a=M^{-1}F` depends on the parent `(q,p)`, it is multiplied by `d pi_a=0` on the graph.

**Status:** `PROVED_HERE`.

Therefore this localization does not change the parent symplectic form.

---

## Iteration 28 — Parent momentum dependence of `M` does not create an auxiliary pair

`M(q,p)` may contain coefficients depending on the existing parent momentum/extrinsic curvature.  In the canonical first-order action, `p` is an independent canonical variable and this does not introduce `dot a`.

Thus momentum dependence of the elliptic coefficients alone does not change the zero-DOF count derived above.

**Status:** `PROVED_HERE` at Hamiltonian level.

A manifest second-order Lagrangian elimination of `p` can look velocity-dependent; equivalence of that Lagrangian representative remains a separate question.

---

## Iteration 29 — Localize nested inverse words recursively

For a nested expression

\[
G F_1\,G F_2\cdots,
\]

introduce one auxiliary variable for each distinct inverse application in the finite expression, ordered recursively so each source depends only on parent variables and previously introduced auxiliaries.

Each stage has an invertible `M/M^dagger` second-class block.

**Status:** `PROVED_HERE` by finite induction under the same regularity assumptions.

---

## Iteration 30 — Apply to `C_3^{forced}`

Because a fixed cubic coefficient contains only finitely many FP inverse applications, its **FP-generated nonlocality** admits a finite elliptic auxiliary localization with zero auxiliary physical DOF.

\[
\boxed{
C_3^{forced}\text{ can be FP-localized at finite order without a new canonical pair.}
}
\]

**Status:** `PROVED_HERE` under the interior regular FP assumptions.

This statement does not localize an arbitrary independent physical readout symbol `f_1,f_2,f_3`; it only controls the nonlocalities generated by the FP inverse/homotopy sector.

---

## Iteration 31 — Equivariance protects the parent first-class algebra after reduction

If `M`, the auxiliary sources and the graph equations are built equivariantly from the one parent gauge structure, the auxiliary graph is preserved by the parent gauge flow.

Regular second-class elimination then leaves the reduced parent first-class algebra unchanged.

**Status:** `KNOWN_THEOREM` / standard Dirac reduction plus previous project graph-master application.

---

## Iteration 32 — Stronger local conclusion

The previous frontier listed the subprincipal symbol and finite-order localizer rank as two possible immediate failure points for the radial FP primitive.

Under the interior classical/regular assumptions of this pass, both survive:

\[
\boxed{
\text{full classical FP transport order PASS}
+
\text{finite-order FP auxiliary-rank PASS}.}
\]

**Status:** `PROVED_HERE` in the stated class.

---

## Iteration 33 — What still can fail locally

The following are not removed:

1. the actual reduced source `S_3` could itself have an inadmissible positive-order horizontal symbol;
2. the required normal-form canonical chart could lose derivatives or fail to lie in the declared geometric class;
3. the source-target 4D action could introduce velocity dependence in its localizer representative that changes the primary constraint matrix before canonical reduction;
4. boundaries/zero modes can modify the inverse calculus;
5. source-law matching can fail even with perfect HDA closure.

**Status:** `PROVED_HERE` as scope separation.

---

## Iteration 34 — Updated immediate falsifier

The sharp next interior test is now the coefficient-complete reduced lower-data source itself:

\[
\boxed{
S_3^{red}=-[C_1,C_2]_{def}^{red}.
}
\]

After removing standard HDA/Diff/vertical terms, determine its actual spatial symbol order in physical slots.

If

\[
\boxed{S_3^{red}\notin\Psi^0_{cl}}
\]

and no already-declared canonical/chart term cancels the positive-order horizontal piece, the current `Psi^0` one-parent realization fails locally.

If

\[
S_3^{red}\in\Psi^0_{cl},
\]

then the FP homotopy itself preserves the class and can be localized at cubic order without extra physical DOF.

**Status:** `PROVED_HERE` falsification protocol.

---

# Status summary

## `PROVED_HERE`

- Explicit subprincipal inverse symbol `g_-3` formula in the chosen symbol convention.
- All finite variations of an elliptic order-two FP inverse remain order `-2` when variations of the FP operator stay order `<=2`.
- Full normalized vertical/horizontal FP projectors are classical `Psi^0` on an interior regular patch.
- Finite radial FP homotopy preserves the classical physical-slot order of its source.
- Conditional theorem: `S_3 in Psi^0_cl => C_3^forced in Psi^0_cl`.
- Each finite occurrence of the FP inverse can be localized by a regular elliptic second-class graph with zero auxiliary physical DOF and zero pulled-back auxiliary symplectic form.
- The cubic FP-generated nonlocality therefore admits finite-order Hamiltonian localization without a new graviton/canonical pair.

## `KNOWN_THEOREM`

- Classical elliptic pseudodifferential parametrix theorem.
- Classical pseudodifferential composition/order calculus.
- Standard ADM differential orders of spatial and normal gauge anchors.
- Regular second-class Dirac reduction preserves the first-class parent algebra when the graph is gauge invariant.

## `REFUTED`

- “Subprincipal coefficients of the normalized FP inverse generically create a new positive-order local obstruction even when the source is `Psi^0`.” Not in the interior classical regular calculus under the stated anchor-order assumptions.
- “A finite cubic number of FP inverse factors necessarily requires an extra propagating auxiliary field.” It can be localized by zero-DOF elliptic graph auxiliaries.

## `CONJECTURE`

- The actual coefficient-complete ADM/Holst reduced source `S_3^red` lies in `Psi^0_cl`.
- The finite Hamiltonian localizer can be embedded into one manifest source-target Cartan/Holst 4D action with identical constraint rank.

## `OPEN`

- Actual symbol of `S_3^red` from explicit `C_1,C_2`.
- Admissibility/tameness of the canonical chart relating normal form to full ADM/Holst variables.
- Physical-boundary pseudodifferential calculus and zero modes.
- Exact 4D Legendre--Dirac realization.
- Physical readout/source-law/global selection.
