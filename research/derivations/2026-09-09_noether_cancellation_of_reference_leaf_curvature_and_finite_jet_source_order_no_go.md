# Noether cancellation of reference-leaf curvature source repair and finite-jet source-order no-go

**Date:** 2026-09-09

## Executive result

The preceding pass localized a possible radiation repair in the mixed reference-leaf curvature term

\[
D^2\pi_0[h,R_0(N)]
=-H_0DR_0[h]N.
\]

This note resolves that `OPEN`.

The result is negative for the reference-leaf gauge-curvature mechanism itself:

> because the reference-leaf extension is exactly equivariant and the matter action is Diff invariant, the **entire mixed physical/gauge second variation cancels identically**.  The horizontal term `-H_0DR_0[h]N` is not an independent physical source contribution; it is canceled by the differentiated target-gauge/Noether terms.

Therefore the missing Janus radiation factor cannot come from the curvature of the fixed gauge-leaf extension, the state dependence of the same-vector descriptor, or the matter dressing of the FP connection **as a purely gauge effect**.

This strengthens the previous result that the vertical first-jet term `K_0Q_0` is invisible to a conserved source.

A second theorem is obtained for derivative-dependent readouts.  If a finite-jet readout depends nontrivially on time derivatives of the parent gravitational variables, then its Euler-Lagrange adjoint acting on an arbitrary source contains derivatives of that source.  Hence a universal **order-zero algebraic** source map such as the Janus FLRW dust/radiation transport cannot be generated for arbitrary independent stress histories by a finite-jet derivative readout unless all derivative dependence vanishes (modulo degenerate boundary/topological terms).  Combining this with the already-proved algebraic metric-Jacobian no-go closes the entire local finite-jet **off-shell algebraic-source** route.

The surviving route is narrower:

\[
\boxed{
\text{normal-redressed / relational / pseudodifferential variational readout}
}
\]

whose derivative terms reduce to the required algebraic source **only after using matter conservation or other on-shell relations**, while preserving one projectable parent scalar.  This is not yet constructed.

---

## 1. Reference-leaf equivariant extension

Let the reference gauge group `G_0` act on the parent phase space and on the target metric+matter field space.

On a regular local product chart,

\[
z=G_0(y)\cdot s,
\qquad s\in\mathcal S_0.
\]

The fixed reference-leaf extension of a slice configuration `F_S` is

\[
\boxed{
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
}
\]

Status: prior `PROVED_HERE` construction.

For the full target including matter, write schematically

\[
\boxed{
\mathfrak S_0(F_S,\Psi_S)(G_0(y)\cdot s)
=G_0(y)\cdot(F_S(s),\Psi_S(s)).
}
\]

Status: definition of the corresponding equivariant full-field extension.

---

## 2. Exact gauge-independence of the pulled-back matter action

Let

\[
S_m[g,\psi]
\]

be a generally covariant matter action.

Diff invariance gives

\[
\boxed{
S_m[G\cdot g,G\cdot\psi]
=S_m[g,\psi]
}
\]

for every gauge transformation for which the action and boundary conditions are defined.

Status: `KNOWN_THEOREM`.

Therefore for the reference-leaf extension,

\[
\begin{aligned}
\widehat S_m(z)
&:=S_m[\mathfrak S_0(F_S,\Psi_S)(z)]\\
&=S_m[G_0(y_0(z))\cdot F_S(\pi_0z),
      G_0(y_0(z))\cdot\Psi_S(\pi_0z)]\\
&=S_m[F_S(\pi_0z),\Psi_S(\pi_0z)].
\end{aligned}
\]

Hence

\[
\boxed{
\widehat S_m
=\widehat S_{m,S}\circ\pi_0
}
\]

with **no dependence on the gauge coordinate `y_0`**.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is exact and does not rely on a perturbative expansion.

---

## 3. All pure vertical derivatives vanish

Let `R_0(\xi)` be the reference gauge anchor.

