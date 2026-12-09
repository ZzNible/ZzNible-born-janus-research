# Sectorial GR Recovery (SGR) as the off-shell selector of the Born–Janus readout

> **CORRECTION 2026-12-09.** Read this note together with
> `2026-12-09_static_reciprocal_deck_exact_closure_and_covariant_no_go.md`.
> - **BJ-C317 is REFUTED as stated.** SGR excludes only the *bare* `mu`-shift. The same local shift with its
>   source-supported compensator belongs to the residual ("hook") class. SGR does not select `mu`.
> - **BJ-C320 is superseded.** The second-order exterior of the other sheet depends on the hook choice; in the
>   spherical static sector there is a choice with the exact opposite-mass exterior.
> - **BJ-C316 is completed** by BJ-C334: with free radiation the canonical jet has weights `(-2/3, -2, -2)`.
> - The title word "selector" is therefore too strong: SGR fixes the totally symmetric part of the second jet only.

**Date:** 2026-12-08
**Pass:** external review (Claude). Reproducible toy evidence: `research/scripts/sgr_toy_selector.py`.

## Executive result

The 2026-09-05 handoff asked for *one* independent, Janus-motivated principle fixing the
off-shell / normal second jet of the readout (the `mu` ambiguity, `J_B = J_0 + B(E,E)`).
This pass proposes and tests such a principle:

> **SGR.** When only one kind of matter is present, its own metric obeys exact GR:
> pure plus matter ⇒ `G[g_+] = chi T_+`; pure minus matter ⇒ `G[g_-] = chi T_-`
> (same Newton constant, like attracts like).

Main consequences:

1. Plus-SGR makes the parent action the Einstein–Hilbert action of `g_+`; without loss of
   generality `g_+` is the parent metric (the graph form of BJ-C136).
2. Minus-SGR is then **equivalent** to an off-shell identity `S_EH[J(g)] = S_EH[g]` for the
   deck `J = g_- ∘ g_+^{-1}`: the deck must be a hidden symmetry of the EH action, odd on
   physical gravitons.
3. At second order this fixes the common jet up to a precisely identified trivial class:
   `<K h, J_2(h,h)> = -2 S_3(h)`, i.e. `J_2 = -(2/3) G V(h,h) + Omega_1(h) K h`.
4. The handoff `mu`-shift family `C_lambda = lambda R gbar^{-1} R`, `R = G_S E`, violates SGR at
   cubic order unless `lambda = 0`: SGR **selects** the second jet.
5. Formally to all orders `J = F^{-1} ∘ (-I) ∘ F`, with `F` a Morse chart of the action
   (`Q∘F = S`). On solution space this is plausibly the cross-Møller deck already built in
   BJ-C134/135; SGR supplies its missing off-shell extension.
6. Toy prediction: around a pure-minus source, the plus field differs from the published exact
   exterior pair at second order, including outside the source.

---

## 1. Source basis

**BJ-C313 — Status: SOURCE_JANUS.**
Petit–d'Agostini 2007 write `S_+(g_+) = chi (T_+ - T_-)`, `S_-(g_-) = chi (T_- - T_+)`
(see `2026-08-29_vacuum_readout_dichotomy.md` §1). Setting `T_- = 0` (resp. `T_+ = 0`) each
sheet obeys GR with its own matter. In the 2024 EPJC two-metric form, the cross term of each
equation is built from the *other* sector's matter (audit §E), so it also vanishes in a pure
sector. **To re-check verbatim in the 2024 PDF** (exact form of the interaction tensors).

Physical reading: plus-only systems (Solar System, binary pulsars, LIGO events) must be GR;
minus–minus attraction must be GR-like in `g_-`. The 2026-08-29 dichotomy only imposed the
vacuum case `T_+ = T_- = 0`; SGR is the sourced, off-shell version.

## 2. Plus-SGR fixes the parent action

Architecture: `S_BJ = S_H[z] + S_m^+[g_+[z], psi_+] + S_m^-[g_-[z], psi_-]`.

**BJ-C314 — Status: PROVED_HERE** under (H1) `Dg_+` locally invertible (one parent, same DOF
count as one metric), (H2) the admissible plus sources are generic enough that every regular
`z` near the vacuum solves the parent equation for some conserved `T_+`.

