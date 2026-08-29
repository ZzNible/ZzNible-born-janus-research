# Open questions

## P0 — Verrou central classique

### OQ-001 — Unique scalar constraint parent

Construire explicitement une contrainte `H_BJ[N]` en premier ordre Cartan/Holst telle que

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=V_{BJ}[\beta(N,M)]+G_{BJ}[\ldots]
\]

avec une seule structure function parentale et seulement 2 DOF gravitationnels.

**Falsificateur :** résidu physique non combinaison des contraintes restantes, ou contrainte secondaire imposant une relation entre `psi_+` et `psi_-`.

### OQ-002 — Scalar bracket avec deux readouts

Partir d'un seul parent GR/Holst et écrire

\[
H_{BJ}[N]=H_G[N]+H_+\big[\Phi_+(N)\big]+H_-\big[\Phi_-(N)\big]+H_{mix}[N]
\]

avec `Phi_sigma` le descriptor pull-over induit par les readouts. Déterminer le terme minimal `H_mix` forcé par la dépendance phase-space des readouts et tester explicitement le bracket `H-H` au premier ordre non linéaire.

**Mise à jour 2026-08-29 :** le benchmark pure-gravity TT montre que la reconstruction corrigée `q_±=delta±epsilon h+epsilon^2c` passe la contrainte scalaire à 2PM; cette contrainte ne fixe que la projection scalaire de `c`. Le prochain test discriminant doit donc inclure la matière, le pull-over état-dépendant et la correction symplectique/Legendre.

### OQ-003 — Parent cover/fiber minimal

Construire un parent sur un two-fold cover

\[
\pi:\widetilde M\to M,\qquad \tau^2=1,
\]

avec un unique gravitational phase space `z` et un readout bundle

\[
\mathbb G[z]=(g_+[z],g_-[z])
\]

portant un nontrivial fiber exchange/twist. Le pur deck est insuffisant.

### OQ-004 — Cartan/Holst sans second kinetic pair

Trouver une réalisation Lorentz-covariante avec une seule paire cinétique tetrad/connection, deux coframe/metric readouts reconstruits du même état, Gauss/Lorentz diagonal et une seule scalar constraint.

### OQ-005 — Pull-over géométrique exact

Développer explicitement

\[
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}
\]

au 1PM puis 2PM dans les variables Cartan/ADM et comparer aux anciennes expressions York/CMC.

### OQ-020 — Matter-coupled normal generator

Sur un benchmark compact-support avec deux scalaires KG indépendants et un seul parent gravitationnel, calculer

\[
\alpha_N=\iota_{X_N^{diag}}\Omega_{BJ}
\]

à l'ordre minimal où les quatre effets coexistent :

1. source chain-rule `T_+-T_-` sur le tangent physique odd ;
2. descriptor pull-over `Phi_-` état-dépendant ;
3. dépendance `K`/momentum des physical readouts ;
4. `Omega_mix` et `H_mix` issus du Legendre transform.

Tester d'abord `delta alpha_N=0`; seulement si ce test passe, calculer `\{H[N],H[M]\}`. C'est désormais le falsificateur P0 prioritaire.

## P1 — Readouts physiques

### OQ-006 — Full nonlinear `C,R`

Construire `c2,r2` complets dans le physical readout hatted et raccorder : ADM constraints, TT forced pseudodifferential kernel, Bondi common/even sector et boundary zero modes.

**Mise à jour :** décomposer explicitement le Hessien common en

\[
B=B_{constrained}+B_{TT}+B_{gauge/soft}.
\]

Le scalar constraint fixe `B_constrained`; `B_TT` doit venir de l'évolution/invariant graph; les zero modes demandent les données de bord/charges.

### OQ-007 — Common TT forcé

Raccorder le noyau normal-form pseudodifférentiel, l'ADM 2PM forcé, le midpoint exponentiel et le cover/fiber packaging, sans nouvelle solution homogène TT.

### OQ-008 — Grading bulk / gauge / charges

Construire un opérateur de grading cohérent distinguant :

- gauge directions : even ;
- hard physical radiative tangent : odd ;
- soft Goldstone/memory : even dans le fold BMS standard ;
- asymptotic Poincare charges : `P` odd, `J` even après orientation de feuille.

Ne pas chercher un signe scalaire global.

### OQ-009 — Kerr second ordre

Tester directement l'expansion Kerr sous

\[
(M,a)\to(-M,-a)
\]

et comparer avec le pattern common/relative perturbatif.

## P2 — Matière / structure symplectique

### OQ-010 — Matière générique

Étendre le co-dressing metric + matter à Dirac, Yang-Mills, fluides, etc. Vérifier explicitement les identités de Noether et l'indépendance cinématique des deux secteurs.

### OQ-011 — Physical `K`-dependence

Si les hatted readouts dépendent de `K`, calculer