Because `pi_0` is constant along reference gauge leaves,

\[
D\pi_0\,R_0(\xi)=0.
\]

Thus

\[
\boxed{
D\widehat S_m[R_0(\xi)]=0.
}
\]

Status: `PROVED_HERE`.

This is the action-level version of the usual Ward/Noether identity.

For the metric source covector alone and on the matter equations of motion, it becomes

\[
\boxed{
\frac12\int\sqrt{-g}\,T^{\mu\nu}\mathcal L_\xi g_{\mu\nu}=0
}
\]

up to boundary terms.

Status: `KNOWN_THEOREM` / stress conservation.

---

## 4. Mixed physical/gauge second derivative identity

The vertical identity is an identity of vector fields on the reference patch,

\[
\boxed{
R_0(\xi)\widehat S_m=0.
}
\]

Differentiate it along an arbitrary physical tangent `h`:

\[
D^2\widehat S_m[h,R_0(\xi)]
+D\widehat S_m[DR_0[h]\xi]
=0.
\]

Therefore

\[
\boxed{
D^2\widehat S_m[h,R_0(\xi)]
=-D\widehat S_m[DR_0[h]\xi].
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the full differentiated Ward identity on parent field space.

If the descriptor itself depends on the state, an extra term `R_0(D\xi[h])` appears inside the derivative of the gauge vector field, but it is vertical and is annihilated by `D S_m`.

Hence the conclusion is unchanged.

Status: `PROVED_HERE`.

---

## 5. Explicit metric-stress form of the cancellation

On the matter equations of motion define the metric source covector

\[
\boxed{
W_g(h):=\frac12\int\sqrt{-g}\,T^{\mu\nu}h_{\mu\nu}.
}
\]

The infinitesimal metric gauge action is

\[
\boxed{K_g(\xi)=\mathcal L_\xi g.}
\]

Noether gives

\[
\boxed{W_g(K_g\xi)=0.}
\]

Status: `KNOWN_THEOREM`.

Differentiate along a physical metric perturbation `h`:

\[
\boxed{
(DW)_g[h](K_g\xi)
+W_g\big((DK)_g[h]\xi\big)
=0.
}
\]

Status: `PROVED_HERE` by differentiation of the Ward identity.

Thus the apparently physical-looking term

\[
W_g((DK)_g[h]\xi)
\]

is exactly canceled by the variation of the source covector on the gauge deformation.

Status: `PROVED_HERE`.

This is precisely the cancellation that must accompany any use of the mixed reference-leaf second fundamental form.

---

## 6. Application to the mixed retraction curvature

The previous pass derived

\[
\boxed{
D^2\pi_0[h,R_0(N)]
=-H_0DR_0[h]N.
}
\]

Status: prior `PROVED_HERE`.

In the second jet of the equivariant metric extension this creates the horizontal term

\[
-DF_S\,H_0DR_0[h]N.
\]

If one isolates only this term and contracts it with the stress covector, it may look like a nonzero physical source correction.

But Sections 2--5 show that it is only one term in the differentiated gauge identity.  The derivative of the target gauge action and the derivative of the stress/source covector provide the exact companion terms required for cancellation.

Hence

\[
\boxed{
\text{full mixed physical/gauge contribution of the exact reference-leaf extension}=0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Therefore the target from the preceding pass,

\[
D_h\mathcal P_{src}|_0=-2rP_R,
\]

cannot be supplied by this pure gauge-leaf curvature mechanism.

Thus

\[
\boxed{
\texttt{REFUTED: }-H_0DR_0[h]N
\texttt{ plus its differentiated-Noether companion generates the nonzero Janus radiation projector.}
}
\]

The sum is identically gauge-trivial.

---

## 7. Stronger theorem: choice of reference connection cannot repair source matching

Because

\[
\widehat S_m
=S_{m,S}\circ\pi_0,
\]

the reduced matter action on the physical slice depends only on the slice readout and the reduced matter fields.

Changing the off-slice reference connection `Q_0`, while keeping the same slice data and using exact equivariant transport, changes the representation of the gauge leaves but not the reduced matter functional.

Status: `PROVED_HERE` locally on overlapping regular reference patches.

Therefore:

\[
\boxed{
\texttt{REFUTED: a different exact equivariant reference-leaf extension or matter-dressed FP connection repairs the radiation source mismatch while the physical slice matter functional is unchanged.}
}
\]

This does not make the reference connection irrelevant to HDA closure or gauge-fixed perturbation theory.  It says only that it cannot change the **physical reduced matter source law** by pure gauge transport.

Status: `PROVED_HERE` scope statement.

---

## 8. Consequence for the strict reference-leaf candidate

The previous source audit already showed that on the common-time FLRW physical slice

\[
C_{m,*}^{rad}
=N\left(\frac{Q_+}{a}-\frac{Q_-}{b}\right)
\]

whereas Janus requires

\[
C_{m,J}^{rad}
=N\frac{Q_+-Q_-}{a}.
\]

Status: previous `PROVED_HERE` / source-matching `REFUTED` result.

Section 7 now proves that the fixed equivariant off-slice extension cannot repair this mismatch through its curvature or descriptor geometry.

Therefore the strict candidate

\[
C_*=C_G+C_+^m+\widehat C_-^m[\Phi_*;g_-]
\]

with **direct canonical matter substitution** is not merely missing a clever reference-connection choice; it requires a genuinely different variational/Legendre structure.

Status: `PROVED_HERE` consequence.

---

## 9. Where a nonzero source correction can still enter

Within the one-phase-space program, a nonzero correction can still arise from:

1. a physical horizontal slice readout different from the current direct metric substitution;
2. a metric readout depending on normal velocity / canonical momentum, whose Legendre transform changes the parent scalar;
3. a pseudodifferential/relational reconstruction whose adjoint is not a pure gauge transport;
4. an explicitly nonminimal/cross-matter action.

Status: logical possibilities `PROVED_HERE`.

The fourth route is disfavored/partly refuted by the project's independent-matter and variational-reciprocity tests.

The first route is strongly constrained by the algebraic and local-`K` radiation no-go theorems.

Thus the main survivor remains a **projectable normal-redressed derivative/nonlocal variational readout**.

Status: `CONJECTURE` as the remaining preferred completion class.

---

## 10. General finite-jet adjoint setup

Now test how such a derivative-dependent readout could act on an arbitrary source.

In a homogeneous one-dimensional notation let a target metric component be

\[
\boxed{
F[q]=F(q,\dot q,\ldots,q^{(n)}).
}
\]

Status: definition of a local finite-jet readout.

Its linearization is the differential operator

\[
\boxed{
DF[h]
=\sum_{r=0}^{n}F_{q^{(r)}}h^{(r)}.
}
\]

Status: `PROVED_HERE` by the chain rule.

The Euler-Lagrange adjoint acting on a source covector `T(t)` is

\[
\boxed{
DF^\dagger[T]
=\sum_{r=0}^{n}(-D_t)^r
\left(F_{q^{(r)}}T\right).
}
\]

Status: `KNOWN_THEOREM` / formal adjoint of a finite-order differential operator.

---

## 11. Highest-source-derivative theorem

Expand the highest-order term:

\[
(-D_t)^n(F_{q^{(n)}}T)
=(-1)^nF_{q^{(n)}}T^{(n)}
+\text{terms containing at most }T^{(n-1)}.
\]

Status: `PROVED_HERE`.

Suppose the desired source map is order zero for **arbitrary smooth independent source histories**,

\[
\boxed{
DF^\dagger[T]=\mathcal A(q,\dot q,\ldots)T
}
\]

with no derivatives of `T`.

Then the coefficient of `T^{(n)}` must vanish identically:

\[
\boxed{F_{q^{(n)}}=0.}
\]

Status: `PROVED_HERE`.

Inducting downward gives

\[
\boxed{
F_{q^{(r)}}=0
\qquad\forall r\ge1.
}
\]

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{PROVED_HERE: a nondegenerate local finite-jet readout whose adjoint gives a universal order-zero source map for arbitrary source histories is effectively algebraic in the parent configuration.}
}
\]

Boundary/total-derivative degeneracies may be removed before applying the theorem; they do not provide a bulk source operator.

Status: scope statement.

---

## 12. Field-theory principal-symbol version

For a spacetime finite-jet readout

\[
F=F(z,\partial z,\ldots,\partial^nz),
\]

the linearization is a differential operator of order `n`.

Its formal adjoint acting on the stress/source has principal symbol

\[
\boxed{
\sigma_n(DF^\dagger)(k)
=\sigma_n(DF)(k)^\dagger.
}
\]

Status: `KNOWN_THEOREM`.

If the desired source transport is a zeroth-order algebraic operator for arbitrary source configurations, its principal symbol has no positive power of `k`.  Hence every positive-order principal symbol of `DF` must vanish, recursively reducing the bulk readout to order zero.

Status: `PROVED_HERE`.

Thus the theorem is not peculiar to minisuperspace.

---

## 13. Combined local finite-jet off-shell no-go

The project already proved that a smooth nontrivial zero-derivative homogeneous metric map cannot realize the exact dust+radiation Janus source Jacobian through the common branch while retaining the one-parent canonical structure.

Status: previous `REFUTED`.

Sections 10--12 show that any finite-jet derivative dependence would introduce derivatives of an arbitrary source unless that dependence is degenerate/effectively absent.

Therefore, under the assumptions:

1. local finite-jet gravitational readout;
2. regular bulk variational map;
3. arbitrary independent matter source histories;
4. exact Janus cross-source transport is algebraic/order zero in the source;
5. no use of matter equations to eliminate source derivatives;
6. one-parent projectable canonical structure;

one obtains

\[
\boxed{
\texttt{REFUTED: a local finite-jet variational readout realizes the exact nontrivial Janus dust/radiation source transport.}
}
\]

Status: `REFUTED` for the explicitly stated **off-shell universal algebraic-source** class.

This is stronger than the earlier metric-only algebraic no-go but weaker than a full no-go against relational/on-shell constructions.

---

## 14. The essential loophole: use matter conservation

The finite-jet theorem assumes that `T,Tdot,...` can be varied independently.

For on-shell homogeneous perfect fluids they cannot.  Conservation gives

\[
\boxed{
\dot\rho+3H(\rho+p)=0.
}
\]

Status: `KNOWN_THEOREM`.

For `p=w rho`,

\[
\boxed{
\dot\rho=-3H(1+w)\rho.
}
\]

Status: `KNOWN_THEOREM`.

Thus a derivative source term can collapse on shell to an algebraic EOS-dependent factor.

This is precisely the type of mechanism capable of producing

\[
\Omega^{3w}
\]

or the full density transport

\[
\Omega^{3(1+w)}.
\]

Status: `PROVED_HERE` as a structural possibility; existence of the required action/readout remains `OPEN`.

Therefore the finite-jet theorem does **not** refute a derivative-dependent construction whose Janus form emerges only after imposing the own-sheet matter equations.

---

## 15. Exact conserved-charge interpretation of the FLRW source factor

For a constant-`w` homogeneous fluid, own-sheet conservation gives the conserved charge

\[
\boxed{
Q_w=\rho_-b^{3(1+w)}.
}

Status: `KNOWN_THEOREM` / standard FLRW continuity integral.

The source-audited Janus cross density has the determinant factor

\[
J_4=\Omega^3
\]

and the additional factor

\[
\Upsilon_w=\Omega^{3w}
\]

inside the EOS-preserving FLRW ansatz.

Therefore

\[
\boxed{
J_4\Upsilon_w\rho_-
=\Omega^{3(1+w)}\rho_-
=\frac{Q_w}{a^{3(1+w)}}.
}
\]

Status: `PROVED_HERE`.

Thus the entire homogeneous cross-source factor is exactly the density obtained by expressing the same conserved own-sheet fluid charge on the plus scale `a` rather than the minus scale `b`.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

For dust this is `Omega^3`; for radiation it is `Omega^4`.

This interpretation is not stated as the fundamental Janus mechanism in the source; it is a derived structural observation.

Status: `PROVED_HERE`, not `SOURCE_JANUS`.

---

## 16. Why the conserved-charge observation is not yet a matter-side solution

Directly replacing the own-sheet matter Hamiltonian by one evaluated with the opposite scale factor changes the matter equations and was already refuted as an exact own-sheet-minimal completion.

Status: previous `REFUTED`.

Likewise a harmless invertible matter-field/current relabeling cannot change the on-shell gravitational source by the required factor without changing the physical matter coupling or conservation law.

Status: previous `PROVED_HERE` / `REFUTED` matter-side route.

Therefore the conserved-charge formula should be interpreted as a **target for a relational gravitational pullback**, not as permission to insert `Q_w/a^{3w}` by hand.

Status: `PROVED_HERE` research consequence.

---

## 17. Revised P0 frontier

The preceding pass proposed testing whether reference-leaf curvature itself yields `-2rP_R`.

This note resolves that specific mechanism:

\[
\boxed{
\text{reference-leaf pure gauge curvature repair}
=\texttt{REFUTED}.
}
\]

The next viable construction must therefore do something genuinely physical before or during Legendre reduction.

The narrowest surviving target is:

\[
\boxed{
\text{one local/projectable gravitational phase space}
+\text{normal-redressed pseudodifferential or relational readout}
}
\]

such that:

1. own-sheet matter remains minimally coupled before reduction;
2. the readout/Legendre adjoint may contain source derivatives off shell;
3. on the own-sheet matter equations those terms reduce to the conserved-charge transport
   \[
   J_4\Upsilon_w\rho_-=Q_w/a^{3(1+w)};
   \]
4. for dust+radiation the reduced source map is `P_D+Omega P_R`;
5. the lapse remains an affine first-class multiplier;
6. the HDA closes with one parent scalar;
7. no extra gravitational Cauchy data appear.

Status: `OPEN`.

A clean failure of this **conservation-assisted projectable Route B** would produce a much broader no-go against the current one-phase-space / own-sheet-minimal Janus completion.

---

## Claim-status summary

- `KNOWN_THEOREM`: Diff invariance of the matter action and the associated stress Ward identity.
- `PROVED_HERE`: the full equivariant reference-leaf matter action factors exactly through the slice retraction `pi_0` and is independent of the gauge coordinate.
- `PROVED_HERE`: the mixed physical/gauge second variation obeys the differentiated Ward identity and cancels exactly.
- `REFUTED`: the mixed reference-leaf curvature `-H_0DR_0[h]N`, together with its required Noether companion, generates the nonzero Janus radiation projector.
- `REFUTED`: changing only the exact equivariant reference connection/FP dressing repairs the physical radiation source mismatch with fixed slice matter data.
- `PROVED_HERE`: a finite-jet readout of positive derivative order has an adjoint containing derivatives of an arbitrary source.
- `PROVED_HERE`: requiring a universal order-zero source map for arbitrary independent source histories reduces a regular finite-jet readout to order zero.
- `REFUTED`: the local finite-jet off-shell universal algebraic-source class realizes the exact nontrivial Janus dust/radiation transport.
- `KNOWN_THEOREM`: homogeneous perfect-fluid conservation `rho dot +3H(rho+p)=0`.
- `PROVED_HERE`: `J_4 Upsilon_w rho_- = Q_w/a^(3(1+w))` in the EOS-preserving FLRW ansatz.
- `OPEN`: a conservation-assisted, normal-redressed pseudodifferential/relational variational readout with projectable Legendre transform and one closed scalar constraint.
