# Time-symmetric horizontal vanishing and first momentum-sensitive commutator falsifier

**Date:** 2026-09-07

## Purpose

The previous mixed TT--scalar pass found a nonzero pseudodifferential second fundamental form `B_2^{TT,S}` but also showed that the full coupled FP lapse+shift map repairs the normal-normal **descriptor** algebra on the normalized gauge slice.

This note asks whether one can nevertheless obtain a decisive horizontal Hamiltonian defect while staying on the time-symmetric `p=0` slice.

The answer is negative in a clearly stated configuration-readout class: once all field-dependent descriptor reactions are treated by the full FP map, the time-symmetric slice is too degenerate to expose the desired horizontal obstruction.  The first genuinely new raw obstruction appears one order away from time symmetry, where the parent normal velocity is linear in gravitational momentum and fails to commute with a pseudodifferential configuration readout under multiplication by a nonconstant lapse.

The main new object is therefore a momentum-linear commutator kernel.

---

## 1. Restricted parent class

Work on a local gauge patch of one canonical gravitational phase space

\[
(q_{ij},p^{ij})
\]

with two independent matter sectors.

Assume for the theorem below:

1. the gauge slice contains a time-symmetric point `p=0`;
2. the spatial metric readouts are configuration-only on that slice,
   \[
   q_\sigma=Q_\sigma[q],\qquad \sigma=\pm,
   \]
   with no direct source-visible matter dependence at fixed parent `q`;
3. `Q_sigma` may be nonlinear and spatially pseudodifferential; no finite-jet assumption is made;
4. the matter sectors are canonically independent and there is no fundamental direct cross-matter action;
5. each matter sector has its standard own-metric hypersurface-deformation algebra at fixed `q_sigma`;
6. spatial Diff equivariance identifies the two pulled-back spatial momentum generators with the unique parent spatial Diff generator, including the already-selected orientation signs;
7. the full coupled FP descriptor map is used, so its lapse/shift reaction gives the exact gauge-slice descriptor morphism derived previously.

These assumptions define a restricted theorem, not a universal one-parent theorem.

---

## 2. Parent ADM normal velocity

For ordinary ADM gravity,

\[
H_G[N]
=\int d^3x\,N\mathcal H_G,
\]

and

\[
\boxed{
\frac{\delta H_G[N]}{\delta p^{ij}}
=N\,V_{ij}[q,p],
}
\]

with

\[
\boxed{
V_{ij}[q,p]
=\frac{4\kappa}{\sqrt q}
\left(p_{ij}-\frac12q_{ij}p\right)
}
\]

in the convention used in the project.

Status: `KNOWN_THEOREM` / standard ADM Hamilton equation.

Hence

\[
\boxed{V[q,0]=0.}
\]

Status: `PROVED_HERE`.

This elementary fact is the reason the time-symmetric witness kills a large class of gravitational cross-brackets.

---

## 3. Configuration-only matter generator

Let one matter-sector normal generator, with the descriptor reaction temporarily frozen, be

\[
H_{m\sigma}[M]
=H_{m\sigma}[M;Q_\sigma[q],\psi_\sigma].
\]

Define its own-metric stress covector

\[
\boxed{
\mathcal E_\sigma[M]
:=\frac{\delta H_{m\sigma}[M]}{\delta q_\sigma}.
}
\]

Let

\[
\boxed{J_\sigma:=DQ_\sigma[q]}
\]

be the readout Jacobian.

The parent metric derivative is

\[
\boxed{
\frac{\delta H_{m\sigma}[M]}{\delta q}
=J_\sigma^\dagger\mathcal E_\sigma[M].
}
\]

Status: `PROVED_HERE` by the functional chain rule.

Because the spatial readout is configuration-only,

\[
\boxed{
\frac{\delta H_{m\sigma}}{\delta p}=0
}
\]

for the frozen-descriptor term.

---

## 4. Gravitational cross-bracket vanishes at `p=0`

The parent gravitational Poisson bracket is

