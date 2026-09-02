# Born-Janus handoff checkpoint — reciprocal Born lapse frontier

**Date:** 2026-09-02

This checkpoint is intended to let a new ChatGPT conversation resume the research without reconstructing prior discussion history.

## Canonical repository

`ZzNible/ZzNible-born-janus-research`

At the beginning of a new chat, read in priority:

1. `STATUS.md`
2. `docs/claims_ledger.md`
3. `docs/no_go_ledger.md`
4. `docs/open_questions.md`
5. `docs/derivation_log.md`
6. `docs/architecture.md`
7. this checkpoint

The canonical ledgers may lag the latest derivation notes below; do not discard the derivation notes merely because the ledgers have not yet been batch-updated.

## Research discipline

Every substantive result must have exactly one status:

`PROVED_HERE`, `KNOWN_THEOREM`, `SOURCE_JANUS`, `NUMERICAL_EVIDENCE`, `CONJECTURE`, `REFUTED`.

Do not silently promote conjectures. Distinguish published Janus equations from our completion candidates.

## Stable architecture before this checkpoint

The surviving minimal architecture is:

- one gravitational phase space;
- one spatial Diff/Lorentz parent structure;
- two physical matter sectors;
- two composite gravitational readouts;
- common TT radiative data, no second graviton;
- constrained scalar/Coulomb response carries the Janus odd sign;
- preferred physical foliation: scalar constraint paired second-class with a foliation condition, leaving two local gravitational DOF;
- explicit dangerous `pi_TT` dependence in the readout is excluded in the globally stable minimal branch;
- mean curvature `K` is the distinguished safe local momentum channel;
- asymptotically flat JSG Poincare-charge matching may require finite global charge modes but no new local canonical pair.

## Important corrected scope

Do **not** assume a universal physical `-I` grading. The exact JSG source gives `P^mu` odd and `J^{mu nu}` even. The preferred mixed linear grading is scalar/vector constrained odd and TT even.

The published dust/radiation FLRW equations do not admit one common regular instantaneous gravity-only deck `b=F(a,dot a)` near Milne. This remains a genuine universality no-go. Separate one-DOF decks are generic and are only benchmarks.

The 2021 radiation equations imply `a^3 a'' = const`, while the inspected 2025 preprint prints `a a'' = const`; their literal equivalence is `REFUTED`. A typo/redefinition explanation is only `CONJECTURE`.

## Recent key derivation files

Read these in chronological order if more detail is needed:

- `research/derivations/2026-09-01_full_poincare_charge_matching_via_finite_dimensional_york_section.md`
- `research/derivations/2026-09-01_flrw_radiative_source_audit_and_one_phase_deck.md`
- `research/derivations/2026-09-01_flrw_reduction_and_chain_rule_universality_obstruction.md`
- `research/derivations/2026-09-02_flrw_two_era_universal_readout_no_go.md`
- `research/derivations/2026-09-02_phase_space_chain_rule_and_dust_deck_regularity.md`
- `research/derivations/2026-09-02_quadratic_readout_jet_and_mean_curvature_safe_channel.md`
- `research/derivations/2026-09-02_regular_exact_dust_requires_scale_and_predicts_modified_radiation.md`
- `research/derivations/2026-09-02_local_naturality_no_go_and_minisuperspace_reflection_nonuniqueness.md`
- `research/derivations/2026-09-02_cmc_yamabe_midpoint_scalar_reflection_and_flrw_test.md`
- `research/derivations/2026-09-02_cmc_lapse_composite_and_maximal_slice_obstruction.md`
- `research/derivations/2026-09-02_reciprocal_lapse_born_involution_and_pressure_prediction.md`

## Current strongest field-level construction

On one preferred CMC leaf, define `u[q,K]>0` by the Yamabe midpoint equation

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0.
\]

Then

\[
\bar q=u^4q_+,
\qquad
q_-=u^8q_+.
\]

Where the elliptic problem is unique this is an exact spatial involution, Diff-natural, scalar-odd and TT-even at linear order.

The newest lapse rule is

\[
\boxed{N_-=-u^{-4}N_+,\qquad \beta_-^i=\beta_+^i.}
\]

Together:

\[
\boxed{
q_- =u^8q_+,
\quad
N_-=-u^{-4}N_+,
\quad
\beta_- =\beta_+
}
\]

is an exact foliation-adapted spacetime involution because the inverse midpoint factor on the minus side is `u^{-1}`.

**Status:** candidate rule `CONJECTURE`; exact involution consequences `PROVED_HERE`.

## Born/exponential interpretation

Define midpoint lapse magnitude

\[
\bar N=u^{-2}N_+.
\]

Then

\[
N_+=u^2\bar N,
\qquad
|N_-|=u^{-2}\bar N,
\]

and

\[
q_+=u^{-4}\bar q,
\qquad
q_-=u^4\bar q.
\]

Thus temporal and spatial logarithmic deviations reverse sign around one midpoint. This is a concrete foliation-selected version of the schematic language

\[
g_\pm=\bar g\exp(\pm X).
\]

This algebraic rewriting is `PROVED_HERE`; identification with published Born/Janus physics is `CONJECTURE`.

The spacetime determinant ratio is

\[
\boxed{J=\sqrt{|g_-|/|g_+|}=u^8.}
\]

**Status:** `PROVED_HERE`.

## Weak-field and TT properties

For the static weak-field branch already established in the project,

\[
q_+\simeq(1-2n)\delta,
\quad
q_-\simeq(1+2n)\delta,
\quad
N_+\simeq1+n.
\]

The Yamabe scalar gives `u^4=1+2n+O(n^2)`, hence

