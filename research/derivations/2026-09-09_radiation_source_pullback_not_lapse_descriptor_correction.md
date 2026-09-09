# Radiation correction: the Janus `V=b/a` factor is a source pullback target, not the common-time lapse ratio

**Date:** 2026-09-09

## Purpose

The preceding note

`2026-09-09_radiation_descriptor_factor_barotropic_collapse_and_second_order_pass.md`

identified the source-audited Janus radiation factor

\[
V=\frac ba
\]

with the homogeneous minus normal descriptor factor `lambda` in the strict one-parent Hamiltonian pull-over.  That identification was attractive because it both collapsed the two radiation charges to the signed global source and made the conformal HDA structure functions coincide.

A direct rereading of the primary 2021 Janus paper shows that this identification is too strong and, in the source gauge, wrong.

The paper uses one **common chronological marker** `x^0` and writes both FLRW metrics with the same unit temporal coefficient,

\[
 ds_+^2=-(dx^0)^2+a^2d\Sigma_k^2,
\qquad
 ds_-^2=-(dx^0)^2+b^2d\Sigma_{\bar k}^2.
\]

At the same time `V` and `W` occur in the **cross-source pull-over factors** of the coupled field equations, and the radiation compatibility calculation gives `V=b/a`, `W=a/b`.

Therefore `V` is not published as a physical lapse ratio.  In the common-marker FLRW gauge the physical lapse ratio has unit magnitude.

This note corrects the Born--Janus interpretation and turns the radiation benchmark into a sharper test of the chain-rule source map `(Dg_-)^dagger T_-`.

---

## 1. Primary-source audit

The 2021 paper writes

\[
\boxed{
 ds_+^2=-(dx^0)^2+a^2(x^0)d\Sigma_k^2,
}
\]

\[
\boxed{
 ds_-^2=-(dx^0)^2+b^2(x^0)d\Sigma_{\bar k}^2.
}
\]

