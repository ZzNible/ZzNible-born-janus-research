# Anti-symplectic moment maps, normal orientation, and the matter-source sign square

**Date:** 2026-09-06

## Purpose

The current Born-Janus completion uses three structures that must not be assigned signs independently:

1. the physical readout reflection on the gravitational phase space;
2. the relative orientation of the two ADM normals;
3. the canonical/symplectic orientation used for the two matter sectors in the common parent generator.

This pass derives the exact sign relations among them.

The main result is a consistency square:

\[
\boxed{
\varepsilon_-\,\eta\,\gamma=-1
}
\]

for the desired Janus linear source sign, where

- `gamma` is the physical horizontal metric-readout sign (`gamma=-1` for the Janus reflection),
- `eta=N_-/N_+` is the relative signed normal/lapse orientation,
- `varepsilon_-` is the symplectic orientation sign of the minus matter block in the common parent canonical convention.

Hence for the anti-symplectic hard-deck branch, where `eta=-1`, the desired source difference requires `varepsilon_-=-1` rather than the standard same-orientation matter block.

This is a kinematic/canonical statement.  It is not a claim that the minus matter has negative physical energy.

---

## 1. Anti-symplectic equivariance reverses moment maps

Let

\[
(\mathcal P_+,\Omega_+),
\qquad
(\mathcal P_-,\Omega_-)
\]

be two canonical gravitational phase spaces, and let

\[
J:\mathcal P_+\to\mathcal P_-
\]

be anti-symplectic:

\[
\boxed{J^*\Omega_-=-\Omega_+.}
\]

Let a Lie algebra `g` act on both phase spaces with infinitesimal generators

\[
R_+(\xi),\qquad R_-(\xi)
\]

and Hamiltonian moment maps

\[
d\mu_+(\xi)=\iota_{R_+(\xi)}\Omega_+,
\qquad
d\mu_-(\xi)=\iota_{R_-(\xi)}\Omega_-.
\]

Assume `J` is equivariant:

\[
\boxed{
TJ\,R_+(\xi)=R_-(\xi)\circ J.
}
\]

Then

\[
\begin{aligned}
d(\mu_-(\xi)\circ J)
&=J^*d\mu_-(\xi)\\
&=J^*\iota_{R_-(\xi)}\Omega_-\\
&=\iota_{R_+(\xi)}J^*\Omega_-\\
&=-\iota_{R_+(\xi)}\Omega_+\\
&=-d\mu_+(\xi).
\end{aligned}
\]

Therefore, up to a constant on each connected component,

\[
\boxed{
\mu_-(\xi)\circ J=-\mu_+(\xi).
}
\]

Status: `PROVED_HERE`.

For spatial diffeomorphisms this gives

\[
\boxed{
D_-[\xi]\circ J=-D_+[\xi]
}
\]

when the same spatial vector field labels both actions.

This sign is forced by anti-symplectic equivariance; it is not an optional convention once the symplectic signs are fixed.

---

## 2. General anti-symplectic Hamiltonian-vector-field identity

Let `F` be a Hamiltonian on `P_-`.  Define its pullback

\[
\widetilde F:=F\circ J.
\]

The Hamiltonian vector fields satisfy

\[
\iota_{X_{\widetilde F}}\Omega_+=d\widetilde F.
\]

Using `J^*Omega_-=-Omega_+`, one obtains

\[
\boxed{
TJ\,X_{F\circ J}^{(+)}
=-X_F^{(-)}\circ J.
}
\]

Status: `PROVED_HERE`.

Thus an anti-symplectic map turns an invariant Hamiltonian into a reversing flow and an odd Hamiltonian into an equivariant flow.

Explicitly:

- if `F circ J = +H`, then `TJ X_H = -X_F circ J`;
- if `F circ J = -H`, then `TJ X_H = +X_F circ J`.

This is the canonical time-reversal sign rule.

---

## 3. Descriptor-dependent version

Let `C_+[u]` and `C_-[u_-]` denote gravitational gauge generators labelled by hypersurface-deformation descriptors.

Suppose the same spacetime deformation is represented in the two sectors by

