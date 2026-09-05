# 2024 interaction tensors: Bianchi underdetermination, Helmholtz gap and matter-minimality no-go

**Date:** 2026-09-05

## Executive result

This note tests the interaction sector of the 2024 EPJC Janus action directly.

The published action is

\[
A=\int \sqrt{|g|}\left(\frac{R}{2\chi}+S+\mathcal S\right)d^4x
+\int \sqrt{|\bar g|}\left(\frac{\kappa\bar R}{2\bar\chi}+\bar S+\bar{\mathcal S}\right)d^4x,
\tag{1}
\]

with independently varied metrics `g` and `bar g`. The tensors `mathcal T` and `bar mathcal T` are defined as metric variational derivatives of `mathcal S` and `bar mathcal S`. The paper later states that outside the Newtonian approximation the exact form of the missing interaction tensor is not required because it would be determined by the Bianchi/zero-divergence condition.

The main results are:

1. **Bianchi does not determine an interaction tensor uniquely.** A symmetric rank-2 tensor has 10 local components while one covariant-divergence equation gives 4 differential conditions. On Minkowski, at fixed nonzero Fourier momentum, `k_mu X^{mu nu}=0` leaves a 6-dimensional linear kernel. In FLRW perfect-fluid form, conservation gives only

   \[
   \dot\rho_X+3H(\rho_X+p_X)=0,
   \]

   one equation for two functions. Therefore the statement that zero divergence *precisely determines* the full interaction tensor is `REFUTED` as a uniqueness claim.

2. **Zero divergence is not sufficient for variational origin.** If a prescribed tensor is to come from a local action, its metric Euler one-form must satisfy the Helmholtz/inverse-variational conditions. At linearized level the Frechet derivative of the Euler expression must be formally self-adjoint. Bianchi is a Noether identity associated with Diff invariance; it is necessary for a Diff-invariant metric action, but not sufficient for Helmholtz integrability.

3. **Direct cross-matter interaction conflicts with exact own-sheet minimality.** If `mathcal S` depends on the opposite-sector dynamical matter fields strongly enough to generate their stress tensor in the `g` equation, varying the same term with respect to those matter fields generically changes their equations of motion. Requiring exact source-rich own-sheet minimal equations forces the total interaction Euler derivative with respect to each matter field to vanish identically (or be boundary/Noether/EOM-trivial). Such a variationally trivial dependence cannot generically generate an arbitrary source-visible opposite-sector stress tensor on shell.

4. **External-source escape is not a closed variational theory.** If the opposite-sector stress variables are instead treated as external/non-varied data inside `mathcal S`, the metric equation can be prescribed without changing the matter equation, but the source dynamics and its conservation are then not derived from the same action. This is a different closure assumption.

5. **The `kappa=-1` two-EH kinetic problem survives any derivative-free interaction.** The 2024 paper chooses `kappa=-1` to obtain the desired Newtonian interaction laws. If `mathcal S,bar mathcal S` contain no metric-velocity terms capable of changing the tensor kinetic Hessian, the quadratic TT kinetic matrix remains block diagonal with opposite signs. A potential/algebraic interaction cannot remove this negative kinetic TT direction. To eliminate it, the interaction sector must introduce an explicit degenerate derivative structure or an additional gauge/constraint mechanism, which would modify the principal dynamics and must be exhibited.

Thus the latest published action still lacks three pieces required for a complete nonlinear variational theory:

\[
\boxed{\text{interaction uniqueness + Helmholtz integrability + full constrained DOF closure}.}
\]

This is not a refutation of every possible completion of the 2024 action. It is a precise no-go against using **Bianchi alone** to supply the missing interaction tensor, and against a generic direct local cross-matter action that simultaneously preserves exact independent matter minimality.

---

## 1. Primary-source facts

The 2024 EPJC paper writes the two-layer action (its Eq. 80)

\[
A=\int \sqrt{|g|}\left(\frac{R}{2\chi}+S+\mathcal S\right)d^4x
+\int \sqrt{|\bar g|}\left(\frac{\kappa\bar R}{2\bar\chi}+\bar S+\bar{\mathcal S}\right)d^4x.
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

It says `S,bar S` generate the ordinary source terms and `mathcal S,bar mathcal S` generate the interaction tensors.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

It then varies `g` and `bar g` independently and defines

\[
\mathcal T_{\mu\nu}
=-\frac{2}{\sqrt{|\bar g|}}
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta g^{\mu\nu}},
\]

\[
\bar{\mathcal T}_{\mu\nu}
=-\frac{2}{\sqrt{|g|}}
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta \bar g^{\mu\nu}}.
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The resulting displayed equations are