Status: `SOURCE_JANUS` (Petit--d'Agostini--Debergh 2021, eqs. 14a--14b).

Thus, in that displayed common chronological coordinate,

\[
\boxed{|N_-|/|N_+|=1.}
\]

Status: `PROVED_HERE` by direct ADM reading of the published metric ansatz.

The same paper writes the plus cross source schematically as

\[
\boxed{
\rho_+c^2
+V\frac{b^3}{a^3}\rho_-c^2
}
\]

and the analogous minus source with `W a^3/b^3`.

Status: `SOURCE_JANUS` (eqs. 18--21 in the 2021 preprint).

For radiation, compatibility plus generalized energy conservation gives

\[
\boxed{V=\frac ba,\qquad W=\frac ab.}
\]

Status: `SOURCE_JANUS` (eq. 40 / Appendix A in the 2021 preprint).

Therefore

\[
\boxed{
\texttt{REFUTED: }V_{Janus}\texttt{ is, as a source statement, the ratio of the physical FLRW lapses.}
}
\]

The paper instead uses equal lapse magnitudes while `V,W` multiply cross-source terms.

Status: `REFUTED` by direct source audit.

---

## 2. Correction of the preceding Born--Janus note

The preceding note proved the algebraic identity

\[
\lambda_w=\left(\frac ba\right)^{3w}
\]

as the unique factor which, **if inserted multiplying the minus own-sheet homogeneous scalar**, collapses two independent barotropic charges to the signed global charge.

That algebra remains correct.

Status: previous `PROVED_HERE` algebra.

What is corrected is its interpretation:

\[
\boxed{
\texttt{REFUTED: }\lambda_{descriptor}=V_{Janus}=b/a
\texttt{ follows from the published radiation geometry.}
}
\]

In the source common-time geometry the same-coordinate unit normals have equal lapse magnitude, so a same-vector ADM decomposition gives `|lambda_descriptor|=1` on that solution gauge, with any antichronous sign carried separately by the already declared orientation convention.

Status: `PROVED_HERE` under the same-vector descriptor interpretation used by the strict reference-leaf construction.

Consequently the radiation `O(E^2)` PASS of the preceding note must be **demoted** to:

\[
\boxed{
\texttt{CONJECTURE / conditional PASS:}
\text{ one-parent radiation matches through }O(E^2)
\text{ if a source-pullback factor }b/a\text{ is generated.}
}
\]

It is not yet a strict reference-leaf descriptor PASS.

---

## 3. Where the published factor actually sits

For equal physical lapse magnitudes, the ratio of four-volume densities on the two FLRW metrics is

\[
\boxed{
J_4
:=\frac{\sqrt{|g_-|}}{\sqrt{|g_+|}}
=\left(\frac ba\right)^3.
}
\]

Status: `PROVED_HERE`.

This explains the explicit `b^3/a^3` factor already present in the plus cross source.

The published equation contains one additional scalar `V`.  Therefore in the one-parent chain-rule language the FLRW `00` cross-source target has the structure

\[
\boxed{
J_4\,\Upsilon\,\rho_-
}
\]

with

\[
\boxed{
\Upsilon_{dust}=1,
\qquad
\Upsilon_{rad}=\frac ba.
}
\]

Status: `PROVED_HERE` as the source-matching dictionary; `V,W` themselves are `SOURCE_JANUS`.

The correct Born--Janus interpretation is therefore:

\[
\boxed{
\Upsilon
\text{ is a target scalar component of the stress/readout pullback }
(Dg_-)^\dagger T_-,
\text{ not automatically the physical lapse ratio.}
}
\]

Status: `CONJECTURE` as the proposed one-parent realization; it is precisely aligned with the project's standing chain-rule architecture.

---

## 4. General barotropic source-pullback target

For a constant-`w` own-sheet fluid,

\[
\rho_-b^{3(1+w)}=Q_-.
\]

Status: `KNOWN_THEOREM`.

The plus-measure cross density produced by a scalar stress-pullback factor `Upsilon_w` is

\[
J_4\Upsilon_w\rho_-
=\left(\frac ba\right)^3
\Upsilon_w
\frac{Q_-}{b^{3(1+w)}}.
\]

To make this equal to the plus-sheet scaling

\[
\frac{Q_-}{a^{3(1+w)}},
\]

one needs

\[
\boxed{
\Upsilon_w
=\left(\frac ba\right)^{3w}.
}
\]

Status: `PROVED_HERE` as a barotropic completion target.

Thus

\[
\boxed{
\Upsilon_0=1,
\qquad
\Upsilon_{1/3}=\frac ba.
}
\]

Status: `PROVED_HERE`.

Only the dust and radiation endpoints are directly source-audited Janus statements; the arbitrary-`w` interpolation is our completion formula.

Status: arbitrary-`w` interpolation `PROVED_HERE` algebraically but not `SOURCE_JANUS`.

---

## 5. Exact radiation mismatch if the only cross factor is the common-time descriptor

Assume the stricter subclass:

1. the plus parent FLRW scale is `a`;
2. the minus physical scale is `b`;
3. the source common-time physical lapse ratio has magnitude one;
4. the minus radiation block is standard own-sheet radiation;
5. no independent stress-pullback scalar `Upsilon` is present beyond the determinant ratio and same-vector descriptor.

Status: definition of the strict sub-class being tested.

With positive own-sheet radiation charges

\[
Q_+=\rho_+a^4,
\qquad
Q_-=-\rho_-b^4,
\]

the oriented homogeneous matter scalar is then

\[
\boxed{
C_{m,strict}^{rad}
=N\left(\frac{Q_+}{a}-\frac{Q_-}{b}\right).
}
\]

Status: `PROVED_HERE`.

The published plus radiation source, after using `V=b/a`, depends instead on

\[
\boxed{
C_{m,target}^{rad}
=N\frac{Q_+-Q_-}{a}
}
\]

up to the common fixed normalization.

Status: `PROVED_HERE` rewrite of the `SOURCE_JANUS` equations.

Their difference is

\[
\boxed{
\Delta C_m^{rad}
=NQ_-\left(\frac1a-\frac1b\right).
}
\]

Status: `PROVED_HERE`.

Therefore, for a genuinely populated negative radiation sector and unequal scale factors,

\[
\boxed{
\Delta C_m^{rad}\neq0.
}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED: the common-time same-vector descriptor factor alone reproduces the published finite-amplitude radiation cross source in the strict own-sheet scalar.}
}
\]

