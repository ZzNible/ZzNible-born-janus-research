# Open questions

**Mise à jour : 2026-09-11**

The older frozen cubic `Q^2P`/Fourier/Hodge questions are no longer the immediate P0: the exact full-FP companion makes the new physical cubic readout jet a homogeneous cocycle, while the forced lower-data `O_3` source has a local radial primitive.  They remain useful diagnostics if a future proposed geometric representative departs from the exact FP class.

---

## P0-A — projective source-normal Cartan realization

### OQ-001 — Manifest source-target current for the projective inverse-coframe path

Construct a coefficient-complete first-order Cartan/Holst/source-target current realizing

\[
\boxed{
e(v)^{-1}=e_+^{-1}-v(e_+^{-1}-e_-^{-1})
}
\]

with the existing zero-DOF embedding variable `v=D_nT`, one parent Diff/Lorentz group, and no second curvature kinetic term.

The direct Legendre transform must reproduce the projective canonical transvection, not only its homogeneous equations.

**Falsifier:** an unavoidable new canonical pair, higher-time-derivative mode, Lorentz doubling, or failure of the parent first-class algebra.

### OQ-002 — Is the projective transvection physically nontrivial after anchoring?

A complete canonical automorphism of constraints and observables is only a rewriting.  Specify the anchored parent coframe/readout/matter observable category in which the projective endpoint map has invariant physical content.

**Falsifier:** if every claimed Janus effect disappears under the same canonical identification used to generate `V=b/a`, the construction is physically empty even if algebraically consistent.

### OQ-003 — Nonhomogeneous anisotropic source law

The projective coframe benchmark predicts

\[
h-h_v=\sqrt{q_-}\left[\rho+S^i{}_j(\Omega^j{}_i-\delta^j{}_i)\right].
\]

Derive this from the final 4D graph/current and test Bianchi/descriptor covariance away from FLRW.  This is our completion prediction, not `SOURCE_JANUS`.

---

## P0-B — anchored physical endpoint reconstruction

### OQ-004 — Construct `b=mathcal B[z]` on one parent phase space

For the source-audited radiation branch, with `K=|chi E|/3`, require

\[
\boxed{
(X_H\mathcal B)^2=1+\frac K{\mathcal B^2}
}
\]

simultaneously with

\[
(X_Ha)^2=1-\frac K{a^2}.
\]

Do not obtain `mathcal B` by adding a second homogeneous gravitational Cauchy pair.

### OQ-005 — Fix the radiation boundary modulus `delta`

On the expanding common-time branch,

\[
a^2=\tau^2+K,
\qquad
b^2=(\tau+\delta)^2-K,
\]

hence

\[
\boxed{
B_\delta(a)=\sqrt{(\sqrt{a^2-K}+\delta)^2-K}.
}
\]

The first integrals do not fix `delta`.

Determine whether Born/soldering/JSG/global matching fixes `delta`, makes it a nondynamical branch parameter, or forces a transition law.  It must not become an independent gravitational Cauchy datum.

### OQ-006 — Deck action on the endpoint family

A one-variable configuration involution with a regular common fixed point is refuted for nonzero radiation `K`.  Construct the correct phase-space/fibered deck action on `(z,delta)` or show that no compatible action exists.

Test consistency with the JSG grading (`P^mu` odd, `J^{mu nu}` even) rather than assuming a global antipode.

### OQ-007 — Matter/dust endpoint transport

Source audit gives a distinct matter-dominated branch.  Derive its relational endpoint equation in the same anchored variables and ask whether the **same** `mathcal B[z]` / branch datum can match both matter and radiation regimes.

### OQ-008 — Radiation-to-matter transition

The 2021/variable-constant program explicitly distinguishes regimes.  Determine a mathematically precise matching surface and junction law for endpoint/readout data, canonical momenta and the branch label `delta`.

**Falsifier:** transition requires a new independent gravitational datum or produces a discontinuous first-class/rank structure.

---

## P0-C — local classical completion after the `O_3` PASS

### OQ-009 — Lift radial `O_3` normal form back to coefficient-complete ADM/Holst

The formal full-FP primitive is

\[
(C_3^{forced})_A=\int_0^1ds\,sT^BS_{3,BA}(sT).
\]

Interior `Psi^0` and finite-rank audits pass under the documented hypotheses.  Write the full original-variable coefficient and verify the exact ADM/Holst representative rather than only the normal-form theorem.

### OQ-010 — Exact 4D graph/master action

Assemble in one source-target action:

- one parent `(e,omega)` Holst sector;
- two auxiliary readout coframes;
- two own-sheet matter sectors;
- projective inverse-coframe normal path;
- embedding/York-FP localizer;
- zero-DOF compatibility sector;
- one Diff/Lorentz group.

Do not infer this action merely from separate canonical PASSes.

### OQ-011 — Formal recursion versus convergence

