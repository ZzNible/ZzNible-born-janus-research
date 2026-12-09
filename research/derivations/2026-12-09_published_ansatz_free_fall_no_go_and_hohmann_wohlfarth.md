# Published ansatz of 2026, free-fall no-go, and the Hohmann-Wohlfarth theorem

Date: 2026-12-09 (third part, external). Branch: `research/static-reciprocity`.
Follows `2026-12-09_followup_stress_flux_no_go_rotation_and_cross_moller.md` and the source review
`docs/sources/2026-12-09_publications_petit_2025_2026_revue.md`.
Checks: `research/scripts/published_ansatz_checks.py` (11 s). Lean: additions to
`BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

1. The paper published on 2026-11-26 (J. Mod. Phys. 17, 1530) does not give a general interaction tensor.
   In a static star it writes `diag(rho, q, q, q)` with `q(r)` "to be determined", and says the general
   non-linear form is an open problem (BJ-C348).
2. That ansatz is **not inconsistent** in the static spherical case: it closes exactly, `q` being the pressure
   of the interior Schwarzschild solution of opposite density (BJ-C349). The static star is therefore
   underdetermined in the published framework, and the reciprocal closure is one selection among others.
   The two selections give different geometries for the other sheet (BJ-C350, BJ-C351).
3. **Free-fall no-go (NG-118).** For matter in free fall no cross source located on the matter can satisfy
   the conservation law of the second sheet: continuity and momentum balance require opposite signs of the
   image momentum. The missing stress has divergence `-2 rho grad Phi`, so it carries the flux `2F` around
   each body and is non-zero in the vacuum between two bodies. This is the part of Damour's objection that
   the published reply does not address, and it is exactly the field stress that architecture A contains.
4. **Hohmann-Wohlfarth (BJ-C352).** Exactly opposite forces require a singular mixing matrix: one potential,
   read with two signs. Architecture A realises this with one field equation and a readout. The published
   system realises it with a singular, non-diagonal source matrix, which own-metric matter actions do not
   produce.

Conventions: `G = c = 1`, signature `(-+++)`, `C = 2M/R`, constant-density stars in units `R = 1`.

---

## 1. What the published paper states

**BJ-C348 - Status: SOURCE_JANUS** (publisher page read in four parts through an automatic account;
equations partly garbled).

- Coupled system (its eqs. 71a-71b): `G = chi [T + phi Tbar]`, `Gbar = -chi [Tbar + phi' T]`, with
  `chibar = -chi`; in cosmology `phi = (abar/a)^(3+beta)`, `phi phi' = 1`. The general equations carry
  square roots of the determinant ratio (its eqs. 42a-42b).
- Star: interaction tensor `diag(rhobar, -qbar, -qbar, -qbar)` in mixed components with `qbar(r)` "a function
  to be determined", `qbar = -pbar` in the Newtonian limit. The second hydrostatic equation "cannot be
  identified" with the first "unless the Newtonian approximation is applied".
- General form: the text says it "has not been possible" to construct the general non-linear interaction
  tensor and calls it "an open problem for the mathematical geometer".
- Dense positive-mass sources: the interaction tensor is said not to be required there.
- Ghost: the Boulware-Deser question is declared irrelevant because the model is not based on massive
  gravitons. Action: a variant of the Damour-Kogan action.
- Reply to Damour's four-velocity argument: each species follows its own metric.

The June 2025 manuscript mentioned a conjectured system with determinant-ratio coefficients; the published
version, as read, does not contain it.

## 2. The published static ansatz closes exactly

**BJ-C349 - Status: PROVED_HERE** (check `A1`, `A2`).
Take a constant-density star (density `rho0`, compactness `C`), the same areal radius on both sheets, no
determinant factor, energy entry `rho0`. The second field equation is then solved exactly by

```text
gbar = -fbar^2 dt^2 + dr^2 / (1 + C r^2) + r^2 dOmega^2 ,   fbar = (3 sqrt(1 + C) - sqrt(1 + C r^2)) / 2 ,
q(r) = rho0 (sqrt(1 + C) - sqrt(1 + C r^2)) / (3 sqrt(1 + C) - sqrt(1 + C r^2)) ,
```

the interior Schwarzschild solution of density `-rho0`, matched to Schwarzschild(`-M`) at `r = R`. Both Bianchi
identities hold exactly. In static spherical symmetry the identity has one component and the free function
`q` absorbs it, for any density profile: `q` is the solution of the second hydrostatic equation.

Consequences:

- The published statement is accurate but weaker than it looks: the two equations differ only if one insists
  on `q = p`. Centre values: `p_c/rho0 = C/4 + C^2/4 + ...`, `q_c/rho0 = C/4 - C^2/4 + ...`.
- `q < rho0/3` for every `C`; at the Buchdahl limit `C = 8/9`, `p_c` diverges while `q_c/rho0 = 0.1199`.
- `q` is a non-local functional of the density profile (an integral), not a function of the local state of
  matter. Outside spherical symmetry the ansatz gives no rule: a symmetric tensor with prescribed divergence
  is not unique.

So what is missing in the published framework is not consistency in this sector but a **selection
principle**. Earlier notes of this pass described the reciprocal closure as "the" exact tensor; the accurate
statement is: it is the unique *ultralocal* one (BJ-C325), valid for all static configurations, with the
stress sign forced by BJ-C342.

## 3. Two selections, two geometries

**BJ-C350 - Status: PROVED_HERE** (check `A3`, `A4`; Lean `reciprocal_image_mass`).

| | published ansatz, no factor | reciprocal closure | published entries, factor kept |
|---|---|---|---|
| identification of the sheets | equal areal radius | equal `ghat` (isotropic radius) | equal areal radius |
| energy entry | `rho` | `f^-4 (rho + 6p)` | `sqrt(g/gbar) rho` |
| stress entry | `q` from an ODE | `f^-4 p` (local) | `q` from an ODE |
| image mass | `-M` | `-M` | `-M (1 - 3C/5 + O(C^2))` |
| image surface, areal radius | `R` | `R (1 - C)` | `R` |
| image compactness | `C` | `C / (1 - C)` | - |

The first two images have the same mass and different compactness, so they are different geometries, not
two coordinate descriptions of one. The third column shows that the determinant factor of the general
equations cannot simply be added to the published star entries: the image mass then differs from `-M` by
`3C/5`, about `2.5e-6` for the Sun.

**BJ-C351 - Status: PROVED_HERE** (check `A4`; Lean `determinant_factor_at_redshift_three`,
`buchdahl_surface_factor`). On the reciprocal closure the factor is `f^-4 = (1 + z)^4`: 81 at the redshift
`1 + z = 3` used in the 2025-2026 black-hole papers, `(1 - C)^-2` at the surface of a star, divergent where the
time factor vanishes (the "physical criticality" of those papers, `C = 8/9`). The reciprocal image is singular
there; the published-ansatz image stays regular. No statement about mass inversion follows from either.

## 4. Free-fall no-go

**NG-118 - Status: PROVED_HERE (Newtonian order).** Check `F1`, with `S2` of `followup_checks.py` for the
flux; Lean `free_fall_no_sign_assignment`, `free_fall_missing_stress`.

Setting: pure plus sector, dust in free fall, `d_t rho + div(rho v) = 0`,
`d_t(rho v) + div(rho v v) = -rho grad Phi`. The second sheet has the mirrored potential `-Phi` and an
effective source with density `-rho` (mirrored mass), momentum density `a rho v`, stress `b rho v v + W`.
Its conservation law (the Bianchi identity of the second equation at this order) reads

```text
continuity:  (1 + a) div(rho v) = 0 ,
momentum:    (b - a) div(rho v v) + (1 - a) rho grad Phi + div W = 0 .
```

Continuity forces `a = -1`. Then `div W = -2 rho grad Phi` (with `b = -1`): `W` carries the flux `2F` through
any closed surface around a body, so for two bodies falling toward each other it is non-zero in the vacuum
between them. A cross source that is a function of the local matter variables (any "interaction tensor"
`K[T]`, with any scalar coefficients) has `W = 0` outside matter and fails.

Remarks:

- Corrections to the image density of relative order `Phi` cannot help: they are smaller by a factor `Phi`
  than the terms that must cancel.
- Static equilibrium is the exception because supports exist: their stress can enter with the same sign and
  carry the flux (BJ-C342). Homogeneous cosmology is the other exception: there is no flux by symmetry.
- This is the dynamical counterpart of NG-116 and the Newtonian-order core of NG-112. It is also the content
  of Damour's objection that survives the published reply: the reply concerns which metric a test particle
  follows; the obstruction concerns the conservation of the *source term* of the second equation.
- Architecture A contains exactly such a `W` (BJ-C337): a field stress, non-zero in vacuum. So the object
  whose general form the published paper calls an open problem cannot be a tensor built from matter; in a
  one-graviton completion it is the gravitational field stress.

## 5. Position with respect to Hohmann and Wohlfarth

**BJ-C352 - Status: PROVED_HERE given KNOWN_THEOREM** (Phys. Rev. D 80, 104011 (2009), read through an
automatic account of the arXiv text). Check `H1`; Lean `hw_target_mixing_singular`,
`published_linear_source_singular`.

The theorem assumes (i) two tensor field equations from a diffeomorphism-invariant action, (ii) at most
second derivatives, (iii) sources `J.T` with a constant invertible matrix `J`, diagonal when each matter
sector couples to its own metric, (iv) a common flat vacuum, (v) a Newtonian limit for arbitrary static
dust. It excludes the mixing `Lap I = (1/2) [[1,-1],[-1,1]] rho`, because that matrix is singular while
`Q^-1 J` is invertible. For `N` metrics the determinant is `(2 - N) 2^(N-1)`.

Reading: exactly opposite forces mean that the two Newtonian potentials are one function with two signs.

| | (i) two equations | (ii) local, second order | (iii) invertible `J` | how the singular mixing arises |
|---|---|---|---|---|
| Architecture A | dropped: one equation, `g_-` is a readout | kept for the equation; readout non-local at second order | effective rank 1 | by construction |
| Option B (static `P`) | one potential `psi`, shared `ghat` | kept | rank 1 | by construction, statics only |
| Published system | kept | kept | dropped: `J ~ [[1,1],[-1,-1]]`, singular and non-diagonal | by the source terms |

A non-diagonal `J` cannot come from matter actions that each couple to their own metric; the authors of the
theorem list "matter coupled to both metrics" as a way out and note that it changes how matter propagates.
In the published system plus matter follows `g` only but sources `gbar`; NG-118 is where that shows up.
Architecture A is the way of obtaining the singular mixing while keeping own-metric coupling and an action.

## 6. Synthesis

**BJ-C353 - Status: CONJECTURE (programme reading).**

- Statics: the published framework is consistent but underdetermined; a selection principle is needed.
  Candidates: ultralocality (reciprocity), or equal areal radius with an integral `q`.
- Dynamics: no matter-located interaction tensor exists (NG-118); a field stress is required.
- The one-graviton architecture supplies that field stress and satisfies the exclusion theorem's logic, at
  the price of a non-local readout and of halos around unsupported or non-spherical systems (NG-116).

## 7. Verification record

```text
A1 published ansatz, C = 2/5: other sheet = interior Schwarzschild of density -rho0 : True ; matches Schw(-M) : True
A2 p_c/rho0 = C/4 + C^2/4 ; q_c/rho0 = C/4 - C^2/4 ; C = 0.4: 0.170271 vs 0.0718593 ; C = 8/9: q_c/rho0 = 0.11987
A3 reciprocal image: surface areal radius 1 - C ; mass -C/2 ; compactness C/(1 - C) ; interior residuals [0, 0, 0]
A4 factor (1 + z)^4 = 81 at 1 + z = 3 ; (1 - C)^-2 = 81 at C = 8/9 ; factor kept: image mass/(-M) = 1 - 3C/5
F1 continuity (1 + a) d_x(rho v) : True ; momentum (b - a) d_x(rho v^2) + (1 - a) rho d_x Phi : True ; d_x W = -2 rho d_x Phi
H1 target mixing det 0 rank 1 ; published linear source matrix det 0 rank 1 ; N-metric determinants (2-N) 2^(N-1) : True
```

## 8. Limits

- BJ-C348 rests on an automatic account of the publisher page; formulas there are partly garbled, and the
  absence of the conjecture in the published version is "as read".
- BJ-C349 to BJ-C351 are for constant density; the closure of the ansatz by an ODE holds for any profile.
- NG-118 is a Newtonian-order statement for dust; pressure adds supports locally and does not change the
  flux argument for separated bodies.
- BJ-C352 uses the theorem's assumptions as reported; the comment by Hossenfelder and the theory it defends
  were not read.

## 9. Next

1. Selection principle for static interiors: find a physical requirement that separates the reciprocal
   closure from the equal-areal-radius ansatz (candidates: behaviour with both matters present, non-spherical
   configurations, involutivity of the rule).
2. In architecture A, compute the field stress `W` for two bodies in free fall and its effect on a minus
   test particle (former priority, now also the dynamical test of NG-118).
3. BJ-C344 (causality of the second-order readout).
