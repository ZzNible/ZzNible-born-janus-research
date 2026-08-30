# Two-matter mixed Poisson obstruction for momentum-dependent common readouts

**Date:** 2026-08-30

This pass uses the new pure-gauge embedding-clock viewpoint to separate two effects that had previously been mixed:

1. the **descriptor/HDA structure-function mismatch**, which pure-gauge embedding clocks can repair without matter contamination;
2. the genuinely physical **Poisson noncommutativity of composite metric readouts**, which can generate stress-squared terms in the scalar-scalar bracket.

The result is a new conditional no-go against a particularly tempting minimal Hamiltonian ansatz:

> If two independent minimally coupled matter sectors are coupled additively to two metric readouts of one canonical gravitational phase space, and the common 2PM readout contains the required nonlocal momentum-dependent piece, then the mixed gravitational Poisson bracket of the two matter Hamiltonians generically produces a `T_+ T_-` contribution. A gravity-only HDA target contains no such bilinear cross-sector term. Pure-gauge embedding-clock descriptor reaction does not cancel it on the clock slice. Therefore the **bare additive composite-metric scalar ansatz** is insufficient unless the induced cross-readout Poisson kernel is ultralocal or further constrained counterterms/canonical structure remove the anomaly.

This does **not** yet refute the whole one-phase-space architecture. It proves that the common readout cannot be inserted naively into an otherwise ordinary additive matter scalar. The next completion must solve a joint canonical/readout integrability equation.

All statuses use the project vocabulary.

---

## 1. Pure-gauge embedding clock removes the old matter-clock contamination

Introduce a true embedding clock `T(x)` with conjugate momentum `P_T(x)`:

\[
\{T(x),P_T(y)\}=\delta(x-y).
\]

The clock is independent of the matter and gravitational physical variables.

On the gauge slice

\[
T=0,
\]

use the geometric clock-connection shift

\[
\boxed{
B_N^i
=N\,C^{ij}\partial_jT,
\qquad
C^{ij}:=q_-^{ij}-q_+^{ij}.
}
\]

The parent scalar seed is schematically

\[
\boxed{
\mathcal H[N]
=P_T[N]+H_G[N]+H_+[N]+H_-[N]+D_-[B_N]+\cdots.
}
\]

The matter terms have the same bulk sign; the Janus source difference is carried by the readout Jacobian, not by an additional minus sign in the matter scalar.

**Status:** `PROVED_HERE` / current project sign convention.

Because

\[
\{T,P_T[N]\}=N
\]

identically, there is no spatial-stress drift analogous to the gravity-only York clock.

**Status:** `PROVED_HERE`.

On `T=0`, `B_N=0`, but the clock momentum bracket gives

\[
\{P_T[N],D_-[B_M]\}-(N\leftrightarrow M)
=-D_-[(q_-^{-1}-q_+^{-1})w],
\]

where

\[
w_i=N\partial_iM-M\partial_iN.
\]

Combining this with the ordinary minus-sector matter HDA term

\[
D_-[q_-^{-1}w]
\]

gives

\[
\boxed{D_-[q_+^{-1}w].}
\]

**Status:** `PROVED_HERE` in the same gauge-slice benchmark as the earlier clock-connection derivation, now with a true pure-gauge clock.

Therefore the **frozen metric structure-function mismatch is not the remaining problem** in the two-KG test.

---

## 2. General induced Poisson kernel of a metric readout

Let `z^A` denote the canonical gravitational variables with Poisson tensor `Pi_G`.

For a metric readout

\[
q_{\sigma,ij}=q_{\sigma,ij}[z],
\]

define its induced gravitational Poisson kernel

\[
\boxed{
\Pi_{\sigma\tau\,ij|kl}(x,y)
:=\{q_{\sigma,ij}(x),q_{\tau,kl}(y)\}_G.
}
\]

**Status:** `PROVED_HERE` as a definition.

For minimally coupled matter,

\[
H_\sigma[N]
=H_m[q_\sigma;N,\psi_\sigma,\pi_\sigma],
\]

write

\[
\mathcal E_{\sigma,N}^{ij}(x)
:=\frac{\delta H_\sigma[N]}{\delta q_{\sigma,ij}(x)}.
\]