The normalized FP Maurer--Cartan problem is formally solvable order by order.  Establish or refute convergence/tame solvability in explicit Sobolev scales with elliptic inverse loss, boundaries and nonlinear chart control.

---

## P0-D — physical nonlinear selector beyond cosmology

### OQ-012 — Schwarzschild/Kerr calibration of the endpoint map

Dynamic soldering is already calibrated nontrivially by Schwarzschild `M -> -M`, and stationary Kerr gives `(M,J)->(-M,+J)`.

Require the same endpoint/reconstruction architecture that solves OQ-004 to reproduce those strong/stationary benchmarks without new free functions chosen separately by sector.

### OQ-013 — Anchored Weyl/Møller selector for remaining readout jets

Local HDA does not select `f_3`.  In a parent-coframe anchored category, use invariant Weyl/radiative and directed Møller probes to determine or overconstrain the source-visible nonlinear readout jets.

### OQ-014 — Linearized-Weyl kernel

Identify complementary observables for conformal/trace/readout directions invisible to the linearized Weyl selector.

---

## P0-E — boundaries / global geometry

### OQ-015 — FP inverse with physical boundaries and zero modes

Extend the interior classical `Psi^0` theorem to the relevant boundary pseudodifferential calculus and identify zero-mode/global charges rather than projecting them away silently.

### OQ-016 — Gribov / section transitions

Determine transition maps between regular York/FP patches and whether the source-target readout remains single-valued/equivariant across them.

### OQ-017 — BMS/Wald--Zoupas hard-soft-corner matching

The hard radiative block and minimal soft canonical block have different Poisson grading.  Construct the extended matching/corner phase space and test whether the physical matching submanifold is preserved by the source-target deck.

### OQ-018 — Generic boost/NUT/dual sectors

Extend the current Kerr/Poincare charge audit to generic center-of-mass/boost, NUT/dual and Holst-sensitive corner sectors.

---

## P1 — formal verification

### OQ-019 — Complete Lean verification of the projective radiation core

Current modules:

- `BornJanus/ProjectiveRadiation.lean` — interpolation and dust/radiation source identities; compilation fix pushed, CI pending;
- `BornJanus/CanonicalTransport.lean` — abstract bracket-automorphism closure transport; module compiled successfully in CI;
- `BornJanus/RelationalRadiation.lean` — relational endpoint equation and fixed-point algebraic no-go; CI pending;
- `BornJanus/RadiationQuadrature.lean` — explicit quadrature algebra; CI pending.

After green CI, promote only the **encoded algebraic statements** to “Lean kernel-checked”; do not promote unencoded differential-geometric/physical assumptions.

### OQ-020 — Formalize Jacobian uniqueness

Lean-check that the dust/radiation endpoint requirements uniquely give

\[
(A,B,C,D)=(1,1-\Omega,0,\Omega)
\]

under the exact linear stress-map assumptions.

### OQ-021 — Formalize inverse-coframe group law

Move from scalar identities to finite-dimensional matrix statements for

\[
F_K(e)=(e^{-1}-K)^{-1},
\qquad
F_{K_2}\circ F_{K_1}=F_{K_1+K_2},
\qquad
F_K^{-1}=F_{-K},
\]

with explicit invertibility hypotheses.

### OQ-022 — Formalize the differentiable involution lemma

Upgrade the current algebraic input `(B')^2=1` to an actual Lean calculus theorem derived from differentiability of `B\circ B=id` at a fixed point.

---

## P1 — fermions / additional matter

### OQ-023 — Canonical Dirac/Holst HDA

The compatibility connection with spin current is algebraically reconstructible in the tested pass, but the full fermionic Dirac-bracket scalar/HDA with two induced readouts remains open.

### OQ-024 — Yang--Mills

Only after OQ-023.

---

## P2 — published Janus corpus audit

### OQ-025 — Exact status of dust/radiation source conventions

Continue equation-by-equation source audit across the 2021 variants, because some manuscript versions use different `V,W,alpha` presentations.  Preserve exact conventions and do not merge distinct versions silently.

### OQ-026 — Published versus completion pull-over

Maintain a clean ledger separating published bivariations/pull-over tensors from our projective inverse-coframe, FP and source-target constructions.

---

## P3 — QFT boundary

Paused as a completion claim.  No classical PASS is promoted to vacuum stability, unitarity, positive-energy Hilbert-space or soft-graviton consistency before the classical endpoint/master theory is fixed.

---

## Do not reopen without changing an assumption

Already `REFUTED` in documented classes include: two independent EH/GR spin-2 kinetics without degeneracy; metric-only local natural antipode; inverse-soldering/deck as unique nonlinear dynamics; regular finite-jet same-slice gauge-even/physical-odd lift; arbitrary horizontal momentum-dependent mixed-matter repair; direct cross-matter density in the minimal architecture; frozen cubic readout commutator as the exact full-FP selector; naked preferred-clock radiation normal jet; naked global multiplicative York coefficient as the complete mixed-mode repair; and differentiable one-variable configuration involution through a nontrivial radiation fixed point.
---

