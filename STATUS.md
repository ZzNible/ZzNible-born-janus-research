# STATUS — Born–Janus

**Date canonique : 2026-09-11**

## État en une phrase

La piste survivante reste : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la reduced slice, auxiliaires embedding/localizer/compatibility à zéro DOF**. La HDA locale explicite passe jusqu’à `O_2`; dans le **normal form local Abelianisé/full-FP régulier**, `O_3` admet une extension formelle forcée `C_3^{forced}=KS_3` qui ne contraint pas le physical slice jet `f_3`. Les nouveaux audits montrent en plus que, sur un patch intérieur classique et sous l’hypothèse lower-readout `f_2∈Psi^0`, le full FP transport, le source cubique réduit et le primitive forcé restent dans `Psi^0`, et que leur réalisation locale finie par graphes elliptiques n’ajoute aucune paire canonique gravitationnelle. Le verrou local principal est désormais la **réalisation source-target Cartan/Holst 4D explicite**, puis la **sélection physique/source-law** du readout non linéaire; boundaries/zero modes/global/BMS et QFT restent entièrement ouverts.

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

## 8. Full classical `Psi^0` FP transport

Sur un patch intérieur/closed-slice classique, si le York/CMC FP matrix est elliptique d’ordre `2`, alors

\[
M^{-1}\in\Psi^{-2}_{cl}
\]

modulo smoothing. Ses variations finies gardent le même ordre :

\[
\delta M^{-1}=-M^{-1}(\delta M)M^{-1}\in\Psi^{-2},
\]

et, par induction,

\[
D^nM^{-1}\in\Psi^{-2}
\]

tant que `D^nM` reste d’ordre `<=2`.

Les normalized return blocks satisfont

\[
R_VQ_V\in\Psi^0,
\qquad
R_NQ_N\in\Psi^0,
\]

et donc

\[
H=I-RQ\in\Psi^0.
\]

À ordre perturbatif fini, le radial homotopy ne monte pas la classe :

\[
S\in\Psi^m_{cl}\Rightarrow KS\in\Psi^m_{cl}.
\]

`PROVED_HERE` dans l’interior classical calculus avec les hypothèses d’ordre affichées.

Boundaries/zero modes : `OPEN`.

---

## 9. `O_3` source-symbol closure

Dans la strict compensated-FP algebra engendrée par les lower physical readouts `f_1,f_2`, les normalized gauge coordinates/anchors et le exact descriptor pull-over, chaque inverse FP est compensé par sa gauge differential/return. Les seules dérivées positives nues restantes sont celles qui agissent sur les descriptors externes et appartiennent au standard HDA/Diff representative.

Avec `f_1∈Psi^0` prouvé et sous l’hypothèse `f_2∈Psi^0`, on obtient après quotient HDA/Diff :

\[
\boxed{S_3^{red}=-[C_1,C_2]_{def}^{red}\in\Psi^0_{cl}.}
\]

Par conséquent

\[
\boxed{C_3^{forced}=KS_3\in\Psi^0_{cl}.}
\]

`PROVED_HERE` sur le patch intérieur régulier, conditionnellement au lower-readout `f_2∈Psi^0`.

Donc il n’y a plus de no-go cubique intérieur identifié provenant d’une hausse d’ordre pseudodifférentiel dans le mécanisme FP compensé.

---

## 10. Finite `O_3` FP localization and combined rank

À ordre cubique fini, il n’y a qu’un nombre fini d’applications de `M^{-1}`. Chaque application peut être remplacée par un graphe elliptique

\[
Ma_r-F_r=0
\]

avec multiplier `lambda_r`. Sur le patch FP invertible, les contraintes auxiliaires sont second-class et imposent

\[
a_r=M^{-1}F_r,\qquad \lambda_r=0,
\]

avec

\[
\iota^*\Omega_{FP}=0.
\]

En combinant séquentiellement : FP localizers, readout graph `e_\sigma=\mathscr E_\sigma`, torsion compatibility, embedding + York/CMC section, le pullback de la totalité de la symplectic auxiliary sector reste nul :

\[
\boxed{\iota^*\Omega_{aux,total}=0.}
\]

et

\[
\boxed{\Omega_{red}^{grav}=\Omega_{Holst}^{parent}.}
\]

Ainsi

\[
\boxed{\Delta N_{grav}^{aux}=0}
\]

et le primary TT kinetic Hessian reste celui du single parent Holst/ADM sector.

`PROVED_HERE` à finite `O_3` dans le regular first-order KG class.

Manifest source-target Diff/Lorentz covariant 4-form whose direct Legendre transform reproduces the whole block: `CONJECTURE`.

---

## 11. Nonlinear York–CMC localizer

Le relative York–DeTurck/CMC section family est Diff-natural et strongly elliptic sur le regular nonzero-mode patch. Pour compact-support regular source-foliation changes avec co-transport et boundary prescription fixe,

