# A mathematical completion of the Janus model: synthesis of the December 2026 pass

Branch `research/static-reciprocity` (not merged). External pass, 8 to 14 December 2026.
French version: `docs/SYNTHESE_2026-12_passe_externe.md`.

This document gathers the results of the eight notes of the branch for a reader who has not followed them.
Each statement carries an identifier (`BJ-C…` for a result, `NG-…` for a no-go) and a status; the table in
section 11 points to the notes and scripts.

Statuses: `PROVED_HERE` (derived here and checked by exact computer algebra), `KNOWN_THEOREM` (classical
result), `SOURCE_JANUS` (statement of a paper of the Janus programme, as read), `CONJECTURE`, `OPEN`.

**Disclaimer.** This work was produced with AI assistance (the earlier notes of the repository with OpenAI
Codex, this pass with Claude). It has not been peer-reviewed. It is independent of, and not endorsed by,
J.-P. Petit or his collaborators.

---

## 1. One-page summary

The Janus model of J.-P. Petit describes two populations of matter, with opposite masses, that interact only
through gravity: like masses attract, unlike masses repel. Its coupled field equations contain an
"interaction tensor" whose general form is not known; the paper published at the end of November 2026 calls
it an open problem. The question addressed here is: what can a mathematically consistent version of these
equations be, and what can it not be?

Main results, in plain words (Alice and Chloe live on our sheet, Bob on the other one):