## P0-F — primordial variable-constants odd Hessian (2026-09-11 delta)

### OQ-027 — Derive the physical odd quadratic form

The published fixed-constant dust/radiation FLRW equations have now been reduced exactly in `q=(1/2)log(a/b)`: nonzero signed `E` directly drives `q=0`, while `E=0` gives a neutral/damped first integral rather than the source-stated exponential instability.

Construct the **variable-constants one-parent** reduced quadratic action/Hamiltonian around the fully symmetrical precursor and calculate, rather than assume,

`H_odd^(2) = (A_kin/2) P^2 + (B_pot/2) Q^2`.

Required PASS: `A_kin>0`, `B_pot<0` during the instability interval, with `Q` physical after all scalar/Diff/Lorentz constraints.

**Falsifier:** `A_kin<0`, `Q` pure gauge, or `B_pot>=0` with no other physical linear instability.

### OQ-028 — Derive the instability shutoff

The later source says the exponential divergence stops when the constants stabilize. Derive the shutoff from the same parent dynamics (Hessian sign change, nonlinear stabilization, or another explicit constrained mechanism), rather than switching branches by hand.

### OQ-029 — Identify the odd total-sector eigenvector before assigning it a gravitational interpretation

The strict homogeneous pure-gravity reduced block has zero dimension after the scalar constraint. Therefore OQ-027 must be evaluated on the **total gravity+matter reduced system**. Determine the deck-odd eigenvector composition across parent geometry and the two matter sectors, then compute its kinetic norm and reduced Hessian.

**Falsifier:** the only negative eigenvalue lies in a gauge/constraint direction, or obtaining a physical odd scalar requires adding a new pure-gravity canonical pair.

### OQ-030 — Compute the constrained Schur complement

At the fully symmetric variable-constants background, calculate the gauge-fixed normal block `K`, coupling block `L`, and matter/relational block `M`, then the reduced operator `M_eff=M-L^T K^-1 L` (or the exact Dirac-bracket analogue). Test whether a deck-odd eigenvalue is negative while the reduced kinetic norm is positive.

## P0-F — Primordial relational Jacobi amplifier

### OQ-037 — Derive the variable-constants Jacobi operator

Use the fully symmetric variable-constants precursor and the existing coupled reduced pair `(D,tau)` to derive the linear relational equation for

`Q_rel=(1/2)log(a_+/a_-)`.

The minimal target is `Q_rel'=alpha(tau)Q_rel+beta(tau)D` (or its second-order Hamiltonian equivalent), with coefficients derived from the parent/readout action rather than fitted.

### OQ-038 — Match to the fixed-radiation branch

Under a no-surface-layer transition, require the primordial Jacobi coefficient and its first normal derivative to match the exact fixed-radiation result `f1=1/(2u^2)`.

**Falsifier:** no coefficient-complete parent law can both amplify in the variable-constants interval and satisfy the outgoing radiation junction conditions without a new independent gravitational datum.

### OQ-039 — Fix the primordial relational clock before claiming an exponent

The 2025 print lists `t_hat proportional a^(2/3)`, but the internally coherent source relations require `t_hat proportional a^(3/2)`; the elementary clock has logarithmic cycle count in either case because `p_clock proportional t_hat`. Specify the physical relational clock used in the instability calculation and compute the reduced Jacobi exponent in that clock.

**Falsifier:** the apparent exponential growth disappears into a mere power law or gauge/time reparametrization once the physical clock and constrained quotient are fixed.

### OQ-040 — Derive the operational-cycle indicial roots

In the source clock, `dNop proportional d t_hat/t_hat`. Derive the actual reduced relative equation from the parent and reduce it to the cycle-count Jacobi matrix. Test `max Re lambda>0` on the fully symmetric precursor.

### OQ-041 — Locate the instability channel with constant chi

Because the published scalings keep `chi=4pi G/c^2` constant, isolate which coefficient-complete term supplies the odd Jacobi operator: matter constitutive Hessian, source-target/readout Jacobian, clock/lapse sector, cross-source chain rule, or a genuinely new parent term. Do not attribute the instability to `G(a),c(a)` alone.
### OQ-042 — Re-derive the variable-constants parent with corrected gauge weights

Use the internally consistent source weights `c:-1/2, G:-1, m:+1, h:+3/2, e:+1/2, t:+3/2, mu0:+1`, not the inconsistent 2025 printed `2/3` exponents for `h,t`. Derive the reduced Jacobi operator and check whether the claimed primordial amplifier survives.

**Falsifier:** the only apparent growth comes from the misprinted reciprocal exponent or disappears after the corrected operational clock is used.

### OQ-043 — Compute the diagonal-breaking relative coefficient

