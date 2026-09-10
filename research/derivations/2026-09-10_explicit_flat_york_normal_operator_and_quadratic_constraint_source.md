# Explicit flat York normal operator and quadratic constraint source

**Date:** 2026-09-10

## Executive result

This pass makes the previously abstract normal operator `A_N` and quadratic source `J_2` explicit on the common flat, time-symmetric York patch.

Use ADM variables only as a transparent coordinate chart on the already-assumed torsion-reduced one-Holst phase space.  Take

\[
q_{ij}=\delta_{ij}+\varepsilon h_{ij}+\varepsilon^2 s_{ij}+O(\varepsilon^3),
\qquad
K_{ij}=\varepsilon k_{ij}+\varepsilon^2 t_{ij}+O(\varepsilon^3),
\]

with vanishing background matter.  Normalize the vacuum constraint pair as

\[
\mathcal C=R(q)+K^2-K_{ij}K^{ij}-2\kappa\rho,
\]

\[
\mathcal C_i=D_j(K^j{}_i-\delta^j_iK)-\kappa j_i.
\]

The linear constraint operator at `(delta,0)` is

\[
\boxed{
A(h,k)
=\bigl(Lh,\,Mk\bigr),
}
\]

with

\[
\boxed{
Lh=\partial_i\partial_jh_{ij}-\Delta h,
\qquad
(Mk)_i=\partial^jk_{ij}-\partial_i k.
}
\]

Its formal `L^2` adjoint is

\[
\boxed{
(L^\dagger\alpha)_{ij}
=(\partial_i\partial_j-\delta_{ij}\Delta)\alpha,
}
\]

\[
\boxed{
(M^\dagger v)_{ij}
=-\frac12(\partial_iv_j+\partial_jv_i)
+\delta_{ij}\partial_av^a.
}
\]

Therefore the natural York normal bundle at the flat point may be represented as

\[
\boxed{
(s_N,t_N)=A^\dagger(\alpha,v).
}
\]

The normal operator appearing in the second-order constraint solve is then completely explicit:

\[
\boxed{
AA^\dagger
=\begin{pmatrix}
2\Delta^2&0\\
0&-\frac12(\Delta\delta_i{}^j+3\partial_i\partial^j)
\end{pmatrix}.
}
\]

For every nonzero spatial Fourier mode its symbol is positive definite (up to the overall sign convention for `Delta`):

\[
\boxed{
\sigma(AA^\dagger)(k)
=\begin{pmatrix}
2|k|^4&0\\
0&\frac12\bigl(|k|^2P_T+4|k|^2P_L\bigr)
\end{pmatrix},
\qquad k\neq0.
}
\]

Hence the flat York normal solve is strongly elliptic and invertible on the already-declared nonzero-mode/fixed-boundary patch.

Status: `PROVED_HERE`.

The quadratic source is also explicit.  If `(h,k)` obeys the linear constraints, the `O(epsilon^2)` equations are

\[
\boxed{
Ls+J_H^{(2)}[h,k;\mathrm{matter}]=0,
}
\]

\[
\boxed{
Mt+J_{M,i}^{(2)}[h,k;\mathrm{matter}]=0.
}
\]

The gravitational scalar source is

\[
\boxed{
J_H^{(2),grav}
=R^{(2)}[h]+k^2-k_{ij}k^{ij},
}
\]

and the gravitational momentum source is

\[
\boxed{
J_{M,i}^{(2),grav}
=\partial_jS_2{}^j{}_i
+\Gamma^{(1)j}{}_{jm}S_1{}^m{}_i
-\Gamma^{(1)m}{}_{ji}S_1{}^j{}_m,
}
\]

where

\[
S_1{}^j{}_i=k^j{}_i-\delta^j_i k,
\qquad
S_2{}^j{}_i=-h^{j\ell}k_{\ell i}+\delta^j_i h^{ab}k_{ab}.
\]

An explicit local formula for `R^(2)[h]` is given below in terms of the first two connection coefficients.

Choosing the normal representative

\[
\boxed{
s=L^\dagger\alpha,
\qquad
t=M^\dagger v,
}
\]

reduces the second-order constraint equations to

\[
\boxed{
2\Delta^2\alpha=-J_H^{(2)},
}
\]

