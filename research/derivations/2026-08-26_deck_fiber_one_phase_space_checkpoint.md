# Deck + fiber one-phase-space checkpoint — 2026-08-26

## Scope

This checkpoint consolidates the passes performed after the first York-clock HDA benchmark and replaces several intermediate interpretations that were too strong.

The preferred architecture is now:

\[
\boxed{
\text{one gravitational phase space}
+\text{two physical readouts}
+\text{a geometric two-fold cover/deck map}
+\text{a nontrivial fiber exchange/twist}
}
\]

The deck handles the global/orientation/Diff representation. The fiber readout carries the genuinely different local metrics. Neither is a second gravitational kinetic field.

---

## 1. Minimal global object

Let

\[
\pi:\widetilde M\to M
\]

be a two-fold cover with deck involution

\[
\tau^2=\mathrm{id}.
\]

Let the nontrivial element of `Z2` act on the readout fiber by

\[
S(g_+,g_-)=(g_-,g_+).
\]

The natural global bundle is therefore the associated bundle

\[
\boxed{
\mathcal E_{met}
=\widetilde M\times_{\mathbb Z_2}
(\mathrm{Met}\times\mathrm{Met}).
}
\]

An equivariant representative obeys

\[
\boxed{
\widetilde{\mathbb G}[z](\tau x)
=S\,\widetilde{\mathbb G}[z](x).
}
\]

The crucial point is that

\[
z\in\mathcal P_{grav}
\]

is still a **single** gravitational state and

\[
\boxed{
\mathbb G[z]
=(\mathscr E_+[z],\mathscr E_-[z]).
}
\]

is one map from that phase space into the associated readout bundle.

Hence the image has no independent second gravitational tangent/Cauchy pair.

Status: `PROVED_HERE` kinematically.

---

## 2. Pure deck is not enough

If one imposes only

\[
\boxed{g_-=\tau^*g_+}
\]

with no nontrivial fiber reconstruction, the two branch geometries are isometric. Local scalar curvature invariants and geodesic flow are related merely by the diffeomorphism `tau`.

Therefore a pure double cover/deck map does **not** by itself create the Janus local conjugate response (opposite Newtonian potential after folding, or two genuinely distinct metric readouts).

The minimal structure must be

\[
\boxed{
\text{deck on the base}
+\text{nontrivial fiber readout/twist}.
}
\]

This is consistent with the earlier no-go that topology alone does not reduce the gravitational DOF and with the earlier fiber-Z2 architecture.

Status: `PROVED_HERE` for the isometry statement; `REFUTED` for “pure deck alone is the full Janus completion”.

---

## 3. One Diff: why an internal minus sign fails

A tempting one-sheet implementation would let the minus matter transform with

\[
\delta_\xi\psi_-=-\mathcal L_\xi\psi_-.
\]

But

\[
[-\mathcal L_\xi,-\mathcal L_\eta]
=[\mathcal L_\xi,\mathcal L_\eta]
=\mathcal L_{[\xi,\eta]},
\]

whereas a putative representation with the same minus sign would require

\[
-\mathcal L_{[\xi,\eta]}.
\]

Thus

\[
\boxed{\xi\mapsto-\xi}
\]

is not a Lie-algebra automorphism of vector fields.

Status: `PROVED_HERE`.

So the Janus sign cannot be interpreted as an ordinary internal “opposite Diff charge” at fixed base point.

---

## 4. Deck pushforward gives the correct Diff representation

Instead let the minus sector live on the other sheet and define its action by

\[
\boxed{
\delta_\xi\psi_-
=\mathcal L_{\tau_*\xi}\psi_-.
}
\]

A diffeomorphism pushforward preserves the Lie bracket:

\[
\boxed{
\tau_*[\xi,\eta]
=[\tau_*\xi,\tau_*\eta].
}
\]

Therefore the minus matter carries a genuine representation of the **same parent Diff algebra**, transported to the second sheet.

Status: `PROVED_HERE`.

No `Diff_+ x Diff_-` is introduced.

---

## 5. Exact geometric lapse/shift pull-over

For each branch define the deformation anchor

\[
\rho_{\sigma,z}(N,N^i)
=Nn_\sigma+N^ie_i^{(\sigma)}.
\]

