# Variational reciprocity no-go for independent cross-source actions

Date: 2026-08-27

## 1. Source-faithful physical premise

Recent Janus presentations explicitly motivate the bimetric structure by requiring the positive species to follow geodesics of one metric and the negative species to follow geodesics of the other. At the same time, the field equations contain interaction/cross-source tensors.

Status: `SOURCE_JANUS` for the physical premise and published-type cross-source structure.

## 2. Variational reciprocity lemma

Consider an ordinary local action containing an interaction term

\[
S_\times[g_+,g_-,\psi_-].
\]

Define the cross metric source and cross matter Euler derivative

\[
X_+^{\mu\nu}:=\frac{2}{\sqrt{|g_+|}}\frac{\delta S_\times}{\delta g_{+\mu\nu}},
\qquad
E_\times:=\frac{\delta S_\times}{\delta\psi_-}.
\]

For a regular local variational problem, functional Hessians commute (up to the usual boundary/domain qualifications):

\[
\boxed{
\frac{\delta X_+}{\delta\psi_-}
\sim
\frac{\delta E_\times}{\delta g_+}
}
\]

with the density factors and index placements understood.

Therefore, if the cross source depends nontrivially on the local minus matter state,

\[
\frac{\delta X_+}{\delta\psi_-}\neq0,
\]

then the minus matter Euler equation necessarily acquires a dependence on `g_+` through `E_x`, unless the mixed Hessian is degenerate in a special way.

Status: `PROVED_HERE`.

In particular, demanding simultaneously

1. a nonzero local cross source in the `g_+` equation that depends on `psi_-`, and
2. an exactly unchanged minus matter Euler equation `E_-[g_-,psi_-]=0` for arbitrary configurations,

is impossible in a generic ordinary local action.

Status: `PROVED_HERE` under the stated regularity/nondegeneracy assumptions.

## 3. Exact two-KG benchmark

Take

\[
S_-[g_-,\phi_-]
=-\frac12\int\sqrt{|g_-|}
\left(g_-^{\mu\nu}\partial_\mu\phi_-\partial_\nu\phi_-+m^2\phi_-^2\right),
\]

and add the most direct cross copy on the plus metric,

\[
S_{\times,+}
=\alpha S_{KG}[g_+,\Phi^*\phi_-],
\]

where `Phi` may be fixed or reconstructed and reduces to the identity in an aligned local chart.

The plus metric variation produces the desired kind of nonzero cross stress,

\[
\frac{2}{\sqrt{|g_+|}}\frac{\delta S_{\times,+}}{\delta g_+}
=\alpha T_{KG}[g_+,\Phi^*\phi_-].
\]

But the minus scalar equation becomes

\[
\boxed{
E_{KG}[g_-,\phi_-]
+\alpha\,\Phi_*E_{KG}[g_+,\Phi^*\phi_-]
=0.
}
\]

Thus the field no longer propagates solely on its own metric.

For generic non-isometric `g_+` and `g_-`, choose a local solution of `E_KG[g_-,phi_-]=0` that is not a solution of the pulled `g_+` KG operator; then the extra term is nonzero. Exact own-metric KG propagation for arbitrary states therefore requires `alpha=0` or an operator redundancy such as `Phi^*g_+=g_-`.

The latter makes the two geometries locally isometric under the same pull-over and is insufficient for the nontrivial Janus two-readout relation.

Status: `PROVED_HERE` in the KG benchmark.

## 4. Constrained pull-over does not remove the reciprocity

Suppose `Phi` is not independent but fixed by second-class constraints

\[
P_\Phi\approx0,
\qquad
\chi_\Phi=\Phi-F[z]\approx0.
\]

After Dirac reduction,

\[
S_{\times,+}^{red}
=\alpha S_{KG}[g_+[z],F[z]^*\phi_-].
\]

The direct variation with respect to `phi_-` still contains the pulled `g_+` KG operator. The second-class graph removes independent pull-over Cauchy data, but it does not remove the variational cross-force on matter.

