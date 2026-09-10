# Readout versus parent-constraint curvature: scope correction and conditional soldering test

**Date:** 2026-09-10

## Executive result

The previous note proposed the selector

\[
A B_2^{\rm candidate}(H,H)=-J_2(H,H)
\]

for every candidate physical readout Hessian.  That statement is too strong in the **generic one-parent graph architecture** now being used.

The parent constraints constrain the second jet of the **single parent canonical state**.  They do not, by themselves, impose the same constraint equation on an auxiliary physical readout metric unless one adds the extra hypothesis that the readout map sends the parent constraint surface into another copy of the same constraint surface.

The distinction is structural:

\[
\boxed{
\mathcal C(z)=0
\quad\not\Rightarrow\quad
\mathcal C(\mathscr E_\sigma[z])=0
}
\]

because `mathscr E_sigma[z]` is a metric/coframe readout, not in general a second autonomous canonical GR state.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: }A B_2^{\rm candidate}=-J_2
\texttt{ is a universal necessary condition on every physical readout Hessian.}
}
\]

The equation remains correct in either of two narrower meanings:

1. `B_2` denotes the second jet of the **parent constraint-surface embedding itself**; or
2. one explicitly imposes a **constraint-preserving readout subclass** in which `mathscr E_sigma` maps parent solutions into target phase-space states satisfying the same parent constraint.

Status: `PROVED_HERE`.

This correction follows directly from the graph-master architecture already constructed: the auxiliary readout coframes `e_±` have **no Einstein--Hilbert/Holst curvature term**.  Their variations impose the reconstruction graph and fix the graph multipliers to the own-sheet stresses; no autonomous Einstein constraint `C[e_±]=0` is generated.

Status: previous/current `PROVED_HERE`.

The correct second-jet decomposition is instead as follows.  Let

\[
\iota:\mathcal P_{red}\longrightarrow\mathcal C_{parent}
\]

be a local section/embedding of the one-parent physical data into the parent constraint surface, and let

\[
r_\sigma:\mathcal C_{parent}\longrightarrow \mathrm{Met}
\]

be a physical readout map.  Then

\[
\boxed{\mathscr E_\sigma=r_\sigma\circ\iota.}
\]

For a straight reduced curve `x(epsilon)=x_0+epsilon X` and the no-factorial convention

\[
\iota(x(\epsilon))
=z_0+\epsilon z_1+\epsilon^2 z_2+O(\epsilon^3),
\]

the parent constraint gives

\[
\boxed{
A z_2+\frac12D^2\mathcal C[z_1,z_1]=0.
}
\]

But the physical readout coefficient is

\[
\boxed{
(g_\sigma)_2
=Dr_\sigma[z_2]
+\frac12D^2r_\sigma[z_1,z_1].
}
\]

The first term contains the constraint-forced curvature of the parent embedding; the second is the **intrinsic nonlinear Hessian of the reconstruction map**.  The latter is not fixed by the parent constraint equation.

Status: `PROVED_HERE` by the ordinary chain rule.

Thus the previous `c_2` notation had conflated two mathematically distinct objects:

\[
\boxed{
\text{parent normal acceleration}
\neq
\text{generic physical-readout common Hessian}.
}
\]

Status: `PROVED_HERE`.

This does not reopen a second gravitational degree of freedom.  `D^2r_sigma` can be a fixed functional of the same parent state and therefore carries no independent Cauchy pair.

Status: `PROVED_HERE`.

The correction also changes how inverse/exponential soldering must be tested.  They cannot be rejected merely because the induced readout metric does not itself satisfy the parent vacuum ADM constraint.  That test is legitimate only in the additional constraint-preserving-readout subclass.

Within that stronger subclass, however, there is a clean counterexample.

Take time-symmetric vacuum data and a spatial TT perturbation

\[
H_{ij}(z)=\operatorname{diag}(f(z),-f(z),0),
\qquad K_{ij}=0.
\]

The fixed-midpoint exponential pair is

\[
\boxed{
q_\pm=\exp(\pm\epsilon H)
=\operatorname{diag}
(e^{\pm\epsilon f},e^{\mp\epsilon f},1).
}
\]

For the exact three-metric