At fixed matter data `mathcal E_{sigma,N}` is linear in the lapse:

\[
\mathcal E_{\sigma,N}=N\,\mathcal E_\sigma
\]

for ordinary minimal matter Hamiltonians.

**Status:** `KNOWN_THEOREM` / direct property of the ADM matter scalar.

The contribution to the Poisson bracket coming purely from the **shared gravitational canonical variables** is then

\[
\boxed{
\{H_\sigma[N],H_\tau[M]\}_G
=
\iint
\mathcal E_{\sigma,N}^{ij}(x)
\Pi_{\sigma\tau\,ij|kl}(x,y)
\mathcal E_{\tau,M}^{kl}(y)
\,dx\,dy.
}
\]

**Status:** `PROVED_HERE` by the functional chain rule.

This term is absent when the metric is an external/frozen configuration variable, which is why it was invisible in the earlier frozen-metric HDA test.

---

## 3. The mixed `+/-` stress-bilinear term

Because the two matter sectors are canonically independent,

\[
\{m_+,m_-\}=0.
\]

Their **cross** scalar bracket nevertheless contains a gravitational piece through the common gravitational state:

\[
\begin{aligned}
\mathcal A_{+-}[N,M]
:= {}&
\{H_+[N],H_-[M]\}_G
+\{H_-[N],H_+[M]\}_G\\
={}&
\langle N\mathcal E_+,\Pi_{+-}M\mathcal E_-\rangle
-
\langle M\mathcal E_+,\Pi_{+-}N\mathcal E_-\rangle.
\end{aligned}
\]

**Status:** `PROVED_HERE`.

Equivalently,

\[
\boxed{
\mathcal A_{+-}[N,M]
=
\left\langle
\mathcal E_+,
\left(N\Pi_{+-}M-M\Pi_{+-}N\right)
\mathcal E_-
\right\rangle.
}
\]

**Status:** `PROVED_HERE`.

This term is bilinear in **independent** plus and minus spatial stresses.

The target diagonal spatial constraint has the form

\[
D_{tot}[\beta]
=D_G[\beta]+D_+[\beta]+D_-[\beta],
\]

with `beta` fixed by the parent gravitational embedding geometry. It contains no product of independent `+` and `-` stresses.

**Status:** `PROVED_HERE` / structural property of a gravity-only HDA.

Thus, in an ansatz with no explicit stress-bilinear counterterm or matter-dependent descriptor, the mixed coefficient must vanish for arbitrary independent matter data.

---

## 4. Necessary ultralocality condition

Suppose the stress variations of the two matter sectors are rich enough that `mathcal E_+` and `mathcal E_-` can be varied independently on a compact-support patch.

Requiring

\[
\mathcal A_{+-}[N,M]=0
\]

for all compact-support `N,M` and all such independent stresses implies

\[
\boxed{
N\Pi_{+-}M-M\Pi_{+-}N=0
}
\]

as an operator identity on the tested stress space.

**Status:** `PROVED_HERE`.

Taking `M` equal to a local plateau function equal to one on the support gives

\[
[N,\Pi_{+-}]=0
\]

for arbitrary multiplication operators `N` on that patch.

An operator commuting with all smooth multiplication operators is itself a multiplication operator (up to the ordinary bundle-index algebra at the same point).

Therefore

\[
\boxed{
\Pi_{+-}\ \text{must be ultralocal/order-zero on the physical stress space}
}
\]

in the bare-additive, gravity-only-descriptor class.

**Status:** `KNOWN_THEOREM` for the commutant statement, applied here; the resulting condition is `PROVED_HERE`.

A derivative or pseudodifferential/nonlocal part of `Pi_+-` is a direct obstruction in this class.

---

## 5. Perturbative common readout and its cross Poisson kernel

Use local reduced canonical coordinates

\[
\{Q_A(x),P_B(y)\}=\delta_{AB}\delta(x-y)
\]

and write the two physical configuration readouts through the first common nonlinear order as

\[
\boxed{
q_+=q_0+Q+C_2[Q,P]+\cdots,
\qquad
q_-=q_0-Q+C_2[Q,P]+\cdots.
}
\]

Here `A` is a condensed symmetric-tensor/polarization index.

