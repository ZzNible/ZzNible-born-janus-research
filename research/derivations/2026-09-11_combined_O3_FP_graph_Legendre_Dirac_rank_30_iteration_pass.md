# Combined `O_3` FP-graph Legendre--Dirac rank — 30-iteration pass

**Date:** 2026-09-11

## Executive result

The current cubic construction has three ingredients that are individually under control:

1. a single parent Cartan/Holst kinetic sector;
2. auxiliary physical readout coframes constrained to one-parent reconstructions by graph multipliers;
3. finite elliptic FP auxiliaries realizing every occurrence of `M^{-1}` in the forced cubic radial homotopy.

This pass asks whether **combining** these ingredients at finite `O_3` can silently reintroduce a gravitational canonical pair through the Legendre--Dirac matrix.

Under the same regular nonzero-mode assumptions already used in the project, the answer is negative.

Let `a_r` denote the finite set of FP-localizer fields required at cubic order, with equations

\[
M a_r-F_r=0,
\]

and multipliers `lambda_r`.  Let `e_\sigma` be auxiliary readout coframes with graph constraints

\[
e_\sigma-\mathscr E_\sigma[z,a,X]=0
\]

and graph multipliers `Lambda_\sigma`.  Let the York/CMC source-section block and torsion-compatibility block be those already proved regular and zero-DOF.

If:

- `M` is invertible with the fixed boundary prescription;
- the reconstruction functions depend on the one parent first-order variables `(e,omega)` and auxiliaries but introduce no new auxiliary velocities;
- the compatibility connection has no curvature kinetic term;
- matter is connection-blind KG for the present theorem;
- the embedding/section FP matrix is invertible;

then all new variables beyond the one parent Holst pair are eliminated by regular algebraic/elliptic second-class constraints or by the already-flat zero-DOF embedding gauge block.

The elimination can be performed sequentially.  The pullback of the total auxiliary canonical two-form to the complete solution graph vanishes, while the graph-multiplier source terms reproduce the chain-rule stress source already derived in the master-action theorem.

Therefore

\[
\boxed{
\Omega_{red}^{(O_3)}=\Omega_{Holst}+\Omega_{m,+}+\Omega_{m,-}
}
\]

on the regular physical graph, modulo the standard Holst Gauss/Diff reduction, and

\[
\boxed{\Delta N_{grav}^{aux}=0.}
\]

In particular, the finite `O_3` FP radial repair does **not** introduce a second graviton through its localizer/graph realization.

This is stronger than the earlier isolated rank theorems because it closes the combined finite-order block.  It is still a **3+1 first-order Legendre--Dirac theorem**.  A single compact manifest source-target 4-form whose decomposition yields exactly this block remains `CONJECTURE`; boundaries/zero modes and fermionic spin-current matter remain outside this theorem.

---

## Iteration 1 — Parent kinetic sector

Use one Holst action

\[
S_H[e,\omega]
=\frac1{4\kappa}\int P_{IJKL}e^I\wedge e^J\wedge R^{KL}[\omega].
\]

No second term `e_-e_-R[varpi_-]` is present.

**Status:** construction requirement; standard Holst sector `KNOWN_THEOREM`.

---

## Iteration 2 — Finite cubic FP inverse set

At fixed perturbative order `O_3`, the radial primitive and deformed projector expansions contain only finitely many occurrences of the elliptic inverse `G=M^{-1}`.

Introduce a finite index set `r=1,...,R_3` and one localizer field `a_r` per distinct inverse application.

**Status:** previous `PROVED_HERE` by finite Taylor expansion.

---

## Iteration 3 — Localizer equations

Write recursively

\[
\boxed{\chi_r^{FP}:=M a_r-F_r(z,a_{<r},X)=0.}
\]

The ordering is chosen so that `F_r` depends only on parent variables and earlier localizers.

**Status:** construction / previous finite-localization theorem.

---

## Iteration 4 — Localizer multipliers

Introduce canonical multipliers `lambda_r` with no kinetic terms and Hamiltonian contribution

\[
H_{FP}=\sum_r\langle\lambda_r,\chi_r^{FP}\rangle.
\]

Their momenta obey

\[
\pi_{\lambda_r}\approx0,
\qquad
\pi_{a_r}\approx0.
\]

