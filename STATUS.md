# STATUS — Born–Janus

> **Synthèse lisible de la passe externe de décembre 2026 : `docs/SYNTHESE_2026-12_passe_externe.md`
> (anglais : `docs/SYNTHESIS_2026-12_external_pass.md`).**

> **Passe externe 2026-12-08/09 (branche `research/static-reciprocity`, non fusionnée).**
>
> 1. **Clôture statique exacte (`PROVED_HERE`, calcul formel exact).** Sur les métriques statiques
>    `g = -e^{2psi}dt^2 + e^{-2psi} ghat`, la réciprocité de Buchdahl `psi -> -psi`, `ghat` fixe
>    (`g_tt -> 1/g_tt`, `g_ij -> g_tt^2 g_ij`) est l'unique deck ultralocal à source croisée locale. Elle donne
>    un système Janus statique exact à un graviton, la paire Schwarzschild `+M/-M`, le soldering `s = (-1, ghat)`
>    pour toute métrique statique (la calibration du 10-09 en est un cas particulier) et le tenseur
>    d'interaction exact `diag(rho c^2 + 6p, +p, +p, +p) e^{-4psi}`.
> 2. **Non-extension (`PROVED_HERE`).** Ce deck n'est pas la restriction d'un readout covariant (NG-114), et
>    aucune source croisée algébrique covariante n'est conservée au second ordre (NG-112).
> 3. **Classe covariante à un graviton.** SGR (RG exacte dans chaque secteur pur) équivaut à
>    `S_EH[J g] = S_EH[g]` ; seule la partie totalement symétrique du second jet est fixée ; poids canoniques
>    `(-2/3, -2, -2)` avec rayonnement ; incompatible avec un readout finite-jet (NG-113). **`BJ-C317`
>    (« SGR sélectionne `mu` ») est réfuté tel qu'énoncé (NG-115).**
> 4. **Lecture programme (`CONJECTURE`).** L'architecture actuelle est l'option A (covariant + SGR) : sources
>    croisées non locales, extérieurs statiques sphériques exacts, intérieurs publiés (flip de pression) non
>    reproductibles au-delà de l'ordre newtonien.
>
> 5. **Seconde passe du 2026-12-09 (`PROVED_HERE` au second ordre).** (a) *No-go du flux de contrainte*
>    (NG-116) : pour des corps statiques, l'autre feuillet ne voit du vide hors de la matière, quel que soit le
>    support qui tient les corps, que si les contraintes entrent avec le même signe (`c = +1`, signe de la
>    réciprocité et du flip de pression publié, BJ-C342). Avec l'antipode linéaire, le champ doit porter deux
>    fois la force : halo de contrainte de champ inévitable dans l'option A, aucun choix de hook ne l'enlève.
>    (b) *Rotation* (NG-117) : pas de clôture locale exacte ; dans le vide le partenaire est l'inversion d'Ernst
>    (paire de Kerr exacte, BJ-C341). (c) *Rayonnement* : le jet canonique avec `G_S` est le deck cross-Moller
>    au second ordre (BJ-C343) ; causalité du readout au second ordre `OPEN` (BJ-C344). (d) **Correction** :
>    la contrainte de champ n'est pas conservée dans la matière ; `BJ-C337` et le texte de 4.3 sont amendés
>    (BJ-C340). Voir `research/derivations/2026-12-09_followup_stress_flux_no_go_rotation_and_cross_moller.md`,
>    `docs/claim_deltas/2026-12-09_followup_stress_flux_rotation_cross_moller_delta.md` (BJ-C340–C347,
>    NG-116–117), `research/scripts/followup_checks.py`, `BornJanus/StressFluxFollowUp.lean`.
>
> 6. **Troisième partie du 2026-12-09 : confrontation aux publications 2025-2026.** (a) L'article publié le
>    2026-11-26 (J. Mod. Phys. 17, 1530) laisse la pression du tenseur d'interaction « à déterminer » et
>    déclare la forme générale problème ouvert (BJ-C348). (b) Cet ansatz statique se ferme exactement
>    (Schwarzschild intérieur de densité opposée) : l'étoile statique est sous-déterminée, pas incohérente ;
>    la réciprocité est l'unique sélection *ultralocale*, et les deux sélections donnent des géométries
>    différentes (BJ-C349 à BJ-C351). (c) *No-go de la chute libre* (NG-118) : pour de la matière en chute
>    libre aucune source croisée localisée sur la matière ne convient ; il faut une contrainte de champ de
>    flux `2F`, non nulle dans le vide, celle que contient l'option A. (d) Position face au théorème de
>    Hohmann-Wohlfarth (BJ-C352). Voir
>    `research/derivations/2026-12-09_published_ansatz_free_fall_no_go_and_hohmann_wohlfarth.md`,
>    `docs/claim_deltas/2026-12-09_published_ansatz_free_fall_hohmann_wohlfarth_delta.md`,
>    `docs/sources/2026-12-09_publications_petit_2025_2026_revue.md`,
>    `research/scripts/published_ansatz_checks.py`.
>
> 7. **Quatrième partie du 2026-12-09 : solutions statiques exactes avec les deux masses (`PROVED_HERE`).**
>    Le système statique exact admet toute la classe de Weyl avec des sources signées ; sur l'axe, le défaut
>    conique vaut `-4 somme q_i q_j / d_ij^2` : la loi de forces de Janus y est exacte (BJ-C354, BJ-C355).
>    Équilibre sans support : impossible à deux corps, possible à trois si les signes alternent ; cas
>    symétrique `(m, m/4, m)`, axe régulier partout (BJ-C356). Pour ces équilibres les options A et B
>    coïncident au second ordre (BJ-C357). Addendum du 2026-12-14 : pour des corps sphériques la masse du
>    milieu vaut `m/4 - (9/16) m^3/L^2 - ...` (BJ-C358) ; à l'ordre newtonien l'équilibre a un mode axial
>    stable (`omega^2 = 36 G m/L^3`) et un mode de flexion instable (`-18`), BJ-C359 ; famille de polygones
>    (BJ-C360). Voir `research/derivations/2026-12-09_exact_static_solutions_with_both_masses.md`.
>
> 8. **2026-12-14 : revêtement à deux feuillets dans la famille de Kerr (`PROVED_HERE`).** Pour Schwarzschild
>    et Kerr, le second feuillet est la même solution lue au point miroir `(2M - r, pi - theta)` ; le deck
>    de Janus (inversion d'Ernst) est `xi -> -xi` et laisse les coordonnées de Weyl inchangées ; le miroir de
>    notre extérieur est le feuillet `r < 0` de masse `-M` (BJ-C361, BJ-C362). En Schwarzschild, inversion de
>    masse et inversion du temps sont deux involutions distinctes qui commutent (BJ-C363). Sur l'axe de Kerr
>    le potentiel `V = -M r/(r^2 + a^2)` est impair : une particule de vitesse à l'infini au moins
>    `sqrt(M/(M+a))` traverse le disque et ressort repoussée ; sa trajectoire prolongée est celle d'une
>    particule de l'autre feuillet (BJ-C365 à BJ-C367). Voir
>    `research/derivations/2026-12-14_two_sheet_cover_kerr_family.md` et
>    `research/derivations/2026-12-14_particle_through_the_kerr_disk.md`. **Le passage ne survit pas pour un
>    corps ordinaire** (NG-119) : le disque a pour rayon `a = J/(Mc) <= R` et se trouve dans la matière ; lu
>    sur un seul feuillet, il équivaut à une couche de densité négative (BJ-C370). Voir
>    `research/derivations/2026-12-14_kerr_door_and_real_bodies.md`.
>
> 9. **2026-12-14 : le vide de Janus.** Équilibre statique exact d'une coquille de poussière ordinaire autour
>    d'une masse négative (rapport 2 à 1, `m_out = mu R/(R + 2mu)`), instable mais sur des milliers de Gyr ;
>    ombre de lentille derrière un centre négatif compact ; dégénérescence masse négative / déficit pour la
>    lentille faible ; avec les seuls baryons, les parois sont trop légères et les vides doivent s'étendre
>    (BJ-C372 à BJ-C376). Voir `research/derivations/2026-12-14_janus_void_exact_equilibrium_and_lensing.md`.
>
> 10. **2026-12-15 : premier test sur des données publiques.** Lentille faible empilée de 901 vides du SDSS
>    (Melchior et al. 2014) : aucun signal en `1/R^2` au centre des vides. Une masse négative à quelques pour
>    cent du rayon du vide reste sous 1 % de la masse moyenne du volume du vide ; un conglomérat portant tout le
>    déficit de lentille doit remplir une boule d'au moins un tiers du rayon, ou être décalé d'au moins 0,16 rayon
>    (BJ-C377 à BJ-C380). Voir `research/derivations/2026-12-15_void_lensing_bound_on_compact_negative_mass.md`.
>
> 11. **2026-12-15 : la masse négative ne remplace pas la matière noire (NG-120).** Le flux de gravité à travers
>    une surface fermée mesure notre matière intérieure moins celle de l'autre feuillet (Gauss) ; version exacte
>    statique : masse de Komar = Tolman(+) - Tolman(-), et `M_K[g_-] = -M_K[g_+]` pour toute surface (BJ-C381 à
>    BJ-C383). Une marée extérieure gonfle la masse viriel de traceurs qui restent liés au plus d'un facteur 3 (optimal ; 1,34 pour une masse
>    ponctuelle, 1,37 pour des baryons comme ceux de la Voie lactée ; 1 pour des traceurs répartis sur toutes les
>    directions) (BJ-C384). Dans un disque, la poussée vers l'intérieur se paie par une poussée hors du plan
>    (BJ-C385). Avec `q0 = -0,087` (Petit), la densité négative moyenne ressentie vaut 0,22 fois la densité
>    critique (BJ-C386, BJ-C387). La Voie lactée demande 6,6 fois sa masse visible, les amas 7 à 10 (BJ-C388).
>    Voir `research/derivations/2026-12-15_negative_mass_cannot_replace_dark_matter.md` et
>    `BornJanus/ConfinementBounds.lean`.
>
> 12. **2026-12-15 : la loi d'expansion publiée de Janus est exclue (NG-121).** La solution exacte de Petit est le
>    modèle de poussière sans constante cosmologique, `Omega_eff = 2 q0 < 0`, `k = -1` ; elle accélère à toutes les
>    époques, plus fort dans le passé (BJ-C389). Les vraisemblances publiques reproduisent les ajustements publiés
>    et le `q0` de Petit sur JLA (BJ-C390). Janus moins bon que ΛCDM plat de 8 (JLA) à 47 (Pantheon+) en chi-deux
>    avec les supernovae seules (BJ-C391) ; exclu par les BAO de DESI DR2, 569 contre 10 pour 13 points (BJ-C392,
>    BJ-C394). Sans modèle, DESI montre un freinage entre `z = 2,33` et `z = 0,93` (9,6 sigma), le contraire de
>    l'accélération passée annoncée en 2025 (BJ-C393). Voir
>    `research/derivations/2026-12-15_janus_cosmology_against_modern_data.md` et
>    `BornJanus/CosmologyKinematics.lean`.
>
> 13. **2026-12-16 : ce qu'il faudrait à une expansion Janus (NG-122).** Dans le système publié, notre expansion ne
>    voit que la constante `E` : le signe de l'accélération est verrouillé, quoi que fassent le rapport des facteurs
>    d'échelle, `c-barre`, `G` ou `c` (BJ-C395) ; les données montrent qu'il a changé (freinage avant `z = 0,93`,
>    accélération depuis, BJ-C396). Avec les seuls baryons, la matière et le rayonnement de l'autre feuillet
>    plafonnent le freinage à 4 % là où DESI mesure 19 % (7,4 sigma, BJ-C397) ; aucun mélange de fluides négatifs
>    conservés ne peut monter puis descendre (BJ-C398) ; fluides négatifs de `w` constant ou variable 349 à 440
>    au-dessus de ΛCDM, formes libres seulement par des pics aux décalages de DESI (BJ-C399). Il faudrait une
>    matière attractive d'au moins 0,18 (BJ-C400). Voir `research/derivations/2026-12-16_what_janus_expansion_would_need.md` et
>    `BornJanus/ExpansionRequirements.lean`.
>
> Voir `research/derivations/2026-12-09_static_reciprocal_deck_exact_closure_and_covariant_no_go.md`,
> `docs/claim_deltas/2026-12-09_static_reciprocity_and_covariant_no_go_delta.md` (BJ-C322–C339, NG-112–115),
> les scripts `research/scripts/*.py` et `BornJanus/StaticReciprocity.lean`. Non couvert : cosmologie,
> quantique, bords lorentziens.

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