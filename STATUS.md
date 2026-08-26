# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante, mais sa version **locale finite-jet** est exclue au 2PM pour le common TT générique. Le test de résonance réelle radiative passe : les résonances non nulles sont collinéaires et le vrai source TT quadratique s'annule sur cette surface. Le vertex complexe à trois gravitons de GR exclut toutefois un graphe bilinéaire différentiel local de nombre fini de dérivées. La voie la plus locale restante est un **graphe pseudodifférentiel/nonlocal sur tranche**. Un calcul explicite montre que son noyau TT bilinéaire est d'**ordre pseudodifférentiel zéro** et régulier sur les résonances collinéaires non nulles ; le vrai danger se déplace vers les limites soft et le secteur `K=0` (charges/backreaction/memory).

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

## Nouveau résultat positif — noyau TT explicite

Pour les modes non résonants, et après annulation amovible sur les résonances collinéaires non nulles,

\[
F_2^{TT}=\frac{2A^{TT}}{D}
\]

(dans les conventions du benchmark), avec `A^TT` le cross-source Einstein projeté et `D=Ω²-|K|²`.

Pour les quatre canaux de polarisation `++→+`, `+×→×`, `×+→×`, `××→+`, le facteur résonant s'annule exactement. Les kernels obtenus sont homogènes de degré zéro sous

\[
(p,q)\mapsto(\lambda p,\lambda q).
\]

Donc la reconstruction radiative 2PM survivante est naturellement un **opérateur bilinéaire pseudodifférentiel d'ordre zéro** : nonlocal sur tranche, mais sans croissance UV supplémentaire dans ce benchmark.

Les limites collinéaires non nulles sont finies. Les singularités restantes sont soft/IR (`1/p`, `1/q`, `1/|K|`) et surtout le corner

\[
K=0,
\]

qui correspond au secteur DC/backreaction/charges/memory et doit être traité séparément des ondes TT radiatives.

## Frontière centrale

Déterminer si ce graphe pseudodifférentiel peut rester :

- un graphe symplectique d'un seul phase space ;
- compatible avec HDA/Dirac parentale ;
- compatible avec la graduation JSG ;
- sans acausalité physique ni nouvelle paire homogène ;
- dérivable éventuellement d'un **parent local sur une géométrie globale/two-sheet**, même si la reconstruction réduite est spatialement nonlocale.

## Prochaine passe

1. Reconstituer le momentum common `π_k` à partir du même noyau et tester l'invariance/symplecticité du graphe `(k,π_k)=F_2(q,p)`.
2. Analyser les limites soft dans des variables gauge-invariantes.
3. Traiter `K=0` avec contraintes Hamiltonienne/momentum + ADM/Bondi charges/memory.
4. Vérifier si les singularités `1/p`, `1/q`, `1/|K|` disparaissent quand le secteur contraint non-TT complet est réintroduit.
5. Chercher un parent local dont la réduction produit ce noyau d'ordre zéro sans insérer une nonlocalité fondamentale dans l'action matière.

Détails :
- `research/derivations/2026-08-26_scalar_constraint_hda_pass1.md`
- `research/derivations/2026-08-26_scalar_constraint_hda_pass2.md`
- `research/derivations/2026-08-26_common_sector_multiplier_no_go.md`
- `research/derivations/2026-08-26_real_resonance_and_local_graph_no_go.md`
- `research/derivations/2026-08-26_explicit_tt_normal_form_kernel.md`
