# Radiation split-sensitive `m_2` no-go, source-audit correction, and Bianchi selector

**Date:** 2026-09-09

## Purpose

The previous two radiation notes first identified the Janus factor `V=b/a` with a relative lapse/descriptor factor, then corrected that interpretation after re-reading the 2021 source: the published FLRW metrics use one common chronological marker and equal temporal metric coefficients, while `V,W` multiply the **cross sources**.

This pass does the next decisive calculation.

It shows that the current strict homogeneous canonical scalar

\[
C_*^{hom}
=C_G+C_+^m+\widehat C_-^m
\]

with

- one parent FLRW gravitational pair,
- two independent minimally coupled own-sheet fluids,
- common-time physical lapse magnitude,
- same-vector homogeneous descriptor magnitude equal to one,
- configuration-only physical scale readouts with odd first tangent,
- no extra source-pullback scalar,

**fails the published radiation benchmark already at the second source order whenever both radiation sectors are populated.**

The failure is split-sensitive: the strict scalar depends on the separate charge magnitudes `Q_+` and `Q_-`, while the source-audited Janus equations depend only on the signed global charge `E=Q_+-Q_-`.

The mismatch cannot be repaired by the common synchronization mode or by the second metric readout jet, because it appears one order earlier in the matter block.

The exact missing first source-pullback coefficient is

\[
\boxed{\upsilon_1=-2r}
\]

for radiation.

A separate positive result is also proved: **within the homogeneous EOS-preserving perfect-fluid cross-source ansatz**, Diff/Bianchi conservation fixes uniquely

\[
\boxed{\Upsilon_w=(b/a)^{3w}},
\]

so the desired radiation coefficient follows automatically once the chain-rule pullback is known to preserve the perfect-fluid EOS shape.  This is not a claim that Bianchi determines a general interaction tensor; it is a one-function FLRW selector inside a predeclared ansatz.

The minimal frontier is therefore sharpened to:

> derive the missing scalar from the gravitational readout chain rule itself, or prove that the fixed reference-leaf canonical class cannot do so without an independent normal/source jet.

---

## 1. Primary-source audit: main text versus Appendix A

The 2021 HAL preprint writes the two FLRW metrics using a common chronological marker `x^0`:

\[
 ds_+^2=-(dx^0)^2+a^2(x^0)d\Sigma_k^2,
\qquad
 ds_-^2=-(dx^0)^2+b^2(x^0)d\Sigma_{\bar k}^2.
\]

Status: `SOURCE_JANUS` (Eqs. 14a--14b).

The cross-source Friedmann equations contain

\[
\rho_+ +V\frac{b^3}{a^3}\rho_-
\]

on the plus side and

\[
\rho_- +W\frac{a^3}{b^3}\rho_+
\]

on the minus side.

Status: `SOURCE_JANUS` (Eqs. 18--21).

The main radiation section states

\[
\boxed{V=\frac ba,\qquad W=\frac ab.}
\]

Status: `SOURCE_JANUS` (Eq. 40).

However Appendix A of the same preprint prints the reversed assignment

\[
V=\frac ab,
\qquad
W=\frac ba.
\]

Status: `SOURCE_JANUS` as a literal printed statement (Eq. A16).

These two source statements are inconsistent.

Status: `PROVED_HERE` by direct comparison of the printed equations.

---

## 2. Direct compatibility resolves the source typo

For a common constant equation of state

\[
p=w\rho,
\]

define the effective plus cross density

\[
\boxed{
X_+
:=\rho_+ +V\frac{b^3}{a^3}\rho_-.
}
\]

The source compatibility equation is the standard FLRW continuity equation for this effective source,

\[
\boxed{
\dot X_+ +3(1+w)H_a X_+=0.
}
\]

Status: `PROVED_HERE` by rewriting the published Eq. 23 with `p=w rho`.

For radiation, `w=1/3`, so

\[
\boxed{\frac{d}{dt}(a^4X_+)=0.}
\]

The same paper imposes the generalized radiation conservation law

\[
\boxed{
E=\rho_+a^4+\rho_-b^4=\mathrm{const}.
}
\]

Status: `SOURCE_JANUS`.

But

\[
a^4X_+
=\rho_+a^4+V\,a b^3\rho_-.
\]

For this to equal the displayed `E` for independent sector densities, one must have

\[
Vab^3=b^4,
\]

hence

\[
\boxed{V=b/a.}
\]

