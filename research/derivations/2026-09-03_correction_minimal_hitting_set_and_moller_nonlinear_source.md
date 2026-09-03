# Correction: minimal hitting set and first nonlinear Moller source

**Date:** 2026-09-03

## Correction notice

This note corrects one conclusion of

`2026-09-03_minimal_separation_theorem_exact_janus_nonlinear_sources.md`.

That note correctly collected the local/HDA and FLRW no-go results, but its recommendation that **relaxing only A7** (exact historical nonlinear Janus source laws) is sufficient was too weak.

The reason is internal to the same proof: Sections 4–6 already establish a contradiction under A1–A6 for the **regular local/same-slice additive class**, before A7 is used.

Therefore:

\[
\boxed{
\texttt{REFUTED: relaxing only A7 is sufficient to restore a regular local/same-slice one-parent completion.}
}
\]

The corrected surviving route is the earlier history/two-boundary Moller branch, which relaxes the local/same-slice assumption. If that branch is retained, the exact historical **local** nonlinear source law must also cease to be imposed as a fundamental identity, because the nonlocal-history source operator cannot equal the local Janus multiplication operator on a source-rich off-shell space.

So the minimal viable route currently known requires **two coordinated relaxations**, not one:

\[
\boxed{
\text{(i) local/same-slice fundamental readout}
\quad\longrightarrow\quad
\text{history/two-boundary readout},
}
\]

and

\[
\boxed{
\text{(ii) exact historical nonlinear local source law}
\quad\longrightarrow\quad
\text{derived nonlinear source, Janus laws used as benchmarks}.
}
\]

Status of the logical correction: `PROVED_HERE`.

Status of the surviving Moller completion: `CONJECTURE` beyond the perturbative hard patch.

---

## 1. Assumption audit

Use the assumptions from the preceding separation note:

- `A1`: one gravitational phase space;
- `A2`: one parent Diff/HDA;
- `A3`: two matter-independent physical readouts;
- `A4`: two independent minimal/additive matter sectors;
- `A5`: regular local first-order / same-slice completion with pure-gravity zero-DOF auxiliaries;
- `A6`: source-rich matter;
- `A7`: exact historical nonlinear local Janus source laws.

The mixed-stress 2PM obstruction is already

\[
\boxed{A1+A2+A3+A4+A5+A6\;\Rightarrow\;\bot}
\]

within the tested regular same-slice class.

Status: `PROVED_HERE` by the previously established NG-055/NG-056 chain and the explicit one-pair Cartan/Holst reduction.

Therefore A7 is not part of the **minimal local contradiction set**.

Status: `PROVED_HERE`.

The finite-rank/locality history theorem gives a second implication:

\[
\boxed{
A1+A2+A3+A4+A6
+\text{genuinely nonlocal history readout}
+A7
\;\Rightarrow\;\bot
}
\]

for exact equality to the local Janus source operator on a dense/source-rich history space.

Status: `PROVED_HERE` under the source-richness assumption.

Thus keeping A1–A4 and A6 leaves the currently known route

\[
\boxed{
\neg A5\quad\text{and}\quad\neg A7.
}
\]

This is a logical hitting-set statement for the no-go family, not a proof that this route is dynamically complete.

Status: `PROVED_HERE` for the hitting-set logic; full theory `CONJECTURE`.

---

## 2. Return to the perturbative Moller branch

Work on the reduced physical hard quotient around the common vacuum.

Let the vacuum Einstein residual be

\[
\boxed{
E(h)=Dh+\frac12 B(h,h)+O(h^3),
}
\]

where

- `D` is the gauge-reduced Jacobi operator;
- `B` is the symmetric bilinear quadratic Einstein vertex.

Status: `KNOWN_THEOREM` for the perturbative expansion; notation fixed here.

Choose the time-symmetric/two-boundary inverse

\[
\boxed{
G_S=\frac12(G_R+G_A)
}
\]