\[
\{F,G\}_G
=\left\langle\frac{\delta F}{\delta q},
\frac{\delta G}{\delta p}\right\rangle
-\left\langle\frac{\delta F}{\delta p},
\frac{\delta G}{\delta q}\right\rangle.
\]

Therefore

\[
\{H_G[N],H_{m\sigma}[M]\}_G
=-\left\langle
NV,
J_\sigma^\dagger\mathcal E_\sigma[M]
\right\rangle.
\]

At `p=0`,

\[
V=0,
\]

so

\[
\boxed{
\{H_G[N],H_{m\sigma}[M]\}_G\big|_{p=0}=0.
}
\]

Status: `PROVED_HERE`.

This is exact on the time-symmetric slice and does not depend on how nonlinear or pseudodifferential the configuration readout `Q_sigma[q]` is.

---

## 5. Plus/minus gravitational cross-bracket also vanishes

For two configuration-only matter readouts,

\[
\frac{\delta H_{m+}}{\delta p}
=\frac{\delta H_{m-}}{\delta p}=0.
\]

Hence their **gravitational** Poisson bracket vanishes identically:

\[
\boxed{
\{H_{m+}[N],H_{m-}[M]\}_G=0.
}
\]

Status: `PROVED_HERE`.

Their direct matter Poisson bracket also vanishes because the two matter canonical sectors are independent:

\[
\boxed{
\{H_{m+}[N],H_{m-}[M]\}_{matter}=0.
}
\]

Status: `PROVED_HERE`.

Thus no physical mixed cross-bracket remains on this slice from the fixed-descriptor configuration readouts themselves.

---

## 6. What survives on the time-symmetric slice

The surviving brackets are the own-sector self brackets:

\[
\{H_G[N],H_G[M]\},
\]

\[
\{H_{m+}[N_+],H_{m+}[M_+]\},
\]

\[
\{H_{m-}[N_-],H_{m-}[M_-]\},
\]

plus the field-dependent descriptor reactions.

By assumptions 5--7:

- each intrinsic self bracket gives its own spatial Diff generator;
- the pulled-back spatial Diff generators are the unique parent spatial Diff generator;
- the full FP lapse+shift reaction maps the two sector structure functions to the parent one on the normalized gauge slice.

Therefore all surviving terms are vertical / parent-constraint proportional there.

Consequently the horizontal defect defined by

\[
\mathcal R_H
=\mathcal R-C[\lambda(\mathcal R)]
\]

satisfies

\[
\boxed{
\mathcal R_H[N,M]\big|_{\mathcal S,p=0}=0
}
\]

for two pure-normal generators in the restricted class above.

Status: `PROVED_HERE` under assumptions 1--7.

This generalizes the earlier bidegree `(1,1)` result: on this class the vanishing is not tied to a particular quadratic embedding coefficient.  Arbitrary configuration-only even jets `B_2,B_4,...` do not by themselves generate a horizontal HDA witness at `p=0`.

---

## 7. Consequence: the time-symmetric benchmark is exhausted for this purpose

The preceding theorem does **not** show that the candidate parent scalar constraint closes away from the slice.

It shows instead that the following strategy cannot produce a decisive no-go:

> stay at `p=0`, use only configuration-dependent nonlinear metric readouts, then search for a horizontal normal-normal HDA defect after admitting the full FP descriptor reaction.

In the stated class that defect vanishes.

Therefore:

\[
\boxed{
\texttt{REFUTED: a purely time-symmetric configuration-readout benchmark can by itself furnish the decisive horizontal HDA no-go once the full FP repair is admitted.}
}
\]

Status: `REFUTED` for the stated benchmark class.

The next test must move away from at least one of its assumptions.  The minimal move is `p\neq0`.

---

## 8. First momentum-sensitive gravitational cross kernel

Now let `p` be small but nonzero.  Keep the spatial readout configuration-only:

\[
q_\sigma=Q_\sigma[q].
\]

