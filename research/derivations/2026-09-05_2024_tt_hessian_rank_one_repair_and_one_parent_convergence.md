# 2024 TT Hessian audit: rank-one repair and convergence toward one-parent gravity

**Date:** 2026-09-05

## Executive result

This note performs the last planned tensor/DOF audit of the 2024 EPJC Janus action.

The published action contains two independently varied Einstein-Hilbert sectors and chooses `kappa=-1` in order to obtain the desired Newtonian interaction signs. The paper does not display any explicit pure-gravity derivative cross-term that changes the tensor kinetic Hessian.

Therefore, for the action **as explicitly written**, and assuming the unspecified interaction Lagrangians do not contain a hidden two-derivative pure-gravity term surviving in vacuum, the TT kinetic block is nondegenerate and indefinite:

\[
\boxed{
K_0=\begin{pmatrix}A&0\\0&-B\end{pmatrix},\qquad A,B>0.
}
\]

It propagates two massless spin-2 sectors at principal order, one with opposite kinetic sign on a common canonical orientation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under the explicit principal-symbol assumption above.

The strongest possible local rescue is then tested rather than dismissed: allow the unspecified interaction sector to contain a quadratic two-derivative TT contribution

\[
\Delta K=\begin{pmatrix}u&w\\w&v\end{pmatrix}.
\]

For the total tensor kinetic matrix

\[
K=K_0+\Delta K
\]

to carry only one propagating TT combination, a necessary condition is

\[
\boxed{\det K=0.}
\]

For the surviving kinetic direction to be healthy, the nonzero eigenvalue must have the desired sign.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This condition is a genuine **kinetic degeneracy**, not an ordinary potential interaction.

If the desired long-range Janus mode is the relative combination

\[
\boxed{h_R\propto h_+-h_-},
\]

then the simplest healthy rank-one target is

\[
\boxed{
K_{\rm target}=\lambda
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix},\qquad \lambda>0,
}
\]

whose kernel is the common direction

\[
\boxed{h_C\propto h_++h_-.}
\]

Thus any derivative repair that leaves exactly one healthy long-range Janus graviton must cancel the independent kinetic term of the common/relative orthogonal direction and turn that combination into an auxiliary, constrained or gauge direction.

This is the key structural result:

\[
\boxed{
\text{a successful rank-one repair of the published two-metric action converges, at the tensor level, toward the project's one-gravitational-phase-space architecture.}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

at quadratic TT level.

However this repair is **not present explicitly in the 2024 source**. It would be a new completion principle.

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as a possible nonlinear completion.

Moreover, if the nonpropagating common combination couples independently to matter, its equation becomes an algebraic/constraint relation among matter sources unless an additional potential or constraint structure is supplied. Therefore rank-one kinetic degeneracy alone is not enough; the auxiliary sector must also close consistently with the two independent matter sectors.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The final conclusion is not that 2024 Janus is mathematically impossible. It is narrower and more useful:

\[
\boxed{
\texttt{REFUTED: the displayed two-EH }\kappa=-1\texttt{ kinetic sector plus derivative-free interaction is already a one-graviton healthy completion.}
}
\]

A viable repair must alter the principal kinetic structure or introduce an explicit constraint/gauge mechanism, and the minimal tensor repair has exactly the form of reducing the two metric directions to one physical relative graviton.

---

## 1. Source facts

The 2024 action has the form

\[
A=\int\sqrt{|g|}\left(\frac{R[g]}{2\chi}+S+\mathcal S\right)d^4x
+\int\sqrt{|\bar g|}\left(\frac{\kappa R[\bar g]}{2\bar\chi}+\bar S+\bar{\mathcal S}\right)d^4x.
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The two metrics are varied independently in the displayed derivation.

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

The interaction Lagrangians are introduced as generators of interaction tensors, but no explicit nonlinear pure-gravity two-derivative cross kinetic term is displayed in the audited source.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the audited source scope.

We therefore distinguish sharply:

- **displayed action principal sector**: known;
- **possible hidden derivative completion inside `mathcal S,bar mathcal S`**: not excluded, but not provided.

---

## 2. Quadratic TT principal form

Linearize on a regular common or locally identified background. On physical TT modes, the Einstein-Hilbert quadratic form reduces schematically to a Pauli-Fierz kinetic operator `E_TT`.

Write

\[
H=\binom{h_+}{h_-}.
\]

The displayed gravitational principal action is

\[
\boxed{
S_{TT}^{(2)}
=\frac12\langle H,K_0\otimes\mathcal E_{TT}\,H\rangle,
\qquad
K_0=\begin{pmatrix}A&0\\0&-B\end{pmatrix},
}
\]

with positive normalization magnitudes `A,B` after fixing one common canonical orientation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Since

\[
\det K_0=-AB\neq0,
\]

both TT combinations are dynamical at principal order.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

By Sylvester inertia, a real invertible field redefinition cannot turn this nondegenerate indefinite form into a positive rank-one form.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM + PROVED_HERE application}}.
\]

---

## 3. Why an algebraic interaction cannot help

Let the interaction action contain metric/matter potentials but no time derivatives of the TT metric perturbations.

Then its quadratic contribution modifies the potential/mass matrix but not the velocity Hessian.

Therefore the tensor velocity Hessian remains congruent to

\[
K_0.
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM / PROVED_HERE application}}.
\]

