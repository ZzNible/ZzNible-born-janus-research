# Cross-sheet KG determinant no-go for rank-two phase-space readouts

**Date:** 2026-09-08

## Purpose

The previous passes found the following homogeneous tension:

- a universal configuration-only one-coordinate readout cannot reproduce the full finite-amplitude Janus dust/radiation family;
- one canonical pair with phase-space readouts can reconstruct the desired reduced dust flows exactly;
- an exact zero-mode momentum lift is smoothing in the UV but a naive field-theory lift creates nonlocal scalar-algebra terms.

This note tests the phase-space escape directly against the strict two-own-sheet matter architecture.

The result is a sharp local no-go.

> With one gravitational canonical pair, two independent minimally coupled canonical KG sectors, one geometric/matter-independent lapse pull-over on the normalized reference slice, and no direct cross-matter term, first-class scalar closure for arbitrary KG polarizations forces the two homogeneous scale-factor readouts to Poisson-commute.  In a two-dimensional canonical phase space this means their Jacobian has rank at most one.

Therefore the **rank-two phase-space readout that was needed to evade the configuration-only homogeneous obstruction is incompatible with the strict additive two-KG parent class**.

The proof uses only two elementary KG snapshots and is insensitive to the detailed pure-gravity Hamiltonian.  It is stronger than the preceding toy `lapse-average` defect because it isolates a mixed plus-times-minus matter degree that no pure-gravity or same-sheet term can cancel.

This does not yet refute every possible one-parent Janus completion: a rank-one synchronization-selected subfamily, matter-dependent descriptors/direct cross-matter terms, or extra gravitational phase-space dimension remain logical escapes.  The latter options violate major current design principles and must be treated explicitly rather than silently.

---

## 1. Assumptions of the theorem

Work on a compact regular gauge slice and isolate one homogeneous/global gravitational canonical pair

\[
\boxed{\{Q,P\}=1.}
\]

Let the two positive homogeneous physical scale-factor readouts be

\[
\boxed{a=a(Q,P)>0,\qquad b=b(Q,P)>0.}
\]

Status: construction.

Their physical readout Jacobian is

\[
\boxed{J_{ab}:=\{a,b\}=a_Qb_P-a_Pb_Q.}
\]

Status: `PROVED_HERE` / definition in a two-dimensional symplectic chart.

Assume:

1. one pure gravitational scalar block `C_G` with no direct dependence on either matter canonical sector;
2. two independent canonical KG sectors `(phi_+,pi_+)`, `(phi_-,pi_-)`;
3. each KG sector is minimally coupled to its own spatial metric scale factor;
4. on the normalized reference slice, the minus normal descriptor differs by one **geometric, matter-independent** nonzero lapse factor
   \[
   \boxed{\lambda=\lambda(Q,P)\ne0,}
   \]
   common to the whole minus matter Hamiltonian;
5. the normalized FP gauge coordinate and its spatial gradient vanish on the slice, so the shift and explicit `T` pieces of the descriptor vanish there;
6. `Q,P` are horizontal/reduced coordinates on that slice, hence tangential derivatives of the gauge coordinate `T|_S=0` vanish;
7. no direct cross-matter Hamiltonian density is added.

Statuses: assumptions matching the current strict one-parent/reference-leaf class at the physical slice.

The orientation sign of the hatted minus sector may be `+/-1`; it will multiply the witness but cannot make a nonzero coefficient vanish.

---

## 2. Canonical KG Hamiltonian on an FLRW spatial metric

For

\[
q_{ij}=a^2\gamma_{ij}
\]

in three spatial dimensions, the canonical KG scalar density with unit reference coordinate volume is

\[
\boxed{
\mathcal H_{KG}(a)
=\frac12a^{-3}\pi_\phi^2
+\frac12a\,\gamma^{ij}\partial_i\phi\partial_j\phi
+a^3V(\phi).
}
\]

Status: `KNOWN_THEOREM` / standard ADM canonical scalar Hamiltonian specialized to a conformal homogeneous metric.

Thus the plus and oriented minus blocks on the normalized slice have the schematic form

\[
\boxed{
H_+[N]
=\frac12a^{-3}K_+[N]
+\frac12aG_+[N]
+a^3U_+[N],
}
\]

