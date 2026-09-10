# STATUS — Born–Janus

**Date canonique : 2026-09-10**

## État en une phrase

La piste survivante reste : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la slice réduite, reconstruction normale/extrinsic-curvature/charges via le même couple canonique, embedding/localizers/compatibility auxiliaires à zéro DOF**. La HDA locale passe jusqu’à `O_2` dans la classe déclarée ; Newtonien full-FP, Kerr/JSG, leading spin, ADM→Holst, stationary Poincare boundary et maintenant le **mixed odd-mass/even-spin compatibility block** passent sans second graviton ni seconde connexion cinétique. La nouvelle frontière locale P0 est le **full parent scalar/HDA coefficient à `O_3`**. La frontière globale la plus discriminante reste **BMS/Wald–Zoupas/soft/corner/radiative flux**.

---

## 1. Discipline de statut

- `SOURCE_JANUS` : assertions effectivement présentes dans Petit/Souriau/Janus/JSG.
- `PROVED_HERE` : dérivations établies dans ce projet sous hypothèses explicites.
- `KNOWN_THEOREM` : résultats standards externes utilisés comme briques.
- `NUMERICAL_EVIDENCE` : uniquement évidence numérique.
- `CONJECTURE` : complétion possible mais non démontrée.
- `REFUTED` : route fermée dans la classe explicitement testée.

Ne jamais appeler « Janus publié » les reconstructions inventées ici.

---

## 2. Architecture one-parent survivante

Un seul état gravitationnel fondamental

\[
z\in\mathcal P_{grav},
\]

avec deux readouts

\[
g_+[z],\qquad g_-[z],
\]

et deux matières indépendantes

