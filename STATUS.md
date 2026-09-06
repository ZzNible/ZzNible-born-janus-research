# STATUS — Born–Janus

**Date canonique : 2026-09-06**

## État en une phrase

La completion candidate la plus robuste reste **one gravitational phase space / two induced physical metrics / two independent own-sheet minimal matter sectors / one parent Diff-Lorentz**. Le Layer-I réduit possède des PASS TT et scalaires non triviaux, mais le lift local régulier est maintenant fortement fermé par plusieurs no-go, dont le coeur gauge-even / TT-odd est kernel-checked in Lean. L'audit source 2024 a aussi clarifié un fork essentiel : le papier EPJC varie deux métriques indépendamment et choisit `kappa=-1`; notre one-parent architecture est donc une completion/modification, pas une reformulation du dernier Janus publié. La frontière P0 est désormais : **construire/fermer une unique contrainte scalaire/Hamiltonienne parentale, ou obtenir le no-go minimal qui impose de relâcher une hypothèse.**

## 1. Architecture survivante

Un seul contenu gravitationnel propagatif :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux métriques physiques :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières indépendantes :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient des Jacobiennes opposées sur le tangent physique :

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys},}
\]

et non d'un second spin-2 fondamental de kinetic sign opposé.

Les cross-sources viennent par chain rule :

\[
\boxed{(Dg_+)^\dagger T_+ + (Dg_-)^\dagger T_-}. 
\]

Cette architecture est `CONJECTURE` comme completion globale ; ses sous-résultats sont classés séparément dans les ledgers.

## 2. Fork source clarifié : 2015 versus 2024

### 2015

La bivariation anti-diagonale est bien `SOURCE_JANUS`. Interprétée comme restriction holonome `g_-=F[g_+]`, elle donne par chain rule une seule équation projetée :

\[
\boxed{E_+ + DF^\dagger E_-=0.}
\]

Le cas anti-diagonal donne schématiquement `E_+-E_-=0`, pas deux Euler equations indépendantes.

Verdict : `PROVED_HERE`; Banach-space chain rule kernel-checked in Lean.

### 2024 EPJC

Le papier 2024 contient deux termes Einstein–Hilbert et dit explicitement varier `g` et `\bar g` indépendamment. Il choisit

\[
\boxed{\kappa=-1}
\]

pour obtenir les lois newtoniennes voulues.

Verdict : `SOURCE_JANUS`.

Donc :

\[
\boxed{\text{2024 published architecture} \neq \text{one-parent Born-Janus completion}.}
\]

Aucun mécanisme Hamiltonien audité dans la source 2024 ne supprime explicitement la deuxième direction TT indépendante.

## 3. Hard/TT Layer I

Le hard reduced deck reste anti-symplectique et le nonlinear common est forcé/reconstruit, sans nouvelle donnée TT homogène indépendante.

Radiation open-FLRW :

\[
\boxed{a''/a=1}
\]

sur les deux signed sheets.

Dust+radiation :

\[
\boxed{a''/a=1+\sigma A/(2a),}
\]

avec potentiel TT short-range en conformal time.

Verdict :

\[
\boxed{\texttt{PASS: hard TT reduced deck across regular radiation/dust patches}.}
\]

## 4. Scalar Layer I

La correction de comptage est acquise : dust+radiation dans deux secteurs indépendants donne quatre paires matière scalaires, et zéro paire scalaire gravitationnelle nouvelle sur le benchmark réduit testé.

La famille

\[
\boxed{g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3)}
\]

possède une région saine explicite :

\[
\boxed{\mu>3/2.}
\]

Sur le patch testé : no lapse/shift pole, radiation kinetic positif, potential positif, transition dust/radiation régulière, no new scalar graviton pair.

Verdict :

\[
\boxed{\texttt{PASS: nontrivial multi-era scalar Layer-I for }\mu>3/2.}
\]

`mu=1/2` strict reciprocity et `mu=1` échouent au kinetic scalar test.

## 5. Preferred reduced chart

Le benchmark explicite reste

\[
\boxed{g_\pm=\bar g\exp(\pm X+\nu X^2),\qquad \nu=\mu-1/2>1.}
\]

avec central benchmark

\[
\boxed{\mu=2,\qquad \nu=3/2.}
\]

et reconstructed soldering

\[
\boxed{s=\bar g\exp(\nu X^2),\qquad g_-=s^Tg_+^{-1}s.}
\]

`PROVED_HERE` kinematically on the tested commuting/self-adjoint patch : correct odd tangent, exact sheet exchange, generalized inverse-soldering, no finite matrix-exponential pole, no independent soldering pair.

Full nonlinear selector status : `CONJECTURE`.

## 6. Regular same-slice local route now sharply closed

For one ADM pair, two regular finite-jet same-slice metric readouts with one diagonal Diff cannot be both :

- gauge-even on pure Diff tangents;
- exactly TT-odd on a nonzero physical TT tangent.

Regularity at `k=0` forces both readouts to fix the gauge-limit directions; exact TT oddness then gives the contradiction `h_TT=-h_TT`.

Momentum/extrinsic-curvature dependence does not help because the witness can be chosen with `p=0`.

Verdict :

\[
\boxed{\texttt{REFUTED: regular finite-jet same-slice one-ADM-pair realization with exact one-Diff + TT-odd grading}.}
\]

The explicit witness core is Lean kernel-checked.

Remaining one-state escapes require nonlocal/pseudodifferential dressing, history/boundary structure, singular/nonanalytic conversion, or extra reference structure whose constraints/DOF must be counted.

## 7. Published equations are not generically one-state local redundancies

