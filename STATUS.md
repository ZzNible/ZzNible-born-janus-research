# STATUS — Born–Janus

**Date canonique : 2026-08-29**

## État en une phrase

La piste classique préférée reste **ONE gravitational phase space + TWO physical metric readouts + deck/PT on base + nontrivial fiber reconstruction**, avec une seule Diff/Lorentz parentale et aucun second graviton. Une nouvelle passe a maintenant fermé plus précisément la lecture all-order de la bivariation Janus 2015 : l'exacte règle `δg_+^{-1}+δg_-^{-1}=0` s'intègre en une feuille affine `g_+^{-1}+g_-^{-1}=Q0`, qui n'est pas background-free Diff-invariante pour `Q0≠0`, et elle échoue avec deux contraintes scalaires Einstein de vide sur un benchmark TT à 2PM. La correction one-phase-space `q_±=δ±εh+ε²c` passe au contraire ce test scalaire. Le prochain verrou est donc le normal-generator/scalar bracket **avec matière + pull-over + correction symplectique**, pas la pure-gravity scalar projection.

## Nouveau résultat 2026-08-29 — bivariation exacte vs reconstruction corrigée

`SOURCE_JANUS`: le papier 2015 utilise

\[
\delta g_+^{\mu\nu}=-\delta g_-^{\mu\nu}.
\]

Prise exactement sur les métriques inverses, cette distribution est intégrable :

\[
\boxed{g_+^{-1}+g_-^{-1}=Q_0.}
\]

Pour `Q0` fixe non nul, une Diff diagonale donne `L_xi Q0`; la feuille n'est donc pas préservée par la Diff complète. Faire transformer `Q0` revient à introduire un spurion/background; le rendre `Q0[z]` dynamique revient à réintroduire le common readout. `PROVED_HERE`.

Autour d'un fond commun :

\[
g_+=\bar g+\epsilon h+\epsilon^2a+\cdots
\]

implique sous Eq.(14) exacte

\[
g_-=\bar g-\epsilon h+\epsilon^2(2h\bar g^{-1}h-a)+\cdots,
\]

et donc

\[
\boxed{C^{(2)}=h\bar g^{-1}h.}
\]

Sur le benchmark TT time-symmetric

\[
h_{xx}=H(z),\qquad h_{yy}=-H(z),
\]

les deux contraintes scalaires Einstein de vide exigeraient

\[
R^{(1)}[h^2]+R^{(2)}[h,h]=0,
\]

mais le résidu vaut

\[
\boxed{-2HH''-\frac52(H')^2\neq0}
\]

génériquement. La lecture `exact Eq.(14) + two vacuum Einstein scalar constraints` est donc `REFUTED` à 2PM dans cette classe.

Pour la reconstruction corrigée

\[
q_\pm=\delta\pm\epsilon h+\epsilon^2c,
\qquad p_-^{(1)}=p_+^{(1)}=p^{TT},
\]

les deux contraintes coïncident au même ordre :

\[
\boxed{R^{(1)}[c]=p^{ij}p_{ij}-R^{(2)}[h,h].}
\]

Cela fixe seulement la projection scalaire de `c`; le common TT forcé reste à déterminer par évolution/invariant graph/bord sans nouvelle paire homogène. Pour `H=A cos(kz)` et `c_ij=f δ_ij`, le mode non nul est

\[
\boxed{f_{2k}=\frac{7A^2}{32}\cos2kz,}
\]

tandis que le mode DC renvoie explicitement au secteur global/charges/bord.

## Architecture classique survivante

\[
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-],
\]

avec

\[
\boxed{z\in\mathcal P_{grav},\qquad g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z]}
\]

et un seul contenu gravitationnel fondamental.

Globalement :

\[
\pi:\widetilde M\to M,\qquad \tau^2=1,
\]

avec deck/PT sur la base et un fiber readout/twist non trivial. Le pur deck

\[
g_-=\tau^*g_+
\]

est `REFUTED` comme complétion locale complète car il ne donne que des géométries isométriques.

## Common / relative et source chain-rule

\[
C=\frac12(g_++g_-),\qquad R=\frac12(g_+-g_-),\qquad g_\pm=C\pm R.
\]

Avec `Pi_±=sqrt(|g_±|)T_±` :

\[
\boxed{
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
}
\]

Sur le tangent physique odd, le Jacobien opposé donne la différence de sources. Sur les directions de jauge, les deux readouts doivent porter la même Diff parentale.

La bivariation corrigée se lit

\[
\boxed{\delta g_-=-\delta g_+ +2\delta C.}
\]

Le signe opposé est donc un statement sur le tangent physique relatif, pas sur toute direction de champ.

## One Diff / geometric pull-over

