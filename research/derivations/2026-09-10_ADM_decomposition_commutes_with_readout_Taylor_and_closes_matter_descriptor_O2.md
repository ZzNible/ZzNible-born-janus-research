# ADM decomposition commutes with readout Taylor and closes the matter--descriptor `O_2` block

**Date:** 2026-09-10

## Executive result

The current P0 was phrased as the need to complete the explicit two-KG effective source

\[
\rho_{eff}^{(2)},\qquad j_{i,eff}^{(2)}
\]

by adding lapse/shift descriptor reaction, full-FP return and common readout terms, then compare it coefficient-by-coefficient with the already-proved canonical `C_2`.

For the **own-sheet matter + descriptor** part, that comparison is not actually an additional dynamical unknown.  It follows from an exact composition theorem.

Let `g_epsilon` be any smooth one-parameter metric readout and let

\[
\mathcal A_\tau(g;t)=(N[g],\beta[g],q[g])
\]

be the ADM decomposition of `g` relative to a fixed source foliation `tau` and a single source evolution vector `t`.  Then the covariant minimally coupled matter action and its canonical ADM form are the same functional:

\[
\boxed{
S_m[g_\epsilon,\psi]
=S_m^{ADM}[N_\epsilon,\beta_\epsilon,q_\epsilon;\psi,\pi]
}
\]

where

\[
(N_\epsilon,\beta_\epsilon,q_\epsilon)
=\mathcal A_\tau(g_\epsilon;t).
\]

Therefore Taylor expansion **commutes with ADM decomposition**.  The second-order canonical coefficient is exactly the second chain rule of the composed map

\[
\epsilon\mapsto
\widehat C_m[\Phi_\epsilon(u);q_\epsilon].
\]

If

\[
q_\epsilon=q+\epsilon f_1+\epsilon^2f_2+O(\epsilon^3),
\]

and

\[
\Phi_\epsilon u
=u+\epsilon\phi_1u+\epsilon^2\phi_2u+O(\epsilon^3),
\]

with no factorial hidden in `f_2,phi_2`, then

\[
\boxed{
\begin{aligned}
C_{2,m}[u]
={}&\frac12D_q^2\widehat C_m[u][f_1,f_1]
+D_q\widehat C_m[u][f_2]\\
&+D_q\widehat C_m[\phi_1u][f_1]
+\widehat C_m[\phi_2u].
\end{aligned}
}
\]

This is exactly the `C_2^{geom}` matter/descriptor coefficient already derived in the 2026-09-07 fixed-boundary note.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Consequently, once `phi_1,phi_2` are obtained from the same exact geometric lapse/shift pull-over as the 4D readout, there is **no independent matter--descriptor coefficient mismatch left to search for**.  Any mismatch found between a direct 4D KG expansion and that canonical formula is a convention or incomplete-decomposition error, not a new obstruction.

Thus

\[
\boxed{
\texttt{matter + descriptor part of the O2 4D-to-canonical match = CLOSED locally.}
}
\]

The preceding two-KG formulas supply the explicit direct metric pieces; the previously derived `phi_1,phi_2` supply exactly the lapse/shift pieces.  Their sum is one Taylor coefficient of the same composed action.

This narrows the unresolved `O_2` bridge to the genuinely gravitational/readout part:

1. the common constraint-normal correction `c_{2,N}`;
2. any forced tangential/common TT particular response `c_{2,T}^{forced}`;
3. the full-FP off-slice lift of those gravitational readout coefficients;
4. compatibility with the one Holst symplectic potential after reduction.

The matter sector itself is no longer an independent coefficient-level obstruction at `O_2` in the current minimal class.

---

## 1. Geometric ADM map from one source evolution vector

Fix a source time function `tau` and a source evolution vector `t^A` with

\[
\boxed{t^A\partial_A\tau=1.}
\]

For a Lorentzian metric `g` satisfying

\[
Y:=g^{AB}\tau_A\tau_B<0,
\]

define

\[
\boxed{N=(-Y)^{-1/2},}
\]

\[
\boxed{n_A=-N\tau_A,}
\]

\[
\boxed{\beta^A=t^A-Nn^A.}
\]

The induced spatial metric is

\[
\boxed{q_{AB}=g_{AB}+n_An_B}
\]

restricted to the tangent bundle of the `tau=const` leaves.

Status: `KNOWN_THEOREM` / standard ADM decomposition.

Denote this smooth local map by

\[
\boxed{\mathcal A_\tau:g\mapsto(N,\beta,q).}
\]

On the common-time nondegenerate patch it is a local change of metric variables relative to the chosen foliation/evolution field.

Status: `KNOWN_THEOREM`.

---

## 2. Exact own-sheet matter identity

Let `S_m[g,psi]` be a covariant minimally coupled matter action.  For canonical KG after Legendre transform relative to `tau,t`,

