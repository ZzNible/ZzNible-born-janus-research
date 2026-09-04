# STATUS — Born–Janus

**Date canonique : 2026-09-04**

## État en une phrase

La piste **one gravitational phase space / two physical readouts / two independent matter sectors** possède maintenant un **Layer-I réduit non trivial qui passe les tests TT et scalaires dust+radiation sur un patch hard/subcurvature**, sans second graviton ni nouvelle paire scalaire gravitationnelle. En revanche, les classes de lift local régulier à une seule HDA se sont encore resserrées : configuration-only, momentum-dependent additive, non-additive matter et generic matter-dependent readout échouent chacune sous des hypothèses explicites. La frontière principale est désormais le **reduced-to-local lift** : soit construire un parent nonlocal/BV/Peierls ou une nouvelle structure de contrainte contrôlée, soit obtenir un no-go plus général.

## 1. Architecture survivante

Un seul contenu gravitationnel propagatif :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux matières restent indépendantes et suivent leurs propres métriques minimales :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient des Jacobiennes opposées des readouts, pas d'un second kinetic spin-2 négatif :

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys}.}
\]

La structure globale candidate reste fibrée/stratifiée :

\[
\boxed{\pi:\mathfrak P\to\mathcal B,\qquad \mathfrak J(b,x)=(j_Bb,J_bx),}
\]

avec anti-symplecticité sur les fibres appropriées :

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b.}
\]

Globalement : `CONJECTURE`. Patches réduits testés : `PROVED_HERE` selon les secteurs ci-dessous.

## 2. Hard/TT : état actuel

Le hard TT reduced deck est anti-symplectique et le nonlinear common est reconstruit/forcé, sans nouvelle donnée TT homogène indépendante.

Radiation open-FLRW donne exactement

\[
\boxed{a''/a=1}
\]

sur les deux signed sheets, donc le TT linear operator coïncide. Le mélange dust+radiation donne

\[
\boxed{a''/a=1+\sigma A/(2a),}
\]

avec potentiel TT short-range en conformal time.

Verdict :

\[
\boxed{\texttt{PASS: hard TT reduced deck across a regular dust+radiation transition.}}
\]

## 3. Correction majeure du comptage scalaire

Une matière dust+radiation contient deux paires scalaires matière après réduction des contraintes gravitationnelles. Avec deux secteurs indépendants, le full scalar reduced matter phase space contient donc quatre paires :

\[
\boxed{\dim \mathcal P^{red}_{scalar}=8}
\]

par mode générique.

Le précédent langage `4x4` n'était que celui d'un seul mélange signé, pas du full two-sector Born-Janus system.

Sur un background neutre symétrique, la combinaison sheet-sum/sheet-difference diagonalise exactement le quadratique :

\[
\boxed{\xi_D=(\xi_+-\xi_-)/\sqrt2,\qquad \xi_S=(\xi_++\xi_-)/\sqrt2.}
\]

`xi_D` est gravitationnellement actif ; `xi_S` est gravity-neutral au quadratique. Après Schur complement, il n'apparaît aucune paire scalaire gravitationnelle.

Verdict : `PROVED_HERE`.

## 4. Dust scalar : Dollard et amplification précoce

Le mode dust difference neutre sur Milne satisfait dans le hard/Newtonian benchmark

\[
\boxed{\Delta_D''+\Delta_D'-3A\Delta_D/a=0.}
\]

Avec

\[
x=2\sqrt{3A/a},
\]

\[
\boxed{\Delta_D=x[C_I I_1(x)+C_KK_1(x)].}
\]

Le late-time constant branch contient le terme long-range

\[
\boxed{(A/a)\ln a,}
\]

et le second datum asymptotique exige un Dollard shear. Aucune nouvelle paire n'est créée.

Mais l'exact neutral-dust Milne phase n'est pas uniformément perturbative vers `a->0` : le transfer peut croître comme `exp(const/sqrt(a_i))`.

Verdict :

\[
\boxed{\texttt{REFUTED: neutral nonzero dust cancellation remains uniformly tame all the way to }a\to0.}
\]

## 5. Radiation scalar : affine ADM échoue, famille saine existe

Un benchmark variationnel contrôlé `P(X)=lambda X^2` (`w=c_s^2=1/3`) montre que le readout scalar ADM-affine minimal développe un pole de contrainte et un wrong-sign reduced kinetic coefficient au passé.

Verdict : `REFUTED` pour cette sous-classe.

Une famille de common second jets

\[
\boxed{g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3)}
\]

