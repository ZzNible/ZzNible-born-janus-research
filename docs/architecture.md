# Architecture canonique candidate

**Mise à jour : 2026-09-03**

## 1. Principe fondamental

Le programme minimal conserve un seul contenu gravitationnel propagatif :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux métriques physiques peuvent être reconstruites à partir du même contenu, mais les résultats récents montrent qu'il faut distinguer soigneusement :

1. **la géométrie réduite/on-shell des deux feuilles** ;
2. **un éventuel lift local covariant/HDA** produisant les backreactions par variation.

Cette séparation n'est pas `SOURCE_JANUS`; c'est la completion candidate étudiée ici.

---

## 2. Deux couches

### Layer I — reduced/fibered Born-Janus geometry

Le candidat actuel est une famille de reduced radiative phase spaces au-dessus de labels de bord/charges :

\[
\boxed{\pi:\mathfrak P\to\mathcal B.}
\]

Pour chaque `b in B`, la fibre

\[
(\mathcal P_b,\Omega_b)
\]

contient les vrais modes gravitationnels radiatifs.

Le deck agit par

\[
\boxed{\mathfrak J(b,x)=(j_Bb,J_bx),}
\]

avec

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b,}
\]

\[
\boxed{J_{j_Bb}\circ J_b=I.}
\]

`PROVED_HERE` pour les propriétés locales dans les patches testés ; existence globale `CONJECTURE`.

### Layer II — local covariant lift

Chercher ensuite un parent Cartan/Holst/Diff avec one HDA dont la réduction redonne Layer I et dont les deux matières backreactent correctement.

Les classes locales régulières testées sont fortement obstruées. Layer I peut donc être cohérente même si Layer II a un no-go.

---

## 3. Hard radiative fibre

Sur le reduced hard TT phase space,

\[
\Omega_h=\langle\delta P\wedge\delta Q\rangle,
\]

le sheet map linéaire est

\[
\boxed{J_h(Q,P)=(-UQ,+UP),}
\]

avec `U` le relabeling PT/antipodal des modes.

Donc

\[
\boxed{J_h^*\Omega_h=-\Omega_h.}
\]

`PROVED_HERE`.

Le signe `Q odd / P even` est imposé par anti-symplecticité ; on ne doit pas rendre les deux membres d'une paire canonique odd.

---

## 4. Hard nonlinear Møller reconstruction

Sur un hard perturbative two-boundary patch :

\[
\boxed{\mathscr J_{+-}=W_A R_0W_R^{-1},\qquad \mathscr J_{-+}=W_RR_0W_A^{-1}.}
\]

Les Møller maps sont symplectiques et `R_0` anti-symplectique, donc les cross maps sont anti-symplectiques et mutuellement inverses.

Le residual intertwining est

\[
\boxed{\bar E\circ\bar J=\Gamma_E\circ\bar E.}
\]

Sur le hard physical odd block :

\[
\boxed{\bar E(\bar Jq)=-\bar E(q).}
\]

Sous same cross-boundary data + local reduced boundary uniqueness, cela sélectionne le hard off-shell Møller map modulo Diff.

`PROVED_HERE` conditionnel aux hypothèses Møller usuelles du patch.

---

## 5. Premier terme non linéaire hard

Avec

\[
E(h)=Dh+\frac12B(h,h)+O(h^3),
\qquad
G_S=\frac12(G_R+G_A),
\]

le readout sélectionné est

\[
\boxed{\widehat J(h)=-h-G_SB(h,h)+O(h^3).}
\]

Dans une symmetric midpoint coordinate `u` :

\[
\boxed{g_\pm(u)=\pm u-\frac12G_SB(u,u)+O(u^3).}
\]

La readout chain rule donne

\[
\boxed{\mathcal J_u=\Pi_+-\Pi_- - B_u^\dagger G_S(\Pi_++\Pi_-)+O(u^2\Pi).}
\]

`PROVED_HERE` sur le hard reduced two-boundary patch.

Le linear source est une différence ; la first nonlinear common reaction dépend de la somme.

---

## 6. Une seule Diff/Lorentz parentale

Une éventuelle Layer-II theory doit avoir une seule Diff/Lorentz parentale.

Les directions pures de jauge doivent être even entre readouts tandis que le tangent physique radiatif peut être odd.

