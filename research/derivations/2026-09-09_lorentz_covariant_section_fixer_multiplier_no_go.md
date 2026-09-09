# Lorentz-covariant section-fixer multiplier no-go

**Date:** 2026-09-09

## Executive result

The previous pass isolated the remaining 4D problem: a local compensator is needed to realize the gauge-even / physical-odd Born--Janus readout, but an unconstrained compensator recreates a relative `Diff_-`, while the correct section-fixed compensator requires an elliptic Faddeev--Popov equation.  The question is whether one can impose that section fixing by a manifestly Lorentz-covariant finite-jet multiplier action without introducing propagating auxiliary modes.

In the minimal metric-only class, the answer is **no**.

Linearize around Minkowski.  Let

\[
(Ry)_{\mu\nu}=\partial_\mu y_\nu+\partial_\nu y_\mu,
\]

and define the parent-Diff invariant relative/horizontal tensor

\[
\boxed{H_{\mu\nu}=h_{\mu\nu}-(Ry)_{\mu\nu}.}
\]

Under the unique parent gauge transformation

\[
\delta_\epsilon h=R\epsilon,
\qquad
\delta_\epsilon y=\epsilon,
\]

one has `delta H=0`.  The minus readout is equivalently

\[
\boxed{h_-=h-2H=-h+2Ry.}
\]

To remove the accidental relative shift of `y`, introduce four local section conditions

\[
\chi_\mu(H)=0
\]

through a multiplier action

\[
\boxed{S_{sec}=\int d^4x\;\lambda^\mu\chi_\mu(H).}
\]

Assume:

1. `chi_mu` is regular, finite-jet, linear at the Minkowski point;
2. it is Lorentz-covariant and built only from `eta`, derivatives and `H` (no extra timelike vector/clock/embedding field);
3. `M:=Dchi R` is invertible on an open set of nonzero spatial momenta, so the compensator is actually fixed;
4. there is no additional gauge symmetry acting on `(y,lambda)` beyond the one parent Diff/Lorentz.

Then a zero-propagating-DOF section-fixing multiplier is impossible.

For the minimal one-derivative Lorentz-covariant vector gauge condition, the complete parity-even form is

\[
\boxed{
\chi_\mu(H)=a\,\partial^\nu H_{\mu\nu}+b\,\partial_\mu H,
}
\]

up to an overall normalization and lower-order terms.  Acting on a pure gauge `Ry` gives

\[
\boxed{
(\mathcal M y)_\mu
=a\Box y_\mu+(a+2b)\partial_\mu(\partial\cdot y).
}
\]

Spatial invertibility requires `a != 0`; otherwise the transverse spatial components of `y` are not fixed.  But then the same Lorentz-covariant operator necessarily contains `-a partial_0^2 y_i` on the three transverse/time-slice components.

Consequently the multiplier term contains, after integration by parts,

\[
\boxed{
L_{kin}\supset a\,\dot\lambda_i\dot y_i
}
\]

for `i=1,2,3` on an open set.  The velocity Hessian of the `(lambda_i,y_i)` block is

\[
\boxed{
\mathbb H_{kin}
=\begin{pmatrix}
0&aI_3\\
aI_3&0
\end{pmatrix},
\qquad
\operatorname{rank}\mathbb H_{kin}=6.
}
\]

Thus the section-fixing multiplier does not remain a zero-DOF elliptic constraint sector: it creates at least three ordinary hyperbolic canonical pairs in this minimal second-order class.  The cross-kinetic signature is indefinite, so in the naive quadratic theory these modes include opposite-sign combinations.

The de Donder choice `a=1,b=-1/2` is the sharpest witness:

\[
\chi_\mu(H)=\partial^\nu H_{\mu\nu}-\frac12\partial_\mu H,
\]

for which

\[
\boxed{\mathcal M_\mu{}^\nu=\Box\delta_\mu{}^\nu.}
\]

Then