**Status:** standard first-order constraint construction.

---

## Iteration 5 — Localizer secondary equations

Constraint preservation gives

\[
\chi_r^{FP}\approx0,
\]

and the adjoint triangular system

\[
M^\dagger\lambda_r+\sum_{s>r}\left(D_{a_r}F_s\right)^\dagger\lambda_s\approx0.
\]

Because the system is upper/lower triangular in the recursive ordering and `M^dagger` is invertible, backward substitution gives

\[
\boxed{\lambda_r=0\quad\forall r.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Unique localizer graph

The FP equations solve recursively as

\[
\boxed{a_r=M^{-1}F_r(z,a_{<r},X).}
\]

Thus the entire cubic FP-localizer block is a unique graph over the already-existing variables on the regular patch.

**Status:** `PROVED_HERE`.

---

## Iteration 7 — Localizer Dirac rank

The Poisson matrix of

\[
(\pi_{a_r},\pi_{\lambda_r},\chi_r^{FP},\lambda_r)
\]

has diagonal principal blocks `M,M^dagger,I` after the recursive ordering.  Off-diagonal entries come only from `D_{a_r}F_s` with `s>r`.

Triangular elimination leaves determinant proportional to products of `det M` and `det M^dagger`.

Hence the block is regular second-class.

**Status:** `PROVED_HERE` on the regular FP patch.

---

## Iteration 8 — Zero localizer physical DOF

All `a_r,lambda_r` and their momenta are fixed by the second-class block.

Therefore

\[
\boxed{\Delta N_{phys}^{FP-localizer}=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Auxiliary localizer symplectic pullback

The auxiliary two-form is

\[
\Omega_{FP}=\sum_r(d\pi_{a_r}\wedge da_r+d\pi_{\lambda_r}\wedge d\lambda_r).
\]

On the full solution graph

\[
\pi_{a_r}=\pi_{\lambda_r}=\lambda_r=0,
\]

so for tangent variations

\[
\boxed{\iota^*\Omega_{FP}=0.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 10 — Auxiliary readout coframes

Introduce two independent readout coframes only as graph variables:

\[
e_+^I,\qquad e_-^I.
\]

They carry no Holst/EH curvature kinetic terms.

**Status:** current one-parent master-action construction.

---

## Iteration 11 — Readout graph constraints

Use 3-form multipliers `Lambda_{sigma I}`:

\[
S_{graph}=\sum_\sigma\int\Lambda_{\sigma I}\wedge
(e_\sigma^I-\mathscr E_\sigma^I[z,a,X]).
\]

Variation of `Lambda_sigma` imposes

\[
\boxed{e_\sigma=\mathscr E_\sigma[z,a,X].}
\]

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 12 — No readout kinetic Hessian

The graph term is algebraic in `e_sigma`; it contains no `de_sigma`.  KG matter coupled to `e_sigma` contains derivatives of the scalar but no time derivative of the coframe as an independent kinetic term.

Therefore the readout coframes have vanishing independent canonical momenta before constraints and no gravitational kinetic Hessian of their own.

**Status:** `PROVED_HERE` for KG matter.

---

## Iteration 13 — Readout multiplier equation

Variation of `e_sigma` yields

\[
\boxed{\Lambda_{\sigma I}=-\tau_{\sigma I}-J_{sec/comp,\sigma I}.}
\]

On the final regular section/compatibility surface the stored theorem gives `J_sec/comp=0`, hence

\[
\boxed{\Lambda_{\sigma I}=-\tau_{\sigma I}.}
\]

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 14 — Readout graph is second-class auxiliary, not a second gravity

At fixed parent/localizer/embedding variables the equations

\[
e_\sigma-\mathscr E_\sigma=0
\]

and the conjugate primary/readout-multiplier conditions solve uniquely for the readout variables and graph multipliers.

The graph Jacobian with respect to `e_sigma` is the identity.

**Status:** `PROVED_HERE` by regular graph/implicit-function theorem.

---

## Iteration 15 — Chain-rule parent source survives graph elimination

Parent variation of `S_graph` gives

\[
-\sum_\sigma(D\mathscr E_\sigma)^\dagger\Lambda_\sigma.
\]

Using `Lambda_sigma=-tau_sigma`,

\[
\boxed{J_{grav}=\sum_\sigma(D\mathscr E_\sigma)^\dagger\tau_\sigma.}
\]

**Status:** previous/current `PROVED_HERE`.

Thus eliminating the graph does not erase the desired signed Janus linear source channel.

---

## Iteration 16 — Embedding/section block recalled

The source-target embedding variables obey first-class constraints

\[
J_A=P_A-K_A\approx0,
\]

and York/CMC gauge conditions `chi_A=0` have invertible FP matrix

\[
M^{sec}_{AB}=\{\chi_A,J_B\}.
\]

The combined section/multiplier block was proved second-class with zero physical DOF.

**Status:** previous `PROVED_HERE`.

---

## Iteration 17 — Compatibility block recalled

The minus torsion compatibility action

\[
S_{comp}=\int B_I\wedge T_-^I(e_-,\varpi_-)
\]

contains no curvature `R[varpi_-]` and therefore no `dot varpi_-` kinetic sector.

The stored regular elimination gives

\[
B=0,\qquad \varpi_-=\omega[e_-]
\]

in the KG/connection-blind class, with zero reduced symplectic contribution.

**Status:** previous `PROVED_HERE`.

---

## Iteration 18 — Potential coupling between blocks

The FP localizer sources `F_r` depend on parent fields, embedding data and earlier auxiliaries; the readout reconstruction depends on the localizers; York/CMC conditions depend on the readouts; compatibility depends on `e_-`.

Therefore the total Dirac matrix is not block diagonal.

**Status:** `PROVED_HERE` observation.

A block-diagonal determinant argument would be insufficient.

---

## Iteration 19 — Sequential regular reduction theorem

If a subset of constraints defines a regular second-class graph with invertible Dirac block, it may be eliminated first, replacing the Poisson bracket by its Dirac bracket.  A second regular graph may then be tested in the reduced system.

The physical dimension obtained is independent of this regular sequential elimination order.

**Status:** `KNOWN_THEOREM` / regular Dirac reduction.

---

## Iteration 20 — Eliminate FP localizers first

By Iterations 5–9 the FP block is a unique zero-DOF graph.  Reduce it first:

\[
a_r=a_r^*(z,X),\qquad \lambda_r=0.
\]

Its pulled-back auxiliary symplectic form vanishes, so the parent/embedding/readout symplectic structure is unchanged.

**Status:** `PROVED_HERE`.

---

## Iteration 21 — Eliminate readout graph second

After substitution of `a_r^*`, the graph equations remain

\[
e_\sigma=\mathscr E_\sigma[z,a^*(z,X),X]
\]

with unit Jacobian in `e_sigma`.

They remain a regular auxiliary graph and add no readout canonical pair.

**Status:** `PROVED_HERE`.

---

## Iteration 22 — Eliminate torsion compatibility third

The compatibility equations are algebraic in `varpi_-` and `B` because there is no curvature kinetic term.  On the nondegenerate coframe patch they retain the previously proved regular solution.

Their reduced symplectic contribution remains zero because `B=0` on the final graph.

**Status:** `PROVED_HERE` under the stored nondegeneracy assumptions.

---

## Iteration 23 — Gauge-fix embedding/section last

The remaining embedding constraints and York/CMC conditions have the same regular FP matrix after the previous graph substitutions, by the declared regular-patch continuation.

The multipliers again satisfy `lambda^A=0` and the section block contributes zero physical DOF.

**Status:** `PROVED_HERE` conditional on staying in the same regular FP patch.

---

## Iteration 24 — Total auxiliary symplectic pullback

Every new auxiliary sector has canonical one-form proportional to a momentum/multiplier that vanishes on its solution graph, or the previously proved compatibility shift proportional to the section multiplier `lambda^A`, which also vanishes.

Hence

\[
\boxed{
\iota^*\Omega_{aux,total}=0.
}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 25 — Reduced gravitational symplectic form

It follows that

\[
\boxed{
\Omega_{red}^{grav}=\Omega_{Holst}^{parent}
}
\]

modulo the ordinary parent Gauss/Diff/second-class Holst reduction already present in GR.

**Status:** `PROVED_HERE` in the finite `O_3`, regular KG class.

---

## Iteration 26 — Gravitational DOF count

Because no auxiliary sector contributes a surviving canonical pair and there is only one Holst curvature kinetic term, the gravitational local phase-space dimension remains that of the one parent GR sector.

\[
\boxed{\Delta N_{grav}^{aux}=0.}
\]

**Status:** `PROVED_HERE`.

This is the finite-order no-second-graviton statement.

---

## Iteration 27 — Primary TT kinetic Hessian

The added FP, graph, section and compatibility terms contain no independent quadratic `dot e_-^2`, `dot a_r^2`, or `dot varpi_-^2` term.  Any compatibility velocity shift is proportional to a multiplier that vanishes on the final second-class surface.

Therefore the primary TT kinetic Hessian on the reduced graph is the one inherited from the parent Holst/ADM gravity sector.

**Status:** `PROVED_HERE` in the stated first-order representation.

---

## Iteration 28 — What this does not prove

This theorem does not yet provide one compact manifestly source-Diff/Lorentz covariant 4-form whose direct Legendre transform reproduces every displayed auxiliary block without choosing the source foliation/embedding chart.

It also does not cover:

- physical boundaries/zero modes;
- fermionic spin-current matter beyond the stored algebraic compatibility benchmark;
- nonperturbative Gribov transitions;
- all-order convergence;
- QFT unitarity/vacuum structure.

**Status:** scope control `PROVED_HERE`; missing statements `OPEN`/`CONJECTURE`.

---

## Iteration 29 — Strongest current local cubic theorem

Combining the three September 11 passes:

1. local formal `O_3` Maurer--Cartan/HDA closure exists by the forced FP radial primitive;
2. the full interior classical FP transport and its cubic source remain in `Psi^0` under the strict lower-readout hypothesis;
3. the finite FP/readout/section/compatibility realization adds zero gravitational canonical pairs.

Therefore

\[
\boxed{
\text{the regular interior finite-order one-parent construction has no identified local cubic HDA/symbol/rank obstruction.}
}
\]

**Status:** `PROVED_HERE` under the explicitly listed hypotheses.

This is not equivalent to a completed nonlinear theory.

---

## Iteration 30 — New frontier

The next decisive tasks are no longer another abstract `O_3` closure calculation.  They are:

\[
\boxed{
\text{manifest source-target Cartan/Holst 4-form realization}
}
\]

and independently

\[
\boxed{
\text{physical nonlinear readout/source-law selection}.}
\]

A failure of the direct 4D Legendre transform to reproduce the zero-DOF graph, or an unavoidable mismatch with the published Janus source law, would now be a substantially sharper no-go than the earlier frozen cubic tests.

**Status:** `PROVED_HERE` as research-frontier identification.

---

# Status summary

## `PROVED_HERE`

- The finite set of `O_3` FP inverse applications forms a regular triangular second-class localizer block.
- The auxiliary readout coframes remain graph variables with no independent gravitational kinetic Hessian.
- Sequential regular reduction of FP localizers, readout graph, torsion compatibility and embedding/section gauge fixing adds zero physical gravitational canonical pairs.
- The total auxiliary symplectic two-form pulls back to zero on the complete regular solution graph.
- The reduced gravitational symplectic form/primary TT kinetic Hessian are inherited from the single parent Holst sector.
- No second graviton is generated by the finite `O_3` FP graph realization in the KG class.

## `KNOWN_THEOREM`

- Regular sequential Dirac reduction / implicit graph elimination.
- Standard one-pair Holst/ADM gravitational phase-space structure.

## `REFUTED`

- “Combining the finite FP inverse localizers with the readout graph necessarily reintroduces a second gravitational pair.” Not on the regular first-order graph proved here.
- “Off-diagonal couplings between auxiliary blocks invalidate zero-DOF counting by themselves.” Regular sequential Dirac reduction handles them; a rank loss, not mere coupling, would be required.

## `CONJECTURE`

- There exists a compact manifest source-target Diff/Lorentz covariant 4-form whose direct Legendre transform yields exactly this finite `O_3` graph without hidden rank loss.

## `OPEN`

- Explicit manifest 4-form and direct coefficient-complete Legendre transform.
- Boundaries/zero modes/Gribov transitions.
- Dirac/spin-current full bracket analysis.
- Physical source-law/nonlinear selector.
- QFT/vacuum/unitarity/soft sector after classical completion.