For any parent deformation descriptor `u=(N,N^i)` on the plus sheet, define

\[
\boxed{
\Phi_{-,z}
=\rho_{-,z}^{-1}\circ\tau_*\circ\rho_{+,z}.
}
\]

If

\[
X=\tau_*\rho_+(u),
\]

then for signature `(-+++)`

\[
\boxed{
N_-=-g_-(X,n_-),
}
\]

and

\[
\boxed{
N_-^i=q_-^{ij}g_-(X,e_j^-).
}
\]

So the state-dependent branch lapse/shift is not an arbitrary correction: it is simply the decomposition of the **same transported spacetime deformation vector** in the minus branch normal/tangent basis.

Status: `PROVED_HERE`.

---

## 6. HDA morphism becomes geometric

The hypersurface-deformation bracket is the descriptor representation of the commutator of spacetime deformations. Since `tau_*` preserves the spacetime Lie bracket, the transported descriptor map obeys

\[
\boxed{
\Phi_-([u,v]_+)
=[\Phi_-u,\Phi_-v]_-
+(R_u\Phi_-)v-(R_v\Phi_-)u.
}
\]

The extra terms are exactly the state dependence of the two normal/tangent decompositions.

Status: `KNOWN_THEOREM` for the geometric origin of HDA; `PROVED_HERE` for the composed deck map above.

This explains the previous York-clock repair: in an ADM gauge chart it was a local coordinate expression of the change of state-dependent normal frame. The York/CMC construction remains useful computationally but is not required as a new fundamental field.

---

## 7. Physical readout vs gauge embedding

A useful factorization is

\[
\boxed{
g_\sigma
=F_{X_\sigma[z]}^*\widehat g_\sigma,
\qquad
\psi_\sigma
=F_{X_\sigma[z]}^*\widehat\psi_\sigma.
}
\]

The `F_X` part is pure gauge/frame embedding. The hatted metric is the genuine physical readout.

For a generally covariant matter action,

\[
S_m[F_X^*\widehat g,F_X^*\widehat\psi]
=S_m[\widehat g,\widehat\psi].
\]

Infinitesimally,

\[
\frac12\langle\Pi,\mathcal L_\xi g\rangle
+\langle E_\psi,\mathcal L_\xi\psi\rangle
=\text{boundary},
\]

by the matter Noether identity.

Therefore a field-dependent gauge embedding must not be counted as a new physical matter interaction by varying the metric while artificially holding the matter representation fixed.

Status: `PROVED_HERE`.

This supersedes the intermediate interpretation in which a York-frame-induced `S_+ J_-` term was treated as an independent physical obstruction.

---

## 8. Time-nonlocal causal readout no-go retained

If a spacetime reconstruction contains a retarded Green operator,

\[
Dg_-\supset G_{ret},
\]

then the ordinary variational chain rule contains the adjoint

\[
(Dg_-)^\dagger\supset G_{ret}^\dagger=G_{adv}
\]

under standard boundary pairings.

The toy identity

\[
F[q](t)=\int_{-\infty}^tK(t,s)q(s)ds
\]

gives

\[
\frac{\delta}{\delta q(s)}
\int J(t)F[q](t)dt
=\int_s^\infty J(t)K(t,s)dt.
\]

Thus a genuinely retarded spacetime-nonlocal readout inserted into an ordinary single-history action generically gives advanced backreaction.

Status: `PROVED_HERE`; the triple “retarded readout + ordinary single-history action + purely retarded parent backreaction” is `REFUTED` under these assumptions.

This keeps spatially elliptic/pseudodifferential reconstruction attractive for a Hamiltonian completion.

---

## 9. Momentum-dependent physical readouts and the symplectic form

If a **physical**, not merely gauge, readout depends on extrinsic curvature,

\[
g_\sigma=g_\sigma(q,K),
\]

inside a time-local Lagrangian, then the true canonical momentum is

\[
\boxed{
P^{ij}
=\pi_G^{ij}
+\mathcal A_+^{ij}
+\mathcal A_-^{ij},
}
\]

where

\[
\mathcal A_\sigma^{ij}
=\frac{\delta L_{m,\sigma}}{\delta\dot q_{ij}}
\]

through the `K(q,dot q)` dependence.

Equivalently, in the geometric variables `(q,pi_G)` the symplectic form contains

