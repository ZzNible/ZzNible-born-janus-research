# Complétion mathématique du modèle Janus : synthèse de la passe de décembre 2026

Branche `research/static-reciprocity` (non fusionnée). Passe externe du 8 au 14 décembre 2026.
Ce document rassemble les résultats des huit notes de la branche pour un lecteur qui ne les a pas suivies.
Chaque énoncé porte son identifiant (`BJ-C…` pour un résultat, `NG-…` pour une impossibilité) et son statut ;
la table de la section 11 renvoie aux notes et aux scripts.

Version anglaise : `docs/SYNTHESIS_2026-12_external_pass.md`.

**Avertissement.** Ce travail a été produit avec l'aide d'IA (les notes antérieures du dépôt avec OpenAI
Codex, cette passe avec Claude). Il n'a pas été relu par des pairs. Il est indépendant de J.-P. Petit et
de ses collaborateurs, et n'est pas approuvé par eux.

Statuts : `PROVED_HERE` (démontré ici et vérifié par calcul formel), `KNOWN_THEOREM` (résultat classique),
`SOURCE_JANUS` (énoncé d'un article du programme Janus, tel que lu), `CONJECTURE`, `OPEN`.

---

## 1. En une page

Le modèle Janus de J.-P. Petit décrit deux populations de matière, de masses opposées, qui n'interagissent que
par la gravitation : les semblables s'attirent, les contraires se repoussent. Ses équations de champ couplées
contiennent un « tenseur d'interaction » dont la forme générale n'est pas connue ; l'article publié fin
novembre 2026 le déclare problème ouvert. La question traitée ici est : que peut être, et que ne peut pas
être, une version mathématiquement cohérente de ces équations ?

Résultats principaux, en langage courant (Alice et Chloé vivent sur notre feuillet, Bob sur l'autre) :

1. **Pour des corps immobiles, il existe une règle exacte et locale.** La métrique de l'autre feuillet se
   déduit de la nôtre par une opération simple (la réciprocité de Buchdahl). Elle donne le tenseur
   d'interaction exact dans ce secteur, avec le signe de pression que Petit avait choisi, un terme
   supplémentaire `6p` dans l'entrée d'énergie et un facteur qui est exactement le rapport des déterminants.
2. **Ce signe de pression est imposé.** Si une barre tient Alice et Chloé écartées, l'autre feuillet doit
   voir cette barre avec le même signe, parce que la force entre deux corps dépend du produit de leurs
   masses, qui ne change pas quand les deux changent de signe.
3. **Cette règle ne s'étend ni au mouvement ni à la rotation.** Elle n'est pas compatible avec la relativité
   restreinte hors du cas immobile, et aucune règle locale du même type n'existe pour une source en rotation.
4. **En chute libre, aucun tenseur construit sur la matière ne convient.** Il manque deux fois la force, et ce
   manque doit se trouver dans le vide entre les corps. L'objet cherché est une tension du champ de gravité,
   pas un tenseur de matière.
5. **Des solutions exactes avec les deux types de masse existent.** La loi de forces de Janus y est exacte.
   Deux masses `m` de notre feuillet et une masse `m/4` de l'autre, placée au milieu, sont en équilibre sans
   aucun support.
6. **Les « deux feuillets » existent déjà dans la relativité générale pour un astre en rotation idéal.** Le
   second feuillet est la même solution lue en un point miroir. Mais pour un astre fait de matière ordinaire,
   le passage entre feuillets est toujours enfoui dans la matière et n'existe pas.
7. **La masse négative ne peut pas remplacer la matière noire** (section 14). Quoi que le feuillet de Bob place
   autour d'une galaxie, la masse qu'Alice déduit des mouvements des étoiles et du gaz vaut au plus la masse
   visible quand elle fait la moyenne sur les directions, et au plus trois fois celle-ci pour toute population
   qui reste liée ; un disque ne peut être tiré plus fort dans son plan qu'en étant poussé hors de celui-ci. La
   Voie lactée et les amas de galaxies demandent de 3,3 à 10 fois. Le propre ajustement de l'expansion par Petit
   laisse beaucoup trop peu de masse négative pour y changer quoi que ce soit.
8. **La loi d'expansion publiée de Janus ne colle pas aux données actuelles** (section 15). Elle fait accélérer
   l'expansion à toutes les époques, plus fort dans le passé. Les supernovae récentes préfèrent le modèle
   standard, et les distances mesurées par DESI excluent la loi sans appel : sans aucun modèle, elles montrent que
   l'expansion freinait quand l'univers était deux à trois fois plus petit.
9. **Aucune variante avec les seuls baryons ne fait mieux** (section 16). Dans les équations publiées, le signe de
   l'accélération est verrouillé, quoi que fasse le feuillet de Bob, et les données montrent qu'il a changé. La
   matière de Bob peut freiner l'expansion d'Alice de 4 % au plus entre les deux époques où DESI mesure 19 %, et
   aucun mélange de fluides ordinaires de son côté ne peut d'abord pousser puis retenir. Pour coller aux données,
   il faudrait soit un secteur négatif qui s'allume et s'éteint sans équation pour le dire, soit une matière noire
   attractive plusieurs fois plus abondante que les baryons.

Ce que ces résultats ne sont pas : à part quatre tests sur des données publiques (sections 13 à 16), ils ne sont
pas confrontés aux observations ; ils ne disent rien du quantique, et n'ont été relus par personne d'extérieur.

---

## 2. Le problème de départ

### 2.1 Ce que le programme Janus publie

`SOURCE_JANUS` (articles lus par extraction automatique ; les équations y sont en partie illisibles).

- [Petit, Margnat et Zejli 2024](https://doi.org/10.1140/epjc/s10052-024-13569-w) écrivent deux équations de
  champ couplées, à constantes d'Einstein opposées, avec des termes croisés pondérés par la racine du rapport
  des déterminants. Dans une étoile, le tenseur d'interaction a ses entrées de pression de signe retourné
  (leur éq. 125 face à 117), le rapport des déterminants est pris voisin de 1 (éq. 126), et la seconde
  équation d'équilibre (éq. 127) ne rejoint la première (éq. 120) que dans l'approximation newtonienne.
- [Petit 2026](https://doi.org/10.4236/jmp.2026.1711064) écrit ce tenseur avec une fonction de pression
  « à déterminer », redit que les deux équations d'équilibre ne coïncident que dans l'approximation
  newtonienne, et déclare la forme générale non linéaire problème ouvert. En cosmologie homogène, la
  conservation est exacte.

### 2.2 Les objections

- Critique de T. Damour (notes de 2019 et 2022, connues ici par le compte rendu qu'en donne Petit 2026) : le
  second membre de la seconde équation doit être conservé, ce qui imposerait à une même matière de suivre les
  géodésiques des deux métriques.
- [Hohmann et Wohlfarth 2009](https://doi.org/10.1103/PhysRevD.80.104011) : aucune théorie à deux métriques,
  à équations locales du second ordre, où chaque matière ne se couple qu'à sa métrique, ne donne des forces
  exactement opposées dans la limite newtonienne.
- [Luminet 2026](https://doi.org/10.48550/arXiv.2609.26834) (prépublication) liste sept manques : principe
  d'action, degrés de liberté et fantôme, cohérence covariante, limite de champ faible et hypothèses du
  théorème précédent, stabilité, observations, phénoménologie de Kerr.

### 2.3 Trois lectures possibles

| | Description | Statut dans ce dépôt |
|---|---|---|
| Option A | une seule métrique dynamique, lue de deux façons ; action à un graviton | architecture du dépôt |
| Option B | réciprocité statique : exacte et locale, sans extension dynamique | étalon exact |
| Option D | deux métriques dynamiques, deux termes d'Einstein-Hilbert | forme des articles de 2025-2026 |

Conventions : `G = c = 1`, signature `(-+++)`, métriques statiques
`g = -e^{2 psi} dt^2 + e^{-2 psi} ghat`, `sigma` = trace des contraintes spatiales (`3p` pour un fluide),
`tau_ij = psi_i psi_j - ghat_ij |grad psi|^2 / 2`, `C = 2M/R`.

---

## 3. Résultat 1 : la règle exacte pour les corps immobiles

`PROVED_HERE` (BJ-C322 à BJ-C327) ; la réciprocité elle-même est un `KNOWN_THEOREM` (Buchdahl 1954, cité de
mémoire, non relu).

Les équations d'Einstein statiques se réduisent à

```text
Lap psi = 4 pi e^{-2 psi} (rho + sigma) ,        Ghat_ij = 2 tau_ij + 8 pi T_ij .
```

La réciprocité `P : (psi, ghat) -> (-psi, ghat)`, soit `g_tt -> 1/g_tt` et `g_ij -> g_tt^2 g_ij`, envoie toute
solution du vide sur une solution du vide. Avec sources, on a l'identité exacte

```text
G[P g]^t_t = e^{-4 psi} ( -G^t_t + 2 G^k_k ) ,        G[P g]^i_j = e^{-4 psi} G^i_j .
```

Conséquences :

- **Système Janus statique exact**, à un seul potentiel lu avec deux signes :
  `Lap psi = 4 pi [ e^{-2 psi}(rho_+ + sigma_+) - e^{2 psi}(rho_- + sigma_-) ]`,
  `Ghat_ij = 2 tau_ij + 8 pi (T^+_ij + T^-_ij)`.
- **Tenseur d'interaction exact** dans la notation de Petit :
  `diag(rho c^2 + 6p, +p, +p, +p)` multiplié par `sqrt(|g|/|gbar|) = e^{-4 psi}`.
- Paire de Schwarzschild `+M / -M`, les deux feuillets étant identifiés à rayon isotrope égal (rayons aréaux
  `r` et `r - 2M`).
- **Unicité** : `P` est la seule règle statique ultralocale à source croisée locale (BJ-C325).

Comparaison avec le dossier publié (BJ-C328, BJ-C329, BJ-C346, BJ-C348 à BJ-C351) :

| | Publié | Règle exacte locale |
|---|---|---|
| entrées de pression | signe retourné, puis fonction « à déterminer » | `+p`, démontré |
| entrée d'énergie | `rho c^2` | `rho c^2 + 6p` |
| facteur | voisin de 1 | `e^{-4 psi}` exactement |
| seconde équation d'équilibre | accord newtonien seulement | identique à la première |

Rapport des deux équations d'équilibre publiées pour une étoile de densité constante : `(1 - C)/(1 + C)` en
surface, soit 0,999992 pour le Soleil et 0,43 pour `C = 0,4` (0,23 au centre).

**Nuance importante (BJ-C349).** L'ansatz publié n'est pas incohérent dans le cas statique sphérique : sa
fonction « à déterminer » existe toujours, c'est la pression de la solution intérieure de Schwarzschild de
densité opposée. Le cadre publié est donc *sous-déterminé* dans ce secteur, et la réciprocité est une
sélection parmi d'autres, la seule ultralocale. Les deux sélections donnent des géométries différentes pour
l'autre feuillet : même masse `-M`, compacité `C` pour l'une et `C/(1 - C)` pour l'autre (BJ-C350). Sur la
règle exacte, le facteur vaut `(1 + z)^4`, soit 81 au décalage `1 + z = 3` utilisé dans les articles de
2025-2026 sur les trous noirs (BJ-C351).

---

## 4. Résultat 2 : ce que cette règle ne peut pas faire

`PROVED_HERE`.

- **NG-114.** `P` n'est pas la restriction d'une règle compatible avec les changements de repère en mouvement
  (témoin : une métrique statique invariante par un boost).
- **NG-112.** Au second ordre, aucune source croisée qui soit une fonction algébrique et covariante du tenseur
  de matière n'est conservée (témoin : une boule de poussière).
- **NG-117.** Aucune règle locale du même type n'existe pour une source en rotation. Dans le vide, le
  partenaire d'un objet en rotation est donné par l'inversion d'Ernst : la paire de Kerr
  `(M, a; r) -> (-M, a; r - 2M)` est exacte, avec `omega' = -(1 - 2M/r) omega` pour l'entraînement des
  repères (BJ-C341).

---

## 5. Résultat 3 : le flux de contrainte et la chute libre

`PROVED_HERE` au second ordre (NG-116, BJ-C342) et à l'ordre newtonien (NG-118).

**Corps tenus par des supports.** Soit une règle qui agit sur la métrique spatiale par un facteur `c`
(`c = -1` : tout change de signe ; `c = +1` : réciprocité). L'autre feuillet voit les contraintes de matière
comme `c T_ij`, plus une contrainte de champ `W_c` qui ne dépend que des masses et de leurs positions, et qui
doit porter le flux `(c - 1) F` autour de chaque corps (`F` = force sur ce corps). Deux façons de tenir les
mêmes masses (une barre entre elles, ou deux câbles vers l'extérieur) ont le même `W_c` ; il ne peut pas être
nul hors de la matière dans les deux cas, sauf si `c = +1`. Donc :

- du vide de l'autre côté, pour toute façon de tenir les corps, impose le signe de la réciprocité, qui est
  celui du retournement de pression publié ;
- avec la règle covariante (`c = -1`), l'autre feuillet voit nécessairement un halo de contrainte de champ
  autour des systèmes non sphériques. Sa taille relative est de l'ordre de `GM/(r c^2)`, soit `10^-8` à la
  distance Terre-Soleil.

**Chute libre.** Pour de la poussière en chute libre, la source vue par l'autre feuillet a la densité `-rho`,
une quantité de mouvement `a rho v` et une contrainte `b rho v v + W`. La conservation donne

```text
continuité :              (1 + a) div(rho v) = 0 ,
quantité de mouvement :   (b - a) div(rho v v) + (1 - a) rho grad Phi + div W = 0 .
```

La première exige `a = -1`, la seconde exigerait `a = +1` si `W` était nul. Il reste
`div W = -2 rho grad Phi` : `W` porte le flux `2F` autour de chaque corps et n'est pas nul dans le vide entre
deux corps. C'est la partie de l'objection de Damour à laquelle la réponse publiée (chaque espèce suit sa
métrique) ne touche pas, et c'est exactement la contrainte de champ que contient l'option A.

---

## 6. Résultat 4 : solutions exactes avec les deux types de masse

`PROVED_HERE` (BJ-C354 à BJ-C360).

- Le système statique exact admet toute la classe de Weyl avec des sources **signées** : un corps de masse
  propre `m` entre dans le potentiel commun comme `-m/r` s'il est sur notre feuillet, `+m/r` sinon. Les deux
  feuillets sont des métriques du vide exactes ; chacun voit ses corps comme positifs.
- Sur l'axe, le défaut conique entre deux corps vaut `-4` fois la somme des `q_i q_j / d_ij^2` sur les paires
  séparées. Deux corps du même feuillet demandent une barre (ils s'attirent), deux corps de feuillets
  différents une corde (ils se repoussent). **La loi de forces de Janus est exacte** dans cette classe.
- **Équilibre sans support.** Impossible à deux corps. À trois corps alignés, possible si et seulement si les
  signes alternent ; cas symétrique : deux masses `m` distantes de `L` et une masse `m/4` de l'autre feuillet
  au milieu. L'axe est régulier partout. Vu de loin : masse `7m/4` pour un feuillet, `-7m/4` pour l'autre.
- Pour des corps sphériques, correction exacte : `mu = [2m^2 - L^2 + L sqrt(L^2 - 3m^2)] / (2m)`
  `= m/4 - (9/16) m^3/L^2 - ...`.
- À l'ordre newtonien, cet équilibre a un mode stable le long de l'axe (`omega^2 = 36 G m/L^3`), un mode
  instable sur le côté (`omega^2 = -18 G m/L^3`) et une dilatation neutre. Pour une masse solaire et
  `L` = 1 unité astronomique : période 61 jours, temps de croissance 14 jours.
- Pour ces équilibres sans support, les options A et B coïncident au second ordre (BJ-C357) : c'est un cas
  test indépendant de l'architecture.

---

## 7. Résultat 5 : les deux feuillets dans la famille de Kerr

`PROVED_HERE` ; les briques (potentiel d'Ernst de Kerr, région de masse négative, source en disque) sont des
`KNOWN_THEOREM` cités de mémoire, non relus.

- **BJ-C361, BJ-C362.** Pour Schwarzschild et Kerr, le second feuillet n'est pas une nouvelle métrique :
  `g_-(t, r, theta, phi) = g_Kerr(M, a)(t, 2M - r, pi - theta, phi)`. La règle de Janus est la réflexion
  `(r - M, cos theta) -> -(r - M, cos theta)`. Elle laisse les coordonnées de Weyl inchangées : l'espace
  complet recouvre deux fois le demi-plan de Weyl, et les deux antécédents d'un point sont partenaires. Le
  miroir de notre extérieur est la région `r < 0`, au-delà de l'anneau, où la masse apparaît négative.
- **BJ-C363.** Pour Schwarzschild, en rayon isotrope, deux involutions commutent : `rho -> -rho` change le
  signe de la masse ; `rho -> M^2/(4 rho)` (le pont d'Einstein-Rosen) change le sens du temps sans changer la
  masse. Inverser le temps ne suffit donc pas à inverser la masse gravitationnelle.
- **BJ-C365 à BJ-C367.** Sur l'axe de Kerr, le mouvement obéit au potentiel exact
  `V(r) = -M r / (r^2 + a^2)`, impair : un creux de notre côté, une bosse de même taille de l'autre. Une
  particule traverse le disque et ressort repoussée si sa vitesse à l'infini vaut au moins
  `sqrt(M/(M + a))` fois celle de la lumière. Sa trajectoire prolongée est celle d'une particule de l'autre
  feuillet ; son énergie reste positive.
- **BJ-C369, BJ-C370.** Le champ de Kerr est le potentiel newtonien décalé dans le complexe ; les deux
  feuillets sont les deux branches d'une racine carrée. Lu sur un seul feuillet, le disque est une couche de
  densité négative `-M a / (2 pi (a^2 - w^2)^(3/2))`.
- **NG-119.** Le disque a pour rayon `a = J/(M c)`, toujours inférieur au rayon d'un corps qui tourne moins
  vite que la lumière (Terre : 3,3 m ; Soleil : 320 m ; pulsar milliseconde : 0,7 km). Il est donc dans la
  matière, où il n'y a qu'un feuillet. **Le passage n'existe pas pour un corps ordinaire** ; établi avec la
  cinématique newtonienne, conjectural en relativité générale complète.

---

## 8. La classe covariante à un graviton (option A)

`PROVED_HERE` au second ordre, formel (BJ-C333 à BJ-C337, BJ-C343) ; `OPEN` pour la causalité (BJ-C344).

- Exiger la relativité générale exacte dans chaque secteur pur équivaut à une symétrie cachée de l'action
  d'Einstein-Hilbert sous la règle de lecture. Seule une partie du second ordre de cette règle est fixée ; le
  reste (la « classe hook ») est libre.
- Cette exigence est incompatible avec une règle de lecture locale (NG-113) : la lecture est nécessairement
  non locale au second ordre.
- La source vue par l'autre feuillet contient la contrainte du champ :
  `E[g_-] = T + (4/3) V(s,s) + 2 V(s,f) - (2/3)(P_T - 1) V(s,s)`. La section 5 montre que ce terme est
  nécessaire.
- Pour le rayonnement, la règle canonique avec la fonction de Green symétrique en temps est le « deck
  cross-Møller » des notes d'août 2026 : une onde entrante `f` chez nous correspond à une onde sortante `-f`
  chez eux.
- Question ouverte : avec de la matière qui rayonne sur l'autre feuillet, la lecture au second ordre est soit
  retardée d'un côté et avancée de l'autre, soit symétrique en temps.

---

## 9. Position face au dossier publié

Face au théorème de Hohmann et Wohlfarth (BJ-C352) : des forces exactement opposées exigent une matrice de
mélange singulière, c'est-à-dire un seul potentiel lu avec deux signes. L'option A l'obtient en abandonnant
« deux équations de champ » ; l'option B aussi, en statique seulement ; le système publié l'obtient par une
matrice de sources singulière et non diagonale, que des actions de matière couplées chacune à sa métrique ne
produisent pas.

Face aux sept points de la revue de Luminet :

| Point | État |
|---|---|
| principe d'action | option A : une action ; option B : action réduite en statique ; système publié : non établi ici |
| degrés de liberté, fantôme | option A : un graviton ; non traité pour deux métriques |
| identités de Bianchi | option A : par construction ; option B : exact en statique ; matière en chute libre : NG-118 |
| champ faible, théorème d'exclusion | BJ-C352 |
| stabilité | non traité (sauf l'équilibre à trois corps, newtonien) |
| observations | non traité |
| Kerr | paire exacte dans le vide ; pas de règle locale avec source ; passage inexistant pour un corps ordinaire |

---

## 10. Fiabilité et limites

**Ce qui est vérifié, et comment.**

- Douze scripts de calcul formel exact (`research/scripts/`), tous relancés le 2026-12-14 : tous se terminent
  sans erreur. Trois lignes y affichent `False` ; ce sont des témoins négatifs attendus (non-invariance par
  boost de NG-114, une règle concurrente écartée pour l'unicité, et le contrôle de jauge de `mu`).
- 102 théorèmes Lean (`BornJanus/StaticReciprocity.lean`, 15 ; `BornJanus/StressFluxFollowUp.lean`, 45 ;
  `BornJanus/ConfinementBounds.lean`, 20 ; `BornJanus/CosmologyKinematics.lean`, 8 ;
  `BornJanus/ExpansionRequirements.lean`, 14),
  compilés par l'intégration continue. **Ils ne couvrent que les noyaux algébriques.** Les énoncés
  différentiels (réduction des équations d'Einstein, quadrature de Weyl, intégrales de flux) sont vérifiés par
  les scripts, pas par Lean. Les raisonnements de physique (sections 5 et 7) ne sont vérifiés par aucun des
  deux au-delà de leurs identités.

**Erreurs commises en route, corrigées et tracées.**

1. Une comparaison du paramètre `mu` avec les tests du système solaire, annoncée avant vérification des jauges
   (réfutée, BJ-C311).
2. L'affirmation que l'exigence de la section 8 « sélectionne `mu` » (réfutée, NG-115).
3. Une phrase fausse sur les décalages compensés et un terme manquant dans la formule de la section 8 : la
   contrainte de champ n'est pas conservée dans la matière (BJ-C340).
4. La présentation de la règle exacte comme « le » tenseur manquant, alors que l'ansatz publié se ferme aussi
   exactement en statique sphérique (BJ-C349).

**Limites générales.**

- Aucune relecture extérieure.
- Les observations n'entrent que par les quatre tests des sections 13 à 16 ; rien sur le quantique, la formation
  des structures ni le fond diffus cosmologique.
- Les sections 5, 6 (oscillations) et 8 sont au second ordre ou à l'ordre newtonien.
- Les articles sources ont été lus par extraction automatique ; plusieurs résultats classiques sont cités de
  mémoire. Toute formule attribuée à un article est à vérifier dans l'article.
- Les solutions de la section 6 utilisent des corps ponctuels idéalisés ; celles de la section 7, la solution
  du vide idéale et éternelle.

---

## 11. Table des énoncés

| Énoncés | Sujet | Note (`research/derivations/`) | Script (`research/scripts/`) |
|---|---|---|---|
| BJ-C322 à C339, NG-112 à 115 | réciprocité, non-extension, classe covariante | `2026-12-09_static_reciprocal_deck_…` | `static_reciprocity_checks.py`, `covariant_no_go_checks.py`, `sgr_toy_selector.py` |
| BJ-C340 à C347, NG-116, NG-117 | flux de contrainte, rotation, cross-Møller | `2026-12-09_followup_stress_flux_…` | `followup_checks.py` |
| BJ-C348 à C353, NG-118 | ansatz publié, chute libre, théorème d'exclusion | `2026-12-09_published_ansatz_…` | `published_ansatz_checks.py` |
| BJ-C354 à C360 | solutions exactes, équilibre à trois corps | `2026-12-09_exact_static_solutions_…` | `exact_static_janus_solutions.py`, `equilibrium_extensions.py` |
| BJ-C361 à C364 | deux feuillets dans Kerr | `2026-12-14_two_sheet_cover_…` | `kerr_two_sheet_cover.py` |
| BJ-C365 à C368 | particule à travers le disque | `2026-12-14_particle_through_…` | `kerr_disk_crossing.py` |
| BJ-C369 à C371, NG-119 | corps réels en rotation | `2026-12-14_kerr_door_and_real_bodies.md` | `kerr_door_and_real_bodies.py` |
| BJ-C372 à C376 | le vide de Janus | `2026-12-14_janus_void_…` | `janus_void.py` |
| BJ-C377 à C380 | données de lentille des vides (SDSS) | `2026-12-15_void_lensing_…` | `void_lensing_compact_bound.py` |
| BJ-C381 à C388, NG-120 | masse négative et matière noire | `2026-12-15_negative_mass_…` | `janus_confinement_bounds.py` |
| BJ-C389 à C394, NG-121 | loi d'expansion face aux SN et aux BAO | `2026-12-15_janus_cosmology_…` | `janus_cosmology_modern_data.py` |
| BJ-C395 à C400, NG-122 | ce qu'il faudrait à une expansion Janus | `2026-12-16_what_janus_expansion_…` | `janus_expansion_requirements.py` |

Revue des publications de 2025-2026 : `docs/sources/2026-12-09_publications_petit_2025_2026_revue.md`.
Deltas d'énoncés : `docs/claim_deltas/2026-12-0*`, `2026-12-14_*`, `2026-12-15_*` et `2026-12-16_*`. État courant : `STATUS.md`.

Reproduire : `python3 research/scripts/<nom>.py` (Python 3 avec sympy, mpmath, numpy, scipy) ; `lake build` pour Lean.

---

## 12. Addendum (2026-12-14) : le vide de Janus

`PROVED_HERE` sauf mention (BJ-C372 à BJ-C376 ; note `research/derivations/2026-12-14_janus_void_exact_equilibrium_and_lensing.md`).

- Une coquille mince de poussière ordinaire autour d'un corps de l'autre feuillet est en équilibre statique
  exact : rapport newtonien de 2 à 1 (coquille de masse `2 mu` autour d'une masse négative `mu`), relation
  exacte `m_out = mu R/(R + 2 mu)`.
- L'équilibre est instable, mais le temps de croissance se compte en milliers de milliards d'années pour des
  vides.
- Vu de notre feuillet, un centre négatif compact assombrit et cache les sources d'arrière-plan (une « ombre »
  d'environ deux fois l'angle d'Einstein, soit environ 2 minutes d'arc pour `10^15` masses solaires à 1 Gpc).
- En lentille faible, une masse négative de l'autre feuillet est indiscernable d'un déficit de notre matière :
  la lentille des vides localise la masse négative mais ne peut ni confirmer ni réfuter l'image par son signe
  ou son amplitude. Les profils publiés sont décrits comme ayant un cœur aplati, ce qui, lu avec Janus, indique
  une masse négative qui remplit le vide plutôt qu'un conglomérat compact.
- `CONJECTURE`, ordre de grandeur : avec les seuls baryons, les parois sont 4 à 8 fois trop légères pour
  l'équilibre statique ; les vides de Janus doivent donc s'étendre.

## 13. Addendum (2026-12-15) : premier test sur des données publiques de lentille

`NUMERICAL_EVIDENCE` sauf mention (BJ-C377 à BJ-C380 ; note
`research/derivations/2026-12-15_void_lensing_bound_on_compact_negative_mass.md`, figure
`research/figures/2026-12-15_void_lensing_compact_bound.png`).

- Données : la mesure publique de lentille faible empilée autour de 901 vides du SDSS
  ([Melchior et al. 2014](https://doi.org/10.1093/mnras/stu456)). La lecture reproduit les statistiques publiées.
- En lecture Janus de champ faible, un conglomérat compact de masse négative au centre d'un vide donne un profil
  de cisaillement en `1/R^2`. Aucun n'est vu : une masse négative à quelques pour cent du rayon du vide reste sous
  1 % de la masse moyenne du volume du vide ; la limite augmente avec la taille de la masse ou son décalage par
  rapport au centre du catalogue.
- `CONJECTURE`, lecture : un conglomérat qui porterait le déficit de lentille d'un vide (environ 5,5 % de cette
  masse, d'après la mesure UNIONS) doit remplir une boule d'au moins un tiers du rayon du vide, ou se trouver à au
  moins 0,16 rayon du centre du catalogue. Les conglomérats centraux compacts sont défavorisés ; les grands
  conglomérats diffus restent permis.
- Limites : précision des centres du catalogue non quantifiée (le résultat est donné en fonction d'elle) ; pas de
  soustraction des points aléatoires possible ; niveaux de référence tirés d'un autre catalogue.

## 14. Addendum (2026-12-15, seconde partie) : la masse négative peut-elle tenir les galaxies ?

`PROVED_HERE` sauf mention (BJ-C381 à BJ-C388, NG-120 ; note
`research/derivations/2026-12-15_negative_mass_cannot_replace_dark_matter.md`, figure
`research/figures/2026-12-15_janus_confinement_ceilings.png`, Lean `BornJanus/ConfinementBounds.lean`).

L'article de 2018 sur les supernovae compte parmi les succès du modèle que la masse négative qui entoure les
galaxies les « confine » et explique leurs courbes de rotation plates, à la place de la matière noire. Testé ici :

- `KNOWN_THEOREM` (Gauss) : le flux de gravité à travers toute surface fermée mesure notre matière à l'intérieur
  moins la matière de l'autre feuillet à l'intérieur. La matière à l'extérieur ne fait rien ; la masse négative ne
  peut que le diminuer. Version exacte dans la fermeture statique : masse de Komar = masse de Tolman de notre
  feuillet moins celle de l'autre feuillet, et l'autre feuillet voit exactement la masse de Komar opposée à travers
  chaque surface.
- Traceurs non ronds : une marée extérieure gonfle la masse viriel d'une population qui reste liée au plus d'un
  facteur 3 (optimal), 1,34 pour une masse ponctuelle (optimal), 1,37 pour des baryons comme ceux de la Voie
  lactée, et pas du tout pour des traceurs répartis dans toutes les directions.
- Disques : de la matière extérieure ne peut tirer le gaz vers l'intérieur dans le plan qu'en le tirant hors du
  plan. Un anneau qui le ferait pour la Voie lactée demande le contenu négatif d'une sphère de 1,6 à 5,3 Mpc et
  pousse le disque hors de son plan 13 à 31 fois plus fort que la Galaxie ne l'y retient.
- L'ajustement de l'expansion par Petit (`q0 = -0,087`) donne une densité négative moyenne ressentie de 0,22 fois
  la densité critique. Une région vidée en imite au plus autant, contre `1,3e4` (Voie lactée dans 40 kpc) et 500
  (amas dans `r500`).
- `NUMERICAL_EVIDENCE` : la Voie lactée demande 6,6 fois sa masse visible (3,3 avec toutes les hypothèses choisies
  en faveur de Janus), les amas massifs 7 à 10. Tout est au-dessus de chaque plafond.
- **NG-120.** La masse négative ne peut pas remplacer la matière noire dans les systèmes liés. Dans ses équations
  publiées, Janus y a besoin de matière positive invisible, ou d'une loi de force qui s'écarte de sa propre limite
  newtonienne. L'article de 2018 appuie le confinement sur Farnes (2018), dont la matière négative suit les règles
  de Bondi (attirée par la matière ordinaire), pas celles de Janus.

## 15. Addendum (2026-12-15, troisième partie) : la loi d'expansion de Janus face aux données récentes

`NUMERICAL_EVIDENCE` sauf mention (BJ-C389 à BJ-C394, NG-121 ; note
`research/derivations/2026-12-15_janus_cosmology_against_modern_data.md`, figure
`research/figures/2026-12-15_janus_cosmology_modern_data.png`, Lean `BornJanus/CosmologyKinematics.lean`).

- `PROVED_HERE` : la solution exacte de Petit est le modèle de Friedmann de poussière sans constante
  cosmologique, avec `Omega_eff = 2 q0 < 0` et une courbure négative. Son expansion accélère à toutes les époques,
  plus fort dans le passé (`q(z) = q0 (1+z)/(1 + 2 q0 z)`), et la vitesse d'expansion comobile était plus petite
  dans le passé.
- Les ajustements utilisent les fichiers publics de JLA, Pantheon+, DES-SN5YR, DES-Dovekie, Union3 et des BAO de
  DESI DR2 ; ils reproduisent chaque ajustement standard publié, et sur JLA ils retrouvent le `q0` de Petit aux
  erreurs près (-0,067 contre -0,087).
- Les supernovae seules préfèrent ΛCDM plat, avec un écart de chi-deux de 8 (JLA) à 47 (Pantheon+), à nombre de
  paramètres égal ; le `q0` de Petit est de 51 à 69 au-dessus de ΛCDM sur les échantillons récents.
- BAO de DESI avec une règle libre : meilleur chi-deux de Janus 569 pour 13 points, contre 10 pour ΛCDM ; encore
  130 contre 10 sans le point Lyman-alpha.
- Sans aucun modèle, les BAO radiales donnent `adot(2,33)/adot(0,934) = 1,187 +- 0,019` : l'expansion freinait
  entre ces deux époques (9,6 sigma ; surtout grâce au point Lyman-alpha). Toute solution de Janus prédit une
  valeur inférieure à 1. Le manuscrit d'avril 2025 dit que DESI confirme une accélération plus forte dans le
  passé ; DESI mesure le contraire.
- **NG-121.** La loi d'expansion publiée de Janus, et toute la famille `a^2 a'' = const`, est exclue par les seules
  données géométriques, indépendamment de `H0`, de la règle des BAO et de l'univers primordial.

## 16. Addendum (2026-12-16) : ce qu'il faudrait à une expansion Janus

BJ-C395 à BJ-C400, NG-122 ; note `research/derivations/2026-12-16_what_janus_expansion_would_need.md`, figure
`research/figures/2026-12-16_janus_expansion_requirements.png`, Lean `BornJanus/ExpansionRequirements.lean`.

- `PROVED_HERE` : dans le système publié (poussière), notre expansion ne voit que la constante `E` ; le signe de
  l'accélération est verrouillé, quoi que fassent dans le temps le rapport des facteurs d'échelle, `c-barre`, `G`
  ou `c`.
- Les données montrent un changement de signe : freinage entre `z = 2,33` et `0,93` (DESI, 9,6 sigma) et
  accélération depuis `z = 0,93`, trouvée avec un taux d'expansion libre et une courbure libre (l'interdire coûte
  un chi-deux de 62). La porte laissée ouverte par NG-121 est fermée pour le système publié.
- `PROVED_HERE` (borne) : avec les baryons pour seule matière attractive, toute composante ressentie de
  `w >= -1/3` (la matière de l'autre feuillet, ressentie comme de la poussière quoi que fasse son facteur
  d'échelle, et son rayonnement) limite `adot(2,33)/adot(0,934)` à 1,043, quelle que soit la courbure ; DESI
  mesure `1,187 +- 0,019` (7,4 sigma).
- `PROVED_HERE` (logique) : tout mélange de fluides négatifs conservés séparément, quelles que soient leurs
  équations d'état, donne un profil log-convexe, qui ne peut pas monter puis descendre comme l'exigent les données.
- Ajustements avec les seuls baryons : un fluide négatif de `w` constant ou variable est de 349 à 440 moins bon que
  ΛCDM plat ; une densité négative de forme libre ne fait mieux qu'en plaçant des pics aux décalages où DESI mesure.
- **NG-122.** Pas d'expansion à deux feuillets avec les baryons pour seule matière attractive. Il faudrait un
  secteur négatif qui apparaît et disparaît vers `z = 0,8` sans équation pour le dire, ou une matière attractive
  d'au moins 0,18 (0,4 à 0,8 dans les ajustements), c'est-à-dire une matière noire ordinaire.

## 17. Questions ouvertes, par ordre

1. **Théorie avec mouvement.** Causalité de la lecture au second ordre (BJ-C344) ; calcul explicite de la
   contrainte de champ pour deux corps, en équilibre puis en chute libre ; instabilité de l'équilibre à trois
   corps au-delà de l'ordre newtonien. C'est la seule question dont la réponse changerait l'ensemble.
2. **Règle de sélection en statique.** Quelle exigence physique départage la réciprocité et l'ansatz à rayon
   aréal égal ?
3. **Choix d'architecture.** Covariance avec halo (A) ou vide propre sans covariance (B) : décision du
   mainteneur, à inscrire dans `docs/architecture.md`.
4. **Temps inversé et énergie négative.** Situer les articles du programme sur les trous de ver à symétrie PT
   par rapport à BJ-C363.
5. **Masses négatives dans les grands vides.** Une prédiction de Janus pour la taille de la masse négative dans
   un vide (simulations à N corps, loi newtonienne à deux feuillets), à comparer à la limite de la section 13 ;
   le même test sur les échantillons plus grands d'UNIONS et du DES.
6. **Galaxies et amas dans Janus.** Après NG-120 : matière positive invisible, ou écart à la limite newtonienne
   dans les systèmes liés ? Tout mécanisme dans le plan laisserait les disques de gaz extérieurs sans soutien de
   halo (BJ-C385), ce que leur structure verticale permet de tester.
7. **Expansion : ce qui reste après NG-122.** Une action à deux feuillets où l'énergie passe d'un feuillet à
   l'autre de sorte que la densité négative ressentie apparaisse puis disparaisse vers `z = 0,8`, ou une matière
   noire attractive. Toute proposition se teste aussitôt avec `janus_expansion_requirements.py`.
8. **Version relativiste rigoureuse de NG-119** et vérification des résultats classiques cités de mémoire.
