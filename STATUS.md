# STATUS — Born–Janus

**Date canonique : 2026-09-09**

## État en une phrase

La piste survivante est désormais : **un seul phase space gravitationnel Holst/Cartan / deux readouts physiques `g_±[z]` / deux matières own-sheet indépendantes / une seule Diff-Lorentz parentale / readout réduit elliptique `Psi^0` / localisation canonique locale par auxiliaires second-class à zéro DOF / clock d'embedding seulement comme redondance Stueckelberg à zéro DOF**. Dans la classe régulière configuration-only testée, la HDA passe localement jusqu'à `O_2`, le rang gravitationnel reste celui de GR, le secteur TT garde le même principal symbol, la stabilité faible-source et l'hyperbolicité réduite passent, et le tilt hypersurface-orthogonal ne crée pas de défaut horizontal à `O_2`. La frontière P0 est maintenant **l'écriture d'une vraie action 4D Cartan/Holst locale dont le Legendre--Dirac reproduit exactement ce parent Stueckelbergized, sans scalar clock physique supplémentaire**.

---

## 1. Discipline de statut

### `SOURCE_JANUS`

Le corpus Petit/Souriau/Janus fournit notamment : métriques conjuguées, deux familles géodésiques, lois de source croisées dans plusieurs régimes et grading JSG/PT. La formulation EPJC 2024 varie deux métriques et contient deux blocs Einstein--Hilbert.

### `PROVED_HERE`

L'architecture ci-dessous **n'est pas Janus publié**. C'est une completion candidate construite ici pour conserver un seul contenu spin-2 fondamental et produire les cross-sources par chain rule.

### `CONJECTURE`

L'existence d'une action 4D locale, covariante, all-orders réalisant toute cette architecture reste non prouvée.

---

## 2. Architecture one-parent survivante

Un seul état gravitationnel fondamental :

\[
\boxed{z\in\mathcal P_{grav}.}
\]

Deux readouts physiques :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières propres :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire est porté par le tangent physique :

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys},}
\]

alors que les directions de jauge parentales sont transportées avec le même signe par la même Diff/Lorentz.

Les sources parentales viennent de

