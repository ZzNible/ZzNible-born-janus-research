# ADM/Holst boundary Poincare Kerr charge PASS

**Date:** 2026-09-10

## Executive result

The local bulk `O_2` theorem does not include the asymptotic charge modes carried by Kerr.  The correct next test is therefore the differentiable total Hamiltonian generator

\[
\boxed{
\mathcal H[\xi]
=\mathcal C_{\rm bulk}[\xi]+Q_\infty[\xi]
}
\]

on a standard asymptotically-flat Regge--Teitelboim (RT) Poincare phase space.

This pass closes the **stationary centered Kerr / Poincare boundary sector** under the standard torsion-free, zero-NUT, fixed-asymptotic-frame assumptions.

The main result is:

\[
\boxed{
\text{no new mixed mass--spin boundary anomaly appears in }E_{ADM}\text{ or }J_{ADM}.
}
\]

The subleading mass--spin corrections fall too quickly to change the ADM surface charges.  In first-order Holst variables the asymptotic Poincare charges agree with the ADM charges under the same standard asymptotic assumptions, so the Immirzi/Holst term does not reopen this sector.

Combined with the exact Kerr sheet benchmark

\[
(M,a)\mapsto(-M,-a),
\qquad
J=Ma\mapsto +J,
\]

this gives

\[
\boxed{
E_-=-E_+,
\qquad
J_- = +J_+
}
\]

for the stationary Kerr family, exactly matching the JSG grading.

Status: `PROVED_HERE` for the sheet/Kerr charge relation using standard Kerr charges; JSG target itself `SOURCE_JANUS`.

Moreover, if the oriented minus boundary charge readout on the one parent phase space is

\[
\boxed{
Q^-_\xi=Q^+_{\alpha\xi},
\qquad
\alpha(P_\mu)=-P_\mu,
\qquad
\alpha(J_{\mu\nu})=+J_{\mu\nu},
}
\]

then the Poincare charge algebra is preserved exactly:

\[
\boxed{
\{Q^-_\xi,Q^-_\eta\}
=Q^-_{[\xi,\eta]}.
}
\]

Status: `PROVED_HERE` from the parent Poincare algebra and the fact that `alpha` is a Lie-algebra automorphism.

This is a statement about the **oriented charge readout on one parent phase space**.  It is not yet a proof that for every generic nonstationary asymptotically-flat state the metric-derived charges of `g_-[z]` coincide with `Q^+_{alpha xi}`.  That global identification remains `CONJECTURE` outside the sectors already tested.

The stationary RT-Poincare boundary sector therefore passes.  The boundary frontier moves to:

\[
\boxed{
\text{radiative BMS/Wald--Zoupas flux + soft/corner modes + possible NUT/torsion sectors.}
}
\]

The first genuinely new local bulk order remains `O_3`.

---

## 1. Primary references used for the boundary framework

### Regge--Teitelboim

T. Regge and C. Teitelboim, *Role of surface integrals in the Hamiltonian formulation of general relativity*, Annals of Physics **88** (1974) 286--318, DOI `10.1016/0003-4916(74)90404-7`.

They establish that for asymptotically flat gravity the differentiable Hamiltonian contains nonzero surface terms and that asymptotic Poincare transformations generate energy, momentum and angular-momentum charges.

Status: `KNOWN_THEOREM`.

### Holst asymptotics

A. Corichi and E. Wilson-Ewing, *Surface terms, Asymptotics and Thermodynamics of the Holst Action*, Class. Quantum Grav. **27** (2010) 205015, arXiv:`1005.3298`.

They show, under their asymptotically-flat conditions, that the Holst contribution to the asymptotic symplectic structure vanishes and the asymptotic Poincare charges agree with the Palatini/ADM expressions.

Status: `KNOWN_THEOREM`.

A. Corichi and J. D. Reyes, *The gravitational Hamiltonian, first order action, Poincare charges and surface terms*, Class. Quantum Grav. **32** (2015), arXiv:`1505.01518`.

They derive a well-defined asymptotically-flat Hamiltonian formulation from the first-order Holst action and exhibit the Poincare generators in real Ashtekar--Barbero variables, agreeing on shell with ADM charges.

Status: `KNOWN_THEOREM`.

These references do **not** contain the Born--Janus construction below.  They are only the standard boundary framework.

---

## 2. Scope and the `Ma` versus `M J` notation issue

There are two perturbative descriptions that must not be conflated.

On the exact Kerr family,

\[
J=Ma.
\]

Therefore the leading spin/current-dipole metric term is `O(Ma)` in the exact Kerr coordinates `(M,a)`.