Status: `PROVED_HERE`.

The minus equation similarly gives

\[
\boxed{W=a/b.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: Appendix A Eq. A16 is the correct radiation compatibility assignment.}
}
\]

The main-text Eq. 40 is the algebraically compatible one.

This source typo should be remembered whenever the 2021 paper is cited.

---

## 3. Radiation charges and strict common-time own-sheet scalar

Use positive own-sheet conserved radiation charge magnitudes

\[
Q_+>0,
\qquad
Q_->0,
\]

with

\[
\rho_+a^4=Q_+,
\qquad
-\rho_-b^4=Q_-
\]

in the signed Janus density convention.

Status: `KNOWN_THEOREM` for own-sheet radiation conservation plus `PROVED_HERE` for the positive-magnitude sign dictionary.

The signed global Janus radiation charge is

\[
\boxed{E=Q_+-Q_-.}
\]

Status: `PROVED_HERE` dictionary.

For a standard homogeneous radiation block,

\[
H_r[N]=N\frac{Q}{a}.
\]

Status: `KNOWN_THEOREM` / standard homogeneous radiation Hamiltonian.

In the source common-time gauge the physical lapse magnitudes are equal.  Factoring the already-declared antichronous orientation into the hatted minus block, the strict homogeneous matter scalar therefore reads

\[
\boxed{
C_{m,strict}^{rad}[N]
=N\left(\frac{Q_+}{a}-\frac{Q_-}{b}\right).
}
\]

Status: `PROVED_HERE` for the current strict common-time canonical subclass.

The published plus Friedmann source, using `V=b/a`, instead reduces to

\[
\boxed{
C_{m,Janus}^{rad}[N]
=N\frac{Q_+-Q_-}{a}
=N\frac{E}{a}
}
\]

up to the already-fixed overall gravitational normalization.

Status: `PROVED_HERE` rewrite of the `SOURCE_JANUS` equations.

Thus at finite amplitude

\[
\boxed{
C_{m,strict}^{rad}-C_{m,Janus}^{rad}
=NQ_-\left(\frac1a-\frac1b\right).
}
\]

Status: `PROVED_HERE`.

This already proves a finite-amplitude mismatch whenever

\[
Q_-\neq0,
\qquad
a\neq b.
\]

Status: `PROVED_HERE`.

---

## 4. Second-order perturbative witness around common Milne

Scale both own-sheet radiation charges with one small bookkeeping parameter,

\[
Q_+=\varepsilon A,
\qquad
Q_-=\varepsilon B,
\]

with fixed `A,B` and nonzero signed difference

\[
A-B\neq0.
\]

Status: perturbative definition.

Use the already-established odd-first/common-even sheet parity,

\[
\log\frac ax
=\varepsilon r+\varepsilon^2S+O(\varepsilon^3),
\]

\[
\log\frac bx
=-\varepsilon r+\varepsilon^2S+O(\varepsilon^3).
\]

Status: previous `PROVED_HERE` parity structure.

Then

\[
\frac1a
=\frac1x\left[1-\varepsilon r
+\varepsilon^2\left(\frac12r^2-S\right)
+O(\varepsilon^3)\right],
\]

\[
\frac1b
=\frac1x\left[1+\varepsilon r
+\varepsilon^2\left(\frac12r^2-S\right)
+O(\varepsilon^3)\right].
\]

Status: `PROVED_HERE`.

Therefore the strict matter scalar is

\[
\boxed{
C_{m,strict}^{rad}
=\frac{N\varepsilon}{x}(A-B)
-\frac{N\varepsilon^2}{x}r(A+B)
+O(\varepsilon^3).
}
\]

Status: `PROVED_HERE`.

The source-audited Janus target is

\[
\boxed{
C_{m,Janus}^{rad}
=\frac{N\varepsilon}{x}(A-B)
-\frac{N\varepsilon^2}{x}r(A-B)
+O(\varepsilon^3).
}
\]

Status: `PROVED_HERE`.

Subtracting,

\[
\boxed{
\Delta C_m^{(2)}
:=C_{m,strict}^{(2)}-C_{m,Janus}^{(2)}
=-\frac{2N}{x}B r.
}
\]

Status: `PROVED_HERE`.

Hence the strict common-time scalar is sensitive to the **charge split** `A+B`, whereas the Janus target depends only on `A-B`.

Status: `PROVED_HERE`.

---

## 5. This is a genuine second-order source mismatch

