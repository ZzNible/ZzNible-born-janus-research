# Architecture canonique candidate

**Mise à jour : 2026-09-01**

## 1. Principe fondamental

Un seul contenu gravitationnel fondamental :

\[
\boxed{z\in\mathcal P_{grav}.}
\]

Deux métriques physiques sont des readouts du même contenu :

\[
\boxed{g_+=\mathscr E_+[z],\qquad g_-=\mathscr E_-[z].}
\]

Il n'existe pas deux actions Einstein-Hilbert indépendantes ni deux paires TT fondamentales.

**Statut :** `PROVED_HERE` comme exigence de l'architecture survivante ; la réalisation complète reste `CONJECTURE`.

Cette architecture est une completion proposée dans ce projet. Elle n'est pas `SOURCE_JANUS`.

---

## 2. Branche actuelle : readout Moller/history plutôt que same-slice

Les sous-classes same-slice fortes testées ont échoué : metric-only local natural map, fixed inverse soldering, configuration-only normal-natural families, forced `K` continuation + regular pure-gravity Dirac repair, zero-DOF auxiliary trilemma et pure-gauge embedding rescue.

La branche survivante utilise un readout history/scattering :

\[
\boxed{
\widehat{\mathscr J}_{+-}=W_A R_0 W_R^{-1},
\qquad
\widehat{\mathscr J}_{-+}=W_R R_0 W_A^{-1}.
}
\]

Ici `W_R,W_A` sont les Moller maps retarded/advanced du parent réduit et `R_0` le grading libre du hard block.

**Statut :** `PROVED_HERE` sur le patch perturbatif hard où les Moller maps existent et sont inversibles.

Les deux cross maps sont anti-symplectiques sur le hard block, renversent le flow et sont mutuellement inverses. Sur le doubled two-sheet scattering space, l'échange est une involution exacte sans imposer une stationary reversing symmetry sur un seul phase space.

**Statut :** `PROVED_HERE`.

Le hard five-graviton no-go reste valide pour la stationary-dressing sous-classe, mais ne réfute pas ce cross-boundary construction.

---

## 3. Action parentale candidate

Sur le patch où le readout Moller possède un prolongement off-shell fixé modulo Diff :

\[
\boxed{
S_{BJ}[g,\psi_+,\psi_-]
=S_G[g]
+S_m^+[g,\psi_+]
+S_m^-[\widehat{\mathscr J}_{+-}[g],\psi_-].
}
\]

Les deux actions matière ont le même signe fondamental et les deux matières restent indépendantes.

La variation est

\[
\boxed{
\frac{\delta S_{BJ}}{\delta g}
=E_G[g]+\Pi_++(D\widehat J)^\dagger\Pi_-.
}
\]

Au common vacuum, sur le physical hard odd block,

\[
D\widehat J|_0=-I,
\]

d'où

\[
\boxed{E_G^{(1)}+\Pi_+-\Pi_-=0.}
\]

**Statut :** `PROVED_HERE`.

Le signe Janus linéaire vient donc du Jacobien opposé des readouts, pas d'un second kinetic spin-2 négatif ni d'un signe matière manuel.

---

## 4. Une seule Diff/Lorentz parentale

Les deux readouts doivent être Diff-équivariants avec une seule jauge parentale. Les directions pures de jauge sont even entre les readouts, alors que le tangent physique source-relevant est odd.

Le quotient hard satisfait l'intertwining résiduel

\[
\boxed{\bar E\circ\bar J=\Gamma_E\circ\bar E.}
\]

Sur le physical odd block :

\[
\boxed{\bar E(\bar J q)=-\bar E(q).}
\]

**Statut :** `PROVED_HERE`.

Diff-equivariance seule ne sélectionne pas un prolongement off-shell unique : `J_A=J_0+A E_G` laisse le deck on-shell inchangé.

**Statut :** `REFUTED` pour l'unicité par Diff seule.

Sous residual intertwining + mêmes données de bord croisées + unicité Moller locale, le prolongement est unique modulo Diff.

**Statut :** `PROVED_HERE` conditionnel à cette unicité locale.

---

## 5. Structure two-boundary et nombre de DOF

Le boundary space hard porte

\[
\Omega_\partial=-\Omega_{in}+\Omega_{out}.
\]

Le graph de scattering

\[
\boxed{\Lambda_S=\{(a,Sa)\}}
\]

est Lagrangien lorsque `S` est symplectique.

Donc

\[
\boxed{\dim\Lambda_S=\dim\mathcal P_{GR}.}
\]

**Statut :** `PROVED_HERE`.

Le bookkeeping à deux frontières ne double pas les données gravitationnelles hard. Le common forcé, y compris ses composantes TT, n'est pas une nouvelle paire canonique s'il n'a pas de donnée homogène indépendante.

---

## 6. Coût causal

Une action réelle ordinary single-history avec kernel `K` ne varie qu'à travers

\[
\frac12(K+K^\dagger).
\]

Ainsi un kernel retarded `G_R` devient

\[
\boxed{G_S=\frac12(G_R+G_A).}
\]