\[
u_- = \Phi_z u.
\]

The desired equivariance of the gauge orbits is

\[
\boxed{
TJ\,X_{C_+[u]}^{(+)}
=X_{C_-[\Phi u]}^{(-)}\circ J.
}
\]

By the anti-symplectic vector-field identity, a sufficient and locally necessary Hamiltonian relation is

\[
\boxed{
C_-[\Phi u]\circ J
=-C_+[u]+\text{constant}.
}
\]

Status: `PROVED_HERE`, locally modulo Hamiltonian constants.

This is the correct sign relation for an anti-symplectic sheet map carrying the same gauge deformation.

---

## 4. Spatial and normal components have different parity

### Spatial Diff

For a pure spatial descriptor

\[
u=(0,\xi),
\]

the same-vector pull-over has

\[
\Phi(0,\xi)=(0,\xi)
\]

on the normalized slice.

Therefore

\[
\boxed{
D_-[\xi]\circ J=-D_+[\xi].
}
\]

### Normal deformation

For a pure lapse descriptor on the normalized slice, write

\[
\Phi(N,0)=(\eta N,0),
\qquad \eta=\pm1.
\]

The general relation gives

\[
\eta H_-[N]\circ J=-H_+[N].
\]

Hence

\[
\boxed{
H_-[N]\circ J=-\eta H_+[N].
}
\]

Status: `PROVED_HERE`.

Thus:

\[
\eta=+1
\quad\Rightarrow\quad
H_-\circ J=-H_+,
\]

while

\[
\boxed{
\eta=-1
\quad\Rightarrow\quad
H_-\circ J=+H_+.
}
\]

For the opposite-normal branch, the scalar constraint is **even** under the anti-symplectic sheet map while the spatial momentum constraint is **odd**.

This distinction is exactly what one expects from a reversing canonical symmetry: normal/time orientation and spatial gauge orientation do not carry the same sign.

---

## 5. HDA sign check

Assume the intrinsic minus gravitational constraints satisfy

\[
\{H_-[N],H_-[M]\}_-
=D_-[q_-^{-1}(N\,dM-M\,dN)].
\]

Pull the two lapse generators back by the anti-symplectic map.  Since pullback reverses the Poisson bracket,

\[
\{H_-[\eta N]\circ J,
H_-[\eta M]\circ J\}_+
=-\{H_-[\eta N],H_-[\eta M]\}_-\circ J.
\]

Because `eta^2=1`,

\[
=-D_-[q_-^{-1}w]\circ J.
\]

The spatial moment-map relation contributes the second minus sign:

\[
D_-\circ J=-D_+.
\]

Hence the gravitational bracket becomes

\[
\boxed{
+D_+[\text{pulled-over }q_-^{-1}w].
}
\]

Status: `PROVED_HERE`.

Therefore anti-symplecticity does **not** itself reverse the final HDA sign.  Its Poisson-bracket minus sign is canceled by the forced odd parity of the spatial Diff moment map.

The remaining requirement is exactly the descriptor/readout morphism already isolated in previous passes:

\[
\text{pulled-over }q_-^{-1}w
=q_+^{-1}w.
\]

The York/relative-normal tilt is the candidate mechanism for this last equality.

---

## 6. Oriented doubled gravitational parent

The same sign theorem explains the orientation used in the earlier graph/Dirac construction.

Consider a doubled auxiliary gravitational phase space with oriented symplectic form

\[
\boxed{
\Omega_{grav}^{dbl}
=\Omega_+-\Omega_-.
}
\]

Impose the anti-symplectic graph

\[
z_-=J(z_+).
\]

On the graph,

\[
\Omega_{red}
=\Omega_+-J^*\Omega_-
=\Omega_+-(-\Omega_+)
=2\Omega_+.
\]

Thus the graph is nondegenerate rather than Lagrangian.

Status: `PROVED_HERE`.

The diagonal spatial-Diff moment map of the oriented doubled block is naturally

\[
D_{grav}^{diag}=D_+-D_-.
\]

Using

\[
D_-\circ J=-D_+,
\]

its restriction to the graph is

