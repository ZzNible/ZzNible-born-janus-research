# External GR cross-check: third-order future/past matching in the null-surface formulation

> **CORRECTION / PARTIAL SUPERSESSION — 2026-08-27**
>
> Re-reading the **primary arXiv v2 PDF** (arXiv:2605.19764v2, 28 Jul 2026) shows that parts of the first version of this note over-interpreted search metadata. In particular:
>
> - the current v2 paper classifies the connected `delta a_3^out delta a_3^out` sector as a **genuine one-loop topology**, not as the tree four-graviton amplitude;
> - the formula `16 pi G s^3/(tu)` is **not** established by this v2 paper in the way claimed below;
> - the NSF paired-cone denominator is the affine generator denominator `l^-(z') . K`, not automatically the full spacetime wave symbol `D=K^2`;
> - the paper's advanced and retarded reconstructions are explicitly two reconstructions of the **same GR metric**, not two physical metrics.
>
> Therefore the source attribution in old Sections 3–5 and the phrase "nonzero physical four-graviton result" in Section 11 are `REFUTED` as claims about this specific source. The standard nonzero Einstein four-graviton tree amplitude remains `KNOWN_THEOREM` from independent amplitude theory, but it is not proved by this citation. The future/past matching, opposite `i0` prescriptions, antipodal map, principal-value combination and same-geometry statement **are** supported by the v2 PDF.
>
> Canonical correction and new derivation: `research/derivations/2026-08-27_nsf_v2_correction_and_fiber_i0_split.md`.
>
> The historical text below is retained so the error trail is not erased.

Date: 2026-08-27

## 1. Why this source matters

Primary external source checked:

Carlos N. Kozameh and Gerardo O. Depaola,
*Quantum graviton scattering with definite helicities in the null surface formulation, Part II: Third-order scattering and the exchange channels*, arXiv:2605.19764v2 (28 Jul 2026).

This paper is **not Janus** and must not be cited as evidence that the Born-Janus completion is published or established. Its relevance is narrower: it independently develops ordinary GR perturbation theory through third order using a future/past, retarded/advanced, antipodally matched reconstruction of radiative data. That is mathematically close to the oriented Green mechanism derived independently in this project.

## 2. Source-derived facts from the paper

The paper states that its graviton scattering map is constructed through third order by matching future and past null-surface reconstructions, and that this matching fixes the cubic correction to outgoing graviton modes.

Status: `KNOWN_THEOREM` as an externally derived GR result used here only as a cross-check.

In the detailed third-order construction, the future cone and the antipodally mapped past cone enter together. The authors describe the two contributions as associated respectively with advanced reconstruction from future null infinity and retarded reconstruction from past null infinity, pulled onto one celestial sphere by the antipodal map.

Status: `KNOWN_THEOREM` as an externally derived GR result.

They further combine the paired future/past cone contribution into principal-value kernels before forming the complete third-order radiative operator.

Status: `KNOWN_THEOREM` as an externally derived GR result.

The complete third-order source is not merely a local cubic contact term. It contains recursive lower-order contributions plus distinct cone/source terms. This is structurally the same necessity already encoded in the Born-Janus notation

\[
S_3^{\rm eff}=S_3[h_1,h_1,h_1]+2S_2[h_1,h_2]
\]

up to field variables and normalization.

Status: `PROVED_HERE` as a structural comparison; not an identification of the two formalisms.

## 3. Independent four-wave amplitude check

**SUPERSEDED / SOURCE ATTRIBUTION REFUTED.** The primary v2 PDF does not establish this section's claimed amplitude result for the `delta a_3 delta a_3` sector; it classifies that sector as one-loop topology. Retained only as historical error trail.

For the physical graviton scattering channel studied in the paper, the reported third-order kernels reproduce

\[
\boxed{
\mathcal M_4
=16\pi G\,\frac{s^3}{tu}
}
\]

in the authors' asymptotic-mode normalization.

Status: `REFUTED` as attribution to arXiv:2605.19764v2.

## 4. Explicit on-shell current normalization

**SUPERSEDED.** This section depended on the incorrect source attribution in Section 3.

Status: `REFUTED` as a source-derived result from arXiv:2605.19764v2.