But `(M,a)` is singular as a regular charge chart at the Minkowski point for fixed independent `J`, because `a=J/M`.  On the full asymptotically-flat canonical phase space it is cleaner to use independent charge/tangent labels `(M,J)`.

Then:

- `J` denotes the **leading spin charge direction** itself;
- `M J` denotes the next nonlinear mass-times-spin correction to fields around a regular full phase-space chart.

Status: `PROVED_HERE` as perturbative bookkeeping, consistent with the previous Kerr tangent-scope correction.

Thus the phrase “mixed `M J` boundary term” below means a subleading nonlinear correction in an independent `(M,J)` chart; it is **not** another name for the leading exact-Kerr `Ma=J` spin field.

---

## 3. Standard asymptotic data

On an asymptotically Cartesian slice use

\[
q_{ij}=\delta_{ij}+h_{ij},
\qquad
h_{ij}=O(r^{-1}),
\qquad
\partial_kh_{ij}=O(r^{-2}),
\]

and

\[
\pi^{ij}=O(r^{-2}).
\]

Status: `KNOWN_THEOREM` / standard ADM asymptotic falloff.

Under the RT parity conditions, the leading `1/r` coefficient of `h` and the leading `1/r^2` coefficient of `pi` have the standard parities needed to make the Poincare generators finite and differentiable.

Status: `KNOWN_THEOREM`.

For centered stationary Kerr, the charge-carrying pieces have the more specific asymptotics

\[
\boxed{h_M=O(M/r),}
\]

\[
\boxed{\beta_J=O(J/r^2),}
\]

\[
\boxed{K_J=O(J/r^3),\qquad \pi_J=O(J/r^3).}
\]

Status: previous/current `PROVED_HERE` from the weak Kerr/Lense--Thirring benchmark, with standard asymptotic Kerr behavior as `KNOWN_THEOREM`.

A nonlinear mass dressing of the leading spin field gives schematically

\[
\boxed{\delta\pi_{MJ}=O(MJ/r^4)}
\]

because multiplication by the `M/r` Coulomb perturbation or one additional mass connection coefficient lowers the spin falloff by one power of `r`.

Status: `PROVED_HERE` at the asymptotic power-counting level for the local products entering the stationary Kerr expansion; no coefficient value is claimed.

Similarly, a spatial metric cross correction produced by the spin field is at least subleading to the mass `1/r` coefficient.  In Kerr--Schild coordinates the leading spatial current term is `O(J/r^2)` and was previously shown to be locally a common spatial-Diff term in the exterior; mass dressing is still faster-falling.

Status: previous/current `PROVED_HERE` for the displayed leading Kerr--Schild term and its falloff; global gauge equivalence is not claimed.

---

## 4. ADM energy only sees the `1/r` metric coefficient

The ADM energy is

\[
\boxed{
E_{ADM}
=\frac{1}{16\pi G}
\lim_{r\to\infty}
\oint_{S_r}
(\partial_jh_{ij}-\partial_ih_{jj})n^i\,dS.
}
\]

Status: `KNOWN_THEOREM`.

If a correction obeys

\[
\delta h_{ij}=O(r^{-1-\epsilon}),
\qquad \epsilon>0,
\]

then

\[
\partial\delta h=O(r^{-2-\epsilon}),
\]

and since `dS=O(r^2)`, its energy contribution is

\[
\delta E=O(r^{-\epsilon})\to0.
\]

Therefore

\[
\boxed{
\text{all }O(r^{-2})\text{ or faster spatial Kerr spin/mass--spin terms are invisible to }E_{ADM}.
}
\]

Status: `PROVED_HERE` by direct falloff counting.

In particular the leading `J/r^2` spatial Kerr--Schild common term cannot alter the ADM mass, nor can a faster `M J` correction.

Status: `PROVED_HERE`.

Hence on the exact Kerr family the boundary energy is exactly the Kerr mass parameter,

\[
E_{ADM}=M.
\]

Status: `KNOWN_THEOREM`.

Under the Janus/Kerr sheet map `M->-M`,

\[
\boxed{E_-=-E_+.}
\]

Status: `PROVED_HERE` from the exact parameter map plus the standard Kerr charge theorem.

---

## 5. ADM angular momentum sees the `1/r^3` spin momentum coefficient

For an asymptotic rotation `phi_a^i=(a\times x)^i`, the ADM angular momentum is

\[
\boxed{
J[\mathbf a]
=\frac{1}{8\pi G}
\lim_{r\to\infty}
\oint_{S_r}
\pi_{ij}\,\phi_{\mathbf a}^i n^j\,dS
}
\]

up to the conventional density/index placement used in the ADM representative.