\[
\boxed{
D_{grav}^{diag}|_{graph}=2D_+.
}
\]

After the harmless overall normalization associated with the reduced symplectic form, this gives one ordinary spatial Diff generator.

This makes the earlier “oriented graph” sign structure conceptually rigid rather than ad hoc.

---

## 7. Matter orientation sign

Now add an independent minus matter phase space with intrinsic healthy symplectic form

\[
\Omega_m^-.
\]

In the common parent convention allow an orientation sign

\[
\boxed{
\Omega_{m,parent}^-
=\varepsilon_-\Omega_m^-,
\qquad
\varepsilon_-=\pm1.
}
\]

To generate the intrinsic minus matter flow corresponding to the pulled-over descriptor `u_-`, the parent matter generator must carry the same orientation factor:

\[
\boxed{
C_{m,parent}^-[u]
=\varepsilon_- C_m^-[\Phi u].
}
\]

Indeed

\[
\iota_X(\varepsilon_-\Omega_m^-)
=d(\varepsilon_-C_m^-)
\]

is equivalent to

\[
\iota_X\Omega_m^-=dC_m^-.
\]

Status: `PROVED_HERE`.

Therefore `varepsilon_-=-1` is an orientation reversal of the canonical block, not by itself a negative-energy or ghost statement: the simultaneous sign in symplectic form and generator leaves the intrinsic Hamiltonian vector field unchanged.

---

## 8. Linear Janus source-sign square

Let the horizontal physical metric readout satisfy

\[
\boxed{
\delta g_-=\gamma\,\delta g_+,
\qquad
\gamma=\pm1.
}
\]

The Janus branch requires

\[
\boxed{\gamma=-1.}
\]

On the normalized slice the normal descriptor relation is

\[
N_-=\eta N.
\]

The minus matter contribution to the common parent scalar generator is

\[
\varepsilon_-H_m^-[\eta N]
=\varepsilon_-\eta H_m^-[N].
\]

Varying it along the parent horizontal gravitational tangent gives, at linear source level,

\[
\delta C_{m,parent}^-
\propto
\varepsilon_-\eta\,
\langle T_-,\delta g_-\rangle
\]

and therefore

\[
\boxed{
\delta C_{m,parent}^-
\propto
\varepsilon_-\eta\gamma
\langle T_-,\delta g_+\rangle.
}
\]

To obtain the desired Janus source difference

\[
T_+-T_-,
\]

the minus coefficient must be `-1`.  Hence

\[
\boxed{
\varepsilon_-\eta\gamma=-1.
}
\]

Status: `PROVED_HERE` under the declared parent-orientation convention.

For the physical reflection `gamma=-1`, this reduces to

\[
\boxed{
\varepsilon_-\eta=+1.
}
\]

This is the orientation consistency square.

---

## 9. Two branches

### Branch A — same normal orientation

If

\[
\eta=+1,
\]

then the Janus source difference requires

\[
\boxed{\varepsilon_-=+1.}
\]

Thus standard same-orientation matter symplectic structure is compatible with the physical odd readout.

The corresponding hard gravitational deck is the symplectic branch found previously.

### Branch B — opposite normal orientation / anti-symplectic hard deck

If

\[
\eta=-1,
\]

then the Janus source difference requires

\[
\boxed{\varepsilon_-=-1.}
\]

Thus an **opposite-normal anti-symplectic gravitational deck plus a standard same-orientation minus matter block** gives the wrong linear source sign in the common parent generator.

Verdict:

\[
\boxed{
\texttt{REFUTED: }\eta=-1,\ \gamma=-1,\ \varepsilon_-=+1
\texttt{ as the desired Janus source-sign branch.}
}
\]

The minimal repair is not a negative kinetic term.  It is to orient the minus matter canonical block consistently:

\[
\boxed{
\eta=-1,
\qquad
\varepsilon_-=-1.
}
\]

Status: `PROVED_HERE` kinematically/canonically.

---

## 10. Why `varepsilon_-=-1` is not automatically a ghost

A ghost diagnosis is about the sign of physical energy/kinetic norm after the constraints and physical time orientation are fixed.  A simultaneous orientation reversal

