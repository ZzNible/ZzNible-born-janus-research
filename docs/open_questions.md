# Open questions

**Mise à jour : 2026-09-10**

## P0 — FRONTIÈRE ACTUELLE : premier coefficient parent scalar/HDA non fermé à `O_3`

### OQ-001 — Unique parent scalar constraint beyond `O_2`

Construire ou réfuter une unique contrainte scalaire parentale sur **un seul phase space gravitationnel**, avec une seule Diff/HDA parentale, deux matières indépendantes own-sheet et deux métriques induites.

Le résultat local actuel est :

\[
\boxed{\mathcal O_2^{ref}=0}
\]

sur le regular nonzero-mode FP patch, dans la classe avec une paire ADM/Holst, readouts spatiaux physiques configuration-only sur la reduced slice, deux KG canoniques, même parent descriptor pull-over, prescription zero/boundary fixée et pas de direct cross-matter density.

Le mixed odd-mass/even-spin Cartan compatibility block a maintenant été testé : pour connection-blind matter,

\[
S_{comp}=\int B_I\wedge T_-^I
\]

élimine exactement vers

\[
B=0,\qquad \varpi_-=\omega[e_-],\qquad \iota^*\Omega_{comp}=0,
\]

et ne produit pas de nouveau Gauss/Diff/scalar reduced term.

`PROVED_HERE` sous les hypothèses documentées dans `research/derivations/2026-09-10_mixed_MJ_Cartan_compatibility_22_iteration_pass.md`.

Le prochain test local est donc le **coefficient complet `O_3`**, en gardant séparés : readout jets, descriptor/full-FP jets, parent gravitational cubic terms, matter Taylor terms, and section/localizer reactions.

**Falsificateur :** trouver des données compact-support/source-rich pour lesquelles le `O_3` residual ne peut pas être absorbé par la classe géométrique admissible sans nouvelle paire canonique, direct cross-matter interaction ou momentum dependence horizontale interdite.

---

## P0 — Readout nonlinear geometry

### OQ-002 — Intrinsic readout Hessian / dynamic soldering selector

Les contraintes parentales fixent le second jet du constraint embedding `iota`, pas automatiquement le Hessien intrinsèque du physical readout `r_sigma`.

Pour inverse-soldering/dynamic midpoint,

\[
B=HG^{-1}H+S,
\]

et `S` n'est pas fixé par l'involutivité seule.

Déterminer quel principe géométrique supplémentaire sélectionne `S` sans introduire de nouveau champ propagant.

### OQ-003 — Full `O_3` descriptor coefficient

Développer le coupled FP lapse+shift map jusqu'au coefficient nécessaire à `O_3`, avec variations de `M^{-1}`, normal scale, spatial projector, state-dependent anchor and source-target embedding terms.

### OQ-004 — Source-rich geometric obstruction class

Construire explicitement l'espace des corrections `C_geom^(3)` provenant uniquement de :

- readout Taylor jets ;
- full FP-equivariant extension ;
- geometric descriptor pull-over ;
- existing parent gravitational variables ;
- two independent own-sheet minimally coupled matter sectors ;
- no extra canonical pair.

Tester si le residual `S_3` appartient à `delta_0(C_geom^(3))` modulo Gauss/Diff, vertical constraints et field redefinitions admissibles.

---

## P0 — First-order Cartan/Holst completion

### OQ-005 — Exact nonlinear source-target 4-form

Écrire une seule action parent Cartan/Holst avec :

- one parent `(e,omega)` gravity sector ;
- graph readouts `e_±=E_±[z]` ;
- two own-sheet matter sectors ;
- source-target embedding/localizer ;
- zero-curvature compatibility sector for non-common readout connection ;
- one parent Lorentz/Diff group.

Le graph-master + compatibility pieces existent séparément et passent leurs tests locaux ; leur assemblage coefficient-complet 4D all-orders reste `CONJECTURE`.

### OQ-006 — Dirac / spin-current matter

Le théorème d'élimination exact du bloc `B wedge T_-` utilise `delta S_m/delta varpi_-=0`, vrai pour KG mais faux pour la matière de Dirac.

Avec un spin current `J_spin`, l'équation devient schématiquement

\[
L_e(B)+J_{spin}+J_\lambda=0.
\]

Déterminer si `B!=0` reste purement algébrique/second-class sans correction symplectique horizontale nuisible ni nouveau Lorentz-connection DOF.

### OQ-007 — Strong-field / degenerate coframe patches

Tester si le map algébrique `L_e` et les FP/localizer blocks restent de rang maximal lorsque le readout coframe approche des régions strong-field, horizons coordinate-dependent, caustics, branch crossings or degeneracy.