Status: `KNOWN_THEOREM`.

Since

\[
\phi_{\mathbf a}=O(r),
\qquad dS=O(r^2),
\]

a term

\[
\delta\pi=O(r^{-3-\epsilon})
\]

contributes

\[
\delta J=O(r^{-\epsilon})\to0.
\]

Thus the `J/r^3` term is exactly at the finite angular-momentum threshold, while a mass-dressed term

\[
\delta\pi_{MJ}=O(MJ/r^4)
\]

gives

\[
\boxed{
\delta J_{MJ}=O(MJ/r)\to0.
}
\]

Status: `PROVED_HERE`.

Corrections to the sphere normal, area element, index lowering, or asymptotic rotation vector generated by the `M/r` metric perturbation multiply the leading `J/r^3` momentum by one additional factor `M/r`; they therefore also contribute only `O(MJ/r)` and vanish.

Status: `PROVED_HERE`.

Hence no separate finite `M J` surface charge is generated by nonlinear dressing of the leading spin coefficient.

\[
\boxed{
J_{ADM}=J+o(1)
}
\]

with the exact Kerr theorem giving simply `J_ADM=J`.

Status: `KNOWN_THEOREM` for exact Kerr; falloff isolation `PROVED_HERE`.

Under

\[
(M,a)\mapsto(-M,-a),
\]

\[
J=Ma\mapsto(-M)(-a)=J.
\]

Therefore

\[
\boxed{J_- = +J_+.}
\]

Status: `PROVED_HERE`.

This is the stationary metric-derived realization of the JSG even Lorentz/angular-momentum grading.

---

## 6. Linear momentum and boost in the centered stationary benchmark

For centered stationary Kerr in its rest frame,

\[
\boxed{P_i=0,\qquad K_i=0}
\]

for the standard choice of origin/center-of-mass frame.

Status: `KNOWN_THEOREM` / standard asymptotic Kerr frame choice.

The leading spin momentum `pi_J=O(r^-3)` is one power too small to contribute to the ADM **linear** momentum surface integral, which has no factor `phi~r`:

\[
P_i\sim\oint \pi_{ij}n^j dS.
\]

Hence

\[
P_i^{spin}=O(J/r)\to0.
\]

Status: `PROVED_HERE`.

The boost/center-of-mass sector is more delicate because finite center-of-mass charges can depend on subleading metric coefficients and RT parity.  We do not use it as an independent metric-derived nonlinear test here.  For the centered Kerr benchmark it is zero by the chosen asymptotic center.

Status: scope control `PROVED_HERE`; generic nonlinear boost readout remains `OPEN`.

---

## 7. Differentiable total generator and Poincare algebra

Under the standard RT asymptotic conditions, the differentiable gravitational generator has the form

\[
\boxed{
\mathcal H^+[\xi]
=\int_\Sigma(NC+N^iC_i)+Q^+_\infty[\xi].
}
\]

Its asymptotic Poincare generators satisfy the Poincare algebra under the canonical bracket, with the standard RT sector carrying no nontrivial central extension.

Status: `KNOWN_THEOREM` in the Regge--Teitelboim asymptotically-flat Poincare phase space.

Write

\[
\boxed{
\{Q^+_\xi,Q^+_\eta\}=Q^+_{[\xi,\eta]}
}
\]

on the reduced/on-shell charge algebra.

Status: `KNOWN_THEOREM`.

Now define the oriented minus readout on the same parent phase space by

\[
\boxed{Q^-_\xi:=Q^+_{\alpha\xi}}
\]

with

\[
\alpha(P_\mu)=-P_\mu,
\qquad
\alpha(J_{\mu\nu})=J_{\mu\nu}.
\]

Status: our one-parent oriented charge construction `PROVED_HERE` in the previously established linear/asymptotic implementation; target grading `SOURCE_JANUS`.

The map `alpha` is a Poincare Lie-algebra automorphism:

\[
\boxed{[\alpha\xi,\alpha\eta]=\alpha[\xi,\eta].}
\]

Status: `PROVED_HERE` by direct inspection of the Poincare brackets.

Therefore

\[
\begin{aligned}
\{Q^-_\xi,Q^-_\eta\}
&=\{Q^+_{\alpha\xi},Q^+_{\alpha\eta}\}\\
&=Q^+_{[\alpha\xi,\alpha\eta]}\\
&=Q^+_{\alpha[\xi,\eta]}\\
&=Q^-_{[\xi,\eta]}.
\end{aligned}
\]

Thus

\[
\boxed{
\{Q^-_\xi,Q^-_\eta\}=Q^-_{[\xi,\eta]}.
}
\]

