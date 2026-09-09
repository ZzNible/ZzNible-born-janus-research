# STATUS — Born–Janus

**Date canonique : 2026-09-09**

## État en une phrase

La piste survivante est toujours **un seul phase space gravitationnel / deux métriques physiques induites / deux matières own-sheet indépendantes / une seule Diff-Lorentz parentale / aucune seconde paire spin-2**. Dans la classe locale de référence où le readout physique réduit est configuration-only et spatialement elliptique/pseudodifférentiel d'ordre zéro, nous avons désormais un **PASS local non circulaire jusqu'au second ordre**, un contrôle local du rang, aucune nouvelle direction TT cinétique, une stabilité TT UV et faible-source IR, puis un **PASS d'hyperbolicité réduite/no-derivative-loss** sur le patch régulier. La frontière n'est donc plus un défaut local évident à `O_2`, mais la construction d'un **parent Cartan/Holst local et covariant** qui reproduit ce readout réduit sans nouvelle paire propagative, avec contrôle des zero/boundary modes et de toute éventuelle dépendance physique horizontale en momenta.

---

## 1. Source Janus versus completion Born–Janus

### `SOURCE_JANUS`

Le corpus Petit/Souriau/Janus fournit les métriques conjuguées, deux familles géodésiques, des lois de sources croisées dans plusieurs régimes et le grading JSG/PT. La formulation EPJC 2024 varie deux métriques et contient deux blocs Einstein–Hilbert.

### `PROVED_HERE`

L'architecture one-parent étudiée ici **n'est pas Janus publié**. C'est une completion candidate destinée à conserver un seul contenu spin-2 fondamental tout en reproduisant le signe Janus par reconstruction/chain rule.

---

## 2. Architecture survivante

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

Le signe Janus linéaire vient du tangent opposé des readouts sur le quotient physique,

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys},}
\]

alors que les directions de jauge parentales sont transportées par la même Diff/Lorentz.

Les sources parentales sont obtenues par chain rule :

