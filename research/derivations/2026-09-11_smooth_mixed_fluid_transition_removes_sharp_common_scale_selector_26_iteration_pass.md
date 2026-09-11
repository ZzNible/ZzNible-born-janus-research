# Smooth mixed-fluid transition audit — why the sharp common-scale selector is not generic

**Date:** 2026-09-11

## Executive result

The immediately preceding sharp-junction passes found a mathematically clean conditional selector:

\[
\text{pure radiation branch}\;\longrightarrow\;\text{pure dust branch}
\]

with common-time `C^1` matching forces

\[
a_*=b_*,\qquad L=K/a_*,
\]

and can then fix the radiation integration modulus `delta` once `a_*` is supplied.

This pass stress-tests that result against the more physical possibility that dust and radiation coexist through a finite transition interval.

The projective source Jacobian immediately gives a stronger and simpler result.  For a mixture

\[
\rho=\rho_m+\rho_r,
\qquad
p=\rho_r/3,
\]

the already-derived universal isotropic pullback

\[
\rho_X/J=\rho+3(\Omega-1)p,
\qquad \Omega=b/a,
\]

becomes

\[
\boxed{
\rho_X/J=\rho_m+\Omega\rho_r.
}
\]

The pressure channel is

\[
\boxed{
p_X/J=\Omega\rho_r/3.}
\]

Thus the projective chain rule simultaneously assigns the Janus dust coefficient `1` and radiation coefficient `Omega=b/a` to the two components **without any discrete era label and without requiring `a=b` at matter-radiation equality**.

This changes the interpretation of the previous sharp-junction result:

\[
\boxed{
\texttt{REFUTED as a generic selector: matter-radiation transition must pass through }a=b\texttt{ and thereby fix }\delta.
}
\]

The theorem `a_*=b_*` remains correct in its explicitly declared **piecewise pure-era, instantaneous, common-time, C1 no-shell** class.  It is simply not generic once the source is treated as the physically natural mixed fluid.

This is favorable for the projective source construction but unfavorable for using equality to select the endpoint modulus.  `delta` therefore remains genuinely open.  The next physical selector must come from endpoint/global/deck/initial-boundary structure, not from source-factor continuity alone.

---

## Iteration 1 — Re-state the universal source map

The isotropic projective metric Jacobian gives

