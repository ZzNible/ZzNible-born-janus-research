# STATUS — Born–Janus

**Date canonique : 2026-09-11**

## État en une phrase

La piste survivante reste : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, auxiliaires embedding/FP/localizer/compatibility à zéro DOF**. La HDA locale explicite passe jusqu’à `O_2`; le normal form local Abelianisé/full-FP admet une extension forcée `O_3`, le transport FP reste dans `Psi^0` sur le patch intérieur sous les hypothèses documentées, et la localisation finie n’ajoute pas de paire gravitationnelle. Le nouveau résultat discriminant est que le **strict homogeneous configuration-only reference-leaf readout échoue sur le facteur radiatif Janus**, mais que l’ancienne interpolation projective inverse-coframe fournit exactement le normal source Jacobian manquant. La frontière P0 est désormais double : (S) réaliser cette transvection projective dans la 4-form Cartan/Holst source-target sans la réduire à une simple réécriture canonique ; (E) construire/fixer l’endpoint physique `b=mathcal B[z]` qui satisfait les observables cosmologiques relationnels Janus sans seconde donnée de Cauchy.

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

## 3. Dynamic soldering / inverse-coframe

La factorisation métrique dynamique reste

\[
g_\pm=s^{1/2}e^{\pm X}s^{1/2},
\]

avec `s` pair et `X` impair sous le deck dans le secteur odd. Inverse-soldering, positivity et involutivity ne sélectionnent pas seuls les jets non linéaires.

`REFUTED` : un midpoint/soldering fixe ou la seule involutivité détermine la nonlinear dynamics.

L’inverse-coframe projectif constitue désormais la meilleure structure normal/source candidate :

\[
\boxed{\mathcal K=e_+^{-1}-e_-^{-1},\qquad
e(v)^{-1}=e_+^{-1}-v\mathcal K.}
\]

Il a une loi de composition additive en `mathcal K`, un inverse obtenu par `mathcal K\mapsto-\mathcal K`, et un companion one-Lorentz déjà audité.

`PROVED_HERE` pour ces propriétés locales/canoniques ; rôle fondamental exact `CONJECTURE`.

---

## 4. Local HDA / FP jusqu’à `O_3`

Sur le regular nonzero-mode FP patch, une seule paire ADM/Holst, deux KG canoniques, physical spatial readouts configuration-only sur la reduced slice, same-parent descriptor pull-over et fixed boundary prescription :

\[
\boxed{\mathcal O_2^{ref}=0}
\]

modulo Gauss/Diff/structure-function representative.

`PROVED_HERE`.

Le frozen cubic `Q^2P` readout commutator n’est pas le full-FP physical selector de `f_3`. Avec l’exact companion descriptor/FP,

\[
\boxed{\delta_0C_{3,new}[f_3]=0.}
\]

`REFUTED` : le frozen Fourier/Hodge range sélectionne immédiatement le physical `f_3`.

Dans les normalized Abelianized FP coordinates `(T^A,P_A;x)`, le source forcé

\[
S_3=-[C_1,C_2]_{def}
\]

est `d_T`-closed et admet

\[
\boxed{(C_3^{forced})_A(T)=\int_0^1ds\,sT^BS_{3,BA}(sT),}
\]

avec

\[
d_TC_3^{forced}=S_3,\qquad C_3^{forced}|_{T=0}=0.
\]

`PROVED_HERE` : **local formal gauge-connection `O_3` PASS** dans ce normal form.

`REFUTED` : un nonzero pre-`C_3` anchor curvature est déjà un final local no-go.

---

## 5. `Psi^0` et rang local

Si le York/CMC FP matrix est elliptique d’ordre `2`,

\[
M^{-1}\in\Psi^{-2}_{cl},
\qquad D^nM^{-1}\in\Psi^{-2}
\]

à ordre perturbatif fini tant que les variations de `M` restent d’ordre `<=2`. Les normalized projectors restent `Psi^0`.

Sous `f_2\in\Psi^0` et après extraction du standard HDA/Diff representative,

\[
S_3^{red}\in\Psi^0_{cl}
\quad\Longrightarrow\quad
C_3^{forced}\in\Psi^0_{cl}.
\]

`PROVED_HERE` sur le patch intérieur classique sous les hypothèses indiquées.

Chaque occurrence finie de `M^{-1}` peut être localisée par un graphe elliptique second-class. En combinant FP localizers, readout graph, torsion compatibility et embedding/York-CMC :

\[
\boxed{\iota^*\Omega_{aux,total}=0,\qquad
\Omega_{red}^{grav}=\Omega_{Holst}^{parent}.}
\]

Donc pas de seconde paire gravitationnelle à finite `O_3` dans la classe KG testée.

`PROVED_HERE` localement.

---

## 6. Source Janus poussière/radiation : cible exacte

Le corpus 2021 utilise un common chronological marker pour les deux FLRW et donne :

\[
V=W=1\quad\text{(dust)},
\]

\[
V=b/a,\qquad W=a/b\quad\text{(radiation)}.
\]

`SOURCE_JANUS`.

Après extraction du ratio de volume `J=(b/a)^3`, un stress pullback métrique isotrope universel linéaire en `(rho,p)` est fixé par ces deux endpoints :

\[
\boxed{\Upsilon=\rho+3(\Omega-1)p,\qquad \Omega=b/a.}
\]

Ainsi pour `p=w rho`,

\[
\boxed{\Upsilon_w=[1+3w(\Omega-1)]\rho.}
\]

`PROVED_HERE` comme unique interpolation stress-linéaire des deux endpoints.

`REFUTED` : `(b/a)^{3w}` est l’extension universelle imposée par une metric chain rule ; elle ne coïncide automatiquement qu’aux endpoints audités.

---

## 7. No-go du strict homogeneous configuration-only reference leaf

Si le physical homogeneous minus readout est seulement `b=b(a)` et l’equivariant reference-leaf lift est le same-time Diff lift, alors exactement

\[
g_-=-N^2dt^2+b^2(a)\gamma,
\]

et donc

\[
\partial_Nb=0,\qquad \partial_NN_-=1.
\]

Après extraction de `J`, le source factor vaut alors

\[
\boxed{\Upsilon_w^{ref}=1}
\]

pour tout perfect fluid. Dust passe ; radiation échoue si `a\neq b`.

\[
\boxed{\texttt{REFUTED: strict homogeneous configuration-only reference-leaf reproduit le facteur radiatif }b/a.}
\]

