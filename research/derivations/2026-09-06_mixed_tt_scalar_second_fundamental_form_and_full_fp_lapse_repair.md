# Mixed TT--scalar second fundamental form and full-FP lapse repair

**Date:** 2026-09-06

## Purpose

The previous pass reinterpreted the nonlinear common metric correction as the second fundamental form of the one-parent constraint/solution manifold embedded in ambient metric space.  The next genuinely new object is therefore the mixed projection

\[
\mathcal B_2^{TT,S}.
\]

This note computes an explicit mixed TT--scalar constraint witness on a flat time-symmetric slice and then revisits the HDA descriptor map when the relative normal scale is matter-dressed.

The main results are:

1. the mixed TT--scalar second fundamental form is generically nonzero for nonparallel modes;
2. its constraint-normal scalar projection is a pseudodifferential order-zero operator with an inverse-Laplacian / angular-projector structure;
3. parallel TT/scalar wavevectors are a special zero of the mixed curvature source and therefore are not a sufficient benchmark;
4. a finite-jet bare mixed common reconstruction is excluded on the generic nonparallel witness;
5. the apparent HDA lapse defect caused by a matter-dressed normal scale can be canceled on the gauge slice by a natural FP lapse-reaction term, exactly parallel to the previously derived FP shift repair;
6. therefore the mixed spatial constraint does **not** yet produce a one-parent no-go.  The remaining obstruction must be sought in the off-slice/horizontal reduced Hamiltonian bracket, not in the instantaneous mixed scalar constraint itself.

---

## 1. Flat time-symmetric mixed benchmark

Work on a flat spatial slice with

\[
q_{ij}^{(0)}=\delta_{ij},
\qquad
K_{ij}^{(0)}=0,
\]

and fix nonzero Fourier modes so that all inverse Laplacians are understood with the declared boundary prescription.

Take a TT mode with wavevector along `z`:

\[
\boxed{
 t_{ij}(x)
 =T_{ij}e^{ikz},
}
\]

with

\[
\boxed{
T_{ij}
=\begin{pmatrix}
 a & b & 0\\
 b & -a & 0\\
 0 & 0 & 0
\end{pmatrix}.
}
\]

Then

\[
\partial^it_{ij}=0,
\qquad
\operatorname{tr}t=0.
\]

Status: `PROVED_HERE` / direct TT check.

Take a scalar spatial-harmonic mode

\[
\boxed{
 s_{ij}(x)
 =S_{ij}(\ell)\,\Psi_\ell e^{i\ell\cdot x},
}
\]

with

\[
\boxed{
S_{ij}(\ell)
=2\left(\delta_{ij}+\frac{\ell_i\ell_j}{\ell^2}\right).
}
\]

Indeed this is the Fourier form of

\[
h^S_{ij}=2\psi\delta_{ij}+2\partial_i\partial_jE,
\qquad
\Delta E=\psi.
\]

It satisfies

\[
\partial^j s_{ij}-\frac12\partial_i s=0.
\]

Status: `PROVED_HERE`.

Use the two-parameter perturbation

\[
q_{ij}
=\delta_{ij}
+\epsilon\,t_{ij}
+\delta\,s_{ij}
+O(\epsilon^2,\epsilon\delta,\delta^2).
\]

---

## 2. Exact mixed scalar-curvature coefficient

Expand the spatial scalar curvature as

\[
R[q]
=\epsilon R_T^{(1)}
+\delta R_S^{(1)}
+\epsilon\delta R_{TS}^{(2)}
+\cdots.
\]

For the TT mode

\[
R_T^{(1)}=0.
\]

For the scalar harmonic mode

\[
R_S^{(1)}=4\ell^2\Psi_\ell e^{i\ell\cdot x}
\]

in Fourier-sign convention `Delta e^{i ell x}=-ell^2 e^{i ell x}`.

Status: `PROVED_HERE`.

A direct expansion of the Christoffel symbols and Ricci scalar to mixed order gives

