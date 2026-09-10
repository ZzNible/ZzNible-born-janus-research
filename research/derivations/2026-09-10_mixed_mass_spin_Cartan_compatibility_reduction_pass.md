# Mixed odd-mass / even-spin Cartan compatibility reduction PASS

**Date:** 2026-09-10

## Executive result

The previous pass left the first mixed Cartan/Holst channel as the sharp local test: the mass/configuration readout is deck-odd, while the leading Kerr spin/current-dipole sector is deck-even.  Once the mass perturbation is present, the two readout coframes are no longer equal, so the shortcut “same coframe + opposite normal decomposition” is no longer sufficient.  The auxiliary compatible minus connection must genuinely differ from the parent one.

This pass shows that the **curvature-free compatibility block itself survives this mixed channel without creating either a new connection mode, a reduced symplectic correction, or a second Gauss generator**.

The result is structural and therefore stronger than checking one numerical Kerr coefficient.

Let `m` denote a local odd Coulomb/mass amplitude and `j` a local even spin/current-dipole amplitude on a regular asymptotically-flat phase-space chart.  On the Kerr/asymptotic benchmark family, after fixing one common Lorentz/source section, write

\[
\boxed{
 e_\sigma
 =\bar e
 +\sigma m\,u
 +j\,v
 +\sigma mj\,w
 +O(m^2,j^2,m^2j,mj^2),
 \qquad \sigma=\pm1.
}
\]

Here:

- `u` is the deck-odd mass coframe coefficient;
- `v` is the leading deck-even spin/shift coframe coefficient;
- `w` is the first mixed mass-spin coefficient;
- the formula is a **benchmark expansion**, not a claim that `(m,j)` is a globally regular Kerr coordinate chart at Minkowski.

Status: `PROVED_HERE` as the parity expansion on a regular full-phase-space/asymptotic charge chart once the previously established odd-mass/even-spin grading is imposed; exact global Kerr parametrization remains outside the claim.

Let the torsion-free connection reconstructed from each coframe have the expansion

\[
\boxed{
 \omega_\sigma
 =\bar\omega
 +\sigma m\,\alpha
 +j\,\beta
 +\sigma mj\,\gamma
 +\cdots .
}
\]

Inserting into

\[
T^I[e_\sigma,\omega_\sigma]
=de_\sigma^I+\omega_\sigma{}^I{}_J\wedge e_\sigma^J=0
\]

gives, with `\bar D` the background Lorentz derivative and

\[
\mathcal C_{\bar e}(c)^I:=c^I{}_J\wedge\bar e^J,
\]

the coefficient equations

\[
\boxed{
\mathcal C_{\bar e}(\alpha)=-\bar D u,
}
\]

\[
\boxed{
\mathcal C_{\bar e}(\beta)=-\bar D v,
}
\]

and at the first mixed order

\[
\boxed{
\mathcal C_{\bar e}(\gamma)
=-\left(\bar D w+\alpha\wedge v+\beta\wedge u\right).
}
\]

Status: `PROVED_HERE` by coefficient expansion of the torsion equation.

For an invertible coframe, the contorsion map

\[
\boxed{
\mathcal C_{\bar e}:\Omega^1\otimes\mathfrak{so}(1,3)
\longrightarrow
\Omega^2\otimes V
}
\]

is pointwise invertible: a Lorentz connection compatible with a given nondegenerate coframe is unique.

Status: `KNOWN_THEOREM`; the same uniqueness was already used and checked in the compatibility construction.

Hence

\[
\boxed{
\gamma
=-\mathcal C_{\bar e}^{-1}
\left(\bar D w+\alpha\wedge v+\beta\wedge u\right)
}
\]

is **forced**.  There is no homogeneous `O(mj)` connection datum.

Status: `PROVED_HERE`.

The parity is automatic.  Since `u,alpha,w,gamma` are odd and `v,beta` are even under the sheet grading,

\[
\boxed{
\omega_-(m,j)=\omega_+(-m,j)
}
\]

coefficient by coefficient on the benchmark section, and in particular

\[
\boxed{\omega_-^{(mj)}=-\omega_+^{(mj)}.}
\]

Status: `PROVED_HERE` locally modulo the single common Lorentz gauge.

Thus the first nontrivial mixed mass-spin compatible connection exists uniquely and is reconstructed from the same readout coframe.  It is not a second Palatini/Holst field.

The stronger Dirac statement follows from the already constructed curvature-free compatibility action

\[
\boxed{
S_{comp}
=\int B_I\wedge
\left(de_-^I+\varpi_-{}^I{}_J\wedge e_-^J\right),
}
\]

with **no** `R[varpi_-)` term.

Its equations are

\[
\boxed{T_-[e_-,\varpi_-]=0}
\]