\[
\boxed{
S_m[g,\phi]
=\int d\tau d^3x
\left(
\pi\dot\phi
-N\mathcal H_m[q,\phi,\pi]
-\beta^i\mathcal H_i[\phi,\pi]
\right)
}
\]

up to the usual endpoint/boundary terms associated with the Legendre transformation.

Status: `KNOWN_THEOREM`.

Therefore for a metric family `g_epsilon`,

\[
\boxed{
S_m[g_\epsilon,\phi]
=S_m^{ADM}[\mathcal A_\tau(g_\epsilon);\phi,\pi].
}
\]

Status: `PROVED_HERE` as specialization of the standard identity to a readout family.

No independent lapse/shift ansatz is allowed if the canonical expression is claimed to be the split of this covariant matter action: `N_epsilon,beta_epsilon,q_epsilon` must all come from the same `g_epsilon`.

---

## 3. Descriptor pull-over is the ADM component of the 4D readout

For a sheet readout `g_sigma`, the same source evolution vector `t` decomposes as

\[
\boxed{t=N_\sigma n_\sigma+\beta_\sigma.}
\]

Thus the sheet descriptor map

\[
\boxed{\Phi_\sigma(u)=(N_\sigma,\beta_\sigma)}
\]

is not an extra interaction datum once the 4D readout and common source deformation are fixed.

Status: previous/current `PROVED_HERE`.

At perturbative level, the coefficients

\[
\ell_1,\ell_2,\phi_1,\phi_2
\]

are Taylor coefficients of `mathcal A_tau circ g_sigma`.

Status: `PROVED_HERE`.

Therefore the descriptor terms and the metric Taylor terms are coordinate components of the same covariant variation.

---

## 4. Abstract second-chain-rule theorem

Let

\[
F(q,u)
:=\widehat C_m[u;q]
\]

be the canonical matter deformation generator.  For canonical matter it is linear in the descriptor `u`:

\[
\boxed{F(q,au+bv)=aF(q,u)+bF(q,v).}
\]

Status: `KNOWN_THEOREM` for the canonical lapse/shift generator.

Take

\[
q_\epsilon=q+\epsilon f_1+\epsilon^2f_2+O(\epsilon^3),
\]

\[
u_\epsilon=u+\epsilon\phi_1u+\epsilon^2\phi_2u+O(\epsilon^3).
\]

Define

\[
\boxed{C_m(\epsilon;u):=F(q_\epsilon,u_\epsilon).}
\]

Then ordinary multivariable Taylor expansion gives

\[
\boxed{
C_m(\epsilon;u)
=C_{0,m}[u]
+\epsilon C_{1,m}[u]
+\epsilon^2C_{2,m}[u]
+O(\epsilon^3),
}
\]

with

\[
\boxed{
C_{1,m}[u]
=D_qF(q,u)[f_1]+F(q,\phi_1u),
}
\]

and

\[
\boxed{
\begin{aligned}
C_{2,m}[u]
={}&D_qF(q,u)[f_2]
+\frac12D_q^2F(q,u)[f_1,f_1]\\
&+D_qF(q,\phi_1u)[f_1]
+F(q,\phi_2u).
\end{aligned}
}
\]

Status: `PROVED_HERE`.

There is no term `D_u^2F[phi_1u,phi_1u]` because `F` is exactly linear in the descriptor.

Status: `PROVED_HERE`.

---

## 5. Exact identification with the stored geometric `C_2`

The 2026-09-07 fixed-boundary derivation stored the candidate matter part

\[
\begin{aligned}
C_2^{geom}[u]
={}&\frac12\langle D_q^2\widehat C_-^m[u][f_1,f_1]\rangle
+\langle D_q\widehat C_-^m[u],f_2\rangle\\
&+\langle D_q\widehat C_-^m[\phi_1u],f_1\rangle
+\widehat C_-^m[\phi_2u]
+C_{2,G/FP}^{geom}[u].
\end{aligned}
\]

The first four terms are term-by-term identical to the theorem in Section 4.

Therefore

\[
\boxed{
C_{2,m+desc}^{4D\ split}
=C_{2,m+desc}^{geom}
}
\]

exactly, provided `f_r,phi_r` are coefficients of the same 4D readout/decomposition.

Status: `PROVED_HERE`.

This is stronger than a benchmark match: it is a formal identity of Taylor coefficients.

---

## 6. Explicit relation to the two-KG formulas

For one KG sector at flat spatial background, the preceding pass found

\[
\mathcal H_2[s,c]
=\mathcal H_1[c]+\mathcal Q_2[s,s].
\]

Identify

\[
s=f_1,\qquad c=f_2.
\]

Then

\[
\boxed{
\int N\mathcal H_1[f_2]
=D_qH_m[N;q][f_2],
}
\]

and