\[
\boxed{
-\frac12(\Delta\delta_i{}^j+3\partial_i\partial^j)v_j
=-J_{M,i}^{(2)}.
}
\]

Thus on `k!=0`

\[
\boxed{
\alpha(k)
=-\frac{J_H^{(2)}(k)}{2|k|^4},
}
\]

and

\[
\boxed{
v(k)
=-\left[
\frac{2}{|k|^2}P_T
+\frac{1}{2|k|^2}P_L
\right]J_M^{(2)}(k).
}
\]

Since `L^dagger` carries two derivatives and `M^dagger` one derivative, while the scalar/vector sources carry respectively two/one derivatives at principal order, the reconstructed normal correction is pseudodifferential order zero:

\[
\boxed{(s_N,t_N)\in\Psi^0\,(h,k)^2.}
\]

Status: `PROVED_HERE` on the flat regular patch.

This explicitly realizes the abstract `A_N,J_2` mechanism used in the previous source--target skeleton.

However, an important scope correction is necessary:

\[
\boxed{
\text{this solve fixes the constraint-normal second-order correction, not every forced common TT response of the full spacetime dynamics.}
}
\]

A tangential/dynamical TT particular solution can still be forced by nonlinear evolution without being a new homogeneous graviton datum.  Therefore the earlier project statement that a common `2PM` TT response can exist remains intact.

Status: `PROVED_HERE` scope clarification.

The bridge to Holst is local and invertible at this order: on the torsion-reduced phase space

\[
K_a{}^i=(A_a{}^i-\Gamma_a{}^i[E])/\gamma,
\]

and `h_ij` is the symmetric triad perturbation.  Thus the principal rank/symbol of the operator above is unchanged by passage to the `(E,A)` chart.

Status: `KNOWN_THEOREM` for the Holst/ADM canonical equivalence on the regular patch; `PROVED_HERE` for invariance of the displayed linear rank under that invertible field redefinition.

The remaining P0 is now narrower still: insert the **full two-sheet readout/matter contributions** into `J_H^(2),J_M^(2)` in one convention and compare the resulting normal correction and descriptor reaction coefficient-by-coefficient with the already-proved local `C_2`/HDA construction.

---

## 1. Conventions and scope

Work on a local spatial patch with Euclidean background metric `delta_ij`, zero background extrinsic curvature, and zero background matter stress.

The normalized constraints are

\[
\mathcal C=R+K^2-K_{ij}K^{ij}-2\kappa\rho,
\]

\[
\mathcal C_i=D_j(K^j{}_i-\delta^j_iK)-\kappa j_i.
\]

The overall factors are not essential for the normal operator; they only rescale the matter part of the quadratic source.

Status: convention.

The perturbative expansion is chosen without a factorial at second order:

\[
q=\delta+\varepsilon h+\varepsilon^2s+\cdots,
\qquad
K=\varepsilon k+\varepsilon^2t+\cdots.
\]

This choice fixes all factors below.

---

## 2. Linear scalar constraint operator

The flat linearized scalar curvature is

\[
\boxed{
R^{(1)}[h]
=\partial_i\partial_jh_{ij}-\Delta h,
\qquad h:=\delta^{ij}h_{ij}.
}
\]

Since `K=0` at the background, the quadratic extrinsic-curvature term has no linear part.

Hence

\[
\boxed{Lh:=D\mathcal C|_0[h,0]=\partial_i\partial_jh_{ij}-\Delta h.}
\]

Status: `KNOWN_THEOREM` / direct linearization.

---

## 3. Linear momentum constraint operator

At the flat background,

\[
\boxed{
(Mk)_i
:=D\mathcal C_i|_0[0,k]
=\partial^jk_{ij}-\partial_i k,
\qquad k:=\delta^{ij}k_{ij}.
}
\]

Status: `KNOWN_THEOREM` / direct linearization.

There is no linear `h` contribution because the background `K` vanishes.

---

## 4. Formal adjoint of the scalar block

With compact support/fixed boundary and the flat `L^2` pairing,

\[
\int\alpha\,Lh
=\int h^{ij}(L^\dagger\alpha)_{ij}.
\]

Twice integrating by parts gives