on the hard zero-boundary subspace, so

\[
DG_S=G_SD=I
\]

there.

Status: `KNOWN_THEOREM` / boundary-domain assumption already used in the project.

The physical odd residual intertwining is

\[
\boxed{
E(\widehat J h)=-E(h).
}
\]

Status: `PROVED_HERE` as the selected hard quotient condition in the Moller construction.

---

## 3. Unique quadratic Moller term on the hard zero-boundary patch

Write

\[
\widehat J(h)=-h+j_2(h,h)+O(h^3).
\]

Substitute in the residual equation:

\[
E(\widehat Jh)
=-Dh+D j_2(h,h)+\frac12B(h,h)+O(h^3),
\]

whereas

\[
-E(h)
=-Dh-\frac12B(h,h)+O(h^3).
\]

Therefore

\[
\boxed{
D j_2(h,h)=-B(h,h).
}
\]

With the selected zero-boundary inverse,

\[
\boxed{
j_2(h,h)=-G_SB(h,h).
}
\]

Thus

\[
\boxed{
\widehat J(h)
=-h-G_SB(h,h)+O(h^3).
}
\]

Status: `PROVED_HERE` on the stated hard Moller patch.

This reproduces the previously logged D-070 result.

Define for brevity

\[
\boxed{A(x,y):=G_SB(x,y).}
\]

`A` is symmetric bilinear on the chosen quotient/domain.

---

## 4. Symmetric midpoint coordinate

The representation `g_+=h`, `g_-=\widehat J(h)` privileges the plus chart. Introduce instead the midpoint/relative coordinate

\[
\boxed{
u=h+\frac12A(h,h)+O(h^3).
}
\]

Invert to quadratic order:

\[
\boxed{
h=u-\frac12A(u,u)+O(u^3).
}
\]

Then

\[
\boxed{
g_+(u)=u-\frac12A(u,u)+O(u^3),}
\]

\[
\boxed{
g_-(u)=-u-\frac12A(u,u)+O(u^3).}
\]

Status: `PROVED_HERE` by direct substitution.

Hence the common/relative variables are

\[
\boxed{
C(u)=\frac{g_++g_-}{2}
=-\frac12A(u,u)+O(u^3),
}
\]

\[
\boxed{
R(u)=\frac{g_+-g_-}{2}
=u+O(u^3).
}
\]

Status: `PROVED_HERE`.

This is the clean symmetric form of the first nonlinear forced common correction in the Moller chart.

---

## 5. Exact first nonlinear readout Jacobians

Because `A` is symmetric bilinear,

\[
Dg_+(u)[k]
=k-A(u,k)+O(u^2k),
\]

\[
Dg_-(u)[k]
=-k-A(u,k)+O(u^2k).
\]

Status: `PROVED_HERE`.

Define

\[
A_u:k\mapsto A(u,k)=G_SB(u,k).
\]

Then

\[
\boxed{
Dg_+=I-A_u+O(u^2),
}
\]

\[
\boxed{
Dg_-=-I-A_u+O(u^2).
}
\]

Status: `PROVED_HERE`.

Notice the crucial structure:

- the relative/odd linear pieces have opposite signs;
- the first common nonlinear Jacobian correction has the **same** sign in both readouts.

---

## 6. First nonlinear parent matter source

Let `Pi_+` and `Pi_-` denote the metric stress covectors of the two matter sectors, evaluated at fixed matter variables for the readout-Jacobian calculation.

The parent source is

\[
\boxed{
\mathcal J_u
=(Dg_+)^\dagger\Pi_+
+(Dg_-)^\dagger\Pi_-.
}
\]

Therefore

