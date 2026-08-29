# Moser transport, Lie-algebroid pull-over, and the 2PM closure reduction

**Date:** 2026-08-29

This pass follows `2026-08-29_sign_lock_and_symplectic_legendre_test.md`. Its purpose is to stop treating the symplectic correction as an independent mystery and to isolate the genuinely nontrivial part of the parent scalar-constraint problem.

All status labels below follow the project convention.

---

## 1. Pure symplectic deformation is locally removable

Let the corrected Cauchy symplectic form be

\[
\Omega_\epsilon=\Omega_0+\epsilon\,\Omega_1+O(\epsilon^2),
\qquad
\Omega_1=\delta\theta_1,
\]

with `Omega_epsilon` nondegenerate on the reduced (non-gauge) directions. In the present application

\[
\theta_1=\int d^3x\,\mathcal A^{ij}\,\delta q_{ij},
\qquad
\mathcal A=\mathcal A_++\mathcal A_-.
\]

The local Moser lemma implies that there is a near-identity field-space diffeomorphism `T_epsilon` such that

\[
\boxed{T_\epsilon^*\Omega_\epsilon=\Omega_0}
\]

order by order, provided the usual local regularity/nondegeneracy assumptions and controlled boundary conditions hold.

At first order, choose a Moser vector field `Y` satisfying, up to the sign convention for `Omega`,

\[
\iota_Y\Omega_0=-\theta_1.
\]

Then

\[
\mathcal L_Y\Omega_0=-\delta\theta_1=-\Omega_1,
\]

so the first-order deformation is removed.

**Status:** `KNOWN_THEOREM` (Moser/Darboux) + `PROVED_HERE` application to the Born-Janus `Omega_mix`.

### Consequence

`Omega_mix` by itself cannot be the local classical no-go. It changes the canonical chart and transports the constraint generators, but it does not change the number of local gravitational DOF.

This sharpens BJ-C111/BJ-C112.

---

## 2. First-class algebras are transported by the same Moser map

Suppose on `(P,Omega_0)` a set of constraints/moment maps `C_A^(0)` satisfies

\[
\{C_A^{(0)},C_B^{(0)}\}_0
=f_{AB}{}^C(z)\,C_C^{(0)}.
\]

Define on `(P,Omega_epsilon)`

\[
\boxed{
C_A^{(\epsilon)}:=C_A^{(0)}\circ T_\epsilon^{-1}.
}
\]

Because `T_epsilon` is a symplectomorphism between the two symplectic structures,

\[
\boxed{
\{C_A^{(\epsilon)},C_B^{(\epsilon)}\}_\epsilon
=
\left(\{C_A^{(0)},C_B^{(0)}\}_0\right)\circ T_\epsilon^{-1}.
}
\]

Therefore

\[
\boxed{
\{C_A^{(\epsilon)},C_B^{(\epsilon)}\}_\epsilon
=f_{AB}{}^{C}(T_\epsilon^{-1}z)\,C_C^{(\epsilon)}.
}
\]

So a first-class algebra remains first-class under the symplectic/Legendre canonicalization.

**Status:** `PROVED_HERE` (direct symplectic pullback argument).

### Important limitation

This does **not** prove that the physically desired Janus generators are exactly these transported generators. It proves only that the symplectic correction has a canonical first-class transport. The true question is whether that transported action coincides with the geometric action prescribed by the two readouts and their pull-over.

---

## 3. The true symplectic obstruction is a mismatch, not `Omega_mix` itself

Let

\[
X_u^{M}:=(T_\epsilon)_*X_u^{(0)}
\]

be the Moser-transported hypersurface-deformation vector field. It preserves the corrected symplectic form:

\[
\mathcal L_{X_u^M}\Omega_\epsilon=0.
\]

Let `X_u^geom` be the vector field demanded by the actual Janus readouts, including:

- common/relative reconstruction;
- state-dependent lapse/shift pull-over;
- momentum/extrinsic-curvature dependence;
- matter co-transport.

Define

\[
\boxed{\Delta X_u:=X_u^{geom}-X_u^M.}
\]

Then

\[
\boxed{
\mathcal L_{X_u^{geom}}\Omega_\epsilon
=
\mathcal L_{\Delta X_u}\Omega_\epsilon.
}
\]

Equivalently, for

\[
\alpha_u=\iota_{X_u^{geom}}\Omega_\epsilon,
\]

one has