\[
\boxed{
(L^\dagger\alpha)_{ij}
=(\partial_i\partial_j-\delta_{ij}\Delta)\alpha.
}
\]

Status: `PROVED_HERE`.

Applying `L` again,

\[
\begin{aligned}
LL^\dagger\alpha
&=\partial_i\partial_j
(\partial_i\partial_j-\delta_{ij}\Delta)\alpha
-\Delta[(1-3)\Delta\alpha]\\
&=0+2\Delta^2\alpha.
\end{aligned}
\]

Therefore

\[
\boxed{LL^\dagger=2\Delta^2.}
\]

Status: `PROVED_HERE`.

---

## 5. Formal adjoint of the momentum block

For symmetric `k_ij`,

\[
\int v^i(Mk)_i
=\int k^{ij}(M^\dagger v)_{ij}.
\]

Integration by parts gives

\[
\boxed{
(M^\dagger v)_{ij}
=-\frac12(\partial_iv_j+\partial_jv_i)
+\delta_{ij}\partial_av^a.
}
\]

Status: `PROVED_HERE`.

Its trace is

\[
\boxed{\delta^{ij}(M^\dagger v)_{ij}=2\partial_av^a.}
\]

Taking the momentum divergence,

\[
\boxed{
(MM^\dagger v)_i
=-\frac12\Delta v_i
-\frac32\partial_i\partial_av^a.
}
\]

Thus

\[
\boxed{
MM^\dagger
=-\frac12(\Delta I+3\nabla\operatorname{div}).
}
\]

Status: `PROVED_HERE`.

---

## 6. Fourier symbol and ellipticity

Use

\[
\Delta\mapsto-|k|^2,
\qquad
\partial_i\partial_j\mapsto-k_ik_j.
\]

For the scalar block,

\[
\boxed{\sigma(LL^\dagger)=2|k|^4.}
\]

For the vector block,

\[
\sigma(MM^\dagger)
=\frac12(|k|^2\delta_i{}^j+3k_ik^j).
\]

With

\[
P_L{}_{i}{}^j=\frac{k_ik^j}{|k|^2},
\qquad
P_T=I-P_L,
\]

this is

\[
\boxed{
\sigma(MM^\dagger)
=\frac{|k|^2}{2}P_T+2|k|^2P_L.
}
\]

Every eigenvalue is positive for `k!=0`.

Status: `PROVED_HERE`.

The inverse symbol is

\[
\boxed{
\sigma((MM^\dagger)^{-1})
=\frac{2}{|k|^2}P_T
+\frac{1}{2|k|^2}P_L.
}
\]

Status: `PROVED_HERE`.

---

## 7. Explicit second-order scalar-curvature source

Define the first connection coefficient

\[
\boxed{
\Gamma^{(1)k}{}_{ij}
=\frac12(\partial_ih^k{}_j+\partial_jh^k{}_i-\partial^kh_{ij}).
}
\]

The coefficient quadratic in `h` coming from the inverse metric in the Christoffel symbol is

\[
\boxed{
\Gamma^{(2)k}{}_{ij}
=-\frac12h^{k\ell}
(\partial_ih_{j\ell}+\partial_jh_{i\ell}-\partial_\ell h_{ij}).
}
\]

The linear Ricci tensor is

\[
\boxed{
R^{(1)}_{ij}
=\frac12
(\partial_k\partial_ih^k{}_j
+\partial_k\partial_jh^k{}_i
-\Delta h_{ij}
-\partial_i\partial_jh).
}
\]

Then the coefficient quadratic in `h` in the scalar curvature is

\[
\boxed{
\begin{aligned}
R^{(2)}[h]={}&-h^{ij}R^{(1)}_{ij}\\
&+\delta^{ij}
\Bigl[
\partial_k\Gamma^{(2)k}{}_{ij}
-\partial_j\Gamma^{(2)k}{}_{ik}\\
&\qquad
+\Gamma^{(1)k}{}_{k\ell}\Gamma^{(1)\ell}{}_{ij}
-\Gamma^{(1)k}{}_{j\ell}\Gamma^{(1)\ell}{}_{ik}
\Bigr].
\end{aligned}
}
\]

Status: `PROVED_HERE` by direct expansion of `R=q^{ij}R_ij`.

