# HANDOFF — GPT-6 Astra — Born–Janus

**Date:** 2026-09-05

## Mission

Continuer la recherche mathématique BORN–JANUS de manière falsifiable. Ne pas défendre Janus à tout prix. Le but est soit une completion cohérente, soit un no-go précis avec l'hypothèse minimale à modifier.

Repo privé canonique : `ZzNible/ZzNible-born-janus-research`.

Au démarrage, lire en priorité :

- `STATUS.md`
- `docs/claims_ledger.md`
- `docs/no_go_ledger.md`
- `docs/open_questions.md`
- `docs/derivation_log.md`
- `docs/architecture.md`

**Attention :** ces fichiers canoniques sont partiellement en retard sur les toutes dernières passes du 4–5 septembre. Lire ensuite impérativement les deux dérivations les plus récentes :

- `research/derivations/2026-09-04_regular_finite_jet_same_slice_grading_no_go.md`
- `research/derivations/2026-09-05_nonlocal_offshell_second_jet_nonuniqueness_and_predictivity_obstruction.md`

Les ledgers/logs doivent être resynchronisés par lot, pas au fil de chaque petite passe.

---

## Discipline de statut

Chaque affirmation importante doit avoir exactement un statut parmi :

- `PROVED_HERE`
- `KNOWN_THEOREM`
- `SOURCE_JANUS`
- `NUMERICAL_EVIDENCE`
- `CONJECTURE`
- `REFUTED`

Ne jamais appeler “Janus publié” une construction inventée ici.

---

## Architecture survivante

La seule architecture encore sérieuse est :

\[
\boxed{\text{one gravitational phase space / two physical metric readouts / two independent matter sectors}}
\]

avec

\[
S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Le signe Janus linéaire vient des Jacobiennes opposées sur le tangent physique, pas d'un second kinetic spin-2 négatif :

\[
(Dg_+)^\dagger T_+ + (Dg_-)^\dagger T_- \leadsto T_+-T_-
\]

sur le bloc physique odd.

Une seule Diff/Lorentz parentale. Les directions de jauge doivent être even entre les readouts ; les directions physiques TT sont odd. Un signe scalaire global `chi I` est réfuté.

---

## Ce qui est réellement passé en Layer I

### Hard/TT

Des constructions reduced/Møller anti-symplectiques existent sur des patches radiatifs, sans seconde paire gravitationnelle homogène indépendante.

`PROVED_HERE` sur les patches documentés.

### Scalar dust/radiation

Dans la famille de second jets

\[
g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3),
\]

les tests quadratiques radiation puis dust+radiation donnent une région saine :

\[
\boxed{\mu>3/2.}
\]

Pas de pole lapse/shift, bon comptage, pas de paire scalaire gravitationnelle supplémentaire sur le benchmark.

`PROVED_HERE` dans cette famille et sur les patches testés.

### Benchmark explicite

Le représentant pratique utilisé est

\[
\boxed{g_\pm=\bar g\exp(\pm X+\nu X^2),\qquad \nu=\mu-1/2>1.}
\]

Benchmark central :

\[
\boxed{\mu=2,\qquad \nu=3/2.}
\]

soit

\[
\boxed{g_\pm=\bar g\exp(\pm X+\tfrac32X^2).}
\]

Ses propriétés algébriques et ses conséquences quadratiques testées sont `PROVED_HERE` ; son statut comme vraie completion nonlinéaire est `CONJECTURE`.

### Reconstructed soldering

Strict midpoint reciprocity est trop rigide et force `mu=1/2`, qui échoue au test scalaire.

`REFUTED` comme dynamics saine.

Mais generalized inverse-soldering peut être maintenu avec soldering reconstruit, even, sans DOF indépendant :

\[
\boxed{g_-=s^Tg_+^{-1}s,\qquad s=\bar g\exp(\nu X^2).}
\]

`PROVED_HERE` cinématiquement sur le patch réduit.

---

## Résultat local décisif — ne pas rouvrir sans hypothèse changée

La dernière passe a produit un no-go plus fort que les anciens no-go configuration-only.

Sur Minkowski time-symmetric, supposons deux readouts same-slice

\[
q^{(\sigma)}=\mathscr E_\sigma[q,p]
\]

réguliers, finite-jet en dérivées spatiales, avec dépendance arbitraire mais régulière en `p/K`, un seul ADM gravitational pair et une seule Diff spatiale parentale.

Au linéaire :

\[
\delta q^{(\sigma)}=A_\sigma(k)h+B_\sigma(k)p.
\]

Diff-equivariance sur les directions pures de jauge impose, par continuité `k->0`,

\[
\boxed{A_+(0)=A_-(0)=I.}
\]

Mais le tangent Janus TT odd exigerait pour un TT time-symmetric `p=0`

\[
A_-(k)h^{TT}=-A_+(k)h^{TT}.
\]

À `k->0` :

\[
h^{TT}=-h^{TT},
\]

contradiction.

Donc :

\[
\boxed{\texttt{REFUTED: regular finite-jet same-slice one-Diff readouts with exact TT-odd tangent.}}
\]

La dépendance régulière à `K/p` ne sauve pas la classe.

