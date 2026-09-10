# STATUS — Born–Janus

**Date canonique : 2026-09-10**

## État en une phrase

La piste survivante est désormais beaucoup plus nette : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la slice réduite, reconstruction normale/extrinsic-curvature/charges via le même couple canonique, localizers/embedding auxiliaires à zéro DOF**. La HDA locale testée passe jusqu’à `O_2` dans cette classe ; le Newtonien linéaire, les benchmarks Kerr/JSG de charge, le leading spin Kerr et son passage ADM→Holst passent sans second graviton ni second `omega`. La frontière P0 est maintenant le **mixed odd-mass / even-spin Cartan compatibility test** dans lequel `e_- != e_+` et où la connexion compatible auxiliaire devient réellement nontriviale.

---

## 1. Discipline de statut

- `SOURCE_JANUS` : métriques conjuguées/deux géodésiques/lois de source croisées/grading JSG quand ils proviennent des sources Petit–Souriau–Janus.
- `PROVED_HERE` : one-parent architecture, full-FP/York, embedding source–target, localizers second-class, readout graph-master, Kerr/ADM/Holst constructions dérivées ici.
- `KNOWN_THEOREM` : résultats standards GR/Holst/ADM/elliptiques utilisés comme briques.
- `CONJECTURE` : full nonlinear 4D all-orders Born–Janus action and global completion.
- `REFUTED` : routes fermées dans leurs classes documentées.

Ne pas appeler « Janus publié » nos reconstructions.

---

## 2. Architecture one-parent survivante

Un seul état gravitationnel fondamental

\[
z\in\mathcal P_{grav},
\]

avec deux readouts

\[
g_+[z],\qquad g_-[z],
\]

et deux secteurs matière indépendants