**Statut :** `PROVED_HERE`.

La branche Moller brute est donc naturellement **two-boundary/time-symmetric**. Une reformulation Cauchy purement retarded demanderait une structure supplémentaire qui n'a pas encore été trouvée.

---

## 7. Premier nonlinear readout hard

Avec

\[
E_G[h]=Dh+\frac12B(h,h)+\cdots,
\]

le cross readout commence par

\[
\boxed{
\widehat J(h)
=-h-G_SB(h,h)+O(h^3).
}
\]

La correction common est forcée par la dynamique et la prescription de bord ; elle n'est pas une nouvelle solution homogène indépendante.

**Statut :** `PROVED_HERE`.

---

## 8. Deux matières KG : kernel et stabilité hard

Pour deux sources KG, le premier cross kernel effectif est

\[
\boxed{S_{eff,+-}^{(2)}=\langle j_+,G_Sj_-\rangle.}
\]

**Statut :** `PROVED_HERE`.

Pour une paire neutre identique

\[
\boxed{j_+=j_-=j,}
\]

le background parent linéaire s'annule mais le Hessien graviton reste non trivial :

\[
\boxed{
P_{neutral}
=D+U_++U_- -2B(C,\cdot),
\qquad C=G_Sj.
}
\]

À premier ordre source,

\[
\boxed{
D-2B(C,\cdot)=P_{GR}[\eta-2C]+O(C^2).
}
\]

**Statut :** `PROVED_HERE`.

La branche possède donc une séparation structurante :

\[
\boxed{
\text{background response}\sim j_+-j_-,
\qquad
\text{first hard propagation correction}\sim j_++j_-.
}
\]

C'est une propriété de la completion candidate, pas un résultat Janus publié.

---

## 9. Full KG Schur complement

Pour deux backgrounds KG identiques, le quadratic coupled problem se diagonalise en fluctuations scalaire symétrique/antisymétrique. Le mode symétrique se découple du hard graviton et le mode antisymétrique couple avec facteur `sqrt(2)`.

Après élimination avec la même prescription KG de bord :

\[
\boxed{
P_{N,eff}-D
=2(P_{1,eff}-D).
}
\]

**Statut :** `PROVED_HERE`.

À énergie totale pump fixée, ce facteur deux disparaît parce que chaque amplitude de secteur est réduite de `1/sqrt(2)`. La signature distinctive reste l'annulation du background difference avec survie du fluctuation sum kernel.

---

## 10. Observable hard symplectiquement normalisé

Pour les modes TT canoniques, le first-Born Bogoliubov kernel est

\[
\boxed{
\beta_{\lambda'\lambda}(k',k)
=-i\int u_{k'\lambda'}\,\mathcal V\,u_{k\lambda}.
}
\]

Pour un Hessien réel symétrique :

\[
\boxed{\beta_{12}=\beta_{21}}
\]

modulo phases d'hélicité.

**Statut :** `PROVED_HERE`.

La quantité optimisée naturelle est

\[
\boxed{s_{max}(\beta).}
\]

Pour un KG gaussien isotrope non relativiste `sigma/m -> 0` :

\[
\boxed{
s_{max}^{++}
=\frac{\kappa^2A^2\sigma^2}{4\pi}[1+o(1)]
=\frac{4GE_{tot}\sigma^2}{m}[1+o(1)].
}
\]

**Statut :** `PROVED_HERE` dans le hard first-Born narrow-packet regime.

Sous `a->eta a`, `s_max=O(eta^2)` ; un `O(1)` weak-pump hidden resonance est `REFUTED` dans cette sous-classe.

---

## 11. Global two-sheet / JSG grading

Le packaging global conserve le deck/topological language :

\[
\pi:\widetilde M\to M,
\qquad \tau^2=1,
\]

mais le pur pullback `g_-=tau^*g_+` reste insuffisant. Il faut un nontrivial fiber/history readout.

Le grading asymptotique Poincare visé est

\[
\boxed{P_-^\mu=-P_+^\mu,\qquad
J_-^{\mu\nu}=+J_+^{\mu\nu}.}
\]

**Statut :** `SOURCE_JANUS` pour le grading JSG ; sa réalisation par le cross-boundary Moller deck est notre completion.

Le benchmark Kerr reste

\[
(M,a)\to(-M,-a),
\qquad J=Ma\to J.
\]

---

## 12. Hard/soft/BMS : nouvelle frontière

Sur le fold asymptotique déjà testé :

\[
J_h^*\Omega_h=-\Omega_h,
\qquad
J_s^*\Omega_s=+\Omega_s.
\]

Donc, si le soft sector est gardé comme bloc canonique non dégénéré,

\[
J^*(\Omega_h+\Omega_s)
=-\Omega_h+\Omega_s.
\]

Le graph du full deck n'est Lagrangien ni pour le produit symplectic standard `-Omega\oplus Omega`, ni pour le produit anti-symplectic standard `Omega\oplus Omega`.

**Statut :** `PROVED_HERE`.

Ainsi :

\[
\boxed{
\text{standard full canonical-soft Moller gluing with a uniform boundary sign is REFUTED.}
}
\]

