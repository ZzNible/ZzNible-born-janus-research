# All-order equivariant Dirac-master closure theorem — 30 iterations

**Date:** 2026-09-10

## Executive result

After many perturbative passes, the local Born–Janus program has accumulated several exact auxiliary pieces: graph-master source chain rule, source-target embedding/Stückelberg transport, nonlinear section equivalence, and curvature-free compatibility.  The natural question is whether one can now state an **all-order theorem** explaining when further order-by-order HDA calculations become unnecessary.

Yes — conditionally, and the condition is very sharp.

Let an extended canonical system carry **one** parent Diff/Lorentz first-class constraint set `C_A` and a regular second-class auxiliary set `Theta_alpha`.  Suppose the auxiliary constraint surface is invariant under the same parent gauge algebra:

\[
\boxed{
\{C_A,\Theta_\alpha\}
=R_{A\alpha}{}^\beta\Theta_\beta.
}
\]

Let

\[
\Delta_{\alpha\beta}
:=\{\Theta_\alpha,\Theta_\beta\}
\]

be invertible on the declared patch.  Then the Dirac bracket of the parent generators is

\[
\{C_A,C_B\}_D
=\{C_A,C_B\}
-\{C_A,\Theta_\alpha\}
(\Delta^{-1})^{\alpha\beta}
\{\Theta_\beta,C_B\}.
\]

The correction is quadratic in `Theta` and therefore vanishes on the reduced surface.  Consequently, if before reduction

\[
\boxed{
\{C_A,C_B\}=f_{AB}{}^C C_C
+S_{AB}{}^\alpha\Theta_\alpha,
}
\]

then after Dirac reduction

\[
\boxed{
\{C_A,C_B\}_D\approx f_{AB}{}^C C_C.
}
\]

This is exact and all order.

Applied to Born–Janus, it yields a powerful sufficient theorem:

> **If** one constructs an exact extended graph-master action with one diagonal parent Diff/Lorentz action, exact equivariant readouts `E_±`, and only regular equivariant zero-DOF auxiliary graph/section/compatibility constraints, **then the reduced theory has the same single first-class parent gauge algebra to all orders.** No separate `O_3,O_4,...` HDA anomaly can arise from those auxiliaries.

This does not yet prove the Born–Janus completion because the hard remaining assumption is precisely the existence of the exact equivariant nonlinear physical readout functional in the required class.

But it changes the research strategy.  The perturbative `O_3` cocycle is no longer the ultimate object.  It is a **jet-level integrability test for whether the candidate readout jets can belong to one exact equivariant master action**.

The complete local problem can now be stated as:

\[
\boxed{
\text{construct an exact equivariant }E_-\text{ (with }E_+\text{ reference) whose jets satisfy the known physical constraints.}
}
\]

If that exact map exists and its auxiliary realization is regular/equivariant, HDA closure follows automatically by the theorem above.

Conversely, an `O_3` cocycle failure proves that no such exact equivariant master readout can have the proposed lower jets in the declared class.

This is a real reorganization of the project: **all-order gauge closure is reduced to exact equivariant readout existence + regular auxiliary reduction**, rather than an infinite list of unrelated HDA calculations.

---

# Iteration 1 — Abstract extended phase space

Let

\[
(\Gamma_{ext},\Omega_{ext})
\]

be an extended canonical phase space containing the one parent gravitational/matter system plus auxiliary readout/embedding/localizer/compatibility variables.

Let

\[
C_A\approx0
\]

be the single parent first-class gauge set before auxiliary reduction.

**Status:** setup/definition.

---

# Iteration 2 — Regular second-class auxiliary set

Let

\[
\Theta_\alpha\approx0
\]

collect the regular auxiliary constraints.

Assume

\[
\boxed{
\Delta_{\alpha\beta}
=\{\Theta_\alpha,\Theta_\beta\}
}
\]

is invertible on the declared local patch.

**Status:** definition/regularity assumption.

This is exactly the type of rank condition already checked for the localizer and compatibility blocks on the nonzero-mode patch.

---

# Iteration 3 — Gauge invariance of the auxiliary surface

Assume the same parent gauge flow preserves the auxiliary constraint surface:

\[
\boxed{
\{C_A,\Theta_\alpha\}
=R_{A\alpha}{}^\beta\Theta_\beta.
}
\]

**Status:** equivariance condition.

This is the canonical expression of “graph/localizer/compatibility constraints are diagonal-Diff/Lorentz covariant.”

---

# Iteration 4 — Dirac bracket

The Dirac bracket is

\[
\boxed{
\{F,G\}_D
=\{F,G\}
-\{F,\Theta_\alpha\}
(\Delta^{-1})^{\alpha\beta}
\{\Theta_\beta,G\}.
}
\]