Hence:

\[
\boxed{
\texttt{REFUTED: a derivative-free interaction can remove the negative/nonredundant TT kinetic direction of the displayed }\kappa=-1\texttt{ two-EH action.}
}
\]

This remains true no matter how successful the algebraic interaction is in the Newtonian/static sector.

---

## 4. Most general quadratic two-derivative rescue at fibre level

Allow an interaction contribution to the TT kinetic matrix

\[
\boxed{
\Delta K
=\begin{pmatrix}u&w\\w&v\end{pmatrix}.
}
\]

Then

\[
\boxed{
K=\begin{pmatrix}A+u&w\\w&-B+v\end{pmatrix}.
}
\]

Status: definition.

To have only one kinetic TT combination,

\[
\boxed{
\det K=(A+u)(-B+v)-w^2=0.
}
\tag{1}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

For rank exactly one, `K` must not vanish identically.

The nonzero eigenvalue is

\[
\lambda_{\rm phys}=\operatorname{tr}K
\]

when `det K=0`.

Thus a healthy common orientation requires

\[
\boxed{\operatorname{tr}K>0}
\]

in the convention where the plus graviton is healthy.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Equation (1) is an exact tuning/degeneracy condition on the **principal derivative sector**.

---

## 5. Relative mode as the Janus long-range carrier

In the symmetric Newtonian benchmark, the desired source matrix has rank one and is proportional to

\[
C_J=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]

Its nonzero eigendirection is the relative combination

\[
\boxed{v_R=\frac1{\sqrt2}(1,-1),}
\]

while the common combination

\[
\boxed{v_C=\frac1{\sqrt2}(1,1)}
\]

is in the kernel.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

for the ideal symmetric Newtonian source matrix already derived in the project.

Therefore the natural rank-one kinetic target, if the same long-range mode is to propagate, is

\[
\boxed{
K_{\rm target}=2\lambda\,v_Rv_R^T
=\lambda\begin{pmatrix}1&-1\\-1&1\end{pmatrix},
\qquad\lambda>0.
}
\tag{2}
\]

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as the preferred identification of the kinetic eigendirection with the Newtonian relative mode; the rank-one algebra itself is `PROVED_HERE`.

Equation (2) gives

\[
K_{\rm target}v_C=0,
\qquad
K_{\rm target}v_R=2\lambda v_R.
\]

Thus the common TT combination has no independent quadratic kinetic term.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 6. Size of the required derivative correction

For the target (2), the interaction must contribute

\[
\boxed{
\Delta K
=K_{\rm target}-K_0
=\begin{pmatrix}
\lambda-A&-\lambda\\
-\lambda&\lambda+B
\end{pmatrix}.
}
\tag{3}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is not a small algebraic source correction. It contains terms of the **same two-derivative order and same principal size as the Einstein-Hilbert kinetic terms**.

In particular, the negative `-B` sector must be cancelled/recombined at principal order.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore any such rescue changes the fundamental gravitational kinetic architecture. It cannot be treated as merely specifying the missing lower-order interaction stress tensor through Bianchi.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 7. Rewriting in common/relative variables

Define

\[
h_C=\frac{h_++h_-}{\sqrt2},
\qquad
h_R=\frac{h_+-h_-}{\sqrt2}.
\]

For the target (2),

\[
\boxed{
S_{TT}^{(2)}
=\lambda\langle h_R,\mathcal E_{TT}h_R\rangle,
}
\]

while

\[
\boxed{h_C}
\]

has no independent principal kinetic term.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

At quadratic TT level the physical gravitational phase space therefore contains only the canonical pair carried by `h_R`, provided the `h_C` equations remain purely constraint/auxiliary and do not acquire hidden higher-derivative dynamics elsewhere.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

conditional on absence of other `h_C` kinetic terms.

This is precisely the tensor-level meaning of

\[
\boxed{\text{one physical gravitational phase space + two metric readouts}.}
\]

---

## 8. Independent matter couplings create the next constraint problem

At linear order, independently minimal matter gives source couplings schematically

\[
S_{src}^{(1)}
=\frac12\langle h_+,T_+\rangle
+\frac12\langle h_-,T_-\rangle.
\]

In common/relative variables,

\[
\boxed{
S_{src}^{(1)}
=\frac1{2\sqrt2}\langle h_C,T_++T_-\rangle
+\frac1{2\sqrt2}\langle h_R,T_+-T_-\rangle.
}
\tag{4}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The propagating relative graviton therefore receives exactly the desired linear difference source.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

But if `h_C` has no kinetic term and no additional auxiliary potential/constraint structure, its variation gives

\[
\boxed{T_++T_-=0,}
\]

which is incompatible with two arbitrary independent positive-norm matter sectors.

Status:

\[
\boxed{\texttt{REFUTED}}
\]

for the bare rank-one kinetic repair with no common-sector completion.

Thus the common mode must be **reconstructed/forced/auxiliary**, not simply deleted.

This reproduces one of the central lessons of the one-parent project: nonlinear/common response may exist, but it must carry no independent homogeneous canonical pair.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 9. Auxiliary common mode with algebraic Hessian

Suppose a nonderivative interaction supplies a nondegenerate algebraic quadratic term

\[
\frac12\langle h_C,M_C h_C\rangle.
\]

Then its equation is schematically

\[
\boxed{M_Ch_C+\frac1{2\sqrt2}(T_++T_-)+\cdots=0.}
\]

If `M_C` is invertible on the relevant components,

\[
\boxed{h_C=-M_C^{-1}\frac{T_++T_-}{2\sqrt2}+\cdots.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This gives a forced common response with no independent homogeneous kinetic pair.

However substituting it back generates effective local matter interactions quadratic in the sum source, schematically

\[
\boxed{-(T_++T_-)M_C^{-1}(T_++T_-).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Such terms must be checked against the own-sheet matter-minimality no-go already proved. Generic source-dependent auxiliary elimination modifies matter equations.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore even the rank-one repair does not automatically solve the full interaction problem.

---

## 10. Gauge/constraint alternative

Instead of an algebraic auxiliary Hessian, the kernel direction `h_C` might be removed by an additional gauge symmetry or second-class constraint.

Status: logical possibility.

But this requires an explicit primary constraint in the full ADM kinetic Hessian and the corresponding secondary consistency conditions.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Merely observing `det K_TT=0` in a reduced tensor block is not enough to establish the nonlinear DOF count.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The full lapse/shift/scalar/vector sectors must close.

---

## 11. Relation to the published 2024 action

The audited source explicitly provides the two EH terms and the sign `kappa=-1`, but does not display the derivative correction (3) or an equivalent degenerate principal kinetic structure.

Status:

\[
\boxed{\texttt{SOURCE_JANUS + PROVED_HERE audit}}.
\]

Therefore:

\[
\boxed{
\texttt{REFUTED: the one-graviton rank-one mechanism is already exhibited by the published 2024 action.}
}
\]

A future explicit `mathcal S,bar mathcal S` could in principle contain such terms, but then it would be a major new gravitational kinetic completion and would require a full Dirac analysis.

Status:

\[
\boxed{\texttt{CONJECTURE}}
\]

as a possible future repair.

---

## 12. Structural convergence with the Born-Janus one-parent program

The rank-one repair has three characteristic features:

1. one propagating TT combination;
2. linear source proportional to `T_+-T_-`;
3. the orthogonal/common combination must be auxiliary, gauge, constrained or reconstructed rather than independently propagating.

These are exactly the tensor-level requirements independently obtained in the one-phase-space/two-readout program.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Therefore the two approaches meet at the following structural statement:

\[
\boxed{
\text{If the 2024 two-metric action is repaired locally so as to contain only one healthy long-range Janus graviton, its tensor Hessian must effectively reduce the two metric directions to one physical gravitational pair.}
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

at quadratic TT level.

This does **not** prove that the project's particular dressed-exponential readout is the unique or correct nonlinear realization.

---

## 13. No-go / escape table

### Displayed two EH sectors + derivative-free interaction

\[
\boxed{\texttt{REFUTED}}
\]

as a healthy one-graviton completion for `kappa=-1`.

### Real invertible field redefinition only

\[
\boxed{\texttt{REFUTED}}
\]

by inertia/signature preservation.

### Rank-one derivative kinetic repair

\[
\boxed{\texttt{CONJECTURE}}
\]

as a completion mechanism; algebraically viable at TT quadratic level.

### Bare deletion of common mode

\[
\boxed{\texttt{REFUTED}}
\]

because it imposes `T_++T_-=0` for independent matter.

### Auxiliary/reconstructed common mode

\[
\boxed{\texttt{CONJECTURE}}
\]

but must pass matter-minimality and full constraint closure.

---

## 14. Recommended endpoint before consolidation

The tensor audit has now reached the point where further arbitrary repairs would be counterproductive.

The mathematically useful message is:

\[
\boxed{
\begin{array}{l}
\text{The 2024 action genuinely has two metric kinetic directions as displayed.}\\
\text{With }\kappa=-1\text{, one is of opposite kinetic sign on a common orientation.}\\
\text{Algebraic/Bianchi interaction tensors cannot change that principal fact.}\\
\text{A one-graviton repair requires an explicit rank-reducing derivative/constraint mechanism.}\\
\text{The minimal rank-one repair propagates the relative mode and forces the common mode,}\\
\text{which structurally reproduces the one-parent Born-Janus target.}
\end{array}
}
\]

The next step should be **canonical consolidation and a short technical memorandum**, not another free-form completion ansatz.