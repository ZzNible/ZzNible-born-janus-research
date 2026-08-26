# Clock-connection HDA / Cartan seed — 2026-08-26

## Scope

Cette passe part du benchmark précédent `A=q_-^{-1}q_+` obtenu dans le bracket scalar-scalar de deux Klein-Gordon, et demande si ce `A` peut être promu en vrai pull-over Diff/HDA sans introduire une seconde paire canonique gravitationnelle.

La réponse est en deux temps :

1. un pur map spatial `v -> A v` n'est pas le bon objet global ; il corrige le bracket normal-normal gelé mais ne définit pas génériquement une représentation de Diff ;
2. un **clock-connection pull-over**, dépendant de la jauge mais construit à partir d'un unique état canonique, répare exactement le mismatch des structure functions sur une clock slice, sans second spin-2.

Les readouts physiques restent

\[
q_+=\mathscr E_+[z],\qquad q_-=\mathscr E_-[z],
\]

et le `K`/momentum dependence ci-dessous appartient au **gauge/frame pull-over**, pas nécessairement au physical readout.

---

## 1. HDA de référence

Pour une métrique spatiale `q_sigma`, le bracket de déformations s'écrit

\[
[(N,v),(M,w)]_\sigma
=
\Bigl(v[M]-w[N],\;[v,w]+q_\sigma^{-1}(N\,dM-M\,dN)\Bigr).
\]

On replie localement la feuille `-` sur le domaine `+`, de sorte que le deck explicite est momentanément absorbé dans les champs repliés. Posons

\[
C^{ij}:=q_-^{ij}-q_+^{ij}.
\]

Le but est de construire un descriptor map `Phi_-` satisfaisant

\[
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
\]

---

## 2. Pourquoi `v -> A v` n'est pas le pull-over fondamental

Le scalar-scalar KG gelé suggérait

\[
A=q_-^{-1}q_+.
\]

Cela suffit algébriquement pour transformer

\[
q_+^{-1}w\mapsto q_-^{-1}q_+q_+^{-1}w=q_-^{-1}w.
\]

Mais un simple map de champs de vecteurs `v -> A v` n'est pas génériquement un automorphisme de Diff. Le contre-exemple le plus élémentaire est `A=cI`, `c` constant :

\[
A[v,w]=c[v,w],
\]

alors que

\[
[Av,Aw]=c^2[v,w].
\]

Pour `c\neq0,1`, les deux diffèrent.

Donc le `A` du benchmark scalar-scalar ne doit pas être interprété comme le pull-over spatial complet. Des termes de réaction état-dépendants sont nécessaires.

Statut : `REFUTED` pour « `v -> A v` seul fournit le pull-over Diff/HDA complet ».

---

## 3. Introduire un clock fonctionnel

Soit `T[z]` un scalar clock fonctionnel du même état canonique gravitationnel, avec une slice de jauge

\[
\mathcal S_T:\quad T(x)=0.
\]

Sur cette slice on demande, pour les modes spatiaux non nuls,

\[
R_{(N,0)}T=N,
\qquad
R_{(0,v)}T=\mathcal L_vT=0.
\]

Dans le benchmark ADM linéaire autour de Minkowski, un représentant est le York clock déjà construit :

\[
T_Y\propto\Delta^{-1}K
\]

ou, dans les conventions du checkpoint précédent,

\[
T_Y=-\frac12\Delta^{-1}\pi,
\]

avec normalisation choisie pour `delta_N T_Y=N` sur les modes non nuls.

Dans Ashtekar-Barbero,

\[
K_a{}^i=\frac{A_a{}^i-\Gamma_a{}^i[E]}{\gamma},
\]

et `K=K_a{}^i e^a{}_i` fournit le même clock après inversion elliptique. Aucun nouveau champ n'est introduit.

---

## 4. Clock-connection pull-over

Définissons

\[
\boxed{
\Phi_T(N,v)
=
\left(
N,\;
 v+N\,C^{ij}\partial_jT
\right)
}
\]

sur le domaine replié, avec

\[
C^{ij}=q_-^{ij}-q_+^{ij}.
\]

Sur la clock slice `T=0`, on a aussi `dT=0`, donc

\[
\boxed{\Phi_T|_{\mathcal S_T}=\mathrm{id}}
\]

comme valeur du descriptor map. Mais sa dérivée d'état n'est pas nulle.

C'est précisément ce qui répare la HDA.

---

## 5. Test normal-normal — exact en `q_\pm` sur la clock slice

Posons

\[
w_j=N\partial_jM-M\partial_jN.
\]

Le côté gauche vaut, sur `T=0`,

\[
\Phi_T([(N,0),(M,0)]_+)
=
\left(0,q_+^{-1}w\right).
\]

Le bracket gelé côté `-` donne

\[
[\Phi_T(N,0),\Phi_T(M,0)]_-
=
\left(0,q_-^{-1}w\right)
\]

puisque `dT=0`.

Le terme de réaction vaut

\[
(R_N\Phi_T)(M)-(R_M\Phi_T)(N)
=
\left(
0,
M C\,d(R_NT)-N C\,d(R_MT)
\right).
\]