Determine from the coefficient-complete Cartan/Holst/source-target action whether a deck-even term proportional to the projective relative invariant `Irel=sinh^2 q` is generated after eliminating zero-DOF compatibility/FP variables. Compute its **reduced** coefficient `mu(C)` rather than inserting one by hand.

Required PASS: positive reduced kinetic form and a source-derived instability/amplification during the variable-constants regime, with the coupling reverting to the fixed-radiation matching conditions without a new Cauchy datum.

**Falsifier:** `mu(C)>=0` and no alternative positive Lyapunov/Jacobi exponent in every physical odd channel, or any negative mode is gauge/ghost.

### OQ-044 — Can the 2007 instability be embedded without its two-metric DOF?

The CITV 2007 source contains an explicit relative unstable Jacobi operator, but its old architecture treats two metric sectors directly. Reconstruct its regular `K_1` profile as a readout of the existing one-parent relational odd data, and perform the Dirac/kinetic audit before importing its sign.

### OQ-045 — Resolve the 2007/2021 derivative-sign mismatch

The regular 2007 branch grows with forward time while the fixed-radiation Jacobi coefficient `1/(2u^2)` decreases on the expanding branch. Any viable primordial completion must therefore modify the Jacobi operator before the radiation era, introduce a non-C1 transition with justified surface data, or provide a different anchored identification. Do not hide this mismatch in a time reparametrization.

### OQ-046 — Derive the weight-minus-four primordial coefficient without adding a new DOF

The determinant-ratio candidate `S_V=int nu_0 mu Phi^2` passes deck parity and primitive TT blindness, but diagonal generalized-scale covariance requires `mu` to carry weight `-4`. Derive this coefficient from the already-existing constrained/source-target sector rather than choosing it by hand.

**PASS:** obtain a reduced `mu_eff` of weight `-4` with the required negative scalar Hessian, no new canonical pair, exact own-sheet matter equations, and preserved diagonal Diff/Lorentz.

**Falsifier:** every admissible source of weight `-4` either breaks own-sheet minimality, changes the gravitational kinetic rank, or destroys the regular first-class scalar/HDA structure.

### OQ-047 — Full scalar/HDA audit of the determinant-ratio interaction

Perform the ADM/Dirac reduction of the manifestly covariant graph master with `S_V[e_+,e_-]` included. Verify explicitly that the parent lapse/shift constraints remain first class after the graph/localizer second-class block is eliminated.

**PASS:** same gravitational physical DOF count and no extra scalar pole.

**Falsifier:** nonlinear lapse dependence or localizer feedback creates an additional propagating scalar or second gravitational pair.
### OQ-048 — Find a gauge-invariant freezeout selector

A pure diagonal Weyl compensator cannot distinguish a physically varying-constants phase from a frozen gauge representative. Construct the smallest additional **gauge-invariant** control that makes the half-determinant interaction active only in the primordial interval without introducing a propagating order parameter.

Preferred candidates: an invariant of an already-existing relational clock/localizer, a controlled first-order curvature/constraint scalar, or a global/boundary datum.

**Falsifier:** every such selector either adds a physical scalar pair, breaks own-sheet minimality, spoils HDA closure, or cannot turn the interaction off before the radiation fold.

### OQ-049 — Audit the sign-corrected half-density interaction on the constrained Jacobi flow

Insert the sign-corrected interaction `+(1/3)(sqrt(nu_+)-sqrt(nu_-))^2` (equivalently `-U_2007` in the homogeneous Lagrangian convention) into the one-parent graph master. Reduce with the actual scalar constraint/gauge conditions and compute its contribution to the physical nonstationary Jacobi operator, including own-sheet matter and constraint-curvature terms.

**PASS:** a physical deck-odd relational channel has healthy kinetic norm and the required primordial amplification without a new canonical pair, while the interaction is removed or neutralized before the fixed-era Schwarzschild/radiation benchmarks.

**Falsifier:** the apparent negative curvature is gauge/constraint, the corrected action sign stabilizes the physical channel, the term cannot be switched off without reactivation in weak vacuum, or a new propagating scalar/spin-2 is required.
### OQ-050 — Derive the coefficient-complete constrained Jacobi flow across freezeout

Replace the over-broad static Schur criterion by the actual constrained trajectory calculation. Linearize the one-parent scalar constraint, gauge conditions, readout graph and matter equations on the variable-constants background; eliminate auxiliary/constraint-normal directions with the correct bordered second variation and obtain the reduced physical odd Hamiltonian matrix `A_odd(t)` (or equivalent second-order Jacobi operator).

**PASS:** positive physical kinetic norm, one existing gravity+matter relational pair, and a gauge-invariant finite-interval propagator with primordial amplification followed by stable/decreasing radiation behaviour, with no new gravitational canonical pair.

