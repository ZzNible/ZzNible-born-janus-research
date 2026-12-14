# The Janus void: exact equilibrium, instability and lensing

Date: 2026-12-14 (external, fifth part). Branch: `research/static-reciprocity`.
Purpose: follow the most observable intuition of the Janus programme, a concentration of negative mass at the
centre of a large void that pushes ordinary matter into the walls, using the exact static two-sheet system
(BJ-C326, BJ-C354).
Checks: `research/scripts/janus_void.py` (2 s). Lean: ninth part of `BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

1. **Exact equilibrium (BJ-C372).** A thin shell of ordinary dust (no pressure, no stress) around a body of
   the other sheet is in exact static equilibrium in the two-sheet system. Newtonian condition: shell mass
   `2 mu` around a negative mass `mu`. Exact condition, in the geometry of our sheet:
   `m_out = mu R / (R + 2 mu)`, shell proper mass `2 mu sqrt(R / (R + 2 mu))`.
2. **Instability (BJ-C373).** The radial motion of the shell is solved exactly:
   `Rdot^2 = E (1 - R/R_t)^2`. The static radius is unstable, with growth rate `M_p/(2R^2)`, i.e. about `g/c`.
   For cluster masses and void radii the e-folding time is thousands of Gyr: irrelevant in practice.
3. **Lensing (BJ-C374).** Seen from our sheet, light passing near the centre is pushed outward. For a compact
   central mass a background source closer to the axis than about twice the Einstein angle has no image at
   all ("umbra"), with a bright ring at its edge. For `mu = 10^15` solar masses at 1 Gpc the umbra is about
   2 arcminutes in radius. Outside the shell the void acts as a positive mass `+mu`.
4. **Degeneracy and budget (BJ-C375, BJ-C376).** For weak lensing a negative mass of the other sheet is
   indistinguishable from a deficit of ordinary matter with the same projected profile. Stacked void lensing
   therefore cannot confirm or refute the Janus picture by its sign or amplitude; it constrains *where* the
   negative mass sits. A compact conglomerate gives `Delta Sigma ~ -mu/(pi xi^2)` towards the centre; a
   negative mass spread over the void gives a cored profile with its largest signal at the edge of the
   distribution. With the published reading of the data ("underdense cores and compensation walls") the
   negative mass would have to fill the void rather than sit at its centre, and an order-of-magnitude budget
   shows that the walls would then be 4 to 8 times too light for static equilibrium: Janus voids would have
   to expand.

---

## 1. Exact static equilibrium

**N1 (Newtonian).** A shell element feels the pull of its own shell, `m_s/(2R^2)` inward (the average of the
field just inside, zero, and just outside, `m_s/R^2`), and the push of the central body of the other sheet,
`mu/R^2` outward. Balance for every `R` iff `m_s = 2 mu`; the radial mode is neutral at this order.

**BJ-C372 - Status: PROVED_HERE; the Israel junction conditions are KNOWN_THEOREM background, re-derived here
from the extrinsic curvature.** Checks `J1`, `J2`, `J3`; Lean `dust_shell_factorisation`,
`dust_shell_solution`, `own_mass_relation`.

On our sheet the region inside the shell is the exterior of the minus body seen through the reciprocity:
Schwarzschild with mass parameter `m_in = -mu` (BJ-C327, BJ-C350). Outside the shell it is Schwarzschild
`m_out`. For a static shell at areal radius `R`, with `f = 1 - 2m/R`,

```text
sigma = ( sqrt(f_in) - sqrt(f_out) ) / (4 pi R) ,     p = [ (1 - m_out/R)/sqrt(f_out) - (1 - m_in/R)/sqrt(f_in) ] / (8 pi R) .
```

Dust, `p = 0`, with `x = m_in/R`, `y = m_out/R`: squaring gives `(x - y)(x + y - 2xy) = 0`, and the branch with
`m_in < 0 < m_out` is

```text
m_out = mu R / (R + 2 mu) = mu (1 - 2 mu/R + 4 mu^2/R^2 - ...) ,      M_p = 4 pi R^2 sigma = 2 mu sqrt(R/(R + 2 mu)) .
```

The plus sheet sees a net positive mass `m_out` from far away; the minus sheet sees `-m_out`.

Shell of dust means zero stress on both sheets: by the sourced identity (BJ-C324) the minus sheet sees the shell
as a negative surface density with zero surface pressure, so the configuration is a solution of the full
two-sheet system. The central body is an ordinary star on its own sheet and feels no net force from the shell.

Clock normalisation (J3). Inside the shell the common potential is shifted by a constant `c` fixed by the
continuity of `g_tt`, `e^{2c} = R^2/(R + 2mu)^2`. The minus body's own geometric mass, measured on the minus
sheet, is then `mu_own = mu R^2/(R + 2mu)^2`, and `m_out^2 = mu * mu_own`. This uses the identification of the
sheets of the reciprocal closure (shared `ghat`, both potentials vanishing at infinity).

## 2. Radial instability

**BJ-C373 - Status: PROVED_HERE.** Check `J4`; Lean `shell_motion_closed_form`.

For a dust shell with fixed `M_p`, `m_in`, `m_out`, the junction conditions give
`Rdot^2 = E + (m_in + m_out)/R + M_p^2/(4R^2)`, `E = ((m_out - m_in)/M_p)^2 - 1`. With the static values this is
exactly

```text
Rdot^2 = E (1 - R/R_t)^2 ,      E = mu^2 / (R (R + 2 mu)) ,
```

where `R_t` is the running radius and `R` the static one. A displaced shell leaves the static radius
exponentially, with rate `sqrt(E)/R = M_p/(2R^2)` per unit proper time, then coasts at speed `sqrt(E)`. In
physical units the rate is about `g/c` with `g = G mu/R^2`: for `mu = 10^15` solar masses and `R = 10` Mpc the
e-folding time is about 7000 Gyr. At Newtonian order the mode is neutral (section 1); the instability is a
relativistic effect, negligible for voids.

## 3. Lensing seen from our sheet

**BJ-C374 - Status: PROVED_HERE (thin lens, weak field); the umbra of a negative point lens is known (Cramer
et al. 1995; Safonova, Torres and Romero 2001).** Check `L1`, `L2`; Lean `negative_point_lens_umbra`.

Angles in units of the Einstein angle `theta_E` of the mass `mu`, `r` = angular radius of the shell over
`theta_E`. The lens map is `beta = theta - m(theta)/theta` with `m = -1 + 2(1 - sqrt(1 - theta^2/r^2))` inside
the shell and `m = 1` outside.

- No image exists for a source with `|beta| < beta_u`; at `beta = beta_u` the magnification diverges (a bright
  ring). `beta_u` = 1.882 for `r = 3`, 1.990 for `r = 10`, 1.999 for `r = 30`; for a point negative mass alone
  `beta_u = 2`.
- Orders of magnitude (flat-space distances, lens at 1 Gpc, sources at 2 Gpc): `theta_E` is about 1.1 arcmin
  for `mu = 10^15` solar masses, 0.34 arcmin for `10^14`. The umbra radius is twice that.
- Excess surface density: `Delta Sigma = -mu/(pi xi^2)` (plus a correction from the shell of relative order
  `xi^2/R^2`) inside the projected shell, `+mu/(pi xi^2)` outside. The sign of the tangential shear changes at
  the wall: radial alignment inside, tangential outside.

These are the observable signatures of a *compact* central negative mass. They require the conglomerate to be
smaller than its own Einstein radius in projection, i.e. well below a megaparsec for cluster masses.

## 4. What stacked void lensing can and cannot say

**BJ-C375 - Status: PROVED_HERE (weak field).** Check `L3`.

At weak field the potential seen by our light obeys `Lap psi = 4 pi (rho_+ - rho_-)` (BJ-C326 linearised). A
negative mass `rho_-` of the other sheet and a deficit `-rho_-` of our matter give the same shear. So:

- the sign and amplitude of stacked void lensing do not distinguish the Janus picture from an ordinary
  underdensity;
- the radial *shape* does locate the negative mass. A point gives `|Delta Sigma|` growing as `1/xi^2` towards
  the centre. A uniform negative sphere of radius `r_c` gives a cored profile: zero at the centre, largest at
  `xi = r_c`, then `1/xi^2`.

Observations. Stacked void lensing has been measured, among others, in SDSS
([Clampitt and Jain 2015](https://doi.org/10.1093/mnras/stv2215), not read in full) and in the Dark Energy
Survey ([Fang et al. 2019](https://doi.org/10.1093/mnras/stz2805), read through an automatic account of the
text; the profile values are only in figures and were not extracted). The DES paper fits the signal with a
cored density profile, describes "underdense cores and compensation walls", and reports that smaller voids are
surrounded by overcompensated ridges that disappear for larger voids. Read with BJ-C375, a cored signal means
that, in the Janus picture, the negative mass would fill the void rather than form a compact central
conglomerate. A quantitative bound on a compact component needs the measured profile values, which were not
read here.

**BJ-C376 - Status: CONJECTURE (order of magnitude, explicit assumptions).** Check `B1`.

Assumptions: the void signal corresponds, in the usual reading, to a density contrast `delta` between -0.5 and
-0.8 of a matter density `Omega_m = 0.3`; in the Janus picture ordinary matter is baryons only,
`Omega_b = 0.05`; distances as in the usual cosmology. The negative mass needed inside a void of radius
`R_v = 20` to 30 Mpc/h is then about `10^15` to `6 * 10^15` solar masses (`h^-1`). The ordinary mass available
for the walls is at most the evacuated baryons, `5 * 10^14` to `1.6 * 10^15`. The ratio `m_s/(2 mu)` is
therefore at most 0.13 to 0.25: the walls are 4 to 8 times too light for the equilibrium of section 1, and the
central negative mass would push them outward. In this reading Janus voids cannot be static; they expand,
driven by their negative mass. Whether that expansion rate agrees with observed void dynamics is not addressed.

## 5. Reading for the programme

- The intuition "negative mass at the centre, ordinary matter in the walls" has an exact static realisation,
  with a definite mass ratio (2 to 1 at Newtonian order).
- Its lensing signature is "negative lensing" in the sense of the programme's papers: background sources
  behind the centre are dimmed or disappear if the negative mass is compact.
- Current void lensing, as described in the literature, points to negative mass spread over the void, not a
  compact conglomerate, if the Janus reading is adopted.
- The static picture is not the cosmological one: with baryons only, the walls are too light to be held, and
  voids must expand.

## 6. Verification record

```text
N1 m_s = 2 mu ; force for m_s = 2 mu at any R : 0
J1 Israel surface energy and pressure from extrinsic curvature : True True ; dust condition (x - y)(x + y - 2xy) : True
J2 p = 0 for m_out = mu R/(R + 2mu) ; M_p = 2 mu sqrt(R/(R+2mu)) : True ; m_out/mu = 1 - 2e + 4e^2 ; M_p/mu = 2 - 2e + 3e^2
J3 e^{2c} = R^2/(R+2mu)^2 ; mu_own = mu R^2/(R+2mu)^2 ; m_out^2 - mu mu_own = 0
J4 Rdot^2 = E (1 - R/R_t)^2, E = mu^2/(R(R+2mu)) : True ; d2/dR2 = M_p^2/(2R^4) : True ; e-folding ~ 7e3 Gyr (1e15 Msun, 10 Mpc)
L1 beta_u = 1.88164 (r = 3), 1.98995 (10), 1.99889 (30), 1.99990 (100) ; theta_E ~ 1.06 arcmin (1e15 Msun, 1 Gpc -> 2 Gpc)
L2 Delta Sigma inside -1/u^2 (units mu/(pi R^2)), outside +1/u^2
L3 uniform negative sphere: Delta Sigma 0 at the centre, largest at the edge, increasing on (0, 1)
B1 m_s/(2 mu) <= 0.13 to 0.25 for R_v = 20-30 Mpc/h, delta = -0.5 to -0.8
```

## 7. Limits

- Static, spherical, vacuum outside the configuration: no cosmological background, no Hubble flow.
- The relation between the minus body's own mass and `m_in` (J3) depends on the identification of the sheets
  of the reciprocal closure.
- Section 3 is weak-field thin-lens optics with flat-space distances; the umbra values are for a point central
  mass.
- Section 4 compares with a verbal description of the data, not with measured values; BJ-C376 is an
  order-of-magnitude estimate under stated assumptions borrowed from the usual cosmology.

## 8. Next

1. Read the measured stacked profiles (DES Y1, and the 2025 UNIONS measurement) and fit the Janus model: a
   negative-mass core of radius `r_c` plus the baryonic deficit, to bound `r_c` and any compact component.
2. Expanding Janus void: replace the static shell by a shell in an expanding background, with the baryon budget
   of BJ-C376, and compute the wall velocity.
3. Umbra statistics: expected fraction of background sources missing behind void centres for a given
   population of compact negative conglomerates.