\[
\boxed{
\widehat H_-[N]
=\epsilon_-\lambda\left[
\frac12b^{-3}K_-[N]
+\frac12bG_-[N]
+b^3U_-[N]
\right],
}
\]

where

\[
K_\pm[N]:=\int N\pi_\pm^2,
\]

\[
G_\pm[N]:=\int N\,\gamma^{ij}\partial_i\phi_\pm\partial_j\phi_\pm,
\]

\[
U_\pm[N]:=\int N\,V(\phi_\pm),
\]

and `epsilon_- = +/-1` is the oriented-minus bookkeeping sign.

Status: `PROVED_HERE` by specialization.

The only property needed below is that **one universal lapse factor `lambda` multiplies different powers of `b`** required by one and the same minimally coupled KG metric.

---

## 3. Mixed plus-minus matter degree is unique

The canonical matter variables of the plus and minus sectors are independent, so

\[
\boxed{
\{H_+^m,H_-^m\}_{matter}=0.
}
\]

Status: `KNOWN_THEOREM`.

Nevertheless both matter Hamiltonians depend on the same gravitational pair through `a(Q,P)` and `b(Q,P)`.  Therefore their **gravitational** Poisson bracket is generically nonzero.

Status: `PROVED_HERE`.

Introduce independent matter amplitudes

\[
\phi_+,\pi_+\sim\varepsilon_+,
\qquad
\phi_-,\pi_-\sim\varepsilon_-.
\]

Then the mixed cross-sheet gravitational bracket is of degree

\[
\boxed{\varepsilon_+^2\varepsilon_-^2.}
\]

Status: `PROVED_HERE`.

Pure-gravity terms have degree `(0,0)`, gravity-plus-matter brackets have degree `(2,0)` or `(0,2)`, and same-sheet matter brackets have degree `(4,0)` or `(0,4)` in this bookkeeping.

Status: `PROVED_HERE`.

Because there is no direct cross-matter density, no other strict additive term has the same independent mixed matter degree `epsilon_+^2 epsilon_-^2` on the normalized slice.

Status: `PROVED_HERE` under the assumptions of Section 1.

Therefore first-class closure for arbitrary independent amplitudes requires the mixed coefficient to vanish separately.

Status: `PROVED_HERE` by polynomial independence in the two matter amplitudes.

---

## 4. First witness: gradient-gradient KG snapshots

Choose

\[
\boxed{\pi_+=0,\qquad V_+=0,}
\]

with an arbitrary smooth spatially varying `phi_+`, and likewise

\[
\boxed{\pi_-=0,\qquad V_-=0}
\]

for the minus sector.

Then

\[
H_+[N]=\frac a2G_+[N],
\qquad
\widehat H_-[N]
=\epsilon_-\frac{\lambda b}{2}G_-[N].
\]

Status: `PROVED_HERE`.

Both canonical matter momentum densities vanish because

\[
D_i^m=\pi_\phi\partial_i\phi=0.
\]

Status: `PROVED_HERE`.

Their mixed gravitational bracket contributes

\[
\boxed{
\mathcal K_{GG}[N,M]
=\frac{\epsilon_-}{4}
\{a,\lambda b\}
\left[
G_+[N]G_-[M]-G_+[M]G_-[N]
\right].
}
\]

Status: `PROVED_HERE` by direct Poisson differentiation.

Choose nonproportional gradient-energy profiles and lapses `N,M` so that the antisymmetric square bracket is nonzero.

Status: `PROVED_HERE` / elementary functional separation.

At a homogeneous gravitational snapshot the gravitational momentum constraint also vanishes, and the matter momentum constraints vanish as above.  The standard HDA right-hand side therefore has no term that can absorb the displayed mixed product.

Status: `PROVED_HERE` for this witness.

Thus closure requires

\[
\boxed{\{a,\lambda b\}=0.}
\]

Status: `PROVED_HERE` as a necessary condition.

---

## 5. Second witness: plus gradient versus minus kinetic KG

Keep the same plus gradient snapshot

\[
\pi_+=0,\qquad V_+=0.
\]

For the minus sector choose a massless scalar with spatially constant field

\[
\boxed{\partial_i\phi_-=0,\qquad V_-=0,}
\]

