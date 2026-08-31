# STATUS — Born–Janus

**Date canonique : 2026-08-31**

## État en une phrase

La piste classique reste **ONE gravitational phase space + TWO physical metric readouts + ONE parent Diff/Lorentz**, mais plusieurs classes plus fortes sont maintenant fermées. En particulier, la combinaison `deux matières indépendantes + readouts momentum-dependent + deuxième contrainte Einstein vacuum générique` produit un no-go HDA à 2PM, même après un regular pure-gravity Dirac repair. La branche survivante minimale est désormais :

\[
\boxed{
\text{ONE parent Holst/GR}
+\text{TWO configuration-only physical readouts}
+\text{relational/embedding structure}
}
\]

avec le readout minus **composite** et non soumis à une deuxième équation Einstein fondamentale générique.

## Résultats consolidés récents

### 1. Exacte Eq.(14) Janus 2015

`SOURCE_JANUS`: la règle variationnelle contravariante est donnée comme `delta g_+^{-1}+delta g_-^{-1}=0`.

`PROVED_HERE`: elle s'intègre en `g_+^{-1}+g_-^{-1}=Q0`; pour `Q0` fixe non nul, la feuille n'est pas background-free Diff-invariante.

`REFUTED`: `exact Eq.(14) + deux contraintes Einstein vacuum génériques` échoue déjà sur un benchmark TT à 2PM.

### 2. One-parent source sign

Pour

\[
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-],
\]

la variation parentale est

\[
(Dg_+)^\dagger\Pi_++(Dg_-)^\dagger\Pi_-.
\]

Sur le tangent physique odd, `Dg_-=-Dg_+` donne

\[
\boxed{T_+-T_-}
\]

avec les deux actions matière de même signe. `PROVED_HERE`.

### 3. Matter-stress clock no-go

`PROVED_HERE`: un clock intrinsèque gravity-only de type York/CMC reçoit une dérive dépendant du stress spatial des deux matières. Des états KG avec mêmes `(rho,j)` peuvent avoir des stresses spatiaux différents couvrant localement tout `Sym^2`.

Sous les hypothèses documentées :

\[
\boxed{
\text{no universal gravity-only intrinsic unit normal clock}
}
\]

pour arbitraire matière KG indépendante. La bonne échappatoire propre est le **pure-gauge parametrized embedding clock**, qui ajoute une paire + une contrainte first-class mais aucun DOF physique.

### 4. Mixed two-matter Poisson obstruction

Pour des readouts dépendant du momentum, définir

\[
\Pi_{+-}:=\{q_+,q_-\}_G.
\]

La stress-polarization à `(rho_\pm,j_\pm)` fixes donne comme condition nécessaire HDA

\[
\boxed{N\Pi_{+-}M-M\Pi_{+-}N=0}
\]

sur le full physical stress space. Donc la partie nonlocale stress-visible de `Pi_+-` doit disparaître.

Pour

\[
q_\pm=q_0\pm Q+C_2[Q,P]+\cdots,
\]

la partie mixed voit `Sym(D_PC_2)`, les self-brackets voient `Alt(D_PC_2)`.

### 5. 2PM separable two-matter no-go

La contrainte vacuum 2PM précédemment obtenue

\[
R^{(1)}[C_2]=P^2-R^{(2)}[Q,Q]
\]

force une réponse momentum-quadratique inverse-différentielle. Mais HDA avec deux matières indépendantes force `D_PC_2` order-zero/ultralocal dans la classe séparable gravity-only-descriptor.

Donc :

\[
\boxed{
\text{one standard gravity pair}
+\text{two separable matters}
+\text{gravity-only pull-over}
+\text{both generic vacuum Einstein readout constraints}
}
\]

est `REFUTED` sous les hypothèses du théorème.

### 6. Regular pure-gravity Dirac rescue

Un auxiliary second-class pure-gravity peut modifier la symplectic form réduite sans ajouter de DOF. Mais dans un regular perturbative reduction avec le standard local GR/Holst linear limit, sa première correction du Poisson tensor est antisymétrique et ne peut annuler la partie symétrique nonlocale du mixed readout bracket.

Le kernel quadratique momentum ne peut pas non plus cacher sa nonlocalité dans un skew operator.

Donc le **regular pure-gravity auxiliary Dirac repair** de la classe ci-dessus est lui aussi `REFUTED`.

### 7. Changement minimal d'hypothèse

Nouvelle branche `CONJECTURE` : garder une seule équation Einstein/Holst parentale et deux readouts physiques, mais ne plus imposer `G[g_-]=0` comme deuxième équation fondamentale générique.

Les exacts Schwarzschild `M -> -M` et Kerr `(M,a)->(-M,-a)` peuvent alors survivre comme **benchmark solution submanifolds** sans seconde donnée de Cauchy.