\[
S_{sec}\supset-\int\lambda^\mu\Box y_\mu
=\int\partial_\alpha\lambda^\mu\partial^\alpha y_\mu
\]

up to boundary terms, and both `y_mu` and `lambda_mu` satisfy wave-type equations with independent homogeneous solutions.  This is the exact opposite of the already-proved spatial elliptic second-class pair, which has no homogeneous Cauchy data.

The result extends beyond first-derivative `chi`.  For any regular finite-jet Lorentz-covariant vector FP operator built only from `eta` and one Fourier covector `k`, the parity-even principal symbol has the form

\[
\boxed{
\mathcal M_\mu{}^\nu(k)
=A(k^2)\delta_\mu{}^\nu+B(k^2)k_\mu k^\nu
}
\]

with polynomial `A,B`.  Spatial elliptic invertibility for `k=(0,\mathbf p)` on an open annulus forces

\[
A(|\mathbf p|^2)\neq0
\]

on that open set, hence `A` is a nonzero polynomial.  For timelike `k=(\omega,0)`, the three components transverse to `k` have eigenvalue

\[
A(-\omega^2),
\]

which is nonzero for generic `omega`.  Therefore normal/time derivatives are unavoidable.  Higher derivative order only turns the extra auxiliary sector into a higher-derivative one unless additional degeneracy/gauge symmetry is supplied.

This proves the class no-go

\[
\boxed{
\texttt{REFUTED: a regular finite-jet Lorentz-covariant metric-only multiplier section fixer can both}\
\texttt{(i) remove the relative compensator Diff on an open spatial momentum set and}\
\texttt{(ii) remain a zero-propagating-DOF auxiliary sector.}
}
\]

The result also covers the torsion-free flat Cartan/Holst symmetric-metric block.  A tetrad and Lorentz connection do not provide a preferred timelike vector at the common Minkowski point; after the internal Lorentz/Gauss antisymmetric block is removed, the same spacetime Lorentz symbol classification applies.  Thus merely rewriting the multiplier in first-order variables does not evade the obstruction.

The minimal escape is now very sharp:

\[
\boxed{
\text{the 4D local parent must contain an additional timelike/embedding structure that is itself pure gauge or topological.}
}
\]

A physical aether/clock would change the theory and is not accepted.  A free compensator recreates a relative Diff and is already excluded.  A metric-only Lorentz-covariant multiplier propagates extra modes by the theorem above.

A concrete surviving seed is a **topological observer/embedding sector**, e.g. a one-form `u` with a two-form BF partner,

\[
\boxed{S_{BF}=\int B\wedge du,}
\]

whose uncoupled theory has no local propagating DOF and possesses

\[
u\mapsto u+d\alpha,
\qquad
B\mapsto B+d\Lambda.
\]

Using the normalized timelike `u` to define the spatial projector would evade the Lorentz-symbol no-go because the extra timelike structure is explicit.  But coupling that projector to the section fixer generically breaks the `u -> u+d alpha` gauge unless it is compensated by the same parent section transport.  Therefore this BF observer is only a **candidate zero-DOF carrier of the normal**, not yet a solution.

The next hard test is now precise: construct the linearized coupled BF-observer/section-fixer system and check its full Dirac matrix.  It must retain exactly enough observer gauge redundancy to remove the `u/B` phase-space directions, while the section condition must remove the accidental relative `Diff_-` and leave only the one parent gravitational Diff acting on physical readouts.

---

## 1. Minimal linear one-parent compensator setup

Let `h_mn` be the unique gravitational perturbation around Minkowski and let `y_mu` be the local compensator.

Define

\[
(Ry)_{\mu\nu}=\partial_\mu y_\nu+\partial_\nu y_\mu.
\]

The unique parent linearized Diff is

\[
\boxed{
\delta_\epsilon h_{\mu\nu}
=(R\epsilon)_{\mu\nu},
\qquad
\delta_\epsilon y_\mu=\epsilon_\mu.
}
\]

Status: `PROVED_HERE` / established compensator realization.