This form is deliberately unsimplified: it is local, convention transparent, and suitable for symbolic comparison with a Holst/York expansion.

---

## 8. Quadratic Hamiltonian-constraint source

Because

\[
K^2-K_{ij}K^{ij}
=\varepsilon^2(k^2-k_{ij}k^{ij})+O(\varepsilon^3),
\]

the purely gravitational quadratic source is

\[
\boxed{
J_H^{(2),grav}
=R^{(2)}[h]+k^2-k_{ij}k^{ij}.
}
\]

Status: `PROVED_HERE`.

Including matter/readout effects in the chosen normalization,

\[
\boxed{
J_H^{(2)}
=J_H^{(2),grav}-2\kappa\rho^{(2)}_{eff},
}
\]

where `rho_eff^(2)` means the complete second-order coefficient after the own-sheet readout and chain-rule expansion, not an independently postulated cross-density.

Status: definition; its full Born--Janus component expression remains `OPEN`.

---

## 9. Quadratic momentum-constraint source

Define

\[
S^j{}_i:=K^j{}_i-\delta^j_iK.
\]

At first order,

\[
\boxed{S_1{}^j{}_i=k^j{}_i-\delta^j_i k.}
\]

Because

\[
q^{j\ell}=\delta^{j\ell}-\varepsilon h^{j\ell}+O(\varepsilon^2),
\]

the quadratic coefficient at fixed first-order `k` is

\[
\boxed{
S_2{}^j{}_i
=-h^{j\ell}k_{\ell i}
+\delta^j_i h^{ab}k_{ab}.
}
\]

Using

\[
D_jS^j{}_i
=\partial_jS^j{}_i
+\Gamma^j{}_{jm}S^m{}_i
-\Gamma^m{}_{ji}S^j{}_m,
\]

the quadratic gravitational residual is

\[
\boxed{
J_{M,i}^{(2),grav}
=\partial_jS_2{}^j{}_i
+\Gamma^{(1)j}{}_{jm}S_1{}^m{}_i
-\Gamma^{(1)m}{}_{ji}S_1{}^j{}_m.
}
\]

Status: `PROVED_HERE`.

Including matter,

