# Follow-up: stress-flux no-go, rotation, cross-Moller deck, and one correction

Date: 2026-12-09 (second pass, external). Branch: `research/static-reciprocity`.
Companion of `2026-12-09_static_reciprocal_deck_exact_closure_and_covariant_no_go.md` ("the main note").
It treats the open questions OQ-A, OQ-B, OQ-C of that note and corrects one statement in it.
Checks: `research/scripts/followup_checks.py` (11 s). Lean kernels: `BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

1. **Correction (BJ-C340).** In GR the quadratic field stress is not conserved inside matter: its divergence
   is the force density. A gauge-fixed Green operator applied to it returns a transverse projection, and the
   projection defect reaches outside matter. One sentence of the main note (4.3) was wrong and the formula of
   BJ-C337 lacked a term. Both are amended.
2. **Stress-flux no-go (NG-116) and the reciprocity sign (BJ-C342).** For static sources at second order,
   write the linear action of a readout on the spatial conformal metric as `hhat -> c hhat`. The other sheet
   sees the matter stresses as `c T_ij` plus a stress `W_c` that depends on the Newtonian potential only and
   must carry the flux `(c - 1) F` around every body (`F` = force on the body). Hence the other sheet is vacuum
   outside matter, for every way of holding the bodies in place, **only if `c = +1`**. This is the sign of the
   Buchdahl reciprocity and of the published pressure flip. The linear antipode (`c = -1`) leaves twice the
   force to a field stress that cannot sit on supports it does not know: in every covariant one-graviton
   completion the other sheet sees a field-stress halo around non-spherical static systems. No hook choice
   removes it. This answers OQ-A.
3. **Rotation (BJ-C341, NG-117).** The exact local static closure does not extend to rotating sources. In
   vacuum the stationary partner is the Ernst inversion (Kerr `(M, a) -> (-M, a)` exactly, frame dragging
   `omega' = -(1 - 2M/r) omega`), which is local in the twist potential, not in the metric, and undefined
   where a momentum current flows. This answers OQ-C negatively.
4. **Radiation (BJ-C343).** With the time-symmetric Green function the canonical second jet, restricted to
   vacuum solutions, is `W_out R_0 W_in^{-1}`: the cross-Moller deck of the 2026-08-31 notes. This answers
   OQ-B positively at second order. A causality question for radiating sources is recorded as OPEN (BJ-C344).
5. **Weights (BJ-C345).** Each cubic vertex carries total weight 2 over its legs; when the action is quadratic
   in one field, putting the whole weight on that leg is an exact symmetry (reflection about the saddle).
6. **Source check (BJ-C346).** Second read of arXiv:2412.04644; the two published hydrostatic equations
   differ by the factor `(1 - C)/(1 + C)` at the surface (`C = 2GM/Rc^2`).

Conventions as in the main note: `G = c = 1`, signature `(-+++)`, static metrics
`g = -e^{2 psi} dt^2 + e^{-2 psi} ghat`, reduced equations `Lap psi = 4 pi e^{-2 psi}(rho + sigma)` and
`Ghat_ij = 2 tau_ij + 8 pi T_ij` with `tau_ij = psi_i psi_j - ghat_ij |grad psi|^2 / 2`.

---

## 1. Correction: the field stress is not conserved inside matter

**BJ-C340 - Status: PROVED_HERE** (checks `G1`, `S2`, `D2`; Lean `canonical_cross_source_with_remnant`,
`constant_density_virial`, `constant_density_remnant`).

- Four dimensions, Newtonian field `g = diag(-(1 - 2U), (1 + 2U) delta)`: the second-order Einstein tensor
  satisfies `d^j G2_ij = -2 Lap(U) d_i U`. It is conserved only where `Lap U = 0`.
- Static reduction: `d^j (2 tau_ij) = 2 Lap(psi) d_i psi = 8 pi rho d_i psi`, minus `8 pi` times the force
  density. The flux of `2 tau` through a closed surface around a body is `-8 pi F` (numerical check on two
  point masses: ratio 1.000000000000).