but arbitrary smooth canonical momentum profile `pi_-(x)`.

Then its momentum density again vanishes:

\[
D_i^{m,-}=\pi_-\partial_i\phi_-=0.
\]

Status: `PROVED_HERE`.

The active Hamiltonian blocks are

\[
H_+[N]=\frac a2G_+[N],
\]

\[
\widehat H_-[N]
=\epsilon_-\frac{\lambda b^{-3}}2K_-[N].
\]

Status: `PROVED_HERE`.

The mixed-degree gravitational bracket is now

\[
\boxed{
\mathcal K_{GK}[N,M]
=\frac{\epsilon_-}{4}
\{a,\lambda b^{-3}\}
\left[
G_+[N]K_-[M]-G_+[M]K_-[N]
\right].
}
\]

Status: `PROVED_HERE`.

Again arbitrary independent profiles allow the antisymmetric functional bracket to be nonzero while all matter momentum constraints vanish.

Status: `PROVED_HERE`.

Hence closure requires

\[
\boxed{\{a,\lambda b^{-3}\}=0.}
\]

Status: `PROVED_HERE`.

---

## 6. Elimination of the descriptor factor

Expand the two necessary conditions using the Leibniz rule.

From the gradient-gradient witness,

\[
\boxed{
0=\{a,\lambda b\}
=b\{a,\lambda\}+\lambda\{a,b\}.
}
\]

Status: `PROVED_HERE`.

From the gradient-kinetic witness,

\[
\boxed{
0=\{a,\lambda b^{-3}\}
=b^{-3}\{a,\lambda\}
-3\lambda b^{-4}\{a,b\}.
}
\]

Multiplying by `b^4` gives

\[
\boxed{
0=b\{a,\lambda\}-3\lambda\{a,b\}.
}
\]

Status: `PROVED_HERE`.

Subtracting the first equation from the second yields

\[
\boxed{-4\lambda\{a,b\}=0.}
\]

Since the descriptor factor is nonzero,

\[
\boxed{\lambda\ne0,}
\]

we conclude

\[
\boxed{\{a,b\}=0.}
\]

Status: `PROVED_HERE`.

Substituting back also gives

\[
\boxed{\{a,\lambda\}=0.}
\]

Status: `PROVED_HERE`.

The result is completely independent of the explicit form of `lambda(Q,P)`.

---

## 7. Rank theorem in one canonical pair

For two functions on a two-dimensional canonical phase space,