\[
\boxed{
\mathcal J_u
=\Pi_+-\Pi_-
-A_u^\dagger(\Pi_++\Pi_-)
+O(u^2\Pi).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

If the selected pairing makes `G_S` self-adjoint, then

\[
\boxed{
A_u^\dagger
=B_u^\dagger G_S,
}
\]

where `B_u:k\mapsto B(u,k)`, and hence

\[
\boxed{
\mathcal J_u
=\Pi_+-\Pi_-
-B_u^\dagger G_S(\Pi_++\Pi_-)
+O(u^2\Pi).
}
\]

Status: `PROVED_HERE` on the self-adjoint hard two-boundary domain.

This is the first nonlinear cross-source coefficient actually **derived** by the surviving perturbative architecture rather than imposed from the historical Janus equations.

---

## 7. Difference at linear order, sum at first nonlinear order

Introduce

\[
\Pi_D:=\Pi_+-\Pi_-,
\qquad
\Pi_S:=\Pi_++\Pi_-.
\]

Then

\[
\boxed{
\mathcal J_u
=\Pi_D-A_u^\dagger\Pi_S+O(u^2\Pi).
}
\]

Status: `PROVED_HERE`.

This makes precise the pattern already seen in the neutral-pair hard Hessian calculations:

\[
\boxed{
\text{linear/background source} \sim \text{difference},
}
\]

\[
\boxed{
\text{first nonlinear common reaction} \sim \text{sum}.
}
\]

The second statement is not an extra postulate: it follows from the symmetric common quadratic readout forced by the Moller residual equation.

Status: `PROVED_HERE` on the hard patch.

---

## 8. Sheet-exchange grading check

Under the symmetric sheet exchange

\[
\boxed{
u\mapsto-u,
\qquad
\Pi_+\leftrightarrow\Pi_-,
}
\]

we have

\[
\Pi_D\mapsto-\Pi_D,
\qquad
\Pi_S\mapsto\Pi_S.
\]

Since `A_u` is linear in `u`,

\[
A_{-u}=-A_u.
\]

Therefore

\[
\boxed{
\mathcal J_u\mapsto-\mathcal J_u
}
\]

through the displayed order.

Status: `PROVED_HERE`.

Thus the nonlinear source respects the intended odd physical sheet grading even though it contains a common/even metric correction.

---

## 9. Gauge warning

The formula above is a reduced hard-physical formula. On the full covariant field space, gauge directions must be even between the two readouts; one cannot extend `Dg_-=-Dg_+` to pure Diff directions.

Status: `PROVED_HERE` from the earlier gauge-fiber no-go.

Therefore the symmetric Moller formula must be interpreted either

- on the reduced quotient, or
- after adding the previously constructed gauge/frame lift.

It is not a claim of a local spacetime tensor antipode.

---

## 10. Matter-response/seagull completion

The source formula in Section 6 holds at fixed matter covectors `Pi_sigma` and isolates the readout-Jacobian contribution.

For dynamical matter, `Pi_sigma` themselves vary with the physical metrics and matter solutions. At the same perturbative order the complete Ward-consistent source includes the usual metric seagulls and matter response terms.

Status: `KNOWN_THEOREM`.

Therefore

\[
\boxed{
- A_u^\dagger\Pi_S
}
\]

is the universal **gravitational readout contribution**, not by itself the full nonlinear matter correction.

Status: `PROVED_HERE` as a bookkeeping distinction.

The previously derived full-KG Schur complement is the appropriate example of this completion.

---

## 11. Comparison with historical Janus nonlinear source factors

The 2021 Janus radiative-era paper treats the cross-sources as local in the FLRW time and derives compatibility factors. In the matter era it gives `V=W=1`; in the radiation compatibility calculation it gives a scale-factor ratio, with the main compatibility formula displayed as

\[
\boxed{V=b/a=1/W}
\]

in the corresponding section.

Status: `SOURCE_JANUS`.

The Moller-derived correction

\[
\boxed{-B_u^\dagger G_S\Pi_S}
\]

is instead a Green-operator/history term on the hard sector.

Status: `PROVED_HERE`.

Consequently it is not the same operator class as a universal pointwise multiplication factor `V(a,b)` on an off-shell source-rich history space.

Status: `PROVED_HERE` from the earlier locality-kernel lemma.

This does **not** prove numerical disagreement on a selected FLRW solution, because the homogeneous zero mode is not in the hard inverse domain used here. It proves only that the historical local factor cannot be imposed as an exact off-shell identity of the hard Moller variational source.

Status: `PROVED_HERE`.

---

## 12. Why FLRW cannot yet be read off from the hard formula

The hard construction uses an inverse `G_S` of the gauge-reduced Jacobi operator with a zero-boundary prescription.

The homogeneous FLRW mode is a Coulomb/zero-mode sector, precisely where the hard inverse and hard scattering boundary conditions are not automatically valid.

Status: `PROVED_HERE` as a domain statement of the construction.

Therefore substituting a homogeneous scale factor directly into

\[
G_SB(u,u)
\]

without constructing the zero-mode Green/boundary problem would be invalid.

Status:

\[
\boxed{\texttt{REFUTED: naive direct hard-to-FLRW substitution}.}
\]

The cosmological coefficient remains an open zero-mode calculation.

---

## 13. Corrected minimal architecture

The currently least-damaged architecture is therefore

\[
\boxed{
\text{ONE gravitational phase space}
+\text{ONE parent Diff/Lorentz}
+\text{TWO independent matter sectors}
+\text{TWO physical readouts}
}
\]

with

\[
\boxed{
\text{hard nonlinear readout = history/two-boundary Moller-type},
}
\]

and

\[
\boxed{
\text{historical nonlinear Janus source laws = benchmarks, not imposed fundamental identities}.
}
\]

Status: `CONJECTURE` as a full completion.

The derived hard source begins

\[
\boxed{
\mathcal J
=\Pi_+-\Pi_-
-B_u^\dagger G_S(\Pi_++\Pi_-)
+\cdots.
}
\]

Status: `PROVED_HERE` on the perturbative hard quotient.

---

## 14. Minimal hitting sets of the current no-go family

Within the tested classes, the main alternatives are now:

### Route H — history route

Keep A1–A4 and A6; relax local/same-slice A5 and exact-local-source A7.

This is the present Moller candidate.

Status: `CONJECTURE` beyond the hard perturbative patch.

### Route M — matter-coupled route

Keep local first-order structure, but relax A3/A4 by allowing matter-dependent readouts or non-additive matter constraints.

This must accept induced matter cross interactions and requires a new equivalence/geodesic analysis.

Status: `CONJECTURE`.

### Route 2G — second-gravity route

Relax A1 and return to genuine bigravity/two-spin-2 dynamics.

The naive opposite-kinetic and two-EH versions are already `REFUTED`; a healthy genuine bigravity construction would no longer be the minimal one-graviton Born-Janus program.

Status: not pursued.

### Route S — singular constraint route

Relax regularity in A5 and search for a degenerate constraint conversion/emergent gauge symmetry.

Status: `CONJECTURE`, high strong-coupling risk.

Thus the history route is still the closest to the original project objective, but **only after the correction that it cannot simultaneously preserve the exact historical local nonlinear source prescription**.

---

## 15. New frontier

The next decisive calculation is no longer “construct the most general local parent scalar”: the regular local additive class has already been closed under the tested assumptions.

The next frontier is the **zero-mode completion of the Moller branch**:

1. construct a covariant/reparametrization-invariant homogeneous two-boundary Green problem for the FLRW zero mode;
2. derive the analogue of

\[
A=G_SB
\]

for that constrained zero mode without importing the hard inverse;
3. compute the resulting first nonlinear homogeneous source coefficient;
4. compare it with the published dust/radiation compatibility factors, without imposing them;
5. test whether one common boundary prescription works through the dust/radiation transition.

This is the clean constructive fork left by the current no-go map.