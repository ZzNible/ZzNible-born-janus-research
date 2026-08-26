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

### OQ-002 — Reconstruction sans second graviton

Les versions algébriques/locales finite-jet ont été éliminées. Construire une reconstruction Diff/Lorentz covariante où le common/soldering est fixé sans donnée homogène indépendante, via l'une des voies encore ouvertes :

- graphe pseudodifférentiel/nonlocal sur tranche ;
- reconstruction elliptique ;
- reconstruction de bord/scattering ;
- structure globale/two-sheet ;
- secteur topologique/dégénéré sans DOF local.

Conditions minimales : `Dg_-=-Dg_+` sur les directions JSG-odd, JSG-even préservé, aucun second EH/Holst, common 2PM forcé reproduit, aucun second Cauchy pair.

### OQ-015 — Algebroid morphism lapse/shift

Construire explicitement

\[
\Phi_{\pm,z}:(N,N^i)\mapsto(N_\pm,N_\pm^i)
\]

et vérifier

\[
\Phi([u,v]_P)=[\Phi u,\Phi v]_\pm+(R_u\Phi)v-(R_v\Phi)u
\]

au premier ordre non trivial autour de Minkowski.

### OQ-016 — Common hyperbolique local

**Résolu négativement pour le multiplicateur local ordinaire.**

`λ(Ek-J_2)` réintroduit l'équation adjointe `Eλ=0` et des modes TT supplémentaires ; `λ(ḱ-F)` ajoute une paire canonique. Conserver cette entrée uniquement comme no-go historique.

### OQ-017 — Noyau normal-form/pseudodifférentiel `F2`

Construire explicitement, dans les variables ADM réduites,

\[
F_2^{TT}(k_1,k_2)=-\frac{S_2^{TT}(k_1,k_2)}{D(k_1,k_2)}.
\]

À déterminer :

- ordre pseudodifférentiel ;
- régularité collinéaire après annulation du facteur résonant ;
- singularités IR/soft ;
- dépendance exacte à `q,p` ;
- compatibilité symplectique du graphe.

### OQ-018 — Secteur `K=0` / memory / charges

Traiter séparément le produit mode-conjugué `K=0`, où le TT projector usuel dégénère. Raccorder :

- contraintes Hamiltonienne/momentum ;
- variation des charges ADM/Bondi ;
- memory ;
- midpoint/common DC.

Déterminer si ce secteur est elliptique/constraint-driven ou requiert une histoire de bord.

### OQ-019 — Parent local vs reconstruction réduite nonlocale

Une reconstruction pseudodifférentielle sur phase space réduit peut-elle provenir d'un parent **local** sur une géométrie globale/two-sheet, la nonlocalité n'apparaissant qu'après résolution des contraintes/gauge ? C'est désormais une question architecturale centrale.

## P1 — Structure des contraintes

### OQ-003 — Lorentz complet sans time gauge

Refaire la compatibilité des contraintes de conjugaison avec la formulation Holst Lorentz-covariante complète et ses contraintes propres.

### OQ-004 — Dirac matrix non linéaire

Calculer la matrice de Dirac complète lorsque `D J(z)` dépend de l'état et vérifier sa non-dégénérescence dans les directions physiques.

### OQ-005 — Structure function du HDA

Identifier quelle métrique/reconstruction détermine `β^i=q^{ij}(N∂_jM-M∂_jN)` dans le parent et comment elle se projette vers les deux métriques physiques.

## P2 — Matière et énergie

### OQ-006 — Matière générique

Étendre le toy KG à Dirac, Yang–Mills, fluides et interactions internes ; vérifier Noether/Bianchi et indépendance des matières.

### OQ-007 — Hamiltonien propre/orienté

Définir les générateurs d'énergie des deux secteurs avec leurs futurs propres et vérifier les bornes classiques avec interaction gravitationnelle.

## P3 — Non-linéaire/radiatif

### OQ-008 — Common TT forcé

Raccorder coefficient par coefficient l'ADM 2PM forcé, le noyau normal-form, le midpoint exponentiel et le transported antipode.

### OQ-009 — Bondi/BMS second ordre

Fixer les frames BMS avant de comparer memory, charges et common sector.

### OQ-010 — Kerr second ordre

Vérifier la graduation `(M,J)` et les flux au second ordre avec conditions aux bords propres.

## P4 — QFT

### OQ-011 — Soft graviton

Reprendre l'universalité du graviton massless avec momenta orientés/branches et déterminer si le loophole est réel.

### OQ-012 — GNS/superselection

Déterminer si les secteurs antichrones doivent être des représentations disjointes ; vérifier vacuum stability et unitarité.

### OQ-013 — Mesure Dirac

Au non linéaire, calculer `sqrt(det Δ)` et rechercher nouveaux pôles/anomalies.

## P5 — Relation au corpus Janus

### OQ-014 — Deux équations publiées vs une équation parentale

Montrer si la seconde équation métrique Janus publiée peut être une projection/conjuguée/conséquence d'un parent unique. Sinon, documenter explicitement que notre construction est une nouvelle complétion possible.
