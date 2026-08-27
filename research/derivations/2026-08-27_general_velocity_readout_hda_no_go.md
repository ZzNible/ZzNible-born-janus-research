# General normal-velocity readout HDA no-go in the 1+1 proxy

Date: 2026-08-27

## 1. Scope

The preceding exact 1+1 calculation used the special readouts

\[
Q_\pm=\pm q+\lambda u,
\qquad
u=\frac{\dot q-\beta q'}{N}.
\]

This note removes that special ansatz. The aim is to determine whether the physical scalar-bracket residual is accidental or generic for local physical readouts that depend on the parent normal velocity.

The result is a no-go for a broad 1+1 HDA proxy class. It is not, by itself, a theorem for full 3+1 Cartan/Holst gravity.

## 2. General first-order parent Routhian

Let `q(x)` be the parent gravitational configuration variable and let

\[
u=\frac{\dot q-\beta q'}{N}.
\]

Take a parent gravitational Routhian density

\[
N\,\ell_G(q,q',u)
\]

such that, when matter readouts do not depend on `u`, its canonical constraints realize the standard 1+1 HDA proxy.

Let there be independent matter sectors labelled by `sigma`, each with partial Hamiltonian density

\[
h_\sigma(Q_\sigma,\psi_\sigma,\pi_\sigma,\psi_\sigma'),
\]

and a local physical readout

\[
\boxed{Q_\sigma=F_\sigma(q,u)}
\]

with no explicit lapse/shift dependence except through the geometric normal velocity `u`.

The Routhian is

\[
L=\int dx\left[
N\ell_G(q,q',u)
+\sum_\sigma\pi_\sigma(\dot\psi_\sigma-\beta\psi_\sigma')
-N\sum_\sigma h_\sigma(Q_\sigma,\psi_\sigma,\pi_\sigma,\psi_\sigma')
\right].
\]

## 3. Canonical momentum dressing

Define

\[
\pi_G:=\frac{\partial\ell_G}{\partial u},
\qquad
\tau_\sigma:=\frac{\partial h_\sigma}{\partial Q_\sigma}.
\]

Direct differentiation with respect to `dot q` gives

\[
\boxed{
p
=\pi_G
-\sum_\sigma \tau_\sigma\,F_{\sigma,u}.
}
\]

Status: `PROVED_HERE`.

Thus the physical readouts dress the parent canonical momentum whenever any `F_{sigma,u}` is nonzero.

## 4. Exact Legendre transform and envelope derivatives

The scalar density after the full Legendre transform is

\[
\mathcal C
=pu-\ell_G(q,q',u)
+\sum_\sigma h_\sigma(F_\sigma(q,u),\psi_\sigma,\pi_\sigma,\psi_\sigma'),
\]

where `u=u(q,p,psi_sigma,pi_sigma,...)` is determined by the momentum equation above.

By the envelope theorem,

\[
\boxed{
\frac{\partial\mathcal C}{\partial p}=u,
\qquad
\frac{\partial\mathcal C}{\partial q'}=-\frac{\partial\ell_G}{\partial q'}.
}
\]

The implicit derivatives of `u` cancel because the Legendre stationarity equation is precisely the momentum relation.

Status: `PROVED_HERE`.

For each standard matter proxy sector assume

\[
\frac{\partial h_\sigma}{\partial\pi_\sigma}
\frac{\partial h_\sigma}{\partial\psi_\sigma'}
=d_\sigma,
\]

where `d_sigma` is its spatial momentum density. This holds, for example, for the KG/Virasoro proxy used in the previous note.

## 5. Exact scalar-scalar bracket

For a local 1D scalar density with no derivatives of canonical momenta,

\[
\{C[N],C[M]\}
=\int dx\,(NM'-MN')
\left[
\frac{\partial\mathcal C}{\partial p}
\frac{\partial\mathcal C}{\partial q'}
+\sum_\sigma
\frac{\partial\mathcal C}{\partial\pi_\sigma}
\frac{\partial\mathcal C}{\partial\psi_\sigma'}
\right].
\]

Using the envelope derivatives gives

\[
\boxed{
\{C[N],C[M]\}
=\int dx\,(NM'-MN')
\left[
-u\,\ell_{G,q'}+\sum_\sigma d_\sigma
\right].
}
\]

Status: `PROVED_HERE`.

For the baseline parent theory without velocity-dependent readouts, standard HDA closure implies the gravitational spatial momentum density is

\[
d_G=-\pi_G\,\ell_{G,q'}/u
\]

in this proxy normalization. For the canonical scalar toy `ell_G=1/2 u^2-1/2 q'^2`, this reduces simply to

\[
d_G=\pi_G q'.
\]

To keep the no-go transparent, specialize from here to this canonical gravitational proxy, for which `pi_G=u` and `d_G=pi_G q'`.

Then

\[
\boxed{
\{C[N],C[M]\}
=\int dx\,(NM'-MN')
\left[u q'+\sum_\sigma d_\sigma\right].
}

## 6. Actual shift constraint

Because each physical readout depends on the shift only through the normal scalar `u`, spatial Diff covariance gives the canonical shift constraint

\[
\boxed{
\mathcal D
=pq'+\sum_\sigma d_\sigma.
}
\]

Using

\[
u-p=\sum_\sigma\tau_\sigma F_{\sigma,u},
\]

the exact bracket becomes

\[
\boxed{
\{C[N],C[M]\}
=D[NM'-MN']
+\int dx\,(NM'-MN')q'
\sum_\sigma\tau_\sigma F_{\sigma,u}.
}
\]

Status: `PROVED_HERE`.

Define the physical residual

\[
\boxed{
\mathcal R[N,M]
=\int dx\,(NM'-MN')q'
\sum_\sigma\tau_\sigma F_{\sigma,u}.
}
\]

## 7. Independent-matter theorem

Assume the matter sectors are independent in the sense required by Born-Janus: one may consistently turn all but one sector off and vary the surviving sector's stress response `tau_sigma` independently over an open set of local data.

Then generic HDA closure for every one-sector configuration requires

\[
\boxed{F_{\sigma,u}=0}
\]

for each sector separately, except for degenerate directions to which all admissible matter stresses are blind.

Proof: switch off every sector except `sigma`. Choose data with `q' != 0` and a matter state with `tau_sigma != 0`. Since the residual must vanish for arbitrary smearings, `tau_sigma F_{sigma,u}=0` pointwise. Independent variation of `tau_sigma` then forces `F_{sigma,u}=0`.

Status: `PROVED_HERE` in the stated 1+1 proxy class.

Therefore cancellation between the `+` and `-` sectors cannot rescue a genuinely velocity-dependent physical readout when the two matter sectors are independently switchable.

## 8. The residual is physical, not a descriptor mismatch

Choose a phase-space point with

\[
p=0,
\qquad
\pi_\sigma=0
\]

for all matter sectors, so the standard spatial momentum density vanishes, while choose `q' != 0` and matter gradients/potentials such that `tau_sigma F_{sigma,u} != 0`.

Then

\[
\mathcal D=0,
\qquad
\mathcal R\neq0
\]

for suitable smearings.

Thus the residual is nonzero modulo the spatial Diff ideal. By the descriptor-repair lemma of the preceding pass, a state-dependent descriptor map constructed from the existing spatial gauge generators cannot remove it.

Status: `PROVED_HERE`.

## 9. No-go statement

Under the assumptions:

1. one first-order parent canonical field with standard 1+1 HDA proxy kinetic structure;
2. independent matter sectors;
3. each matter sector couples only to its own local physical configuration readout `Q_sigma=F_sigma(q,u)`;
4. no additional clock/reference canonical pair or new first-class constraint modifies the HDA;
5. no direct nonstandard matter constraint is introduced;

any genuinely normal-velocity-dependent physical readout,

\[
F_{\sigma,u}\neq0,
\]

violates the scalar-scalar HDA for generic matter.

Status: `REFUTED` for velocity-dependent physical readouts in this proxy class.

## 10. Consequence for the Born-Janus architecture

This result suggests a sharper Cauchy separation principle:

\[
\boxed{
q_\pm=Q_\pm[\text{configuration/gauge data}],
\qquad
K_\pm=K_\pm[q,p,\psi_\pm]
}
\]

rather than putting genuine parent-momentum dependence directly into the physical spatial metrics `q_±`.

Status: `CONJECTURE` for full 3+1 Cartan/Holst Born-Janus, motivated by the proved 1+1 theorem.

This is compatible with the earlier project result that two **Cauchy readouts** `(q_±,K_±)` are required and that `K_±` need not be independent canonical variables.

It also reinterprets the earlier clock-dressed `Pi_T/mathbb K` construction: the clock dressing may be best used to construct the **normal jet/extrinsic-curvature readout**, not to justify a genuinely momentum-dependent physical spatial metric.

## 11. Tension with the local metric-only no-go

A configuration-only `q_-` immediately meets the earlier obstruction: no local natural metric-only map can realize the Janus odd tangent `Dq_-=-Dq_+` in the IR.

Combining the two results points to a narrower surviving class:

\[
\boxed{
\text{configuration-only but spatially nonlocal/global/fiber readout for }q_-,
\quad
\text{momentum dependence confined to }K_-.
}
\]

Status: `CONJECTURE` as the preferred surviving class.

Possible realizations include a deck/fiber/soldering reconstruction or a gauge-invariant spatially nonlocal configuration functional. They must still pass Diff equivariance and the scalar bracket.

## 12. Escapes not ruled out

The no-go does not exclude:

- an additional clock/reference field with its own first-class contribution to `H,D`;
- a fully covariant higher-derivative parent localized by auxiliary constraints;
- history-level/nonlocal-in-time readouts;
- a complete phase-space canonical transformation in which the object called `q_-` is not a physical configuration metric in the above sense;
- momentum dependence only in `K_-`/normal-frame data rather than in `q_-`.

These remain separate completion classes and must be tested explicitly.
