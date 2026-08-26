# Open questions

## P0 — Verrou central

### OQ-001 — Unique scalar constraint parent

Construire explicitement une contrainte `H_BJ[N]` en premier ordre Cartan/Holst telle que :

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=V_{BJ}[\beta(N,M)]+G_{BJ}[\ldots]
\]

avec une seule structure function parentale et seulement 2 DOF gravitationnels.

**Falsificateur :** apparition d'un terme non-combinaison des contraintes restantes ou d'une contrainte secondaire imposant une relation entre `ψ_+` et `ψ_-`.

### OQ-002 — Reconstruction différentielle sans second graviton

Le no-go algébrique élimine désormais `g_-[e,ω,s]` si `s` est purement algébrique et éliminable de façon unique. Construire une reconstruction Diff/Lorentz covariante où le common/soldering est fixé par une contrainte différentielle, topologique ou de bord **sans donnée homogène indépendante**.

Conditions minimales :

- `Dg_-=-Dg_+` dans les directions JSG-odd au vide ;
- directions JSG-even préservées ;
- aucun second kinetic EH/Holst ;
- le common 2PM forcé, y compris TT, doit être reconstruit ;
- aucune nouvelle paire canonique homogène.

### OQ-015 — Algebroid morphism des lapse/shift

Construire explicitement le map état-dépendant

\[
\Phi_{\pm,z}:(N,N^i)\mapsto(N_\pm,N_\pm^i)
\]

et vérifier :

\[
\Phi([u,v]_P)=[\Phi u,\Phi v]_\pm+(R_u\Phi)v-(R_v\Phi)u.
\]

Le test doit être fait au moins jusqu'au premier ordre non trivial autour de Minkowski.

### OQ-016 — Even Einstein equation comme contrainte de reconstruction

En variables `g_±=s e^{±X}`, tester si

\[
E_{even}[s,X]=\tfrac12(G[g_+]+G[g_-])=0
\]

peut être utilisée comme équation de reconstruction du common sans sa propre paire de Cauchy homogène. Déterminer si une formulation locale avec multiplicateurs introduit inévitablement des modes adjoints supplémentaires.

## P1 — Structure des contraintes

### OQ-003 — Lorentz complet sans time gauge

Refaire la compatibilité des contraintes de conjugaison avec la formulation Holst Lorentz-covariante complète et ses contraintes de simplicité/second-class propres.

### OQ-004 — Dirac matrix non linéaire

Calculer la matrice de Dirac complète lorsque `D J(z)` dépend de l'état, puis vérifier non-dégénérescence dans les vraies directions physiques.

### OQ-005 — Structure function du HDA

Identifier quelle métrique/reconstruction détermine `β^i=q^{ij}(N∂_jM-M∂_jN)` dans le parent. Elle ne peut pas être simultanément `q_+` et `q_-` si elles sont indépendantes ; le parent doit fournir une unique structure.

## P2 — Matière et énergie

### OQ-006 — Matière générique

Étendre le toy KG à Dirac, Yang–Mills, fluides et interactions internes ; vérifier Noether/Bianchi et indépendance des matières.

### OQ-007 — Hamiltonien propre/orienté

Définir proprement les générateurs d'énergie des deux secteurs avec leurs futurs propres et vérifier bornes classiques en présence d'interactions gravitationnelles.

## P3 — Non-linéaire/radiatif

### OQ-008 — Common TT forcé

Raccorder coefficient par coefficient l'ADM 2PM forcé, le transported antipode et le midpoint exponentiel.

### OQ-009 — Bondi/BMS second ordre

Fixer les frames BMS des deux branches avant de comparer memory, charges et common sector.

### OQ-010 — Kerr second ordre

Vérifier la graduation `(M,J)` et les flux au second ordre avec conditions aux bords propres, sans utiliser la pathologie globale du `r<0` standard comme fondement physique.

## P4 — QFT

### OQ-011 — Soft graviton

Reprendre le no-go de l'universalité du graviton massless avec momenta orientés/branches et déterminer si le loophole est réel ou seulement un changement de notation.

### OQ-012 — GNS/superselection

Déterminer si les secteurs antichrones doivent être des représentations disjointes plutôt qu'un unique Fock space. Vérifier vacuum stability et unitarité.

### OQ-013 — Mesure Dirac

Au non linéaire, calculer `sqrt(det Δ)` et rechercher nouveaux pôles/anomalies.

## P5 — Relation au corpus Janus

### OQ-014 — Deux équations publiées vs une équation parentale

Montrer si la seconde équation métrique Janus publiée peut être une projection/conjuguée/conséquence d'un parent unique. Sinon, documenter clairement que notre construction est une nouvelle complétion possible et non une dérivation du JCM publié.
