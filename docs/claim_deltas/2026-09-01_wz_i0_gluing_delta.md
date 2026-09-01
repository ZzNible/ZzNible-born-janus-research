# Claim / derivation delta — WZ + spatial-infinity gluing

**Date:** 2026-09-01

À merger dans `docs/claims_ledger.md`, `docs/no_go_ledger.md` et `docs/derivation_log.md` lors de la prochaine consolidation groupée.

## New claims

| ID | Statut | Claim |
|---|---|---|
| BJ-C158 | PROVED_HERE | Dans le full vacuum Wald-Zoupas flux, avec soft shear even, hard relative shear odd et news even sous le cross-boundary deck, le seul défaut de parité Lorentz est `N^{AB}(rho_X s)_{AB}`. |
| BJ-C159 | PROVED_HERE | Ce défaut WZ est un exact corner coboundary : `F^-_WZ+F^+_WZ=-Delta K_X`, avec `K_X=(4pi)^-1 int h^{AB}(rho_X s)_{AB}` dans les conventions fixées. |
| BJ-C160 | PROVED_HERE | Le half-corner dressing `Q_X^sharp=Q_X^WZ+(1/2)K_X` restaure `F_X^{sharp,-}=-F_X^{sharp,+}` sur chaque soft leaf; une anchor charge even propage alors le grading Lorentz even. |
| BJ-C161 | PROVED_HERE | Dans le cadre Ashtekar-Hansen/Prabhu à `i0`, le cross-sheet electric rule `Upsilon^*E_-=-E_+` combiné aux parités standard des translation functions donne `P_-^mu=-P_+^mu`. |
| BJ-C162 | KNOWN_THEOREM | Dans le gauge spatial-infinity utilisé par Prabhu-Shehzad, `beta_ab` vérifie `D^b beta_ab=0` et `(D^2-2)beta_ab=-epsilon_{cd(a}E^c{}_{b)}D^dE`; le source quadratique est reflection-even pour electric data reflection-even. |
| BJ-C163 | REFUTED | Une règle cross-sheet où le full `beta_ab` est uniformément odd avec `E_-=-E_+` peut préserver l'équation non linéaire générique; le source quadratique reste even alors que le LHS changerait de signe. |
| BJ-C164 | PROVED_HERE | La décomposition reflection `beta=beta^ev+beta^odd` donne `L beta^ev=S[E]`, `L beta^odd=0`; le minimal deck compatible est `beta_-^ev=+beta_+^ev`, `beta_-^odd=-beta_+^odd` après pullback. |
| BJ-C165 | PROVED_HERE | Le Lorentz charge spatial-infinity de Prabhu-Shehzad voit le reflection-odd charge block; avec le measure-normal reflection sign et le deck `beta^odd -> -beta^odd`, on obtient `J_-^{mu nu}=+J_+^{mu nu}`. |
| BJ-C166 | REFUTED | Le signe brut d'un scalar supertranslation parameter est à lui seul un invariant capable de distinguer le PT/deck matching du diagonal BMS matching; ce signe dépend de la convention de pullback/orientation. |
| BJ-C167 | CONJECTURE | Les résultats WZ et `i0` sont les deux charts d'un même asymptotic structure: soft/Coulomb base, hard/Lorentz symplectic fibers, affine moment maps/corner transitions, et operator-valued Janus deck. |

## New no-go candidates

### NG-061 — Exact static localized free-KG lump on Minkowski
**Statut : REFUTED** — Une configuration KG massive libre, stationnaire/time-harmonic, régulière, finie en énergie et localisée sur Minkowski est triviale; elle ne peut servir de benchmark matière compact exact.

### NG-062 — Uniformly odd full spatial-infinity `beta_ab`
**Statut : REFUTED** — Avec `E_-=-E_+`, le source quadratique de l'équation `beta_ab` est even; un full `beta_-=-beta_+` renverse le LHS sans renverser le RHS sauf dans le sous-secteur source nul.

### NG-063 — Raw supertranslation scalar sign as invariant deck-vs-diagonal discriminator
**Statut : REFUTED** — Le signe explicite de la fonction paramètre change avec les conventions de comparaison `I-/I+`; il faut comparer oriented generators, field action, charges et fluxes.

## Derivation-log candidates

### D-083 — Full WZ Lorentz soft corner coboundary

Avec `sigma=s+h`, `partial_u s=0`, `N=2 partial_u h` et `rho_X t=L_Xt-(D.X)t/2`, le WZ parity defect est

\[
\boxed{F^-_{WZ}+F^+_{WZ}=-\frac1{8\pi}\int N^{AB}(\rho_Xs)_{AB}}
\]

et donc

\[
\boxed{F^-_{WZ}+F^+_{WZ}=-\Delta K_X,\quad K_X=\frac1{4\pi}\int h^{AB}(\rho_Xs)_{AB}.}
\]

Le dressing `Q^sharp=Q_WZ+K_X/2` donne `F^{sharp,-}=-F^{sharp,+}`.

### D-084 — Spatial-infinity operator-valued Coulomb/Lorentz deck

Dans le gauge Prabhu-Shehzad,

\[
\boxed{(D^2-2)\beta_{ab}=S_{ab}[E]:=-\epsilon_{cd(a}E^c{}_{b)}D^dE.}
\]

Sous reflection, `S[E]` est even. Avec `Pi_ev=(I+R^*)/2`, `Pi_odd=(I-R^*)/2` :

\[
\boxed{L\beta^{ev}=S[E],\qquad L\beta^{odd}=0.}
\]

Le minimal cross-sheet grading compatible est

\[
\boxed{E_-=-E_+,\quad \beta_-^{ev}=+\beta_+^{ev},\quad \beta_-^{odd}=-\beta_+^{odd}}
\]

(après pullback par `Upsilon`). Il donne au niveau des charges

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]
