# Static reciprocal deck: exact closure of the static Janus problem, and the covariant no-go

**Date:** 2026-12-09
**Pass:** external review (Claude), continuation of the 2026-12-08 SGR pass.
**Scripts:** `research/scripts/static_reciprocity_checks.py`, `research/scripts/covariant_no_go_checks.py`,
`research/scripts/sgr_toy_selector.py`. **Lean kernels:** `BornJanus/StaticReciprocity.lean` (CI green on this branch).

## 0. Executive result

1. **Exact static closure.** On static metrics `g = -e^{2psi} dt^2 + e^{-2psi} ghat`, the map
   `P : (psi, ghat) -> (-psi, ghat)`, i.e. `g_tt -> 1/g_tt`, `g_ij -> g_tt^2 g_ij` (Buchdahl reciprocity, 1954),
   is the **unique** ultralocal sheet map for which the Einstein tensor of the second metric is an ultralocal
   function of the Einstein tensor of the first. It gives an exact one-graviton static Janus system, with an
   exact interaction tensor, exact pure-sector GR on both sheets, and the Schwarzschild `+M / -M` pair.
2. **It does not lift.** `P` is not the restriction of any Diff-equivariant differentiable map near Minkowski,
   and no Poincare-covariant algebraic cross-source law exists at second order (static dust-ball witness).
3. **Covariant one-graviton class.** Exact GR in both pure sectors (SGR) is equivalent to a hidden symmetry
   `S_EH[J g] = S_EH[g]`. Its second jet is fixed only in its totally symmetric projection; the rest (the
   "hook class") is free and contains every compensated local shift. With radiation the canonical weights are
   `(-2/3, -2, -2)` on (sourced-sourced, sourced-free, free-free). SGR is incompatible with a finite-jet readout.
4. **Corrections to the 2026-12-08 note.** `BJ-C317` ("SGR selects `mu`") is too strong and `BJ-C320` (exterior
   "prediction") is not robust. Both are superseded here.

Net reading: the local two-equation structure of Janus is a property of the static sector. It is exactly
realized there by reciprocity, and it cannot be the static shadow of a covariant one-graviton theory beyond the
Newtonian order inside matter. A covariant one-graviton Janus must have non-local cross sources in which the
gravitational field stress appears.

## 1. Conventions

Signature `(-,+,+,+)`, `G = c = 1`. For matter static in the Killing frame: `T^t_t = -rho`, `T^i_j = sigma^i_j`,
`sigma := sigma^k_k` (`= 3p` for a perfect fluid). `Lap`, `|grad psi|^2`, `Rhat`, `Ghat` refer to `ghat`.
`E[g] := dS_EH/dg`. Both matter sectors have positive energy in their own metric.

---

## Part I - exact static closure

### 2.1 Static reduction

**BJ-C322 - Status: KNOWN_THEOREM** (static dimensional reduction; re-verified, script check `A1`).

```text
R_tt = e^{4psi} Lap psi,   R_ti = 0,   R_ij = Rhat_ij - 2 psi_i psi_j + ghat_ij Lap psi,
sqrt(-g) R = sqrt(ghat) ( Rhat - 2 |grad psi|^2 + 2 Lap psi ),
G^t_t = -e^{2psi} ( 2 Lap psi + Rhat/2 - |grad psi|^2 ),
G^i_j =  e^{2psi} ( Ghat^i_j - 2 ( psi^i psi_j - delta^i_j |grad psi|^2 / 2 ) ).
```

So `S_static = (1/16 pi) Int sqrt(ghat) (Rhat - 2 |grad psi|^2)` up to a boundary term: three-dimensional
gravity coupled to a scalar, **even in `psi`**. With static matter the field equations are

```text
Lap psi = 4 pi e^{-2psi} (rho + sigma),
Ghat_ij = 2 ( psi_i psi_j - ghat_ij |grad psi|^2 / 2 ) + 8 pi T_ij      (covariant spatial components).
```

### 2.2 Reciprocity and the sourced identity

**BJ-C323 - Status: KNOWN_THEOREM** (Buchdahl 1954, reciprocal static vacuum solutions).
`P : (psi, ghat) -> (-psi, ghat)` maps static vacuum solutions to static vacuum solutions.

**BJ-C324 - Status: PROVED_HERE** (elementary consequence of 2.1; exact jet test `A2` on fully general static
metrics with non-diagonal `ghat`; symbolic test `B1`; Lean `reciprocal_einstein_tt`, `reciprocal_einstein_spatial`).
For every static metric, sourced or not,