**Status:** current hard 2PM architecture / `CONJECTURE` as the full nonlinear readout, with the common character of the tested `C_2` established previously.

To first order in `C_2`, the induced brackets are

\[
\boxed{
\Pi_{++}
=D_PC_2-(D_PC_2)^T,
}
\]

\[
\boxed{
\Pi_{--}
=-D_PC_2+(D_PC_2)^T,
}
\]

and, crucially,

\[
\boxed{
\Pi_{+-}
=D_PC_2+(D_PC_2)^T.
}
\]

**Status:** `PROVED_HERE` by direct canonical expansion.

Therefore:

- self-commutativity of each sheet configuration requires the **antisymmetric** part of `D_PC_2` to vanish;
- the mixed two-sheet Poisson kernel is the **symmetric** part.

If `C_2` is locally generated by a cubic canonical functional, then `D_PC_2` is symmetric and the self brackets vanish -- but the mixed kernel becomes

\[
\boxed{
\Pi_{+-}=2D_PC_2.
}
\]

**Status:** `PROVED_HERE`.

Thus canonical completion of each sheet by itself does **not** remove the mixed two-matter problem.

---

## 6. Constraint-forced momentum-dependent common piece

For the TT benchmark already established in the project,

\[
q_{\pm,ij}
=\delta_{ij}\pm h_{ij}+c_{ij},
\qquad
p_-^{(1)}=p_+^{(1)}=p^{TT},
\]

and the common correction obeys

\[
\boxed{
R^{(1)}[c]
=p^{ij}p_{ij}-R^{(2)}[h,h].
}
\]

**Status:** prior `PROVED_HERE`.

Choose the simple conformal particular solution

\[
c_{ij}=f\,\delta_{ij}.
\]

Since

\[
R^{(1)}[f\delta]=-2\Delta f,
\]

the momentum-dependent part is

\[
\boxed{
f_p
=-\frac12\Delta^{-1}(p^{ij}p_{ij}).
}
\]

**Status:** `PROVED_HERE` on nonzero modes, for this particular solution.

This is explicitly pseudodifferential/nonlocal.

---

## 7. The constraint-only particular readout is not a commuting configuration

Let `G(x,y)` be the symmetric kernel of `Delta^-1` on the nonzero-mode subspace.

For a one-polarization scalar proxy,

\[
\boxed{
Q_-(x)
=-Q(x)
-\frac12\Delta^{-1}(P^2)(x).
}
\]

Then

\[
\frac{\delta}{\delta P(y)}
\left[-\frac12\Delta^{-1}(P^2)(x)\right]
=-G(x,y)P(y).
\]

Therefore

\[
\boxed{
\{Q_-(x),Q_-(y)\}
=G(x,y)\big(P(x)-P(y)\big).
}
\]

**Status:** `PROVED_HERE`.

It is generically nonzero.

In the tensor conformal particular solution, the corresponding cross term is

\[
\boxed{
\{q^-_{ij}(x),q^-_{kl}(y)\}
\supset
G(x,y)
\left[
\delta_{kl}p_{ij}(x)
-\delta_{ij}p_{kl}(y)
\right]
}
\]

up to the fixed overall normalization used for the reduced canonical variables.

**Status:** `PROVED_HERE`.

Thus the scalar-constraint particular solution **cannot by itself be the full physical canonical metric readout**.

This is stronger than the old statement that the scalar constraint does not determine `c_TT`: the omitted completion is also required by canonical consistency with matter.

---

## 8. Explicit nonzero matter self-bracket proxy

For the scalar proxy, let a matter Hamiltonian depend on `Q_-` and write its metric variation as

\[
\frac{\delta H[N]}{\delta Q_-(x)}=N(x)S(x).
\]

The gravitational part of its self bracket contains

\[
\boxed{
\mathcal A_{--}[N,M]
=\iint
N(x)S(x)
G(x,y)(P(x)-P(y))
M(y)S(y)
\,dx\,dy.
}
\]

**Status:** `PROVED_HERE`.

On a unit circle, choose

\[
P(x)=\cos x,
\qquad
S(x)=1,
\qquad
N(x)=\cos x,
\qquad
M(x)=\cos 2x,
\]

with `Delta^-1 cos(nx)=-cos(nx)/n^2`.

