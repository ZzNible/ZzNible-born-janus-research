# Matter-equality selector for the radiation modulus

**Date:** 2026-09-11

## Executive result

The preceding pass proved that a sharp common-time no-shell radiation-to-dust junction of the audited Janus FLRW first integrals forces

\[
L=K/a_*=K/b_*,\qquad a_*=b_*,
\]

and therefore fixes the radiation relative-origin modulus once the transition scale is known:

\[
\delta_*=\sqrt{a_*^2+K}-\sqrt{a_*^2-K}.
\]

This pass asks whether `a_*` can be supplied by **matter data rather than a new gravitational datum**.

A source audit gives an important correction.  The 2025 Petit--Margnat--d'Agostini variable-constants paper supplies a physical criterion for the much earlier transition between the variable-constant regime and the classical radiative regime: the mean hadron separation becomes comparable to the Compton length, at roughly `10^-6--10^-5 s` in their scenario.  That is **not** the radiation-to-matter transition studied in the previous pass.  The same paper schematically separates a later radiative and matter era, but does not derive a coefficient-complete equality/junction law for that later boundary.

So the hadron/Compton criterion does **not** currently fix our `a_*`.

However, in the Born--Janus completion with independently conserved own-sheet matter and radiation, the standard FLRW continuity equations give, for positive density magnitudes,

\[
\rho_{r,+}=\frac{R_+}{a^4},\qquad
\rho_{m,+}=\frac{M_+}{a^3},
\]

\[
|\rho_{r,-}|=\frac{R_-}{b^4},\qquad
|\rho_{m,-}|=\frac{M_-}{b^3},
\]

where `R_±,M_±` are matter-sector conserved charges, not gravitational canonical coordinates.

If the radiation-to-matter transition is defined by own-sheet equality,

\[
\rho_{r,+}=\rho_{m,+},\qquad
|\rho_{r,-}|=|\rho_{m,-}|,
\]

then

\[
\boxed{a_*=R_+/M_+},\qquad
\boxed{b_*=R_-/M_-}.
\]

Combining this with the already-proved no-shell junction theorem `a_*=b_*` yields the matter compatibility condition

\[
\boxed{\frac{R_+}{M_+}=\frac{R_-}{M_-}.}
\]

This is a useful new selector/falsifier.

If the charge-ratio condition holds, the transition scale and the radiation modulus are fixed entirely by matter-sector data and the radiation scale `K`:

\[
\boxed{
\delta_*
=\sqrt{(R_+/M_+)^2+K}
 -\sqrt{(R_+/M_+)^2-K}
}
\]

and the dust scale is simultaneously fixed by

\[
\boxed{L=K\,M_+/R_+=K\,M_-/R_-}.
\]

No new gravitational Cauchy pair is introduced.

If the charge ratios do not agree, then **simultaneous own-sheet matter-radiation equality + sharp common-time C1 junction is impossible** in this branch.  One must instead allow different transition times, a non-sharp interpolation, a surface layer, or change the endpoint dynamics.

This is not yet a published Janus theorem because the audited papers do not impose this mixed-fluid equality law at the transition.  It is a Born--Janus completion theorem conditional on independent own-sheet conservation and the equality criterion.

---

## Iteration 1 — Distinguish the two transitions

The 2025 variable-constants paper describes:

1. an early transition between a variable-constants regime and a classical radiative regime, triggered when inter-hadron spacing crosses the Compton scale;
2. a later schematic radiative-to-matter era change.

The first is placed around `10^-6--10^-5 s` in that paper; the later matter boundary is not given a comparable derived junction equation.

**Status:** `SOURCE_JANUS`.

---

## Iteration 2 — Correct the previous possible identification

The `a_*` appearing in the current radiation-to-dust C1 junction is the **later radiation/matter boundary**, not automatically the hadron/Compton transition.

**Status:** `PROVED_HERE` as a scope correction from source chronology.

Therefore using the 10 TeV hadron/Compton criterion directly to fix the radiation/dust `delta` would conflate two different regime changes.

**Status:** `REFUTED` as that identification.

---

## Iteration 3 — Own-sheet continuity equations

For a minimally coupled perfect fluid on its own FLRW readout,

\[
\dot\rho+3H(\rho+p)=0.
\]

**Status:** `KNOWN_THEOREM` from covariant stress conservation.

For noninteracting dust and radiation this integrates to

\[
\rho_m a^3=M=\text{const},\qquad
\rho_r a^4=R=\text{const}.
\]

**Status:** `KNOWN_THEOREM`.

---

## Iteration 4 — Apply to the plus readout

Define positive matter-sector charges `M_+,R_+>0` by