\[
ds^2=e^{a(z)}dx^2+e^{-a(z)}dy^2+dz^2,
\]

direct calculation gives

\[
\boxed{R=-\frac12(a')^2.}
\]

Hence with `a=±epsilon f`,

\[
\boxed{
R[q_\pm]
=-\frac{\epsilon^2}{2}(f')^2+O(\epsilon^3),
}
\]

which is nonzero for a generic nonconstant TT profile.

Therefore

\[
\boxed{
\texttt{REFUTED (conditional): fixed-midpoint exponential soldering is not by itself a map into the time-symmetric vacuum ADM constraint surface.}
}
\]

The same benchmark sharpens the fixed-s inverse-soldering case.  Let a plus metric have the generic expansion

\[
q_+=I+\epsilon H+\epsilon^2c+O(\epsilon^3)
\]

and suppose it has been corrected so that its time-symmetric scalar constraint holds through second order:

\[
L c+R^{(2)}[H]=0.
\]

For fixed soldering `s=I`,

\[
q_-=q_+^{-1}
=I-\epsilon H+\epsilon^2(H^2-c)+O(\epsilon^3).
\]

Its scalar residual is

\[
\begin{aligned}
\mathcal R_-^{(2)}
&=L(H^2-c)+R^{(2)}[-H]\\
&=L(H^2)+2R^{(2)}[H].
\end{aligned}
\]

For the TT profile above, the exact exponential identity implies

\[
\frac12L(H^2)+R^{(2)}[H]
=-\frac12(f')^2,
\]

and therefore

\[
\boxed{
\mathcal R_-^{(2)}=-(f')^2\neq0
}
\]

generically.

Thus

\[
\boxed{
\texttt{REFUTED (conditional): fixed-s inverse-soldering does not generically map a time-symmetric vacuum plus initial datum into another time-symmetric vacuum datum obeying the same ADM scalar constraint.}
}
\]

This is a genuine no-go for the **strong two-constraint-preserving-readout subclass**, but it is **not a no-go for the current graph-master completion**, because the latter deliberately does not give the two readout metrics their own Einstein constraints.

Dynamic midpoint/soldering survives this conditional test.  A common `O(epsilon^2)` midpoint correction can repair the scalar residual.  For example, with

\[
q_0=I+2\epsilon^2\psi(z)I+O(\epsilon^3),
\]

the conformal common term contributes

\[
L(2\psi I)=-4\psi''.
\]

For the exponential TT benchmark, scalar-flatness through `O(epsilon^2)` requires

\[
\boxed{
\psi''=-\frac18(f')^2.
}
\]

Status: `PROVED_HERE` as a local benchmark equation.

Thus a **dynamic** midpoint can absorb the normal repair, at the expected cost of an elliptic/boundary prescription.  This does not yet select its tangential/common part and does not prove a full dynamic-soldering completion.

Status: `CONJECTURE` beyond this benchmark.

The main research consequence is that the frontier must be reformulated.  We need two separate objects:

\[
\boxed{
\iota:\mathcal P_{red}\to\mathcal C_{parent}
}
\]

whose normal curvature is fixed by the parent constraints, and

\[
\boxed{
r_\pm:\mathcal C_{parent}\to\mathrm{Met}
}
\]

whose nonlinear Hessians encode the physical two-sheet reconstruction.

The next selector for `r_±` must come from **readout geometry** (inverse/dynamic soldering, Born/JSG structure, equivariance, own-sheet causality, Kerr/weak-field benchmarks, and ultimately HDA/Dirac consistency of the composed action), not from silently imposing a second Einstein constraint on the readout target.

---

## 1. Parent constraint curvature

Let the one-parent phase space be `P` with first-class constraint map

\[
\mathcal C:P\to\mathcal V.
\]

At a regular point `z_0` on

\[
\mathcal C_{parent}:=\mathcal C^{-1}(0),
\]

define

\[
A:=D\mathcal C|_{z_0}.
\]

For a curve

\[
z(\epsilon)=z_0+\epsilon z_1+\epsilon^2z_2+O(\epsilon^3)
\]

lying in the constraint surface,

\[
Az_1=0,
\]

and

\[
\boxed{
Az_2=-\frac12D^2\mathcal C[z_1,z_1].
}
\]

Status: `PROVED_HERE` / second differentiation of the constraint equation.

This is the precise domain of the normal York solve

\[
z_{2,N}=-A^\dagger(AA^\dagger)^{-1}J_2
\]

on the regular patch.

Status: previous `PROVED_HERE`.

---

## 2. Readout map is a different map

The one-parent architecture introduces physical metrics by maps

\[
\boxed{r_\sigma:P\supset\mathcal C_{parent}\to\mathrm{Met}(M).}
\]

Matter is coupled to

\[
g_\sigma=r_\sigma(z).
\]

The master action uses auxiliary graph variables `e_sigma` satisfying

\[
e_\sigma=\mathscr E_\sigma[z,a,X]
\]

but contains only **one** Holst curvature sector.

Status: previous `PROVED_HERE` / construction definition.

Nothing in the graph equation implies

\[
\mathcal C(r_\sigma(z))=0.
\]

Indeed the expression is not even intrinsically well-typed unless the readout metric is augmented with a target momentum/extrinsic-curvature variable and the target is identified with the parent canonical phase space.

Status: `PROVED_HERE`.

Therefore applying the parent operator `A` directly to a generic metric Hessian of `r_sigma` requires extra structure.

---

## 3. Second-jet chain rule

Let

\[
\iota:x\mapsto z
\]

be a local physical section of the parent constraint/gauge system and

\[
\mathscr E_\sigma=r_\sigma\circ\iota.
\]

For

\[
x(\epsilon)=x_0+\epsilon X,
\]

write

\[
\iota(x(\epsilon))
=z_0+\epsilon z_1+\epsilon^2z_2+O(\epsilon^3).
\]

Taylor expansion yields

\[
\boxed{
\begin{aligned}
\mathscr E_\sigma(x(\epsilon))
={}&r_\sigma(z_0)
+\epsilon Dr_\sigma[z_1]\\
&+\epsilon^2\left(
Dr_\sigma[z_2]
+\frac12D^2r_\sigma[z_1,z_1]
\right)
+O(\epsilon^3).
\end{aligned}
}
\]

Status: `PROVED_HERE`.

The term `Dr_sigma[z_2]` transports the constraint-surface curvature.  The term `D^2r_sigma` is an independent jet of the readout reconstruction, subject to whatever geometric/equivariance conditions define `r_sigma`.

This is the clean separation missing from the previous shorthand.

---

## 4. When the old selector becomes valid

Suppose, additionally, that there is a target phase-space constraint map `C_tgt` and a lifted readout

\[
\widetilde r_\sigma:\mathcal C_{parent}\to P_{tgt}
\]

such that

\[
\boxed{
\mathcal C_{tgt}(\widetilde r_\sigma(z))=0
\quad\forall z\in\mathcal C_{parent}.
}
\]

Then differentiating twice produces a second-fundamental-form equation for the target readout jet.

Status: `PROVED_HERE`.

If `P_tgt=P_parent`, `C_tgt=C`, and the linearized target map is identified with the relevant parent physical tangent, this reduces to an equation of the schematic form

\[
A B_2^{readout}=-J_2.
\]

Status: `PROVED_HERE` **conditional on the added constraint-preserving-readout hypothesis**.

This is exactly the strong subclass implicitly used in the old `C_geom^strict` definition where `f_2` was declared fixed by the second fundamental form.

It is not a theorem of the generic graph-master architecture.

---

## 5. Fixed-midpoint exponential benchmark

Take coordinates `(x,y,z)` and

\[
H=\operatorname{diag}(f(z),-f(z),0).
\]

It is TT with respect to the flat metric:

\[
\operatorname{tr}H=0,
\qquad
\partial^jH_{ij}=0.
\]

Status: `PROVED_HERE`.

The fixed-midpoint exponential pair is

\[
q_\pm=e^{\pm\epsilon H}.
\]

Set `a=±epsilon f`.  Then

\[
q=\operatorname{diag}(e^a,e^{-a},1).
\]

The nonzero Christoffel symbols are

\[
\Gamma^x_{xz}=\Gamma^x_{zx}=\frac12a',
\]

\[
\Gamma^y_{yz}=\Gamma^y_{zy}=-\frac12a',
\]

\[
\Gamma^z_{xx}=-\frac12e^a a',
\qquad
\Gamma^z_{yy}=+\frac12e^{-a}a'.
\]

Direct substitution gives

\[
R_{xx}=-\frac12e^aa'',
\qquad
R_{yy}=+\frac12e^{-a}a'',
\qquad
R_{zz}=-\frac12(a')^2.
\]

Hence

\[
\boxed{R=-\frac12(a')^2.}
\]

Status: `PROVED_HERE`.

For either sheet,

\[
\boxed{R[q_\pm]= -\frac12\epsilon^2(f')^2.}
\]

Thus fixed-flat-midpoint exponential readouts are not themselves time-symmetric vacuum initial data for generic nonconstant `f`.

Status: `PROVED_HERE`.

Again, this is a no-go only if autonomous/target constraint preservation is imposed on the readouts.

---

## 6. Fixed-s inverse-soldering benchmark

Let

\[
q_+=I+\epsilon H+\epsilon^2c+O(\epsilon^3)
\]

satisfy the plus time-symmetric vacuum scalar constraint through `O(epsilon^2)`:

\[
\boxed{Lc+R^{(2)}[H]=0.}
\]

For fixed `s=I`, inverse-soldering gives

\[
q_-=q_+^{-1}
=I-\epsilon H+\epsilon^2(H^2-c)+O(\epsilon^3).
\]

Since the quadratic curvature is even,

\[
R^{(2)}[-H]=R^{(2)}[H].
\]

Thus

\[
\begin{aligned}
R_-^{(2)}
&=L(H^2-c)+R^{(2)}[H]\\
&=L(H^2)+2R^{(2)}[H].
\end{aligned}
\]

From the exact exponential calculation,

\[
\frac12L(H^2)+R^{(2)}[H]
=-\frac12(f')^2,
\]

so

\[
\boxed{R_-^{(2)}=-(f')^2.}
\]

Status: `PROVED_HERE`.

This residual is independent of which `c` solving the plus scalar constraint was chosen, because all such changes lie in `ker L` and cancel in the displayed reduction.

Therefore fixed-s inverse-soldering is not a map from generic time-symmetric vacuum plus data to time-symmetric vacuum minus data satisfying the same scalar constraint.

Status: `REFUTED` for that strong subclass.

---

## 7. Dynamic midpoint repair

Allow the common midpoint to carry an `O(epsilon^2)` correction.  In the TT benchmark take

\[
q_0=I+2\epsilon^2\psi I+O(\epsilon^3).
\]

The linear scalar-curvature operator on the common correction is

\[
L(2\psi I)=-4\Delta\psi.
\]

For `psi=psi(z)` this is

\[
-4\psi''.
\]

To cancel the fixed-exponential residual

\[
-\frac12(f')^2,
\]

one needs

\[
\boxed{-4\psi''=+\frac12(f')^2}
\]

or

\[
\boxed{\psi''=-\frac18(f')^2.}
\]

Status: `PROVED_HERE`.

With a fixed boundary/zero-mode prescription this is an elliptic normal repair.  It illustrates why a **dynamic** soldering/midpoint can survive a constraint-preserving subclass even though a fixed midpoint does not.

Status: `PROVED_HERE` for this benchmark; global/general existence is `OPEN`.

---

## 8. Consequence for inverse-soldering and exponential language

The identities

\[
g_-=s^Tg_+^{-1}s
\]

and

\[
g_\pm=g_0\exp(\pm X)
\]

remain valid and useful as reconstruction languages.

Status: previous `PROVED_HERE` locally where the required inverses/logarithms exist.

What is refuted is the stronger interpretation that **fixed** `s` or a **fixed flat midpoint** automatically maps one parent GR constraint solution to another such solution at nonlinear order.

This distinction is essential because the current one-parent graph architecture does not require that stronger property.

---

## 9. Corrected research fork

There are now two clean branches.

### Branch A — generic physical readout graph

One parent canonical state satisfies the one parent constraints.  The physical metrics are auxiliary/reconstructed readouts and do not carry autonomous Einstein constraints.

Then the second fundamental form determines the parent embedding curvature, but not the entire nonlinear Hessian of `r_±`.

Status: current preferred architecture.

### Branch B — constraint-preserving readout subclass

Demand that each readout lift to a target canonical state satisfying the same parent constraint map.

Then the old normal selector applies, but fixed-midpoint exponential and fixed-s inverse-soldering already fail the displayed generic TT benchmark.

Status: mathematically legitimate stronger subclass, presently disfavored by the no-go above.

---

## 10. New P0

The next question is no longer

\[
A B_2^{readout}=-J_2
\]

for an arbitrary physical metric reconstruction.

It is:

\[
\boxed{
\text{construct/select }D^2r_\pm
\text{ while preserving Diff equivariance, one-parent HDA/Dirac closure, zero new DOF, and Janus benchmarks.}
}
\]

The natural candidates are still dynamic inverse-soldering / exponential midpoint / Born--JSG geometry, but they must be tested as **readout maps**, not as secretly independent Einstein metrics.

A particularly sharp next calculation is to derive the quadratic intrinsic Hessian of dynamic inverse-soldering with

\[
s=s_0+\epsilon^2s_2+\cdots
\]

and ask which part of `s_2` is fixed by:

1. involutivity/deck symmetry;
2. Diff/Lorentz equivariance;
3. the source-chain-rule action;
4. Kerr/JSG grading;
5. local HDA/Dirac closure.

If these still leave a horizontal common modulus, that is the genuine predictivity gap to report to J.-P. Petit.

---

## 11. Claim-status summary

### `PROVED_HERE`

1. Parent constraint curvature and physical-readout Hessian are distinct second-jet objects.
2. For `E_sigma=r_sigma circ iota`, the readout second coefficient is `Dr_sigma[z_2] + (1/2)D^2r_sigma[z_1,z_1]`; only `z_2` is directly fixed by the parent constraint equation.
3. The generic graph-master action gives no autonomous Einstein constraint for the auxiliary readout coframes because they carry no EH/Holst curvature kinetic term.
4. The old selector `A B_2=-J_2` applies to the parent constraint embedding, or conditionally to an explicitly constraint-preserving readout lift, but not universally to a generic readout metric.
5. For `q=diag(e^a,e^-a,1)`, `R=-(a')^2/2` exactly.
6. Fixed-flat-midpoint exponential readouts fail the time-symmetric vacuum scalar constraint at `O_2` for generic TT profile if target constraint preservation is imposed.
7. Fixed-s inverse-soldering fails to map generic time-symmetric vacuum plus data to same-constraint minus data at `O_2`; the residual for the displayed TT profile is `-(f')^2`.
8. A dynamic common midpoint can cancel the displayed scalar residual by the elliptic equation `psi''=-(f')^2/8`.

### `KNOWN_THEOREM`

1. Second-jet chain rule for a composed smooth map.
2. Second fundamental form of a regular constraint level set fixes the normal acceleration of curves in that level set, not the Hessian of an arbitrary observable/readout on it.

### `REFUTED`

1. `A B_2^{candidate}=-J_2` is a universal necessary condition for every physical readout Hessian in the generic one-parent graph architecture.
2. The common `c_2` appearing in a convenient normal-graph readout ansatz may be silently identified with the entire generic nonlinear readout Hessian.
3. In the stronger constraint-preserving-readout subclass, fixed-flat-midpoint exponential soldering is sufficient at `O_2`.
4. In the same stronger subclass, fixed-s inverse-soldering generically maps one time-symmetric vacuum constraint solution to another.

### `CONJECTURE`

1. Dynamic midpoint/inverse-soldering can provide the needed physical readout Hessian in the generic graph architecture while preserving the already-tested one-parent closure and zero-DOF properties.
2. Born/JSG/Kerr information can reduce or remove the remaining intrinsic readout-Hessian freedom.

### `OPEN`

1. Explicit dynamic-soldering Hessian `D^2r_±` and its remaining free components.
2. Whether one-parent HDA/Dirac closure constrains those intrinsic readout-Hessian components beyond Diff equivariance and matter covariance.
3. Kerr/JSG selection of the surviving common/even Hessian.
4. Curved/strong-field/global/zero-mode extension and eventual QFT tests.