\[
\boxed{
\delta\alpha_u
=
\mathcal L_{\Delta X_u}\Omega_\epsilon.
}
\]

Thus the local integrability/no-go test is really:

\[
\boxed{
\Delta X_u\ \text{must be symplectic (or Hamiltonian) modulo gauge/boundary.}
}
\]

**Status:** `PROVED_HERE`.

This replaces the overly coarse wording “test whether `Omega_mix` obstructs the scalar constraint”.

---

## 4. The Legendre reaction is precisely the Moser transport of the normal velocity

In canonical variables `P`, a time-local `K`-dependent readout gives

\[
\pi_G=P-\mathcal A,
\]

so

\[
H_G[N;q,\pi_G]=H_G[N;q,P-\mathcal A].
\]

To first order in `A`,

\[
H_{mix}^{(1)}[N]
=-\left\langle
\frac{\delta H_G[N]}{\delta P},\mathcal A
\right\rangle.
\]

For ADM,

\[
\frac{\delta H_G[N]}{\delta P^{ij}}
=\frac{4\kappa N}{\sqrt q}
\left(P_{ij}-\frac12q_{ij}P\right).
\]

If `A` is independent of `P` at the order tested, the induced correction to the normal velocity is

\[
\boxed{
\Delta_X q_{ij}
=
-\frac{4\kappa N}{\sqrt q}
\left(\mathcal A_{ij}-\frac12q_{ij}\mathcal A\right).
}
\]

For a TT `A`, this reduces to

\[
\boxed{
\Delta_X q_{ij}^{TT}
=-\frac{4\kappa N}{\sqrt q}\mathcal A_{ij}^{TT}.
}
\]

This is not a new mode. It is the deterministic normal-velocity reaction associated with the canonical momentum shift.

**Status:** `PROVED_HERE`.

It is the explicit first-order Moser/Legendre transport of the scalar generator.

---

## 5. Same-sign bulk matter action gives an odd/even source hierarchy

The sign audit from the previous pass fixed the effective bulk matter action to the same sign:

\[
S_m=S_m^+[g_+]+S_m^-[g_-],
\]

while the physical readouts satisfy, on a reduced odd coordinate `u`,

\[
g_+=\bar g+\epsilon h+\epsilon^2c+O(\epsilon^3),
\]

\[
g_-=\bar g-\epsilon h+\epsilon^2c+O(\epsilon^3).
\]

Taylor expand each matter action around `gbar`:

\[
S_m^+[g_+]
=S_+^0
+\epsilon\,DS_+[h]
+\epsilon^2\left(DS_+[c]+\frac12D^2S_+[h,h]\right)
+O(\epsilon^3),
\]

\[
S_m^-[g_-]
=S_-^0
-\epsilon\,DS_-[h]
+\epsilon^2\left(DS_-[c]+\frac12D^2S_-[h,h]\right)
+O(\epsilon^3).
\]

Therefore

\[
\boxed{
S_m^{(1)}=(DS_+-DS_-)[h],
}
\]

while

\[
\boxed{
S_m^{(2)}=(DS_++DS_-)[c]
+\frac12(D^2S_++D^2S_-)[h,h].
}
\]

Since `DS_sigma` is the stress-tensor insertion,

\[
\boxed{
\text{relative/odd 1PM couples to }T_+-T_-,
}
\]

and

\[
\boxed{
\text{common/even 2PM couples to the sum }T_++T_-
\text{ plus even matter Hessians.}
}
\]

**Status:** `PROVED_HERE`.

This is a useful nonlinear signature of the one-phase-space completion: difference at the odd tangent, sum/even backreaction in the common correction. It is not asserted as a published Janus equation.

---

## 6. Consolidated hard 2PM existence statement

The previous passes already established four separate ingredients around Minkowski, for compact-support/nonzero spatial modes and after removing Killing/zero-mode ambiguities:

1. **constraint block:** scalar and longitudinal common corrections are fixed elliptically by ADM constraints; the scalar example was computed explicitly (`BJ-C126`--`BJ-C128`);
2. **gauge block:** the second-order common/relative readout admits a gauge lift, and the York relational shift cancels the first nontrivial HDA mismatch (`BJ-C077`--`BJ-C092`);
3. **TT block:** the forced common TT admits the pseudodifferential solution
   \[
   F_2^{TT}=-S_2^{TT}/D
   \]
   away from the zero mode (`BJ-C059`);