```text
G[Pg]^t_t = e^{-4psi} ( -G[g]^t_t + 2 G[g]^k_k ),      G[Pg]^i_j = e^{-4psi} G[g]^i_j,
```

equivalently `G[Pg]_ij = G[g]_ij` for the covariant spatial components, and `e^{-4psi} = sqrt(|g| / |Pg|)`.
In matter language, the reciprocal metric is an exact solution with the effective source

```text
rho_eff = - e^{-4psi} (rho + 2 sigma),      T^eff_ij = + T_ij   (so sigma_eff^i_j = e^{-4psi} sigma^i_j).
```

Energy density flips sign, stresses do not.

### 2.3 Uniqueness

**BJ-C325 - Status: PROVED_HERE** (analytic; witnesses `A3`).
The ultralocal `Diff(3)`-covariant maps of static data are `(psi, ghat) -> (F(psi), e^{2 s(psi)} ghat)`.
Require that `G[g']` be a pointwise function of `G[g]` and of the metric values.

- The conformal change contributes the trace-free Hessian `s'(psi) (D_i D_j psi)^TF`, which does not occur in
  `G[g]`. Hence `s' = 0`.
- Then `G'^i_j` contains `Ghat^TF - 2 F'^2 (psi psi)^TF` while `G^i_j` contains `Ghat^TF - 2 (psi psi)^TF`.
  Hence `F'^2 = 1`.

So `F = +-psi + const`, `s = const`; with asymptotic flatness the only non-trivial solution is `P`.
No pure-sector assumption on the second sheet is used: **locality of the cross source alone forces `P`**, and
exact GR for the second sheet alone then follows from the `psi`-parity of `S_static`.

### 2.4 The exact static Janus system

**BJ-C326 - Status: PROVED_HERE.**
Take the parent fields `(psi, ghat)`, `g_+ = g(psi, ghat)`, `g_- = g(-psi, ghat)`, and the action
`S_static[psi, ghat] + S_m^+[g_+] + S_m^-[g_-]`. Its field equations are

```text
Lap psi = 4 pi [ e^{-2psi} (rho_+ + sigma_+)  -  e^{+2psi} (rho_- + sigma_-) ],
Ghat_ij = 2 ( psi_i psi_j - ghat_ij |grad psi|^2 / 2 ) + 8 pi ( T^+_ij + T^-_ij ).
```

- Pure plus matter: exact GR for `g_+`. Pure minus matter: exact GR for `g_-`. (SGR+ and SGR-.)
- Unlike matter repels: the active densities enter with opposite signs. Stresses of both sheets add.
- In four-dimensional form each metric obeys an Einstein equation whose cross source is ultralocal:
  for pure plus matter `G[g_-]^t_t = 8 pi e^{-4psi} (rho + 2 sigma)`, `G[g_-]^i_j = 8 pi e^{-4psi} sigma^i_j`.

**Interaction tensor in Janus notation** (signature `(+,-,-,-)`, mixed components, perfect fluid):

```text
Gbar^nu_mu = - chi sqrt(|g|/|gbar|) * diag( rho c^2 + 6 p, +p, +p, +p ),
sqrt(|g|/|gbar|) = e^{-4psi} = 1/g_00^2,       gbar_00 = 1/g_00,   gbar_ij = g_00^2 g_ij.
```

The two sheets are identified along the common conformal 3-metric `ghat` (equal isotropic radius in the
spherical case), not along equal areal radius: the areal radii are related by `r_- = |g_tt| r_+`.

### 2.5 Schwarzschild, soldering, stars

**BJ-C327 - Status: PROVED_HERE** (checks `B2`-`B4`; Lean `schwarzschild_reciprocal_spatial`,
`schwarzschild_soldering`, `hydrostatic_transfer`).

- Isotropic Schwarzschild, `u = M/2r`: `N = (1-u)/(1+u)`, `q = (1+u)^4 delta`. Then `1/N` and `N^4 q` are the
  data of mass `-M`. In areal gauge the map is `r -> r - 2M`.
- The inverse soldering `g_- = s^T g_+^{-1} s` has `s_tt = -1`, `s_ij = ghat_ij = |g_tt| g_ij`. For
  Schwarzschild `ghat = (1-u^2)^2 delta`, which is the calibration of
  `2026-09-10_dynamic_soldering_hessian_underdetermination_and_schwarzschild_calibration.md`. That calibration
  is therefore a special case of a statement valid for **all** static metrics.