This is a precise homogeneous no-go for that **subclass**, not for the broader chain-rule one-parent program.

---

## 6. Why dust passed while radiation exposes the missing structure

For dust `w=0`,

\[
H_d=NQ,
\]

so the same calculation gives

\[
C_{m,strict}^{dust}=N(Q_+-Q_-)
\]

independently of `a,b`.

Status: previous/current `PROVED_HERE`.

Thus dust is blind to the distinction between:

- a descriptor/lapse pull-over;
- a genuine stress-covector/readout Jacobian;
- a separate barotropic volume response.

Status: `PROVED_HERE`.

Radiation is the first homogeneous benchmark that separates these structures.

Status: `PROVED_HERE`.

This explains why the dust `O(E^2)` PASS survives while the radiation calculation uncovers a missing chain-rule datum rather than confirming the descriptor identification.

---

## 7. Perturbative radiation witness

Let the two scale factors have the symmetric first-order physical response

\[
\log\frac ax=\epsilon r+O(\epsilon^2),
\qquad
\log\frac bx=-\epsilon r+O(\epsilon^2).
\]

Then

\[
\boxed{
\frac ba
=1-2\epsilon r+2\epsilon^2r^2+O(\epsilon^3)
}
\]

under the usual even-common / odd-relative parity.

Status: `PROVED_HERE`.

Hence the required radiation stress-pullback scalar is

\[
\boxed{
\Upsilon_{rad}
=1+\epsilon\upsilon_1+\epsilon^2\upsilon_2+\cdots,
\qquad
\upsilon_1=-2r,
\quad
\upsilon_2=2r^2
}
\]

for the symmetric representative.

Status: `PROVED_HERE`.

The numerical target `-2r` found in the previous note was therefore not useless; it was attached to the wrong object.  It belongs to the **stress-pullback/readout Jacobian**, not to the physical common-time lapse ratio.

Status: `PROVED_HERE` as the corrected interpretation.

---

## 8. Correct next reference-leaf test

The closure-independent reference-leaf section fixes the off-slice metric/readout differential by

\[
\boxed{
D\mathfrak s_0(F_S)
=DF_SH_0+K_0Q_0.
}
\]

Status: previous `PROVED_HERE`.

The correct radiation question is now not

\[
\ell_1^{ref}\stackrel?=-2r
\]

for the physical lapse descriptor.

That test is `REFUTED` as the correct source interpretation.

Instead extract from

\[
(Dg_-^{ref})^\dagger T_-
\]

the homogeneous `00` / scalar-constraint cross-source coefficient after the four-volume ratio is factored out:

\[
\boxed{
\Upsilon_{rad}^{ref}
:=J_4^{-1}
\left[
\text{homogeneous minus-to-plus scalar source coefficient}
\right].
}
\]

Status: definition.

The genuine first-order falsifier is

\[
\boxed{
\upsilon_1^{ref}
\stackrel?=-2r.
}
\]

Status: `OPEN` on the Born--Janus side; target `PROVED_HERE` from the source-audited radiation factor.

If the fixed reference-leaf chain rule gives this coefficient, the previously derived radiation `O(E^2)` common forcing is restored **without** misidentifying the physical lapse ratio.

Status: `PROVED_HERE` conditional logic.