\[
G_{\mu\nu}[g]
=\chi\left(T_{\mu\nu}+\sqrt{\frac{|\bar g|}{|g|}}\mathcal T_{\mu\nu}\right),
\]

\[
G_{\mu\nu}[\bar g]
=\kappa\bar\chi\left(\bar T_{\mu\nu}+\sqrt{\frac{|g|}{|\bar g|}}\bar{\mathcal T}_{\mu\nu}\right).
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The paper chooses

\[
\boxed{\kappa=-1}
\]

to obtain the desired Newtonian interaction laws.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

In its section beyond the Newtonian approximation, the paper states that the missing interaction tensor need not be provided explicitly because its form would be imposed/determined by the Bianchi or zero-divergence condition.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

---

## 2. Bianchi underdetermination theorem

Let `X_{mu nu}` be an unknown symmetric interaction tensor on a fixed 4-dimensional metric background.

The condition

\[
\boxed{\nabla_\mu X^{\mu\nu}=J^\nu}
\tag{2}
\]

provides four differential equations.

A symmetric rank-2 tensor has ten independent components.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Equation (2) therefore cannot, by itself, be expected to determine all ten local tensor components.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This component count is only heuristic, so we now give explicit kernel witnesses.

---

## 3. Flat-space kernel witness

On Minkowski background, Fourier transform a symmetric tensor `X^{mu nu}`. Conservation is

\[
\boxed{k_\mu X^{\mu\nu}(k)=0.}
\tag{3}
\]

For fixed generic nonzero `k`, this is four independent linear constraints on the ten-dimensional vector space `Sym^2(R^4)`.

Hence

\[
\boxed{\dim\ker(k\cdot)=6}
\tag{4}
\]

for generic `k`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Explicitly, take a wavevector in the `t-z` plane and a tensor with only

\[
X_{xx}=f(t,z),\qquad X_{yy}=-f(t,z),
\]

all other components zero. Then

\[
\partial_\mu X^{\mu\nu}=0
\]

for arbitrary smooth `f(t,z)`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore if `X_0` is one tensor satisfying a required divergence equation, so is

\[
\boxed{X_0+X_{TT}}
\]

for an infinite family of nonzero transverse additions.

Thus:

\[
\boxed{\texttt{REFUTED: the divergence condition uniquely determines the full interaction tensor.}}
\]

---

## 4. FLRW kernel witness

For an isotropic interaction tensor in one metric sector, write in mixed form

\[
X^\mu{}_\nu=\mathrm{diag}(\rho_X,-p_X,-p_X,-p_X).
\]

Covariant conservation gives the single continuity equation

\[
\boxed{\dot\rho_X+3H(\rho_X+p_X)=0.}
\tag{5}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Equation (5) is one equation for the two functions `rho_X(t),p_X(t)`.

One may freely choose one of them (or an equation of state) and integrate for the other.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore even after imposing the same homogeneity/isotropy used in the Janus cosmological sector, Bianchi does not uniquely determine the interaction tensor.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 5. Bianchi versus Helmholtz

Suppose a proposed interaction tensor is claimed to come from a local metric functional

\[
I[g]=\int L(g,\partial g,\ldots)d^4x.
\]

Define its Euler expression

\[
A_{\mu\nu}(x)=\frac{\delta I}{\delta g^{\mu\nu}(x)}.
\]

Because second variations commute after the appropriate integrations by parts, the Frechet derivative of an Euler-Lagrange expression is formally self-adjoint:

\[
\boxed{D A = (D A)^\dagger}
\tag{6}
\]

modulo boundary/gauge degeneracies.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}
\]

(Helmholtz condition / inverse problem of the calculus of variations).

For a Diff-invariant metric action, Noether's second theorem additionally gives the covariant-divergence identity associated with diffeomorphism invariance.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

But the conditions are logically different:

\[
\boxed{
\text{Helmholtz self-adjointness} \not\Leftarrow \text{Bianchi divergence alone}.
}
\tag{7}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM / PROVED_HERE application}}.
\]

Thus a divergence-free interaction tensor is not automatically the variational derivative of `mathcal S` or `bar mathcal S`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 6. Linearized integrability test

On any proposed background, let the desired interaction Euler expression linearize as

\[
\delta A=K\,h.
\]

A necessary condition for a real ordinary local quadratic action is

