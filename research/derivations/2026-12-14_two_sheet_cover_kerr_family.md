# The two-sheet cover in the Kerr family

Date: 2026-12-14 (external). Branch: `research/static-reciprocity`.
Purpose: follow the "two-fold cover" intuition of the Janus programme and test it against the exact decks
of the notes of 2026-12-09 (reciprocity BJ-C323, Kerr pair BJ-C341).
Checks: `research/scripts/kerr_two_sheet_cover.py` (2 s). Lean: sixth part of
`BornJanus/StressFluxFollowUp.lean`.

## 0. Executive result

For Schwarzschild and Kerr the second sheet of the Janus pair is **not a new metric**. It is the same
analytically extended solution, read at a mirror point:

```text
g_-(t, r, theta, phi) = g_Kerr(M, a)(t, 2M - r, pi - theta, phi) .
```

The mirror map is the point reflection `(r - M, cos theta) -> -(r - M, cos theta)`, i.e. `xi -> -xi` for the
Ernst potential. It leaves the Weyl coordinates unchanged: the extended manifold covers the Weyl half-plane
twice, and the two pre-images of a Weyl point are Janus partners. The mirror of our exterior `r > 2M` is the
sheet `r < 0`, the region beyond the Kerr ring where the mass appears negative.

So "one metric, two readouts" is realised here as "one analytic manifold, two regions", and the two-fold
cover of the Janus programme is, in this family, the covering of Weyl coordinates.

## 1. Kerr

**BJ-C361 - Status: PROVED_HERE; KNOWN_THEOREM background (Ernst potential of Kerr; quoted from memory, to be
checked against the original papers).** Checks `K1`, `K2`, `K3`; Lean `kerr_reflection_delta`,
`kerr_reflection_weyl_z`, `kerr_reflection_xi`.

- `E = (xi - 1)/(xi + 1)` with `xi = (r - M - i a cos theta)/M`.
- The Janus deck of BJ-C341 is the Ernst inversion `E -> 1/E`. It is `xi -> -xi`, hence
  `r -> 2M - r`, `theta -> pi - theta`.
- `rho_W = sqrt(Delta) sin theta` and `z = (r - M) cos theta` are unchanged, because `Delta` is.
- The reflection fixes `r = M` and exchanges the two horizons (`r_+ + r_- = 2M`).

**BJ-C362 - Status: PROVED_HERE.** Check `K4`; Lean `kerr_sigma_partner`.
Component by component, `Kerr(-M, a)(r - 2M, theta) = Kerr(M, a)(2M - r, pi - theta)`. The left side is the
Janus partner of BJ-C341; the right side is the original solution at the mirror point. For `r > 2M` the
mirror point has `r < 0`, where `g_tt = -(1 + 2M/|r|) + ...`: an asymptotically flat region of mass `-M`.
That region is part of the standard maximal extension of Kerr, reached through the disk spanned by the ring.

## 2. Schwarzschild: two commuting involutions

**BJ-C363 - Status: PROVED_HERE.** Check `K5`; Lean `isotropic_reflection_swaps`.

In isotropic radius, `psi = 1 + M/(2 rho)`, `chi = 1 - M/(2 rho)`, lapse `chi/psi`:

- `R: rho -> -rho` swaps `psi` and `chi`. It is the reciprocity, `M -> -M`.
- `I: rho -> M^2/(4 rho)` is an isometry of space and flips the sign of the lapse. It is the reflection of
  the Einstein-Rosen bridge.
- `R` and `I` commute. The isotropic line has four regions:

| region | mass | lapse |
|---|---|---|
| `rho > M/2` | `+M` | positive |
| `0 < rho < M/2` | `+M` | negative |
| `-M/2 < rho < 0` | `-M` | negative |
| `rho < -M/2` | `-M` | positive |

Consequences for the reading of the model:

- Reversing the lapse (crossing the bridge) does **not** change the gravitational mass: the mirror region is
  again a positive-mass exterior. What changes there is the sign of the energy measured with respect to the
  continued time coordinate.
- Changing the mass is the other involution, `R`. In Schwarzschild it passes through `rho = 0` or through
  infinity and is singular; in Kerr the corresponding passage (through the disk) is regular.
- The pairing "opposite mass and opposite time arrow" is the product `I R`. The metric alone does not
  distinguish `R` from `I R`, so the reciprocity is compatible with that pairing.

## 3. What this supports, and what it does not

Supported:

- A two-sheet structure with opposite masses exists inside exact general relativity for the Kerr family, and
  it coincides with the exact Janus deck found independently (Ernst inversion).
- The sheets are related by a point reflection, a parity-type map, together with an optional time reversal.

Not supported, or not addressed:

- For a non-rotating body there is no regular passage between the sheets.
- The interior of Kerr used here is the idealised eternal solution. The inner horizon is unstable under
  perturbations and the region `r < 0` contains closed timelike curves near the ring. Nothing here says that
  a real collapse produces such a passage.
- Vacuum only. With matter the reciprocity is defined (BJ-C323) but its description as "the other region of
  one manifold" is not established.

## 4. Conjecture

**BJ-C364 - Status: CONJECTURE.** For analytic static or stationary vacuum exteriors, the Janus partner is
the other branch of the analytic continuation of the same solution: the branch obtained by changing the sign
of the distance functions in the potentials (`1/r_i -> -1/r_i` for point sources, `xi -> -xi` for Kerr).
Evidence: Schwarzschild, Kerr, and the Curzon family of BJ-C354, where each body carries its own sign.

## 5. Verification record

```text
K1 Ernst potential of Kerr = (xi - 1)/(xi + 1), xi = (r - M - i a cos)/M : True
K2 E at the mirror point (2M - r, pi - theta) = 1/E : True ; xi -> -xi : True
K3 Weyl coordinates unchanged at the mirror point : True
K4 Kerr(-M,a)(r - 2M, theta) = Kerr(M,a)(2M - r, pi - theta) : tt, tphi, rr, thth, phiphi all True ; far region r < 0: mass -M
K5 R swaps (psi, chi) : True ; I isometry of space : True, flips the lapse : True ; R and I commute : True
```

## 6. Next

1. Test particles through the Kerr disk: a particle that crosses is repelled by the source on the other
   side. Compare its motion with the Janus force law for a body of the other sheet.
2. Read the papers on PT-symmetric wormholes by the collaborators of the programme (not read here) and place
   them with respect to section 2.
3. Decide whether BJ-C364 survives for two Kerr-type bodies (double-Kerr solutions).
