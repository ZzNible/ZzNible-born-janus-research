# Open questions

## P0 — Verrou central

### OQ-001 — Unique scalar constraint parent

Construire explicitement une contrainte `H_BJ[N]` en premier ordre Cartan/Holst telle que

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=V_{BJ}[\beta(N,M)]+G_{BJ}[\ldots]
\]

avec une seule structure function parentale et seulement 2 DOF gravitationnels.

**Falsificateur :** résidu non combinaison des contraintes restantes ou contrainte secondaire imposant une relation entre `psi_+` et `psi_-`.

### OQ-002 — Parent cover/fiber minimal

Construire un parent sur un two-fold cover

\[
\pi:\widetilde M\to M,
\qquad \tau^2=1,
\]

avec un unique gravitational phase space `z` et un readout bundle

\[
\mathbb G[z]=(g_+[z],g_-[z])
\]

portant un nontrivial fiber exchange/twist. Le pur deck `g_-=tau^*g_+` est insuffisant.

### OQ-003 — Cartan/Holst sans second kinetic pair

Trouver une réalisation Lorentz-covariante avec une seule paire cinétique tetrad/connection, mais deux coframe/metric readouts reconstruits du même état. Vérifier Gauss/Lorentz diagonal et scalar constraint.

### OQ-004 — Fiber reconstruction nontriviale

Déterminer la structure minimale qui complète le deck : soldering/Born/associated bundle/complex structure/boundary reconstruction, sans retomber sur un auxiliaire algébrique éliminable `g_-=c g_+`.

### OQ-005 — Pull-over géométrique exact

Développer explicitement

\[
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}
\]

au 1PM puis 2PM dans les variables Cartan/ADM et comparer aux anciennes expressions York/CMC.

## P1 — Readouts physiques

### OQ-006 — Grading bulk vs charges

Remplacer l'ancien signe SVT par une construction cohérente distinguant :

- physical bulk radiative/constrained blocks ;
- asymptotic charge grading ;
- action du deck sur la base.

Le JSG fixe `P^mu` odd et `J^{mu nu}` even, mais cela ne fixe pas un signe uniforme pour tout le vector bulk.

### OQ-007 — Full nonlinear `C,R`

Avec

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

construire `c2,r2` complets dans le physical readout hatted, sans confondre gauge embedding et physical kernel.

### OQ-008 — Common TT forcé

Raccorder le noyau normal-form pseudodifférentiel, l'ADM 2PM forcé, le midpoint exponentiel et le cover/fiber packaging, sans nouvelle solution homogène TT.

### OQ-009 — Kerr second ordre

Tester directement l'expansion Kerr sous

\[
(M,a)\to(-M,-a)
\]

et éviter les classifications naïves en monômes indépendants `(M,J)` près de `M=0`.

## P2 — Matière / symplectic structure

### OQ-010 — Matière générique

Étendre le co-dressing metric + matter à Dirac, Yang-Mills, fluides, etc. Vérifier explicitement les identités de Noether et l'indépendance cinématique des deux secteurs.

### OQ-011 — Physical `K`-dependence

Si les hatted physical readouts dépendent réellement de `K`, calculer

\[
\mathcal A_\sigma^{ij}=\frac{\delta L_{m,\sigma}}{\delta\dot q_{ij}},
\]

la symplectic correction `Omega_mix`, puis la canonicalisation Darboux et les cross-terms gravitationnels forcés.

### OQ-012 — Hamiltonien propre/orienté

Définir les générateurs d'énergie des deux secteurs avec leurs futurs propres, le parent orientation/deck et vérifier les bornes classiques.

## P3 — Boundary / zero modes

### OQ-013 — ADM/Bondi/JSG matching

Fixer comment les zero modes de `Delta^{-1}`, les charges ADM/Bondi, memory et le deck asymptotique sont raccordés au bulk readout.

### OQ-014 — Bondi/BMS second ordre

Fixer les frames BMS des deux feuilles avant de comparer charges, flux et memory.

### OQ-015 — Global two-sheet geometry

Déterminer si le fiber `Z2` vient naturellement d'un associated bundle global, d'un soldering, ou d'une donnée asymptotique/deck. Vérifier les points fixes, orientation et causal structure.

## P4 — Causalité / QFT

### OQ-016 — Eviter le retarded-action no-go

Si une reconstruction spacetime nonlocale est nécessaire, choisir entre : nonlocalité seulement spatiale, time-symmetric kernel, in-in/Schwinger-Keldysh, ou readout défini au niveau des solutions plutôt qu'inséré naïvement dans l'action.

### OQ-017 — Soft graviton oriented loophole

Construire une vraie scattering theory two-sheet orientée et tester l'universalité soft-graviton avec le deck, sans invoquer un internal negative gravitational charge.

### OQ-018 — GNS / vacuum / unitarité

Définir les représentations, le vacuum et la stabilité énergétique avant toute affirmation QFT.

## P5 — Relation au corpus Janus

### OQ-019 — Pull-over publié vs deck/frame map

Comparer précisément les pull-over maps publiés par Petit/Souriau/collaborateurs avec

\[
\Phi_- = \rho_-^{-1}\tau_*\rho_+.
\]

Ne pas appeler cette identification `SOURCE_JANUS` tant qu'elle n'est pas vérifiée dans les équations publiées.

### OQ-020 — Deux équations publiées vs une parentale

Montrer si les deux équations métriques Janus publiées peuvent être projections/reconstructions d'un parent unique. Sinon documenter explicitement que la présente construction est une nouvelle completion candidate.

## Questions résolues négativement / historique

- deux EH/GR indépendants : `REFUTED` ;
- metric-only local naturel : `REFUTED` ;
- topology/double-cover seul : `REFUTED` ;
- common hyperbolique local par multiplicateur : `REFUTED` ;
- mean-connection midpoint : `REFUTED` ;
- common finite-jet local : `REFUTED` ;
- stationary dressed antichrony sur le parent phase space : `REFUTED` ;
- full linear antipode sur gauge directions : `REFUTED` ;
- metric-only Lorentz-covariant radiative projector on-shell : `REFUTED` ;
- internal opposite Diff charge `xi->-xi` : `REFUTED` ;
- pure deck `g_-=tau^*g_+` comme completion complète : `REFUTED` ;
- retarded readout + ordinary action + purely retarded backreaction : `REFUTED` ;
- bare ADM symplectic form pour physical K-dependent readout : `REFUTED`.