La branche minus transporte la même Diff via le deck :

\[
\delta_\xi\psi_-=\mathcal L_{\tau_*\xi}\psi_-.
\]

Pour chaque branche,

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)},
\]

et

\[
\boxed{\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.}
\]

Le morphisme HDA état-dépendant correspondant passe au premier ordre non trivial dans le benchmark York/TT. Les routes configuration-only, finite-jet local et normal-jet-only restent fermées ; une dépendance phase-space/nonlocale spatiale ou boundary/history est nécessaire pour les corrections communes génériques.

## Hard 2PM / 3PM et oriented Green

Un benchmark Einstein TT explicite montre un cross-source quadratique non nul hors-shell. Pour des impulsions nulles réelles, la résonance quadratique non collinéaire n'existe pas ; le morceau causal `G_R-G_A` du 2PM TT régulier s'annule donc, tandis que le common 2PM time-symmetric/PV subsiste.

À 3PM, la source effective est odd si `h1` est odd et le hard `h2` even ; le quatre-graviton Einstein non nul fournit un canal on-shell réel pour le morceau causal. Cela motive une décomposition orientée retarded/advanced au niveau des solutions, pas une stationary symmetry du parent.

`G_ret^†=G_adv` est `KNOWN_THEOREM`. Avec orientations temporelles opposées, le retarded propre de la feuille minus se replie en advanced sur la feuille plus. Un noyau direct-sum off-diagonal peut être variationnel et retarded dans le futur propre de chaque feuille. Le blanket no-go « opposite arrows impossible in an action » reste donc limité à une ordinary single-history same-orientation prescription.

## Fiber grading

Un caractère fiber scalaire `Gamma=chi I` est `REFUTED` : one-Diff exige `+1` sur les directions de jauge alors que le tangent physique Janus exige `-1`.

Le split linéaire minimal est operator-valued :

\[
\Gamma_1=I-2P_{odd},
\]

ou, sous un split vertical/horizontal régulier,

\[
\Gamma_1=2K(K^\dagger K)^{-1}K^\dagger-I.
\]

Cette réalisation explicite exige une inversion différentielle/nonlocale, conformément aux no-go précédents.

## Symplectic/JSG reduced bridge

Sur le phase space radiatif réduit, le PT/deck Cauchy lift est anti-symplectique, tandis que le fiber sign `(-Q,-P)` est symplectique. Après folding :

\[
\boxed{Q_-=-Q_+,\qquad P_-=+P_+}.
\]

Avec l'orientation symplectique opposée de la feuille minus, le moment map orienté redonne

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]

Au niveau quadratique, le Hamiltonien est positif dans le futur propre de chaque feuille même si le `P^0` replié de la branche minus est négatif.

## Bondi/BMS

Le hard null-infinity fold conserve une norme de news positive et est anti-symplectique. Une règle géométrique strictement odd pour le Bondi mass aspect à tous les ordres est `REFUTED` par le flux `N_{AB}N^{AB}`.

Le soft BMS impose :

\[
\boxed{\text{hard shear odd},\qquad \text{Goldstone soft even},\qquad \text{memory even}.}
\]

Une map PT/JSG globalement canonique ou anti-canonique sur le BMS étendu minimal est `REFUTED`; le grading JSG survit sur les translations ordinaires mais pas uniformément sur toutes les supertranslations.

## QFT — pause

Les quantifications minimales suivantes restent `REFUTED` sous leurs hypothèses : common-time Fock backward-energy, manual opposite spin-2 coupling, ordinary ket-bra/CTP quantization du readout odd, minimal state/channel process, hidden smooth finite Stinespring edge.

Ne pas revenir à la QFT avant fermeture ou no-go du parent classique.

## Frontière centrale mise à jour

La pure-gravity scalar projection n'est plus le test le plus discriminant : elle passe pour la reconstruction corrigée et ne fixe de toute façon pas le common TT.

Le test prioritaire devient un **benchmark matière compact-support** où l'on calcule

\[
\boxed{\alpha_N:=\iota_{X_N^{diag}}\Omega_{BJ}}
\]

avec simultanément :

1. source chain-rule `T_+-T_-` sur le tangent physique odd ;
2. descriptor/frame reaction via `Phi_-` ;
3. physical readout dépendant de `K`/momentum ;
4. correction symplectique/Legendre `Omega_mix` et `H_mix`.

D'abord tester

\[
\boxed{\delta\alpha_N=0}
\]

modulo Gauss/Diff/bord. Seulement si cela passe, intégrer `H_BJ[N]` et calculer

\[
\boxed{\{H_{BJ}[N],H_{BJ}[M]\}}
\]

pour chercher un résidu physique non absorbable.
