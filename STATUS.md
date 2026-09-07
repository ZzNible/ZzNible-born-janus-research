# STATUS — Born–Janus

**Date canonique : 2026-09-07**

## État en une phrase

La piste survivante est désormais beaucoup plus précise : **un seul phase space gravitationnel / deux métriques physiques induites / deux matières own-sheet indépendantes / une seule Diff-Lorentz parentale / readout physique spatialement pseudodifférentiel / dépendance en momenta confinée au retour de jauge FP**. Les classes locales finite-jet simples restent réfutées. Un premier cocycle parent explicite `C_1` a été construit sur un patch FP régulier et passe l’équation de déformation au premier ordre sous ses hypothèses. Mais l’abélianisation locale montre que la fermeture first-class non restreinte est formellement trop flexible : le vrai P0 est maintenant la **cohomologie relative dans la classe géométrique Born–Janus**, c.-à-d. déterminer si le second ordre peut être réalisé par les mêmes readouts/FP/minimal-matter, sans contre-termes arbitraires dépendant du clock et sans nouvelle paire canonique.

---

## 1. Source Janus versus completion Born–Janus

### `SOURCE_JANUS`

Le papier EPJC 2024 varie deux métriques indépendamment et contient deux blocs Einstein–Hilbert, avec `kappa=-1` choisi pour obtenir les lois newtoniennes voulues. Les sources d’interaction exactes non newtoniennes ne sont pas données explicitement ; le texte invoque la condition de divergence/Bianchi pour les déterminer.

### `PROVED_HERE`

La dernière architecture publiée n’est donc **pas** notre architecture one-parent. La completion actuellement testée est une modification/complétion mathématique proposée ici, pas « Janus publié ».

`REFUTED` : Bianchi/zero-divergence seul ne sélectionne pas un tenseur symétrique unique et ne garantit pas son origine variationnelle.

---

## 2. Architecture one-parent survivante

Un seul contenu gravitationnel fondamental :

\[
\boxed{z\in\mathcal P_{grav},\qquad \text{no second independent spin-2 pair}.}
\]

Deux métriques physiques induites :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux secteurs matière indépendants :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire provient du readout : sur le tangent physique,

\[
\boxed{Dg_-=-Dg_+,}
\]

alors que les directions de jauge parentales sont fixées/transportées équivariamment. Les sources viennent par chain rule :