\[
\boxed{
R_{TS}^{(2)}(k,\ell)
= -\Psi_\ell
\left[T_{AB}\ell_A\ell_B\right]
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}
\,e^{i(k\hat z+\ell)\cdot x},
}
\]

where `A,B` run over the plane transverse to the TT wavevector, i.e. `x,y`.

Equivalently,

\[
\boxed{
T_{AB}\ell_A\ell_B
=a(\ell_x^2-\ell_y^2)+2b\ell_x\ell_y.
}
\]

Status: `PROVED_HERE` by direct tensor expansion.

This formula is the first explicit mixed TT--scalar second-variation symbol obtained in the project.

---

## 3. Selection rules

### Parallel scalar and TT wavevectors

If

\[
\ell_x=\ell_y=0,
\]

then

\[
T_{AB}\ell_A\ell_B=0
\]

and therefore

\[
\boxed{R_{TS}^{(2)}=0.}
\]

Status: `PROVED_HERE`.

Thus a collinear/parallel TT--scalar test is accidentally blind to the generic mixed embedding curvature.

### Generic nonparallel modes

For a generic transverse component of `ell`,

\[
T_{AB}\ell_A\ell_B\neq0
\]

except on the polarization nodal directions.

Hence

\[
\boxed{R_{TS}^{(2)}\neq0}
\]

generically.

Status: `PROVED_HERE`.

This makes the mixed TT--scalar block a genuine new consistency condition, not a consequence of the separate TT and scalar tests.

---

## 4. Orthogonal real-mode witness

Take the simplest plus-polarized real TT wave and a scalar mode orthogonal to it:

\[
\boxed{
H(z)=A\cos(kz),
\qquad
\psi(x)=B\cos(\ell x),
}
\]

with

\[
t_{ij}=\operatorname{diag}(H,-H,0),
\]

and

\[
s_{ij}=\operatorname{diag}(4\psi,2\psi,2\psi).
\]

A direct real-space expansion gives

\[
\boxed{
R_{TS}^{(2)}
=2\left(H\,\partial_x^2\psi
+\psi\,\partial_z^2H\right).
}
\]

Therefore

\[
\boxed{
R_{TS}^{(2)}
=-2(k^2+\ell^2)H\psi.
}
\]

Status: `PROVED_HERE`.

This agrees exactly with the general Fourier symbol above.

---

## 5. Constraint-normal mixed common correction

On the time-symmetric frozen-second-order-source sub-benchmark, the mixed Hamiltonian constraint is

\[
\boxed{
R^{(1)}[c_{TS}]
=-R_{TS}^{(2)}.
}
\]

Status: setup for the isolated gravitational mixed-Hessian witness.  A fully coupled matter calculation may add a mixed second-order density term and must be treated separately.

Choose a scalar spatial-harmonic representative for the common correction:

\[
\boxed{
(c_{TS})_{ij}
=2\chi\delta_{ij}
+2\partial_i\partial_jE_c,
\qquad
\Delta E_c=\chi.
}
\]

Then

\[
\boxed{
R^{(1)}[c_{TS}]=-4\Delta\chi.
}
\]

Hence

\[
\boxed{
\Delta\chi
=\frac14R_{TS}^{(2)}.
}
\]

with the sign following the displayed convention.

Equivalently, for a Fourier pair with total momentum

\[
p=k\hat z+\ell,
\]

\[
\boxed{
\chi_{TS}(k,\ell)
=-\frac{R_{TS}^{(2)}(k,\ell)}{4p^2}.
}
\]

Substituting the explicit curvature symbol gives

\[
\boxed{
\chi_{TS}
=
\frac{\Psi_\ell\,[T_{AB}\ell_A\ell_B]}{4|k\hat z+\ell|^2}
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}.
}
\]

Status: `PROVED_HERE` under the frozen-source/time-symmetric constraint assumptions.

The full horizontal scalar representative is

