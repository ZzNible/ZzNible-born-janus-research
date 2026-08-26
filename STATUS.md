# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante. La sous-architecture où les deux métriques sont reliées par une involution anti-symplectique **stationnaire** du phase space parent est `REFUTED` par le hard 5-graviton / quintique. La ligne préférée est désormais : **deux reconstructions Diff/Lorentz-équivariantes `E_±[z]` sur un seul phase space, avec un `Z2` agissant dans le fiber des reconstructions et non nécessairement sur `z`**. La covariance Diff impose déjà que les deux métriques aient le même tangent sur les directions de jauge ; seuls des observables physiques/JSG-odd peuvent changer de signe.

## Architecture retenue

\[
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Un seul `z` gravitationnel fondamental ; deux métriques reconstruites ; deux matières indépendantes.

Décomposition exacte :

\[
C[z]=\frac12(g_+[z]+g_-[z]),
\qquad
R[z]=\frac12(g_+[z]-g_-[z]),
\]

\[
\boxed{g_\pm=C\pm R.}
\]

Avec `Π_±=sqrt(|g_±|)T_±`, la chain rule s'écrit exactement :

\[
\boxed{
\mathcal J_z
=\frac12(DC)^\dagger(\Pi_++\Pi_-)
+\frac12(DR)^\dagger(\Pi_+-\Pi_-).
}
\]

La différence de sources couple donc au **relative reconstruction**, la somme au **common reconstruction**.

## Nouveau résultat central — Diff diagonal interdit le full antipode au linéaire

Sous un unique Diff parent :

\[
g_\pm[f^*z]=f^*g_\pm[z].
\]

Au vacuum `C[0]=gbar`, `R[0]=0`, pour une direction de jauge `R_0(ξ)` :

\[
\boxed{
DC_0[R_0(\xi)]=\mathcal L_\xi\bar g,
\qquad
DR_0[R_0(\xi)]=0.
}
\]

Donc

\[
Dg_{+,0}[R_0(\xi)]
=Dg_{-,0}[R_0(\xi)]
=\mathcal L_\xi\bar g.
\]

Le slogan `Dg_-=-Dg_+` est donc faux sur les directions de jauge. Le signe moins ne peut concerner que des directions physiques sélectionnées.

Si `P_-` projette sur les directions physiques JSG-odd et annule les directions de jauge :

\[
\boxed{J_1=I-2P_-},
\]

\[
Dg_{+,0}=L,
\qquad
Dg_{-,0}=L\circ(I-2P_-),
\]

\[
DC_0=L(I-P_-),
\qquad
DR_0=LP_-.
\]

C'est désormais la forme linéaire canonique de la graduation recherchée.

## Gauge law du relative sector

Pour

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

la covariance tensorielle donne :

\[
r_1'=r_1,
\qquad
r_2'=r_2+2\mathcal L_{\xi_1}r_1.
\]

Donc le premier relative perturbation est gauge-invariant sous le Diff diagonal. Le TT kernel 2PM déjà calculé n'est qu'une projection du full tensorial completion ; des pièces scalar/longitudinal sont nécessaires au nonlinear.

## Nonlocalité linéaire désormais comprise

Dans le secteur radiatif Minkowski, le benchmark explicite est

\[
P^{TT}_{ij,kl}
=\frac12(\theta_{ik}\theta_{jl}+\theta_{il}\theta_{jk}-\theta_{ij}\theta_{kl}),
\qquad
\theta_{ij}=\delta_{ij}-\frac{k_i k_j}{|k|^2},
\]

\[
\boxed{h^-_{ij}=h^+_{ij}-2(P^{TT}h^+)_{ij}.}
\]

Il laisse les directions de gauge identiques et retourne les vrais TT. Le `1/|k|^2` montre que la nonlocalité/réduction relationnelle est déjà forcée au linéaire si le relative metric doit être gauge-invariant et se comporter comme `-h_phys` en IR.

Le full projector `P_-` doit encore inclure :

- le scalar/Newtonian Janus odd ;
- le radiative sector choisi odd ;
- les directions de charge `P^mu` odd ;
- les directions JSG-even comme `J^{mu nu}` avec caractère `+1` ;
- zéro action sur les gauge directions.

## Fiber `Z2` — remplacement de la stationary phase-space symmetry

Assembler :

\[
\mathbb G[z]=\mathrm{diag}(g_+[z],g_-[z]).
\]

Le sheet exchange

\[
\tau=\begin{pmatrix}0&I\\I&0\end{pmatrix}
\]

agit seulement sur le fiber :

\[
\tau\mathbb G[z]\tau^{-1}=\mathrm{diag}(g_-[z],g_+[z]).
\]

Il n'est **pas** requis qu'il existe un état `z'` avec `z'=Rz`. Donc aucun condition `H(Rz)=H(z)` et aucune sélection artificielle des amplitudes impaires n'est imposée.

C'est maintenant le sens préféré de « conjugate but not independent » : deux readouts/reconstructions d'un même état, échangeables comme labels/fiber, sans seconde dynamique gravitationnelle.

## Exponential/Born language conservé

Localement, quand le logarithme existe :

\[
\boxed{g_\pm=g_0[z]e^{\pm X[z]}.}
\]

Le fiber exchange est simplement `X -> -X` **au niveau des sorties**, `z` restant inchangé. Le hard 5-point no-go ne s'applique donc pas à cette identité de fiber.

Dans un reduced odd sector où `DX` est inversible, on peut utiliser `X` comme configuration coordinate et garder `g0=g0[X,P_X]` comme reconstruction, pas comme second graviton.

Au 2PM TT :

\[
g_0=\bar g+S_2[X,P_X]+O(3),
\]

\[
\boxed{g_\pm=\bar g\pm\bar gX+S_2+\tfrac12\bar gX^2+O(3).}
\]

À cubic et au-delà, `g0` n'est plus obligé d'être even en `X`; des `S3,S5,...` sont permis. Cela évite le no-go de parité hard 5-point.

## No-go conservés

1. deux EH/GR indépendants ;
2. `metric-only` local naturel ;
3. Holst algébrique minimal `g_-[e,ω]` ;
4. `configuration-only + shared normal` non conforme ;
5. auxiliaire algébrique unique `s=S(g)` ;
6. mean-connection midpoint ;
7. multiplicateur local d'une équation common hyperbolique ;
8. graphe common finite-jet local ;
9. stationary dressed phase-space antichrony : hard quintic `Z5!=0` ;
10. **full linear antipode appliqué aux gauge directions** : incompatible avec un unique Diff parent.

## Ce qui reste acquis

- inverse-soldering `g_-=s^Tg_+^{-1}s` ;
- chain rule fixed-s `δg_-=-A^Tδg_+A` hors variation de `s` ;
- Bianchi/Noether automatique si les reconstructions sont Diff-équivariantes ;
- one-gravity + two independent KG donne le `T_+-T_-` dans le secteur relative odd ;
- contraintes de conjugaison auxiliaires peuvent être second-class et supprimer la deuxième copie ;
- Gauss/Lorentz diagonal + Diff spatiales compatibles sous équivariance ;
- common 2PM peut contenir TT forcé sans second graviton ;
- Kerr benchmark `(M,J)->(-M,J)` ; JSG `P^mu` odd, `J^{mu nu}` even ;
- hard stationary antichrony est refuted, mais **two-reconstruction one-phase-space** reste ouvert.

## Frontière centrale

Le prochain problème concret est de construire le **linear grading operator complet** `P_-` sur les observables Dirac + gauge, puis sa completion nonlinear :

1. radiatif TT ;
2. scalar/Newtonian/Bardeen ;
3. vector/stationary angular momentum ;
4. charges asymptotiques ;
5. gauge directions.

Benchmarks obligatoires :

\[
\Phi_-=-\Phi_+,
\qquad
(M,J)\mapsto(-M,J),
\]

plus le benchmark radiatif retenu.

Ensuite : construire `c2,r2` complets satisfaisant les gauge laws, insérer `g_±=C±R` dans **une seule** scalar constraint/HDA, et tester la fermeture.

Détails :
- `research/derivations/2026-08-26_hard_scattering_no_go_stationary_antichrony.md`
- `research/derivations/2026-08-26_two_reconstruction_fiber_z2.md`