\[
\boxed{(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_- .}
\]

Architecture globale : `CONJECTURE`.

---

## 3. No-go local qui force la nonlocalité spatiale

`PROVED_HERE` / coeur linéaire partiellement Lean kernel-checked : une réalisation regular finite-jet same-slice avec un seul ADM pair, une seule Diff, gauge-even sur les directions pures jauge et exactement TT-odd sur un tangent physique non nul est impossible.

\[
\boxed{\texttt{REFUTED: regular finite-jet same-slice one-ADM exact gauge-even/TT-odd readout}.}
\]

La sortie minimale encore ouverte est un projector/slice reconstruction elliptique ou pseudodifférentiel. Le momentum/extrinsic-curvature dependence physique horizontal est fortement disfavorisé par les mixed-source kernels ; la dépendance en momenta autorisée doit rester verticale dans la connexion FP/normal pull-over.

---

## 4. Full FP : ce qui est maintenant acquis

Sur un patch où

\[
\mathcal M^\alpha{}_A=\{\chi^\alpha,C_A\}
\]

est inversible, définir

\[
Y^A=(\mathcal M^{-1})^A{}_{\alpha}\chi^\alpha
\]

donne exactement sur la slice :

\[
\boxed{Y|_{\mathcal S}=0,\qquad \{Y^A,C[\epsilon]\}|_{\mathcal S}=\epsilon^A.}
\]

`PROVED_HERE`.

Le normal clock complet `T=Y^0` absorbe automatiquement le matter dressing du FP operator. Pour des gauges `chi` matter-independent,

\[
\boxed{D_{\psi_\pm}Y|_{\mathcal S}=0.}
\]

`PROVED_HERE`.

Le descriptor map full-FP possède un lapse reaction et un shift reaction qui réparent sur la slice la structure-function mismatch entre les deux métriques. Le bon objet n’est donc pas `g_-` seul mais

\[
\boxed{(g_-[z],\Phi_{-,z}).}
\]

`PROVED_HERE` comme structure locale de readout/descriptor ; full nonlinear closure : `CONJECTURE`.

---

## 5. Deck physique versus embedding métrique

Sur un reduced physical slice, le deck abstrait peut être localement straightened :

\[
\boxed{JX=-X}
\]

(`KNOWN_THEOREM` en dimension finie pour une action Z2 lisse près d’un point fixe ; usage field-theory local seulement).

La nonlinéarité physique est portée par l’embedding

\[
\boxed{g_\pm=\mathcal E(\pm X).}
\]

Si

\[
\mathcal E(X)=\bar g+LX+\tfrac12\mathcal B_2(X,X)+\tfrac16\mathcal B_3(X,X,X)+\cdots,
\]

alors les jets pairs alimentent le common metric et les jets impairs le relative metric. Les sources alternent différence/somme/différence par simple chain rule.

`PROVED_HERE` perturbativement.

`REFUTED` : un unique coefficient bare `mu` est un invariant géométrique universel du deck. Le vieux critère `mu>3/2` reste seulement un PASS dans le reduced scalar chart où il a été dérivé.

---

## 6. Second fundamental form : TT, scalar et mixed

La correction common normale est la seconde forme fondamentale du constraint/gauge manifold :

\[
\boxed{P_N\mathcal B_2(X,Y)=-A_N^{-1}P_{RanA}F_{gg}^{(2)}[LX,LY].}
\]

`PROVED_HERE` sous regular splitting/invertibility.

Le mixed block TT–scalar a été calculé explicitement sur fond plat time-symmetric. Pour un TT de wavevector `k zhat` et un scalar harmonic `ell`, le second scalar-curvature mixed symbol est génériquement non nul :

\[
R_{TS}^{(2)}
=-\Psi_\ell[T_{AB}\ell_A\ell_B]
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
 e^{i(k\hat z+\ell)\cdot x}.
\]

Il s’annule pour les modes exactement parallèles mais pas génériquement. Le common correction exige un inverse Laplacien et est pseudodifférentiel order zero.

\[
\boxed{\mathcal B_2^{TT,S,N}\neq0\ \text{génériquement}.}
\]

`PROVED_HERE` sur le benchmark.

`REFUTED` : second jet universellement block-diagonal TT/scalar.

`REFUTED` : un finite-jet bare mixed common map reproduit le benchmark générique.

Aucune nouvelle paire scalaire homogène n’est introduite par cette reconstruction elliptique avec boundary/zero mode fixé.

---

## 7. Corrections de scope récentes

### Frozen momentum commutator

Le nonzero Fourier witness `3/340` pour `[J,N]V` est arithmétiquement correct mais mesure le défaut d’une **off-slice extension gelée**. L’extension FP équivariante

\[
\boxed{D\mathscr E=DF_S H+KQ}
\]

remplace la variation d’une pure gauge tangent par la bonne gauge variation et annule ce canal horizontal restreint.

`REFUTED` : `3/340` seul est un Layer-II no-go physique.

### DeWitt anchor

Les théorèmes DeWitt pointwise/inversion restent valides dans leur sous-classe. Mais la condition

\[
DF\,\mathbb G\,DF^\dagger=-\lambda\mathbb G_-
\]

est nécessaire seulement si l’on impose en plus un **autonomous minus ADM kinetic law** avec anti-cotangent momentum et sans FP gauge-return.

`REFUTED` : DeWitt isometry/conformal-anchor est une condition universelle de toute completion one-parent full-FP.

### Intrinsic matter HDA

Pour des readouts physiques configuration-only et deux matières canoniquement indépendantes, l’intrinsic own-metric matter HDA est perturbativement exact. Son `{H_1,H_1}` second-order est `delta_0`-exact modulo spatial Diff, et les cross-sheet matter brackets réduits sont nuls.

`PROVED_HERE` dans la classe déclarée.

---

## 8. Premier parent deformation cocycle explicite

Sur le regular FP patch, prendre le physical projector

\[
H=I-RQ
\]

et le first minus readout deformation

\[
\boxed{f_1=-2H(q-\bar q).}
\]

Alors

\[
Dq_-^{(\epsilon)}=I-2\epsilon H+O(\epsilon^2),
\]

et à `epsilon=1`,

\[
\boxed{Dq_- = \Gamma=I-2H=2RQ-I.}
\]

Le first descriptor correction est

\[
\boxed{\phi_1(N,0)=\bigl(\ell_1N+T X_N\ell_1,\;N d_1^{ij}\partial_jT\bigr),}
\]

avec

\[
\boxed{d_1^{ij}=2\ell_1q^{ij}-q^{ik}(f_1)_{kl}q^{lj}.}
\]

Le first scalar/matter deformation est

\[
\boxed{C_1[u]=\langle D_q\widehat C_-^m[u],f_1\rangle+\widehat C_-^m[\phi_1u].}
\]

Sur le hard-TT canonical KG benchmark, sa metric-response part devient explicitement

\[
\boxed{C_{1,-}^{metric}[N]=\int N\,\chi^{ij}\partial_i\phi_-\partial_j\phi_-\,d^3x}
\]

avec `chi=H(q-qbar)` traceless, plus le FP momentum-constraint piece

\[
\boxed{D_-^m[2N\chi^{ij}\partial_jT_0],\qquad T_0=-\tfrac12\Delta^{-1}p.}
\]

Sous les regular-FP, spatial-covariance et oriented-reference assumptions déclarées, le linearized descriptor/HDA deformation satisfait

\[
\boxed{\delta_0C_1=0}
\]

modulo parent spatial/structure-function representative.

Status : `PROVED_HERE` dans cette classe locale. Ce PASS reste nécessaire mais n’est pas à lui seul un fort sélecteur, voir section suivante.

---

## 9. Unrestricted local closure is formally too flexible

Dans le modèle local régulier abélianisé

\[
C_A^{(0)}=P_A,
\]

une deformation

\[
C_A=P_A+h_A(T,Q,P)
\]

ferme si

\[
\boxed{\partial_Ah_B-\partial_Bh_A=\{h_A,h_B\}_{phys}.}
\]

`PROVED_HERE`.

Pour un first-order slice coefficient `h_A^(1)` indépendant de `T`, le second-order source est

\[
F_{AB}^{(2)}=\{h_A^{(1)},h_B^{(1)}\}_{phys}
\]

et possède le repair local explicite

\[
\boxed{h_A^{(2)}=\tfrac12T^B F_{BA}^{(2)}.}
\]

`PROVED_HERE` dans le modèle finite-dimensional regular Abelianized ; l’extrapolation field-theory globale n’est pas revendiquée.

Avec le Poincare homotopy + Jacobi/Bianchi, la fermeture formelle non restreinte est localement récursive sous les hypothèses usuelles.

Verdict :

\[
\boxed{\texttt{REFUTED: unrestricted local first-class closure alone is a predictive selector}.}
\]

---

## 10. FRONTIÈRE P0 ACTUELLE : geometric relative cohomology

Définir `C_geom` comme la classe des corrections provenant uniquement de :

- Taylor jets de `g_\pm[z]` ;
- FP-equivariant off-slice extension ;
- geometric descriptor pull-over `Phi` ;
- existing parent gravitational variables ;
- two own-sheet minimally coupled matter sectors ;
- no extra canonical pair.

Le vrai second-order test est

\[
\boxed{\delta_0C_2=-\frac12[C_1,C_1]_{def}}
\]

**avec `C_2 in C_geom`**, pas avec un contre-terme clock-dependent arbitraire.

Le quotient pertinent est

\[
\boxed{[S_2]_{geom}=S_2\mod\delta_0(C_{geom}^{(2)}).}
\]

Un unrestricted homotopy repair peut toujours exister localement sans correspondre à un Born–Janus geometry. Le test discriminant est donc :

\[
\boxed{C_2^{hom}\stackrel{?}{\sim}C_2^{geom}}
\]

modulo vertical/spatial constraints et allowed field redefinitions.

### Falsificateur décisif actuel

Trouver source-rich compact-support data telles que

\[
\boxed{S_2\notin\delta_0(C_{geom}^{(2)})}
\]

alors que l’unrestricted homotopy repair existe. Cela serait un vrai **Layer-II no-go relatif** pour l’architecture one-parent pseudodifférential/full-FP.

### Si le test passe

Construire explicitement `C_2^{geom}`, puis vérifier : constraint rank/DOF, reduced Hamiltonian boundedness, classical stability, et seulement ensuite QFT/unitarity/soft-graviton.

---

## 11. Formal verification

Lean actuel :

- `ConstrainedVariation.lean`
- `TTKinetic.lean`
- `GaugeGradingWitness.lean`
- `FlatBianchiKernel.lean`
- `GaugeConnectionReflection.lean`

Le coeur abstrait gauge-reflection/source-difference est kernel-checked. Les résultats FP, mixed second fundamental form, pointwise DeWitt, explicit `C_1` et relative-cohomology sont pour l’instant human `PROVED_HERE`, pas Lean-checked.

---

## 12. Discipline de suite

Ne pas promouvoir :

- le Layer-I scalar `mu>3/2` en invariant du deck ;
- la DeWitt strong-anchor subclass en condition universelle ;
- un unrestricted FP-clock homotopy repair en completion physique ;
- un descriptor PASS en full Hamiltonian closure ;
- un forced/common TT ou scalar correction en nouvelle donnée canonique.

La prochaine passe de recherche doit travailler sur le **second-order geometric relative class** de l’explicit `C_1`, pas rouvrir les routes finite-jet ou two-EH déjà fermées.