\[
\boxed{(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_- .}
\]

Statut global de l'architecture : `CONJECTURE`.

---

## 3. No-go structurants conservés

### `REFUTED`

- deux EH/GR indépendants comme completion one-graviton sans dégénérescence explicite ;
- metric-only local natural antipode ;
- regular finite-jet same-slice one-ADM readout exactement gauge-even / physical-TT-odd ;
- configuration-only **ultralocal** one-HDA readout avec odd TT non nul pour deux matières minimales indépendantes ;
- generic physical momentum-dependent additive two-matter repair ;
- pure-gravity regular auxiliary Dirac repair du mixed-stress obstruction ;
- direct local cross-matter action laissant les deux matières exactement minimales ;
- Bianchi seul comme sélecteur unique ;
- fixed/state-independent inverse soldering comme dynamique générique ;
- exact bivariation plus deux generic vacuum Einstein constraints ;
- raw frozen off-slice `3/340` / `-3/340` comme no-go physique ;
- DeWitt autonomous-minus kinetic anchor comme condition universelle ;
- unrestricted `Y`/full-FP dependence comme principe de sélection suffisant ;
- spatial `Psi^0` nonlocality seule implique automatiquement ill-posedness/hyperbolicity failure dans la classe réduite testée.

La sortie minimale survivante reste **elliptique/pseudodifférentielle sur la slice**, avec dépendance physique en momenta sévèrement contrainte et dépendance verticale FP autorisée.

---

## 4. Deck réduit, inverse-frame et Cayley

Sur un patch réduit régulier :

\[
\boxed{j(Q,P)=(-Q,+P),\qquad j^*\Omega_{red}=-\Omega_{red}.}
\]

`PROVED_HERE` localement.

Une seule embedding de coframe `e(z)` donne

\[
\boxed{e_+(z)=e(z),\qquad e_-(z)=e(jz),}
\]

sans nouvelle donnée de Cauchy.

Définir

\[
\mathfrak m=\frac12(e_+^{-1}+e_-^{-1}),
\qquad
\mathcal K=e_+^{-1}-e_-^{-1}.
\]

Alors

\[
\boxed{\mathfrak m\circ j=\mathfrak m,\qquad \mathcal K\circ j=-\mathcal K.}
\]

`PROVED_HERE`.

Avec

\[
A=\frac12\mathfrak m^{-1}\mathcal K,
\]

on a exactement

\[
\boxed{e_\pm^{-1}=\mathfrak m(I\pm A),}
\]

et

\[
\boxed{\Lambda=e_-e_+^{-1}=(I-A)^{-1}(I+A).}
\]

Sur la branche logarithmique positive `Lambda=e^X`,

\[
\boxed{A=\tanh(X/2).}
\]

`PROVED_HERE` pointwise sur le patch régulier.

Le common 2PM forcé est encodable dans `mathfrak m` avec la **même** paire canonique ; il n'implique pas une deuxième paire spin-2 tant qu'aucune donnée homogène indépendante n'est ajoutée.

---

## 5. Parité mixte `Q/P`

Pour un objet deck-odd `A(Q,P)` au point fixe :

\[
D_PA=0,
\qquad
D^2_{QQ}A=0,
\qquad
D^2_{PP}A=0,
\]

mais

\[
\boxed{D^2_{QP}A\text{ n'est pas forcé à zéro}.}
\]

`PROVED_HERE`.

Sur une trajectoire deck-symétrique à un seul paramètre, `Q` est odd et `P` even ; le vrai mixed `QP` n'apparaît donc qu'à ordre impair supérieur et ne contredit pas `A_2=0`.

`PROVED_HERE`.

Une dépendance `QP` provenant uniquement du transport FP vertical n'est pas une nouvelle physical momentum dependence. Une nonzero reduced-horizontal `D^2_{QP}F_S` serait en revanche une nouvelle hypothèse de completion et doit être testée séparément.

---

## 6. Full FP / reference-leaf

Sur un regular reference gauge patch,

\[
\mathcal M_0=D\chi_0R_0,
\qquad
Q_0=\mathcal M_0^{-1}D\chi_0,
\qquad
H_0=I-R_0Q_0,
\]

avec

\[
Q_0R_0=I,
\qquad
H_0R_0=0.
\]

`PROVED_HERE`.

La section closure-independent est

\[
\boxed{
\mathfrak s_0(F_S)(G_0(y)\cdot s)=G_0(y)\cdot F_S(s).
}
\]

`PROVED_HERE` localement.

Son premier jet :

\[
\boxed{D\mathfrak s_0(F_S)=DF_SH_0+K_0Q_0.}
\]

L'extension exacte de jauge annule le raw commutator `3/340`/`-3/340`; ce nombre reste un unit test de la lift, pas un no-go physique.

`PROVED_HERE`.

Pour canonical KG, le York/FP operator contient le matter dressing

\[
\boxed{
\mathcal M_Y[N]
=\sqrt q\left[-2D^2N+2NK_{ij}K^{ij}+\frac12N(\rho+S)\right],
}
\]

et à point time-symmetric

\[
\boxed{\rho+S=2[(\pi_\phi/\sqrt q)^2-V].}
\]

`PROVED_HERE` dans la classe déclarée.

---

## 7. Second-order HDA : premier PASS non circulaire

Dans la classe fixée :

- regular nonzero-mode reference FP patch ;
- un parent ADM/Holst gravitational pair inchangé through this order ;
- physical spatial readouts configuration-only sur la reduced slice ;
- deux canonical KG indépendants ;
- same-vector descriptor pull-over ;
- reference-leaf extension ;
- boundary/zero modes fixés par prescription ;
- aucune direct cross-matter density ;

le résidu

\[
\mathcal O_2^{ref}
\]

se décompose en blocs matter / cross / gravitational-symplectic / descriptor / lift, et chaque bloc s'annule modulo Gauss/Diff et la prescription de bord.

\[
\boxed{\mathcal O_2^{ref}=0.}
\]

Statut : `PROVED_HERE` dans cette classe locale, pas all-orders.

Le rang local reste celui du parent dans les coordonnées abélianisées, et la primary TT kinetic Hessian est celle du parent GR.

`PROVED_HERE` à l'ordre testé.

---

## 8. Source selector renforcé

Une famille canonical-KG peut être choisie avec

\[
\Pi=0,
\qquad
j_i=0,
\qquad
\rho+S=-2V
\]

fixés, tout en variant librement le gradient spatial `v_i`.

La réponse métrique

\[
B(v)=\frac14|v|^2I-\frac12vv^T
\]

engendre tout `Sym^2(R^3)`.

`PROVED_HERE`.

Ainsi, même avec le CMC/York FP matter dressing, le mixed finite-difference selector impose que la partie source-visible nonlocale du cross-kernel soit supprimée/order-zero dans la classe séparable déclarée.

`PROVED_HERE`.

En particulier, une correction common quadratique en `P` nonlocale et horizontalement physique ne peut pas être sauvée uniquement par le matter-dressed FP dans cette classe.

`REFUTED` conditionnellement à cette hypothèse de readout.

Important : l'ancien besoin d'un `P^2` common provenant de **deux autonomous sheet Einstein constraints** n'est plus une exigence universelle du programme one-parent.

---

## 9. Stabilité TT déjà contrôlée localement

Pour le reduced TT quadratic operator,

\[
A_{eff}=A_{GR}+V_{eff},
\qquad
V_{eff}\in\Psi^0.
\]

Donc

\[
\boxed{\sigma_2(A_{eff})=\sigma_2(A_{GR}).}
\]

`PROVED_HERE`.

Avec la même positive TT kinetic Hessian :

\[
\boxed{\text{pas de nouveau UV TT kinetic ghost ni de nouveau UV gradient sign à l'ordre testé}.}
\]

`PROVED_HERE` dans la classe locale.

Le canal de relaxation KG admet un critère Birman--Schwinger. Pour smooth localized weak KG source, ce canal est form-small en 3D et n'impose pas une instability thresholdless.

`PROVED_HERE`.

Après same-background subtraction, le gravitational scalar/conformal Schur channel est lui aussi bounded pour une source localisée avec scalar coercivity :

\[
\boxed{\|K_{BS,grav}(0)\|<\infty.}
\]

`PROVED_HERE` dans la classe weak/localized/coercive.

`REFUTED` dans cette classe : le simple Coulomb `1/r` ou le simple inverse-Laplacian common force automatiquement une instabilité TT arbitrairement faible.

---

## 10. Hyperbolicité / well-posedness réduite

Pour chaque canonical KG sector,

\[
\omega_{\sigma,\pm}(k)
=\beta_\sigma^ik_i
\pm N_\sigma\sqrt{q_\sigma^{ij}k_ik_j}.
\]

Sur le regular inverse-coframe/Cayley spatial patch, `q_sigma` est positive definite par invertibilité du coframe.

`PROVED_HERE`.

Dans la configuration-only class, les gravity-matter et plus/minus couplings deviennent subprincipaux après simultaneous first-order reduction. Le principal symbol factorise donc :

\[
\boxed{
\mathcal P
=\operatorname{diag}(P_G,P_+,P_-).
}
\]

`PROVED_HERE` through the tested order.

Les caractéristiques sont : un seul parent gravitational cone + deux own-sheet KG cones. Aucun nouveau gravitational characteristic branch n'apparaît.

`PROVED_HERE`.

Sur un hard Sobolev/elliptic patch (`s>7/2`, zero mode fixé), les common `Delta^{-1}` reconstructions et le regular FP/York inverse sont no-loss `H^s -> H^s`. Le reduced energy estimate ferme.

\[
\boxed{\text{local reduced Cauchy PASS through the tested finite order}.}
\]

`PROVED_HERE` sous common-time nondegeneracy, elliptic spectral gap et regular reference parent.

`OPEN` : strict finite-support causality. Un `Psi^0` spatial readout peut rester bien posé tout en générant des spatial support tails. Il faut déterminer si cette nonlocalité est seulement la forme réduite d'un parent covariant local.

---

## 11. FRONTIÈRE P0 ACTUELLE

La question la plus utile est maintenant :

\[
\boxed{
\text{Existe-t-il un parent Cartan/Holst local et covariant à une seule paire, dont la réduction produit le readout elliptique/pseudodifférentiel sélectionné ?}
}
\]

Ce parent doit simultanément :

1. garder une seule paire gravitationnelle ;
2. reproduire les deux own-sheet readouts et le signe Janus ;
3. reproduire le common nonlinear forcé sans donnée homogène supplémentaire ;
4. donner une seule Diff/Lorentz et une seule scalar/refoliation gauge orbit ;
5. expliquer le `Psi^0` spatial nonlocality comme constraint/gauge reduction plutôt que comme interaction fondamentale instantanée ;
6. traiter les zero/boundary modes globalement ;
7. déterminer si le true selected common solver reste configuration-only ou exige une horizontal physical `D_PF_S` / `D^2_{QP}F_S`.

Statut : `OPEN` / P0.

Si une local covariant parent realization est impossible, ce sera le no-go le plus propre atteint à ce jour et l'hypothèse minimale à modifier devra être identifiée.

---

## 12. Ce qui reste explicitement OPEN

- local/covariant Cartan--Holst parent realization du readout réduit ;
- full all-orders HDA, au-delà du second-order local PASS ;
- exact infinite-dimensional constraint rank et deux gravitational DOF globalement ;
- global atlas / Gribov / isotropy ;
- boundary charges et homogeneous/zero modes ;
- finite-amplitude common-time cone/slicing failures ;
- strong-source / strong-field stability ;
- genuine horizontal momentum-dependent higher-order readouts ;
- strict physical causality de la reconstruction nonlocale ;
- QFT vacuum / unitarity / soft-graviton / microcausality.

Aucun résultat réduit, FLRW, Kerr, minisuperspace ou perturbatif n'est promu silencieusement en théorie complète.

---

## 13. Dernières dérivations canoniques prioritaires

- `research/derivations/2026-09-08_reference_leaf_second_order_local_pass_and_rank_check.md`
- `research/derivations/2026-09-08_reduced_tt_schur_complement_uv_stability_and_ir_frontier.md`
- `research/derivations/2026-09-08_birman_schwinger_ir_test_and_weak_localized_kg_stability.md`
- `research/derivations/2026-09-09_one_pair_inverse_frame_reconstruction_through_2PM_and_exact_cayley_exponential_bridge.md` (voir commit `82cf27c...` si nom exact différent dans l'arbre)
- `research/derivations/2026-09-09_mixed_QP_parity_full_FP_vertical_cancellation_and_source_selector.md`
- `research/derivations/2026-09-09_gravitational_scalar_schur_ir_boundedness_and_coulomb_tail_scope.md`
- `research/derivations/2026-09-09_reduced_hyperbolicity_order_zero_readout_and_common_slice_selector.md`

Derniers commits structurants :

- `2f094b6d689f6d2f2c85569197a1f6c325355825` — second-order local PASS ;
- `0c151295246ee5bc0fe645a6267131fabe53de33` — UV Schur stability ;
- `db534f230f9a364b5f3a9c74f6902f08f1d0d837` — Birman--Schwinger weak localized KG ;
- `82cf27c62702d132defcd36b934f958cb92a6090` — one-pair inverse-frame/Cayley ;
- `7fcee6008e22b38c46ba0c2477ffa5aa847b21ba` — mixed `QP` + source selector ;
- `1a7b2f2ee72ee3dcfabea5efbf091592b0a4b8f6` — gravitational scalar Schur IR boundedness ;
- `8afb32803630d6d723d20266072bda1a670f63e2` — reduced hyperbolicity/no-loss PASS.

Les ledgers détaillés antérieurs restent historiques ; les dérivations datées et ce `STATUS.md` priment pour la frontière courante en cas de formulation ancienne contradictoire jusqu'à synchronisation complète des ledgers.
