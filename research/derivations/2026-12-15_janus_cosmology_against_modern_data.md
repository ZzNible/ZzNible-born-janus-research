# The Janus expansion law against the supernova and BAO data of 2022-2026

Pass of 2026-12-15, third part. Status tags as in `STATUS.md`.

- Script: `research/scripts/janus_cosmology_modern_data.py` (checks V1-V3, S1, B1, J1, K1; about 3 minutes;
  numbers in `research/data/2026-12-15_janus_cosmology_modern_data.json`). It reads local clones of the public
  likelihood data of [CobayaSampler/sn_data](https://github.com/CobayaSampler/sn_data) (commit `61d9643`) and
  [CobayaSampler/bao_data](https://github.com/CobayaSampler/bao_data) (commit `bb0c1c9`); no data are copied here.
- Lean: `BornJanus/CosmologyKinematics.lean` (algebraic kernels, 8 theorems).
- Figure: `research/figures/2026-12-15_janus_cosmology_modern_data.png` (French labels; replica script
  `research/scripts/plot_janus_cosmology_modern_data.py`).

## 0. Result in five lines

1. The only expansion law that the Janus papers publish for our sheet is a Friedmann model without
   cosmological constant, with a negative effective density (`Omega_eff = 2 q0 < 0`) and negative curvature.
   Its expansion accelerates at every epoch, and more strongly in the past (BJ-C389).
2. The fitting code reproduces the published standard fits of every data set used, and on Petit's own 2014 data
   (JLA) it finds `q0 = -0.067 +- 0.025`, compatible with his `-0.087 +- 0.015` (BJ-C390).
3. Supernovae alone already prefer flat LCDM, by a chi-square difference of 8 (JLA) to 47 (Pantheon+), with the
   same number of free parameters; modern samples pull the Janus `q0` to about -0.02 and put Petit's value 51 to
   69 above LCDM (BJ-C391).
4. The BAO distances of DESI DR2 exclude the law outright: the best Janus solution has a chi-square of 569 for
   13 points, against 10 for LCDM; without the Lyman-alpha point, 130 against 10 (BJ-C392, BJ-C394).
5. Without any model: the radial BAO of DESI show that the expansion was **slowing down** between `z = 2.33` and
   `z = 0.93` (`adot` larger by 19 %, 9.6 sigma). The April 2025 manuscript says DESI confirms a stronger
   acceleration in the past; DESI measures the opposite (BJ-C393). **The published Janus cosmology is excluded
   by geometric data alone, independently of `H0`, of the BAO ruler and of the early universe (NG-121).**

---

## 1. What is tested

[D'Agostini & Petit (2018)](https://doi.org/10.1007/s10509-018-3365-3) fit 740 supernovae with the exact solution
`a = alpha^2 ch^2 u`, `t = (alpha^2/c)(1 + sh(2u)/2 + u)`, `k = -1`, and find `q0 = -0.087 +- 0.015`. The same law
is the dust case of the equations `a^2 a'' = -(4 pi G/c^2) E` (with `E < 0`, as in the 2018 solution) used in
[Petit, Margnat & Zejli (2024)](https://doi.org/10.1140/epjc/s10052-024-13569-w), and the manuscript of April 2025
by Petit and D'Agostini keeps it; that manuscript says the solution "predicts that this acceleration must have
been more important in the past", and that DESI DR2 has just confirmed it (citing the extended dark-energy
analysis of [Lodha et al. 2025](https://doi.org/10.48550/arXiv.2503.14743)). The 2025 manuscript leaves the CMB as
work in progress; nothing here uses it.

**BJ-C389 - Status: PROVED_HERE.** Lean `janus_hubble_rate`, `mattig_terrell`, `janus_deceleration_history`,
`janus_always_accelerating`, `janus_acceleration_stronger_in_past`, `janus_adot_smaller_in_past`,
`janus_zmax_petit`; script check `V1`.

The solution is the Friedmann model with pressureless matter, no cosmological constant, `Omega_eff = 2 q0` and
`Omega_k = 1 - 2 q0` (BJ-C386). Hence, with `s = sqrt(1 + 2 q0 z)`:

```text
d_L H0/c       = z + z^2 (1 - q0) / (1 + q0 z + s)        (Mattig's formula in Terrell's form = Petit's eq.)
H(z)/H0        = (1 + z) s,         adot(z)/adot_0 = s = sqrt(1 + 2 q0 z),
q(z)           = q0 (1 + z) / (1 + 2 q0 z),               z < z_max = -1/(2 q0) = 5.75 for q0 = -0.087.
```

For `q0 < 0`: `q(z) < 0` at every epoch, it becomes more negative toward the past, and the comoving expansion
speed `adot` was smaller in the past. The class `a^2 a'' = const` with any mixture of the two kinds of dust is the
same one-parameter family of `q0`, of either sign: adding positive dark matter would not leave it.

## 2. Data and likelihoods

Conventions of the Cobaya likelihoods (`cobaya/likelihoods/sn`, `base_classes/sn.py`): `d_L = (1 + z_hel)
D_M(z_HD)`; the distance offset (absolute magnitude times `H0`) is profiled; full published covariances.

- JLA, 740 supernovae ([Betoule et al. 2014](https://doi.org/10.1051/0004-6361/201423413)): the data Petit used;
  stretch and colour coefficients free, two offsets split at a host mass of `1e10`.
- Pantheon+, 1590 light curves with `z > 0.01` ([Scolnic et al. 2022](https://doi.org/10.3847/1538-4357/ac8b7a),
  [Brout et al. 2022](https://doi.org/10.3847/1538-4357/ac8e04)), statistical plus systematic covariance.
- DES-SN5YR, 1829 supernovae ([DES Collaboration 2024](https://doi.org/10.3847/2041-8213/ad6f9f)), and its
  recalibration DES-Dovekie, 1820 ([Popovic et al. 2026](https://doi.org/10.1093/mnras/stag632)).
- Union3, 22 redshift bins built from about 2000 supernovae ([Rubin et al. 2025](https://doi.org/10.3847/1538-4357/adc0a5)).
- DESI DR2 BAO, 13 distances from 0.30 to 2.33 ([DESI Collaboration 2025](https://doi.org/10.1103/tr6y-kpc6)),
  with `c/(H0 r_d)` free: only the shape of the distance-redshift relation is used.

**BJ-C390 - Status: NUMERICAL_EVIDENCE.** Script checks `V2`, `V3`. Flat LCDM reproduced: Pantheon+
`Omega_m = 0.331` (published 0.334 +- 0.018), DES-SN5YR 0.352 (0.352 +- 0.017), Union3 0.356 (0.356), JLA 0.294
(0.295 +- 0.034), DESI DR2 0.2971 with `h r_d = 101.55` Mpc (0.2975 +- 0.0086, 101.54 +- 0.73). On JLA the Janus
family gives `q0 = -0.067` (68 % interval -0.092 to -0.042), compatible with Petit's `-0.087 +- 0.015`; the 2018
paper fixed some nuisance choices differently and reports no LCDM fit with the same likelihood.

## 3. Supernovae alone

**BJ-C391 - Status: NUMERICAL_EVIDENCE.** Script check `S1`. Both models have one shape parameter, so the chi-square
difference is minus twice the log of the likelihood ratio (a difference of 10 means 150 times less likely).

| data | best Janus `q0` (68 %) | Janus - LCDM | Petit's `q0` - LCDM | LCDM `Omega_m` |
|---|---|---|---|---|
| JLA (740) | -0.067 (-0.092, -0.042) | +8.3 | +8.8 | 0.294 |
| Union3 (22 bins) | 0 (best of the whole family +0.035, decelerating) | +15.4 | +54.7 | 0.356 |
| DES-SN5YR (1829) | -0.016 (-0.030, -0.001) | +23.9 | +51.0 | 0.352 |
| DES-Dovekie (1820) | -0.027 (-0.040, -0.014) | +29.3 | +52.1 | 0.330 |
| Pantheon+ (1590) | -0.022 (-0.036, -0.007) | +46.5 | +69.1 | 0.331 |

Pantheon+ with `z > 0.023` (1371 supernovae): +49.0; with `z > 0.1` (960): +22.4. The modern samples do not
confirm `q0 = -0.087`: the best Janus solution moves to almost no acceleration, because the law cannot follow a
present acceleration and a past deceleration at once.

## 4. Baryon acoustic oscillations

**BJ-C392 - Status: NUMERICAL_EVIDENCE.** Script check `B1`.

| DESI DR2 | best of the whole `Lambda = 0` family | best Janus (`q0 <= 0`) | Petit's `q0` | flat LCDM |
|---|---|---|---|---|
| 13 distances | chi^2 223.9 (`q0 = +0.10`, decelerating) | 568.6 (Milne limit) | 2317.5 | 10.3 |
| without Lyman-alpha (11) | 122.7 (`q0 = +0.03`) | 129.5 | 277.3 | 10.2 |
| ratio `D_M/D_H` only (6) | 26.0 (`q0 = -0.13`) | 26.0 | 49.8 | 5.9 |

The ratio `D_M/D_H` (the Alcock-Paczynski test) does not involve the length of the BAO ruler at all. Assumption
shared by every line: the BAO feature is a fixed comoving length, as for any feature imprinted early in a
Friedmann universe. A Janus universe that produced no BAO feature would face a different problem.

**BJ-C394 - Status: NUMERICAL_EVIDENCE.** Script check `J1`. Supernovae and BAO together, Janus minus LCDM:
+603.8 (Pantheon+), +574.7 (DES-SN5YR), +588.0 (DES-Dovekie), +569.0 (Union3).

## 5. Without any model: did the expansion accelerate more in the past?

**BJ-C393 - Status: NUMERICAL_EVIDENCE (data), PROVED_HERE (Janus side).** Script check `K1`; Lean
`janus_adot_smaller_in_past`, `desi_adot_ratio_exceeds_one`.

The radial BAO give `D_H/r_d = c/(H r_d)`. The comoving expansion speed is `adot = H/(1+z)` (with `a0 = 1`), so

```text
adot(z1) / adot(z2) = [(1 + z2) D_H(z2)/r_d] / [(1 + z1) D_H(z1)/r_d],
```

in which `r_d` and `H0` cancel, with no assumption on curvature or on any dark component. DESI DR2:

| z | 0.510 | 0.706 | 0.934 | 1.321 | 1.484 | 2.330 |
|---|---|---|---|---|---|---|
| `adot(z)/adot(0.934)` | 1.034 | 1.028 | 1 | 1.037 | 1.072 | 1.187 |
| uncertainty | 0.023 | 0.021 | (ref.) | 0.020 | 0.045 | 0.019 |

`adot(2.33)/adot(0.934) = 1.187 +- 0.019`: the expansion was faster, in comoving terms, when the universe was 3.3
times smaller than when it was 1.9 times smaller, so it was **slowing down** between the two, at 9.6 sigma; the
mean deceleration parameter on that interval is `q = +0.32 +- 0.03`. Every Janus solution has `adot` growing at
all times (BJ-C389) and gives a ratio below 1: 0.843 for `q0 = -0.087`, 17.8 sigma from the measurement. With
the six `D_H` alone the best Janus solution has chi^2 132 against 3.8 for LCDM.

Honest limit: the 9.6 sigma rests on the Lyman-alpha forest point at `z = 2.33`. Between galaxy samples only,
`adot(1.484)/adot(0.934) = 1.072 +- 0.045` (1.6 sigma). The full BAO fit without Lyman-alpha (section 4) still
excludes the law.

What DESI reports as a hint of evolving dark energy concerns the equation of state of a dark-energy component
added to matter; it is not a statement that the acceleration was stronger in the past, and DESI's own radial
distances show the opposite.

## 6. Conclusion

**NG-121 - The published Janus expansion law is excluded by geometric data.** Petit's one-parameter exact solution
(and with it the whole family `a^2 a'' = const`, any mixture of positive and negative dust) is disfavoured by every
modern supernova sample (chi-square 15 to 47 above flat LCDM with the same number of parameters, 51 to 69 for
Petit's own `q0`) and excluded by the DESI DR2 BAO (569 for 13 points at best, against 10), independently of `H0`,
of the length of the BAO ruler and of the physics of the early universe. Its distinctive prediction, an
acceleration stronger in the past, is contradicted by DESI's radial distances, which show deceleration before
`z` of about 0.7.

Reading:

- In 2018 the law looked acceptable because JLA alone weakly separates it from LCDM (+8.3 here, a comparison the
  paper did not make). Larger samples and BAO remove that room.
- What Janus would need: a late-time expansion law that is not `a^2 a'' = const`, decelerating at `z > 1` and
  accelerating today. Within the published equations this requires a component that is neither positive nor
  negative dust (for instance a time-dependent ratio between the scale factors of the two sheets, which the papers
  do not derive).
- Independent of the negative-mass picture as a whole: NG-120 (bound systems) and NG-121 (expansion) concern
  the two places where the programme claims agreement with observations.

## 7. Reproduce

```text
git clone https://github.com/CobayaSampler/sn_data && git clone https://github.com/CobayaSampler/bao_data
python3 research/scripts/janus_cosmology_modern_data.py --sn sn_data --bao bao_data     # numpy, scipy
python3 research/scripts/plot_janus_cosmology_modern_data.py                            # figure from the JSON
```

## References (DOIs checked)

- G. D'Agostini, J.-P. Petit (2018), Astrophys. Space Sci. 363, 139 - https://doi.org/10.1007/s10509-018-3365-3
- J.-P. Petit, F. Margnat, H. Zejli (2024), Eur. Phys. J. C 84, 1226 - https://doi.org/10.1140/epjc/s10052-024-13569-w
- M. Betoule et al. (2014), Astron. Astrophys. 568, A22 - https://doi.org/10.1051/0004-6361/201423413
- D. Scolnic et al. (2022), Astrophys. J. 938, 113 - https://doi.org/10.3847/1538-4357/ac8b7a
- D. Brout et al. (2022), Astrophys. J. 938, 110 - https://doi.org/10.3847/1538-4357/ac8e04
- DES Collaboration (2024), Astrophys. J. Lett. 973, L14 - https://doi.org/10.3847/2041-8213/ad6f9f
- B. Popovic et al. (2026), Mon. Not. R. Astron. Soc. 548, stag632 - https://doi.org/10.1093/mnras/stag632
- D. Rubin et al. (2025), Astrophys. J. 986, 231 - https://doi.org/10.3847/1538-4357/adc0a5
- DESI Collaboration, M. Abdul Karim et al. (2025), Phys. Rev. D 112, 083515 - https://doi.org/10.1103/tr6y-kpc6
- K. Lodha et al. (2025), arXiv:2503.14743 - https://doi.org/10.48550/arXiv.2503.14743
