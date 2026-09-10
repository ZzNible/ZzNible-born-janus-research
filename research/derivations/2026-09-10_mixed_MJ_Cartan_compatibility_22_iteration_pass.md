# Mixed odd-mass / even-spin Cartan compatibility — 22-iteration pass

**Date:** 2026-09-10

## Executive result

This pass attacks the P0 stated in `STATUS.md`: the first mixed odd-mass / even-spin first-order Cartan jet, where the two readout coframes are no longer common and the shortcut “same torsion-free connection + opposite normal decomposition” no longer applies.

The result is a **PASS for the KG / connection-blind matter class**, and it is stronger than a mere `O(MJ)` calculation.

For an invertible minus readout coframe `e_-`, introduce only the curvature-free compatibility block

\[
S_{\rm comp}[e_-,\varpi_-,B]
=\int_M B_I\wedge T_-^I,
\qquad
T_-^I:=de_-^I+\varpi_-^I{}_J\wedge e_-^J,
\]

with **no** `R[varpi_-)` and no independent Holst/EH kinetic term for the readout connection.

When the matter coupled to `e_-` does not source `varpi_-` directly (in particular the two-KG model used in the current parent closure tests), the `varpi_-` equation implies

\[
\boxed{B_I=0}
\]

on every nondegenerate coframe patch, while the `B` equation implies

\[
\boxed{T_-^I=0,\qquad \varpi_-=\omega[e_-].}
\]

Consequently

\[
\boxed{
iota^*\Theta_{\rm comp}=0,
\qquad
iota^*\Omega_{\rm comp}=0,
\qquad
S_{\rm comp}^{\rm red}=0.
}
\]

The auxiliary block reconstructs the correct torsion-free readout connection but carries **no independent local phase-space pair** and contributes no new reduced Gauss/Diff/scalar generator. This remains true at the mixed `MJ` jet and, under the stated assumptions, to all perturbative orders.

Status of this exact elimination statement: `PROVED_HERE`.

The mixed local connection itself is not globally even. For a regular two-parameter folded family whose mass direction is deck-odd and spin direction deck-even,

\[
e_\sigma(M,J)=\bar e+\sigma M u+Jv+\sigma MJw+O(M^2,J^2),
\qquad \sigma=\pm1,
\]

naturality of the torsion-free connection gives

\[
\boxed{
\varpi_\sigma
=\bar\omega
+\sigma M\,D\omega[u]
+J\,D\omega[v]
+\sigma MJ\bigl(D\omega[w]+D^2\omega[u,v]\bigr)
+\cdots .
}
\]

Thus the **mixed local `MJ` connection coefficient is odd**, even though the leading angular-momentum charge is even.

Status: `PROVED_HERE` in the stated regular folded section.

Therefore the stronger pointwise statement

\[
p_-^{par}(M,J)=p_+^{par}(M,J)
\]

at all mass-spin orders is **REFUTED**. What survives is the already proved leading spin relation and the asymptotic charge relation

\[
J_-=J_+,
\]

while subleading local `MJ` momentum/connection fields may be odd and can integrate to zero in the ADM charge, as shown in the preceding boundary pass.

The P0 local frontier therefore moves beyond the compatibility block itself to the **first genuinely unclosed parent scalar/HDA coefficient, `O_3`**, plus a separate future extension to matter carrying Lorentz spin current.

---

# Iteration 1 — Reconcile the frontier

### Next logical question

Does the new stationary ADM/Holst boundary PASS remove the P0 already stated in `STATUS.md`?

### Calculation / comparison

No. The boundary PASS concerns the asymptotic Poincare charge sector. The canonical P0 is local and first-order Cartan: once the odd mass readout makes

\[
e_-\neq e_+,
\]

the leading-spin common-connection shortcut is unavailable.

### Result

The correct next local test is still the mixed odd-mass / even-spin compatibility problem.