\[
\boxed{
(c_{TS})_{ij}(p)
=2\chi_{TS}(p)
\left(\delta_{ij}+\frac{p_ip_j}{p^2}\right).
}
\]

Status: `PROVED_HERE`.

---

## 6. Explicit orthogonal solution

For the orthogonal cosine witness,

\[
R_{TS}^{(2)}=-2K^2H\psi,
\qquad
K^2:=k^2+\ell^2,
\]

and

\[
\Delta(H\psi)=-K^2H\psi.
\]

Therefore

\[
\boxed{
\chi=\frac12H\psi.
}
\]

One convenient harmonic representative is

\[
\boxed{
(c_{TS})_{ij}
=H\psi\,\delta_{ij}
-\frac1{K^2}\partial_i\partial_j(H\psi).
}
\]

Indeed

\[
L_i(c_{TS})=0
\]

and

\[
R^{(1)}[c_{TS}]
=+2K^2H\psi
=-R_{TS}^{(2)}.
\]

Status: `PROVED_HERE`.

Thus the mixed second fundamental form is explicitly nonzero even though no independent scalar graviton datum has been introduced.

---

## 7. Pseudodifferential order and locality

The mixed normal symbol contains

\[
\boxed{|k\hat z+\ell|^{-2}}
\]

from the inverse scalar-constraint operator.

Power counting gives:

- `T_AB ell_A ell_B` contributes degree two;
- `(2k^2+k ell_z+2ell^2)/ell^2` contributes degree zero after the displayed ratio;
- division by `|k+ell|^2` lowers degree by two.

Hence

\[
\boxed{\mathcal B_2^{TT,S,N}\text{ is an order-zero pseudodifferential bilinear operator}.}
\]

Status: `PROVED_HERE` on the flat nonzero-mode benchmark.

This is important: the mixed readout is nonlocal on the slice but does not introduce a higher-derivative UV kinetic order.

A finite-jet bilinear differential operator would have a polynomial Fourier symbol.  The generic factor `|k+ell|^{-2}` cannot be represented by such a polynomial for all nonparallel modes.

Therefore:

\[
\boxed{
\texttt{REFUTED: a finite-jet bare mixed common map reproduces the generic frozen-source TT--scalar Hamiltonian constraint on this patch.}
}
\]

Status: `REFUTED` under the stated frozen-source/time-symmetric assumptions.

This is consistent with, and sharper in the mixed channel than, the earlier finite-jet grading no-go.

---

## 8. Soft/corner behavior

Let the total mixed momentum

\[
p=k\hat z+\ell
\]

approach zero.

For `ell=-k zhat+p`, the TT contraction behaves as

\[
T_{AB}\ell_A\ell_B
=T_{AB}p_Ap_B.
\]

Meanwhile the remaining frequency factor tends to a nonzero multiple of `k^2`.

Thus the leading mixed scalar correction behaves schematically as

\[
\boxed{
\chi_{TS}
\sim
\frac{T_{AB}p_Ap_B}{p^2}
}
\]

up to a finite coefficient.

Status: `PROVED_HERE` at the symbol level.

The limit is finite along fixed directions but direction-dependent at `p=0`; it is an angular projector rather than a regular polynomial symbol.

Therefore the total-zero-momentum corner must be treated with global/boundary data rather than by naive continuation of the nonzero-mode inverse Laplacian.

Status: `PROVED_HERE` as a scope statement for this symbol.

---

## 9. Interpretation as mixed embedding curvature

The preceding solution is exactly the mixed normal component of the second fundamental form introduced in the previous note:

\[
\boxed{
P_N\mathcal B_2(t,s)
=-A_N^{-1}P_{RanA}F_{gg}^{(2)}[t,s].
}
\]

Here the scalar Hamiltonian constraint provides `A_N=R^(1)` on the scalar-normal block and the explicit nonzero source is `R_TS^(2)`.

Thus:

\[
\boxed{
\mathcal B_2^{TT,S,N}\neq0
}
\]

generically.

Status: `PROVED_HERE` on the benchmark.

This refutes any architecture in which the nonlinear metric embedding is assumed block-diagonal between hard TT and constrained scalar sectors at second order.

More precisely:

\[
\boxed{
\texttt{REFUTED: }\mathcal B_2^{TT,S}=0
\texttt{ universally on source-rich nonparallel perturbations.}
}
\]

Status: `REFUTED` for the frozen-source gravitational constraint witness; full coupled matter can change the numerical normal source but cannot make the gravitational mixed Hessian itself vanish.

---

## 10. Why this is not an extra scalar graviton

The mixed common solution is obtained by solving an elliptic constraint:

\[
\chi_{TS}=\Delta^{-1}(\text{known bilinear source}).
\]

With the zero/boundary mode fixed, there is no independent homogeneous scalar Cauchy datum.

Therefore

\[
\boxed{
\text{nonzero mixed common scalar}\not\Rightarrow\text{new scalar gravitational pair}.
}
\]

Status: `PROVED_HERE` on the declared elliptic patch.

This is a direct mixed-channel realization of the project's distinction between forced/composite TT or scalar corrections and independent canonical data.

---

## 11. Matter-dressed normal scale reopens the lapse morphism defect

The preceding CMC EOS calculation showed that the relative normal scale must in general be matter-dressed:

\[
\lambda:=a^{-1}=\lambda[z,\psi_+,\psi_-].
\]

For a parent pure-normal descriptor `N`, denote the normal deformation vector field by `X_N`.

If the minus lapse is mapped only by

\[
N_- = \lambda N,
\]

then the field dependence of `lambda` produces in the bracket a lapse component

\[
\boxed{
\mathfrak L_{N,M}
=M X_N\lambda
-N X_M\lambda.
}
\]

Status: `PROVED_HERE` by differentiating the field-dependent descriptor map.

The intrinsic HDA bracket of two pure normal deformations has zero lapse component, so a one-HDA morphism requires this term to be canceled.

The previous time-symmetric proof avoided the issue only in the restricted `lambda(q)` case, where `X_Nq=0` at `K=0`.

A matter-dressed `lambda` does not satisfy that simplification generically.

---

## 12. FP lapse repair

Let `T` be the full coupled FP-normalized normal gauge coordinate satisfying on the gauge slice `S`

\[
\boxed{
T|_S=0,
\qquad
X_NT|_S=N.
}
\]

Status: previous `PROVED_HERE` exact slice normalization.

Define the linear descriptor operator

\[
\boxed{
\mathcal L_\lambda[N]
:=X_N\lambda\big|_S.
}
\]

Now extend the minus lapse off the gauge slice by

\[
\boxed{
N_-^{FP}[N]
=\lambda N
+T\,\mathcal L_\lambda[N].
}
\]

The correction itself vanishes on the slice, so the instantaneous physical descriptor remains `lambda N`.

Status: construction.

Compute the field-dependent reaction on the slice:

\[
X_N N_-^{FP}[M]
=M\mathcal L_\lambda[N]
+N\mathcal L_\lambda[M],
\]

and similarly

\[
X_M N_-^{FP}[N]
=N\mathcal L_\lambda[M]
+M\mathcal L_\lambda[N].
\]

Hence

\[
\boxed{
X_N N_-^{FP}[M]
-X_M N_-^{FP}[N]
=0.
}
\]

Status: `PROVED_HERE`.

Thus the FP lapse term cancels the arbitrary matter-dressed scaling defect exactly on the gauge slice.

---

## 13. Combined lapse + shift FP descriptor map

Recall the generalized structure-function mismatch

\[
\boxed{
\mathcal D_a^{ij}
=\lambda^2 q_-^{ij}-q_+^{ij}.
}
\]

The previous shift repair was