- Spherical isotropic chart: with `chi := N psi_iso` the reduced action is exactly bilinear,
  `S ~ Int grad chi . grad psi_iso`, with `Lap psi_iso = (psi_iso^5/4) G^t_t` and
  `Lap chi = (chi psi_iso^4/4)(-G^t_t + 2 G^k_k)`. `P` is the swap `(psi_iso, chi) -> (chi, psi_iso)`.
- Any static star: the partner metric is `-N^{-2} dt^2 + N^4 dl^2`. For the constant-density star the effective
  source is exactly `rho_eff = -N^{-4}(rho + 6p)`, `p_eff = +N^{-4} p`, isotropic.
- Hydrostatic transfer is exact: `p' = -(rho+p) psi'` is **the same equation** as the hydrostatic equation of
  the effective source in the reciprocal metric.

### 2.6 Comparison with the published static interior

**BJ-C328 - Status: SOURCE_JANUS** (arXiv:2412.04644 = EPJC 84:1226, read through an automatic text
extraction; second targeted read done on 2026-12-09, see the follow-up note, section 6: eqs. 117, 120, 125,
126, 127 and the section-14 sentences are confirmed; overbars and radicals are lost in the extraction, so the
radial identification of the two metrics cannot be confirmed from the text). The paper writes the second field equation with a cross term
`sqrt(|g|/|gbar|) T` (eqs. 92-93); inside a positive-mass star it uses an interaction tensor with the pressure
signs flipped, `diag(rho c^2, +p, +p, +p)` (eq. 125), sets the determinant ratio to about 1 (eq. 126), and
obtains a second TOV-like equation (eq. 127) that agrees with the first only asymptotically in the Newtonian
limit. Its section 14 states that the exact form of the cross tensor beyond that approximation is left open and
would be imposed by the Bianchi identities.

**BJ-C329 - Status: PROVED_HERE** (checks `B4`; Lean `published_law_residual`).

| Item | Published (2024) | Exact static closure |
|---|---|---|
| pressure entries | `+p` | `+p` (derived, not postulated) |
| energy entry | `rho c^2` | `rho c^2 + 6p` (in general `rho c^2 + 2 sigma`) |
| determinant factor | about 1 | `e^{-4psi}` exactly |
| identification of the sheets | same symbol `r` in both metrics as extracted (not confirmable) | equal `ghat` (isotropic radius) |
| second hydrostatic equation | asymptotic | identical to the first |

Evaluated on the reciprocal metric, the published `(rho, +p)` tensor with unit factor leaves the residual
`-2 p psi'` in the second hydrostatic equation, a first post-Newtonian term. So the hand-made pressure flip is
the leading-order shadow of reciprocity, and reciprocity supplies the exact tensor in the static case.

### 2.7 Stationary pointer: Kerr

**BJ-C330 - Status: PROVED_HERE for Kerr; KNOWN_THEOREM background (Ehlers group).** Check `B5`,
Lean `kerr_delta_invariant`. With the Ernst potential `E = 1 - 2M/(r - i a cos theta)`:
`1/E(M; r) = E(-M; r - 2M)` and `Delta` is invariant, so the conformal 3-metric is fixed. The Ernst inversion
sends Kerr `(M, a)` to `(-M, a)`, i.e. `J -> -J`; composed with complex conjugation (time reversal) it gives
`(-M, -a)`, i.e. `(M, J) -> (-M, +J)`, the benchmark of BJ-C031 / BJ-C104. The twist potential is non-local in
the metric, so this stationary deck is not ultralocal. A sourced stationary identity was **OPEN** here; the
follow-up note (BJ-C341 / NG-117) closes it negatively for local maps.

---

## Part II - why the static closure does not lift

### 3.1 Not the restriction of an equivariant map

**BJ-C331 / NG-114 - Status: PROVED_HERE** (check `F`; Lean `reciprocal_tangent_not_boost_invariant`).
`g = (1 + eps a(y,z)) (-dt^2 + dx^2) + dy^2 + dz^2` is static and invariant under boosts in the `(t,x)`
plane. A Diff-equivariant `J` must return a boost-invariant `J[g]`. But `P_xi(g)` has `(t,x)` block
`diag(-1/(1+eps a), (1+eps a)^3)`. At first order `DP_xi` sends `a(-tt + xx)` to `a tt + 3a xx`.

