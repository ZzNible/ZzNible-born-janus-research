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
| BJ-C014 | PROVED_HERE | Si `Θ_t=Φ_t Θ_0 Φ_{-t}`, l'antipode transporté reste une involution et sa première correction est pilotée par le vertex cubique. |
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
| BJ-C028 | PROVED_HERE | Comptage conditionnel Ashtekar–Barbero : après conjugaison second-class + Gauss + Diff spatiales, une unique scalar constraint first-class fermerait à 2 DOF. |
| BJ-C029 | CONJECTURE | Il existe une formulation Cartan/Holst Diff/Lorentz équivariante réalisant les deux reconstructions sans second spin-2. |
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
| BJ-C041 | PROVED_HERE | Une reconstruction `g_-[e,ω]` locale, algébrique, sans dérivées ni tenseur interne supplémentaire ne peut dépendre de `ω`; elle se réduit à `c e^Tηe`. |
| BJ-C042 | PROVED_HERE | Dans la sous-classe `configuration-only + shared normal`, une unique HDA pour une matière minimale exige `α^2 qbar^{ij}=q^{ij}`. |
| BJ-C043 | PROVED_HERE | Une dépendance ultralocale `qbar(q,p)` ne répare pas ce mismatch dans le sous-secteur homogène/frozen-coefficient. |
| BJ-C044 | PROVED_HERE | Pour deux métriques sur la même hypersurface, une déformation normale parentale se décompose sectoriellement en lapse + shift. |
| BJ-C045 | CONJECTURE | La fermeture non conforme peut être sauvée par le pullback lapse/shift dépendant de l'état et les termes de réaction second-class. |
| BJ-C046 | PROVED_HERE | Le pullback état-dépendant des paramètres lapse/shift doit satisfaire une identité de morphisme de l'algebroïde HDA. |
| BJ-C047 | KNOWN_THEOREM | Si un parent local manifestement Diff-covariant à une seule jauge existe et que son secteur auxiliaire est purement second-class, la réduction de Dirac conserve les générateurs Diff first-class et leur fermeture. |
| BJ-C048 | PROVED_HERE | Un auxiliaire tensoriel purement algébrique unique `s=S(g)` redonne un map naturel `g_-=cg` et ne peut produire `Dg_-=-Dg_+`. |
| BJ-C049 | REFUTED | La condition `Γ[s]=(Γ[g_+]+Γ[g_-])/2` peut définir le midpoint common générique. |
| BJ-C050 | CONJECTURE | Le common sector pourrait être reconstruit sans données homogènes indépendantes via une structure nonlocale/elliptique/de bord. |
| BJ-C051 | REFUTED | Imposer une équation common hyperbolique par multiplicateur local fait apparaître un mode adjoint et des modes spin-2 supplémentaires. |
| BJ-C052 | PROVED_HERE | Une reconstruction retarded/advanced sélectionne la solution forcée au prix d'une relation nonlocale en temps. |
| BJ-C053 | PROVED_HERE | Une implémentation first-order `λ(ḱ-F)` ajoute une paire canonique. |
| BJ-C054 | PROVED_HERE | À l'ordre quadratique, l'existence d'un graphe invariant `w=F_2(z,z)` est équivalente à l'équation homologique. |
| BJ-C055 | PROVED_HERE | Pour deux ondes TT réelles génériques, les coefficients TT du cross-source quadratique portent un facteur `1-c^2`; les résonances radiatives réelles non nulles ont source TT nul. |
| BJ-C056 | PROVED_HERE | Une seule onde plane collinéaire ne fournit pas de contre-exemple au test TT résonant générique. |
| BJ-C057 | KNOWN_THEOREM | Les trois impulsions massless réelles on-shell d'un processus 3-points non nul en 4D Minkowski sont collinéaires ; l'amplitude physique réelle 3-points s'annule, tandis que la complexification permet des amplitudes non nulles. |
| BJ-C058 | PROVED_HERE | Aucun opérateur bilinéaire `F_2` finite-jet local ne peut reconstruire génériquement le common TT ; cela annulerait le vertex cubique complexe Einstein non nul. |
| BJ-C059 | PROVED_HERE | Pour les modes réels non résonants, un noyau formel `F_2^{TT}=-S_2^{TT}/D` existe et est pseudodifférentiel/nonlocal sur tranche. |
| BJ-C060 | PROVED_HERE | Le corner `K=0` est distinct du secteur radiatif 3-onde : il porte backreaction DC/charges/memory. |
| BJ-C061 | PROVED_HERE | L'invariance du graphe fixe le momentum common `π_k` en fonction du même parent state ; il n'est pas une nouvelle donnée de Cauchy. |
| BJ-C062 | PROVED_HERE | L'anti-symplecticité du sheet map au 2PM impose localement `F2=X_G3` pour un générateur cubique canonique `G3`. |
| BJ-C063 | PROVED_HERE | Dans le secteur radiatif non nul, `R_dress=T^{-1}R0T` avec `T=exp(X_G3)` fournit formellement une involution anti-symplectique renversante jusqu'au cubic/2PM. |
| BJ-C064 | PROVED_HERE | Dans un chart canonique time-reversal symmetric de GR, les termes homogènes du Hamiltonien satisfont `H_n∘R0=(-1)^n H_n` pour `R0(q,p)=(-q,p)`. |
| BJ-C065 | PROVED_HERE | Sous une anti-symplecticité, la parité du bracket est `ε_{\{F,G\}}=-ε_F ε_G`. |
| BJ-C066 | PROVED_HERE | Le générateur cubique `G3` éliminant `H3` peut être choisi `R0`-even. |
| BJ-C067 | PROVED_HERE | Le quartique effectif `H4' = H4 + 1/2{H3,G3}` est automatiquement `R0`-even ; les résonances quatre-ondes ne sont donc pas une obstruction à la reversing symmetry. |
| BJ-C068 | PROVED_HERE | Si l'on normalise le quartique non résonant, le générateur `G4` peut être choisi `R0`-odd. |
| BJ-C069 | PROVED_HERE | Le degré cinq effectif est `R0`-odd ; une reversing symmetry stationnaire exige l'annulation de sa partie résonante `Z5`. |
| BJ-C070 | PROVED_HERE | Des résonances réelles cinq-ondes massless non collinéaires existent ; un exemple explicite `2→3` satisfait `k_a^2=0` et `Σk_a=0`. |
| BJ-C071 | KNOWN_THEOREM | Les amplitudes tree Einstein à cinq gravitons sont génériquement non nulles. |
| BJ-C072 | PROVED_HERE | Sur le secteur radiatif hard, le dressing pseudodifférentiel cubique d'ordre zéro est asymptotiquement identité sur les trajectoires libres ; le hard scattering est donc inchangé. |
| BJ-C073 | PROVED_HERE | Après élimination de `H3`, une amplitude tree hard cinq-gravitons non nulle implique `Z5≠0` dans le normal form hard. |
| BJ-C074 | PROVED_HERE | Pour une cinématique réelle explicite `2→3` et l'hélicité MHV `--+++`, une évaluation KLT donne une amplitude cinq-gravitons non nulle (`M5=-108` à normalisation globale supprimée). |
| BJ-C075 | REFUTED | Il existe une exacte involution anti-symplectique stationnaire, asymptotiquement triviale sur le hard sector, obtenue par canonical dressing de `R0(q,p)=(-q,p)` et compatible avec toute la dynamique radiative Einstein. |
| BJ-C076 | PROVED_HERE | Le no-go hard `Z5≠0` ne réfute pas l'architecture générale à deux reconstructions `E_±[z]` sur un seul phase space. |
| BJ-C077 | PROVED_HERE | Pour deux readouts `g_±=C±R`, la diagonal-Diff covariance impose `r1'=r1` et `r2'=r2+2 L_{xi1} r1`. |
| BJ-C078 | PROVED_HERE | Une gauge-slice reconstruction `(hat c2,hat r2)` admet un lift tensoriel local par `C=e^{L_X}hat C`, `R=e^{L_X}hat R`, sans nouvelle paire canonique. |
| BJ-C079 | PROVED_HERE | Dans le secteur pure-odd minimal, `hat r2_TT=0` reste compatible avec un full `r2=2L_{X1}r1`; le choix réduit lui-même reste une hypothèse de completion. |
| BJ-C080 | PROVED_HERE | Le chain-rule exact common/relative est `J_z=1/2(DC)^†(Pi_++Pi_-)+1/2(DR)^†(Pi_+-Pi_-)`. |
| BJ-C081 | PROVED_HERE | Il n'existe pas de projecteur Lorentz-covariant régulier sur le cône nul, construit seulement avec `eta` et `k`, qui annule toutes les directions de jauge tout en gardant les hélicités physiques. |
| BJ-C082 | REFUTED | Le grading radiatif `P_-` peut être un projecteur metric-only, translation-invariant, Lorentz-covariant et régulier on-shell sans structure supplémentaire. |
| BJ-C083 | KNOWN_THEOREM | Pour un champ massless, une projection explicite sur les hélicités physiques nécessite une structure de référence/gauge. |
| BJ-C084 | PROVED_HERE | Le spatial TT projector est un objet de phase space réduit dépendant d'une foliation et non un readout spacetime-Lorentz-covariant. |
| BJ-C085 | PROVED_HERE | Reconstruire un relative metric radiatif depuis Weyl/Riemann linéarisé exige inversion différentielle et données de gauge/bord. |
| BJ-C086 | CONJECTURE | Une voie covariante robuste exige probablement boundary/scattering/deck ou une structure relationnelle. |
| BJ-C087 | PROVED_HERE | Pour les modes spatiaux non nuls, `tau_Y=-1/2 Delta^{-1}pi` et `X_i=Delta^{-1}(partial^j h_ij-1/2 partial_i h)` donnent des coordonnées de jauge gravitationnelles sans nouveau champ. |
| BJ-C088 | PROVED_HERE | Sur le benchmark TT/time-symmetric `q_+=delta+epsilon h`, `q_-=delta-epsilon h`, le mismatch normal-normal HDA frozen vaut `-2 epsilon h^{ij}(N partial_jM-M partial_jN)`. |
| BJ-C089 | PROVED_HERE | Le shift relationnel York a un terme d'état-dépendance antisymétrisé qui vaut exactement le mismatch HDA. |
| BJ-C090 | PROVED_HERE | Le morphisme HDA passe au premier ordre non trivial pour deux déformations normales TT quand le frame momentum-dependent est inclus. |
| BJ-C091 | PROVED_HERE | Ce PASS ne réfute pas le no-go configuration-only ; il montre que la dépendance extrinsic-curvature/history/boundary est la correction minimale. |
| BJ-C092 | PROVED_HERE | Le repair de refoliation via les clocks ADM ajoute zéro nouvelle paire canonique. |
| BJ-C093 | PROVED_HERE | Un pur signe interne `δ_ξψ_-=-L_ξψ_-` ne définit pas une représentation de Diff : `ξ->-ξ` n'est pas un automorphisme de l'algèbre des champs de vecteurs. |
| BJ-C094 | PROVED_HERE | Pour un deck diffeomorphism `τ`, `τ_*[ξ,η]=[τ_*ξ,τ_*η]`; la matière minus peut donc porter la même Diff parentale transportée par `τ_*`. |
| BJ-C095 | PROVED_HERE | Le pull-over lapse/shift géométrique est `Φ_{-,z}=ρ_{-,z}^{-1}∘τ_*∘ρ_{+,z}`; il transporte la même déformation spacetime vers la branche minus. |
| BJ-C096 | PROVED_HERE | Le pull-over géométrique satisfait le morphisme HDA avec les termes d'état-dépendance issus du changement de normales/tangentes. |
| BJ-C097 | PROVED_HERE | Si `g_σ=F_X^*hat g_σ` et `ψ_σ=F_X^*hat ψ_σ`, la variation pure du frame `X` est Noether-triviale modulo bord ; elle ne doit pas être comptée comme interaction physique. |
| BJ-C098 | REFUTED | Un pur deck `g_-=τ^*g_+` sans fiber twist/reconstruction suffit à produire deux géométries locales Janus distinctes ; il ne donne que des métriques isométriques. |
| BJ-C099 | PROVED_HERE | Un double-cover associé à un fiber exchange peut empaqueter deux readouts dépendant d'un seul `z` sans introduire de seconde variation gravitationnelle indépendante. |
| BJ-C100 | PROVED_HERE | Après repliage, la source linéaire physique vaut `1/2 L^†(Pi_+ + J_1^† τ^*Pi_-)`; sur un bloc odd elle devient la différence des sources. |
| BJ-C101 | PROVED_HERE | Pour `τ_PT:x^μ->-x^μ`, les générateurs satisfont `τ_*P_μ=-P_μ` et `τ_*J_{μν}=+J_{μν}`. |
| BJ-C102 | PROVED_HERE | Le deck asymptotique PT reproduit exactement la graduation JSG `P^μ` odd / `J^{μν}` even au niveau des générateurs. |
| BJ-C103 | PROVED_HERE | Le caractère even de la charge `J^{μν}` n'implique pas un signe `+` uniforme pour tout le bloc vectoriel local ; bulk grading et charge grading ne doivent pas être confondus. |
| BJ-C104 | PROVED_HERE | Le benchmark Kerr compatible JSG/deck est `(M,a)->(-M,-a)`, équivalent à `(M,J)->(-M,J)`. |
| BJ-C105 | PROVED_HERE | En parametrisation analytique Kerr `(M,a)`, un monôme `M^m a^n` a le caractère `(-1)^{m+n}` sous le deck benchmark ; une parité naïve en monômes indépendants `(M,J)` près de `M=0` est illégitime. |
| BJ-C106 | PROVED_HERE | Le packaging deck+fiber n'impose aucune symétrie stationnaire `z->Rz` au parent et n'est donc pas contraint par le hard `Z5!=0` selection-rule no-go. |
| BJ-C107 | PROVED_HERE | Pour un readout spacetime retarded inséré dans une ordinary single-history action, l'adjoint variationnel est advanced sous les pairings standard. |
| BJ-C108 | REFUTED | `retarded readout + ordinary single-history action + purely retarded parent backreaction` peuvent coexister génériquement sans formalisme causal supplémentaire. |
| BJ-C109 | PROVED_HERE | Si un physical readout time-local dépend de `K`, le momentum canonique reçoit `A_+ + A_-` et la symplectic form géométrique contient un `Omega_mix`; le bare ADM bracket n'est alors pas le bracket canonique complet. |
| BJ-C110 | REFUTED | `bare ADM symplectic form + genuinely K-dependent physical readouts + strictly additive Hamiltonian` est une représentation canonique complète générique. |
| BJ-C111 | KNOWN_THEOREM | Une petite déformation symplectique fermée et non dégénérée peut localement être Darboux/Moser-canonicalisée sans changer le nombre de DOF. |
| BJ-C112 | PROVED_HERE | En variables canoniques `P`, la substitution `pi_G=P-A_+-A_-` force des cross-terms gravitationnels ; ils n'impliquent pas un second spin-2. |
| BJ-C113 | CONJECTURE | Une scattering theory orientée two-sheet pourrait reformuler le signe apparent Janus sans violer l'universalité soft-graviton, mais vacuum, unitarité et orientation des états asymptotiques restent à démontrer. |
| BJ-C114 | PROVED_HERE | Avec une seule Diff parentale, la règle universelle `Dg_-=-Dg_+` est incompatible avec les directions pures de jauge, qui doivent avoir le même tangent Lie-derivative dans les deux readouts. |
| BJ-C115 | PROVED_HERE | La correction covariante minimale de la bivariation est l'identité `δg_-=-δg_+ + 2δC`; elle donne le signe opposé sur le tangent physique odd et le même signe sur le tangent de jauge. |
| BJ-C116 | PROVED_HERE | Un common 2PM non nul implique `Dg_-+Dg_+=2B[u,δu]+O(u^2)` et réfute une exact bivariation antipodale all-order hors du point de base. |
| BJ-C117 | PROVED_HERE | Sous un split vertical/horizontal régulier, `Γ_1=2K(K†K)^{-1}K†-I` est une involution linéaire even sur gauge et odd sur le tangent horizontal; sa réalisation explicite exige une inversion différentielle/nonlocale. |
| BJ-C118 | PROVED_HERE | Une réflexion locale sur une tranche de quotient `F(φ*s(u))=φ*s(-u)` est Diff-équivariante, involutive, et produit un common 2PM égal à la courbure/Hessien de l'embedding de readout sans nouvelle donnée de Cauchy, conditionnellement à l'existence de la tranche régulière. |
| BJ-C119 | PROVED_HERE | Si un champ d'opérateurs `Γ_g` doit être le Jacobien d'un vrai readout `F`, il satisfait l'intégrabilité `(DΓ[h])k=(DΓ[k])h`; si `F^2=I`, alors `Γ_{F(g)}Γ_g=I`. |
| BJ-C120 | PROVED_HERE | Le Hessien homogène/résonant requis par le test ghost FLRW s'identifie naturellement au common Hessian `D^2C|_{0;k,-k}` du parent-to-readout embedding; cette cinématique ne fixe pas sa valeur dynamique. |
| BJ-C121 | PROVED_HERE | L'exacte bivariation contravariante `δg_+^{-1}+δg_-^{-1}=0` est intégrable et ses feuilles connexes sont `g_+^{-1}+g_-^{-1}=Q_0` avec `Q_0` fixe. |
| BJ-C122 | PROVED_HERE | Une feuille exacte `g_+^{-1}+g_-^{-1}=Q_0` avec `Q_0≠0` n'est pas invariante sous la Diff diagonale complète si `Q_0` est tenu fixe; la covariance de la famille exige un background/spurion ou un `Q_0[z]` dynamique, ce qui abandonne la bivariation exacte sur toutes directions. |
| BJ-C123 | PROVED_HERE | Autour d'un fond commun, l'exacte Eq.(14) impose au common covariant `C=(g_++g_-)/2` le terme quadratique universel `C^(2)=h gbar^{-1} h`, soit `B[h,h]=2h gbar^{-1}h` dans la convention Hessienne. |
| BJ-C124 | PROVED_HERE | Pour des données TT time-symmetric explicites `h_xx=H(z), h_yy=-H(z)`, l'exacte Eq.(14) combinée à deux contraintes scalaires Einstein de vide exige l'identité fausse `R^(1)[h^2]+R^(2)[h,h]=0`; le résidu vaut `-2HH''-(5/2)(H')^2` et est génériquement non nul. |
| BJ-C125 | REFUTED | La lecture `exact Eq.(14) + deux branches qui satisfont chacune la contrainte scalaire Einstein de vide lorsque les sources/cross-sources s'annulent` est une complétion cohérente générique; elle échoue déjà à 2PM sur le benchmark TT time-symmetric. |
| BJ-C126 | PROVED_HERE | Pour la reconstruction corrigée `q_±=δ±εh+ε²c` avec fold radiatif `(h,p)->(-h,+p)`, les deux contraintes scalaires ADM de vide coïncident à 2PM et donnent `R^(1)[c]=p_TT^2-R^(2)[h,h]`. |
| BJ-C127 | PROVED_HERE | La contrainte scalaire ne fixe que la projection scalaire du common Hessian: tout `c^TT` appartient au noyau de `R^(1)`; le common TT doit être fixé par évolution/invariant-graph/bord sans paire homogène indépendante. |
| BJ-C128 | PROVED_HERE | Pour le benchmark `H=A cos(kz)` et l'ansatz scalaire `c_ij=f δ_ij`, le mode `2k` est fixé par `f_2k=(7A²/32)cos(2kz)` tandis que la source DC ne peut être inversée sans donnée globale/charge/bord. |
| BJ-C129 | PROVED_HERE | Pour un deck inverse-soldering anti-symplectique, la conjugaison same-parameter du flow exige un renversement du paramètre normal : `N_-=-J_sN_+`; le choix `+J_sN_+` ne respecte pas la reversing conjugacy. |
| BJ-C130 | REFUTED | Une famille fixed-s inverse-soldering configuration-only peut être un generic normal-natural readout itérable de GR ; son défaut exact de potentiel `D_s[N;q]` est génériquement non nul, y compris sur un witness TT. |
| BJ-C131 | REFUTED | Une continuation `K`-dependent forcée de la branche same-slice, réparée par un auxiliary Dirac pure-gravity régulier, peut supprimer génériquement le mixed two-matter bracket ; la partie symétrique positive-order survit. |
| BJ-C132 | REFUTED | Un auxiliaire zero-DOF régulier sauve simultanément la reconstruction same-slice, l'indépendance stricte des deux matières et l'absence de cross interaction directe : matter-independent retombe sur les no-go précédents, matter-dependent induit des brackets croisés, mixed Hamiltonian induit une interaction variationnelle directe. |
| BJ-C133 | REFUTED | Des embedding clocks purement de jauge cachent une obstruction physique same-slice ; après gauge fixing, le reduced bracket des observables clock-independent conserve l'obstruction. |
| BJ-C134 | PROVED_HERE | Avec Møller maps `W_in,W_out` et grading libre anti-symplectique `R_0`, `J_+-=W_out R_0 W_in^{-1}` et `J_-+=W_in R_0 W_out^{-1}` sont anti-symplectiques, renversent le flow et sont mutuellement inverses. |
| BJ-C135 | PROVED_HERE | Sur le doubled two-sheet scattering space, le Janus exchange construit avec les deux cross-Møller maps est une involution exacte pour un scattering arbitraire ; aucune hypothèse `R_0 S R_0=S^{-1}` ou `[R_0,S]=0` n'est nécessaire. |
| BJ-C136 | PROVED_HERE | Pour `S_BJ=S_G[g]+S_m^+[g,ψ_+]+S_m^-[Jhat[g],ψ_-]`, la variation parentale est `E_G+Pi_++(DJhat)^†Pi_-`; si `DJhat|_0=-I` sur le hard physical block, le signe linéaire est `T_+-T_-`. |
| BJ-C137 | REFUTED | La donnée on-shell du scattering deck, ou la seule Diff-equivariance, sélectionne un unique prolongement off-shell : `Jhat_A=Jhat_0+A E_G` laisse le deck on-shell inchangé et modifie la backreaction hors shell. |
| BJ-C138 | PROVED_HERE | Sous même residual intertwining, mêmes données de bord croisées et unicité Møller locale, le prolongement off-shell est unique modulo Diff. |
| BJ-C139 | PROVED_HERE | Au premier ordre non linéaire KG, le cross kernel variationnel vaut `S_eff,+-^(2)=<j_+,G_S j_->`, avec `G_S=(G_R+G_A)/2`; il provient du parent gravitationnel sans primitive directe matière-matière. |
| BJ-C140 | PROVED_HERE | Une action quadratique réelle ordinary single-history ne peut produire une réponse purement retarded par un kernel `G_R` : la variation ne voit que `(G_R+G_A)/2=G_S`; la branche Møller brute est donc naturellement two-boundary/time-symmetric. |
| BJ-C141 | PROVED_HERE | Le graph de scattering `Lambda_S={(a,Sa)}` est Lagrangien dans `P_in x P_out` muni de `-Omega_in+Omega_out`, donc le bookkeeping two-boundary ne double pas les données gravitationnelles hard. |
| BJ-C142 | PROVED_HERE | Pour une paire neutre `j_+=j_-=j`, le background parent linéaire s'annule mais le Hessien graviton vaut `P_neutral=D+U_++U_- -2B(C,·)`, `C=G_Sj`; différence de source contrôle le background, somme de source la première correction de propagation. |
| BJ-C143 | PROVED_HERE | À premier ordre source, `D-2B(C,·)=P_GR[η-2C]+O(C²)` ; tant que `η-2C` reste Lorentzien, le principal symbol hard garde les deux polarisations GR et n'introduit pas de nouveau mode spin-2 haute fréquence. |
| BJ-C144 | PROVED_HERE | Dans le benchmark sphérique faible frozen-source, l'effectif `M_eff=2M` donne un potentiel Regge-Wheeler positif axial et un potentiel Zerilli positif dans l'extérieur ; aucun mode hard axial croissant/zero-boundary et aucune instabilité polaire purement extérieure n'apparaissent à cet ordre. |
| BJ-C145 | KNOWN_THEOREM | Un KG massif libre sur Minkowski n'admet pas de configuration stationnaire, globalement régulière, asymptotiquement localisée et de finite energy non triviale ; le benchmark static free-KG lump est donc indisponible. |
| BJ-C146 | PROVED_HERE | Pour un paquet KG exact fini dont les coefficients hard du Hessien décroissent avec le temps dans le sens scattering, l'exposant asymptotique hard est nul ; l'effet pertinent est une amplification/Bogoliubov finie, pas une Floquet instability éternelle. |
| BJ-C147 | PROVED_HERE | Pour deux backgrounds KG identiques et neutres, le Schur complement complet incluant la réponse scalaire vérifie `P_N,eff-D=2(P_1,eff-D)` sous la même prescription KG de bord. |
| BJ-C148 | KNOWN_THEOREM | La formule primaire massive-scalar/two-graviton utilisée dans le benchmark porte le prefactor `κ²/16` dans les conventions vérifiées de Bjerrum-Bohr et al. |
| BJ-C149 | REFUTED | Le prefactor `κ²/4` et la valeur seuil dérivée `|M_N^{++}|=128πGm²` sont corrects ; ils provenaient d'une erreur de normalisation. |
| BJ-C150 | PROVED_HERE | Avec `κ²=32πG`, le hard kernel neutre equal-helicity corrigé au seuil vaut `|M_N^{++}|=κ²m²=32πGm²`, tandis que le mixed-helicity s'annule au seuil. |
| BJ-C151 | PROVED_HERE | Pour le hard TT canonique, le premier coefficient classique de Bogoliubov est `β_{λ'λ}(k',k)=-i∫u_{k'λ'} V u_{kλ}` ; pour un kernel local Fourier-normalisé il vaut `-i Vtilde/(2√(ωω'))`. |
| BJ-C152 | PROVED_HERE | Si le Hessien hard est réel et symétrique, le bloc pair-creation vérifie la réciprocité `β_{12}=β_{21}` modulo phases d'hélicité ; une violation serait un falsificateur de l'origine variationnelle réelle. |
| BJ-C153 | PROVED_HERE | Sur un sous-espace packet où `β` est compact, la plus grande amplification first-order entre paquets TT normalisés est la plus grande valeur singulière `s_max(β)` ; ses vecteurs singuliers sont les matched packets optimaux. |
| BJ-C154 | PROVED_HERE | Pour un pump KG gaussien isotrope non relativiste `σ/m→0`, le canal equal-helicity dominant vérifie `s_max^{++}=κ²A²σ²/(4π)[1+o(1)]=8GA²σ²[1+o(1)]`, soit à énergie totale neutre fixée `4GE_tot σ²/m[1+o(1)]`. |
| BJ-C155 | REFUTED | Le pump KG gaussien hard régulier produit une amplification `s_max=O(1)` à amplitude matière arbitrairement faible ; au first Born `s_max=O(η²)` sous `a→ηa`. |
| BJ-C156 | PROVED_HERE | Le facteur 2 du kernel neutre est à background par secteur fixé ; à énergie totale pump fixée il disparaît. La signature distinctive reste `j_+-j_-=0` pour le background mais `j_++j_-≠0` pour le hard fluctuation kernel. |
| BJ-C157 | NUMERICAL_EVIDENCE | La discrétisation Nyström du reduced Gaussian operator donne `λ_max=0.86908` à `σ/m=0.1`, `0.92837` à `0.05`, `0.96958` à `0.02`, `0.97689` à `0.015`, en accord avec la limite analytique `λ_max→1`. |
| BJ-C158 | PROVED_HERE | Le mixed-stress obstruction local apparaît déjà sous A1–A6 dans la classe regular same-slice testée ; l'exact historical nonlinear source assumption A7 n'appartient pas au minimal local contradiction set. |
| BJ-C159 | REFUTED | Relaxer seulement A7 suffit à restaurer une regular local/same-slice one-parent completion avec deux matières minimales indépendantes. |
| BJ-C160 | PROVED_HERE | Sur le hard reduced Møller patch, la symmetric chart donne `g_±(u)=±u-(1/2)G_SB(u,u)+O(u^3)` et le readout source `J=Π_+-Π_- -B_u^†G_S(Π_++Π_-)+...`. |
| BJ-C161 | PROVED_HERE | Sur la branche FLRW radiation boundary-matched, `q_±=(u²±D)γ` est un exact affine metric fold ; time-origin/gauge est even et la signed radiation-charge direction odd. |
| BJ-C162 | PROVED_HERE | Pour deux EOS distinctes, aucune nonconstant local scalar reparametrization `Y=f(a)` ne peut supprimer simultanément le signed source term ; dust et radiation ne partagent donc pas une universal local configuration linearization. |
| BJ-C163 | PROVED_HERE | Dans le canonical radiation gravity+fluid benchmark, `Ω_red=-(3/κ)dD∧dτ` et `(D,τ)->(-D,τ)` est une exact anti-symplectic involution ; `τ` est un relational matter-clock phase. |
| BJ-C164 | REFUTED | Un autre regular local anti-symplectic off-shell extension du même pointwise radiation fold peut réparer l'exact historical local factor `V=b/a` ; coisotropic first-jet rigidity réduit l'ambiguïté physique à la jauge. |
| BJ-C165 | PROVED_HERE | En homogeneous minisuperspace avec une seule scalar constraint, `{C,C}=0` identiquement ; FLRW closure seule ne fixe aucun first nonlinear Born-Janus source coefficient. |
| BJ-C166 | PROVED_HERE | Pour deux independent minimally coupled scalar sectors avec configuration-only ADM readouts sous one HDA, `ℓ_+²q_+^{ij}=ℓ_-²q_-^{ij}=s^{ij}`, donc les deux metrics sont conformal au même HDA metric. |
| BJ-C167 | REFUTED | Un regular ultralocal configuration-only one-HDA readout peut réaliser un nonzero odd physical TT tangent pour deux independent minimal matter sectors. |
| BJ-C168 | PROVED_HERE | Un history/on-shell metric readout tenu fixe pendant la variation matière donne exactement les own-sheet minimal equations et point-particle geodesics ; history dependence alone n'implique pas une probe fifth force. |
| BJ-C169 | PROVED_HERE | Un deck défini seulement sur solution space ne fixe pas une unique gravitational backreaction : deux ambient extensions identiques on-shell peuvent différer par un conormal `A D E` term et produire des parent sources distinctes. |
| BJ-C170 | CONJECTURE | Une fully reduced nonlocal variational Born-Janus theory peut exister avec smooth metric reconstructions sur an open physical reduced phase-space patch, même si aucun regular local HDA lift n'existe. |
| BJ-C171 | PROVED_HERE | Pour signed constant-w open FLRW, `a''/a=1+σ(1-3w)Ca^{-1-3w}/2`; radiation `w=1/3` donne exactement le même canonical TT operator sur les deux sheets et un radiation zero-mode/TT overlap PASS. |
| BJ-C172 | PROVED_HERE | Pour `dot a_σ²=1+σA/a_σ+σB/a_σ²`, conformal time donne `(a_σ')²=a_σ²+σAa_σ+σB` et `a_σ''/a_σ=1+σA/(2a_σ)` ; `B` cancels explicitly from the canonical TT potential. |
| BJ-C173 | PROVED_HERE | On a regular expanding hard-mode patch, the dust+radiation TT potential is short-range in conformal time and the cross-Møller family `W_{-,A}R_0W_{+,R}^{-1}` is anti-symplectic, invertible and smooth through the ordinary radiation→dust crossover under standard wave-operator hypotheses. |
| BJ-C174 | REFUTED | Le pair `(D,τ)` du radiation minisuperspace doit être compté comme une nouvelle pure-gravity canonical pair ; il appartient au reduced coupled gravity+fluid system. |
| BJ-C175 | CONJECTURE | La global Layer-I object est une stratified/fibered reduced groupoid over boundary/charge strata plutôt qu'un unique uniform symplectic manifold carrying hard, soft, Coulomb and cosmological blocks with one character. || BJ-C308 | PROVED_HERE | Avec `A=sqrt(ab)`, `q=(1/2)log(a/b)`, les équations FLRW Janus publiées en ère matière donnent exactement `q_ddot+2Hq_dot=-CE A^-3 cosh(3q)`. |
| BJ-C309 | REFUTED | La formule `q_ddot+2Hq_dot=-CE A^-2 cosh(2q)` a été obtenue en utilisant comme benchmark la loi radiative imprimée en 2025 `a a_ddot=-CE`; le source audit antérieur avait déjà montré que cette loi n’est pas équivalente au système radiatif 2021 sous les variables annoncées. |
| BJ-C310 | PROVED_HERE | Pour `E!=0`, le point `q=q_dot=0` est directement forcé par les équations fixed-constant; ce n'est pas un équilibre symétrique présentant à lui seul une instabilité linéaire spontanée. |
| BJ-C311 | PROVED_HERE | Pour `E=0`, les deux équations relatives fixed-constant donnent `A^2 q_dot=const` et ne génèrent aucun coefficient quadratique négatif en `q`. |
| BJ-C312 | PROVED_HERE | Les lois de jauge généralisée publiées, y compris `G/c^2=const`, ne déterminent pas le Hessien couplé dans la direction relative physique. |
| BJ-C313 | CONJECTURE | Une complétion one-parent reproduisant l'asymétrie primordiale source doit produire un mode parent deck-odd à cinétique positive et Hessien potentiel négatif pendant la phase variable-constants, puis un mécanisme dynamique de stabilisation/shutoff. |
| BJ-C314 | SOURCE_JANUS | Les textes 2025 décrivent un précurseur pleinement symétrique et attribuent l'asymétrie forte à une instabilité exponentielle des équations couplées dans la phase à constantes variables, sans fournir le Hessien réduit correspondant. |
| BJ-C315 | REFUTED | Les facteurs `h+/h-=t+/t-=e^(4q/3)` venaient des exposants `2/3` imprimés en 2025. Ces exposants sont incompatibles avec les relations horizon/clock/Appendix du même papier et avec la dérivation 2021; le benchmark corrigé utilise `3/2`. |
| BJ-C316 | PROVED_HERE | Les combinaisons caractéristiques `mc^2`, `Gm^2/a` et `h/t` restent invariantes sous les exposants publiés et ne sélectionnent donc pas le signe du Hessien relatif couplé. |
| BJ-C317 | PROVED_HERE | Sous l'identification conditionnelle JSG `E->-E`, la contribution fixed-era deck-invariante est de type `E sinh(nq)`; elle n'a pas de terme `q^2` et s'annule au locus deck-fixed `E=0`. |
| BJ-C318 | PROVED_HERE | Dans un normal form réduit lisse avec `Q->-Q`, le coefficient de `Q^2` est deck-even; une instabilité spontanée symétrique ne peut pas venir uniquement d'un couplage linéaire à une charge deck-odd. |
| BJ-C319 | PROVED_HERE | Dans la troncature isotrope ADM/Holst régulière, une paire gravitationnelle moins une contrainte scalaire first-class et son orbite de jauge laisse une dimension réduite homogène pure-gravity nulle. |
| BJ-C320 | PROVED_HERE | Les deux secteurs matière indépendants agrandissent le minisuperspace total; une paire relationnelle physique deck-odd peut donc survivre à la réduction scalaire commune sans ajouter de seconde paire gravitationnelle. |
| BJ-C321 | KNOWN_THEOREM | Sur un bloc quadratique gauge-fixé régulier, l'élimination des variables normales remplace `M` par le Schur complement `M-L^T K^-1 L`; une instabilité relative effective peut donc être médiée par la gravité sans primitive cross-matter directe. |
| BJ-C322 | CONJECTURE | Le porteur minimal de l'asymétrie primordiale source est un eigenmode deck-odd du système réduit total gravity+matter, reconstruit dans l'endpoint inverse-coframe, et non un nouveau scalaire homogène pure-gravity. |

