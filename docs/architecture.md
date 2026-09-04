# Architecture canonique candidate

**Mise à jour : 2026-09-04**

## 1. Principe fondamental

Le programme minimal conserve :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux métriques physiques sont reconstruites à partir du même état :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières indépendantes restent minimales dans leurs propres métriques :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient des Jacobiennes opposées des reconstructions sur le tangent physique :

\[
\boxed{Dg_-=-Dg_+}
\]

et non d'un second kinetic spin-2 négatif.

Cette architecture est une completion candidate dérivée ici, pas `SOURCE_JANUS`.

---

## 2. Deux couches désormais nettement séparées

### Layer I — reduced/fibered Born-Janus geometry

Le candidat global est une famille de reduced phase spaces :

\[
\boxed{\pi:\mathfrak P\to\mathcal B.}
\]

Les fibres portent les physical canonical data appropriées au stratum considéré. Le sheet map est fibered :

\[
\boxed{\mathfrak J(b,x)=(j_Bb,J_bx),}
\]

avec anti-symplecticité lorsque la fibre concernée l'exige :

\[
\boxed{J_b^*\Omega_{j_Bb}=-\Omega_b.}
\]

Localement : plusieurs `PASS / PROVED_HERE`. Existence globale : `CONJECTURE`.

### Layer II — parent local/nonlocal covariant lift

Chercher une unique structure Diff/Lorentz/HDA dont la réduction redonne Layer I et les chain-rule backreactions.

Les classes locales régulières testées sont maintenant très fortement contraintes ; aucun candidat local explicite ne survit encore à tous les tests.

---

## 3. Hard TT fibre

Sur le hard TT reduced phase space,

\[
\Omega_h=\langle\delta P\wedge\delta Q\rangle,
\]

le map linéaire est

\[
\boxed{J_h(Q,P)=(-UQ,+UP),}
\]

avec `U` le relabeling PT/antipodal des modes.

Donc

\[
\boxed{J_h^*\Omega_h=-\Omega_h.}
\]

`PROVED_HERE`.

Le momentum canonique ne porte pas le même signe que sa configuration : ne jamais imposer un antipode `-I` sur toute la paire.

---

## 4. Hard nonlinear reconstruction

Sur un perturbative two-boundary patch :

\[
\boxed{\mathscr J_{+-}=W_A R_0W_R^{-1}.}
\]

Les nonlinear common corrections sont forcées/reconstruites, pas de nouvelles données homogènes.

Avec

\[
E(h)=Dh+\frac12B(h,h)+\cdots,
\]

le premier common hard est nonlocal/Møller :

\[
\boxed{\widehat J(h)=-h-G_SB(h,h)+O(h^3).}
\]

La chain-rule source prend le pattern :

\[
\boxed{\text{linear difference} + \text{first nonlinear common reaction sum}.}
\]

Status : `PROVED_HERE` sur le patch hard testé.

---

## 5. Cosmological scalar fibre : coupled gravity+matter reduced object

Le scalar cosmological fibre ne doit pas être traité comme une pure-gravity fibre.

Pour une matière dust+radiation, un seul secteur possède deux paires scalaires matière. Avec deux secteurs indépendants :

\[
\boxed{4\text{ matter pairs},\qquad 0\text{ scalar graviton pairs}.}
\]

Sur un exact neutral symmetric background :

\[
\boxed{\xi_D=(\xi_+-\xi_-)/\sqrt2}
\]

est le bloc gravitationnellement actif et

\[
\boxed{\xi_S=(\xi_++\xi_-)/\sqrt2}
\]

est gravity-neutral au quadratique.

La scalar fibre pertinente est donc une **coupled reduced gravity+matter fibre**.

Status : `PROVED_HERE` sur le benchmark neutre.

---

## 6. Healthy scalar common second jet

Le family benchmark est

\[
\boxed{g_\pm=\bar g\pm h+\mu h\bar g^{-1}h+O(h^3).}
\]