For clarity first freeze the already-separated state-dependent descriptor coefficients and write the matter smearing as `lambda M`, where `lambda` is treated as a fixed state coefficient in this subcalculation.

Then

\[
\boxed{
\{H_G[N],H_{m\sigma}[\lambda M]\}_G
=-\left\langle
J_\sigma[NV],
\lambda M\,\mathcal E_\sigma
\right\rangle.
}
\]

Status: `PROVED_HERE`, up to the global ADM Poisson-sign convention displayed above.

Antisymmetrizing `N,M` gives the raw cross contribution

\[
\boxed{
\mathcal K_\sigma[N,M]
=-\left\langle
\lambda\mathcal E_\sigma,
M J_\sigma[NV]-N J_\sigma[MV]
\right\rangle.
}
\]

Status: `PROVED_HERE`.

Near the time-symmetric slice,

\[
V=O(p),
\]

so

\[
\boxed{\mathcal K_\sigma=O(p).}
\]

Thus this is the first momentum-sensitive raw obstruction missed by all `p=0` witnesses.

---

## 9. Commutator form

Let multiplication by a lapse `N(x)` be denoted simply by `N`.

For a linearized readout operator `J_sigma`,

\[
J_\sigma[NV]
=N J_\sigma[V]+[J_\sigma,N]V.
\]

Therefore the pieces proportional to `MN J_sigma[V]` cancel in the antisymmetrization and

\[
\boxed{
\mathcal K_\sigma[N,M]
=-\left\langle
\lambda\mathcal E_\sigma,
M[J_\sigma,N]V
-N[J_\sigma,M]V
\right\rangle.
}
\]

Status: `PROVED_HERE`.

This isolates the real object:

\[
\boxed{
[J_\sigma,N]
}
\]

is the first normal-equivariance commutator of the spatial readout with lapse multiplication.

---

## 10. Order-zero local readouts are invisible to this test

If `J_sigma` is `C^infinity`-linear, i.e. a pointwise order-zero bundle map,

\[
J_\sigma[NV]=N J_\sigma[V],
\]

so

\[
\boxed{[J_\sigma,N]=0}
\]

and therefore

\[
\boxed{\mathcal K_\sigma[N,M]=0.}
\]

Status: `PROVED_HERE`.

This statement is deliberately restricted to pointwise order-zero operators.  Generic finite-order differential operators also fail to commute with multiplication by nonconstant lapse.

---

## 11. Inverse-Laplacian commutator

On a nonzero-mode patch where `Delta^{-1}` is defined by fixed boundary conditions,

\[
\boxed{
[\Delta^{-1},N]
=-\Delta^{-1}[\Delta,N]\Delta^{-1}.
}
\]

Status: `PROVED_HERE` by multiplying the right-hand side by `Delta` on the appropriate domains.

For a scalar test function `f`,

\[
\boxed{
[\Delta,N]f
=(\Delta N)f+2\nabla^iN\nabla_i f.
}
\]

Status: `PROVED_HERE`.

Hence a nonconstant lapse generically does not commute with an elliptic readout.

For Fourier modes

\[
N=e^{in\cdot x},
\qquad
f=e^{ir\cdot x},
\]

using

\[
\Delta e^{ik\cdot x}=-|k|^2e^{ik\cdot x},
\]

one gets

\[
\boxed{
[\Delta^{-1},N]f
=\left(
\frac1{|r|^2}
-\frac1{|r+n|^2}
\right)e^{i(r+n)\cdot x}.
}
\]

Status: `PROVED_HERE` whenever the displayed nonzero modes lie in the inverse domain.

This is generically nonzero.

---

## 12. Application to the mixed TT--scalar second fundamental form

The preceding pass found the mixed scalar normal embedding coefficient

\[
\boxed{
\chi_{TS}(k,\ell)
=
\frac{\Psi_\ell\,[T_{AB}\ell_A\ell_B]}
{4|k\hat z+\ell|^2}
\frac{2k^2+k\ell_z+2\ell^2}{\ell^2}.
}
\]

