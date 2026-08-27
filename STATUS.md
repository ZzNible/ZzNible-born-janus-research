# STATUS — Born–Janus

**Date canonique : 2026-08-27**

## État en une phrase

La piste classique préférée reste **ONE gravitational phase space + TWO physical metric readouts + deck/PT on base + nontrivial fiber reconstruction**, avec une seule Diff/Lorentz parentale et aucun second graviton. Les derniers tests ont fortement resserré la quantification : la QFT standard à un seul Hilbert/Fock, la quantification ket-bra/CTP minimale, le process positif minimal state/channel et le hidden Stinespring edge lisse sont `REFUTED` pour réaliser simultanément le readout odd et la source `T_+-T_-`. La priorité revient donc au verrou classique : construire ou réfuter UNE scalar constraint parentale Cartan/Holst first-class.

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

Le morphisme HDA état-dépendant correspondant passe au premier ordre non trivial dans le benchmark York/TT. Les routes configuration-only, finite-jet local et normal-jet-only ont été davantage resserrées ; une dépendance phase-space/nonlocale spatiale ou boundary/history reste nécessaire pour les corrections communes génériques.

## Hard 2PM / 3PM et oriented Green

Un benchmark Einstein TT explicite montre un cross-source quadratique non nul hors-shell. Pour des impulsions nulles réelles, la résonance quadratique non collinéaire n'existe pas ; le morceau causal `G_R-G_A` du 2PM TT régulier s'annule donc, tandis que le common 2PM time-symmetric/PV subsiste.

À 3PM, la source effective est odd si `h1` est odd et le hard `h2` even ; le quatre-graviton Einstein non nul fournit un canal on-shell réel pour le morceau causal. Cela motive une décomposition orientée retarded/advanced au niveau des solutions, pas une stationary symmetry du parent.

`G_ret^†=G_adv` est `KNOWN_THEOREM`. Avec orientations temporelles opposées, le retarded propre de la feuille minus se replie en advanced sur la feuille plus. Un noyau direct-sum off-diagonal peut être variationnel et retarded dans le futur propre de chaque feuille. Le blanket no-go « opposite arrows impossible in an action » est donc corrigé : le no-go reste pour une ordinary single-history same-orientation prescription, pas pour tout système orienté à deux bords.

## NSF / fiber grading / `i0`

Le NSF v2 externe reconstruit la même géométrie depuis `I+` et `I-`; il ne fournit pas deux métriques physiques Janus. Ses dénominateurs sont de type `1/(l·K±i0)`, pas automatiquement le Green spacetime `1/(K^2±i0)`. L'import naïf comme complétion Janus est `REFUTED`.

Un caractère fiber scalaire `Gamma=chi I` est `REFUTED` : one-Diff exige `+1` sur les directions de jauge alors que le tangent physique Janus exige `-1`.

La structure minimale est operator-valued :

\[
\Gamma_1=I-2P_{odd}.
\]

Pour

\[
\mathcal K_\Gamma=\frac12\left(\frac1{x+i0}I+\frac1{x-i0}\Gamma\right),
\]

le bloc even sélectionne `PV(1/x)` et le bloc odd sélectionne le terme on-shell `-i pi delta(x)` (`PROVED_HERE`).

## Symplectic/JSG reduced bridge

Sur le phase space radiatif réduit, le PT/deck Cauchy lift est anti-symplectique, tandis que le fiber sign `(-Q,-P)` est symplectique. Leur combinaison donne, après folding,

\[
\boxed{Q_-=-Q_+,\qquad P_-=+P_+}
\]

et, avec

\[
\Omega_o=\Omega_+-\Omega_-,
\]

le graphe porte

\[
\Omega_o|_{graph}=2\Omega,
\]

donc une seule paire radiative.

Le moment-map standard d'une application anti-symplectique donnerait seul le grading opposé au JSG ; l'orientation symplectique opposée de la feuille minus fournit le signe supplémentaire et redonne

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]

Au niveau quadratique, le Hamiltonien est positif dans le futur propre de chaque feuille même si le `P^0` replié de la branche minus est négatif.

## Bondi/BMS : hard passe, soft impose un split

Le fold radiatif hard à null infinity est anti-symplectique et conserve une norme de news positive. Le Bondi mass-loss law est standard avec flux positif dans le futur propre de chaque feuille.

Une règle géométrique strictement odd pour le Bondi mass aspect à tous les ordres est `REFUTED` par le terme positif `N_{AB}N^{AB}`. En fixed-soft-frame, la parité perturbative odd/even/odd passe explicitement jusqu'au 3PM.

Le full BMS soft sector impose cependant :

\[
\boxed{\text{hard shear odd},\qquad \text{Goldstone soft even},\qquad \text{memory even}.}
\]