The published FLRW system evolves distinct `a,b` with a shared conserved quantity; this is not a local relation `b=F(a)`.

At TT principal-symbol level, if one Einstein-like metric equation were a regular local invertible consequence of the other, their characteristic null cones would have to coincide, forcing conformality on the tested Lorentzian patch.

Generic Janus FLRW backgrounds have distinct scale factors and are not generically conformal in that sense.

Verdict :

\[
\boxed{\texttt{REFUTED: generic published two-equation Janus pair is a regular local one-state redundancy}.}
\]

## 8. 2024 interaction sector: Bianchi is insufficient

The 2024 paper defines interaction tensors variationally and states that the missing exact interaction tensor is imposed/determined by Bianchi/zero divergence.

But

\[
\nabla_\mu X^{\mu\nu}=J^\nu
\]

does not fix a symmetric tensor uniquely.

Explicit flat Fourier witness : for `k` in the `t-z` plane,

\[
X_{xx}=a,\qquad X_{yy}=-a,
\]

all other components zero, gives

\[
k_\mu X^{\mu\nu}=0
\]

with `X\neq0` for `a\neq0`.

Therefore `X_0` and `X_0+X` have the same divergence.

Verdict :

\[
\boxed{\texttt{REFUTED: Bianchi/zero-divergence alone uniquely determines the full interaction tensor}.}
\]

In addition, local action origin requires Helmholtz/inverse-variational integrability, not merely divergence conditions.

## 9. Direct cross-matter action obstruction

A generic local cross-matter term capable of generating an opposite-sector stress also varies the opposite matter field and changes its equation.

For canonical KG, if

\[
E_{int}=A(x)E_{KG}
\]

with zeroth-order local `A`, Helmholtz formal self-adjointness forces

\[
[E_{KG},A]=0,
\]

hence `\nabla A=0` on a connected patch.

Then the surviving scalar-dependent term is only a constant multiple of the own-sheet KG action modulo null/boundary terms and cannot source the independent opposite metric.

Verdict :

\[
\boxed{\texttt{REFUTED: generic ordinary local direct cross action + opposite KG source + unchanged own-sheet KG dynamics}.}
\]

The one-parent chain-rule architecture avoids this because matter remains minimal in `g_\pm[z]` while `z` variation produces the cross-source.

## 10. 2024 two-EH TT block and minimal one-graviton repair

Conditional on the unspecified interactions containing no hidden pure-gravity two-derivative terms that modify the principal TT Hessian, the 2024 `\kappa=-1` two-EH block is abstractly

\[
\boxed{K_0=\operatorname{diag}(A,-B),\qquad A,B>0.}
\]

It is nondegenerate and indefinite. This algebra is Lean kernel-checked.

A derivative-free potential cannot change this velocity Hessian.

To reach one physical TT pair locally, a real degeneracy/constraint mechanism is needed. Minimal target :

\[
\boxed{K_{rel}=\lambda\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad \lambda>0.}
\]

Common vector `(1,1)` is kernel; relative `(1,-1)` is healthy.

The linear source splits as common `T_++T_-` and relative `T_+-T_-`.

Bare deletion of common mode imposes `T_++T_-=0`; common response must instead be auxiliary/reconstructed/constraint-controlled.

This repair is **our completion candidate**, not `SOURCE_JANUS`.

## 11. Formal verification status

Pinned environment :

- Lean `v4.34.0-rc2`;
- Mathlib `810b3888d0aa94294b18587c453466bc86c1f0fc`;
- CI target `lake build BornJanus`.

Kernel-checked structural pieces :

- constrained graph variation / anti-diagonal projection;
- `diag(A,-B)` determinant and sign witnesses;
- rank-one relative target and source decomposition;
- explicit regular gauge-even / TT-odd witness contradiction.

The flat Bianchi nonuniqueness theorem is formalized in `BornJanus/FlatBianchiKernel.lean`; machine-checking status is attached only after a green CI for the current file version.

Lean does not by itself prove the full published Janus model has a physical ghost or that no completion exists. Applicability remains conditional on the audited action/principal-sector assumptions.

## 12. Current local Layer-II verdict

No regular local class tested so far realizes simultaneously :

\[
\boxed{\text{one graviton + one HDA + odd TT + healthy scalar second jet + two independent exact-minimal matters}.}
\]

This is not yet a universal no-go over every imaginable local field theory.

Still-open routes :

- genuine nonlocal/history-dependent parent scalar generator;
- BV/Peierls/boundary-defined lift;
- singular/irregular constraint conversion with full Dirac count;
- explicit rank-one derivative/constraint repair of the 2024 two-metric principal sector;
- relaxation of one named central assumption.

## 13. JSG / asymptotic grading

Source benchmark remains :

\[
\boxed{P^\mu\text{ odd under PT},\qquad J^{\mu\nu}\text{ even}.}
\]

Do not extrapolate a uniform antipode `-I` to all local phase-space directions.

Kerr benchmark remains `(M,a)->(-M,-a)`, hence `(M,J)->(-M,+J)`.

## 14. P0 now

Two equivalent formulations of the decisive task :

### One-parent route

Construct and close one parent scalar/Hamiltonian constraint whose reduction reproduces the healthy readout family, TT odd grading and two own-sheet minimal matter sectors.

### Starting from 2024 two-metric action

Exhibit an explicit degeneracy/gauge/second-class mechanism reducing the two metric directions to one physical gravitational pair while preserving arbitrary independent matter, Helmholtz integrability and the intended cross-source signs.

If neither is possible, identify the **minimal assumption** that must be changed.

## 15. QFT

Paused. Aucun résultat quantique n'est promu depuis les classical reduced PASSes. The classical interaction/DOF problem must be closed first.