# A test particle through the Kerr disk, read with the Janus deck

Date: 2026-12-14 (external, third part). Branch: `research/static-reciprocity`.
Follows `2026-12-14_two_sheet_cover_kerr_family.md` (BJ-C361 to BJ-C364).
Checks: `research/scripts/kerr_disk_crossing.py` (1 s). Lean: seventh part of
`BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

On the rotation axis of Kerr the motion of a free particle is governed by an exact potential that is odd in
`r`: a well on our side, a hill of the same size on the other side of the disk. A particle that comes in fast
enough crosses the disk and leaves on the other side, pushed away by the source. In the Janus description of
BJ-C362 this continued worldline is, point for point, the worldline of a particle of the other sheet. Changing
sheet is ordinary free fall; nothing happens to the particle itself, and its energy stays positive.

## 1. Exact axial motion

**BJ-C365 - Status: PROVED_HERE** (check `D1`; Lean `axis_hill_height`).

```text
(dr/dtau)^2 = E^2 - Delta/Sigma = E^2 - 1 - 2 V(r) ,      V(r) = -M r / (r^2 + a^2) .
```

`V(-r) = -V(r)`. Extrema: `V = -M/(2a)` at `r = +a`, `V = +M/(2a)` at `r = -a`; `V(0) = 0` on the disk. Far
away `V -> -M/r` for `r > 0` and `+M/|r|` for `r < 0`: equal strength, opposite sign.

## 2. Crossing

**BJ-C366 - Status: PROVED_HERE** (check `D2`, `D5`; Lean `crossing_speed`).

- The particle reaches the far infinity iff `E^2 >= 1 + M/a`, i.e. iff its speed at infinity is at least
  `sqrt(M/(M + a))` in units of `c`: 0.82 for `a = M/2`, 0.71 for `a = M`, 0.58 for `a = 2M`, 0.30 for
  `a = 10M`.
- It arrives at the far infinity with the speed it had at the start, because the energy `E` is conserved and
  both regions are asymptotically flat.
- It crosses the disk with exactly that same speed (`V(0) = 0`).
- Dropped from rest (`E = 1`) it just reaches the disk and comes back. Below threshold it turns back at a
  point `r_t < 0`.
- Worked case `a = 2M`, `E = 1.3`: `dr/dtau` = 1.09 at the bottom of the well, 0.83 on the disk, 0.44 at the
  top of the hill; proper time from `r = +10M` to `r = -10M`: `27.2 M`.

Horizons: none on the way if `a > M` (the passage can be used in both directions); two if `a < M` (one-way,
and in the maximal extension a particle that turns back comes out in another copy of the exterior).

## 3. Janus reading

**BJ-C367 - Status: PROVED_HERE given BJ-C362** (check `D3`; Lean `mirror_reciprocity_static`).

With the deck `r -> 2M - r` the particle at `r~ < 0` is described on the other sheet at `r = 2M - r~`, where
it feels

```text
V_-(r) = M (r - 2M) / ((r - 2M)^2 + a^2) = M/r + 2 M^2/r^2 + (4 M^3 - M a^2)/r^3 + ... .
```

This is the repulsion of a body of the other sheet by the source, with the shift of the equal-isotropic-radius
identification (the `2 M^2/r^2` term). For `a = 0`, `(1 + 2 V_-)(1 - 2M/r) = 1`: the reciprocity
`g_tt -> 1/g_tt`. So in this family the two test-particle dynamics of the Janus pair are one geodesic flow on
one manifold. The energy with respect to the time coordinate of the far region is `+E`: the sheet changes,
the sign of the energy does not (consistent with BJ-C363).

## 4. Relation to the "plugstar" picture, and limits

**BJ-C368 - Status: CONJECTURE (reading).** The picture "matter passes to the other sheet and is expelled by
repulsion" has an exact counterpart here: fast matter falling along the axis of a rotating source crosses the
disk and is pushed out on the other side.

Limits:

- Identifying the region `r < 0` with the second sheet *of our own space* is the deck hypothesis of BJ-C362,
  not a consequence of general relativity, where it is a separate asymptotic region.
- Idealised eternal vacuum solution. For `a < M` the inner horizon is unstable; for `a > M` there is no
  horizon but the ring is a naked singularity. No statement is made about real collapsed objects.
- Axis only. Off the axis the motion needs Carter's constant, and near the ring on the far side there are
  closed timelike curves.
- The threshold is high: a body falling from rest never crosses.

## 5. Verification record

```text
D1 rdot^2 = E^2 - 1 - 2V, V = -M r/(r^2 + a^2) : True ; V odd : True ; extrema at -a, +a with V = M/(2a), -M/(2a) ; V(0) = 0
D2 threshold E^2 >= (M + a)/a ; v_min = sqrt(M/(M + a)) : True ; 0.8165, 0.7071, 0.5774, 0.3015 for a/M = 1/2, 1, 2, 10
D3 V at the mirror point = M(r - 2M)/((r - 2M)^2 + a^2) : True ; far field M/r + 2M^2/r^2 + (4M^3 - M a^2)/r^3 ; a = 0 reciprocity : True
D5 a = 2M, E = 1.3: 1.0909, 0.8307, 0.4359 ; proper time 27.181 M
```

## 6. Next

1. Off-axis crossings (Carter constant): which incoming directions cross, and where they come out.
2. A horizonless rotating *body* instead of the vacuum solution: is there an interior for which the passage
   survives? This is the real test of the plugstar idea.
3. Position the PT-symmetric wormhole papers of the programme with respect to BJ-C363 and this note.
