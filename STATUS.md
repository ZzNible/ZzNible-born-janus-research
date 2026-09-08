# STATUS — Born–Janus

**Date canonique : 2026-09-08**

## État en une phrase

La piste survivante reste **un seul phase space gravitationnel / deux métriques physiques induites / deux matières own-sheet indépendantes / une seule Diff-Lorentz parentale / readout physique spatialement pseudodifférentiel / aucune seconde paire spin-2**. Le premier cocycle `C_1` passe localement. Les derniers calculs ont toutefois montré que « dépendre seulement des coordonnées FP » ne sélectionne pas une extension nonlinear : dans un chart abélianisé `Y=T`, donc l'homotopie arbitraire est déjà FP. Une **section closure-independent explicite** est maintenant disponible localement en transportant le deck réduit anti-symplectique le long des feuilles de jauge du parent de référence `C_0`. Le P0 non circulaire est désormais le calcul du résidu second ordre `O_2^ref` de cette classe fixée.

---

## 1. Source Janus versus completion Born–Janus

### `SOURCE_JANUS`

Le corpus Petit/Souriau/Janus fournit les métriques conjuguées, les deux familles géodésiques, les lois de sources croisées dans plusieurs régimes et le grading JSG/PT. La formulation EPJC 2024 varie deux métriques et contient deux blocs Einstein–Hilbert.

### `PROVED_HERE`

Notre architecture one-parent n'est **pas** « Janus publié ». C'est une completion candidate construite et testée ici pour éviter deux spin-2 indépendants tout en reproduisant le signe Janus par chain rule.

---

## 2. Architecture one-parent survivante

Un seul contenu gravitationnel fondamental :

\[
\boxed{z\in\mathcal P_{grav}.}
\]

Deux métriques physiques induites :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières propres :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient du tangent des readouts sur le quotient physique :

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys},}
\]

alors que les directions de jauge parentales sont even/transportées par la même Diff.

Les sources parentales viennent par chain rule :

