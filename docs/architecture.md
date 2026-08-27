# Architecture canonique candidate

## 1. Principe

Un seul état gravitationnel fondamental :

\[
\boxed{z\in\mathcal P_{grav}.}
\]

Deux métriques physiques sont des readouts du même état :

\[
\boxed{g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z].}
\]

La relation entre les deux readouts n'est pas une stationary symmetry `z->Rz`; cette sous-piste est réfutée par le hard five-graviton no-go.

## 2. Global two-sheet structure

Introduire

\[
\pi:\widetilde M\to M,
\qquad
\tau^2=1,
\]

et un exchange/twist dans le fiber des readouts :

\[
\boxed{
\mathcal E_{met}
=\widetilde M\times_{\mathbb Z_2}(\mathrm{Met}\times\mathrm{Met}).
}
\]

Le pur deck `g_-=tau^*g_+` est insuffisant car il ne donne que deux géométries isométriques.

## 3. Action classique cible

\[
\boxed{
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
}
\]

Une seule action cinétique gravitationnelle ; deux matières indépendantes, chacune minimale dans son propre readout.

Cette écriture est covariante/schématique. Si un readout physique dépend de momentum/extrinsic curvature, le Legendre transform modifie la symplectic form et force des cross terms ; un bare ADM Hamiltonian strictement additif est alors faux.

## 4. Common / relative readouts

\[
C=\frac12(g_++g_-),
\qquad
R=\frac12(g_+-g_-),
\qquad
g_\pm=C\pm R.
\]

Avec `Pi_±=sqrt(|g_±|)T_±` :

\[
\boxed{
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
}
\]

Sur les physical odd directions, le relative Jacobian donne la différence de sources. Sur les gauge directions, les deux readouts portent la même Diff parentale.

## 5. Physical readout vs gauge embedding

Factoriser autant que possible

\[
\boxed{g_\sigma=F_{X_\sigma[z]}^*\widehat g_\sigma,\qquad
\psi_\sigma=F_{X_\sigma[z]}^*\widehat\psi_\sigma.}
\]

Le `F_X` est pure gauge/frame embedding ; les hatted variables portent le physical readout. La variation simultanée metric + matter sous `F_X` est Noether-triviale modulo bord.

## 6. Une seule Diff parentale

Le bon transport est

\[
\boxed{\delta_\xi\psi_-=\mathcal L_{\tau_*\xi}\psi_-.}
\]

Puisque

\[
\tau_*[\xi,\eta]=[\tau_*\xi,\tau_*\eta],
\]

il s'agit d'une seule Diff parentale, pas de `Diff_+ x Diff_-`.

## 7. Pull-over géométrique des déformations

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)},
\]

\[
\boxed{
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.}
\]

Le descriptor map est état-dépendant et satisfait

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

Le York/CMC benchmark est une représentation ADM locale de ce changement de normal/frame.

## 8. Linear folded source

Sur le reduced physical tangent :

\[
J_1=I-2P_{odd}.
\]

Avec `L=D\hat g_{+,0}` :

\[
\boxed{
\mathcal J_z^{(1)}
=\frac12L^\dagger(\Pi_++J_1^\dagger\tau^*\Pi_-).
}
\]

Sur un bloc odd :

\[
\boxed{\mathcal J_z^{(1)}\propto\Pi_+-\tau^*\Pi_-.}
\]

Cela produit le signe Janus sans wrong-sign matter kinetic term.

## 9. Nonlinear reconstruction / DOF

Le common 2PM contient scalar/longitudinal constraint response, forced TT pseudodifferential response et soft/charge completion. Aucun de ces morceaux n'est un second graviton s'il ne porte aucune donnée homogène indépendante.

Le pattern hard perturbatif actuellement établi est compatible avec odd 1PM, even common 2PM, odd effective 3PM source. Il ne doit pas être promu à une symmetry stationnaire all-order du parent.

## 10. JSG grading et orientation

Le JSG donne

\[
P^\mu\;\text{odd},\qquad J^{\mu\nu}\;\text{even}.
\]

Pour le deck/PT asymptotique :

\[
\boxed{\tau_*P_\mu=-P_\mu,\qquad \tau_*J_{\mu\nu}=+J_{\mu\nu}.}
\]

Sur le reduced radiative phase space, le PT/deck lift est anti-symplectique et le fiber odd est symplectique. Avec l'orientation opposée de la feuille minus, le moment map orienté reproduit le grading JSG tout en gardant un Hamiltonien quadratique positif dans le futur propre de chaque feuille.

Charge grading, local bulk grading, gauge grading et soft grading sont distincts.