\[
(\Omega,H)\mapsto(-\Omega,-H)
\]

leaves Hamilton's equation unchanged:

\[
\iota_X(-\Omega)=d(-H)
\quad\Longleftrightarrow\quad
\iota_X\Omega=dH.
\]

Therefore the sign `varepsilon_-=-1` in the common parent canonical bookkeeping does not by itself imply an intrinsic Hamiltonian unbounded below.

Status: `PROVED_HERE`.

Whether the quantum theory associated with opposite canonical/time orientations can be represented with a common positive Hilbert-space structure is a separate QFT question and remains `OPEN`.

---

## 11. Relation to JSG/PT

The Janus Symplectic Group source gives a nontrivial PT grading, in particular a momentum/energy-type sign reversal while angular momentum has different parity.  This makes an orientation-sensitive canonical treatment natural as a benchmark.

However the identification

\[
\boxed{
\text{JSG antichronous sheet}
\Longleftrightarrow
(\eta,\varepsilon_-) = (-1,-1)
}
\]

is **not derived here from the JSG representation theory**.

Status: `CONJECTURE`.

The present result only says that if the completion chooses the opposite-normal anti-symplectic branch, then the matter canonical orientation must be chosen consistently to retain the Janus source difference.

---

## 12. Consequence for the scalar/HDA construction

The parent scalar problem should no longer be formulated with an unspecified sign in front of the minus matter Hamiltonian.

The sign is constrained by the triple

\[
\boxed{
(\gamma,\eta,\varepsilon_-).
}
\]

For the anti-symplectic branch currently of greatest geometric interest,

\[
\boxed{
\gamma=-1,
\qquad
\eta=-1,
\qquad
\varepsilon_-=-1.
}
\]

Then:

- the minus physical metric tangent is odd;
- the minus normal is oppositely oriented;
- the gravitational hard deck is anti-symplectic;
- the minus matter canonical block has opposite parent orientation;
- the intrinsic minus matter dynamics remains the standard healthy one in its own orientation;
- the parent linear gravitational source remains `T_+-T_-`.

This is now the preferred sign-consistent benchmark for the next full scalar Dirac-bracket calculation.

---

## Claim-status summary

- `PROVED_HERE`: an equivariant anti-symplectic map reverses Hamiltonian moment maps: `mu_- circ J = -mu_+ + const`.
- `PROVED_HERE`: `TJ X_{F circ J}=-X_F circ J` for anti-symplectic `J`.
- `PROVED_HERE`: same-deformation equivariance implies `C_-[Phi u] circ J=-C_+[u]+const`.
- `PROVED_HERE`: spatial Diff moment map is odd under the anti-symplectic sheet map.
- `PROVED_HERE`: for relative lapse sign `eta`, `H_- circ J=-eta H_+`; therefore the opposite-normal branch has an even scalar constraint and odd spatial momentum constraint.
- `PROVED_HERE`: the anti-symplectic Poisson-bracket sign and odd spatial moment-map sign cancel in the gravitational normal-normal HDA bracket; only the descriptor/readout structure-function pull-over remains to be solved.
- `PROVED_HERE`: the oriented doubled gravitational symplectic form `Omega_+-Omega_-` reduces on the anti-symplectic graph to `2Omega_+` and the diagonal spatial moment map reduces consistently to one parent Diff.
- `PROVED_HERE`: if the parent minus matter symplectic block is oriented by `varepsilon_-`, its parent generator must carry the same factor to reproduce the intrinsic matter flow.
- `PROVED_HERE`: desired Janus source difference requires `varepsilon_- eta gamma=-1`.
- `REFUTED`: the combination `gamma=-1`, `eta=-1`, `varepsilon_-=+1` yields the desired Janus source difference.
- `PROVED_HERE`: for the anti-symplectic opposite-normal branch, `varepsilon_-=-1` restores the source difference without changing intrinsic Hamilton equations and therefore is not by itself a ghost diagnosis.
- `CONJECTURE`: the JSG antichronous/PT branch selects precisely the sign package `(eta,varepsilon_-)=(-1,-1)`.