Pure plus: `E_H[z] + (Dg_+)^dagger T_+ = 0`. Plus-SGR: `T_+ = -E_EH[g_+[z]]` (conventions
`E = dS/dg`). Hence `E_H[z] = (Dg_+)^dagger E_EH[g_+[z]] = d(S_EH ∘ g_+)/dz` on an open set, so

\[
\boxed{S_H = S_EH\circ g_+ + \text{const (+ boundary)}.}
\]

Redefining the parent variable, `g_+ = g` and `S_BJ = S_EH[g] + S_m^+[g] + S_m^-[J[g]]`.

## 3. Minus-SGR ⇔ hidden action symmetry

**BJ-C315 — Status: PROVED_HERE** under (H1–H2) for the minus sector.

Pure minus: `E_EH[g] + (DJ)^dagger T_- = 0`. Minus-SGR: `E_EH[J[g]] + T_- = 0`. Eliminating
`T_-` for generic sources gives `E_EH[g] = (DJ)^dagger E_EH[J[g]] = d(S_EH∘J)/dg`, hence

\[
\boxed{S_{EH}[J[g]] = S_{EH}[g] + \text{const}.}
\]

Conversely, if this identity holds and `DJ` is invertible, the chain rule turns the parent
equation into `(DJ)^dagger (E_EH[J g] + T_-) = 0`, i.e. exact minus-sector GR. So SGR is
equivalent to `J` being an action symmetry. With the Janus tangent `DJ|_phys = -I`, the
quadratic order also forces equal Newton constants in both sectors (an overall rescaling
`S∘J = lambda S` is incompatible with `S_2(-h) = S_2(h)` unless `lambda = 1`).

## 4. Second-order selector

Write `S = (1/2)<h, K h> + S_3(h) + ...`, `V(h,h) := dS_3/dh` (so `<h,V> = 3 S_3`), and
`J(h) = -h + J_2(h,h) + O(h^3)`. Since `S_3(-h) = -S_3(h)`,

\[
S(J h) - S(h) = -\langle K h, J_2(h,h)\rangle - 2S_3(h) + O(h^4).
\]

**BJ-C316 — Status: PROVED_HERE** (formal; in GR on a gauge-fixed/FP-horizontal patch with a
Green function `G`, `K G = I` on the physical range).

\[
\boxed{\langle Kh, J_2(h,h)\rangle = -2S_3(h)
\;\Longleftrightarrow\;
J_2 = -\tfrac23\,G\,V(h,h) + Y,\quad \langle Kh, Y(h,h)\rangle = 0\ \forall h.}
\]

Any Green function works (`G_R`, `G_A`, `G_S` differ by `K`-homogeneous terms, which lie in the
`Y` class). Within analytic (Taylor) jets the residual class is `Y = Omega_1(h) K h` with
`Omega_1` linear and antisymmetric: trivial equation-of-motion symmetries. They vanish on vacuum
on-shell directions; they act only where `E ≠ 0`, i.e. inside matter in mixed configurations.

**BJ-C317 — Status: PROVED_HERE** (witness) / NUMERICAL_EVIDENCE (toy).

The handoff family `J_lambda = J_0 + lambda R gbar^{-1} R`, `R = G_S E`, changes `S∘J - S` at cubic
order by `-lambda <K h, (G_S K h) gbar^{-1} (G_S K h)>`. Static witness: `h_tt = 2Phi`, `h_ij = 2Phi delta_ij`,
`K h ∝ T` with `T^{00} = rho`: the term is `∝ lambda ∫ rho (h gbar^{-1} h)_{00} = -4 lambda ∫ rho Phi^2 ≠ 0`.
Hence SGR fixes `lambda = 0` relative to an SGR reference: **the `mu` underdetermination of the
2026-09-05 handoff is removed by SGR**, up to the trivial `Omega_1(h) K h` class.

## 5. All orders: Morse-dressed antipode

**BJ-C318 — Status: KNOWN_THEOREM (Morse lemma, formal/perturbative) + PROVED_HERE.**

Near the nondegenerate critical point `h = 0`, choose a chart `F(h) = h + F_2 + F_3 + ...` with
`Q(F(h)) = S(h)`, `Q = (1/2)<h,Kh>`; perturbatively `F_2 = (1/3) G V(h,h)`, and each higher order
is solvable with `G`. Then