\[
\boxed{K=K^\dagger.}
\tag{8}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Therefore an explicit future completion of the 2024 interaction tensor can be falsified immediately by computing its linear response kernel and checking formal self-adjointness before attempting a full Lagrangian reconstruction.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is a stronger and more operational requirement than checking only

\[
\nabla_\mu A^{\mu\nu}=0.
\]

---

## 7. Direct cross-matter action: general variation

Now assume the interaction term is meant to carry the stress of the opposite dynamical matter sector.

Let

\[
I_{cross}[g,\bar g,\psi_+ ,\psi_-]
\]

be the total local interaction action.

The full minus-matter equation is

\[
\boxed{
\frac{\delta S_-^{min}[\bar g,\psi_-]}{\delta\psi_-}
+
\frac{\delta I_{cross}}{\delta\psi_-}=0.
}
\tag{9}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

If the model demands exact own-sheet minimal matter dynamics for arbitrary source-rich minus matter,

\[
\frac{\delta S_-^{min}}{\delta\psi_-}=0
\]

must remain the full matter equation.

Hence one needs

\[
\boxed{
\frac{\delta I_{cross}}{\delta\psi_-}\equiv0
}
\tag{10}
\]

as a local Euler derivative, modulo explicitly declared Noether/boundary or field-redefinition-trivial terms.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under exact source-rich own-sheet minimality.

The same statement holds for `psi_+`.

---

## 8. Variationally trivial matter dependence cannot carry a generic cross stress

For a local functional, vanishing Euler derivative with respect to `psi_-` means that its `psi_-` dependence is locally variationally trivial: a total divergence/topological null Lagrangian, or a term removable modulo the declared trivial equivalence.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}
\]

in the local variational bicomplex, with the usual regularity/topology qualifications.

A pure total divergence does not generate a bulk metric Euler tensor under compactly supported variations.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Therefore a generic local interaction whose metric variation contains an arbitrary source-visible opposite-sector stress tensor cannot at the same time have identically vanishing Euler derivative with respect to that opposite matter field.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the stated local/source-rich assumptions.

Thus:

\[
\boxed{
\texttt{REFUTED: a generic direct local cross-matter action simultaneously generates arbitrary opposite-sector stress and preserves exact independent own-sheet matter equations.}
}
\]

This is the 2024-action version of the earlier project direct-cross-matter no-go.

---

## 9. Important loophole: cancellation between interaction pieces

One might let both `mathcal S` and `bar mathcal S` depend on the same matter field so that their matter Euler derivatives cancel:

\[
\frac{\delta I_{cross,1}}{\delta\psi_-}
+
\frac{\delta I_{cross,2}}{\delta\psi_-}=0.
\]

Status: logical escape.

But then it is the **total** interaction action that is variationally trivial in `psi_-`.

Under the same locality assumptions, the preceding theorem applies to the sum: a generic source-visible bulk dependence cannot survive while the total matter Euler derivative vanishes identically.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

An exception requires a genuinely constrained/topological/gauge mechanism and must be displayed explicitly.

---

## 10. External-source fork

The matter-minimality no-go can be avoided if the opposite-sector quantities entering `mathcal S` are **not varied** as dynamical fields in that action.

Then the metric variation may produce a prescribed cross source without modifying the matter equations.

Status: logical escape.

However, the resulting source is external/background data from the viewpoint of that variational sector. Its evolution and conservation are not obtained from the same Euler-Lagrange system.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The theory then requires an additional closure rule identifying those external source variables with the dynamically evolved matter on the other sheet.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is not automatically inconsistent, but it is no longer a single closed local action principle for both metrics and both matter sectors.

Status: scope statement.

---

## 11. Noether identity for a genuine two-metric interaction

If a single interaction action depends simultaneously on

\[
g,\bar g,\psi_+,\psi_-
\]

and is invariant under one diagonal Diff, Noether's second theorem gives **one combined identity** relating all four Euler derivatives.

Schematically,

\[
\boxed{
\mathcal N_g(E_g)+\mathcal N_{\bar g}(E_{\bar g})
+\mathcal N_+(E_{\psi_+})+\mathcal N_-(E_{\psi_-})=0.
}
\tag{11}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

It does not generically imply separate covariant conservation of each metric interaction tensor off shell.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Separate Bianchi-compatible conservation laws require additional splitting properties and/or the matter equations.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is another reason why “the Bianchi identity determines the other interaction tensor” is not a complete variational construction.

---

## 12. The `kappa=-1` tensor kinetic block

The 2024 action contains gravitational kinetic terms

\[
\frac1{2\chi}\int\sqrt{|g|}R
+
\frac\kappa{2\bar\chi}\int\sqrt{|\bar g|}\bar R.
\]

The source chooses

\[
\boxed{\kappa=-1}
\]

for the desired Newtonian interaction signs.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

Around a regular common-or-nearby background, the TT kinetic Hessian therefore has the schematic principal form

\[
\boxed{
K_{TT}\sim
\begin{pmatrix}
+M_+^2 & 0\\
0 & -M_-^2
\end{pmatrix}
}
\tag{12}
\]

for positive conventional magnitudes `M_+^2,M_-^2`, before derivative interaction terms.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the standard common canonical orientation.

This matrix is nondegenerate and indefinite.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

An interaction potential depending algebraically on the metrics/matter changes the potential/mass matrix but not this velocity Hessian.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM / PROVED_HERE application}}.
\]

