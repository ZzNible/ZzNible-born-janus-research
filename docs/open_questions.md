# Open questions

**Mise à jour : 2026-09-03**

## P0 — Layer I : constrained scalar cosmological overlap

### OQ-001 — Single-field gauge-invariant scalar benchmark

Construire un benchmark réduit contrôlé avec une seule matière clock/scalar sur un background open FLRW dust/radiation-like.

Objectif : obtenir une variable canonique gauge-invariante `v` avec

\[
\boxed{S^{(2)}=\frac12\int d\eta\,d^3x\left[v'^2-v\mathcal O_s v\right]}
\]

et comparer les deux signed sheets.

Questions :

- la reduced symplectic form est-elle transportée anti-symplectiquement ?
- le Jacobi operator est-il short-range en own conformal time ?
- le cross-Møller existe-t-il sans singularité au radiation→dust crossover ?

**Falsificateur :** besoin d'une nouvelle scalar canonical pair gravitationnelle ou échec de l'invertibilité/smoothness du deck sur un open physical patch.

### OQ-002 — Entropy/isocurvature count

Le benchmark dust+radiation réel possède plusieurs composantes matière. Déterminer exactement combien de reduced scalar physical pairs existent déjà dans la matière parentale et combien sont nécessaires pour reconstruire les deux sheet metrics.

Ne pas confondre :

\[
\text{existing matter entropy mode}
\]

avec

\[
\text{new sheet-specific gravitational datum}.
\]

**Falsificateur Layer I :** une donnée indépendante propre à la feuille minus qui n'est ni gauge, ni fonction des données gravitationnelles/matière parentales existantes.

### OQ-003 — Scalar charge-fold integrability

Tester la compatibilité du signed homogeneous charge fold

\[
D\to-D
\]

avec la scalar perturbation transfer matrix.

Le TT sector passe parce que radiation donne `a''/a=1`. Il n'est pas acquis que le scalar sector possède la même exceptional simplification.

**Question :** `J_{scalar,b}` satisfait-il

\[
J_{j_Bb}\circ J_b=I,
\qquad
J_b^*\Omega_{j_Bb}=-\Omega_b
\]

sur le reduced scalar fibre ?

### OQ-004 — Transition through dust+radiation equality

Le TT cross-Møller family est smooth à travers `a~B/A` sur une regular expanding branch.

Faire le même test pour scalar perturbations, où sound speed, entropy coupling et constraint elimination peuvent produire des singularités apparentes ou réelles.

**Falsificateur :** singularity/noninvertibility du reduced scalar deck à un crossover régulier du background.

---

## P0 — Layer I : global reduced geometry

### OQ-005 — Hard/soft/Coulomb base versus fibre

Le candidat actuel est

\[
\boxed{\pi:\mathfrak P\to\mathcal B}
\]

avec hard radiative symplectic fibres et charge/boundary base.

Il reste à déterminer si les full BMS soft modes peuvent vraiment être traités comme base/corner data sans perdre leurs Hamiltonian charges.

**Falsificateur :** un required nondegenerate soft canonical pair qui doit simultanément subir le hard anti-symplectic grading et le Coulomb/JSG symplectic grading, sans graded corner structure disponible.

### OQ-006 — Full Wald-Zoupas audit

Étendre le cross-boundary charge-balance PASS au full Lorentz/supertranslation/superrotation sector avec improvement terms.

Conserver :

\[
P^\mu\text{ odd},\qquad J^{\mu\nu}\text{ even}
\]

comme `SOURCE_JANUS` pour le JSG grading, sans extrapoler un universal sign à tout BMS.

### OQ-007 — Kerr strong-field fibre arrows

Les exact stationary metrics donnent le benchmark

\[
(M,a)\to(-M,-a),\qquad J\to J.
\]

Construire ou réfuter des cross-boundary radiative arrows entre les corresponding strong-field fibres.

**Falsificateur :** incompatible inner boundary/causal structure empêchant tout invertible Møller/scattering correspondence sur un controlled open patch.

---

## P1 — Layer II : local covariant lift

### OQ-008 — Is any regular local lift left?

Configuration-only + one HDA + independent minimal matters donne cone universality

\[
\ell_+^2q_+^{ij}=\ell_-^2q_-^{ij}=s^{ij}
\]

et tue le TT odd.

Momentum-dependent regular lifts rencontrent le mixed-stress 2PM obstruction.

Question : existe-t-il une troisième regular local class qui modifie une hypothèse précise sans introduire un second spin-2 ?

Routes possibles à tester seulement explicitement :

- non-additive matter scalar constraint ;
- matter-dependent readout ;
- singular constraint conversion ;
- genuine nonlocal parent constraint.

### OQ-009 — Reduced-to-local lift theorem/no-go

Supposons Layer I construite comme smooth fibre/groupoid reduced geometry.

Déterminer les conditions nécessaires et suffisantes pour qu'elle provienne d'un local Diff/Lorentz parent with one HDA.

Un no-go ici serait un résultat utile : il séparerait définitivement la reduced Born-Janus geometry d'une local field-theory completion.

### OQ-010 — Own-sheet geodesics with backreaction

Probe geodesics sont `PROVED_HERE` pour un fixed history-dependent metric readout.

Construire le fully reduced coupled variation and verify that finite-backreaction corrections are ordinary gravitational self-force rather than an extra nonminimal fifth force.

---

## P1 — Relation au corpus Janus

### OQ-011 — Historical local source laws as benchmarks

Comparer quantitativement la source dérivée de Layer I/any Layer-II lift avec les historical factors :

- dust `V=W=1` ;
- radiation `V=b/a`, `W=a/b`.

Ne plus imposer ces coefficients comme exact one-parent identities dans la regular minimal class : la radiation rescue est `REFUTED` sous les hypothèses documentées.

### OQ-012 — Published pull-over maps

Revenir aux sources primaires Petit/Souriau et identifier exactement quelles pull-over structures sont explicitement publiées, lesquelles sont gauge/frame transports, et lesquelles ont été inventées dans notre completion.

### OQ-013 — Cosmological observables

Si scalar overlap passe, calculer des quantities directement comparables :

- growth/transfer functions ;
- lensing/probe geodesics ;
- tensor phase shifts ;
- transition dust/radiation corrections.

Distinguer systématiquement `SOURCE_JANUS` des predictions nouvelles de la completion.

---

## P2 — Stabilité classique

### OQ-014 — Scalar zero-boundary modes

Chercher des physical zero-boundary scalar modes dans le reduced two-boundary problem.

**Falsificateur majeur :** nonzero physical solution with zero Møller boundary data à amplitude arbitrairement faible.

### OQ-015 — Finite-amplitude hard tensor spectrum

Le weak Gaussian hard benchmark passe. Étendre à finite amplitude, non-spherical sources and curved backgrounds.

### OQ-016 — Strong-field invertibility

Tester caustics, branch changes and loss of invertibility of Møller maps in strong fields.

---

## P3 — Matter generality

### OQ-017 — Dirac/Yang-Mills/fluids

Une fois le scalar cosmological benchmark compris, étendre les reduced-readout and Ward tests à Dirac, Yang-Mills and realistic fluids.

### OQ-018 — Multi-fluid entropy modes

For dust+radiation, quantify the exact reduced entropy/isocurvature sector and its sheet grading. This is likely the first place where Layer I may need more than a simple base charge flip.

---

## P4 — Historical/local routes not to reopen without changed hypothesis

Already `REFUTED` in their documented classes:

- two independent EH/GR sectors ;
- metric-only local natural antipode ;
- fixed inverse soldering as generic dynamics ;
- free dynamic soldering as a selector ;
- exact bivariation + two generic vacuum Einstein constraints ;
- configuration-only odd TT local HDA lift ;
- regular momentum-dependent additive two-matter repair ;
- pure-gravity regular auxiliary repair ;
- exact historical radiation `V=b/a` repaired only by changing regular local anti-symplectic off-shell extension ;
- FLRW closure as a selector of the nonlinear source coefficient ;
- direct hard `G_S` substitution into the cosmological zero mode.

Do not reopen any of these without naming the changed assumption.

---

## P5 — QFT

Paused until the reduced scalar/strong-field classical picture is clearer.

Existing conditional no-gos remain recorded for common-time backward-energy Fock, manual opposite spin-2 coupling, standard ket-bra/CTP and minimal positive process/channel constructions.