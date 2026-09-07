# Architecture canonique candidate

**Mise à jour : 2026-09-07**

## 1. Principe fondamental

La completion candidate conserve :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux métriques physiques sont reconstruites depuis le même état :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières indépendantes restent minimales dans leurs propres métriques :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient du tangent des readouts sur le **quotient physique** :

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys},}
\]

et non d'un second kinetic spin-2 négatif.

Les cross-sources viennent exclusivement par chain rule :

\[
\boxed{(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_- .}
\]

Architecture globale : `CONJECTURE`.

---

## 2. Distinction stricte avec Janus publié

### 2015

La bivariation anti-diagonale est `SOURCE_JANUS`. Interprétée comme vraie restriction holonome, elle donne une seule équation projetée :

\[
\boxed{E_+ +DF^\dagger E_-=0.}
\]

`PROVED_HERE` pour cette chain rule.

### 2024 EPJC

Le papier 2024 varie deux métriques indépendamment et contient deux termes Einstein–Hilbert ; il choisit `kappa=-1` pour les lois newtoniennes visées.

`SOURCE_JANUS`.

Donc :

\[
\boxed{\text{published 2024 architecture}\neq\text{our one-parent completion}.}
\]

Aucun mécanisme Hamiltonien audité dans la source ne supprime explicitement une seconde direction TT indépendante.

---

## 3. Deux couches conceptuelles

### Layer I — reduced/fibered physical geometry

Le sheet map agit sur les physical/reduced data. Les hard, scalar cosmological, Coulomb/soft et boundary blocks ne portent pas nécessairement le même caractère simple. La structure globale est probablement stratified/fibered.

Existence globale : `CONJECTURE`.

### Layer II — parent gauge/Hamiltonian lift

Chercher une seule structure Diff/Lorentz/HDA parentale dont la réduction redonne Layer I, avec source chain-rule et sans seconde paire spin-2.

C'est la frontière P0.

---

## 4. Gauge-even / physical-odd splitting

Sur un regular gauge patch, définir le full FP operator

\[
\mathcal M^\alpha{}_A=\{\chi^\alpha,C_A\}
\]

et

\[
Q=\mathcal M^{-1}D\chi,
\qquad
H=I-RQ.
\]

Alors

\[
QR=I,\qquad HR=0.
\]

Le linear physical reflection est

\[
\boxed{\Gamma=I-2H=2RQ-I.}
\]

Il fixe les directions de jauge et renverse les tangents physiques horizontaux.

Le coeur abstrait gauge-reflection/source-difference est `PROVED_HERE` et partiellement Lean kernel-checked.

---

## 5. Pourquoi la nonlocalité spatiale est requise

Le regular finite-jet same-slice route est fermée : continuité régulière au voisinage `k=0`, one-Diff gauge-even requirement et exact TT oddness sont incompatibles.

\[
\boxed{\texttt{REFUTED: regular finite-jet same-slice one-ADM exact gauge-even/TT-odd readout}.}
\]

La sortie minimale est donc un slice projector elliptique/pseudodifférentiel. La dépendance en momenta **physique horizontale** est fortement contrainte par les mixed-source brackets ; la dépendance en momenta survivante doit rester verticale dans le FP/normal pull-over.

---

## 6. Physical slice readout et full FP extension

Le physical spatial readout est défini sur la slice réduite/gauge-fixed, idéalement configuration-only en reduced Darboux coordinates.

Sa first-order equivariant extension est

\[
\boxed{D\mathscr E=DF_S H+KQ.}
\]

Ainsi, pour une pure gauge tangent `R[epsilon]`,

\[
\boxed{D\mathscr E[R[\epsilon]]=K[\epsilon].}
\]

`PROVED_HERE` sur le regular local patch.

Le nonlocal slice Jacobian n'agit donc pas directement sur les directions verticales ; les frozen-extension commutators ne doivent pas être confondus avec un physical horizontal defect.

---

## 7. Full FP normal coordinate et descriptor map

Définir

\[
Y^A=(\mathcal M^{-1})^A{}_{\alpha}\chi^\alpha.
\]

Sur la normalized slice :

\[
\boxed{Y|_S=0,\qquad \{Y^A,C[\epsilon]\}|_S=\epsilon^A.}
\]

Le scalar component `T=Y^0` est le full coupled normal FP clock.

Le correct objet de reconstruction est donc

\[
\boxed{(g_-[z],\Phi_{-,z}),}
\]

pas `g_-` seul.

Pour un pure-normal descriptor, la structure locale est

\[
\Phi(N,0)=
\left(
\lambda N+T\mathcal L_\lambda[N],
N\mathcal D_a^{ij}\partial_jT
\right),
\]

avec

\[
\mathcal D_a^{ij}=\lambda^2q_-^{ij}-q_+^{ij}.
\]

Sur la slice, le lapse et shift reactions réparent exactement le normal-normal descriptor/HDA mismatch.

`PROVED_HERE` au niveau descriptor sur la normalized gauge slice.

---

## 8. Deck straightening et metric embedding

Le deck abstrait peut être localement straightened près d'un fixed point :

\[
\boxed{JX=-X}
\]

(`KNOWN_THEOREM` en dimension finie ; usage field-theory local seulement).

La nonlinéarité est portée par l'embedding métrique :

\[
\boxed{g_\pm=\mathcal E(\pm X).}
\]

Avec

\[
\mathcal E(X)=\bar g+LX+\frac12\mathcal B_2(X,X)+\frac16\mathcal B_3(X,X,X)+\cdots,
\]

les jets pairs produisent le common sector et les impairs le relative sector.

Source parity by chain rule : différence / somme / différence / ...

`PROVED_HERE` perturbativement.

---

## 9. Second fundamental form et mixed TT–scalar block

Le normal second jet du readout est fixé par le nonlinear constraint/gauge manifold :

\[
\boxed{P_N\mathcal B_2(X,Y)=-A_N^{-1}P_{RanA}F_{gg}^{(2)}[LX,LY].}
\]

Sur un flat time-symmetric nonparallel TT–scalar benchmark :

\[
R_{TS}^{(2)}
=-\Psi_\ell[T_{AB}\ell_A\ell_B]
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
 e^{i(k\hat z+\ell)\cdot x}.
\]

Donc

\[
\boxed{\mathcal B_2^{TT,S,N}\neq0}
\]

génériquement.

Le common correction est elliptique/pseudodifférentiel order zero, sans nouvelle homogeneous scalar pair lorsque boundary/zero mode est fixé.

`PROVED_HERE` sur le benchmark.

`REFUTED` : universal block-diagonal `B_2^{TT,S}=0`.

---

## 10. DeWitt anchor : sous-classe seulement

L'anti-cotangent lift d'une configuration involution reste un valid reduced anti-symplectic construction.

Mais l'équation

\[
DF\,\mathbb G\,DF^\dagger=-\lambda\mathbb G_-
\]

est nécessaire seulement si l'on impose en plus une **autonomous minus ADM kinetic law** avec anti-cotangent momentum et sans FP gauge-return.

`REFUTED` : cette DeWitt anchor condition est universellement nécessaire à toute completion one-parent full-FP.

Les pointwise DeWitt inversion/rigidity theorems restent valides dans leur strong-anchor subclass.

---

## 11. Intrinsic matter HDA

Chaque own-sheet minimally coupled canonical matter sector satisfait son exact own-metric HDA.

Pour physical readouts configuration-only en reduced coordinates, les cross-sheet reduced matter brackets sont nuls par canonical independence et absence de physical `P` dependence.

Le second-order intrinsic matter source `{H_1,H_1}` est `delta_0`-exact modulo spatial Diff : il est le Taylor coefficient de l'exact own-metric HDA.

`PROVED_HERE` dans la classe déclarée.

Donc l'intrinsic matter algebra n'est pas le Layer-II obstruction recherché.

---

## 12. Premier parent deformation cocycle explicite

Prendre

\[
\boxed{f_1=-2H(q-\bar q).}
\]

Alors à `epsilon=1`, le tangent du minus spatial readout est

\[
\boxed{Dq_- =\Gamma=I-2H.}
\]

Le first descriptor correction est

\[
\boxed{\phi_1(N,0)=\bigl(\ell_1N+T X_N\ell_1,\;N d_1^{ij}\partial_jT\bigr),}
\]

avec

\[
\boxed{d_1^{ij}=2\ell_1q^{ij}-q^{ik}(f_1)_{kl}q^{lj}.}
\]

Le explicit first constraint deformation est

\[
\boxed{C_1[u]=\langle D_q\widehat C_-^m[u],f_1\rangle+\widehat C_-^m[\phi_1u].}
\]

Sur le local regular FP patch, normal-normal, spatial-normal et spatial-spatial first deformation equations close sous les assumptions déclarées :

\[
\boxed{\delta_0C_1=0}
\]

modulo parent spatial/structure-function representative.

`PROVED_HERE` dans cette classe locale.

C'est le first explicit parent deformation cocycle du projet.

---

## 13. Pourquoi unrestricted closure ne suffit pas

Dans un regular finite-dimensional Abelianized model,

\[
C_A^{(0)}=P_A,
\qquad
C_A=P_A+h_A(T,Q,P),
\]

first-class flatness est

\[
\boxed{\partial_Ah_B-\partial_Bh_A=\{h_A,h_B\}_{phys}.}
\]

Pour `h^(1)` T-independent, le second-order source

\[
F_{AB}^{(2)}=\{h_A^{(1)},h_B^{(1)}\}_{phys}
\]

admet le repair local

\[
\boxed{h_A^{(2)}=\frac12T^B F_{BA}^{(2)}.}
\]

`PROVED_HERE` dans le finite-dimensional Abelianized model.

Poincare homotopy + Hamiltonian Jacobi/Bianchi donnent une formal recursive repair sous les regularity assumptions.

Donc :

\[
\boxed{\texttt{REFUTED: unrestricted local first-class closure alone is a predictive selector}.}
\]

Cela ne prouve pas une full field-theory completion ; cela montre que le critère est trop faible si l'on autorise arbitrary clock-dependent counterterms.

---

## 14. Geometric relative deformation class

Définir la classe admissible `C_geom` :

- metric readout Taylor jets ;
- full FP-equivariant extension ;
- geometric descriptor pull-over ;
- existing parent gravitational variables ;
- two own-sheet minimally coupled matters ;
- no extra canonical pair.

Le second-order equation est

\[
\boxed{\delta_0C_2=-\frac12[C_1,C_1]_{def}.}
\]

Le vrai obstruction class est

\[
\boxed{[S_2]_{geom}=S_2\mod\delta_0(C_{geom}^{(2)}).}
\]

Un unrestricted homotopy repair n'est acceptable que s'il appartient réellement à cette classe géométrique.

### Minimal geometric `C_2` ansatz

\[
\begin{aligned}
C_2^{geom}[u]
={}&\frac12\langle D_q^2\widehat C_-^m[u][f_1,f_1]\rangle
+\langle D_q\widehat C_-^m[u],f_2\rangle\\
&+\langle D_q\widehat C_-^m[\phi_1u],f_1\rangle
+\widehat C_-^m[\phi_2u]
+C_{2,G/FP}^{geom}[u].
\end{aligned}
\]

`CONJECTURE` as the minimal second-order completion class.

---

## 15. Current P0 falsifier

Calculer explicitement

\[
\boxed{S_2=-\frac12[C_1,C_1]_{def}}
\]

sur un source-rich nonparallel TT–scalar benchmark.

Construire :

1. l'unrestricted local homotopy repair `C_2^{hom}` ;
2. le geometric candidate space `C_2^{geom}` à partir de `f_2`, `phi_2`, chain-rule matter terms et allowed gravity/FP pieces.

Puis tester

\[
\boxed{C_2^{hom}\stackrel{?}{\sim}C_2^{geom}}
\]

modulo vertical/spatial constraints et admissible field redefinitions.

Un compact-support witness avec

\[
\boxed{S_2\notin\delta_0(C_{geom}^{(2)})}
\]

est le Layer-II no-go décisif actuel.

Un explicit geometric `C_2` qui résout l'équation serait au contraire la première genuine second-order parent-scalar construction.

---

## 16. Historical source laws and strong-field benchmarks

Les dust/radiation `V,W`, Kerr charge grading et autres formules publiées restent `SOURCE_JANUS` lorsqu'elles proviennent des sources primaires. Elles sont des benchmarks, pas des identities imposées a priori à la one-parent completion.

Le JSG grading reste :

\[
\boxed{P^\mu\ \text{odd sous PT},\qquad J^{\mu\nu}\ \text{even}.}
\]

---

## 17. Formal verification

Lean kernel-checked structural subclaims actuels :

- constrained variation chain rule ;
- TT kinetic sign/rank-one algebraic witnesses ;
- gauge-grading witness ;
- flat Bianchi nonuniqueness witness ;
- gauge connection reflection/source-difference theorem.

Les full FP, mixed second fundamental form, explicit `C_1` et relative-cohomology results restent human `PROVED_HERE`.

---

## 18. QFT

Paused until the geometric relative classical constraint problem is resolved. Aucun PASS classique réduit n'est promu en conclusion sur vacuum stability, unitarity ou soft-graviton consistency.
