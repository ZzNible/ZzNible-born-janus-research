# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` passe la cinématique, le 1PM, la réduction Dirac, les deux matières KG indépendantes, Gauss/Lorentz diagonal et Diff spatiales sous équivariance. Les passes HDA/scalar constraint ont maintenant éliminé les reconstructions les plus simples : `metric-only`, `Holst algebraic`, `configuration-only + shared normal`, auxiliaire algébrique unique, et midpoint par moyenne des connexions. La cible se resserre vers une **reconstruction différentielle/topologique/nonlocale sans paire homogène indépendante**, avec pullback lapse/shift état-dépendant réalisant un morphisme de l'algebroïde des déformations d'hypersurface.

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
- fixed-s chain rule : `δg_-=-A^Tδg_+A` ;
- reconstruction Diff-équivariante ⇒ conservation parentale des cross-sources sur shell matière ;
- aucun `F[g]` local Diff-naturel basé sur la seule métrique ne peut avoir `DF=-I` au vide ;
- `g_±=g0 exp(±X)` est la langue exponentielle locale du soldering/midpoint ;
- le common 2PM contient génériquement des pièces contraintes/forcées, y compris TT, sans deuxième graviton si aucune donnée homogène TT indépendante n'est introduite ;
- un antipode fixe `z→-z` est incompatible avec le vertex cubique GR ;
- JSG : `P^μ` odd sous PT, `J^{μν}` even ;
- Kerr : `(M,J)→(-M,J)` ;
- une gravité + deux KG indépendants donne `T_+-T_-` au linéaire ;
- contraintes de conjugaison anti-symplectiques auxiliaires sont second-class et éliminent exactement la seconde copie gravitationnelle ;
- Gauss/Lorentz diagonal + Diff spatiales sont compatibles sous équivariance ;
- comptage conditionnel Ashtekar–Barbero : une unique contrainte scalaire first-class donnerait 2 DOF gravitationnels.

## Résultats HDA / scalar constraint

### No-go 1 — Holst algébrique minimal

Une reconstruction `g_-[e,ω]` locale, algébrique, sans dérivées ni structure interne supplémentaire ne peut dépendre de `ω` à cause de sa transformation Lorentz inhomogène ; elle se réduit à la métrique de `e` à un facteur près.

### No-go 2 — shared normal / configuration-only

Pour matière minimale sur `qbar(q)` avec `Nbar=αN`, sans tilt ni dépendance en moments, la fermeture d'une unique HDA exige :

\[
α^2\bar q^{ij}=q^{ij},
\]

soit une métrique conforme au parent. Insuffisant pour la lentille Janus.

### No-go 3 — auxiliaire algébrique unique

Un auxiliaire `s` sans dérivées, résolu de façon unique comme `s=S(g)`, redonne un map naturel `g_-=cg` après élimination. Il ne peut pas produire `Dg_-=-Dg_+`.

### No-go 4 — mean-connection midpoint

La condition `Γ[s]=(Γ[g_+]+Γ[g_-])/2` n'identifie pas le common 2PM : le `s2` s'annule et il reste une contrainte quadratique non satisfaite par un simple TT générique.

### Structure positive — algebroid morphism

Le map état-dépendant des paramètres de déformation :

\[
\Phi_{\pm,z}:(N,N^i)\mapsto(N_\pm,N_\pm^i)
\]

doit satisfaire :

\[
\Phi([u,v]_P)=[\Phi u,\Phi v]_\pm+(R_u\Phi)v-(R_v\Phi)u.
\]

Les termes supplémentaires sont exactement ceux qu'un test `frozen-coefficient` omet. Si un parent local manifestement Diff-covariant existe, cette compatibilité HDA est structurale plutôt qu'un tuning indépendant.

## Frontière centrale révisée

Le vrai problème n'est plus de deviner des termes de réaction dans `{H,H}`. Il est de construire une reconstruction Diff/Lorentz-covariante **sans second Cauchy pair**.

Le candidat de travail devient une reconstruction différentielle du common en variables :

\[
g_±=s e^{±X},
\]

avec :

\[
E_{odd}=\tfrac12(G[g_+]-G[g_-]),
\qquad
E_{even}=\tfrac12(G[g_+]+G[g_-]).
\]

Au faible champ, `E_odd^(1)` porte le graviton relatif tandis que `E_even^(2)` a exactement la forme `G^(1)[s2]+G^(2)[h,h]` du common forcé déjà vu en ADM/Bondi.

## Prochaine passe

1. Tester si `E_even=0` peut servir de **contrainte de reconstruction différentielle** sans introduire de paire homogène indépendante.
2. Faire le comptage canonique d'une telle implémentation avec multiplicateur : rechercher les modes adjoints/ghosts cachés.
3. Si toute implémentation locale Markovienne réintroduit une paire canonique, enregistrer un no-go et basculer explicitement vers reconstruction nonlocale/de bord ou secteur topologique.
4. Conserver comme falsificateur final : toute nouvelle paire homogène spin-2, ou toute contrainte imposant une relation entre les deux matières.

Détails :
- `research/derivations/2026-08-26_scalar_constraint_hda_pass1.md`
- `research/derivations/2026-08-26_scalar_constraint_hda_pass2.md`