\[
\boxed{\{a,b\}=\det\frac{\partial(a,b)}{\partial(Q,P)}.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{\{a,b\}=0\quad\Longrightarrow\quad\operatorname{rank}D(a,b)\le1.}
\]

Status: `PROVED_HERE`.

Hence:

\[
\boxed{
\texttt{REFUTED: in the strict additive two-KG one-parent class, a rank-two homogeneous phase-space readout from one canonical pair is compatible with scalar closure for arbitrary KG polarizations.}
}
\]

Status: `REFUTED` under the assumptions of Section 1.

This directly kills the mechanism

\[
\det D(a,b)\ne0
\]

that had rescued the finite-amplitude homogeneous kinematics in the reduced time-of-flight construction.

---

## 8. Explicit failure of the exponential phase-space readout

The previously constructed exact reduced readout was

\[
\boxed{a=e^{P+Q},\qquad b=e^{P-Q}.}
\]

Then

\[
\boxed{\{a,b\}=2ab\ne0.}
\]

Status: previous/current `PROVED_HERE`.

Therefore it cannot belong to the strict additive two-KG parent class of this theorem, regardless of how the geometric nonzero lapse factor `lambda(Q,P)` is chosen.

Status: `REFUTED` for strict-parent representability of that readout under the stated assumptions.

The reduced time-of-flight Hamiltonian remains a valid one-constraint minisuperspace model; what fails is its embedding into the strict two-own-sheet KG field theory without extra structure.

Status: scope correction.

---

## 9. Why the full FP/reference-leaf lift does not evade this particular mixed-degree test

The normalized gauge coordinate satisfies

\[
\boxed{T|_S=0.}
\]

For horizontal/reduced coordinates `Q,P` tangent to the slice,

\[
\boxed{D_QT|_S=D_PT|_S=0.}
\]

Status: `PROVED_HERE` from the definition of the gauge slice/reduced tangent.

Likewise the descriptor shift

\[
N\mathcal D^{ij}\partial_jT
\]

vanishes on the slice and has no horizontal first derivative arising from `T` itself.

Status: `PROVED_HERE`.

Thus the mixed **physical `Q,P` Poisson bracket** isolated above is not one of the frozen vertical-gauge artifacts previously canceled by the `KQ` reference-leaf extension.

Status: `PROVED_HERE` as a distinction of horizontal versus vertical derivatives.

Matter dressing of the FP operator does not change the conclusion that `T` is identically zero when restricted to the slice; a matter-independent geometric `lambda` remains the only common normal multiplier in the displayed own-sheet Hamiltonian block.

Status: `PROVED_HERE` under the strict-class assumption on `lambda`.

Hence the determinant obstruction is a **horizontal mixed-matter obstruction**, not a missing vertical equivariance jet such as the old `-3/340` witness.

Status: `PROVED_HERE`.

---

## 10. Relation to the earlier momentum-dependent two-matter obstruction

Earlier project passes had already found that generic physical momentum dependence in an additive two-matter one-parent ansatz creates mixed-stress obstructions unless additional structure is introduced.

Status: previous `REFUTED` class result.

The present theorem sharpens that statement in the homogeneous sector:

- no general tensor algebra is required;
- no finite-jet assumption is required;
- exact zero-mode smoothing does not help;
- a completely arbitrary geometric lapse factor `lambda(Q,P)` is eliminated by comparing two standard KG polarizations;
- the obstruction is exactly the symplectic Jacobian needed for rank-two `(a,b)` reconstruction.

Status: `PROVED_HERE`.

---

## 11. Consequence when combined with the finite-amplitude homogeneous no-go

Previous result H0:

\[
\boxed{
\text{rank-one universal configuration-only readout}
\quad\text{cannot reproduce the full published finite-amplitude dust family.}
}
\]

Status: previous `REFUTED`.

Previous reduced escape H2:

\[
\boxed{\operatorname{rank}D(a,b)=2}
\]

from one phase-space pair is sufficient to reconstruct both target flows kinematically.

Status: previous `PROVED_HERE`.

Current result:

\[
\boxed{
\text{strict additive two-KG scalar closure}
\quad\Longrightarrow\quad
\operatorname{rank}D(a,b)\le1.
}
\]

Status: `PROVED_HERE`.

Therefore the three desiderata

\[
\boxed{
\begin{array}{c}
\text{one homogeneous gravitational canonical pair}\\
+\ \text{rank-two finite-amplitude two-scale-factor reconstruction}\\
+\ \text{two generic independent minimally coupled KG sectors in the strict additive parent}
\end{array}
}
\]

are mutually incompatible under the assumptions of this note.

Status: `PROVED_HERE`.

This is a substantially stronger homogeneous obstruction than the configuration-only no-go alone.

---

## 12. Minimal assumptions that can be relaxed

The theorem can be escaped only by changing at least one structural assumption.

### A. Rank-one synchronization-selected subfamily

Keep one pair and generic own-sheet matter but impose

\[
\{a,b\}=0,
\]

so `b=F(a)` locally.  Then the completion can reproduce at most a selected Janus synchronization/orbit subfamily rather than the full two-scale-factor equation family.

Status: logically open / `CONJECTURE` as a physical selection principle.

### B. Matter-dependent or polarization-dependent descriptor/readout

Allow `lambda` or the metric readout itself to depend directly on matter variables so that the two KG polarizations no longer share the same geometric coefficients.

Status: possible escape but outside the current strict geometric/minimal-coupling architecture; `CONJECTURE`.

This risks making geometry species/state dependent beyond ordinary stress sourcing.

### C. Direct cross-matter density

Add a term involving both matter sectors whose bracket can cancel the mixed `epsilon_+^2 epsilon_-^2` product.

Status: possible algebraically, but the project previously `REFUTED` generic direct cross-matter repair if both sectors are to remain exactly own-sheet minimally coupled.

### D. Restrict the allowed matter class

Demand only one fixed perfect-fluid equation of state rather than generic canonical KG polarizations.

Status: possible phenomenological escape, but insufficient for the stated field-theory/QFT program.

### E. Increase gravitational phase-space dimension

With at least two canonical gravitational pairs, two independent configuration readouts can have rank two while Poisson-commuting, e.g. `a=a(Q_1)`, `b=b(Q_2)`.

Status: `PROVED_HERE` kinematically.

This abandons the current one-graviton strategy unless a new degeneracy/second-class mechanism removes the extra spin-2 data.

---

## 13. What is and is not refuted

### Refuted here

\[
\boxed{
\text{the strict one-pair, rank-two, phase-space-readout escape with two generic independent canonical KG sectors.}
}

Status: `REFUTED`.

This includes the exact zero-mode-only smoothing version: smoothing protects the UV symbol but does not change the horizontal symplectic determinant.

Status: `REFUTED` for strict closure, under the theorem assumptions.

### Not refuted here

- the already-proved local configuration-only reference-leaf construction around the common weak-field point;
- a rank-one homogeneous completion selecting a special synchronization relation;
- a theory with restricted fluid matter rather than generic KG;
- a matter-dependent descriptor/readout;
- a theory with additional constrained gravitational variables and a demonstrated no-extra-DOF mechanism;
- the published Janus equations themselves.

Statuses: `OPEN` / outside theorem scope.

---

## 14. Revised frontier

The most economical surviving one-parent route is now **not** to keep pushing arbitrary rank-two momentum readouts.  That branch conflicts with generic own-sheet KG matter.

The next discriminating question is:

> does Janus phenomenology actually require the full two-parameter homogeneous scale-factor family, or can the one-parent completion consistently select a rank-one involutive/synchronized subfamily by a PT/JSG/boundary condition while still reproducing the published observational branch?

Status: `OPEN`.

If no physically justified rank-one selection reproduces the published branch, then under generic independent matter the one-pair completion faces a strong homogeneous no-go and one of the major architectural assumptions must change.

If such a selection exists, the local one-parent field-theory construction remains viable but predicts an additional synchronization relation absent from the published bimetric equations.

Status: `OPEN` / next research direction.

A second route is to revisit the anti-symplectic **second-class conjugation** mechanism with two auxiliary gravitational copies: the project already proved that anti-symplectic conjugation constraints can remove exactly one doubled gravitational phase-space copy.  The current determinant theorem gives a concrete reason to reconsider that construction only if the rank-one selection route fails.

Status: previous `PROVED_HERE` for the finite-dimensional/constraint-count mechanism; full field-theory realization remains `OPEN`.

---

## Claim-status summary

- `KNOWN_THEOREM`: canonical KG on a 3D FLRW spatial metric has coefficient powers `a^-3`, `a`, `a^3` for kinetic, gradient and potential terms.
- `PROVED_HERE`: independent plus/minus matter sectors acquire a unique mixed gravitational-bracket degree `epsilon_+^2 epsilon_-^2` when both readouts depend on the same physical canonical pair.
- `PROVED_HERE`: a plus gradient / minus gradient witness forces `{a,lambda b}=0`.
- `PROVED_HERE`: a plus gradient / minus kinetic witness forces `{a,lambda b^-3}=0`.
- `PROVED_HERE`: for any nonzero geometric lapse factor `lambda(Q,P)`, the two conditions imply `{a,b}=0` and `{a,lambda}=0`.
- `PROVED_HERE`: in one canonical pair `{a,b}` is exactly the readout Jacobian determinant, so scalar closure forces rank at most one.
- `REFUTED`: a rank-two one-pair homogeneous phase-space readout is compatible with the strict additive parent containing two generic independent minimally coupled canonical KG sectors.
- `REFUTED`: the exponential reduced readout `a=e^(P+Q), b=e^(P-Q)` can be represented in that strict parent class.
- `PROVED_HERE`: this is a horizontal physical mixed-matter obstruction, not a vertical FP-equivariance artifact.
- `PROVED_HERE`: the finite-amplitude rank-two requirement and strict generic-two-KG closure are mutually incompatible with one homogeneous canonical pair.
- `OPEN`: a rank-one PT/JSG/boundary synchronization selection reproducing the observational Janus branch; restricted-fluid completion; or a constrained auxiliary two-copy realization with no extra gravitational DOF.
