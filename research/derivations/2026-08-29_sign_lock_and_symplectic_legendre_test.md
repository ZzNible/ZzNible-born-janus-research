# Janus sign lock and the symplectic/Legendre obstruction

**Date:** 2026-08-29

This note is a red-team correction and continuation of `2026-08-29_opposite_normal_orientation_matter_hda.md`.

The earlier pass correctly observed that `H_+-H_-` is itself compatible with the shared-metric HDA, but it then combined that extra minus sign with an **odd metric readout** and incorrectly kept the Janus source difference. The two signs actually cancel. The correction below is important because it fixes the bulk interpretation of antichrony.

## 1. General sign bookkeeping

Let the parent scalar generator contain the two matter sectors with effective coefficients

\[
H_{mat}[N]=c_+H_+[N]+c_-H_-[N],
\qquad c_\pm\in\{+1,-1\}.
\]

On the physical odd gravitational tangent, write

\[
Dg_+=L,\qquad Dg_-=-L.
\]

The parent gravitational source obtained by the chain rule is then

\[
\mathcal J
=L^\dagger\big(c_+T_+-c_-T_-\big).
\]

Fix `c_+=+1`. The Janus relative source

\[
\boxed{\mathcal J\propto T_+-T_-}
\]

requires

\[
\boxed{c_-=+1.}
\]

If an opposite lapse/normal orientation is inserted as `c_-=-1`, then

\[
\boxed{\mathcal J\propto T_++T_-}
\]

because the orientation sign and the odd readout Jacobian cancel.

**Status:** `PROVED_HERE`.

This is the classical analogue of the previously found ket-bra sign cancellation (`D-040`).

## 2. HDA closure does not choose the source sign

At a shared metric `q`, for two independent minimally coupled matter sectors,

\[
\{H_\sigma[N],H_\sigma[M]\}=D_\sigma[\beta_q(N,M)].
\]

For either choice `c_-=+1` or `c_-=-1`, since `c_-^2=1`,

\[
\boxed{
\{H_+[N]+c_-H_-[N],H_+[M]+c_-H_-[M]\}
=(D_++D_-)[\beta_q].
}
\]

Thus both the sum and the difference of scalar constraints are algebraically compatible with the shared-metric HDA. The HDA alone therefore does **not** decide which sign is Janus-compatible.

The chain-rule source does decide it: with an odd metric readout, the effective bulk scalar coefficients must have the same sign.

**Status:** `PROVED_HERE`.

## 3. Consequence for antichrony

The current one-phase-space architecture must not encode the JSG/antichrone grading by inserting a second minus sign in the **bulk parent scalar coefficient** of the minus matter sector.

Instead, the surviving interpretation is:

- same effective sign in the parent scalar moment map;
- odd physical metric/readout Jacobian on the Janus physical tangent;
- antichrony/JSG sign encoded in deck/oriented charge/time-orientation readouts and asymptotic folding, not as `H_- -> -H_-` inside the bulk scalar constraint.

This keeps

\[
\boxed{T_+-T_-}
\]

while avoiding a wrong-sign matter kinetic term.

**Status:** `PROVED_HERE` as a constraint on the present completion architecture; the global physical interpretation of JSG antichrony remains a completion question.

## 4. Two distinct metrics: frozen HDA mismatch remains, independent of the scalar sign

Take

\[
q_+=q_0+\epsilon r+O(\epsilon^2),
\qquad
q_-=q_0-\epsilon r+O(\epsilon^2).
\]

Then for either `c_-=+1` or `-1`, the square of the scalar coefficient in the `H-H` bracket gives

\[
\{H_{mat}[N],H_{mat}[M]\}
=D_+[\beta_+]+D_-[\beta_-].
\]

With

\[
w_j=N\partial_jM-M\partial_jN,
\]

one gets

\[
\boxed{
D_{diag}[q_0^{-1}w]
+\epsilon(D_--D_+)[r^{ij}w_j]
+O(\epsilon^2).
}
\]

So the frozen-descriptor mismatch found in the previous pass remains valid.

With the **correct Janus sign choice** `c_-=+1`, the background lapse descriptors are same-sign, while the first-order frame reactions are odd:

\[
\Phi_+(N,0)=(N,b_+[N]),
\qquad
\Phi_-(N,0)=(N,b_-[N]),
\]

and a common parent shift requires

\[
\boxed{
R_Nb_+[M]-R_Mb_+[N]=+r^{ij}w_j,
}
\]

\[
\boxed{
R_Nb_-[M]-R_Mb_-[N]=-r^{ij}w_j.
}
\]

This is the correct sign assignment for the HDA pull-over in the odd-readout branch.

**Status:** `PROVED_HERE`.

## 5. Symplectic correction: a general Cartan identity

Let

\[
\Theta=\Theta_0+\theta_A,
\qquad
\theta_A=A_a\,\delta q^a,
\]

and

\[
\Omega=\delta\Theta=\Omega_0+\delta\theta_A.
\]

Suppose a desired infinitesimal symmetry `X` is Hamiltonian for `Omega_0`:

\[
\iota_X\Omega_0=\delta H_0.
\]

Cartan's identity gives

\[
\iota_X\delta\theta_A
=\mathcal L_X\theta_A-\delta(\iota_X\theta_A).
\]

Therefore, if the symplectic-potential correction is equivariant up to an exact field-space term,

\[
\boxed{\mathcal L_X\theta_A=\delta F_X,}
\]

then

\[
\boxed{
\iota_X\Omega
=\delta\left(H_0+F_X-\iota_X\theta_A\right).
}
\]

So the corrected moment map exists and the forced Hamiltonian correction is

\[
\boxed{H_{mix}=F_X-\iota_X\theta_A.}
\]