1. **For bodies at rest there is an exact, local rule.** The metric of the other sheet follows from ours by a
   simple operation (Buchdahl's reciprocity). It gives the exact interaction tensor in that sector, with the
   pressure sign that Petit had chosen, an extra `6p` in the energy entry and a factor that is exactly the
   ratio of determinants.
2. **That pressure sign is forced.** If a strut keeps Alice and Chloe apart, the other sheet must see the
   strut with the same sign, because the force between two bodies depends on the product of their masses,
   which does not change when both change sign.
3. **The rule extends neither to motion nor to rotation.** It is not compatible with special relativity
   outside the static case, and no local rule of the same kind exists for a rotating source.
4. **In free fall, no tensor built from matter works.** Twice the force is missing, and it has to sit in the
   vacuum between the bodies. The object being sought is a stress of the gravitational field, not a matter
   tensor.
5. **Exact solutions with both kinds of mass exist.** The Janus force law is exact there. Two masses `m` of
   our sheet and one mass `m/4` of the other sheet, placed half-way, are in equilibrium with no support.
6. **The "two sheets" already exist in general relativity for an ideal rotating object.** The second sheet
   is the same solution read at a mirror point. But for an object made of ordinary matter the passage between
   the sheets is always buried inside the matter and does not exist.
7. **Negative mass cannot stand in for dark matter** (section 14). Whatever Bob's sheet places around a
   galaxy, the mass that Alice deduces from the motions of stars and gas is at most the visible mass when she
   averages over directions, and at most three times it for any population that stays bound; a disk can be
   pulled harder in its plane only by being pushed out of it. The Milky Way and galaxy clusters need 3.3 to 10
   times. Petit's own fit of the expansion leaves far too little negative mass to change this.
8. **The published Janus expansion law does not fit today's data** (section 15). It makes the expansion
   accelerate at all times, more strongly in the past. Modern supernova samples prefer the standard model, and
   the distances measured by DESI exclude the law outright: without any model they show that the expansion was
   slowing down when the universe was two to three times smaller.
9. **No variant with the baryons alone does better** (section 16). In the published equations the sign of the
   acceleration is locked, whatever Bob's sheet does, and the data show that it changed. Bob's matter can slow
   Alice's expansion by 4 % at most between the two epochs where DESI measures 19 %, and no mixture of ordinary
   fluids on his side can first push and then hold back. Fitting the data would take either a negative sector
   that switches on and off with no equation behind it, or an attractive dark matter several times the baryons.

What these results are not: apart from four tests against public data (sections 13 to 16), they are not
confronted with observations; they say nothing about quantum theory, and have not been read by anyone outside.

---

## 2. Starting point

### 2.1 What the Janus programme publishes

`SOURCE_JANUS` (papers read through automatic text extraction; equations are partly illegible there).

- [Petit, Margnat and Zejli 2024](https://doi.org/10.1140/epjc/s10052-024-13569-w) write two coupled field
  equations, with opposite Einstein constants, whose cross terms carry the square root of the ratio of
  determinants. Inside a star the interaction tensor has its pressure entries flipped (their eq. 125 against
  117), the determinant ratio is taken close to 1 (eq. 126), and the second equilibrium equation (eq. 127)
  agrees with the first (eq. 120) only in the Newtonian approximation.
- [Petit 2026](https://doi.org/10.4236/jmp.2026.1711064) writes this tensor with a pressure function "to be
  determined", repeats that the two equilibrium equations coincide only in the Newtonian approximation, and
  calls the general non-linear form an open problem. In homogeneous cosmology conservation is exact.

### 2.2 Objections

- T. Damour's criticism (notes of 2019 and 2022, known here through the account given in Petit 2026): the
  right-hand side of the second equation must be conserved, which would force the same matter to follow the
  geodesics of both metrics.
- [Hohmann and Wohlfarth 2009](https://doi.org/10.1103/PhysRevD.80.104011): no theory with two metrics, local
  second-order field equations and matter coupled only to its own metric gives exactly opposite forces in the
  Newtonian limit.
- [Luminet 2026](https://doi.org/10.48550/arXiv.2609.26834) (preprint) lists seven gaps: action principle,
  degrees of freedom and ghost, covariant consistency, weak-field limit and the assumptions of the previous
  theorem, stability, observations, Kerr phenomenology.

### 2.3 Three possible readings

| | Description | Status in this repository |
|---|---|---|
| Option A | one dynamical metric, read in two ways; one-graviton action | architecture of the repository |
| Option B | static reciprocity: exact and local, no dynamical extension | exact benchmark |
| Option D | two dynamical metrics, two Einstein-Hilbert terms | form of the 2025-2026 papers |

Conventions: `G = c = 1`, signature `(-+++)`, static metrics `g = -e^{2 psi} dt^2 + e^{-2 psi} ghat`,
`sigma` = trace of the spatial stress (`3p` for a fluid),
`tau_ij = psi_i psi_j - ghat_ij |grad psi|^2 / 2`, `C = 2M/R`.

---

## 3. Result 1: the exact rule for bodies at rest

`PROVED_HERE` (BJ-C322 to BJ-C327); the reciprocity itself is a `KNOWN_THEOREM` (Buchdahl 1954, quoted from
memory, not re-read).

The static Einstein equations reduce to

```text
Lap psi = 4 pi e^{-2 psi} (rho + sigma) ,        Ghat_ij = 2 tau_ij + 8 pi T_ij .
```

The reciprocity `P : (psi, ghat) -> (-psi, ghat)`, i.e. `g_tt -> 1/g_tt` and `g_ij -> g_tt^2 g_ij`, sends
every vacuum solution to a vacuum solution. With sources one has the exact identity

```text
G[P g]^t_t = e^{-4 psi} ( -G^t_t + 2 G^k_k ) ,        G[P g]^i_j = e^{-4 psi} G^i_j .
```

Consequences:

- **Exact static Janus system**, with a single potential read with two signs:
  `Lap psi = 4 pi [ e^{-2 psi}(rho_+ + sigma_+) - e^{2 psi}(rho_- + sigma_-) ]`,
  `Ghat_ij = 2 tau_ij + 8 pi (T^+_ij + T^-_ij)`.
- **Exact interaction tensor** in Petit's notation: `diag(rho c^2 + 6p, +p, +p, +p)` times
  `sqrt(|g|/|gbar|) = e^{-4 psi}`.
- Schwarzschild pair `+M / -M`, the two sheets being identified at equal isotropic radius (areal radii `r` and
  `r - 2M`).
- **Uniqueness**: `P` is the only ultralocal static rule with a local cross source (BJ-C325).

Comparison with the published record (BJ-C328, BJ-C329, BJ-C346, BJ-C348 to BJ-C351):

| | Published | Exact local rule |
|---|---|---|
| pressure entries | flipped sign, then a function "to be determined" | `+p`, derived |
| energy entry | `rho c^2` | `rho c^2 + 6p` |
| factor | close to 1 | `e^{-4 psi}` exactly |
| second equilibrium equation | Newtonian agreement only | identical to the first |

Ratio of the two published equilibrium equations for a constant-density star: `(1 - C)/(1 + C)` at the
surface, i.e. 0.999992 for the Sun and 0.43 for `C = 0.4` (0.23 at the centre).

**Important nuance (BJ-C349).** The published ansatz is not inconsistent in the static spherical case: its
function "to be determined" always exists; it is the pressure of the interior Schwarzschild solution of
opposite density. The published framework is therefore *underdetermined* in this sector, and the reciprocity
is one selection among others, the only ultralocal one. The two selections give different geometries for the
other sheet: same mass `-M`, compactness `C` for one and `C/(1 - C)` for the other (BJ-C350). On the exact
rule the factor is `(1 + z)^4`, i.e. 81 at the redshift `1 + z = 3` used in the 2025-2026 papers on black
holes (BJ-C351).

---

## 4. Result 2: what this rule cannot do

`PROVED_HERE`.

- **NG-114.** `P` is not the restriction of a rule compatible with changes to a moving frame (witness: a
  static metric invariant under a boost).
- **NG-112.** At second order no cross source that is an algebraic, covariant function of the matter tensor
  is conserved (witness: a ball of dust).
- **NG-117.** No local rule of the same kind exists for a rotating source. In vacuum the partner of a
  rotating object is given by the Ernst inversion: the Kerr pair `(M, a; r) -> (-M, a; r - 2M)` is exact,
  with `omega' = -(1 - 2M/r) omega` for the frame dragging (BJ-C341).

---

## 5. Result 3: stress flux and free fall

`PROVED_HERE` at second order (NG-116, BJ-C342) and at Newtonian order (NG-118).

**Bodies held by supports.** Take a rule that acts on the spatial metric by a factor `c` (`c = -1`: everything
changes sign; `c = +1`: reciprocity). The other sheet sees the matter stresses as `c T_ij`, plus a field
stress `W_c` that depends only on the masses and their positions and must carry the flux `(c - 1) F` around
each body (`F` = force on that body). Two ways of holding the same masses (a strut between them, or two
strings to the outside) have the same `W_c`; it cannot vanish outside matter in both cases unless `c = +1`.
Hence:

- vacuum on the other side, for every way of holding the bodies, forces the sign of the reciprocity, which is
  that of the published pressure flip;
- with the covariant rule (`c = -1`) the other sheet necessarily sees a halo of field stress around
  non-spherical systems. Its relative size is of order `GM/(r c^2)`, i.e. `10^-8` at the Earth-Sun distance.

**Free fall.** For dust in free fall, the source seen by the other sheet has density `-rho`, momentum density
`a rho v` and stress `b rho v v + W`. Conservation gives

```text
continuity:   (1 + a) div(rho v) = 0 ,
momentum:     (b - a) div(rho v v) + (1 - a) rho grad Phi + div W = 0 .
```

The first requires `a = -1`; the second would require `a = +1` if `W` vanished. What remains is
`div W = -2 rho grad Phi`: `W` carries the flux `2F` around each body and does not vanish in the vacuum
between two bodies. This is the part of Damour's objection that the published reply (each species follows its
own metric) does not address, and it is exactly the field stress contained in option A.

---

## 6. Result 4: exact solutions with both kinds of mass

`PROVED_HERE` (BJ-C354 to BJ-C360).

- The exact static system admits the whole Weyl class with **signed** sources: a body of own mass `m` enters
  the common potential as `-m/r` if it is on our sheet, `+m/r` otherwise. Both sheets are exact vacuum
  metrics; each sees its own bodies as positive.
- On the axis the conical defect between two bodies is `-4` times the sum of `q_i q_j / d_ij^2` over the
  separated pairs. Two bodies of the same sheet need a strut (they attract), two bodies of different sheets a
  string (they repel). **The Janus force law is exact** in this class.
- **Equilibrium without support.** Impossible with two bodies. With three collinear bodies, possible if and
  only if the signs alternate; symmetric case: two masses `m` at distance `L` and one mass `m/4` of the other
  sheet half-way. The axis is regular everywhere. Seen from afar: mass `7m/4` for one sheet, `-7m/4` for the
  other.
- For spherical bodies, exact correction: `mu = [2m^2 - L^2 + L sqrt(L^2 - 3m^2)] / (2m)`
  `= m/4 - (9/16) m^3/L^2 - ...`.
- At Newtonian order this equilibrium has a stable mode along the axis (`omega^2 = 36 G m/L^3`), an unstable
  sideways mode (`omega^2 = -18 G m/L^3`) and a neutral dilation. For one solar mass and `L` = 1 astronomical
  unit: period 61 days, growth time 14 days.
- For such unsupported equilibria options A and B coincide at second order (BJ-C357): a test case that does
  not depend on the architecture.

---

## 7. Result 5: the two sheets in the Kerr family

`PROVED_HERE`; the building blocks (Ernst potential of Kerr, negative-mass region, disk source) are
`KNOWN_THEOREM`s quoted from memory, not re-read.

- **BJ-C361, BJ-C362.** For Schwarzschild and Kerr the second sheet is not a new metric:
  `g_-(t, r, theta, phi) = g_Kerr(M, a)(t, 2M - r, pi - theta, phi)`. The Janus rule is the reflection
  `(r - M, cos theta) -> -(r - M, cos theta)`. It leaves the Weyl coordinates unchanged: the full space covers
  the Weyl half-plane twice, and the two pre-images of a point are partners. The mirror of our exterior is the
  region `r < 0`, beyond the ring, where the mass appears negative.
- **BJ-C363.** For Schwarzschild, in isotropic radius, two involutions commute: `rho -> -rho` changes the sign
  of the mass; `rho -> M^2/(4 rho)` (the Einstein-Rosen bridge) reverses time without changing the mass.
  Reversing time is therefore not enough to reverse the gravitational mass.
- **BJ-C365 to BJ-C367.** On the axis of Kerr the motion obeys the exact potential
  `V(r) = -M r / (r^2 + a^2)`, which is odd: a well on our side, a hill of the same size on the other. A
  particle crosses the disk and comes out repelled if its speed at infinity is at least `sqrt(M/(M + a))`
  times that of light. Its continued worldline is that of a particle of the other sheet; its energy stays
  positive.
- **BJ-C369, BJ-C370.** The field of Kerr is the Newtonian potential shifted into the complex domain; the two
  sheets are the two branches of a square root. Read on a single sheet, the disk is a layer of negative
  density `-M a / (2 pi (a^2 - w^2)^(3/2))`.
- **NG-119.** The disk has radius `a = J/(M c)`, always smaller than the radius of a body that rotates slower
  than light (Earth: 3.3 m; Sun: 320 m; millisecond pulsar: 0.7 km). It is therefore inside the matter, where
  there is only one sheet. **The passage does not exist for an ordinary body**; established with Newtonian
  kinematics, conjectural in full general relativity.

---

## 8. The covariant one-graviton class (option A)

`PROVED_HERE` at second order, formal (BJ-C333 to BJ-C337, BJ-C343); `OPEN` for causality (BJ-C344).

- Requiring exact general relativity in each pure sector is equivalent to a hidden symmetry of the
  Einstein-Hilbert action under the readout rule. Only part of the second order of that rule is fixed; the
  rest (the "hook class") is free.
- This requirement is incompatible with a local readout rule (NG-113): the readout is necessarily non-local
  at second order.
- The source seen by the other sheet contains the field stress:
  `E[g_-] = T + (4/3) V(s,s) + 2 V(s,f) - (2/3)(P_T - 1) V(s,s)`. Section 5 shows that this term is
  necessary.
- For radiation, the canonical rule with the time-symmetric Green function is the "cross-Moller deck" of the
  August 2026 notes: an incoming wave `f` on our side corresponds to an outgoing wave `-f` on theirs.
- Open question: with radiating matter on the other sheet, the second-order readout is either retarded on one
  side and advanced on the other, or time-symmetric.

---

## 9. Position with respect to the published record

With respect to the theorem of Hohmann and Wohlfarth (BJ-C352): exactly opposite forces require a singular
mixing matrix, i.e. a single potential read with two signs. Option A obtains it by dropping "two field
equations"; option B likewise, in statics only; the published system obtains it through a singular,
non-diagonal source matrix, which matter actions each coupled to their own metric do not produce.

With respect to the seven points of Luminet's review:

| Point | State |
|---|---|
| action principle | option A: one action; option B: reduced action in statics; published system: not established here |
| degrees of freedom, ghost | option A: one graviton; not treated for two metrics |
| Bianchi identities | option A: by construction; option B: exact in statics; matter in free fall: NG-118 |
| weak field, exclusion theorem | BJ-C352 |
| stability | not treated (except the three-body equilibrium, Newtonian) |
| observations | not treated |
| Kerr | exact pair in vacuum; no local rule with sources; no passage for an ordinary body |

---

## 10. Reliability and limits

**What is checked, and how.**

- Twelve scripts of exact computer algebra (`research/scripts/`), all re-run on 2026-12-14: all finish without
  error. Three lines print `False`; they are expected negative witnesses (the boost non-invariance of NG-114,
  a competing rule discarded for uniqueness, and the gauge check of `mu`).
- 102 Lean theorems (`BornJanus/StaticReciprocity.lean`, 15; `BornJanus/StressFluxFollowUp.lean`, 45;
  `BornJanus/ConfinementBounds.lean`, 20; `BornJanus/CosmologyKinematics.lean`, 8;
  `BornJanus/ExpansionRequirements.lean`, 14),
  compiled by continuous integration. **They cover only the algebraic kernels.** The differential statements
  (reduction of the Einstein equations, Weyl quadrature, flux integrals) are checked by the scripts, not by
  Lean. The physical arguments (sections 5 and 7) are checked by neither beyond their identities.

**Errors made along the way, corrected and recorded.**

1. A comparison of the parameter `mu` with solar-system tests, announced before the gauges were checked
   (refuted, BJ-C311).
2. The claim that the requirement of section 8 "selects `mu`" (refuted, NG-115).
3. A wrong sentence about compensated shifts and a missing term in the formula of section 8: the field stress
   is not conserved inside matter (BJ-C340).
4. Presenting the exact rule as "the" missing tensor, whereas the published ansatz also closes exactly in the
   static spherical case (BJ-C349).

**General limits.**

- No external review.
- Observations enter only through the four tests of sections 13 to 16; nothing on quantum theory, structure
  formation or the CMB.
- Sections 5, 6 (oscillations) and 8 are second-order or Newtonian-order statements.
- The source papers were read through automatic extraction; several classical results are quoted from memory.
  Any formula attributed to a paper should be checked in the paper.
- The solutions of section 6 use idealised point bodies; those of section 7, the ideal eternal vacuum
  solution.

---

## 11. Table of statements

| Statements | Subject | Note (`research/derivations/`) | Script (`research/scripts/`) |
|---|---|---|---|
| BJ-C322 to C339, NG-112 to 115 | reciprocity, non-extension, covariant class | `2026-12-09_static_reciprocal_deck_…` | `static_reciprocity_checks.py`, `covariant_no_go_checks.py`, `sgr_toy_selector.py` |
| BJ-C340 to C347, NG-116, NG-117 | stress flux, rotation, cross-Moller | `2026-12-09_followup_stress_flux_…` | `followup_checks.py` |
| BJ-C348 to C353, NG-118 | published ansatz, free fall, exclusion theorem | `2026-12-09_published_ansatz_…` | `published_ansatz_checks.py` |
| BJ-C354 to C360 | exact solutions, three-body equilibrium | `2026-12-09_exact_static_solutions_…` | `exact_static_janus_solutions.py`, `equilibrium_extensions.py` |
| BJ-C361 to C364 | two sheets in Kerr | `2026-12-14_two_sheet_cover_…` | `kerr_two_sheet_cover.py` |
| BJ-C365 to C368 | particle through the disk | `2026-12-14_particle_through_…` | `kerr_disk_crossing.py` |
| BJ-C369 to C371, NG-119 | real rotating bodies | `2026-12-14_kerr_door_and_real_bodies.md` | `kerr_door_and_real_bodies.py` |
| BJ-C372 to C376 | the Janus void | `2026-12-14_janus_void_…` | `janus_void.py` |
| BJ-C377 to C380 | void lensing data (SDSS) | `2026-12-15_void_lensing_…` | `void_lensing_compact_bound.py` |
| BJ-C381 to C388, NG-120 | negative mass and dark matter | `2026-12-15_negative_mass_…` | `janus_confinement_bounds.py` |
| BJ-C389 to C394, NG-121 | expansion law against SN and BAO data | `2026-12-15_janus_cosmology_…` | `janus_cosmology_modern_data.py` |
| BJ-C395 to C400, NG-122 | what a Janus expansion would need | `2026-12-16_what_janus_expansion_…` | `janus_expansion_requirements.py` |

Review of the 2025-2026 publications (in French): `docs/sources/2026-12-09_publications_petit_2025_2026_revue.md`.
Claim deltas: `docs/claim_deltas/2026-12-0*`, `2026-12-14_*`, `2026-12-15_*` and `2026-12-16_*`. Current state: `STATUS.md`.

To reproduce: `python3 research/scripts/<name>.py` (Python 3 with sympy, mpmath, numpy, scipy); `lake build` for Lean.

---

## 12. Addendum (2026-12-14): the Janus void

`PROVED_HERE` unless stated (BJ-C372 to BJ-C376; note `research/derivations/2026-12-14_janus_void_exact_equilibrium_and_lensing.md`).

- A thin shell of ordinary dust around a body of the other sheet is in exact static equilibrium: Newtonian
  ratio 2 to 1 (shell mass `2 mu` around a negative mass `mu`), exact relation `m_out = mu R/(R + 2 mu)`.
- The equilibrium is unstable, but the e-folding time is thousands of Gyr for void scales.
- Seen from our sheet, a compact negative centre dims and hides background sources (an "umbra" of about twice
  the Einstein angle, about 2 arcmin for `10^15` solar masses at 1 Gpc).
- For weak lensing, negative mass of the other sheet is indistinguishable from a deficit of our matter: void
  lensing locates the negative mass but cannot confirm or refute the picture by sign or amplitude. Published
  void-lensing profiles are described as cored, which in the Janus reading points to negative mass filling the
  void rather than a compact conglomerate.
- `CONJECTURE`, order of magnitude: with baryons only, the walls are 4 to 8 times too light for static
  equilibrium, so Janus voids must expand.

## 13. Addendum (2026-12-15): first test against public lensing data

`NUMERICAL_EVIDENCE` unless stated (BJ-C377 to BJ-C380; note
`research/derivations/2026-12-15_void_lensing_bound_on_compact_negative_mass.md`, figure
`research/figures/2026-12-15_void_lensing_compact_bound.png`).

- Data: the public stacked weak-lensing measurement of 901 SDSS voids
  ([Melchior et al. 2014](https://doi.org/10.1093/mnras/stu456)). The reading reproduces the published statistics.
- In the weak-field Janus reading a compact negative-mass conglomerate at a void centre gives a `1/R^2` shear
  profile. None is seen: a negative mass within a few per cent of the void radius is below 1 % of the mean matter
  mass of the void volume; the limit grows with the size of the mass or its offset from the catalogued centre.
- `CONJECTURE`, reading: a conglomerate carrying a void's lensing deficit (about 5.5 % of that mass, from the
  UNIONS measurement) must fill a ball of radius at least a third of the void radius, or sit at least 0.16 void
  radii from the catalogued centre. Compact central conglomerates are disfavoured; large diffuse ones are allowed.
- Limits: centring accuracy of the void catalogue not quantified (stated as a function of it); no random-point
  subtraction available; reference levels from another catalogue.

## 14. Addendum (2026-12-15, second part): can negative mass hold galaxies together?

`PROVED_HERE` unless stated (BJ-C381 to BJ-C388, NG-120; note
`research/derivations/2026-12-15_negative_mass_cannot_replace_dark_matter.md`, figure
`research/figures/2026-12-15_janus_confinement_ceilings.png`, Lean `BornJanus/ConfinementBounds.lean`).

The 2018 supernova paper of the programme counts among the model's successes that negative mass surrounding
galaxies "confines" them and explains their flat rotation curves, in place of dark matter. Tested here:

- `KNOWN_THEOREM` (Gauss): the flux of gravity through any closed surface measures our matter inside minus the
  other sheet's matter inside. Matter outside does nothing; negative mass can only lower it. Exact version in the
  static closure: Komar mass = Tolman mass of our sheet minus Tolman mass of the other sheet, and the other sheet
  sees exactly the opposite Komar mass through every surface.
- Tracers that are not round: an external tide inflates the virial mass of a population that stays bound by at
  most a factor 3 (sharp), 1.34 for a point-like mass (sharp), 1.37 for baryons like the Milky Way's, and not at all for tracers
  spread over all directions.
- Disks: matter outside can pull gas inward in the plane only by pulling it out of the plane. A ring doing it for
  the Milky Way needs the negative content of a sphere of 1.6 to 5.3 Mpc and pushes the disk out of its plane 13
  to 31 times harder than the Galaxy holds it.
- Petit's expansion fit (`q0 = -0.087`) gives a mean felt negative density of 0.22 times the critical density.
  An emptied region mimics at most that, against `1.3e4` (Milky Way inside 40 kpc) and 500 (clusters inside
  `r500`).
- `NUMERICAL_EVIDENCE`: the Milky Way needs 6.6 times its visible mass (3.3 with every assumption chosen in favour
  of Janus), massive clusters 7 to 10. All above every ceiling.
- **NG-120.** Negative mass cannot replace dark matter in bound systems. Within its published equations Janus needs
  unseen positive matter there, or a force law that departs from its own Newtonian limit. The 2018 paper supports
  confinement by citing Farnes (2018), whose negative matter follows Bondi's rules (drawn toward ordinary matter),
  not those of Janus.

## 15. Addendum (2026-12-15, third part): the Janus expansion law against modern data

`NUMERICAL_EVIDENCE` unless stated (BJ-C389 to BJ-C394, NG-121; note
`research/derivations/2026-12-15_janus_cosmology_against_modern_data.md`, figure
`research/figures/2026-12-15_janus_cosmology_modern_data.png`, Lean `BornJanus/CosmologyKinematics.lean`).

- `PROVED_HERE`: Petit's exact solution is the dust Friedmann model without cosmological constant, with
  `Omega_eff = 2 q0 < 0` and negative curvature. Its expansion accelerates at every epoch, more strongly in the
  past (`q(z) = q0 (1+z)/(1 + 2 q0 z)`), and the comoving expansion speed was smaller in the past.
- The fits use the public likelihood files of JLA, Pantheon+, DES-SN5YR, DES-Dovekie, Union3 and DESI DR2 BAO;
  they reproduce every published standard fit, and on JLA they find Petit's `q0` within errors (-0.067 against
  -0.087).
- Supernovae alone prefer flat LCDM by a chi-square difference of 8 (JLA) to 47 (Pantheon+), with the same number
  of parameters; Petit's own `q0` is 51 to 69 above LCDM on the modern samples.
- DESI BAO with a free ruler: best Janus chi-square 569 for 13 points, against 10 for LCDM; still 130 against 10
  without the Lyman-alpha point.
- Without any model, the radial BAO give `adot(2.33)/adot(0.934) = 1.187 +- 0.019`: the expansion was slowing
  down between the two epochs (9.6 sigma; mostly from the Lyman-alpha point). Every Janus solution predicts a
  value below 1. The April 2025 manuscript says DESI confirms a stronger acceleration in the past; DESI measures
  the opposite.
- **NG-121.** The published Janus expansion law, and the whole family `a^2 a'' = const`, is excluded by geometric
  data alone, independently of `H0`, of the BAO ruler and of the early universe.

## 16. Addendum (2026-12-16): what a Janus expansion would need

BJ-C395 to BJ-C400, NG-122; note `research/derivations/2026-12-16_what_janus_expansion_would_need.md`, figure
`research/figures/2026-12-16_janus_expansion_requirements.png`, Lean `BornJanus/ExpansionRequirements.lean`.

- `PROVED_HERE`: in the published dust system our expansion sees only the constant `E`; the sign of the
  acceleration is locked, whatever the ratio of the scale factors, `c-bar`, `G` or `c` do in time.
- The data show a sign change: deceleration between `z = 2.33` and `0.93` (DESI, 9.6 sigma) and acceleration
  since `z = 0.93`, found with a free expansion rate and free curvature (forbidding it costs a chi-square of 62).
  The exit left open by NG-121 is closed for the published system.
- `PROVED_HERE` (bound): with the baryons as the only attractive matter, any felt component with `w >= -1/3` (the
  matter of the other sheet, felt as dust whatever its scale factor does, and its radiation) limits
  `adot(2.33)/adot(0.934)` to 1.043, any curvature; DESI measures `1.187 +- 0.019` (7.4 sigma).
- `PROVED_HERE` (logic): any mixture of separately conserved negative fluids, whatever their equations of state,
  gives a log-convex profile, which cannot first rise and then fall as the data require.
- Fits with baryons only: a negative fluid with constant or time-varying `w` is 349 to 440 worse than flat LCDM; a
  negative density of free shape does better only by spiking at the redshifts where DESI measures.
- **NG-122.** No two-sheet expansion with the baryons as the only attractive matter. A fit would need a negative
  sector that appears and fades around `z = 0.8` with no equation behind it, or an attractive matter of at least
  0.18 (0.4 to 0.8 in the fits), that is an ordinary dark matter.

## 17. Open questions, in order

1. **Theory with motion.** Causality of the second-order readout (BJ-C344); explicit field stress for two
   bodies, in equilibrium and then in free fall; instability of the three-body equilibrium beyond Newtonian
   order. This is the only question whose answer would change the whole picture.
2. **Selection rule in statics.** Which physical requirement separates the reciprocity from the
   equal-areal-radius ansatz?
3. **Choice of architecture.** Covariance with a halo (A) or clean vacuum without covariance (B): a decision
   for the maintainer, to be recorded in `docs/architecture.md`.
4. **Reversed time and negative energy.** Place the papers of the programme on PT-symmetric wormholes with
   respect to BJ-C363.
5. **Negative masses in the large voids.** A Janus prediction for the size of the negative-mass distribution
   inside a void (N-body, two-sheet Newtonian law), to be compared with the bound of section 13; the same test
   on the larger UNIONS and DES samples.
6. **Galaxies and clusters in Janus.** After NG-120: unseen positive matter, or a departure from the Newtonian
   limit inside bound systems? Any planar mechanism would leave outer gas disks without halo support (BJ-C385),
   which the vertical structure of those disks can test.
7. **Expansion: what remains after NG-122.** A two-sheet action in which energy flows between the sheets so that
   the felt negative density appears and fades around `z = 0.8`, or an attractive dark matter. Any proposal can
   be tested at once with `janus_expansion_requirements.py`.
8. **Rigorous relativistic version of NG-119**, and a check of the classical results quoted from memory.
