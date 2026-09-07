# Open questions

**Mise à jour : 2026-09-07**

## P0 — FRONTIÈRE ACTUELLE : contrainte parentale et cohomologie géométrique relative

### OQ-001 — Unique parent scalar constraint

Construire ou réfuter une unique contrainte scalaire parentale sur **un seul phase space gravitationnel**, avec une seule Diff/HDA parentale, deux matières indépendantes own-sheet et deux métriques induites.

La route locale regular finite-jet est déjà `REFUTED`. La route survivante autorise un physical slice projector spatialement pseudodifférentiel/elliptique et confine la dépendance en momenta au retour vertical FP.

Le first deformation explicite actuel est

\[
C_1[u]=\langle D_q\widehat C_-^m[u],f_1\rangle+\widehat C_-^m[\phi_1u],
\]

avec

\[
f_1=-2H(q-\bar q),\qquad H=I-RQ,
\]

et le first FP descriptor correction

\[
\phi_1(N,0)=\bigl(\ell_1N+T X_N\ell_1,\;N d_1^{ij}\partial_jT\bigr).
\]

Sous les hypothèses locales/régulières déclarées,

\[
\boxed{\delta_0 C_1=0}
\]

modulo le parent spatial/structure-function representative (`PROVED_HERE`).

**Next equation:**

\[
\boxed{\delta_0C_2=-\frac12[C_1,C_1]_{def}.}
\]

### OQ-021 — Geometric relative second-order obstruction

L'abélianisation locale montre que la fermeture first-class **non restreinte** est formellement trop flexible : des counterterms arbitraires dépendant des gauge coordinates peuvent localement réparer les sources de courbure ordre par ordre.

Le vrai test est donc relatif à la classe `C_geom` des corrections qui proviennent uniquement de :

- Taylor jets de `g_\pm[z]` ;
- full FP-equivariant off-slice extension ;
- geometric descriptor pull-over `Phi` ;
- existing parent gravitational variables ;
- two independent own-sheet minimal matter sectors ;
- no extra canonical pair.

Calculer

\[
S_2=-\frac12[C_1,C_1]_{def}
\]

et décider si

\[
\boxed{S_2\in\delta_0(C_{geom}^{(2)})}
\]

ou non.

**Falsificateur décisif actuel :** compact-support/source-rich data pour lesquelles

\[
\boxed{S_2\notin\delta_0(C_{geom}^{(2)})}.
\]

Cela donnerait un vrai Layer-II no-go pour la route one-parent pseudodifférential/full-FP, même si un unrestricted clock-dependent homotopy repair existe.

### OQ-022 — Homotopy repair versus geometric `C_2`

Comparer le repair non restreint du modèle local abélianisé,

\[
C_{2,A}^{hom}\sim \frac12T^B\{C_{1,B},C_{1,A}\}_{phys},
\]

au geometric ansatz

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

avec `f_2` contraint par le second fundamental form et `phi_2` par l'expansion du full FP pull-over.

**Question :** le homotopy repair est-il représentable, modulo vertical/spatial constraints et field redefinitions admissibles, par ce même geometric readout/descriptor chain rule ?

### OQ-023 — Matter-minimality discriminator at second order

Si un unrestricted repair contient des direct mixed matter-response products, vérifier sa variation par rapport à `psi_+` et `psi_-`.

**Falsificateur :** une variation croisée qui ne peut pas être réécrite comme variation via les induced metric readouts viole exact own-sheet matter minimality et exclut ce repair de `C_geom`.

### OQ-024 — Field-theory validity of local Abelianized homotopy picture

La formal unobstructedness a été prouvée dans le modèle finite-dimensional regular Abelianized. Déterminer ce qui survit pour le vrai nonzero-mode field-theory patch :

- functional domains ;
- elliptic inverse operators ;
- zero/boundary modes ;
- HDA structure functions ;
- convergence/formal versus actual local existence.

Statut actuel de l'extrapolation générale : `CONJECTURE`.

---

## P0 — Full FP / readout geometry

### OQ-025 — Second descriptor coefficient `phi_2`

Développer explicitement le full coupled FP lapse+shift map à second ordre, en incluant :

\[
\delta \mathcal M^{-1}
=-\mathcal M^{-1}(\delta\mathcal M)\mathcal M^{-1},
\]

le matter-dressed normal scale, le spatial projector et les state-dependent anchor terms.

Objectif : fournir `phi_2` sans ajouter de physical momentum dependence dans le spatial readout.

### OQ-026 — Source-dependent second fundamental form

Le mixed TT–scalar normal jet `B_2^{TT,S,N}` est nonzero et pseudodifferential order zero sur le benchmark nonparallel.

Étendre son calcul au full coupled matter source afin de déterminer le `f_2` réellement imposé par la one-parent gravitational constraint manifold, pas seulement le frozen-source gravitational Hessian.

### OQ-027 — Zero-total-momentum / boundary corner

Le mixed symbol contient un angular projector de type

\[
T_{AB}p_Ap_B/p^2
\]

quand le total momentum tend vers zéro. Fixer la prescription globale/boundary et déterminer si ce corner crée un réel obstruction ou seulement un charge/boundary datum.

---

## P0 — 2024 action: interaction integrability and DOF closure

### OQ-018 — Explicit nonlinear interaction functional

The 2024 EPJC action defines interaction tensors through local variational derivatives but does not provide a complete explicit nonlinear `mathcal S, bar mathcal S` outside the Newtonian regime.

Construct an explicit interaction functional satisfying simultaneously:

- the intended cross-source structure;
- the required Bianchi/Noether identities;
- Helmholtz / inverse-variational integrability;
- own-sheet matter minimality;
- no additional propagating spin-2 pair.

**Falsificateur :** prove that no local functional in a clearly stated class can satisfy all five requirements.

### OQ-019 — Rank-one TT repair of the 2024 two-EH principal sector

Under the audited assumption that no hidden pure-gravity two-derivative term in the unspecified interaction sector changes the principal TT Hessian, the displayed `kappa=-1` two-EH block is nondegenerate and indefinite.

A one-graviton repair must therefore exhibit an actual degeneracy/constraint/gauge mechanism. Test the minimal target

\[
K_{TT}=\lambda\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad \lambda>0,
\]

or derive a no-go for realizing it covariantly without spoiling matter minimality.

### OQ-020 — Source-rich selector for nonlinear readout jets

Determine whether the two independent matter sectors make the projection of the full coupled solution space onto gravitational configurations locally open/submersive strongly enough to select normal components of the readout jets. Broad universal `mu` selection is already scope-corrected; the target is now the geometric normal second fundamental form, not a chart coefficient.

---

## P0 — Layer I : tests encore non fermés

### OQ-005 — Gauge-invariant observable transfer matrix

Calculer un transfert dans des observables gauge-invariants : curvature/comoving perturbation, relative entropy/isocurvature, dust density contrast et radiation acoustic phase.

### OQ-006 — Supercurvature/global spectral sector

Le statut physique/global des modes `0<Lambda<1` dépend des boundary conditions et de la normalisabilité sur `H^3`.

### OQ-007 — Scalar zero-boundary modes

Chercher des solutions physiques non nulles avec données Møller modifiées nulles aux deux bords.

### OQ-008 — Nonlinear scalar stability

Tester le premier ordre nonlinear où les scalar modes se couplent entre eux et au TT/common sector sans nouvelle paire homogène.

---

## P1 — Global reduced geometry

### OQ-009 — Hard/soft/Coulomb base versus fibre

Déterminer si les full BMS soft modes doivent être base/corner data ou de vraies paires symplectiques verticales. Respecter le benchmark JSG `P^mu odd`, `J^{mu nu} even`.

### OQ-010 — Full Wald-Zoupas audit

Étendre les charge-balance tests au full Lorentz/supertranslation/superrotation sector.

### OQ-011 — Kerr strong-field fibre arrows

Benchmark stationnaire : `(M,a)->(-M,-a)`, `J->J`. Construire ou réfuter les radiative cross-boundary arrows sur un strong-field patch contrôlé.

### OQ-012 — Strong-field dressed-exponential invertibility

Tester caustics, branch crossings et global one-to-one character.

---

## P1 — Matter / observables

### OQ-013 — Own-sheet geodesics with finite backreaction

Vérifier dans le fully reduced coupled variation que les corrections finies sont de la gravitational self-force ordinaire et non une nonminimal fifth force.

### OQ-014 — Dirac / Yang-Mills

Étendre les one-HDA/readout tests à Dirac et Yang-Mills une fois le lift parent clarifié.

### OQ-015 — Cosmological observables

Si Layer I continue de passer, calculer growth/transfer functions, lensing/probe geodesics, tensor phase shifts et dust/radiation transition signatures.

---

## P1 — Relation au corpus Janus

### OQ-016 — Historical source laws as benchmarks

Comparer quantitativement la source dérivée avec les facteurs publiés : dust `V=W=1`, radiation `V=b/a`, `W=a/b`. Ne pas les réimposer comme exact one-parent identities.

### OQ-017 — Published pull-over maps

Identifier précisément dans les sources primaires quels pull-overs sont effectivement publiés, lesquels sont gauge/frame transports, et lesquels appartiennent uniquement à notre completion.

---

## P2 — Routes à ne pas rouvrir sans hypothèse explicitement changée

Déjà `REFUTED` dans leurs classes documentées :

- two independent EH/GR kinetic sectors as a one-graviton completion without explicit degeneracy/constraint mechanism ;
- metric-only local natural antipode ;
- fixed/state-independent inverse soldering as generic dynamics ;
- strict midpoint reciprocity as healthy scalar dynamics ;
- free dynamic soldering as an independent dynamics selector ;
- exact bivariation + two generic vacuum Einstein constraints ;
- configuration-only odd-TT one-HDA local lift ;
- regular finite-jet same-slice gauge-even / TT-odd one-state lift ;
- regular momentum-dependent additive two-matter repair ;
- pure-gravity regular auxiliary repair ;
- generic local non-additive `F(C_+,C_-)` under exact independent minimality ;
- generic local matter-dependent readouts under exact independent minimality ;
- generic direct local cross-matter action leaving own-sheet canonical KG unchanged while sourcing the opposite metric ;
- Bianchi/zero-divergence alone as unique selector ;
- exact historical radiation `V=b/a` repaired only by regular local anti-symplectic re-extension ;
- FLRW closure as nonlinear coefficient selector ;
- direct hard `G_S` substitution into the cosmological zero mode ;
- frozen/off-slice `[J,N]V` commutator as standalone physical no-go after full FP extension ;
- universal DeWitt autonomous-minus-ADM anchor as condition on the full one-parent completion ;
- intrinsic own-metric matter `{C_1,C_1}` as standalone second-order Layer-II obstruction ;
- readout lift-curvature computed before specifying the parent scalar anchor as independent no-go ;
- unrestricted local first-class closure as a sufficient/predictive selector.

---

## P3 — QFT

Paused until the relative geometric classical constraint problem is resolved. No quantum conclusion is promoted from current reduced/local PASSes.