Sous les hypothèses standard torsionless/no-extra-reference-field, le même argument ferme la sous-classe Cartan/Holst locale régulière.

**Décision de recherche : ne plus essayer de sauver cette classe en ajustant une scalar constraint locale.**

---

## Résultat nonlocal décisif — branche viable mais sous-déterminée

La nonlocalité/pseudodifférentialité peut éviter le no-go précédent, par exemple via projecteurs de jauge Green/York/Møller.

Mais elle ouvre une ambiguïté off-shell réelle.

Si `E[z]=0` sont les équations parentales et `J_0[z]` une extension off-shell du deck réduit, alors

\[
\boxed{J_B[z]=J_0[z]+B(E[z],E[z])}
\]

coïncide avec `J_0` on-shell et au premier jet, mais

\[
\boxed{D^2J_B=D^2J_0+2B(DE,DE)}
\]

au second jet normal.

Avec un Green symétrique `G_S`, poser

\[
R=G_SE,
\qquad
C_\lambda=\lambda R\bar g^{-1}R
\]

permet sur le patch régulier de décaler

\[
\boxed{\mu\mapsto\mu+\lambda}
\]

sans modifier le deck on-shell ni le signe linéaire Janus.

Donc :

\[
\boxed{\texttt{REFUTED: deck réduit + one Diff + variationalité sélectionnent un nonlinear backreaction unique.}}
\]

Le benchmark `mu=2` est sain dans les tests, mais **pas dérivé**. Il reste un benchmark/conjectural completion parameter.

La branche nonlocale n'est donc pas réfutée ; elle est **sous-déterminée**.

---

## Conclusion critique actuelle

Le résultat de deux semaines de recherche n'est pas “Janus démontré”. Le point mathématique utile est maintenant beaucoup plus précis :

\[
\boxed{
\text{regular local same-slice completion: no-go dans une classe large testée;}
}
\]

\[
\boxed{
\text{nonlocal/reduced completion: viable sur plusieurs patches mais off-shell non unique.}
}
\]

Ce n'est pas nécessairement un échec. Un no-go local propre + identification exacte du degré de liberté conceptuel manquant peut être utile à Jean-Pierre Petit.

---

## P0 pour GPT-6 Astra

**Ne pas repartir en exploration BMS/groupoid/corner. Ne pas inventer un autre readout arbitraire.**

La question unique maintenant est :

\[
\boxed{
\text{Existe-t-il un principe indépendant, réellement motivé par Petit/Souriau/Born, qui fixe le second jet normal/off-shell ?}
}
\]

Faire un audit ciblé des sources primaires Janus/Souriau/Born disponibles dans le projet et, si nécessaire, des sources primaires externes.

Chercher uniquement un selector capable de fixer ou contraindre `mu` / `D^2g_\pm` :

- principe off-shell publié ;
- structure symplectique Souriau réellement plus forte que le simple grading JSG ;
- structure Born/complexe/para-complexe imposant une connexion ou Hessienne spécifique ;
- principe de midpoint/soldering non arbitraire ;
- condition d'intégrabilité/covariance suffisamment forte ;
- prescription de bord/scattering unique déterminant le normal jet.

Pour chaque candidat :

1. citer la source primaire ;
2. dire exactement ce qu'elle affirme ;
3. ne pas extrapoler silencieusement ;
4. traduire le principe en équation sur `D^2g_\pm` ;
5. vérifier s'il fixe réellement `mu` ;
6. tester s'il tombe dans un no-go déjà documenté.

Si aucun selector n'existe, **ne pas continuer à sauver la branche**. Formuler alors l'endpoint propre :

> `REFUTED` pour la classe locale régulière testée ; `CONJECTURE` pour une completion nonlocale réduite, mais sous-déterminée par une donnée off-shell supplémentaire.

---

## Fichiers récents particulièrement importants

Lire en plus des fichiers canoniques :

- `research/derivations/2026-09-04_radiation_scalar_full_spectral_test_and_mu2_positive_branch.md`
- `research/derivations/2026-09-04_dust_radiation_scalar_transition_regular_mu_gt_3_2.md`
- `research/derivations/2026-09-04_strict_inverse_soldering_scalar_stability_no_go.md`
- `research/derivations/2026-09-04_dynamic_soldering_exact_rescue_of_healthy_mu_branch.md`
- `research/derivations/2026-09-04_local_layerII_tightening_nonadditive_and_matter_dependent_escapes.md`
- `research/derivations/2026-09-04_pole_free_dressed_exponential_healthy_readout.md`
- `research/derivations/2026-09-04_regular_finite_jet_same_slice_grading_no_go.md`
- `research/derivations/2026-09-05_nonlocal_offshell_second_jet_nonuniqueness_and_predictivity_obstruction.md`

Les passes BMS/charge/groupoid du 4 septembre existent dans `research/derivations/`, mais sont secondaires pour le P0 actuel.

---

## Règle d'arrêt

Si l'audit source/géométrie ne donne aucun selector non arbitraire du normal jet, arrêter cette voie et consolider le résultat en no-go + underdetermination theorem au lieu d'ajouter de nouvelles structures.