The first-order source normalization depends only on

\[
A-B.
\]

Therefore all linear dust/radiation sign tests remain blind to the mismatch.

Status: `PROVED_HERE`.

At second order, however,

\[
\Delta C_m^{(2)}\propto Br
\]

is nonzero on a generic first-order solution with populated minus radiation.

Status: `PROVED_HERE`.

In the normalized notation

\[
\mathfrak C_m
=\varepsilon m_1+\varepsilon^2m_2+\cdots,
\]

the mismatch has the form

\[
\boxed{
\Delta m_2=-2\mu(T)Br
}
\]

for the common fixed background normalization `mu(T)`.

Status: `PROVED_HERE`.

Because this remains nonzero after imposing the first-order scalar constraint, it is not an element of the first-order constraint ideal in the generic populated-minus witness:

\[
\boxed{[\Delta m_2]\neq0.}
\]

Status: `PROVED_HERE` on the generic witness `B r != 0`.

Thus changing the scalar-constraint representative cannot remove it.

Status: `PROVED_HERE`.

---

## 6. The second metric jet cannot repair this mismatch

The common second metric coefficient `S` first enters `1/a` and `1/b` at order `epsilon^2`.

But every radiation charge already carries one factor `epsilon`.

Therefore the contribution of `S` to the matter scalar begins only at

\[
\boxed{O(\varepsilon^3).}
\]

Status: `PROVED_HERE` by the explicit expansions in Section 4.

Consequently

\[
\boxed{
\texttt{REFUTED: the forced/common second metric readout jet can repair the strict radiation source mismatch at }O(\varepsilon^2).
}
\]

No choice of the already-present common synchronization mode can repair it either, because the mismatch changes the source forcing itself rather than adding a homogeneous solution of the common metric equation.

Status: `PROVED_HERE`.

This is important: the radiation problem is a **first source-Jacobian problem**, not another common second-metric-jet problem.

---

## 7. Exact missing source-pullback coefficient

Introduce a scalar source-pullback factor multiplying the oriented minus radiation block,

\[
\boxed{
\Upsilon
=1+\varepsilon\upsilon_1+O(\varepsilon^2),
}
\]

so that

\[
C_m^{rad}
=N\left(\frac{Q_+}{a}
-\Upsilon\frac{Q_-}{b}\right).
\]

Status: definition of the minimal homogeneous chain-rule repair target; not yet an independent new field.

Expansion gives

\[
C_m^{(2)}
=-\frac{N}{x}\left[r(A+B)+B\upsilon_1\right].
\]

Status: `PROVED_HERE`.

Matching the source target coefficient

\[
-\frac{N}{x}r(A-B)
\]

for generic `B != 0` requires uniquely

\[
\boxed{
\upsilon_1=-2r.
}
\]

Status: `PROVED_HERE`.

Equivalently, the finite-amplitude target is

\[
\boxed{
\Upsilon_{rad}=\frac ba.
}
\]

Status: `PROVED_HERE` as the source-matching scalar, equal to the main-text `SOURCE_JANUS` factor `V`.

This is the same numerical target obtained in the preceding note, now derived from the exact split-sensitive second-order witness.

---

## 8. Bianchi selector inside an EOS-preserving FLRW ansatz

Do **not** claim that Bianchi determines a generic interaction tensor.  Earlier work proved that it does not.

Status: previous `REFUTED` uniqueness claim.

Now restrict explicitly to the homogeneous isotropic ansatz in which the pulled-over minus perfect fluid retains the same constant equation-of-state ratio `w` and differs only by one scalar multiplier `Upsilon_w` after the four-volume factor is extracted.

Status: declared restricted ansatz.

The four-volume ratio is

\[
\boxed{
J_4=\left(\frac ba\right)^3.
}
\]

Status: `PROVED_HERE` in the common-time FLRW gauge.

The effective plus cross density is therefore

\[
\rho_X
=J_4\Upsilon_w\rho_-.
\]

Own-sheet conservation gives

\[
\boxed{
\rho_-b^{3(1+w)}=Q_-.
}
\]

Status: `KNOWN_THEOREM`.

Hence

\[
\rho_X
=Q_-\,a^{-3}b^{-3w}\Upsilon_w.
\]

Status: `PROVED_HERE`.

If the cross source is separately conserved with respect to the plus FLRW connection and retains `p_X=w rho_X`, then

\[
\dot\rho_X+3(1+w)H_a\rho_X=0.
\]

