# Architecture canonique candidate

**Mise à jour : 2026-09-06**

## 1. Principe fondamental de la completion candidate

Le programme minimal conserve :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux métriques physiques sont reconstruites à partir du même état :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières indépendantes restent minimales dans leurs propres métriques :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient des Jacobiennes opposées des reconstructions sur le tangent physique :

\[
\boxed{Dg_-=-Dg_+}
\]

et non d'un second kinetic spin-2 négatif.

Cette architecture est une completion candidate dérivée ici, pas `SOURCE_JANUS`.

---

## 2. Fork source désormais explicite : 2015 versus 2024

Le corpus Janus audité contient deux architectures variationnelles distinctes qu'il ne faut plus confondre.

### 2015 constrained bivariation

La règle anti-diagonale sur les variations des métriques inverses appartient à la source historique. Si elle est interprétée comme une vraie restriction holonome `g_-=F[g_+]`, la variation restreinte produit une seule équation projetée par chain rule :

\[
\boxed{E_+ + DF^\dagger E_-=0.}
\]

Pour le tangent anti-diagonal, cela devient schématiquement

\[
\boxed{E_+-E_-=0.}
\]

et ne donne pas deux équations d'Euler indépendantes.

Status : structure `PROVED_HERE`; chain rule kernel-checked in Lean.

### 2024 EPJC action

L'action 2024 contient deux secteurs Einstein–Hilbert et varie explicitement `g` et `\bar g` indépendamment. Elle choisit `\kappa=-1` pour obtenir les signes d'interaction newtoniens visés.

Status : `SOURCE_JANUS`.

Donc :

\[
\boxed{\text{latest published 2024 architecture} \neq \text{our one-parent completion}.}
\]

Toute réduction 2024 vers un seul graviton exige un mécanisme supplémentaire explicite de dégénérescence/contrainte/gauge. Ce mécanisme n'est pas identifié dans la source auditée.

---

## 3. Deux couches de la completion candidate

### Layer I — reduced/fibered Born-Janus geometry

Le candidat global est une famille de reduced phase spaces :

\[
\boxed{\pi:\mathfrak P\to\mathcal B.}
\]

Les fibres portent les physical canonical data appropriées au stratum considéré. Le sheet map est fibered :

\[
\boxed{\mathfrak J(b,x)=(j_Bb,J_bx),}
\]

avec anti-symplecticité lorsque la fibre concernée l'exige :

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b.}
\]

Localement : plusieurs `PASS / PROVED_HERE`. Existence globale : `CONJECTURE`.

### Layer II — parent local/nonlocal covariant lift

Chercher une unique structure Diff/Lorentz/HDA dont la réduction redonne Layer I et les chain-rule backreactions.

Les classes locales régulières testées sont maintenant très fortement contraintes ; aucun candidat local explicite ne survit encore à tous les tests.

---

## 4. Hard TT fibre

Sur le hard TT reduced phase space,

\[
\Omega_h=\langle\delta P\wedge\delta Q\rangle,
\]

le map linéaire est

\[
\boxed{J_h(Q,P)=(-UQ,+UP),}
\]

avec `U` le relabeling PT/antipodal des modes.

Donc

\[
\boxed{J_h^*\Omega_h=-\Omega_h.}
\]

`PROVED_HERE`.

Le momentum canonique ne porte pas le même signe que sa configuration : ne jamais imposer un antipode `-I` sur toute la paire.

---

## 5. Hard nonlinear reconstruction

Sur un perturbative two-boundary patch :

\[
\boxed{\mathscr J_{+-}=W_A R_0W_R^{-1}.}
\]

Les nonlinear common corrections sont forcées/reconstruites, pas de nouvelles données homogènes.

Avec

\[
E(h)=Dh+\frac12B(h,h)+\cdots,
\]

le premier common hard est nonlocal/Møller :

\[
\boxed{\widehat J(h)=-h-G_SB(h,h)+O(h^3).}
\]

La chain-rule source prend le pattern :

\[
\boxed{\text{linear difference} + \text{first nonlinear common reaction sum}.}
\]

Status : `PROVED_HERE` sur le patch hard testé.

---

## 6. Cosmological scalar fibre : coupled gravity+matter reduced object

Le scalar cosmological fibre ne doit pas être traité comme une pure-gravity fibre.

Pour une matière dust+radiation, un seul secteur possède deux paires scalaires matière. Avec deux secteurs indépendants :