\[
\rho_X=J[\rho+3(\Omega-1)p],
\qquad
p_X=J\Omega p.
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 2 — Insert a dust+radiation mixture

For noninteracting dust and radiation,

\[
\rho=\rho_m+\rho_r,
\qquad
p=p_m+p_r=\rho_r/3.
\]

**Status:** `KNOWN_THEOREM` for the perfect-fluid decomposition, under the stated noninteraction assumption.

---

## Iteration 3 — Density source separates automatically

Substitution gives

\[
\rho_X/J
=\rho_m+\rho_r+(\Omega-1)\rho_r.
\]

Hence

\[
\boxed{\rho_X/J=\rho_m+\Omega\rho_r.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 4 — Pressure source separates automatically

Since only radiation carries pressure,

\[
p_X/J=\Omega p=\Omega\rho_r/3.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 5 — Endpoint recovery is componentwise

If `rho_r=0`,

\[
\rho_X/J=\rho_m,
\]

the dust coefficient is `1`.

If `rho_m=0`,

\[
\rho_X/J=\Omega\rho_r,
\]

the radiation coefficient is `Omega`.

**Status:** `PROVED_HERE`, matching the audited `SOURCE_JANUS` pure-era endpoints.

---

## Iteration 6 — No EOS switch parameter is needed

The same gravitational Jacobian acts on the total stress tensor.  The different coefficients arise because dust and radiation contribute differently to pressure, not because gravity is told which era it is in.

**Status:** `PROVED_HERE` in the projective metric-chain-rule completion.

This is structurally cleaner than inserting an external `alpha=0/1` era switch into the field equation.

---

## Iteration 7 — Continuous equation-of-state form

For an effective `w=p/rho`, the same source factor is

\[
\Upsilon_w=1+3w(\Omega-1).
\]

As `w` changes continuously from `1/3` to `0`,

\[
\Upsilon_w:\Omega\to1
\]

continuously at fixed nonunit `Omega`.

**Status:** `PROVED_HERE`.

---

## Iteration 8 — Source continuity does not require `Omega=1`

For a smooth mixture, there is no discontinuous replacement

\[
V=\Omega\mapsto V=1.
\]

Instead the total source continuously changes its radiation/dust composition.

Therefore continuity of the physical total source does not imply

\[
\Omega=1.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Scope of the previous common-scale theorem

The theorem

\[
a_*=b_*
\]

was obtained by matching two different **pure-era first integrals** instantaneously:

\[
\dot a_R^2=c^2(1-K/a^2)
\]

to

\[
\dot a_D^2=c^2(1-L/a),
\]

and similarly for `b`.

**Status:** previous `PROVED_HERE`.

It remains correct under exactly those hypotheses.

---

## Iteration 10 — Why it is not generic

During coexistence of dust and radiation, the evolution equation is not equal to either pure-radiation or pure-dust first integral.  Matching those two asymptotic formulas at one instant is therefore not required.

**Status:** `PROVED_HERE` logical consequence.

The actual mixed first integral must be derived from the final source-target master.

---

## Iteration 11 — Generic-selector inference is refuted

Thus the inference

\[
\text{radiation-to-matter transition}\Rightarrow a=b
\]

is not valid without the sharp piecewise assumption.

**Status:** `REFUTED` as a generic claim.

---

## Iteration 12 — Matter equality also does not require common scale

Own-sheet equality may occur when

\[
\rho_{r,+}=\rho_{m,+}
\]

and separately when

\[
|\rho_{r,-}|=|\rho_{m,-}|.
\]

Those conditions alone determine sheet-specific equality scales from matter charges; they do not impose `a=b`.

**Status:** `PROVED_HERE`.

The ratio condition derived in the previous pass is required only if simultaneous equality is combined with the sharp common-scale junction theorem.

---

## Iteration 13 — Downgrade the charge-ratio selector

The relation

\[
R_+/M_+=R_-/M_-
\]

is therefore not a generic requirement of a smooth one-parent completion.

**Status:** `REFUTED` as a universal requirement; still `PROVED_HERE` conditionally in the simultaneous-equality + sharp-C1 subclass.

---

## Iteration 14 — Important source audit correction

The 2025 variable-constants paper gives a physical criterion for the *earlier* variable-constant/classical-radiation transition: inter-hadron spacing crossing the Compton scale.  It does not derive the later radiation/dust junction law used in the sharp benchmark.

**Status:** `SOURCE_JANUS` for the criterion; `PROVED_HERE` for the scope distinction.

---

## Iteration 15 — The projective map predicts a mixed source law

For the minus matter as seen through the plus parent equation, the completion predicts schematically

\[
\boxed{
\text{cross density}\propto J(\rho_{m,-}+\Omega\rho_{r,-})
}
\]

in the isotropic aligned-frame benchmark.

**Status:** `PROVED_HERE` as a consequence of the completion's chain rule, not `SOURCE_JANUS`.

The reverse-sheet formula follows by sheet exchange with the corresponding inverse ratio.

---

## Iteration 16 — This is a new falsifiable interpolation

The 2021 source separately fixes the pure dust and pure radiation coefficients but does not, in the audited passages, give a unique simultaneous mixed-fluid interpolation derived from an action.

The projective completion supplies one:

\[
\rho_m+\Omega\rho_r.
\]

**Status:** `CONJECTURE` as a physical Janus completion law; its algebraic derivation from the proposed projective readout is `PROVED_HERE`.

---

## Iteration 17 — Bianchi advantage

Because the two components enter through one stress tensor and one variational metric chain rule, a smooth change in composition does not require changing the gravitational action or manually switching the coupling map.

**Status:** `PROVED_HERE` at the variational structural level, assuming the source-target reconstruction is Diff-equivariant as in the existing Ward theorem.

---

## Iteration 18 — Delta is not selected by source continuity

Since source continuity works at arbitrary `Omega`, the radiation relative-origin modulus `delta` is not fixed merely by demanding a smooth dust/radiation source transition.

**Status:** `PROVED_HERE`.

This removes the most attractive but overly strong interpretation of the previous sharp junction.

---

## Iteration 19 — What can still select `delta`

Surviving candidate mechanisms are:

- a global endpoint/deck boundary condition;
- primordial symmetric-branch matching;
- a source-target Born/JSG anchoring condition;
- regularity at a global turning/topological connection;
- strong-field or asymptotic calibration shared with the cosmological endpoint.

**Status:** `CONJECTURE` list of candidate selectors.

---

## Iteration 20 — JSG does not currently fix abundance ratios

The audited JSG grading constrains transformation properties of momenta/charges under discrete components.  It does not, by itself, provide an equation fixing cosmological dust/radiation abundance ratios on the two sheets.

**Status:** `PROVED_HERE` as a source/architecture scope statement from the currently audited JSG material; a stronger abundance theorem is `OPEN`.

---

## Iteration 21 — Primordial symmetry is more promising but unproved

The 2025 paper explicitly says the strong asymmetry is believed to arise from an instability of the coupled equations in the variable-constant regime and that this issue was still under study there.

**Status:** `SOURCE_JANUS`.

Therefore deriving present mixed-fluid charge relations from primordial exchange symmetry is not currently available as a published theorem.

---

## Iteration 22 — Better next cosmological calculation

Instead of sewing pure solutions, derive the mixed homogeneous equations directly from

\[
S_m[g,\psi_m,\psi_r]
\]

and the projective chain rule, keeping both `rho_m` and `rho_r` nonzero.

Then derive the relational equation for

\[
b=B(a)
\]

through the whole transition interval.

**Status:** `OPEN`.

---

## Iteration 23 — Potentially decisive outcome

If the mixed relational ODE possesses a unique regular continuation from the radiation branch once ordinary matter charges are fixed, then `delta` could cease to be an independent free modulus even though the sharp junction does not fix it.

**Status:** `CONJECTURE`.

If instead the mixed ODE retains an arbitrary independent integration constant not determined by the one-parent state, that is evidence of an endpoint predictivity failure.

---

## Iteration 24 — Lean formalization

The identities

\[
\rho+3(\Omega-1)p
=\rho_m+\Omega\rho_r
\]

for `rho=rho_m+rho_r`, `p=rho_r/3`, and

\[
p_X/J=\Omega\rho_r/3
\]

have been added to `BornJanus/ProjectiveRadiation.lean`.

**Status:** pending green CI at the time of this note.

---

## Iteration 25 — Updated hierarchy of transition results

1. **Exact algebraic source interpolation:** `PROVED_HERE`.
2. **Sharp pure-era C1 common-scale theorem:** `PROVED_HERE` in its subclass.
3. **Common-scale transition as generic physics:** `REFUTED`.
4. **Matter-equality charge ratio as universal constraint:** `REFUTED`; conditional only.
5. **Unique smooth mixed endpoint evolution:** `OPEN`.

---

## Iteration 26 — New frontier

The P0 cosmological endpoint question should now be phrased as:

\[
\boxed{
\text{Can one derive a unique one-parent mixed-fluid }B(a)\text{ using the projective source law,}
}
\]

\[
\boxed{
\text{with the pure radiation and dust Janus equations as asymptotic limits, without a second gravitational integration constant?}
}
\]

That calculation is more physical and more discriminating than imposing an instantaneous era switch.

---

# Pass ledger

## `PROVED_HERE`
- Projective source map sends a dust+radiation mixture to `rho_m + Omega rho_r` (after the common volume factor) and `Omega rho_r/3` in pressure.
- Pure dust and radiation coefficients emerge componentwise from one universal map.
- Smooth source interpolation does not require `Omega=1`.
- The sharp common-scale theorem remains valid only in its piecewise pure-era C1 subclass.
- Source continuity alone does not select `delta`.

## `SOURCE_JANUS`
- Pure dust endpoint `V=W=1`.
- Pure radiation endpoint `V=b/a`, `W=a/b`.
- Early hadron/Compton criterion belongs to the variable-constant/classical-radiation transition, not a derived later dust junction.
- The 2025 paper states the primordial strong asymmetry mechanism remained under study.

## `REFUTED`
- Generic radiation-to-matter transition necessarily satisfies `a=b`.
- Sheet abundance-ratio equality is universally required by the one-parent architecture.
- The sharp-junction mechanism generically selects the radiation modulus.

## `CONJECTURE`
- The mixed projective source law is the appropriate nonlinear completion of the separate published pure-era couplings.
- A unique regular mixed-fluid endpoint continuation may select the remaining cosmological branch modulus.

## `OPEN`
- Derive coefficient-complete mixed FLRW equations from the one-parent graph/master.
- Test uniqueness of the relational endpoint through the mixed era.
- Connect that result to the manifest Cartan/Holst source-target action and global deck boundary conditions.
