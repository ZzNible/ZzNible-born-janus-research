# Claim delta - 2026-12-15 (second part): negative mass cannot replace dark matter

Source note: `research/derivations/2026-12-15_negative_mass_cannot_replace_dark_matter.md`.
Checks: `research/scripts/janus_confinement_bounds.py` (P1, F1, K1-K2, V1-V5, D1-D2, L1, O1, all PASS).
Lean: `BornJanus/ConfinementBounds.lean`. Figure: `research/figures/2026-12-15_janus_confinement_ceilings.png`.
Numbers: `research/data/2026-12-15_janus_confinement_bounds.json`.

| ID | Status | Statement |
|---|---|---|
| BJ-C381 | KNOWN_THEOREM | Gauss in the Janus Newtonian law: the flux mass of any closed surface is `M_+ - M~_-` inside, never above `M_+`; matter of either sheet outside contributes nothing. Every direction-averaged dynamical estimate returns at most the visible mass. |
| BJ-C382 | PROVED_HERE | Exact static closure: `M_K[g_+](S) = M_T^+(V) - M_T^-(V)` (Tolman masses of each sheet in its own metric, weights `e^{-+2psi}`); with the strong energy condition on the other sheet, `M_K[g_+](S) <= M_T^+(V)` for every surface. |
| BJ-C383 | PROVED_HERE | Reciprocal identity: `M_K[g_-](S) = -M_K[g_+](S)` for every closed surface. |
| BJ-C384 | PROVED_HERE | Tidal virial bound (static quadratic tide from outside, spherical positive mass with non-increasing mean density, bound tracers): `|f| <= sqrt(6) eps' <= 2`, so `M_vir <= 3 M_+` (sharp); `f <= 0.3393` for a point-like mass (sharp); `0.353`-`0.371` for Milky-Way-like baryons; `f = 0` for tracers spread over all directions. Orbit test: `M_vir/M = 0.991`, `0.996`, needle `1.036`. |
| BJ-C385 | PROVED_HERE | Midplane identity `Phi_zz = 4 pi G rho_eff - (1/R) d(v_c^2)/dR`: a flat curve made by an external field leaves only the local visible density as vertical support; for point-like baryons `Phi_ext,zz = -G M_b/R^3`. A ring for the Milky Way needs `4.9e11`-`1.8e13` solar masses of felt negative mass (a sphere of mean negative density of 1.6-5.3 Mpc) and pushes the disk out of its plane 13-31 times harder than the Galaxy holds it. |
| BJ-C386 | PROVED_HERE | Petit's exact solution has `k = -1` and `Omega_eff = 2q`; with `q0 = -0.087 +- 0.015` and `Omega_b = 0.0493`, the felt density of the other sheet is `Omega~_- = 0.223 +- 0.030` (`2.8e10` solar masses per Mpc^3). |
| BJ-C387 | PROVED_HERE | Dilution: an emptied region mimics at most `0.22 rho_c` (`1.7e-5` of the Milky Way's mean density inside 40 kpc, `6e-4` of the missing density of clusters inside `r500`); full-profile lensing is raised by at most `rho~_- L` (0.56 solar masses per pc^2 per 20 Mpc); a truncated aperture estimate biased by a negative annulus by a factor 7 needs the negative content of a 34 Mpc sphere. |
| BJ-C388 | NUMERICAL_EVIDENCE | Needed ratios of dynamical to visible mass: Milky Way 6.6 (3.35 with every assumption in favour of Janus), massive clusters 6.9 (X-ray) and about 10 (weak lensing); all above every Janus ceiling (1, 1.34-1.37, 3). |
| NG-120 | PROVED_HERE (bounds), NUMERICAL_EVIDENCE (data) | Negative mass cannot replace dark matter in bound systems, in the Janus Newtonian law and exactly in the static closure: at most a factor 3 for any tracer population that stays bound, and in a disk only at the price of pushing it out of its plane. Within its published equations Janus needs unseen positive matter in galaxies and clusters, or a force law that departs from its own Newtonian limit. |

Status changes:

| ID | Change |
|---|---|
| SOURCE_JANUS claim "negative mass confines galaxies, flat rotation curves without dark matter" (D'Agostini & Petit 2018, citing Farnes 2018) | `REFUTED` for galaxies and clusters by NG-120. Farnes's negative matter follows Bondi's rules, opposite to Janus's. |
| BJ-C375 | Unchanged: weak-field lensing of the other sheet's matter is that of a deficit; BJ-C387 bounds how much it can add around bound systems. |

Open: vertical structure of outer gas disks as a direct test of any planar mechanism; non-static strong-field
regimes; a Janus model of galaxies with unseen positive matter, if anyone proposes one.
