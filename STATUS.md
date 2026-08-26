# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante, mais sa version **locale finite-jet** vient d'être fortement réduite. Le test 2PM de résonance réelle radiative passe : les résonances non nulles de trois ondes gravitationnelles réelles sont collinéaires et le vrai source TT quadratique s'annule sur cette surface. En revanche, le vertex complexe à trois gravitons de GR est non nul ; par auto-adjonction du linéarisé Einstein / invariance de la S-matrix sous redéfinitions locales, cela exclut un graphe bilinéaire `common = F2(parent,parent)` qui serait un opérateur différentiel local de nombre fini de dérivées. La voie la plus locale qui reste est donc un **graphe de phase space pseudodifférentiel/nonlocal sur tranche**, ou une reconstruction elliptique/de bord/globale, toujours sans seconde paire canonique indépendante.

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

## No-go de reconstruction déjà établis

1. `metric-only` local naturel ;
2. Holst algébrique minimal `g_-[e,ω]` ;
3. `configuration-only + shared normal` non conforme : la HDA force `α² qbar^{ij}=q^{ij}` ;
4. auxiliaire algébrique unique `s=S(g)` ;
5. midpoint `Γ[s]=(Γ_++Γ_-)/2` ;
6. multiplicateur local d'une équation common hyperbolique : mode adjoint + direction cinétique indéfinie ;
7. version first-order `λ(ḱ-F)` : nouvelle paire canonique ;
8. **nouveau : graphe bilinéaire finite-jet local du common TT à 2PM** : exclu par le vertex complexe non nul à trois gravitons.

## Résultat 2PM de résonance réelle

Pour deux ondes TT réelles de modules `p,q` et angle `θ`, `c=cosθ`, les coefficients TT du cross-source quadratique calculés directement contiennent tous le facteur

\[
\boxed{1-c^2}.
\]

Les résonances réelles non nulles satisfont :

- mêmes signes de fréquence : `c=+1` ;
- signes opposés : `c=-1`.

Donc

\[
\boxed{S_2^{TT}|_{\rm real\ resonance}=0}
\]

pour les modes radiatifs non nuls. Le falsificateur « source TT résonant réel non nul » ne tue donc pas la piste.

## Nouveau no-go de localité finite-jet

Supposons un opérateur bilinéaire différentiel local fini `F2` tel que, sur tous les gravitons libres,

\[
G^{(1)}[F_2(h,h)]+G^{(2)}[h,h]
\]

soit pure gauge/constraint dans le TT. En polarisant et en contractant avec un troisième graviton libre, l'auto-adjonction de `G^(1)` annule le terme `G^(1)F2`. Le vertex on-shell cubique devrait donc être nul. Une identité locale finie s'étend analytiquement aux solutions complexifiées. Or l'amplitude complexe Einstein `M3(--+)` est non nulle. Contradiction.

Donc :

\[
\boxed{\text{pas de }F_2\text{ bilinéaire finite-jet local générique pour le common TT}.}
\]

Cela **n'exclut pas** une reconstruction pseudodifférentielle, elliptique, de bord ou globale.

## Route locale réduite restante

Pour les modes non résonants/résonances réelles amovibles, construire formellement

\[
F_2^{TT}(k_1,k_2)=-\frac{S_2^{TT}(k_1,k_2)}{D(k_1,k_2)}.
\]

Le calcul montre que les singularités collinéaires non nulles sont amovibles. Mais ce `F2` est génériquement **pseudodifférentiel/nonlocal sur tranche**, pas un tenseur à nombre fini de dérivées.

Le corner `K=0` (mode + conjugué) reste séparé : backreaction DC, charges, constraints, memory. Le projecteur TT ordinaire y est singulier et Bondi/ADM montrent déjà un common non trivial.

## Frontière centrale

Déterminer si la reconstruction pseudodifférentielle/nonlocale sur tranche peut rester :

- un graphe symplectique d'un seul phase space ;
- compatible avec la HDA/Dirac parentale ;
- compatible avec la graduation JSG ;
- sans acausalité physique ni nouvelle paire homogène ;
- éventuellement issue d'un **parent local sur une géométrie globale/two-sheet**, même si le map réduit sur une feuille est nonlocal.

## Prochaine passe

1. Construire explicitement le noyau bilinéaire `F2^TT` en variables ADM réduites et analyser son ordre pseudodifférentiel.
2. Vérifier la limite collinéaire après division par le dénominateur de vague.
3. Traiter séparément `K=0` avec contraintes Hamiltonienne/momentum + Bondi charges/memory.
4. Tester la symplecticité du graphe `(k,π_k)=F2(q,p)`.
5. Si le noyau requiert une nonlocalité temporelle ou possède une singularité IR non contrôlable, enregistrer le no-go correspondant.

Détails :
- `research/derivations/2026-08-26_scalar_constraint_hda_pass1.md`
- `research/derivations/2026-08-26_scalar_constraint_hda_pass2.md`
- `research/derivations/2026-08-26_common_sector_multiplier_no_go.md`
- `research/derivations/2026-08-26_real_resonance_and_local_graph_no_go.md`
