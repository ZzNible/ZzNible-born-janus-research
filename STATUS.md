# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante. La stationary phase-space antichrony est `REFUTED`; la ligne préférée reste **deux reconstructions `E_±[z]` sur un seul phase space, avec un `Z2` dans le fiber des readouts**. La second-order completion sous le Diff diagonal passe sans nouveau DOF. Nouveau résultat important : **le premier vrai test de refoliation normal-normal HDA passe dans un benchmark TT autour de Minkowski** lorsque le frame est défini relationnellement par des clocks gravitationnels construits à partir des variables ADM elles-mêmes. Le mismatch de structure functions est réparé exactement par le terme d'état-dépendance du lapse/shift pullback. Aucun nouveau champ-clock n'est nécessaire.

## Architecture retenue

\[
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Décomposition exacte :

\[
C[z]=\frac12(g_+[z]+g_-[z]),
\qquad
R[z]=\frac12(g_+[z]-g_-[z]),
\qquad
\boxed{g_\pm=C\pm R.}
\]

Avec `Π_±=sqrt(|g_±|)T_±` :

\[
\boxed{
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
}
\]

La somme des sources couple au common reconstruction, la différence au relative reconstruction.

## Diff diagonal : correction fondamentale du slogan linéaire

Sous un unique Diff parent :

\[
g_\pm[f^*z]=f^*g_\pm[z].
\]

Au vacuum `C[0]=gbar`, `R[0]=0`, pour une direction de gauge `R_0(ξ)` :

\[
\boxed{
DC_0[R_0(\xi)]=\mathcal L_\xi\bar g,
\qquad
DR_0[R_0(\xi)]=0.
}
\]

Donc les deux métriques ont le même tangent sur les directions de jauge. Le signe moins Janus ne peut concerner que des directions physiques sélectionnées.

Si `P_-` projette sur les directions physiques odd et annule les gauge directions :

\[
\boxed{J_1=I-2P_-},
\]

\[
Dg_{+,0}=L,
\qquad
Dg_{-,0}=L\circ J_1.
\]

## Seed linéaire SVT/JSG actuel

Dans une décomposition SVT Minkowski :

- **gauge block** : `+1` (`PROVED_HERE`) ;
- **scalar/Newtonian gravitoelectric** : `-1` pour le benchmark faible (`PROVED_HERE` dans le toy Newtonian ; extension Bardeen relativiste `CONJECTURE`) ;
- **stationary vector/angular momentum** : `+1` imposé par Kerr `(M,J)->(-M,J)` (`PROVED_HERE` pour le benchmark stationnaire ; extension vector générale `CONJECTURE`) ;
- **radiative TT** : `-1` comme choix de completion (`CONJECTURE`, pas `SOURCE_JANUS`) ;
- **asymptotic four-momentum `P^mu`** : `-1` (`SOURCE_JANUS`) ;
- **Lorentz charges `J^{mu nu}`** : `+1` (`SOURCE_JANUS`).

## Second-order tensorial completion — PASS kinematique

Avec

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

la covariance impose

\[
\boxed{r_1'=r_1,}
\qquad
\boxed{r_2'=r_2+2\mathcal L_{\xi_1}r_1.}
\]

Choisir une gauge slice et un dressing `X[z]` donne

\[
\boxed{C=e^{\mathcal L_X}\widehat C,\qquad R=e^{\mathcal L_X}\widehat R,}
\]

avec

\[
\boxed{
c_2=\widehat c_2+2\mathcal L_{X_1}\widehat c_1+(\mathcal L_{X_2}+\mathcal L_{X_1}^2)\bar g,
}
\]

\[
\boxed{r_2=\widehat r_2+2\mathcal L_{X_1}\widehat r_1.}
\]

Aucune nouvelle paire canonique n'est introduite.

## Noyau common 2PM conservé

Sur la gauge slice :

\[
\widehat c_2
=\widehat c_{2,\mathrm{constraint}}
+\widehat c_{2,TT}^{\mathrm{forced}}
+\widehat c_{2,\mathrm{soft/charge}}.
\]

- scalar/longitudinal : contraintes ADM/York ;
- TT nonzero : normal-form pseudodifférentiel d'ordre zéro ;
- `K=0` : charges ADM/Bondi, memory, données de bord.

## No-go conservé — pas de projecteur radiatif covariant metric-only

Pour un graviton massless `k^2=0`, il n'existe pas de projecteur Lorentz-covariant régulier construit seulement avec `eta` et `k` qui annule toutes les gauge directions et conserve les hélicités physiques. Le spatial TT projector reste valide sur phase space ADM réduit mais dépend d'une foliation/frame relationnel.

## Nouveau PASS — clocks gravitationnels relationnels

Autour de Minkowski, pour les modes spatiaux non nuls, définir

\[
\boxed{
\tau_Y=-\frac12\Delta^{-1}\pi,
}
\]

et

\[
\boxed{
X_i=\Delta^{-1}\left(\partial^j h_{ij}-\frac12\partial_i h\right).
}
\]

Dans les conventions ADM adoptées :

\[
\boxed{\delta_N\tau_Y=N,}
\qquad
\boxed{\delta_vX_i=v_i.}
\]

Donc `(tau_Y,X_i)` sont des coordonnées de jauge gravitationnelles construites avec le **même phase space**, pas de nouveaux champs.

## Premier test normal-normal HDA — PASS

Sur une slice TT/time-symmetric :

\[
q^+_{ij}=\delta_{ij}+\epsilon h_{ij},
\qquad
q^-_{ij}=\delta_{ij}-\epsilon h_{ij}.
\]

Pour

\[
\beta_j=N\partial_jM-M\partial_jN,
\]

le parent exige

\[
v_+^i=(\delta^{ij}-\epsilon h^{ij})\beta_j,
\]

alors que le bracket intrinsèque frozen de la branche minus donne

\[
v_{-,intr}^i=(\delta^{ij}+\epsilon h^{ij})\beta_j.
\]

Le mismatch est

\[
-2\epsilon h^{ij}\beta_j.
\]

Le relational clock induit un shift state-dependent

\[
\boxed{b_N^i=2\epsilon N h^{ij}\partial_j\tau_Y+O(3).}
\]

Même si `b_N=0` sur la gauge slice `tau_Y=0`, sa variation donne

\[
\boxed{
(\delta_N b_M-\delta_M b_N)^i
=-2\epsilon h^{ij}\beta_j,
}
\]

qui répare **exactement** le mismatch :

\[
(q_-)^{ij}\beta_j+(\delta_N b_M-\delta_M b_N)^i
=(q_+)^{ij}\beta_j.
\]

Donc le morphisme d'algebroïde HDA passe au premier ordre non trivial TT pour deux déformations normales.

Statut : `PROVED_HERE — FIRST REFOLIATION / NORMAL-NORMAL HDA PASS`.

## Conséquence conceptuelle

Le précédent no-go `configuration-only + shared normal` reste valide. La correction minimale requise est désormais identifiée :

\[
\boxed{
\text{le pullback de refoliation doit dépendre du momentum/extrinsic curvature, ou équivalent.}
}
\]

Le York-clock construit à partir de `pi` fournit exactement cette dépendance sans ajouter de DOF.

## Matière à ce benchmark

La branche matière minus utilise le lapse/shift pullback état-dépendant ; la plus branche utilise le parent descriptor. Au niveau de la structure function HDA testée ici, aucune relation entre les deux matières indépendantes n'est imposée.

Full matter-backreacting scalar closure reste `OPEN`.

## Fiber Z2

\[
\mathbb G[z]=\mathrm{diag}(g_+[z],g_-[z]),
\qquad
\tau=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]

`tau` échange les outputs sans imposer de dynamical symmetry sur `z`.

## No-go conservés

1. deux EH/GR indépendants ;
2. metric-only local naturel ;
3. Holst algébrique minimal ;
4. shared-normal configuration-only nonconforme ;
5. auxiliaire algébrique unique ;
6. mean-connection midpoint ;
7. multiplicateur local common hyperbolique ;
8. common finite-jet local ;
9. stationary dressed phase-space antichrony : `Z5 != 0` hard ;
10. full linear antipode sur les gauge directions ;
11. projecteur radiatif metric-only Lorentz-covariant régulier on-shell.

## Frontière centrale révisée

Le premier obstacle de refoliation TT est franchi. Le prochain test vraiment discriminant est maintenant :

1. **scalar/Newtonian + TT combiné** avec les mêmes clocks relationnels ;
2. extension away from `pi=0` ;
3. normal-spatial bracket et normal-normal bracket complet ;
4. insertion du `c2,r2` second-order complet ;
5. matières indépendantes avec backreaction ;
6. zero modes `Delta^{-1}` remplacés par charges ADM/Bondi/boundary data ;
7. traduction Cartan/Holst/Lorentz-covariant du clock/frame relationnel.

Détails :
- `research/derivations/2026-08-26_second_order_equivariant_reconstruction.md`
- `research/derivations/2026-08-26_covariant_linear_projector_no_go.md`
- `research/derivations/2026-08-26_refoliation_york_clock_hda_pass.md`