Then the antisymmetrized kernel evaluates to

\[
\boxed{
\mathcal A_{--}
\propto\frac{3\pi}{8}\neq0
}
\]

with the proportionality set by the normalization of the matter metric derivative and canonical variables.

**Status:** `PROVED_HERE` by explicit Fourier evaluation.

Hence the anomaly is not a formal possibility; it occurs for smooth nonzero modes.

---

## 9. Why pure-gauge descriptor reaction cannot cancel this term in the bare ansatz

On the clock slice `T=0`,

\[
B_N=N(q_-^{-1}-q_+^{-1})dT=0.
\]

Its derivatives with respect to the **physical gravitational variables** also carry `dT` and vanish on the slice. The only nonzero contribution needed for the frozen HDA repair is the bracket with the embedding momentum `P_T`, which is independent of matter stress.

**Status:** `PROVED_HERE`.

Therefore the pure-gauge clock reaction cancels the metric structure-function mismatch but does not supply a `T_+T_-` or `T_-^2` term capable of canceling the composite-readout Poisson anomaly.

**Status:** `PROVED_HERE` in the displayed clock-connection ansatz.

Similarly, `H_G` mixed brackets are linear in one matter stress and cannot cancel a term bilinear in two independent stresses.

**Status:** `PROVED_HERE` by matter-degree separation.

Thus the bare scalar