Le FLRW publié doit être **re-dérivé** dans cette nouvelle classe, pas importé automatiquement.

### 8. Configuration-only readouts

Si

\[
D_Pq_+=D_Pq_-=0,
\]

alors les gravity-induced mixed/self matter Poisson brackets disparaissent identiquement. `PROVED_HERE`.

Cela évite le no-go `T_+T_-` qui frappait les common readouts momentum-dependent.

Mais un local metric-only natural map avec physical tangent `-I` reste `REFUTED`; il faut donc structure relationnelle/embedding/nonlocale/bord.

### 9. Inverse soldering exact

Pour

\[
q_-=s^Tq_+^{-1}s,
\qquad A=q_+^{-1}s,
\]

à `s` fixe sur la variation physique :

\[
\delta q_-=-A^T\delta q_+A.
\]

La lift anti-cotangent exacte est

\[
\boxed{\pi_-=A^{-1}\pi_+A^{-T}},
\]

avec

\[
R_s^2=I,\qquad R_s^*\Omega=-\Omega.
\]

Le numérateur cinétique DeWitt est invariant exactement. Avec

\[
J_s=\sqrt{\det q_-/\det q_+},
\]

la kinetic density scale comme `J_s^{-1}` et le pull-over

\[
\boxed{N_-=J_sN_+}
\]

fait coïncider exactement les kinetic Hamiltonian blocks.

Le défaut GR restant est purement configurational :

\[
\boxed{\mathcal V_s[q]=J_s^2R[q_-]-R[q_+].}
\]

Le source chain-rule exact vaut

\[
\boxed{T_{eff}=T_+-JAT_-A^T},
\]

et redonne `T_+-T_-` au common background.

### 10. Fixed/pure-gauge soldering fermé

`REFUTED`: un positive symmetric `s` pure-gauge/state-independent transporté indépendamment du physical momentum ne peut être un generic normal-natural GR deck. Après kinetic matching, le Hamiltonian reaction est vertical; cela force `dot s=0`, puis exigerait

\[
J_s^2R[sq^{-1}s]=R[q],
\]

ce qui échoue déjà pour un benchmark conformal.

`REFUTED`: fixed homogeneous soldering ne reproduit pas la generic published Janus FLRW opposite-acceleration pair.

`PROVED_HERE`: si `s` est laissé totalement libre, inverse soldering devient tautologique car

\[
\boxed{s=q_+\#q_-}
\]

est l'unique positive symmetric solution. Donc **dynamic soldering existence n'est pas une sélection dynamique**.

## Architecture survivante actuelle

\[
\boxed{
S_{BJ}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-]
}
\]

avec :

- une seule paire gravitationnelle physique;
- deux matières indépendantes;
- une seule Diff/Lorentz parentale;
- pure-gauge parametrized embedding clocks autorisés sans DOF physique;
- physical readouts de préférence configuration-only dans le hard bulk;
- `q_-=F_X[q_+]` avec `F_X` relationnel/embedding/nonlocal, pas metric-only local;
- physical tangent odd, gauge tangent even;
- pas de seconde generic vacuum Einstein equation pour `g_-` dans la branche actuelle.

## Verrou P0 actuel

Construire ou réfuter un vrai

\[
\boxed{q_-=F_X[q_+]}
\]

configuration-only et Diff/embedding-equivariant, avec

\[
P_{phys}DF_XP_{phys}=-I,
\]

et tester les deux falsificateurs géométriques :

\[
\boxed{\mathfrak E_{-,N}[F_X]=0}
\]

et

\[
\boxed{P_{phys}\widehat{\mathfrak F}_{N,M}[F_X]=0}
\]

pour tous lapses compact-support.

Un résidu physique non nul ferme cette branche. Une solution donnerait la première construction locale nonlinear réellement viable atteinte par le projet.

## QFT

Toujours en pause jusqu'à fermeture/no-go du parent classique.

## Dernières notes détaillées

- `research/derivations/2026-08-30_matter_stress_clock_no_go.md`
- `research/derivations/2026-08-30_two_matter_mixed_poisson_obstruction.md`
- `research/derivations/2026-08-30_separable_two_matter_2pm_no_go.md`
- `research/derivations/2026-08-30_regular_auxiliary_dirac_no_go.md`
- `research/derivations/2026-08-31_one_parent_composite_benchmark_survival.md`
- `research/derivations/2026-08-31_inverse_soldering_anticotangent_dewitt_lapse.md`
- `research/derivations/2026-08-31_inverse_soldering_pure_gauge_transport_no_go.md`
- `docs/claim_deltas/2026-08-31_matter_dirac_one_parent_soldering_delta.md`
