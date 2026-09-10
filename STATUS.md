# STATUS — Born–Janus

**Date canonique : 2026-09-10**

## État en une phrase

La ligne survivante est désormais : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la reduced slice, reconstruction normale/extrinsic-curvature/charges par la même paire canonique, et auxiliaires embedding/localizer/compatibility à zéro DOF**. Le local HDA passe jusqu’à `O_2` dans la classe déclarée ; le mixed mass-spin Cartan block, Kerr/JSG ADM→Holst et le secteur Poincare stationnaire passent. Le `O_3` a été réduit à un **restricted Maurer–Cartan/geometric range problem** pour le cubic readout. Un nouveau résultat all-order montre que inverse-soldering/dynamic midpoint est une factorisation exacte mais **non prédictive**. La frontière globale reste le matching BMS hard/soft/corner ; la frontière matière Dirac s’est déplacée de la compatibilité de connexion vers la HDA fermionique canonique.

---

## 1. Discipline de statut

Chaque affirmation importante a exactement un statut : `PROVED_HERE`, `KNOWN_THEOREM`, `SOURCE_JANUS`, `NUMERICAL_EVIDENCE`, `CONJECTURE`, `REFUTED`. Ne jamais appeler « Janus publié » les reconstructions développées ici.

---

## 2. Architecture one-parent survivante

Un seul état gravitationnel fondamental

\[
z\in\mathcal P_{grav}
\]

produit deux readouts

\[
g_+[z],\qquad g_-[z]
\]

et deux actions matière indépendantes