\[
\boxed{
\Omega_{mix}
=\delta\int
(\mathcal A_+^{ij}+\mathcal A_-^{ij})\,\delta q_{ij}.
}
\]

A bare ADM Poisson bracket plus a strictly additive Hamiltonian is therefore not the correct canonical representation for a genuine time-local `K`-dependent matter readout.

Status: `PROVED_HERE` by the Legendre chain rule.

Locally a small nondegenerate symplectic deformation can be Darboux-canonicalized (`KNOWN_THEOREM`). In canonical variables the substitution

\[
\pi_G=P-\mathcal A_+-\mathcal A_-
\]

forces cross terms in the Hamiltonian, including schematically

\[
H_\times
\sim
\langle\mathcal A_+,H_{G,PP}\mathcal A_-\rangle.
\]

These are induced gravitational interactions, not a second gravitational phase space.

---

## 10. Associated deck + fiber source at 1PM

Strip pure gauge embedding and fold the minus sheet to the plus fundamental domain. Let

\[
L=D\widehat g_{+,0}
\]

and let the physical linear fiber character be

\[
J_1=I-2P_-.
\]

Then

\[
D(\tau^*\widehat g_-)_{0}
=L\circ J_1
\]

on the physical reduced tangent, while gauge directions have the same tangent on both branches.

The folded linear matter source is therefore

\[
\boxed{
\mathcal J^{(1)}_z
=\frac12L^\dagger
\left(
\Pi_+
+J_1^\dagger\tau^*\Pi_-
\right).
}
\]

Hence:

- on a `J1=-1` physical block, the source is `Pi_+ - tau^*Pi_-`;
- on a `J1=+1` physical block, the source is the sum;
- on gauge directions the common gauge variation is Noether-trivial on matter shell.

Status: `PROVED_HERE` once the physical character of the block is specified.

Thus the familiar Janus `T_+-T_-` is recovered in the Newtonian odd block **without** assigning the minus matter a wrong-sign kinetic action.

---

## 11. Newtonian force benchmark

Take

\[
\Delta\Phi=4\pi G(\rho_+-\rho_-)
\]

and branch weak-field metrics with

\[
\Phi_-=-\Phi_+\equiv-\Phi.
\]

Then

\[
\mathbf a_+=-\nabla\Phi,
\qquad
\mathbf a_-=+\nabla\Phi.
\]

A plus source gives attraction for plus matter and repulsion for minus matter. A minus source reverses the parent potential and again gives like-like attraction and unlike repulsion.

Status: `PROVED_HERE` in the Newtonian toy limit.

---

## 12. JSG grading from an asymptotic PT deck

For the asymptotic map

\[
\tau_{PT}:x^\mu\mapsto-x^\mu,
\]

translations obey

\[
\boxed{
\tau_*P_\mu=-P_\mu,
}
\]

while Lorentz generators

\[
J_{\mu\nu}=x_\mu\partial_\nu-x_\nu\partial_\mu
\]

obey

\[
\boxed{
\tau_*J_{\mu\nu}=+J_{\mu\nu}.
}
\]

Status: `PROVED_HERE`.

This is exactly compatible with the `SOURCE_JANUS` JSG charge grading already recorded in the project: `P^mu` odd, `J^{mu nu}` even.

Important correction: the even character of the **charge** `J^{mu nu}` does **not** imply that an entire local SVT vector block must receive the sign `+1`. The even charge can arise from the simultaneous base and momentum reversal. Local bulk grading and asymptotic charge grading must not be conflated.

---

## 13. Kerr benchmark

For Kerr,

\[
M=P^0,
\qquad
J=Ma.
\]

The JSG/deck charge rule gives

\[
\boxed{
M\to-M,
\qquad
J\to J,
\qquad
a\to-a.
}
\]

So the exact benchmark is

\[
\boxed{(M,a)\to(-M,-a).}
\]

Status: `PROVED_HERE` algebraically, matching the existing Kerr benchmark.

A perturbative warning follows. In an expansion analytic in `(M,a)`, a monomial `M^m a^n` has character `(-1)^{m+n}`. One must **not** infer a naive parity for independent monomials in `(M,J)` because `a=J/M` is singular at `M=0` with fixed `J`.

