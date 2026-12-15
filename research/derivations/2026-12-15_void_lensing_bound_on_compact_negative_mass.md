# A first test against public data: SDSS void lensing bounds a compact negative mass at void centres

Date: 2026-12-15 (external). Branch: `research/static-reciprocity`, mirrored on `main`.
Follows `2026-12-14_janus_void_exact_equilibrium_and_lensing.md` (BJ-C372 to BJ-C376), next step 1.
Analysis: `research/scripts/void_lensing_compact_bound.py` (3 s). Figure:
`research/figures/2026-12-15_void_lensing_compact_bound.png` (labels in French), drawn by
`research/scripts/plot_void_lensing_compact_bound.py`. Numbers: `research/data/2026-12-15_void_lensing_compact_bound.json`.

Data: the stacked weak-lensing measurement of 901 SDSS voids released with
[Melchior et al. 2014](https://doi.org/10.1093/mnras/stu456) at `github.com/pmelchior/void-lensing` (MIT licence;
commit `a734d10`). The data are not copied into this repository; the script reads a local clone.

## 0. Executive result

1. **The Janus claim tested.** The paper published at the end of November 2026
   ([Petit 2026](https://doi.org/10.4236/jmp.2026.1711064), as read through an automatic account) argues that
   negative masses form large conglomerates at the centres of large voids. In the weak-field Janus reading
   (BJ-C375) such a conglomerate lenses the light of our sheet like a missing mass, with a characteristic
   `1/R^2` shear profile around the void centre.
2. **Bound (BJ-C378).** Around the catalogued centres of the SDSS voids there is no such signal. A negative
   mass placed within a few per cent of the void radius is limited to below 1 % of the mean matter mass of the
   void volume. The limit rises with the size of the mass or with its offset from the catalogued centre:

   | shape and scale (fraction of `R_v`) | 0.05 | 0.1 | 0.2 | 0.3 | 0.5 |
   |---|---|---|---|---|---|
   | Gaussian cloud or centring offset, width `s` | 0.008 | 0.020 | 0.083 | 0.23 | 1.2 |
   | uniform ball, radius `c` | 0.004 | 0.009 | 0.021 | 0.046 | 0.14 |

   (95 % upper limits, in units of the mean matter mass of the void volume.)
3. **Reading (BJ-C379).** A conglomerate carrying the whole lensing deficit of a void (about 5.5 % of that
   mass, from the UNIONS measurement) must fill a ball of radius at least about one third of the void radius,
   or sit at least about 0.16 void radii away from the catalogued centre. Compact central conglomerates are
   disfavoured; large diffuse ones are allowed. This sharpens BJ-C375 with data.
4. **Validity.** The reading of the release reproduces the published statistics; the bound is robust to the
   assumed void profile, to removing all scales below 1 Mpc/h and to a split in redshift; the cross-shear null
   test is passed. It rests on the larger half of the voids (`R_v > 21` Mpc/h) and on the assumption that the
   catalogued centres are within `s R_v` of the conglomerate.

---

## 1. Model

Weak field, our sheet. The lensing potential is sourced by `rho_+ - rho_-` (BJ-C326 linearised, BJ-C375). For
an axially symmetric projected mass the excess surface density `Delta Sigma(R) = Sigma_bar(<R) - Sigma(R)` is
what the stacked tangential shear measures. A negative mass `M_c` of the other sheet gives

```text
point at the centre:                  Delta Sigma = - M_c / (pi R^2)
2D Gaussian of width sigma:           Delta Sigma = -(M_c/pi) [ (1 - e^{-u})/R^2 - e^{-u}/(2 sigma^2) ],   u = R^2/(2 sigma^2)
uniform ball of radius a (projected): Delta Sigma = -(M_c/pi) [ (1 - (1 - R^2/a^2)^{3/2})/R^2 - (3/(2a^2)) sqrt(1 - R^2/a^2) ]   (R < a)
```

The Gaussian also describes a point mass whose position relative to the catalogued centre is scattered with a
2D Gaussian of width `sigma` (the azimuthal average of an off-centre point mass gives exactly this profile).
Two normalisations:

- `eta = M_c / (rho_mean (4 pi/3) R_v^3)`, the mass as a fraction of the mean matter mass of the void volume
  (`rho_mean` with `Omega_m = 0.30`); scales are `s = sigma/R_v` and `c = a/R_v`.
- a universal mass `M` (the same for all voids), in `10^12 M_sun/h`.

The smooth void (the deficit of our matter that follows the galaxy void) is modelled by the template of the
release (a Lavaux-Wandelt profile with a compensating shell, see C3) with a free amplitude `A`, fitted jointly.

## 2. Data and validation

**BJ-C377 - Status: NUMERICAL_EVIDENCE.**

- 901 voids, median redshift 0.141, median radius 20.7 Mpc/h (5.0 to 114.8), each with `Delta Sigma` in 21
  logarithmic bins of projected radius from 0.021 to 70 Mpc/h, with inverse-variance weights and the
  cross-shear component.
- C1. Bin edges `exp(0.3883 k)`, `k = -10..11` Mpc/h: the mean pair radius lies inside its bin for 99.2 % of
  entries. The scatter of `Delta Sigma sqrt(weight)` is 1.22 to 1.31 in every bin below 15 Mpc/h (the weights
  are proportional to the inverse variance there), rising to 1.4 at 15 to 33 Mpc/h and 1.8 at 48 to 70 Mpc/h,
  where large-scale structure adds scatter. Errors below are empirical (bootstrap over voids and spatial
  jackknife), so this excess does not bias the limits.
- C2. Rebinning in `r/R_v` with the published binning (9 bins from 0.25 to 2.4, unweighted means) reproduces
  the published full-sample statistics: model chi-square 8.17 (paper 8.35), likelihood ratio 16.6 (17.4),
  cross-shear null chi-square 6.82 (6.83). The small differences come from the error estimator (standard
  error here, bias-corrected bootstrap in the paper).
- C3. The template file of the release is reproduced to 0.21 % of its peak by projecting
  `rho/rho_mean = 0.13 + 0.70 (r/R_v)^3` with a constant-density compensating shell from 1.0921 to 2 `R_v`, with
  `Omega_m = 0.303`. This fixes the units: `Delta Sigma` in `h M_sun pc^-2`, radii in Mpc/h.

## 3. Results

**BJ-C378 - Status: NUMERICAL_EVIDENCE.** Joint weighted least squares (smooth void + negative mass), errors as
the larger of a bootstrap over voids (2000 resamplings) and a spatial jackknife (30 sky regions), 95 % upper
limits with the prior `eta >= 0`.

### 3.1 Limits along the two families

| `s` (cloud or offset) | 0.02 | 0.03 | 0.05 | 0.07 | 0.1 | 0.15 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|---|---|---|---|
| `eta` < | 0.0033 | 0.0050 | 0.0083 | 0.011 | 0.020 | 0.046 | 0.083 | 0.23 | 1.2 |
| `M` < (`10^12 M_sun/h`) | 17 | 27 | 50 | 77 | 121 | 187 | 257 | 452 | 957 |

| `c` (uniform ball) | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.4 | 0.5 | 0.7 | 1.0 |
|---|---|---|---|---|---|---|---|---|---|
| `eta` < | 0.0042 | 0.0087 | 0.0099 | 0.021 | 0.046 | 0.079 | 0.14 | 0.51 | 0.95 |

For comparison, the mean matter mass of the volume of the median void is `3.1 x 10^15 M_sun/h`.

An exactly centred point mass is limited to `eta < 1.7 x 10^-5` (`M < 3.3 x 10^11 M_sun/h`), but 94 % of that
information comes from projected radii below 0.1 Mpc/h, where the catalogued centre cannot be trusted; with only
`R > 1` Mpc/h the limit is `eta < 1.7 x 10^-3`. The families above are the meaningful statement.

### 3.2 Which data carry the bound

Half of the (marginal) information on `eta` comes from `r/R_v` below 0.40 for `s = 0.15`, 0.52 for `s = 0.2`,
0.39 for `c = 0.3` and 0.52 for `c = 0.4`; 90 % from below 0.74 to 0.90. The decisive data are inside the voids.
The per-bin "equivalent central mass" (the point mass that would alone give the shear measured in each bin,
figure panel a) is consistent with zero below `0.64 R_v`:

| `r/R_v` | 0.005-0.01 | 0.01-0.02 | 0.02-0.04 | 0.04-0.08 | 0.08-0.16 | 0.16-0.32 | 0.32-0.64 | 0.64-1.28 | 1.28-2.56 |
|---|---|---|---|---|---|---|---|---|---|
| `eta` equivalent | 0.0001(3) | -0.0002(4) | -0.0016(10) | 0.0003(21) | 0.002(5) | -0.008(7) | 0.001(17) | 0.100(40) | -0.08(17) |

The bump at `0.64-1.28 R_v` is the ordinary void edge (the smooth template reproduces it).

### 3.3 Robustness

Scale below which a negative mass of a given size is excluded (log interpolation of the limit curves):

| selection or model | cloud, `eta = 0.055` | cloud, `eta = 0.0154` | ball, `eta = 0.055` | ball, `eta = 0.0154` |
|---|---|---|---|---|
| weighted, all voids (main) | 0.164 | 0.085 | 0.33 | 0.177 |
| `R_v` above median | 0.164 | 0.084 | 0.33 | 0.174 |
| `R_v` below median | 0.036 | none | 0.078 | none |
| projected radii above 1 Mpc/h only | 0.164 | 0.085 | 0.33 | 0.177 |
| redshift below median | 0.09 | 0.03 | 0.18 | 0.066 |
| redshift above median | 0.166 | 0.083 | 0.34 | 0.175 |
| no smooth void in the fit | 0.162 | 0.079 | 0.33 | 0.169 |
| smooth void without compensating shell | 0.164 | 0.085 | 0.33 | 0.177 |
| both void templates free | 0.163 | 0.085 | 0.33 | 0.176 |
| unweighted (each entry equal) | none | none | 0.175 | none |

"none": not excluded even at the smallest scale of the grid (0.02 for the cloud, 0.05 for the ball).

- The bound rests on the larger half of the voids; the smaller ones carry little weight.
- It does not depend on the assumed smooth-void profile, even though at `s = 0.15-0.2` the two components are
  correlated (correlation coefficient -0.37 and -0.53).
- The unweighted estimator has errors about 15 times larger and gives no bound at these levels; it shows a
  positive fluctuation of 1.6 standard deviations at `s = 0.02-0.03` (`eta = 0.053 +- 0.033`), compatible with
  the weighted result.
- Cross-shear null test: for every scale of both families the fitted `eta` from the cross component is within
  1.3 standard deviations of zero.

## 4. Reading for the programme

**BJ-C379 - Status: CONJECTURE (reading, with the assumptions listed).**

Reference levels, from the UNIONS void-lensing measurement
([Martin et al. 2026](https://doi.org/10.1093/mnras/stag114); read as arXiv:2507.13450v1, whose best-fit profile
reproduces the quoted integrated contrasts, -0.28, -0.055 and 0.0005 at 0.5, 1 and 3 `R_V`, when integrated
here):

- whole deficit within `R_v`: `eta = 0.055`;
- minimum negative mass that the Janus reading needs within `0.5 R_v` if our sheet holds baryons only
  (`Omega_b/Omega_m = 0.157`, as BJ-C376): `(0.28 - 0.157) x 0.125 = 0.0154`.

Conclusions, if the negative mass at a void centre is one conglomerate:

- carrying the whole lensing deficit, it must fill a ball of radius `>= 0.33 R_v` (about 7 Mpc/h for the
  median void), or sit `>= 0.16 R_v` from the catalogued centre;
- carrying only the minimum, it must still fill a ball of radius `>= 0.18 R_v`, or sit `>= 0.085 R_v` away;
- conglomerates spread over half the void or more are not constrained by these data.

This agrees with BJ-C375 and with the cored void profiles reported in the literature: if the Janus picture holds
for voids, the negative mass fills them rather than forming a compact core. A Janus prediction for the ratio
conglomerate radius / void radius would turn this into a test.

## 5. Side result: the 2014 void amplitude depends on the estimator

**BJ-C380 - Status: NUMERICAL_EVIDENCE.** Fitting the release template alone with inverse-variance weights gives
an amplitude `A = 0.17 +- 0.13` (relative to the template); the larger half of the voids gives `0.15 +- 0.13`,
the smaller half `0.80 +- 0.59`. The unweighted estimator of the paper's figure gives `A = 1.9 +- 0.7`. The
weighted fit is dominated by large voids, whose relative signal is weaker. This is why the reference levels of
section 4 are taken from UNIONS, not from these data. It says nothing against the detection reported in the
paper, which used the unweighted estimator.

## 6. Verification record

```text
voids 901, median z 0.141, median R_v 20.7 Mpc/h, range 5.0-114.8
C1 mean pair radius inside its bin 99.2 % ; std(Delta Sigma sqrt(w)) 1.22-1.31 below 15 Mpc/h, 1.38-1.79 above
C2 chi2_model 8.17 (8.35) ; K 16.63 (17.44) ; chi2_null(B) 6.82 (6.83)
C3 compensated LW12 template reproduced to 0.21 %, Omega_m = 0.303
F1 cloud s: eta < 0.0033 0.0050 0.0083 0.011 0.020 0.046 0.083 0.23 1.2 (s = 0.02 ... 0.5)
F1 ball c:  eta < 0.0042 0.0087 0.0099 0.021 0.046 0.079 0.14 0.51 0.95 (c = 0.05 ... 1.0)
F2 centred point: eta < 1.65e-5 (all), 3.05e-4 (R > 0.1), 3.20e-4 (R > 0.3), 1.70e-3 (R > 1 Mpc/h)
F3 crossings (main): cloud 0.164 / 0.085 ; ball 0.33 / 0.177
F5 cross-shear |eta/err| <= 1.3 at every scale
UNIONS check: integrated contrast of the best fit -0.2805, -0.0551, 0.0005 at 0.5, 1, 3 R_V
```

## 7. Limits

- **Centring.** ZOBOV centres are volume-weighted barycentres of tracer-defined cells; their offset from a
  conglomerate is not quantified here. The cloud family states the bound as a function of that offset.
- **Random points.** The release contains no profiles around random points, so the random-point subtraction of
  the original analysis is not applied; the paper reports a small signal around random points at small and
  large scales.
- **Radius conventions.** The release does not say whether projected radii are physical or comoving, while the
  void radii are comoving. A mismatch would change the scales `s`, `c` by the factor `1 + z`, about 14 % at the
  median redshift. The mass normalisation is not affected (`pi R^2 Delta Sigma` is the same in both conventions).
- **Reference levels** come from another void catalogue (BOSS voids, REVOLVER finder) and from the arXiv version
  of that paper; the published version was not read. The "minimum" uses LCDM distances and the baryon fraction of
  the usual cosmology (as BJ-C376).
- **Stacking.** The bound is on the weighted mean over voids, dominated by the larger half; a conglomerate
  present in a minority of voids is constrained only through that mean.
- **Weak field and static.** The Janus reading of lensing is the linearised one (BJ-C375); the critical surface
  density of the data was computed with LCDM distances.
- Larger and more precise samples exist (DES, UNIONS); their data vectors were not available here.

## 8. Next

1. The same test on the UNIONS or DES stacked profiles (UNIONS: data available on request from the authors).
2. A Janus prediction for the distribution of negative mass inside a void (conglomerate radius over void radius),
   from the two-sheet N-body law; this turns BJ-C379 into a test.
3. Centring accuracy of ZOBOV centres in mock catalogues, to fix the relevant `s`.