\[
|N_-|=u^{-4}N_+=1-n+O(n^2).
\]

So the Newtonian lapse sign is reproduced. `PROVED_HERE`.

The tracefree extrinsic-curvature/momentum relation is

\[
A^-_{ij}=-u^{12}A^+_{ij},
\qquad
\pi^{ij}_{-,TT}=-u^8\pi^{ij}_{+,TT}.
\]

At the midpoint:

\[
q^{TT}_-=q^{TT}_+,
\qquad
\pi^{TT}_-=-\pi^{TT}_+.
\]

Thus the desired linear anti-symplectic TT grading is obtained without imposing exact nonlinear `K_-=-K`. `PROVED_HERE`.

## Why exact `K_-=-K` was dropped

Imposing exact `K_- = sigma K` gave

\[
N_-=\sigma\left(N_+-\frac{12}{K}\mathcal D_t\ln u\right)
\]

for `K != 0` and does use only one parent scalar pair. But:

- at generic radiative maximal slices `K=0`, `D_tu != 0` at nonlinear order, so no finite lapse can keep `K_-=0`;
- at static maximal slices, `K_-=0` leaves the lapse underdetermined.

Therefore exact nonlinear `K` parity as the lapse principle is `REFUTED` on the full maximal branch.

With the reciprocal Born lapse, the induced trace is instead

\[
\boxed{
K_-=u^4\left(-K+\frac{12}{N_+}\mathcal D_t\ln u\right).
}
\]

It reduces to the desired odd parity at weak field but remains regular at `K=0`.

## FLRW result for the reciprocal Born lapse

For the hyperbolic plus branch

\[
\dot a^2=1-s,
\quad
s=\lambda a^{-n},
\quad
n=1+3w,
\]

the spatial midpoint gives

\[
u^4=(1-s)^{-1},
\qquad
b=a/(1-s).
\]

The reciprocal lapse gives

\[
N_-=-(1-s)
\]

for `N_+=1`.

Then

\[
\frac{d^2b}{d\tau_-^2}
=
\frac{n s}{2a(1-s)^4}
\left[(2n-3)+3(n+1)s\right].
\]

Dust (`n=1`) has opposite acceleration sign only for `0<s<1/6`; exact published dust evolution is not reproduced.

Radiation (`n=2`) has

\[
\frac{d^2b}{d\tau_-^2}>0
\]

for all `0<s<1`, opposite to the published Janus minus-radiation deceleration.

Therefore exact published dust and radiation are both `REFUTED` for this candidate; the late-time dust **sign** is `PROVED_HERE` on `s<1/6`.

Moreover any smooth lapse rule `|N_-|/N_+=f(u)` calibrated to the static Newtonian sign has `f'(1)=-4` and gives leading FLRW acceleration

\[
\frac{d^2b}{d\tau_-^2}
=
\frac{n(2n-3)}{2a}s+O(s^2).
\]

Thus the published radiation sign is impossible in the entire class `Yamabe spatial midpoint + smooth lapse depending only on u + static Newtonian calibration`. **Status:** `REFUTED`.

## Current interpretation

The reciprocal Born/Yamabe construction is currently the cleanest **corrected Janus completion candidate**, not a reproduction of all published phenomenological equations.

It has:

- one gravitational phase space;
- two local gravitational DOF under the preferred-foliation Dirac structure;
- exact involutive two-readout kinematics;
- one spatial Diff;
- mixed JSG linear grading;
- no second graviton;
- no explicit `pi_TT` readout channel;
- regular lapse at maximal slices;
- correct static Newtonian sign;
- modified pressure/radiation dynamics.

## CURRENT FRONTIER — resume here

Do **not** spend more time fitting separate FLRW decks.

The next decisive test is the **parent Hamiltonian/Dirac analysis when both matter sectors are minimally coupled to the two composite ADM readouts**:

\[
(q_+,N_+,\beta_+)=(q,N,\beta),
\]

\[
(q_-,N_-,\beta_-)=
(u^8q,-u^{-4}N,\beta),
\]

with `u[q,K]` solving the elliptic midpoint equation.

Need compute carefully:

1. variation of `u` with respect to `q` and `K` via
   \[
   \delta u=-L_Y^{-1}(D_q\mathcal Y[\delta q]+\tfrac43Ku^5\delta K),
   \]
   where
   \[
   L_Y=-8\Delta+R+\tfrac{10}{3}K^2u^4;
   \]
2. the full phase-space adjoint source from minus matter, including `D_q u` and `D_Ku D_\pi K` terms;
3. whether the scalar foliation pair `(C_J,chi)` remains second-class with invertible Dirac matrix after these nonlocal reactions;
4. whether the TT Dirac bracket/kinetic Hessian stays healthy on pressure/KG backgrounds;
5. whether lapse dependence `N_-=-u^{-4}N` preserves linearity in the **single parent lapse N** (promising: yes algebraically) and therefore does not create a second lapse multiplier;
6. whether the resulting parent scalar constraint has one equation rather than becoming an algebraic equation for N or K;
7. only after the classical constraint/stability test, revisit QFT/unitarity.

Potential promising observation to verify first: because both matter lapse factors are linear in the same parent `N`, the total Hamiltonian still has the form

\[
H[N]=\int N\,\mathcal C_{parent}
\]

with a single scalar multiplier, despite the minus physical lapse magnitude being `u^{-4}N`. However `u` depends on `K(q,pi)`, so `\mathcal C_{parent}` is momentum-dependent and produces a nontrivial phase-space reaction. The entire next pass is to determine whether this reaction preserves the 2-DOF Dirac structure or creates a ghost/constraint-rank failure.

Do not call this solved until that calculation closes.