\[
\boxed{(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_- .}
\]

Pas de deuxième EH, pas de deuxième paire TT indépendante.

---

## 3. Deck réduit / inverse-frame / Cayley

Sur un patch réduit régulier :

\[
\boxed{j(Q,P)=(-Q,+P),\qquad j^*\Omega_{red}=-\Omega_{red}.}
\]

`PROVED_HERE` localement.

Avec

\[
\mathfrak m=\frac12(e_+^{-1}+e_-^{-1}),
\qquad
\mathcal K=e_+^{-1}-e_-^{-1},
\]

on a

\[
\mathfrak m\circ j=\mathfrak m,
\qquad
\mathcal K\circ j=-\mathcal K.
\]

Définissant

\[
A=\frac12\mathfrak m^{-1}\mathcal K,
\]

alors

\[
\boxed{e_\pm^{-1}=\mathfrak m(I\pm A)},
\qquad
\boxed{\Lambda=e_-e_+^{-1}=(I-A)^{-1}(I+A)}.
\]

Sur la branche logarithmique positive `Lambda=e^X` :

\[
\boxed{A=\tanh(X/2).}
\]

Le common nonlinear forcé peut donc être porté par la même paire canonique, même s'il contient une composante TT composite.

---

## 4. No-go local direct

### `REFUTED`

Une reconstruction régulière finite-jet directe

\[
e_-=F[e,\omega]
\]

sur la seule paire Cartan/Holst ne peut être simultanément :

- `+1` sur toutes les directions de jauge spatiale ;
- `-1` sur les directions TT physiques ;
- régulière sur un open hard momentum set.

Le linear symbol d'un finite-jet map est polynomial en `k`, alors que la séparation gauge/physical requiert un projecteur elliptique.

Le bon linear reflection est

\[
\boxed{\Gamma_{ref}=I-2H=-I+2R\mathcal M^{-1}D\chi.}
\]

Donc la nonlocalité réduite elliptique n'est pas optionnelle dans cette classe.

---

## 5. Localisation elliptique : zéro DOF

Le readout réduit contient des équations locales avant inversion :

\[
\boxed{\mathcal L_{AB}(z)a^B=\mathcal S_A(z).}
\]

Introduire `(a^A,p_A)` et imposer

\[
\boxed{p_A\approx0,\qquad \Theta_A:=\mathcal L_{AB}a^B-\mathcal S_A\approx0.}
\]

Sur le regular nonzero-mode patch, `mathcal L` est inversible ; `(p_A,Theta_A)` est second-class et retire exactement les dimensions ajoutées.

\[
\boxed{\Delta N_{DOF}^{aux}=0.}
\]

`PROVED_HERE`.

Le pullback de la forme symplectique est la forme originale, et le Dirac bracket reproduit exactement la chain rule de

\[
a_*(z)=\mathcal L^{-1}\mathcal S[z].
\]

Ainsi la spatial `Psi^0` nonlocality peut être une nonlocalité de **réduction**, pas nécessairement une nonlocalité fondamentale.

---

## 6. Une scalar constraint parentale locale jusqu'à `O_2`

Dans la classe :

- regular FP nonzero-mode patch ;
- une seule paire ADM/Holst gravitationnelle ;
- physical spatial readouts configuration-only sur la reduced slice ;
- deux canonical KG indépendants ;
- same-parent descriptor pull-over ;
- reference-leaf extension ;
- zero/boundary prescription fixée ;
- pas de direct cross-matter density ;

le reduced residual satisfait

\[
\boxed{\mathcal O_2^{ref}=0.}
\]

`PROVED_HERE`.

Après localisation, le parent local satisfait sous Dirac bracket

\[
\boxed{\{C_{loc}[N],C_{loc}[M]\}_D
=D_{loc}[\beta(N,M)]+O(\varepsilon^3).}
\]

`PROVED_HERE` dans cette classe.

Le rang local et la primary TT kinetic Hessian restent ceux du parent GR/Holst :

\[
\boxed{2\text{ gravitational configuration DOF per point}}
\]

à l'ordre testé.

Ce n'est pas encore un théorème all-orders/global.

---

## 7. Stabilité et hyperbolicité déjà passées

Le reduced TT operator a

\[
A_{eff}=A_{GR}+V_{eff},
\qquad V_{eff}\in\Psi^0,
\]

et donc

\[
\boxed{\sigma_2(A_{eff})=\sigma_2(A_{GR}).}
\]

`PROVED_HERE` dans la classe testée : pas de nouveau UV TT kinetic ghost ni de nouveau UV gradient sign.

Pour smooth localized weak source, les KG et gravitational scalar Schur channels ne forcent pas d'instabilité thresholdless sur le patch coercif.

Le principal symbol réduit factorise :

\[
\boxed{\mathcal P=\operatorname{diag}(P_G,P_+,P_-).}
\]

Donc : un seul gravitational characteristic cone parent + deux own-sheet KG matter cones.

Le reduced Cauchy problem est localement well-posed à l'ordre testé sous common-time nondegeneracy et elliptic spectral gap.

`OPEN` : strict finite-support causality après élimination des contraintes.

---

## 8. Observer / tilt : frontière corrigée

Un observateur timelike général n'est pas nécessairement normal à une foliation.

Autour de Minkowski,

\[
u^\flat=-dt+\alpha v_i dx^i
\]

est hypersurface-orthogonal iff

\[
\partial_{[i}v_{j]}=0,
\]

soit localement

\[
v_i=\partial_i\tau.
\]

`PROVED_HERE` + Frobenius `KNOWN_THEOREM`.

Pour l'embedding

\[
X^0=\alpha\tau(x),
\]

on obtient

\[
q_{ij}=\delta_{ij}-\alpha^2\tau_i\tau_j,
\qquad
K_{ij}=\alpha\tau_{ij}+\cdots,
\]

et le scalar constraint de Minkowski se réannule à l'ordre testé.

Le terme `-tau_i tau_j` peut avoir une TT projection sans constituer une nouvelle donnée TT indépendante.

Avec une perturbation TT physique, le differentiated full-FP identity

\[
(DH)[\delta z]R[\tau]+H(DR)[\delta z][\tau]=0
\]

implique

\[
\boxed{P_H\delta_\tau F_\pm=0}
\]

through `O_2`.

Donc le hypersurface-orthogonal tilt ne donne pas de covariantization no-go à cet ordre.

---

## 9. Clock 4D : trichotomie Legendre--Dirac

### A. Regular ordinary scalar clock

Ajouter un scalar pair `(T,P_T)` sans nouvelle dégénérescence first-class porte le comptage ADM de 2 à 3 configuration DOF.

`PROVED_HERE` sous regular Legendre assumptions.

### `REFUTED`

« Diff covariance seule rend automatiquement un nouveau clock scalar non physique. »

### B. Second-class clock

Deux contraintes second-class peuvent retirer `(T,P_T)` et donner zéro DOF, mais elles fixent une relation de foliation ; elles ne produisent pas une liberté d'observateur.

`PROVED_HERE`.

### C. Stueckelberg embedding clock

Ajouter d'abord une paire triviale avec

\[
P_T\approx0.
\]

Transporter ensuite tout le parent par la même canonical section map `U_T`.  Si

\[
\frac{\delta}{\delta T(x)}U_TF
=\{U_TF,K_T(x)\}_D,
\]

alors la contrainte clock devient

\[
\boxed{J_T(x)=P_T(x)-K_T(x)\approx0.}
\]

La Maurer--Cartan identity garantit localement son first-class character et

\[
\{U_TF,J_T\}=0.
\]

Cette extension est canoniquement équivalente au parent sans clock :

\[
\boxed{\Delta N_{DOF}^{clock}=0.}
\]

`PROVED_HERE` localement.

Ce `J_T` n'est pas `Diff_+ x Diff_-` : il ne crée pas une seconde gauge gravitationnelle ; il enlève seulement la redondance du choix de section/embedding ajouté artificiellement.

---

## 10. Pourquoi `T -> T+epsilon` seul ne suffit pas

Avec

\[
n_\mu=-\frac{\nabla_\mu T}{\sqrt{-X}},
\qquad X=\nabla T\cdot\nabla T<0,
\]

on a à métrique fixée

\[
\boxed{\delta n_\mu
=-\frac1{\sqrt{-X}}h_\mu{}^\nu\nabla_\nu\epsilon.}
\]

Donc un localizer réellement dépendant de `n(T)` ou du spatial projector change génériquement sous une shift locale du clock si les autres champs restent fixes.

### `REFUTED`

Le required observer gauge n'est pas génériquement une simple shift de `T` agissant seule.

La compensation doit transporter simultanément gravité, matières et auxiliaires : c'est précisément le rôle de `J_T=P_T-K_T`.

---

## 11. Global : limite de Torre

`KNOWN_THEOREM` : C. G. Torre, Phys. Rev. D 46 (1992) R3231, a montré dans le cas vacuum closed-universe qu'on ne peut pas identifier globalement la constraint surface de GR à celle d'une théorie paramétrée générale.

Conséquence de scope :

\[
\boxed{\text{notre clock/embedding construction est locale/patchwise jusqu'à preuve globale contraire}.}
\]

Cela est cohérent avec le regular FP/nonzero-mode patch utilisé depuis le début.

---

## 12. FRONTIÈRE P0 ACTUELLE

Le problème le plus précis est désormais :

\[
\boxed{
\begin{array}{c}
\text{Construire une action locale 4D Cartan/Holst telle que son Legendre--Dirac}\
\text{produise }J_T=P_T-K_T\text{, le secteur elliptique second-class à 0 DOF,}\
\text{et la même unique HDA parentale, puis redonne le parent testé en gauge }T=0.
\end{array}}
\]

Le hard falsifier d'une candidate action est :

1. faire le `3+1` split sans fixer `T` ;
2. calculer les primary momenta ;
3. dérouler Dirac ;
4. chercher un first-class `J_T` ou équivalent ;
5. vérifier qu'il préserve les elliptic second-class constraints ;
6. fixer `T=0` et retrouver exactement les contraintes locales déjà testées à `O_2`.

Si le clock Legendre map est regular et qu'aucun `J_T` n'apparaît, cette action candidate est `REFUTED` comme minimal zero-DOF covariantization.

---

## 13. OPEN explicites

- explicit manifest 4D Cartan/Holst differential-form action ;
- all-orders HDA au-delà du local `O_2` PASS ;
- all-orders/global rank = exactement 2 gravitational DOF ;
- global FP/embedding atlas, Gribov, isotropy ;
- homogeneous/zero/boundary modes et charges ;
- strict support causality du reduced `Psi^0` readout ;
- finite-amplitude slicing/common-time failures ;
- strong-field/strong-source stability ;
- possible true horizontal higher-order `P` dependence ;
- QFT vacuum / unitarity / soft-graviton / microcausality.

---

## 14. Derniers checkpoints canoniques

- `2f094b6d689f6d2f2c85569197a1f6c325355825` — local second-order reference-leaf PASS.
- `1a7b2f2ee72ee3dcfabea5efbf091592b0a4b8f6` — gravitational scalar weak-source IR bound.
- `8afb32803630d6d723d20266072bda1a670f63e2` — reduced hyperbolicity/no-loss PASS.
- `9ca078f5ebb028f6b9adca977a9dfeba3ee94fb0` — finite-jet Cartan no-go + zero-DOF elliptic localization.
- `f3e8a9e048640e3bc8bd0e51464e1926d88c56fd` — explicit local Dirac parent / one scalar through `O_2`.
- `58c04974e738ffadf18f510872f66e159c9cd02a` — observer/Stueckelberg covariantization criterion.
- `d7b3a4cf474b75c4a59e2cb2a526d02b2dd9582c` — hypersurface-orthogonal tilt PASS through `O_2`.
- `36f216647299c0a347a859a69c75ebc37024cc86` — clock Stueckelberg Legendre--Dirac PASS and global boundary.