Then

\[
\boxed{H_{\mu\nu}:=h_{\mu\nu}-(Ry)_{\mu\nu}}
\]

is parent-gauge invariant.

Status: `PROVED_HERE`.

The two physical metric readouts may be written at first order as

\[
\boxed{h_+=h,\qquad h_-=h-2H=-h+2Ry.}
\]

Status: `PROVED_HERE`.

On a pure parent gauge tangent, both transform with the same sign.  On the horizontal physical subspace where the compensator is fixed to the reference section, the relative tangent is odd.

Status: prior/current `PROVED_HERE`.

---

## 2. Why a section condition is required

If the action depends on `y` only through the minus metric `h_-`, then the transformation

\[
\delta h=0,
\qquad
\delta y=\zeta
\]

induces

\[
\delta h_-=2R\zeta.
\]

Together with the corresponding minus-matter diffeomorphism this is an accidental relative symmetry.

Status: previous `PROVED_HERE`.

Hence a one-parent completion must break this relative shift while preserving the diagonal parent Diff.

Because `H` is diagonal-Diff invariant, a section condition can be imposed as

\[
\boxed{\chi_\mu(H)=0.}
\]

Status: minimal section-fixing class.

Under the relative shift,

\[
\delta_\zeta H=-R\zeta,
\]

so the linear FP operator is

\[
\boxed{\mathcal M:=D\chi\,R.}
\]

Status: `PROVED_HERE`.

To remove all four relative gauge directions on nonzero modes, `M` must be invertible on the declared spatial momentum patch.

---

## 3. Multiplier implementation

Consider

\[
\boxed{
S_{sec}
=\int d^4x\;\lambda^\mu\chi_\mu(H).
}
\]

Status: candidate class.

Variation in `lambda` imposes the section condition.

Variation in `y` gives

\[
\boxed{R^\dagger(D\chi)^\dagger\lambda=0}
\]

plus lower-order/coupling terms.

Status: `PROVED_HERE`.

In the desired spatially elliptic realization, `lambda` is not a propagating field: it is the adjoint multiplier solving an elliptic equation on each slice, exactly as in the already-proved zero-DOF localization theorem.

Status: target property.

The present pass asks whether manifest Lorentz covariance can preserve that property without extra normal data.

---

## 4. Classification of the minimal Lorentz-covariant gauge condition

At one derivative, a Lorentz vector linear in a symmetric tensor `H_mn` and built only from `eta` has the general parity-even form

\[
\boxed{
\chi_\mu(H)
=a\partial^\nu H_{\mu\nu}
+b\partial_\mu H,
\qquad
H:=\eta^{\rho\sigma}H_{\rho\sigma}.
}
\]

Status: `PROVED_HERE` by Lorentz tensor classification.

There is no independent parity-odd term with one derivative: contraction of a single Levi-Civita tensor with the symmetric pair of `H` vanishes or reduces to zero because no second independent vector/tensor is available.

Status: `PROVED_HERE`.

For

\[
(Ry)_{\mu\nu}=\partial_\mu y_\nu+\partial_\nu y_\mu,
\]

one has

\[
\partial^\nu(Ry)_{\mu\nu}
=\Box y_\mu+\partial_\mu(\partial\cdot y),
\]

and

\[
(Ry)=2\partial\cdot y.
\]

Hence

\[
\boxed{
(\mathcal M y)_\mu
=a\Box y_\mu+(a+2b)\partial_\mu(\partial\cdot y).
}
\]

Status: `PROVED_HERE`.

---

## 5. Spatial invertibility forces `a != 0`

Take a spatial Fourier covector

\[
k_\mu=(0,\mathbf p),
\qquad
\mathbf p\neq0.
\]

For a transverse spatial compensator polarization

\[
y_0=0,
\qquad
\mathbf p\cdot\mathbf y=0,
\]

the longitudinal term vanishes and

\[
\boxed{\mathcal M y=-a|\mathbf p|^2y}
\]