**Falsifier:** the growing direction is gauge/constraint, requires an added propagating order parameter, violates own-sheet minimality, or disappears after the corrected source clock and constraint quotient are imposed.

### OQ-051 — Locate and integrate the physical turnover/marginal interval

Using the coefficient-complete OQ-050 Jacobi operator, locate the first point where the positive sensitivity stops growing. Verify the turnover theorem `Omega^2>=0` there in a declared scalar Jacobi chart, and integrate the nonautonomous system through the transition to the exact outgoing radiation coefficient `f1=1/(2u^2)`.

**PASS:** the same reduced solution turns the primordial growing branch into the outgoing radiation-decreasing branch with C1 matching and no new Cauchy datum.

**Falsifier:** the turnover is singular/ghostlike, requires a branch reset, or cannot satisfy the radiation matching conditions.

### OQ-052 — Derive a second-class zero-DOF dynamic-soldering normal jet

Do not abandon the projective clock-normal transvection: the exact reduction gives both `C_red=P_T+h(1)` and `Pi=P_T+h_v(1)`, hence the original gravitational source is `h-h_v`. The transvection itself is a canonical image of the base HDA. Use a second-class soldering/localizer only as a possible **selector/reconstruction** of the physical readouts, not as a replacement forced by clock triviality. Construct the smallest Diff/Lorentz-equivariant auxiliary soldering/localizer block

`p_s≈0,   F[s;z]≈0`

with regular `F_s`, no independent homogeneous solution, and physical readouts depending on the forced solution `s[z]`. Derive the invariant normal class of `Ds=-F_s^-1 F_z` and `D2s`, not a chart-dependent `Delta_2`.

On FLRW the source-audited radiation target becomes

`-(1/s) F_s^-1 D_n F = 1-b/a`

for `s_sp=ab`, with dust unchanged.

**PASS:** the same second-class reconstruction has zero new canonical pairs, preserves one parent Diff/Lorentz and own-sheet matter minimality, reproduces dust `V=1` and radiation `V=b/a`, and extends to mixed zero/nonzero modes without HDA obstruction.

**Falsifier:** every such `F` is pure gauge/tangential after reduction, requires a new propagating field or preferred structure, or fails the mixed scalar/HDA/source-law benchmarks.

### OQ-053 — Test the lattice-QCD stabilization equation

Once the completion fixes `c_2` and the primordial relative coefficient `kappa(T)`, evaluate `9 Xi_m(T)+c_2 Delta_tr(T)-kappa(T)` using a primary lattice-QCD EOS (`p/rho`, `c_s^2`, trace anomaly) across the crossover.

**PASS:** a regular zero occurs in the physically relevant transition interval and the full OQ-050 propagator turns over smoothly there.

**Falsifier:** no zero exists for the independently derived coefficients, or the zero occurs only after a ghost/constraint singularity.

### OQ-054 — Construct the exact base first-class parent before source transvection

The projective source transvection is now a conditional HDA PASS: canonical automorphisms preserve the base first-class algebra. The unsolved object is therefore the **base** one-parent scalar/readout system prior to that transvection.

Construct on one regular Cartan/Holst phase space two reconstructed coframes `e_pm[z]=(mfrak[z] +/- Kcal[z]/2)^-1` with no independent Cauchy data, the common-point gauge-even/physical-odd first jet, the forced common `O_2` geometry calibrated by Schwarzschild/Kerr, and one scalar constraint closing with the parent Gauss/Diff algebra.

**PASS:** exact or coefficient-complete closure with no second graviton/extra scalar pair, after which the already-passed projective source transvection can be applied without creating a new HDA anomaly.

**Falsifier:** every independently selected one-pair reconstruction either collapses to the refuted local `(a,K)` class, requires fitted/nonpredictive auxiliary data, adds a physical pair, or leaves an uncancelled scalar/HDA residual.
### OQ-055 — Finite-amplitude anchored FLRW time-of-flight test — RESOLVED/PASS in minisuperspace

With a charge-independent synchronization prescription, continuity to the common zero-source Milne branch fixes `Delta=0`. Radiation is then exact: `a=sqrt(t^2+D)`, `b=sqrt(t^2-D)`. Dust is exact through the implicit corrected `Theta_-^M(b;A)=Theta_+^M(a;A)` graph. Differentiation reproduces the audited minus first integral identically.

The projective clock-normal extension supplies the dust/radiation source weights separately from the endpoint deck, so the old direct-source local `(a,K)` no-go does not apply to this two-jet architecture.

**Status:** `PROVED_HERE` at finite amplitude on regular homogeneous monotone branches. A charge-dependent fitted `Delta(E)` remains nonpredictive and is not needed for the minimal branch.

### OQ-056 — Lift the exact finite-amplitude endpoint deck to the 3+1 base parent