\[
\rho_{m,+}=M_+/a^3,
\qquad
\rho_{r,+}=R_+/a^4.
\]

**Status:** `PROVED_HERE` under independent own-sheet perfect-fluid conservation.

---

## Iteration 5 — Apply to the minus readout

Use positive magnitudes for the negative-energy sheet:

\[
|\rho_{m,-}|=M_-/b^3,
\qquad
|\rho_{r,-}|=R_-/b^4,
\qquad M_-,R_->0.
\]

**Status:** `PROVED_HERE` under the same conservation assumption; sign convention separated from magnitude.

---

## Iteration 6 — Plus equality scale

If the physical transition criterion is

\[
\rho_{r,+}=\rho_{m,+},
\]

then

\[
R_+/a_*^4=M_+/a_*^3.
\]

For `a_*>0`,

\[
\boxed{a_*=R_+/M_+}.
\]

**Status:** `PROVED_HERE` conditional on the equality criterion.

---

## Iteration 7 — Minus equality scale

Likewise

\[
|\rho_{r,-}|=|\rho_{m,-}|
\]

gives

\[
\boxed{b_*=R_-/M_-}.
\]

**Status:** `PROVED_HERE` conditional on the equality criterion.

---

## Iteration 8 — Combine with geometric C1 junction

The previous no-shell theorem gives

\[
a_*=b_*.
\]

Hence

\[
\boxed{R_+/M_+=R_-/M_-}.
\]

**Status:** `PROVED_HERE` under simultaneous equality + C1 junction assumptions.

---

## Iteration 9 — Interpretation of the charge-ratio condition

The equality condition is not an extra gravitational degree of freedom.  It is a relation among matter integration constants.

**Status:** `PROVED_HERE` at the canonical bookkeeping level provided the matter charges are initial data in the two already-admitted independent matter sectors.

It may nevertheless be a strong fine-tuning requirement if no symmetry/dynamics enforces it.

**Status:** `CONJECTURE` regarding naturalness.

---

## Iteration 10 — Conditional elimination of `delta`

When the ratio condition holds, define

\[
a_{eq}:=R_+/M_+=R_-/M_-.
\]

The previous radiation common-point formula gives

