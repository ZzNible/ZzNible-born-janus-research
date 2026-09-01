# Open questions

## P0 — Frontière classique actuelle

### OQ-001 — Full tensor neutral-pair spectrum

Pour une configuration KG compacte avec

\[
\boxed{j_+=j_-=j}
\]

après identification de feuille/frame, construire

\[
C=G_Sj
\]

et le reduced hard graviton Hessian

\[
\boxed{
P_{neutral}
=P_{GR}[\eta-2C]+U_++U_-+O(j^2).
}
\]

Tester :

- strong/normally hyperbolic principal symbol tant que `eta-2C` reste Lorentzien;
- absence ou présence d'un physical zero-boundary TT mode;
- static/low-frequency Lichnerowicz/Birman-Schwinger threshold.

**Falsificateur majeur :** un mode TT physique non nul avec zéro Moller boundary datum à amplitude matière arbitrairement faible.

### OQ-002 — Two-boundary nonlinear existence/uniqueness

Définir rigoureusement le nonlinear boundary/scattering problem pour

\[
S_{BJ}=S_G+S_m^+[g,\psi_+]+S_m^-[\widehat J[g],\psi_-]
\]

avec

\[
\widehat J=W_AR_0W_R^{-1}.
\]

Montrer qu'un unique hard asymptotic gravitational datum plus les deux independent matter data déterminent une unique history modulo Diff.

**Falsificateur :** bifurcation/nonuniqueness physique à faible champ ou nécessité d'une nouvelle donnée gravitationnelle indépendante.

### OQ-003 — Soft/Coulomb/BMS gluing

Étendre le hard Moller deck à :

- ADM/Bondi four-momentum;
- angular momentum;
- Coulomb/zero modes;
- Goldstone soft variables;
- memory/news.

Respecter le grading déjà établi : hard physical radiative odd, gauge even, translations/Poincare `P` odd et `J` even, sans imposer un caractère symplectique uniforme au full BMS phase space.

**Falsificateur :** impossibilité de définir une boundary grading/naturality compatible avec les charges et le Moller residual transport sans ajouter une nouvelle paire physique.

### OQ-004 — Covariant Moller quotient beyond fixed gauge

Le hard perturbative theorem donne

\[
\boxed{
\bar E\circ\bar J=\Gamma_E\circ\bar E
}
\]

et, sous local boundary uniqueness, sélectionne `J` modulo Diff.

Construire cette structure directement sur un covariant Peierls/BV/covariant-phase-space quotient plutôt que par choix d'un hyperbolic gauge particulier.

**Question précise :** les Moller maps de deux gauges admissibles donnent-elles le même quotient readout sur le domaine hard+soft complet ?

### OQ-005 — Cauchy versus intrinsically two-boundary

`PROVED_HERE` : une ordinary real single-history quadratic variation symétrise `G_R` en

\[
G_S=\frac12(G_R+G_A).
\]

Déterminer si le candidate peut être reformulé comme ordinary causal initial-value theory sans nouvelle variable physique, ou s'il doit être accepté comme intrinsèquement two-boundary/time-symmetric.

**Falsificateur pour une Cauchy reformulation minimale :** toute localisation first-order exige une nouvelle paire physique ou une future-boundary datum indépendante.

### OQ-006 — Full KG Ward benchmark

Le formal parent Noether identity est assuré si le quotient deck est Diff-equivariant. Faire néanmoins le component benchmark :

- explicit `U_sigma` pour KG minimal;
- induced first gravitational correction to `phi_sigma`;
- connection variation in `nabla_mu T^{mu nu}`;
- mixed `+/-` terms through first nonlinear order.

Ne pas tester `U_sigma` isolément : la Ward identity lie seagull, KG response et connection variation.

### OQ-007 — Neutral but propagation-active prediction

Dans le frozen hard benchmark,

\[
\bar h_1=-G_S(j_+-j_-)
\]

alors que

\[
\delta P_{grav}
=-B(G_S(j_++j_-),\cdot)+O(j^2).
\]

Pour `j_+=j_-`, background linear response nulle mais graviton propagation modifiée.

Déterminer si cet effet survit après :

- full KG Ward completion;
- Coulomb/soft inclusion;
- stationary limit;
- gauge-invariant observable extraction.

S'il survit, rechercher un observable de phase delay/lensing/scattering gravitationnel. Ceci est une prediction de la completion candidate, pas `SOURCE_JANUS`.

## P1 — Relation au corpus Janus et benchmarks géométriques

### OQ-008 — Schwarzschild/Kerr via Moller/stationary deck

Construire l'analogue stationary/Coulomb du Moller residual deck et tester si le même objet donne

\[
M\to-M
\]

pour Schwarzschild et

\[
(M,a)\to(-M,-a),\qquad J=Ma\to J
\]

pour Kerr.

Ne pas définir des prescriptions ad hoc famille par famille.

### OQ-009 — Published Janus two equations versus one parent equation

Comparer équation par équation le corpus Janus avec la présente architecture.

La completion actuelle impose une seule parent Euler equation; la relation minus est une reconstruction/residual-intertwining identity, pas une deuxième Euler-Lagrange equation indépendante.