---

## P0 — Boundary / asymptotic completion

### OQ-008 — Full Wald–Zoupas / BMS audit

Le secteur Poincare stationnaire centré Kerr passe :

\[
E_-=-E_+,
\qquad
J_-=+J_+,
\]

et aucun finite new `MJ` correction à `E_ADM` ou `J_ADM` n'est forcé sous standard RT/Holst falloffs.

Mais le project a déjà établi que le hard radiative block est anti-Poisson alors que le minimal soft canonical block est Poisson. Il faut donc traiter séparément :

- hard news/shear ;
- Coulomb/Bondi mass and angular aspect ;
- Goldstone/soft modes ;
- memory ;
- corner terms ;
- flux balance.

**Question :** existe-t-il un source-target/oriented groupoid implementation du JSG qui reproduit les translation/Lorentz charges sans demander une unique symplectic character sur tout le BMS phase space ?

### OQ-009 — Generic nonlinear boost / center-of-mass readout

Le centered Kerr benchmark a `K_i=0`. Calculer le generic RT boost/center-of-mass charge under the sheet map, including subleading parity-sensitive metric coefficients.

### OQ-010 — NUT / dual / torsion boundary sectors

Le standard torsion-free zero-NUT Holst sector passe. Tester les sectors où dual charges, torsion or nontrivial corner data may make the `E delta Gamma` boundary term physical.

---

## P1 — Global reduced geometry

### OQ-011 — Stratified/fibered Layer-I object

Le current evidence favors a stratified/fibered reduced groupoid over hard, soft, Coulomb, cosmological and boundary strata rather than one uniform global symplectic involution.

Construct or refute that object explicitly.

### OQ-012 — Global source-foliation / Gribov / caustics

The local source-target embedding and York/FP sections are only patchwise. Determine transition functions, zero modes, Gribov-like failures and caustics.

### OQ-013 — Kerr strong-field fibre arrows

Benchmark exact `(M,a)->(-M,-a)`, `J->J` beyond asymptotic weak field and determine whether the readout graph remains smooth/invertible on controlled strong-field patches.

---

## P1 — Matter / observables

### OQ-014 — Own-sheet geodesics with finite backreaction

Verify that fully reduced finite corrections remain ordinary gravitational self-force in each physical readout rather than a nonminimal fifth force.

### OQ-015 — Yang–Mills

Extend the one-parent/readout tests to Yang–Mills after the Lorentz-spin-current branch is clarified.

### OQ-016 — Cosmological observables

If the local parent closure continues to pass, compute growth/transfer functions, lensing/probe geodesics, tensor phases and dust/radiation transitions. Published Janus source laws remain benchmarks, not imposed identities.

---

## P1 — Relation au corpus Janus

### OQ-017 — Historical source laws as benchmarks

Compare quantitatively the derived source map with published dust/radiation factors such as `V=W=1`, `V=b/a`, `W=a/b` in the precise source conventions where they appear.

### OQ-018 — Published pull-over maps

Identify precisely which pull-overs / bivariations / conjugations are actually in Petit–Souriau–Janus sources and which belong only to this completion.

---

## P2 — Routes à ne pas rouvrir sans hypothèse explicitement changée

Already `REFUTED` in documented classes:

- two independent EH/GR kinetic sectors without an explicit degeneracy mechanism ;
- metric-only local natural antipode ;
- fixed/state-independent inverse soldering as generic dynamics ;
- exact bivariation + two generic vacuum Einstein constraints ;
- regular finite-jet same-slice gauge-even / physical-odd one-state lift ;
- generic horizontal momentum-dependent two-matter readout repair ;
- pure-gravity regular auxiliary repair of that mixed-matter obstruction ;
- direct local cross-matter action preserving exact independent own-sheet matter dynamics ;
- Bianchi/zero-divergence alone as unique nonlinear selector ;
- FLRW closure alone as nonlinear selector ;
- full linear antipode on parent gauge directions ;
- stationary exact hard reversing symmetry after the nonzero five-graviton resonance test ;
- a second kinetic Lorentz connection merely because `e_-!=e_+` in the KG compatibility class ;
- pointwise extension of the pure-spin `p_-^par=+p_+^par` sign to all mixed mass-spin orders ;
- treating mixed Cartan compatibility itself as the remaining KG P0 after its exact auxiliary elimination.

---

## P3 — QFT

Paused as a completion claim. Existing no-gos remain active for standard positive-energy Hilbert/Fock implementations with naive opposite spin-2 coupling or backward-common-energy minus kets. No classical PASS is promoted to quantum consistency.
