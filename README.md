# Born–Janus Research

## Start here / Commencer ici

**English.** This repository studies what a mathematically consistent version of the Janus cosmological model
(J.-P. Petit and collaborators) can and cannot be. The most readable entry point is the synthesis of the
December 2026 pass: [`docs/SYNTHESIS_2026-12_external_pass.md`](docs/SYNTHESIS_2026-12_external_pass.md).
It gives the results in plain words on its first page, then the derivations, the checks, the errors corrected
along the way, and the open questions.

**Français.** Ce dépôt étudie ce que peut être, et ce que ne peut pas être, une version mathématiquement
cohérente du modèle cosmologique Janus (J.-P. Petit et collaborateurs). Le point d'entrée le plus lisible est la
synthèse de la passe de décembre 2026 :
[`docs/SYNTHESE_2026-12_passe_externe.md`](docs/SYNTHESE_2026-12_passe_externe.md).

**Status / Statut.** Independent work, produced with AI assistance (OpenAI Codex for the notes of
August-September 2026, Claude for the December 2026 pass). Not peer-reviewed. Not endorsed by J.-P. Petit or his
collaborators. Every important claim carries a status (see below); claims marked `SOURCE_JANUS` report what the
published papers say and must not be confused with results derived here. Corrections and criticism are welcome
through issues.

Travail indépendant, réalisé avec l'aide d'IA, non relu par des pairs, non approuvé par J.-P. Petit ni ses
collaborateurs.

**Reproduce / Reproduire.** `python3 research/scripts/<name>.py` (Python 3, sympy, mpmath, numpy, scipy;
matplotlib for the figures) for the checks; `lake build` for the Lean kernels in `BornJanus/`.

**Licence.** Public domain: the contents of this repository are dedicated to the public domain under
[CC0 1.0](LICENSE). You may copy, modify and reuse them for any purpose, without permission and without
attribution. This does not extend to the works of others that are cited or briefly quoted here (published
papers, their equations and wording), which remain under their own terms.

Domaine public (CC0 1.0) : réutilisation libre, sans autorisation ni citation. Les travaux d'autrui cités ou
brièvement repris ici restent soumis à leurs propres droits.

---

Dépôt de recherche consacré à une possible complétion mathématique du programme Janus (Jean-Pierre Petit, Jean-Marie Souriau et collaborateurs), avec priorité à la falsification, au comptage des degrés de liberté et à la cohérence Hamiltonienne.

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

État au 2026-09-11 ; pour l'état de décembre 2026, voir la synthèse citée en tête et `STATUS.md`.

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