Status: `KNOWN_THEOREM` / FLRW conservation equation under the declared ansatz.

Taking a logarithmic derivative gives

\[
\frac{\dot\Upsilon_w}{\Upsilon_w}
=3w(H_b-H_a).
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\Upsilon_w
=C\left(\frac ba\right)^{3w}.
}
\]

Status: `PROVED_HERE`.

Normalizing at the common point `a=b` to recover the already-proved linear source coefficient fixes `C=1`:

\[
\boxed{
\Upsilon_w
=\left(\frac ba\right)^{3w}.
}
\]

Status: `PROVED_HERE` **within the EOS-preserving homogeneous scalar-pullback ansatz**.

Thus

\[
\boxed{
\Upsilon_{dust}=1,
\qquad
\Upsilon_{rad}=b/a.
}
\]

Status: `PROVED_HERE`, matching the source-audited Janus endpoints.

This is a restricted selector, not a resurrection of the refuted claim that Bianchi fixes a general 10-component interaction tensor.

---

## 9. First perturbative coefficient from the Bianchi selector

For the sheet-parity expansion

\[
\log(a/x)=\varepsilon r+O(\varepsilon^2),
\qquad
\log(b/x)=-\varepsilon r+O(\varepsilon^2),
\]

one has

\[
\log\frac ba=-2\varepsilon r+O(\varepsilon^3).
\]

Status: `PROVED_HERE`.

Therefore

\[
\Upsilon_w
=1-6w\varepsilon r+O(\varepsilon^2),
\]

and

\[
\boxed{
\upsilon_1=-6wr.
}
\]

Status: `PROVED_HERE` in the restricted Bianchi ansatz.

For radiation,

\[
\boxed{
\upsilon_1^{rad}=-2r,
}
\]

exactly the coefficient independently required by Section 7.

Status: `PROVED_HERE`.

Thus the coefficient itself is no longer mysterious: **if** the reference-leaf chain-rule cross source stays inside the EOS-preserving scalar-multiple FLRW class, Diff/Bianchi forces the desired value.

Status: `PROVED_HERE` conditional implication.

---

## 10. Relation to the earlier `Z_w` no-go

An earlier reciprocal-metric subclass used a built-in metric transport factor `Omega=b/a` and found that the additional missing compensator was

\[
Z_w=\Omega^{3w-1}.
\]

Status: previous `PROVED_HERE`.

The present total source-pullback scalar is

\[
\Upsilon_w=\Omega^{3w}.
\]

Therefore

\[
\boxed{
\Upsilon_w=\Omega\,Z_w.
}
\]

Status: `PROVED_HERE`.

There is no contradiction.  The old `Z_w` was the **residual** factor after a particular reciprocal metric/lapse transport had already supplied one power of `Omega`; the present `Upsilon_w` is the full Janus scalar factor beyond the four-volume determinant in the source common-time gauge.

---

## 11. No harmless matter-side repair

The previous Brown/Taub/Schutz analysis proved that an invertible matter-variable relabeling or conserved-current pull-over cannot generate the missing time-dependent barotropic factor while leaving own-sheet matter dynamics exactly minimal.

Status: previous `PROVED_HERE` / `REFUTED` harmless-current-repair route.

Therefore the new radiation mismatch cannot be repaired by simply redefining the independent minus-fluid variables.

Status: `PROVED_HERE` from the earlier theorem.

The surviving route remains the project's preferred one:

\[
\boxed{
\text{generate }\Upsilon
\text{ from the gravitational readout/descriptor chain rule itself.}
}
\]

Status: `CONJECTURE` as a completion route.

---

## 12. Precise no-go for the current strict homogeneous scalar subclass

Under all of the following assumptions:

1. one parent FLRW gravitational pair;
2. two independent minimally coupled own-sheet radiation sectors;
3. common-time physical lapse magnitude as in the source-audited FLRW metrics;
4. same-vector homogeneous descriptor with no first relative magnitude factor;
5. physical scale readouts have the established odd first tangent;
6. no independent cross-matter action;
7. no additional gravitational source-pullback scalar beyond direct substitution of the own-sheet matter Hamiltonians;

one obtains the nonzero generic witness

\[
\boxed{
\Delta C_m^{(2)}=-\frac{2N}{x}Br.
}
\]

Hence

\[
\boxed{
\texttt{REFUTED: this strict common-time direct-substitution scalar reproduces the published two-population radiation Janus branch through }O(\varepsilon^2).
}
\]