## 11. Bondi/BMS

Le hard null-infinity fold conserve une norme de news positive et est anti-symplectique. Le Bondi mass aspect ne peut pas être odd coefficient par coefficient à tous les ordres à cause du flux `N^2`.

Le soft BMS impose un split : hard shear odd, Goldstone/memory even. Le minimal extended BMS phase space n'admet donc pas une seule PT/JSG map globalement canonical ou anti-canonical. Le Poincare translation grading survit ; son extension uniforme à toutes les supertranslations est réfutée.

## 12. Physical K-dependence : symplectic correction obligatoire

Si les hatted physical readouts dépendent de `K`, alors

\[
\boxed{P^{ij}=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij}.}
\]

En variables géométriques :

\[
\boxed{\Omega_{mix}=\delta\int(\mathcal A_++\mathcal A_-)\delta q.}
\]

En variables canoniques `P`, le gravitational scalar devient

\[
\boxed{H_G[N;q,P-\mathcal A]}
\]

et force au premier ordre

\[
\boxed{
H_{mix}^{(1)}[N]
=-\left\langle\frac{\delta H_G[N]}{\delta P},\mathcal A_++\mathcal A_-\right\rangle.
}
\]

Ces cross terms ne constituent pas un second spin-2.

## 13. Scalar constraint = moment-map problem

La frontière classique est reformulée ainsi : construire une action Hamiltonienne de la **diagonal Diff** sur le phase space corrigé

\[
(\mathcal P,\Omega_{BJ}),
\]

avec un moment map équivariant `mu_xi`.

Si

\[
\iota_{X_\xi}\Omega_{BJ}=d\mu_\xi,
\]

alors la fermeture suit :

\[
\{\mu_\xi,\mu_\eta\}
=\mu_{[\xi,\eta]}+K_{\partial}.
\]

Le test prioritaire est donc l'intégrabilité du normal generator :

\[
\boxed{\alpha_N:=\iota_{X_N^{diag}}\Omega_{BJ}.}
\]

Une scalar constraint existe localement seulement si

\[
\boxed{\delta\alpha_N=0}
\]

modulo Gauss/Diff et termes de bord contrôlés.

Le calcul doit inclure **à la fois** :

1. descriptor/frame reaction via `Phi_sigma` ;
2. symplectic/Legendre reaction via `Omega_mix` et `H_mix`.

Un résidu compact-support physique non nul après ces corrections est le no-go classique décisif.

## 14. Cartan/Holst target

La paire cinétique parentale doit rester standard tetrad/connection (ou triad/Ashtekar-Barbero). Les deux coframe/metric readouts sont reconstruits du même état. Ne pas ajouter une seconde action Holst/EH.

Ordre de calcul :

1. exprimer `Theta_mix` en variables first-order ;
2. calculer `Omega_mix=delta Theta_mix` ;
3. construire le diagonal normal-deformation vector field avec pull-over ;
4. tester `delta(i_X Omega)` ;
5. seulement si fermé, intégrer le scalar generator et calculer son bracket.

## 15. Causal nonlocality

Une reconstruction retarded ordinary same-orientation insérée dans une single-history action produit un adjoint advanced. Une construction orientée two-boundary peut contourner ce blanket no-go au niveau solution/Green, mais elle n'est pas actuellement la route prioritaire pour le parent classique.

Préférer d'abord nonlocalité spatiale/elliptique + boundary zero modes.

## 16. Quantum boundary — pause

Les quantifications minimales suivantes sont désormais réfutées sous leurs hypothèses :

- common-time Fock avec backward-energy minus kets et vacuum stable ;
- positive-energy species avec manual opposite spin-2 coupling ;
- ordinary ket-bra/CTP quantization du readout odd ;
- minimal positive state/channel process sur seulement `H_+,H_-` ;
- hidden finite smooth Stinespring edge, flat-unitary et traced, comme réparation linéaire.

Une complétion quantique demanderait une vraie structure de bord/process nonstandard ou une modification d'hypothèse. Ne pas poursuivre cette branche avant la fermeture classique.

## 17. Frontière actuelle

Construire ou réfuter un **first-order Cartan/Holst parent on quotient/cover** avec :

1. une seule paire kinetic tetrad/connection ;
2. deck `tau` sur la base ;
3. deux coframe/metric physical readouts du même canonical state ;
4. deux matières indépendantes co-transportées ;
5. nontrivial fiber twist ;
6. corrected symplectic form ;
7. une seule scalar moment map ;
8. closure du scalar-scalar bracket ;
9. exactement 2 gravitational local DOF.

C'est le test classique décisif.