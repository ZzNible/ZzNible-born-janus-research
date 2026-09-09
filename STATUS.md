# STATUS — Born–Janus

**Date canonique : 2026-09-09**

## État en une phrase

La piste survivante est : **un seul phase space gravitationnel Cartan/Holst / deux readouts physiques `g_±[z]` / deux matières own-sheet indépendantes / une seule Diff-Lorentz parentale / readout réduit elliptique `Psi^0` / localisation canonique locale par auxiliaires second-class à zéro DOF / embedding Stueckelberg source--target à zéro DOF**. La HDA locale de la classe configuration-only testée passe jusqu'à `O_2`, le principal TT reste celui de GR, la stabilité faible-source et l'hyperbolicité réduite passent, et le clock canonique est désormais compris comme **coordonnée de section/embedding**, non comme scalaire spacetime ordinaire. La frontière P0 est maintenant la construction d'un **vrai 4-form source--target Cartan/Holst + localizer + matter** dont le Legendre--Dirac redonne exactement le parent canonique déjà validé.

---

## 1. Discipline de statut

- `SOURCE_JANUS` : métriques conjuguées/deux géodésiques/lois de source croisées/grading JSG appartiennent au corpus Petit--Souriau--Janus selon les sources primaires.
- `PROVED_HERE` : l'architecture one-parent, les projecteurs FP/York, les localizers second-class et l'embedding Stueckelberg ci-dessous sont nos constructions, pas Janus publié.
- `CONJECTURE` : l'existence d'une action 4D locale all-orders réalisant toute l'architecture reste ouverte.

---

## 2. Architecture one-parent survivante

Un seul état gravitationnel fondamental

\[
z\in\mathcal P_{grav},
\]

avec deux readouts

\[
g_+[z],\qquad g_-[z]
\]

et deux matières minimales indépendantes