\[
\boxed{
\delta_{eq}=\sqrt{a_{eq}^2+K}-\sqrt{a_{eq}^2-K}.
}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 11 — Conditional dust scale

The C1 junction relation `L=K/a_*` becomes

\[
\boxed{L=K M_+/R_+=K M_-/R_-.}
\]

**Status:** `PROVED_HERE`.

Thus the dust first-integral scale is not independent once the radiation scale and equality matter charges are fixed.

---

## Iteration 12 — DOF audit

The selector uses:

- `K`: background/radiation branch scale already present;
- `R_±,M_±`: integration constants of the two independent matter sectors already admitted by the architecture;
- no new gravitational coordinate or momentum.

Therefore it does not by itself add a gravitational canonical pair.

**Status:** `PROVED_HERE` as phase-space bookkeeping, not a full global Dirac theorem.

---

## Iteration 13 — First falsifier

If

\[
R_+/M_+\ne R_-/M_-,
\]

then simultaneous equality implies `a_* != b_*`, while the sharp C1 junction requires `a_*=b_*`.

Therefore the assumptions are incompatible.

**Status:** `PROVED_HERE` no-go in this junction class.

---

## Iteration 14 — Minimal assumptions that can be changed

A failure of the ratio condition can be escaped by changing at least one of:

1. simultaneous transition on the two sheets;
2. equality-of-own-sheet radiation and matter as the transition criterion;
3. sharp C1/no-shell matching;
4. the piecewise radiation/dust first integrals;
5. the one-parent common-time endpoint reconstruction.

**Status:** `PROVED_HERE` logical exhaustion relative to the assumptions used.

---

## Iteration 15 — Do not identify decoupling with equality silently

The 2025 Janus text assumes decoupling occurs at the same time in both populations, but this is not the same statement as matter-radiation equality.

**Status:** `SOURCE_JANUS` for simultaneous decoupling; `PROVED_HERE` for the logical distinction.

No equality law is imported from that sentence.

---

## Iteration 16 — Projective source factor at equality

The projective radiation source coefficient is

\[
V_R=b/a.
\]

At the simultaneous equality/C1 point,

\[
V_R=1,
\]

which equals the dust value.

**Status:** `PROVED_HERE`.

Thus the source-normal projective layer and the endpoint equality layer remain mutually compatible.

---

## Iteration 17 — Inverse-coframe separation at equality

For isotropic coframes,

\[
\mathcal K=(1/a-1/b)I.
\]

At `a=b=a_eq`,

\[
\boxed{\mathcal K=0}.
\]

**Status:** `PROVED_HERE`.

This gives a natural geometric marker for the junction, although it does not yet derive why matter equality should occur exactly at `mathcal K=0`.

---

## Iteration 18 — Possible selector equation without EOS labels in gravity

The transition can be stated using matter scalars, e.g.

\[
\Phi_+=\rho_{r,+}-\rho_{m,+}=0,
\qquad
\Phi_-=|\rho_{r,-}|-|\rho_{m,-}|=0,
\]

while the gravitational reconstruction itself remains universal.

**Status:** `CONJECTURE` as a physical completion rule.

This is preferable to inserting an EOS label directly into the gravitational readout.

---

## Iteration 19 — Covariance warning

A local equation `rho_r-rho_m=0` is a scalar criterion only after the fluid four-velocities/rest frames and density scalars are covariantly defined.  In a general inhomogeneous spacetime, the transition hypersurface may not be common or even smooth.

**Status:** `KNOWN_THEOREM`/standard fluid-geometric caution; full Born--Janus realization `OPEN`.

---

## Iteration 20 — Relation to source-target embedding

If `Phi=0` defines the transition hypersurface, it could replace an arbitrary embedding section by a matter-defined physical section near equality.

**Status:** `CONJECTURE`.

A valid implementation must show that this does not turn the gauge/embedding zero-DOF coordinate into a new propagating clock field.

---

## Iteration 21 — Rank test to perform

The Cartan/Holst master should include the transition condition only as a matter-defined matching condition or constrained section, not as a second kinetic scalar.

The direct Legendre analysis must verify that the rank remains the one-parent rank through the junction.

**Status:** `OPEN`.

---

## Iteration 22 — Lean-checkable core

The algebraic theorem

\[
R_+=M_+a_*,\quad R_-=M_-b_*,\quad a_*=b_*
\]

with nonzero `M_±` implies

\[
R_+/M_+=R_-/M_-.
\]

Its converse also constructs a common candidate scale.

These statements are now encoded in `BornJanus/RadiationDustJunction.lean`.

**Status:** formalization pending green CI at the time of this note.

---

## Iteration 23 — Strongest current interpretation

The radiation modulus `delta` is no longer an unexplained free constant **if** a simultaneous matter-defined transition exists and the charge ratios match.  It then becomes a derived function of already-existing matter/background data.

**Status:** `PROVED_HERE` conditional theorem.

It is not yet a prediction because the equality criterion and ratio relation have not been derived from Janus source dynamics.

---

## Iteration 24 — New P0 endpoint question

The most discriminating next calculation is:

\[
\boxed{
\text{derive or refute }R_+/M_+=R_-/M_-
\text{ from the source-target/deck structure.}
}
\]

If JSG/Born/source-target equivariance fixes the ratio, `delta` is genuinely selected without extra gravitational data.  If the two independent matter sectors permit arbitrary unequal ratios, then simultaneous equality is nongeneric and the completion must allow asynchronous or smooth transitions.

**Status:** `OPEN`.

---

# Pass ledger

## `SOURCE_JANUS`
- Early variable-constant/classical-radiation transition is tied to hadron separation versus Compton length in the 2025 proposal.
- The 2025 proposal places that early transition around `10^-6--10^-5 s` and separately depicts later radiation/matter eras.
- It assumes decoupling occurs at the same time in both populations.

## `KNOWN_THEOREM`
- Independently conserved FLRW dust scales as `a^-3`; radiation scales as `a^-4`.

## `PROVED_HERE`
- The hadron/Compton transition and the radiation/dust junction are logically distinct.
- Under independent own-sheet conservation and simultaneous matter-radiation equality, `a_*=R_+/M_+`, `b_*=R_-/M_-`.
- Combined with sharp C1 junction, this requires `R_+/M_+=R_-/M_-`.
- If that relation holds, `a_*`, `L`, and `delta` are functions of existing matter/background charges, with no added gravitational canonical pair.

## `REFUTED`
- Using the early hadron/Compton criterion as though it directly fixed the later radiation/dust junction scale.
- Simultaneous equality + sharp common-time C1 junction with unequal sheet charge ratios.

## `CONJECTURE`
- Matter equality is the physical radiation/dust transition rule in the Born--Janus completion.
- Source-target/JSG/Born structure may enforce the required charge-ratio matching.

## `OPEN`
- Derive/refute the charge-ratio relation from the actual one-parent source-target theory.
- Covariant smooth transition surface in inhomogeneous settings.
- Direct Cartan/Holst rank audit through the transition.