Le full pure-radiation spectral test et le dust/radiation transition donnent :

\[
\boxed{\mu>3/2}
\]

comme explicit healthy region dans la famille testée.

Dans cette région :

- no lapse/shift scalar pole ;
- positive radiation kinetic coefficient ;
- positive radiation Sturm-Liouville potential ;
- regular dust density auxiliary sector ;
- correct mode count ;
- smooth finite dust/radiation transfer ;
- no new scalar gravitational pair.

Verdict :

\[
\boxed{\texttt{PASS: nontrivial scalar multi-era Layer-I patch.}}
\]

No uniqueness of `mu` is claimed.

---

## 7. Preferred explicit readout chart

Le représentant actuel le plus propre est le dressed exponential :

\[
\boxed{
g_\pm
=\bar g\exp(\pm X+\nu X^2),
\qquad
\nu=\mu-1/2>1.
}
\]

Benchmark central :

\[
\boxed{\mu=2,\qquad \nu=3/2.}
\]

Donc

\[
\boxed{
g_\pm
=\bar g\exp\left(\pm X+\frac32X^2\right).}
\]

Algebraic properties `PROVED_HERE` :

- exact sheet exchange `X->-X` ;
- linear odd tangent ;
- healthy scalar quadratic coefficient ;
- no finite matrix-exponential pole ;
- metric nondegeneracy ;
- Lorentzian signature preservation for real `gbar`-self-adjoint `X`.

Preferred full nonlinear status : `CONJECTURE`.

---

## 8. Reconstructed dynamic soldering

Strict midpoint reciprocity

\[
\boxed{g_-=\bar g g_+^{-1}\bar g}
\]

forces `mu=1/2` and fails the primitive scalar kinetic test.

Therefore fixed midpoint strict inverse-soldering as scalar dynamics is `REFUTED`.

Mais l'identité plus générale

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

survit exactement avec a reconstructed even soldering.

Pour le dressed exponential :

\[
\boxed{s=\bar g\exp(\nu X^2).}
\]

Alors

\[
\boxed{Ds_0=0,}
\]

et `s` ne modifie pas le Janus odd tangent linéaire.

Il n'a aucune paire canonique indépendante :

\[
\boxed{s=s[X].}
\]

Status : `PROVED_HERE` kinematically.

Ainsi la bonne distinction est :

\[
\boxed{\text{fixed/free soldering REFUTED; reconstructed even soldering viable in Layer I}.}
\]

---

## 9. FLRW radiation / dust relation

La published radiation branch reste un benchmark fort :

\[
\boxed{a^2=u^2+D,\qquad b^2=u^2-D.}
\]

Dans `q=a^2`, le fold homogène est affine.

Mais l'inhomogeneous constrained scalar sector exige un common second jet nonzero pour la stabilité. Donc :

\[
\boxed{\text{homogeneous affine fold}\not\Rightarrow\text{zero scalar common Hessian}.}
\]

Status : `PROVED_HERE`.

Le dust active scalar possède un long-range logarithmic/Dollard asymptotic et peut être fortement amplifié vers le passé. Ce n'est pas un nouveau graviton.

---

## 10. Inverse-soldering actuel

L'identité algébrique générale

\[
\boxed{g_-=s^Tg_+^{-1}s}
\]

reste utile et peut même être exacte dans le preferred reduced chart.

Ce qui est abandonné :

- `s` fixed/state-independent comme loi dynamique universelle ;
- `s` free independent comme dynamics selector ;
- strict midpoint reciprocity comme scalar dynamics.

Ce qui survit :

- `s[z]` reconstruit, even, no-new-pair.

---

## 11. Une seule Diff/Lorentz parentale

Layer II doit toujours avoir une seule Diff/Lorentz parentale.

Gauge directions et physical odd directions ne portent pas le même grading. Un global scalar sign sur tout le readout est `REFUTED`.

Le JSG reste benchmark source :

\[
\boxed{P^\mu\text{ odd sous PT},\qquad J^{\mu\nu}\text{ even}.}
\]