\[
S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Le signe Janus linéaire vient du tangent des readouts sur le quotient physique,

\[
Dg_-|_{phys}=-Dg_+|_{phys},
\]

alors que les directions verticales parentales sont co-transportées avec le même signe de Diff.

Les cross-sources viennent par chain rule :

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

`PROVED_HERE` pour la structure variationnelle graph-master ; full 4D all-orders architecture `CONJECTURE`.

---

## 3. Parent constraint embedding ≠ physical readout

Il faut distinguer

\[
\iota:\mathcal P_{red}\to\mathcal C_{parent}
\]

et

\[
r_\sigma:\mathcal C_{parent}\to\mathrm{Met},
\qquad
\mathscr E_\sigma=r_\sigma\circ\iota.
\]

Les contraintes parentales fixent le second jet de `iota`, pas automatiquement le Hessien intrinsèque de `r_sigma`.

Donc

\[
A B_2=-J_2
\]

n’est pas un sélecteur universel du physical readout Hessian. `PROVED_HERE`; ancienne universalisation `REFUTED`.

---

## 4. Dynamic soldering : existence sans unicité

Pour

\[
g_-=s^Tg_+^{-1}s
\]

sur une direction odd,

\[
g_+=G+\epsilon H+\frac{\epsilon^2}{2}B+\cdots,
\qquad
s=G+\frac{\epsilon^2}{2}S+\cdots,
\]

on trouve

\[
\boxed{B=HG^{-1}H+S.}
\]

L’involutivité ne fixe pas `S`. Le midpoint/soldering dynamique est une donnée de reconstruction, pas une nouvelle paire canonique.

---

## 5. Local HDA jusqu’à `O_2`

Sous : regular nonzero-mode FP patch, une paire ADM/Holst, physical spatial readouts configuration-only en reduced Darboux coordinates, deux KG canoniques indépendants, même parent descriptor pull-over, zero/boundary prescription fixée, pas de direct cross-matter density,

\[
\boxed{\mathcal O_2^{ref}=0}
\]

modulo Gauss/Diff et le representative de structure-function.

Donc

\[
\{C_{loc}[N],C_{loc}[M]\}_D
=D_{loc}[\beta(N,M)]+O(\varepsilon^3).
\]

`PROVED_HERE` dans cette classe. Le rang gravitationnel reste celui de GR : deux configuration DOF par point à l’ordre testé.

---

## 6. Physical spatial readout configuration-only reste la ligne préférée

Une genuine horizontal dependence

\[
q_\sigma=q_\sigma(Q,P)
\]

peut produire des kernels mixtes `T_+T_-` non absorbables dans la classe additive minimale testée.

Les benchmarks Kerr/JSG montrent qu’on n’a pas besoin de ce canal pour le spin. On conserve donc préférentiellement

\[
\boxed{q_\sigma=q_\sigma(Q)}
\]

sur la physical slice, avec momentum dependence confinée au normal/descriptor/reconstructed `K_sigma` et aux asymptotic charges.

---

## 7. Newtonien full-FP

Au fond Minkowski, l’involution full-FP fixe les directions de jauge et renverse les horizontales physiques. Pour stress conservés,

\[
\Gamma^\dagger T=-T.
\]

Ainsi

\[
T_{eff}=T_+-T_-,
\qquad
\Delta\Phi=4\pi G(\rho_+-\rho_-),
\]

avec attraction like-like et répulsion unlike via les géodésiques own-sheet.

`PROVED_HERE` au linéaire.

---

## 8. Kerr/JSG : charge grading ≠ local tangent grading uniforme

Exact Kerr benchmark :

\[
(M,a)\mapsto(-M,-a),
\qquad
J=Ma\mapsto J.
\]

Une charge even satisfait

\[
dJ\circ\Gamma=dJ.
\]

Sur la sous-variété exacte `(M,a)`, `dJ=0` à Minkowski ; sur le full ADM phase space, `dJ_ADM!=0` sur les spin modes. Cela impose un full-phase-space even tangent dans le même couple canonique, pas un second graviton.

`PROVED_HERE` sous identification lisse JSG/ADM.

---

## 9. Base PT + anti-cotangent = grading JSG au niveau ADM linéaire

Le unfolded first jet est

\[
h^D_{ij}(x)=-h_{ij}(-x),
\qquad
p_D^{ij}(x)=+p^{ij}(-x).
\]

Les charges ADM donnent

\[
\boxed{(E,P_i,J_i,K_i)_-=(-E,-P_i,+J_i,+K_i)_+.}
\]

Donc `P^mu` odd et `J^{mu nu}` even comme dans le JSG (`SOURCE_JANUS`).

`REFUTED` : `J` even force `D_Pq_-!=0`.

---

## 10. Leading Kerr spin : une seule paire

Dans une common stationary exterior section,

\[
\beta_i^J=2G\frac{(\mathbf J\times\mathbf x)_i}{r^3},
\]

\[
K^+_{ij}
=\frac{3G}{r^3}
[n_i(\mathbf J\times\mathbf n)_j+n_j(\mathbf J\times\mathbf n)_i].
\]

Il est tracefree/divergence-free pour `r>0` et son ADM angular momentum vaut `J`.

Avec

\[
N_-=-N_+,
\qquad
\beta_-^J=\beta_+^J,
\]

\[
K_-^{own}=-K_+^{own},
\qquad
p_-^{par}=+p_+^{par}
\]

au leading pure-spin order.

`PROVED_HERE`.

---

## 11. Holst normal reflection / one Gauss

Sur le torsion-reduced Holst phase space,

\[
A=\Gamma[E]+\gamma K,
\]

et

\[
\mathcal R_n:(E,K)\mapsto(E,-K),
\qquad
A\mapsto2\Gamma[E]-A.
\]

Modulo le standard fixed-boundary `E delta Gamma` term,

\[
\mathcal R_n^*\Omega_H=-\Omega_H,
\qquad
\mathcal R_n^2=I.
\]

Constraint zero-set :

\[
G_i\mapsto-G_i,
\qquad
D_a\mapsto-D_a,
\qquad
C\mapsto C.
\]

Pour une common metric/coframe spin channel, `n->-n`, `K->-K`, mais la même spacetime Lorentz connection `omega` suffit. Donc leading Kerr spin ne demande ni second `omega` ni second Lorentz group.

`PROVED_HERE`.

---

## 12. Generic non-common readout connection

Quand

\[
e_-^I=M^I{}_Je^J
\]

avec `M(x)` non-Lorentz variable, aucune connexion torsion-free universellement algébrique en `(e,omega,M)` sans `dM` n’existe.

La route survivante est

\[
S_{comp}=\int B_I\wedge(de_-^I+\varpi_-^I{}_J\wedge e_-^J),
\]

sans `R[varpi_-)`.

---

## 13. Nouveau résultat : mixed odd-mass / even-spin compatibility PASS

Prendre une famille locale régulière

\[
\boxed{
e_\sigma(M,J)=\bar e+\sigma M u+Jv+\sigma MJw+O(M^2,J^2).}
\]

La connexion torsion-free naturelle satisfait

\[
\boxed{
\varpi_\sigma
=\bar\omega
+\sigma M D\omega[u]
+J D\omega[v]
+\sigma MJ\bigl(D\omega[w]+D^2\omega[u,v]\bigr)
+\cdots .}
\]

Donc le mixed local `MJ` connection coefficient est odd dans cette section, bien que la charge `J_ADM` reste even.

Pour connection-blind matter (notamment KG), les equations du compatibility block donnent exactement

\[
T_-^I=0,
\qquad
 e_{-[J}\wedge B_{I]}=0.
\]

Sur un coframe nondegenerate, le map algebraic `L_e` est invertible ; donc

\[
\boxed{B=0,\qquad \varpi_-=\omega[e_-].}
\]

Par suite,

\[
\boxed{
S_{comp}^{red}=0,
\qquad
iota^*\Theta_{comp}=0,
\qquad
iota^*\Omega_{comp}=0.}
\]

La contribution reduced du compatibility block à Gauss/Diff/scalar est nulle. Avec le localizer régulier, `lambda=0` implique encore `B=0`. Le rang second-class reste stable pour sufficiently small `MJ` tant que l’elliptic/algebraic gap reste ouvert.

`PROVED_HERE` sous : nondegenerate `e_-`, no direct matter spin current to `varpi_-`, no `R[varpi_-)`, regular graph/localizer, no independent boundary `B` edge mode.

Ce résultat est en fait perturbatively all-order sous ces hypothèses.

### Refutations nouvelles

\[
\boxed{\texttt{REFUTED: }e_-\neq e_+\texttt{ force une seconde kinetic Lorentz connection}.}
\]

\[
\boxed{\texttt{REFUTED: le mixed Cartan compatibility block est le KG P0 restant}.}
\]

\[
\boxed{\texttt{REFUTED: }p_-^{par}=+p_+^{par}\texttt{ pointwise à tous les mixed mass-spin orders}.}
\]

Le leading pure-spin sign reste vrai ; les subleading local fields peuvent changer de grading sans changer la charge intégrée.

Checkpoint : `research/derivations/2026-09-10_mixed_MJ_Cartan_compatibility_22_iteration_pass.md`.

---

## 14. Stationary ADM/Holst Poincare boundary PASS

Pour centered stationary Kerr :

- `E_ADM` ne voit que le `1/r` spatial metric coefficient ;
- `J_ADM` voit le `1/r^3` spin momentum coefficient ;
- une correction `MJ/r^4` donne zero finite new angular-momentum charge.

Donc

\[
E_-=-E_+,
\qquad
J_-=+J_+.
\]

Sous standard RT/Holst asymptotics, les Poincare charges Holst coïncident avec ADM et le grading finite Poincare est compatible avec l’automorphism

\[
\alpha(P_\mu)=-P_\mu,
\qquad
\alpha(J_{\mu\nu})=+J_{\mu\nu}.
\]

`PROVED_HERE` pour le benchmark et l’algèbre ; standard ADM/Holst asymptotic framework `KNOWN_THEOREM`.

Checkpoint : `research/derivations/2026-09-10_ADM_Holst_boundary_Poincare_Kerr_charge_pass.md`.

---

## 15. Source-target embedding / York-CMC

Embedding variables `X^mu,P_mu` forment un section/Stueckelberg sector à zéro DOF avec

\[
J_\mu=P_\mu-K_\mu
\]

first-class via Maurer-Cartan. Le relative York-CMC localizer a un principal FP symbol elliptique sur le nonzero-mode/fixed-boundary patch.

Le leading Kerr `Ma=J` common coefficient ne force pas de relative compensator : `y_Ma=0`.

---

## 16. Stabilité / hyperbolicité

Le TT effectif garde le principal symbol GR,

\[
A_{eff}=A_{GR}+\Psi^0.
\]

Smooth localized weak KG/scalar backgrounds ne forcent pas de thresholdless TT instability dans les canaux testés. Le reduced Cauchy principal symbol se factorise en un bloc gravitationnel parent et deux own-sheet KG blocks sous common-time nondegeneracy + elliptic gap.

`OPEN` : strong-source/global behavior et strict support causality after nonlocal constraint elimination.

---

## 17. FRONTIÈRES ACTUELLES

### P0 local

\[
\boxed{\text{full geometric parent scalar/HDA coefficient at }O_3.}
\]

Il faut assembler explicitement : parent cubic gravity, readout jets, full-FP/descriptor jets, matter Taylor terms, embedding/localizer reactions et vérifier le residual modulo Gauss/Diff/vertical constraints sans nouvelle paire canonique.

Hard falsifier : un source-rich compact-support witness donnant un residual non absorbable dans la classe géométrique admissible.

### P0/P1 boundary-global

\[
\boxed{\text{BMS / Wald-Zoupas / hard-soft-Coulomb / corner / flux grading}.}
\]

Le project a déjà établi qu’un character symplectic uniforme hard+soft échoue. Il faut maintenant tester une implementation stratified/source-target/oriented plutôt qu’uniforme.

### P1 matter

Dirac/spin-current matter, car `delta S_m/delta varpi_- !=0` et l’exact `B=0` theorem KG ne s’applique plus tel quel.

---

## 18. OPEN majeurs

- complete `O_3` parent scalar/HDA closure ;
- intrinsic nonlinear readout selector / dynamic soldering `S` ;
- exact nonlinear source-target Cartan/Holst 4-form ;
- Dirac spin-current compatibility ;
- BMS/Wald-Zoupas soft/corner/radiative flux ;
- nonlinear boost/center-of-mass charge ;
- NUT/dual/torsion boundary sectors ;
- global source-foliation/Gribov/caustics ;
- strong-field Kerr/readout invertibility ;
- nonlinear boundedness ;
- QFT vacuum/unitarity/soft-graviton/microcausality.

---

## 19. Derniers checkpoints

- `3f4f3c52875b263c098029e684058bdeb99c0767` — Holst normal reflection / single-Gauss leading Kerr spin PASS.
- `a947c51ce9151113a43b684ba25c06ca7a89ba99` — stationary ADM/Holst Poincare Kerr boundary PASS.
- `e4d54ccea0a4daa25ee9d38422ecbcc93a8345bc` — mixed `MJ` Cartan compatibility 22-iteration PASS.
- `93801ae02a09dc7ab079fff3d172e1f5a94f63b1` — claim/no-go/derivation delta for mixed `MJ` pass.
- `93c03b1c851d3ce0b631b05e6b4b96f40b917405` — open-questions frontier moved to `O_3`.
