# STATUS — Born–Janus

**Date canonique : 2026-09-11**

## État en une phrase

La piste survivante est : **un seul phase space gravitationnel Cartan/Holst, deux readouts physiques `g_±[z]`, deux matières own-sheet indépendantes, une seule Diff/Lorentz parentale, readouts spatiaux physiques configuration-only sur la reduced slice, et auxiliaires embedding/localizer/compatibility à zéro DOF**. La HDA locale passe jusqu’à `O_2`. Le problème `O_3` est maintenant séparé en (A) un range problem explicite `Q^2P` pour le cubic readout non-ultralocal et (B) un modulus ultralocal qui est chart-gauge dans la catégorie canonique non ancrée mais devient curvature-visible après parent-metric anchoring. Le selector hard cohérent n’est pas une unique connexion affine : il est naturellement une **directed symplectic Møller bi-connection**. La frontière exacte reste le restricted Maurer–Cartan/readout problem ; la frontière globale reste BMS/Wald–Zoupas hard-soft-corner matching.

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

## 3. Parent constraint embedding ≠ physical readout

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

Les contraintes parentales fixent les jets du constraint embedding, pas automatiquement le Hessien intrinsèque du physical readout. L’ancienne universalisation `A B_2=-J_2` comme sélecteur de tout readout est `REFUTED`.

---

## 4. Dynamic soldering = cinématique exacte, pas dynamique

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

## 6. `O_3` Stage A — local consistency

À un fond ADM time-symmetric, un cubic configuration readout entre par

\[
\boxed{Q^2P,}
\]

pas par pur `Q^3`. Le benchmark minimal non-aveugle est `(Q_1,Q_2,P_3)`.

Pour

\[
L_{Q_1,Q_2}(V):=B_3(Q_1,Q_2,V),
\]

le nouveau terme source-visible prend la forme

\[
\boxed{
N[L_{Q_1,Q_2},M]\mathbb GP_3
-M[L_{Q_1,Q_2},N]\mathbb GP_3.
}
\]

Une partie ultralocale commute avec les lapses et est invisible à ce canal.

En Fourier, pour un symbol `b`,

\[
\boxed{R_b(n,m;k)=b(k+m)-b(k+n).}
\]

Le vrai P0-A est donc : calculer explicitement

\[
R_{known}^{(3)}=-[C_1,C_2]_{def}|_{Q_1Q_2P_3}
\]

et tester directement son appartenance à l’image du symmetric `Psi^0` cubic readout operator, avec Ward controls, cross-slot Schwarz symmetry, base-shift consistency et symbol-order tests.

La simple triangle identity Fourier est un diagnostic de reconstruction mais n’a pas été prouvée indépendante du full HDA/Jacobi module ; toute formulation plus forte est `REFUTED`.

---

## 7. `O_3` ultralocal modulus

Un witness TT

\[
H=\operatorname{diag}(1,-1,0)f(z)
\]

donne

\[
H^3=\operatorname{diag}(1,-1,0)f(z)^3,
\]

encore TT. Donc le HDA-invisible multiplication kernel peut contenir une direction physique.

À un flat isotropic point, le pure `TTT→T` ultralocal `O(3)`-equivariant cubic channel est one-dimensional.

Mais ce coefficient n’est **pas** invariant sous toute canonical chart change qui préserve la configuration polarization.

Pour

\[
Q'=Q+\frac16A_3(Q,Q,Q)+O(Q^4)
\]

avec cotangent lift canonique et `A_2=0`, un readout

\[
g=g_0+LQ+\frac12B_2(Q,Q)+\frac16B_3(Q,Q,Q)+\cdots
\]

se transforme selon

