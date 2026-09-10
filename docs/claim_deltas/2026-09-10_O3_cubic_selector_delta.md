# Claim delta — `O_3` cubic selector and nonblind benchmark

**Date:** 2026-09-10

This delta records the two consecutive `O_3` passes:

- `research/derivations/2026-09-10_O3_parent_HDA_30_iteration_reduction_and_cubic_selector.md`
- `research/derivations/2026-09-10_O3_cubic_readout_commutator_24_iteration_correction.md`

It should be merged into the flat ledgers at the next compaction.

## Claims

| Proposed ID | Statut | Claim |
|---|---|---|
| BJ-C190 | PROVED_HERE | With the established deformation convention, the third parent-HDA equation is `delta_0 C_3=-[C_1,C_2]_def`; its source is `delta_0`-closed by Jacobi once `O_1,O_2` close. |
| BJ-C191 | PROVED_HERE | Unrestricted local Abelianized `O_3` closure is formally homotopy-solvable; only representability inside the geometric readout/descriptor class is discriminating. |
| BJ-C192 | PROVED_HERE | Exact own-sheet canonical KG HDA removes the intrinsic matter `O_3` block, and fixed-descriptor cross-sheet reduced brackets vanish to all Taylor orders for configuration-only physical readouts. |
| BJ-C193 | PROVED_HERE | For a deck-odd relative functional, nonzero third derivatives at the fixed point require eigenvalue product `-1`; in the straightened `(Q odd,P even)` chart the allowed types are `QQQ` and `QPP`, while `QQP,PPP` vanish. |
| BJ-C194 | PROVED_HERE | Configuration-only reduced spatial readouts kill every horizontal physical derivative containing a reduced `P` argument; FP/clock momentum dependence remains vertical under the exact reference-leaf construction. |
| BJ-C195 | PROVED_HERE | Inverse-soldering plus deck symmetry does not determine the symmetric cubic metric readout jet; in the symmetric midpoint case the cubic coefficient cancels from the `O(epsilon^3)` inverse-soldering equation. |
| BJ-C196 | PROVED_HERE | At a time-symmetric ADM reference point, the reference normal differential of a cubic configuration readout is `Q^2 P` at leading perturbative order. |
| BJ-C197 | REFUTED | A pure time-symmetric `(Q,Q,Q)` polarization is a decisive probe of the new cubic readout operator `A_3`; it is blind because the normal velocity of `q` is linear in momentum. |
| BJ-C198 | PROVED_HERE | The minimally nonblind cubic readout benchmark is `(Q,Q,P)` plus full tangent permutations and source-rich KG polarization. |
| BJ-C199 | PROVED_HERE | The source-visible cubic readout contribution has principal form `N L_{Q,Q}(M G P)-M L_{Q,Q}(N G P)`, equivalently a lapse-commutator form. |
| BJ-C200 | PROVED_HERE | The ultralocal/multiplication part of the cubic readout cancels under lapse antisymmetrization and belongs to the kernel of this normal-normal HDA selector. |
| BJ-C201 | PROVED_HERE | A repairable principal `Q^2P` residual must lie in the symmetric lapse-commutator image of an allowed spatial differential/pseudodifferential cubic readout operator, modulo the section witness and vertical constraints. |
| BJ-C202 | PROVED_HERE | Descriptor-blind KG polarization makes the source-visible cubic range condition tensor-valued: source contraction cannot hide a residual tensor component. |
| BJ-C203 | CONJECTURE | The actual `Q^2P` source `-[C_1,C_2]` lies in that symmetric commutator image on the regular nonzero-mode patch. |
| BJ-C204 | CONJECTURE | The source-foliated localizer remains a pure section choice at cubic order, so its horizontal witness `X_section^(3)` vanishes. |

## No-go additions

### NG-074 — Pure `QQQ` benchmark as cubic HDA selector
**Statut : REFUTED** — At a time-symmetric reference point, `delta_0` acting on a configuration-only cubic readout inserts one momentum through the ADM normal velocity. A pure `QQQ` polarization is therefore blind to `f_3`.

### NG-075 — Ultralocal cubic readout repairs source-visible normal-normal `O_3`
**Statut : REFUTED** — For an ultralocal `L`, `L(MV)=M L(V)`, so the antisymmetrized lapse contribution `N L(MV)-M L(NV)` vanishes identically.

### NG-076 — Inverse-soldering uniquely selects the cubic physical readout
**Statut : REFUTED** — In the symmetric midpoint class, the cubic coefficient cancels from the `O(epsilon^3)` inverse-soldering/deck identity; HDA or another physical condition must select it.

## Derivation-log additions

### D-088 — Third deformation equation

`delta_0 C_3=-[C_1,C_2]_def`, with `delta_0([C_1,C_2])=0` by Jacobi and lower-order closure.

### D-089 — Cubic inverse-soldering freedom

With `g_+=I+epsilon H+epsilon^2 B/2+epsilon^3 C/6+...` and even symmetric midpoint `s=I+epsilon^2 S/2+...`, the quadratic identity gives `B=H^2+S`, while the cubic `C` cancels. Thus `C` is not fixed kinematically.

### D-090 — Cubic normal differential

At flat time-symmetric ADM reference, `{q,C_0[N]}=2N G pi+...`; hence for `F_3=B_3(Q,Q,Q)/6`, `delta_0F_3 ~ B_3(Q,Q,N G P)` and is `Q^2P`.

### D-091 — Lapse-commutator selector

For `L_{Q,Q}(V)=B_3(Q,Q,V)`, the source-visible antisymmetrized scalar bracket contains

`N L_{Q,Q}(M G P)-M L_{Q,Q}(N G P)`

`=N[L_{Q,Q},M]G P-M[L_{Q,Q},N]G P`.

Ultralocal `L` is annihilated; only spatial derivative/pseudodifferential structure is selected.

### D-092 — Sharpened `O_3` falsifier

Use two nonparallel nonzero-mode configuration tangents, one independent physical momentum tangent, two lapses with nonzero `N dM-M dN`, and descriptor-blind KG source polarization. After subtracting exact intrinsic/vertical/compatibility/embedding pieces, test whether the residual lies in the symmetric lapse-commutator image plus the allowed section witness.