\[
\boxed{4\text{ matter pairs},\qquad 0\text{ scalar graviton pairs}.}
\]

Sur un exact neutral symmetric background :

\[
\boxed{\xi_D=(\xi_+-\xi_-)/\sqrt2}
\]

est le bloc gravitationnellement actif et

\[
\boxed{\xi_S=(\xi_++\xi_-)/\sqrt2}
\]

est gravity-neutral au quadratique.

La scalar fibre pertinente est donc une **coupled reduced gravity+matter fibre**.

Status : `PROVED_HERE` sur le benchmark neutre.

---

## 7. Healthy scalar common second jet

Le family benchmark est

\[
\boxed{g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3).}
\]

Le full pure-radiation spectral test et le dust/radiation transition donnent :

\[
\boxed{\mu>3/2}
\]

comme explicit healthy region dans la famille testée.

Dans cette région :

- no lapse/shift scalar pole ;
- positive radiation kinetic coefficient ;
- positive radiation Sturm-Liouville potential ;
- regular dust density auxiliary sector ;
- correct mode count ;
- smooth finite dust/radiation transfer ;
- no new scalar gravitational pair.

Verdict :

\[
\boxed{\texttt{PASS: nontrivial scalar multi-era Layer-I patch.}}
\]

No uniqueness of `mu` is claimed.

---

## 8. Preferred explicit readout chart

Le représentant actuel le plus propre est le dressed exponential :

\[
\boxed{
g_\pm
=\bar g\exp(\pm X+\nu X^2),
\qquad
\nu=\mu-1/2>1.
}
\]

Benchmark central :

\[
\boxed{\mu=2,\qquad \nu=3/2.}
\]

Donc

\[
\boxed{
g_\pm
=\bar g\exp\left(\pm X+\frac32X^2\right).}
\]

Algebraic properties `PROVED_HERE` :

- exact sheet exchange `X->-X` ;
- linear odd tangent ;
- healthy scalar quadratic coefficient ;
- no finite matrix-exponential pole ;
- metric nondegeneracy ;
- Lorentzian signature preservation for real `gbar`-self-adjoint `X`.

Preferred full nonlinear status : `CONJECTURE`.

---

## 9. Reconstructed dynamic soldering

Strict midpoint reciprocity

\[
\boxed{g_-=\bar g g_+^{-1}\bar g}
\]

forces `mu=1/2` and fails the primitive scalar kinetic test.

Therefore fixed midpoint strict inverse-soldering as scalar dynamics is `REFUTED`.

Mais l'identité plus générale

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

survit exactement avec a reconstructed even soldering.

Pour le dressed exponential :

\[
\boxed{s=\bar g\exp(\nu X^2).}
\]

Alors

\[
\boxed{Ds_0=0,}
\]

et `s` ne modifie pas le Janus odd tangent linéaire.

Il n'a aucune paire canonique indépendante :

\[
\boxed{s=s[X].}
\]

Status : `PROVED_HERE` kinematically.

Ainsi la bonne distinction est :

\[
\boxed{\text{fixed/free soldering REFUTED; reconstructed even soldering viable in Layer I}.}
\]

---

## 10. FLRW radiation / dust relation

La published radiation branch reste un benchmark fort :

\[
\boxed{a^2=u^2+D,\qquad b^2=u^2-D.}
\]

Dans `q=a^2`, le fold homogène est affine.

Mais l'inhomogeneous constrained scalar sector exige un common second jet nonzero pour la stabilité. Donc :

\[
\boxed{\text{homogeneous affine fold}\not\Rightarrow\text{zero scalar common Hessian}.}
\]

Status : `PROVED_HERE`.

Le dust active scalar possède un long-range logarithmic/Dollard asymptotic et peut être fortement amplifié vers le passé. Ce n'est pas un nouveau graviton.

---

## 11. Une seule Diff/Lorentz parentale

Layer II doit toujours avoir une seule Diff/Lorentz parentale.

Gauge directions et physical odd directions ne portent pas le même grading. Un global scalar sign sur tout le readout est `REFUTED`.

Le JSG reste benchmark source :

\[
\boxed{P^\mu\text{ odd sous PT},\qquad J^{\mu\nu}\text{ even}.}
\]

---

## 12. Regular finite-jet same-slice grading no-go

Autour d'un fond ADM plat time-symmetric, un readout régulier same-slice a un symbole continu à `k=0`.