- A gauge-fixed Green operator `G` therefore gives `K G X = P_T X = X + Gamma^dagger zeta` on such an `X`,
  with `Gamma^dagger zeta = d_i zeta_j + d_j zeta_i - delta_ij d.zeta` (harmonic gauge) and
  `Lap zeta_i = - d^j X_ij`.

Consequences for the main note:

- 4.3: the compensated shift `Y_B` is **not** "local shift plus homogeneous solution" outside matter. The
  compensator source is not conserved, so `Y_B` has a gradient tail outside matter.
- 4.5 (BJ-C337): `E[g_-] = T + 2V + K J_2 = T + (4/3) V - (2/3)(P_T - 1) V + O(3)`.

Explicit instance. Take the static full-antipode reflection deck in harmonic gauge,
`psi_- = -psi`, `hhat_- = -hhat + 4 G tau[psi]`, and a constant-density Newtonian star (radius 1, pressure
`p`, `P = int p dV`, potential energy `Omega`). Then

```text
Ghat1[hhat_-] - 2 tau[psi_-] = -8 pi T_ij + 4 (P_T - 1) tau_ij = 4 d_i d_j sigma - 24 pi p delta_ij ,
Lap sigma = 8 pi p ,     outside:  sigma = -2P/r ,     4 d_i d_j sigma = -8P d_i d_j (1/r) = -(8/3)|Omega| d_i d_j (1/r).
```

The virial theorem (`3P = |Omega|`) makes the exterior amplitude proportional to the binding energy: with
this deck the other sheet would see the internal structure of the star from outside. For a single spherical
star this is an avoidable artefact of the gauge-fixed choice (the deck `R` of the main note, 4.6, has a vacuum
exterior). Section 2 shows what is not avoidable.

NG-115, BJ-C334 and NG-113 are unaffected: they only use pairings and the algebraic hook relation.

---

## 2. Stress-flux no-go and the uniqueness of the reciprocity sign

### 2.1 Setting

Static sources, second order. First order: `psi_1` with `Lap psi_1 = 4 pi rho`. Stresses are second order
(they balance gravity): `d^j T_ij = -rho d_i psi_1`. Second order: `Ghat1_ij[hhat] = 2 tau_ij[psi_1] + 8 pi T_ij`.

A static readout to second order has the form

```text
psi_- = -psi + O(2) ,        hhat_- = c hhat + Y(psi_1, psi_1)      (up to gauge),
```

with `Y` a bilinear functional of the first-order field, local or not. `c = -1` is the linear Janus sign on
the whole physical perturbation (architecture A); `c = +1` is the Buchdahl reciprocity (option B).

### 2.2 Statement

**BJ-C342 - Status: PROVED_HERE (second order).** Checks `S1`, `S2`; Lean `stress_flux_balance`,
`vacuum_exterior_forces_reciprocity_sign`, `antipode_leaves_twice_the_force`.

The effective spatial stress seen by the other sheet is

```text
8 pi T^eff_ij := Ghat1_ij[hhat_-] - 2 tau_ij[psi_-] = 8 pi c T_ij + W_c ,
W_c := Ghat1[Y(psi_1, psi_1)] + 2 (c - 1) tau[psi_1] ,
d^j W_c,ij = 8 pi (c - 1) rho d_i psi_1 ,        flux of W_c around a body = -8 pi (c - 1) F .
```

`W_c` depends on `psi_1` only, that is on the masses and their positions, not on what holds them.

**NG-116 - Status: PROVED_HERE (second order).** If `c != 1`, there are static equilibrium configurations for
which the other sheet is not vacuum outside matter, whatever `Y` is. In particular this holds for the linear
antipode `c = -1` and for every hook choice. Conversely `c = 1`, `Y` pure gauge outside matter (the
reciprocity `P`) gives vacuum mirrored exteriors for all supports.