up to Fourier sign convention.

If

\[
a=0,
\]

both transverse spatial components lie in the kernel of `M`.

Therefore section fixing of all relative Diff directions on an open nonzero spatial momentum set requires

\[
\boxed{a\neq0.}
\]

Status: `PROVED_HERE`.

---

## 6. The same coefficient creates time derivatives

For a mode with no spatial dependence,

\[
k_\mu=(\omega,0,0,0),
\]

and a spatial polarization `y_i`, one has

\[
\partial\cdot y=0,
\]

so

\[
\boxed{(\mathcal M y)_i=-a\partial_0^2y_i.}
\]

Status: `PROVED_HERE`.

Thus the coefficient required to make the spatial operator elliptic necessarily produces second normal/time derivatives of the three spatial compensator components.

This is the direct Lorentz-covariance obstruction.

---

## 7. Kinetic Hessian of the multiplier sector

Retain only the time-derivative principal term for the three spatial components:

\[
L_{sec}\supset -a\lambda_i\partial_0^2y_i.
\]

Integrating by parts in time,

\[
\boxed{L_{kin}\supset a\dot\lambda_i\dot y_i.}
\]

Status: `PROVED_HERE` up to a boundary term.

Order the six velocities as

\[
(\dot y_i,\dot\lambda_i).
\]

Then the velocity Hessian is

\[
\boxed{
\mathbb H
=\begin{pmatrix}
0&aI_3\\
aI_3&0
\end{pmatrix}.
}
\]

For `a != 0`,

\[
\boxed{\det\mathbb H=(-a^2)^3\neq0,}
\]

and

\[
\boxed{\operatorname{rank}\mathbb H=6.}
\]

Status: `PROVED_HERE`.

Hence these six field components do not generate primary momentum constraints in the minimal second-order multiplier block.  They form three ordinary canonical cross-kinetic pairs.

Status: `PROVED_HERE`.

Diagonalizing with

\[
u_i=(y_i+\lambda_i)/\sqrt2,
\qquad
v_i=(y_i-\lambda_i)/\sqrt2,
\]

gives opposite kinetic signs.

Status: `PROVED_HERE` for the isolated quadratic block.

This is not by itself a theorem about the full coupled energy after constraints, but it proves that the section-fixing sector is no longer a zero-DOF elliptic auxiliary sector.

---

## 8. de Donder witness

Set

\[
a=1,
\qquad
b=-\frac12.
\]

Then

\[
\boxed{
\chi_\mu(H)
=\partial^\nu H_{\mu\nu}-\frac12\partial_\mu H
}
\]

and

\[
\boxed{
\mathcal M_\mu{}^\nu=\Box\delta_\mu{}^\nu.
}
\]

Status: `KNOWN_THEOREM` / direct computation.

The multiplier-compensator part contains

\[
-\lambda^\mu\Box y_\mu.
\]

After integration by parts,

\[
\boxed{
L_{sec}\supset\partial_\alpha\lambda^\mu\partial^\alpha y_\mu.
}
\]

Variation gives wave-type equations for both fields, schematically

\[
\Box y_\mu=\text{source},
\qquad
\Box\lambda_\mu=\text{source}.
\]

Therefore independent homogeneous wave data exist.

Status: `PROVED_HERE`.

This directly contradicts the desired property of the canonical spatial localizer, where fixed boundary/zero-mode prescription removes homogeneous auxiliary Cauchy data.

---

## 9. General finite-jet Lorentz symbol

At the flat point, any regular parity-even Lorentz-covariant vector endomorphism built from one Fourier covector `k_mu` and `eta_mn` has principal symbol

\[
\boxed{
\mathcal M_\mu{}^\nu(k)
=A(k^2)\delta_\mu{}^\nu+B(k^2)k_\mu k^\nu,
}
\]

where finite-jet locality makes `A,B` polynomials.

Status: `PROVED_HERE`.

For a purely spatial covector `k=(0,p)`, vectors transverse to `p` have eigenvalue

