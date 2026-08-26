# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` passe la cinématique, le 1PM, la réduction Dirac, les deux matières KG indépendantes, Gauss/Lorentz diagonal et Diff spatiales sous équivariance. La première passe sur la contrainte scalaire a maintenant isolé un **nouveau no-go restreint** et la forme correcte du prochain calcul : une reconstruction Cartan/Holst purement algébrique `g_-[e,ω]` sans structure supplémentaire est impossible, et une reconstruction `configuration-only + même normale` force la métrique effective à être conforme à la métrique parentale. La cible devient donc un parent premier ordre avec **lapse/shift pullback dépendant de l'état + réaction des contraintes de conjugaison**, probablement via variables auxiliaires de soldering/coframe sans second terme cinétique gravitationnel.

## Architecture retenue

\[
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Un seul `z` gravitationnel fondamental. Les deux métriques sont des reconstructions. La variation matière est :

\[
\delta S_m\sim (Dg_+)^\dagger T_+ + (Dg_-)^\dagger T_-.
\]

Au vide, dans le secteur JSG-odd pertinent :

\[
Dg_-|_0=-Dg_+|_0,
\]

d'où le source linéaire `T_+ - T_-`.

## Résultats durs actuellement conservés

- inverse-soldering : `g_- = s^T g_+^{-1} s` ;
- `A=g_+^{-1}s`, donc `g_-=A^T g_+ A` ;
- fixed-s chain rule : `δg_-=-A^T(δg_+)A` ;
- `J=sqrt(|g_-|/|g_+|)=|det A|` ;
- reconstruction Diff-équivariante ⇒ conservation parentale des cross-sources sur shell matière ;
- aucun `F[g]` local Diff-naturel basé sur la seule métrique ne peut avoir `DF=-I` au vide ;
- `g_±=g_0 exp(±X)` est la langue exponentielle locale du soldering/midpoint ;
- le common 2PM contient génériquement des pièces contraintes/forcées, y compris TT, sans deuxième graviton si aucune donnée homogène TT indépendante n'est introduite ;
- un antipode fixe `z→-z` ne peut être une symétrie exacte d'une dynamique GR avec vertex cubique non nul ;
- le JSG impose une graduation non triviale : `P^μ` odd sous PT, `J^{μν}` even ;
- Kerr benchmark : `(M,J)→(-M,J)` donc `(M,a)→(-M,-a)` ;
- deux actions EH/GR indépendantes sont abandonnées : deux spin-2 ou destruction du vertex cubique après réduction ;
- toy model : une gravité + deux KG indépendants donne `T_+-T_-` au linéaire avec Hamiltoniens matière propres positifs ;
- contraintes de conjugaison anti-symplectiques du système auxiliaire doublé sont second-class et éliminent exactement la seconde copie gravitationnelle ;
- les brackets matière sont inchangés par cette réduction ;
- Gauss/Lorentz diagonal + Diff spatiales sont compatibles sous équivariance ;
- comptage Ashtekar–Barbero auxiliaire : `36 - 18(second-class) - 2×(3 Gauss + 3 Diff) = 6`; une unique contrainte scalaire first-class donnerait `4`, soit 2 DOF gravitationnels.

## Nouveaux résultats de la passe HDA/scalar constraint

### 1. No-go Cartan/Holst algébrique minimal

Si `g_-[e,ω]` est locale, algébrique, sans dérivées et sans tenseur interne supplémentaire, l'inhomogénéité de la transformation de `ω` sous Lorentz local force l'indépendance vis-à-vis de `ω`. Avec seulement `e`, `η_{IJ}` et `ε_{IJKL}`, une métrique symétrique Lorentz-invariante est seulement `c e^Tηe`; après normalisation du vide, elle coïncide avec la métrique parentale. Le `R=-I_4` discret change l'orientation/frame mais pas la métrique.

### 2. Lemma HDA shared-normal/configuration-only

Pour une matière minimale sur une métrique induite `qbar_ij(q)` avec lapse sectoriel `Nbar=α(q)N`, mais sans tilt du normal et sans dépendance en momenta/dérivées, la fermeture sur **un unique** générateur Diff exige :

\[
\boxed{\alpha^2\bar q^{ij}=q^{ij}},
\]

soit

\[
\boxed{\bar q_{ij}=\alpha^2 q_{ij}}.
\]

Donc cette sous-classe n'autorise que des métriques conformes. Elle ne peut pas porter une lentille Janus distincte pour les photons.

### 3. Momentum dependence ultralocale insuffisante dans le secteur homogène

Une dépendance `qbar(q,p)` produit des cross-brackets gravité-matière et une équation de réparation HDA. Mais, en gelant les coefficients gravitationnels et en prenant un scalaire avec `π` et `∂φ` constants, le terme de réparation se ferme et la condition conforme réapparaît. Une simple dépendance ultralocale aux moments ne suffit donc pas à sauver une métrique non conforme dans ce sous-secteur.

### 4. Le scalar constraint doit contenir un lapse/shift pullback

La déformation parentale normale n'est généralement pas normale aux deux métriques physiques. Écrire

\[
n^\mu=\alpha_\pm n_\pm^\mu+b_\pm^i e_i^\mu
\]

implique pour shift parent nul :

\[
\boxed{
C_\pm[N]
=H_{\perp,\pm}[\alpha_\pm N]
+D_\pm[b_\pm^iN].
}
\]

Les `α_±, b_±^i` sont dépendants de l'état. Leurs brackets avec les variables gravitationnelles et les termes de réaction Dirac sont donc une partie essentielle du problème de fermeture.

## Refus actuels

Ne pas revenir sans raison forte à :

- deux EH indépendants avec signe opposé ;
- deux groupes `Diff_+ × Diff_-` ;
- un pull-over spatial local générique identifiant deux HDA ;
- `g_-(x)=F[g_+(x)]` métrique-only instantané générique ;
- l'idée que tout common est scalaire/longitudinal ;
- l'identification automatique « double cover = réduction de DOF » ;
- l'action naïve `∫Tr(Q^2)` comme dynamique fondamentale complète ;
- **nouveau :** une reconstruction Cartan/Holst locale algébrique `g_-[e,ω]` sans structure supplémentaire ;
- **nouveau :** une reconstruction non conforme `configuration-only + shared normal` espérant fermer une unique HDA.

## Frontière centrale révisée

Le parent scalaire doit être cherché sous la forme géométriquement correcte :

\[
\boxed{
H_{BJ}[N]
=H_G[N]
+\sum_{\sigma=\pm}
\Big(H_{\perp,\sigma}[\alpha_\sigma N]
+D_\sigma[b_\sigma^iN]\Big)
+H_{reaction}[N],
}
\]

où `H_reaction` vient de la préservation/réduction des contraintes de conjugaison/soldering.

La question est :

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
\stackrel{?}{=}
D_{diag}[q_{parent}^{ij}(N\partial_jM-M\partial_jN)]
+G_{diag}[\cdots].
\]

## Prochaine passe

1. Introduire un **coframe/soldering auxiliaire sans kinetic EH** plutôt que tenter `g_-[e,ω]` algébrique.
2. Imposer les relations de conjugaison par contraintes second-class compatibles avec Gauss/Lorentz diagonal.
3. Calculer `α_±` et `b_±^i` à partir des deux reconstructions au 1PM.
4. Construire le scalar generator total, y compris les multiplicateurs/réactions nécessaires à la conservation des contraintes second-class.
5. Calculer le principal symbol de `{H,H}_D` au 1PM puis les premiers termes 2PM.
6. Falsificateur : un coefficient indépendant de `D_+−D_-` ou une contrainte normale matière supplémentaire après réduction.

Détails : `research/derivations/2026-08-26_scalar_constraint_hda_pass1.md`.
