# STATUS — Born–Janus

**Date canonique : 2026-09-11**

## État en une phrase

La piste survivante reste : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la reduced slice, auxiliaires embedding/localizer/compatibility à zéro DOF**. La HDA locale explicite passe jusqu’à `O_2`. Le nouveau résultat est que, dans le **normal form local Abelianisé/full-FP régulier**, `O_3` admet aussi une extension formelle forcée `C_3^{forced}=KS_3` sans contraindre le nouveau physical slice jet `f_3`. Le verrou local n’est donc plus l’existence abstraite d’un primitive HDA ni le frozen `Q^2P` cubic selector ; il est la **réalisation ADM/Holst/4D réelle** de ce primitive avec classe pseudodifférentielle, rank Legendre–Dirac, source law et boundary/global structure contrôlés.

---

## 1. Discipline

Chaque affirmation importante porte exactement un statut parmi : `PROVED_HERE`, `KNOWN_THEOREM`, `SOURCE_JANUS`, `NUMERICAL_EVIDENCE`, `CONJECTURE`, `REFUTED`.

Ne jamais appeler « Janus publié » les reconstructions du programme Born–Janus.

---

## 2. Architecture one-parent survivante

Un seul état gravitationnel fondamental

\[
z\in\mathcal P_{grav}
\]

produit deux readouts

\[
g_+[z],\qquad g_-[z],
\]

avec deux matières indépendantes