Therefore a derivative-free interaction cannot remove the negative TT kinetic direction.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

for the claim that an ordinary algebraic interaction alone converts the two-EH `kappa=-1` kinetic sector into a one-graviton positive-definite theory.

---

## 13. What would be required to remove the second TT pair

At least one of the following must occur:

1. a derivative interaction changes the kinetic Hessian and makes it degenerate in the relative TT direction;
2. an additional gauge symmetry removes the relative metric pair;
3. explicit second-class constraints identify the two gravitational phase spaces;
4. one metric is auxiliary rather than Einstein-Hilbert dynamical;
5. the canonical orientation/sign interpretation is altered by a precisely constructed two-boundary reduction.

Status: exhaustive local-mechanism categories at the structural level, not a proof that each can be realized.

Any option must be accompanied by an explicit Dirac/Hamiltonian count.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

as a requirement for the one-graviton target.

The displayed 2024 action section does not provide such a mechanism.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited source scope.

---

## 14. Newtonian interaction tensor does not solve the nonlinear variational problem

The paper provides explicit diagonal interaction tensors in the Newtonian approximation, including the positive-matter induced tensor in the negative sector and vice versa.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

These tensors are sufficient to reproduce the intended Newtonian Euler/TOV behavior in the symmetry-reduced approximation discussed there.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

But specifying the value of a tensor on that reduced solution family does not determine a unique local functional `mathcal S` on the full field configuration space.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Nor does it establish the Helmholtz conditions of a nonlinear extension.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the Newtonian PASS and the full nonlinear action-completion problem must remain distinct.

---

## 15. Precise theorem package

### Theorem A — Bianchi nonuniqueness

The condition of covariant divergence does not uniquely determine a generic symmetric interaction tensor, even after FLRW symmetry reduction.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### Theorem B — Helmholtz gap

A prescribed divergence-compatible interaction tensor is not thereby guaranteed to be a metric Euler derivative of a local action. Formal self-adjointness/Helmholtz conditions are additional necessary integrability conditions.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM + PROVED_HERE application}}.
\]

### Theorem C — direct cross-matter/minimality no-go

Under locality and exact source-rich own-sheet minimal matter equations, a generic direct cross-matter interaction action cannot both generate arbitrary opposite-sector stress in a metric equation and have zero interaction Euler derivative in the opposite matter equation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### Theorem D — derivative-free interaction cannot cure the `kappa=-1` TT kinetic signature

With two nondegenerate Einstein-Hilbert kinetic sectors of opposite sign, any interaction with no metric-velocity contribution leaves an indefinite nondegenerate TT kinetic Hessian.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 16. Consequence for the 2024 Janus formulation

The source statement

> the missing nonlinear interaction tensor can be supplied by the zero-divergence/Bianchi condition

is insufficient as a completion prescription for three independent reasons:

\[
\boxed{
\begin{array}{l}
\text{Bianchi does not fix the tensor uniquely;}\\
\text{Bianchi does not prove variational integrability;}\\
\text{a direct matter-dependent action generically changes the matter equations.}
\end{array}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: Bianchi/zero divergence alone completes the unspecified 2024 interaction action while preserving all desired variational properties.}
}
\]

This is a statement about sufficiency of the proposed completion criterion, not a proof that no suitable interaction action exists.

---

## 17. Minimal next test

The next useful calculation is now very narrow.

Choose the simplest explicit dynamical matter representative (canonical scalar or isentropic dust/fluid) for each sector and ask whether one can construct a local `I_cross` satisfying simultaneously:

\[
\boxed{
\begin{aligned}
&\frac{\delta I_{cross}}{\delta g}\sim T_-,\\
&\frac{\delta I_{cross}}{\delta \bar g}\sim T_+,\\
&\frac{\delta I_{cross}}{\delta\psi_+}=0,\\
&\frac{\delta I_{cross}}{\delta\psi_-}=0,
\end{aligned}}
\tag{13}
\]

for source-rich field configurations, modulo explicitly allowed trivialities.

The general theorem predicts no solution in the ordinary local class. An explicit scalar/fluid witness would make the no-go completely concrete and easy to communicate.

In parallel, if one wants to preserve the published `kappa=-1` action, the interaction sector would have to be tested for an explicit **derivative kinetic degeneracy** capable of removing the relative TT pair. No such structure should be assumed without being written and counted.