\[
\boxed{
P_T+H_G+H_+[q_+]+H_-[q_-]+D_-[B_N]
}

with the constraint-only momentum-dependent common readout is insufficient.

\[
\boxed{\texttt{REFUTED}}
\]

**Status:** `REFUTED` for this specified Hamiltonian/readout class.

---

## 10. Mixed two-sector obstruction is even sharper

Set neither matter sector to zero. The mixed contribution is controlled by

\[
\Pi_{+-}=\{q_+,q_-\}_G.
\]

For a common nonlinear correction,

\[
q_+=Q+C_2,
\qquad
q_-=-Q+C_2,
\]

one finds

\[
\boxed{
\Pi_{+-}=2\,\mathrm{Sym}(D_PC_2)+O(C_2^2).
}
\]

**Status:** `PROVED_HERE`.

If canonical self-commutativity is imposed, `D_PC_2` is symmetric and therefore

\[
\boxed{\Pi_{+-}=2D_PC_2.}
\]

Any nonlocal momentum dependence in the common correction is then directly visible in the `+/-` stress-bilinear bracket.

**Status:** `PROVED_HERE`.

This yields the new necessary condition for the **bare additive** two-matter scalar:

\[
\boxed{
\text{the physical-stress projection of }D_PC_2
\text{ must be ultralocal,}
}
\]

unless additional counterterms/descriptor reactions carry explicit mixed matter dependence.

**Status:** `PROVED_HERE` under the assumptions of Sections 2--4.

---

## 11. Collision with the known common-TT nonlocality

The project has already established that the generic forced common TT reconstruction cannot be a finite-jet local bilinear functional; on nonresonant hard modes its formal solution is pseudodifferential.

**Status:** prior `PROVED_HERE`.

Therefore the required full `C_2` contains a physically nonlocal sector in the generic radiative problem.

If that nonlocal sector has nonzero momentum derivative on the stress-visible physical subspace, then the bare-additive ultralocality condition of Section 10 fails.

**Status:** `PROVED_HERE` as a conditional implication.

This is a serious squeeze:

\[
\boxed{
\text{forced nonlocal common response}
+\text{two independent bare minimal matter scalars}
+\text{gravity-only descriptor}
\Longrightarrow
\text{mixed stress-bilinear HDA obstruction}
}
\]

provided the nonlocal common response is momentum-sensitive on the relevant physical modes.

**Status:** `PROVED_HERE` under the displayed condition; the all-mode statement remains to be completed.

---

## 12. Why this is not yet a no-go for the whole architecture

There are several logically distinct escape routes.

### A. Full first-order constrained completion

A genuine Cartan/Holst construction may generate additional constrained terms when the physical readout depends on the connection/extrinsic curvature. Those terms could cancel the stress-bilinear anomaly while preserving one kinetic pair.

**Status:** `CONJECTURE`.

### B. Matter-dependent descriptor/counterterm

One could add a shift/scalar reaction whose coefficient depends on both matter stresses.

This can cancel the bracket algebraically but would make the gauge descriptor depend on matter microstate unless the term is constraint-trivial.

**Status:** `CONJECTURE`; this is disfavored by the current geometric-pull-over architecture.

### C. Different canonical organization of the two readouts

The full `C_2` may contain TT/gauge pieces such that the nonlocal part of the **mixed induced Poisson kernel** cancels even though individual coordinate expressions are nonlocal.

**Status:** `CONJECTURE`.

### D. Weaken independent minimal coupling

Explicit cross-matter terms could cancel the anomaly, but generically they alter the individual matter equations and conflict with the desired independent geodesic sectors.

**Status:** prior `REFUTED` for a generic direct cross-matter rescue; specially constraint-trivial terms remain open.

Therefore the present result kills the **bare additive implementation**, not the entire one-phase-space program.

---

## 13. New joint canonical/readout equations

A viable completion must now satisfy more than the scalar constraint.

At the first common nonlinear order, solve simultaneously:

### (i) vacuum/constraint projection

\[
\boxed{
R^{(1)}[C_2]
=P^2-R^{(2)}[Q,Q]
}
\]

on the tested TT branch.

### (ii) self-sheet canonical configuration condition

\[
\boxed{
\mathrm{Alt}(D_PC_2)=0
}
\]

so the individual physical metric configuration variables do not develop a nonlocal self-Poisson anomaly.

### (iii) mixed-matter ultralocality/cancellation condition

For a bare additive scalar,

\[
\boxed{
\mathrm{Nonlocal}\left(\mathrm{Sym}(D_PC_2)\right)=0
}
\]

on the independently accessible matter-stress subspace.

If this cannot hold because of the forced common TT kernel, one must exhibit the additional first-order/constraint reaction that cancels the resulting mixed stress term.

### (iv) normal/HDA integrability

\[
\boxed{
P_{phys}\widehat{\mathfrak F}_{N,M}=0.
}
\]

**Status:** `PROVED_HERE` as the combined necessary test hierarchy for the specified canonical class.

This is substantially sharper than asking only whether the common scalar constraint can be solved.

---

## 14. Relation to the earlier anti-symplectic normal-form result

The project previously found that a local anti-symplectic sheet completion at 2PM can be generated by a cubic canonical functional `G_3`.

For a sheet configuration correction this implies locally

\[
C_2\sim\frac{\delta G_3}{\delta P}
\]

and therefore

\[
\mathrm{Alt}(D_PC_2)=0.
\]

**Status:** prior `PROVED_HERE` + present identification.

The new result shows that this solves only the **self-sheet** canonical problem. The two-matter problem sees instead

\[
\mathrm{Sym}(D_PC_2),
\]

which is precisely the part retained by a canonical gradient.

Thus:

\[
\boxed{
\text{anti-symplectic completion alone does not guarantee two-matter HDA closure.}
}
\]

**Status:** `PROVED_HERE` in the bare-additive class.

This is the main new lesson of the pass.

---

## 15. Strategic verdict

The pure-gauge embedding-clock route **passes** the first descriptor-level matter test: it removes the York-clock stress contamination and repairs the frozen `q_+ != q_-` structure-function mismatch without making the clock matter-dependent.

**Status:** `PROVED_HERE`.

But at the first momentum-dependent common reconstruction, a new and more physical obstruction appears:

\[
\boxed{
\text{nonlocal mixed Poisson bracket of the two metric readouts}
\Longrightarrow
\text{independent }T_+T_-\text{ term in }\{H,H\}.
}
\]

**Status:** `PROVED_HERE` under the bare-additive assumptions.

Therefore the next decisive task is no longer to refine the embedding clock. It is to answer:

\[
\boxed{
\text{Can a one-pair first-order Cartan/Holst completion cancel the mixed stress-bilinear term}
}
\]

without

- adding a second propagating gravity pair,
- making the physical pull-over matter-microstate dependent,
- or introducing direct non-geodesic cross-matter interactions?

If the answer is no, this becomes a much stronger no-go against the surviving one-phase-space completion. If yes, the required cancellation term will essentially determine the nonlinear parent scalar.