The homogeneous physical endpoint reconstruction is now exact and one-pair. Construct its 3+1 counterpart `mfrak[z], Kcal[z]` from the one Cartan/Holst phase space so that its homogeneous restriction is the synchronized dust+radiation deck, its hard/TT restriction matches the existing cross-Moller/BMS construction, and the base scalar closes before projective transvection.

**PASS:** one Diff/Lorentz-equivariant reconstruction has no extra Cauchy pair, reduces to the exact homogeneous deck, preserves Schwarzschild/Kerr and the hard TT boundary map, and closes the base HDA.

**Falsifier:** no single reconstruction can realize both the homogeneous synchronized endpoint map and the hard/anisotropic one-pair constraints without extra data or an HDA defect.
### Scope update for OQ-056 — PARTIAL PASS through exact background + linear TT

The exact synchronized dust+radiation background now combines with the already-proved hard TT cross-Moller family into an involutive fibered groupoid with one gravitational fiber. Independently, the finite section-map theorem gives a local Diff/Lorentz-equivariant lift of any smooth physical-slice readout, and the dynamic anti-symplectic graph theorem shows exact inheritance of the diagonal constraint algebra if the full deck preserves the constraint ideal.

Thus OQ-056 is no longer blocked by background/TT compatibility, local equivariant lifting, or auxiliary-copy DOF counting. It remains open for the nonlinear hard sector, full scalar/vector inhomogeneities at arbitrary finite amplitude, threshold/global modes, and proof that one physical reduced deck preserves the complete constraint ideal beyond the tested orders.

### OQ-057 — Select and continue the invariant hard-scalar second jet

The hard scalar sector has a nonempty healthy family (`mu>3/2` in the current reduced chart), a zero-DOF local Dirac parent with scalar closure through `O_2`, and a local Diff/Lorentz-equivariant lift. Rank and kinetic signature persist for sufficiently small finite exact Janus background charges on compact regular intervals.

The missing physics is selection, not local existence: derive the invariant hard-scalar second fundamental form from the same Born/Cartan/source-target principle that fixes the endpoint deck, without fitting `mu` to stability.

**PASS:** the independently derived invariant jet lands in the regular healthy region and continues over the required finite dust+radiation backgrounds without constraint-rank loss, extra pair or HDA defect.

**Falsifier:** every independently selected jet lies outside the regular region, becomes singular/ghostlike on the physical background, or requires an additional propagating scalar/graviton datum.
### OQ-058 — Does a Born/Souriau pairing physically select the normal graph?

A precise conditional selector now exists: if the one-Holst reduced horizontal phase space admits an independently motivated nondegenerate compatible pairing and the two physical readouts are isometric immersions for that pairing, their common covariant second jet is forced to be normal. If that normal is the constraint-adjoint normal, the tangential modulus vanishes and the Moore--Penrose/normal-graph `B_2` is unique.

**PASS:** derive such a pairing from the existing one-Holst symplectic/JSG/Born structure without new propagating fields, verify the first nonlinear isometry equation on TT and mixed TT--scalar witnesses, and recover the healthy scalar normal response.

**Falsifier:** every natural compatible pairing either fails the nonlinear readout isometry, selects a normal incompatible with the constraint solve/healthy scalar sector, is degenerate on required modes, or requires a new physical pair.

#### Update OQ-058 — hard-TT pairing PASS, coupled scalar selector still OPEN

The asymptotic positive-frequency complex structure transported by the existing hard-TT Moller operators now gives an explicit compatible pairing for which the Janus hard-TT deck is an isometry. Thus the pairing hypothesis is no longer empty on the radiative gravitational fiber.

The obstruction has narrowed: the TT pairing cannot see directions in the kernel of the gravitational first readout jet, including pure matter tangents that feed the constrained scalar reconstruction. The next test is to construct a non-arbitrary compatible structure on the full coupled reduced gravity+matter/constraint bundle, or derive an equivalent variational normality principle, and ask whether it fixes the healthy scalar normal graph.

### OQ-059 — Construct the graded coupled Born polarization across dust/radiation

A single positive flow-invariant Kähler complex structure is now refuted on the complete coupled scalar block because the physical dust pair is hyperbolic. On a gapped autonomous approximation the dynamics instead selects a mixed polarization `S=A|A^2|^-1/2`: complex on elliptic radiation blocks and para-complex on hyperbolic dust blocks.

**PASS:** derive this graded structure from the coefficient-complete reduced gravity+matter action and boundary prescription, prove compatibility with the reduced symplectic form and a nondegenerate constraint-normal complement, intertwine it with the Janus deck, and transport it regularly through the physical finite interval without introducing a new pair or fitting the scalar jet.

**Falsifier:** the graded pairing becomes degenerate on the required constraint normal, cannot cross the physical transition/Dollard regime without arbitrary new boundary data, conflicts with the healthy scalar normal graph, or requires a new propagating polarization field.

#### Update OQ-059 — local graded observable embedding is nonempty

