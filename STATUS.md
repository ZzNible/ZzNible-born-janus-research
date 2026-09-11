# STATUS — Born–Janus

**Date canonique : 2026-09-11**

## État en une phrase

La piste survivante reste : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la reduced slice, auxiliaires embedding/localizer/compatibility à zéro DOF**. La HDA locale passe jusqu’à `O_2`. Le verrou `O_3` est maintenant un **relative geometric range problem** : après soustraction indépendante des jets descriptor/full-FP/vertical, le résidu `Q_1Q_2P_3` doit appartenir à l’image d’un unique cubic readout `Psi^0`, puis son kernel ultralocal doit être fixé par un selector physique ancré. Le hard selector cohérent est une **directed symplectic Møller bi-connection** ; le coefficient ultralocal brut n’est pas canonically invariant, mais son effet Weyl devient gauge-invariant après parent-metric anchoring et matching des lower jets.

---

## 1. Discipline de statut

Chaque affirmation importante porte exactement un statut : `PROVED_HERE`, `KNOWN_THEOREM`, `SOURCE_JANUS`, `NUMERICAL_EVIDENCE`, `CONJECTURE`, `REFUTED`.

Ne jamais appeler « Janus publié » les reconstructions développées ici.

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

Le signe Janus linéaire vient du tangent physique des readouts,

\[
Dg_-|_{phys}=-Dg_+|_{phys},
\]

alors que les directions verticales parentales sont co-transportées avec le même signe de Diff. Les cross-sources sont variationnels :