Structural reason: `DP_xi` flips the active density `rho + sigma` and keeps the stresses, a split that depends
on the Killing frame. A Poincare-covariant linear map on conserved sources acts by constants on the spin-2 and
spin-0 parts and cannot do this. `P` is tied to the norm of a Killing field: in synchronous gauge (`g_tt = -1`)
it is the identity, so it is not a foliation-based rule either.

Outside isolated static bodies the two linear laws agree: their difference is the source `(-2 sigma, 2 T_ij)`,
which has `rho + sigma = 0` and produces no exterior field. They differ inside stressed matter.

### 3.2 No covariant algebraic cross source at second order

**BJ-C332 / NG-112 - Status: PROVED_HERE** (check `G`; Lean `no_covariant_algebraic_cross_source`).
Assume the source of `g_-` in a pure-plus configuration is `L = a T + L_1(h) T` with `a` constant (the only
Poincare-covariant conserved linear choice) and `L_1` the general covariant algebraic bilinear (five
coefficients). Conservation with respect to `g_- = eta - h` at second order requires

```text
d^mu ( L_1(h) T_1 )_{mu nu} + 2 a C_nu = 0,        C_i = - rho d_i Phi   for static dust.
```

For static dust `L_1(h) T_1 = c Phi rho delta_ij`, so the residual is
`c Phi d_i rho + (c - 2a) rho d_i Phi`. The two monomials are independent (Gaussian ball; a polytrope would
hide the obstruction), hence `c = 0` and `a = 0`, whereas the linear Janus law needs `a != 0`. (If the metric
relation is left free, `h_- = a h`, the condition becomes `a (a - 1) = 0`: only the trivial cases survive.)

This is the structural origin of the static-interior inconsistency that the pressure flip was introduced to
cure: with a covariant linear coupling the second-order source of the other sheet cannot be local in matter.
The cure (flip the stresses) is not a covariant linear map on `T^{mu nu}`; it is the Killing-frame rule of
Part I. This statement does not use the one-parent hypothesis: it applies to any two-equation system whose
cross source is a covariant algebraic function linear in `T`.

---

## Part III - the covariant one-graviton class

### 4.1 SGR as a hidden symmetry; derivative form

**BJ-C333 - Status: PROVED_HERE** (supersedes the statement of BJ-C315/316).
SGR+ makes `g_+` the parent with Einstein-Hilbert action. SGR- is then equivalent to `S o J = S`, i.e. to
`E = DJ^dagger (E o J)`. With `J(h) = -h + J_2(h,h) + ...` on the gauge slice, the second-order content is the
pointwise identity

```text
K J_2(h,h) + 2 J_2(h, .)^dagger K h + 2 V(h,h) = 0        for all h.              (*)
```

Pairing with `h` gives `<K h, J_2(h,h)> = -2 S_3(h)`: only the **totally symmetric projection** of
`j(a;b,c) = <K a, J_2(b,c)>` is fixed.

### 4.2 Canonical second jet, including radiation

**BJ-C334 - Status: PROVED_HERE** (formal second order; static limit tested in the toy, tests `B`, `F`, `I`).
Let `G` be a Green function (`K G = 1`), `s := G^T K h` the part of `h` generated by its own source and
`f := h - s` its free part (`K f = 0`). Using `(1 - G^T K)^T = 1 - K G = 0`, the ansatz
`J_2 = alpha G V(s,s) + beta G V(s,f) + gamma G V(f,f)` solves (*) iff

```text
J_2(h,h) = -(2/3) G V(s,s) - 2 G V(s,f) - 2 G V(f,f).
```

- Free radiation (`s = 0`): `J(f + h_2) = -f + h_2`, vacuum to vacuum with the same second-order part, as
  required by the 2026-08-29 vacuum dichotomy. The choice `G_R`, `G_A`, `G_S` decides which asymptotic data
  are reflected (the cross-Moller options of BJ-C134/135).
- Static or source-bound fields (`f = 0`): `J_2 = -(2/3) G V(h,h)`, the jet of the 2026-12-08 note.
- Earlier formula corrected: `J_2 = -(2/3) G V(h,h)` alone violates (*) by `(4/3) V(h, f)` when `f != 0`.

### 4.3 The hook class, and two corrections

**BJ-C335 - Status: PROVED_HERE** (toy test `H`; Lean `compensated_shift_in_hook_class`).
For invertible `K` the solutions of the homogeneous equation `K Y + 2 Y(h,.)^dagger K h = 0` are
`Y = 2 Omega_1(h) K h` with `Omega_1` antisymmetric (with radiation there are also free-field-valued terms,
such as the change of Green function in 4.2). For **any** local bilinear `B`,