\[
\boxed{B_3'=B_3-LA_3.}
\]

Comme `L|_{TT}` est nondegenerate, le unique `TTT→T` scalar peut être déplacé arbitrairement dans la **unanchored canonical category**.

\[
\boxed{\texttt{REFUTED: le raw }TTT\to T\texttt{ coefficient est un canonical-coordinate invariant.}}
\]

---

## 8. Parent-metric anchored category

Si le parent spatial metric/coframe est fixé comme geometric anchor, les nonlinear base reparametrizations qui changent cet anchor ne sont plus de simples changements de coordonnées admissibles.

Dans cette catégorie, deux completions qui coïncident jusqu’à `O_2` et diffèrent par

\[
\Delta g^{(3)}=c\,U_3(H,H,H)
\]

ont

\[
\boxed{
\Delta C_{Weyl}^{(3)}
=c\,C_{Weyl}^{(1)}[U_3(H,H,H)].
}
\]

Pour le witness TT ci-dessus, le linearized curvature contient `partial_z^2(f^3)` et est generically nonzero.

Donc le anchored cubic scalar est curvature-visible. `PROVED_HERE` localement.

Le hard selector doit alors comparer un **invariant Weyl/radiative observable**, pas un raw chart coefficient. Un nonblind probe fixe `c` linéairement ; plusieurs probes surdéterminent le même scalar. Des valeurs incompatibles constituent un no-go précis pour l’anchored completion.

Actual hard value of `c`: `OPEN`.

---

## 9. Metric-only Born connection no-go

Toute universal ultralocal pointwise metric-only affine connection sur le positive metric cone appartient à une finite `GL(3)`-equivariant family whose geodesic jets are pointwise algebraic. Elle ne peut encoder les elliptic/pseudodifferential/boundary structures déjà requises.

\[
\boxed{\texttt{REFUTED: universal ultralocal metric-only affine connection = complete Born selector.}}
\]

---

## 10. Augmented Born connection — symplectic correction

Une augmented coordinate map

\[
\mathfrak E=(\mathcal E,\mathcal B)
\]

avec invertible `D mathfrak E` définit

\[
\Gamma^{\mathfrak E}=(D\mathfrak E)^{-1}D^2\mathfrak E.
\]

Cette connection est flat et torsion-free, mais **pas automatiquement symplectic**.

Transporter

\[
\Omega_{\mathfrak E}:=(\mathfrak E^{-1})^*\Omega.
\]

Pour

\[
J=\mathfrak E^{-1}A\mathfrak E,
\]

on a exactement

\[
\boxed{J^*\Omega=-\Omega\iff A^*\Omega_{\mathfrak E}=-\Omega_{\mathfrak E}.}
\]

Le symplectic defect du selector connection est

\[
\boxed{\mathcal K^{\mathfrak E}=\nabla^{\mathfrak E}\Omega.}
\]

`K=0` iff the transported symplectic form is constant in the affine data coordinates.

\[
\boxed{\texttt{REFUTED: invertible residual+boundary chart + constant sign grading suffit comme canonical Born selector.}}
\]

---

## 11. Directed Møller bi-connection

Sur un hard scattering patch, let

\[
W_{in},W_{out}:\mathcal P_0\to\mathcal P
\]

be symplectic Møller maps from the same free Darboux phase space. They induce

\[
\nabla^{in}=W_{in*}d,
\qquad
\nabla^{out}=W_{out*}d.
\]

Both are flat, torsion-free and symplectic.

For

\[
S=W_{out}^{-1}W_{in},
\]

\[
\boxed{
\nabla^{in}=\nabla^{out}
\iff
S\text{ affine in the chosen free Darboux chart}.}
\]

Since interacting scattering is nonlinear, demanding one common flat connection is generically too strong.

Define

\[
J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
J_{-+}=W_{in}R_0W_{out}^{-1}.
\]

Then

\[
\boxed{
J_{+-}^*\Omega=-\Omega,
\quad
J_{-+}=J_{+-}^{-1},
}
\]

and

\[
\boxed{
J_{+-}^*\nabla^{out}=\nabla^{in},
\qquad
J_{-+}^*\nabla^{in}=\nabla^{out}.
}
\]

`PROVED_HERE` under the standard local Møller assumptions.

The correct hard object is therefore a **directed affine anti-symplectic correspondence between two canonical affine structures on the same one-parent phase space**, not two gravities.

---

## 12. Covariant hard/local matching

Raw `D^2J,D^3J` coefficients depend on the chosen chart. The invariant affine defect is

\[
\boxed{
\mathfrak H_J(X,Y)
=\nabla^{out}_{dJX}(dJY)-dJ(\nabla^{in}_X Y).
}
\]

Hard Møller gives

\[
\boxed{\mathfrak H_J=0.}
\]

In mixed in→out affine coordinates the cross-deck is exactly the free linear grading `R_0`; nonlinear same-chart deck jets are induced by the scattering chart transition.

Thus

\[
\boxed{\texttt{REFUTED: bare raw cubic HDA/Møller coefficient equality is coordinate invariant.}}
\]

The true overlap condition is affine-defect vanishing after an admissible chart-transfer, modulo gauge/conormal directions, while preserving the configuration-only and allowed symbol class.

---

## 13. Scattering connection jets

For

\[
S(y)=y+\frac12S_2(y,y)+\frac16S_3(y,y,y)+\cdots,
\]

the inverse has

\[
T_2=-S_2,
\]

\[
T_3(x,y,z)=S_2(x,S_2(y,z))+S_2(y,S_2(x,z))+S_2(z,S_2(x,y))-S_3(x,y,z).
\]

In out coordinates,

\[
(\nabla^{in}-\nabla^{out})_0=-S_2
\]

in the documented convention, and

\[
(D\Gamma^{in})_0[h](u,v)
=S_2(u,S_2(h,v))+S_2(v,S_2(h,u))-S_3(h,u,v).
\]

Same-chart deck jets and connection-difference jets therefore encode the same scattering geometry; they are not independent hard data.

---

## 14. Exact master / restricted Maurer–Cartan

If an exact extended parent first-class system exists with regular equivariant second-class auxiliaries, their Dirac reduction preserves exactly the first-class parent algebra and adds no gravitational pair. `PROVED_HERE`.

But `E=Ext_{C[E]}F_S` is circular because extension along trial gauge leaves assumes closure.

The exact non-circular problem remains

\[
\boxed{\mathcal M(\mathcal G(E))=0}
\]

or, with independent deformation `c`,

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

Kuranishi/IFT/Nash-Moser existence is `CONJECTURE` pending estimates.

---

## 15. Cartan compatibility / Dirac matter

For KG/connection-blind matter,

\[
B=0,
\qquad
\varpi_- =\omega[e_-],
\qquad
\iota^*\Omega_{comp}=0.
\]

For Dirac matter,

\[
T_-=0,
\qquad
\mathcal L_{e_-}(B)+J_{spin,-}=0,
\]

hence

\[
\varpi_- =\omega[e_-],
\qquad
B=-\mathcal L_{e_-}^{-1}J_{spin,-}.
\]

`B` remains algebraically reconstructed. No independent kinetic minus connection or second Lorentz group is required. `PROVED_HERE`.

The Dirac frontier is canonical fermionic Dirac-bracket HDA.

---

## 16. Kerr/JSG / Poincare boundary

The linear ADM charge grading remains

\[
(E,P_i,J_i,K_i)_-=(-E,-P_i,+J_i,+K_i)_+,
\]

matching JSG `P^mu` odd / `J^{mu nu}` even (`SOURCE_JANUS`). Leading Kerr spin is realized by one pair with opposite own normal and parent-oriented momentum bookkeeping. Standard stationary centered Poincare/Holst boundary tests pass in the declared torsion-free asymptotic sector.

---

## 17. BMS global frontier

Hard radiative block anti-Poisson and soft canonical block Poisson refute a uniform single-object symplectic/anti-symplectic map in the minimal BMS model.

A decoupled product nevertheless admits a source-target Poisson isomorphism

\[
(\mathcal P,\Pi_h+\Pi_s)
\to
(\mathcal P,-\Pi_h+\Pi_s).
\]

Thus the real global test is preservation of the physical hard-soft/corner/memory matching submanifold and its cross Poisson structure. `OPEN`.

---

## 18. Current P0 ladder

### P0-A — local `O_3` consistency
Compute coefficient-complete `R_known^(3)|_{Q1Q2P3}` and test its direct range in the symmetric `Psi^0` readout class.

### P0-B — anchored predictivity
After Stage A, quotient canonical chart freedom, fix the parent metric/coframe anchor, then require one remaining cubic scalar to fit **all** nonblind invariant Weyl/scattering probes. Hard Møller bi-connection organizes the canonical in/out data but does not replace the metric anchor.

### P0-C — exact master existence
Study restricted Maurer–Cartan/readout equation, cohomology and tame/Sobolev invertibility.

### P0-D — global boundary
Explicit BMS/Wald–Zoupas hard-soft-corner matching.

### P1 — fermions
Full canonical torsion-free Dirac/Holst HDA with two induced readouts and one parent gauge algebra.

---

## 19. Latest checkpoints

- `83d9ef8016f000f02145d1e8c927a82ca5b112bf` — symplectic augmented Born connection, 30 iterations.
- `4ec5aaf2b73340c5dccc353e222def345869edb6` — directed Møller bi-connection, 28 iterations.
- `a1f512c7ee5dcc167f8102df794cf4fe8418e47d` — covariant cubic HDA↔Møller jet matching, 30 iterations.
- `ded6ec9cf7300bcbfd8b0b85e26162d7043e5ca7` — fiber-preserving canonical chart group, 26 iterations.
- `ab8adeb3193f4e1260682eaf0393f39dc6188dce` — anchored cubic Weyl observable, 24 iterations.
- `ac894cc564ff604af1990f729477c86bac819f11` — consolidated claim/no-go/derivation delta for the above passes.

---

## 20. Ce qui n’est toujours PAS prouvé

- aucune complete explicit 4D all-orders Born–Janus action ;
- aucun coefficient-complete full `O_3` PASS ;
- aucune convergence du formal readout series ;
- aucune global BMS/corner theorem ;
- aucune nonlinear Hamiltonian boundedness theorem ;
- aucune QFT vacuum/unitarity/soft-graviton completion.