**Status:** `KNOWN_THEOREM`.

---

# Iteration 5 — Apply the Dirac bracket to two parent generators

Set `F=C_A`, `G=C_B`:

\[
\{C_A,C_B\}_D
=\{C_A,C_B\}
-\{C_A,\Theta_\alpha\}
(\Delta^{-1})^{\alpha\beta}
\{\Theta_\beta,C_B\}.
\]

**Status:** direct substitution.

---

# Iteration 6 — Use equivariance

By Iteration 3,

\[
\{C_A,\Theta_\alpha\}=R_{A\alpha}{}^\gamma\Theta_\gamma,
\]

and similarly

\[
\{\Theta_\beta,C_B\}
=-R_{B\beta}{}^\delta\Theta_\delta.
\]

Therefore the Dirac correction is proportional to

\[
\Theta_\gamma(\Delta^{-1})^{\alpha\beta}\Theta_\delta.
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Dirac correction vanishes on the auxiliary surface

Hence

\[
\boxed{
\{C_A,C_B\}_D
\approx
\{C_A,C_B\}
}
\]

on `Theta=0`.

**Status:** `PROVED_HERE`.

This is exact; no perturbative order was used.

---

# Iteration 8 — Allow closure modulo auxiliary constraints before reduction

The extended generators need only close as

\[
\boxed{
\{C_A,C_B\}
=f_{AB}{}^C C_C
+S_{AB}{}^\alpha\Theta_\alpha.
}
\]

The auxiliary term vanishes on the final reduced surface.

**Status:** definition of weak first-class closure.

---

# Iteration 9 — All-order reduced closure theorem

Combining Iterations 7–8,

\[
\boxed{
\{C_A,C_B\}_D
\approx
f_{AB}{}^C C_C.
}
\]

**Status:** `PROVED_HERE` from the Dirac formula.

Thus regular equivariant second-class elimination preserves the single parent first-class algebra exactly.

---

# Iteration 10 — Constraint-count consequence

If the auxiliary second-class set removes precisely the auxiliary phase-space dimensions added and no new parent first-class generator is introduced, the physical gravitational DOF count is unchanged.

**Status:** `KNOWN_THEOREM` Dirac counting + current algebraic result.

This globalizes in perturbative order the local count already checked explicitly through `O_2` for the regular patch.

---

# Iteration 11 — Graph constraint equivariance

For an auxiliary physical readout coframe `e_sigma` and an exact parent readout functional `E_sigma[z]`, define the graph constraint

\[
\boxed{
\Theta_{graph,\sigma}:=e_\sigma-E_\sigma[z].
}
\]

If `E_sigma` is equivariant under the one parent gauge action,

\[
\delta_\xi E_\sigma[z]
=\mathcal L_\xi E_\sigma[z]
\]

(with Lorentz action included for coframes), then

\[
\delta_\xi\Theta_{graph,\sigma}
=\mathcal L_\xi\Theta_{graph,\sigma}.
\]

**Status:** `PROVED_HERE`.

Thus the graph constraint surface is gauge invariant.

---

# Iteration 12 — Graph-master variation gives exact source chain rule

Use a multiplier term schematically

\[
S_{graph}
=\sum_\sigma\int\Lambda_\sigma\cdot(e_\sigma-E_\sigma[z]).
\]

Eliminating `Lambda,e_sigma` gives

\[
\boxed{
S_{red}
=S_H[z]
+S_m^+[E_+[z],\psi_+]
+S_m^-[E_-[z],\psi_-]
}
\]

and parent variation

\[
\boxed{
\delta_zS_{red}
=\delta S_H
+(DE_+)^\dagger\tau_+
+(DE_-)^\dagger\tau_-.
}
\]

**Status:** previous/current `PROVED_HERE`.

So variational integrability and source chain rule are automatic once the exact graph exists.

---

# Iteration 13 — No direct matter-matter interaction is required

The reduced action remains the sum of two own-sheet matter actions evaluated on two induced readouts of the same parent state.

No primitive term

\[
S_{cross}[\psi_+,\psi_-]
\]

is needed to produce the cross-source backreaction.

**Status:** previous/current `PROVED_HERE`.

This preserves the own-sheet matter-minimality architecture.

---

# Iteration 14 — Compatibility block fits the theorem

For connection-blind matter,

\[
S_{comp}=\int B_I\wedge T_-^I
\]

has exact auxiliary equations

\[
B=0,
\qquad
\varpi_-=\omega[e_-]
\]

on a nondegenerate patch and

\[
\iota^*\Omega_{comp}=0.
\]

Status: previous `PROVED_HERE`.

Its constraint surface is Lorentz/Diff equivariant because `T_-` is covariant and `B` transforms tensorially.

Therefore it satisfies the hypothesis of the all-order Dirac theorem.

**Status:** `PROVED_HERE` application.

---

# Iteration 15 — Embedding/Stückelberg sector fits the theorem even more strongly

The embedding constraints

\[
J_\mu=P_\mu-K_\mu
\]

are first class by the exact Maurer–Cartan identity and add zero physical DOF.

Status: previous `PROVED_HERE`.

They need not be included in the second-class set until a section gauge is chosen.  After regular gauge fixing, the gauge-fixing pairs are second class and preserve brackets of embedding-independent observables as already proved.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 16 — Nonlinear York–CMC section family fits geometrically

The constructed relative York–DeTurck/CMC section functions are natural under common source Diff and have a strongly elliptic FP operator on the regular nonzero-mode patch.

Status: previous `PROVED_HERE`.

Thus, as a **geometric gauge-section family**, they satisfy the required equivariance of the auxiliary surface.

**Status:** `PROVED_HERE`.

What remains open is exact equality between this geometric family and a final coefficient-complete local 4D multiplier/Legendre representative.

---

# Iteration 17 — Exact readout equivariance is the real missing hypothesis

If the nonlinear physical readout functional itself satisfies

\[
\boxed{
E_\sigma[g\cdot z]
=g\cdot E_\sigma[z]
}
\]

for the one parent Diff/Lorentz action, then its graph is invariant and all the auxiliary machinery can be reduced without breaking the parent algebra.

**Status:** `PROVED_HERE` conditional theorem.

Existence of such an exact nonlinear `E_-` with all required physical properties remains `CONJECTURE`.

---

# Iteration 18 — Why a reduced nonlocal readout is not automatically enough

A gauge-fixed spatial pseudodifferential map

\[
F_S: \mathcal P_{red}\to\mathrm{Met}(\Sigma)
\]

can be perfectly well defined on one slice and still fail to admit an exact spacetime/source-target equivariant extension with acceptable Legendre properties.

**Status:** `PROVED_HERE` logical distinction, supported by previous finite-jet/off-slice no-gos.

Therefore one cannot invoke the all-order theorem merely from the existence of `F_S`.

---

# Iteration 19 — Reference-leaf extension solves local gauge equivariance but not full spacetime locality

On a regular parent gauge patch, the exact reference-leaf construction

\[
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s)
\]

