# Claims ledger

Chaque entrée a exactement un statut.

| ID | Statut | Claim |
|---|---|---|
| BJ-C001 | PROVED_HERE | Compatibilité Born bloc-diagonale `H η_s^{-1} H=η_s` implique `g_-=s^T g_+^{-1}s`. |
| BJ-C002 | PROVED_HERE | Avec `A=g_+^{-1}s`, `g_-=A^Tg_+A` et `J=sqrt(|g_-|/|g_+|)=|det A|`. |
| BJ-C003 | PROVED_HERE | À soldering fixe, `δg_-=-A^T(δg_+)A`. |
| BJ-C004 | PROVED_HERE | Pour soldering dynamique, `δg_-=-A^Tδg_+A+(δs)^TA+A^Tδs`. |
| BJ-C005 | PROVED_HERE | Le transport Bianchi correct entre deux connexions contient les termes de différence de connexion et le facteur `J`; un transport scalaire universel naïf est insuffisant. |
| BJ-C006 | PROVED_HERE | Si `g_±[z]` sont Diff-équivariantes, le source chain-rule est automatiquement compatible avec l'identité de Noether/Bianchi parentale sur shell matière. |
| BJ-C007 | PROVED_HERE | Aucun map local Diff-naturel algébrique construit avec `g` seul ne peut avoir tangent `DF=-I` au vide ; il faut structure supplémentaire, nonlocalité/bord ou phase-space map. |
| BJ-C008 | PROVED_HERE | Localement, quand le logarithme relatif existe, `g_±=g0 exp(±X)` et `g_-=g0 g_+^{-1} g0`. |
| BJ-C009 | PROVED_HERE | En ADM à 2PM, les contraintes ne fixent pas le TT common ; l'évolution peut forcer un TT common sans ajouter de donnée TT homogène indépendante. |
| BJ-C010 | REFUTED | « Tout common est constraint-only et sans TT ». |
| BJ-C011 | PROVED_HERE | Le critère DOF correct est l'absence de nouvelle paire TT homogène indépendante, pas l'absence de composantes TT. |
| BJ-C012 | REFUTED | Une conjugaison instantanée locale `g_-(t)=F[g_+(t)]` métrique-only est génériquement suffisante. Le 2PM dépend aussi des moments/données de phase. |
| BJ-C013 | REFUTED | Un antipode fixe `z→-z` peut être une symétrie exacte d'un Hamiltonien GR non linéaire avec vertex cubique non nul. |
| BJ-C014 | PROVED_HERE | Si `Θ_t=Φ_t Θ_0 Φ_{-t}`, l'antipode transporté reste une involution (symplectique si `Θ_0` l'est) et sa première correction est pilotée par le vertex cubique. |
| BJ-C015 | SOURCE_JANUS | Le corpus Janus 2007 affirme des métriques conjuguées/non indépendantes et écrit des équations à sources opposées. |
| BJ-C016 | SOURCE_JANUS | Le JSG 2024 distingue les composantes orthochrones/antichrones et donne une action coadjointe où PT inverse `P^μ` tandis que le moment lorentzien suit une graduation différente. |
| BJ-C017 | SOURCE_JANUS | Le programme topologique 2008 utilise un revêtement à deux feuillets/projectif avec flèches de temps antiparallèles dans les régions adjacentes. |
| BJ-C018 | SOURCE_JANUS | Les formulations Janus 2021/2023 utilisent deux métriques, deux géodésiques sectorielles et des sources croisées/pull-over dans les versions développées. |
| BJ-C019 | PROVED_HERE | Deux EH/GR indépendants avec signe cinétique opposé donnent une signature TT indéfinie si les deux spin-2 sont indépendants. |
| BJ-C020 | REFUTED | Une simple somme/différence de deux actions EH antipodales peut fournir simultanément PF sain et vertex cubique GR. |
| BJ-C021 | PROVED_HERE | Un seul Fierz–Pauli/GR parent couplé à deux KG via `g_±=η±h+…` donne au linéaire `T_+-T_-` sans KG de mauvais signe. |
| BJ-C022 | PROVED_HERE | Dans le toy model réduit, `ΔΦ=4πG(ρ_+-ρ_-)` avec `ρ_±>0` produit attraction like-like et répulsion unlike via les géodésiques opposées. |
| BJ-C023 | PROVED_HERE | Dans un système auxiliaire doublé avec forme orientée et conjugaison anti-symplectique, les contraintes `z_-−J(z_+)=0` sont second-class et réduisent exactement une copie gravitationnelle. |
| BJ-C024 | PROVED_HERE | Les contraintes de conjugaison purement gravitationnelles ne modifient pas les brackets canoniques internes des deux matières ; aucune identification `ψ_+=ψ_-` n'est induite. |
| BJ-C025 | PROVED_HERE | Le Hamiltonien réduit contient `H_-[J(z)]` et sa variation produit exactement le terme chain-rule `DJ^† dH_-`. |
| BJ-C026 | PROVED_HERE | Sous équivariance, Gauss/Lorentz diagonal préserve le graphe de conjugaison. |
| BJ-C027 | PROVED_HERE | Sous équivariance, les Diff spatiales diagonales préservent le graphe et leur algèbre survit après réduction. |
| BJ-C028 | PROVED_HERE | Comptage conditionnel Ashtekar–Barbero auxiliaire : après conjugaison second-class + Gauss + Diff spatiales, il reste 6 dimensions de phase ; une unique contrainte scalaire first-class fermerait à 4 = 2 DOF. |
| BJ-C029 | CONJECTURE | Il existe une formulation Cartan/Holst locale et Diff/Lorentz équivariante réalisant les deux reconstructions sans second spin-2. |
| BJ-C030 | CONJECTURE | L'unique scalar constraint parent ferme sous Dirac bracket avec la HDA diagonale correcte. |
| BJ-C031 | PROVED_HERE | Benchmark Kerr : `(M,a)→(-M,-a)` implique `(M,J)→(-M,J)` et respecte la graduation JSG sur masse/spin. |
| BJ-C032 | PROVED_HERE | Pour Kerr principal, `Ψ2(-M,-a;R)=-conj(Ψ2(M,a;R))` lorsqu'on replie les deux asymptotiques sur un même rayon positif. |
| BJ-C033 | PROVED_HERE | Le changement de feuille Kerr antichrone considéré envoie le tetrad de Kinnersley sur son opposé local `R=-I4` dans le représentant choisi. |
| BJ-C034 | PROVED_HERE | L'équation séparée de Teukolsky est covariante sous le map local `(M,a,r,ω,m,s)→(-M,-a,-r,-ω,m,s)` dans les conventions utilisées. |
| BJ-C035 | REFUTED | La covariance locale Teukolsky implique une équivalence automatique des problèmes QNM des deux branches. |
| BJ-C036 | PROVED_HERE | La contrainte radiale Bondi pour `β` est quadratique dans le courant relatif et produit un common even sans nouveau mode radiatif. |
| BJ-C037 | PROVED_HERE | L'inversion du metric angular Bondi est affine aux ordres suivants : les données Coulombiennes et les corrections de connexion empêchent une parité globale naïve de chaque variable. |
| BJ-C038 | CONJECTURE | Dynamic soldering et corrections affines de connexion dans la récursion Bondi sont deux expressions du même mécanisme géométrique. |
| BJ-C039 | REFUTED | Le double cover topologique seul réduit le nombre de DOF gravitationnels. |
| BJ-C040 | REFUTED | L'action fondamentale naïve `∫sqrt(|s|) Tr(Q^2)` fournit à elle seule une complétion GR/Janus saine. |
| BJ-C041 | PROVED_HERE | Une reconstruction `g_-[e,ω]` locale, algébrique, sans dérivées ni tenseur interne supplémentaire ne peut dépendre de `ω` à cause de sa transformation Lorentz inhomogène ; elle se réduit donc à `c e^Tηe`. |
| BJ-C042 | PROVED_HERE | Dans la sous-classe `configuration-only + shared normal`, la fermeture d'une unique HDA pour une matière minimale exige `α^2 qbar^{ij}=q^{ij}`, donc une métrique effective conforme au parent. |
| BJ-C043 | PROVED_HERE | Une dépendance ultralocale `qbar(q,p)` ne répare pas ce mismatch dans le sous-secteur homogène/frozen-coefficient : la condition conforme réapparaît pour `π` et `∂φ` constants arbitraires. |
| BJ-C044 | PROVED_HERE | Pour deux métriques sur la même hypersurface, une déformation normale parentale se décompose sectoriellement en lapse + shift : `n=α_± n_± + b_±^i e_i`; le scalar generator matière parent contient donc `H_{⊥,±}[α_±N]+D_±[b_±N]`. |
| BJ-C045 | CONJECTURE | La fermeture non conforme peut être sauvée par le pullback lapse/shift dépendant de l'état et les termes de réaction des contraintes second-class dans un parent auxiliaire à un seul kinetic gravitationnel. |
| BJ-C046 | PROVED_HERE | Le pullback état-dépendant des paramètres lapse/shift doit satisfaire une identité de morphisme de l'algebroïde des déformations d'hypersurface, incluant les termes `(R_u Φ)v-(R_v Φ)u`; le test frozen-coefficient omet précisément ces termes. |
| BJ-C047 | KNOWN_THEOREM | Si un parent local manifestement Diff-covariant à une seule jauge existe et que son secteur auxiliaire est purement second-class, la réduction de Dirac conserve les générateurs Diff first-class et leur fermeture ; le vrai verrou devient donc l'existence de la reconstruction covariante sans second DOF. |
| BJ-C048 | PROVED_HERE | Un auxiliaire tensoriel purement algébrique, sans dérivées, unique et Diff-covariant, éliminé localement comme `s=S(g)`, redonne un map naturel `g_- = c g` et ne peut produire `Dg_-=-Dg_+` au vide. |
| BJ-C049 | REFUTED | La condition différentielle naïve `Γ[s]=(Γ[g_+]+Γ[g_-])/2` peut définir le midpoint common générique. À 2PM le `s_2` s'annule et il reste une contrainte quadratique non nulle sur un simple TT `h_xx=f(z), h_yy=-f(z)`. |
| BJ-C050 | CONJECTURE | Le common sector pourrait être imposé comme équation de reconstruction différentielle `E_even[s,X]=0` sans données homogènes indépendantes, tandis que `E_odd` porte l'unique graviton ; la localité et le comptage DOF de cette implémentation restent à démontrer. |
| BJ-C051 | REFUTED | Imposer une équation common hyperbolique `E k=J_2` par un multiplicateur local ordinaire `λ(Ek-J_2)` ne donne pas une reconstruction sans DOF : l'équation adjointe `Eλ=0` apparaît et le TT principal diagonalise en deux opérateurs spin-2 de signes opposés. |
| BJ-C052 | PROVED_HERE | Une reconstruction différentielle sélectionnée par conditions retarded/advanced supprime les solutions homogènes seulement au prix d'une relation nonlocale en temps `k=G J_2`; elle n'est pas un map local Markovien de phase space. |
| BJ-C053 | PROVED_HERE | Une implémentation first-order `λ(\dot k-F)` fait de `λ` le momentum canonique de `k` et ajoute donc une paire locale ; elle ne résout pas le comptage. |
| BJ-C054 | PROVED_HERE | À l'ordre quadratique, l'existence d'un graphe invariant local `w=F_2(z,z)` est équivalente à l'équation homologique `F_2(Az,z)+F_2(z,Az)-B F_2(z,z)=S_2(z,z)`. |
| BJ-C055 | CONJECTURE | Le test décisif local 2PM est la projection TT du vrai source GR sur les résonances `σ1ω1+σ2ω2=σω12`; une projection résonante non nulle exclurait un graphe bilinéaire local borné. |
| BJ-C056 | PROVED_HERE | Pour le benchmark d'une seule onde plane plus `h_xx=f(t,z), h_yy=-f(t,z)` satisfaisant l'équation linéaire, un développement direct donne `G^(2)_xx-G^(2)_yy=0`; ce cas collinéaire ne peut donc servir de contre-exemple au test TT résonant générique. |