Status: `REFUTED` for the declared subclass.

This does **not** refute the broader one-phase-space / two-induced-metric architecture.

---

## 13. Minimal hypothesis that must change

The no-go can be escaped only by changing at least one assumption used in Section 12.

The least disruptive option consistent with the project architecture is:

\[
\boxed{
(Dg_-)^\dagger T_-
\text{ must contain a nontrivial homogeneous source Jacobian }\Upsilon
\text{ not captured by direct own-sheet Hamiltonian substitution.}
}
\]

Status: `PROVED_HERE` as the minimal logical escape within independent own-sheet matter.

At first radiation order it must satisfy

\[
\boxed{\upsilon_1=-2r.}
\]

Status: `PROVED_HERE`.

Possible realizations still `OPEN`:

- off-shell lapse--spatial mixing in a richer covariant metric readout;
- dependence on the already-existing canonical momentum/extrinsic curvature;
- a reference-clock/history/boundary-dependent gravitational reconstruction;
- an extended Legendre map whose reduced canonical scalar is not the naive direct sum of substituted matter Hamiltonians.

An independent ad hoc matter factor is disfavored by the prior matter-minimality no-go.

---

## 14. Revised immediate frontier

The previous question

\[
\upsilon_1^{ref}\stackrel?=-2r
\]

can now be split into two sharper tests.

### P0-R1 -- EOS-shape test

Compute the homogeneous chain-rule cross source generated by the **already fixed** reference-leaf readout and ask whether it has the Janus perfect-fluid form

\[
\boxed{p_X=w\rho_X}
\]

with one scalar multiplier after determinant transport.

Status: `OPEN`.

If yes, the Bianchi selector above forces

\[
\upsilon_1^{ref}=-6wr,
\]

so radiation automatically gives `-2r`.

Status: `PROVED_HERE` conditional implication.

### P0-R2 -- canonical-realization test

Determine whether the nontrivial scalar source Jacobian can arise from the fixed one-parent gravitational readout/Legendre structure **without** introducing an independent constraint-normal datum or an extra canonical pair.

Status: `OPEN`.

If the only way to obtain it is to insert a free normal/source jet, the strict reference-leaf class must be enlarged and the mixed zero/nonzero HDA, constraint rank and minimality tests repeated.

Status: `PROVED_HERE` as project logic.

---

## Claim-status summary

- `SOURCE_JANUS`: Eqs. 14a--14b use a common chronological marker with equal temporal metric coefficients.
- `SOURCE_JANUS`: Eqs. 18--21 contain cross-source factors `V b^3/a^3` and `W a^3/b^3`.
- `SOURCE_JANUS`: main Eq. 40 states `V=b/a`, `W=a/b` for radiation.
- `SOURCE_JANUS`: Appendix A Eq. A16 prints the reversed assignment.
- `PROVED_HERE`: the two printed assignments are inconsistent.
- `PROVED_HERE`: direct substitution into the published continuity equations plus the displayed conserved radiation energy requires `V=b/a`, `W=a/b`.
- `REFUTED`: Appendix A A16 is the correct compatibility assignment.
- `PROVED_HERE`: strict common-time own-sheet radiation gives `Q_+/a-Q_-/b`, whereas the source target is `(Q_+-Q_-)/a`.
- `PROVED_HERE`: around common Milne the generic second-order difference is `Delta C_m^(2)=-(2N/x) B r`.
- `PROVED_HERE`: this mismatch is nonzero on the first-order shell for populated minus radiation and is not removable by a constraint representative.
- `REFUTED`: the second/common metric readout jet can repair this `O(epsilon^2)` source mismatch.
- `PROVED_HERE`: the unique first scalar source-pullback repair is `upsilon_1=-2r`, equivalently `Upsilon_rad=b/a`.
- `PROVED_HERE`: within an EOS-preserving homogeneous perfect-fluid cross-source ansatz, Bianchi plus own-sheet conservation fixes `Upsilon_w=(b/a)^(3w)` and `upsilon_1=-6wr`.
- `REFUTED`: the current strict common-time direct-substitution radiation scalar reproduces the generic two-population Janus radiation branch through second order.
- `CONJECTURE`: a richer gravitational readout/Legendre chain rule generates the required source Jacobian without extra gravitational DOF.
- `OPEN`: EOS-shape test and canonical realization of the source Jacobian in the fixed reference-leaf class.