and, including the York/section multiplier current,

\[
\boxed{
\mathcal L_{e_-}B+J_\lambda=0.
}
\]

The first fixes

\[
\boxed{\varpi_-=\omega[e_-]}
\]

uniquely, including the mixed coefficient `gamma`.  The second fixes

\[
\boxed{B=-\mathcal L_{e_-}^{-1}J_\lambda.}
\]

Status: previous/current `PROVED_HERE` on the nondegenerate regular patch.

The embedding/section Dirac chain already proved

\[
\boxed{\lambda^A=0}
\]

on the final second-class surface.  Therefore

\[
\boxed{B=0}
\]

there, to **all perturbative orders**, including the mixed `mj` coefficient.

Status: `PROVED_HERE`.

The `3+1` kinetic piece of the compatibility action is

\[
\boxed{
\Theta_{comp}
=\int_\Sigma \widetilde B_I{}^a\,\delta e_{-a}^I.
}
\]

Pulling back to the final regular constraint surface gives

\[
\boxed{\iota^*\Theta_{comp}=0.}
\]

For tangent variations to that surface, `\delta B=0`, so

\[
\boxed{\iota^*\Omega_{comp}=0.}
\]

exactly.

Status: `PROVED_HERE`.

Consequently there is **no** reduced mixed mass-spin symplectic correction:

\[
\boxed{
\left(\Delta\Omega_{red}\right)_{mj}^{comp}=0.
}
\]

Status: `PROVED_HERE`.

This is not merely a DOF count.  It says the compatibility sector cannot modify the parent Poisson tensor on the final graph at `O(mj)` under the declared regular/fixed-boundary assumptions.

The same reasoning closes the Lorentz/Gauss issue.  `S_comp` is invariant under the **same parent Lorentz transformation** acting equivariantly on `e_-`, with `varpi_-` transforming as a connection and `B` covariantly.  There is no independent Lorentz descriptor for the minus readout.

Status: `PROVED_HERE`.

Moreover the compatibility contribution to the Lorentz moment map is proportional to the auxiliary compatibility variables.  On the final graph `B=0` and `T_-=0`, and the pulled-back compatibility presymplectic form vanishes.  With the charge normalized to vanish at the common reference point,

\[
\boxed{\iota^*G_{comp}=0.}
\]

Status: `PROVED_HERE` on the fixed-boundary local patch.

Therefore the reduced Lorentz generator is just the one parent generator,

\[
\boxed{G_{red}=G_{parent},}
\]

including at mixed mass-spin order.

Status: `PROVED_HERE`.

This refutes the remaining local worry that the first mass-spin activation of the compatible minus connection might itself force a relative Lorentz constraint or a second connection momentum:

\[
\boxed{
\texttt{REFUTED: the }O(mj)\texttt{ compatibility connection necessarily introduces a second Lorentz/connection canonical sector.}
}
\]

The result does **not** prove the whole scalar/HDA completion.  In fact it localizes the next possible obstruction much more sharply.

Because

\[
\boxed{\iota^*\Omega_{comp}=0}
\]

and the compatibility graph contributes no independent reduced Gauss generator, any nonzero horizontal mixed mass-spin HDA residual must come from the **physical readout/descriptor/matter Hamiltonian itself**, not from the curvature-free compatibility auxiliary.

Thus the next falsifier is

\[
\boxed{
\mathcal R_{mj}[N,M]
:=P_H\left(
\{C[N],C[M]\}_D
-D[q^{ij}(N\partial_jM-M\partial_jN)]
\right)_{mj}.
}
\]

Status: `PROVED_HERE` as the correct localization of the remaining obstruction under the present reduction theorem.

If `R_mj != 0` for compact-support/source-rich data after full FP return and the zero-DOF graph is imposed, the current one-parent class is refuted at that order.  If it vanishes, the local Cartan compatibility problem itself is no longer the frontier; the remaining difficulty moves to the nonlinear readout/descriptor scalar algebra and global boundary sectors.

---

## 1. Scope and parameter choice

The symbols `m` and `j` are **formal independent amplitudes on a regular full canonical/asymptotic chart**, not the singular exact Kerr coordinate pair `(M,J)` at the Minkowski point.

This distinction is required by the previous Kerr tangent-scope correction: the exact `(M,a)` Kerr submanifold has no pure `a` metric tangent at `M=0`, while the full asymptotically flat canonical phase space does contain independent linear momentum/angular-momentum charge directions.

Status: previous `PROVED_HERE`.

The only parity information used here is:

\[
\boxed{m\mapsto-m,\qquad j\mapsto+j.}
\]

The target `j` parity is the JSG/Kerr benchmark.

Status: `SOURCE_JANUS` for the JSG charge grading; previous `PROVED_HERE` for its ADM realization.