\[
A(|p|^2).
\]

Spatial elliptic invertibility on an open annulus therefore requires

\[
\boxed{A(|p|^2)\neq0}
\]

there.

Hence `A` is not the zero polynomial.

For a purely timelike covector `k=(omega,0)`, the three directions transverse to `k` have eigenvalue

\[
\boxed{A(-\omega^2).}
\]

A nonzero polynomial can vanish only on a discrete set unless it vanishes identically.  Thus for generic `omega`,

\[
\boxed{A(-\omega^2)\neq0.}
\]

Status: `PROVED_HERE`.

So normal/time derivatives are unavoidable in every regular finite-jet Lorentz-covariant operator that is genuinely elliptic/invertible on the transverse spatial relative-gauge block.

---

## 10. Higher derivative order does not restore zero DOF by itself

If `A(k^2)` has degree greater than one, the section equation contains higher powers of `partial_0`.

Without additional degeneracy or gauge symmetry, such a finite-order higher-derivative multiplier system carries additional initial data rather than fewer.

Status: `PROVED_HERE` as a local principal-data statement under the declared absence of extra gauge/degeneracy; standard Ostrogradsky language is not needed for the no-go.

Therefore increasing derivative order cannot turn the Lorentz-covariant section fixer into the desired instantaneous zero-DOF elliptic graph.

---

## 11. Extension to torsion-free Cartan/Holst symmetric block

At the common Minkowski point, after the standard Holst torsion/simplicity reduction, the physical symmetric coframe perturbation is equivalent to the metric perturbation plus internal Lorentz/Gauss gauge directions.

Status: `KNOWN_THEOREM` for the standard first-order reduction.

A coframe and flat Lorentz connection alone do not supply a nonzero Lorentz-natural timelike vector at that point.

Status: previous `PROVED_HERE`.

Hence after quotienting the antisymmetric internal-Lorentz block, the principal symbol of any regular finite-jet spacetime-covariant section fixer on the symmetric relative Diff block is still constrained by the classification of Section 9.

Therefore simply rewriting the multiplier with `e,omega` does not evade the no-go.

Status: `PROVED_HERE` in the declared flat/torsion-free principal-symbol class.

---

## 12. Precise no-go

Under assumptions:

1. one parent Diff/Lorentz;
2. local compensator `y` with `H=h-Ry`;
3. section fixing by a regular finite-jet Lorentz-covariant metric/coframe-only multiplier operator;
4. invertibility on an open nonzero spatial momentum patch;
5. no additional timelike/embedding structure;
6. no additional gauge symmetry or degeneracy in the multiplier-compensator sector;

one cannot have simultaneously:

\[
\boxed{\text{relative Diff removed}}
\]

and

\[
\boxed{\text{zero propagating auxiliary DOF}.}
\]

Status:

\[
\boxed{\texttt{REFUTED for this class}.}
\]

The obstruction is not merely that a covariant gauge looks hyperbolic.  Spatial invertibility itself forces the same nonzero Lorentz polynomial to act on timelike momenta, and the multiplier then acquires a nondegenerate cross kinetic block.

---

## 13. Minimal assumption that must change

At least one of the following assumptions must be relaxed:

- metric/coframe-only construction with no extra timelike structure;
- strict finite-jet 4D locality;
- zero propagating auxiliary DOF;
- one-parent physical gauge architecture.

The project currently preserves the last two.  Therefore the preferred escape is:

\[
\boxed{
\text{add a timelike/embedding structure that is itself pure gauge or topological, not physical.}
}
\]

Status: logical consequence / current architecture choice.

A physical khronon/aether is not accepted as a silent repair.

---

## 14. Topological observer seed

A minimal covariant carrier of a one-form normal candidate is the Abelian BF-type sector

\[
\boxed{
S_{BF}[u,B]=\int B\wedge du,
}
\]

with `u` a one-form and `B` a two-form.

Its uncoupled local gauge symmetries are