| BJ-C323 | REFUTED | Le vecteur de poids avec `2/3` pour `h,t` reproduit les exposants imprimés en 2025 mais viole les propres relations `a proportional c t`, `p_clock proportional a^(3/2) proportional t` et l’équation de Schrödinger de l’appendice. |
| BJ-C324 | PROVED_HERE | Si les deux generalized-gauge scalings sont de vraies symétries indépendantes avant couplage, le mode relatif de scaling est une direction gauge/plate au point stationnaire; un Hessien physique négatif doit venir de la réduction au diagonal parent/couplage. |
| BJ-C325 | KNOWN_THEOREM | L'élimination régulière d'un bloc contraint `K` dans `H2=x^TKx/2+x^TLy+y^TMy/2` donne le Hessien réduit `M-L^TK^-1L`. |
| BJ-C326 | PROVED_HERE | Sous `K>0`, le Schur term est positif semi-défini et abaisse le Hessien relatif; en un mode `B_eff=M-L^2/K`, donc l'instabilité exige `L^2>KM` avec kinetic physique positif. |
| BJ-C327 | PROVED_HERE | Pour `a=A exp(Q), b=A exp(-Q)`, l'inverse-coframe isotrope vaut exactement `mathcal K=-2 A^-1 sinh Q`, avec `partial_Q mathcal K|_0=-2/A`; tout odd mode physique instable aligné sur `Q` sépare donc immédiatement les readouts. |

