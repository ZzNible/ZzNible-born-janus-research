# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` passe la cinématique, le 1PM, le comptage réduit de Dirac, la matière KG indépendante, Gauss/Lorentz diagonal et Diff spatiales sous équivariance ; le dernier verrou classique majeur est la construction et la fermeture d'une **unique contrainte scalaire/Hamiltonienne parentale non linéaire** avant réduction Diff.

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
- `Q_μ=A^{-1}∇^{(+)}_μ A` et identité de transport Bianchi correspondante ;
- reconstruction Diff-équivariante ⇒ conservation parentale des cross-sources sur shell matière ;
- aucun `F[g]` local Diff-naturel basé sur la seule métrique ne peut avoir `DF=-I` au vide ;
- `g_±=g_0 exp(±X)` est la langue exponentielle locale du soldering/midpoint ;
- le midpoint common contient en général du 2PM contraint/forcé, y compris TT, sans être un deuxième graviton si aucune donnée homogène TT indépendante n'est introduite ;
- un antipode fixe `z→-z` ne peut être une symétrie exacte d'une dynamique GR avec vertex cubique non nul ;
- la conjugaison non linéaire doit être graduée/dynamique ou définie via structure globale/bord ;
- JSG : `P^μ` odd sous PT, `J^{μν}` even ; ne jamais appliquer `-I` à toutes les directions physiques ;
- Kerr benchmark : `(M,J)→(-M,J)` donc `(M,a)→(-M,-a)` ;
- dans le tetrad principal de Kerr, le changement de feuille antichrone réalise un `R=-I_4` local ;
- les équations de Teukolsky ont une covariance locale compatible avec `ω→-ω`, `m→m` sous le map Kerr considéré ; les problèmes de conditions aux bords/QNM ne sont pas équivalents ;
- Bondi : backreaction common quadratique apparaît directement dans les contraintes radiales, ex. `β_r ~ Tr(Q_r^2)` ;
- deux actions EH/GR indépendantes sont abandonnées : deux spin-2 ou destruction du vertex cubique après réduction ;
- toy model : une gravité + deux KG indépendants donne `T_+-T_-` au linéaire avec Hamiltoniens matière propres positifs ;
- contraintes de conjugaison anti-symplectiques dans le système auxiliaire doublé sont second-class et éliminent exactement la seconde copie gravitationnelle ;
- les brackets matière sont inchangés par la réduction car les contraintes de conjugaison ne portent que sur la gravité ;
- avant réduction : Gauss/Lorentz diagonal + Diff spatiales sont compatibles sous équivariance ;
- comptage Ashtekar–Barbero auxiliaire : `36 - 18(second-class) - 2×(3 Gauss + 3 Diff) = 6` dimensions de phase ; une unique contrainte scalaire first-class supplémentaire donnerait `4`, soit 2 DOF gravitationnels.

## Refus actuels

Ne pas revenir sans raison forte à :

- deux EH indépendants avec signe opposé ;
- deux groupes `Diff_+ × Diff_-` ;
- un pull-over local spatial générique identifiant deux HDA ;
- `g_-(x)=F[g_+(x)]` métrique-only instantané générique ;
- l'idée que tout common est scalaire/longitudinal ;
- l'idée que tout common commence au 2PM dans toutes les directions : les directions JSG-even (ex. moment angulaire) peuvent être linéaires ;
- l'identification automatique « double cover = réduction de DOF » ;
- l'action naïve `∫Tr(Q^2)` comme dynamique fondamentale complète.

## Frontière centrale

Construire en Cartan/Holst un parent à une seule jauge et une seule contrainte scalaire :

\[
H_{BJ}[N]=H_G[z;N]+H_m^+[g_+[z],\psi_+;N]+H_m^-[g_-[z],\psi_-;N],
\]

puis vérifier :

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
=V_{BJ}[\beta(N,M)]+G_{BJ}[\cdots]
\]

avec le bon structure function, sans nouvelle contrainte matière et avec seulement 2 DOF gravitationnels.

## Prochaine passe

1. Choisir variables premier ordre minimales (`e,ω` ou formulation canonique Holst explicite).
2. Définir les deux reconstructions métriques équivariantes avec la graduation JSG correcte.
3. Écrire Gauss + Diff + conjugaison second-class dans un même jeu de conventions.
4. Construire **un** scalar constraint parent.
5. Calculer son bracket avec lui-même au moins à 1PM puis 2PM.
6. Si fermeture échoue : isoler le terme obstruction et l'hypothèse minimale à changer.