This is a component of `B_2^{TT,S}` and therefore contributes to the readout Jacobian on a background carrying a scalar perturbation:

\[
\boxed{
J_\sigma
=L_\sigma+B_{2,\sigma}(\,\cdot\,,X_S)+\cdots.
}
\]

Status: `PROVED_HERE` from differentiating the embedding expansion.

Because `chi_TS` contains the total-momentum elliptic denominator and angular projector, the mixed Jacobian is not `C^infinity`-linear.

Thus a varying lapse generically gives

\[
\boxed{
[J_\sigma,N]V\neq0
}
\]

at first order in a scalar background and first order in gravitational momentum.

Status: `PROVED_HERE` generically; an explicit normalized Fourier witness follows.

---

## 13. Explicit Fourier witness for the mixed commutator

Take a plus-polarized TT normal velocity with

\[
T_{xx}=1,
\qquad
T_{yy}=-1,
\qquad
k=1
\]

and scalar background momentum

\[
\boxed{\ell=(1,0,1),\qquad \Psi_\ell=1.}
\]

Then

\[
\ell^2=2,
\qquad
T_{AB}\ell_A\ell_B=1.
\]

For `k=1`,

\[
|k\hat z+\ell|^2=5,
\qquad
2k^2+k\ell_z+2\ell^2=7,
\]

so the scalar normal coefficient is

\[
\boxed{
C_1=\frac7{40}.
}
\]

Now choose a lapse Fourier mode

\[
\boxed{N=e^{2iz}.}
\]

Multiplying the TT velocity by `N` shifts its wave number from `k=1` to `k'=3`; the polarization remains TT because the shift is parallel to the TT wavevector.

For `k'=3`,

\[
|k'\hat z+\ell|^2=17,
\qquad
2k'^2+k'\ell_z+2\ell^2=25,
\]

so

\[
\boxed{
C_3=\frac{25}{136}.
}
\]

Therefore the scalar normal projection of the commutator contains

\[
\boxed{
C_3-C_1
=\frac{25}{136}-\frac7{40}
=\frac3{340}\neq0.
}
\]

Status: `PROVED_HERE`.

With the second lapse chosen constant, `M=1`, and a source covector with nonzero overlap with this scalar-normal output, the raw kernel `K_sigma[N,1]` is nonzero.

Thus:

\[
\boxed{
\texttt{PROVED_HERE: the mixed pseudodifferential readout produces a nonzero raw momentum-linear normal-equivariance kernel on an explicit source-rich Fourier witness.}
}
\]

---

## 14. This is not yet a horizontal no-go

The raw commutator kernel is only one term in the complete parent constraint bracket.

At the same perturbative order one must include:

- the full FP lapse reaction;
- the full FP shift reaction;
- state derivatives of the matter-dressed normal scale `lambda`;
- graph/Dirac corrections from the auxiliary localization;
- the symplectic/Legendre correction when lapse/shift or any readout depends on parent momentum;
- possible momentum-dependent pieces of the mixed second fundamental form required by the momentum constraint and gauge preservation;
- boundary/corner pieces.

Therefore

\[
\boxed{
\mathcal K_\sigma\neq0
\quad\not\Rightarrow\quad
\mathcal R_H\neq0.
}
\]

Status: `PROVED_HERE` as a scope distinction.

The horizontal projection of the sum is still `OPEN`.

---

## 15. The new decisive object

At first order in gravitational momentum and first mixed TT--scalar/source order, define schematically

\[
\boxed{
\mathcal R_{H,p}^{TT,S}
=P_H\Big(
\mathcal K_{emb}
+\mathcal K_{FP}^{lapse}
+\mathcal K_{FP}^{shift}
+\mathcal K_{Legendre}
+\mathcal K_{graph}
\Big).
}
\]

The embedding term contains the explicit nonzero commutator found above.

A successful one-parent completion requires

\[
\boxed{
\mathcal R_{H,p}^{TT,S}=0
}
\]

for arbitrary compact-support/source-rich data on the regular patch.

