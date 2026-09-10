# Dirac spin-current matter and the compatibility block — 30-iteration pass

**Date:** 2026-09-10

## Executive result

The exact compatibility-elimination theorem had so far been proved only for connection-blind matter such as KG, where variation with respect to the auxiliary minus spin connection gives directly `B=0`.

Dirac matter is the first serious extension because the own-sheet fermion action depends explicitly on the spin connection.  The `varpi_-` equation becomes

\[
\boxed{
\mathcal L_{e_-}(B)+J_{spin,-}=0,
}
\]

so generically

\[
\boxed{B\neq0.}
\]

At first sight this looks dangerous: the compatibility presymplectic potential contains `B wedge delta e_-`, so one might think a new matter-dependent gravitational canonical pair appears.

A full elimination audit shows that this conclusion is too quick.

Consider

\[
\boxed{
S_{aux+D}
=\int B_I\wedge T_-^I(e_-,\varpi_-)
+S_D[e_-,\varpi_-,\psi_-]
}
\]

with **no curvature term** for `varpi_-`.

The exact auxiliary equations are:

\[
\boxed{T_-^I=0}
\]

from `delta B`, hence on a nondegenerate coframe patch

\[
\boxed{\varpi_-=\omega[e_-],}
\]

and

\[
\boxed{B=-\mathcal L_{e_-}^{-1}J_{spin,-}}
\]

from `delta varpi_-`.

Substituting the unique torsion-free solution into the **action** gives

\[
\boxed{
S_{aux+D}^{red}
=S_D[e_-,\omega[e_-],\psi_-],
}
\]

because `B wedge T_-` vanishes identically on the `T_-=0` graph.

Thus the compatibility formulation is classically equivalent, on the regular patch, to ordinary torsion-free tetrad Dirac matter coupled to the reconstructed readout coframe.  It introduces **no independent `varpi_-` kinetic pair and no extra propagating Lorentz connection DOF**.

The nonzero `B` is a reaction multiplier carrying the fermionic spin-current load required to enforce torsion-free compatibility; it is not a propagating field.

The apparent extra presymplectic term `B wedge delta e_-` must not be analyzed in isolation.  The pullback of the **total** presymplectic potential, including the `varpi_-` variation of the Dirac action, equals the presymplectic potential obtained by varying the reduced torsion-free Dirac action.  Any matter-dependent momentum shift is therefore the standard one induced by using `omega[e]`; it can modify canonical coordinates but does not add a new pair.

This extends the compatibility PASS substantially:

\[
\boxed{
\text{Dirac spin current does not by itself force a second kinetic Lorentz connection.}
}
\]

What remains open is the **full one-parent scalar/HDA closure with Dirac canonical constraints**, including the fermionic second-class constraints and the chain rule through the minus readout.  But the compatibility block itself is no longer the obstruction.

---

# Iteration 1 — Dirac own-sheet action

Take a standard tetrad Dirac action on the minus readout,

\[
S_D[e_-,\varpi_-,\psi_-].
\]

Its covariant derivative contains the Lorentz spin connection,

\[
D\psi=d\psi+\frac14\varpi^{IJ}\gamma_{IJ}\psi.
\]

**Status:** `KNOWN_THEOREM` / standard tetrad Dirac coupling.

---

# Iteration 2 — Dirac matter sources the spin connection

Define the spin-current 3-form by

\[
\boxed{
\delta_{\varpi}S_D
=\int J_{IJ}\wedge\delta\varpi^{IJ}
}
\]

up to convention-dependent numerical factors.

For generic fermion configurations,

\[
J_{IJ}\neq0.
\]

**Status:** `KNOWN_THEOREM`.

Therefore the previous KG equation `L_e(B)=0` is modified.

---

# Iteration 3 — Full compatibility + Dirac block

Use

\[
\boxed{
S_{aux+D}
=\int B_I\wedge(de_-^I+\varpi_-^I{}_J\wedge e_-^J)
+S_D[e_-,\varpi_-,\psi_-].
}
\]

There is no `R[varpi_-)` term.

**Status:** definition of the minimal extension.

---

# Iteration 4 — Variation with respect to `B`

The `B` equation is unchanged by Dirac matter:

\[
\boxed{T_-^I=0.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Unique torsion-free auxiliary connection

For a nondegenerate coframe and Lorentz-compatible connection, `T_-=0` fixes

\[
\boxed{\varpi_-=\omega[e_-]}
\]

uniquely in the torsion-free class.

**Status:** `KNOWN_THEOREM`.

No independent connection initial datum remains.

---

# Iteration 6 — Variation with respect to `varpi_-`

The compatibility term contributes the algebraic map

\[
\mathcal L_{e_-}(B)_{IJ}
\propto e_{-[J}\wedge B_{I]}.
\]

Adding the Dirac spin current gives

\[
\boxed{
\mathcal L_{e_-}(B)+J_{spin,-}=0.
}
\]

**Status:** `PROVED_HERE` up to the fixed convention/normalization of `J_spin`.

---

# Iteration 7 — Solve for the multiplier

The project previously proved that `L_e` is an isomorphism on the 24 local components for a nondegenerate coframe.

Therefore

\[
\boxed{
B=-\mathcal L_{e_-}^{-1}J_{spin,-}.
}
\]

**Status:** `PROVED_HERE` using the earlier algebraic invertibility theorem.

Thus `B` is nonzero but algebraically determined.

---

# Iteration 8 — No differential equation for `B`

The equation in Iteration 7 contains no derivative of `B`.

Hence `B` has no independent Cauchy datum.

**Status:** `PROVED_HERE`.

It is a reaction multiplier, not a propagating matter or gravity mode.

---

# Iteration 9 — No kinetic equation for `varpi_-`

Because the action contains no curvature `R[varpi_-)`, there is no `d varpi_-` kinetic term from the compatibility block.

Dirac matter contains `varpi_-` algebraically inside `D psi`; it does not produce a curvature kinetic term for the connection.

**Status:** `PROVED_HERE` / standard Dirac structure.

Thus `varpi_-` also carries no independent connection wave mode.

---

# Iteration 10 — Eliminate auxiliaries at the action level

First solve

\[
T_-=0
\quad\Rightarrow\quad
\varpi_-=\omega[e_-].
\]

Then on this graph

\[
B_I\wedge T_-^I=0
\]

identically, regardless of the nonzero algebraic value of `B`.

Therefore

\[
\boxed{
S_{aux+D}^{red}
=S_D[e_-,\omega[e_-],\psi_-].
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 11 — Interpretation

The reduced action is simply the standard **torsion-free** tetrad Dirac action, not Einstein–Cartan with an independently dynamical connection.

**Status:** `PROVED_HERE` by exact elimination.

The multiplier `B` absorbs the spin-current reaction needed to maintain the imposed torsion-free connection.

---

# Iteration 12 — Distinguish from Einstein–Cartan torsion

If `varpi` were the gravitational Palatini connection varied in an Einstein–Cartan action, fermionic spin current would generically source torsion.

Status: `KNOWN_THEOREM`.

Here `varpi_-` is only a **readout compatibility auxiliary**, and `T_-=0` is imposed by `B`.  The spin current therefore fixes the reaction multiplier `B` instead of generating an independent torsional connection branch.

**Status:** `PROVED_HERE` distinction.

---

# Iteration 13 — Apparent presymplectic danger

Variation of the compatibility term contains a potential contribution

\[
\boxed{\theta_{comp}=B_I\wedge\delta e_-^I}
\]

up to sign/convention.

Since now `B!=0`, unlike the KG case,

\[
\iota^*\theta_{comp}\neq0
\]

generically if considered **alone**.

**Status:** `PROVED_HERE`.

This is why a separate Dirac audit was necessary.

---

# Iteration 14 — Do not reduce presymplectic pieces separately

For an action with auxiliaries eliminated by their equations, the reduced presymplectic structure is obtained from the pullback of the **total** variational potential, equivalently from varying the fully reduced action.

**Status:** `KNOWN_THEOREM` in covariant/canonical auxiliary elimination under regularity assumptions.

Therefore `theta_comp` alone is not the physical reduced symplectic potential.

---

# Iteration 15 — Reduced variational identity

Let

\[
S_{red}[e,\psi]
:=S[e,\varpi_*(e),B_*(e,\psi),\psi].
\]

Then

\[
\delta S_{red}
=\left.\delta S\right|_*
+\left.\frac{\delta S}{\delta\varpi}\right|_*\delta\varpi_*
+\left.\frac{\delta S}{\delta B}\right|_*\delta B_*.
\]

The last two terms vanish by the auxiliary equations.

Thus

\[
\boxed{
\delta S_{red}
=\left.\delta S\right|_{aux\ shell}.
}
\]

**Status:** `PROVED_HERE` / standard chain rule for elimination.

---

# Iteration 16 — Total potential equals reduced torsion-free Dirac potential

Since

\[
S_{red}=S_D[e,\omega[e],\psi],
\]

the pullback of the total symplectic potential differs from the standard reduced torsion-free Dirac potential at most by an exact field-space/boundary variation associated with integration-by-parts convention.

**Status:** `PROVED_HERE` under the usual local variational equivalence conventions.

Thus the nonzero `B delta e` term is accompanied/canceled/reorganized by the spin-connection variation terms from `S_D` when the full reduction is performed.

---

# Iteration 17 — No new phase-space dimension

The reduced action contains the existing readout coframe (itself a function of the one parent gravity state) and the Dirac field, but no independent `varpi_-` or `B` kinetic variable.

Therefore

\[
\boxed{\Delta N_{phys}^{compat+Dirac}=0}
\]

relative to ordinary torsion-free Dirac matter coupled to the given readout.

**Status:** `PROVED_HERE` phase-space-count statement.

---

# Iteration 18 — Matter-dependent canonical momentum shifts are allowed

When `omega[e]` is substituted, the reduced first-order Dirac action may shift the momentum conjugate to tetrad/triad variables by fermion bilinears, depending on canonical convention.

Status: `KNOWN_THEOREM` / standard fermion-gravity canonical phenomenon.

Such a shift changes Darboux coordinates but not the number of canonical pairs.

**Status:** `PROVED_HERE`.

It must be included in a future explicit Dirac HDA calculation.

---

# Iteration 19 — Chain rule to the one parent gravity state

The minus coframe is still a readout

\[
e_-=E_-[z].
\]

After compatibility elimination, the minus Dirac action is

\[
S_D[E_-[z],\omega[E_-[z]],\psi_-].
\]

Its parent variation is the full functional chain rule through both the coframe and its induced torsion-free connection.

**Status:** `PROVED_HERE`.

No independent variation of `varpi_-` survives after reduction.

---

# Iteration 20 — Own-sheet Dirac minimality is preserved

For fixed readout geometry, varying `psi_-` gives the ordinary torsion-free Dirac equation in `g_-`.

**Status:** `KNOWN_THEOREM` + current reduction.

Therefore the compatibility multiplier does not introduce a direct plus/minus matter interaction into the fermion equation.

---

# Iteration 21 — One Lorentz group remains

The full auxiliary action is covariant under the same parent Lorentz transformation acting on `e_-`, `varpi_-`, `B` and `psi_-`.

After eliminating `B,varpi_-`, this becomes the standard Lorentz covariance of the torsion-free Dirac action.

**Status:** `PROVED_HERE`.

No independent `Lorentz_-` gauge orbit is required.

---

# Iteration 22 — Compatibility Gauss reaction with spin current

Before elimination, the Lorentz moment map receives both the compatibility and Dirac spin contributions.

The `varpi_-` equation

\[
\mathcal L_e(B)+J_{spin}=0
\]

is precisely the algebraic balance between them.

Thus on the auxiliary shell the extra readout-connection Lorentz reaction vanishes as an independent constraint contribution; the remaining Lorentz generator is the ordinary total parent gravity+matter Gauss generator in the chosen canonical representation.

**Status:** `PROVED_HERE` structurally; explicit canonical coefficients depend on fermion conventions.

---

# Iteration 23 — Spatial Diff covariance

`B wedge T` and the Dirac action are both source/spacetime covariant under the common parent Diff action.

Therefore auxiliary elimination preserves spatial Diff covariance.

**Status:** `KNOWN_THEOREM` + current exact elimination.

The detailed Dirac spatial constraint includes the usual fermionic momentum current and must be retained in a full HDA calculation.

---

# Iteration 24 — Scalar/HDA is not automatically proved

Although the compatibility sector reduces correctly, the full canonical Dirac theory contains fermionic primary/second-class constraints and matter contributions to the scalar and Gauss generators.

Therefore the KG `O_2/O_3` calculations cannot simply be copied coefficient by coefficient.

**Status:** `PROVED_HERE` scope control.

Full Dirac one-parent HDA closure remains `OPEN`.

---

# Iteration 25 — But the connection obstruction is removed

The specific feared obstruction

\[
\boxed{
J_{spin}\neq0
\Rightarrow
\text{independent kinetic }\varpi_-\text{ required}
}
\]

is false.

The algebraic multiplier reaction solves the spin-current equation while `T_-=0` fixes the connection.

**Status:** `REFUTED`.

---

# Iteration 26 — Boundary condition

With the minimal no-independent-edge-mode condition for the compatibility sector, no new `B,varpi_-` boundary canonical pair is retained.

**Status:** completion assumption consistent with previous boundary PASS.

If a boundary theory intentionally keeps such modes, they must be counted separately.

---

# Iteration 27 — Strong-field limitation

The algebraic solution

\[
B=-L_e^{-1}J_{spin}
\]

requires nondegenerate `e_-` and invertible `L_e`.

If the readout coframe degenerates, the argument can fail.

**Status:** `PROVED_HERE` scope limitation.

This is the same strong-field/branch-degeneracy frontier already identified for KG compatibility.

---

# Iteration 28 — Extension to Yang–Mills

Ordinary Yang–Mills field strengths use the gauge connection and spacetime metric but not the Lorentz spin connection as an independent matter variable in the same way as Dirac spinors.

Status: `KNOWN_THEOREM`.

Therefore the original connection-blind compatibility elimination applies directly to minimally coupled YM with respect to `varpi_-` (while the metric stress is of course nonzero).

**Status:** `PROVED_HERE` application.

Dirac is the genuinely new spin-current case.

---

# Iteration 29 — Updated matter-class theorem

The compatibility construction now has two cases:

\[
\boxed{
\begin{array}{ll}
\delta S_m/\delta\varpi=0:& B=0,\quad \varpi=\omega[e],\\
\delta S_m/\delta\varpi=J_{spin}:& B=-L_e^{-1}J_{spin},\quad \varpi=\omega[e].
\end{array}}
\]

In both cases, provided no `R[varpi]` kinetic term or independent boundary edge mode is added, the auxiliary connection carries zero new propagating DOF.

**Status:** `PROVED_HERE` on the regular nondegenerate patch.

---

# Iteration 30 — New Dirac frontier

The next Dirac-specific test is no longer connection compatibility.  It is the canonical reduction of the ordinary torsion-free Dirac action pulled back through the two readouts:

\[
\boxed{
S_D^+[E_+[z],\omega[E_+[z]],\psi_+]
+S_D^-[E_-[z],\omega[E_-[z]],\psi_-]
}
\]

with one parent Holst gravity pair.

One must audit:

- fermionic second-class constraints;
- total Gauss generator;
- scalar/spatial HDA after Dirac brackets;
- mixed plus/minus source brackets;
- whether fermion-induced momentum shifts preserve the one-pair architecture.

**Status:** `OPEN` / next Dirac branch.

---

## Status ledger

### `PROVED_HERE`

- With Dirac spin current, the compatibility equations are `T_-=0` and `L_e(B)+J_spin=0`.
- On a nondegenerate patch, `varpi_-=omega[e_-]` and `B=-L_e^{-1}J_spin`; both auxiliaries are uniquely reconstructed and carry no independent Cauchy data.
- The reduced action is exactly the ordinary torsion-free Dirac action on the readout coframe.
- The nonzero `B wedge delta e` compatibility potential must be combined with the Dirac spin-connection variation; the total pullback equals the variational structure of the reduced torsion-free Dirac action.
- No second kinetic Lorentz connection or Lorentz gauge group is required merely because matter has spin current.
- YM remains in the connection-blind class with respect to the Lorentz readout connection.

### `KNOWN_THEOREM`

- Standard tetrad Dirac coupling/spin current.
- Uniqueness of the torsion-free spin connection for a nondegenerate coframe.
- Regular auxiliary elimination and reduced variational chain rule.

### `REFUTED`

- “Dirac spin current forces an independent kinetic minus Lorentz connection.”
- “Because `B!=0`, the compatibility presymplectic term alone proves a new gravitational canonical pair.”

### `CONJECTURE`

- After the standard fermionic Dirac reduction, the two-readout one-parent scalar/HDA remains first class in a nontrivial local class analogous to the KG PASS.

### `OPEN`

- Explicit canonical Dirac/Holst Dirac-bracket HDA test.
- Fermion-induced mixed symplectic shifts through the nonlocal readout.
- Strong-field/degenerate-coframe behavior.
