# Open questions

## P0 — Verrou central classique

### OQ-001 — Configuration-only relational readout

Construire explicitement un readout physique

\[
\boxed{q_-=F_X[q_+]}
\]

avec `X` relationnel/embedding/nonlocal, tel que :

\[
D_PF_X=0,
\]

\[
P_{phys}DF_XP_{phys}=-I
\]

au background commun, tandis que sur les directions de jauge

\[
DF_X[\mathcal L_\xi q]
=\mathcal L_{\tau_*\xi}F_X(q).
\]

**Falsificateur :** impossibilité de satisfaire simultanément physical-odd, gauge-even et `D_PF_X=0` sans nouvelle donnée physique.

### OQ-002 — Normal-equivariance

Pour un candidat `F_X`, calculer le défaut de normal transport

\[
\boxed{
\mathfrak E_{-,N}
=D F_X[X_N]
-\mathcal L_{\rho_-(\Phi_-N)}F_X(q)
-\lambda_{-,N}\cdot F_X(q).
}
\]

Tester son physical compact-support projection.

**Falsificateur :** composante physique non absorbable par Gauss/Diff/bord.

### OQ-003 — Maurer-Cartan / HDA curvature

Construire le candidate normal reaction `Khat_N[F_X]` sans supposer qu'un deck intégré existe déjà et tester

\[
\boxed{
\widehat{\mathfrak F}_{N,M}
=\delta_N\widehat K_M
-\delta_M\widehat K_N
+\{\widehat K_N,\widehat K_M\}
-\widehat K_\beta.
}
\]

Le test décisif est

\[
\boxed{P_{phys}\widehat{\mathfrak F}_{N,M}=0}
\]

pour tous lapses compact-support.

### OQ-004 — Une seule scalar constraint parentale

Si OQ-001..003 passent, construire explicitement la scalar constraint `H_BJ[N]` en Cartan/Holst avec une seule structure function parentale et exactement 2 DOF gravitationnels.

**Falsificateur :** résidu physique non combinaison des contraintes restantes ou contrainte secondaire reliant `psi_+` et `psi_-`.

### OQ-005 — Origine de la structure relationnelle `X`

Déterminer si `X` vient d'un parametrized embedding pure-gauge, d'un associated Born/deck bundle, d'une donnée de bord ou d'une autre structure sans paire gravitationnelle propagative supplémentaire.

Un simple fixed/pure-gauge positive soldering state-independent est maintenant `REFUTED` comme generic normal-natural deck.

### OQ-006 — Soldering comme représentation, pas comme loi

Si

\[
F_X(q)=s_X(q)q^{-1}s_X(q),
\]

ne pas considérer l'existence de `s_X` comme résultat dynamique : pour tout couple positif `(q,qbar)`, `s=q#qbar` existe. Il faut dériver une loi indépendante sélectionnant `F_X` ou `s_X`.

### OQ-007 — Cosmologie dans la branche one-parent

Re-dériver FLRW depuis le parent unique et le readout composite. Ne pas importer les deux ODE Janus publiées comme deux equations fondamentales.

Questions précises :

- existe-t-il un `F_X` homogeneous/configuration-only qui reproduit une sous-famille Janus non triviale ?
- quels observables cosmologiques survivent si `g_-` n'obéit pas génériquement à une seconde Einstein equation ?
- peut-on retrouver l'opposite acceleration sans `s(t)` libre/non-prédictif ?

### OQ-008 — Benchmark stationary submanifolds

Déterminer si Schwarzschild `M->-M` et Kerr `(M,a)->(-M,-a)` peuvent être réalisés par le **même** `F_X` qui passe OQ-001..003, et non par des prescriptions séparées famille par famille.

## P1 — Matière / source / symplectic structure

### OQ-009 — Matières autres que KG

Étendre le stress-polarization et le readout closure test à Dirac, Yang-Mills et fluides. Vérifier si le full symmetric-stress span utilisé dans les no-go KG reste disponible ou doit être reformulé.

