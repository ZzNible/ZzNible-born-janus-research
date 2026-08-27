# External GR cross-check: third-order future/past matching in the null-surface formulation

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

For the physical graviton scattering channel studied in the paper, the reported third-order kernels reproduce

\[
\boxed{
\mathcal M_4
=16\pi G\,\frac{s^3}{tu}
}
\]

in the authors' asymptotic-mode normalization.

Status: `KNOWN_THEOREM` because the nonzero Einstein four-graviton tree amplitude is independently standard and the quoted coefficient is explicitly derived in the source's normalization.

For generic real `2 -> 2` kinematics with

\[
s\neq0,\qquad t\neq0,\qquad u\neq0,
\]

this proves that the third-order physical radiative current has a nonzero on-shell TT/helicity projection.

Status: `PROVED_HERE` using the standard source/amplitude correspondence.

Thus the conclusion of the preceding Born-Janus pass,

\[
\boxed{(G_R-G_A)S_3^{\rm eff}\neq0}
\]

for generic hard four-wave data, receives an independent GR cross-check.

Status: `PROVED_HERE` conditional on the standard correspondence between the on-shell cubic effective source and the tree four-graviton amplitude.

## 4. Explicit on-shell current normalization

Define the helicity-projected amputated third-order current `J_3` by factoring out the gravitational coupling according to the source paper's normalization:

\[
\boxed{
\mathcal M_4=16\pi G\,J_3.
}
\]

Then

\[
\boxed{J_3=\frac{s^3}{tu}.}
\]

For center-of-mass scattering at right angle,

\[
|s|=4E^2,
\qquad
|t|=|u|=2E^2,
\]

hence

\[
\boxed{|J_3|=16E^2}
\]

and

\[
\boxed{|\mathcal M_4|=256\pi G E^2}
\]

in that normalization, modulo the overall phase/sign convention of the S-matrix.

Status: `PROVED_HERE` algebraically from the cited amplitude formula and the specified kinematics.

The absolute number is not important for Born-Janus; the decisive fact is that the on-shell current is nonzero.

## 5. Bianchi/Ward compatibility of the on-shell source

The cubic effective Einstein source is constrained by the lower-order Bianchi identities. On lower-order shell, its physical on-shell projection obeys the graviton Ward identity: replacing an external polarization by a pure-gauge polarization gives zero amplitude.

Status: `KNOWN_THEOREM`.

Therefore the nonzero four-wave current belongs to the physical transverse helicity space rather than to a pure-gauge source direction.

Status: `PROVED_HERE`.

This directly answers one possible objection to the oriented Green activation: the first nonzero `G_C S_3` term is not merely a gauge artifact.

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

The NSF paper independently finds a third-order future/past paired reconstruction, antipodal matching, and principal-value paired-cone kernels.

The mathematical overlap is therefore:

\[
\boxed{
\text{future/past pairing}
\longrightarrow
\text{principal-value off-shell kernel}
+\text{radiative on-shell completion}.
}
\]

Status: `PROVED_HERE` as a comparison of structures.

The statement

> the NSF paired-cone construction is the Born-Janus two-sheet reconstruction

is `REFUTED` as an identification: the NSF paper is ordinary one-metric GR scattering and introduces no Janus negative sector or second physical metric.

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

The external paper explicitly treats smooth wave packets as the physical domain of the radiative operator distributions. This is important for the Born-Janus Green construction because an eternal exact plane wave can make products involving

\[
\delta(D)
\]

and exact momentum-conservation deltas distributionally misleading.

Status: `KNOWN_THEOREM` / standard scattering-theory requirement, independently emphasized by the source.

Therefore future Born-Janus tests of

\[
G_C S_3
\]

should be formulated for compact/smooth packets or asymptotic test states, not by multiplying formal plane-wave delta functions at exact resonance.

Status: `PROVED_HERE` as a methodological consequence.

## 9. Møller/scattering-map interpretation

In perturbative hyperbolic field theory, retarded and advanced Møller maps send reference/free data to interacting solutions with retarded or advanced boundary conditions, and their relative composition defines the classical scattering map.

Status: `KNOWN_THEOREM`.

The oriented Green readouts suggest the solution-space candidate

\[
\boxed{
\mathscr E_+[z]\sim \mathcal R_{\rm ret}[z],
\qquad
\mathscr E_-[z]\sim\tau^*\mathcal R_{\rm adv}[z],
}
\]

where both are reconstructed from one underlying asymptotic/gravitational datum `z`.

Status: `CONJECTURE` as a Born-Janus completion ansatz.

The NSF paper is relevant because it explicitly constructs a third-order scattering map from matched future/past reconstructions, so this Møller/scattering language is not merely formal decoration: ordinary GR already admits closely related reconstruction technology.

Status: `PROVED_HERE` as a methodological comparison.

## 10. DOF consequence

If `R_ret[z]` and `R_adv[z]` are maps from the same reference/asymptotic solution datum, then the pair

\[
(\mathscr E_+[z],\mathscr E_-[z])
\]

contains no second independent radiative Cauchy datum merely by being two outputs.

Status: `PROVED_HERE` kinematically.

This does **not** yet prove that a local canonical Cartan/Holst action with two matter sectors can realize these two outputs while retaining one scalar constraint. That remains `CONJECTURE`.

## 11. Why this may be more useful than brute-force ADM 3PM

A direct cubic ADM tensor expansion is possible but extremely large and gauge-sensitive. The NSF third-order construction already provides:

- a full recursive third-order GR source;
- future/past matched radiative reconstruction;
- explicit frequency/sign branches;
- antipodal folding;
- helicity projection;
- a nonzero physical four-graviton result;
- an asymptotic scattering map.

Status: `KNOWN_THEOREM` for the external construction.

Therefore the most efficient next Born-Janus falsification test is to **reuse the NSF third-order kernel as a GR benchmark**, then insert only the Born-Janus sheet grading/orientation rule and ask whether the resulting common/relative split is consistent.

Status: `PROVED_HERE` as a research-strategy conclusion.

## 12. Concrete next calculation

Take the complete third-order NSF kernel

\[
\mathcal C^{(3),\mathrm{tot}}
=\mathcal C^{(3),\mathrm{cut}}
+\mathcal C^{(3),\mathrm{pair}}
\]

in each frequency branch.

Then:

1. assign the Born-Janus first-order folded sign to each incoming linear graviton;
2. exchange future/past pieces under the candidate PT/deck;
3. form the sheet common/relative combinations;
4. check whether the common third-order on-shell term is deck-even and the relative principal-value term deck-odd;
5. verify that the physical four-wave helicity amplitude is preserved rather than cancelled;
6. check whether any extra homogeneous radiative datum appears beyond the asymptotic scattering datum.

If the deck grading cancels the known nonzero four-graviton amplitude, the oriented Born-Janus completion is `REFUTED` in the hard 3PM sector.

If it preserves the amplitude while assigning the retarded/advanced outputs to two readouts of one scattering datum, this is a substantially stronger classical completion candidate, but still `CONJECTURE` until matter backreaction and the parent scalar constraint are built.
