# Claim delta - 2026-12-15: first test against public void-lensing data

Source note: `research/derivations/2026-12-15_void_lensing_bound_on_compact_negative_mass.md`.
Analysis: `research/scripts/void_lensing_compact_bound.py` (reads a clone of `github.com/pmelchior/void-lensing`).
Figure: `research/figures/2026-12-15_void_lensing_compact_bound.png`. Numbers: `research/data/2026-12-15_void_lensing_compact_bound.json`.

| ID | Status | Statement |
|---|---|---|
| BJ-C377 | NUMERICAL_EVIDENCE | The public SDSS void-lensing release (Melchior et al. 2014, 901 voids) is read correctly: bin edges confirmed (99.2 %), published statistics reproduced (8.17 vs 8.35, 16.6 vs 17.4, 6.82 vs 6.83), template = compensated Lavaux-Wandelt profile with `Omega_m = 0.303`; weights proportional to inverse variance below 15 Mpc/h. |
| BJ-C378 | NUMERICAL_EVIDENCE | No `1/R^2` shear around void centres. 95 % limits on a negative mass in units of the mean matter mass of the void volume: cloud or centring offset of width `s R_v`: 0.0083 (`s = 0.05`), 0.020 (0.1), 0.083 (0.2), 0.23 (0.3); uniform ball of radius `c R_v`: 0.0087 (0.1), 0.021 (0.2), 0.046 (0.3), 0.14 (0.5). Robust to the void model, to removing `R < 1` Mpc/h, to redshift splits; cross-shear null passed; carried by voids with `R_v > 21` Mpc/h. |
| BJ-C379 | CONJECTURE | Reading: a negative-mass conglomerate carrying a void's lensing deficit (5.5 %, UNIONS) must fill a ball of radius `>= 0.33 R_v` or sit `>= 0.16 R_v` from the catalogued centre; the baryons-only Janus minimum (1.5 % within `0.5 R_v`) needs `>= 0.18 R_v` (ball) or `>= 0.085 R_v` (offset). Compact central conglomerates disfavoured, large diffuse ones allowed. |
| BJ-C380 | NUMERICAL_EVIDENCE | Side result: the amplitude of the 2014 void signal relative to its template depends on the estimator (weighted `0.17 +- 0.13`, unweighted `1.9 +- 0.7`); the weighted fit is dominated by large voids. |

Status changes:

| ID | Change |
|---|---|
| BJ-C375 | Supported by data: the negative mass, if present, is not compact (BJ-C378, BJ-C379). |
| BJ-C374 | The umbra of a compact central negative mass is not expected for the voids of this sample at the masses of BJ-C379. |

Open: same test on UNIONS or DES profiles; Janus prediction of the conglomerate size; centring accuracy of ZOBOV centres.