Proof. Take two bodies and two ways of holding them with the same `psi_1` and stress carriers that are
disjoint away from the bodies (a strut between them; two strings to infinity; or a light rod against a light
outer frame - the carriers' own mass is second order). If the other sheet were vacuum outside matter in both
configurations, `W_c` would vanish off the bodies and off both carriers, hence off the bodies. A sphere around
one body that misses the other would carry zero flux of `W_c`, against `-8 pi (c - 1) F != 0`. QED.

The conservation used is the linearised Bianchi identity of `Ghat1` (check `S2`), so the argument does not
depend on a Green function or a gauge.

### 2.3 Explicit illustration (Weyl class)

Two Curzon bodies, `U = -m1/r1 - m2/r2`, with the Weyl quadrature `k_rho = rho (U_rho^2 - U_z^2)`,
`k_z = 2 rho U_rho U_z` (check `S1`, residual below `1e-28` for both mass signs). `k` is even in `U`; on the
axis between the bodies `k = -4 m1 m2 / d^2`, outside `k = 0`. The strut is fixed by the product `m1 m2`:

- reciprocity `(U, k) -> (-U, k)`: exact vacuum solution, same strut;
- antipode on the spatial metric `(U, k) -> (-U, -k)`: violates the quadrature by `-2 k_rho`, i.e. the other
  sheet sees `W = -4 tau` everywhere outside.

One-line reading: the force between the bodies is proportional to `m1 m2`, which does not change sign when
both masses do. The supports must therefore be seen with the same sign. A rule that flips everything flips
the supports too, and the difference, twice the force, has to be carried by the gravitational field itself.

### 2.4 Covariant form and consequences

Convention of the main note (`E[g_+] = -T`, `h_- = -h + J_2(h,h)`): `E_-^(2) = T_2 + W`,
`W := 2 V(h_1,h_1) + K J_2(h_1,h_1)`, `d.W = -2 d.T_2` (Lean `other_sheet_second_order_source`). The flux
argument is the same.

- **Architecture A.** The field-stress cross source of BJ-C337 is necessary, not an artefact: no element of
  the hook class gives vacuum mirrored exteriors beyond special sectors. OQ-A is closed negatively. Its size
  is second order, `W ~ (grad psi)^2`, relative to the mirrored monopole `~ GM/(r c^2)` (about `1e-8` at 1 AU
  from the Sun). It acts on the minus-sheet metric only.
- **Published pressure flip.** `T^eff_ij = +T_ij` (eq. 125 of arXiv:2412.04644 as read; main note, BJ-C326)
  is the only sign compatible with vacuum mirrored exteriors. The pressure flip is forced by force balance;
  what the exact closure adds is the `6p` in the energy entry and the factor `e^{-4 psi}`.
- **Tension, now sharp.** "Vacuum mirrored exteriors for all static equilibria" forces the tangent
  `(-1 on psi, +1 on hhat)`, which is not the restriction of a Poincare-covariant readout (NG-114) and admits
  no covariant algebraic cross source (NG-112). A Janus completion has to give up one of the two.
- First-order witness (elementary). A static straight string has `rho + sigma = 0`, so `psi = 0`: under `P`
  the other sheet sees the same conical deficit; under the linear antipode it sees a conical excess.

---

## 3. Rotation

**BJ-C341 - Status: PROVED_HERE (reduction, Kerr); KNOWN_THEOREM background (Ernst, Ehlers).**
Checks `R1`, `R2`, `R4`, `R5`; Lean `kerr_ernst_modulus`, `kerr_pair_denominator`, `kerr_pair_numerator`.

Stationary metrics `g = -f (dt + omega)^2 + f^{-1} ghat`, `F = d omega`:

```text
R = f Rhat + Lap f - (3/2) |grad f|^2 / f + (1/4) f^3 |F|^2 ,
vacuum:  div(f^2 F) = 0 ,     d chi = f^2 * F     (twist potential).
```

For Kerr, `f + i chi = 1 - 2M/(r - i a cos theta)`. The pair `(M, a; r) -> (-M, a; r - 2M)` satisfies

```text
f' = f / (f^2 + chi^2) ,   chi' = -chi / (f^2 + chi^2) ,   ghat' = ghat ,   omega'_phi = -(1 - 2M/r) omega_phi ,
```

exactly in `a`. This is the Ernst inversion: `(M, J) -> (-M, -J)`. With conjugation (time reversal) it is
the `(M, J) -> (-M, +J)` benchmark of BJ-C031 / BJ-C104, and `omega'` changes sign. Note `f f' != 1` when
`a != 0`: the static reciprocity is deformed by the twist.

**NG-117 - Status: PROVED_HERE.** Checks `R3`, `R5`; Lean `time_shift_covariance_forces_identity`,
`antipode_not_time_shift_covariant`. The exact local closure is strictly static:

1. *Ultralocal maps.* Under `t -> t + lambda(x)` both shift potentials move by `-d lambda`. An ultralocal map
   covariant under this (same action on both sheets) has `omega_- = omega`. It cannot reverse frame dragging.
2. *Field-strength maps.* `F_- = beta F` is closed for all `F` only if `beta` is constant. With `beta = -1`
   and `f_- = 1/f` the slow-Kerr exterior is not sent to a vacuum solution:
   `D_-[-omega] = -16 M^2 a r sin(theta) / (r - 2M)^5`, while the Ernst partner `-f omega` gives 0.
3. *Algebraic cross current.* If `omega_- = mu omega` and the minus equation is to read
   `D_-[omega_-] = kappa D[omega]` (a cross current algebraic in the matter current), then `kappa = mu f^{-4}`
   and the remainder is `d_j[f^{-2}(mu_j omega_i - mu_i omega_j)] + (f^{-2} mu_j - 4 mu f^{-3} f_j) F_ji`,
   which vanishes for all `omega` only if `grad mu = 0` and `grad f = 0`.

So a rotating source cannot be treated by an exact local closure of the static type. The vacuum partner
exists (Ernst inversion) but uses the twist potential, which is a non-local functional of the metric and does
not exist where `div(f^2 F) != 0`, i.e. inside rotating matter. Maps with derivatives of `F`
(`omega_- = -omega + alpha(f) * F`, ...) are not classified here.

---

## 4. Radiation: the canonical jet is the cross-Moller deck at second order

**BJ-C343 - Status: PROVED_HERE (formal, second order).** Check `M1`; Lean `cross_moller_second_order`,
`cross_moller_involution`.

Vacuum, free field `f`, `h = f - G_R V(f,f)` (in-field `f`). The radiation weight `-2` of BJ-C334 with a Green
function `G` gives `J(h) = -h - 2 G V(f,f)`:

| `G` | `J(h)` | meaning |
|---|---|---|
| `G_R` | `-f - G_R V` | in-field `f` -> in-field `-f` : `W_in R_0 W_in^{-1}` |
| `G_A` | `-f - 2 G_A V + G_R V` | out-field -> minus out-field : `W_out R_0 W_out^{-1}` |
| `G_S = (G_R + G_A)/2` | `-f - G_A V` | in-field `f` -> out-field `-f` : `W_out R_0 W_in^{-1}` |

The self-adjoint choice `G_S`, the one for which SGR is an invariance of the action, is the plus-to-minus
arrow `J_{+-}` of `2026-08-31_moller_scattering_janus_deck.md`. At this order the inverse arrow
`W_in R_0 W_out^{-1}` is given by the same formula and the deck is an involution. So the weights
`(-2/3, -2, -2)` are the off-shell second jet of the cross-Moller deck (former BJ-C319, OQ-B).

**BJ-C344 - Status: OPEN.** Transposition exchanges `G_R` and `G_A`. If the readout `g_-[g_+]` is retarded,
the cross term `DJ^dagger T_-` in the parent equation is advanced, and conversely; `G_S` is symmetric but
uses both light cones. The three choices agree on non-radiating sources (`G_R T = G_A T`), so the question
only concerns second-order effects of radiating minus matter. It should be settled before any dynamical use
of architecture A.

---

## 5. Weights of a cubic vertex, and exact reflections

**BJ-C345 - Status: PROVED_HERE + NUMERICAL_EVIDENCE** (check `W1`; Lean `vertex_weight_sum_rule`,
`vertex_weight_sum_rule_converse`, `quadratic_leg_reflection_exact`).

Toy with two fields, `S = a K_a a / 2 + b K_b b / 2 + g b a^2`, and
`J = (-a - 2 l_a g G_a(ab), -b - l_b g G_b(a^2))`. The cubic variation is `(2 l_a + l_b - 2) g b a^2`:
the vertex carries total weight 2. Measured orders of `Delta S`: 4.01 for `(2/3, 2/3)` and `(1, 0)`, 2.96 and
3.00 when the rule is violated. For `(0, 2)` the invariance is **exact** (`1.7e-18`): `S` is quadratic in `b`
and `b -> -b - 2 g G_b a^2` is the reflection about its saddle point.

In static GR the reduced action is even in `psi` at fixed `ghat`, so `P` (`psi -> -psi`, `ghat` fixed;
tangent `(-1, +1)`) is exact. The antipodal tangent `(-1, -1)` is reached, to this order, by composing with
the reflection of `hhat` about its dust saddle, `hhat -> -hhat + 4 G tau`. That reflection is exact in the
toy (quadratic in `b`) and in the spherical isotropic chart (deck `R`, where the action is exactly bilinear),
but in general it is only an order-by-order statement, because `Rhat[ghat]` is not quadratic in `hhat`. It
needs `G tau` with a non-conserved `tau`, hence the projector of section 1, and by section 2 it cannot have
vacuum exteriors in general.

---

## 6. Source check

**BJ-C346 - Status: SOURCE_JANUS + PROVED_HERE (numbers).** Check `N1`.

Second targeted read of arXiv:2412.04644 (stored copy retrieved 2026-09-30, automatic extraction):

- eq. (117): spatial entries `-epsilon p`; eq. (125): spatial entries `+epsilon p`; eq. (126): the
  determinant ratio is set approximately to 1 (radical and overbars lost in the extraction);
- eq. (120): `(1/c^2) dp/dr = -[m + 4 pi epsilon G p r^3/c^4] / [r (r - 2 m epsilon)] (rho + epsilon p/c^2)`;
  eq. (127): same with the three signs reversed (`-`, `+`, `-`);
- after (127) the paper states that the two equations approach the Euler equation in the Newtonian
  approximation; section 14 states that the paper is under no obligation to give the source tensor of the
  other sector and that its form would be imposed by the Bianchi identities;
- (112a) and (112b) appear with the same symbol `r`; the extraction cannot tell whether one was barred.

Ratio of the right-hand sides (127)/(120) for the same star, constant density:

| object | `C = 2GM/Rc^2` | surface `(1 - C)/(1 + C)` | centre |
|---|---|---|---|
| Sun | `4.2e-6` | 0.999992 | 0.999992 |
| white dwarf | `4e-4` | 0.99920 | 0.99920 |
| neutron star | `0.4` | 0.43 | 0.23 |

The paper's own statement (agreement in the Newtonian approximation) is accurate. With the exact static
interaction tensor of the main note the two equations coincide identically.

---

## 7. Updated synthesis

| | Option A (covariant, one graviton, SGR) | Option B (static reciprocity `P`) |
|---|---|---|
| linear action on `(psi, hhat)` | `(-1, -1)` | `(-1, +1)` |
| other sheet outside static matter | field-stress halo, unavoidable (NG-116) | vacuum, for all supports (BJ-C342) |
| matter stresses seen by the other sheet | `-T_ij` plus field stress | `+T_ij` (published sign) |
| static interiors | not of the published type beyond Newtonian order | exact (BJ-C326) |
| rotation | needs the non-local readout | impossible (NG-117); vacuum: Ernst inversion |
| radiation | cross-Moller deck at second order (BJ-C343) | none |
| Poincare covariance | yes | no (NG-112, NG-114) |
| open | causality of the second-order readout (BJ-C344) | no dynamics beyond statics |

**BJ-C347 - Status: CONJECTURE (programme reading).** The Janus model as published is closest to option B
on its static sector. A covariant completion keeps the mirrored monopoles but not the clean vacuum on the
other side; the first place where the two readings differ observably, in principle, is the second-order
field of two bodies as seen by minus matter.

## 8. Verification record

```text
R1 stationary reduction, coefficient of f^3 |F|^2 equals 1/4 : True
R2 Kerr pair: w_phi(-M; r-2M) + (1 - 2M/r) w_phi(M; r) == 0 : True
R3 principal symbol -> kappa = mu f^-4 ; closed form of the residual : True ; grad mu = 0, then grad f = 0
R4 Ernst inversion: f' = f/(f^2+chi^2) True ; chi' = -chi/(f^2+chi^2) True ; common 3-metric True ; twist True
R5 slow Kerr exterior: D[w] = 0 ; D_-[-f w] = 0 ; D_-[-w] = -16 M^2 a r sin(theta)/(r - 2M)^5
M1 cross-Moller: J(f - G_R V) = -f - G_A ; involution True
W1 Delta S ~ eps^4.01 (2/3,2/3), exact (0,2), eps^4.01 (1,0), eps^2.96 (2/3,1), eps^3.00 (0,0)
G1 flat divergence of G2_ij = k Lap(U) d_i U with k = -2
S1 Curzon pair: quadrature residual < 1e-28 ; k inner axis = -4 m1 m2/d^2 ; outer 0 ; even in (m1, m2)
S2 div(2 tau) = 2 Lap(psi) grad(psi) True ; Ghat1 conserved True ; flux_z/(-8 pi F_1) = 1.0
D2 constant-density ball: hydrostatic, virial 3P = |Omega|, Lap(sigma) = 8 pi p, C^1 match, 8P = (8/3)|Omega| : True
N1 (127)/(120): Sun 0.999992 ; white dwarf 0.999200 ; neutron star 0.428571 (surface), 0.229569 (centre)
```

Lean: 17 theorems in `BornJanus/StressFluxFollowUp.lean` (algebraic kernels only).

## 9. Limits

- Sections 2, 4 and 5 are second-order statements. NG-116 assumes a readout that is a functional of the
  metric alone with a definite linear action `c` on `hhat`; mixed linear actions (`psi` feeding `hhat` at first
  order) are not classified.
- NG-116 needs two admissible supports with disjoint carriers. For a single connected body the stress may be
  localised inside matter (it is for the spherical deck `R`).
- NG-117 covers ultralocal maps, constant multiples of the field strength, and algebraic cross currents.
  First-derivative maps of the shift potential are not excluded.
- BJ-C343 is formal: no control of infrared tails, memory or soft data (the 2026-08-31 notes carry the same
  restriction to the hard sector).
- Nothing here concerns cosmology or the quantum theory.

## 10. Next

1. Decide A or B in `docs/architecture.md` (still the maintainer's call). The dichotomy is now a theorem at
   second order; the choice is between covariance and clean exteriors.
2. BJ-C344: retarded or symmetric readout with radiating minus matter; look for an observable that separates
   `G_R`, `G_A`, `G_S` at second order.
3. In option A, compute `W` explicitly for two bodies (the canonical weights fix it up to hook terms) and
   its effect on a minus test particle; this is the first cross-sheet observable that distinguishes A from B.
4. Stationary sector of option A: decide whether some hook choice reproduces the Ernst inversion on the
   slow-Kerr exterior at order `M J`. The canonical weights do not: a vacuum-preserving antipodal map needs
   the full weight 2 on the exterior fields (`Z_omega = 2 omega_2`, `Z_psi = 2 psi_2` up to homogeneous
   solutions), whereas sourced fields carry the canonical weight 2/3. Unlike section 2 there is no flux
   obstruction here, because the shift equation is identically conserved.