## 5. Bianchi/Ward compatibility of the on-shell source

The general Ward/Bianchi statement remains `KNOWN_THEOREM`, but the claimed independent on-shell-current confirmation from this NSF v2 paper is not established here.

## 6. Exact structural overlap with the Born-Janus Green split

The project independently derived

\[
G_S=\frac12(G_R+G_A),
\qquad
G_C=\frac12(G_R-G_A).
\]

For a formally self-adjoint wave operator,

\[
\widehat G_S=\operatorname{PV}\frac1D,
\qquad
\widehat G_C\propto-i\pi\,\mathrm{sgn}(k^0)\delta(D).
\]

Status: `KNOWN_THEOREM`.

The NSF paper independently finds a third-order future/past paired reconstruction, antipodal matching, and principal-value paired-cone kernels. **But its denominator is an affine null-generator denominator, not automatically the spacetime wave symbol.** The exact identification with `G_S/G_C` is therefore `CONJECTURE`, not `PROVED_HERE`.

The statement

> the NSF paired-cone construction is the Born-Janus two-sheet reconstruction

is `REFUTED` as an identification: the NSF paper is ordinary one-metric GR and explicitly matches advanced/retarded reconstructions to the same metric.

## 7. Antipodal map versus Janus deck

The external source uses an antipodal identification to compare future and past null-surface data. Born-Janus currently uses a candidate asymptotic PT/deck map

\[
\tau_{PT}:x^\mu\mapsto-x^\mu
\]

with the JSG charge grading

\[
P^\mu\ \text{odd},
\qquad
J^{\mu\nu}\ \text{even}.
\]

Both constructions therefore contain a geometrically nontrivial fold between oppositely oriented asymptotic data.

Status: `PROVED_HERE` as a formal similarity.

Whether the Janus deck can be realized by, or consistently combined with, the NSF antipodal matching is `CONJECTURE`.

## 8. Wave packets remove the plane-wave distribution ambiguity

The external paper explicitly treats smooth wave packets as the physical domain of the radiative operator distributions.

Status: `KNOWN_THEOREM` / standard scattering-theory requirement, independently emphasized by the source.

Therefore future Born-Janus distributional tests should use smooth packets or asymptotic test states.

Status: `PROVED_HERE` as a methodological consequence.

## 9. Moller/scattering-map interpretation

In perturbative hyperbolic field theory, retarded and advanced Moller maps send reference/free data to interacting solutions with retarded or advanced boundary conditions, and their relative composition defines the classical scattering map.

Status: `KNOWN_THEOREM`.

The oriented Green readouts suggest the solution-space candidate

\[
\mathscr E_+[z]\sim \mathcal R_{\rm ret}[z],
\qquad
\mathscr E_-[z]\sim\tau^*\mathcal R_{\rm adv}[z].
\]

Status: `CONJECTURE` as a Born-Janus completion ansatz.

However, **without an additional nontrivial fiber twist**, the NSF same-geometry matching makes the retarded/advanced pair only two reconstructions of one metric and cannot itself generate distinct Janus metrics. This stronger point is developed in the correction note.

## 10. DOF consequence

If two reconstruction maps are outputs of the same reference/asymptotic datum, the mere existence of two outputs does not add an independent radiative datum.

Status: `PROVED_HERE` kinematically.

This does not prove a Born-Janus parent scalar constraint.

## 11. Research-strategy correction

The useful externally supported ingredients of the NSF v2 paper are:

- complete third-order recursive GR geometry in its own NSF variables;
- future/past advanced-retarded matching;
- antipodal folding;
- opposite `i0` prescriptions;
- principal-value paired-cone kernels;
- explicit statement that the two reconstructions describe the same spacetime metric;
- no added homogeneous contribution in the matching normalization;
- smooth wave packets as the physical domain.

The previous claim that this paper itself provides a nonzero tree-level four-graviton benchmark from the third-order `delta a_3 delta a_3` sector is `REFUTED`.

The corrected next use of the NSF source is therefore not "import its four-graviton amplitude", but **insert a Born-Janus fiber character into its explicit `+i0/-i0` future/past pair and determine what survives**. See the canonical correction note.