**Status:** `PROVED_HERE` as project-state reconciliation.

---

# Iteration 2 — Two-parameter grading

Take a regular local two-parameter family on a fixed folded source-target section. Let `M` label an odd Coulomb/configuration direction and `J` an even spin direction. Write

\[
\boxed{
e_\sigma(M,J)
=\bar e+\sigma M u+Jv+\sigma MJw+O(M^2,J^2).
}
\]

This is not asserted to be a globally analytic exact Kerr chart at `M=0`; exact Kerr `(M,a)` is known to be singular as an independent `(M,J)` tangent chart there. The displayed expansion is a regular full-phase-space local chart adapted to the already established grading.

The product grading is

\[
(-1)_M\times(+1)_J=-1,
\]
so the mixed coefficient belongs to the odd sector.

**Status:** `PROVED_HERE` as local graded Taylor bookkeeping.

---

# Iteration 3 — Connection Taylor jet

Let `omega[e]` denote the torsion-free Lorentz connection as a local functional of a nondegenerate coframe. Taylor-expand:

\[
\omega[\bar e+\delta e]
=\bar\omega+D\omega[\delta e]
+\frac12D^2\omega[\delta e,\delta e]+\cdots .
\]

Substituting the two-parameter family gives

\[
\begin{aligned}
\varpi_\sigma
={}&\bar\omega
+\sigma M D\omega[u]
+J D\omega[v]\\
&+\sigma MJ\left(D\omega[w]+D^2\omega[u,v]\right)
+O(M^2,J^2).
\end{aligned}
\]

Therefore the universal nonlinear Levi-Civita cross term `D^2 omega[u,v]` is odd under the sheet grading.

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Important correction to the leading-spin intuition

At pure leading `J`, the previous common-spin pass allowed the same spacetime Lorentz connection to be decomposed relative to opposite normals.

At `MJ`, Iteration 3 shows that the local compatible connection generally acquires an odd cross coefficient. Therefore

\[
\boxed{\varpi_-^{(MJ)}=-\varpi_+^{(MJ)}}
\]

in the displayed folded section when no additional even mixed gauge term is inserted.

This does **not** contradict `J_- = J_+`: a local connection field and an integrated angular-momentum moment map are different objects.

**Status:** `PROVED_HERE`.

---

# Iteration 5 — The inherited-connection shortcut genuinely fails

For non-common coframes one cannot set `varpi_-=omega` algebraically in general. The project already proved that for

\[
e_-^I=M^I{}_J(x)e^J
\]

with variable non-Lorentz `M`, a torsion-free compatible `varpi_-` necessarily contains derivatives of `M`; there is no universal derivative-free algebraic inherited connection.

The mixed mass direction precisely activates this issue.

**Status:** `PROVED_HERE` by the earlier connection-compatibility no-go, applied here.

---

# Iteration 6 — Activate the minimal compatibility block

Use

\[
\boxed{
S_{\rm comp}
=\int B_I\wedge
\left(de_-^I+\varpi_-^I{}_J\wedge e_-^J\right).
}
\]

No curvature `R[varpi_-)` is present.

Thus there is no independent `dot varpi_-` kinetic term and no second Palatini/Holst graviton is inserted by construction.

**Status:** `PROVED_HERE` for the displayed action structure; its use as the final global completion remains `CONJECTURE`.

---

# Iteration 7 — Exact `varpi_-` Euler-Lagrange equation

Varying `varpi_-^{IJ}` gives

\[
\boxed{
e_{-[J}\wedge B_{I]}=0.}
\]

Equivalently, with the previously defined algebraic map `L_e`,

\[
L_{e_-}(B)=0.
\]

On a nondegenerate 4D coframe the project already proved that `L_e` is an isomorphism on the 24 local components.

Hence

\[
\boxed{B_I=0.}
\]

**Status:** `PROVED_HERE`, using the previous local invertibility theorem.

---

