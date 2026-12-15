# Claim delta - 2026-12-15 (third part): the Janus expansion law against modern data

Source note: `research/derivations/2026-12-15_janus_cosmology_against_modern_data.md`.
Analysis: `research/scripts/janus_cosmology_modern_data.py` (reads clones of `CobayaSampler/sn_data` and
`CobayaSampler/bao_data`; all checks PASS). Lean: `BornJanus/CosmologyKinematics.lean`.
Figure: `research/figures/2026-12-15_janus_cosmology_modern_data.png`. Numbers:
`research/data/2026-12-15_janus_cosmology_modern_data.json`.

| ID | Status | Statement |
|---|---|---|
| BJ-C389 | PROVED_HERE | Petit's exact solution is the dust Friedmann model with `Lambda = 0`, `Omega_eff = 2 q0`, `k = -1`: `d_L H0/c = z + z^2 (1 - q0)/(1 + q0 z + sqrt(1 + 2 q0 z))`, `adot/adot0 = sqrt(1 + 2 q0 z)`, `q(z) = q0 (1+z)/(1 + 2 q0 z)`; for `q0 < 0` the expansion accelerates at all epochs, more in the past, up to `z_max = -1/(2 q0)`. Any mixture of the two kinds of dust stays in this one-parameter family. |
| BJ-C390 | NUMERICAL_EVIDENCE | Likelihoods validated: published flat-LCDM fits reproduced (Pantheon+ 0.331 vs 0.334, DES-SN5YR 0.352, Union3 0.356, JLA 0.294 vs 0.295, DESI DR2 0.2971 and `h r_d = 101.55` vs 0.2975 and 101.54); on JLA the Janus `q0 = -0.067` (-0.092, -0.042), compatible with Petit's `-0.087 +- 0.015`. |
| BJ-C391 | NUMERICAL_EVIDENCE | Supernovae alone, Janus minus flat LCDM (same number of parameters): +8.3 (JLA), +15.4 (Union3), +23.9 (DES-SN5YR), +29.3 (DES-Dovekie), +46.5 (Pantheon+); Petit's `q0`: +8.8 to +69.1. Modern samples move the Janus `q0` to about -0.02. |
| BJ-C392 | NUMERICAL_EVIDENCE | DESI DR2 BAO with free `r_d`: best Janus chi^2 568.6 for 13 points (whole `Lambda = 0` family 223.9; Petit's `q0` 2317.5; LCDM 10.3); without Lyman-alpha 129.5 vs 10.2; ratio `D_M/D_H` alone 26.0 vs 5.9. |
| BJ-C393 | NUMERICAL_EVIDENCE | Model-independent: `adot(2.33)/adot(0.934) = 1.187 +- 0.019` from the DESI radial BAO (`r_d`, `H0` and curvature cancel): deceleration between the two at 9.6 sigma, mean `q = +0.32 +- 0.03`; every Janus solution gives less than 1 (0.843 for Petit's `q0`). Rests mainly on the Lyman-alpha point (galaxies only: 1.072 +- 0.045). |
| BJ-C394 | NUMERICAL_EVIDENCE | Supernovae and BAO together, Janus minus LCDM: +603.8 (Pantheon+), +574.7 (DES-SN5YR), +588.0 (DES-Dovekie), +569.0 (Union3). |
| NG-121 | PROVED_HERE (model), NUMERICAL_EVIDENCE (data) | The published Janus expansion law (and the whole family `a^2 a'' = const`) is excluded by geometric data alone, independently of `H0`, of the BAO ruler and of the early universe; its prediction of a stronger acceleration in the past is contradicted by DESI. |

Status changes:

| ID | Change |
|---|---|
| SOURCE_JANUS claim "the expansion law fits the supernova data" (D'Agostini & Petit 2018) | True for JLA alone with Janus 8.3 worse than LCDM; `REFUTED` with the samples of 2022-2026 and with BAO (NG-121). |
| SOURCE_JANUS claim "DESI confirms that the acceleration was stronger in the past" (manuscript of April 2025) | `REFUTED`: DESI's radial distances show a deceleration at `z > 1` (BJ-C393). |
| BJ-C386 | The amount of negative mass derived from `q0 = -0.087` rests on a law that the data exclude; the dilution argument of NG-120 holds a fortiori with the `q0` near -0.02 preferred by modern supernovae. |

Open: a late-time Janus law that decelerates at `z > 1` and accelerates today, derived from the two-sheet
equations (for instance a time-dependent ratio of the two scale factors); the CMB, which the programme leaves as
work in progress.