| BJ-C328 | PROVED_HERE | Sur le reduced radiation pair `(D,tau)` déjà dérivé, un relative readout deck-odd admet `Q_rel(D,tau)=D f1(tau)+D^3 f3(tau)+...`; l'amplification peut donc vivre dans le Jacobi/readout coefficient `f1` sans nouvelle paire canonique homogène. |
| BJ-C329 | PROVED_HERE | Pour `Q_rel'=alpha(tau)Q_rel+beta(tau)D` avec `D` conservé, `f1'=alpha f1+beta` et le propagateur `G=exp(int alpha)` donne le critère exact d'amplification exponentielle du readout. |
| BJ-C330 | REFUTED | `B_pot<0` d'un nouveau mode canonique homogène est une condition nécessaire à toute instabilité primordiale Janus; c'est seulement un mécanisme suffisant, une amplification Jacobi relationnelle pouvant exister sur le pair `(D,tau)` déjà compté. |
| BJ-C331 | PROVED_HERE | Sur le fold radiation fixe `a_+^2=u^2+D`, `a_-^2=u^2-D`, on a `Q_rel=(1/4)log((u^2+D)/(u^2-D))=D/(2u^2)+O(D^3)`; la sensibilité est algébrique, non exponentielle. |
| BJ-C332 | PROVED_HERE | Sous une jonction FLRW sans surface layer, `Q_rel` et sa dérivée normale sont continues; le Jacobi amplifier variable-constants doit donc se raccorder à `f1_rad=1/(2u^2)` et à sa dérivée au début de l'ère radiative. |