répare le problème.

Le full finite-`Lambda` test donne le théorème :

\[
\boxed{\mu>3/2}
\]

implique, pour tout `a>0` et tout harmonic nonzero du patch testé :

- aucune singularité de la matrice scalar lapse/shift ;
- kinetic coefficient radiation positif ;
- Sturm-Liouville potential positif ;
- Hamiltonien quadratique radiation positif ;
- deux asymptotiques oscillatoires avec wave/Møller maps symplectiques.

Verdict :

\[
\boxed{\texttt{PASS: pure-radiation reduced scalar Layer-I for }\mu>3/2.}
\]

`mu=0` : no pole/no kinetic ghost mais tachyon primitive ; `mu=1/2` (strict exponential/reciprocal) : kinetic failure ; `mu=1` : kinetic failure.

## 6. Transition scalar dust+radiation

Avec dust variationnel + radiation conformal, la même branche

\[
\boxed{\mu>3/2}
\]

reste régulière à travers toute transition `a>0` :

\[
\boxed{\det M_{mr}<0}
\]

pour la matrice lapse/shift, et le full auxiliary Hessian incluant la densité dust reste non dégénéré.

Le reduced active block porte exactement deux paires matière et zéro paire scalaire gravitationnelle.

Primitive asymptotic :

\[
\boxed{(s^2-1)(s^2+\omega_-^2)=0,\qquad \omega_-^2>0.}
\]

Future asymptotic :

\[
\boxed{(s^2+\Lambda/3)(s+1)^2=0.}
\]

Le double dust root reproduit le Dollard secular mode déjà trouvé.

Verdict :

\[
\boxed{\texttt{PASS: nontrivial multi-era scalar Layer-I patch for }\mu>3/2.}
\]

## 7. Strict reciprocity est maintenant réfutée comme dynamics scalaire

Pour un normalized analytic midpoint chart

\[
f(X)=I+X+\mu X^2+\cdots,
\]

la stricte relation

\[
\boxed{f(-X)=f(X)^{-1}}
\]

force

\[
\boxed{\mu=1/2.}
\]

Or `mu=1/2` a un primitive radiation scalar kinetic coefficient négatif.

Donc :

\[
\boxed{\texttt{REFUTED: fixed midpoint strict inverse-soldering is the healthy scalar dynamical deck.}}
\]

Cette conclusion est indépendante d'un simple odd coordinate redefinition.

## 8. Inverse-soldering général est sauvé par soldering reconstruit

La forme générale

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

peut néanmoins être maintenue si `s` est un **readout even reconstruit**, pas un champ indépendant.

Pour

\[
g_+=\bar g f(X),\qquad g_-=\bar g f(-X),
\]

définir

\[
\boxed{S(X)=[f(-X)f(X)]^{1/2},\qquad s=\bar gS(X).}
\]

Alors inverse-soldering est exact sur le commuting/self-adjoint patch et

\[
\boxed{S=I+(\mu-1/2)X^2+O(X^4),\qquad DS_0=0.}
\]

Donc le soldering est common/even, ne modifie pas le signe linéaire et n'ajoute aucune paire canonique.

Verdict : `PROVED_HERE` kinematically on the reduced patch.

## 9. Preferred explicit readout benchmark

Le représentant explicite le plus propre est désormais le **dressed exponential** :

\[
\boxed{g_\pm=\bar g\exp(\pm X+\nu X^2),\qquad \nu=\mu-1/2>1.}
\]

avec reconstructed soldering

\[
\boxed{s=\bar g\exp(\nu X^2).}
\]

Pour le benchmark central

\[
\boxed{\mu=2,\qquad \nu=3/2,}
\]

\[
\boxed{g_\pm=\bar g\exp(\pm X+\tfrac32X^2),\qquad s=\bar g e^{\frac32X^2}.}
\]

