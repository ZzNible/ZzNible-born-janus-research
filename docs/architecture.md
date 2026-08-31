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

La relation entre les deux readouts n'est pas une stationary symmetry `z->Rz`; cette sous-classe est réfutée par le hard five-graviton no-go.

## 2. Global two-sheet structure

Introduire

\[
\pi:\widetilde M\to M,\qquad \tau^2=1,
\]

avec exchange/twist dans le fiber des readouts :

\[
\boxed{
\mathcal E_{met}
=\widetilde M\times_{\mathbb Z_2}(\mathrm{Met}\times\mathrm{Met}).
}
\]

Le pur deck `g_-=tau^*g_+` est insuffisant car il ne donne que deux géométries isométriques.

## 3. Action classique cible actuelle

\[
\boxed{
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
}
\]

Une seule action cinétique gravitationnelle ; deux matières indépendantes, chacune minimale dans son propre readout.

**Changement d'hypothèse 2026-08-31 :** dans la branche survivante, `g_-` n'est plus soumis à une deuxième équation Einstein vacuum fondamentale générique. Il est un readout composite du parent unique. Les pairs Schwarzschild/Kerr peuvent survivre comme sous-variétés de solutions où les deux readouts se trouvent chacun être Einstein vacuum.

Cette branche est `CONJECTURE` et constitue une completion nouvelle, non `SOURCE_JANUS`.

## 4. Signe matière par chain rule

Avec `Pi_±=sqrt(|g_±|)T_±` :

\[
\boxed{
\mathcal J_z
=(Dg_+)^\dagger\Pi_+
+(Dg_-)^\dagger\Pi_-.
}
\]

Sur le tangent physique odd,

\[
Dg_-=-Dg_+,
\]

et donc le source parentale est

\[
\boxed{T_+-T_-}
\]

avec les deux actions matière de même signe.

Ne pas ajouter un signe bulk supplémentaire à `S_m^-` ou `H_-` : cela redonnerait une source somme.

## 5. Une seule Diff/Lorentz parentale

Le bon transport est

\[
\boxed{\delta_\xi\psi_-=\mathcal L_{\tau_*\xi}\psi_-}
\]

avec

\[
\tau_*[\xi,\eta]=[\tau_*\xi,\tau_*\eta].
\]

Les directions de jauge doivent être **even** entre les readouts, alors que le tangent physique source-relevant est **odd**.

## 6. Embedding clocks

Un gravity-only intrinsic York/CMC clock universel est `REFUTED` dans la classe ADM/KG testée à cause du stress spatial matière.

La bonne structure de descriptor est le parametrized embedding pure-gauge : une paire d'embedding supplémentaire accompagnée d'une contrainte first-class n'ajoute aucun DOF physique.

Le global CMC/York reste seulement un chart réduit local lorsque disponible.

## 7. Pull-over géométrique

\[
\rho_{\sigma,z}(N,N^i)=Nn_\sigma+N^ie_i^{(\sigma)},
\]

