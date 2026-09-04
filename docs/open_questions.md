# Open questions

**Mise à jour : 2026-09-04**

## P0 — Layer II : reduced-to-local lift

### OQ-001 — Unique parent scalar constraint

Construire ou réfuter une unique contrainte scalaire parentale dont la réduction reproduit simultanément :

\[
\boxed{\text{one graviton + one HDA + two independent minimal matters}}
\]

et les Layer-I readouts sains

\[
\boxed{g_\pm=\bar g\exp(\pm X+\nu X^2),\qquad \nu>1.}
\]

Le benchmark central est `nu=3/2` (`mu=2`).

**Falsificateur :** démontrer qu'aucun parent dans une classe clairement définie ne peut reproduire le TT odd tangent et le healthy scalar second jet sans paire spin-2 supplémentaire ou violation de l'indépendance matière.

### OQ-002 — Nonlocal / history-dependent scalar generator

Les regular same-slice local classes explicitement testées sont maintenant fermées :

- configuration-only matter-independent ;
- regular momentum-dependent additive ;
- generic local non-additive matter scalar density sous exact independent minimality ;
- generic local matter-dependent metric readout sous exact independent minimality.

Construire un parent genuinely nonlocal/history-dependent, ou prouver qu'un tel générateur ne peut conserver une algebra de contraintes/coherent Cauchy problem.

Questions :

- quel support spatial/temporel minimal est nécessaire ?
- la contrainte reste-t-elle first-class ?
- le bracket réduit est-il indépendant du choix de Green function/boundary prescription ?
- peut-on conserver une notion causale de backreaction ?

### OQ-003 — BV/Peierls lift

Tester si le bon objet parent n'est pas un ADM same-slice Hamiltonian constraint mais une structure covariante BV/Peierls/boundary-defined.

Objectif : reproduire le reduced Møller/fiber deck et les chain-rule sources sans ajouter un second spin-2.

**Falsificateur :** une obstruction de support/cohomologie montrant que le healthy reduced second jet ne peut provenir d'aucun local covariant variational bicomplex avec une seule Diff.

### OQ-004 — Reconstructed dynamic soldering in Layer II

Layer I permet exactement

\[
\boxed{s=\bar g\exp(\nu X^2),\qquad \nu>1}
\]

avec

\[
\boxed{g_-=s^Tg_+^{-1}s.}
\]

Construire `s[z]` comme readout équivariant du même parent state, sans champ indépendant ni momentum `pi_s`.

**Falsificateur :** montrer que tout lift local produisant `Ds_0=0` mais le required quadratic `D^2s` retombe sur les mixed-stress/HDA obstructions déjà prouvées.

---

## P0 — Layer I : tests encore non fermés

### OQ-005 — Gauge-invariant observable transfer matrix

Le scalar dust+radiation transition est regular et a le bon mode count, mais il reste à calculer un transfert dans des observables gauge-invariants directement interprétables :

- curvature/comoving perturbation ;
- relative entropy/isocurvature ;
- dust density contrast ;
- radiation acoustic phase.

Quantifier notamment l'amplification du sheet-difference dust mode.

### OQ-006 — Supercurvature/global spectral sector

Il n'y a pas de singularité algébrique quand `Lambda -> 1+`, et les sign proofs restent valides pour `Lambda>0` sur le local harmonic patch.

Mais le statut physique/global des modes `0<Lambda<1` dépend des boundary conditions et de la normalisabilité sur `H^3`.

**Falsificateur :** un physical supercurvature mode normalisable où le reduced deck perd invertibilité ou développe un zero-boundary mode.

### OQ-007 — Scalar zero-boundary modes

Chercher des solutions physiques non nulles avec données Møller modifiées nulles aux deux bords.

**Falsificateur majeur Layer I :** une famille arbitrairement petite de physical zero-boundary modes.

### OQ-008 — Nonlinear scalar stability