\[
\boxed{
V_-^i[N]
=N\mathcal D_a^{ij}\partial_jT.
}
\]

Combine it with the new lapse repair:

\[
\boxed{
\Phi_z(N,0)
=\left(
\lambda N+T\mathcal L_\lambda[N],
\;N\mathcal D_a^{ij}\partial_jT
\right).
}
\]

Status: construction.

On the gauge slice

\[
T=0,
\qquad
\partial_iT=0,
\]

so

\[
\boxed{
\Phi_z(N,0)|_S=(\lambda N,0).
}
\]

---

## 14. Exact normal--normal descriptor closure on the gauge slice

Define

\[
w_j:=N\partial_jM-M\partial_jN.
\]

### Intrinsic minus HDA contribution

Because

\[
(\lambda N)\partial_j(\lambda M)
-(\lambda M)\partial_j(\lambda N)
=\lambda^2w_j,
\]

the intrinsic minus bracket gives shift

\[
\boxed{
\lambda^2q_-^{ij}w_j
=(q_+^{ij}+\mathcal D_a^{ij})w_j.
}
\]

Status: `PROVED_HERE`.

### Shift descriptor reaction

The state derivative of

\[
N\mathcal D_a^{ij}\partial_jT
\]

gives on the slice

\[
\boxed{
-\mathcal D_a^{ij}w_j.
}
\]

Status: previous `PROVED_HERE`.

Thus the total shift is

\[
\boxed{
q_+^{ij}w_j.
}
\]

### Lapse descriptor reaction

By the calculation in the previous section, the new `T L_lambda[N]` term makes the total field-dependent lapse reaction vanish:

\[
\boxed{
\mathfrak L_{N,M}^{FP}=0.
}
\]

Therefore the complete normal--normal descriptor bracket on the gauge slice reproduces the parent HDA descriptor:

\[
\boxed{
[\Phi(N,0),\Phi(M,0)]_{-,field}
=\Phi\left(0,
q_+^{ij}w_j\right)
}
\]

for the pure-normal bracket, assuming the spatial descriptor is identified diagonally on the slice.

Status: `PROVED_HERE` for the descriptor algebra on the normalized gauge slice, for arbitrary nonzero matter-dressed `lambda` and arbitrary `q_\pm` entering `D_a`.

This is stronger than the previous configuration-only-normal-scale result.

---

## 15. What the new repair means geometrically

The simple same-vector decomposition into a fixed pair of relative normals gives only the instantaneous factors `(lambda,b)`.

The terms proportional to the FP coordinate `T` and `dT` are **connection/gauge-return terms** required for the field-dependent descriptor map to be an HDA-algebroid morphism.

Therefore the correct object is not merely

\[
(n_-,e_i^-)
\text{ relative to }
(n_+,e_i^+),
\]

but the pair