---

## 2. Mixed torsion equation

Let

\[
e_\sigma
=\bar e+\sigma m u+jv+\sigma mjw+\cdots
\]

and

\[
\omega_\sigma
=\bar\omega+\sigma m\alpha+j\beta+\sigma mj\gamma+\cdots.
\]

Use

\[
\bar D u^I=du^I+\bar\omega^I{}_J\wedge u^J.
\]

At background order,

\[
\bar D\bar e=0.
\]

At `O(m)`,

\[
\bar D u^I+\alpha^I{}_J\wedge\bar e^J=0.
\]

At `O(j)`,

\[
\bar D v^I+\beta^I{}_J\wedge\bar e^J=0.
\]

At `O(mj)`,

\[
\boxed{
\bar D w^I
+\gamma^I{}_J\wedge\bar e^J
+\alpha^I{}_J\wedge v^J
+\beta^I{}_J\wedge u^J
=0.
}
\]

Status: `PROVED_HERE`.

There is no additional free tensor at this order.  Once the mixed coframe coefficient `w` is specified by the physical readout, `gamma` is determined algebraically from its first jet and the lower-order coefficients.

---

## 3. Uniqueness and no connection mode

Suppose two mixed coefficients `gamma` and `gamma'` solve the same equation.  Their difference `c=gamma-gamma'` obeys

\[
c^I{}_J\wedge\bar e^J=0.
\]

For invertible `bar e` and Lorentz-valued `c`, uniqueness of the torsion-free spin connection implies

\[
\boxed{c=0.}
\]

Status: `KNOWN_THEOREM` / direct contorsion uniqueness.

Thus

\[
\boxed{N_{homogeneous}(\gamma)=0.}
\]

Status: `PROVED_HERE`.

This is the precise mixed-order statement required by the current one-pair architecture.

---

## 4. Deck parity inherited by the connection

The Levi-Civita spin-connection construction is natural under a common Lorentz gauge and source pullback.  Therefore if the benchmark coframes obey

\[
e_-(m,j)=e_+(-m,j),
\]

then, in the corresponding common Lorentz section,

\[
\boxed{\omega_-(m,j)=\omega_+(-m,j).}
\]

Status: `PROVED_HERE` locally.

Coefficient comparison gives

\[
\alpha_-=-\alpha_+,
\qquad
\beta_-=+\beta_+,
\qquad
\gamma_-=-\gamma_+.
\]

Status: `PROVED_HERE`.

Thus the compatible connection automatically carries the expected odd/even grading without a second dynamical connection law.

---

## 5. Curvature-free compatibility action at mixed order

Use

\[
S_{comp}=\int B_I\wedge T_-^I.
\]

No term `B\wedge *B`, `R(varpi_-)`, or other kinetic term is introduced.

Status: project construction.

The exact equations remain

\[
T_-=0,
\qquad
\mathcal L_{e_-}B+J_\lambda=0.
\]

Because both `\mathcal C_{e_-}` and `\mathcal L_{e_-}` are regular on the nondegenerate coframe patch, solving these equations order by order is ordinary implicit-function reconstruction, not evolution of a new mode.

Status: `PROVED_HERE`.

At the mixed coefficient specifically,

\[
\varpi_-^{(mj)}=\omega[e_-]^{(mj)}
\]

is fixed by Section 2, and after the final section condition

\[
B^{(mj)}=0.
\]

Status: `PROVED_HERE`.

---

## 6. Exact pullback of the symplectic form

The compatibility kinetic potential is

\[
\Theta_{comp}
=\int_\Sigma\widetilde B_I{}^a\,\delta e_{-a}^I.
\]

On the final graph,

\[
B=0.
\]

A tangent vector to the graph obeys

\[
\delta B=0.
\]

Therefore

\[
\iota^*\Theta_{comp}=0,
\]

and

\[
\boxed{\iota^*\Omega_{comp}=0.}
\]

Status: `PROVED_HERE`.

No perturbative cross term can survive this exact pullback, including terms schematically of type

\[
m\,\delta j\wedge\delta q,
\qquad
j\,\delta m\wedge\delta q,
\qquad
mj\,\delta p\wedge\delta q.
\]

Status: `PROVED_HERE`.

This explicitly closes the feared `O(mj)` symplectic contamination.

---

## 7. Single Lorentz/Gauss group survives

The compatibility fields transform under the same parent Lorentz parameter `theta^{IJ}`:

\[
\delta_\theta e_-^I=\theta^I{}_Je_-^J,
\]

\[
\delta_\theta\varpi_-=-D_{\varpi_-}\theta,
\]

\[
\delta_\theta B_I=-\theta^J{}_I B_J.
\]

Then `B_I wedge T_-^I` is invariant.