\[
\mathcal A_\sigma^{ij}=\frac{\delta L_{m,\sigma}}{\delta\dot q_{ij}},
\]

la correction symplectique, puis la canonicalisation et les cross-terms gravitationnels forcés. Ce calcul doit être intégré au test scalar-scalar plutôt que traité séparément.

### OQ-012 — Hamiltonien propre/orienté classique

Définir les générateurs d'énergie des deux secteurs avec leurs futurs propres, le parent orientation/deck et vérifier les bornes classiques au-delà du quadratique.

## P3 — Boundary / zero modes

### OQ-013 — ADM/Bondi/JSG matching

Fixer comment zero modes de `Delta^{-1}`, charges ADM/Bondi, memory et deck asymptotique se raccordent au bulk readout.

Le benchmark TT `H=A cos(kz)` produit explicitement une source DC dans la contrainte scalaire 2PM, tandis que le mode `2k` est inversible localement. Utiliser ce cas comme test simple du raccord bulk/zero-mode.

### OQ-014 — Full BMS soft sector

Le hard fold anti-symplectique passe, mais le soft block a un signe canonique différent. Déterminer si cette structure est seulement un readout noncanonique du parent BMS, ou si une vraie structure de bord supplémentaire est nécessaire.

### OQ-015 — Global two-sheet geometry

Déterminer si le fiber `Z2` vient naturellement d'un associated bundle global, d'un soldering, ou d'une donnée asymptotique/deck. Vérifier points fixes, orientation et causal structure.

## P4 — QFT — PAUSE jusqu'à fermeture classique

Les classes standards suivantes sont fermées sous les hypothèses testées : common Fock backward-energy, manual opposite spin-2 coupling, ordinary ket-bra/CTP quantization du readout odd, minimal state/channel process, hidden smooth finite Stinespring edge.

### OQ-016 — Quantum boundary structure nonstandard

Seulement si le parent classique ferme : déterminer si un vrai boundary/edge DOF, un process-matrix/two-time framework ou une autre structure nonstandard peut préserver positivité, composition et le chain-rule classique. `CONJECTURE`.

### OQ-017 — GNS / vacuum / unitarité

Seulement après OQ-001 : définir une représentation quantique où le JSG grading est un oriented charge/readout et non le spectre backward-energy d'un common Hamiltonian.

## P5 — Relation au corpus Janus

### OQ-018 — Pull-over publié vs deck/frame map

Comparer précisément les pull-over maps publiés par Petit/Souriau/collaborateurs avec

\[
\Phi_- = \rho_-^{-1}\tau_*\rho_+.
\]

Ne pas appeler cette identification `SOURCE_JANUS` tant qu'elle n'est pas vérifiée dans les équations publiées.

### OQ-019 — Deux équations publiées vs une parentale

Montrer si les deux équations métriques Janus publiées peuvent être projections/reconstructions d'un parent unique. Sinon documenter explicitement que la présente construction est une nouvelle completion candidate.

**Mise à jour 2026-08-29 :** l'exacte Eq.(14) de 2015, prise comme loi non linéaire, s'intègre en `g_+^{-1}+g_-^{-1}=Q0`, échoue à être une feuille background-free Diff-invariante et échoue avec deux contraintes scalaires Einstein de vide sur un benchmark TT à 2PM. Ne plus traiter Eq.(14) exacte comme candidat fondamental all-order.

## Questions résolues négativement / historique

- deux EH/GR indépendants : `REFUTED` ;
- metric-only local naturel : `REFUTED` ;
- topology/double-cover seul : `REFUTED` ;
- common hyperbolique local par multiplicateur : `REFUTED` ;
- mean-connection midpoint : `REFUTED` ;
- common finite-jet local : `REFUTED` ;
- stationary dressed antichrony sur le parent phase space : `REFUTED` ;
- full linear antipode sur gauge directions : `REFUTED` ;
- exact Eq.(14) leaf comme relation background-free Diff-invariante : `REFUTED` ;
- exact Eq.(14) + deux vacuum Einstein scalar constraints : `REFUTED` ;
- metric-only Lorentz-covariant radiative projector on-shell : `REFUTED` ;
- internal opposite Diff charge : `REFUTED` ;
- pure deck comme completion complète : `REFUTED` ;
- normal/configuration finite-local rescue du common 2PM : `REFUTED` ;
- scalar global fiber character : `REFUTED` ;
- universal odd full-history BMS shear : `REFUTED` ;
- globally canonical PT/JSG map sur minimal extended BMS : `REFUTED` ;
- uniform odd grading de toutes les supertranslations : `REFUTED` ;
- standard common-time quantum Janus à backward-energy kets : `REFUTED` ;
- ordinary CTP/ket-bra quantization du readout odd : `REFUTED` ;
- minimal positive state/channel process : `REFUTED` ;
- hidden smooth finite Stinespring edge repair : `REFUTED`.