\[
\boxed{
\Phi_{-,z}=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

Le descriptor map est état-dépendant et doit satisfaire le morphisme HDA avec reaction terms. Le mismatch frozen de structure functions n'est donc pas seul un no-go.

## 8. Pourquoi la branche momentum-dependent forte est fermée

Pour deux matières indépendantes et deux composite metric readouts, définir

\[
\Pi_{+-}=\{q_+,q_-\}_G.
\]

La stress polarization à `(rho_\pm,j_\pm)` fixes force dans la classe separable/gravity-only-descriptor

\[
N\Pi_{+-}M-M\Pi_{+-}N=0.
\]

Avec

\[
q_\pm=q_0\pm Q+C_2[Q,P]+\cdots,
\]

cela impose l'ultralocalité du momentum derivative stress-visible. Mais si les deux readouts doivent chacun satisfaire la generic vacuum Einstein scalar constraint à 2PM,

\[
R^{(1)}[C_2]=P^2-R^{(2)}[Q,Q],
\]

une inverse-differential momentum-quadratic response est nécessaire.

Donc cette classe est `REFUTED`.

Un regular pure-gravity second-class/Dirac repair ne sauve pas la partie symétrique nonlocale du mixed bracket et est lui aussi `REFUTED` sous les hypothèses testées.

## 9. Configuration-only hard-bulk readout

La branche préférée impose autant que possible

\[
\boxed{D_Pq_+=D_Pq_-=0.}
\]

Alors

\[
\boxed{\{H_+,H_-\}_G=0}
\]

et les gravity-induced self matter brackets disparaissent également. Le mixed `T_+T_-` Poisson obstruction est absent.

Cela ne signifie pas qu'un metric-only local map suffit : un map Diff-natural construit avec `q` seul et tangent physique `-I` est déjà `REFUTED`.

Il faut donc

\[
\boxed{q_-=F_X[q_+]}
\]

avec structure relationnelle/embedding/nonlocale/bord `X` sans nouveau graviton.

## 10. Inverse soldering comme représentation privilégiée

Une écriture utile est

\[
\boxed{q_-=s^Tq_+^{-1}s.}
\]

Pour `s=s^T` positif et `A=q_+^{-1}s`, à `s` fixe sur une variation physique :

\[
\delta q_-=-A^T\delta q_+A.
\]

Le lift anti-cotangent exact est

\[
\boxed{\pi_-=A^{-1}\pi_+A^{-T}},
\]

avec

\[
R_s^2=I,\qquad R_s^*\Omega=-\Omega.
\]

Le DeWitt momentum numerator est invariant. Si

\[
J_s=\sqrt{\det q_-/\det q_+},
\]

alors

\[
\mathcal T_-=J_s^{-1}\mathcal T_+,
\]

et le lapse

\[
\boxed{N_-=J_sN_+}
\]

fait coïncider les kinetic Hamiltonian blocks exactement.

Le défaut GR restant est purement configurationnel :

\[
\boxed{\mathcal V_s[q]=J_s^2R[q_-]-R[q_+].}
\]

Le source exact de la matière minus est transporté comme

\[
\boxed{T_{eff}=T_+-JAT_-A^T.}
\]

## 11. Ce que le soldering ne peut pas être

Un fixed/state-independent positive `s` ne fournit pas le generic normal-natural deck : `REFUTED`.

Un fixed homogeneous `s` ne reproduit pas la generic published Janus FLRW opposite-acceleration dynamics : `REFUTED`.

Un `s` arbitrairement dynamique ne sélectionne rien : pour toute paire positive,

\[
\boxed{s=q_+\#q_-}
\]

est l'unique geometric-mean solution de `q_-=s q_+^{-1}s`.

Donc `s` est surtout une **paramétrisation** utile. La vraie loi à construire est `F_X`.

## 12. Kinematics du grading avec inverse soldering

Le map

\[
F(q,s)=s^Tq^{-1}s
\]

est Diff-natural sous simultaneous pullback de `q` et `s`.

Au common point :

- physical horizontal variation avec `delta s=0` : `delta q_-=-delta q_+`;
- parent Diff avec `s` co-transformé : `delta_\xi q_-=L_\xi q_-`.

Cela réalise cinématiquement le required **physical-odd / gauge-even** split.

Une donnée `s` externe non variée serait seulement spurion-covariant; elle n'est pas une solution Noether fondamentale.

## 13. Benchmark submanifolds

Si une famille parentale `g_+(lambda)` est invariante et qu'une involution des paramètres `iota` existe, on peut définir

\[
\boxed{g_-(lambda)=g_+(iota lambda)}.
\]

Cela ne crée aucune donnée de Cauchy minus indépendante.

Schwarzschild `M->-M` et Kerr `(M,a)->(-M,-a)` sont les principaux benchmarks à faire émerger d'un **même** `F_X`, pas de prescriptions ad hoc séparées.

La cosmologie doit être reconstruite dans cette architecture; la published two-equation FLRW dynamics n'est pas automatiquement conservée.

## 14. Boundary/JSG

Le grading asymptotique testé reste

\[
\boxed{P^\mu_-=-P^\mu_+,\qquad J^{\mu\nu}_-=+J^{\mu\nu}_+.}
\]

Le hard radiative block et le soft/Coulomb block n'ont pas un caractère symplectique uniforme. Ne pas chercher une unique antipodal sign rule sur toutes les variables BMS.

## 15. Falsificateurs actuels

Pour un candidat configuration-only relationnel `F_X`, calculer d'abord le normal-equivariance defect

\[
\boxed{
\mathfrak E_{-,N}
=D F_X[X_N]
-\mathcal L_{\rho_-(\Phi_-N)}F_X(q)
-\lambda_{-,N}\cdot F_X(q).
}
\]

Puis construire la reaction candidate `Khat_N` sans présupposer le deck intégré et tester la Maurer-Cartan/HDA curvature

\[
\boxed{
\widehat{\mathfrak F}_{N,M}
=\delta_N\widehat K_M
-\delta_M\widehat K_N
+\{\widehat K_N,\widehat K_M\}
-\widehat K_\beta.
}
\]

Un compact-support

\[
\boxed{P_{phys}\widehat{\mathfrak F}_{N,M}\neq0}
\]

est un no-go décisif du candidat.

## 16. Frontière actuelle

Construire ou réfuter un `F_X` qui possède simultanément :

1. `D_PF_X=0` sur le hard physical bulk;
2. physical tangent `-I` au common background;
3. gauge/Diff equivariance;
4. two-sector chain-rule source;
5. normal-equivariance;
6. zero physical Maurer-Cartan curvature;
7. no new physical gravitational pair;
8. compatibility avec Schwarzschild/Kerr benchmark submanifolds;
9. une cosmologie re-dérivée et falsifiable.

Une solution serait la première completion classical localement cohérente réellement survivante. Un no-go sur ces conditions resserrerait encore l'hypothèse minimale à modifier.

## 17. QFT

Pause jusqu'à fermeture ou no-go de la structure classique ci-dessus.
