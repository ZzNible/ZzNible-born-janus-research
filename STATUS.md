# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste préférée est désormais : **ONE gravitational phase space + TWO physical metric readouts + geometric two-fold cover/deck + fiber reconstruction/twist**. La stationary phase-space antichrony reste `REFUTED`; le deck agit sur la base/readout bundle, pas comme une symmetry `z->Rz`. Le premier HDA refoliation benchmark passe cinématiquement quand le pull-over est compris comme changement de normal/frame. La frontière centrale reste la construction d'UNE scalar constraint parentale first-class.

## Architecture retenue

\[
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-],
\]

avec

\[
\boxed{g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z]}
\]

et un seul état gravitationnel `z`.

Globalement, utiliser un double cover

\[
\pi:\widetilde M\to M,
\qquad \tau^2=1,
\]

avec un exchange dans le fiber des readouts. Le deck seul n'est pas suffisant : `g_-=tau^*g_+` ne donnerait que deux géométries isométriques. La structure minimale est donc

\[
\boxed{\text{deck on base} + \text{nontrivial fiber readout/twist}.}
\]

## Common / relative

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

Le signe Janus est un caractère des directions physiques odd du readout, pas un `-I` sur les gauge directions.

## Diff parent unique

Un signe interne `xi -> -xi` n'est pas un automorphisme de l'algèbre des champs de vecteurs et est `REFUTED` comme réalisation one-sheet de l'opposite Diff charge.

Le bon transport est le pushforward du deck :

\[
\boxed{\delta_\xi\psi_-=\mathcal L_{\tau_*\xi}\psi_-}
\]

avec

\[
\tau_*[\xi,\eta]=[\tau_*\xi,\tau_*\eta].
\]

Donc les deux secteurs portent une seule Diff parentale, transportée entre feuilles.

## Pull-over géométrique lapse/shift

Pour chaque branche,

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)}.
\]

Le pull-over naturel est

