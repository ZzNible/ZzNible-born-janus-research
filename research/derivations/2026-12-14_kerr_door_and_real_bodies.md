# Does the passage through the Kerr disk survive for a real rotating body?

Date: 2026-12-14 (external, fourth part). Branch: `research/static-reciprocity`.
Follows `2026-12-14_particle_through_the_kerr_disk.md` (BJ-C365 to BJ-C368).
Checks: `research/scripts/kerr_door_and_real_bodies.py` (1 s). Lean: eighth part of
`BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

No, not for a body made of ordinary matter. Three facts lead to this.

1. The field of Kerr is the complex-shifted Newtonian potential: `g_tt = -(1 + 2 Re Phi_c)` exactly, with
   `Phi_c = -M / sqrt(w^2 + (z - i a)^2)`. The two sheets are the two branches of that square root
   (BJ-C369).
2. The same exterior has a one-sheet reading in which the two faces of the disk are identified. The disk is
   then a layer of **negative** surface density, `sigma = -M a / (2 pi (a^2 - w^2)^(3/2))`, with a positive
   ring at its edge (BJ-C370). So the passage is equivalent, seen from one side, to negative-mass matter.
3. The disk has radius `a = J/(M c)`. For a body that rotates slower than light, `a < R`: the disk always
   lies inside the matter, where the geometry is regular and single-sheeted (NG-119).

A positive-mass body rotating slower than light therefore has neither an open door nor the negative layer of
a closed one. The passage of the previous note belongs to the vacuum solution only.

## 1. Kerr as a shifted Newtonian potential

**BJ-C369 - Status: PROVED_HERE; KNOWN_THEOREM background (Appell potential, complex shift; quoted from
memory).** Checks `S1`, `S2`; Lean `appell_branch_identity`.

With `w = sqrt(r^2 + a^2) sin theta`, `z = r cos theta`: `w^2 + (z - i a)^2 = (r - i a cos theta)^2`. Hence

```text
E = 1 - 2M/(r - i a cos theta) = 1 + 2 Phi_c ,     Re Phi_c = -M r / (r^2 + a^2 cos^2 theta) ,     g_tt = -(1 + 2 Re Phi_c) .
```

`Phi_c` is harmonic in flat space away from the disk. It is double-valued: the other branch is `r -> -r`,
`Re Phi_c -> -Re Phi_c`. This is BJ-C364 in its simplest form: the sheet of opposite mass is the other
branch of the distance function.

## 2. The closed door is a layer of negative density

**BJ-C370 - Status: PROVED_HERE at the level of the potential `Re Phi_c`; the exact relativistic layer is
KNOWN_THEOREM background (Israel, source of the Kerr metric; quoted from memory, not re-read).** Check `S3`.

If the potential is made single-valued by taking it even in `z`, its normal derivative jumps across the
disk `w < a`:

```text
d Phi/dz |_(upper face) = -M / (a^2 cos^3 theta) ,     sigma = [d Phi/dz] / (4 pi) = -M a / (2 pi (a^2 - w^2)^(3/2)) .
```

On the axis the two readings differ after the disk: open door, `-M z/(z^2 + a^2)` (odd: repulsion on the
far side, sheet change); closed door, `-M |z|/(z^2 + a^2)` (even: attraction again, no sheet change). In the
closed reading the disk itself repels and the ring attracts.

## 3. For real bodies the disk is buried

**NG-119 - Status: PROVED_HERE (Newtonian kinematics); CONJECTURE in full general relativity.** Check `S4`;
Lean `ring_inside_body`.

`J = I omega`, so `a = J/(M c) = k (v_eq/c) R` with `k = I/(M R^2) <= 1` and `v_eq = omega R <= c`. Hence
`a <= R`.

| body | `a` | `R` | `a/R` | `a/M` |
|---|---|---|---|---|
| Earth | 3.3 m | 6371 km | `5e-7` | 736 |
| Sun | 320 m | 696 000 km | `5e-7` | 0.22 |
| millisecond pulsar | 0.7 km | 12 km | 0.06 | 0.34 |

(Orders of magnitude, from standard values of mass, radius, moment-of-inertia factor and spin.) Ordinary
bodies have `a` far larger than `M`, so no horizon, but their disk would sit metres to hundreds of metres
from the centre, deep inside the matter.

Consequences:

- The vacuum exterior of a real body stops at its surface. Inside, the metric is that of the matter, regular
  on ordinary space: there is one sheet, and the analytic continuation of the exterior through the body is a
  mathematical object only.
- In the two-metric description a particle of the plus sheet follows `g_+` everywhere. Nothing turns its
  worldline into a geodesic of `g_-`. Its sheet is conserved.
- An open door needs either a two-sheet topology given from the start, or a source that contains negative
  density (section 2). Neither is produced by positive-mass matter rotating slower than light.

## 4. Reading for the programme

**BJ-C371 - Status: CONJECTURE (reading).**

- The geometric intuition of two sheets joined at a disk is exact for the vacuum solution and equivalent to
  negative mass seen from one side. This supports the link between "second sheet" and "negative mass".
- The "plugstar" mechanism, in which ordinary matter crosses to the other sheet when an object becomes
  critical, has no support in the rotating case: the door is not created by ordinary matter. If sheets
  communicate, it has to be through a structure that exists independently of the bodies.
- For the non-rotating case the corresponding statement is BJ-C363 and BJ-C351: where the time factor of a
  critical star vanishes, the lapse changes sign but the gravitational mass does not, and the reciprocal
  description becomes singular there.

## 5. Verification record

```text
S1 w^2 + (z - i a)^2 = (r - i a cos)^2 : True ; Ernst = 1 + 2 Phi_c : True ; g_tt = -(1 + 2 Re Phi_c) : True
S2 flat Laplacian of Phi_c : 0 ; other branch r -> -r gives Re Phi -> -Re Phi : True
S3 d Phi/dz on the upper face = -M/(a^2 c^3) ; sigma = -M/(2 pi a^2 c^3) = -M a/(2 pi (a^2 - w^2)^(3/2)) : True
S4 Earth a = 3.26 m, a/R = 5.1e-7 ; Sun a = 324 m, a/R = 4.7e-7 ; pulsar a = 704 m, a/R = 0.059
```

## 6. Limits

- Section 2 is computed on the potential that gives `g_tt` exactly; the full relativistic surface layer was
  not recomputed.
- The bound of section 3 is Newtonian. A rigorous relativistic inequality between size and angular momentum
  was not derived or checked here.
- Exotic objects more compact than their own disk (`R < a`) are not excluded by this note; they are simply
  not made of matter rotating slower than light in the Newtonian sense.

## 7. Next

The rotating branch of the two-sheet idea is closed for ordinary bodies. The remaining ways of following the
programme's intuitions are:

1. Time reversal and negative energy (BJ-C363): place the published PT-symmetric wormhole papers of the
   programme with respect to it.
2. Negative masses in the large voids: needs N-body simulations with the two-sheet Newtonian law.
3. Consolidation of all results of this branch in one readable document.
