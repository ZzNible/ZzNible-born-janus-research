# Architecture canonique candidate

**Mise à jour : 2026-09-07**

## 1. Principe fondamental

La completion candidate conserve :

\[
\boxed{\text{one gravitational phase space / no second independent spin-2 pair}.}
\]

Deux métriques physiques sont reconstruites depuis le même état :

\[
\boxed{g_+[z],\qquad g_-[z].}
\]

Deux matières indépendantes restent minimales dans leurs propres métriques :

\[
\boxed{S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].}
\]

Le signe Janus linéaire vient du tangent des readouts sur le **quotient physique** :

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys},}
\]

et non d'un second kinetic spin-2 négatif.

Les cross-sources viennent exclusivement par chain rule :

\[
\boxed{(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_- .}
\]

Architecture globale : `CONJECTURE`.

---

## 2. Distinction stricte avec Janus publié

### 2015

La bivariation anti-diagonale est `SOURCE_JANUS`. Interprétée comme vraie restriction holonome, elle donne une seule équation projetée :

\[
\boxed{E_+ +DF^\dagger E_-=0.}
\]

`PROVED_HERE` pour cette chain rule.

### 2024 EPJC

Le papier 2024 varie deux métriques indépendamment et contient deux termes Einstein–Hilbert ; il choisit `kappa=-1` pour les lois newtoniennes visées.

`SOURCE_JANUS`.

Donc :

\[
\boxed{\text{published 2024 architecture}\neq\text{our one-parent completion}.}
\]

Aucun mécanisme Hamiltonien audité dans la source ne supprime explicitement une seconde direction TT indépendante.

---

## 3. Deux couches conceptuelles

### Layer I — reduced/fibered physical geometry

Le sheet map agit sur les physical/reduced data. Les hard, scalar cosmological, Coulomb/soft et boundary blocks ne portent pas nécessairement le même caractère simple. La structure globale est probablement stratified/fibered.

Existence globale : `CONJECTURE`.

### Layer II — parent gauge/Hamiltonian lift

Chercher une seule structure Diff/Lorentz/HDA parentale dont la réduction redonne Layer I, avec source chain-rule et sans seconde paire spin-2.

C'est la frontière P0.

---

## 4. Gauge-even / physical-odd splitting

Sur un regular gauge patch, définir le full FP operator

\[
\mathcal M^\alpha{}_A=\{\chi^\alpha,C_A\}
\]

et

\[
Q=\mathcal M^{-1}D\chi,
\qquad
H=I-RQ.
\]

Alors

\[
QR=I,\qquad HR=0.
\]

Le linear physical reflection est

\[
\boxed{\Gamma=I-2H=2RQ-I.}
\]

Il fixe les directions de jauge et renverse les tangents physiques horizontaux.

Le coeur abstrait gauge-reflection/source-difference est `PROVED_HERE` et partiellement Lean kernel-checked.

---

## 5. Pourquoi la nonlocalité spatiale est requise

Le regular finite-jet same-slice route est fermée : continuité régulière au voisinage `k=0`, one-Diff gauge-even requirement et exact TT oddness sont incompatibles.

\[
\boxed{\texttt{REFUTED: regular finite-jet same-slice one-ADM exact gauge-even/TT-odd readout}.}
\]

La sortie minimale est donc un slice projector elliptique/pseudodifférentiel. La dépendance en momenta **physique horizontale** est fortement contrainte par les mixed-source brackets ; la dépendance en momenta survivante doit rester verticale dans le FP/normal pull-over.

---

## 6. Physical slice readout et full FP extension

Le physical spatial readout est défini sur la slice réduite/gauge-fixed, idéalement configuration-only en reduced Darboux coordinates.

Sa first-order equivariant extension est

\[
\boxed{D\mathscr E=DF_S H+KQ.}
\]

Ainsi, pour une pure gauge tangent `R[epsilon]`,

\[
\boxed{D\mathscr E[R[\epsilon]]=K[\epsilon].}
\]

`PROVED_HERE` sur le regular local patch.

Le nonlocal slice Jacobian n'agit donc pas directement sur les directions verticales ; les frozen-extension commutators ne doivent pas être confondus avec un physical horizontal defect.

---

## 7. Full FP normal coordinate et descriptor map

Définir

\[
Y^A=(\mathcal M^{-1})^A{}_{\alpha}\chi^\alpha.
\]

Sur la normalized slice :

\[
\boxed{Y|_S=0,\qquad \{Y^A,C[\epsilon]\}|_S=\epsilon^A.}
\]

Le scalar component `T=Y^0` est le full coupled normal FP clock.

Le correct objet de reconstruction est donc

\[
\boxed{(g_-[z],\Phi_{-,z}),}
\]

pas `g_-` seul.

Pour un pure-normal descriptor, la structure locale est

\[
\Phi(N,0)=
\left(
\lambda N+T\mathcal L_\lambda[N],
N\mathcal D_a^{ij}\partial_jT
\right),
\]

avec

\[
\mathcal D_a^{ij}=\lambda^2q_-^{ij}-q_+^{ij}.
\]

Sur la slice, le lapse et shift reactions réparent exactement le normal-normal descriptor/HDA mismatch.

`PROVED_HERE` au niveau descriptor sur la normalized gauge slice.

---

## 8. Deck straightening et metric embedding

Le deck abstrait peut être localement straightened près d'un fixed point :

\[
\boxed{JX=-X}
\]

(`KNOWN_THEOREM` en dimension finie ; usage field-theory local seulement).

La nonlinéarité est portée par l'embedding métrique :

\[
\boxed{g_\pm=\mathcal E(\pm X).}
\]

Avec

\[
\mathcal E(X)=\bar g+LX+\frac12\mathcal B_2(X,X)+\frac16\mathcal B_3(X,X,X)+\cdots,
\]

les jets pairs produisent le common sector et les impairs le relative sector.

Source parity by chain rule : différence / somme / différence / ...

`PROVED_HERE` perturbativement.

---

## 9. Second fundamental form et mixed TT–scalar block

Le normal second jet du readout est fixé par le nonlinear constraint/gauge manifold :

\[
\boxed{P_N\mathcal B_2(X,Y)=-A_N^{-1}P_{RanA}F_{gg}^{(2)}[LX,LY].}
\]

Sur un flat time-symmetric nonparallel TT–scalar benchmark :

\[
R_{TS}^{(2)}
=-\Psi_\ell[T_{AB}\ell_A\ell_B]
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
 e^{i(k\hat z+\ell)\cdot x}.
\]

Donc

\[
\boxed{\mathcal B_2^{TT,S,N}\neq0}
\]

génériquement.

Le common correction est elliptique/pseudodifférentiel order zero, sans nouvelle homogeneous scalar pair lorsque boundary/zero mode est fixé.

`PROVED_HERE` sur le benchmark.

`REFUTED` : universal block-diagonal `B_2^{TT,S}=0`.

---

## 10. DeWitt anchor : sous-classe seulement

L'anti-cotangent lift d'une configuration involution reste un valid reduced anti-symplectic construction.

Mais l'équation

\[
DF\,\mathbb G\,DF^\dagger=-\lambda\mathbb G_-
\]

est nécessaire seulement si l'on impose en plus une **autonomous minus ADM kinetic law** avec anti-cotangent momentum et sans FP gauge-return.

`REFUTED` : cette DeWitt anchor condition est universellement nécessaire à toute completion one-parent full-FP.

Les pointwise DeWitt inversion/rigidity theorems restent valides dans leur strong-anchor subclass.

---

## 11. Intrinsic matter HDA

Chaque own-sheet minimally coupled canonical matter sector satisfait son exact own-metric HDA.

Pour physical readouts configuration-only en reduced coordinates, les cross-sheet reduced matter brackets sont nuls par canonical independence et absence de physical `P` dependence.

Le second-order intrinsic matter source `{H_1,H_1}` est `delta_0`-exact modulo spatial Diff : il est le Taylor coefficient de l'exact own-metric HDA.

`PROVED_HERE` dans la classe déclarée.

Donc l'intrinsic matter algebra n'est pas le Layer-II obstruction recherché.

---

## 12. Premier parent deformation cocycle explicite

Prendre

\[
\boxed{f_1=-2H(q-\bar q).}
\]

Alors à `epsilon=1`, le tangent du minus spatial readout est

\[
\boxed{Dq_- =\Gamma=I-2H.}
\]

Le first descriptor correction est

\[
\boxed{\phi_1(N,0)=\bigl(\ell_1N+T X_N\ell_1,\;N d_1^{ij}\partial_jT\bigr),}
\]

avec

\[
\boxed{d_1^{ij}=2\ell_1q^{ij}-q^{ik}(f_1)_{kl}q^{lj}.}
\]

Le explicit first constraint deformation est

\[
\boxed{C_1[u]=\langle D_q\widehat C_-^m[u],f_1\rangle+\widehat C_-^m[\phi_1u].}
\]

Sur le local regular FP patch, normal-normal, spatial-normal et spatial-spatial first deformation equations close sous les assumptions déclarées :

\[
\boxed{\delta_0C_1=0}
\]

modulo parent spatial/structure-function representative.

`PROVED_HERE` dans cette classe locale.

C'est le first explicit parent deformation cocycle du projet.

---

## 13. Pourquoi unrestricted closure ne suffit pas

Dans un regular finite-dimensional Abelianized model,

\[
C_A^{(0)}=P_A,
\qquad
C_A=P_A+h_A(T,Q,P),
\]

first-class flatness est

\[
\boxed{\partial_Ah_B-\partial_Bh_A=\{h_A,h_B\}_{phys}.}
\]

Pour `h^(1)` T-independent, le second-order source

\[
F_{AB}^{(2)}=\{h_A^{(1)},h_B^{(1)}\}_{phys}
\]

admet le repair local

\[
\boxed{h_A^{(2)}=\frac12T^B F_{BA}^{(2)}.}
\]

`PROVED_HERE` dans le finite-dimensional Abelianized model.

Poincare homotopy + Hamiltonian Jacobi/Bianchi donnent une formal recursive repair sous les regularity assumptions.

Donc :

\[
\boxed{\texttt{REFUTED: unrestricted local first-class closure alone is a predictive selector}.}
\]

Cela ne prouve pas une full field-theory completion ; cela montre que le critère est trop faible si l'on autorise arbitrary clock-dependent counterterms.

---

## 14. Geometric relative deformation class

Définir la classe admissible `C_geom` :

- metric readout Taylor jets ;
- full FP-equivariant extension ;
- geometric descriptor pull-over ;
- existing parent gravitational variables ;
- two own-sheet minimally coupled matters ;
- no extra canonical pair.

Le second-order equation est

\[
\boxed{\delta_0C_2=-\frac12[C_1,C_1]_{def}.}
\]

Le vrai obstruction class est

\[
\boxed{[S_2]_{geom}=S_2\mod\delta_0(C_{geom}^{(2)}).}
\]

Un unrestricted homotopy repair n'est acceptable que s'il appartient réellement à cette classe géométrique.

### Minimal geometric `C_2` ansatz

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

`CONJECTURE` as the minimal second-order completion class.

---

## 15. Current P0 falsifier

Calculer explicitement

\[
\boxed{S_2=-\frac12[C_1,C_1]_{def}}
\]

sur un source-rich nonparallel TT–scalar benchmark.

Construire :

1. l'unrestricted local homotopy repair `C_2^{hom}` ;
2. le geometric candidate space `C_2^{geom}` à partir de `f_2`, `phi_2`, chain-rule matter terms et allowed gravity/FP pieces.

Puis tester

\[
\boxed{C_2^{hom}\stackrel{?}{\sim}C_2^{geom}}
\]

modulo vertical/spatial constraints et admissible field redefinitions.

Un compact-support witness avec

\[
\boxed{S_2\notin\delta_0(C_{geom}^{(2)})}
\]

est le Layer-II no-go décisif actuel.

Un explicit geometric `C_2` qui résout l'équation serait au contraire la première genuine second-order parent-scalar construction.

---

## 16. Historical source laws and strong-field benchmarks

Les dust/radiation `V,W`, Kerr charge grading et autres formules publiées restent `SOURCE_JANUS` lorsqu'elles proviennent des sources primaires. Elles sont des benchmarks, pas des identities imposées a priori à la one-parent completion.

Le JSG grading reste :

\[
\boxed{P^\mu\ \text{odd sous PT},\qquad J^{\mu\nu}\ \text{even}.}
\]

---

## 17. Formal verification

Lean kernel-checked structural subclaims actuels :

- constrained variation chain rule ;
- TT kinetic sign/rank-one algebraic witnesses ;
- gauge-grading witness ;
- flat Bianchi nonuniqueness witness ;
- gauge connection reflection/source-difference theorem.

Les full FP, mixed second fundamental form, explicit `C_1` et relative-cohomology results restent human `PROVED_HERE`.

---

## 18. QFT

Paused until the geometric relative classical constraint problem is resolved. Aucun PASS classique réduit n'est promu en conclusion sur vacuum stability, unitarity ou soft-graviton consistency.

## 19. Primordial relative-volume selector candidate

The preferred current scalar candidate is not the Frobenius norm of the full inverse-coframe difference, because that also sees pure TT. Instead use the deck-odd determinant ratio

`Phi=(1/6) log(nu_+/nu_-)`,

with deck-even density `nu_0=sqrt(nu_+nu_-)`. In the symmetric exponential split `X=q I+X_TT`, `Phi=q` on the isotropic mode and vanishes exactly for pure traceless `X_TT`.

A candidate interaction `S_V=int nu_0 mu Phi^2` adds no readout kinetic term at graph-master level and preserves one diagonal Diff/Lorentz when `mu` is an admissible scalar/spurion. If the surviving generalized scale acts as `e_sigma->Omega e_sigma`, covariance fixes the coefficient weight `mu->Omega^-4 mu`. This matches the `A^-4` scaling required by the old 2007 Jacobi benchmark but does not fix its sign.

Do not promote `S_V` to the completion yet. P0 is to derive `mu_eff` from existing constrained variables or a zero-DOF compensator and perform the explicit scalar/HDA reduction. A fixed negative constant coefficient is not compatible with retaining the diagonal generalized scaling.
## 20. Primordial half-density interaction and compensator scope

The current preferred primordial scalar interaction candidate uses only the relative four-volume ratio. With `sigma=log(nu_+/nu_-)`,

`nu0[1-cosh(sigma/2)] = -(1/2)(sqrt(nu_+)-sqrt(nu_-))^2`.

This is deck-even, common-Diff covariant, and exactly trace-selective in the symmetric exponential readout. It reproduces the nonlinear CITV-2007 relative potential profile in homogeneous gauge when multiplied by a weight-minus-four compensator.

A local diagonal Weyl compensator does **not** add a physical scalar on `phi!=0`: `e_tilde=phi e` trivializes the compensator and reduces its first-order gravitational sector to ordinary Holst. Consequently the compensator can supply covariance weight but cannot itself be the physical primordial/fixed-era switch.

Architectural rule: do not introduce a propagating order-parameter field merely to switch this interaction. Search first for an already-existing gauge-invariant relational clock/localizer, a healthy first-order geometric/constraint invariant, or a global/boundary phase datum. The final criterion remains one parent phase space and no extra spin-2/scalar kinetic pair.
### Primordial freezeout rule

A physical primordial activation/deactivation law must not be a function only of dimensional generalized-gauge representatives (`c,G,h,m,...`) or of dimensionless invariants that are constant on the exact gauge orbit. The physical control must be transverse to that orbit.

Preferred minimal implementation: let already-existing matter constitutive/relational data alter the constrained blocks `K,L,M`, and define the transition by the reduced Schur spectrum crossing marginality. This keeps one parent gravitational phase space and can preserve own-sheet minimal matter at the fundamental action level because matter dependence enters the effective odd Hessian through constraint elimination rather than a primitive direct cross-matter term.

Do not add a propagating order-parameter field unless this constrained route is explicitly refuted.
## 21. Primordial constraint/Jacobi correction and current minimal architecture

Two scope corrections are now mandatory. First, the CITV-2007 relative potential `U=(2/3A)(1-cosh 3q)` enters the Lagrangian as `-U`; the covariant half-density interaction reproducing the 2007 force therefore has the **positive** square sign. Earlier negative-square formulas are retained only as identities for the potential profile, not as the correct action sign.

Second, a static Schur complement is not the universal physical freezeout criterion. For a genuine Hamiltonian constraint the local second variation contains the constraint-curvature term `-lambda^a D^2F_a`, and on a nonstationary FLRW background the final instability object is the reduced Jacobi propagator along the trajectory.

The exact generalized-gauge relative tangent is conformal. Exact radiation is traceless, so this tangent/common jet cannot generate the primordial odd instability by the simple matter chain-rule. A surviving homogeneous algebraic chain-rule requires a normal-anisotropic common second jet `Delta_2 u_mu u_nu`, whose coefficient must be derived from the already-existing zero-DOF embedding/localizer rather than inserted by hand.
The preferred symmetry interpretation is therefore: published generalized-gauge laws may remain exact/approximate constitutive scalings of each sector, but the coupled one-parent theory retains only the diagonal/common scaling as a gauge redundancy; the relative scaling direction is physical through the coupling/readout.

A QCD-like departure from conformality is not assumed to generate the instability. Its mathematically natural role is a possible **stabilizer** through the already-derived term `c_2(rho-3p)`, combined with the ordinary constitutive curvature `9[(rho+p)c_s^2-p]`. This route is `CONJECTURE` until the parent fixes `c_2`, the primordial negative term, and the full constrained Jacobi flow.

Current P0 order:
1. derive `Delta_2` / the normal common second jet from the zero-DOF embedding/localizer;
2. derive the coefficient-complete reduced odd Jacobi matrix, not a static Schur surrogate;
3. only then test the lattice-QCD equation of state as a possible turnover layer;
4. preserve the fixed-era radiation and Schwarzschild/Kerr benchmarks without a local amplitude-only reactivation switch.

### First-class/second-class zero-DOF distinction

Do not infer physical triviality from the canonical form `C_red=P_T+h(1)`. The same adapted reduction gives `Pi=P_T+h_v(1)`, so the original gravitational scalar is `Pi+h-h_v=0`. A first-class clock/embedding variable remains gauge scaffolding, but a projective normal-velocity extension can encode a genuine source reaction through the matter-dependent canonical transvection between `Pi` and `P_T`. The transvection is HDA-covariant if applied to the complete base constraint set; it does not by itself construct the missing base parent.

The surviving minimal zero-new-DOF carrier is a regular **second-class** compatibility/dynamic-soldering auxiliary `p_s≈0, F(s,z)≈0`. Its solution `s[z]` and forced jets `Ds,D2s` may change the reduced physical readouts without adding a canonical pair. Any accepted Janus radiation/primordial mechanism must therefore be expressed through this reduced constraint-normal second fundamental form, not a raw clock normal or chart coefficient.
## 22. Source transvection layer versus base-parent layer

Keep two layers conceptually distinct.

**Layer T — projective source transvection.** In adapted variables the exact reduction gives `C_can=P_T+h(1)` and `Pi=P_T+h_v(1)`, so the original gravitational source is `h-h_v`. Implementing this by the canonical generator `G=int T h_v` is HDA-covariant conditional on a base first-class parent. This layer changes the constraint-normal embedding/source pullback but does not add a canonical pair.

**Layer B — base Born-Janus reconstruction.** The actual unsolved dynamics is the one-pair reconstruction of `e_+` and `e_-` (equivalently even inverse midpoint `mfrak[z]` and odd inverse-coframe coordinate `Kcal[z]`) and the unique base scalar constraint before Layer T. This layer must carry the gauge-even/physical-odd tangent, forced common nonlinear geometry, and no independent second graviton.

Do not count an arbitrary regular second-class graph as a solution of Layer B: normal jets can be fitted at will unless the graph equation is fixed independently. Also do not expect a regular local gravity-only auxiliary to create a new homogeneous direction; after elimination it reduces to the already-tested local one-pair variables. The minimal surviving selector is therefore nonlocal/global/reference-leaf/boundary or otherwise outside the regular instantaneous local class, while carrying zero new Cauchy data.
## 23. Three-layer completion architecture after the finite-amplitude FLRW PASS

Do not identify three different maps:

1. **Base endpoint layer B:** one parent phase space reconstructs the two physical endpoint coframes/metrics. In homogeneous dust/radiation this layer is now exact at finite amplitude via the synchronized cross-phase deck with `Delta=0` in the minimal charge-independent class.
2. **Source-normal layer T:** the off-slice projective interpolation in normalized clock velocity and its canonical transvection choose the Janus source representative `h-h_v`. This layer supplies dust weight `1` and radiation weight `b/a` and is HDA-covariant when applied to the complete base constraints.
3. **Solution/deck layer D:** after solving the dynamics, the reciprocal cross-phase/Moller map relates the two sheet histories and boundary fibers. It is not the fundamental variational source map.

This factorization is now mandatory. The old local `(a,K)` source no-go applies only when B and T are forced to be the same Jacobian. The exact homogeneous completion shows that this identification is unnecessarily restrictive.

The remaining fundamental problem is 3+1 Layer B: construct `mfrak[z],Kcal[z]` from one Cartan/Holst phase space so that the homogeneous restriction is the exact synchronized deck, the anisotropic/hard restriction respects the existing coframe/Moller/BMS results, and the base scalar closes with one Diff/Lorentz group.## 23. Cosmological reduced groupoid + tubular source extension

On the cosmological stratum, treat the signed homogeneous charges/boundary labels as base coordinates and the hard radiative/scalar variables as reduced fibers. The exact synchronized FLRW deck acts on the base; the hard TT cross-Moller map acts anti-symplectically on the TT fiber. Their direct fibered combination is the current reduced sheet-exchange object, not one same-space stationary involution.

The physical endpoint map and its off-constraint source extension are distinct pieces of data. A boundary/Moller rule may select `e_-` on the physical surface, while the inverse-coframe tubular path `e(v)^-1=e_+^-1-v(e_+^-1-e_-^-1)` fixes the local normal jet and hence the Janus source pullback. Do not reapply the finite-rank boundary-source no-go across these distinct jets.

For hard scalar modes, use the reduced spectral/FP decomposition rather than a componentwise local mode-dependent rule. The `mu>3/2` family is a demonstrated regular existence region through `O_2`; `mu` is not selected by HDA, the exact homogeneous zero mode, or inverse-soldering kinematics alone. Its invariant replacement must be derived by OQ-057.

A doubled auxiliary graph may be used as a bookkeeping representation only when its dynamic anti-symplectic relation preserves the parent constraint ideal. Second-class reduction then returns one gravitational phase space and the diagonal HDA. It is not a return to two independent EH/Holst kinetic sectors.
## 24. Candidate nonlinear selector: Born-metric normal graph

At `O_2`, consistency alone leaves the common readout Hessian affine: `B_2=B_{2,N}+k_2`, `Ak_2=0`. A precise additional principle is now available. If the reduced one-Holst horizontal space and ambient readout space carry a common physically selected nondegenerate pairing for which both sheet readouts are isometric immersions, then the common covariant Hessian is a normal second fundamental form. If the same pairing defines the constraint adjoint, this forces `k_2=0` and identifies the readout with the Moore--Penrose normal graph. This is a conditional theorem, not yet a Janus-source result. JSG grading alone cannot select `k_2`. The next task is to derive or refute the required pairing from one-Holst symplectic plus Born/Souriau/complex data, first on hard TT and mixed TT--scalar witnesses.

## 25. Hard-TT compatible complex structure and limit of the selector

On the hard radiative fiber, the Moller construction provides more than an anti-symplectic deck. Choose the standard asymptotic positive-frequency complex structure `J_0`; the free Janus reflection anti-commutes with it. Symplectic Moller transport defines `J_sigma=W_sigma J_0 W_sigma^-1` and `G_sigma=Omega_sigma(.,J_sigma .)`, for which the cross-sheet deck is a metric isometry. This supplies a concrete Born/Kahler-type pairing on hard TT without adding a field or canonical pair. It does not extend automatically to matter-null/constrained scalar directions: a full coupled reduced compatible structure must be independently derived, not chosen to force `mu_S` into the healthy region.

## 26. Graded Born polarization, not one global positive Kähler metric

The hard-TT Born/Moller metric remains a valid positive Kähler-type structure on elliptic radiative fibers. It cannot be extended as one positive flow-invariant complex structure over the full scalar dust+radiation block because the physical dust mode is hyperbolic. The minimal Born-compatible architecture is therefore graded by dynamical type: complex on elliptic blocks, para-complex on hyperbolic blocks, with the constraint-normal complement checked independently for nondegeneracy.

On an autonomous gapped reduced block a canonical candidate is `S=A|A^2|^-1/2`. This is not yet a global selector: the dust Dollard/free asymptotic closes the gap and propagator transport preserves an initial polarization choice instead of selecting it. Do not introduce a new dynamical polarization field merely to patch this; first test whether the existing coupled action plus boundary/scattering prescription fixes the graded structure as zero-new-DOF relational data.

## 27. Full observable graded Born embedding

For the scalar selector, do not restrict the immersion to the gravitational metric map alone. The physical reduced source-target observable map may be taken as `(g_sigma[z],psi_+,psi_-)`, identity on the two independent matter sectors. This preserves matter independence while making pure-matter tangents visible to the immersion geometry. On a primitive gapped dust+radiation block, use the direct-sum graded pairing: positive complex/Kähler on elliptic radiation pairs and neutral para-Kähler on hyperbolic dust pairs. An indefinite pairing is acceptable only when its restriction to the full physical tangent is nondegenerate, so that tangent plus orthogonal normal is a true direct sum.

The next selector test is coefficient-complete: compute the graded orthogonal projector from the actual reduced quadratic action and compare its normal second fundamental form with the Dirac constraint normal. Do not choose the ambient matter pairing or scalar `mu` merely to make the equality hold.

## 28. Independence rule for any Born selector

Never count a compatible pairing as a selector when it is defined by transporting a fixed structure with the same unknown readout-dependent dynamics. For `S_lambda=W_lambda S0 W_lambda^-1`, the required intertwining/isometry is automatic and supplies no equation for `lambda`. A predictive Born/Souriau principle must be fixed upstream of the nonlinear readout, or at two boundaries independently of it. This is now a mandatory anti-circularity rule for OQ-059/OQ-060.

## 29. Principal kinetic geometry is not the missing scalar ambient metric

Do not identify the one-Holst/matter principal Legendre form with the Born selector metric on the full readout ambient space. Lapse, shift and zero-DOF constraint-normal auxiliaries have no independent velocities, hence lie in the radical of that kinetic form before reduction; after Dirac reduction they are absent altogether. The hard scalar common second jet acts precisely through this algebraic normal block. Therefore the intrinsic reduced Born metric can organize physical propagation but cannot alone determine the extrinsic scalar readout normal.

Also do not promote the invertible auxiliary Hessian `M_aux^(mu)` to an independent selector: it already depends on the unknown nonlinear readout coefficient. The next admissible selector must be upstream of that coefficient and zero-new-DOF: a fixed field-space supermetric/connection, source-target extremality Hessian, or independent boundary polarization. Its normal projector must be tested directly against the Dirac normal graph.

## 30. DeWitt + FP, not bare DeWitt, is the viable ambient-normal pattern

The standard ADM DeWitt metric is nondegenerate on metric tangents but the flat Hamiltonian-constraint hypersurface is null with respect to it: `L^{dag_DW}alpha=Hess(alpha)` lies again in `ker L`. Therefore bare DeWitt orthogonality cannot be used as the scalar normal projector. This failure is gauge-aligned rather than physical. For the regular ultralocal family `G_c`, all solved scalar normals differ only by spatial Diff gauge, while the momentum-normal dependence differs by normal/Hamiltonian gauge. The quotient class is the same as the existing York/`L^2` normal.

Architectural consequence: if the Born selector uses the action-selected DeWitt geometry, it must be combined with the existing full FP/York gauge-return connection. The object to test is the FP-fixed **quotient normal class**, not a bare DeWitt representative. This bridge still does not determine the readout source `J_2` or tangential nonlinear modulus; that requires the next source-rich isometry/extremality calculation.

## 31. Parent normal versus physical-readout extrinsic normal

Keep two second-order geometries distinct. The one-parent constraint embedding `iota` has a source-rich normal acceleration fixed by `A D2iota + J_2=0` modulo HDA gauge. The physical sheet metric is a separate reconstruction `E_sigma=r_sigma o iota`, so `D2E_sigma=Dr_sigma D2iota + D2r_sigma(Diota,Diota)`. The second term is not an Einstein-constraint normal because the readout coframes have no autonomous Holst/EH kinetic equation.

An isometric/Born readout condition determines the tangential Levi-Civita part of `D2r_sigma` but leaves its normal second fundamental form as extrinsic data. Therefore do not identify the DeWitt+FP parent normal with the physical readout Hessian without an extra constraint-preserving-readout hypothesis. The surviving selector frontier is an independently fixed normal connection/second-fundamental-form law or boundary/scattering prescription. Ordinary minimality is too weak because it fixes only the trace of the second fundamental form.

## 32. Candidate extrinsic law: totally-geodesic physical reconstruction

Ordinary readout isometry fixes only the tangential connection and leaves the normal second fundamental form free. The minimal stronger local selector currently worth testing is `II_{r_sigma}=0` for a parent/ambient connection fixed independently of the unknown readout jet. This means the physical readout adds no extrinsic bending of its own; all common nonlinear response is transported from the curved one-parent constraint embedding plus the fixed connections.

This rule adds no canonical pair and reproduces the stored hard-TT DeWitt midpoint/geodesic coefficient. It is not yet accepted physics. A totally-geodesic map must intertwine parent and ambient curvature tensors; use that identity as the next mixed TT--scalar falsifier. Failure closes this selector without refuting the broader one-parent graph architecture.
## 33. Total-geodesy tests must live on the reduced relational manifold

Do not test `II_r=0` by differentiating an endpoint relation along a coordinate-time or normal-gauge history and then interpreting that acceleration as the physical readout second fundamental form. In exact radiation minisuperspace, the synchronized relation is non-affine in the spatial DeWitt radial coordinate, but the corresponding history parameter contains the gauge time-origin direction. The exact physical reduced pair is `(D,tau)`.

Also do not identify a constant Darboux symplectic form with a unique flat Born connection. Symplectic compatibility leaves an affine family of connections. The total-geodesy selector becomes predictive only after the parent/observable connection and relational section are fixed upstream of the nonlinear readout.

Architectural order: derive that reduced coupled connection from one-Holst + own-sheet matter + source-target/FP or independent boundary geometry; test exact FLRW observables on a fixed relational-clock section; only then use the mixed TT--scalar curvature-intertwining identity as the local hard falsifier.
### Reduced homogeneous consequence

On the exact radiation reduced phase space, the metric readout alone does not fix a symplectic connection, but the full observable embedding constrains it more strongly. The simplest product geometry — bare DeWitt radial connection plus flat connection on the physical radiation pair `(D,tau)` — is incompatible with total geodesy of the exact relational metric observable. Therefore any surviving `II_r=0` principle must use a non-product metric-matter connection whose mixed Christoffel terms are fixed upstream, not tuned from the endpoint map.
## 34. Homogeneous reduced connection must be phase-space/relational, not metric-only

The exact radiation sector shows the correct pattern. After deparametrization by the own-sheet fluid clock, the coupled homogeneous phase space `(a,p_a)` carries a natural neutral para-Kahler candidate from the quadratic radiation Hamiltonian, and the exact charge-reflection sheet map is the same para-complex involution. Expressed in Dirac observables `(D,tau)`, this becomes a non-product charge-dressed connection while preserving the exact reduced symplectic form.

Therefore future homogeneous Born tests should use the **full canonical readout** (metric plus its reconstructed momentum/extrinsic-curvature datum), just as the hard-TT Born/Moller construction already does. A metric-only direct-product target can create a false obstruction.

Do not, however, elevate `D^2H_T` to a universal rule: it degenerates for dust in the same natural chart. The broader HJ/scattering affine construction has a phase-shear modulus. A common dust+radiation connection is acceptable only if its phase/boundary normalization is fixed upstream of the endpoint deck and agrees with the exact radiation para-Kahler anchor.