Un global scalar sign sur toutes directions est `REFUTED`.

Le grading est nécessairement operator-valued/reduced/fibered.

---

## 7. Source historique Janus : nouveau statut dans la completion

Les historical Janus equations, notamment radiation `V=b/a`, restent `SOURCE_JANUS`.

Mais dans la one-phase-space regular variational class, elles ne sont plus imposées comme exact nonlinear fundamental identities.

Raisons `PROVED_HERE` / rescue `REFUTED` :

- finite-rank/history source theorem ;
- local-kernel theorem ;
- radiation full-Legendre mismatch ;
- coisotropic first-jet rigidity ;
- regular local anti-symplectic re-extension cannot repair `V=b/a`.

Elles deviennent des **benchmarks on-shell/historiques** à comparer à la source dérivée de la completion.

---

## 8. FLRW radiation zero mode

For the published open radiation branch, choose a common future phase `u=t-c` and positive `D`:

\[
\boxed{a^2=u^2+D,\qquad b^2=u^2-D.}
\]

Thus for the physical spatial metric scale `q=a^2`:

\[
\boxed{q_\pm=(u^2\pm D)\gamma.}
\]

The fold is exactly affine.

Time-origin/gauge is even; the signed radiation-charge direction is odd.

`PROVED_HERE` from the published radiation first integrals.

---

## 9. Radiation charge is coupled, not a second graviton pair

In a canonical perfect-fluid clock benchmark :

\[
\boxed{\Omega_{rad,red}=-\frac3\kappa dD\wedge d\tau.}
\]

The sheet map

\[
\boxed{(D,\tau)\mapsto(-D,\tau)}
\]

is anti-symplectic.

But `tau` is a relational matter-clock phase. Therefore `(D,tau)` is a **coupled gravity+fluid reduced pair**, not an additional pure-gravity pair.

In Layer I, `D` is best treated as a coupled/boundary charge label of the cosmological stratum, while the nonzero-mode TT data form the vertical gravitational symplectic fibre.

---

## 10. Fiber/base grading

Relevant benchmark base actions are

\[
\boxed{M\mapsto-M,\qquad J\mapsto J,\qquad D_{rad}\mapsto-D_{rad}.}
\]

For Kerr the exact benchmark is

\[
\boxed{(M,a)\mapsto(-M,-a),\qquad J=Ma\mapsto J.}
\]

The first two are compatible with the JSG Poincaré grading. `SOURCE_JANUS` applies only to the published JSG grading, not to the full fibered architecture.

---

## 11. Why the global object is fibered/stratified

Hard radiative and canonical soft/Coulomb blocks do not share one uniform symplectic character. A standard full canonical product deck is therefore `REFUTED`.

Asymptotically-flat Kerr/Schwarzschild and cosmological FLRW also have different boundary conditions and should not be forced into one ordinary connected symplectic chart.

The proposed global object is therefore at minimum a **stratified/fibered groupoid of reduced phase spaces** with meaningful overlaps tested within each boundary-condition stratum.

Global existence: `CONJECTURE`.

---

## 12. First-gradient local HDA obstruction

If Layer II uses two independent minimally coupled scalar matters with source-visible configuration-only ADM readouts

\[
N_\sigma=N\ell_\sigma,\qquad q_{\sigma ij}=q_{\sigma ij}(z),
\]

one HDA requires

\[
\boxed{\ell_+^2q_+^{ij}=\ell_-^2q_-^{ij}=s^{ij}.}
\]

Thus

\[
\boxed{g_\sigma=\ell_\sigma^2g_*}
\]

and the relative odd tangent is pure trace :

\[
\boxed{h^{TT}=0.}
\]

`PROVED_HERE` in the stated configuration-only class.

Thus an odd physical TT readout cannot come from this simplest local lift.

---

## 13. Momentum-dependent local lift obstruction

Allowing gravitational momentum/extrinsic-curvature dependence evades the immediate cone-universality proof, but the vacuum 2PM common response gives

\[
R^{(1)}[D_PC_2\,\delta P]=2P:\delta P,
\]

forcing inverse-differential/nonlocal momentum response.

The mixed two-matter bracket contains the source-visible symmetric kernel

\[
\boxed{\operatorname{Sym}\Pi_{+-}^{(1)}=E\mathcal A^*+\mathcal A E^*,\qquad \mathcal A=D_PC_2.}
\]