The indefinite-signature issue is not itself a local obstruction. The complete dust canonical plane is nondegenerate for its para-metric, and the full observable embedding `(g_sigma,psi_+,psi_-)` removes the pure-matter kernel while preserving independent matter sectors. Thus a local primitive graded Born selector exists as a mathematically nonempty class.

The unresolved test is coefficient-complete and predictive: derive the ambient graded pairing from the actual reduced one-Holst + dust+radiation quadratic action, compute its orthogonal normal, and compare it with the stored Dirac/constraint normal without fitting `mu` or boundary data.

### OQ-060 — Independent Born boundary/parent selector test

Transporting a polarization with the same unknown readout-dependent dynamics is now known to be tautological and cannot select the scalar jet. Construct instead either (A) a graded parent pairing from the one-Holst + two-matter source-target action before choosing the nonlinear readout, or (B) independently fixed in/out graded polarizations and the scalar scattering map.

**PASS:** the independent condition `W_lambda^* G_out=G_*` or `S_out S_lambda=S_lambda S_in` has a unique/discrete regular solution in the healthy scalar class, with no new canonical pair and compatibility with the exact FLRW/TT benchmarks.

**Falsifier:** every admissible pairing is only transport-defined, the boundary polarizations retain a continuous unfixed symplectic modulus, or the independent intertwining condition has no healthy solution.

#### Update OQ-060 — principal-action pairing route REFUTED

The direct parent-action attempt has now been tested. In the hard scalar benchmark the unknown second jet acts in the algebraic lapse/shift normal block, while the one-Holst + matter principal Legendre form is null on those multiplier directions. The reduced symplectic/Born structure therefore cannot by itself reconstruct that extrinsic normal. Using the `mu`-dependent auxiliary Hessian as the pairing is circular unless compared with independently fixed data.

So OQ-060 remains open only for genuinely independent zero-new-DOF structures: a pre-specified field-space supermetric/connection, source-target extremality functional, or independently fixed in/out graded polarization.

### OQ-061 — Independent ambient connection versus Dirac normal

Choose the smallest physically motivated ambient field-space structure that is fixed before the nonlinear readout: preferably a Singer--DeWitt/mechanical spatial supermetric plus the already-existing York/full-FP normal connection, or an equivalent source-target extremality Hessian. Compute its orthogonal normal projector on the explicit hard scalar and mixed TT--scalar witnesses and compare it with `-A^dagger(AA^dagger)^-1 J_2`.

**PASS:** the independently fixed ambient connection reproduces the same normal graph, lands in the healthy scalar class, preserves the TT Moller/Born anchor and adds no canonical pair.

**Falsifier:** every natural upstream supermetric/connection leaves a continuous modulus, disagrees with the Dirac normal, becomes degenerate/singular on the physical patch, or requires new propagating structure.

#### Update OQ-061 — flat DeWitt/FP quotient compatibility PARTIAL PASS

The standard action-selected ADM DeWitt supermetric fails as a stand-alone scalar mechanical connection at the flat time-symmetric point: the Hamiltonian-constraint normal is null, `L L^{dag_DW}=0`. However this nullity is gauge-aligned. In the regular ultralocal supermetric family, solved scalar normals differ only by spatial Diff gauge, and solved longitudinal momentum normals differ only by parent normal/Hamiltonian gauge. Therefore the full HDA quotient class coincides with the existing York/`L^2` Dirac normal on the flat nonzero-mode benchmark.

**Partial PASS:** upstream DeWitt geometry plus the already-required full FP/York gauge return is compatible with the current normal graph without introducing a physical scalar modulus.

**Still open:** evaluate the complete FP-fixed source-rich isometry/extremality equation, including the actual `J_2` and mixed TT--scalar block, and determine whether it removes the residual nonlinear readout modulus rather than merely choosing a gauge representative.

#### Update OQ-061 — generic-readout uniqueness REFUTED; parent-normal compatibility retained

The flat DeWitt+FP quotient result remains a valid compatibility theorem for the **parent constraint embedding**: all regular ultralocal normal representatives lie in the same HDA quotient class as the stored York/Dirac normal. But a generic physical sheet readout is `E_sigma=r_sigma o iota`; the source-rich parent `J_2` fixes `D2 iota`, not the intrinsic Hessian `D2 r_sigma`. Isometric immersion fixes only the tangential Levi-Civita part of `D2r`; its normal second fundamental form remains an extrinsic modulus. Therefore OQ-061 does not by itself select the nonlinear physical readout.

### OQ-062 — Select the physical readout second fundamental form independently

Find an upstream, zero-new-DOF principle that fixes the normal second fundamental form `II_{r_sigma}` of the physical readout map itself, not merely the parent constraint normal. Candidate classes are: a source-target functional whose second variation is fixed independently of the readout coefficient; a boundary/scattering condition fixing the normal jet at two ends; or a genuinely specified Born/Souriau normal connection on the observable bundle.