Status: `PROVED_HERE`.

No new central/mixed anomaly can be produced merely by the JSG grading on the finite Poincare charge algebra.

Status: `PROVED_HERE` in the standard RT Poincare sector.

This does **not** establish the same statement for BMS, where the project already knows that hard, soft and Coulomb sectors do not admit one naive uniform grading.

---

## 8. Exact Kerr metric charges versus abstract oriented readout

There are two logically distinct statements.

### A. Exact Kerr benchmark

The standard Kerr spacetime has

\[
E_{ADM}=M,
\qquad
J_{ADM}=Ma.
\]

Status: `KNOWN_THEOREM`.

The exact sheet parameter map

\[
(M,a)\mapsto(-M,-a)
\]

therefore gives

\[
\boxed{(E,J)_- =(-E,+J)_+.}
\]

Status: `PROVED_HERE`.

So the metric-derived stationary charges agree exactly with the desired Janus/JSG grading on this family.

### B. Generic one-parent asymptotic phase space

The stronger identity

\[
\boxed{
Q^{metric,-}_\xi[g_-[z]]
\stackrel{?}{=}
Q^{parent,+}_{\alpha\xi}[z]
}
\]

for every asymptotically-flat state `z` has only been proved at the linear ADM level and on specific stationary benchmark families.

Status: `CONJECTURE` globally/nonlinearly.

This distinction prevents us from promoting a successful Kerr family regression into an all-state boundary theorem.

---

## 9. Holst boundary sector does not alter the standard Poincare charges

The project uses the torsion-reduced Holst/Ashtekar--Barbero pair

\[
A=\Gamma[E]+\gamma K.
\]

The bulk transformation `K->-K` differs from `A->2Gamma-A` by the spin-connection term whose symplectic contribution is a boundary variation.

The primary asymptotic analyses cited above show that, for standard torsion-free asymptotically-flat boundary conditions, the Holst term contributes no new asymptotic symplectic structure and the resulting Poincare charges coincide with ADM.

Status: `KNOWN_THEOREM` under those boundary assumptions.

Therefore the energy/spin falloff result proved in Sections 4--5 is unchanged in the Holst representation:

\[
\boxed{E_H=E_{ADM},\qquad J_H=J_{ADM}.}
\]

Status: `KNOWN_THEOREM` in the stated asymptotic sector.

Consequently the leading Kerr charge grading remains

\[
\boxed{E_-=-E_+,\qquad J_-=+J_+}
\]

without an Immirzi-dependent correction.

Status: `PROVED_HERE` by combining the standard Holst--ADM charge equivalence with the exact Kerr sheet map.

This statement is deliberately restricted to the ordinary torsion-free, zero-NUT asymptotically-flat Poincare sector with fixed asymptotic frame.  Nontrivial dual/NUT charges, torsion, internal-boundary corners and more general asymptotic structures are not covered.

---

## 10. Compatibility auxiliary at infinity

The curvature-free compatibility sector satisfies on the final regular graph

\[
B=0,
\qquad
T_-=0,
\qquad
\iota^*\Omega_{comp}=0.
\]

Status: previous `PROVED_HERE` locally.

If the auxiliary fields obey boundary conditions compatible with `B->0` sufficiently fast and no independent boundary kinetic/corner term is assigned to `varpi_-`, then this sector contributes no additional Poincare surface charge.

Status: `PROVED_HERE` conditionally on the stated asymptotic auxiliary boundary condition.

A boundary condition that leaves an independent `B,varpi_-` edge mode would change the theory and must be counted explicitly rather than silently called zero-DOF.

Status: `PROVED_HERE` as scope/DOF discipline.

Hence the current minimal completion chooses the no-edge-mode compatibility boundary condition in the standard Poincare sector.

Status: `CONJECTURE` as the global completion boundary prescription; locally consistent with the previous Dirac reduction.

---

## 11. No stationary mixed boundary anomaly

Collecting the results:

- the ADM energy only sees the `1/r` metric coefficient;
- the centered Kerr angular momentum only sees the `1/r^3` spin momentum coefficient after RT parity removes the potentially divergent lower-order pieces;
- `J/r^2` spatial spin terms do not affect `E`;
- `M J/r^4` momentum corrections do not affect `J`;
- corrections to normal/area/index lowering contribute at the same vanishing `M J/r` order;
- Holst gives the same Poincare charges in the standard torsion-free asymptotic sector;
- the finite Poincare charge algebra is preserved by the automorphism `alpha`.

Therefore

\[
\boxed{
\mathfrak R^{stationary}_{\partial,MJ}=0
}
\]