\[
\boxed{
(g_-[z],\Phi_{-,z})
}

with `Phi` containing its FP connection reaction.

Status: `PROVED_HERE` as a structural conclusion from the descriptor calculation.

This directly reinforces the earlier conclusion that solving only for `g_-` while freezing the lapse/shift pull-over is insufficient.

---

## 16. Interaction with the mixed TT--scalar embedding curvature

The mixed correction `c_TS` changes `q_-`, and therefore changes

\[
\mathcal D_a^{ij}
=\lambda^2q_-^{ij}-q_+^{ij}.
\]

But the slice cancellation derived above is algebraic in `D_a`: it does not require a special form of the mixed second fundamental form.

Likewise the lapse repair is algebraic in the operator

\[
\mathcal L_\lambda[N]=X_N\lambda|_S.
\]

Hence the nonzero pseudodifferential mixed constraint response is **compatible with the descriptor-level normal--normal HDA morphism on the slice**.

Status: `PROVED_HERE` under the stated normalized-slice assumptions.

This is a restricted positive result: the mixed TT--scalar constraint itself does not yet kill the one-parent route.

---

## 17. Important limitation: descriptor closure is not Hamiltonian closure

The calculation above proves a descriptor/algebroid identity on the gauge slice.

It does **not** prove

\[
\{H_{BJ}[N],H_{BJ}[M]\}
=D[q_+^{ij}w_j]
\]

for the complete reduced Hamiltonian.

Potential remaining defects include:

- symplectic/Legendre reaction from momentum-dependent readouts;
- explicit matter dependence of the reduced Hamiltonian after solving constraints;
- off-slice derivatives of the FP operators;
- mixed TT--scalar momentum/extrinsic-curvature terms;
- boundary/corner terms at total momentum `p=0`;
- horizontal components of the full Dirac/HDA defect `R_H`.

Status: `OPEN`.

The next genuine falsifier therefore moves one level deeper: from descriptor closure to the **horizontal Hamiltonian curvature**.

---

## 18. Revised mixed target

The mixed second fundamental form has now passed the instantaneous scalar constraint test provided one allows the expected elliptic reconstruction.

The next target is the mixed contribution to

\[
\boxed{
R_H[N,M]
=P_H\Big(
\{H[N],H[M]\}
-H[[N,M]_{HDA}]
\Big).
}
\]

Specifically, compute the first term bilinear in

\[
X_{TT}\times X_S
\]

including simultaneously:

1. the mixed embedding curvature `B_2^{TT,S}`;
2. matter-dressed `lambda`;
3. the FP lapse term `T L_lambda[N]`;
4. the FP shift term `N D_a dT`;
5. the Legendre/symplectic correction if the readout depends on parent momentum.

A compact-support nonzero physical horizontal remainder after these terms would be a direct Layer-II no-go.

Status: `CONJECTURE` / next computation.

---

## Claim-status summary

- `PROVED_HERE`: the displayed generic Fourier symbol for the mixed TT--scalar second variation of the spatial scalar curvature.
- `PROVED_HERE`: the mixed curvature vanishes for exactly parallel scalar/TT wavevectors but is generically nonzero for nonparallel modes.
- `PROVED_HERE`: for the orthogonal cosine witness, `R_TS^(2)=-2(k^2+l^2)H psi`.
- `PROVED_HERE`: on the frozen-second-order-source time-symmetric benchmark, the mixed scalar common correction is fixed by an inverse Laplacian and is explicitly `c_ij=H psi delta_ij-(k^2+l^2)^(-1) partial_i partial_j(H psi)` in the orthogonal case.
- `PROVED_HERE`: the mixed normal second fundamental form is pseudodifferential of order zero on the nonzero-mode patch.
- `REFUTED`: a finite-jet bare mixed common map reproduces the generic frozen-source TT--scalar Hamiltonian constraint on this patch.
- `REFUTED`: the nonlinear embedding second jet can be universally block-diagonal with `B_2^{TT,S}=0`; the gravitational mixed Hessian is generically nonzero.
- `PROVED_HERE`: the total-zero-momentum limit contains an angular projector and must be treated as a separate corner/boundary sector.
- `PROVED_HERE`: a matter-dressed relative normal scale produces a lapse descriptor defect `M X_N lambda-N X_M lambda` if the lapse map is only `lambda N`.
- `PROVED_HERE`: the FP lapse correction `T L_lambda[N]`, with `L_lambda[N]=X_N lambda|_S`, cancels that lapse defect exactly on the normalized gauge slice.
- `PROVED_HERE`: together with the previous FP shift correction `N D_a^{ij} partial_jT`, the complete pure-normal descriptor map closes to the parent HDA descriptor on the gauge slice for arbitrary matter-dressed `lambda` and arbitrary `q_pm` entering `D_a`.
- `PROVED_HERE`: the mixed pseudodifferential constraint response is therefore compatible with descriptor-level normal--normal closure on the slice.
- `OPEN`: full reduced Hamiltonian/Dirac HDA closure and the mixed horizontal defect `R_H^{TT,S}`.