A single compact-support physical witness with

\[
\boxed{
\mathcal R_{H,p}^{TT,S}\neq0
}
\]

after all listed reactions are included would be a direct Layer-II no-go.

Status: `CONJECTURE` as the next falsification test.

---

## 16. Relation to normal equivariance

The same issue can be expressed at the readout level.

For a spatial metric reconstruction `Q_sigma`, define the normal-equivariance defect schematically by

\[
\boxed{
\mathfrak E_{\sigma,N}
:=DQ_\sigma[X_Nq]
-\delta_{\Phi_\sigma(N)}q_\sigma
}
\]

after subtracting the appropriate spatial gauge-return term.

On the time-symmetric slice `X_Nq=0`, and the full FP return makes this defect vertical in the restricted theorem above.

Away from time symmetry,

\[
X_Nq=NV=O(p),
\]

and the pseudodifferential commutator `[J_sigma,N]V` is precisely the first raw piece of `mathfrak E_{sigma,N}` that cannot be seen at `p=0`.

Status: `PROVED_HERE` as the identification of the derived kernel with the first momentum-sensitive normal-equivariance term.

This connects the current ADM calculation with the project's earlier first-order Cartan/Holst normal-equivariance falsifier.

---

## 17. Research consequence

The frontier has moved again.

The mixed TT--scalar **constraint geometry** passed: its common correction is forced and elliptic.

The full FP **descriptor geometry** passed on the normalized slice.

The time-symmetric **horizontal Hamiltonian test** is now exhausted in the configuration-readout class: it vanishes under the stated assumptions.

The first place a genuine physical obstruction can now appear is

\[
\boxed{
\text{nonzero gravitational momentum}
+\text{pseudodifferential mixed embedding}
+\text{nonconstant lapse}.
}
\]

There the raw obstruction is explicitly nonzero.

The next pass must determine whether the FP/Legendre/graph reactions cancel it horizontally or whether a residual survives.

---

## Claim-status summary

- `KNOWN_THEOREM`: the ADM normal velocity is linear in gravitational momentum and vanishes at `p=0`.
- `PROVED_HERE`: for configuration-only spatial readouts, every frozen-descriptor gravity--matter cross-bracket vanishes on the time-symmetric slice.
- `PROVED_HERE`: plus/minus matter gravitational cross-brackets vanish for configuration-only readouts, and direct plus/minus matter brackets vanish by canonical independence.
- `PROVED_HERE`: under assumptions 1--7 and the exact full-FP gauge-slice descriptor morphism, the pure-normal horizontal defect satisfies `R_H|_{S,p=0}=0` independently of nonlinear configuration-only embedding jets.
- `REFUTED`: a purely time-symmetric configuration-readout benchmark can by itself furnish the decisive horizontal HDA no-go after full FP repair is admitted.
- `PROVED_HERE`: away from time symmetry, the raw gravity--matter antisymmetrized cross kernel is `K_sigma=-<lambda E_sigma, M[J_sigma,N]V-N[J_sigma,M]V>`.
- `PROVED_HERE`: the kernel is first order in gravitational momentum near `p=0`.
- `PROVED_HERE`: pointwise order-zero `C^infinity`-linear readout Jacobians have zero kernel.
- `PROVED_HERE`: `[Delta^-1,N]=-Delta^-1[Delta,N]Delta^-1` and `[Delta,N]f=(Delta N)f+2 grad N.grad f`.
- `PROVED_HERE`: the mixed TT--scalar pseudodifferential second fundamental form gives a generically nonzero lapse commutator.
- `PROVED_HERE`: the explicit normalized Fourier witness has scalar-normal commutator coefficient `3/340 != 0`.
- `PROVED_HERE`: nonzero raw commutator does not by itself imply nonzero horizontal HDA defect because FP/Legendre/graph reactions occur at the same order.
- `OPEN`: the complete first momentum-sensitive mixed horizontal defect `R_{H,p}^{TT,S}` after all reactions.