Une seule Diff parentale force les deux readouts à reproduire le même tangent de jauge. La continuité force donc le même opérateur identité sur les directions de jauge à `k=0`.

Un exact TT-odd tangent exige simultanément l'opposition des deux readouts sur un témoin TT non nul pour `k != 0`. En prenant `k -> 0`, on obtient la contradiction.

Le coeur explicite diagonal de cette preuve est kernel-checked in Lean (`BornJanus/GaugeGradingWitness.lean`).

Verdict :

\[
\boxed{\texttt{REFUTED: regular finite-jet same-slice one-ADM-pair realization with one Diff and exact TT-odd tangent}.}
\]

La dépendance régulière à `p/K` ne sauve pas cette classe car le témoin peut être pris à `p=0`.

---

## 13. Local HDA obstruction — configuration-only

Deux independent minimally coupled matter metrics with configuration-only ADM readouts under one HDA donnent :

\[
\boxed{\ell_+^2q_+^{ij}=\ell_-^2q_-^{ij}.}
\]

Le relative tangent devient conformal/pure trace et un odd TT nonzero est impossible.

Status : `REFUTED` pour la desired completion dans cette classe.

---

## 14. Local HDA obstruction — momentum-dependent

Une momentum/extrinsic-curvature dependence évite le premier cone theorem, mais le 2PM common response impose un symmetric nonlocal mixed-stress kernel.

Les regular pure-gravity second-class corrections testées sont skew et ne peuvent le supprimer.

Status : `REFUTED` dans la regular additive class testée.

---

## 15. Non-additive matter ne fournit pas une nouvelle route

Pour un local parent scalar matter density

\[
F(z;C_+,C_-),
\]

l'exact independent minimal flow de `+` est multiplié par

\[
F_+=\partial F/\partial C_+.
\]

Source-rich independence exige qu'il ne dépende pas de `C_-` :

\[
\boxed{F_{+-}=0.}
\]

Puis exact standard minimality impose affine dependence in each `C_sigma`.

Donc le système retombe dans l'additive/readout-lapse class.

Status : `REFUTED` comme generic new HDA repair sous ces hypothèses.

---

## 16. Matter-dependent metric readout ne fournit pas une nouvelle route générique

Si

\[
g_\sigma=g_\sigma[z,\psi],
\]

la variation matière contient

\[
\boxed{(D_\psi g_\sigma)^\dagger T_\sigma}
\]

et éventuellement des cross-sector force terms.

Exact source-rich independent minimality exige donc que la matter dependence source-visible soit trivial/pure-gauge/EOM-proportional ou seulement global/superselected.

Status : `REFUTED` comme generic local repair.

---

## 17. Direct cross-matter action obstruction

Le secteur d'interaction 2024 ne peut pas être complété arbitrairement par un terme local dépendant directement de la matière opposée sans re-tester ses équations de mouvement.

Pour un KG canonique, si le terme d'interaction conserve le même espace de solutions via

\[
E_{int}=A(x)E_{KG},
\]

avec `A` zeroth-order, Helmholtz impose

\[
[A,E_{KG}]=0,
\]

et donc `\nabla A=0` sur un patch connexe. La dépendance matière survivante est alors un multiple constant de l'action minimale et ne peut fournir une source vers la métrique indépendante opposée.

Verdict : `REFUTED` pour cette classe locale directe.

La chain rule du one-parent system ne rencontre pas cette obstruction :

\[
\boxed{\delta_z S_m^-=(Dg_-)^\dagger T_-}. 
\]

---

## 18. Bianchi n'est pas un sélecteur unique d'interaction

Le 2024 EPJC affirme que le tenseur d'interaction manquant est imposé/déterminé par les identités de Bianchi.

Or l'équation de divergence possède un noyau non trivial. Sur Minkowski, pour `k` dans le plan `t-z`, le tenseur

\[
X_{xx}=a,\qquad X_{yy}=-a
\]

est non nul pour `a\neq0` et satisfait

\[
k_\mu X^{\mu\nu}=0.
\]

Donc si `X_0` a la divergence requise, `X_0+X` a exactement la même divergence.

Verdict :

\[
\boxed{\texttt{REFUTED: Bianchi alone uniquely determines the full interaction tensor}.}
\]

Une origine actionnelle exige en plus les conditions de Helmholtz / inverse-variational integrability.

---

## 19. Two-EH `kappa=-1` TT fork and minimal repair