Un simple boundary counterterm ne change pas `Omega=delta Theta` et ne peut donc pas retourner uniquement le signe soft.

**Statut :** `PROVED_HERE`.

---

## 13. Cross-boundary charge gluing

Le deck Moller renverse l'histoire. Pour une charge avec balance

\[
Q^+_{out}-Q^+_{in}=-\mathcal F_Q^+,
\]

le bon endpoint map est

\[
\boxed{
Q^-_{out}=\Gamma_Q Q^+_{in},
\qquad
Q^-_{in}=\Gamma_Q Q^+_{out}.
}
\]

Alors la balance minus est compatible iff

\[
\boxed{\mathcal F_Q^-=-\Gamma_Q\mathcal F_Q^+.}
\]

**Statut :** `PROVED_HERE`.

Pour `P` odd, il faut un flux even ; le hard news-square flux satisfait cette condition. Pour `J` even, il faut un flux odd ; le leading hard shear-news angular momentum flux possède ce caractère dans un fixed-soft frame.

**Statut :** `PROVED_HERE` pour le hard Poincare benchmark ; la full Wald-Zoupas soft/improvement audit reste ouverte.

La memory est even :

\[
\boxed{\Delta C^- =\mathcal A^*\Delta C^+.}
\]

**Statut :** `PROVED_HERE`.

---

## 14. Preferred minimal asymptotic repair: fibered hard symplectic leaves

Le candidat le plus économique est désormais un espace fibré

\[
\boxed{\pi:\mathfrak P\to\mathcal B_{soft/Coulomb}}
\]

où chaque fibre

\[
(\mathcal P_h(b),\Omega_h(b))
\]

porte les deux polarisations radiatives hard, tandis que `b` contient les labels soft/Coulomb/endpoints.

Le deck agit

\[
\boxed{
\mathfrak J(b,a)=(j_Bb,J_ba),
\qquad
J_b^*\Omega_h(j_Bb)=-\Omega_h(b).
}
\]

Chaque graph de fibre est Lagrangien avec la somme des formes hard.

**Statut :** `PROVED_HERE` comme construction géométrique.

Que le full physical BMS phase space de GR puisse être représenté ainsi sans perdre une symétrie/charge essentielle est encore :

**Statut :** `CONJECTURE`.

Les alternatives sont un genuine graded/corner symplectic structure ou un independently justified anti-canonical soft orientation twist. Aucune n'est encore dérivée.

---

## 15. Reversing groupoid on the soft/Coulomb base

Avec

\[
\sigma_+:\mathcal B^+_{in}\to\mathcal B^+_{out},
\qquad
\sigma_-:\mathcal B^-_{in}\to\mathcal B^-_{out},
\]

et cross endpoint maps

\[
j_{oi}:\mathcal B^+_{out}\to\mathcal B^-_{in},
\qquad
j_{io}:\mathcal B^+_{in}\to\mathcal B^-_{out},
\]

la naturalité correcte est

\[
\boxed{
\sigma_-\circ j_{oi}\circ\sigma_+=j_{io}.
}
\]

**Statut :** `PROVED_HERE`.

La charge-balance identity précédente est sa projection linéaire. Cette structure est groupoid/cross-boundary, pas un same-time antipode.

---

## 16. Inverse soldering : rôle actuel

L'inverse soldering

\[
q_-=s^Tq_+^{-1}s
\]

reste une langue cinématique utile : tangent physical odd à `delta s=0`, gauge even si `s` co-transforme, anti-cotangent lift exact, exact chain-rule transport.

Mais : fixed/state-independent `s` comme generic normal-natural deck est `REFUTED`; homogeneous fixed `s` ne reproduit pas génériquement le FLRW Janus publié ; libre dynamic `s` est tautologique via le geometric mean.

Il n'est donc plus l'architecture dynamique P0. Il sert de benchmark/local chart pour certaines reconstructions.

---

## 17. Frontière P0

La completion classique actuelle doit maintenant passer simultanément :

1. **full Wald-Zoupas hard/soft charge audit** : en particulier le Lorentz flux complet, puis supertranslations/superrotations ;
2. **soft/Coulomb realization** : prouver la fibered-leaf option ou dériver une genuine corner-graded symplectic structure ;
3. **two-boundary nonlinear existence/uniqueness** : absence de bifurcation/hidden zero-boundary mode et maintien de deux hard GR polarisations ;
4. **finite-amplitude/strong-field spectrum** après le PASS weak Gaussian ;
5. **stationary/cosmological zero-mode gluing** : Schwarzschild/Kerr puis FLRW sans importer deux équations Einstein fondamentales.

Un échec du full BMS charge naturality ou l'impossibilité de réaliser A/B/C pour le soft symplectic block serait désormais un no-go asymptotique précis de la branche Moller.

---

## 18. QFT

Pause jusqu'à fermeture classique hard+soft. Les no-go quantiques standards enregistrés restent valides sous leurs hypothèses, mais ne sont pas automatiquement une preuve contre une éventuelle boundary/scattering quantization adaptée.