Un naked lapse/clock jet peut produire le coefficient algébriquement mais introduit génériquement un horizontal source-foliation defect. Un simple multiplicative global York coefficient échoue aussi dans le bracket mixte zéro/nonzero-mode s’il n’est pas accompagné de la transformation complète de la HDA.

`REFUTED` dans ces sous-classes.

---

## 8. Projective inverse-coframe : Layer S source-normal PASS

Dans l’isotrope,

\[
e_+=aI,\qquad e_-=bI,
\]

la projective interpolation donne

\[
\boxed{b(v)=\frac{a}{1-v(1-a/b)}.}
\]

À `v=1`,

\[
\partial_v\log b=\Omega-1.
\]

Comme `v=\dot T/N` dans le homogeneous normal benchmark,

\[
N\partial_Nv=-v,
\]

donc

\[
\boxed{B:=N\partial_N\log b=1-\Omega.}
\]

À fixed inverse-coframe separation,

\[
\boxed{D:=(a/b)\partial_ab=\Omega.}
\]

Avec common-time temporal block `A=1,C=0`, on obtient exactement

\[
\boxed{(A,B,C,D)=(1,1-\Omega,0,\Omega),}
\]

et donc la cible dust/radiation.

`PROVED_HERE`.

La formule anisotrope candidate est

\[
h-h_v=\sqrt{q_-}\,[\rho+S^i{}_j(\Omega^j{}_i-\delta^j{}_i)].
\]

`PROVED_HERE` dans le benchmark canonique ; **pas `SOURCE_JANUS`**.

---

## 9. Canonical transvection : HDA inheritance, mais avertissement physique

Pour

\[
G=\int TF,\qquad U=e^{ad_G},
\]

un canonical/Poisson automorphism satisfait

\[
\{UA,UB\}=U\{A,B\}.
\]

`KNOWN_THEOREM`.

Donc la transvection complète de tout le constraint/descriptor system hérite de la fermeture du base parent au même ordre testé. Le naked coefficient mixed-mode no-go ne s’applique pas à cette image complète.

`PROVED_HERE` au niveau canonique/formel sous admissibilité de `G`.

Mais si contraintes **et tous observables** sont transformés ensemble, il s’agit d’une théorie canoniquement isomorphe.

\[
\boxed{\texttt{REFUTED: obtenir }V=b/a\texttt{ dans un constraint representative suffit à prouver le Janus physique.}}
\]

Il faut un anchored physical readout observable.

---

## 10. Layer E : endpoint cosmologique relationnel

Pour le radiation branch 2021, poser

\[
K=|\chi E|/3>0.
\]

Les first integrals sont

\[
\boxed{\dot a^2=1-K/a^2,\qquad
\dot b^2=1+K/b^2.}
\]

`SOURCE_JANUS` après l’abréviation `K`.

Si, le long d’une one-parent trajectory,

\[
b=B(a),
\]

alors