Déterminer dans quelles sous-variétés les deux readouts satisfont simultanément les equations publiées. Sinon documenter précisément le changement d'hypothèse.

### OQ-010 — Cosmologie re-dérivée

Re-dériver FLRW depuis la Moller/two-boundary one-parent architecture. Ne pas importer les deux ODE Janus publiées comme deux equations fondamentales.

Questions :

- le branch homogeneous possède-t-il une well-defined two-boundary prescription ?
- le zero mode cosmologique peut-il être traité sans l'inverse hard `G_S` ?
- l'opposite acceleration est-elle reproduite ou faut-il modifier une hypothèse ?

### OQ-011 — Pull-over publié versus quotient/frame transport

Comparer les pull-over maps publiés par Petit/Souriau/collaborateurs avec le transport de Diff/frame nécessaire au quotient Moller deck.

Ne pas appeler l'identification `SOURCE_JANUS` avant vérification primaire.

## P2 — Stabilité classique

### OQ-012 — Finite-amplitude spectral threshold

Pour backgrounds compact-support contrôlés, étudier

\[
P=P_0+K
\]

avec le boundary prescription Moller. Le criterion physique est un nonzero zero-boundary mode.

Le scalar square-well proxy donne le premier threshold

\[
V_0R^2=\frac{\pi^2}{4}.
\]

Ce résultat est seulement un proxy. Construire le vrai tensor/Lichnerowicz analogue.

### OQ-013 — Hamiltonian/energy interpretation

La théorie est time-nonlocal/two-boundary. Définir ce que signifie stabilité classique :

- positivity/local energy of hard perturbations;
- conserved scattering symplectic form;
- absence of exponentially growing boundary-value modes;
- role of own-time orientations/JSG charges.

Ne pas utiliser sans preuve le Hamiltonian one-slice standard pour juger la branche history-dependent.

### OQ-014 — Strong-field branch

Si le perturbative spectral test passe, étudier :

- stationary compact sources;
- Schwarzschild/Kerr neighborhoods;
- possible caustics/noninvertibility of `W_R/W_A`;
- failure of local Moller uniqueness.

## P3 — Matter generality

### OQ-015 — Dirac/Yang-Mills/fluides

Étendre les source, Hessian et Ward tests à d'autres matières. Vérifier que la sector independence fondamentale est préservée et que les induced cross interactions restent purement gravitationnelles.

### OQ-016 — Matter-sector stability

Le deck agit sur la métrique lue par la matière minus, pas comme wrong-sign kinetic matter term. Vérifier néanmoins le spectrum des fluctuations matière sur les reconstructed backgrounds et les potential parametric/two-boundary instabilities.

## P4 — Historical same-slice branch

Les questions suivantes ne sont plus P0 mais restent documentées pour préciser le no-go minimal :

- configuration-only relational `F_X[q]`;
- normal-equivariance defect;
- Maurer-Cartan/HDA curvature;
- Cartan/Holst scalar closure;
- inverse/dynamic soldering selection.

Les classes testées ont échoué sous des hypothèses successivement précisées : fixed positive soldering, pure-metric scale-free horizontal connection, forced `K` continuation + regular pure-gravity Dirac auxiliary, regular zero-DOF auxiliary under strict matter independence, pure-gauge embedding as same-slice rescue.

Ne pas rouvrir ces sous-classes sans modifier explicitement une hypothèse du no-go concerné.

## P5 — QFT — PAUSE jusqu'à fermeture classique

Les no-go standards déjà enregistrés restent valables sous leurs hypothèses : backward-common-energy Fock, manual opposite spin-2 coupling, ordinary ket-bra/CTP, minimal state/channel process, hidden smooth finite Stinespring repair.

### OQ-017 — Quantum boundary structure

Seulement si la classical two-boundary branch passe P0/P2 : construire une quantification adaptée au scattering/boundary structure plutôt que forcer un common-time Fock interpretation.

### OQ-018 — Soft graviton / positivity / unitarity

Tester alors la completion contre soft-graviton universality, positivity, vacuum stability, composition et BMS charges dans son propre boundary framework.

## Questions résolues négativement / historique récent

- deux EH/GR indépendants : `REFUTED` ;
- metric-only local natural map : `REFUTED` ;
- pure topology/double-cover alone : `REFUTED` ;
- exact Eq.(14) + two generic vacuum Einstein equations : `REFUTED` ;
- universal gravity-only intrinsic clock with arbitrary KG matter : `REFUTED` ;
- bare separable two-matter same-slice scalar with momentum-nonlocal common readout : `REFUTED` ;
- regular pure-gravity auxiliary Dirac repair of that class : `REFUTED` ;
- fixed/pure-gauge inverse soldering as generic normal-natural deck : `REFUTED` ;
- free dynamic soldering existence as completion selection : `REFUTED` ;
- pure-gauge parametrized embedding as rescue of an instantaneous obstruction after gauge fixing : `REFUTED` under the tested assumptions ;
- Diff-equivariance alone as unique selector of the Moller off-shell extension : `REFUTED` ;
- ordinary purely retarded real single-history variational kernel : `REFUTED`.