**PASS:** the principle is fixed before the nonlinear scalar coefficient, is Diff/Lorentz equivariant after full FP return, agrees with TT Moller/DeWitt and exact FLRW benchmarks, yields a healthy scalar jet without fitting, and adds no canonical pair.

**Falsifier:** every admissible principle leaves a continuous normal-valued `II` modulus, is readout-dependent/circular, conflicts with TT/FLRW/source signs, or requires new propagating structure.

### OQ-063 — Test the totally-geodesic readout selector

Impose the stronger upstream rule `II_{r_sigma}=0` for independently fixed parent/ambient connections. This removes the generic extrinsic readout modulus without adding a field, while still allowing source-rich common nonlinear corrections through the curvature of the parent constraint embedding.

The hard-TT DeWitt benchmark already calibrates this candidate to `mu_TT=1/2`.

**PASS:** the curvature-intertwining identity `R_A(DrX,DrY)DrZ=Dr(R_P(X,Y)Z)` holds on the mixed TT--scalar/source-rich benchmark, the reconstructed scalar jet lies in the healthy regular class, the exact homogeneous FLRW endpoint/source architecture is preserved, and no new canonical pair appears.

**Falsifier:** any independently computed mixed curvature mismatch, scalar jet outside the healthy class, failure of the exact FLRW/TT anchors, or need for a new propagating normal/bending field.
### OQ-064 — Fix the reduced coupled connection and relational FLRW readout before testing total geodesy

The first attempted exact-FLRW shortcut exposed a scope trap: `b(a;D)` is non-affine in the bare DeWitt radial coordinate, but the varying radial parameter at fixed charge is an evolution/gauge-history direction, not automatically a coordinate on the reduced physical radiation manifold. The exact reduced pair is `(D,tau)` with `Omega_red=-(3/kappa)dD wedge d tau`, and the sheet fold is linear there.

A constant Darboux symplectic form does not uniquely select the connection required by `II_r=0`. The next prerequisite is therefore to derive a reduced coupled/Born connection and a fixed relational-clock section from upstream one-Holst + matter + source-target/FP or boundary data.

**PASS:** an independently selected connection allows the exact dust/radiation observable readouts to be tested invariantly and passes them without fitting; then evaluate the mixed TT--scalar curvature intertwiner of OQ-063.

**Falsifier:** every natural upstream connection fails an exact homogeneous anchor, becomes singular, or can agree only after being transported/fitted from the desired readout.
#### Update OQ-064 — direct-product reduced connection REFUTED

At fixed relational clock the exact radiation observable is now explicit: `r_+=D^(3/4) cosh^(3/2)(T_0-tau)`. The full observable embedding `(r_+,D,tau)` rules out the simplest connection choice: bare DeWitt on the metric radial component plus a flat direct-product connection on the reduced matter pair. The identity matter components force a flat source connection, but the radial observable has nonzero Hessian.

The surviving target is narrower: derive a genuinely coupled/non-product reduced observable connection from upstream one-Holst + matter + source-target/Born or boundary data, with no fitting to `r_+`, and then test both sheets plus dust before returning to mixed TT--scalar curvature.
#### Update OQ-064 — radiation para-Kahler connection exact PASS; dust extension OPEN

The standard homogeneous radiation clock benchmark now supplies the required non-product reduced connection upstream of the endpoint deck. Deparametrization gives a quadratic `H_T`, whose constant para-complex Hamiltonian generator is exactly the equal-relational-clock Janus charge flip. In `(D,tau)` this becomes the charge-dressed connection demanded by the previous direct-product no-go. Thus OQ-064 has an exact radiation PASS in minisuperspace without fitting Christoffels to the readout.

However the same simple `eta=D^2H_T` prescription degenerates identically for dust. The next falsifier is therefore multi-EOS: derive a dust-compatible connection from the same upstream Born/source-target principle, or prove that no single regular connection can contain both the exact dust and radiation folds. Only after that should the mixed TT--scalar curvature intertwiner be promoted back to P0.
### OQ-065 — Select a single dust+radiation reduced Born connection

Radiation now has an exact minisuperspace para-Kahler connection derived from its deparametrized quadratic clock Hamiltonian, and the exact sheet fold is affine for it. Dust does not admit the same simple Hessian metric: `det D^2H_T^dust=0` in the same natural scale-factor chart.

A broader Hamilton--Jacobi flat connection exists for dust, but is not unique because even phase shears preserve both the Darboux form and the linear charge-reflection deck.

**PASS:** derive one boundary/source-target normalization that fixes the HJ phase independently, yields a regular dust connection, reproduces the radiation para-Kahler connection on overlap, and extends to the mixed dust+radiation branch without fitting the endpoint deck.

**Falsifier:** every common connection is singular, EOS-specific with no compatible overlap, or remains ambiguous under an unfixed even phase shear/boundary modulus.
