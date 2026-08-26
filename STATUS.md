# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante. La stationary phase-space antichrony est `REFUTED`; la ligne préférée est **deux reconstructions `E_±[z]` sur un seul phase space, avec un `Z2` dans le fiber des readouts**. La deuxième-order completion sous le Diff diagonal peut être reconstruite à partir d'une gauge slice sans nouveau DOF. En revanche, un nouveau no-go montre que le grading radiatif ne peut pas être un projecteur Lorentz-covariant régulier construit avec le metric perturbation seul sur le cône nul : une structure de référence/bord/foliation est inévitable. Le verrou central se déplace donc vers la **refoliation / single-HDA avec frame relationnel ou boundary-defined**.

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

Donc les deux métriques ont le **même** tangent sur les directions de jauge. Le signe moins Janus ne peut concerner que des directions physiques sélectionnées.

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

Le character operator candidat est donc, par strates :

\[
\boxed{
J_1
=+I_{\mathcal G}
\oplus(-I)_S
\oplus(+I)_V
\oplus(-I)_T
\oplus(-I)_{P^\mu}
\oplus(+I)_{J^{\mu\nu}}.
}
\]

## Second-order tensorial completion — nouveau PASS kinematique

Avec

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

la covariance tensorielle impose

\[
\boxed{r_1'=r_1,}
\]

\[
\boxed{r_2'=r_2+2\mathcal L_{\xi_1}r_1,}
\]

et les lois standard correspondantes pour `c1,c2`.

Choisir une gauge slice et noter les kernels réduits par des hats. Si `X[z]` est la diffeo field-dependent ramenant la slice vers le représentant arbitraire :

\[
\boxed{C=e^{\mathcal L_X}\widehat C,\qquad R=e^{\mathcal L_X}\widehat R.}
\]

À 2PM :

\[
\boxed{
c_2=\widehat c_2+2\mathcal L_{X_1}\widehat c_1+(\mathcal L_{X_2}+\mathcal L_{X_1}^2)\bar g,
}
\]

\[
\boxed{r_2=\widehat r_2+2\mathcal L_{X_1}\widehat r_1.}
\]

Donc la gauge completion tensorielle des kernels TT/scalar/longitudinal est fixée sans nouvelle paire canonique. Le choix réduit minimal `hat r2_TT=0` reste une hypothèse de completion, pas un theorem.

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

Ce common ne représente pas un second graviton tant qu'aucune solution homogène indépendante n'est admise.

## Nouveau no-go — pas de projecteur radiatif covariant metric-only

Pour un graviton massless `k^2=0`, il n'existe pas de projecteur Lorentz-covariant régulier construit seulement avec `eta` et `k` qui :

1. annule toutes les gauge directions `k_(mu xi_nu)` ;
2. agit comme identité sur les hélicités physiques.

Le transverse projector covariant utilise

\[
\theta_{\mu\nu}=\eta_{\mu\nu}-\frac{k_\mu k_\nu}{k^2},
\]

et devient singulier précisément sur le cône nul.

Donc :

\[
\boxed{
\text{le grading radiatif }P_-\text{ ne peut pas être un readout covariant metric-only sans structure supplémentaire.}
}
\]

Le spatial TT projector reste valide sur phase space ADM réduit, mais dépend d'une foliation. Une reconstruction covariante radiative exige au moins un reference vector/frame, une gauge section, des données Bondi/scattering, ou une structure relationnelle/deck.

## Conséquence pour la refoliation/HDA

La nonlocalité/relationnalité n'est plus seulement un effet 2PM : elle est déjà forcée au linéaire dans le radiatif si l'on veut séparer gauge et hélicité physique.

Le HDA test ne peut donc pas tenir `P_-` fixe sous changement de foliation. Il doit inclure la variation du frame/normal qui définit le projector ou la reconstruction boundary data.

Le state-dependent lapse/shift map

\[
\Phi_{\pm,z}:(N,N^i)\mapsto(N_\pm,N_\pm^i)
\]

doit être complété par la transformation de cette structure relationnelle et satisfaire

\[
\Phi_\sigma([u,v]_P)
=[\Phi_\sigma u,\Phi_\sigma v]_\sigma
+(R_u\Phi_\sigma)v-(R_v\Phi_\sigma)u.
\]

## Fiber Z2

\[
\mathbb G[z]=\mathrm{diag}(g_+[z],g_-[z]),
\qquad
\tau=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]

`tau` échange les outputs sans exiger `z -> Rz`; aucun parity selection rule artificiel n'est imposé au Hamiltonien Einstein.

Localement :

\[
\boxed{g_\pm=g_0[z]e^{\pm X[z]}.}
\]

Le fiber exchange agit sur les outputs, pas nécessairement comme dynamical symmetry sur le parent state.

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

Deux routes restent raisonnables avant d'ajouter tout nouveau champ dynamique :

### Route A — reduced/ADM relational

Construire le grading et `c2,r2` sur une foliation/gauge relationnelle, puis inclure explicitement la transformation du frame sous le single scalar constraint.

### Route B — boundary/scattering/deck

Prendre les données Bondi/scattering/JSG comme données primaires de reconstruction, puis résoudre le bulk inward. Cette route est naturellement compatible avec l'absence d'un helicity projector Lorentz-canonique on-shell.

Le prochain calcul doit tester la première nontrivial refoliation identity pour la Route A ; en parallèle, la Route B doit être formulée comme map exact de données asymptotiques avec grading `(P^mu,J^{mu nu})=(-,+)`.

Détails :
- `research/derivations/2026-08-26_second_order_equivariant_reconstruction.md`
- `research/derivations/2026-08-26_covariant_linear_projector_no_go.md`