| BJ-C333 | REFUTED | La relation `Q_rel=(3/4)(nu_+-nu_-)` reposait sur l’exposant `t_hat proportional a^(2/3)` imprimé en 2025; cet exposant est intérieurement incompatible. Avec le scaling cohérent `t_hat proportional a^(3/2)`, le coefficient est `1/3`. |
| BJ-C334 | KNOWN_THEOREM | Une loi puissance en `t_hat` devient exponentielle en `nu=log t_hat`; la qualification exponentielle/power-law n'est donc pas invariante sous reparamétrisation non linéaire du temps. |
| BJ-C335 | PROVED_HERE | Puisque la source souligne elle-même que le temps est délicat dans le régime à constantes variables, une instabilité physique doit être définie par un Jacobi/linear-flow exponent après choix d'une horloge relationnelle et quotient des directions de jauge, pas par le mot « exponentiel » seul. |

| BJ-C336 | PROVED_HERE | L'horloge elementaire publiee verifie `p_clock proportional t_hat`; son nombre de cycles `Nop` satisfait donc `Nop-Nop*=alpha^-1 log(t_hat/t_hat*)`. Le logarithmic clock a ainsi une interpretation operationnelle source, modulo normalisation affine positive. |
| BJ-C337 | PROVED_HERE | Dans la classe Jacobi scale-free `t_hat^2 Q''+gamma t_hat Q'+beta Q=0`, le passage a `nu=log(t_hat/t_hat*)` donne `Q_nunu+(gamma-1)Q_nu+beta Q=0` et les racines `lambda_+-`. Le signe de `max Re lambda` est invariant sous normalisation affine positive du cycle count. |
| BJ-C338 | PROVED_HERE | Les generalized-gauge scaling laws publiees ne fixent ni `gamma` ni `beta`; des dynamiques stables, neutres ou amplifiantes partagent donc exactement les memes background scalings. |
| BJ-C339 | PROVED_HERE | Les scalings publies `G_hat proportional a^-1`, `c_hat proportional a^-1/2` impliquent `G_hat/c_hat^2=constant`, donc `delta chi=delta^2 chi=0` pour `chi=4pi G_hat/c_hat^2`. |
| BJ-C340 | PROVED_HERE | Conditionnellement a une equation dont `G,c` n'entrent que par `chi`, la variation de `G(a),c(a)` a `G/c^2` fixe ne peut etre le mecanisme de l'instabilite relative; celle-ci doit venir du stress/constitutif, du readout/clock, des cross-sources ou de termes dynamiques supplementaires. |