Avec `R_NT=N` :

\[
M C\,dN-N C\,dM
=-Cw.
\]

Donc

\[
q_-^{-1}w-Cw
=
q_-^{-1}w-(q_-^{-1}-q_+^{-1})w
=
q_+^{-1}w.
\]

Ainsi

\[
\boxed{
\Phi_T([(N,0),(M,0)]_+)
=[\Phi_T(N,0),\Phi_T(M,0)]_-
+(R_N\Phi_T)(M)-(R_M\Phi_T)(N)
}
\]

**exactement en la différence `q_-^{-1}-q_+^{-1}` sur la clock slice**.

Statut : `PROVED_HERE`.

---

## 6. Tests vector-normal et vector-vector

Sur `T=0`, `dT=0` et `R_vT=L_vT=0`.

### Vector-normal

\[
[(0,v),(N,0)]_+
=(v[N],0).
\]

Comme `Phi_T=id` sur la slice et que les réactions contenant `dT` ou `R_vT` s'annulent,

\[
\boxed{
\Phi_T([(0,v),(N,0)]_+)
=[\Phi_T(0,v),\Phi_T(N,0)]_-
}
\]

à cet ordre/sur cette slice.

### Vector-vector

Pour `N=M=0`, le clock-connection ne contribue pas et

\[
\boxed{
\Phi_T([(0,v),(0,w)]_+)
=[\Phi_T(0,v),\Phi_T(0,w)]_-
}
\]

car les deux côtés sont le bracket ordinaire des champs de vecteurs après repliage du deck.

Comme le HDA bracket est bilinéaire, NN + NV + VV établissent le morphisme sur la clock slice sous les hypothèses ci-dessus.

Statut : `PROVED_HERE` pour ce benchmark de gauge-slice.

---

## 7. Relation avec le benchmark linéaire `q_\pm=\delta\pm h`

À 1PM,

\[
q_+^{-1}=I-h+O(h^2),
\qquad
q_-^{-1}=I+h+O(h^2),
\]

donc

\[
C=2h+O(h^2).
\]

Le pull-over devient

\[
\boxed{
\Phi_T(N,v)
=
\left(N,v+2N h^{ij}\partial_jT\right)+O(h^2).
}
\]

Sa valeur est l'identité sur `T=0`, mais

\[
R_N(2M h\,dT)-R_M(2N h\,dT)
=-2h\,w,
\]

ce qui convertit exactement

\[
(I+h)w\to(I-h)w.
\]

C'est la version compacte du York-clock HDA repair précédent.

---

## 8. Seed du générateur scalar

Le descriptor map indique que le générateur parent ne doit pas être lu comme une simple somme avec smearings numériquement identiques hors gauge.

Dans une chart où la branche `+` sert de référence :

\[
\boxed{
C_{BJ}[N,v]
=
C_G[N,v]
+C_+[N,v]
+C_-[N,v+B_N]
}
\]

avec

\[
\boxed{
B_N^i=N(q_-^{ij}-q_+^{ij})\partial_jT.
}
\]

Ainsi le scalar seed contient

\[
\boxed{
H_{BJ}[N]
=
H_G[N]+H_+[N]+H_-[N]+D_-[B_N].
}
\]

Sur la clock slice, `B_N=0`, donc la **valeur** de ce terme est nulle. Mais sa dérivée fonctionnelle ne l'est pas.

En particulier, si `R_NT=N` est fourni par le flow gravitationnel de référence,

\[
\{H_G[N],D_-[B_M]\}-(N\leftrightarrow M)
=
-D_-[(q_-^{-1}-q_+^{-1})w].
\]

Combiné à

\[
\{H_-[N],H_-[M]\}
=D_-[q_-^{-1}w],
\]

on obtient

\[
\boxed{
D_-[q_+^{-1}w]
}
\]

comme requis par le parent `+`.

Le terme `D_-[B_N]` est donc invisible sur la gauge slice mais indispensable dans le bracket.

Statut : `PROVED_HERE` dans le benchmark vacuum/kinematic décrit.

---

## 9. Interprétation Cartan/Holst

Le clock dépend de

\[
K_a{}^i=(A_a{}^i-\Gamma_a{}^i[E])/\gamma,
\]

mais cette `K`-dependence appartient au **frame/descriptor pull-over**. Elle n'oblige pas les physical hatted readouts `\widehat g_\pm[z]` à dépendre de `K`.

Donc ce mécanisme n'active pas automatiquement le no-go « physical K-dependent readout => symplectic correction ». Il utilise la même paire Holst `(E,A)` et seulement une reconstruction elliptique/gauge.

Le coefficient

\[
(q_-^{-1}-q_+^{-1})dT
\]

peut être vu comme le premier bloc temporel-spatial du soldering entre les deux normal/tangent decompositions.

Statut : `PROVED_HERE` pour la dépendance fonctionnelle au sein du benchmark ; `CONJECTURE` pour son lift Cartan/Lorentz covariant complet.

---

## 10. Matter dressing : le premier résidu 2PM

Le point suivant est crucial. Pour une matière générique,

