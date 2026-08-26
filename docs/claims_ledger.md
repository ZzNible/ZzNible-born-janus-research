# Claims ledger

Chaque entrée a exactement un statut.

| ID | Statut | Claim |
|---|---|---|
| BJ-C001 | PROVED_HERE | Compatibilité Born bloc-diagonale `H η_s^{-1} H=η_s` implique `g_-=s^T g_+^{-1}s`. |
| BJ-C002 | PROVED_HERE | Avec `A=g_+^{-1}s`, `g_-=A^Tg_+A` et `J=sqrt(|g_-|/|g_+|)=|det A|`. |
| BJ-C003 | PROVED_HERE | À `s` fixe, `δg_-=-A^Tδg_+A`. |
| BJ-C004 | PROVED_HERE | Pour soldering dynamique, `δg_-=-A^Tδg_+A+(δs)^TA+A^Tδs`. |
| BJ-C005 | PROVED_HERE | Le transport Bianchi correct entre deux connexions contient les termes de différence de connexion et le facteur `J`; un transport scalaire universel naïf est insuffisant. |
| BJ-C006 | PROVED_HERE | Si `g_±[z]` sont Diff-équivariantes, le source chain-rule est compatible avec l'identité de Noether/Bianchi parentale sur shell matière. |
| BJ-C007 | PROVED_HERE | Aucun map local Diff-naturel algébrique construit avec `g` seul ne peut avoir tangent `DF=-I` au vide ; il faut structure supplémentaire, nonlocalité/bord ou phase-space map. |
| BJ-C008 | PROVED_HERE | Localement, quand le logarithme relatif existe, `g_±=g0 exp(±X)` et `g_-=g0 g_+^{-1} g0`. |
| BJ-C009 | PROVED_HERE | En ADM à 2PM, l'évolution peut forcer un TT common sans ajouter de donnée TT homogène indépendante. |
| BJ-C010 | REFUTED | « Tout common est constraint-only et sans TT ». |
| BJ-C011 | PROVED_HERE | Le critère DOF correct est l'absence de nouvelle paire TT homogène indépendante, pas l'absence de composantes TT. |
| BJ-C012 | REFUTED | Une conjugaison instantanée locale `g_-(t)=F[g_+(t)]` métrique-only est génériquement suffisante. |
| BJ-C013 | REFUTED | Un antipode fixe `z→-z` peut être une symétrie exacte d'un Hamiltonien GR non linéaire avec vertex cubique non nul. |
| BJ-C014 | PROVED_HERE | Si `Θ_t=Φ_t Θ_0 Φ_{-t}`, l'antipode transporté reste une involution et sa première correction est pilotée par le vertex cubique. |
| BJ-C015 | SOURCE_JANUS | Le corpus Janus 2007 affirme des métriques conjuguées/non indépendantes et écrit des équations à sources opposées. |
| BJ-C016 | SOURCE_JANUS | Le JSG 2024 donne une graduation où `P^μ` est odd sous PT tandis que le moment lorentzien est even dans le pattern pertinent. |
| BJ-C017 | SOURCE_JANUS | Le programme topologique 2008 utilise un revêtement à deux feuillets/projectif avec flèches de temps antiparallèles. |
| BJ-C018 | SOURCE_JANUS | Les formulations Janus modernes utilisent deux métriques, deux géodésiques sectorielles et des sources croisées/pull-over. |
| BJ-C019 | PROVED_HERE | Deux EH/GR indépendants avec signe cinétique opposé donnent une signature TT indéfinie si les deux spin-2 sont indépendants. |
| BJ-C020 | REFUTED | Une simple somme/différence de deux actions EH antipodales peut fournir simultanément PF sain et vertex cubique GR. |
| BJ-C021 | PROVED_HERE | Un seul Fierz–Pauli/GR parent couplé à deux KG via `g_±=η±h+…` donne au linéaire `T_+-T_-` sans KG de mauvais signe. |
| BJ-C022 | PROVED_HERE | Dans le toy model réduit, `ΔΦ=4πG(ρ_+-ρ_-)` avec `ρ_±>0` produit attraction like-like et répulsion unlike. |
| BJ-C023 | PROVED_HERE | Dans un système auxiliaire doublé avec forme orientée et conjugaison anti-symplectique, les contraintes `z_-−J(z_+)=0` sont second-class et réduisent exactement une copie gravitationnelle. |
| BJ-C024 | PROVED_HERE | Les contraintes de conjugaison purement gravitationnelles ne modifient pas les brackets canoniques internes des deux matières. |
| BJ-C025 | PROVED_HERE | Le Hamiltonien réduit contient `H_-[J(z)]` et sa variation produit le terme chain-rule `DJ^† dH_-`. |
| BJ-C026 | PROVED_HERE | Sous équivariance, Gauss/Lorentz diagonal préserve le graphe de conjugaison. |
| BJ-C027 | PROVED_HERE | Sous équivariance, les Diff spatiales diagonales préservent le graphe et leur algèbre survit après réduction. |
| BJ-C028 | PROVED_HERE | Comptage Ashtekar–Barbero conditionnel : conjugaison second-class + Gauss + Diff spatiales laissent 6 dimensions de phase ; une unique scalar constraint first-class donnerait 4 = 2 DOF. |
| BJ-C029 | CONJECTURE | Il existe une formulation Cartan/Holst Diff/Lorentz équivariante réalisant les deux reconstructions sans second spin-2. |
| BJ-C030 | CONJECTURE | L'unique scalar constraint parent ferme sous Dirac bracket avec la HDA diagonale correcte. |
| BJ-C031 | PROVED_HERE | Benchmark Kerr : `(M,a)→(-M,-a)` implique `(M,J)→(-M,J)`. |
| BJ-C032 | PROVED_HERE | Pour Kerr principal, `Ψ2(-M,-a;R)=-conj(Ψ2(M,a;R))` lorsque les asymptotiques sont repliés au même rayon positif. |
| BJ-C033 | PROVED_HERE | Le changement de feuille Kerr antichrone considéré envoie le tetrad de Kinnersley sur son opposé local `R=-I4` dans le représentant choisi. |
| BJ-C034 | PROVED_HERE | L'équation séparée de Teukolsky est covariante sous `(M,a,r,ω,m,s)→(-M,-a,-r,-ω,m,s)` dans les conventions utilisées. |
| BJ-C035 | REFUTED | La covariance locale Teukolsky implique une équivalence automatique des problèmes QNM des deux branches. |
| BJ-C036 | PROVED_HERE | La contrainte radiale Bondi pour `β` est quadratique dans le courant relatif et produit un common even sans nouveau mode radiatif. |
| BJ-C037 | PROVED_HERE | L'inversion du metric angular Bondi est affine aux ordres suivants ; les données Coulombiennes empêchent une parité globale naïve de chaque variable. |
| BJ-C038 | CONJECTURE | Dynamic soldering et corrections affines de connexion dans Bondi sont deux expressions du même mécanisme géométrique. |
| BJ-C039 | REFUTED | Le double cover topologique seul réduit le nombre de DOF gravitationnels. |
| BJ-C040 | REFUTED | L'action fondamentale naïve `∫sqrt(|s|) Tr(Q^2)` fournit à elle seule une complétion GR/Janus saine. |
| BJ-C041 | PROVED_HERE | Une reconstruction `g_-[e,ω]` locale algébrique sans dérivées ni tenseur interne supplémentaire se réduit à `c e^Tηe`. |
| BJ-C042 | PROVED_HERE | Dans la sous-classe `configuration-only + shared normal`, la fermeture d'une unique HDA exige `α^2 qbar^{ij}=q^{ij}`, donc une métrique effective conforme. |
| BJ-C043 | PROVED_HERE | Une dépendance ultralocale `qbar(q,p)` ne répare pas ce mismatch dans le sous-secteur homogène/frozen-coefficient. |
| BJ-C044 | PROVED_HERE | Une déformation normale parentale se décompose sectoriellement en lapse + shift : `n=α_±n_±+b_±^ie_i`; le scalar generator matière contient `H_{⊥,±}[α_±N]+D_±[b_±N]`. |
| BJ-C045 | CONJECTURE | La fermeture non conforme peut être sauvée par le pullback lapse/shift dépendant de l'état et les réactions des contraintes second-class dans un parent à un seul kinetic gravitationnel. |
| BJ-C046 | PROVED_HERE | Le pullback état-dépendant des lapse/shift satisfait une identité de morphisme de l'algebroïde HDA incluant `(R_uΦ)v-(R_vΦ)u`. |
| BJ-C047 | KNOWN_THEOREM | Un parent local manifestement Diff-covariant avec auxiliaires purement second-class conserve les générateurs Diff first-class après réduction de Dirac. |
| BJ-C048 | PROVED_HERE | Un auxiliaire tensoriel purement algébrique, unique et Diff-covariant, éliminé comme `s=S(g)`, redonne un map naturel `g_-=cg` et ne peut produire `Dg_-=-Dg_+`. |
| BJ-C049 | REFUTED | La condition `Γ[s]=(Γ[g_+]+Γ[g_-])/2` peut définir le midpoint common générique. |
| BJ-C050 | CONJECTURE | Le common sector peut peut-être être reconstruit sans données homogènes indépendantes via une structure différentielle/nonlocale/topologique ; la localité exacte reste ouverte. |
| BJ-C051 | REFUTED | Imposer une équation common hyperbolique `E k=J_2` par multiplicateur local `λ(Ek-J_2)` introduit l'équation adjointe `Eλ=0` et des modes spin-2 supplémentaires. |
| BJ-C052 | PROVED_HERE | Une reconstruction retarded/advanced sélectionne la solution forcée au prix d'une relation nonlocale en temps. |
| BJ-C053 | PROVED_HERE | Une implémentation first-order `λ(\dot k-F)` fait de `λ` le momentum de `k` et ajoute une paire locale. |
| BJ-C054 | PROVED_HERE | À l'ordre quadratique, un graphe invariant `w=F_2(z,z)` doit satisfaire `F_2(Az,z)+F_2(z,Az)-BF_2(z,z)=S_2(z,z)`. |
| BJ-C055 | PROVED_HERE | Pour deux ondes TT réelles génériques, le cross-source TT quadratique porte un facteur `1-c^2`; les résonances réelles non nulles ont donc source TT nul. |
| BJ-C056 | PROVED_HERE | Le benchmark d'une seule onde plane collinéaire plus donne `G^(2)_xx-G^(2)_yy=0`. |
| BJ-C057 | KNOWN_THEOREM | Les trois impulsions massless réelles on-shell d'un processus 3-points non nul en 4D Minkowski sont collinéaires ; l'amplitude réelle 3-points s'annule alors que la complexification permet des amplitudes non nulles. |
| BJ-C058 | PROVED_HERE | Aucun `F_2` bilinéaire finite-jet local ne peut satisfaire génériquement `G^(1)F_2+G^(2)=pure gauge/constraint` sur tous les gravitons libres, car cela annulerait l'amplitude complexe Einstein `M3(--+)`. |
| BJ-C059 | PROVED_HERE | Pour les modes non résonants, un noyau formel `F_2^{TT}=-S_2^{TT}/D` peut être défini et prolongé régulièrement aux résonances réelles non nulles ; il est pseudodifférentiel/nonlocal sur tranche. |
| BJ-C060 | PROVED_HERE | Le corner `K=0` issu d'un mode et de son conjugué est distinct du radiatif 3-onde : le projecteur TT y dégénère et il porte backreaction DC/charges/memory. |
| BJ-C061 | PROVED_HERE | Si `k=K_2(z,z)` définit le common coordinate sur le phase space radiatif, l'invariance du graphe fixe son momentum `π=P_2(z,z)` ; en variables TT normalisées, `π_12=-i(σ_1ω_1+σ_2ω_2)k_12`. Aucune nouvelle donnée de Cauchy n'est ajoutée. |
| BJ-C062 | PROVED_HERE | Dans les variables common/relative orientées `q_±=k±q`, `p_±=p±π`, la forme doublée vaut `Ω_D=Ω_rel+Ω_com`; le sheet map linéaire agit `(q,p;k,π)→(-q,p;k,-π)` et est anti-symplectique. |
| BJ-C063 | PROVED_HERE | Pour un graphe quadratique `k=K_2(q,p), π=P_2(q,p)`, l'anti-symplecticité du map `+→-` impose `δK_2∧δp+δq∧δP_2=0`, donc localement `K_2=δG_3/δp`, `P_2=-δG_3/δq`: le common graph est généré par un fonctionnel canonique cubique. |
| BJ-C064 | PROVED_HERE | Dans le secteur radiatif non nul, l'équation de graphe canonique se réduit formellement à l'équation de normal form `{H_2,G_3}=-H_3^{rad}` ; l'absence de résonance réelle 3-onde non nulle avec vertex TT permet une solution pseudodifférentielle formelle. |
| BJ-C065 | PROVED_HERE | Si `T=exp(X_{G3})` et `R_0(q,p)=(-q,p)`, alors `R_dress=T^{-1}R_0T` est une involution anti-symplectique ; dans le secteur radiatif normal-formé elle fournit une conjugaison renversante non linéaire jusqu'au 2PM/cubique, sous les hypothèses de la construction. |
| BJ-C066 | PROVED_HERE | Un graphe common `F_2=O(z^2)` dans l'espace étendu reste symplectique près du vide : `iota^*Ω_D=Ω_rel+F_2^*Ω_com` reste non dégénérée ; il n'est pas nécessaire d'exiger `F_2^*Ω_com=0`. |
| BJ-C067 | PROVED_HERE | Le zero mode de la contrainte ADM quadratique est une donnée de charge/bord : pour données localisées, l'équation elliptique produit un tail `1/r` dont le coefficient est la correction quadratique de masse/énergie ADM ; sur une tranche compacte il devient une condition globale de solvabilité/background shift. |
| BJ-C068 | PROVED_HERE | Dans le matching Bondi-Janus établi, le flux énergétique quadratique est even mais la masse Bondi/ADM reste JSG-odd via `m_-(u)=-m_+(-u)` ; la parité d'une charge intégrée n'est donc pas déterminée par le seul ordre perturbatif. |
| BJ-C069 | CONJECTURE | La reconstruction 2PM complète est stratifiée en trois canaux : radiatif TT pseudodifférentiel canonique, scalar/longitudinal elliptique contraint, et zero/soft/charges déterminé par ADM/Bondi/boundary/deck data. |
| BJ-C070 | CONJECTURE | Le prochain obstruction radiatif majeur peut apparaître au quartique/3PM, où de vraies résonances quatre-ondes existent et peuvent empêcher un `R_dress` stationnaire compatible avec la graduation Janus. |