\[
S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Le signe Janus linéaire vient du tangent physique des readouts,

\[
Dg_-|_{phys}=-Dg_+|_{phys},
\]

alors que les directions verticales parentales sont co-transportées avec le même signe de Diff. Les cross-sources sont variationnels :

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

`PROVED_HERE` pour le graph-master/chain rule ; existence full 4D all-orders `CONJECTURE`.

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

Les contraintes parentales fixent des jets du constraint embedding, pas automatiquement le Hessien intrinsèque du physical readout. L’ancienne universalisation `A B_2=-J_2` comme sélecteur de tout readout est `REFUTED`.

---

## 4. Dynamic soldering : théorème all-order de non-prédictivité

Pour deux métriques spatiales positives, le geometric mean

\[
s=g_+\#g_-
\]

est l’unique `s>0` tel que

\[
g_-=s g_+^{-1}s.
\]

Avec

\[
X=\log(s^{-1/2}g_+s^{-1/2}),
\]

on a exactement

\[
\boxed{g_\pm=s^{1/2}e^{\pm X}s^{1/2}.}
\]

Le deck exchange donne exactement

\[
s\mapsto s,
\qquad
X\mapsto-X.
\]

Sur une branche deck-symmetric, `s` possède uniquement des jets pairs et `X` uniquement des jets impairs. Le map des coefficients est triangulaire : chaque `s_{2n}` et chaque `X_{2n+1}` nouveau entre avec coefficient linéaire non nul dans le metric jet correspondant.

Donc

\[
\boxed{\texttt{REFUTED: inverse-soldering + positivity + deck sélectionnent la nonlinear dynamics.}}
\]

Ils fournissent un langage cinématique exact, pas un sélecteur. `PROVED_HERE` sur le positive Cauchy metric cone.

---

## 5. Local HDA jusqu’à `O_2`

Sous : regular nonzero-mode FP patch, une seule paire ADM/Holst, physical spatial readouts configuration-only en reduced Darboux coordinates, deux KG canoniques indépendants, même parent descriptor pull-over, zero/boundary prescription fixée, pas de direct cross-matter density,

\[
\boxed{\mathcal O_2^{ref}=0}
\]

modulo Gauss/Diff et le structure-function representative.

Le rang gravitationnel reste celui de GR et le primary TT kinetic Hessian reste celui du parent GR. `PROVED_HERE` dans cette classe.

---

## 6. `O_3` : correction du benchmark et opérateur visible

À un fond ADM time-symmetric, un cubic configuration readout n’entre pas par un pur `Q^3`, mais par

\[
\boxed{Q^2P.}
\]

Donc un benchmark `(Q,Q,Q)` est `REFUTED` comme selector décisif. Le benchmark minimal non-aveugle est `(Q_1,Q_2,P_3)`.

Pour

\[
L_{Q_1,Q_2}(V):=B_3(Q_1,Q_2,V),
\]

le nouveau terme source-visible a la forme

\[
\boxed{
N[L_{Q_1,Q_2},M]\mathbb GP_3
-M[L_{Q_1,Q_2},N]\mathbb GP_3.
}
\]

Une partie ultralocale commute avec les lapses et est invisible à ce canal.

---

## 7. `O_3` : Fourier/symbol integrability

Pour un cubic symbol translation-covariant `b`, le stripped Fourier insertion est exactement

\[
\boxed{R_b(n,m;k)=b(k+m)-b(k+n).}
\]

Le problème est un overdetermined node-potential/range problem, complété par : cross-slot Schwarz symmetry, base-shift consistency, allowed `Psi^0` symbol class, Ward controls et hard-Moller overlap.

La simple same-base triangle identity reste une bonne condition de reconstruction mais son indépendance par rapport au full HDA/Jacobi module n’a **pas** été prouvée ; une formulation précédente trop forte est `REFUTED`.

Si `B_3\in\Psi^0`, le lapse commutator est `Psi^{-1}`. Son principal coefficient doit être tangentiel au momentum sphere et curl-free. Comme

\[
H^1_{dR}(S^2)=0,
\]

il n’existe pas de nouvelle obstruction topologique de premier cohomology sur le momentum-direction sphere après ces tests. `PROVED_HERE` sous la classical-symbol assumption.

---

## 8. `O_3` ultralocal : liberté physique réelle mais finie

Le HDA-invisible multiplication kernel n’est pas tout gauge. Pour un TT plane wave

\[
H=\mathrm{diag}(1,-1,0)e^{ikz},
\]

on a

\[
H^3=H e^{i3kz}
\]

qui reste TT : un horizontal cubic modulus existe. `PROVED_HERE`.

À un flat isotropic point,

\[
\mathrm{Sym}(3)=\mathbf1\oplus\mathbf5.
\]

Le space des `O(3)`-equivariant symmetric ultralocal cubic maps `Sym^3 Sym(3)->Sym(3)` a dimension 6. Les canaux sont

\[
SSS\to S,
\quad SST\to T,
\quad STT\to S,T,
\quad TTT\to S,T.
\]

Le pure `TTT->T` channel est one-dimensional. `PROVED_HERE` via standard representation theory.

Donc un `O_3` HDA PASS établirait cohérence, pas unicité.

---

## 9. Schwarzschild et selector `X_3`

Raw cubic metric coefficients dépendent de la section : Schwarzschild Kerr-Schild est affine en `M`, tandis qu’isotropic Schwarzschild possède des nonzero `M^2,M^3` coefficients. Donc exact Schwarzschild ne fixe pas un raw gauge-independent `B_3`.

Dans la symmetric exponential representation,

\[
B=H^2+S,
\qquad
C=H^3+X_3+\frac32(SH+HS).
\]

Les benchmarks exacts exigent `X_3\neq0` : isotropic spatial Schwarzschild donne `X_3=8(G/2r)^3 I`; affine Kerr-Schild donne `X_3=2H^3` dans les conventions documentées.

Donc

\[
\boxed{\texttt{REFUTED: }X_3=0\texttt{ est un universal exact-Schwarzschild-compatible selector.}}
\]

---

## 10. Metric-only Born connection no-go

Le pointwise `GL(3)`-equivariant symmetric bilinear affine-connection class on positive metrics est quatre-dimensional :

\[
\begin{aligned}
\Gamma_g(A,B)={}&a(Ag^{-1}B+Bg^{-1}A)\\
&+b[\mathrm{tr}(g^{-1}A)B+\mathrm{tr}(g^{-1}B)A]\\
&+c\,\mathrm{tr}(g^{-1}Ag^{-1}B)g\\
&+d\,\mathrm{tr}(g^{-1}A)\mathrm{tr}(g^{-1}B)g.
\end{aligned}
\]

Son geodesic second jet est pointwise algebraic en `H`, alors que les `O_2` readout corrections déjà requises peuvent être elliptic/pseudodiff, source/boundary dependent.

Donc

\[
\boxed{\texttt{REFUTED: universal ultralocal metric-only affine connection = complete Born selector.}}
\]

Le prochain selector doit vivre sur le **one-parent readout/source-target bundle** avec soldering/FP/boundary data, sans être un nouveau kinetic field.

---

## 11. Hard Møller cubic selector

Sur le hard reduced odd scattering patch,

\[
\mathcal E(h)=Dh+\frac12B(h,h)+\frac16C(h,h,h)+\cdots,
\]

et residual intertwining

\[
\mathcal E(\mathscr J h)=-\mathcal E(h)
\]

donne

\[
DJ_2=-2B,
\qquad
J_2=-2GB,
\]

puis

\[
\boxed{DJ_3=3B(h,J_2),}
\]

et avec la fixed Moller boundary prescription

\[
\boxed{J_3=-6GB(h,GB(h,h)).}
\]

L’explicit cubic residual vertex cancels de cette equation de sélection. `PROVED_HERE` sur le hard patch.

Le local HDA selector et le hard Moller selector contraignent des quotients différents. Le vrai test est leur overlap modulo gauge/conormal : un empty overlap serait un no-go précis.

---

## 12. Exact master theorem et correction de circularité

`PROVED_HERE` : si un extended parent first-class system existe avec regular equivariant second-class auxiliary constraints, leur Dirac reduction conserve exactement le même parent first-class algebra et n’ajoute aucun gravitational pair.

Mais il serait circulaire de définir l’exact readout simplement par `E=Ext_{C[E]}F_S`, car `Ext_C` le long de gauge leaves suppose déjà que trial `C` est involutive/first-class.

Donc l’exact non-circular problem est le restricted Maurer-Cartan equation

\[
\boxed{\mathcal M(\mathcal G(E))=0,}
\]

ou, avec independent deformation `c`,

\[
\boxed{
\mathfrak F(E,c)=
\begin{pmatrix}
c-\mathcal G(E)\\
\delta_0c+\frac12[c,c]_{def}\\
\mathcal Q(E,c)
\end{pmatrix}=0.
}
\]

Les `O_n` sont les Taylor compatibility equations de ce problème. Un gauge-fixed Kuranishi/IFT/Nash-Moser route reste `CONJECTURE` jusqu’aux functional-analytic estimates.

---

## 13. Mixed Cartan compatibility + Dirac extension

Pour KG/connection-blind matter,

\[
B=0,
\qquad
\varpi_- =\omega[e_-],
\qquad
\iota^*\Omega_{comp}=0
\]

all perturbative orders under the declared regular/no-edge assumptions.

Pour Dirac matter,

\[
T_-=0,
\qquad
\mathcal L_{e_-}(B)+J_{spin,-}=0,
\]

donc

\[
\boxed{
\varpi_- =\omega[e_-],
\qquad
B=-\mathcal L_{e_-}^{-1}J_{spin,-}.
}
\]

`B` est nonzero mais algebraically reconstructed. Eliminating `(B,varpi_-)` at action level gives exactly ordinary torsion-free tetrad Dirac matter on the readout; no independent kinetic minus connection or Lorentz group. `PROVED_HERE`.

La nouvelle frontière Dirac est le **canonical fermionic Dirac-bracket HDA**, pas connection compatibility.

---

## 14. Kerr/JSG / ADM/Holst boundary

Le full ADM linear charge grading reste

\[
(E,P_i,J_i,K_i)_-=(-E,-P_i,+J_i,+K_i)_+,
\]

compatible avec JSG `P^mu` odd / `J^{mu nu}` even (`SOURCE_JANUS`). Leading Kerr spin is realized by one pair, opposite own normal `K_-^{own}=-K_+^{own}` and parent-oriented momentum comparison. The stationary centered Kerr Poincare boundary sector has no new finite `MJ` anomaly and standard asymptotically-flat Holst charges agree with ADM in the declared torsion-free sector.

---

## 15. BMS global architecture refinement

L’ancien résultat reste : hard radiative block anti-Poisson, soft canonical block Poisson, donc un uniform one-object symplectic/anti-symplectic automorphism est `REFUTED` in the minimal BMS model.

Nouveau résultat : sur un decoupled product, le product map est exactement une Poisson isomorphism

\[
(\mathcal P,\Pi_h+\Pi_s)
\to
(\mathcal P,-\Pi_h+\Pi_s).
\]

Donc le sign split ne réfute pas un **two-object/source-target Poisson correspondence**. Le vrai global test est preservation of the physical hard-soft/corner/memory matching submanifold and its cross Poisson block. `CONJECTURE` until explicit Wald-Zoupas/corner calculation.

---

## 16. Stabilité / hyperbolicité

Le primary TT kinetic Hessian reste GR dans la classe testée et le reduced principal symbol factorise en one gravitational parent + two own-sheet KG blocks under common-time nondegeneracy and elliptic gap. Weak localized source tests n’ont pas forcé de thresholdless TT/scalar instability.

`OPEN`: strong-source/global boundedness, strict support causality after nonlocal constraint elimination, all QFT questions.

---

## 17. FRONTIÈRES P0

### P0-A — local consistency

Calculer explicitement le source-visible

\[
R_{known}^{(3)}=-[C_1,C_2]_{def}|_{Q_1Q_2P_3}
\]

après exact lower/vertical subtraction et tester son direct range in the symmetric `Psi^0` cubic readout class: Ward controls, overdetermined finite-difference reconstruction, cross-slot symmetry, radial/order structure.

### P0-B — local predictivity

Construire/falsifier une connection/selection law sur le one-parent readout bundle qui fixe les ultralocal horizontal jets non déterminés par HDA, et vérifier overlap avec the hard Moller selector.

### P0-C — exact master existence

Étudier le restricted Maurer-Cartan/readout equation `M(G(E))=0`, sa restricted cohomology and tame/Sobolev invertibility. Ne pas utiliser le naive final-flow fixed point circulaire.

### P0-D — global boundary

Écrire un explicit extended BMS/Wald-Zoupas hard-soft-corner phase space and test preservation of the physical matching surface by the source-target map.

### P1 — Dirac

Faire le full canonical torsion-free Dirac/Holst reduction with two induced readouts and one parent HDA; compatibility connection itself already passes.

---

## 18. Derniers checkpoints majeurs

- `e4d54ccea0a4daa25ee9d38422ecbcc93a8345bc` — mixed mass-spin Cartan compatibility PASS.
- `3dc6814a96f3b14c5e717ea04c9b427c0860bdc4` — first 30-iteration `O_3` reduction.
- `1d59d65f8383b6c0f97147b231831d7be12802f6` — `Q^2P` commutator correction.
- `e84439f72bb7fb66a637252c52ca67abf106ada8` — exact Fourier finite-difference formulation.
- `1faeaac1ff0f1094485a47edf76443b067bf2fe9` — cross-slot discrete-curl reconstruction.
- `5474424aa67d93c66af04316ec0ac81ba4fb77eb` — `Psi^0/Psi^-1`, `S^2` principal-symbol topology.
- `1903572a208c6a52168a5fad6d6571baf415b801` — physical ultralocal TT modulus / `X_3=0` no-go.
- `2200f0451fbbed6f4bbd654417c9f60249819dc4` — metric-only Born connection no-go.
- `cd1589570ea9a6450afa8e7f830f3f4592b86186` — hard Moller cubic selector.
- `722cfa906d5c4ef55a94eb11a0936cd32961c509` — six-channel ultralocal cubic `O(3)` classification.
- `4c7d90a0b77096fb16064a34a0280aeed2bf4997` — all-order equivariant Dirac-master reduction theorem.
- `250a0bd1356a351b20683c4bf319bbf7db77e196` — constrained Maurer-Cartan correction of the naive fixed-point idea.
- `309096d41b0b2fa4afae566146ff43bd1c0b787b` — Dirac spin-current compatibility PASS.
- `fd4e8ec75e96d70b3f8e22767d467b1c90fb28e9` — all-order dynamic-soldering nonpredictivity theorem.
- `32b786c1c9ac05195c5f7bc7aae88c7966556c1d` — BMS stratified Poisson correspondence.
- `6a03db59ba42f803b66f656eb6837ff03f464e98` — audit cocycle versus Jacobi; triangle overclaim corrected.
- `2f39b60ee58368e18258d847a3a36f3d67622d54` — consolidated long-pass claim delta.

---

## 19. Ce qui n’est toujours PAS prouvé

- aucune complete explicit 4D all-orders Born–Janus action ;
- aucune full `O_3` numerical/coefficient PASS yet ;
- aucune convergence of formal readout series ;
- aucun global BMS/corner theorem ;
- aucune nonlinear Hamiltonian boundedness theorem ;
- aucune QFT vacuum/unitarity/soft-graviton completion.