\[
\boxed{P_H\delta_\tau\mathscr E_\pm=0}
\]

exactement pour la geometric section family.

`PROVED_HERE`.

Le coefficient-complete manifest 4D multiplier/Legendre realization reste `CONJECTURE`.

---

## 12. Hard selector / nonlinear predictivity

Local HDA flatness ne suffit pas à sélectionner le physical nonlinear readout. La predictivity doit venir d’un ensemble plus fort : parent-metric/coframe geometric anchoring, hard directed symplectic Møller bi-connection, invariant Weyl/radiative probes, published-Janus source-law benchmarks, zero/boundary/BMS matching.

Dans l’unanchored canonical category, le raw ultralocal `TTT→T` cubic coefficient est chart-dependent. Après parent-metric anchoring, sa différence de cubic Weyl est gauge-invariant lorsque les lower jets coïncident et peut être overdetermined par plusieurs probes.

`PROVED_HERE` pour ces structural statements ; uniqueness of a physical selector `CONJECTURE`.

---

## 13. Directed Møller geometry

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

## 14. Cartan/Holst compatibility

Le own-sheet extrinsic curvature est reconstructible depuis la même parent pair :

\[
K_\sigma
=\frac{N}{N_\sigma}DF_\sigma[K]
+\frac1{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma.
\]

Pour connection-blind matter, le zero-DOF compatibility auxiliary élimine la second connection sans nouveau kinetic Lorentz pair. Pour Dirac/spin current, l’auxiliary reste algebraic dans le test déjà réalisé, mais la full fermionic Dirac-bracket HDA reste `OPEN`.

---

## 15. Source-law warning

Le local formal/classical HDA PASS ne répare pas automatiquement le mismatch déjà identifié entre direct canonical matter substitution et certains published Janus dust/radiation source factors. Exact reference-leaf gauge transport ne peut changer une reduced physical source law par pur gauge effect.

Ce test reste indépendant et important.

`PROVED_HERE` comme scope separation.

---

## 16. Current P0 ladder

### P0-A — Manifest source-target Cartan/Holst 4-form

Construire une 4-form compacte, one-parent, Diff/Lorentz covariante dont le direct Legendre transform reproduit simultanément :

- the finite FP elliptic graph;
- readout graph multipliers;
- embedding/section gauge block;
- torsion compatibility without a second curvature kinetic term;
- the same reduced chain-rule matter source.

Le premier rank loss, hidden velocity auxiliary, extra canonical pair ou failure of equivariance serait un no-go.

### P0-B — Physical source-law / nonlinear selector

Tester indépendamment si le readout non linéaire peut satisfaire les published-Janus source laws sans direct cross-matter interaction ni second spin-2. Puis chercher un selector physique ancré (Weyl/Møller/Kerr/source benchmarks). HDA seule ne fixe pas `f_3`.

### P0-C — Boundaries / zero modes / Gribov

Étendre le FP inverse/localizer au boundary pseudodifferential calculus, traiter zero modes and patch transitions. Un failure ici ne contredit pas l’interior theorem mais peut tuer la completion globale.

### P0-D — All-order field theory

Le local formal radial recursion existe order by order dans le normal form. Convergence/tame estimates and actual infinite-dimensional ADM/Holst realization remain `OPEN`.

### P0-E — Global/BMS

Construire l’extended Wald–Zoupas hard-soft-corner matching et tester la preservation du physical matching submanifold.

---

## 17. Classical/QFT boundary

Aucun local classical PASS n’est promu en conclusion QFT. Vacuum stability, unitarity, positive-energy representation et soft-graviton consistency restent ouverts et ne doivent être réintroduits qu’après fixation réelle de la classical theory.

---

## Latest canonical derivations

- `research/derivations/2026-09-11_O3_full_FP_cubic_selector_cancellation_audit_30_iteration_pass.md`
- `research/derivations/2026-09-11_deformed_FP_projector_exact_variation_and_O3_reduction_28_iteration_pass.md`
- `research/derivations/2026-09-11_O3_anchor_curvature_projectability_26_iteration_pass.md`
- `research/derivations/2026-09-11_O3_radial_homotopy_FP_extension_and_local_formal_PASS_32_iteration_pass.md`
- `research/derivations/2026-09-11_O3_FP_homotopy_principal_symbol_order_24_iteration_pass.md`
- `research/derivations/2026-09-11_full_classical_Psi0_FP_transport_and_finite_O3_localization_34_iteration_pass.md`
- `research/derivations/2026-09-11_O3_source_symbol_closure_under_compensated_FP_algebra_26_iteration_pass.md`
- `research/derivations/2026-09-11_combined_O3_FP_graph_Legendre_Dirac_rank_30_iteration_pass.md`

The older frozen cubic Fourier/Hodge notes remain valid mathematical diagnostics but their interpretation as the immediate full-FP physical `O_3` selector has been superseded by the latest full-FP/radial-homotopy passes.