is exactly equivariant along the known reference gauge leaves.

Status: previous `PROVED_HERE`.

Thus it provides a local **canonical equivariant extension** of the reduced readout.

But it is spatially pseudodifferential/section based and is not automatically a manifest local spacetime tensor functional.

**Status:** previous/current `PROVED_HERE` scope distinction.

---

# Iteration 20 — Consequence for the perturbative `O_3` calculation

If the proposed lower jets `f_1,f_2` and candidate `f_3` are Taylor coefficients of one exact equivariant `E_-` satisfying the master-action regularity assumptions, then `O_3` closure is not an independent miracle: it follows from the all-order theorem.

**Status:** `PROVED_HERE` conditional statement.

Therefore the explicit `O_3` residual is best interpreted as an **integrability obstruction to embedding the known jets into such an exact master readout**.

---

# Iteration 21 — What an `O_3` failure means now

If the source-rich `Q^2P` residual fails the finite-difference/cross-slot conditions derived in the preceding passes, then no cubic `f_3` in the declared configuration-only class can make the jets compatible with one exact equivariant master readout.

\[
\boxed{
O_3\text{ cocycle failure}
\Rightarrow
\texttt{REFUTED: exact equivariant master readout with those lower jets/class assumptions.}
}
\]

**Status:** `PROVED_HERE` as interpretation of the established no-go criterion.

---

# Iteration 22 — What an `O_3` PASS means now

If the cubic residual admits a symmetric pseudodifferential `f_3` satisfying all Ward/curl/cross-slot conditions, then one more jet of the exact master readout exists formally.

It still does not prove convergence/all-order existence.

**Status:** `PROVED_HERE`.

Thus an `O_3` PASS is evidence of formal integrability, not yet the final action.

---

# Iteration 23 — Formal recursive extension

At each perturbative order `n`, exact equivariance and first-class closure produce a linear equation for the new readout/descriptor jet with a source built from lower jets.

If every such source lies in the appropriate geometric range and the resulting jets satisfy Schwarz/equivariance integrability, one obtains a formal power series for `E_-`.

**Status:** `PROVED_HERE` as formal recursive structure; all-order solvability/convergence `CONJECTURE`.

The all-order Dirac theorem then guarantees gauge closure of the formal master system order by order.

---

# Iteration 24 — Distinguish three existence levels

The project must now distinguish:

\[
\boxed{
\begin{array}{ll}
\text{jet existence} & \text{finite-order }f_n\text{ solve the obstruction equations},\\
\text{formal existence} & \text{all jets exist as a formal series},\\
\text{analytic/global existence} & \text{series/function defines a regular readout on an open physical domain}.
\end{array}}
\]

**Status:** `PROVED_HERE` methodological distinction.

No finite-order PASS is promoted to the third level.

---

# Iteration 25 — Single gauge group theorem

Because the graph, compatibility and section surfaces are all equivariant under the **same** parent gauge action, their reduction does not generate an independent `Diff_-` or `Lorentz_-` gauge orbit.

**Status:** `PROVED_HERE` by the exact Dirac reduction theorem under its hypotheses.

This formalizes the repeated perturbative conclusion that the second readout does not require a second gauge group.

---

# Iteration 26 — One-graviton theorem under regular auxiliary realization

If the only extra variables belong to regular first-class Stückelberg pairs that gauge out completely or to regular second-class auxiliary pairs eliminated by `Theta`, and the only kinetic gravitational sector is the one parent Holst/ADM sector, then no second independent spin-2 canonical pair appears after reduction.

**Status:** `PROVED_HERE` by exact phase-space counting under the stated assumptions.

This is an all-order structural statement; it does not establish Hamiltonian boundedness.

---

# Iteration 27 — Matter sectors remain independent canonical sectors

If the auxiliary second-class constraints are gravitational/readout/section constraints and do not identify `psi_+` with `psi_-`, their elimination leaves two independent matter phase spaces.

Status: previous `PROVED_HERE` in the graph reductions.

The parent chain rule couples their stresses gravitationally without imposing direct matter identification.

**Status:** `PROVED_HERE`.

---

# Iteration 28 — QFT is still not solved

Exact classical first-class closure and one-graviton counting do not imply positive quantum spectrum, vacuum stability, unitarity, or soft-graviton consistency.

**Status:** `PROVED_HERE` scope discipline / standard logical distinction.

The previous QFT no-gos remain untouched.

---

# Iteration 29 — New architecture theorem

The surviving program can now be summarized as a conditional mathematical theorem:

\[
\boxed{
\begin{array}{c}
\text{one exact parent Diff/Lorentz Hamiltonian system}\\
+\ \text{two exact equivariant physical readout graphs}\\
+\ \text{regular equivariant zero-DOF auxiliaries}\\
\Downarrow\\
\text{one exact reduced first-class gauge algebra + chain-rule sources + no second gravitational pair.}
\end{array}}
\]

**Status:** `PROVED_HERE` as a conditional theorem.

The nontrivial open premise is the exact readout graph, not the Dirac algebra once that premise is met.

---

# Iteration 30 — Updated highest-value target

The project should pursue two routes in parallel but not confuse them:

1. **falsification route:** continue the explicit `O_3` source-rich finite-difference/curl test; one failure kills the current jet class quickly;
2. **construction route:** build an exact equivariant source-target readout functional/master graph whose Taylor jets reproduce all existing PASSes.

If route 2 succeeds, the theorem above replaces the need for separate `O_4,O_5,...` HDA calculations as gauge-closure proofs; those higher-order expansions become regression tests instead.

**Status:** `PROVED_HERE` as strategic consequence.

---

## Status ledger

### `PROVED_HERE`

- Regular equivariant second-class reduction preserves the one parent first-class algebra exactly under the Dirac bracket.
- An exact equivariant readout graph is invariant under the same parent gauge action.
- Graph-master elimination yields the exact chain-rule source and needs no direct matter-matter action.
- Compatibility, embedding and geometric York–CMC section pieces fit the hypotheses of the theorem on their declared regular patches.
- Conditional on an exact equivariant nonlinear readout, one parent gauge closure and no-second-pair counting hold to all perturbative orders.
- An `O_3` obstruction is therefore an integrability obstruction to an exact master readout, not an unrelated algebra anomaly.

### `KNOWN_THEOREM`

- Dirac bracket for regular second-class constraints.
- Standard first-/second-class phase-space counting.

### `REFUTED`

- “Even after an exact equivariant regular master readout is constructed, every perturbative order could independently generate a new auxiliary HDA anomaly.”  Not from equivariant regular second-class reduction; the algebra descends exactly.
- “An arbitrary reduced spatial readout already proves the premise of the all-order theorem.”  It still needs an exact acceptable equivariant extension/master realization.

### `CONJECTURE`

- The current reduced Born–Janus readout jets extend to one exact equivariant nonlinear source-target readout with the required Legendre/regularity properties.
- The formal jet recursion converges or defines a genuine smooth map on a useful open physical domain.

### `OPEN`

- Explicit `O_3` residual/cocycle result.
- Exact nonlinear readout functional/master graph.
- Global/zero-mode/boundary realization.
- Hamiltonian boundedness and all QFT questions.