Dans le phase space BMS étendu minimal, le hard block est anti-Poisson et le soft block Poisson. Une seule map PT/JSG globalement canonique ou anti-canonique est donc `REFUTED` sous ces hypothèses. Le grading JSG survit sur les translations ordinaires `l=0,1`, mais son extension uniforme à toutes les supertranslations est `REFUTED`.

## Leading soft graviton

Le théorème soft de Weinberg est compatible avec un couplage spin-2 universel seulement. Une espèce positive-energy à laquelle on attribue manuellement `kappa_-=-kappa_+` est `REFUTED` sous les hypothèses standard.

Algébriquement, un oriented momentum readout

\[
P_i^\mu=\chi_i p_i^\mu,\qquad \chi_\pm=\pm1,
\]

produit le signe effectif dans le soft factor sans changer `kappa`. Cela passe le leading-soft gauge test comme readout de charge, mais ne construit pas encore une QFT.

## Quantum no-go frontier

Les passes QFT ont maintenant fermé plusieurs complétions minimales :

1. **one common Hilbert/Fock + actual backward-energy minus kets** : `REFUTED` comme théorie à vacuum stable sous les hypothèses Lorentz/spectral standard ; la gravité ouvre des canaux de vacuum decay et le volume de boost est divergent ;
2. **positive-energy ket-ket + manual opposite spin-2 coupling** : `REFUTED` par l'universalité de Weinberg ;
3. **ordinary unitary ket-bra / CTP two-boundary quantization** avec `Dg_-=-Dg_+` : `REFUTED` comme quantification directe de la source classique, car le signe dual/bra et le signe readout se compensent et donnent `T_++T_-` ;
4. **minimal positive process on only `H_+,H_-`** : `REFUTED` sous les hypothèses state/channel standard ; un process non dirigé est un état ket-ket, un process dirigé déterministe est un canal CPTP ket-bra ;
5. **hidden finite Stinespring edge, smooth, flat-unitary, traced, without extra spin-2 vertex** : `REFUTED` comme réparation linéaire. Autour d'un canal unitaire, le tangent environnemental entangling est invisible au premier ordre après trace ; seul un Hamiltonian system term subsiste, qui revient à un nouveau vertex direct.

Le JSG grading `P odd / J even` ne peut pas être la loi de transformation des générateurs d'une symétrie Wigner standard sur un Hilbert positif-énergie non trivial (`PROVED_HERE`). Il peut encore être un oriented charge/readout.

Une complétion quantique, si elle existe, doit modifier au moins une hypothèse standard : vrai boundary/edge quantum DOF, process-matrix/two-time structure, nonanalytic response, ou modification de l'architecture classique. Toutes ces voies restent `CONJECTURE`.

**Décision actuelle : pause de la branche QFT.** Ne pas inventer de structure exotique avant d'avoir fermé le verrou classique.

## No-go principaux actuellement actifs

- deux EH/GR indépendants ou second spin-2 négatif ;
- metric-only local naturel ;
- topology/double-cover seul ;
- mean-connection midpoint ;
- common finite-jet local ;
- stationary dressed phase-space antichrony ;
- full linear antipode sur gauge directions ;
- projecteur radiatif metric-only Lorentz-covariant on-shell ;
- internal opposite Diff charge `xi -> -xi` ;
- pure deck `g_-=tau^*g_+` comme complétion locale complète ;
- same-orientation retarded readout dans une ordinary single-history action ;
- bare ADM symplectic form pour un physical readout réellement `K`-dependent ;
- direct local cross-matter action comme source Janus sans modifier les deux EOM matière ;
- instantaneous configuration-only / normal-jet-only finite-local rescue du common 2PM ;
- scalar global fiber character ;
- universal odd full-history Bondi/BMS shear ;
- global canonical/anti-canonical PT/JSG map sur le BMS étendu minimal ;
- standard Fock/CTP/minimal process/hidden-edge quantum completions décrites ci-dessus.

## Frontière centrale — reprise classique

Construire maintenant un **parent Cartan/Holst sur quotient/cover** avec :

1. une seule paire cinétique tetrad/connection ;
2. deck action sur la base ;
3. deux coframe/metric readouts reconstruits du même canonical state ;
4. deux matières indépendantes, co-transportées avec leurs frames ;
5. une seule scalar constraint ;
6. vérification explicite du scalar-scalar bracket au premier ordre non linéaire ;
7. aucun second homogeneous TT pair.

Le falsificateur prioritaire reste :

\[
\boxed{\{H_{BJ}[N],H_{BJ}[M]\}\;\text{contient un résidu physique qui n'est ni Diff, ni Gauss/Lorentz, ni contrainte existante}.}
\]

La prochaine passe doit viser directement ce bracket, pas revenir à la QFT tant que le parent classique n'est pas établi.