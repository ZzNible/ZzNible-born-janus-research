# Formal verification audit — Lean 4 / Mathlib

**Date:** 2026-09-06

## Purpose

This note records exactly which Born–Janus structural claims have been formalized in Lean 4, what assumptions enter, and what Lean does **not** certify about the published Janus model.

The project status vocabulary is unchanged. Machine checking is evidence attached to a claim; it is **not** a new claim status.

---

## 1. Environment

Pinned formal environment:

- Lean toolchain: `leanprover/lean4:v4.34.0-rc2`;
- Mathlib revision: `810b3888d0aa94294b18587c453466bc86c1f0fc`;
- CI target: `lake build BornJanus`.

All formal files are imported by `BornJanus.lean`.

---

## 2. Lean-checked: constrained variation chain rule

File:

`BornJanus/ConstrainedVariation.lean`

The theorem `constrained_variation_chain_rule` proves, in Banach spaces, that if

\[
S:E\times F\to\mathbb R,
\qquad y=G(x),
\]

and one varies only along the graph of `G`, then the derivative of the restricted functional is the derivative of `S` composed with the tangent graph map

\[
v\mapsto (v,DG\,v).
\]

The file also proves the anti-diagonal linear special case

\[
L_x(v)+L_y(-v)=(L_x-L_y)(v).
\]

Status of the structural claim:

`PROVED_HERE` — Lean kernel-checked.

### Scope limitation

This formalization is a Banach-space graph-variation theorem. It captures the rank/projection logic used in the 2015 constrained-bivariation audit, but does not by itself formalize the complete distributional functional-analytic apparatus of an infinite-dimensional generally covariant field theory.

It therefore certifies the **chain-rule structure**, not every analytic detail of the Janus field-theory action.

---

## 3. Lean-checked: two-EH TT algebra and rank-one target

File:

`BornJanus/TTKinetic.lean`

The formalized abstract kinetic block is

\[
K_0=\begin{pmatrix}A&0\\0&-B\end{pmatrix},
\qquad A>0,\ B>0.
\]

Lean proves:

1. `det K0 = -(A B)`;
2. `det K0 != 0` for `A,B>0`;
3. the quadratic form is positive on the plus basis direction;
4. the quadratic form is negative on the minus basis direction.

Thus the abstract two-direction TT kinetic form is nondegenerate and has both signs under the stated assumptions.

The rank-one relative target

\[
K_{rel}=\lambda
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
\]

is also formalized. Lean proves:

- `det Krel = 0`;
- common vector `(1,1)` is in the kernel;
- relative vector `(1,-1)` is an eigenvector with eigenvalue `2 lambda`;
- its quadratic form is positive for `lambda>0`.

The source identity

\[
h_+T_+ + h_-T_-
=
\frac{h_++h_-}{2}(T_++T_-)
+
\frac{h_+-h_-}{2}(T_+-T_-)
\]

is machine-checked, as is the elementary fact that deleting an unsourced common kinetic mode while retaining only a linear common source imposes `T_+ + T_- = 0`.

Status:

`PROVED_HERE` — Lean kernel-checked for the algebraic statements.

### Scope limitation

Lean does **not** prove from these algebraic lemmas that the published 2024 Janus model globally has a physical ghost. Application to the 2024 action additionally requires the independently audited physics assumptions:

- two independent metric tangent directions are really present;
- the displayed two Einstein–Hilbert terms control the TT principal velocity Hessian on the tested background;
- no hidden derivative interaction introduces a degeneracy, extra gauge symmetry, or second-class constraint that changes the principal TT count;
- the canonical orientation/sign convention is the one used in the audit.

Under those assumptions, the algebraic conclusion is certified.

---

## 4. Lean-checked: regular gauge-even / TT-odd witness obstruction

File:

`BornJanus/GaugeGradingWitness.lean`

This is a witness-level formalization of the regular same-slice no-go.

The file proves the following logical chain:

1. if a continuous readout path equals a fixed value along a sequence approaching zero, then its value at zero equals that fixed value;
2. if two continuous paths are exactly opposite along a sequence approaching zero, then their zero values are opposite;
3. a linear readout fixing the two diagonal basis directions `e_xx` and `e_yy` also fixes their TT difference

\[
h_{TT}=e_{xx}-e_{yy};
\]

4. therefore two zero-momentum linear readouts cannot simultaneously
   - fix the gauge-limit diagonal directions, and
   - act with exact opposite sign on the nonzero TT witness;