Status: `KNOWN_THEOREM` / direct gauge covariance.

Because `e_-` is a readout of the parent state and not an independent gravitational coframe, `theta` is not duplicated.

Status: project architecture / current local construction.

After reduction `B=0`, `T_-=0`, `Omega_comp=0`, so the compatibility sector has no nontrivial reduced Lorentz moment map on the fixed-boundary connected patch.  Consequently

\[
\boxed{G_{red}=G_{parent}.}
\]

Status: `PROVED_HERE` under the declared regularity/boundary assumptions.

---

## 8. Relation to the previous Holst normal-reflection PASS

The previous note proved that in the leading common-spin channel one may use the same spacetime Lorentz connection while reversing the own-sheet normal decomposition:

\[
n_-=-n_+,
\qquad
K_-^{own}=-K_+^{own},
\qquad
\omega_- =\omega_+
\]

at that order.

Status: previous `PROVED_HERE`.

Once the odd mass coframe is turned on,

\[
e_-\neq e_+,
\]

so generally

\[
\omega_-\neq\omega_+.
\]

The present calculation shows that the difference is nevertheless **uniquely reconstructed** and carries zero independent homogeneous data.

Status: `PROVED_HERE`.

There is therefore no discontinuity between the common-spin shortcut and the generic composite-coframe compatibility construction.

---

## 9. Important non-double-counting warning

Do **not** compose as two independent physical deck operations:

1. the anti-cotangent configuration reflection on parent-oriented canonical data;
2. the own-normal reversal `K^{own}->-K^{own}`.

The second is part of the geometric/orientation conversion used to interpret the minus readout, not an extra independent canonical involution to multiply onto the first.

Otherwise two anti-symplectic signs would be spuriously combined into a symplectic map and the established hard TT grading would be lost.

Status: `PROVED_HERE` as a bookkeeping consequence of the already established own-vs-parent-oriented momentum distinction.

The safe objects remain distinct:

\[
\boxed{
\text{parent canonical state }z,
\quad
\text{physical readout }e_-[z],
\quad
\text{own-normal }K_-^{own},
\quad
\text{parent-oriented }p_-^{par}.
}
\]

---

## 10. What is now actually closed

### `PROVED_HERE`

- The first mixed odd-mass/even-spin torsion coefficient obeys a linear algebraic contorsion equation with a unique solution.
- The compatible connection mixed coefficient is deck-odd when the mass amplitude is odd and spin amplitude even.
- No homogeneous `O(mj)` connection datum exists.
- The curvature-free compatibility block has zero pulled-back symplectic form on the final regular section graph, hence no mixed mass-spin reduced symplectic correction.
- The compatibility block contributes no independent reduced Lorentz/Gauss moment map on that graph.
- One parent Lorentz/Gauss group survives at mixed mass-spin order.
- Any surviving horizontal `O(mj)` HDA defect must originate in the physical readout/descriptor/matter scalar, not in the eliminated compatibility connection.

### `KNOWN_THEOREM`

- Uniqueness of the torsion-free Lorentz connection for an invertible coframe.
- Lorentz covariance of torsion and of the compatibility four-form.

### `SOURCE_JANUS`

- JSG charge target: `P^mu` odd, `J^{mu nu}` even.

### `REFUTED`

- Activating the first mass-spin compatible minus connection necessarily creates a second connection momentum or relative Lorentz gauge generator.
- The mixed mass-spin compatibility block itself is the remaining local HDA obstruction once its regular Dirac graph is imposed.

### `CONJECTURE`

- The complete physical `O(mj)` readout/descriptor scalar coefficient lies in the already admissible geometric full-FP class and closes the parent scalar bracket.
- The same reduction remains regular through strong-field Kerr away from degeneracy/caustics.

### `OPEN`

- Explicit horizontal scalar/HDA residual `R_mj[N,M]` on source-rich data.
- Boundary/corner/zero-mode contribution of the compatibility and Lorentz charges.
- Full nonlinear source-target Cartan/Holst 4-form.
- BMS/radiating and strong-field extensions.

---

## 11. New P0

The compatibility-connection rank/Gauss fork is locally closed in the mixed mass-spin channel.

The next decisive calculation is now

\[
\boxed{
P_H\left(
\{C[N],C[M]\}_D
-D[q^{ij}(N\partial_jM-M\partial_jN)]
\right)_{mj}
}
\]

for a weak mass + spin background with **independently variable source-rich matter perturbations**, using:

- configuration-only physical spatial readouts;
- full FP descriptor return;
- one parent Holst pair;
- the already reduced zero-DOF compatibility graph.

If a compact-support horizontal witness survives, that is the precise next no-go.  If not, the local classical architecture will have passed its first genuinely mixed Coulomb/current test and the frontier moves to all-order/global closure.
