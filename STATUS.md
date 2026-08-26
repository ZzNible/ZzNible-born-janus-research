# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante. Sa version **locale finite-jet** est exclue au 2PM pour le common TT générique, mais le secteur radiatif non nul admet formellement un **graphe canonique pseudodifférentiel** : le common coordinate et son momentum sont tous deux déterminés par le même phase space parent via une transformation de normal form générée par un fonctionnel cubique `G3`. Le sheet map peut alors être habillé en une involution anti-symplectique non linéaire jusqu'au 2PM. Le secteur `K=0` est séparé : il relève des contraintes, charges ADM/Bondi et memory, avec la graduation JSG des charges, et non d'un simple « common even » radiatif.

## Architecture retenue

\[
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Un seul `z` gravitationnel fondamental ; deux métriques reconstruites ; deux matières indépendantes. Le courant matière parent est

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

Dans les directions JSG-odd au vide :

\[
Dg_-|_0=-Dg_+|_0,
\]

d'où le `T_+-T_-` linéaire.

## Résultats durs conservés

- inverse-soldering `g_-=s^Tg_+^{-1}s` et chain rule fixed-s `δg_-=-A^Tδg_+A` ;
- Diff-équivariance des reconstructions ⇒ Noether/Bianchi parent sur shell matière ;
- aucun map local naturel metric-only ne donne `DF=-I` au vide ;
- `g_±=g0 exp(±X)` reste le langage local du midpoint/soldering ;
- le common 2PM contient génériquement des pièces contraintes/forcées, y compris TT ; il n'est sain que sans donnée homogène TT indépendante ;
- antipode fixe `z→-z` incompatible avec le vertex cubique GR ;
- JSG : `P^μ` odd sous PT, `J^{μν}` even ; Kerr benchmark `(M,J)→(-M,J)` ;
- une gravité + deux KG indépendants donne `T_+-T_-` au linéaire ;
- contraintes auxiliaires de conjugaison anti-symplectiques second-class ⇒ une seule copie gravitationnelle ;
- Gauss/Lorentz diagonal + Diff spatiales compatibles sous équivariance ;
- une unique contrainte scalaire first-class fermerait le comptage à 2 DOF gravitationnels.

## No-go de reconstruction établis

1. `metric-only` local naturel ;
2. Holst algébrique minimal `g_-[e,ω]` ;
3. `configuration-only + shared normal` non conforme : HDA ⇒ `α² qbar^{ij}=q^{ij}` ;
4. auxiliaire algébrique unique `s=S(g)` ;
5. midpoint `Γ[s]=(Γ_++Γ_-)/2` ;
6. multiplicateur local d'une équation common hyperbolique : mode adjoint + direction cinétique indéfinie ;
7. first-order `λ(ḱ-F)` : nouvelle paire canonique ;
8. graphe bilinéaire **finite-jet local** du common TT à 2PM : exclu par le vertex complexe non nul à trois gravitons.

## Résonance réelle 2PM

Pour deux ondes TT réelles de modules `p,q`, angle `θ`, `c=cosθ`, les coefficients TT du cross-source quadratique calculés directement contiennent tous

\[
\boxed{1-c^2}.
\]

Les résonances réelles non nulles imposent `c=+1` (mêmes signes de fréquence) ou `c=-1` (signes opposés), donc

\[
\boxed{S_2^{TT}|_{\rm real\ resonance}=0.}
\]

Le falsificateur « source TT résonant réel non nul » ne tue pas la piste.

## No-go de localité finite-jet

Si un opérateur bilinéaire différentiel local fini `F2` satisfaisait génériquement

\[
G^{(1)}[F_2(h,h)]+G^{(2)}[h,h]=\text{pure gauge/constraint},
\]

le vertex cubique on-shell devrait s'annuler après contraction avec un troisième graviton libre. Une identité finite-jet locale se complexifie analytiquement, mais Einstein possède `M3(--+)≠0`. Contradiction.

Donc :

\[
\boxed{\text{pas de }F_2\text{ bilinéaire finite-jet local générique pour le common TT}.}
\]

## Noyau TT pseudodifférentiel

Pour les modes non résonants, et après annulation amovible sur les résonances collinéaires non nulles,

\[
F_2^{TT}=\frac{2A^{TT}}{D}
\]

(dans les conventions du benchmark), avec `A^TT` le cross-source Einstein projeté et `D=Ω²-|K|²`.

Les kernels calculés sont homogènes de degré zéro sous

\[
(p,q)\mapsto(\lambda p,\lambda q),
\]

et réguliers sur les résonances collinéaires non nulles. La reconstruction radiative survivante est donc naturellement un opérateur bilinéaire pseudodifférentiel d'ordre zéro.

## Nouveau résultat — complétion canonique du graphe radiatif

Sur le phase space TT réduit, écrire `z=(q,p)` et le would-be common pair `w=(k,π)`. Si

\[
k=K_2(z,z),
\]

l'invariance du graphe fixe automatiquement le momentum common :

\[
\boxed{
P_2(z,z)=K_2(Az,z)+K_2(z,Az)-S_q^{(2)}(z,z),
}
\]

avec `π=P2`; en variables oscillateur normalisées `S_q=0` et chaque mode satisfait

\[
\pi_{12}=-i(\sigma_1\omega_1+\sigma_2\omega_2)k_{12}.
\]

Donc `π_k` n'est pas une nouvelle donnée de Cauchy.

La condition anti-symplectique de changement de feuille impose localement

\[
\boxed{
K_2=\frac{\delta G_3}{\delta p},
\qquad
P_2=-\frac{\delta G_3}{\delta q},
}
\]

soit `F2=X_{G3}`. L'équation de graphe devient alors l'équation homologique Hamiltonienne

\[
\boxed{\{H_2,G_3\}=-H_3^{rad}}
\]

à convention de signe près.

Comme il n'existe pas de résonance réelle 3-onde non nulle avec vertex TT non nul, cette équation admet formellement une solution pseudodifférentielle dans le secteur radiatif non nul.

## Involution antichrone habillée

Soit le map linéaire propre-futur

\[
R_0(q,p)=(-q,p),
\qquad R_0^*\Omega=-\Omega.
\]

Avec la transformation canonique de normal form `T=exp(X_{G3})`, définir

\[
\boxed{R_{dress}=T^{-1}R_0T.}
\]

Alors, formellement dans le secteur radiatif non nul jusqu'au 2PM/cubique :

\[
R_{dress}^2=1,
\qquad
R_{dress}^*\Omega=-\Omega,
\]

et `R_dress` est une symétrie renversante de la dynamique normal-formée à cet ordre.

C'est la première réalisation explicite de l'idée « antipode non linéaire/dressed » compatible avec le vertex cubique sans seconde paire gravitationnelle.

## Secteur `K=0` : charges plutôt que TT radiatif

Le corner `K=0` issu d'un mode et de son conjugué ne doit pas être obtenu en prolongeant le projecteur TT radiatif. L'ADM constraint donne par exemple, en section York,

\[
\Delta\psi=\frac18(R^{(2)}[q,q]-p^2),
\]

et pour des données localisées l'inverse Laplacien produit un tail `1/r` dont le coefficient est la correction quadratique de charge ADM.

À null infinity :

\[
\frac{dm_B}{du}=-\mathcal F_E[N],
\qquad
m_-(u)=-m_+(-u),
\]

avec flux quadratique even mais charge masse JSG-odd. Donc le zero/soft common est gradué par la représentation des charges, pas simplement par l'ordre perturbatif.

## Architecture 2PM révisée en trois canaux

1. **Radiatif non nul TT** : graphe canonique pseudodifférentiel normal-form `F_NF^(2)`.
2. **Scalar/longitudinal** : contraintes Hamiltonienne/momentum, reconstruction elliptique après gauge fixing.
3. **Zero/soft/charges** : ADM/Bondi charges, balance laws, memory et données asymptotiques/deck ; graduation JSG propre aux charges.

Ce découpage reste compatible avec un seul phase space gravitationnel. L'existence d'un parent local covariant unique produisant simultanément les trois canaux reste `OPEN`.

## Frontière centrale

Le prochain risque sérieux n'est plus le cubic/2PM radiatif non nul. Il est :

- le matching exact du `G3` canonique avec le noyau TT métrique et la HDA ;
- le secteur soft/`K=0` complet ;
- surtout le **quartic / 3PM**, où de vraies résonances à quatre ondes existent et peuvent obstruer une conjugaison dressed stationnaire.

## Prochaine passe

1. Construire `G3` explicitement dans une convention ADM TT fixée et reproduire les kernels de polarisation du benchmark.
2. Vérifier explicitement `R_dress` à l'ordre quadratique sur `(q,p)`.
3. Calculer la charge ADM quadratique d'un paquet d'ondes localisé et la raccorder à Bondi mass/memory.
4. Passer ensuite au test normal-form **quartique / 3PM** : identifier la partie résonante de `H4 + 1/2{H3,G3}` et sa parité sous `R0`.
5. Falsificateur : un terme résonant quartique incompatible avec la graduation requise et impossible à éliminer sans nouvelle donnée canonique ou nonlocalité temporelle.

Détails :
- `research/derivations/2026-08-26_scalar_constraint_hda_pass1.md`
- `research/derivations/2026-08-26_scalar_constraint_hda_pass2.md`
- `research/derivations/2026-08-26_common_sector_multiplier_no_go.md`
- `research/derivations/2026-08-26_real_resonance_and_local_graph_no_go.md`
- `research/derivations/2026-08-26_explicit_tt_normal_form_kernel.md`
- `research/derivations/2026-08-26_canonical_normal_form_graph_and_zero_mode.md`