```text
Y_B(h,h) = B(h,h) - G [ B(h, .)^dagger K h ]
```

belongs to this class.

> **CORRECTION (2026-12-09, second pass).** An earlier version said that outside matter `Y_B` is the local
> shift plus a solution of the homogeneous linear equation. That is true in the scalar toy, **not in GR**: the
> compensator source `B(h,.)^dagger K h` is not conserved, and a gauge-fixed Green operator returns
> `K G X = P_T X = X + Gamma^dagger zeta` on a non-conserved `X`. The gradient part reaches outside matter. See
> the follow-up note, section 1 (BJ-C340). NG-115 and the algebraic membership in the hook class are unaffected.

- **NG-115 - `BJ-C317` REFUTED as stated.** SGR excludes the *bare* shift `lambda R gbar^{-1} R` but allows the
  same shift with its compensator. SGR therefore does not fix the local second-order structure of the other
  sheet outside matter; it ties it to a source-supported coupling inside matter.
- **`BJ-C320` superseded.** The second-order exterior of the other sheet depends on the hook choice. In the
  spherical static sector the choice `R` of 4.6 gives the exact opposite-mass Schwarzschild exterior.

### 4.4 SGR is incompatible with a finite-jet readout

**BJ-C336 / NG-113 - Status: PROVED_HERE given KNOWN_THEOREM** (non-vanishing complex three-graviton vertex;
check `H`; Lean `local_readout_and_sgr_kill_vertex`).
If `J_2 = B` is finite-jet, (*) on free fields gives `K B(f,f) + 2 V(f,f) = 0`; pairing with a third free
field gives `v(f_1, f_2, f_3) = 0` as a polynomial identity, hence at complex on-shell momenta. But the
on-shell vertex is non-zero: recomputed from the second-order Ricci tensor, it satisfies the Ward identity, is
permutation symmetric, vanishes for real collinear momenta, and equals `-1/2` times the square of the
Yang-Mills three-point structure. This extends BJ-C058 / NG-017 from "local reconstruction of the common TT
part" to the sourced SGR setting.

Together with 3.2: in a covariant one-graviton theory with SGR+, a local cross source for `g_-` is impossible,
and a finite-jet readout excludes SGR-.

### 4.5 Field stress as a cross source

**BJ-C337 - Status: PROVED_HERE (formal) + NUMERICAL_EVIDENCE (toy test `I`).**
For a pure-plus source (`E[g_+] = -T`), the canonical jet gives

```text
E[g_-] = + T + 2 V(h_1,h_1) + K J_2(h_1,h_1) + O(3)
       = + T + (4/3) V(s,s) + 2 V(s,f) - (2/3) (P_T - 1) V(s,s) + O(3)      (plus hook terms).
```

**Corrected 2026-12-09 (second pass):** the last term was missing. `V(s,s)` is not conserved inside matter
(`div V` is the force density, check `G1` of `followup_checks.py`), so the canonical jet returns `P_T V`, not
`V`. `T` includes its second-order part.

The other sheet is sourced by the opposite matter **and** by the quadratic gravitational field stress `V`,
which is non-zero outside matter. No hook choice removes this in general: the follow-up note proves it by a
stress-flux argument (NG-116). It can be removed in special sectors (4.6).

### 4.6 The strictly odd spherical deck

**BJ-C338 - Status: PROVED_HERE** (checks `B2`, `B6`).
In the spherical isotropic chart the reflection `R : (psi_iso, chi) -> (2 - psi_iso, 2 - chi)` preserves
`Int grad chi . grad psi_iso` and has the strictly odd tangent `-1` on both fields (the covariant sign).
It sends Schwarzschild `M` to Schwarzschild `-M` exactly, like `P`, because `chi = 2 - psi_iso` in vacuum.
Inside matter it differs from `P` by the stress-sourced combination `psi_iso + chi - 2`:

```text
G[R g]^r_r = ( psi^5 chi / (psi_-^5 chi_-) ) G[g]^r_r  -  4 (psi + chi)' / ( r psi_-^5 chi_- ).
```

`(psi + chi)'(r)` is an integral of the matter over the interior, so the cross source of `R` is not a function
of the local matter (test `B6`), while that of `P` is. `R` is the natural static-spherical member of the
covariant SGR class: exact published exterior, non-local interior.

---

## 5. Synthesis

**BJ-C339 - Status: CONJECTURE (programme-level reading).**

