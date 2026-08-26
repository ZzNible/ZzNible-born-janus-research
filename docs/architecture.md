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

La relation entre les deux readouts n'est pas une stationary symmetry `z->Rz`. Cette sous-piste est réfutée par le hard five-graviton no-go.

## 2. Global two-sheet structure

Introduire un two-fold cover

\[
\pi:\widetilde M\to M,
\qquad
\tau^2=1,
\]

et un exchange/twist dans le fiber des readouts.

Le bundle naturel est

\[
\boxed{
\mathcal E_{met}
=\widetilde M\times_{\mathbb Z_2}
(\mathrm{Met}\times\mathrm{Met}).
}
\]

Le deck agit sur la base ; le `Z2` du fiber échange/transforme les deux readouts.

Important :

\[
\boxed{g_-=\tau^*g_+}
\]

seul est insuffisant, car cela ne donne que deux géométries isométriques. Le modèle exige un **nontrivial fiber reconstruction/twist** en plus du deck.

## 3. Action minimale

La forme cible reste

\[
\boxed{
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
}
\]

Une seule action cinétique gravitationnelle. Deux matières indépendantes, chacune minimale dans son propre readout.

Si un physical readout dépend de `K`, la structure canonique complète doit inclure la correction de Legendre/symplectic form correspondante ; la formule ci-dessus est une notation covariante, pas l'affirmation d'un bare ADM Hamiltonian strictement additif.

## 4. Common / relative readouts

\[
C=\frac12(g_++g_-),
\qquad
R=\frac12(g_+-g_-),
\qquad
\boxed{g_\pm=C\pm R.}
\]

Avec `Pi_±=sqrt(|g_±|)T_±` :

\[
\boxed{
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
}
\]

Sur les physical odd directions, le relative Jacobian donne la différence de sources. Sur les gauge directions, les deux readouts ont le même tangent.

## 5. Physical readout vs gauge embedding

Factoriser autant que possible

\[
\boxed{
g_\sigma=F_{X_\sigma[z]}^*\widehat g_\sigma,}
\]

\[
\boxed{\psi_\sigma=F_{X_\sigma[z]}^*\widehat\psi_\sigma.}
\]

Le `F_X` est le gauge/frame embedding. Les hatted variables portent le physical readout.

Pour une matière généralement covariante, la variation simultanée sous un changement de frame est Noether-triviale modulo bord. Ne jamais interpréter comme interaction physique un terme provenant uniquement du metric embedding si la matière correspondante n'a pas été co-transportée.

## 6. Une seule Diff parentale

Un internal opposite charge

\[
\delta_\xi\psi_-=-\mathcal L_\xi\psi_-
\]

est impossible : `xi->-xi` n'est pas un automorphisme de l'algèbre Diff.

Le bon transport entre feuilles est

\[
\boxed{\delta_\xi\psi_-=\mathcal L_{\tau_*\xi}\psi_-.}
\]

Puisque

\[
\tau_*[\xi,\eta]=[\tau_*\xi,\tau_*\eta],
\]

il s'agit bien d'une représentation de la même Diff parentale, pas de `Diff_+ x Diff_-`.

## 7. Pull-over géométrique des déformations

Pour chaque branche :

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)}.
\]

Définir