\[
S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Le signe Janus linéaire vient du tangent physique

\[
Dg_-|_{phys}=-Dg_+|_{phys},
\]

alors que les directions verticales parentales sont co-transportées par la même Diff. Les cross-sources sont variationnels :

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

`PROVED_HERE` pour graph-master/chain rule ; full 4D all-orders action `CONJECTURE`.

---

## 3. Dynamic soldering

Pour deux métriques spatiales positives,

\[
s=g_+\#g_-,\qquad X=\log(s^{-1/2}g_+s^{-1/2}),
\]

\[
\boxed{g_\pm=s^{1/2}e^{\pm X}s^{1/2}.}
\]

Sous deck, `s` est pair et `X` impair. De nouveaux jets pair/impair restent libres à chaque ordre.

`REFUTED` : inverse-soldering + positivity + deck sélectionnent à eux seuls la dynamique non linéaire.

---

## 4. Local HDA jusqu’à `O_2`

Sur un regular nonzero-mode FP patch, avec une seule paire ADM/Holst, deux KG canoniques indépendants, physical spatial readouts configuration-only, same-parent descriptor pull-over, zero/boundary prescription fixée et pas de direct cross-matter density,

\[
\boxed{\mathcal O_2^{ref}=0}
\]

modulo Gauss/Diff et structure-function representative.

Le rang gravitationnel et le primary TT kinetic Hessian restent ceux de GR.

`PROVED_HERE` dans cette classe.

---

## 5. Correction du frozen cubic selector

Le calcul frozen du cubic slice readout donne correctement un canal `Q^2P` et, en Fourier,

\[
R_b(n,m;k)=b(k+m)-b(k+n).
\]

Mais l’extension exacte full-FP vérifie

\[
D\mathscr E=DF_SH+KQ,
\qquad
D\mathscr E[R_0[u]]=K[u].
\]

Donc le physical-slice Jacobian n’agit pas directement sur une pure gauge normal tangent. Le frozen `Q^2P` commutator est compensé par le target-gauge/descriptor/full-FP return.

Ainsi

\[
\boxed{\delta_0C_{3,new}[f_3]=0}
\]

pour la contribution linéaire du nouveau cubic physical slice jet avec son exact companion.

`REFUTED` : le frozen `Q^2P` lapse commutator est le full-FP physical `O_3` selector de `f_3`.

Les théorèmes Fourier triangle/base-shift/Hodge restent mathématiquement vrais pour le frozen one-slot operator, mais ne sont plus le P0 physique immédiat.

---

## 6. Deformed FP projector

Avec

\[
M_\epsilon=D\chi R_\epsilon,
\quad
Q_\epsilon=M_\epsilon^{-1}D\chi,
\quad
H_\epsilon=I-R_\epsilon Q_\epsilon,
\]

on a exactement pour tout tangent `h` de la fixed gauge slice

\[
D\chi h=0
\quad\Rightarrow\quad
\boxed{Q_\epsilon h=0,\quad H_\epsilon h=h.}
\]

Donc les variations du FP projector ne fournissent pas des fitting functions horizontales sur les physical slots. Elles ne jouent que dans le vertical/off-slice return.

`PROVED_HERE`.

---

## 7. `O_3` normal form : primitive radial forcé

Dans les local Abelianized/normalized FP coordinates `(T^A,P_A;x)` avec

\[
C_A=P_A+h_A(T,x),
\]

la fermeture est la flatness equation

\[
\partial_Ah_B-\partial_Bh_A=\{h_A,h_B\}_{phys}.
\]

À `O_3`, le source

\[
S_3=-[C_1,C_2]_{def}
\]

est `d_T`-closed par Jacobi. Le radial Poincaré homotopy donne

\[
\boxed{
(C_3^{forced})_A(T)
=\int_0^1 ds\;sT^BS_{3,BA}(sT)
}
\]

et

\[
\boxed{d_TC_3^{forced}=S_3,\qquad C_3^{forced}|_{T=0}=0.}
\]

Le physical cubic slice coefficient `f_3` appartient à la boundary value `C_3|_{T=0}` et reste libre sous la seule local HDA flatness.

`PROVED_HERE` dans le regular finite/formal Abelianized-FP normal form.

`REFUTED` : un nonzero pre-`C_3` anchor curvature est déjà un final local no-go ; il est le source réparé par le forced FP connection coefficient.

`REFUTED` : local HDA closure seule sélectionne les higher physical readout jets dans cette classe formelle.

---

## 8. Principal York/CMC symbol audit du homotopy

Au flat time-symmetric point,

\[
Y^i\sim\Delta^{-1}\partial h
\quad(\mathrm{ord}=-1),
\qquad
T\sim\Delta^{-1}p
\quad(\mathrm{ord}=-2).
\]

Les anchors correspondants ont principal orders `+1` (spatial Diff) et `+2` (normal CMC block). Donc

\[
\boxed{Y^iR_{V,i}\sim\Psi^0,\qquad TR_N\sim\Psi^0.}
\]

Le normalized radial gauge generator `Y^AR_A` est principal order `<=0`, et le radial homotopy n’augmente pas le principal physical-slot order du source `S_3`.

Ainsi, conditionnellement à `ord(S_3)<=0` après séparation du standard HDA/Diff representative,

\[
\boxed{ord(C_3^{forced})\le0}
\]

au principal-symbol level.

`PROVED_HERE` sur le flat York/CMC principal patch.

Full classical `Psi^0` subprincipal symbol et ADM/Holst pullback : `OPEN`.

---

## 9. Nonlinear York–CMC localizer

Le relative York–DeTurck/CMC section family est Diff-natural et strongly elliptic sur le regular nonzero-mode patch. Pour compact-support regular source-foliation changes avec co-transport et boundary prescription fixe,

\[
\boxed{P_H\delta_\tau\mathscr E_\pm=0}
\]

exactement pour la geometric section family.

`PROVED_HERE`.

Le coefficient-complete 4D multiplier/Legendre realization reste `CONJECTURE`.

---

## 10. Hard selector / nonlinear predictivity

Local HDA flatness ne suffit pas à sélectionner le physical nonlinear readout. La predictivity doit venir d’un ensemble plus fort :

- parent-metric/coframe geometric anchoring ;
- hard directed symplectic Møller bi-connection ;
- invariant Weyl/radiative probes ;
- published-Janus source-law benchmarks ;
- zero/boundary/BMS matching.

Dans l’unanchored canonical category, le raw ultralocal `TTT→T` cubic coefficient est chart-dependent. Après parent-metric anchoring, sa différence de cubic Weyl est gauge-invariant lorsque les lower jets coïncident et peut être overdetermined par plusieurs probes.

`PROVED_HERE` pour ces structural statements ; uniqueness of a physical scalar selector `CONJECTURE`.

---

## 11. Directed Møller geometry

Deux symplectic Møller maps `W_in,W_out` induisent deux flat torsion-free symplectic connections `nabla^in,nabla^out`. Elles coïncident iff nonlinear scattering est affine.

Les cross-decks

\[
J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
J_{-+}=W_{in}R_0W_{out}^{-1}
\]

sont anti-symplectic mutual inverses et transportent les deux affine connections.

`PROVED_HERE`.

`REFUTED` : une unique common hard flat connection est requise.

---

## 12. Cartan/Holst compatibility

Le own-sheet extrinsic curvature est reconstructible depuis la même parent pair :

\[
K_\sigma
=\frac{N}{N_\sigma}DF_\sigma[K]
+\frac1{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma.
\]

Pour connection-blind matter, le zero-DOF compatibility auxiliary élimine la second connection sans nouveau kinetic Lorentz pair. Pour Dirac/spin current, l’auxiliary reste algebraic dans le test déjà réalisé, mais la full fermionic Dirac-bracket HDA reste `OPEN`.

---

## 13. Source-law warning

Le local formal HDA PASS ne répare pas automatiquement le mismatch déjà identifié entre direct canonical matter substitution et certains published Janus dust/radiation source factors. Exact reference-leaf gauge transport ne peut changer une reduced physical source law par pur gauge effect.

Ce test reste indépendant et important.

`PROVED_HERE` comme scope separation.

---

## 14. Current P0 ladder

### P0-A — `C_3^{forced}` back to actual ADM/Holst

Pousser

\[
C_3^{forced}=KS_3
\]

à travers le vrai York/full-FP/ADM/Holst chart et vérifier :

1. subprincipal/classical pseudodifferential class ;
2. no positive-order horizontal symbol after standard HDA/Diff subtraction ;
3. fixed boundary/zero-mode prescription ;
4. no hidden independent clock/gauge pair.

### P0-B — 4D Legendre–Dirac realization

Construire le coefficient-complete Cartan/Holst graph/localizer/compatibility representative et vérifier rank/constraints. Une extra propagating pair ou un non-projectable higher-derivative mode est un no-go.

### P0-C — Physical nonlinear selector

Après consistency, fixer/tester les physical readout jets par parent anchoring + invariant Weyl/Møller/source-law probes. HDA seule ne suffit pas.

### P0-D — Exact master

Le local formal all-order radial recursion existe dans le normal form, mais convergence/tame estimates et actual infinite-dimensional field-theory realization restent ouverts.

### P0-E — Global/BMS

Construire l’extended Wald–Zoupas hard-soft-corner matching et tester la preservation du physical matching submanifold.

---

## 15. Classical/QFT boundary

Aucun local classical PASS n’est promu en conclusion QFT. Vacuum stability, unitarity, positive-energy representation et soft-graviton consistency restent ouverts et ne doivent être réintroduits qu’après fixation réelle de la classical theory.

---

## Latest canonical derivations

- `research/derivations/2026-09-11_O3_full_FP_cubic_selector_cancellation_audit_30_iteration_pass.md`
- `research/derivations/2026-09-11_deformed_FP_projector_exact_variation_and_O3_reduction_28_iteration_pass.md`
- `research/derivations/2026-09-11_O3_anchor_curvature_projectability_26_iteration_pass.md`
- `research/derivations/2026-09-11_O3_radial_homotopy_FP_extension_and_local_formal_PASS_32_iteration_pass.md`
- `research/derivations/2026-09-11_O3_FP_homotopy_principal_symbol_order_24_iteration_pass.md`

The older frozen cubic Fourier/Hodge notes remain valid mathematical diagnostics but their interpretation as the immediate full-FP physical `O_3` selector has been superseded by the latest two passes.
