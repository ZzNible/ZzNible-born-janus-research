# Can negative mass hold galaxies together? Gauss, Komar and tidal bounds on Janus "confinement"

Pass of 2026-12-15, second part. Status tags as in `STATUS.md`.

- Script: `research/scripts/janus_confinement_bounds.py` (checks P1, F1, K1-K2, V1-V5, D1-D2, L1, O1; about
  15 s; numbers in `research/data/2026-12-15_janus_confinement_bounds.json`).
- Lean: `BornJanus/ConfinementBounds.lean` (algebraic kernels, 20 theorems).
- Figure: `research/figures/2026-12-15_janus_confinement_ceilings.png` (French labels; replica script
  `research/scripts/plot_janus_confinement_bounds.py`).

## 0. Result in five lines

1. In the Janus Newtonian law, the mass that a closed surface "sees" (the flux of gravity through it) is our
   matter inside minus the other sheet's matter inside. Matter outside counts for nothing. Negative mass can
   never raise it (BJ-C381; this is Gauss's law).
2. The same holds exactly, without the weak-field approximation, in the static two-sheet closure of
   2026-12-09: Komar mass = Tolman mass of our sheet minus Tolman mass of the other sheet, and the other sheet
   sees exactly the opposite Komar mass through every surface (BJ-C382, BJ-C383).
3. Tracers that are not spread evenly over directions can be fooled by an external tide, but by a bounded
   amount: for any population that the tide leaves bound, the virial mass is at most 3 times the true mass, at
   most 1.34 to 1.37 times for baryons as concentrated as the Milky Way's, and exactly the true mass for tracers
   spread over all directions (BJ-C384).
4. In a disk, matter outside can pull gas inward in the plane only by pulling it out of the plane. A flat
   rotation curve obtained this way has no vertical support beyond the local visible density. For the Milky Way
   a ring of the other sheet's matter would need `10^12` solar masses or more, the content of a sphere of
   several Mpc, and would push the outer disk out of its plane 13 to 31 times harder than the Galaxy holds it
   (BJ-C385).
5. Petit's own fit of the expansion (`q0 = -0.087`) fixes the mean felt density of the other sheet at 0.22 times
   the critical density. A region emptied of it mimics at most that much positive density, while the Milky Way
   inside 40 kpc is 13,000 times denser than the critical density and clusters inside `r500` are 500 times
   denser (BJ-C386, BJ-C387). The measured ratios of dynamical to visible mass (6.6 for the Milky Way, 7 to 10
   for clusters) are above every ceiling (BJ-C388). **Negative mass cannot replace dark matter in bound
   systems (NG-120).**

---

## 1. The claim tested

The paper in which Petit's model is fitted to supernovae ([D'Agostini & Petit 2018](https://doi.org/10.1007/s10509-018-3365-3))
lists among its successes that the model "explains the confinement of galaxies and their flat rotation curves",
with reference to Farnes (2018). The same idea, matter of the other sheet surrounding galaxies and clusters and
pressing on them in place of dark matter, comes back in later texts of the programme.

**Law used.** The published Newtonian limit of Janus: for a test body of our sheet

```text
div g = -4 pi G ( rho_+ - rho~_- ),        rho~_- >= 0 ,
```

where `rho~_-` is the density of the other sheet as felt by our matter. Any positive factor that a version of
the model puts in front of it (ratios of scale factors or of light speeds) is absorbed in `rho~_-`. Like attracts
like, unlike repels.

**Farnes 2018 is not Janus.** In [Farnes (2018)](https://doi.org/10.1051/0004-6361/201832898) negative mass
follows Bondi's rules: it is drawn toward ordinary matter, which flees from it
([Socas-Navarro 2019](https://doi.org/10.1051/0004-6361/201935317) spells this out). That is how halos form
around galaxies in his simulations. In Janus the two kinds of matter repel each other, so this formation
mechanism does not carry over. What does carry over is Gauss's law, which is the same for a test body of our
sheet in both models. Socas-Navarro (2019) already applied the shell theorem to Farnes's halos: they must weigh
less than the baryons or their outer layers fly off, and the rotation curves fall.

---

## 2. Flux theorem (Newtonian)

**BJ-C381 - Status: KNOWN_THEOREM (Gauss), applied to Janus.** Script check `F1`; Lean `flux_mass_le_plus`.

For every closed surface `S` bounding a region `V`:

```text
-(1/4 pi G) Int_S g . dA  =  M_+(V) - M~_-(V)  <=  M_+(V).
```

Matter of either sheet outside `S` contributes exactly zero. Consequences:

- spherical system: `v_c^2(r) = G [M_+(<r) - M~_-(<r)] / r <= G M_+(<r) / r`. A spherical shell of the other
  sheet's matter outside `r` does nothing at `r` (Newton); such matter inside lowers `v_c`;
- every estimate that uses the radial pull averaged over a sphere (circular speed of a spherical system,
  spherical Jeans or hydrostatic equations, virial theorem of tracers spread evenly over directions, section 4)
  returns at most `M_+`.

Check `F1`: five random configurations, with up to 30 times more negative mass outside the surface than matter
inside, give the flux mass `M_+ - M~_-` to `1.8e-7`.

---

## 3. Exact static version

**BJ-C382 - Status: PROVED_HERE.** Script checks `K1`, `K2`; Lean `komar_integrand_plus`,
`tolman_weight_plus`, `tolman_weight_minus`, `komar_le_plus_tolman`.

Setting: the exact static closure of 2026-12-09 (BJ-C326),

```text
g_+ = -e^{2psi} dt^2 + e^{-2psi} ghat,      g_- = -e^{-2psi} dt^2 + e^{2psi} ghat,
Lap psi = 4 pi [ e^{-2psi} (rho_+ + sigma_+) - e^{2psi} (rho_- + sigma_-) ],      sigma = sigma^k_k (= 3p),
```

both kinds of matter having positive energy in their own metric. The Komar mass of a static metric
`-N^2 dt^2 + h` through a closed surface `S` is `M_K(S) = (1/4 pi) Int_S n^a d_a N dA_h` (check `K1` recomputes
it covariantly from `nabla^a xi^b`; Schwarzschild gives `M`). For `g_+`, `N = e^psi`, the unit normal is
`e^psi nhat` and `dA_h = e^{-2psi} dA_ghat`, so `M_K[g_+](S) = (1/4 pi) Int_S d_nhat psi dA_ghat`. The divergence
theorem in `(V, ghat)` and the field equation give

```text
M_K[g_+](S) = M_T^+(V) - M_T^-(V),       M_T^{+-}(V) = Int_V (rho_{+-} + sigma_{+-}) e^{-+2psi} dV_ghat .
```

The weights `e^{-+2psi}` are exactly `N_{+-} dV_{h_{+-}}`: `M_T^{+-}` is the Tolman mass of each kind of matter in
its own metric. If the other sheet's matter obeys the strong energy condition in its own metric
(`rho_- + sigma_- >= 0`), then `M_K[g_+](S) <= M_T^+(V)` for every `S`: **no configuration of the other sheet,
inside or outside `S`, raises the gravitational flux through `S` above our own Tolman mass inside.**

**BJ-C383 - Status: PROVED_HERE.** Script check `K2`; Lean `komar_integrand_minus`.

```text
M_K[g_-](S) = - M_K[g_+](S)        for every closed surface S.
```

What we weigh through `S`, the other sheet weighs with the opposite sign, exactly. This is the exact static form
of "like attracts like, unlike repels".

Limits: static configurations; `V` regular (no horizon). The non-static case is the open motion problem of the
synthesis.

---

## 4. Tracers that are not round: the tidal virial bound

**BJ-C384 - Status: PROVED_HERE (bound), NUMERICAL_EVIDENCE (orbit test).** Script checks `V1` to `V5`; Lean
`traceless_frobenius_le`, `tracefree_inertia_norm`, `tidal_virial_bound`, `sqrt6_mul_sqrt_two_thirds`,
`point_mass_inflation_le`.

Setting: our matter spherically distributed, `M_+(<r)`, with a mean enclosed density that does not increase
outward; matter of either sheet outside the tracer region, static, expanded to second order,
`Phi_ext = (1/2) x.T.x` with `Tr T = 0` (no matter in the region); tracers bound (energy below the saddle of
`Phi_int + Phi_ext`). Time averages obey `2K + W_self + W_ext = 0` with `W_ext = -T:I = -T:Itilde`, where `Itilde`
is the trace-free part of the tracers' inertia tensor. A mass estimate that ignores the tide returns
`M_vir = M_+ (1 + f)`, `f = W_ext / W_self`.

1. **Tracers spread evenly over directions** (spherically symmetric tracer density): `f = 0` exactly, at every
   multipole order, because `x.grad Phi_l = l Phi_l` averages to zero over a sphere for `l >= 1`.
2. **General bound.** `|T|^2 <= 6 lam_min^2` (identity `6 lam_min^2 - |T|^2 = 2 (l1 - lam_min)(l2 - lam_min)`);
   `|Itilde| <= eps' Sum m r^2` with `eps' <= sqrt(2/3)` (identity `|x x^T - (r^2/3) I|^2 = (2/3) r^4`); bound
   tracers lie inside the tidal radius `r_t`, `G M(<r_t)/r_t^3 = |lam_min|`, because the effective potential
   increases along every ray up to `r_t` when the mean enclosed density does not increase; hence
   `|lam_min| <= G M(<r_max)/r_max^3`; finally `|W_self| >= [G M(<r_max)/r_max^3] Sum m r^2`. Together:

   ```text
   |f| <= sqrt(6) eps' <= 2,        M_vir <= 3 M_+(<r_max).
   ```

   The constant is sharp (check `V3`): uniform core, tide `s diag(-1,-1,2)`, tracers on the compression axis,
   `f = 2 s/omega^2 -> 2`.
3. **Concentrated mass.** For a point-like positive mass the inflation per tracer is `mu r^3 / G M`, largest on
   the zero-velocity surface along the strongest compression axis (`mu <= 2 |lam_min|`):

   ```text
   f <= 2 - 3 rho*,    2 rho*^3 + 3 rho* - 2 = 0,    rho* = 0.55357,    f <= 0.3393     (sharp).
   ```

   Check `V2` finds 0.3393 by brute force over directions and tide shapes. Spherical baryons like the Milky
   Way's (Hernquist profile, `6.4e10` solar masses, `a = 2` and `5` kpc, tracers out to 40 kpc, tide no stronger
   than the one that puts the saddle at 40 kpc): `f <= 0.353` and `0.371` (check `V4`).
4. **Orbit test** (check `V5`): 1000 tracers launched in all directions in a point mass plus the strongest tide
   that keeps them bound, for two tide shapes: `M_vir/M = 0.991` and `0.996`. 300 tracers confined to the
   compression axis: `1.036`. The virial bookkeeping closes to `1e-4`; no tracer escapes.

Limits: static quadratic tide; spherical positive mass. A time-dependent tide keeps the inequality
`|W_ext| <= |T| |Itilde|` but changes the argument that bounds `|T|`.

---

## 5. Disks: the only loophole, and its price

**BJ-C385 - Status: PROVED_HERE (identity), NUMERICAL_EVIDENCE (ring numbers).** Script checks `D1`, `D2`;
Lean `midplane_vertical_curvature`, `flat_curve_vertical_cancellation`.

Midplane identity (exact in Newtonian gravity, axisymmetric potential even in `z`), at `z = 0`:

```text
Phi_zz = 4 pi G rho_eff - (1/R) d(v_c^2)/dR,        rho_eff = rho_+ - rho~_- <= rho_+ .
```

So in Janus the vertical frequency `nu^2 = Phi_zz` at the midplane obeys `nu^2 <= 4 pi G rho_+ - (1/R) d(v_c^2)/dR`:
**for a flat curve, only the local visible density holds the disk vertically.** With a dark halo the term
`4 pi G rho_halo` (about `v_f^2 / R^2` for an isothermal halo) adds to it.

A field produced by matter outside the disk region is harmonic there (trace zero): it can push gas inward in the
plane only by pulling it out of the plane. For point-like baryons and a flat curve, the external field must have
`Phi_ext,zz = -G M_b / R^3`, which cancels the vertical pull of the galaxy's own mass at every radius where the
curve is flat.

Example (check `D2`): a ring of the other sheet's matter in the plane of the Milky Way, exact elliptic-integral
field, made to raise the circular speed at 39.5 kpc from the 83 km/s of the stars and gas to the 214 km/s implied
by the measured mass (spherical equivalent of [Watkins et al. 2019](https://doi.org/10.3847/1538-4357/ab089f)):

| ring radius (kpc) | felt negative mass (solar masses) | radius of a sphere of mean negative density holding it (Mpc) | vertical push / Galaxy's own vertical pull at 39.5 kpc |
|---|---|---|---|
| 50 | `4.9e11` | 1.6 | 31 |
| 60 | `1.3e12` | 2.2 | 21 |
| 80 | `4.3e12` | 3.3 | 15 |
| 120 | `1.8e13` | 5.3 | 13 |

The ring would have to gather the other sheet's matter of a region larger than the Local Group into the plane of
one galaxy, while the galaxy repels that matter.

Prediction, if planar confinement were nevertheless invoked: outer gas disks thicker, or more flared, than with a
dark halo (no halo term in `nu^2`). Not tested here.

The loophole does not exist for tracers that are not in a plane: halo globular clusters, satellite galaxies,
the hot gas of elliptical galaxies and of clusters.

---

## 6. How much negative mass there is

**BJ-C386 - Status: PROVED_HERE (algebra) on SOURCE_JANUS input.** Script check `P1`; Lean
`petit_deceleration`, `petit_friedmann_open`, `felt_negative_density`.

Petit's exact solution: `a = alpha^2 ch^2 u`, `t = (alpha^2/c)(1 + sh(2u)/2 + u)`. Then `adot = c th u`,
`q = -1/(2 sh^2 u)`, `adot^2 = c^2 - c^2 alpha^2 / a`, so `k = -1`, `rho_eff a^3 = -3 c^2 alpha^2/(8 pi G) < 0` and

```text
Omega_eff = -1/sh^2 u = 2 q .
```

With the published fit `q0 = -0.087 +- 0.015` (740 supernovae of Betoule et al., chi^2 657 for 738 degrees of
freedom): `Omega_eff = -0.174 +- 0.030`. In Janus the positive sector is the baryons, `Omega_b = 0.0493`
([Planck 2018](https://doi.org/10.1051/0004-6361/201833910), `h = 0.6736`), so the mean felt density of the other
sheet is

```text
Omega~_- = Omega_b - 2 q0 = 0.223 +- 0.030,        rho~_- (mean) = 2.8e10 solar masses per Mpc^3 = 28 per kpc^3.
```

The correction notice attached to the 2018 paper concerns copyright, not its content.

**BJ-C387 - Status: PROVED_HERE (bounds).** Script check `L1`; Lean `depletion_contrast_le`,
`ball_cavity_delta_sigma`.

- A region emptied of the other sheet's matter acts, relative to the cosmic mean, as a positive contrast of at
  most `rho~_-(mean) = 0.22 rho_c`. The Milky Way inside 39.5 kpc has a mean density of `1.3e4 rho_c` (ratio
  `1.7e-5`); clusters inside `r500` have `500 rho_c(z)`, 86 % of it not baryonic: an emptied region supplies at
  most `6e-4` of the missing density (`z = 0.1`, Petit's expansion law). Dynamically even this vanishes: inside a
  spherical cavity the pull is that of the matter inside (section 2); the cavity only shields its content from
  the cosmic repulsion.
- Lensing: the azimuthal average of the tangential shear at radius `R` depends only on the projected mass inside
  `R` and on the surface density at `R` (Gauss in two dimensions). Integrated over the full profile, the shear
  returns the projected effective mass, which in Janus is at most the visible projected mass plus `rho~_-(mean)`
  times the emptied path length: 0.56 solar masses per pc^2 for 20 Mpc. An emptied ball of radius `R_cav` gives
  `Delta Sigma <= (4/3) rho~_-(mean) R_cav`, reached at `R = R_cav` (0.75 solar masses per pc^2 for 20 Mpc), and
  `rho~_-(mean) R^2/(2 R_cav)` well inside.
- Caveat: other-sheet matter projected in the reference annulus of a truncated aperture estimate (the zeta
  statistic) biases it upward. Making a cluster with `1e14` solar masses of baryons inside 1 Mpc look 7 times
  heavier with a 1 to 3 Mpc annulus requires `4.8e15` solar masses of felt negative mass in that annulus: the mean
  content of a sphere of radius 34 Mpc. The X-ray mass would then disagree with the lensing mass by the same
  factor.

---

## 7. Against the data

**BJ-C388 - Status: NUMERICAL_EVIDENCE.** Script check `O1`; Lean `milky_way_exceeds_absolute_ceiling`,
`clusters_exceed_absolute_ceiling`; figure.

**Milky Way.** Mass inside 39.5 kpc from the motions of 46 halo globular clusters (Gaia DR2 and HST):
`0.42 (+0.07, -0.06) e12` solar masses ([Watkins et al. 2019](https://doi.org/10.3847/1538-4357/ab089f)).
Visible: stars `5.43 +- 0.57 e10` ([McMillan 2017](https://doi.org/10.1093/mnras/stw2759)), interstellar gas
`0.95 +- 0.30 e10` including helium ([Flynn et al. 2006](https://doi.org/10.1111/j.1365-2966.2006.10911.x), after
Dame 1993), hot corona `2.5 +- 1.0 e10` ([Bland-Hawthorn & Gerhard 2016](https://doi.org/10.1146/annurev-astro-081915-023441)).
Needed ratio of dynamical to visible mass: 6.6 (stars and gas); 3.9 with every visible component at +1 sigma and
the whole corona put inside 40 kpc; 3.35 with, in addition, the dynamical mass at -1 sigma.

**Clusters.** Massive clusters (`M500 > 2e14` solar masses) hold, within `r500`, a baryon fraction 7 % below the
cosmic value ([Gonzalez et al. 2013](https://doi.org/10.1088/0004-637X/778/1/14)); with `Omega_b/Omega_m = 0.156`
(Planck 2018) that is `f_b = 0.145`, a ratio of 6.9. Weak-lensing masses are higher than the X-ray-calibrated
Planck masses by a factor `1/0.688` ([von der Linden et al. 2014](https://doi.org/10.1093/mnras/stu1423)), which
brings the ratio to about 10.

**Janus ceilings.** 1 for every estimate averaged over directions (exact); 1.34 to 1.37 for concentrated
baryons under the worst tide; 3 for any bound tracer population; for full lensing profiles, 1 plus a dilution term below
1 %. Every measured ratio is above every ceiling.

![Measured ratios against the Janus ceilings](../figures/2026-12-15_janus_confinement_ceilings.png)

*Figure.* Ratio of dynamical to visible mass. Red: measured (Milky Way inside 39.5 kpc, 46 globular clusters;
massive clusters inside `r500`, X-ray masses and weak-lensing masses). Open marker: every assumption chosen in
favour of Janus. Blue: ceilings derived here; the shaded band is what any arrangement of negative mass allows.

**NG-120 - Negative mass cannot replace dark matter in bound systems.** In the Newtonian law of Janus, and
exactly in the static two-sheet closure, the other sheet's matter cannot raise the mass inferred from the motions
of our matter above the visible mass by more than a factor 3 for any tracer population that stays bound (1 for
estimates averaged over directions, about 1.4 for the Milky Way's halo tracers), nor the lensing mass of clusters
by more than about 1 %. In a disk the pull in the plane can be raised further only by pushing the disk out of its
plane (BJ-C385).
The Milky Way and galaxy clusters need factors of 3.3 to 10. Within its published equations, Janus needs unseen
positive matter, that is dark matter, in galaxies and clusters, or a force law that departs from its own
Newtonian limit.

---

## 8. Reading

- What this rules out: the "confinement" mechanism as a replacement for dark matter in galaxies and clusters.
  It does not touch the fit of the supernova data, nor the void picture (notes of 2026-12-14 and 2026-12-15):
  negative mass inside voids lenses like a deficit and pushes on the walls, and the void test left large diffuse
  distributions allowed (BJ-C379).
- How Janus could still escape: (a) add unseen positive matter, which keeps dark matter, as positive mass;
  (b) depart from its own Newtonian limit inside bound systems (no published proposal); (c) non-static
  strong-field effects, not covered here, although galaxies are weak-field and nearly static.
- Relation to earlier work: Gauss's law and the shell theorem are textbook, and Socas-Navarro (2019) applied the
  shell theorem to Farnes's halos. New here, as far as we know: the exact two-sheet Komar-Tolman identity and the
  reciprocal identity `M_K[g_-] = -M_K[g_+]`; the sharp tidal virial constants (factor 3 in general,
  `1 + 0.339` for a point mass); the reading of the disk loophole through the midplane identity; the use of
  Petit's own `q0` to fix how much negative mass is available.
- The 2018 paper supports confinement by citing Farnes's simulations, whose negative matter follows rules that
  are opposite to those of Janus.

## 9. Reproduce

```text
python3 research/scripts/janus_confinement_bounds.py        # numpy, scipy, sympy; about 15 s; all checks PASS
python3 research/scripts/plot_janus_confinement_bounds.py    # figure from the JSON
lake build BornJanus                                         # BornJanus/ConfinementBounds.lean
```

## References (DOIs checked)

- G. D'Agostini, J.-P. Petit (2018), Astrophys. Space Sci. 363, 139 - https://doi.org/10.1007/s10509-018-3365-3
- J. S. Farnes (2018), Astron. Astrophys. 620, A92 - https://doi.org/10.1051/0004-6361/201832898
- H. Socas-Navarro (2019), Astron. Astrophys. 626, A5 - https://doi.org/10.1051/0004-6361/201935317
- L. L. Watkins et al. (2019), Astrophys. J. 873, 118 - https://doi.org/10.3847/1538-4357/ab089f
- P. J. McMillan (2017), Mon. Not. R. Astron. Soc. 465, 76 - https://doi.org/10.1093/mnras/stw2759
- C. Flynn et al. (2006), Mon. Not. R. Astron. Soc. 372, 1149 - https://doi.org/10.1111/j.1365-2966.2006.10911.x
- J. Bland-Hawthorn, O. Gerhard (2016), Annu. Rev. Astron. Astrophys. 54, 529 - https://doi.org/10.1146/annurev-astro-081915-023441
- A. H. Gonzalez et al. (2013), Astrophys. J. 778, 14 - https://doi.org/10.1088/0004-637X/778/1/14
- A. von der Linden et al. (2014), Mon. Not. R. Astron. Soc. 443, 1973 - https://doi.org/10.1093/mnras/stu1423
- Planck Collaboration (2020), Astron. Astrophys. 641, A6 - https://doi.org/10.1051/0004-6361/201833910
