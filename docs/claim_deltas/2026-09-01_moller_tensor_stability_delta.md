# Claim/no-go delta — 2026-09-01 — Moller neutral tensor stability

To merge into the canonical claims/no-go/derivation ledgers.

## Claims

| Proposed ID | Statut | Claim |
|---|---|---|
| BJ-C129 | PROVED_HERE | Pour le composite Moller hard avec `j_+=j_-=j`, la source parentale linéaire s'annule mais le Hessien gravitationnel frozen-stress vaut `P_neutral=D-2B(C,·)`, `C=G_S j`; avec matière minimale, `U_++U_-` s'ajoute. |
| BJ-C130 | PROVED_HERE | À premier ordre en la source neutre, `D-2B(C,·)=P_GR[eta-2C]+O(C^2)`; avec la convention `h_GR[j]=-C`, le background Jacobi effectif est le weak-GR field `eta+2h_GR[j]`. |
| BJ-C131 | PROVED_HERE | Dans le benchmark frozen-source général, le background parent est contrôlé au linéaire par `j_+-j_-`, tandis que la première correction du Jacobi gravitationnel est contrôlée par `j_++j_-`. |
| BJ-C132 | PROVED_HERE | Pour une paire sphérique neutre de masse `M` par secteur, le Jacobi extérieur à premier ordre est celui d'un Schwarzschild faible de masse effective `M_eff=2M`, bien que le parent background linéaire soit nul. |
| BJ-C133 | PROVED_HERE | Sur le benchmark sphérique faible frozen-source, le potentiel axial extérieur Regge-Wheeler est positif pour `l>=2` et `R>2M_eff`; le potentiel axial intérieur de la référence weak-fluid est positif dans le régime contrôlé, donc aucun mode axial hard exponentiellement croissant ou zero-boundary n'apparaît à cet ordre. |
| BJ-C134 | PROVED_HERE | Le potentiel Zerilli extérieur de la géométrie effective positive-mass est positif pour `l>=2`; aucune instabilité polar hard purement extérieure n'apparaît à cet ordre. |
| BJ-C135 | PROVED_HERE | Le proxy scalaire square-well précédent démontre seulement qu'un kernel nonlocal peut posséder un seuil spectral; il ne constitue pas une évidence de signe instable pour le vrai Hessien tensoriel neutral, dont le premier benchmark sphérique porte au contraire le signe GR positive-mass. |
| BJ-C136 | PROVED_HERE | Une distribution neutral `+/-` peut être invisible au linear parent background mais visible au principal/Jacobi operator des gravitational waves dans la completion Moller hard. |
| BJ-C137 | CONJECTURE | Après completion Coulomb/BMS et définition d'observables asymptotiques, la séparation `background ~ j_+-j_-` versus `GW propagation ~ j_++j_-` pourrait fournir un discriminateur phénoménologique fort. |

## No-go

### NG-061 — Compact static free-KG lump on Minkowski as exact tensor benchmark
**Statut : REFUTED** — Un real free massive KG static finite-energy field satisfait `(-Delta+m^2)phi=0`; integration against `phi` donne `int(|grad phi|^2+m^2 phi^2)=0`, donc `phi=0`. Une ansatz time-harmonic free decaying nontrivial est également absente sur Minkowski sans cavity/self-interaction/self-gravity. Le benchmark exact doit être time-dependent scattering, confined, ou élargir explicitement les hypothèses.

## Derivation log delta

### D-066 — Neutral Moller Hessian

For `j_+=j_-=j`, `C=G_Sj`:

`P_neutral = D + U_+ + U_- - 2 B(C,·)`.

Frozen source: `P_neutral = D - 2B(C,·) = P_GR[eta-2C]+O(C^2)`.

### D-067 — Sum/difference separation

For general frozen sources, with `A=G_Sj_+`, `C=G_Sj_-`, `hbar_1=-A+C`:

`P_hbar = D - B(A+C,·)+O(j^2)`.

Thus background field uses source difference; first propagation correction uses source sum.

### D-068 — Neutral spherical axial benchmark

One-sector spherical mass `M` gives effective Jacobi mass `M_eff=2M`. Exterior axial master potential is Regge-Wheeler with `M_eff`; it is positive for `l>=2` outside a weak compact source. Weak-fluid interior axial potential is also positive in the controlled compactness expansion. Standard energy identity excludes negative-omega-squared and zero-boundary axial modes.

### D-069 — Exterior polar benchmark

The Zerilli potential for positive `M_eff` is positive outside `r>2M_eff` for `l>=2`, excluding a purely exterior polar instability at this order. Interior polar/matter-coupled Moller stability remains open.

### D-070 — Static KG benchmark correction

A nontrivial globally regular localized stationary free massive KG source on Minkowski does not exist. Next genuine KG benchmark should use an exact time-dependent scattering wave packet (preferred), a declared cavity, or explicitly enlarged self-gravitating/self-interacting dynamics.