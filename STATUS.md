# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` passe toujours la cinématique, le 1PM, la réduction Dirac, les deux matières KG indépendantes, Gauss/Lorentz diagonal et Diff spatiales sous équivariance. Les passes HDA/scalar constraint ont maintenant éliminé les reconstructions les plus simples **et** l'implémentation locale naïve du common hyperbolique par multiplicateur. La piste locale la plus précise qui reste est désormais un **invariant phase-space graph** sans donnée homogène indépendante ; son existence au 2PM se réduit à un test de résonance/cohomologie sur le vrai source TT quadratique de GR.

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
- le common 2PM contient génériquement des pièces contraintes/forcées, y compris TT, sans deuxième graviton **seulement si** aucune donnée homogène TT indépendante n'est introduite ;
- un antipode fixe `z→-z` est incompatible avec le vertex cubique GR ;
- JSG : `P^μ` odd sous PT, `J^{μν}` even ;
- Kerr : `(M,J)→(-M,J)` ;
- une gravité + deux KG indépendants donne `T_+-T_-` au linéaire ;
- contraintes de conjugaison anti-symplectiques auxiliaires sont second-class et éliminent exactement la seconde copie gravitationnelle ;
- Gauss/Lorentz diagonal + Diff spatiales sont compatibles sous équivariance ;
- comptage conditionnel Ashtekar–Barbero : une unique contrainte scalaire first-class donnerait 2 DOF gravitationnels.

## No-go HDA / reconstruction maintenant établis

### 1. Holst algébrique minimal

Une reconstruction `g_-[e,ω]` locale, algébrique, sans dérivées ni structure interne supplémentaire se réduit à la métrique de `e` à un facteur près.

### 2. Shared normal / configuration-only

Pour matière minimale sur `qbar(q)` avec `Nbar=αN`, sans tilt ni dépendance en moments, une unique HDA exige :

\[
α^2\bar q^{ij}=q^{ij},
\]

soit une métrique conforme au parent.

### 3. Auxiliaire algébrique unique

Un auxiliaire `s` sans dérivées, résolu de façon unique comme `s=S(g)`, redonne après élimination un map naturel `g_-=cg` et ne peut pas fournir `Dg_-=-Dg_+`.

### 4. Mean-connection midpoint

`Γ[s]=(Γ[g_+]+Γ[g_-])/2` ne détermine pas le common 2PM et impose à la place une restriction quadratique fausse pour un TT générique.

### 5. Multiplicateur local hyperbolique

Imposer naïvement

\[
\mathcal E k=J_2[h,h]
\]

par

\[
S_{rec}=\int\lambda(\mathcal E k-J_2)
\]

produit aussi l'équation adjointe homogène

\[
\mathcal E\lambda=0.
\]

Dans le TT, le kinetic principal est `-dot(λ) dot(k)` ; après diagonalisation il donne deux opérateurs spin-2 de signes opposés. Donc le multiplicateur local réintroduit des modes propagatifs supplémentaires et une direction cinétique indéfinie.

Une version first-order `λ(\dot k-F)` ajoute également une paire canonique `(k,λ)`.

## Structure positive — algebroid morphism

Le map état-dépendant des paramètres de déformation :

\[
\Phi_{\pm,z}:(N,N^i)\mapsto(N_\pm,N_\pm^i)
\]

doit satisfaire :

\[
\Phi([u,v]_P)=[\Phi u,\Phi v]_\pm+(R_u\Phi)v-(R_v\Phi)u.
\]

Si un parent local manifestement Diff-covariant à une seule jauge existe, cette compatibilité HDA est structurelle.

## Frontière centrale révisée

La piste locale la plus précise qui reste est un **invariant graph dans le phase space**, pas une équation hyperbolique auxiliaire indépendante.

Écrire schématiquement :

\[
\dot z=Az+O(z^2),
\qquad
\dot w=Bw+S_2(z,z)+\cdots,
\]

et demander une reconstruction instantanée sans donnée propre :

\[
\boxed{w=F_2(z,z)+O(z^3).}
\]

L'invariance du graphe impose l'équation homologique :

\[
\boxed{
F_2(Az,z)+F_2(z,Az)-BF_2(z,z)=S_2(z,z).
}
\]

En Fourier, le dénominateur critique est :

\[
\sigma_1\omega_{k_1}+\sigma_2\omega_{k_2}-\sigma\omega_{k_1+k_2}.
\]

Sur une résonance, la projection correspondante du vrai source quadratique TT doit s'annuler (ou être pure gauge/constraint), sinon aucun graphe bilinéaire local borné n'existe.

## Prochaine passe — test décisif 2PM local

1. Prendre **deux modes TT linéaires génériques** de directions/polarisations indépendantes.
2. Calculer le cross-source quadratique `S_2=-G^(2)[h_1,h_2]`.
3. Faire la projection TT au momentum `k_1+k_2`.
4. Imposer la surface de résonance

\[
\sigma_1|k_1|+\sigma_2|k_2|=\sigma|k_1+k_2|.
\]

5. Si la projection TT résonante est non nulle : **no-go fort pour reconstruction locale Markovienne bilinéaire**.
6. Si elle s'annule identiquement par la structure cubique/gauge de GR : construire explicitement le noyau non résonant `F_2` et poursuivre au 3PM.

Important : un seul plane wave collinéaire `h_xx=f(t,z), h_yy=-f(t,z)` n'est pas un contre-exemple : un calcul direct donne `G^(2)_xx-G^(2)_yy=0` sur ce benchmark. Il faut vraiment deux modes génériques.

Détails :
- `research/derivations/2026-08-26_scalar_constraint_hda_pass1.md`
- `research/derivations/2026-08-26_scalar_constraint_hda_pass2.md`
- `research/derivations/2026-08-26_common_sector_multiplier_no_go.md`