\[
S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Le signe Janus linéaire vient du tangent des readouts sur le quotient physique :

\[
Dg_-|_{phys}=-Dg_+|_{phys},
\]

alors que les directions verticales parentales sont co-transportées avec le même signe de Diff.

Les cross-sources viennent par chain rule :

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

`PROVED_HERE` pour la structure variationnelle graph-master ; architecture globale all-orders `CONJECTURE`.

---

## 3. Split parent constraint embedding / physical readout

Il faut distinguer :

\[
\iota:\mathcal P_{red}\to\mathcal C_{parent}
\]

et

\[
r_\sigma:\mathcal C_{parent}\to\mathrm{Met},
\qquad
\mathscr E_\sigma=r_\sigma\circ\iota.
\]

Les contraintes parentales fixent le second jet de `iota`, pas automatiquement le Hessien intrinsèque de `r_\sigma`.

Donc l’équation de type

\[
A B_2=-J_2
\]

n’est **pas** un sélecteur universel du Hessien physique de readout. Elle ne vaut que pour la courbure normale du constraint embedding ou une sous-classe target-constraint-preserving.

`PROVED_HERE`; l’ancienne universalisation est `REFUTED`.

---

## 4. Dynamic soldering : existence mais non-unicité

Pour

\[
g_-=s^Tg_+^{-1}s,
\]

sur une direction deck-odd,

\[
g_+=G+\epsilon H+\frac{\epsilon^2}{2}B+\cdots,
\qquad
s=G+\frac{\epsilon^2}{2}S+\cdots,
\]

la deck symmetry donne

\[
\boxed{B=HG^{-1}H+S.}
\]

L’involutivité exacte de l’inverse-soldering ne fixe pas `S`.

Donc :

\[
\boxed{\texttt{REFUTED: inverse-soldering + involutivité sélectionnent un unique nonlinear Hessian}.}
\]

Le midpoint dynamique est une donnée de reconstruction à sélectionner par une condition physique supplémentaire, pas un nouveau champ propagant.

---

## 5. Local HDA / scalar constraint jusqu’à `O_2`

Sous les hypothèses : regular nonzero-mode FP patch, une seule paire ADM/Holst, physical spatial readouts configuration-only en reduced Darboux coordinates, deux KG canoniques indépendants, même parent descriptor pull-over, zero/boundary prescription fixée, pas de direct cross-matter density,

\[
\boxed{\mathcal O_2^{ref}=0}
\]

modulo Gauss/Diff et le représentant de structure-function.

Après localisation,

\[
\{C_{loc}[N],C_{loc}[M]\}_D
=D_{loc}[\beta(N,M)]+O(\varepsilon^3).
\]

`PROVED_HERE` dans cette classe.

Le rang gravitationnel reste celui de GR : deux configuration DOF par point à l’ordre testé.

---

## 6. Pourquoi `q_\sigma(Q)` reste préférable

Les anciens tests mixed-matter montrent que genuine horizontal momentum dependence

\[
q_\sigma=q_\sigma(Q,P)
\]

peut générer des noyaux Poisson mixtes source-rich `T_+T_-` non absorbables par un descriptor gravity-only.

Le nouveau benchmark Kerr/JSG montre qu’on **n’a pas besoin** d’ouvrir ce canal pour réaliser le spin : le grading complet peut être porté par le même couple canonique via le secteur momentum/extrinsic-curvature/asymptotic charges.

Ainsi la ligne préférée reste

\[
\boxed{q_\sigma=q_\sigma(Q)}
\]

sur la physical slice, avec la dépendance momentum confinée au normal/descriptor/reconstructed `K_\sigma`.

---

## 7. Newtonien covariant full-FP

Au fond Minkowski, de Donder/full-FP donne un involution linéaire `Gamma` qui fixe les gauges et renverse les horizontales physiques. Pour stress conservés :

\[
\Gamma^\dagger T=-T.
\]

Les readouts

\[
g_+=\eta+h,
\qquad
g_-=\eta+\Gamma h
\]

donnent

\[
T_{eff}=T_+-T_-.
\]

En statique poussière :

\[
\Delta\Phi=4\pi G(\rho_+-\rho_-),
\]

avec like-like attraction et unlike repulsion par géodésiques own-sheet.

`PROVED_HERE` pour cette completion au linéaire.

---

## 8. Kerr/JSG : grading charge vs tangent

Le benchmark exact Kerr sous deck est

\[
(M,a)\mapsto(-M,-a),
\qquad
J=Ma\mapsto J.
\]

`PROVED_HERE` à partir de la géométrie Kerr standard.

Une charge deck-even satisfait

\[
dJ\circ\Gamma=dJ.
\]

Elle annihile donc les tangents deck-odd. Sur la sous-variété exacte Kerr `(M,a)`, `dJ=0` à Minkowski parce que `J=Ma` ; mais sur le full ADM asymptotic phase space, `dJ_{ADM}\neq0` sur les modes de spin.

Cela impose une composante `+1` dans le **full** tangent, mais pas un second graviton.

`PROVED_HERE` sous identification lisse JSG/ADM charge.

---

## 9. Base PT + anti-cotangent = grading JSG complet

Le unfolded first-jet sheet map est

\[
h^D_{ij}(x)=-h_{ij}(-x),
\qquad
p_D^{ij}(x)=+p^{ij}(-x).
\]

Avec les surface charges ADM standard :

\[
\boxed{
(E,P_i,J_i,K_i)_-
=(-E,-P_i,+J_i,+K_i)_+.
}
\]

Donc

\[
P^\mu\text{ odd},
\qquad
J^{\mu\nu}\text{ even},
\]

comme dans le JSG (`SOURCE_JANUS`).

`PROVED_HERE` au linear ADM charge level.

`REFUTED` : `J` even avec `dJ!=0` force `D_Pq_-!=0`.

---

## 10. Leading Kerr spin with one pair

Dans une common stationary exterior section,

\[
\beta_i^J
=2G\frac{(\mathbf J\times\mathbf x)_i}{r^3},
\]

et avec

\[
\dot q=2NK+\mathcal L_\beta q,
\]

on obtient

\[
\boxed{
K^+_{ij}
=\frac{3G}{r^3}
[n_i(\mathbf J\times\mathbf n)_j+n_j(\mathbf J\times\mathbf n)_i].}
\]

Il est tracefree/divergence-free sur `r>0` et son ADM angular momentum vaut `J`.

Avec

\[
N_-=-N_+,
\qquad
\beta_-^J=\beta_+^J,
\]

on trouve

\[
\boxed{K_-^{own}=-K_+^{own}.}
\]

La parent-oriented symplectic convention donne pourtant

\[
\boxed{p_-^{par}=+p_+^{par}.}
\]

Ces deux relations sont compatibles car `p_-^{par}=-p_-^{own}`.

`PROVED_HERE`.

---

## 11. Premier passage Cartan/Holst explicite

Sur le torsion-reduced Holst phase space :

\[
A=\Gamma[E]+\gamma K.
\]

Le normal reflection est

\[
\boxed{\mathcal R_n:(E,K)\mapsto(E,-K)}
\]

ou

\[
\boxed{A\mapsto2\Gamma[E]-A.}
\]

Modulo le standard fixed-boundary `E\delta\Gamma` term :

\[
\boxed{\mathcal R_n^*\Omega_H=-\Omega_H,\qquad \mathcal R_n^2=I.}
\]

Les contraintes se transforment, dans les représentants standards, comme

\[
G_i\mapsto-G_i,
\qquad
D_a\mapsto-D_a,
\qquad
C\mapsto C,
\]

et le constraint zero-set est invariant.

`PROVED_HERE`.

Pour une common metric/coframe spin channel, le même torsion-free Lorentz connection se décompose avec

\[
n\mapsto-n,
\qquad
K\mapsto-K,
\]

mais

\[
\omega^{IJ}\mapsto\omega^{IJ}.
\]

Donc le leading Kerr spin ne demande aucun `omega_-` indépendant et aucune seconde Lorentz gauge group.

`PROVED_HERE`.

Checkpoint : `research/derivations/2026-09-10_Holst_normal_reflection_spin_channel_and_single_Gauss_pass.md`.

---

## 12. Generic non-common readout connection

Quand

\[
e_-^I=M^I{}_Je^J
\]

avec `M(x)` non-Lorentz et variable, aucune connexion compatible torsion-free `omega_-` universellement algébrique en `(e,omega,M)` sans `dM` n’existe.

`PROVED_HERE` / no-go.

La route survivante est le bloc de compatibilité auxiliaire sans terme de courbure :

\[
S_{comp}=\int B_I\wedge(de_-^I+\varpi_-^I{}_J\wedge e_-^J),
\]

avec `B,varpi_-` zero-DOF après contraintes/réduction sur le patch régulier.

`PROVED_HERE` pour le bloc local ; son intégration dans le full 4D action reste `CONJECTURE`.

---

## 13. Source–target embedding / York–CMC

Les embedding variables `X^mu(sigma),P_mu` sont un Stueckelberg/section sector à zéro DOF avec

\[
J_\mu=P_\mu-K_\mu
\]

first-class grâce à l’identité Maurer–Cartan.

Le relative York–CMC localizer a principal FP symbol elliptique

\[
\sigma(M_{rel})\sim |k|^2I_4
\]

sur le patch nonzero-mode/fixed-boundary et ajoute zéro physical DOF.

Le leading common Kerr `Ma=J` coefficient ne force pas de new relative compensator :

\[
\boxed{y_{Ma}=0.}
\]

`PROVED_HERE`.

---

## 14. Stabilité / hyperbolicité

Le TT effectif garde le principal symbol de GR :

\[
A_{eff}=A_{GR}+\Psi^0.
\]

Smooth localized weak KG/scalar backgrounds ne forcent pas de thresholdless TT instability dans les canaux testés.

Le reduced principal symbol factorise en un bloc gravitationnel parent et deux own-sheet KG blocks ; le Cauchy problem réduit est localement bien posé sous common-time nondegeneracy et elliptic gap.

`OPEN` : strong-source/global behavior, strict finite-support causality after constraint elimination.

---

## 15. FRONTIÈRE P0 ACTUELLE

Le leading spin channel ne donne pas de no-go Cartan/Holst.

Le prochain hard test est le **mixed mass–spin Cartan compatibility test** :

\[
\boxed{
\text{odd mass/configuration readout}
\times
\text{even spin/normal sector}
}
\]

au premier ordre où

\[
e_-\neq e_+.
\]

La shortcut « same connection / opposite normal decomposition » ne suffit alors plus. Il faut activer le zero-DOF compatible connection block et calculer explicitement sa contribution à

\[
\Theta_{ext},\qquad G_{IJ},\qquad C,
\]

puis réduire.

Hard falsifier : si après élimination des auxiliaires on obtient

\[
\iota^*\Omega_{ext}\neq\Omega_H
\]

par une correction horizontale, ou si une independent Lorentz-connection momentum pair devient nécessaire, la current minimal one-parent completion est `REFUTED` dans cette classe.

---

## 16. OPEN majeurs

- mixed odd-mass/even-spin first-order Cartan jet ;
- full Gauss + scalar Dirac bracket avec compatibility/localizer actif ;
- exact nonlinear source–target 4-form ;
- parent HDA beyond `O_2` ;
- global/zero-mode/boundary/BMS/corner structure ;
- strong-field Kerr and full multipole tower ;
- global source-foliation/Gribov/caustic issues ;
- nonlinear boundedness ;
- QFT vacuum/unitarity/soft-graviton/microcausality.

---

## 17. Derniers checkpoints

- `0be21e378b74e9b7c11306fd8de47beeaf40400f` — explicit flat York normal operator / quadratic parent constraint source.
- `a720fe2d221fb2f3a123b748ae8da15e45deeb89` — two-KG O2 metric Taylor / sign-channel audit.
- `996e4f0a432858c52f98f49384d9adc8c0c7a5ac` — full-FP static Newtonian regression PASS.
- `547a89cfaf23c0056efbe3f73756ffbdcadb9a6f` — ADM decomposition/readout Taylor closure of matter+descriptor O2.
- `9e16a9a1d797d3c215159e160eb1488a32a15fff` — tangential common readout modulus / normal-graph minimality.
- `6ecca5627ac93a54dde7360734ebf6257729b945` — parent-constraint vs readout Hessian scope correction.
- `6626e2f0b84ec4b4aebaffab53dd91400db13891` — dynamic soldering Hessian underdetermination / Schwarzschild calibration.
- `9ffadb0caabf39203ba5eff8e57756d390469149` — Kerr-Schild/JSG charge-vs-tangent grading.
- `01c735c5814376b31fd9782032f4ba8e49ec5443` — Kerr York–CMC mixed transport / full-phase-space tangent scope correction.
- `8679dfe227a472ea9cff832fdac0997537eaeaf3` — base PT + anti-cotangent ADM charge grading; no momentum-dependent `q` needed.
- `42c357b414a49031f8d486c9847c23edfec520aa` — one-pair Kerr spin / opposite normal / charge evolution.
- `3f4f3c52875b263c098029e684058bdeb99c0767` — Holst normal reflection / single-Gauss leading Kerr spin PASS.