\[
(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
\]

`PROVED_HERE` pour le graph-master/chain rule ; full 4D all-orders action `CONJECTURE`.

---

## 3. Constraint embedding ≠ physical readout

Distinguer

\[
\iota:\mathcal P_{red}\to\mathcal C_{parent}
\]

et

\[
r_\sigma:\mathcal C_{parent}\to\mathrm{Met},
\qquad
\mathscr E_\sigma=r_\sigma\circ\iota.
\]

Les contraintes parentales fixent les jets du constraint embedding, pas automatiquement le Hessien intrinsèque du physical readout.

`REFUTED` : universaliser `A B_2=-J_2` comme sélecteur de tout readout.

---

## 4. Dynamic soldering

Pour deux métriques spatiales positives,

\[
s=g_+\#g_-,
\qquad
X=\log(s^{-1/2}g_+s^{-1/2}),
\]

et exactement

\[
\boxed{g_\pm=s^{1/2}e^{\pm X}s^{1/2}.}
\]

Sous deck : `s` pair, `X` impair. À chaque ordre pair/impair un nouveau jet de `s/X` entre librement.

\[
\boxed{\texttt{REFUTED: inverse-soldering + positivity + deck sélectionnent la nonlinear dynamics.}}
\]

`PROVED_HERE` sur le positive Cauchy metric cone.

---

## 5. Local HDA jusqu’à `O_2`

Sous : regular nonzero-mode FP patch, une seule paire ADM/Holst, physical spatial readouts configuration-only en reduced Darboux coordinates, deux KG canoniques indépendants, same-parent descriptor pull-over, zero/boundary prescription fixée, pas de direct cross-matter density,

\[
\boxed{\mathcal O_2^{ref}=0}
\]

modulo Gauss/Diff et structure-function representative.

Le rang gravitationnel reste celui de GR et le primary TT kinetic Hessian reste celui du parent GR.

`PROVED_HERE` dans cette classe.

---

## 6. `O_3` : canal physique correct

À un fond ADM time-symmetric, un cubic configuration readout entre dans le scalar-normal differential par

\[
\boxed{Q^2P,}
\]

pas par pur `Q^3`.

Le benchmark minimal non-aveugle est

\[
\boxed{(Q_1,Q_2,P_3).}
\]

Pour

\[
L_{Q_1,Q_2}(V):=B_3(Q_1,Q_2,V),
\]

le terme source-visible nouveau est

\[
\boxed{
N[L_{Q_1,Q_2},M]\mathbb GP_3
-M[L_{Q_1,Q_2},N]\mathbb GP_3.
}
\]

Une partie ultralocale commute avec les lapses et est invisible à ce canal.

`PROVED_HERE`.

---

## 7. `O_3` : exact Fourier image

Pour un cubic symbol translation-covariant `b`,

\[
\boxed{R_b(n,m;k)=b(k+m)-b(k+n).}
\]

Le source-foliation witness géométrique est déjà nul dans la nonlinear York–CMC section family ; le 4D local multiplier representative exact reste `CONJECTURE`.

Le vrai test porte donc sur

\[
\boxed{R_{known}^{(3)}=-[C_1,C_2]_{def}|_{Q_1Q_2P_3}}
\]

après toutes les soustractions independently fixed.

---

## 8. Nouvelle séparation Jacobi vs geometric range

Dans le reduced translation module, prendre le descriptor-dependent one-cochain

\[
\boxed{c(n;k)=nk^2.}
\]

Son CE coboundary est

\[
\boxed{R(n,m;k)=(m-n)(k^2-nm).}
\]

Il est exactement CE/Jacobi closed, mais son same-base triangle defect vaut

\[
\boxed{T=-(\ell-m)(\ell-n)(m-n),}
\]

et son base-shift defect

\[
\boxed{-r(m-n)(2k+m+n+2r).}
\]

Ils sont génériquement non nuls.

Donc

\[
\boxed{\texttt{PROVED\_HERE: Jacobi closedness n'implique pas geometric readout range.}}
\]

Cela ferme l’incertitude du précédent audit.

---

## 9. Exact one-slot reconstruction theorem

Pour un residual antisymétrique sur une translation orbit connectée,

\[
\boxed{
\text{same-base triangle}
+
\text{base-shift covariance}
\iff
\exists b:\ R(n,m;k)=b(k+m)-b(k+n).
}
\]

On peut reconstruire

\[
\boxed{b(x)=b(0)+R(0,x;0).}
\]

L’additive constant est exactement le one-slot HDA-invisible multiplication modulus.

`PROVED_HERE`.

**Qualification cruciale :** ce test ne devient un no-go physique qu’après fixation/soustraction des descriptor/full-FP one-cochains admissibles. Sinon on réintroduit simplement l’unrestricted homotopy freedom sous un autre nom.

---

## 10. Relative geometric obstruction

Définir

\[
\mathcal D_{desc}^{(3)},\qquad
\mathcal D_{read}^{(3)},\qquad
\mathcal I_{vert}
\]

comme les classes admissibles descriptor/source-target, physical cubic readout et vertical/Gauss/Diff/conormal.

Le bon objet est

\[
\boxed{
H^2_{geom}
=
Z^2_{CE}/
\bigl(d\mathcal D_{desc}^{(3)}+d\mathcal D_{read}^{(3)}+\mathcal I_{vert}\bigr).
}
\]

Le current cubic completion existe dans la classe déclarée seulement si

\[
\boxed{[R_3]_{geom}=0.}
\]

`PROVED_HERE` comme formulation exacte du restricted completion problem.

Après fixed descriptor subtraction,

\[
\boxed{R_{red}=R_3-R_{desc}-R_{vert}}
\]

doit appartenir à `d D_read`.

---

## 11. `Psi^0` principal-symbol Hodge test

Pour un classical homogeneous order-zero principal readout symbol `b_0(k)`,

\[
b_0(\lambda k)=b_0(k)
\]

et

\[
\mathcal B_a=\partial_{k_a}b_0
\]

est degree `-1` et tangentiel au momentum sphere :

\[
\boxed{k^a\mathcal B_a=0.}
\]

Sur `S^2`, écrire la tangent one-form `beta`. Le one-slot principal reconstruction est

\[
\boxed{\beta=d_{S^2}b_0.}
\]

Comme

\[
H^1_{dR}(S^2)=0,
\]

on a

\[
\boxed{
\text{principal one-slot repairable}
\iff
d_{S^2}\beta=0.
}
\]

La Hodge decomposition est

\[
\boxed{\beta=df+*d\psi}
\]

sans harmonic one-form. Le coexact block `*d psi` est donc un direct `Psi^0` no-go witness.

`PROVED_HERE` sous la classical-symbol assumption.

---

## 12. Cross-slot symmetry reste indépendante

Passer triangle/base-shift/Hodge séparément dans `(Q_1,Q_2|P_3)` ne suffit pas.

Les potentiels reconstruits dans

\[
(Q_1,Q_2|P_3),
\quad
(Q_1,Q_3|P_2),
\quad
(Q_2,Q_3|P_1)
\]

doivent provenir d’un **seul** symmetric third Fréchet derivative `B_3`.

Wrong cross-slot symmetry, symbol order ou radial homogeneity est un no-go distinct.

`PROVED_HERE`.

---

## 13. `O_3` ultralocal modulus

Le witness

\[
H=\operatorname{diag}(1,-1,0)f(z)
\]

donne

\[
H^3=\operatorname{diag}(1,-1,0)f^3(z),
\]

encore TT.

À un flat isotropic point, le pure `TTT->T` ultralocal `O(3)`-equivariant cubic channel est one-dimensional.

Mais sous un nonlinear canonical base reparametrization

\[
Q'=Q+\frac16A_3(Q,Q,Q)+\cdots,
\]

avec cotangent lift,

\[
\boxed{B_3'=B_3-LA_3.}
\]

Donc le raw coefficient n’est pas invariant dans la unanchored canonical category.

`REFUTED` : le raw `TTT->T` coefficient est un canonical-coordinate invariant.

---

## 14. Parent-metric anchored Weyl selector

Fixer le parent spatial metric/coframe comme geometric anchor enlève les nonlinear base reparametrizations qui changent la signification géométrique du parent variable.

Pour deux readouts anchored qui coïncident jusqu’à `O_2`, avec

\[
\Delta h_3=\tilde h_3-h_3,
\]

la cubic curvature difference est exactement

\[
\boxed{\Delta C^{(3)}=C^{(1)}[\Delta h_3].}
\]

Sur flat background, un cubic-order gauge change preserving lower jets ajoute

\[
\mathcal L_{\xi_3}g_0,
\]

et linearized Weyl l’annule. Donc

\[
\boxed{\Delta C_W^{(3)}=C_W^{(1)}[\Delta h_3]}
\]

est gauge-invariant dans cette anchored/lower-jet-matched category.

Pour le witness `H^3`, `C_W^(1)[H^3]` est génériquement nonzero si `partial_z^2(f^3) != 0`.

Ainsi le remaining anchored scalar modulus est physiquement testable.

`PROVED_HERE` sous les hypothèses affichées.

---

## 15. Overdetermined hard selector

Si

\[
\Delta h_3=c\,U_3(H,H,H),
\]

un nonblind Weyl/radiative probe `ell` fixe

\[
\boxed{
c=
\frac{\langle\ell,\Delta C_W^{(3)}\rangle}
{\langle\ell,C_W^{(1)}[U_3]\rangle}.
}
\]

Un vrai universal coefficient doit donner la même valeur pour tous les incoming packets/polarizations/probes admissibles.

Deux valeurs incompatibles fournissent un no-go précis pour la anchored one-parameter cubic completion.

Actual value of `c`: `OPEN`.

---

## 16. Metric-only Born connection no-go

Toute universal ultralocal pointwise metric-only affine connection sur le positive metric cone ne produit que des pointwise algebraic geodesic jets et ne peut encoder les elliptic/pseudodifferential/boundary structures déjà requises.

\[
\boxed{\texttt{REFUTED: universal ultralocal metric-only affine connection = complete Born selector.}}
\]

---

## 17. Symplectic augmented-data connection

Une augmented map

\[
\mathfrak E=(\mathcal E,\mathcal B)
\]

avec invertible `D mathfrak E` définit

\[
\Gamma^{\mathfrak E}=(D\mathfrak E)^{-1}D^2\mathfrak E.
\]

Elle est flat et torsion-free mais pas automatiquement symplectic.

Avec

\[
\Omega_{\mathfrak E}=(\mathfrak E^{-1})^*\Omega,
\qquad
J=\mathfrak E^{-1}A\mathfrak E,
\]

\[
\boxed{J^*\Omega=-\Omega\iff A^*\Omega_{\mathfrak E}=-\Omega_{\mathfrak E}.}
\]

Le defect est

\[
\boxed{\mathcal K^{\mathfrak E}=\nabla^{\mathfrak E}\Omega.}
\]

`REFUTED` : invertible residual+boundary chart + constant sign grading suffit comme canonical Born selector.

---

## 18. Directed Møller bi-connection

Sur un hard scattering patch,

\[
W_{in},W_{out}:\mathcal P_0\to\mathcal P
\]

induisent

\[
\nabla^{in}=W_{in*}d,
\qquad
\nabla^{out}=W_{out*}d.
\]

Toutes deux sont flat, torsion-free, symplectic.

Pour

\[
S=W_{out}^{-1}W_{in},
\]

\[
\boxed{\nabla^{in}=\nabla^{out}\iff S\text{ affine}.}
\]

Le scattering gravitationnel nonlinéaire rend donc une unique common flat connection génériquement trop forte.

Avec

\[
J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
J_{-+}=W_{in}R_0W_{out}^{-1},
\]

\[
\boxed{J_{+-}^*\Omega=-\Omega,}
\]

\[
\boxed{J_{+-}^*\nabla^{out}=\nabla^{in}.}
\]

Le hard object est une directed affine anti-symplectic correspondence entre deux canonical affine structures sur le même phase space.

`PROVED_HERE` sous standard local Møller assumptions.

---

## 19. Covariant hard/local matching

Raw `D^2J,D^3J` sont chart-dependent. L’invariant est

\[
\boxed{
\mathfrak H_J(X,Y)
=\nabla^{out}_{dJX}(dJY)-dJ(\nabla^{in}_XY).
}
\]

Hard Møller donne

\[
\boxed{\mathfrak H_J=0.}
\]

Donc le local/hard overlap doit être testé covariantly, puis physiquement par anchored observables ; pas par égalité brute de cubic Taylor coefficients.

---

## 20. Exact master / restricted Maurer–Cartan

Le non-circular exact problem reste

\[
\boxed{\mathcal M(\mathcal G(E))=0}
\]

ou

\[
\boxed{
\mathfrak F(E,c)=
\begin{pmatrix}
c-\mathcal G(E)\\
\delta_0c+\frac12[c,c]_{def}\\
\mathcal Q(E,c)
\end{pmatrix}=0.
}
\]

Kuranishi/IFT/Nash–Moser existence : `CONJECTURE` pending functional-analytic estimates.

---

## 21. Cartan compatibility / fermions

Pour KG/connection-blind matter,

\[
B=0,
\qquad
\varpi_- =\omega[e_-],
\qquad
\iota^*\Omega_{comp}=0.
\]

Pour Dirac matter,

\[
\varpi_- =\omega[e_-],
\qquad
B=-\mathcal L_{e_-}^{-1}J_{spin,-}.
\]

`B` reste algebraically reconstructed ; pas de second kinetic connection ni second Lorentz group.

`PROVED_HERE`.

La frontière fermionique est le canonical Dirac-bracket HDA.

---

## 22. Kerr/JSG / boundary

Le linear ADM charge grading reste

\[
(E,P_i,J_i,K_i)_-=(-E,-P_i,+J_i,+K_i)_+,
\]

compatible avec JSG `P^mu` odd / `J^{mu nu}` even (`SOURCE_JANUS`).

Le centered stationary Kerr/Poincare/Holst boundary sector passe dans le standard torsion-free asymptotically-flat regime.

La frontière globale reste BMS/Wald–Zoupas hard-soft-corner matching.

---

## 23. Current P0 ladder

### P0-A — coefficient-complete local `O_3`

Calculer séparément

\[
R_{raw}^{(3)},
\quad
R_{HDA/Diff}^{(3)},
\quad
R_{desc}^{(3)},
\quad
R_{vert}^{(3)},
\quad
R_{red}^{(3)}.
\]

Puis tester `R_red` dans cet ordre :

\[
\boxed{
\text{triangle/base-shift}
\to
\text{principal }S^2\text{ Hodge curl}
\to
\text{cross-slot symmetry}
\to
\text{full }\Psi^0\text{ finite-difference reconstruction}.
}
\]

### P0-B — anchored predictivity

Après Stage A, quotient canonical chart freedom, fixer parent metric/coframe anchor, puis imposer un même `c` sur tous les nonblind Weyl/radiative hard probes.

### P0-C — exact existence

Restricted Maurer–Cartan/readout equation + tame/Sobolev invertibility.

### P0-D — global boundary

Explicit BMS/Wald–Zoupas hard-soft-corner matching.

### P1 — fermions

Full canonical torsion-free Dirac/Holst reduction avec deux induced readouts et une seule parent HDA.

---

## 24. Latest checkpoints

- `48822306b4670deef379e772aba538fb88478553` — explicit CE-exact/Jacobi-closed but non-readout cubic witness + exact reconstruction theorem.
- `49c2743f812540b7e55e4e029161cb6b879aa26c` — relative geometric `O_3` obstruction quotient.
- `bc8a57ce13e564393554284891a299a13c3a9d7c` — `Psi^0` momentum-sphere Hodge reconstruction.
- `318a84284a54bd1839cd2241620fe5d30ead7304` — anchored cubic Weyl gauge-invariance audit.
- `9e29befbd991ac04b165c1aeb1867cfe195a4ef9` — claim/no-go/derivation delta for the above passes.

Earlier immediate predecessors:

- `83d9ef8016f000f02145d1e8c927a82ca5b112bf` — symplectic augmented Born connection.
- `4ec5aaf2b73340c5dccc353e222def345869edb6` — directed Møller bi-connection.
- `a1f512c7ee5dcc167f8102df794cf4fe8418e47d` — covariant cubic HDA↔Møller matching.
- `ded6ec9cf7300bcbfd8b0b85e26162d7043e5ca7` — fiber-preserving canonical chart group.
- `ab8adeb3193f4e1260682eaf0393f39dc6188dce` — first anchored cubic Weyl selector.

---

## 25. Ce qui n’est toujours PAS prouvé

- aucune complete explicit 4D all-orders Born–Janus action ;
- aucun coefficient-complete full `O_3` PASS ;
- aucune évaluation tensorielle explicite de `R_red^(3)` ;
- aucune valeur hard universelle du anchored cubic scalar `c` ;
- aucune convergence du formal readout series ;
- aucune global BMS/corner theorem ;
- aucune nonlinear Hamiltonian boundedness theorem ;
- aucune QFT vacuum/unitarity/soft-graviton completion.