Status: `PROVED_HERE`.

Therefore the proposal

> constrained pull-over + ordinary cross matter action gives a nonzero cross gravitational source while leaving each matter sector exactly on its own metric equations

is `REFUTED` in this minimal class.

## 5. EOM-redundant interaction terms do not generate an on-shell universal cross stress

A weaker possibility is to demand that the cross matter Euler derivative be proportional to the own matter equation,

\[
E_\times=M E_-.
\]

Then the cross interaction is dynamically redundant on the own-matter shell (locally equivalent to an equation-of-motion term/field redefinition under standard assumptions). If its dependence on `g_+` enters only through the multiplier/operator multiplying `E_-`, its `g_+` variation is also proportional to `E_-` and therefore vanishes on the own-matter shell.

Hence an EOM-redundant cross term cannot provide the desired nonzero universal on-shell source `T_-` in the other metric equation.

Status: `PROVED_HERE` for the stated EOM-exact class.

This does not exclude exotic topological/nonlocal constructions; it excludes the ordinary local EOM-redundant escape.

## 6. Why the one-parent readout architecture avoids the no-go

Use instead

\[
\boxed{
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
}
\]

There is no cross matter action. Variation with respect to each matter field gives only its own metric equation:

\[
\frac{\delta S}{\delta\psi_+}=E_+[g_+[z],\psi_+]=0,
\qquad
\frac{\delta S}{\delta\psi_-}=E_-[g_-[z],\psi_-]=0.
\]

But variation with respect to the single parent gravitational state gives

\[
\boxed{
\frac{\delta S}{\delta z}
=\frac{\delta S_G}{\delta z}
+(Dg_+)^\dagger\Pi_+
+(Dg_-)^\dagger\Pi_-.
}
\]

Thus the other matter sector influences the same parent gravity through the readout Jacobian without appearing as a direct force in the opposite matter Euler equation.

Status: `PROVED_HERE`.

This is a structural advantage of the one-phase-space readout architecture, not a proof that its scalar constraint closes.

## 7. Consequence for the interpretation of published interaction tensors

If one insists simultaneously on:

- two independent matter sectors following only their respective physical metrics;
- ordinary variational dynamics;
- no independent image/pull-over matter DOF;
- nonzero cross gravitational influence,

then the published-type interaction tensors should not be modeled as arbitrary independent direct matter couplings between two independent metric sectors. The clean candidate interpretation is that they are effective projections of the chain-rule response of the two matter actions onto a single parent gravitational variation/readout graph.

Status: `CONJECTURE` as an interpretation/completion of Janus.

The source papers themselves do not establish this parent-action interpretation.

## 8. Updated trilemma

For an interaction tensor carrying information about the opposite matter sector:

1. **Independent local cross action:** variational reciprocity generically modifies the opposite matter equation (`REFUTED` if exact own-metric propagation is required).
2. **Independent pull-over/image field:** adds image/matter Cauchy data, as shown in the previous pass (`REFUTED` under the no-new-DOF requirement).
3. **One parent gravitational state with two matter-only own-readout actions:** preserves own-sector matter equations and produces cross gravitational sourcing by chain rule; scalar/HDA closure remains to be proved.

Status: `PROVED_HERE` for the logical separation under the stated assumptions; option 3 remains the preferred `CONJECTURE` for the full completion.

## 9. Next falsifier

Return to the one-parent action and stop trying to derive physical cross sources from an independent pull-over matter Lagrangian. The next decisive calculation is the reduced scalar bracket for the simplest source-faithful two-readout Cauchy graph, including the already-derived normal/frame pull-over only as gauge/descriptor transport:

\[
\{H_{BJ}[N],H_{BJ}[M]\}
\stackrel{?}{=}
D_{BJ}[\beta]+G_{BJ}[\Lambda].
\]

A nonconstraint residue is the classical no-go.