4. **radiative resonance:** the real nonzero 3-wave resonant TT source vanishes (`BJ-C055`), so there is no real hard 2PM resonance obstruction requiring a new homogeneous TT datum.

Hence, on the stated hard/nonzero-mode domain, one can assemble a formal second-order readout

\[
\boxed{
g_\pm=\bar g\pm h+B_2[z,z]+O(\epsilon^3)}
\]

with

\[
\boxed{
B_2=B_{constraint}+B_{TT}+B_{gauge},
}
\]

where every displayed block is a functional of the **same parent state** and no new homogeneous TT pair is introduced.

The unresolved part is the zero-mode/charge/boundary sector and the compatibility of this reconstructed readout with the full matter-coupled scalar moment map.

**Status:** `PROVED_HERE` as a formal perturbative existence statement under the listed invertibility, hard-mode and boundary assumptions.

This is stronger than merely saying that individual 2PM tests pass.

---

## 7. Exact geometric pull-over solves the kinematic HDA problem

For each readout metric, let

\[
\rho_{\sigma,z}(N,N^i)
=Nn_\sigma+N^ie_i^{(\sigma)}
\]

map ADM descriptors to the corresponding spacetime deformation. The geometric pull-over is

\[
\boxed{
\Phi_{-,z}
=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

Because `tau_*` is a Lie-bracket automorphism of spacetime vector fields, the induced descriptor map satisfies the Lie-algebroid morphism identity including the field-dependence/reaction terms.

Thus, whenever the normals/tangent frames exist and `rho_sigma` are invertible, the mismatch of the two sector structure functions is a **coordinate/frame problem**, not an independent algebraic obstruction.

**Status:** `PROVED_HERE` (consolidation of BJ-C094--BJ-C096).

The first nontrivial York/TT calculation is an explicit local check of this exact geometric statement.

---

## 8. Conditional parent-closure theorem

Assume:

1. a single parent Cauchy phase space with corrected nondegenerate symplectic form `Omega_BJ`;
2. two time-local readouts `E_±[z]` carrying no independent Cauchy data;
3. exact diagonal Diff/Lorentz equivariance of the readouts and matter co-dressing;
4. the exact geometric descriptor pull-over `Phi_sigma`;
5. same-sign standard matter actions in the two readouts;
6. regular Legendre map modulo the usual gauge degeneracy and controlled boundaries.

Then the total diagonal Diff/Lorentz action is a symplectic Lie-algebroid action. Locally, its moment maps are first class, and their bracket is the parent HDA/Gauss algebra up to controlled boundary terms.

In particular, under these assumptions one scalar constraint is sufficient; a second gravitational scalar generator is neither required nor allowed by the one-phase-space architecture.

**Status:** `KNOWN_THEOREM` for the Noether/Hamiltonian-action implication + `PROVED_HERE` application/assembly of the hypotheses.

### What this theorem does **not** prove

It does not prove assumption 2--3: namely, the existence of a globally valid, time-local, fully Diff-equivariant nonlinear Janus readout with the required physical grading. That remains the central constructive problem.

So the classical frontier is now sharper:

\[
\boxed{
\text{construct/refute the time-local equivariant readout, not an arbitrary second scalar constraint.}
}
\]

---

## 9. Revised P0 falsifier

After Moser/Darboux canonicalization, define the geometric-vs-transport mismatch

\[
\Delta X_u=X_u^{geom}-X_u^M.
\]

The local symplectic falsifier is

\[
\boxed{
\mathfrak O_u
:=\mathcal L_{\Delta X_u}\Omega_{BJ}.
}
\]

A nonzero compact-support physical component is a no-go for the candidate readout.

If `mathfrak O_u=0`, the remaining nontrivial test is the **second-order consistent-deformation equation** for the physical Hamiltonian/readout deformation. Schematically, after canonicalization,

\[
\boxed{
\mathcal R_2[N,M]
=
\{H_1[N],H_1[M]\}
+\{H_0[N],H_2[M]\}
-\{H_0[M],H_2[N]\}
-\text{(pulled-over Diff/Gauss terms)}.
}
\]

The completion requires

\[
\boxed{\mathcal R_2[N,M]\approx0}
\]

for compact-support data, where `H_2` contains the common Hessian `B_2`, the even matter Hessians, and the Legendre reaction fixed above.

This is now the most direct perturbative route to either the first explicit Born-Janus scalar generator or a sharp classical no-go.
