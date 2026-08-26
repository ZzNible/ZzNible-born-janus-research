# STATUS — Born–Janus

**Date canonique : 2026-08-26**

## État en une phrase

La piste `ONE gravity + TWO induced metrics + TWO independent matter sectors` reste vivante. La stationary phase-space antichrony est `REFUTED`; la ligne préférée est désormais **deux reconstructions Diff/Lorentz-équivariantes `E_±[z]` sur un seul phase space, avec un `Z2` dans le fiber des reconstructions**. La nouvelle passe construit le seed linéaire par secteurs : gauge `+`, gravitoélectrique/Newtonien `-`, gravitomagnétique stationnaire/angular momentum `+`, radiatif TT `-` comme choix de completion, quatre-momentum JSG `-`, Lorentz angular momentum `+`. Le prochain verrou est la completion tensorielle non linéaire `c2,r2` puis le single scalar constraint/HDA.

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

## Nouveau seed linéaire SVT/JSG

Dans une décomposition SVT Minkowski :

- **gauge block** : caractère `+1` (`PROVED_HERE`) ;
- **scalar/Newtonian gravitoelectric block** : caractère `-1` pour le benchmark Janus faible (`PROVED_HERE` dans le toy Newtonian ; extension Bardeen relativiste `CONJECTURE`) ;
- **stationary vector / angular momentum block** : caractère `+1` imposé par Kerr `(M,J)->(-M,J)` (`PROVED_HERE` pour le benchmark stationnaire ; extension vector générale `CONJECTURE`) ;
- **radiative TT block** : caractère `-1` comme choix actuel de completion (`CONJECTURE`, pas `SOURCE_JANUS`) ;
- **asymptotic four-momentum `P^mu`** : caractère `-1` (`SOURCE_JANUS`, JSG) ;
- **Lorentz charges `J^{mu nu}`** : caractère `+1` (`SOURCE_JANUS`, JSG).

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

Il ne faut pas lire cette somme comme un unique opérateur tensoriel local avant d'avoir spécifié le matching bulk/constraint/boundary.

## Benchmark TT explicite

Pour `k != 0` :

\[
\theta_{ij}=\delta_{ij}-\frac{k_i k_j}{|k|^2},
\]

\[
P^{TT}_{ij,kl}=\frac12(\theta_{ik}\theta_{jl}+\theta_{il}\theta_{jk}-\theta_{ij}\theta_{kl}),
\]

\[
\boxed{h^-_{ij}=h^+_{ij}-2(P^{TT}h^+)_{ij}.}
\]

Le map flippe les vrais TT et laisse les pure-gauge directions identiques. Le `1/|k|^2` montre que la reconstruction réduite est nécessairement pseudodifférentielle/nonlocale sur tranche si le relative metric doit être gauge-invariant et avoir une réponse IR d'ordre `h`.

## Scalar/vector : pas de nouveaux DOF

En GR linéaire autour de Minkowski :

- les scalar Bardeen potentials sont constraint-driven par matière/boundary ;
- le transverse vector est non-radiatif et constraint/boundary-driven ;
- seuls les deux TT sont des DOF gravitationnels locaux.

Donc attribuer des caractères différents au mass scalar et au stationary angular-momentum vector n'introduit pas une seconde gravité.

## Nouveau falsificateur faible champ

L'architecture ne peut pas être décrite par « toute la métrique moins = moins toute la métrique plus ».

Elle impose au contraire :

\[
\boxed{\text{gravitoelectric mass sector : odd}}
\]

et

\[
\boxed{\text{stationary gravitomagnetic angular-momentum sector : even}.}
\]

C'est directement testable dans le linearized Kerr/Lense-Thirring benchmark et c'est plus discriminant que le Newtonien statique seul.

## Gauge completion non linéaire déjà fixée en forme

Avec

\[
C=\bar g+\epsilon c_1+\frac{\epsilon^2}{2}c_2+\cdots,
\qquad
R=\epsilon r_1+\frac{\epsilon^2}{2}r_2+\cdots,
\]

la covariance tensorielle impose :

\[
\boxed{r_1'=r_1,}
\]

\[
\boxed{r_2'=r_2+2\mathcal L_{\xi_1}r_1.}
\]

Le TT normal-form kernel 2PM déjà construit n'est donc qu'une projection ; le full `r2` doit ajouter scalar/longitudinal/gauge-completion pieces.

## Fiber Z2

\[
\mathbb G[z]=\mathrm{diag}(g_+[z],g_-[z]),
\qquad
\tau=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]

`tau` échange les deux outputs sans exiger `z -> Rz`. Donc pas de parity selection rule artificielle sur le Hamiltonien Einstein.

Localement :

\[
\boxed{g_\pm=g_0[z]e^{\pm X[z]}.}
\]

Le fiber exchange est `X -> -X` au niveau des outputs, `z` inchangé. À cubic et au-delà `g0` n'est pas obligé d'être even en `X`, ce qui évite le hard five-point no-go de stationary antichrony.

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
10. full linear antipode sur les gauge directions : incompatible avec one Diff.

## Frontière centrale

Construire maintenant la **second-order full tensorial reconstruction** :

1. `r1` = seed block-graded gauge-invariant ci-dessus ;
2. `r2` satisfaisant `r2' = r2 + 2 L_{xi1} r1` ;
3. `c2` contenant scalar/longitudinal constraint response + forced TT normal-form piece ;
4. stationary Kerr 2PM respectant exactement `(M,J)->(-M,J)` ;
5. aucune nouvelle donnée homogène TT/vector/scalar ;
6. insertion dans une seule scalar constraint/HDA avec branch lapse/shift pullback.

Ensuite seulement : Hamiltonian stability puis QFT/soft-graviton.

Détails :
- `research/derivations/2026-08-26_two_reconstruction_fiber_z2.md`
- `research/derivations/2026-08-26_linear_svt_jsg_grading_operator.md`
