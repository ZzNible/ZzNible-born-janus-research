# Born–Janus Research

Dépôt privé de recherche consacré à une possible complétion mathématique du programme Janus (Jean-Pierre Petit, Jean-Marie Souriau et collaborateurs), avec priorité à la falsification, au comptage des degrés de liberté et à la cohérence Hamiltonienne.

## Règle fondamentale

Ce dépôt ne cherche pas à « sauver Janus ». Il doit soit :

1. produire une construction mathématiquement cohérente, falsifiable et utile ;
2. produire un no-go précis et identifier l'hypothèse minimale à modifier.

Chaque affirmation importante porte exactement un statut parmi :

- `PROVED_HERE`
- `KNOWN_THEOREM`
- `SOURCE_JANUS`
- `NUMERICAL_EVIDENCE`
- `CONJECTURE`
- `REFUTED`

Ne jamais confondre ce qui est publié par Petit/Souriau et collaborateurs avec les constructions dérivées dans ce projet.

## Source canonique

Commencer toute nouvelle passe par :

1. `STATUS.md`
2. `docs/claims_ledger.md`
3. `docs/no_go_ledger.md`
4. `docs/open_questions.md`
5. `docs/derivation_log.md`
6. `docs/architecture.md`

## Ligne de recherche actuelle

Le candidat le plus robuste est :

- un seul contenu gravitationnel fondamental / un seul phase space ;
- deux métriques physiques induites `g_+[z]` et `g_-[z]` ;
- deux secteurs matière indépendants suivant leurs propres géodésiques ;
- signe Janus linéaire provenant du Jacobien opposé des reconstructions, pas d'un second spin-2 à cinétique négative ;
- cross-sources imposés par la chain rule `(Dg_±)^† T_±` ;
- un seul groupe Diff/Lorentz parent ;
- les corrections communes non linéaires peuvent être contraintes/forcées, y compris TT, sans nouvelle paire canonique indépendante ;
- le JSG impose une graduation non triviale : `P^μ` odd sous PT, `J^{μν}` even ;
- soldering, midpoint, Born et structures complexes sont des outils candidats de reconstruction, pas automatiquement des champs dynamiques.

## Frontière actuelle

Construire et fermer **une unique contrainte Hamiltonienne/scalairе parentale** en formulation premier ordre Cartan/Holst, compatible avec :

- Gauss/Lorentz diagonal ;
- Diff spatiales diagonales ;
- contraintes de conjugaison second-class éliminant la seconde copie gravitationnelle ;
- deux matières indépendantes ;
- deux métriques reconstruites ;
- seulement deux DOF gravitationnels.

Voir `STATUS.md` et `docs/open_questions.md`.

## Politique de sources

Priorité aux papiers primaires Janus/Petit/Souriau et aux références mathématiques/GR primaires. Les PDFs ne sont pas tous stockés dans ce dépôt ; `sources/source_index.md` contient leur index, DOI/HAL/arXiv et leur rôle dans le projet.