\[
S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Le signe Janus linéaire vient du tangent physique

\[
Dg_-|_{phys}=-Dg_+|_{phys},
\]

alors que les directions de jauge parentales gardent le même signe.

Les cross-sources viennent uniquement par chain rule

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

Pas de deuxième EH ni de deuxième paire TT indépendante.

---

## 3. Readout réduit et nonlocalité elliptique

Le finite-jet direct same-slice est `REFUTED` dans la classe régulière : on ne peut pas être simultanément `+1` sur les directions de jauge et `-1` sur le TT physique avec un symbole polynomial régulier.

Le linear reflection correct est

\[
\Gamma=I-2H=-I+2R\mathcal M^{-1}D\chi.
\]

La nonlocalité `Psi^0` est donc une nonlocalité de réduction/gauge projection.

Elle peut être localisée par auxiliaires

\[
p_a\approx0,\qquad \Theta_a=\mathcal L a-\mathcal S\approx0,
\]

avec `mathcal L` elliptique/inversible sur le patch nonzero-mode/fixed-boundary. Le pair est second-class et ajoute zéro DOF.

`PROVED_HERE`.

---

## 4. Une scalar constraint parentale locale jusqu'à `O_2`

Sous les hypothèses déjà déclarées : regular FP patch, une seule paire ADM/Holst, physical readouts configuration-only sur la slice réduite, deux KG canoniques indépendants, même parent descriptor pull-over, zero/boundary prescription fixée, pas de direct cross-matter density,

\[
\mathcal O_2^{ref}=0.
\]

Après localisation,

\[
\{C_{loc}[N],C_{loc}[M]\}_D
=D_{loc}[\beta(N,M)]+O(\varepsilon^3).
\]

`PROVED_HERE` dans cette classe.

Le rang gravitationnel local reste celui de GR : deux configuration DOF par point à l'ordre testé.

---

## 5. Stabilité / hyperbolicité

Le TT effectif satisfait

\[
A_{eff}=A_{GR}+V_{eff},\qquad V_{eff}\in\Psi^0,
\]

donc le principal symbole TT est inchangé.

Pour sources smooth/localized/faibles sur le patch coercif, aucun channel KG ou scalar-gravity testé ne force une instabilité thresholdless.

Le principal symbol réduit factorise en un bloc gravitationnel parent et deux blocs KG own-sheet. Le problème de Cauchy réduit est localement bien posé sous common-time nondegeneracy et elliptic gap.

`OPEN` : strict finite-support causality après élimination des contraintes, strong-source/global behavior.

---

## 6. Clock : trichotomie corrigée

### Regular ordinary scalar

Un nouveau scalar pair régulier ajoute un DOF physique.

`REFUTED` : Diff covariance seule ne rend pas automatiquement un clock scalaire non physique.

### Second-class scalar

Zéro DOF possible, mais cela impose une relation de foliation : ce n'est pas une liberté d'observateur.

### Canonical embedding clock

Le bon clock est une coordonnée de section/embedding ajoutée comme paire triviale puis transportée canoniquement :

\[
J_T=P_T-K_T.
\]

La Maurer--Cartan identity rend `J_T` first-class localement et l'extension ajoute zéro DOF.

`PROVED_HERE`.

---

## 7. Nouveau no-go : same-base scalar

Si `T(x)` est un scalaire spacetime ordinaire sous la Diff parentale et si l'observer transformation est

\[
\delta T=\alpha,
\qquad
\delta Z=\mathcal L_{\xi_\alpha}Z,
\qquad
\xi_\alpha(T)=\alpha,
\]

alors cette transformation est exactement une parent Diff field-dependent.

Donc elle n'apporte aucun nouveau rang de jauge/Noether.

\[
\boxed{\texttt{REFUTED: canonical section clock = ordinary same-base scalar.}}
\]

La minimal assumption à changer est la réalisation same-base, pas le one-clock canonical result.

Checkpoint : `research/derivations/2026-09-09_same_base_scalar_clock_reducibility_and_embedding_map_resolution.md`.

---

## 8. Embedding source--target : nouveau PASS

Introduire

\[
X^\mu(\sigma),\qquad P_\mu(\sigma)
\]

comme secteur de gauge auxiliaire.

Pour une famille canonique locale `U_X`, définir

\[
\frac{\delta}{\delta X^\mu}U_XF
=\{U_XF,K_\mu\}_D.
\]

La flatness Maurer--Cartan donne

\[
\frac{\delta K_\nu}{\delta X^\mu}
-\frac{\delta K_\mu}{\delta X^\nu}
+\{K_\mu,K_\nu\}_D=0.
\]

Ainsi

\[
\boxed{J_\mu=P_\mu-K_\mu}
\]

sont first-class localement et ajoutent exactement zéro physical DOF.

Après spatial embedding gauge

\[
X^i=\sigma^i,
\qquad
X^0=\tau+T,
\]

on retrouve le one-clock `J_T` sans modifier le bracket parent des observables indépendantes de l'embedding.

`PROVED_HERE` localement.

---

## 9. HDA clock connection explicite

Pour le transport normal généré au premier ordre par `C[T]`, la dérivée BCH donne

\[
\boxed{
K_T[\epsilon]
=C[\epsilon]
+\frac12D\!\left[q^{ij}
(\epsilon\partial_jT-T\partial_j\epsilon)\right]
+O(T^2).
}
\]

Le terme spatial `D` est exactement ce qui aplatit localement l'algebroïde HDA en coordonnées d'embedding.

`PROVED_HERE` dans la convention HDA de référence.

---

## 10. Exact pullback locality

Pour une target 4-form `L`,

\[
S_X=\int_{\mathcal S}X^*L.
\]

Une variation de l'embedding donne seulement un bord :

\[
\delta_XS_X
=\int_{\partial\mathcal S}X^*(i_\xi L).
\]

Avec compact support/fixed boundary, le pure embedding sector est donc une redondance exacte.

Les dressed fields

\[
\widehat\Phi=X^*\Phi
\]

sont exactement invariants sous déplacement de `X` accompagné du transport inverse de `Phi`.

Cette formulation est hors de la classe exclue par le no-go finite-jet same-base : `Phi(X(sigma))` est un vrai pullback source--target, pas une série de Taylor finite-jet au même point.

`PROVED_HERE`.

---

## 11. Embedding Legendre degeneracy

Un pullback de 4-form contient

\[
dX^\mu\wedge dX^\nu\wedge dX^\rho\wedge dX^\sigma.
\]

Dans un `3+1` split, un seul facteur peut porter `d\tau`, donc la densité est linéaire en les embedding velocities et

\[
\frac{\partial^2\mathcal L}{\partial\dot X^\mu\partial\dot X^\nu}=0.
\]

Les cofactor 3-forms

\[
\Sigma_\mu
=\frac1{3!}\epsilon_{\mu\nu\rho\sigma}
 dX^\nu\wedge dX^\rho\wedge dX^\sigma
\]

fournissent une géométrie de hypersurface locale sans regular kinetic Hessian d'embedding.

`PROVED_HERE`.

---

## 12. Source-foliated elliptic localizer

Avec source label `tau`, pulled-back metric `hat g=X^*g` et spatial projector `hat h^{AB}` orthogonal à `d tau`, on a en coordonnées adaptées

\[
\widehat h^{\tau\tau}=0,
\qquad
\widehat h^{\tau a}=0.
\]

Un localizer self-adjoint construit avec `hat h^{AB}` ne contient donc pas de `partial_tau a` dans son principal auxiliary kinetic term. Il redonne

\[
p_a\approx0,
\qquad
\mathcal L_{ell}a-S\approx0
\]

comme pair second-class régulier et zéro auxiliary DOF.

`PROVED_HERE` dans cette classe.

Checkpoint : `research/derivations/2026-09-09_embedding_pullback_stueckelberg_theorem_and_source_foliated_localizer.md`.

---

## 13. FRONTIÈRE P0 ACTUELLE

Le clock/embedding **rank problem est résolu localement**. La question dure devient :

\[
\boxed{
\text{Construire le vrai 4-form source--target Cartan/Holst + readout + elliptic localizer + matter}
}
\]

et prouver par Legendre--Dirac qu'après spatial embedding gauge puis `T=0` il redonne exactement

\[
(C_{loc},D_{loc},G_{loc},\theta_I)
\]

du parent déjà testé à `O_2`.

Hard falsifier : si le 4D candidate ne reproduit pas cette structure de contraintes/rang/source chain-rule, il est `REFUTED` même si l'embedding Stueckelberg abstrait est sain.

---

## 14. OPEN explicites

- explicit full 4D source--target Cartan/Holst readout coframes/metrics ;
- exact own-sheet matter 4-forms ;
- covariant/local representation of the FP/York readout and descriptor pull-over ;
- parent HDA beyond `O_2` ;
- all-order/global rank ;
- source-foliation independence / possible preferred-structure issue ;
- zero/boundary/Gribov/caustic sectors ;
- strong-field/strong-source stability ;
- strict support causality ;
- QFT vacuum/unitarity/soft-graviton/microcausality.

---

## 15. Derniers checkpoints

- `36f216647299c0a347a859a69c75ebc37024cc86` — clock Legendre--Dirac pass.
- `288bab4cf6e7308a83d1b23b127f3d681a5c1706` — bare same-base clock covariantizer no-go.
- `84fc456e352d785d3da6027a84b5bf8318d4e624` — constraint-current trivialization / relative-Diff no-go.
- `a03b976bae81ec7b17271436772c662c5d70237d` — same-base scalar reducibility / embedding-map resolution.
- `f684d06c823e4089f9ae9dfeacfd11d9ad0e13f6` — embedding pullback Stueckelberg theorem / source-foliated localizer.