Regular pure-gravity second-class corrections are skew and cannot cancel this symmetric nonlocal piece.

Thus the tested regular momentum-dependent local Layer-II route is also `REFUTED`.

---

## 14. On-shell deck and geodesics

If a metric readout `g_-[z]` is held fixed when varying minus matter, minimal matter equations are exact even when the gravitational readout is history-dependent.

Point particles follow `g_-` geodesics and KG fields satisfy their minimal wave equation.

Therefore history dependence alone does not create a probe fifth force.

`PROVED_HERE`; opposite claim `REFUTED`.

But an on-shell deck alone does not determine gravitational backreaction: its normal/off-shell derivative is ambiguous.

---

## 15. Fully reduced variational escape

A mathematically coherent remaining possibility is a fully reduced action

\[
\boxed{
S_{red}=S_G^{red}[y]
+S_m^+[\mathscr E_+[y],\psi_+]
+S_m^-[\mathscr E_-[y],\psi_-],
}
\]

on an open physical reduced patch.

Then `D E_±` are well-defined on all physical variations and the matter equations remain minimal.

Existence of such a global reduced action is `CONJECTURE`.

A local Diff/HDA lift is an additional problem and is not guaranteed.

---

## 16. Radiation / TT overlap

For constant-w signed open FLRW :

\[
\boxed{\frac{a''}{a}=1+\sigma\frac{1-3w}{2}Ca^{-1-3w}.}
\]

Radiation `w=1/3` is unique in giving

\[
\boxed{a''/a=1}
\]

on both signed sheets.

Thus the canonical TT operator is identical on both sheets and the hard anti-symplectic fibre map

\[
\boxed{Q_-=-UQ_+,\qquad P_-=+UP_+}
\]

extends over the radiation charge family with no explicit `D` correction at linear TT order.

Status: `PASS / PROVED_HERE`.

---

## 17. Dust+radiation transition / TT overlap

For the mixed benchmark

\[
\dot a_\sigma^2=1+\sigma A/a_\sigma+\sigma B/a_\sigma^2,
\]

conformal time gives

\[
\boxed{(a_\sigma')^2=a_\sigma^2+\sigma Aa_\sigma+\sigma B,}
\]

\[
\boxed{a_\sigma''=a_\sigma+\sigma A/2,}
\]

hence

\[
\boxed{\frac{a_\sigma''}{a_\sigma}=1+\sigma\frac{A}{2a_\sigma}.}
\]

The radiation coefficient `B` cancels explicitly from the canonical TT potential. On an expanding Milne-like branch,

\[
A/a_\sigma=O(e^{-\eta_\sigma}),
\]

so the hard tensor potential is short-range in conformal time.

Define

\[
\boxed{J_{+-}(A,B)=W_{-,A}(A,B)R_0W_{+,R}(A,B)^{-1}.}
\]

Under standard hard-mode wave-operator hypotheses this map is anti-symplectic, invertible, parameter-smooth through the ordinary radiation→dust crossover, and reduces to `R_0` at `A=0`.

Status: `PASS / PROVED_HERE` under the stated regular-branch and hard-mode assumptions.

No new TT canonical pair is introduced.

---

## 18. Current interpretation of inverse soldering

Inverse soldering remains a useful kinematic chart/identity :

\[
q_-=s^Tq_+^{-1}s.
\]

But fixed/state-independent soldering as generic dynamics and free dynamic soldering as a selector are `REFUTED`.

It is not the P0 dynamics.

---

## 19. Current P0

The next Layer-I overlap is **constrained scalar cosmological perturbations** on the dust+radiation stratum.

Why scalar rather than more TT:

- scalar modes mix gravity and matter constraints;
- they can require entropy/isocurvature data;
- they test whether a charge flip can be implemented without adding a hidden canonical pair;
- they are the reduced counterpart of the local HDA obstruction.

A PASS requires one reduced canonical scalar pair (per physical scalar mode), a smooth cross-Møller/deck map through the transition, and no new independent gravitational datum.

A need for an additional sheet-specific homogeneous/entropy datum not already present in the physical matter state would be a Layer-I no-go.

---

## 20. QFT

Paused until Layer I scalar/strong-field overlaps and the status of Layer II are clearer. Existing standard-QFT no-gos remain conditional on their assumptions.