for the **energy/angular-momentum Poincare boundary channel of centered stationary Kerr**, with the stated RT/Holst boundary conditions.

Status: `PROVED_HERE`.

This is not a calculation of a new bulk field equation.  It is an asymptotic charge/closure statement.

---

## 12. What this refutes

### `REFUTED`

1. The stationary centered Kerr Poincare boundary sector necessarily produces a finite new `M J` correction to ADM energy or angular momentum.
2. The leading JSG-even Kerr spin requires a momentum-dependent spatial metric readout merely to repair the ADM boundary charge.
3. Passing from ADM to the standard torsion-free asymptotically-flat Holst formulation necessarily creates an Immirzi-dependent Kerr Poincare charge mismatch.
4. The JSG grading `P odd / J even` by itself breaks the finite Poincare charge algebra on the one-parent phase space.

Each refutation is restricted to the classes and boundary assumptions explicitly stated above.

---

## 13. Status ledger

### `PROVED_HERE`

1. Any `O(r^-2)` or faster spatial metric correction gives zero ADM energy contribution.
2. Any `O(r^-4)` or faster stationary spin momentum correction gives zero ADM angular-momentum contribution.
3. The `M/r` dressing of the `J/r^3` spin momentum therefore cannot create an independent finite `M J` angular-momentum term.
4. Exact Kerr plus `(M,a)->(-M,-a)` gives `(E,J)->(-E,+J)`.
5. `alpha(P)=-P, alpha(J)=+J` is a Poincare algebra automorphism.
6. If `Q^-_xi=Q^+_{alpha xi}`, the minus oriented charge readouts satisfy the same Poincare algebra exactly.
7. Combining standard Holst--ADM asymptotic charge equivalence with the exact Kerr map preserves the same `(-E,+J)` result.
8. Under the no-edge-mode auxiliary boundary condition, the curvature-free compatibility sector adds no Poincare charge.
9. The centered stationary energy/angular-momentum boundary mixed channel has no new finite anomaly.

### `KNOWN_THEOREM`

1. Regge--Teitelboim differentiable asymptotic generators and Poincare surface charges.
2. Standard ADM energy, momentum, angular momentum and Kerr values `E=M`, `J=Ma`.
3. Under the cited standard asymptotically-flat Holst conditions, the asymptotic symplectic structure/Poincare charges agree with Palatini/ADM.

### `SOURCE_JANUS`

1. JSG target grading `P^mu` odd under PT and `J^{mu nu}` even.

### `REFUTED`

1. A finite stationary centered `M J` correction to `E_ADM` or `J_ADM` is forced by the nonlinear Kerr field.
2. A bulk `q(Q,P)` readout is forced by stationary Poincare charge matching.
3. Standard Holst asymptotics force an Immirzi-dependent obstruction in this channel.
4. The JSG finite Poincare grading itself violates the one-parent charge algebra.

### `CONJECTURE`

1. The metric-derived minus charge functional equals `Q^+_{alpha xi}` on a generic nonlinear asymptotically-flat one-parent state.
2. The no-edge-mode compatibility boundary condition is globally natural on the full source--target completion.
3. The same clean grading extends through radiative flux balance after the hard/soft/corner split is treated correctly.

### `OPEN`

1. Generic nonlinear boost/center-of-mass readout.
2. BMS/Wald--Zoupas radiative charges and fluxes.
3. Soft/supertranslation/corner sector, already known not to admit a naive uniform hard grading.
4. NUT/dual/torsion sectors where first-order/Holst boundary terms may behave differently.
5. Global source--target embedding at spatial/null infinity.
6. Local bulk `O_3` HDA closure.

---

## 14. Updated frontier

The sequence of local and stationary boundary tests now says:

\[
\boxed{
\begin{array}{ll}
\text{local bulk through }O_2 & \text{PASS in the declared reference-leaf class},\\
\text{mixed mass--spin compatibility rank} & \text{PASS},\\
\text{leading Kerr spin ADM/Holst} & \text{PASS},\\
\text{stationary centered Poincare boundary }(E,J) & \text{PASS}.
\end{array}}
\]

The next two genuinely new fronts are therefore:

\[
\boxed{
\text{A. radiative BMS/Wald--Zoupas + soft/corner grading}
}
\]

and

\[
\boxed{
\text{B. local bulk }O_3\text{ scalar/HDA closure}.
}
\]

Because the project already found that the BMS hard and soft blocks cannot carry one naive uniform symplectic/grading character, route A is likely to be the sharper falsifier of the global Janus/JSG interpretation.  Route B is the sharper falsifier of the local nonlinear one-parent dynamics.