\[
R_N^{full}T
=
\{T,H_G[N]+H_+[N]+H_-[N]\}
=N+\chi_N,
\]

avec

\[
\boxed{
\chi_N
=
\{T,H_+[N]+H_-[N]\}.
}
\]

Si `T` dépend du momentum gravitationnel et les Hamiltoniens matière dépendent de `q`, alors

\[
\chi_N
=
-\left\langle
\frac{\delta T}{\delta\pi^{ij}},
\frac{\delta(H_++H_-)[N]}{\delta q_{ij}}
\right\rangle
\]

est génériquement non nul.

Pour le York clock linéaire `T_Y\propto\Delta^{-1}\pi`, `chi_N` est proportionnel à une inversion elliptique de la trace spatiale du stress KG. À plat, pour un KG,

\[
q_{ij}\frac{\delta H_{KG}[N]}{\delta q_{ij}}
\propto
N\left[-3p^2+(\nabla\phi)^2+3m^2\phi^2\right]
\]

(up to the overall canonical normalization chosen for `T_Y`). Donc `chi_N` est génériquement non nul.

La réaction NN devient alors

\[
-Cw
+
C\left(M\,d\chi_N-N\,d\chi_M\right).
\]

Le premier terme répare le mismatch métrique ; le second est un résidu matter-dressed :

\[
\boxed{
\mathcal R_m^i[N,M]
=
C^{ij}\left(M\partial_j\chi_N-N\partial_j\chi_M\right).
}
\]

Comme `C=O(h)`, ce résidu commence au mixed order `O(hT_matter)`, donc au niveau où le vrai test 2PM/matter-dressed devient pertinent.

Statut : `PROVED_HERE` pour l'existence générique du drift `chi_N` et la forme du résidu sous les hypothèses du clock-connection.

---

## 11. Ce que ce résidu signifie — et ce qu'il ne signifie pas

Il ne réfute pas l'architecture deck+fiber.

Il montre que le **vacuum-normalized York clock** n'est pas automatiquement un unit clock du scalar generator complet avec matière. C'est analogue au fait connu qu'une jauge CMC/York acquiert une lapse-fixing equation dépendante de la matière.

Trois routes restent ouvertes :

1. **Faddeev-Popov/lapse normalization** : définir l'opérateur

   \[
   \mathcal M_T:N\mapsto R_N^{full}T
   \]

   et, s'il est inversible sur les modes considérés, paramétrer la déformation par `\mathcal M_T^{-1}` ;

2. **matter-dressed gauge clock**, sans modifier les physical readouts ;

3. **cross terms contraints** dans le scalar generator, forcés par la chain rule/canonicalisation, annulant `chi_N`.

La route 1 est minimalement invasive car elle peut être interprétée comme un changement de base état-dépendant dans le bundle des contraintes/gauge descriptors, non comme un nouveau DOF.

Statut : `CONJECTURE` pour la fermeture complète après cette normalisation.

---

## 12. Résultats / corrections de cette passe

### `PROVED_HERE`

- `Phi_T(N,v)=(N,v+N(q_-^{-1}-q_+^{-1})dT)` satisfait le morphisme HDA sur `T=0` si `R_NT=N`, exact dans la différence des métriques spatiales.
- Le mécanisme passe NN, NV et VV sur la clock slice.
- Le terme `D_-[B_N]` du scalar seed peut être nul en valeur sur la slice tout en étant indispensable dans le bracket.
- Le `A=q_-^{-1}q_+` du benchmark KG est un **frozen scalar-scalar effective map**, pas le pull-over Diff fondamental.
- Un York clock construit avec la seule paire Holst/ADM fournit la réaction requise sans second spin-2.
- La matière générique produit un clock drift `chi_N` et un résidu mixed `O(hT_matter)` si aucune normalisation/correction supplémentaire n'est introduite.

### `REFUTED`

- « `v -> q_-^{-1}q_+ v` seul est un pull-over Diff/HDA complet ».
- « le vacuum normalization `R_NT=N` du York clock reste automatiquement exact après ajout de matière générique dans un scalar strictement additif ».

### `CONJECTURE`

- Le clock-connection est le chart ADM/time-gauge d'un pull-over Cartan/Holst covariant construit par changement de normal/frame.
- Une normalisation Faddeev-Popov/matter-dressed du lapse supprime le résidu `R_m` sans nouvelle paire canonique.

---

## 13. Prochaine cible

La prochaine passe décisive doit calculer explicitement l'opérateur

\[
\mathcal M_T:N\mapsto\{T,C_{BJ}[N]\}
\]

pour deux KG indépendants au premier ordre matière, puis tester si

\[
\mathcal M_T^{-1}
\]

permet de réexprimer le scalar-scalar bracket avec une structure function purement gravitationnelle, modulo Diff/Gauss, ou si un résidu non-contrainte demeure.

En parallèle, traduire

\[
B_N=(q_-^{-1}-q_+^{-1})dT
\]

en blocs de coframe/soldering Cartan afin de vérifier Gauss/Lorentz diagonal avant de prétendre à une completion covariante.