\[
\boxed{
\int N\mathcal Q_2[f_1,f_1]
=\frac12D_q^2H_m[N;q][f_1,f_1].
}

Status: previous/current `PROVED_HERE`.

The terms in `phi_1,phi_2` are exactly

\[
\boxed{
D_q\widehat C_m[\phi_1u][f_1]
+\widehat C_m[\phi_2u].
}

Thus the direct density expansion and the old canonical `C_2` formula are two representations of the same coefficient.

Status: `PROVED_HERE`.

For two independent KG sectors the theorem applies separately and the results add.  No cross-matter density appears.

Status: `PROVED_HERE`.

---

## 7. Full-FP return does not add an arbitrary matter term

The off-slice readout is fixed by the reference-leaf/full-FP extension

\[
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
\]

Status: previous `PROVED_HERE` locally.

Differentiating this identity fixes the vertical first and second jets.  Therefore the off-slice dependence of `f_1,f_2` and the induced `phi_1,phi_2` is not free.

Any full-FP correction to the matter coefficient is already represented by the chain-rule terms in Section 4 once the actual extended `q_epsilon,u_epsilon` are inserted.

Status: `PROVED_HERE`.

Hence there is no independent object

\[
C_{2,m}^{extra\ FP}
\]

that may be adjusted separately without leaving the strict geometric class.

Status: `PROVED_HERE`.

---

## 8. HDA closure of this block is inherited from exact own-sheet matter covariance

For each fixed `epsilon`, canonical minimally coupled KG obeys the exact own-metric HDA.

Taylor expanding that exact identity through second order gives

\[
\boxed{
\{H_1[N],H_1[M]\}
+\{H_0[N],H_2[M]\}
+\{H_2[N],H_0[M]\}
=D[\beta_2w]+D_1[\beta_1w]+D_2[\beta_0w]
}
\]

in the previously fixed notation.

Status: previous `PROVED_HERE`.

Because the descriptor coefficients are themselves Taylor coefficients of the same geometric ADM map, their structure-function reaction is exactly the component form required to express both sheet HDA brackets as one parent deformation.

Status: previous/current `PROVED_HERE` on the regular patch.

Therefore the own-sheet matter + descriptor block carries no independent `O_2` horizontal obstruction.

\[
\boxed{\mathcal O_{matter+descriptor}^{(2)}=0.}
\]

Status: `PROVED_HERE` in the current configuration-only/readout class.

---

## 9. Parity theorem for the readout-composed matter action

Let the physical-slice readouts satisfy

\[
\boxed{
g_\sigma(H)=\bar g+\sigma H+\frac12B_2(H,H)+O(H^3).}
\]

For one own-sheet matter action `M_sigma(g)`, Taylor expansion gives

\[
\boxed{
\begin{aligned}
M_\sigma(g_\sigma(H))
={}&M_\sigma(\bar g)
+\sigma DM_\sigma[H]\\
&+\frac12D^2M_\sigma[H,H]
+\frac12DM_\sigma[B_2(H,H)]
+O(H^3).
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Thus the direct first matter response is sheet-odd while the complete quadratic action coefficient generated by the common second readout jet and the matter Hessian is sheet-even.

Status: `PROVED_HERE`.

For the sum of two independent matter actions,

\[
\boxed{
S_m^{(1)}
=DM_+[H]-DM_-[H],
}
\]

whereas

\[
\boxed{
\begin{aligned}
S_m^{(2)}
={}&\frac12D^2M_+[H,H]
+\frac12D^2M_-[H,H]\\
&+\frac12DM_+[B_2(H,H)]
+\frac12DM_-[B_2(H,H)].
\end{aligned}
}
\]

Status: `PROVED_HERE`.

This is not a failure of the Janus sign.  It is the unavoidable second-variation parity of a smooth conjugate readout pair.

---

## 10. Parent source parity after one differentiation

Define the parent gravitational source covector

\[
\boxed{J_\sigma(H):=Dg_\sigma(H)^\dagger\,T_\sigma(g_\sigma(H)).}
\]

At `H=0`,

\[
\boxed{J_\sigma(0)=\sigma T_{\sigma0}.}
\]

Status: `PROVED_HERE`.

At first order in `H`,

\[
Dg_\sigma(H)[u]
=\sigma u+B_2(H,u)+O(H^2),
\]

and

\[
T_\sigma(g_\sigma(H))
=T_{\sigma0}+\sigma DT_\sigma[H]+O(H^2).
\]

Therefore

\[
\boxed{
DJ_\sigma(0)[H]
=DT_\sigma[H]
+B_2(H,\cdot)^\dagger T_{\sigma0}.
}
\]

The sign `sigma` has disappeared.

Status: `PROVED_HERE`.

So the linear Janus source difference is followed by an **even/common first nonlinear source correction**.  This is precisely the variational origin of common nonlinear geometry.

Status: `PROVED_HERE`.

It would be incorrect to demand `T_+-T_-` with the same bare sign at every nonlinear Taylor order.

---

## 11. New no-overconstraint result

Because the smooth conjugate readout expansion forces the parity pattern above,

\[
\boxed{
\texttt{REFUTED: a viable nonlinear one-parent Janus completion must preserve a strict bare }(+,-)\texttt{ source sign coefficient-by-coefficient at every perturbative order.}
}
\]

What is required is:

- odd physical first readout Jacobian;
- exact variational chain rule;
- one parent Ward/Bianchi identity;
- no new independent gravitational Cauchy pair;
- agreement with the relevant weak-field Janus benchmark.

Status: `PROVED_HERE` as a consequence of Sections 9--10.

This is a completion statement, not a claim about the exact form of source factors in the published Janus equations.

---

## 12. What remains genuinely open at `O_2`

After this theorem, the unresolved coefficient-level comparison no longer includes the standard own-sheet KG Taylor/descriptor block.

The remaining nontrivial sector is

\[
\boxed{C_{2,G/readout}^{geom}.}
\]

Concretely:

1. determine the constraint-normal common correction `c_{2,N}` from the explicit flat York operator and full coupled source;
2. determine whether the evolution equations force a tangential/common TT particular term `c_{2,T}^{forced}`;
3. lift these coefficients off the section using the fixed full-FP/reference-leaf transport;
4. verify that the resulting 4D graph/localizer Legendre transform reproduces the one-pair canonical symplectic structure and the already-passed `O_2` scalar bracket.

Status: `OPEN`.

---

## 13. Hard falsifier after the narrowing

A genuine `O_2` failure can no longer be claimed merely because a direct ADM expansion appears to miss a `phi_2` or lapse/shift term.  Those terms are fixed by the same composition map.

A real no-go now requires a residual

\[
\boxed{\mathcal R_2^{grav}}
\]

such that, after all of the following are included,

- common constraint-normal solve;
- forced common evolution response;
- full-FP/reference-leaf lift;
- compatibility auxiliary elimination;
- admissible vertical/Gauss/Diff redefinitions,

one still has a nonzero **horizontal** mismatch with the existing canonical `C_2` or an additional physical symplectic pair.

Status: `PROVED_HERE` as the correct next falsification criterion.

---

## 14. Claim-status summary

### `PROVED_HERE`

1. Taylor expansion of a covariant own-sheet matter action commutes with its ADM decomposition when lapse, shift and spatial metric are all induced from the same 4D readout.
2. For `q_epsilon=q+epsilon f1+epsilon^2 f2` and `Phi_epsilon u=u+epsilon phi1u+epsilon^2 phi2u`, the exact second canonical matter coefficient is the displayed four-term chain rule.
3. That four-term formula is exactly the matter/descriptor `C_2^{geom}` already stored in the fixed-boundary derivation.
4. The explicit two-KG metric Taylor formulas are the first two terms of this theorem; `phi_1,phi_2` are exactly the remaining descriptor terms.
5. Full-FP return does not supply an independently adjustable matter counterterm; it fixes the vertical jets entering the same chain rule.
6. The own-sheet matter + descriptor HDA block has no independent horizontal `O_2` obstruction in the declared regular configuration-only class.
7. For conjugate readouts `g_sigma=bar g+sigma H+B_2(H,H)/2+...`, the action's first matter response is odd and its quadratic matter coefficient is even.
8. The parent source is `sigma T_sigma` at the common point, while its first nonlinear correction is even: `DT_sigma[H]+B_2(H,.)^dagger T_sigma`.
9. The remaining coefficient-level `O_2` problem is gravitational/readout, not the standard own-sheet KG + descriptor Taylor block.

### `KNOWN_THEOREM`

1. ADM/Legendre decomposition of minimally coupled KG.
2. Smooth multivariable Taylor/Fréchet chain rule.
3. Exact own-metric KG hypersurface-deformation algebra.

### `REFUTED`

1. Matter metric Taylor coefficients and descriptor reaction are independent `O_2` interaction data once both come from one 4D readout.
2. A viable nonlinear one-parent completion must maintain a strict bare `T_+-T_-` coefficient at every perturbative order.
3. A mismatch caused solely by omitting `phi_1,phi_2` from a direct ADM metric expansion is a physical no-go.

### `CONJECTURE`

1. The remaining gravitational/readout `O_2` coefficient obtained from the local 4D graph/compatibility construction equals the already-passed canonical one after only vertical/admissible field redefinitions.

### `OPEN`

1. Full gravitational/readout `O_2` coefficient including normal and forced tangential common response.
2. Exact component Legendre comparison with the canonical local scalar.
3. Generic curved/strong-field and global/zero-mode extensions.
4. All-order and QFT questions.