---

## 12. Local HDA obstruction — configuration-only

Deux independent minimally coupled matter metrics with configuration-only ADM readouts under one HDA donnent :

\[
\boxed{\ell_+^2q_+^{ij}=\ell_-^2q_-^{ij}.}
\]

Le relative tangent devient conformal/pure trace et un odd TT nonzero est impossible.

Status : `REFUTED` pour la desired completion dans cette classe.

---

## 13. Local HDA obstruction — momentum-dependent

Une momentum/extrinsic-curvature dependence évite le premier cone theorem, mais le 2PM common response impose un symmetric nonlocal mixed-stress kernel.

Les regular pure-gravity second-class corrections testées sont skew et ne peuvent le supprimer.

Status : `REFUTED` dans la regular additive class testée.

---

## 14. Non-additive matter ne fournit pas une nouvelle route

Pour un local parent scalar matter density

\[
F(z;C_+,C_-),
\]

l'exact independent minimal flow de `+` est multiplié par

\[
F_+=\partial F/\partial C_+.
\]

Source-rich independence exige qu'il ne dépende pas de `C_-` :

\[
\boxed{F_{+-}=0.}
\]

Puis exact standard minimality impose affine dependence in each `C_sigma`.

Donc le système retombe dans l'additive/readout-lapse class.

Status : `REFUTED` comme generic new HDA repair sous ces hypothèses.

---

## 15. Matter-dependent metric readout ne fournit pas une nouvelle route générique

Si

\[
g_\sigma=g_\sigma[z,\psi],
\]

la variation matière contient

\[
\boxed{(D_\psi g_\sigma)^\dagger T_\sigma}
\]

et éventuellement des cross-sector force terms.

Exact source-rich independent minimality exige donc que la matter dependence source-visible soit trivial/pure-gauge/EOM-proportional ou seulement global/superselected.

Status : `REFUTED` comme generic local repair.

---

## 16. Current local Layer-II frontier

Aucune des regular local classes explicitement testées ne réalise simultanément :

\[
\boxed{\text{one graviton + one HDA + odd TT + healthy scalar second jet + two exact-minimal independent matters}.}
\]

Ce n'est pas encore un theorem universel sur toute local field theory.

Routes réellement ouvertes :

- singular/irregular constraint conversion avec nouveau DOF count ;
- genuinely nonlocal/history-dependent parent scalar generator ;
- BV/Peierls/boundary-defined lift ;
- relaxation explicite d'une hypothèse centrale.

---

## 17. Fully reduced variational possibility

Une action reduced reste une possibility cohérente :

\[
\boxed{
S_{red}=S_G^{red}[y]
+S_m^+[\mathscr E_+[y],\psi_+]
+S_m^-[\mathscr E_-[y],\psi_-].}
\]

Layer I indique désormais qu'un nontrivial quadratic cosmological realization existe.

Global differentiability/existence : `CONJECTURE`.

Un local parent n'est pas garanti.

---

## 18. Historical Janus source laws

Les facteurs historiques `V,W` restent `SOURCE_JANUS` quand ils sont publiés.

Ils sont traités comme benchmarks on-shell, pas comme exact nonlinear identities obligatoires de la one-phase-space completion.

Plusieurs local rescue attempts correspondants sont déjà `REFUTED`.

---

## 19. P0 actuel

La priorité n'est plus de chercher encore un nouveau scalar coordinate au hasard.

Elle est :

\[
\boxed{\text{construct or refute the reduced-to-local parent lift}.}
\]

Benchmark à reproduire :

\[
\boxed{g_\pm=\bar g\exp(\pm X+\tfrac32X^2)}
\]

avec reconstructed

\[
\boxed{s=\bar g e^{\frac32X^2},}
\]

TT odd tangent, one gravitational phase space, two independent minimal matters, et une unique gauge/Diff structure.

---

## 20. QFT

Paused. Aucun résultat quantique n'est déduit des PASS classiques réduits.