\[
\boxed{
J_{M,i}^{(2)}
=J_{M,i}^{(2),grav}-\kappa j_i^{(2),eff}.
}

Again `j_eff` is the chain-rule/readout-expanded own-sheet source, not a direct cross-matter density.

---

## 10. Second-order normal constraint solve

Assume the first-order data satisfy

\[
Lh=0,
\qquad
Mk=0.
\]

The second-order constraints are

\[
\boxed{Ls+J_H^{(2)}=0,}
\]

\[
\boxed{Mt+J_M^{(2)}=0.}
\]

Choose the York `L^2` normal representative

\[
\boxed{s_N=L^\dagger\alpha,}
\]

\[
\boxed{t_N=M^\dagger v.}
\]

Then

\[
\boxed{2\Delta^2\alpha=-J_H^{(2)},}
\]

\[
\boxed{-\frac12(\Delta I+3\nabla\operatorname{div})v=-J_M^{(2)}.}
\]

Status: `PROVED_HERE`.

This is the explicit flat realization of

\[
A_Nc_{2,N}+J_2=0.
\]

---

## 11. Explicit nonzero-mode solution

For `k!=0`,

\[
\boxed{
\alpha(k)=-\frac{J_H^{(2)}(k)}{2|k|^4}.
}

For the vector component,

\[
\boxed{
v(k)
=-\left(\frac{2}{|k|^2}P_T
+\frac{1}{2|k|^2}P_L\right)J_M^{(2)}(k).
}

Therefore

\[
\boxed{
s_{N,ij}(k)
=(-k_ik_j+\delta_{ij}|k|^2)\alpha(k),}
\]

and

\[
\boxed{
t_{N,ij}(k)
=-\frac{i}{2}(k_iv_j+k_jv_i)
+i\delta_{ij}k_av^a.}

Status: `PROVED_HERE`.

---

## 12. Pseudodifferential order

The principal differential orders are

\[
J_H^{(2)}:2,
\qquad
(LL^\dagger)^{-1}:-4,
\qquad
L^\dagger:+2,
\]

so

\[
\boxed{s_N:\Psi^0.}
\]

Similarly,

\[
J_M^{(2)}:1,
\qquad
(MM^\dagger)^{-1}:-2,
\qquad
M^\dagger:+1,
\]

so

\[
\boxed{t_N:\Psi^0.}
\]

Status: `PROVED_HERE`.

This independently reproduces the order-zero character inferred earlier from the mixed TT--scalar benchmark.

---

## 13. TT first-order specialization

For transverse-traceless first-order gravitational data,

\[
\partial^jh_{ij}=0,
\qquad h=0,
\]

\[
\partial^jk_{ij}=0,
\qquad k=0,
\]

the scalar source becomes

\[
\boxed{
J_H^{(2),grav}=R^{(2)}[h]-k_{ij}k^{ij}.
}

The momentum source simplifies to

\[
\boxed{
J_{M,i}^{(2),grav}
=\partial_j
\left(-h^{j\ell}k_{\ell i}+\delta_i^j h^{ab}k_{ab}\right)
-\Gamma^{(1)m}{}_{ji}k^j{}_m.
}

These expressions are generically nonzero.

Status: `PROVED_HERE`.

Thus even pure first-order TT data force second-order scalar/vector **constraint-normal** corrections.

---

## 14. Critical scope correction: normal correction is not the whole common `2PM` field

The operator solve above selects the `L^2` normal component required to remain on the constraint manifold.

It does not determine a tangential solution of the nonlinear evolution equations.

In particular, a quadratic source in the TT evolution equation can generate a particular common TT response

\[
h_{TT}^{(2),part}
\]

without providing an independent homogeneous TT canonical pair.

Therefore

\[
\boxed{
\texttt{REFUTED: }c_2=A_N^\dagger u\texttt{ should be interpreted as the entire nonlinear common spacetime correction in every channel.}
}

The correct statement is

\[
\boxed{
c_2=c_{2,N}+c_{2,T}^{forced},}
\]

where

- `c_{2,N}` is the constraint-normal piece explicitly solved here;
- `c_{2,T}^{forced}` denotes any tangential/dynamical particular piece fixed by evolution/readout conditions;
- no independent homogeneous second graviton datum is allowed.

Status: `PROVED_HERE` scope correction.

This preserves the earlier result that forced common TT may exist while remaining non-independent.

---

## 15. Holst/York bridge

On the regular torsion-reduced Holst phase space,

\[
\boxed{
A_a{}^i=\Gamma_a{}^i[E]+\gamma K_a{}^i.
}

Status: `KNOWN_THEOREM`.

At the flat coframe,

\[
E^a{}_i=\delta^a_i+\delta E^a{}_i,
\]

and the symmetric metric perturbation `h_ij` is an invertible linear combination of the symmetric triad perturbation after internal-rotation gauge fixing.

Likewise `k_ij` is an invertible linear image of

\[
\delta A_a{}^i-\delta\Gamma_a{}^i[E].
\]

Therefore the flat normal constraint operator written above is carried into the Holst/York chart by an invertible linear field redefinition.

Its rank and elliptic principal symbol are unchanged.

Status: `PROVED_HERE`.

This is sufficient for the current local rank/normal-source matching.  A full component expression directly in internal `SU(2)` indices remains useful but is not mathematically necessary for the principal result.

---

## 16. Matter/readout completion of `J_2`

For the Born--Janus completion, the effective quadratic matter coefficients are not simply the sum of two stresses evaluated in the same metric.

They arise by expanding

\[
S_m^+[\mathscr G_+(z),\psi_+]
+S_m^-[\mathscr G_-(z),\psi_-]
\]

with

\[
D\mathscr G_+|_{phys}=+I,
\qquad
D\mathscr G_-|_{phys}=-I,
\]

and the common second readout jet included.

Thus the quadratic normal source has the schematic exact decomposition

\[
\boxed{
J_2^{BJ}
=J_2^{grav}
+J_2^{m,+}
+J_2^{m,-}
+J_2^{readout\ Hessian}
+J_2^{descriptor/FP}.
}

Status: decomposition definition.

The graph-master theorem guarantees that these pieces are the second variation of one reduced action and hence are variationally integrable.

Status: previous `PROVED_HERE`.

Their complete component coefficients in the present ADM/Holst convention are still `OPEN`.

---

## 17. Consequence for the source--target `O_2` skeleton

The previous operator-explicit source--target note used

\[
c_2=A_N^\dagger u,
\qquad
A_NA_N^\dagger u+J_2=0.
\]

That formula is now justified explicitly for the **constraint-normal component** by

\[
\boxed{
A_N=A=(L,M)
}

at the common flat time-symmetric point and

\[
\boxed{
A_NA_N^\dagger
=\operatorname{diag}
\left(
2\Delta^2,
-\frac12(\Delta I+3\nabla\operatorname{div})
\right).
}

Status: `PROVED_HERE`.

Any use of that previous formula as a universal representation of all common TT dynamics is superseded by Section 14 of the present note.

---

## 18. Hard next comparison

The remaining finite calculation is now:

1. expand the two own-sheet KG Hamiltonian/momentum densities through second order using the exact induced lapse/shift formulas;
2. insert the `+/-` readout tangents and common second readout jet;
3. obtain explicit `rho_eff^(2)` and `j_eff^(2)`;
4. solve the normal equations above;
5. compare the resulting `c_{2,N}` and descriptor reaction with the `C_2` terms already known to make the parent scalar HDA close through `O_2`.

A mismatch that is horizontal and cannot be removed by a regular field redefinition/section change would be a genuine no-go for the current 4D realization.

A purely vertical mismatch is not physical and must not be promoted to a no-go.

---

## 19. Status ledger for this pass

### `PROVED_HERE`

1. On the flat time-symmetric ADM/York patch the linear normal constraint operator is `A=(L,M)` with `Lh=partial_i partial_j h_ij-Delta h` and `Mk=div k-d tr k`.
2. Its adjoint is `L^dagger alpha=(d_i d_j-delta_ij Delta)alpha` and `M^dagger v=-sym(dv)+delta div v` with the displayed `1/2` normalization.
3. `LL^dagger=2Delta^2` and `MM^dagger=-(Delta I+3 grad div)/2`.
4. The nonzero-mode Fourier symbol of `AA^dagger` is elliptic/invertible, with vector inverse `2P_T/|k|^2+P_L/(2|k|^2)`.
5. The explicit gravitational quadratic scalar source is `R^(2)[h]+k^2-k_ij k^ij`.
6. The explicit gravitational quadratic momentum source is the displayed `partial S_2+Gamma_1 S_1-Gamma_1 S_1` expression.
7. The unique `L^2` normal second-order correction is obtained by the displayed bi-Laplacian/vector-Laplacian solves.
8. The reconstructed normal correction is pseudodifferential order zero.
9. The rank/symbol result transfers unchanged to the torsion-reduced Holst chart by an invertible linear field redefinition.
10. The normal constraint correction is not the whole possible forced common `2PM` field; tangential/dynamical TT particular responses remain allowed without new homogeneous data.

### `KNOWN_THEOREM`

1. ADM Hamiltonian/momentum constraints and their flat linearizations.
2. Standard relation `A=Gamma[E]+gamma K` on the torsion-reduced Holst phase space.
3. Elliptic invertibility on a fixed nonzero-mode/boundary realization follows from the positive Fourier symbol at the flat constant-coefficient point and regular perturbation theory in a sufficiently small neighborhood.

### `REFUTED`

1. The abstract formula `c_2=A_N^dagger u` may be interpreted as fixing every common nonlinear TT response of the full spacetime theory.
2. The flat York normal operator `A_N` is still too abstract to write explicitly; it is now given by the displayed scalar and vector constraint blocks.

### `CONJECTURE`

1. The full Born--Janus matter/readout quadratic source inserted into this explicit normal operator matches coefficient-by-coefficient the already-proved canonical `O_2` parent scalar after only vertical/field-redefinition adjustments.

### `OPEN`

1. Complete `rho_eff^(2),j_eff^(2)` for the two KG sheets in the same convention.
2. Direct coefficient comparison with the existing `C_2`/descriptor construction.
3. Generic curved/background Holst-index expression of the same normal operator.
4. Strong-field/global/zero-mode extension.