# Iteration 8 — Exact `B` Euler-Lagrange equation

Varying `B_I` gives

\[
\boxed{T_-^I=0.}
\]

For an invertible coframe and Lorentz-compatible connection this fixes

\[
\boxed{\varpi_-=\omega[e_-]}
\]

uniquely in the torsion-free class.

Thus the auxiliary pair reconstructs the derivative-containing `MJ` connection that Iteration 5 showed cannot be inherited algebraically.

**Status:** `PROVED_HERE` / standard uniqueness of the torsion-free spin connection as `KNOWN_THEOREM`.

---

# Iteration 9 — Exact elimination theorem

For KG / connection-blind matter, no other term in the action varies with respect to `varpi_-`. Therefore Iterations 7--8 are unmodified by the matter source.

Solving them gives

\[
B=0,\qquad T_-=0.
\]

Substitution into the compatibility action gives identically

\[
\boxed{S_{\rm comp}^{red}=0.}
\]

This is exact, not merely a weak-field `MJ` result.

**Status:** `PROVED_HERE` under nondegenerate coframe and connection-blind matter assumptions.

---

# Iteration 10 — Presymplectic potential

Varying the torsion term and integrating by parts gives the boundary/presymplectic contribution

\[
\boxed{\theta_{\rm comp}=B_I\wedge\delta e_-^I}
\]

up to the fixed overall sign convention.

On the full auxiliary constraint surface,

\[
B=0,
\]
therefore

\[
\boxed{
iota^*\theta_{\rm comp}=0,
\qquad
iota^*\Omega_{\rm comp}=0.
}
\]

No `MJ` horizontal two-form survives reduction.

**Status:** `PROVED_HERE`.

---

# Iteration 11 — Graph-master source chain rule survives

Include an independent auxiliary readout coframe and graph multiplier,

\[
S_{graph}
=\int \Lambda_I\wedge(e_-^I-E_-^I[z]).
\]

`delta Lambda` imposes `e_-=E_-[z]`. After `B=0`, the `e_-` equation is simply the own-sheet matter coframe equation plus `Lambda`; hence on the auxiliary physical surface

\[
\Lambda=-\tau_-.
\]

The parent variation therefore contains

\[
\boxed{(D_zE_-)^\dagger\tau_-}
\]

with no extra compatibility source.

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Localizer coupling does not spoil the reduction when its multiplier vanishes

If a relative section/localizer contributes a source `J_lambda` to the `varpi_-` equation, then schematically

\[
L_e(B)+J_\lambda=0
\quad\Rightarrow\quad
B=-L_e^{-1}J_\lambda.
\]

The previous embedding/FP Dirac chain gives `lambda=0` on the final regular constraint surface. Consequently

\[
\boxed{B=0}
\]

there too, and the reduced symplectic correction still vanishes.

**Status:** `PROVED_HERE` conditional on the already proved regular localizer Dirac chain.

---

# Iteration 13 — Rank stability at small `MJ`

At the flat/common reference point the combined section/localizer/compatibility algebraic operators are invertible on the declared nonzero-mode/nondegenerate patch.

Their coefficients depend continuously on the fields. Therefore there is a neighborhood in `(M,J)` in which their determinants stay nonzero.

Hence the second-class rank cannot jump merely because a sufficiently small mixed `MJ` coefficient is turned on.

**Status:** `PROVED_HERE` by openness of the invertible-operator condition on the finite local algebraic blocks, conditional on the same elliptic FP gap for the section block.

---

# Iteration 14 — Lorentz/Gauss current of the compatibility block

Under the single parent Lorentz transformation,

\[
\delta_\alpha e_-^I=\alpha^I{}_Je_-^J,
\qquad
\delta_\alpha B_I=\alpha_I{}^JB_J,
\qquad
\delta_\alpha\varpi_-=-D_{\varpi_-}\alpha.
\]