Propriétés `PROVED_HERE` :

- correct odd linear tangent ;
- common second jet `mu=2` ;
- exact sheet exchange `X->-X` ;
- exact generalized inverse-soldering ;
- no finite matrix-exponential poles ;
- Lorentzian signature preserved for real `gbar`-self-adjoint `X` ;
- determinant never zero ;
- no independent soldering DOF.

Son statut comme preferred **full nonlinear** Layer-I readout reste `CONJECTURE`; seuls ses algebraic properties et ses quadratic scalar consequences sont prouvés.

## 10. Threshold scalar

Les positivity proofs de la branche `mu>3/2` n'ont en fait besoin que de `Lambda>0` sur le patch harmonic défini. Il n'y a donc aucune singularité algébrique quand

\[
\boxed{\Lambda\to1^+.}
\]

Le statut global des supercurvature harmonics `0<Lambda<1` reste une question de spectre/boundary conditions, pas un problème de signe local détecté ici.

## 11. Layer II : les escapes locales se resserrent

Sous one HDA + two independent exact-minimal source-rich matters :

### Configuration-only matter-independent readouts

One HDA impose cone/conformal universality et tue un odd TT nonzero.

`REFUTED` dans cette classe.

### Regular momentum-dependent matter-independent readouts

Le 2PM common response produit le mixed-stress symmetric nonlocal kernel que les regular pure-gravity second-class corrections ne peuvent annuler.

`REFUTED` dans la classe testée.

### Local non-additive matter scalar constraint

Pour

\[
F(z;C_+,C_-),
\]

exact independent minimality exige

\[
\boxed{F_{+-}=0}
\]

sur source-rich data, puis affine dependence in each matter density. Le système retombe donc dans l'additive/readout-lapse class.

`REFUTED` comme nouvelle route de réparation sous ces hypothèses.

### Generic local matter-dependent readout

La variation matière reçoit

\[
\boxed{(D_\psi g)^\dagger T}
\]

et des cross-sector force terms. Exact independent minimality force le source-visible matter derivative du metric readout à être trivial/pure-gauge/EOM-proportional ou global-superselected.

`REFUTED` comme generic local repair sous ces hypothèses.

## 12. Current Layer-II verdict

Il n'existe actuellement **aucune classe locale régulière explicite survivante** parmi celles testées qui réalise simultanément :

\[
\boxed{\text{one graviton + one HDA + odd TT + healthy scalar second jet + two independent exact-minimal matters}.}
\]

Ce n'est pas encore un universal no-go sur toute théorie locale imaginable.

Les vraies issues encore ouvertes sont :

- singular/irregular constraint conversion avec nouveau comptage complet ;
- genuine nonlocal/history-dependent parent scalar generator ;
- BV/Peierls/boundary-defined lift ;
- relaxation explicite d'une hypothèse centrale.

## 13. Source Janus : statut inchangé

Les équations historiques Janus, pull-over et facteurs dust/radiation restent `SOURCE_JANUS` lorsqu'ils sont effectivement publiés.

Ils ne sont plus imposés comme exact nonlinear fundamental identities de notre one-phase-space completion : plusieurs no-go locaux documentés l'interdisent dans les classes testées.

Le JSG grading reste benchmark source :

\[
\boxed{P^\mu\text{ odd sous PT},\qquad J^{\mu\nu}\text{ even}.}
\]

Ne pas extrapoler un antipode `-I` à toutes les directions.

## 14. P0 actuel

La priorité bascule de Layer I scalar vers **Layer II reduced-to-local lift**.

Question décisive :

> Peut-on construire une unique contrainte scalaire parentale, éventuellement nonlocale/BV/Peierls mais avec un Cauchy problem contrôlé, dont la réduction reproduit le healthy readout `mu>3/2` / dressed exponential, le TT odd deck et les deux matières minimales indépendantes ?

Si non, identifier l'hypothèse minimale responsable.

Sous-route locale à ne tenter que si une hypothèse réellement nouvelle est nommée ; sinon ne pas rouvrir les classes déjà réfutées.

## 15. QFT

Toujours en pause. Aucun résultat quantique n'est promu depuis les PASS classiques réduits.