\[
\boxed{(B')^2(1-K/a^2)=1+K/B^2.}
\]

`PROVED_HERE`.

Cette ODE a des solutions locales pour chaque boundary value regular ; elle ne requiert donc pas logiquement une seconde homogeneous canonical pair, mais elle ne fixe pas non plus l’endpoint map.

`PROVED_HERE` comme representability statement.

---

## 11. No-go de l’involution configurationnelle à fixed point

Si on exige en plus une one-variable involution

\[
B(B(a))=a
\]

avec fixed point regular `B(a_*)=a_*`, alors

\[
(B'(a_*))^2=1.
\]

La radiation transport equation exige au même point

\[
(B')^2=\frac{1+K/a_*^2}{1-K/a_*^2},
\]

qui n’est pas `1` pour `K>0`.

\[
\boxed{\texttt{REFUTED: differentiable configuration-only one-variable involution avec common regular fixed point reproduit la radiation nontriviale.}}
\]

Cela ne refute pas le deck phase-space/fibered actuel.

---

## 12. Quadrature explicite de la radiation

Sur les expanding branches, les first integrals s’intègrent en

\[
\boxed{a^2=\tau^2+K,}
\]

\[
\boxed{b^2=(\tau+\delta)^2-K,}
\]

avec un relative time-origin modulus `delta`.

Donc

\[
\boxed{
B_\delta(a)=
\sqrt{\left(\sqrt{a^2-K}+\delta\right)^2-K}
}
\]

sur le domaine réel choisi.

`PROVED_HERE`.

La quantité

\[
\boxed{\delta=\sqrt{b^2+K}-\sqrt{a^2-K}}
\]

est constante sur cette branch.

Les equations de radiation ne fixent pas `delta`. Dans une one-parent completion, `delta` ne doit pas devenir une nouvelle donnée de Cauchy gravitationnelle ; il doit être fixé/transporté par Born/soldering/JSG/global matching ou traité comme branch datum non-dynamique.

`PROVED_HERE` pour l’underdetermination ; mécanisme de sélection `OPEN`.

Un common point vérifie

\[
2\delta\tau+\delta^2=2K.
\]

Pour `delta=0,K>0`, aucun common point ; pour fixed nonzero `delta`, au plus un sur une monotone branch.

`PROVED_HERE`.

---

## 13. Lean formalization status

Existing kernel-checked modules continue to cover constrained variation, gauge grading/reflection, flat Bianchi kernel and TT kinetic algebra.

Nouvelle formalisation :

- `BornJanus/ProjectiveRadiation.lean` — projective interpolation/source-factor algebra. Une première CI a exposé des erreurs Lean purement formelles (`noncomputable`, proof cleanup) ; elles ont été corrigées, nouvelle CI en cours. **Ne pas marquer kernel-checked avant green.**
- `BornJanus/CanonicalTransport.lean` — l’abstract bracket-automorphism transport a compilé dans le job CI qui a échoué ensuite sur `ProjectiveRadiation`; le module lui-même est donc **Lean kernel-checked**.
- `BornJanus/RelationalRadiation.lean` — relational transport et fixed-point algebraic contradiction, CI en attente.
- `BornJanus/RadiationQuadrature.lean` — quadrature algebraic identities, CI en attente.

Lean valide ici les noyaux algébriques explicitement encodés ; il ne valide pas par magie la Diff geometry, l’interprétation physique, les hypothèses de source ni les théorèmes fonctionnels non encodés.

---

## 14. Current P0 ladder

### P0-A — Manifest projective Cartan/source-target current

Construire la 4-form/3-form current qui réalise la normal projective transvection

\[
e(v)^{-1}=e_+^{-1}-v\mathcal K
\]

avec le existing zero-DOF embedding sector, one Diff/Lorentz, et vérifier son direct Legendre transform/rank.

### P0-B — Endpoint physical selector

Construire `b=mathcal B[z]` sur le one-parent phase space et imposer le relational radiation residual

\[
\mathcal R_{rad}=(X_H\mathcal B)^2-1-K/\mathcal B^2=0.
\]

Fixer la transverse/boundary datum (`delta` in the explicit homogeneous branch) par une structure Born/soldering/JSG/strong-field/global indépendante.

### P0-C — Dust/radiation transition

Comparer le même endpoint map à la matter/dust branch et déterminer une matching law pour le passage entre régimes. Ne pas choisir `delta` après coup pour chaque solution sans principe.

### P0-D — Boundaries / zero modes / Gribov

Étendre le FP/localizer calculus aux physical boundaries, zero modes and patch transitions.

### P0-E — QFT seulement après théorie classique fixée

Vacuum stability, unitarity, positive-energy representation et soft-graviton consistency restent ouverts.

---

## Latest canonical derivations

- `research/derivations/2026-09-11_O3_radial_homotopy_FP_extension_and_local_formal_PASS_32_iteration_pass.md`
- `research/derivations/2026-09-11_full_classical_Psi0_FP_transport_and_finite_O3_localization_34_iteration_pass.md`
- `research/derivations/2026-09-11_exact_source_target_equivariant_4form_family_and_direct_Legendre_audit_40_iteration_pass.md`
- `research/derivations/2026-09-11_homogeneous_reference_leaf_radiation_no_go_and_minimal_soldering_escape_34_iteration_pass.md`
- `research/derivations/2026-09-11_projective_inverse_coframe_revived_O3_transvection_and_physical_equivalence_audit_38_iteration_pass.md`
- `research/derivations/2026-09-11_anchored_relational_radiation_endpoint_transport_and_involution_no_go_32_iteration_pass.md`
- `research/derivations/2026-09-11_radiation_common_time_quadrature_explicit_endpoint_family_28_iteration_pass.md`

Older frozen Fourier/Hodge diagnostics remain mathematically valid but are not the immediate full-FP physical `O_3` selector.
---

## 15. Primordial symmetry-breaking delta — fixed-era equations are not the missing instability

Testing the source-stated primordial instability against the published fixed-constant homogeneous equations gives a sharp separation. With

`A=sqrt(ab)`, `q=(1/2)log(a/b)`, `H=dot A/A`, `C=4pi G/c^2`,

matter gives exactly

`q_ddot+2H q_dot=-CE A^(-3) cosh(3q)`,

and the source-audited 2021 radiation branch gives

`q_ddot+2H q_dot=kappa_R A^(-4) cosh(4q)`, `kappa_R=|chi E|/3>0`.

The earlier `A^-2 cosh(2q)` formula came from the discrepant printed 2025 equation `a a_ddot=-CE`; the repository had already proved that printed law is not equivalent to the internally consistent 2021 radiative system. The primordial conclusion is unchanged: nonzero signed charge directly drives the symmetric locus, while the neutral fixed-charge sector supplies no spontaneous negative quadratic term.

`PROVED_HERE`.

For `E!=0`, `q=0` is directly driven and is not a symmetric equilibrium. For `E=0`, both reduce to `A^2 q_dot=const`; the displayed fixed-era source dynamics contains no negative quadratic odd Hessian. Therefore the exponential instability explicitly anticipated by Petit--Margnat--d'Agostini must, if the completion is to reproduce it, arise from genuinely additional **variable-constants coupled parent dynamics**.

`REFUTED`: the published fixed-constant FLRW equations already realize that spontaneous symmetric exponential instability.

The new P0 calculation is therefore coefficient-complete: derive the constrained one-parent odd quadratic form

`H_odd^(2)=A_kin P^2/2+B_pot Q^2/2`

on the fully symmetric variable-constants background, prove `Q` is physical rather than gauge, require `A_kin>0`, and determine the sign of `B_pot`. The desired instability requires `B_pot<0` (or another explicitly derived physical unstable eigenvalue) and a dynamical shutoff when constants stabilize.

Mechanism: `CONJECTURE`; source statement of exponential instability/shutoff: `SOURCE_JANUS`.

### 15.1 Homogeneous DOF correction

The new odd-Hessian target must **not** be read as a new pure-gravity FLRW scalar. The existing homogeneous Dirac audit gives zero reduced pure-gravity isotropic phase-space dimension after one regular scalar constraint.

`REFUTED`: adding a new reduced pure-gravity homogeneous `(Q,P)` as the minimal instability carrier while preserving the one-graviton architecture.

The surviving minimal target is a deck-odd eigenmode of the **total reduced gravity+matter system**. The two own-sheet matter sectors provide relational homogeneous degrees without a second graviton. On a regular gauge-fixed quadratic patch, constrained gravitational elimination can contribute through the Schur complement `M_eff=M-L^T K^-1 L`, so a negative odd physical eigenvalue can in principle be gravity-mediated without any primitive direct cross-matter action.

Dirac count: `PROVED_HERE`; Schur-complement mechanism: `KNOWN_THEOREM`; actual negative eigenvalue in Born--Janus: `CONJECTURE`/`OPEN`.

Immediate P0 is now to compute that total-sector odd eigenvector and its reduced kinetic/Hessian signs on the fully symmetric variable-constants precursor.

### 15.2 Primordial amplification can be relational, not a new canonical mode

The already-derived radiation reduced phase space provides a physical gravity+fluid pair `(D,tau)` with anti-symplectic deck `(D,tau)->(-D,tau)`. Therefore the primordial relative geometry may be reconstructed as a deck-odd readout

`Q_rel(D,tau)=D f1(tau)+O(D^3)`

without introducing any new homogeneous gravitational pair.

For a generic variable-constants relational law `Q_rel'=alpha Q_rel+beta D`, the Jacobi coefficient obeys `f1'=alpha f1+beta`. Exponential growth of `exp(int alpha)` gives the source-stated amplification while preserving the one-parent DOF count.

`PROVED_HERE` as a normal-form/readout theorem; actual `alpha,beta` from Born-Janus remain `OPEN`.

The fixed-radiation fold gives exactly `f1=1/(2u^2)`, so the known post-transition sensitivity is algebraic rather than exponential. Under a no-surface-layer junction, the variable-constants amplifier must land continuously on this coefficient and its first normal derivative.

`REFUTED`: a negative homogeneous pure-gravity potential Hessian is necessary for the primordial instability. It is only one sufficient realization.

### 15.3 Clock warning for the claimed exponential primordial divergence

The 2025 print has `t_hat proportional a^(2/3)`, but its own horizon/clock/Appendix relations and the coherent 2021 derivation require `t_hat proportional a^(3/2)`. With `nu=log(t_hat/t_hat*)`, the coherent law is `a/a*=exp(2nu/3)`. Thus exponential versus power-law behavior is not time-reparametrization invariant, while the source orbital-cycle clock still makes `nu` operational up to positive affine normalization.

`PROVED_HERE` from the source scaling exponents.

Accordingly the primordial P0 must define a physical relational clock and compute the reduced Jacobi/linear-flow exponent after quotienting gauge directions. The source statement that the asymmetry arises exponentially remains `SOURCE_JANUS`, but it is not yet a gauge-invariant instability proof.

## 17. Source audit correction — 2025 generalized-gauge exponents

A direct source audit found that the 2025 printed scalings `t_hat,h_hat proportional a^(2/3)` are internally inconsistent. The same paper imposes `a proportional c_hat t_hat`, `c_hat proportional a^-1/2`, and derives `p_clock proportional a^(3/2) proportional t_hat`; these force `t_hat proportional a^(3/2)`. Its Appendix Schrödinger relation then forces `h_hat proportional a^(3/2)`. This agrees with the 2021 generalized-gauge derivation. `PROVED_HERE` for the inconsistency and forced exponents; typo diagnosis `CONJECTURE`.

Therefore old claims using `h,t` weight `2/3` are corrected: with `q=(1/2)log(a_+/a_-)`, `h_+/h_-=t_+/t_-=e^(3q)`. For `nu=log(t_hat/t_hat*)`, `Q_rel=(1/3)(nu_+-nu_-)`, not `3/4`.

Separately, the canonical fixed-radiation benchmark is the internally consistent 2021 system, giving `q_ddot+2Hq_dot=kappa_R A^-4 cosh(4q)`. The earlier `A^-2 cosh(2q)` formula is refuted as a benchmark because it inherited the already-documented discrepant 2025 radiation equation.

## 18. Primordial kernel theorem — the instability must break relative generalized gauge

With the corrected source weights, the generalized-gauge tangent of each uncoupled sheet is a Jacobi zero mode. If the full cross-coupling were invariant under the two sheet scalings separately, the relative tangent `(v,-v)` would remain a zero mode. Therefore a genuine primordial relative instability in this class requires a coupling that preserves at most the **diagonal/common** generalized-gauge scaling. `PROVED_HERE` under the stated covariance hypotheses.

The existing projective inverse-coframe variable supplies a minimal deck-even relative invariant without adding a canonical pair: in isotropy `K=-2A^-1 sinh(q) I_3` and `Irel=(A^2/12)tr(K^T K)=sinh^2 q`. A reduced term `U_rel=mu(C) Irel+...` would have Hessian `2mu(C)` at symmetry. Its sign is not fixed by inverse-coframe kinematics: deriving `mu(C)` from the one-parent source-target action is now the sharp P0 target.

## 18. Rediscovered 2007 source instability — useful target, but singular-origin caveat

The CITV 2007 Janus precursor explicitly writes a symmetric branch `R_+=R_-=v x` and calls it unstable. Linearizing its two scale-factor equations in the relative logarithm `q=(1/2)log(R_+/R_-)` gives

`q''+2q'/x-6q/(v^3 x^3)=0`.

`SOURCE_JANUS` for the old equations/instability statement; linearization `PROVED_HERE`.

The exact linear solutions are modified-Bessel branches `x^-1/2 I1(mu/sqrt x)` and `x^-1/2 K1(mu/sqrt x)`. Thus the old system really contains a negative relative restoring coefficient, but `x=0` is an irregular singular point. At any regular `x0>0`, exactly symmetric Cauchy data remain exactly symmetric by uniqueness.

`REFUTED`: the 2007 statement alone proves deterministic spontaneous symmetry breaking from regular exactly symmetric Cauchy data.

In the logarithmic marker `N=log x`, the equation becomes `q_NN+q_N-(6/v^3)e^-N q=0`, so it is not yet the constant-exponent operational-cycle instability announced in 2025. Nevertheless it is now a concrete historical **target Jacobi sign** that the one-parent completion should reproduce or explain without importing the old two-spin-2 architecture.
## 19. Historical source breakthrough — CITV 2007 already contains an explicit relative instability

A primary-source audit found that Petit--d'Agostini (CITV 2007) explicitly wrote a coupled two-scale-factor system with symmetric solution `R_+=R_-=vx` and called it unstable. Linearizing its deck-odd relative logarithm gives exactly `q''+2q'/x-6q/(v^3x^3)=0`. `SOURCE_JANUS` for the equations/instability statement; linearization `PROVED_HERE`.

The exact odd solutions are modified Bessel branches. The regular branch `x^-1/2 K_1(mu/sqrt x)` is exponentially flat at the singular origin: all finite jets vanish there, so even C-infinity symmetry data at `x=0` do not determine its amplitude. This gives a mathematically concrete singular-boundary symmetry-breaking mechanism, but not a predictive regular-Cauchy instability. `PROVED_HERE`.

A new discriminator is stronger: the regular 2007 branch has positive logarithmic slope for all `x>0`, whereas the audited expanding 2021 radiation sensitivity `f1_rad=1/(2u^2)` has slope `-2/u`. Therefore a direct C1 identification across a same-orientation monotone transition is impossible. `PROVED_HERE` under the stated anchored identification. The primordial operator must change before radiation or the transition/readout map must contain additional justified structure.

## 20. Half-density primordial interaction — first genuine one-parent potential candidate

The exact CITV-2007 nonlinear relative profile is

`U_2007=(2/3A)[1-cosh(3q)]`.

Using `sigma=log(nu_+/nu_-)=6q`, the covariant density obeys the exact identity

`nu0[1-cosh(sigma/2)] = -(1/2)(sqrt(nu_+)-sqrt(nu_-))^2`.

This converts the historical half-angle cosh into a canonical negative square of the two volume half-densities. `PROVED_HERE`.

A diagonal scale compensator `phi` permits the one-parent candidate

`S_1/2=(2/3) int nu0 phi^4 [1-cosh(sigma/2)]`.

In the source gauge `phi=A^-1` it reproduces the full old relative potential profile exactly, is deck-even, common-Diff invariant, primitive-TT blind in the exponential trace split, and adds no second curvature kinetic sector. This remains **our completion candidate**, not published Janus.

A stronger audit shows that on `phi!=0`, `e_tilde=phi e` removes the compensator exactly: the gravity sector is ordinary Holst and the determinant interaction is independent of `phi` in invariant coframes. Hence the compensator itself adds no physical scalar pair, but its apparent `A^-4` running is gauge rather than a new physical coupling. `PROVED_HERE`.

The restricted ADM scalar-bracket test also passes: an ultralocal configuration potential adds no new scalar-scalar HDA term by antisymmetry. With the already-required regular Diff-equivariant graph/localizer reduction, this interaction is not an independent HDA obstruction.

The new hard frontier is **freezeout plus reduced odd Hessian**. A pure Weyl/Stueckelberg compensator cannot physically distinguish a varying-constants phase from a frozen gauge representative. The switch must come from another gauge-invariant relational/constraint/boundary datum, and the full Schur-reduced gravity+matter odd mode must still have positive kinetic norm and transient negative Jacobi curvature.
## 20. Freezeout frontier sharpened — pure generalized gauge cannot switch the instability

Primary-source scalings now give a stronger no-go. On the exact variable-constants branch, `n a^3=const`, `lambda_C~a`, `v~c`, `Q_collision~a^2`, and the coherent clock scaling `t_*~a^(3/2)` imply that `d_h/lambda_C`, `v/c`, `ell_mfp/lambda_C`, and `tau_coll/t_*` are constant. These quantities may identify a matching surface but cannot autonomously cross a threshold while the exact generalized-gauge similarity remains valid.

More generally, for an exactly invariant parent action, physical Hessians at regular points of one generalized-gauge orbit are related by congruence; their inertia is unchanged. Therefore a physical deck-odd instability cannot turn off at finite time by pure gauge motion alone. `PROVED_HERE` under the stated regularity/equivariance hypotheses.

The minimal surviving route does not require another graviton or necessarily another field. Let the existing constrained gravity/readout block `(K,L)` couple to an existing physical matter/relational block `M`. After regular elimination, `M_eff=M-L^T K^-1 L`; for `K,M>0`, instability is equivalent to `lambda_max(M^-1/2 L^T K^-1 L M^-1/2)>1`. A transverse change of already-existing matter constitutive data could therefore provide a physical zero-new-gravity-DOF freezeout. This realization is `CONJECTURE` until the coefficient-complete blocks are derived.

Current P0 is OQ-050: compute this Schur eigenvalue across the primordial-to-radiation transition. QCD thermodynamic/crossover data are only a possible source of transverse constitutive variation, not a derived Janus mechanism.
## 21. Primordial correction pass — action sign, constrained Jacobi flow, and QCD-ready constitutive target

A sign audit corrected the half-density interaction: CITV-2007 has `U_2007=(2/3A)(1-cosh 3q)` in `L=T-U`, so the action term reproducing the old relative force is the **positive** half-density square `+(1/3)(sqrt(nu_+)-sqrt(nu_-))^2` in the current normalization. The previous negative square remains only the algebraic representation of `U_2007` itself.

A stronger variational audit also shows that the full nonlinear CITV-2007 `(A,q)` system is not generated by any regular natural two-coordinate Lagrangian, even with a general cross kinetic metric. Therefore the one-parent completion should retain its relative Jacobi sign as a historical benchmark rather than import the complete old nonlinear dynamics literally.

The freezeout criterion was sharpened again: a static Schur complement is exact only for stationary auxiliary elimination. A true gravitational constraint contributes the bordered term `-lambda^aD^2F_a`, and a primordial FLRW solution is nonstationary, so the final physical diagnostic is the reduced Jacobi propagator along the trajectory after constraint/gauge quotient.
The published generalized-gauge relative tangent is conformal: `g_±=exp(±2q)g0`. Exact radiation is traceless, so the simplest matter chain-rule `T:D^2g` vanishes on that tangent. A homogeneous algebraic instability from the common second jet therefore requires a transverse normal-anisotropic component `Delta_2=s_2-n_2`; in the current bare normalization radiation becomes negative only for `Delta_2>1`. The natural place to derive such a normal is the already-existing zero-DOF embedding/localizer, not a new physical aether/clock.

For a general isentropic EOS the own-sheet/common-jet curvature is now exact:

`B_m=2NV[9((rho+p)c_s^2-p)+n_2 rho-3s_2 p]`.

For a 4D-conformal common jet it becomes `2NV[9 C_s+c_2(rho-3p)]`. Thus a QCD-like trace anomaly is naturally a candidate **stabilizer** that grows as the medium leaves exact radiation, not the primordial instability source itself. At zero chemical potential the conserved variable can be entropy density, so primary lattice-QCD `p(T),rho(T),c_s^2(T)` are directly usable once the parent fixes the geometric coefficients.

The source temperature conversion was also corrected: `10^12 K ~=86 MeV`, while `10 TeV ~=1.16x10^17 K`. The Kelvin scale quoted in the source is therefore close to the QCD/hadronic regime, although identifying QCD as the Janus freezeout mechanism remains `CONJECTURE`.

Current P0: derive the zero-DOF normal common second jet `Delta_2`, then the coefficient-complete constrained nonstationary odd Jacobi flow, then test the lattice-QCD marginal equation. Do not add a new propagating order parameter unless this route is refuted.
A further observer/gauge audit narrows the normal-jet route. The zero-DOF embedding normal cannot be inserted primitively as `q^2 u_mu u_nu`, because it varies under the embedding first-class generators and would become preferred-frame physics. Also the raw coefficient `Delta_2=s_2-n_2` is chart-dependent under quadratic common scale/clock redefinitions. The invariant target is the full FP/constraint second-jet class modulo the first-jet tangent, i.e. its constraint-normal/second-fundamental-form projection, followed by the reduced Jacobi flow.

## 22. Clock-dressing no-go and second-class soldering frontier

A full adapted Legendre/Dirac audit now closes the remaining pure-clock loophole. For `L=Pi(dot T-N)-N h(dot T/N)`, the canonical reduction imposes the normalized clock velocity `v=1` and yields `C_red=P_T+h(1)`. In particular, the radiative rewriting `NQ_r/b=NQ_r/a-Q_r dot chi` is accompanied by the clock-momentum translation and reduces back to `Q_r/b`; it is not a new physical source law. `PROVED_HERE`.

Correction after the exact adapted-clock audit: the canonical form `C_can=P_T+h(1)` does **not** erase the projective source reaction, because the original gravitational momentum is `Pi=P_T+h_v(1)`. In the original gravitational scalar the source is `h-h_v`; for the projective isotropic extension this reproduces exactly dust `V=1` and radiation `V=b/a`. The transvection itself is HDA-covariant under the already-proved canonical-automorphism theorem, conditional on a base first-class parent. Second-class dynamic soldering/localizer remains useful as a possible reconstruction selector, but it is no longer the unique zero-DOF survivor. Current P0 is the base one-parent scalar/readout reconstruction and its invariant odd Jacobi flow, with the projective source transvection treated as a passed conditional layer rather than a new obstruction.
## 22. Correction and reconciliation — projective source transvection is a conditional HDA PASS

The exact adapted-clock reduction must be read with both identities `C_can=P_T+h(1)` and `Pi=P_T+h_v(1)`. The original gravitational scalar therefore sees `h-h_v`; for the projective isotropic extension this gives exactly dust `V=1` and radiation `V=b/a`. The earlier inference that canonicalization erases the radiation reaction is `REFUTED`.

A stored 2026-09-09 theorem then closes the first nonhomogeneous issue for the transvection itself: `U=exp(ad_G)`, `G=int T h_v`, is a canonical automorphism. Conditional on a base first-class parent, it preserves the HDA exactly and inherits the already-tested perturbative HDA PASSes. Hence the projective source reaction is **not** the current scalar-algebra obstruction.

The inverse-coframe projective variable `Kcal=e_+^-1-e_-^-1` already passes exact coframe reciprocity, cotangent reciprocity and one-parent Gauss covariance. The remaining hard object is the base reconstruction `mfrak[z],Kcal[z]` and one base scalar constraint before transvection.

Two new falsifiers narrow that base reconstruction. A regular locally eliminable gravity-only auxiliary collapses by IFT to the already-refuted instantaneous `(a,K)` class. Conversely an arbitrary regular second-class graph can be engineered to fit any normal jet, so existence of a matching auxiliary is nonpredictive. The surviving minimal route must therefore use an independently selected nonlocal/global/reference-leaf or boundary reconstruction with zero new Cauchy data.

Current P0: **OQ-054**, then OQ-050/OQ-051 for the physical primordial Jacobi flow. QCD remains downstream as a possible stabilizer once the parent fixes the invariant constitutive coefficients.
## 23. Anchored relational FLRW comparison passes through second order

The physical-equivalence caveat has now been tested at weak finite amplitude. On the deck-symmetric branch define `R=(1/2)log(a/b)` and `C=(1/2)log(ab/x^2)`. The one-parent dust and radiation candidates already derived reproduce exactly the same ODEs for the odd coefficient `r` and common nonlinear coefficient `S` as the audited Janus targets through `O(E^2)`. With the same physical anchor `R(T0),C(T0)`, ODE uniqueness gives identical `R(T),C(T)` through this order.

This is a genuine readout-level relational PASS, stronger than matching a canonically transvected source coefficient. It does not establish finite-amplitude equivalence. The next direct cosmological falsifier is OQ-055: compare the independently reconstructed one-parent readouts with the exact Janus time-of-flight relation `Theta_-(b;E)-Theta_+(a;E)=Delta` on a finite interval without fitting the readout to the target orbit.
## 24. Finite-amplitude homogeneous breakthrough — exact one-pair dust/radiation completion

The anchored `O(E^2)` PASS extends exactly. Separating physical endpoint reconstruction from constraint-normal source extension removes the apparent conflict with the old direct-source `(a,K)` no-go. With one charge-independent synchronization phase, continuity to zero-source Milne fixes `Delta=0`. Radiation becomes exactly `a=sqrt(t^2+D)`, `b=sqrt(t^2-D)`; dust is the exact implicit `Theta_-^M=Theta_+^M` graph. The projective normal transvection independently supplies dust `V=1` and radiation `V=b/a`.

Therefore the audited 2021 dust and radiation homogeneous branches admit an exact finite-amplitude **one-gravitational-pair** completion in this synchronized/projective class. This is `PROVED_HERE` in minisuperspace, not yet a 3+1 theory.

A second result removes the artificial sharp radiation/dust era split in the completion. For independent dust+radiation components the source map is exactly linear: `rho_m+Omega rho_r`. The mixed equations `dot a^2=1-A/a-D/a^2`, `dot b^2=1+A/b+D/b^2` have elementary square-root/log phases and one generalized Dollard synchronization. This gives a smooth fixed-era radiation-to-dust dominance crossover with no branch reset.

Current P0 is now OQ-056/OQ-054: lift this exact homogeneous endpoint deck into the single 3+1 Cartan/Holst base reconstruction and close the base scalar before the already-passed projective transvection.## 24. 3+1 integration update — background+TT groupoid PASS, scalar `O_2` obstruction downgraded to selector problem

The exact finite-amplitude dust+radiation endpoint deck now combines with the hard linear TT cross-Moller family into an involutive fibered reduced groupoid over signed cosmological charges. No second gravitational pair is introduced. The projective source transvection also has an explicit one-Lorentz spatial 3-form current, while the tubular inverse-coframe extension shows how a global/boundary endpoint can coexist with a local constraint-normal source Jacobian without violating the finite-rank boundary no-go.

A parametrized dynamic anti-symplectic graph preserving the parent constraint ideal has been shown to inherit the diagonal HDA/Gauss/Diff algebra exactly after second-class reduction. This closes the auxiliary-copy algebra issue conditionally on existence of the full deck.

The strongest local inhomogeneous scalar concern is also narrower than previously stated. The healthy hard/subcurvature family `mu>3/2` already has a zero-DOF local Dirac one-Holst parent with scalar closure through `O_2`, and the exact finite section-map theorem supplies its local Diff/Lorentz-equivariant lift. Auxiliary rank and reduced kinetic signature persist for sufficiently small finite exact Janus background charges on compact regular intervals. Therefore there is no current scalar HDA/DOF no-go at `O_2`.

Current P0 is OQ-057: derive the invariant hard-scalar second jet from the same physical Born/Cartan/source-target principle rather than choosing `mu` for stability. OQ-056 is now a partial PASS through exact background + linear TT; nonlinear hard modes, full finite-amplitude scalar/vector sectors, threshold/global issues and all-order constraint-ideal preservation remain open.
## 26. Conditional Born-metric selector for the nonlinear readout

The quadratic predictivity gap has been sharpened. Constraint geometry gives `A B_2=-J_2` but leaves `B_2=B_{2,N}+k_2`, `k_2 in ker A`. A new conditional theorem shows that if an independently supplied nondegenerate Born/Souriau-compatible pairing makes the physical readouts isometric immersions on the reduced horizontal gravitational block, then the common covariant second jet is orthogonal to the tangent image. When this normal agrees with the constraint-adjoint normal, `k_2=0` and the unique quadratic readout is the normal graph `-A^dagger(AA^dagger)^-1J_2`. The implication is `PROVED_HERE`; the existence and physical derivation of the required pairing is `CONJECTURE`. JSG parity alone is `REFUTED` as a selector. New P0: OQ-058.

## 27. Hard-TT Born/Moller metric PASS; scalar kernel remains

The conditional Born-metric selector has a concrete realization on the hard-TT fiber. The free positive-frequency complex structure `J_0` anti-commutes with the linear Janus reflection `R_0`; transporting it with the symplectic Moller operators gives compatible `J_sigma` and `G_sigma`, and the cross-Moller deck is simultaneously anti-symplectic and a `G`-isometry. `PROVED_HERE`. This anchors the normal-graph principle non-arbitrarily on hard gravitational radiation. But it does not select the hard-scalar/matter-dressed modulus because directions in `ker L` are invisible to the TT immersion metric. `REFUTED`: hard-TT Born/Moller metric alone completes OQ-057. The next P0 is a full coupled reduced compatible structure or equivalent source-target extremality principle.

## 28. Coupled scalar Kähler no-go; graded Born route only

The attempt to extend the successful hard-TT positive Born/Moller metric to the full coupled scalar system hits a precise obstruction. For a Hamiltonian generator `A`, a positive compatible complex structure `J` with `[A,J]=0` makes `A` skew-adjoint in `g=Omega(.,J.)`, so its spectrum must be imaginary. The healthy dust+radiation scalar block has a physical hyperbolic dust pair `s=+-1`, hence no single positive flow-invariant Kähler structure can cover the full scalar phase space. `PROVED_HERE` / NG-152.

The dynamical replacement is graded: elliptic/radiation blocks carry a complex structure, hyperbolic/dust blocks a para-complex involution. On a gapped autonomous block the normalized spectral object `S=A|A^2|^-1/2` gives this split canonically. However the prescription loses regularity/uniqueness as the dust gap closes in the Dollard/free asymptotic, and an indefinite para-Born metric does not automatically reproduce the unique positive-Hilbert normal graph. Therefore OQ-058 is only a TT PASS; the new P0 is OQ-059: derive a graded coupled polarization plus a nondegenerate constraint-normal pairing from the actual reduced action/boundary data, or record a predictivity no-go for the Born selector route.

## 29. Graded Born selector locally rescued by the full observable embedding

The Kähler no-go is not the end of the Born route. Positivity is stronger than necessary for the normal-graph theorem: a pseudo-Riemannian/para-Born pairing gives a unique tangent/normal split whenever its restriction to the physical tangent is nondegenerate. The natural dust para-metric is neutral but nondegenerate on the full canonical dust plane. Also, the previous scalar blind spot arose from using only `Dg`; the full observable embedding `O_sigma=(g_sigma,psi_+,psi_-)`, with identity on the two already-independent matter sectors, is injective on pure-matter tangents without identifying the sectors. Therefore the primitive radiation complex metric plus dust para-metric gives a nondegenerate graded candidate pairing on the complete scalar block. `PROVED_HERE` as local structure.

This does not yet select the physical scalar jet. The decisive coefficient-level test is whether the graded orthogonal normal computed from the actual reduced quadratic action equals the stored Dirac/constraint normal `-A^dagger(AA^dagger)^-1J_2` and lands in the healthy branch without choosing `mu`. Global transport through the Dollard/gap-closing end remains open. OQ-059 is therefore sharpened, not resolved.

## 30. Transport-defined Born compatibility is tautological — independent selector required

A new predictivity no-go closes the easiest version of OQ-059. If the coupled scalar polarization is defined by transporting a fixed asymptotic structure with the same unknown readout-dependent symplectic evolution `W_lambda`, then `S_lambda=W_lambda S0 W_lambda^-1` makes the intertwining and metric-isometry equations true for every regular `lambda`. Such a construction organizes the dynamics but cannot select the nonlinear readout. `PROVED_HERE` / NG-153.

The Born route can become predictive only if the comparison structure is fixed independently of the unknown jet: either a parent graded pairing derived from the one-Holst + matter action before the readout choice, or independently fixed in/out graded boundary polarizations. The free/Dollard dust asymptotic does not by its zero Hamiltonian alone fix a unique para-polarization, so this boundary datum must itself be physically anchored. New P0: OQ-060.

## 31. Parent principal-action Born selector is too degenerate

OQ-060 has now been tested in its most economical form. The one-Holst + own-sheet dust/radiation principal kinetic geometry cannot itself select the scalar common second jet: lapse/shift and the relevant constraint-normal auxiliaries carry no independent velocities, so the principal Legendre pairing is null exactly on the directions where the unknown scalar readout Hessian acts. After Dirac reduction, the surviving symplectic/Born metric is intrinsic to the physical tangent space and cannot reconstruct the eliminated extrinsic normal. `PROVED_HERE` / NG-154.

Using the full auxiliary Hessian does not solve predictivity because `M_aux` already depends on the readout parameter `mu`; its self-compatibility is downstream of the unknown. The minimal surviving selector is therefore a genuinely independent zero-new-DOF ambient structure: a pre-specified field-space supermetric/connection, a source-target extremality Hessian, or independently fixed graded boundary polarizations. New P0: OQ-061, compare such an upstream ambient normal directly with the already-known Dirac normal.

## 32. DeWitt scalar normal is null, but the nullity is pure-gauge aligned

The first concrete OQ-061 candidate has now been computed. At the flat time-symmetric point the action-selected ADM DeWitt metric gives `L^{dag_DW}alpha=Hess(alpha)` for the linear Hamiltonian constraint and therefore `L L^{dag_DW}=0`: strict DeWitt orthogonality does not define a scalar normal projector. `REFUTED`: bare DeWitt mechanical normal as the missing selector.

The stronger quotient calculation is positive. In the full ultralocal supermetric family, every regular scalar normal solving the same constraint source differs only by a spatial-Diff Hessian; the momentum-normal family differs only by a parent normal/Hamiltonian Hessian. Hence modulo the complete HDA gauge, the physical normal class is independent of the supermetric parameter and agrees with the stored York/`L^2` normal graph. `PROVED_HERE` on the flat nonzero-mode patch. This is a partial DeWitt+FP compatibility PASS, not yet selection of the scalar nonlinear readout. The next P0 is the source-rich FP-fixed isometry/extremality equation with the actual `J_2`.

## 33. Source-rich FP/Born isometry does not yet select the generic readout extrinsic curvature

A scope correction is now mandatory. The complete source-rich parent quadratic constraint can fix the second acceleration of the **one-parent constraint-surface embedding** modulo HDA gauge, and DeWitt+FP shows that this normal class is compatible with the stored York/Dirac representative. But the physical metric/coframe readout is a further map `E_sigma=r_sigma o iota`. Its second jet contains an independent term `D2 r_sigma(Diota,Diota)` that is not constrained by the parent Hamiltonian constraint because the readout coframes carry no autonomous EH/Holst equation.

The Born-isometry theorem therefore has narrower physical content than previously stated: isometry fixes the tangential Levi-Civita component of the readout second derivative and makes the remaining Hessian a normal second fundamental form, but it does not fix the value of that normal form. A normal-valued quadratic deformation preserves the readout value, first jet and first nonlinear isometry equation. Even minimal-immersion extremality fixes only `tr II`. `PROVED_HERE` / NG-156.

Current P0 is OQ-062: derive an independently fixed **extrinsic** readout second-fundamental-form law (or equivalent boundary/scattering condition). Completing `rho_eff^(2),j_eff^(2)` remains useful for parent/HDA regression but cannot, by itself, restore readout predictivity.

## 34. First sharp extrinsic selector candidate — total geodesy

The failure of ordinary Born isometry to fix the readout second fundamental form does not leave only arbitrary fitting. A stronger zero-new-DOF candidate is now isolated: require the physical reconstruction map `r_sigma` to be totally geodesic for independently fixed parent/ambient connections, `II_r=0`. This fixes the covariant second jet of `r_sigma` from its value and first jet while allowing nonzero common TT/scalar corrections inherited from the curved parent constraint embedding.

This candidate has a nontrivial calibration PASS on hard TT: the stored ADM DeWitt geodesic calculation gives exactly `mu_TT=1/2`. It also has a sharp integrability falsifier, the curvature intertwining identity `R_A(DrX,DrY)DrZ=Dr(R_P(X,Y)Z)`. The physical identification of total geodesy with Born--Janus remains `CONJECTURE`; it must now be tested on the mixed TT--scalar/source-rich block and the exact homogeneous endpoint deck before any promotion.

Current P0: OQ-063 mixed-curvature/scalar test. Do not return to fitting `mu_S` by stability.
## 35. FLRW total-geodesy shortcut corrected: history radial non-affinity is not a reduced-space no-go

The exact radiation relation gives a useful warning rather than the hoped-for immediate falsifier. In the bare DeWitt radial coordinate `u=a^(3/2)`, the synchronized endpoint map `J_D(u)=(u^(4/3)-2D)^(3/4)` is indeed non-affine for `D!=0`. However, at fixed radiation charge this varies the cosmological history/time parameter. The stored exact covariant reduction shows that the physical radiation phase-space pair is `(D,tau)`, with the coordinate-time-origin phase removed as gauge and `Omega_red=-(3/kappa)dD wedge d tau`; the sheet fold is simply `(D,tau)->(-D,tau)`.

Therefore `J_D''!=0` is not yet the physical readout second fundamental form and cannot refute OQ-063. A second correction follows: the constant reduced symplectic form does not select a unique affine/Born connection. The next P0 is OQ-064: derive the reduced coupled connection and relational observable section independently, then re-run the exact FLRW and mixed TT--scalar total-geodesy tests. This preserves the hard-TT calibration while preventing a gauge-history quantity from being promoted to a physical no-go.
### OQ-064 refinement — the simplest reduced direct-product connection fails

Using the exact reduced radiation pair removes the gauge-history ambiguity. At fixed relational clock `T_0`, the physical metric observable is `a=sqrt(D) cosh(T_0-tau)`, hence DeWitt radial `r_+=D^(3/4) cosh^(3/2)(T_0-tau)`. For the full observable embedding `(r_+,D,tau)`, a direct-product ambient connection with bare DeWitt radial and flat reduced-matter coordinates forces the source connection flat through the identity components; the nonzero Hessian of `r_+` then violates total geodesy. `REFUTED` / NG-160.

So total geodesy is not dead, but its minimal product realization is. Any surviving selector must supply a genuinely coupled metric-matter observable connection independently of the desired readout. That connection must pass exact radiation and dust before the mixed TT--scalar curvature test can be meaningful.
## 36. Exact radiation reduced Born connection found; dust remains the multi-EOS selector test

OQ-064 now has a nontrivial exact radiation PASS in minisuperspace. Deparametrizing the standard radiation clock benchmark gives the quadratic physical Hamiltonian `H_T=3a^2/kappa-kappa p_a^2/12`; its constant Hamiltonian generator is a para-complex involution `K^2=1`, defines the neutral metric `eta=Omega(.,K)`, and the exact equal-relational-clock Janus sheet fold is exactly `(a_-,p_-)=K(a_+,p_+)`. Thus the fold is affine/totally-geodesic for a connection fixed before the endpoint deck. In `(D,tau)` the same flat geometry becomes a non-product charge-dressed connection, precisely the structure missing from the refuted direct-product test.

The simple rule does not extend uniformly to dust: the analogous dust clock Hamiltonian has identically degenerate Hessian in the same natural scale-factor chart. A general Hamilton--Jacobi affine connection can linearize the dust energy-reflection deck, but an even phase shear leaves both the Darboux form and deck unchanged while changing that connection. New P0 is OQ-065: derive an independently normalized dust+radiation boundary/source-target connection, or prove that no single regular multi-EOS connection exists. The mixed TT--scalar curvature test remains downstream of this homogeneous selector test.