\[
\boxed{
\Phi_{-,z}
=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

C'est la définition géométrique du pull-over lapse/shift : convertir le descriptor en vecteur spacetime, le transporter par le deck, puis le redécomposer dans le normal/tangent frame de `g_-`.

Elle implique

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

Le York/CMC benchmark est une représentation ADM locale de ce mécanisme et non une structure fondamentale supplémentaire.

## 8. Linear folded source

Sur le reduced physical tangent, soit

\[
J_1=I-2P_-.
\]

Avec `L=D\hat g_{+,0}` et après repliage de la feuille minus :

\[
\boxed{
\mathcal J_z^{(1)}
=\frac12L^\dagger
\left(
\Pi_++J_1^\dagger\tau^*\Pi_-
\right).
}
\]

Sur un bloc odd :

\[
\boxed{\mathcal J_z^{(1)}\propto\Pi_+-\tau^*\Pi_-.}
\]

Cela produit le signe Janus sans wrong-sign matter kinetic term.

## 9. Newtonian benchmark

Dans le secteur gravitoelectrique odd :

\[
\boxed{\Delta\Phi=4\pi G(\rho_+-\rho_-).}
\]

Avec les deux readouts

\[
\Phi_-=-\Phi_+,
\]

les accélérations sont opposées : like-like attraction, unlike repulsion.

## 10. JSG grading et deck asymptotique

Le corpus JSG donne

\[
P^\mu\;\text{odd},
\qquad
J^{\mu\nu}\;\text{even}.
\]

Pour

\[
\tau_{PT}:x^\mu\mapsto-x^\mu,
\]

on obtient

\[
\boxed{\tau_*P_\mu=-P_\mu,}
\qquad
\boxed{\tau_*J_{\mu\nu}=+J_{\mu\nu}.}
\]

Le charge grading est donc naturellement compatible avec un deck PT.

Ne pas en déduire un signe uniforme pour tout le local vector bulk : charge grading, bulk grading et base deck action sont des notions distinctes.

## 11. Kerr benchmark

\[
M=P^0,\qquad J=Ma.
\]

Le benchmark est

\[
\boxed{M\to-M,\quad J\to J,\quad a\to-a,}
\]

soit

\[
\boxed{(M,a)\to(-M,-a).}
\]

Pour l'analyse perturbative Kerr, utiliser `(M,a)` comme variables analytiques naturelles ; ne pas classer naïvement des monômes indépendants `(M,J)` près de `M=0`.

## 12. Second order

Sur le physical reduced readout :

\[
\widehat C
=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\]

\[
\widehat R
=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots.
\]

Le common 2PM contient :

- scalar/longitudinal constraint response ;
- forced TT normal-form/pseudodifferential response ;
- soft/charge/boundary completion.

Aucun de ces termes n'est un second graviton s'il ne porte aucune donnée homogène indépendante.

La full tensorial gauge completion est obtenue par le co-dressing `F_X`.

## 13. Physical K-dependence

Si les hatted physical readouts dépendent de `K`, le Legendre transform donne

\[
\boxed{P^{ij}=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij}.}
\]

La symplectic form géométrique contient

\[
\boxed{\Omega_{mix}=\delta\int(\mathcal A_++\mathcal A_-)\delta q.}
\]

Après Darboux/canonicalisation, des cross terms gravitationnels sont forcés. Ils décrivent l'interaction via l'unique gravité et ne constituent pas un second spin-2.

## 14. Causal nonlocality

Une reconstruction véritablement retarded dans le spacetime, insérée dans une ordinary single-history action, produit un adjoint advanced dans la variation. Préférer pour la construction classique :

- nonlocalité spatiale/elliptique sur tranche ;
- boundary/charge data pour zero modes ;
- ou un formalisme causal différent si une nonlocalité temporelle devient indispensable.

## 15. Hard scattering

Le deck/fiber exchange n'agit pas comme une stationary symmetry du parent state. Il n'impose donc aucune sélection de parité au Hamiltonien gravitationnel et reste compatible avec le nonzero five-graviton amplitude.

Le no-go `Z5!=0` continue de fermer uniquement la route `E_-=E_+∘R` avec exact stationary dressed antichrony.

## 16. QFT

Le possible soft-graviton loophole via orientation/deck est seulement `CONJECTURE`. Aucune conclusion de vacuum stability, unitarité ou positive energy n'est acquise.

## 17. Frontière actuelle

Construire un **first-order Cartan/Holst parent on quotient/cover** qui réalise simultanément :

1. une seule paire kinetic tetrad/connection ;
2. deck `tau` sur la base ;
3. deux coframe/metric physical readouts du même canonical state ;
4. matter co-transported avec son frame ;
5. un nontrivial fiber twist qui ne se réduit pas à `g_-=tau^*g_+` ;
6. une seule scalar constraint ;
7. closure du scalar-scalar bracket ;
8. exactement 2 gravitational local DOF.

C'est désormais le test classique décisif.
