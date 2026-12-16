# What a Janus expansion would need

Pass of 2026-12-16. Status tags as in `STATUS.md`. Follows NG-121
(`2026-12-15_janus_cosmology_against_modern_data.md`), which excluded the published law `a^2 a'' = const` and
left one exit: a late-time expansion that decelerates at `z > 1` and accelerates today, produced by the other
sheet (for instance through a ratio of the two scale factors that changes with time).

- Script: `research/scripts/janus_expansion_requirements.py` (checks K1-K3, F1-F3; about 10 minutes; numbers in
  `research/data/2026-12-16_janus_expansion_requirements.json`). Same public likelihood data as NG-121
  (CobayaSampler `sn_data` commit `61d9643`, `bao_data` commit `bb0c1c9`): Pantheon+ (1590 light curves) and
  DESI DR2 BAO (13 distances, ruler length free), DES-SN5YR as a check.
- Lean: `BornJanus/ExpansionRequirements.lean` (algebraic kernels, 14 theorems).
- Figure: `research/figures/2026-12-16_janus_expansion_requirements.png` (French labels; replica script
  `research/scripts/plot_janus_expansion_requirements.py`).

## 0. Result in five lines

1. In the published two-sheet equations our expansion sees only the constant `E`: the sign of the acceleration
   is locked, whatever the ratio of the scale factors, `c-bar`, `G` or `c` do in time (BJ-C395).
2. The data show that the sign changed: deceleration between `z = 2.33` and `0.93` (DESI, 9.6 sigma) and
   acceleration since `z = 0.93`, found with a free expansion rate and free curvature (chi-square cost 62.7 of
   forbidding it) (BJ-C396). The exit left by NG-121 is closed for the published system.
3. With our baryons as the only attractive matter, the matter or radiation of the other sheet can slow our
   expansion by at most 4 % between those two epochs; DESI measures 19 % (7.4 sigma) (BJ-C397). No mixture of
   separately conserved negative fluids, whatever their equations of state, can produce the observed sequence
   (BJ-C398).
4. Fits with baryons only and a negative fluid of any constant or time-varying equation of state are 349 to 440
   worse than flat LCDM; a negative density of free shape does better only by placing spikes at the seven
   redshifts where DESI measures (BJ-C399).
5. **What it would take (NG-122):** either a negative sector that appears and fades around `z = 0.8` with no
   equation behind it, or an attractive matter at least 3.6 times the baryons (0.4 to 0.8 in the fits, 8 to 16
   times), that is a dark matter of the ordinary, attractive kind, which the model was built to remove.

---

## 1. Setting

Write `x = 1 + z`. Whatever the other sheet does, it enters our Friedmann equation through the density that our
sheet feels, `Omega_neg(z) >= 0`, with a minus sign (it repels our matter). With `Omega_M` the attractive matter
(the baryons in Janus), `Omega_r` the radiation and `Omega_k` the curvature term, in units of today's critical
density:

```text
E^2(z) = H^2/H0^2 = Omega_M x^3 + Omega_r x^4 + Omega_k x^2 - Omega_neg(z),
adot^2/adot0^2   = E^2/x^2 = Omega_M x + Omega_r x^2 + Omega_k - g(z),        g = Omega_neg / x^2,
Omega_k          = 1 - Omega_M - Omega_r + Omega_neg(0)   >=   1 - Omega_M - Omega_r       (sum rule).
```