\[
\boxed{(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_- .}
\]

Architecture globale : `CONJECTURE`.

---

## 3. No-go locaux encore structurants

### `REFUTED`

- deux EH/GR indépendants comme one-graviton completion sans mécanisme explicite de dégénérescence ;
- metric-only local natural antipode ;
- regular finite-jet same-slice one-ADM readout exactement gauge-even / TT-odd ;
- configuration-only ultralocal one-HDA readout avec odd TT non nul pour deux matières minimales indépendantes ;
- generic physical momentum-dependent additive two-matter repair ;
- pure-gravity regular auxiliary Dirac repair de ce mixed-stress obstruction ;
- direct local cross-matter action laissant les deux matières exactement minimales ;
- Bianchi/zero-divergence seul comme sélecteur unique ;
- fixed/state-independent inverse soldering comme dynamique générique ;
- exact bivariation + deux generic vacuum Einstein constraints ;
- pure frozen off-slice commutators (`3/340`, `-3/340`) comme no-go physiques ;
- DeWitt autonomous-minus-ADM kinetic anchor comme condition universelle ;
- unrestricted local first-class closure comme critère prédictif.

La sortie minimale toujours ouverte est spatiale elliptique/pseudodifférentielle avec dépendance en momenta physique fortement restreinte et dépendance verticale de jauge autorisée.

---

## 4. Layer I : deck réduit et embedding métrique

Sur un reduced physical patch, le deck peut être représenté localement par un grading anti-symplectique. Pour le bloc hard canonique :

\[
\boxed{j(Q,P)=(-Q,+P),\qquad j^*\Omega_{red}=-\Omega_{red}.}
\]

`PROVED_HERE` localement.

La métrique est reconstruite par un embedding

\[
\boxed{g_+=\mathcal E(Q),\qquad g_-=\mathcal E(-Q).}
\]

Si

\[
\mathcal E(Q)=\bar g+LQ+\tfrac12\mathcal B_2(Q,Q)+\tfrac16\mathcal B_3(Q,Q,Q)+\cdots,
\]

les jets pairs sont common et les jets impairs relative.

`PROVED_HERE` perturbativement.

Le common TT/scalar forcé n'est pas une seconde donnée de Cauchy tant que ses données homogènes indépendantes sont exclues.

---

## 5. Full FP : résultats acquis

Sur un regular reference gauge patch,

\[
\mathcal M_0=D\chi_0R_0,
\qquad
Q_0=\mathcal M_0^{-1}D\chi_0,
\qquad
H_0=I-R_0Q_0.
\]

Alors

\[
Q_0R_0=I,
\qquad
H_0R_0=0.
\]

`PROVED_HERE`.

Le normal York/FP operator couplé contient le stress matter dressing. Dans la convention ADM+KG fixée :

\[
\boxed{
\mathcal M_Y[N]
=\sqrt q\left[-2D^2N+2NK_{ij}K^{ij}+\frac12N(\rho+S)\right].
}
\]

`PROVED_HERE` dans la classe déclarée.

Pour KG à point time-symmetric,

\[
\boxed{\rho+S=2[(\pi_\phi/\sqrt q)^2-V].}
\]

`PROVED_HERE`.

Le physical readout et son transport de jauge doivent être distingués : une dépendance en momenta qui vient uniquement du retour vertical FP n'est pas une nouvelle physical momentum dependence du spatial readout.

---

## 6. Premier et second ordres déjà contrôlés

Le first readout deformation peut être écrit

\[
\boxed{f_1=-2H(q-\bar q)}
\]

sur le patch approprié, donnant au point commun le gauge-even / physical-odd tangent.

Le first constraint deformation est

\[
\boxed{
C_1[u]
=\langle D_q\widehat C_-^m[u],f_1\rangle
+\widehat C_-^m[\phi_1u].
}
\]

Sous les hypothèses regular-FP/spatial-covariance/orientation documentées :

\[
\boxed{\delta_0C_1=0.}
\]

`PROVED_HERE` localement.

Le second descriptor coefficient est explicitement

\[
\boxed{
\phi_2(N,0)=
\left(
\ell_2N+T_0L_2[N]+T_1L_1[N],
N[d_2^{ij}\partial_jT_0+d_1^{ij}\partial_jT_1]
\right).
}
\]

`PROVED_HERE`.

Le second metric Taylor coefficient KG a aussi été calculé explicitement sur le hard-TT benchmark. L'intrinsic own-sheet matter HDA et le pure descriptor sector sont déjà exacts/modulo Diff dans leurs classes déclarées.

---

## 7. Bookkeeping corrigé

Les trois gradings doivent rester indépendants :

\[
\boxed{
\text{Janus order }\varepsilon
\quad\perp\quad
\text{TT amplitude }\alpha
\quad\perp\quad
\text{source amplitude }\beta.
}
\]

`PROVED_HERE`.

Le York term `2NK^2` appartient au reference FP weak-field block `\varepsilon^0\alpha^2`; il n'est pas un Janus `T_2` et ne peut pas être identifié au compensateur linéaire en `alpha beta` du raw oblique `-3/340`.

`REFUTED` : cette ancienne identification.

---

## 8. Correction de prédictivité : `Y` seul ne suffit pas

Dans le local Abelianized normal form

\[
C_A=P_A+h_A(T,Q,P),
\]

prendre

\[
\chi^A=T^A
\]

donne exactement

\[
\boxed{\mathcal M^A{}_B=\delta^A{}_B,\qquad Y^A=T^A.}
\]

`PROVED_HERE`.

Donc toute réparation homotopique arbitraire en `T` est déjà une fonction des normalized FP coordinates `Y`.

\[
\boxed{
\texttt{REFUTED: ``Y-dependent/full-FP'' seul restreint suffisamment l'extension nonlinear.}
}
\]

Avec boundary value fixé, les solutions unrestricted diffèrent localement par

\[
\boxed{
h_A^{(n)}
=\bar h_A^{(n)}+(KS^{(n)})_A+\partial_AG,
\qquad
\partial_AG|_{T=0}=0.}
\]

`PROVED_HERE` dans le modèle abélianisé régulier.

Le précédent normal-jet residual `Omega_AB` n'est donc prédictif que si son off-slice jet est fixé **avant** de résoudre la fermeture.

---

## 9. Nouvelle section closure-independent : reference-leaf extension

Fixer le parent connu `C_0`, une slice `S_0`, `Q_0` et la prescription de bord. Écrire localement

\[
z=G_0(y)\cdot s,
\qquad s\in S_0.
\]

Pour un slice readout `F_S`, définir

\[
\boxed{
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
}
\]

`PROVED_HERE` comme section locale et exactement équivariante sous le **reference** gauge flow.

Son first jet est

\[
\boxed{D\mathfrak s_0(F_S)=DF_SH_0+K_0Q_0.}
\]

Son second jet est fixé par `D^2F_S`, la référence retraction `(pi_0,y_0)` et le reference target action ; aucun arbitrary `Y` counterterm n'est disponible.

`PROVED_HERE`.

Dans un local Abelianized canonical chart, le full anti-symplectic lift

\[
\boxed{
\mathcal J_0(T,\Pi;Q,P)=(T,-\Pi;-Q,+P)
}
\]

satisfait

\[
\mathcal J_0^2=I,
\qquad
\mathcal J_0^*\Omega=-\Omega,
\qquad
(\mathcal J_0)_*X_{C_A^{(0)}}=X_{C_A^{(0)}}.
\]

`PROVED_HERE`.

Il fixe donc les gauge-orbit tangents tout en donnant le grading anti-symplectique physical `Q odd / P even`.

Cette construction est locale ; global atlas/Gribov/isotropy : `OPEN`.

---

## 10. `3/340` / `-3/340` définitivement remis à leur place dans cette classe

Le raw oblique Fourier coefficient reste

\[
\boxed{\mathscr B(2)-\mathscr B(3)=-3/340.}
\]

`PROVED_HERE`.

Dans la nouvelle reference-leaf extension, l'exacte **reference equivariance** est imposée avant toute Born--Janus closure. Le second jet omis par le frozen calculation fournit donc dans la même normalisation

\[
\boxed{+3/340}
\]

pour ce canal isolé.

`PROVED_HERE` dans la reference-leaf class.

Ainsi le raw nombre est un unit test de l'extension, pas un Layer-II no-go.

---

## 11. FRONTIÈRE P0 ACTUELLE : résidu non circulaire `O_2^ref`

Fixer la classe concrète

\[
\boxed{
C_*[u]
=C_G[u]+C_+^m[u;g_+]
+\widehat C_-^m[\Phi_*(u);g_-]
}
\]

avec readouts/descriptor étendus par `s_0`, pure gravity ADM/Holst inchangée à l'ordre testé, aucune direct cross-matter density et aucune nouvelle paire canonique.

Statut de cette completion candidate : `CONJECTURE`.

Développer

\[
C_*=C_0+\varepsilon C_1^{ref}+\varepsilon^2C_2^{ref}+\cdots.
\]

Le vrai second-order falsifier de **cette classe fixée** est

\[
\boxed{
\mathcal O_2^{ref}[N,M]
=P_H\Big(
\{C_1^{ref}[N],C_1^{ref}[M]\}
+\{C_0[N],C_2^{ref}[M]\}
+\{C_2^{ref}[N],C_0[M]\}
-\Delta D_2^{ref}[N,M]
\Big).
}
\]

Sa valeur est `OPEN`.

Un compact-support source-rich witness avec

\[
\boxed{\mathcal O_2^{ref}\neq0}
\]

après Gauss/Diff, boundary terms et canonical redefinitions admissibles réfuterait la **reference-leaf one-parent completion avec undeformed parent ADM/Holst scalar through second order**.

Un zéro donnerait le premier genuine second-order local PASS non circulaire du projet ; il faudrait ensuite passer immédiatement au constraint rank/DOF puis Hamiltonian stability.

---

## 12. Connection selection / Singer–DeWitt : rôle exact

Les connections qui sont right-inverse du même gauge anchor forment un espace affine : si `Q'R_0=QR_0=I`, alors

\[
\boxed{Q'-Q=A,\qquad AR_0=0.}
\]

`PROVED_HERE`.

Une possible règle plus géométrique pour la partie spatiale est l'orthogonal projection associée à un supermetric pré-fixé,

\[
\boxed{
Q_{G_*}=(R_0^\dagger G_*R_0)^{-1}R_0^\dagger G_*.
}
\]

`PROVED_HERE` algébriquement lorsque l'opérateur vertical est inversible ; la construction Singer–DeWitt/mechanical correspondante est `KNOWN_THEOREM` en gauge field-space geometry.

Cela **ne** rétablit pas le strong DeWitt kinetic anchor entre sheets. Pour le normal/refoliation sector, le coupled York/FP reference clock reste nécessaire localement.

---

## 13. Ce qui n'est pas prouvé

Toujours `OPEN` :

- valeur explicite de `O_2^ref` ;
- full ADM/HDA functional-analytic implementation hors modèle local régulier ;
- global atlas/Gribov/isotropy et boundary/zero modes ;
- constraint rank et exact 2 gravitational DOF du parent nonlinear ;
- boundedness/stabilité classique ;
- QFT/vacuum/unitarity/soft-graviton consistency.

Aucun PASS réduit, FLRW, Kerr ou descriptor n'est promu au-dessus de cette frontière.

---

## 14. Dernières dérivations canoniques

- `research/derivations/2026-09-07_bigraded_fp_order_correction_and_fixed_boundary_normal_jet_curvature.md`
- `research/derivations/2026-09-07_fp_coordinate_vacuity_and_predictive_extension_section.md`
- `research/derivations/2026-09-08_reference_leaf_anti_symplectic_extension_section.md`

Commits récents correspondants :

- `6fbbd7cc0ee9b96f60360bc7a03b3ed04115588b`
- `0b26eff276fc447da4f6659a73a8947c26c7ca4c`
- `a7ce8e14f02c09e3f257b64e0605f46d04ac203d`

Les ledgers historiques détaillés restent à fusionner avec cette nouvelle frontière ; les dérivations ci-dessus priment en cas de formulation P0 contradictoire jusqu'à la prochaine synchronisation complète des ledgers.