| Option | What holds | What fails |
|---|---|---|
| **A. covariant one graviton + SGR** | exact GR in each pure sector; sheet-exchange symmetry; vacuum to vacuum; spherical static exteriors exact (`R`) | no local cross source; interiors and non-spherical or radiative mixed sectors involve field stress; hook freedom unfixed |
| **B. static reciprocity `P`** | everything, exactly and locally, for static systems; unique | does not extend: not equivariant, tangent not Lorentz covariant, undefined without a Killing time |
| **C. finite-jet readout (`mu` family)** | local cross source for the parent | second sheet alone is not GR; vacuum is not mapped to vacuum (BJ-C058) |
| **D. two gravitons (published action)** | published local form | ghost concern of the 2026-08-29 audit, section G (conditional) |

The published static interior equations (pressure flip) belong to B at leading order. They are incompatible
with A at first post-Newtonian order inside stressed matter. The project architecture (`-I` on physical
directions, one parent, one Diff) is option A.

## 6. Verification record

```text
static_reciprocity_checks.py
 A1 static reduction formulas (general ghat)         : True
 A2 Einstein-tensor identity for the reciprocal deck : True
 A3 identical G[g], different traceless Hessian      : sigma'=1/3 -> differ ; sigma'=0 -> coincide
    F'=3/2: G'^i_j/E' - G^i_j/E == 2(1-F'^2) tau^i_j : True
 B1 identity for arbitrary N(r), B(r)                : True
 B2 isotropic chart equations; P = swap              : True
 B3 Schwarzschild(M) -> Schwarzschild(-M); s = ghat  : True
 B4 star: rho_eff = -N^-4 (rho+6p), p_eff = +N^-4 p  : True ; hydrostatic transfer exact : True
    published (rho,+p) law residual                  : -2 p psi'
 B5 Kerr: 1/E(M;r) = E(-M;r-2M), Delta invariant     : True
 B6 partner source along source-preserving jets      : P -> [0,0,0] ; R -> [0, 2.068, -1.034]
    closed form of G[R g]^r_r                        : True

covariant_no_go_checks.py
 F  seed boost invariant: True ; P_xi(seed) boost invariant: False ; DP_xi block (a, 3a)
 G  residual = c Phi d rho + (c - 2a) rho d Phi ; Gaussian ball -> c = a = 0
 H  on-shell vertex: -8 for three polarization choices, 0 otherwise ; M / YM^2 = -1/2
    permutation spread 0 ; Ward identity 0 ; real collinear 0

sgr_toy_selector.py (seed 7)
 A bare antipode eps^3 ; B SGR jet eps^4 ; C bare mu-shift eps^3 ; D trivial term eps^4 ; E Morse chart eps^5
 F pure-minus residual: SGR src^3, mu-shift src^2, bare src^2
 H compensated local shift eps^4 ; I cross-source formula residual src^3
```

## 7. What this does not do

- No statement about cosmology: the homogeneous zero-mode sector is untouched (minisuperspace is blind, NG-066).
- No quantum statement: the 2026-08-27 trilemma stands.
- Part III is formal at second order on a gauge slice; Lorentzian boundary terms and zero modes remain P0-D.
- Uniqueness in 2.3 is within ultralocal maps; finite-jet static maps with derivatives are not classified.
- BJ-C328 rests on an automatic extraction of the paper (two reads; overbars and radicals are not recoverable).

## 8. Next P0

1. **Choose between A and B explicitly** in `docs/architecture.md`. Recommended: keep A, record `P` as the
   exact static benchmark for exteriors, and record that the published static interiors are not reproducible
   in A beyond Newtonian order.
2. **Strict static deck beyond spherical symmetry**: second-order construction on Weyl two-centre data; decide
   whether a hook choice gives vacuum exteriors (`v(sourced, free, free)` is the obstruction to watch).
3. **Lorentzian completion of 4.2**: prove or refute that the `(-2/3, -2, -2)` jet restricted to solutions is
   the cross-Moller deck of BJ-C134/135 (former BJ-C319).
4. **Sourced stationary identity** for the Ernst inversion (rotating fluids).
5. Verbatim re-check of arXiv:2412.04644 eqs. 92-93, 117, 125-127 and section 14.

**Status after the second pass (same day):** items 2 to 5 are treated in
`research/derivations/2026-12-09_followup_stress_flux_no_go_rotation_and_cross_moller.md`
(item 2: negative, NG-116; item 3: positive at second order, BJ-C343; item 4: negative for local maps, NG-117;
item 5: done within the limits of the extraction). Item 1 is still a decision for the maintainer.