\[
\boxed{
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

Cela donne automatiquement le morphisme d'algebroïde état-dépendant

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

Le York-clock benchmark est maintenant interprété comme une expression ADM locale de ce changement de normal/frame, pas comme un nouveau champ ou une nouvelle force.

## Physical readout vs gauge embedding

Séparer strictement

\[
\boxed{
g_\sigma=F_{X_\sigma[z]}^*\widehat g_\sigma,
\qquad
\psi_\sigma=F_{X_\sigma[z]}^*\widehat\psi_\sigma.
}
\]

Le `F_X` est pure gauge/frame embedding. Pour une matière généralement covariante, la variation simultanée metric + matter sous `F_X` est Noether-triviale modulo bord. Les termes obtenus en variant seulement le metric embedding et en gelant artificiellement la matière ne doivent pas être interprétés comme interactions physiques.

## 1PM folded source

Sur le reduced physical tangent, si

\[
J_1=I-2P_-,
\]

alors après repliage de la feuille minus :

\[
\boxed{
\mathcal J_z^{(1)}
=\frac12L^\dagger\left(\Pi_++J_1^\dagger\tau^*\Pi_-\right).
}
\]

Sur un bloc `J1=-1`, on obtient

\[
\Pi_+-\tau^*\Pi_-.
\]

Le Newtonien donne donc

\[
\boxed{\Delta\Phi=4\pi G(\rho_+-\rho_-)}
\]

et, avec `Phi_-=-Phi_+`, like-like attraction / unlike repulsion.

## JSG / deck grading

Le corpus JSG donne `P^mu` odd et `J^{mu nu}` even (`SOURCE_JANUS`). Pour le deck asymptotique

\[
\tau_{PT}:x^\mu\mapsto-x^\mu,
\]

on a

\[
\boxed{\tau_*P_\mu=-P_\mu,\qquad \tau_*J_{\mu\nu}=+J_{\mu\nu}.}
\]

Donc le deck reproduit exactement cette graduation des générateurs (`PROVED_HERE`). Cela corrige l'ancien raccourci consistant à attribuer un unique signe `+` à tout le bloc vectoriel local.

## Kerr

\[
M=P^0,\qquad J=Ma.
\]

La règle de charge donne

\[
\boxed{M\to-M,\qquad J\to J,\qquad a\to-a,}
\]

soit le benchmark exact

\[
\boxed{(M,a)\to(-M,-a).}
\]

Attention : ne pas traiter `(M,J)` comme variables analytiques indépendantes près de `M=0` pour classer naïvement les monômes 2PM.

## 2PM / DOF

Sur une gauge slice :

\[
\widehat C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
\widehat R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots.
\]

Le common 2PM contient toujours scalar/longitudinal constraint response + forced TT pseudodifferential response + soft/charge completion. Tous les coefficients sont des fonctionnels du même `z`; le deck/fiber bundle n'ajoute aucune variation indépendante `delta z_-`.

Donc le packaging two-sheet conserve un seul graviton (`PROVED_HERE` kinematically), mais la single scalar constraint reste à construire.

## Momentum-dependent physical readout

Si le **physical** readout dépend de `K`, une formulation time-local impose par Legendre :

\[
P^{ij}=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij}.
\]

La symplectic form en variables géométriques contient alors

\[
\Omega_{mix}=\delta\int(\mathcal A_++\mathcal A_-)\,\delta q.
\]

Ainsi `bare ADM bracket + strictly additive H` est `REFUTED` pour ce cas. Après Darboux/canonicalisation, des cross terms gravitationnels sont forcés. Ils ne constituent pas un second spin-2.

## Time-nonlocal readout

Un readout réellement retarded inséré dans une ordinary single-history action produit l'adjoint advanced dans la variation. Donc

\[
\boxed{\text{retarded readout + ordinary action + purely retarded backreaction}}
\]

est `REFUTED` sous les hypothèses standard. Cela renforce la préférence pour une nonlocalité spatiale/elliptique + boundary data.

## Hard scattering

Le hard five-graviton no-go reste intact : une stationary dressed antichrony `z->Rz` est `REFUTED` par `Z5 != 0`. Mais le deck/fiber agit sur la base/readout bundle et n'impose aucune parité au Hamiltonien parent. Il est donc compatible avec les amplitudes impaires GR.

## QFT

Le possible loophole soft-graviton via orientation/deck est seulement `CONJECTURE`. Il faut encore construire une scattering theory two-sheet orientée et vérifier vacuum, énergie, unitarité et soft theorem.

## No-go principaux conservés

- deux EH/GR indépendants ;
- metric-only local naturel ;
- topology/double-cover seul ;
- mean-connection midpoint ;
- common finite-jet local ;
- stationary dressed phase-space antichrony ;
- full linear antipode sur gauge directions ;
- projecteur radiatif metric-only Lorentz-covariant on-shell ;
- internal opposite Diff charge `xi -> -xi` ;
- pure deck `g_-=tau^*g_+` comme completion locale complète ;
- retarded spacetime-nonlocal readout dans une ordinary causal variational action ;
- bare ADM symplectic form pour un physical readout réellement `K`-dependent.

## Frontière centrale

Construire maintenant un **parent Cartan/Holst sur quotient/cover** avec :

1. une seule paire cinétique tetrad/connection ;
2. deck action sur la base ;
3. deux coframe/metric readouts reconstruits du même canonical state ;
4. matière transportée avec son frame/deck ;
5. une seule scalar constraint ;
6. vérification explicite du scalar-scalar bracket au premier ordre non linéaire ;
7. aucun second homogeneous TT pair.

Falsificateur principal : un résidu du bracket scalar-scalar qui n'est ni Diff/Gauss ni combinaison des contraintes restantes.

Détails :
- `research/derivations/2026-08-26_second_order_equivariant_reconstruction.md`
- `research/derivations/2026-08-26_covariant_linear_projector_no_go.md`
- `research/derivations/2026-08-26_refoliation_york_clock_hda_pass.md`
- `research/derivations/2026-08-26_deck_fiber_one_phase_space_checkpoint.md`