If it gives `upsilon_1^{ref}=0` or another inequivalent value and no allowed constraint-representative change removes the mismatch, the strict no-independent-normal-jet class fails the published radiation benchmark.

Status: `PROVED_HERE` as falsification logic; actual coefficient remains `OPEN`.

---

## 9. Relation to the constraint-normal jet ambiguity

Earlier work proved that on-shell FLRW families do not determine an arbitrary off-shell constraint-normal metric/readout jet: adding a constraint-proportional term changes that normal derivative while leaving all on-shell histories unchanged.

Status: previous `PROVED_HERE`.

Therefore the published value `V=b/a` cannot simply be used to *define* an independent normal jet and then advertised as a prediction of the strict reference-leaf class.

Status: `PROVED_HERE` / project discipline.

The point of the next calculation is exactly to determine whether the **already fixed** reference-leaf extension produces the required `Upsilon` without adding a new free normal datum.

Status: `OPEN`.

If an independent constraint-normal jet must be introduced solely to set `Upsilon=b/a`, that is a genuine enlargement of the completion class and the mixed zero/nonzero scalar HDA must be recomputed.

Status: previous/current `PROVED_HERE` as the required consequence of enlarging the class.

---

## 10. Revised status of the homogeneous program

### Dust

The dust result is unchanged:

\[
\boxed{
\text{common-time one-parent dust matches through }O(E^2)
}
\]

in the declared homogeneous pressureless specialization.

Status: `PROVED_HERE`.

### Radiation

The statement is corrected to:

\[
\boxed{
\text{the ordinary one-parent gravitational second jet matches the Janus radiation target if the chain-rule stress pullback supplies }\Upsilon=b/a.
}
\]

Status: `PROVED_HERE` conditional algebra; generation of `Upsilon` by the strict reference-leaf readout is `OPEN`.

### Descriptor identification

\[
\boxed{
\texttt{REFUTED: }V=b/a\texttt{ is the published physical lapse ratio or is automatically the strict same-vector descriptor factor.}
}
\]

### New frontier

Compute

\[
\boxed{
\upsilon_1^{ref}
}
\]

from the adjoint chain rule of the fixed homogeneous reference-leaf readout, with **no independently inserted constraint-normal jet**, and compare it with

\[
\boxed{-2r.}
\]

---

## Claim-status summary

- `SOURCE_JANUS`: the 2021 FLRW ansatz uses one common chronological marker and unit temporal coefficients for both displayed metrics.
- `SOURCE_JANUS`: `V,W` are cross-source pull-over factors in the coupled field equations; radiation compatibility gives `V=b/a`, `W=a/b`.
- `REFUTED`: `V=b/a` is, as a statement of the published FLRW geometry, the ratio of physical lapse magnitudes.
- `REFUTED`: the previous identification `lambda_descriptor=V_Janus` is established by the source or by the strict reference-leaf geometry.
- `PROVED_HERE`: the four-volume ratio contributes `(b/a)^3`; the remaining radiation cross-source scalar target is `Upsilon=b/a`.
- `PROVED_HERE`: more generally a barotropic source-collapse target is `Upsilon_w=(b/a)^(3w)`; only dust/radiation endpoints are source-audited Janus cases.
- `PROVED_HERE`: if the only cross factor is the unit common-time same-vector descriptor, the strict radiation matter scalar differs from the source target by `N Q_- (1/a-1/b)`.
- `REFUTED`: that unit-descriptor-only subclass reproduces the generic finite-amplitude published radiation source for `Q_- != 0` and `a != b`.
- `PROVED_HERE`: the required first radiation stress-pullback coefficient is `upsilon_1=-2r` under symmetric first-order sheet parity.
- `OPEN`: compute `upsilon_1^ref` from `(Dg_-^ref)^dagger T_-` in the fixed reference-leaf class without adding a free constraint-normal readout jet.
- `CONJECTURE`: the strict one-parent chain-rule readout can generate the required source factor while retaining common physical lapse magnitude one.