| BJ-C341 | PROVED_HERE | Pour le système radiatif 2021 audité `a_ddot=kappa_R/a^3`, `b_ddot=-kappa_R/b^3`, la variable `q=(1/2)log(a/b)` satisfait `q_ddot+2Hq_dot=kappa_R A^-4 cosh(4q)` avec `A=sqrt(ab)`. |
| BJ-C342 | SOURCE_JANUS | Le corpus 2021 donne le scaling cohérent `G~a^-1, c~a^-1/2, h~a^(3/2), e~a^(1/2), mu0~a, m~a, t~a^(3/2)`. |
| BJ-C343 | SOURCE_JANUS | Le preprint janvier 2025 imprime `h_hat,t_hat~a^(2/3)` tout en donnant dans le meme document `p_clock~a^(3/2)~t_hat` et `a~c_hat t_hat`. |
| BJ-C344 | PROVED_HERE | Les relations source `a~c_hat t_hat` et `c_hat~a^-1/2` imposent algebraiquement `t_hat~a^(3/2)`; le `2/3` imprime pour `t_hat` est incompatible avec les propres equations du papier. |
| BJ-C345 | PROVED_HERE | L'invariant source `h_hat t_hat/(m_hat a^2)=const`, combine a `m_hat~a` et `t_hat~a^(3/2)`, impose `h_hat~a^(3/2)`. |
| BJ-C346 | PROVED_HERE | Le vecteur relatif coherent des poids en `a` est `(-1/2,-1,+1,+3/2,+1/2,+3/2,+1)` pour `(c,G,m,h,e,t,mu0)`, donnant `h_+/h_-=t_+/t_-=e^(3q)`. |
| BJ-C347 | PROVED_HERE | Avec le scaling coherent `t_hat~a^(3/2)` et `nu=log(t_hat/t_hat*)`, on a `a/a*=e^(2nu/3)` et `q=(nu_+-nu_-)/3` sous normalisations appariees. |
| BJ-C348 | CONJECTURE | Les exposants `2/3` imprimes en 2025 pour `h_hat,t_hat` sont des inversions typographiques des relations `a~t_hat^(2/3)`; seule l'incompatibilite algebraique, et non ce diagnostic editorial, est etablie ici. |
| BJ-C355 | KNOWN_THEOREM | Pour une famille d'équations covariantes `F(g_s y)=R_s F(y)`, la tangente de la symétrie `v=d(g_s y)/ds|0` appartient au noyau du Jacobi operator en tout fond solution. |
| BJ-C356 | PROVED_HERE | Si les deux own-sheet generalized-gauge scalings restent des symétries séparées du couplage complet, le tangent relatif `(v,-v)` est un zero mode du coupled Jacobi operator; aucune instabilité linéaire relative ne peut venir de ce canal. |
| BJ-C357 | PROVED_HERE | Dans cette classe, une instabilité primordiale relative exige que le couplage brise le produit des deux generalized-gauge scalings vers une symétrie diagonale/common, tout en conservant le deck exchange. |
| BJ-C358 | PROVED_HERE | En isotropie projective inverse-coframe, `K=-2 A^-1 sinh(q) I`; le scalaire dimensionless deck-even `Irel=(A^2/12) tr(K^T K)=sinh^2(q)=q^2+O(q^4)` fournit le plus simple invariant quadratique relatif. |
| BJ-C359 | CONJECTURE | Le coefficient du Hessien primordial pourrait être porté par un terme source-target deck-even `U_rel=mu(C) Irel+O(Irel^2)` contrôlé par les données primordiales; le signe de `mu` doit être dérivé et non choisi. |