### OQ-010 — Configuration-only robustness

Vérifier que le readout candidate reste réellement `D_PF_X=0` après passage aux variables first-order Holst, gauge fixing et réduction des contraintes. Une dépendance cachée à `K`/connection réactive le mixed two-matter obstruction.

### OQ-011 — Exact nonlinear source intertwiner

Pour le `F_X` retenu, vérifier l'identité matière-indépendante nécessaire

\[
DR_i\frac{\partial X_g}{\partial m_+}[\delta m]
=-\frac{\partial X_g}{\partial m_-}[R_i z;\Theta\delta m]
\]

pour variations matière arbitraires.

### OQ-012 — Hamiltoniens propres/orientés

Définir les générateurs d'énergie des deux secteurs avec leurs futurs propres, le parent orientation/deck et vérifier stabilité classique au-delà du quadratique.

## P2 — Global / boundary / charges

### OQ-013 — ADM/Bondi/JSG matching

Raccorder le readout hard configuration-only aux zero modes, charges ADM/Bondi et memory sans réintroduire un uniform symplectic grading déjà réfuté.

### OQ-014 — Full BMS soft sector

Déterminer si la structure hard anti-Poisson / soft Poisson est uniquement un readout noncanonique du parent BMS ou exige une structure de bord supplémentaire.

### OQ-015 — Global two-sheet geometry

Construire le bundle global associé au deck et vérifier points fixes, orientation, causal structure et raccord du fiber twist avec le `F_X` local.

## P3 — Relation au corpus Janus

### OQ-016 — Deux équations publiées vs une parentale

Documenter précisément le changement d'hypothèse : le corpus Janus publié écrit deux equations métriques; la branche actuelle n'en garde qu'une comme equation fondamentale générique.

Chercher si les deux equations publiées peuvent réapparaître comme projections/reconstructions sur certaines sous-variétés de solutions. Sinon l'indiquer explicitement comme nouvelle completion.

### OQ-017 — Pull-over publié vs deck/frame map

Comparer les pull-over publiés à

\[
\Phi_- = \rho_-^{-1}\tau_*\rho_+.
\]

Ne pas appeler cette identification `SOURCE_JANUS` avant vérification equation par equation.

### OQ-018 — Exact benchmarks publiés

Séparer soigneusement :

- exact Schwarzschild/Kerr pairs réellement supportés par sources;
- constructions que nous définissons comme benchmark submanifolds;
- FLRW published dynamics qui n'est pas automatiquement conservée dans la branche one-parent.

## P4 — QFT — PAUSE jusqu'à fermeture classique

Les classes standards déjà fermées restent fermées sous leurs hypothèses : common-time backward-energy Fock, manual opposite spin-2 coupling, ordinary ket-bra/CTP, minimal state/channel process, hidden smooth finite Stinespring repair.

### OQ-019 — Quantum boundary structure nonstandard

Seulement si le parent classique ferme : déterminer si une structure process/two-boundary nonstandard peut préserver positivité, composition et le chain-rule classique.

### OQ-020 — GNS / vacuum / unitarité

Seulement après fermeture de la scalar parentale : construire une représentation où le JSG grading est un oriented charge/readout plutôt qu'un backward-energy spectrum.

## Questions résolues négativement / historique récent

- exact Eq.(14) + deux generic vacuum Einstein scalar constraints : `REFUTED` ;
- universal gravity-only York/CMC unit clock avec matière KG arbitraire : `REFUTED` ;
- bare separable two-matter scalar avec common momentum-nonlocal Einstein readout : `REFUTED` ;
- regular pure-gravity auxiliary Dirac repair de cette classe : `REFUTED` ;
- fixed homogeneous inverse soldering comme generic published FLRW dynamics : `REFUTED` ;
- state-independent/pure-gauge positive inverse-soldering transport comme generic normal-natural GR deck : `REFUTED` ;
- arbitrary dynamic soldering existence comme sélection dynamique : `REFUTED`.
