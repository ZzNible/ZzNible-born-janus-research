# Exact static solutions with both kinds of mass, and an unsupported equilibrium

Date: 2026-12-09 (fourth part, external). Branch: `research/static-reciprocity`.
Uses the exact static two-sheet system of the main note (BJ-C326).
Checks: `research/scripts/exact_static_janus_solutions.py` (3 s). Lean: fourth part of
`BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

1. The exact static two-sheet system has the whole Weyl class as axisymmetric vacuum solutions, with
   **signed** sources: a body of own mass `m` enters the common potential as `-m/r` if it lives on the plus
   sheet and `+m/r` if it lives on the minus sheet. Both sheets are exact vacuum metrics, each seeing its own
   bodies as positive masses and the others as negative masses (BJ-C354).
2. For point bodies on an axis the conical defect on each segment is `-4` times the sum of `q_i q_j / d_ij^2`
   over the pairs it separates. Like masses need a strut between them, unlike masses a string: the Janus
   force law holds exactly in this class, with the Newtonian balance conditions exact (BJ-C355).
3. **Unsupported equilibrium (BJ-C356).** Two bodies can never be in equilibrium. Three collinear bodies can,
   if and only if the signs alternate. Symmetric case: two plus masses `m` at distance `L` and one minus mass
   `m/4` half-way. The axis is regular everywhere: no strut, no string, asymptotically flat. Seen from far
   away the system has mass `7m/4` on the plus sheet and `-7m/4` on the minus sheet.
4. For such unsupported equilibria the stress-flux obstruction NG-116 is empty: at second order the minimal
   antipodal readout of architecture A gives the same image as the reciprocity. The solution is a benchmark
   that does not depend on the choice between A and B (BJ-C357).

## 1. Signed Weyl solutions

**BJ-C354 - Status: PROVED_HERE** (check `E1`, `E2`).

Outside sources the system `Lap psi = 0`, `Ghat_ij = 2 tau_ij` is the static vacuum system. In Weyl form,

```text
psi = U(rho, z) ,  Lap_flat U = 0 ,  ghat = e^{2k}(d rho^2 + dz^2) + rho^2 d phi^2 ,
k_rho = rho (U_rho^2 - U_z^2) ,  k_z = 2 rho U_rho U_z ,
g_+ = -e^{2U} dt^2 + e^{-2U} ghat ,     g_- = -e^{-2U} dt^2 + e^{2U} ghat .
```

`k` is quadratic in `U`, so `(U, k)` and `(-U, k)` are both solutions: Ricci vanishes for `g_+` and for `g_-`
(symbolic check on generic `U`, `k`). The sign of a source in `U` is fixed by the source term of the
potential equation, `e^{-2 psi}(rho_+ + sigma_+) - e^{2 psi}(rho_- + sigma_-)`. For point bodies with
charges `q_i = +m_i` (plus sheet) or `-m_i` (minus sheet) at `z_i`:

```text
U = - sum_i q_i / r_i ,
k = - sum_i q_i^2 rho^2 / (2 r_i^4) + sum_{i<j} (2 q_i q_j / d_ij^2) [ (rho^2 + (z - z_i)(z - z_j)) / (r_i r_j) - 1 ] .
```

## 2. Exact force law on the axis

**BJ-C355 - Status: PROVED_HERE** (check `E3`; Lean `two_body_axis_never_regular`).

On the axis, on a segment `S` between consecutive bodies,

```text
k|_S = -4 sum_{i left of S, j right of S} q_i q_j / d_ij^2 ,        k = 0 outside all bodies.
```

The sum is the signed Newtonian force between the bodies on the left and those on the right. So the axis is
regular on `S` exactly when that force vanishes, and the sign of the defect says which support is needed:

- two bodies: `k = -4 q_1 q_2 / d^2`, never zero. Same sheet: `k < 0`, conical excess, a strut holds them
  apart (they attract). Different sheets: `k > 0`, conical deficit, a string holds them together (they
  repel).
- The defect is the same on both sheets (shared `ghat`): the support is seen with the same sign by both,
  as BJ-C342 requires.

Within this class "like attract, unlike repel, with equal strength" is therefore exact, not a Newtonian
approximation. This is the non-linear realisation, in statics, of the singular mixing matrix that the
Hohmann-Wohlfarth theorem excludes for two independent local metrics (BJ-C352).

## 3. An equilibrium without supports

**BJ-C356 - Status: PROVED_HERE** (check `E4`, `E5`; Lean `three_body_axis_regular`,
`three_body_symmetric_regular`, `three_body_far_mass`).

For three bodies at `z_1 < z_2 < z_3` the axis is regular on both inner segments iff

```text
q_2 = - q_3 d_12^2 / d_13^2 ,      q_1 = q_3 d_12^2 / d_23^2 ,
```

so the middle body lives on the other sheet than the outer two. Symmetric case, `d_12 = d_23 = L/2`:

```text
plus sheet:  mass m at z = -L/2 and at z = +L/2 ;      minus sheet:  mass m/4 at z = 0 .
```

Each outer body is attracted by the other (`m^2/L^2`) and repelled by the middle one
(`m (m/4)/(L/2)^2 = m^2/L^2`); the middle body is repelled equally from both sides. `k` vanishes on all four
pieces of the axis, the quadrature holds to `1e-28`, and the far field is `U = -(7m/4)/r`.

In general relativity the same formulas describe "two positive and one negative Curzon mass", with no
physical reading. Here all three bodies have positive mass on their own sheet.

## 4. Independence of the architecture

**BJ-C357 - Status: PROVED_HERE (second order), given BJ-C342.**
For an unsupported equilibrium the net force on each body vanishes and there is no support stress. The flux
that the field stress `W_c` must carry around each body, `(c - 1) F`, is zero for every `c`. With `T_ij = 0`
the second-order spatial metric is `hhat = G[2 tau]`, and the minimal antipodal readout gives
`hhat_- = -hhat + 4 G tau = hhat`, which is the reciprocal image. So A and B agree on these configurations at
second order (hook terms apart), and the three-body solution can serve as a test case for any completion.

## 5. Verification record

```text
E1 Weyl equations => Ricci = 0 for g_+ : True ; for g_- (U -> -U, same k) : True
E2 three Curzon bodies, mixed signs: Weyl quadrature residual < 1e-28
E3 k(segment 1-2) + 4[q1 q2/d12^2 + q1 q3/d13^2] = 0 ; k(segment 2-3) + 4[q2 q3/d23^2 + q1 q3/d13^2] = 0 ; outer axis 0
E4 regular axis (positions -1, 0, 2): q1 = q3/4, q2 = -q3/9 ; symmetric case: k = 0 on the four axis pieces ; residual < 1e-28
E5 far field of U: -(7m/4)/r
```

## 6. Limits

- Point bodies of the Curzon type are singular idealisations; the statements are about the fields outside
  them. Extended weak-field bodies give the same results to the order where their structure matters.
- "Exact Newtonian balance" is a property of this class in Weyl coordinates, not a general theorem.
- Equilibrium is not stability. The middle body is confined along the axis but repelled sideways. At
  Newtonian order the interaction energy is harmonic in the position of each body, so by Earnshaw's argument
  the configuration cannot be stable: it is an equilibrium of the "pencil on its tip" kind.
- Static only. Nothing is said about how such a configuration would form or evolve.

## 7. Next

1. Extended bodies: replace the three points by small fluid spheres and check the equilibrium at second
   order in both architectures (uses BJ-C357).
2. Non-collinear unsupported equilibria (polygons with a central body of the other sheet).
3. Small oscillations around the equilibrium need the dynamical theory: first quantitative target for
   architecture A beyond statics.

---

## 8. Addendum (2026-12-14): spherical bodies, small oscillations, polygons

Checks: `research/scripts/equilibrium_extensions.py` (9 s). Lean: fifth part of
`BornJanus/StressFluxFollowUp.lean`.

### 8.1 Spherical bodies: first correction to the balance

**BJ-C358 - Status: PROVED_HERE** (checks `X1`, `X2`; Lean `rod_balance_closed_form`).

A body whose exterior is Schwarzschild is, in Weyl coordinates, a rod of half-length `m` and density `+1/2`.
Seen from the other sheet the same rod has density `-1/2` (reciprocity keeps the Weyl coordinates). For rods
`[a_i, b_i]` with densities `s_i`, on the axis between rods,

```text
k = sum over separated pairs (i left, j right) of  4 s_i s_j ln[ (a_j - b_i)(b_j - a_i) / ((a_j - a_i)(b_j - b_i)) ] ,
```

checked against a numerical integration of the quadrature for three rods with signs `(+,-,+)`, `(+,+,-)`,
`(+,+,+)` (difference `3e-18`). For the symmetric configuration `(m, mu, m)` with centres at `-L/2, 0, L/2`
the axis is regular iff

```text
mu = [ 2 m^2 - L^2 + L sqrt(L^2 - 3 m^2) ] / (2m) = m/4 - (9/16) m^3/L^2 - (27/32) m^5/L^4 - ...
```

The Newtonian ratio `1/4` receives a relativistic correction of relative size `(9/4)(m/L)^2`: the middle body
must be slightly lighter. Example `m = 0.3`, `L = 2`: `mu = 0.07107` instead of `0.075`; with `mu = m/4` the
axis carries `k = 0.0053`. `L` is the Weyl coordinate distance; the coefficient `9/16` does not change under
redefinitions of `L` by multiples of `m`, because the Newtonian condition is scale-free.

Limit: the rods are horizons on their own sheet and singular lines on the other sheet (the reciprocity is
singular where `g_tt = 0`). For stars the formula holds outside the bodies up to tidal deformation.

### 8.2 Small oscillations (Newtonian order)

**BJ-C359 - Status: PROVED_HERE (Newtonian order).** Check `X3`; Lean `axial_mode_frequency`,
`bending_mode_growth`, `dilation_is_neutral`, `centre_of_mass_condition`.

Newtonian two-sheet dynamics (positive inertia for every body, like masses attract, unlike repel) around the
equilibrium `(m, m/4, m)`. In units `G m / L^3` the squared frequencies are

| mode | `omega^2` | multiplicity |
|---|---|---|
| translations, rotations, dilation | 0 | 6 |
| axial: middle body against the outer pair | +36 | 1 |
| bending: middle body leaves the axis | -18 | 2 |

The dilation is neutral because the balance does not depend on `L`. The axial mode is a stable oscillation;
the bending mode grows as `exp(t sqrt(18 G m / L^3))`. For one solar mass and `L` = 1 AU: axial period 60.9
days, e-folding time 13.7 days. This is the quantitative form of the Earnshaw remark of section 6.

### 8.3 Polygons (Newtonian order)

**BJ-C360 - Status: PROVED_HERE (Newtonian order).** Check `X4`.

`N` equal masses `m` on a regular `N`-gon with a body of the other sheet at the centre are in equilibrium iff

```text
mu / m = sum_{k=1}^{N-1} 1 / (4 sin(pi k / N)) :   1/4 (N = 2),  1/sqrt(3) (N = 3),  1/4 + 1/sqrt(2) (N = 4),  1.376 (N = 5),  1.827 (N = 6).
```

These are not axisymmetric and are not exact solutions of section 1; they are the Newtonian members of the
same family.

### 8.4 Next

1. Bending instability beyond Newtonian order: first place where the dynamical completion (architecture A,
   with its field stress) would give a number that statics cannot.
2. Exact axisymmetric analogue of 8.3: a ring of one sheet around a central body of the other.