| BJ-C349 | SOURCE_JANUS | Le papier CITV 2007 ecrit `R_+^2 R_+''+1-R_+^3/R_-^3=0`, `R_-^2 R_-''+1-R_-^3/R_+^3=0`, identifie `R_+=R_-=v x` comme solution triviale et la qualifie d'instable. |
| BJ-C350 | PROVED_HERE | En posant `R_+=R exp(q)`, `R_-=R exp(-q)` autour de `R=vx`, la linearisation odd exacte du systeme 2007 est `q''+2q'/x-6 q/(v^3 x^3)=0`. |
| BJ-C351 | PROVED_HERE | La solution generale du Jacobi odd 2007 est `q=x^-1/2[c1 I1(mu/sqrt(x))+c2 K1(mu/sqrt(x))]`, `mu=2 sqrt(6/v^3)`. |
| BJ-C352 | PROVED_HERE | Le point `x=0` du Jacobi 2007 est irregulier/singulier; a tout `x0>0`, les donnees exactes `q=q'=0` imposent la solution symetrique par unicite locale. |
| BJ-C353 | PROVED_HERE | Dans `N=log x`, le Jacobi 2007 devient `q_NN+q_N-(6/v^3)e^-N q=0`; il ne donne pas un exposant constant `q~e^(lambda N)` dans le cycle/log clock. |
| BJ-C354 | CONJECTURE | Le Jacobi 2007 fournit un benchmark historique pour le signe instable relatif que la completion one-parent devrait reproduire ou expliquer, mais son import physique exige un Dirac/kinetic audit car la source utilise l'ancienne architecture a deux metriques. |
| BJ-C360 | PROVED_HERE | Le Jacobi odd 2007 admet une forme auto-adjointe `(x^2 q_prime)_prime-kappa q/x=0` et une representative quadratique dont la branche `K_1` est finie près de `x=0` tandis que la branche `I_1` diverge exponentiellement. |
| BJ-C361 | PROVED_HERE | La branche régulière 2007 `q_K~x^-1/4 exp(-mu/sqrt(x))` est plate à `x=0`: tous ses jets finis s’annulent. Une condition C-infinity de symétrie à la frontière singulière ne fixe donc pas son amplitude. |
| BJ-C362 | PROVED_HERE | Pour `F_K=x^-1/2 K_1(mu/sqrt(x))`, `x F_K_prime/F_K=(z/2)K_0(z)/K_1(z)>0`; la branche régulière 2007 croît monotonement en temps `x>0`. |
| BJ-C363 | PROVED_HERE | Le fold radiatif audité a `f1_rad=1/(2u^2)` et `u f1_prime/f1=-2` sur l’expanding branch. Sous une reparamétrisation de temps monotone de même orientation, un multiple non nul de la branche régulière 2007 ne peut donc matcher simultanément valeur et dérivée à une transition C1. |
| BJ-C364 | PROVED_HERE | Le Jacobi odd 2007 `q''+2(R'/R)q'-6q/R^3=0` dérive du Lagrangien quadratique `L2=R^2 q'^2/2+3q^2/R`. |
| BJ-C365 | PROVED_HERE | Le Hamiltonien Jacobi correspondant est `H2=p_q^2/(2R^2)-3q^2/R`: cinétique positive et Hessien potentiel négatif pour `R>0`, sans que cela constitue un Dirac proof de l'ancienne bigravité. |
| BJ-C366 | PROVED_HERE | Deux own-sheet fluides barotropes symétriques de charge canonique positive donnent `H_m,+ + H_m,-=2NP A^(-3w) cosh(3wq)` et donc une courbure relative `18w^2NP A^(-3w)>=0`; dust est neutre, radiation stabilisante. |
| BJ-C367 | PROVED_HERE | Le graph master actuel réduit à `S_H+S_m^+[E_+]+S_m^-[E_-]` et ne contient aucun coefficient primitif libre `mu` d'un potentiel relatif readout-readout; un tel coefficient doit être induit ou ajouté explicitement comme nouvelle hypothèse de complétion. |
| BJ-C368 | PROVED_HERE | Pour `Phi=(1/6)log(nu_+/nu_-)`, le deck donne `Phi->-Phi`; `nu_0=sqrt(nu_+nu_-)` est pair, donc `S_V=int nu_0 mu Phi^2` est un candidat deck-even et diagonal-Diff invariant si `mu` est un scalaire/spurion admissible. |
| BJ-C369 | PROVED_HERE | Sous un common generalized scaling `e_sigma->Omega e_sigma`, `nu_0->Omega^4 nu_0` et `Phi` est invariant; la covariance de `S_V` impose `mu->Omega^-4 mu`. |
| BJ-C370 | PROVED_HERE | Le matching Jacobi 2007 demande `mu_2007(A)=-3A^-4`, exactement le poids `-4` imposé par la covariance de generalized scale; cela fixe le scaling fonctionnel mais ni le signe fondamental ni la normalisation. |
| BJ-C371 | PROVED_HERE | Dans le split exponentiel `X=qI+X_TT`, `det exp X=exp tr X` rend `Phi` exactement aveugle à une déformation pure traceless `X_TT`; `Phi^2` n'introduit donc aucun terme de masse TT primitif dans cette représentation. |
| BJ-C372 | PROVED_HERE | Ajouter `S_V[e_+,e_-]` au graph master sans dérivées des readout coframes ne modifie pas le velocity Hessian Holst ni le rang algébrique du graph; sous élimination second-class régulière, aucune nouvelle paire canonique readout n'apparaît. |
| BJ-C373 | PROVED_HERE | Un coefficient `mu` weight-zero constant casse le generalized scaling diagonal, un `mu(psi_+,psi_-)` primitif casse l'own-sheet matter minimality, et un `mu` de courbure doit subir un nouvel audit de dérivées/HDA; le canal minimal survivant est un `mu_eff` de Schur ou un compensateur/localizer zero-DOF de poids `-4`. |
| BJ-C374 | CONJECTURE | Une phase déterminant compacte de raideur positive, continuée analytiquement `theta->i sigma` avec `sigma=log(nu_+/nu_-)`, peut fournir le signe négatif du Hessien relatif tout en conservant une cinétique parentale saine; cette interprétation Born/complexe n'est pas dérivée du corpus Janus. |
| BJ-C375 | PROVED_HERE | L'identité exacte `nu0[1-cosh(sigma/2)] = sqrt(nu+ nu-) - (nu+ + nu-)/2 = -(1/2)(sqrt(nu+) - sqrt(nu-))^2` montre que le profil half-determinant 2007 est le déficit arithmetic-geometric mean des deux 4-volumes, ou le carré négatif de leur différence de half-densities. |
| BJ-C376 | PROVED_HERE | Pour une contrainte scalaire canonique `C=C0+V` avec `V[N]=int N v(q)` ultralocal, sans momenta ni dérivées spatiales, `VV=0` et les cross-brackets `C0V+VC0` s'annulent par antisymétrie `NM-MN`; le scalar-scalar HDA bracket est inchangé dans cette classe. |
| BJ-C377 | PROVED_HERE | Sur `phi!=0`, le parent first-order `phi^2 e wedge e wedge R[omega]` avec `e->Omega e`, `phi->Omega^-1 phi`, `omega` inert est exactement ordinary Holst sous le champ invariant `e_tilde=phi e`; le compensateur est une redondance locale et non un nouveau scalaire physique. |
| BJ-C378 | PROVED_HERE | Si le graph readout est diagonal-Weyl equivariant, `nu0 phi^4` et `sigma=log(nu+/nu-)` deviennent entièrement indépendants de `phi` dans les coframes invariants. Alors `p_phi≈0` reste first-class et gauge-fixing `phi=phi0` retire exactement la paire compensateur sans nouveau pole scalaire. |
| BJ-C379 | REFUTED | Un compensateur Weyl/Stueckelberg pur peut fournir à lui seul un mécanisme physique `primordial on -> fixed-era off`: sa variation ou sa constance est gauge, et tout switch algébrique gauge-invariant dépendant seulement de `phi` est constant sur une orbite non nulle connectée. |
| BJ-C380 | PROVED_HERE | Le terme `S_1/2=(2/3) int nu0 phi^4[1-cosh(sigma/2)]`, dans le gauge homogène `phi=A^-1`, donne exactement `(2/3A)[1-cosh(3q)]`, soit le profil potentiel relatif nonlinear reconstruit du système CITV 2007. Ce matching porte sur le potentiel/readout, pas sur la cinétique réduite complète. |
| BJ-C381 | PROVED_HERE | Dans la représentation Weyl-invariante, l'apparente loi `mu~A^-4` du gauge source devient un coefficient constant en coframes invariants; l'accord `A^-4` est donc un test de covariance/gauge, pas la dérivation d'un running coupling physique. || BJ-C382 | PROVED_HERE | Les lois source `n a^3=const` et `lambda_C~a` imposent `d_h/lambda_C=const` dans toute branche generalized-gauge exacte; l'égalité hadron/Compton peut définir une surface de raccordement mais pas un seuil autonome traversé à l'intérieur de cette branche. |
| BJ-C383 | PROVED_HERE | Le scaling source `v~c` impose `v/c=const`; le départ de la vitesse thermique par rapport à `c` ne peut donc être le mécanisme autonome du freezeout tant que le generalized-gauge scaling exact reste valide. |
| BJ-C384 | PROVED_HERE | Avec `Q_collision~a^2`, `n~a^-3`, `v~a^-1/2` et `t_*~a^(3/2)`, on a `ell_mfp~a` et `tau_coll~a^(3/2)`, donc `ell_mfp/lambda_C` et `tau_coll/t_*` sont constants; un critère Knudsen/collisionalité construit seulement avec ces scalings ne commute pas la phase. |
| BJ-C385 | KNOWN_THEOREM | Sur une orbite exacte d'une symétrie de jauge, tout observable local dimensionless gauge-invariant est constant; toute fonction algébrique zero-DOF de tels invariants est donc constante le long de l'orbite. |
| BJ-C386 | PROVED_HERE | Pour une action exactement equivariant/invariante, les Hessians physiques en deux points réguliers d'une même orbite de generalized gauge sont reliés par congruence; l'inertie du Hessien est donc préservée et une direction odd négative ne peut devenir positive par pure motion de gauge. |
| BJ-C387 | PROVED_HERE | Pour `K>0,M>0`, le Schur-réduit `M_eff=M-L^T K^-1 L` est instable iff `lambda_max(M^-1/2 L^T K^-1 L M^-1/2)>1`; ce rapport spectral fournit un critère de freezeout physique sans introduire de nouveau champ. |
| BJ-C388 | CONJECTURE | Le freezeout minimal Born-Janus pourrait être produit par une variation transverse de données constitutives déjà présentes dans les secteurs matière, faisant traverser à l'eigenvalue Schur le seuil 1; cela préserverait le one-parent gravitational phase space si la dépendance apparaît après élimination des contraintes plutôt que via un cross-matter potentiel primitif. || BJ-C389 | KNOWN_THEOREM | Si le Hessien odd réduit `B_eff(C)` dépend continûment d'un contrôle physique `C`, avec `B_eff<0` dans la phase primordiale et `B_eff>0` dans la phase stable, il existe nécessairement `C_*` tel que `B_eff(C_*)=0`. |
| BJ-C390 | PROVED_HERE | Pour `H_odd^(2)=A P^2/2+B_eff Q^2/2` avec `A>0`, le système linéaire gelé satisfait `lambda^2=-A B_eff`; un freezeout continu par changement de signe traverse donc un mode odd marginal `lambda=0`. |
| BJ-C391 | CONJECTURE | Un tel crossing Schur continu pourrait fournir le turnover dynamique exigé par le mismatch de pente entre la branche régulière CITV-2007 croissante et la sensibilité radiative 2021 décroissante, sans nouveau graviton. |