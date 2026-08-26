# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante. La version locale finite-jet est exclue au 2PM pour le common TT, mais le secteur radiatif non nul admet formellement un graphe canonique pseudodifférentiel et une involution antichrone habillée. **Nouvelle correction importante : le quartique/3PM n'est pas le prochain no-go.** La parité Hamiltonienne impose que tout terme quartique effectif soit compatible avec l'involution renversante. Le premier nouvel obstacle radiatif possible apparaît à l'ordre **quintique / 4PM**, via la partie résonante à cinq ondes.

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

## Secteur radiatif 2PM : graphe canonique pseudodifférentiel

Le vrai cross-source TT quadratique s'annule sur les résonances réelles non nulles de trois ondes. Le noyau formel

\[
F_2^{TT}=\frac{2A^{TT}}{D}
\]

est d'ordre pseudodifférentiel zéro et régulier sur les résonances collinéaires non nulles.

Le momentum common est fixé par invariance du graphe ; en variables TT normalisées :

\[
\pi_{12}=-i(\sigma_1\omega_1+\sigma_2\omega_2)k_{12}.
\]

L'anti-symplecticité implique localement l'existence d'un générateur cubique :

\[
K_2=\frac{\delta G_3}{\delta p},
\qquad
P_2=-\frac{\delta G_3}{\delta q},
\]

et l'équation homologique devient

\[
\{H_2,G_3\}=-H_3^{rad}.
\]

Avec `T=exp(X_G3)` :

\[
R_{dress}=T^{-1}R_0T,
\qquad
R_0(q,p)=(-q,p),
\]

est formellement une involution anti-symplectique renversante jusqu'au cubic/2PM dans le secteur radiatif non nul.

## Nouveau résultat — règle de parité Hamiltonienne

Dans un chart canonique time-reversal symmetric, la GR vide satisfait `H∘T=H` avec `T(q,p)=(q,-p)`. Comme

\[
R_0(q,p)=(-q,p)=S\circ T(q,p),
\]

où `S(q,p)=(-q,-p)`, chaque terme homogène du Hamiltonien satisfait

\[
\boxed{H_n\circ R_0=(-1)^nH_n.}
\]

Pour une anti-symplecticité,

\[
\{F,G\}\circ R_0=-\{F\circ R_0,G\circ R_0\}.
\]

Le générateur cubique `G3` peut être choisi **even** sous `R0`. Après sa transformation :

\[
\boxed{H'_4=H_4+\frac12\{H_3,G_3\}}
\]

est automatiquement **even** sous `R0`.

### Conclusion

\[
\boxed{\text{Les résonances quatre-ondes ne sont pas une obstruction de symétrie.}}
\]

Elles peuvent rester physiquement non nulles : leur parité est exactement celle permise par l'involution renversante.

Si l'on normalise le quartique non résonant, le générateur `G4` est odd sous `R0`.

## Premier nouvel obstacle possible : quintique / 4PM

Après élimination du cubic non résonant, tout le degré cinq effectif reste `R0`-odd. En séparant

\[
H^{eff}_5=Z_5+H_{5,nr},
\]

le générateur `G5` peut éliminer seulement la partie non résonante. La partie résonante satisfait

\[
\boxed{Z_5\circ R_0=-Z_5.}
\]

Pour qu'un `R0` normal-formé reste une reversing symmetry stationnaire à cet ordre, il faut donc

\[
\boxed{Z_5=0.}
\]

C'est le premier nouveau test radiatif après le PASS cubic.

Les résonances réelles cinq-ondes sont génériquement non collinéaires (`2→3` massless). Les amplitudes tree Einstein à cinq gravitons sont connues non nulles. Cela constitue une forte alerte que `Z5` soit non nul, mais **ce n'est pas encore PROVED_HERE** car notre dressing `G3/G4` est pseudodifférentiel et l'équivalence de scattering sous cette transformation doit être démontrée.

## Secteur `K=0`

Le zero/soft sector reste séparé du TT radiatif : contraintes ADM, charges, Bondi mass/angular momentum, memory et données de bord. Le flux quadratique peut être even alors que la charge masse reste JSG-odd.

## Architecture 2PM/3PM actuelle en trois canaux

1. **Radiatif non nul TT** : graphe canonique pseudodifférentiel normal-form ; quartique resonant permis.
2. **Scalar/longitudinal** : contraintes Hamiltonienne/momentum, reconstruction elliptique après gauge fixing.
3. **Zero/soft/charges** : ADM/Bondi charges, balance laws, memory et données asymptotiques/deck.

## Frontière centrale

Le prochain test vraiment discriminant de la **time-independent dressed antichrony** est maintenant le quintique/4PM :

1. construire `H5_eff` dans la même convention canonique que `G3` ;
2. extraire sa partie résonante `Z5` ;
3. l'évaluer sur un vrai `2→3` graviton scattering réel non collinéaire ;
4. démontrer si le dressing pseudodifférentiel est asymptotiquement identité/scattering-equivalent ;
5. si `Z5≠0`, enregistrer un no-go pour la **conjugaison antichrone stationnaire par dressing canonique** au-delà du 3PM, sans pour autant réfuter la plus générale architecture à deux reconstructions sur un seul phase space.

Détails :
- `research/derivations/2026-08-26_canonical_normal_form_graph_and_zero_mode.md`
- `research/derivations/2026-08-26_quartic_parity_pass_and_quintic_resonance_test.md`