If `theta_A` is strictly invariant, `F_X=0` and

\[
\boxed{H_{mix}=-A_aXq^a.}
\]

**Status:** `PROVED_HERE` (direct Cartan-identity calculation).

This sharpens `D-042`/`D-043`: `Omega_mix` and `H_mix` are not independent tunings. The actual obstruction is the non-exact part of `L_X theta_A`.

Equivalently, because `delta Omega=0`,

\[
\boxed{
\delta(\iota_X\Omega)=\mathcal L_X\Omega.
}
\]

Thus the integrability test `delta alpha_N=0` is exactly the statement that the desired normal-deformation vector field preserves the corrected symplectic form.

## 6. Relation to the Legendre momentum shift

For a time-local readout with physical `K` dependence, the Lagrangian momentum has the form

\[
P_a=p_a+A_a.
\]

In canonical variables `P`, the gravitational Hamiltonian becomes

\[
H_G(q,P-A).
\]

To first order in `A`,

\[
H_G(q,P-A)
=H_G(q,P)-\frac{\partial H_G}{\partial P_a}A_a+O(A^2).
\]

But

\[
X_Gq^a=\frac{\partial H_G}{\partial P_a},
\]

so

\[
\boxed{H_{mix}^{(1)}=-A_aX_Gq^a,}
\]

which is exactly the strict-equivariance case of the Cartan formula above.

**Status:** `PROVED_HERE`.

Hence the previously derived Legendre cross-term is precisely the moment-map correction required by the symplectic potential shift.

## 7. Sharpening the allowed `K` dependence

Around a flat time-symmetric slice,

\[
K_{ij}=0,
\]

and an infinitesimal normal deformation gives

\[
\delta_NK_{ij}=-\partial_i\partial_jN.
\]

Consider the most general rotationally invariant **ultralocal linear** correction of a spatial metric by `K`:

\[
\Delta q_{ij}=aK_{ij}+b\delta_{ij}K.
\]

Then

\[
\delta_N\Delta q_{ij}
=-a\partial_i\partial_jN-b\delta_{ij}\Delta N.
\]

The first term is the symmetrized gradient of a local shift (`v_i=-(a/2)\partial_iN`) and is therefore a frame displacement at this order. The second term cannot be produced for arbitrary `N` by such a local isotropic shift without an inverse spatial operator. Thus local normal covariance forces

\[
\boxed{b=0}
\]

within this ansatz, while the remaining `aK_ij` term is equivalent at linear order to evaluating the induced metric on a nearby normal-displaced slice.

**Status:** `PROVED_HERE` in the stated flat, rotationally invariant, ultralocal-linear subclass.

So a genuinely physical `K`-dependent readout is pushed again toward nonlocal/reduced projectors or extra geometric structure.

## 8. Minimal nonlocal candidate

For nonzero spatial modes, the TT projector annihilates a pure Hessian:

\[
P_{TT}(\partial_i\partial_jN)=0.
\]

Therefore

\[
\boxed{\Delta q^{phys}_{ij}=\lambda(P_{TT}K)_{ij}}
\]

is invariant under the linearized normal gauge variation above, while depending on physical momentum data.

This is not a proposed final Janus readout; it is a diagnostic candidate showing why the surviving physical `K` dependence is naturally spatially pseudodifferential.

**Status:** `CONJECTURE` as a seed for the nonlinear completion; the displayed linear gauge property is `PROVED_HERE`.

## 9. Symplectic potential generated by the TT seed

For a minimally coupled matter sector, define its spatial stress response by

\[
\delta L_m
=\frac12\int d^3x\,N\sqrt q\,S^{ij}\delta q_{ij}+\cdots.
\]

Using

\[
\Delta q_{ij}=\lambda(P_{TT}K)_{ij},
\qquad
K_{ij}=\frac1{2N}(\dot q_{ij}-2D_{(i}N_{j)}),
\]

one obtains at first order

\[
\boxed{
A^{ij}=\frac{\lambda}{4}\sqrt q\,(P_{TT}S)^{ij}.
}
\]

For a common `K` correction and the correct same-sign bulk matter coefficients,

\[
\boxed{
A^{ij}_{tot}=\frac{\lambda}{4}P_{TT}\left[\sqrt q(S_+^{ij}+S_-^{ij})\right].
}
\]

The corresponding leading gravitational correction is

\[
\boxed{
H_{mix}^{(1)}[N]
=-\int d^3x\,\frac{4\kappa N}{\sqrt q}
(P_{ij}-\tfrac12q_{ij}P)A_{tot}^{ij}.
}
\]

Because `A_tot` is TT in this benchmark, the correction shifts only the physical TT momentum block at this order; it does not introduce a new canonical pair.

**Status:** `PROVED_HERE` for this diagnostic TT seed.

## 10. Updated P0 target

The key questions are now separated cleanly:

1. **source sign:** fixed — same bulk scalar sign plus odd readout gives `T_+-T_-`;
2. **frozen structure-function mismatch:** fixed at first nontrivial order by the odd frame/pull-over reaction already seen in York/TT;
3. **symplectic correction:** not an independent free term; `Omega_mix` and `H_mix` form a matched Cartan/Legendre pair;
4. **remaining obstruction:** whether the complete physical `K`-dependent/nonlocal readout makes the full `theta_mix` equivariant under the parent normal deformation.

The next decisive object is therefore

\[
\boxed{
\mathfrak O_N:=\mathcal L_{X_N^{diag}}\theta_{mix}
\quad\text{mod exact field-space terms and controlled boundaries}.
}
\]

If `mathfrak O_N` has a non-exact compact-support part, the scalar moment map does not exist for that readout. If it is exact, `H_mix` is fixed by the formula above and one proceeds directly to the `H-H` bracket.