`S_comp` is invariant. Its Lorentz moment-map contribution is proportional to the algebraic combination

\[
\boxed{e_{-[J}\wedge B_{I]}}
\]

plus primary-constraint representatives.

But this is exactly the `varpi_-` Euler-Lagrange constraint and vanishes on the reduced graph.

Therefore

\[
\boxed{G^{red}_{IJ,comp}=0.}
\]

There remains one parent Lorentz/Gauss group.

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Explicit time-gauge Gauss test with mass-dressed triad

For any torsion-free metric data in time gauge,

\[
G_i
=\gamma\epsilon_{ij}{}^kK_a{}^jE^a{}_k.
\]

The geometric extrinsic curvature `K_{ab}` is symmetric. This remains true when both the triad and the spin field contain mixed mass-spin corrections, because symmetry is kinematic in the torsion-free hypersurface embedding.

Thus the internal matrix corresponding to `K_{ab}` is symmetric after converting spatial/internal indices with the same triad, and

\[
\boxed{G_i=0}
\]

continues to hold at `MJ`.

**Status:** `PROVED_HERE` on the torsion-free time-gauge patch.

---

# Iteration 16 — Spatial Diff constraint

The compatibility action is parent-Diff covariant. After exact elimination its reduced action is zero and its reduced presymplectic form is zero.

Therefore it contributes no independent horizontal spatial-Diff moment map. Any off-shell auxiliary Diff current is a combination of compatibility Euler-Lagrange constraints and boundary terms.

Hence the reduced spatial generator is the same one-parent generator already audited before activating the compatibility connection.

**Status:** `PROVED_HERE` locally with fixed/no-edge auxiliary boundary conditions.

---

# Iteration 17 — Scalar generator

The same argument applies to the local scalar/normal generator: after solving

\[
B=0,\qquad T_-=0,
\]

the compatibility action and its first variation with respect to the parent physical variables vanish.

Therefore the compatibility block itself contributes no new reduced scalar density at `MJ`.

\[
\boxed{C^{red}_{comp}=0.}
\]

**Status:** `PROVED_HERE`.

This does **not** prove the complete one-parent scalar constraint at the next perturbative order; it proves only that the compatibility auxiliary is not a new source of obstruction.

---

# Iteration 18 — HDA consequence

Because the reduced compatibility sector has neither a reduced symplectic term nor a reduced constraint term, its Dirac elimination cannot by itself generate a new `MJ` HDA anomaly.

Thus the mixed-connection P0 falsifier proposed in the previous status does **not** fire in the KG class.

**Status:** `PROVED_HERE` for the compatibility contribution.

The full `O_3` parent-HDA closure remains `CONJECTURE/OPEN` and must be tested separately.

---

# Iteration 19 — Holst/Immirzi audit

There is no term

\[
\int e_-\wedge e_-\wedge R[\varpi_-]
\]

and no Holst partner built from `R[varpi_-)` in the compatibility block.

Therefore `varpi_-` carries no independent kinetic curvature and no new Immirzi-dependent canonical pair. The only gravitational Immirzi parameter belongs to the one parent Holst phase space.

**Status:** `PROVED_HERE`.

A second `varpi_-` Holst/EH curvature term would change the theory and reopen the second-spin-2 problem; it is not part of the surviving architecture.

---

# Iteration 20 — Boundary/corner audit of the compatibility block

The compatibility presymplectic potential on a boundary cut is proportional to

\[
B_I\wedge\delta e_-^I.
\]

With the minimal no-edge-mode boundary condition compatible with the local reduction,

\[
B|_{\partial\Sigma}=0,
\]
there is no additional Poincare surface charge from this sector.

**Status:** `PROVED_HERE` conditional on the declared no-edge-mode boundary condition.

Allowing a nonzero independent boundary `B` mode would constitute an enlarged theory and its corner DOF would need to be counted explicitly.

---

