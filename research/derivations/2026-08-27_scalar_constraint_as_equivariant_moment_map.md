# Scalar constraint as an equivariant moment map: forced mixing and the classical closure target

Date: 2026-08-27

## 1. Purpose

After the QFT no-go passes, the central problem returns to the classical parent scalar constraint. This note reorganizes that problem so that we do not search blindly for an `H_BJ` ansatz.

The key point is:

> if the full one-parent classical theory carries a genuine Hamiltonian action of the **single diagonal Diff group** on the corrected symplectic phase space, then the scalar/vector/Gauss constraints are components of one equivariant moment map and their closure is automatic up to boundary cocycles.

Therefore the hard problem is not to guess the scalar-scalar bracket term by term. It is to construct the corrected symplectic form and the diagonal Diff moment map compatible with the two physical readouts.

This immediately fixes the form of the first matter-induced gravitational mixing when the readouts depend on extrinsic curvature/momentum.

## 2. Standard symplectic theorem

Let `(P,Omega)` be a symplectic phase space carrying a Hamiltonian action of a Lie algebra `g` with equivariant moment map `mu:g->C^infty(P)`:

\[
\iota_{X_\xi}\Omega=d\mu_\xi.
\]

Equivariance implies

\[
\boxed{\{\mu_\xi,\mu_\eta\}=\mu_{[\xi,\eta]}}
\]

up to a possible central/boundary cocycle.

Status: `KNOWN_THEOREM`.

For GR in canonical form, the hypersurface-deformation algebra is the algebroid version of this statement; lapse/shift descriptors are field-dependent decompositions of spacetime vector fields.

Status: `KNOWN_THEOREM`.

Thus, for the Born-Janus parent, one should seek a **single diagonal Diff Hamiltonian action** rather than two scalar constraints patched together afterward.

## 3. Full phase space and readouts

Take one gravitational phase space and two independent matter sectors:

\[
\mathcal P
=\mathcal P_G\times\mathcal P_{m+}\times\mathcal P_{m-}.
\]

The physical spatial metric/readouts are functionals of the same parent gravitational state:

\[
q_+=Q_+[z],
\qquad
q_-=Q_-[z].
\]

At the linear physical odd tangent around the symmetric background,

\[
\boxed{DQ_-=-DQ_+}
\]

on the relevant radiative/gravitoelectric physical directions, while pure gauge tangents are transported with the same diagonal Diff.

Status: prior `PROVED_HERE`.

If `Q_sigma` depends only on parent configuration variables, the previously established locality/HDA no-gos apply. The surviving instantaneous class therefore allows momentum/extrinsic-curvature dependence or nonlocal/boundary reconstruction.

## 4. Legendre correction for momentum-dependent readouts

Suppose first that the physical readouts are time-local but depend on

\[
K=K(q,\dot q,N,N^i).
\]

The total Lagrangian is schematically

\[
L=L_G(q,\dot q;N,N^i)
+L_{m+}(Q_+(q,K),\psi_+)
+L_{m-}(Q_-(q,K),\psi_-).
\]

Then the momentum conjugate to `q` is not the bare gravitational momentum:

\[
\boxed{
P^{ij}=\pi_G^{ij}+\mathcal A_+^{ij}+\mathcal A_-^{ij},
}
\]

where

\[
\mathcal A_\sigma^{ij}
:=\frac{\partial L_{m\sigma}}{\partial\dot q_{ij}}.
\]

Status: prior `PROVED_HERE`.

In the geometric variables `(q,pi_G)` the symplectic form therefore contains

\[
\boxed{
\Omega_{mix}
=\delta\int d^3x\,
(\mathcal A_+^{ij}+\mathcal A_-^{ij})\,\delta q_{ij}.
}
\]

A computation of the scalar algebra using the bare ADM bracket while dropping `Omega_mix` is therefore not a valid test of the phase-space-dependent completion.

Status: `PROVED_HERE`.

## 5. Forced Hamiltonian mixing after canonicalization

Use the canonical momentum

\[
P=\pi_G+\mathcal A,
\qquad
\mathcal A:=\mathcal A_++\mathcal A_-.
\]

Then

\[
\pi_G=P-\mathcal A.
\]

The gravitational scalar constraint must therefore be rewritten as

\[
\boxed{
H_G[N;q,P-\mathcal A].
}
\]

Expanding to first order in `mathcal A`,