This corrects the earlier shorthand “`M^2` common, `MJ` relative, `J^2` common” when used as if `(M,J)` were independent analytic perturbation variables for exact Kerr.

---

## 14. 2PM and number of gravitational DOF

On a reduced gauge slice write

\[
\widehat C
=\bar g+\epsilon c_1
+\frac{\epsilon^2}{2}c_2+\cdots,
\]

\[
\widehat R
=\epsilon r_1
+\frac{\epsilon^2}{2}r_2+\cdots,
\]

with

\[
\widehat g_\pm=\widehat C\pm\widehat R.
\]

All coefficients are functionals of the same parent state

\[
z=(Q^{TT},P^{TT};\text{constraint/boundary data fixed by }z).
\]

In the pure radiative odd sector one may have

\[
c_1=0,\qquad r_1=h^{TT},
\]

while the already-established common 2PM response contains

\[
\boxed{
c_2^{TT}=F_2[z,z]
}
\]

plus scalar/longitudinal and soft/charge pieces. `r2` is another reconstruction functional, not another Cauchy datum.

The deck/fiber bundle introduces no independent variation `delta z_-`.

Therefore the 2PM cover construction has exactly the same gravitational phase-space rank as the original one-graviton parent.

Status: `PROVED_HERE` kinematically.

This does **not** prove the single scalar constraint; it proves only that the global two-sheet/readout interpretation itself does not reintroduce a second graviton.

---

## 15. Compatibility with the hard five-graviton no-go

The deck/fiber operation acts on the base/readout bundle. It is not assumed to be a stationary transformation

\[
z\mapsto Rz
\]

of the parent gravitational state.

Therefore it imposes no condition such as

\[
H(z)=H(Rz)
\]

and no vanishing of odd graviton amplitudes.

Status: `PROVED_HERE`.

The hard result `Z5 != 0` continues to refute stationary dressed phase-space antichrony but does not refute this deck + fiber architecture.

---

## 16. Soft-graviton status

The deck picture gives a mathematically legitimate way for asymptotic parent momenta to be related by orientation reversal while keeping one parent Diff/Poincare representation. This is much better than assigning an internal negative gravitational charge.

However, whether a two-sheet oriented scattering theory genuinely evades the standard soft-graviton universality argument requires a precise definition of:

- asymptotic in/out spaces on both sheets;
- orientation of the soft graviton momentum;
- the parent positive-energy/vacuum notion;
- crossing/unitarity across or between the sectors.

Status: `CONJECTURE` only. No QFT completion is claimed.

---

## 17. What the deck construction does and does not solve

### Solved / sharpened

- one Diff representation on both sectors: `PROVED_HERE`;
- exact geometric lapse/shift pull-over: `PROVED_HERE`;
- kinematic HDA algebroid morphism: `PROVED_HERE`;
- JSG charge grading from asymptotic PT deck: `PROVED_HERE` + existing `SOURCE_JANUS`;
- one-phase-space DOF count under global two-sheet packaging: `PROVED_HERE`;
- 1PM odd/even folded source rule: `PROVED_HERE` once the physical fiber character is specified;
- Kerr `(M,J)->(-M,J)`: retained.

### Not solved

The central dynamical problem remains:

\[
\boxed{
\text{construct one parent scalar constraint / action whose physical readouts are }g_\pm[z]
}
\]

and prove

\[
\{H_{BJ}[N],H_{BJ}[M]\}
=D_{BJ}[q_P^{ij}(N\partial_jM-M\partial_jN)]
+G_{BJ}[\cdots]
\]

without extra spin-2 data or a hidden matter identification.

The deck map supplies the correct **kinematic algebroid transport**, but it does not manufacture the first-class scalar generator.

---

## 18. Preferred next step

The best next calculation is no longer another ad hoc York-frame bracket. It is to construct a **first-order Cartan/Holst parent on the quotient/cover** with:

1. one kinetic tetrad/connection pair only;
2. the deck action on the base;
3. a fiber reconstruction map producing two coframes/metrics from the same canonical state;
4. matter transported by the corresponding deck/frame map;
5. no algebraic auxiliary that collapses to `g_-=c g_+`;
6. explicit scalar constraint through the first nonlinear order.

The first falsifier is a residual term in the scalar-scalar bracket that cannot be expressed as the diagonal Diff/Gauss constraints.