# Iteration 21 — Local momentum parity is not charge parity

At pure leading spin the previous pass proved

\[
p_-^{par,(J)}=+p_+^{par,(J)}.
\]

But once the odd mass field is active, the local reconstructed momentum/connection is a nonlinear functional of the mass-dressed coframe. Its mixed coefficient has product grading `odd x even = odd`:

\[
\boxed{p_-^{par,(MJ)}=-p_+^{par,(MJ)}}
\]

in the regular folded section, modulo common vertical/gauge pieces.

This does not alter the ADM spin charge because the preceding boundary pass proved that the mass-dressed spin correction falls one power too fast to contribute a new finite `J_ADM` term.

Therefore

\[
\boxed{
\texttt{REFUTED: leading fiber-even spin implies pointwise }p_-^{par}=p_+^{par}
\texttt{ to all mass-spin orders.}
}
\]

**Status:** `REFUTED` for the overstrong pointwise statement; the displayed mixed parity is `PROVED_HERE` in the stated local graded section.

---

# Iteration 22 — Stronger all-order compatibility lemma and the new frontier

The essential elimination argument never used the order `MJ`. It used only:

1. `e_-` nondegenerate;
2. no direct matter spin-current coupling to `varpi_-`;
3. no independent curvature kinetic term for `varpi_-`;
4. regular graph/localizer constraints with final `lambda=0` when such a localizer is present;
5. no independent boundary `B` edge mode.

Under these hypotheses,

\[
\boxed{
B=0,
\qquad
\varpi_-=\omega[e_-],
\qquad
\iota^*\Omega_{comp}=0
}
\]

holds **to all perturbative orders**.

**Status:** `PROVED_HERE` as a local classical auxiliary-elimination theorem.

Therefore the compatibility connection itself is no longer P0 in the current KG completion.

The next local P0 becomes

\[
\boxed{
\text{the first genuinely unclosed parent scalar/HDA coefficient at }O_3.
}
\]

A separate future hard extension is matter with Lorentz spin current (Dirac): there `delta varpi_- S_m !=0`, so `B` need not vanish and the above theorem no longer applies unchanged.

Status of the Dirac extension: `OPEN`.

---

## Claims generated by this pass

### `PROVED_HERE`

- Mixed `MJ` torsion-free connection coefficient is odd for an odd-mass/even-spin regular folded family.
- In the KG/connection-blind class, `S_comp=B wedge T_-` eliminates exactly to `B=0`, `varpi_-=omega[e_-]` on a nondegenerate coframe patch.
- Its reduced action, presymplectic form, Gauss contribution, Diff contribution and scalar contribution vanish.
- Regular second-class rank persists for sufficiently small `MJ` while the FP/compatibility invertibility gaps remain open.
- No independent `varpi_-` Holst/Palatini kinetic pair or Immirzi sector appears.
- Under the no-edge-mode boundary condition, the compatibility block carries no additional Poincare charge.
- The elimination theorem is perturbatively all-order under its stated assumptions.

### `REFUTED`

- “The mixed odd-mass/even-spin Cartan compatibility block necessarily produces a new symplectic pair or scalar/Gauss anomaly in the current KG class.”
- “The leading relation `p_-^par=+p_+^par` extends pointwise unchanged to all mixed mass-spin orders.”
- “A second kinetic Lorentz connection is required merely because `e_- != e_+`.”

### `CONJECTURE`

- The full geometric one-parent scalar/HDA closes at `O_3` after all readout/descriptor coefficients are included.
- The same zero-DOF compatibility strategy extends to direct spin-current matter without inducing a harmful reduced symplectic correction.

### `OPEN`

- Explicit `O_3` parent-HDA obstruction/source.
- Dirac matter coupling to the reconstructed minus spin connection.
- Degenerate-coframe/strong-field patches where `L_e` loses invertibility.
- Boundary theories that intentionally retain compatibility edge modes.