5. continuity from nonzero momentum rays transfers the gauge-even and TT-odd relations to zero and yields contradiction.

Status:

`PROVED_HERE` — Lean kernel-checked at witness level.

### Relation to the full finite-jet theorem

The project derivation

`research/derivations/2026-09-04_regular_finite_jet_same_slice_grading_no_go.md`

contains the broader Fourier-space theorem on `Sym^2(R^3)`, including the spanning argument for all gauge tensors and the fact that arbitrary regular momentum dependence drops out on the `p=0` witness.

The Lean theorem does **not** yet formalize the full ADM tensor setup or the complete six-dimensional symmetric-tensor spanning statement. It formalizes a sufficient explicit diagonal gauge/TT witness that captures the contradiction used in the proof.

Thus the correct statement is:

`PROVED_HERE` — the core contradiction is Lean kernel-checked; the full ADM embedding remains human-audited mathematics.

---

## 5. Bianchi nonuniqueness witness

File:

`BornJanus/FlatBianchiKernel.lean`

Target theorem:

for Fourier momentum in the `t-z` plane, the nonzero symmetric tensor

\[
X_{xx}=a,\qquad X_{yy}=-a,
\]

with all other entries zero has

\[
k_\mu X^{\mu\nu}=0.
\]

Therefore if `X` is one solution of a flat Fourier divergence equation, then

\[
X+X_{TT}
\]

is a distinct solution with the same divergence whenever `a != 0`.

This is the explicit witness underlying the claim that Bianchi/zero-divergence cannot uniquely determine the full interaction tensor.

Status at the time this note was created:

`PROVED_HERE` in the derivation ledger; Lean formalization written and awaiting its dedicated CI result.

Do not upgrade the machine-checking statement until the CI build for this file is green.

---

## 6. What Lean has falsified so far

Lean has found several formalization errors during setup. They were syntax/type/proof-script errors rather than failures of the physical theorem statements:

- an invalid product-map expression in the first constrained-variation formulation;
- current Lean/Mathlib matrix notation/tactic incompatibilities;
- a redundant `ring` after a goal had already been closed;
- missing topology notation scope for `nhds` notation.

These failures are useful: they demonstrate that the formal files are genuinely compiled rather than merely transcribed.

None of these errors changed the mathematical content after correction.

---

## 7. Current formal conclusions

The following can now be used as high-confidence structural facts:

### A. Constrained graph variation

A constrained relation between two variables yields the pullback/projected Euler derivative along the allowed graph tangent. It does not magically restore two independent variation directions.

Status: `PROVED_HERE`, Lean kernel-checked in the Banach model.

### B. Two-sign TT kinetic block

If the physical TT principal Hessian really is `diag(A,-B)` with `A,B>0`, it is nondegenerate and indefinite.

Status: `PROVED_HERE`, Lean kernel-checked algebraically.

### C. Rank-one relative repair

The target matrix `lambda[[1,-1],[-1,1]]` has one common kernel direction and one healthy relative eigen-direction for `lambda>0`.

Status: `PROVED_HERE`, Lean kernel-checked algebraically.

### D. Gauge-even / TT-odd regular witness obstruction

Regular continuity to zero plus gauge-even basis fixing conflicts with exact TT-odd action on the explicit nonzero TT witness.

Status: `PROVED_HERE`, Lean kernel-checked at witness level.

---

## 8. What remains non-formal / open

Lean has not yet certified:

- the full 2024 Janus action-to-TT-Hessian reduction;
- the full Dirac/Hamiltonian constraint algebra of any repaired model;
- Helmholtz integrability for the proposed interaction tensors;
- the canonical-scalar cross-action no-go in differential-operator generality;
- the complete finite-jet ADM tensor theorem beyond the explicit witness;
- any nonlinear one-parent Hamiltonian/scalar constraint closure;
- any quantum unitarity/vacuum theorem.

These remain human derivations, source audits, or open questions according to the existing ledger statuses.

---

## 9. Research consequence

Formal verification strengthens, but does not enlarge, the project conclusion:

\[
\boxed{
\text{the cleanest surviving completion architecture remains one gravitational phase space with two induced metric readouts.}
}
\]

This is a **completion proposal**, not a claim about what the 2024 paper already contains.

The next decisive mathematical task is still the same: construct and close one parent scalar/Hamiltonian constraint, or derive a no-go identifying the minimal assumption that must be relaxed.