Any expansion history can be written this way; the only physical input is `Omega_neg >= 0`. With baryons only,
`Omega_M = Omega_b = 0.049` (CMB value, [Planck 2018](https://doi.org/10.1051/0004-6361/201833910)); fast radio
bursts measure the same baryon density today without any early-universe input,
`Omega_b h70 = 0.051` (+0.021, -0.025 at 95 %) ([Macquart et al. 2020](https://doi.org/10.1038/s41586-020-2300-2)).
The sum rule forces `Omega_k >= 0.95` (Lean `sum_rule_curvature`).

## 2. The published equations lock the sign of the acceleration

**BJ-C395 - Status: PROVED_HERE.** Lean `our_sheet_sees_only_E`, `acceleration_sign_locked`.

In the dust system of [Petit, Margnat & Zejli (2024)](https://doi.org/10.1140/epjc/s10052-024-13569-w) our
sheet obeys `a^2 a'' = -(4 pi G/c^2) E` (their eq. 96a) with `E = rho c^2 a^3 + rho-bar c-bar^2 a-bar^3`
constant (eq. 94). Our equation contains only `E`: two histories of the other sheet with the same `E` give our
sheet the same `a^2 a''`, so a ratio `a-bar/a` or a speed `c-bar` that changes with time does nothing for us.
Even if `G` and `c` varied on our sheet, `k = 4 pi G/c^2 > 0` at every epoch and `a^2 a'' = -k E` keeps the sign
of `-E`: the system allows a universe that accelerates forever (`E < 0`, Petit's choice) or decelerates forever
(`E > 0`), never a transition. If varying constants made `E` itself vary, the felt density would no longer be
dust, which is the general case of sections 4 to 6.

## 3. The data need a transition

**BJ-C396 - Status: NUMERICAL_EVIDENCE.** Script check `K2`.

- Deceleration before `z = 0.93`: `adot(2.33)/adot(0.934) = 1.187 +- 0.019` from the DESI radial BAO alone,
  without `H0`, ruler length or curvature (BJ-C393): 9.6 sigma above 1.
- Acceleration since `z = 0.93`, without a model: the expansion rate is a free function (`E(z)` piecewise linear
  through 12 nodes, 11 free values) with free curvature, fitted to Pantheon+ and DESI. The best fit has
  `adot(0.934)/adot0 = 0.886` and `Omega_k = 0.00`; forcing `adot(0.934) >= adot0` (no net acceleration since
  `z = 0.93`) costs a chi-square of 62.7 (61.6 with 22 nodes), about 7.9 sigma.

So `a''` changed sign between `z` of about 2 and today. With BJ-C395 the published two-sheet system is excluded
whatever the other sheet does, as long as its compatibility relation holds.

## 4. The matter of the other sheet cannot brake

**BJ-C397 - Status: PROVED_HERE (bound), NUMERICAL_EVIDENCE (data).** Script check `K1`; Lean `g_drop_identity`,
`component_g_nondecreasing`, `adot_ratio_ceiling`, `ceiling_below_desi`, `g_drop_positive`.

Subtract the comoving-speed equation at `z1 = 0.934` from the one at `z2 = 2.33`; curvature cancels. With
`X = adot^2(z1)/adot0^2` and `R = adot(z2)/adot(z1)`:

```text
g(z1) - g(z2) = (R^2 - 1) X - Omega_M (z2 - z1) - Omega_r (x2^2 - x1^2).
```

A felt component with equation of state `w` has `g'(z)/g = (3w + 1)/x`: it never decreases toward the past if
`w >= -1/3`. The other sheet's dust is felt as dust (`w = 0`) whatever `a-bar(t)` does: in the published system
our sheet sees `E/a^3` (integrate `a^2 a'' = -k E` once). Its radiation, through the factor `sqrt(|g-bar|/|g|)` of
the field equations with constant `c-bar`, is felt with `w = (1/3) dln(a-bar)/dln(a)`, not negative while that
sheet expands. For all of these `g(z2) >= g(z1)`, hence the ceiling

```text
R^2 <= 1 + [Omega_M (z2 - z1) + Omega_r (x2^2 - x1^2)] / X.
```

With baryons only and `adot(0.934) = 0.886 adot0` (section 3): `R <= 1.043`. DESI: `1.187 +- 0.019`, 7.4
sigma above the ceiling. The ceiling reaches DESI's 2-sigma value only if `adot(0.934) < 0.47 adot0` (the free
fits give 0.886) or if the attractive matter is at least `Omega_M = 0.18` (0.23 for the central value), 3.6
times the baryons; the fast-radio-burst census allows at most about 0.07. Doubling the baryons (`Omega_M = 0.1`)
still leaves the ceiling at 1.086, 5.2 sigma below.

## 5. No mixture of conserved negative fluids can do it

**BJ-C398 - Status: PROVED_HERE (logic), NUMERICAL_EVIDENCE (inputs).** Script check `K3`; Lean
`two_fluid_lagrange`, `three_fluid_lagrange`, `three_fluid_log_convex`, `convex_no_interior_peak`,
`no_rise_then_fall`.

A negative fluid with `w < -1/3` escapes section 4. Take any mixture of separately conserved negative fluids,
each with a constant `w_i` (any number, any values). With `s = ln x`, `g(s) = sum c_i exp(n_i s)`, `c_i >= 0`,
`n_i = 3 w_i + 1`, and

```text
g g'' - g'^2 = sum_{i<j} c_i c_j (n_i - n_j)^2 exp((n_i + n_j) s) >= 0     (Lagrange identity),
```

so `ln g` is convex in `s`: on any interval it never exceeds both of its end values. The data ask for the
opposite:

- rise: `g(z1) - g(0) = 1 - X + Omega_M z1 + Omega_r (x1^2 - 1) > 0` as soon as `adot(0.934) < 1.023 adot0` with
  baryons only; the free fit of section 3 gives 0.886, and forcing `adot(0.934) >= 1.023 adot0` costs 87.3
  (86.0 with 22 nodes);
- fall: `g(z1) - g(z2) > 0` (section 4) as long as `Omega_M < 0.18`.

`g` would need a maximum inside `[0, 2.33]`: impossible for any such mixture, whatever the curvature. Converted
into a history (figure, panel b), the felt negative density divided by `(1+z)^2` must grow by 0.28 from today to
a maximum near `z = 0.76` and fall back to 0.04 by `z = 2.33`. Petit's negative dust
gives a straight line `0.223 z` that keeps rising.

## 6. Fits with a free negative sector

**BJ-C399 - Status: NUMERICAL_EVIDENCE.** Script checks `F1`, `F2`.

Pantheon+ and DESI DR2, baryons only, curvature from the sum rule, chi-square minus that of flat LCDM (1416.2):

| felt negative sector | chi-square excess |
|---|---|
| one fluid, constant `w` (global search; the best is no negative fluid at all) | +439.5 |
| one fluid, `w = w0 + wa (1 - a)` (can rise then fall) | +364.8 (DES-SN5YR: +349.4) |
| free shape, nodes 0.1 to 0.4 apart (11 nodes) | +320 |
| free shape, nodes 0.16 apart (16) | +274 |
| free shape, nodes 0.12, 0.08, 0.06 apart (21, 31, 41) | +192, +148, +74 |

The free shape is any non-negative function, piecewise linear between the nodes, with no conservation law. Its
excess falls as sharper features are allowed, and the sharpest fit shows how: at 41 nodes and `z >= 0.6` the
felt density is zero at 23 of 31 nodes, the expansion runs up to 1.76 times faster than in LCDM, the curvature
term is 2.26, and the density is non-zero only at nodes within 0.07 of the DESI redshifts (0.706, 0.934, 1.321,
1.484, 2.33), where it spikes so that the expansion rate matches the measurement there. Such a history has no
physical counterpart: a felt density that switches on and off within 0.06 in redshift precisely where a survey
happens to measure. The data alone therefore cannot exclude a negative sector shaped at will; sections 2, 4 and 5
are what excludes the physically defined ones.

## 7. What it would take

**BJ-C400 - Status: NUMERICAL_EVIDENCE.** Script check `F3`.

Free the attractive matter `Omega_M` (curvature from the sum rule, negative sector as in section 6). The free
shapes then reach 14 to 16 below flat LCDM; the table gives the smallest `Omega_M` whose fit stays within a
chi-square of 9 of that best value.

| negative sector | `Omega_M` needed | in baryon units |
|---|---|---|
| ceiling of section 4 (no fit, DESI at 2 sigma) | >= 0.18 | 3.6 |
| free shape, 21 nodes | >= 0.4 (0.3 gives +11.8 above LCDM) | 8 |
| free shape, 11 nodes | >= 0.8 (0.7 gives -0.1) | 16 |
| `w0-wa` fluid | none: still +10.3 above LCDM at `Omega_M = 8`, 88 % of it cancelled by the negative fluid | more than 160 |

What fails is the combination of three features that define the model: the sum rule (which forces
`Omega_k >= 0.95`), no positive-energy component besides matter, and the baryons as the only attractive matter.

## 8. Conclusion

**NG-122 - No two-sheet expansion with the baryons as the only attractive matter.**

1. The published equations lock the sign of `a''` (BJ-C395), and the data show it changed (BJ-C396): the
   published system is excluded whatever the other sheet does, including a time-dependent ratio of the scale
   factors, a varying `c-bar` or varying constants.
2. The matter and radiation of the other sheet cannot produce DESI's deceleration (ceiling 1.043 against
   1.187 +- 0.019, BJ-C397).
3. No mixture of separately conserved negative fluids, whatever their equations of state, can produce the
   observed sequence (BJ-C398).
4. Time-varying negative fluids fit 349 to 365 worse than flat LCDM; free shapes improve only through spikes at
   the measured redshifts (BJ-C399).

Reading. A Janus expansion would need one of two things, neither in the Janus papers: a negative sector whose
felt density appears and fades around `z = 0.8` (energy flowing into it and back out, with no equation to say
why), or an attractive dark matter of at least 0.18 and in practice 0.4 to 0.8 of the critical density, which is
what the model was built to replace and which NG-120 showed negative mass cannot replace in bound systems.
Adding a positive dark energy instead brings back LCDM. Together, NG-120, NG-121 and NG-122 cover the two places
where the programme claims agreement with observations: bound systems and the expansion.

## 9. Reproduce

```text
git clone https://github.com/CobayaSampler/sn_data && git clone https://github.com/CobayaSampler/bao_data
python3 research/scripts/janus_expansion_requirements.py --sn sn_data --bao bao_data     # numpy, scipy
python3 research/scripts/plot_janus_expansion_requirements.py                            # figure from the JSON
```

## References (DOIs checked)

- J.-P. Petit, F. Margnat, H. Zejli (2024), Eur. Phys. J. C 84, 1226 - https://doi.org/10.1140/epjc/s10052-024-13569-w
- G. D'Agostini, J.-P. Petit (2018), Astrophys. Space Sci. 363, 139 - https://doi.org/10.1007/s10509-018-3365-3
- D. Scolnic et al. (2022), Astrophys. J. 938, 113 - https://doi.org/10.3847/1538-4357/ac8b7a
- D. Brout et al. (2022), Astrophys. J. 938, 110 - https://doi.org/10.3847/1538-4357/ac8e04
- DES Collaboration (2024), Astrophys. J. Lett. 973, L14 - https://doi.org/10.3847/2041-8213/ad6f9f
- DESI Collaboration, M. Abdul Karim et al. (2025), Phys. Rev. D 112, 083515 - https://doi.org/10.1103/tr6y-kpc6
- Planck Collaboration, N. Aghanim et al. (2020), Astron. Astrophys. 641, A6 - https://doi.org/10.1051/0004-6361/201833910
- J.-P. Macquart et al. (2020), Nature 581, 391 - https://doi.org/10.1038/s41586-020-2300-2