Sous l'hypothèse auditée que les interactions non spécifiées ne contiennent pas de terme pure-gravity two-derivative modifiant le principal TT block, le 2024 displayed kinetic Hessian se réduit abstraitement à

\[
\boxed{K_0=\operatorname{diag}(A,-B),\qquad A,B>0.}
\]

Ce bloc est non dégénéré et indéfini. Cette algèbre est Lean kernel-checked.

Une interaction sans dérivées ne change pas cette Hessienne de vitesses.

Pour n'avoir qu'un seul TT kinetic pair, il faut une dégénérescence réelle. Le benchmark minimal est

\[
\boxed{K_{rel}=\lambda\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad \lambda>0.}
\]

Le common mode `(1,1)` est alors dans le noyau et le relative `(1,-1)` est le mode sain propagatif.

Le source split est

\[
\boxed{
 h_+T_+ + h_-T_-
=\frac{h_C}{\sqrt2}(T_++T_-)
+\frac{h_R}{\sqrt2}(T_+-T_-)
}
\]

à normalisation conventionnelle. Le relative porte le signe Janus souhaité.

Mais supprimer simplement le common impose `T_++T_-=0`; il faut le reconstruire, le rendre auxiliaire, ou fournir une contrainte/gauge cohérente.

Cette réparation n'est pas `SOURCE_JANUS`; c'est une completion candidate.

---

## 20. Current local Layer-II frontier

Aucune des regular local classes explicitement testées ne réalise simultanément :

\[
\boxed{\text{one graviton + one HDA + odd TT + healthy scalar second jet + two exact-minimal independent matters}.}
\]

Ce n'est pas encore un theorem universel sur toute local field theory.

Routes réellement ouvertes :

- singular/irregular constraint conversion avec nouveau DOF count ;
- genuinely nonlocal/history-dependent parent scalar generator ;
- BV/Peierls/boundary-defined lift ;
- explicit rank-one derivative/constraint repair of the 2024 two-EH sector ;
- relaxation explicite d'une hypothèse centrale.

---

## 21. Fully reduced variational possibility

Une action reduced reste une possibility cohérente :

\[
\boxed{
S_{red}=S_G^{red}[y]
+S_m^+[\mathscr E_+[y],\psi_+]
+S_m^-[\mathscr E_-[y],\psi_-].}
\]

Layer I indique désormais qu'un nontrivial quadratic cosmological realization existe.

Global differentiability/existence : `CONJECTURE`.

Un local parent n'est pas garanti.

---

## 22. Formal verification layer

The project status taxonomy remains unchanged. Machine checking is supporting evidence, not a new status.

Lean kernel-checked structural subclaims currently include:

- constrained graph variation / anti-diagonal projected variation;
- abstract `diag(A,-B)` TT determinant and sign witnesses;
- rank-one relative target and common kernel;
- common/relative source decomposition;
- explicit regular gauge-even / TT-odd witness contradiction.

The flat Bianchi nonuniqueness witness is also formalized; only a green CI for the current file version licenses the phrase `Lean kernel-checked` for that subclaim.

Lean does not certify the mapping from the full published action to all physical assumptions; that remains a source/tensor/Hamiltonian audit.

---

## 23. Historical Janus source laws

Les facteurs historiques `V,W` restent `SOURCE_JANUS` quand ils sont publiés.

Ils sont traités comme benchmarks on-shell, pas comme exact nonlinear identities obligatoires de la one-phase-space completion.

Plusieurs local rescue attempts correspondants sont déjà `REFUTED`.

---

## 24. P0 actuel

La priorité n'est plus de chercher encore un nouveau scalar coordinate au hasard.

Elle est :

\[
\boxed{\text{construct or refute the one-parent scalar/Hamiltonian lift}.}
\]

Benchmark à reproduire :

\[
\boxed{g_\pm=\bar g\exp(\pm X+\tfrac32X^2)}
\]

avec reconstructed

\[
\boxed{s=\bar g e^{\frac32X^2},}
\]

TT odd tangent, one gravitational phase space, two independent minimal matters, et une unique gauge/Diff structure.

Equivalent fork if one starts from the 2024 two-metric action: exhibit explicitly the rank-one/constraint mechanism that reduces the two principal metric directions to one physical gravitational pair without spoiling source-rich matter minimality.

---

## 25. QFT

Paused. Aucun résultat quantique n'est déduit des PASS classiques réduits.