\[
\boxed{u\mapsto u+d\alpha,}
\]

and

\[
\boxed{B\mapsto B+d\Lambda.}
\]

Status: `KNOWN_THEOREM` / direct invariance of Abelian BF theory.

The uncoupled BF sector has no local propagating DOF.

Status: `KNOWN_THEOREM`.

If `u` is timelike on a patch, define

\[
n_\mu=\frac{u_\mu}{\sqrt{-u^2}},
\qquad
h_{\mu\nu}=g_{\mu\nu}+n_\mu n_\nu.
\]

Then a spatial elliptic FP operator can be written covariantly relative to `n`.

Status: `PROVED_HERE` kinematically.

This evades the metric-only symbol no-go because the principal symbol may depend separately on

\[
k_\perp^2=h^{\mu\nu}k_\mu k_\nu,
\]

rather than only on `k^2`.

Status: `PROVED_HERE`.

However coupling the section fixer nontrivially to `n(u)` generally breaks the independent `u -> u+d alpha` gauge if the other fields are held fixed.

Status: `PROVED_HERE` by the same projector variation mechanism as the bare clock pass.

Therefore the BF observer only survives if its shift is compensated by the same parent section/Stueckelberg transport.

Status: `CONJECTURE` as a completion route.

---

## 15. Next hard test

Construct the linearized coupled system

\[
S_{trial}
=S_{FP}[h]
+S_m^+[h,\psi_+]
+S_m^-[h-2H,\psi_-]
+S_{BF}[u,B]
+S_{sec}[H,u,\lambda]
\]

with a compensated observer transformation chosen so the `u`-projected section condition is gauge covariant.

Then perform the full Dirac count.

Required PASS conditions:

1. one physical parent Diff/Lorentz only;
2. no independent relative `Diff_-`;
3. BF/observer directions carry zero local physical DOF after coupling;
4. section-fixer auxiliaries remain second-class/elliptic rather than hyperbolic;
5. gauge `u=dt` reproduces the existing local canonical FP pair;
6. the physical readout tangent is still gauge-even / physical-odd;
7. no second TT pair and no scalar observer mode.

A failure of the observer shift to remain first-class, or a rank gain in the BF sector, will refute this minimal topological-normal escape.

---

## 16. Status ledger for this pass

### `PROVED_HERE`

- The general one-derivative Lorentz-covariant vector section condition is `a d^nu H_{mu nu}+b d_mu H` in the parity-even metric-only class.
- Spatial invertibility of `Dchi R` forces `a != 0`.
- The same `a` gives second time derivatives for the transverse compensator components.
- The multiplier-compensator kinetic Hessian has rank six on those three transverse pairs.
- de Donder gives the explicit `Box delta_mu^nu` witness and propagating homogeneous auxiliary waves.
- General finite-jet Lorentz-covariant spatial invertibility forces nontrivial timelike principal symbol on generic frequencies.
- The torsion-free flat Cartan/Holst symmetric block inherits the same obstruction absent an additional timelike structure.
- An explicit timelike one-form allows a spatial projector principal symbol depending on `k_perp^2` and thereby evades the metric-only Lorentz-symbol step.

### `REFUTED`

- A regular finite-jet Lorentz-covariant metric/coframe-only multiplier section fixer can remove the relative compensator Diff while remaining a zero-propagating-DOF auxiliary sector, under the declared no-extra-gauge assumptions.

### `KNOWN_THEOREM`

- de Donder linear FP operator has principal part `Box`.
- Abelian 4D BF theory `B wedge du` has the displayed gauge symmetries and no local propagating DOF.

### `CONJECTURE`

- A BF/topological observer one-form with compensated section transport can provide the required pure-gauge normal while keeping the coupled auxiliary sector zero-DOF.

### `OPEN`

- Full linear Dirac test of the coupled BF-observer section fixer.
- Nonlinear Cartan/Holst extension and observer Maurer--Cartan closure.
- Global/zero-mode/boundary sectors.