\[
H_G[N;q,P-\mathcal A]
=H_G[N;q,P]
-\int d^3x\,
\frac{\delta H_G[N]}{\delta P^{ij}(x)}
\mathcal A^{ij}(x)
+O(\mathcal A^2).
\]

Status: `PROVED_HERE`.

Hence the first mixing term is not arbitrary:

\[
\boxed{
H_{mix}^{(1)}[N]
=-\left\langle
\frac{\delta H_G[N]}{\delta P},
\mathcal A_++\mathcal A_-
\right\rangle.
}
\]

Status: `PROVED_HERE`.

For the ADM scalar constraint with convention

\[
H_G[N]
=\int d^3x\,N\left[
\frac{2\kappa}{\sqrt q}
\left(P^{ij}P_{ij}-\frac12P^2\right)
-\frac{\sqrt q}{2\kappa}R
\right],
\]

one has

\[
\frac{\delta H_G[N]}{\delta P^{ij}}
=\frac{4\kappa N}{\sqrt q}
\left(P_{ij}-\frac12q_{ij}P\right).
\]

Therefore

\[
\boxed{
H_{mix}^{(1)}[N]
=-\int d^3x\,
\frac{4\kappa N}{\sqrt q}
\left(P_{ij}-\frac12q_{ij}P\right)
(\mathcal A_+^{ij}+\mathcal A_-^{ij}).
}
\]

Status: `PROVED_HERE` in the stated ADM convention.

This is the first explicit universal cross term forced by a momentum-dependent two-readout Legendre transform.

## 6. Why this matters for the scalar-scalar bracket

A naive additive ansatz

\[
H_{naive}[N]
=H_G[N]+H_{m+}[N]+H_{m-}[N]
\]

computed with the canonical bracket of `(q,P)` omits `H_mix` and therefore does not represent the Legendre transform of the original time-local readout action.

Status: `PROVED_HERE`.

The omitted terms enter the scalar-scalar bracket at the same perturbative order as the state-dependent normal/frame reaction terms whenever `mathcal A_sigma` is first order in the matter/readout coupling.

Status: `PROVED_HERE` by perturbative order counting.

Thus a residual HDA term found in the naive additive bracket cannot be promoted to a no-go until the forced Legendre/moment-map correction has been included.

Status: `PROVED_HERE`.

## 7. Descriptor pull-over is part of the same moment-map problem

Let a parent spacetime deformation vector be represented on each readout by

\[
\rho_{\sigma,z}(N_\sigma,N_\sigma^i)
=N_\sigma n_\sigma+N_\sigma^ie_i^{(\sigma)}.
\]

The same spacetime vector is transported between sheets by

\[
\Phi_{-,z}
=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
\]

Status: prior `PROVED_HERE`.

Because `Phi_-` is state-dependent, the descriptor bracket contains reaction terms

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

Status: prior `PROVED_HERE`.

The York/TT calculation showed that these reaction terms repair the first frozen-structure-function mismatch in the kinematic HDA benchmark.

The present Legendre calculation shows the complementary Hamiltonian fact: if the physical readout uses `K`, the generator itself also receives forced matter-dependent terms.

Therefore the scalar closure problem has **two compulsory corrections**:

\[
\boxed{\text{descriptor reaction} + \text{symplectic/Legendre reaction}.}
\]

Status: `PROVED_HERE` as a structural synthesis.

Testing only one of them is incomplete.

## 8. Candidate parent scalar generator

The correct target is therefore not a strictly additive Hamiltonian. Schematically,

\[
\boxed{
H_{BJ}[N]
=H_G[N;q,P-\mathcal A]
+H_{m+}[\Phi_+(N);Q_+[z],\psi_+]
+H_{m-}[\Phi_-(N);Q_-[z],\psi_-]
+H_{bdry}[N].
}
\]

Here:

- `Phi_sigma(N)` denotes the lapse/shift decomposition of the one parent deformation in the corresponding readout frame;
- `mathcal A` is fixed by the Legendre transform, not an independent field;
- `H_bdry` carries the zero-mode/ADM/Bondi completion if required.

Status: `CONJECTURE` as the full scalar constraint ansatz.

The displayed `H_G[q,P-A]` part is forced for time-local momentum-dependent readouts (`PROVED_HERE`).

## 9. Closure theorem if a Hamiltonian diagonal Diff action exists

Assume:

1. the corrected full symplectic form `Omega` is closed and nondegenerate after quotienting/second-class reduction;
2. the single diagonal Diff action preserves `Omega`;
3. there exists an equivariant moment map `mu_xi` generating that action;
4. boundary charges/cocycles are treated consistently.

Then

\[
\boxed{
\{\mu_\xi,\mu_\eta\}_D
=\mu_{[\xi,\eta]}
+K_{\partial}(\xi,\eta).
}
\]

Status: `KNOWN_THEOREM` applied to the reduced parent phase space.

Consequently, the bulk scalar/vector/Gauss algebra closes automatically. The scalar-scalar bracket is then a **derived consequence**, not an independent miracle.

Status: `PROVED_HERE` as the implication of the theorem.

This reduces the classical frontier to a more precise existence question:

\[
\boxed{
\text{Does the two-readout reconstruction admit one symplectic diagonal-Diff lift and equivariant moment map?}
}
\]

## 10. What can still fail

The moment-map route can fail in several sharp ways.

### F1 — No closed corrected symplectic form

If the readout response produces a would-be `Omega_mix` that cannot be made closed/nondegenerate without adding an independent canonical pair, the minimal architecture fails.

Status: `CONJECTURE` as a possible no-go.

### F2 — Diff action not symplectic

If the physical readout kernel depends on a clock/frame in a way whose variation leaves a physical residue in `L_{X_xi}Omega`, diagonal Diff is not Hamiltonian.

Status: `CONJECTURE`.

### F3 — Moment map nonintegrability

Even if `i_X Omega` is closed, it may fail to be globally/exactly integrable because of boundary/zero-mode terms.

Status: `KNOWN_THEOREM` as a general possibility; status in Born-Janus is `CONJECTURE`.

### F4 — Physical cocycle in the scalar-scalar bracket

A boundary cocycle is acceptable only if it is a genuine asymptotic charge extension. A bulk field-dependent residue not generated by Diff/Gauss/Lorentz is the decisive no-go.

Status: `PROVED_HERE` as the project falsifier.

## 11. Cartan/Holst interpretation

In first-order variables, the parent gravitational pair can remain the standard tetrad/connection (or triad/Ashtekar-Barbero) pair. The novelty should enter through the two reconstructed coframe/metric readouts and the corrected matter contribution to the symplectic potential/moment map.

Status: `CONJECTURE`.

This is preferable to adding a second tetrad kinetic term, already excluded.

The immediate calculation should therefore be performed in two stages:

1. derive the readout-induced correction to the symplectic potential in first-order variables;
2. contract that corrected `Omega` with the **diagonal normal deformation vector field** and test integrability of `i_X Omega`.

If integrable, the resulting functional is the unique scalar generator up to constraints/boundary terms. If not integrable by a bulk residue, the current classical completion class is refuted.

Status: `PROVED_HERE` as the correct decision procedure.

## 12. New concrete falsifier

Define the one-form on phase space

\[
\boxed{
\alpha_N:=\iota_{X_N^{diag}}\Omega_{BJ}.
}
\]

A necessary local condition for existence of the scalar generator is

\[
\boxed{\delta\alpha_N=0}
\]

modulo Gauss/Diff constraints and controlled boundary terms.

Status: `KNOWN_THEOREM` / Hamiltonian-vector-field integrability criterion.

If one finds

\[
\boxed{
\delta\alpha_N\big|_{phys}\neq0
}
\]

for a compact-support perturbation after including both descriptor and Legendre reactions, then **no scalar constraint functional exists for that readout class**.

Status: `PROVED_HERE`.

This is sharper than computing a large `\{H,H\}` ansatz: it tests existence of `H` before closure.

## 13. Current classical priority

The next pass should instantiate `alpha_N` on the simplest nontrivial momentum-dependent readout that survived the earlier kinematic HDA test, using the York/clock-dressed variables or their Cartan analogue.

The order is:

1. compute `Theta_mix` explicitly;
2. compute `Omega_mix=delta Theta_mix`;
3. obtain the diagonal normal-deformation vector `X_N` including frame reaction;
4. form `alpha_N=i_{X_N}(Omega_G+Omega_m+Omega_mix)`;
5. test `delta alpha_N` on a compact-support TT + scalar-matter benchmark;
6. only if it is closed, integrate `alpha_N` to `H_BJ[N]` and then evaluate the scalar-scalar bracket.

This is the present decisive classical program.
