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

La stationary phase-space antichrony est maintenant réfutée dans le hard sector. Construire directement deux reconstructions

\[
\mathscr E_+,\mathscr E_-:\mathcal P_{parent}\to\mathrm{Met}
\]

sur un seul phase space, sans `E_-=E_+∘R` pour une symétrie stationnaire.

Voies encore ouvertes :

- reconstruction pseudodifférentielle/nonlocale sur tranche après réduction ;
- reconstruction elliptique ;
- reconstruction de bord/scattering ;
- structure globale/two-sheet ;
- secteur topologique/dégénéré sans DOF local.

### OQ-020 — Linear grading operator complet

Construire le projector/character operator

\[
J_1=I-2P_-
\]

sur la décomposition linéaire complète `gauge ⊕ JSG-odd ⊕ JSG-even`.

Il doit couvrir :

1. TT radiatif ;
2. scalar/Newtonian/Bardeen ;
3. vector/stationary angular momentum ;
4. charges ADM/Bondi ;
5. gauge directions.

Contraintes :

- `P_-` annule les gauge directions ;
- Newtonian potential / mass charge odd ;
- angular momentum JSG-even ;
- radiative benchmark cohérent avec la convention choisie.

### OQ-021 — Full nonlinear gauge completion de `R[z]`

Avec

\[
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

la covariance impose

\[
r_1'=r_1,
\qquad
r_2'=r_2+2\mathcal L_{\xi_1}r_1.
\]

Construire `r2` complet (TT + scalar + longitudinal + gauge completion) et le common `c2` correspondant, sans nouvelle donnée homogène.

### OQ-022 — Fiber Z2 vs global two-sheet geometry

Le sheet exchange agit maintenant sur le fiber des reconstructions, pas nécessairement sur le parent phase space. Déterminer si ce fiber `Z2` provient naturellement :

- d'un associated bundle / double cover ;
- d'une structure Born/soldering globale ;
- d'une donnée asymptotique/deck ;
- ou seulement d'un bookkeeping des deux readouts.

## P1 — Structure des contraintes

### OQ-003 — Lorentz complet sans time gauge

Refaire la compatibilité du one-phase-space/two-reconstruction parent avec une formulation Holst Lorentz-covariante complète.

### OQ-004 — Dirac matrix non linéaire

Si une représentation auxiliaire doublée est utilisée, calculer la matrice de Dirac complète lorsque les contraintes de non-indépendance dépendent de l'état et vérifier sa non-dégénérescence dans les directions physiques.

### OQ-005 — Structure function du HDA

Identifier quelle métrique/reconstruction détermine

\[
\beta^i=q^{ij}(N\partial_jM-M\partial_jN)
\]

dans le parent et comment les lapse/shift sont pullback vers les deux branches.

### OQ-015 — Algebroid morphism lapse/shift

Construire explicitement

\[
\Phi_{\pm,z}:(N,N^i)\mapsto(N_\pm,N_\pm^i)
\]

et vérifier

\[
\Phi([u,v]_P)=[\Phi u,\Phi v]_\pm+(R_u\Phi)v-(R_v\Phi)u
\]

au premier ordre non trivial.

## P2 — Matière et énergie

### OQ-006 — Matière générique

Étendre le toy KG à Dirac, Yang–Mills, fluides et interactions internes ; vérifier Noether/Bianchi et indépendance des matières.

### OQ-007 — Hamiltonien propre/orienté

Définir les générateurs d'énergie des deux secteurs avec leurs futurs propres et vérifier les bornes classiques avec interaction gravitationnelle.

## P3 — Non-linéaire/radiatif

### OQ-008 — Common TT forcé

Raccorder coefficient par coefficient l'ADM 2PM forcé, le noyau normal-form, le midpoint exponentiel et les nouveaux jets indépendants `B_±,C_±,...`.

### OQ-017 — Noyau normal-form/pseudodifférentiel `F2`

Le TT radiatif nonzero-momentum est compris comme benchmark pseudodifférentiel d'ordre zéro. Reste à l'insérer dans la full tensorial reconstruction et à analyser soft/IR.

### OQ-018 — Secteur `K=0` / memory / charges

Traiter séparément le produit mode-conjugué `K=0` : contraintes Hamiltonienne/momentum, charges ADM/Bondi, memory et midpoint/common DC.

### OQ-009 — Bondi/BMS second ordre

Fixer les frames BMS avant de comparer memory, charges et relative/common reconstruction.

### OQ-010 — Kerr second ordre

Vérifier la graduation `(M,J)` et les flux au second ordre avec conditions aux bords propres.

## P4 — QFT

### OQ-011 — Soft graviton

Reprendre l'universalité du graviton massless avec le **fiber grading** plutôt qu'une stationary parent symmetry. Déterminer si le loophole orienté/superselection reste réel.

### OQ-012 — GNS/superselection

Déterminer si les secteurs matière antichrones doivent être des représentations disjointes ; vérifier vacuum stability et unitarité.

### OQ-013 — Mesure Dirac

Si une réduction second-class auxiliaire est utilisée, calculer `sqrt(det Δ)` au non linéaire.

## P5 — Relation au corpus Janus

### OQ-014 — Deux équations publiées vs une équation parentale

Montrer si la seconde équation métrique Janus publiée peut être une projection/reconstruction/conséquence d'un parent unique. Sinon, documenter explicitement que notre construction est une nouvelle complétion possible.

## Questions résolues négativement / historique

- Common hyperbolique local par multiplicateur ordinaire : `REFUTED`.
- Midpoint mean-connection : `REFUTED`.
- Graphe common finite-jet local : `REFUTED`.
- Stationary dressed antichrony sur le parent phase space : `REFUTED` dans le hard sector à 4PM/quintique.