\[
\boxed{J = F^{-1}\circ(-I)\circ F}
\]

satisfies `S∘J = Q∘(-F) = Q∘F = S` exactly, `DJ|_0 = -I`, and its second jet is BJ-C316.
Ambiguity: `F → A∘F` with `Q∘A = Q`; only the even part of `A` changes `J`.

**BJ-C319 — Status: CONJECTURE.**
Restricted to vacuum solutions, `F` acts like a wave/Møller map (it trades the interacting
action for the free one), so `J|_on-shell` should coincide with the cross-Møller deck
`J_{+-} = W_out R_0 W_in^{-1}` of BJ-C134/135 for a matching Green-function choice. If true, SGR is
exactly the off-shell extension principle that BJ-C137 and BJ-C169 showed to be missing.

**Compatibility with NG-018 / BJ-C075 — Status: CONJECTURE.** `J` is not a fixed instantaneous
phase-space map; its nonlocal dressing does not reduce to `-I` on asymptotic hard states once the
resonant five-graviton terms appear (option D of the 2026-08-29 dichotomy). No contradiction with
`Z5 ≠ 0` is expected, but the asymptotic action of `J` must be computed.

## 6. A falsifiable consequence

**BJ-C320 — Status: NUMERICAL_EVIDENCE (toy) / CONJECTURE (GR).**
Around a pure-minus source, the plus field obeys `E(g) - T_- = -(DJ_2)^dagger T_-` instead of the
published exterior pair (plus metric of a minus mass = GR solution with `-M`). The mismatch is
second order and, because `G` is nonlocal, it extends outside the source. In GR this would
break Birkhoff for the **plus exterior of a minus star** at `O(M^2)` (second-order negative
lensing), unless the trivial class `Omega_1(h) K h` can be chosen to restore it. Either outcome
is informative.

## 7. Toy-model evidence

Euclidean lattice scalar, `S = (1/2)<phi,K phi> + (g/3) sum phi^3`, `K = -Lap + m^2`
(no gauge, so `G = K^{-1}`). `research/scripts/sgr_toy_selector.py`, seed 7:

| Test | Result |
|---|---|
| A bare antipode `J = -phi` | `S∘J - S ~ eps^3` (kills cubic vertex, cf. NG-006) |
| B SGR jet `J_0 = -phi - (2g/3) G phi^2` | `~ eps^4` |
| C `J_0 + 0.7 (G E)^2` (handoff `mu`-shift) | `~ eps^3` → excluded |
| D `J_0 ∘ (1 + Omega(phi) E)`, `Omega` antisymmetric | `~ eps^4` → trivial residual |
| E Morse chart, `F` to cubic order | `~ eps^5` |
| F pure-minus source, residual of `E(J phi) + t` | SGR `~ t^3`; `mu`-shift `~ t^2`; bare `~ t^2` |
| G plus field vs "base theory with -t" | mismatch `~ t^2`, nonzero outside the source (Yukawa-suppressed, `m^2 = 1`) |

**BJ-C321 — Status: NUMERICAL_EVIDENCE.** All entries reproduced by the script.

## 8. What this does not do

- No GR computation yet: gauge, FP projection and boundary/zero modes are only invoked.
- Says nothing new about quantum theory; the 2026-08-27 trilemma still applies.
- The `Omega_1(h) K h` class is a residual ambiguity in mixed configurations; it is identified,
  not removed.

## 9. Next P0 (in order)

1. **GR second jet.** Compute `J_2 = -(2/3) G V_EH(h,h)` on the FP-horizontal patch (flat
   background), and check it against the Schwarzschild calibration `S_tt = 0`, `S_ij = -Phi_1^2 delta_ij`
   (2026-09-10) **modulo** gauge and the `Omega_1` class.
2. **Neutral radiation scalar health** (2026-09-04 benchmark) with the SGR jet instead of the
   ad hoc `mu` family. This is the well-posed replacement of the `mu > 3/2` test.
3. **Plus exterior of a minus star** at `O(M^2)`: Birkhoff or not; second-order lensing coefficient.
4. **BJ-C319:** compare `J|_on-shell` with the cross-Møller deck.