Les PASS actuels sont quadratiques/linéaires en perturbations. Tester le premier ordre nonlinear où les scalar modes se couplent entre eux et au TT/common sector.

Objectif : vérifier qu'aucune nouvelle paire homogène n'apparaît et que le dressed exponential ne crée pas une loss of invertibility à finite amplitude.

---

## P1 — Global reduced geometry

### OQ-009 — Hard/soft/Coulomb base versus fibre

Déterminer si les full BMS soft modes doivent être base/corner data ou de vraies paires symplectiques verticales.

Le grading doit rester compatible avec le benchmark JSG :

\[
P^\mu\text{ odd},\qquad J^{\mu\nu}\text{ even}.
\]

### OQ-010 — Full Wald-Zoupas audit

Étendre les charge-balance tests au full Lorentz/supertranslation/superrotation sector avec improvement terms.

### OQ-011 — Kerr strong-field fibre arrows

Le benchmark stationary reste

\[
(M,a)\to(-M,-a),\qquad J\to J.
\]

Construire ou réfuter les radiative cross-boundary arrows sur un strong-field patch contrôlé.

### OQ-012 — Strong-field dressed-exponential invertibility

La matrix exponential n'a pas de pole fini et préserve la signature pour real self-adjoint `X`, mais le full nonlinear reduced map peut encore perdre injectivité/global branch uniqueness.

Tester caustics, branch crossings et global one-to-one character.

---

## P1 — Matter / observables

### OQ-013 — Own-sheet geodesics with finite backreaction

Probe minimality est acquise pour fixed readouts. Vérifier dans le fully reduced coupled variation que les corrections finies sont de la gravitational self-force ordinaire et non une nonminimal fifth force.

### OQ-014 — Dirac / Yang-Mills

Étendre les one-HDA/readout tests à Dirac et Yang-Mills une fois le statut du lift parent clarifié.

### OQ-015 — Cosmological observables

Si Layer I continue de passer, calculer :

- growth/transfer functions ;
- lensing/probe geodesics ;
- tensor phase shifts ;
- dust/radiation transition signatures.

Toujours séparer les nouvelles prédictions de la completion des résultats `SOURCE_JANUS`.

---

## P1 — Relation au corpus Janus

### OQ-016 — Historical source laws as benchmarks

Comparer quantitativement la source dérivée avec les facteurs publiés : dust `V=W=1`, radiation `V=b/a`, `W=a/b`.

Ne pas les réimposer comme exact one-parent identities : les rescues locales régulières correspondantes sont déjà `REFUTED` sous leurs hypothèses.

### OQ-017 — Published pull-over maps

Identifier précisément dans les sources primaires quels pull-overs sont effectivement publiés, lesquels sont gauge/frame transports, et lesquels appartiennent uniquement à notre completion.

---

## P2 — Routes locales à ne pas rouvrir sans hypothèse changée

Déjà `REFUTED` dans leurs classes documentées :

- two independent EH/GR kinetic sectors ;
- metric-only local natural antipode ;
- fixed/state-independent inverse soldering as generic dynamics ;
- strict midpoint reciprocity as healthy scalar dynamics ;
- free dynamic soldering as an independent dynamics selector ;
- exact bivariation + two generic vacuum Einstein constraints ;
- configuration-only odd-TT one-HDA lift ;
- regular momentum-dependent additive two-matter repair ;
- pure-gravity regular auxiliary repair ;
- generic local non-additive `F(C_+,C_-)` under exact independent minimality ;
- generic local matter-dependent readouts under exact independent minimality ;
- exact historical radiation `V=b/a` repaired only by regular local anti-symplectic re-extension ;
- FLRW closure as a nonlinear coefficient selector ;
- direct hard `G_S` substitution into the cosmological zero mode.

Ne rouvrir qu'en nommant explicitement l'hypothèse modifiée.

---

## P3 — QFT

Paused until the reduced-to-local classical status is clearer. No quantum conclusion is promoted from the current Layer-I PASSes.