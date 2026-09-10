# Holst normal reflection, Kerr spin channel, and single-Gauss PASS

**Date:** 2026-09-10

## Executive result

The ADM sign structure found in the preceding Kerr passes has a clean first-order Cartan/Holst realization with **one** gravitational canonical pair and **one** Lorentz/Gauss gauge group.

On the torsion-reduced Holst phase space, use densitized triad and extrinsic-curvature variables

\[
(E^a{}_i,K_a{}^i),
\qquad
A_a{}^i=\Gamma_a{}^i[E]+\gamma K_a{}^i.
\]

The bulk symplectic form is, up to the standard normalization and fixed boundary term,

\[
\boxed{
\Omega_H
\simeq
\frac1\kappa\int_\Sigma
\delta K_a{}^i\wedge\delta E^a{}_i
=
\frac1{\kappa\gamma}\int_\Sigma
\delta A_a{}^i\wedge\delta E^a{}_i.
}
\]

Status: `KNOWN_THEOREM` on the standard torsion/time-gauge reduced Holst phase space.

Define the **normal-reflection map**

\[
\boxed{
\mathcal R_n:(E,K)\mapsto(E,-K).
}
\]

Equivalently,

\[
\boxed{
\mathcal R_n:(E,A)\mapsto
\bigl(E,\,2\Gamma[E]-A\bigr).
}
\]

Then, modulo the usual fixed-boundary `E\,delta\Gamma` term,

\[
\boxed{
\mathcal R_n^*\Omega_H=-\Omega_H,
\qquad
\mathcal R_n^2=I.
}
\]

Status: `PROVED_HERE`.

Thus the ordinary reversal of the sheet normal is already an exact anti-symplectic involution of the one-pair Holst Cauchy data.  It does **not** require a second connection.

The constraint ideal is preserved.  In `(E,K)` variables, on the torsion-reduced patch,

\[
\boxed{
G_i\mapsto-G_i,
\qquad
D_a\mapsto-D_a,
\qquad
C\mapsto C,
}
\]

where `G_i` is the SU(2) Gauss constraint, `D_a` the spatial momentum constraint, and `C` the vacuum scalar constraint.

Status: `PROVED_HERE` for the standard ADM/Holst constraint representatives displayed below, modulo Gauss-equivalent convention changes in `D_a`.

Since the vanishing ideal is invariant, the same single Gauss/Diff/scalar constraint surface is preserved.  There is no `Gauss_+ x Gauss_-` and no relative Lorentz gauge field.

At the Lorentz-covariant level, decompose the same torsion-free spacetime connection relative to an internal unit normal `n^I`:

\[
\boxed{
\omega_a^{IJ}
=\Gamma_a^{IJ}(e,n)+2n^{[I}K_a^{J]}.
}
\]

Reversing the own-sheet normal gives

\[
n^I\mapsto-n^I,
\qquad
K_a^I\mapsto-K_a^I,
\]

while the spatial projector and `Gamma(e,n)` are unchanged.  Therefore

\[
\boxed{
\omega_a^{IJ}\mapsto\omega_a^{IJ}
}
\]

for a **common metric/coframe spin channel**.

Status: `PROVED_HERE` in the standard hypersurface decomposition, up to the fixed sign convention in the definition of `K`.

This is the key Kerr result: at the leading `O(J)` common spin order, the two readout metrics are the same modulo common spatial Diff in the chosen exterior section, so the same torsion-free Lorentz connection can serve both geometric representatives.  Their own-normal extrinsic curvatures have opposite signs simply because the normal has opposite orientation.

Thus

\[
\boxed{
K_-^{own}=-K_+^{own}
}

but no independent `omega_-` is needed at this order.

Status: `PROVED_HERE`.

In time gauge the corresponding Ashtekar--Barbero coordinates are

\[
\boxed{
A_+^{own}=\Gamma+\gamma K,
\qquad
A_-^{own}=\Gamma-\gamma K
=2\Gamma-A_+^{own}.
}
\]

These are two normal-adapted coordinate descriptions of the same one-pair Lorentz geometry in the common-spin benchmark, not two independent connections.

Status: `PROVED_HERE`.

The own-sheet symplectic momentum changes sign with the normal, but the parent-oriented minus comparison reverses the minus sheet symplectic orientation once more:

\[
\boxed{
p_-^{own}=-p_+^{own},
\qquad
p_-^{par}=-p_-^{own}=+p_+^{par}.}
\]

Status: previous/current `PROVED_HERE`.

Therefore the ADM relation

\[
K_-^{own}=-K_+^{own},
\qquad
p_-^{par}=+p_+^{par}
\]

has a direct Holst realization.

The Gauss check is explicit.  Since

\[
D_a^{\Gamma}E^a{}_i=0,
\]

one may write

\[
\boxed{
G_i[A,E]
=\gamma\,\epsilon_{ij}{}^k K_a{}^jE^a{}_k.
}
\]

Hence

\[
\boxed{
G_i[2\Gamma-A,E]=-G_i[A,E].
}
\]

Status: `PROVED_HERE`.

In particular, `G=0` is preserved exactly.  The common parent internal rotation acts on both readouts through the same equivariance law; the normal-reflection map does not create a second Lorentz orbit.

For the Kerr spin tensor, `K_{ab}` is symmetric and tracefree in the exterior linear benchmark.  The Gauss constraint vanishes because the internal matrix `K_a{}^jE^a{}_k` is symmetric in `jk`, so contraction with `epsilon_{ij}{}^k` vanishes; the sign reversal of `K` is immaterial.

Status: `PROVED_HERE`.

The spatial momentum constraint is linear in `K` at fixed `q`:

\[
\boxed{
C_a
=-2q_{ac}D_b\pi^{bc}
\propto
D_b(K^b{}_a-K\delta^b_a).
}
\]

Therefore

\[
\boxed{C_a(E,-K)=-C_a(E,K).}
\]

Status: `PROVED_HERE`.

The vacuum scalar constraint is even:

\[
\boxed{
C(E,K)
\propto
\sqrt q\left(R[q]+K^2-K_{ab}K^{ab}\right),
}
\]

so

\[
\boxed{C(E,-K)=C(E,K).}
\]

Status: `PROVED_HERE`.

This is exactly the canonical normal-reversal automorphism underlying the earlier HDA statement

\[
H[N]\mapsto-H[N],
\qquad
D[v]\mapsto D[v]
\]

when one simultaneously changes the signed lapse/normal descriptor.  The sign of the **constraint function** under `K -> -K` and the sign of the **generator descriptor** under `N -> -N` must not be conflated.

Status: `PROVED_HERE` as a bookkeeping distinction.

The result does **not** establish that one Lorentz connection can be used for two generic non-isometric readout coframes.  The project already proved the contrary: for

\[
e_-^I=M^I{}_Je^J
\]

with spacetime-dependent non-Lorentz `M`, a torsion-free compatible `omega_-` generically requires derivatives `dM`; no universal derivative-free algebraic inherited connection exists.

Status: previous `PROVED_HERE` / no-go.

The present PASS is narrower and stronger where it applies:

\[
\boxed{
\text{leading common Kerr spin channel}
\Rightarrow
\text{same Lorentz connection + opposite normal decomposition is sufficient}.}
\]

For the **full nonlinear two-readout theory**, when `e_- != e_+`, the existing zero-DOF compatibility route remains necessary.  The candidate compatibility action

\[
S_{comp}=\int B_I\wedge
(de_-^I+\varpi_-^I{}_J\wedge e_-^J)
\]

contains no curvature term `R[varpi_-)`.  Its algebraic equations set the auxiliary compatible connection and eliminate `B` on the physical auxiliary surface, so it does not introduce a second Palatini/Holst spin-2 kinetic sector.

Status: previous `PROVED_HERE` for the local compatibility block; equality with the final complete 4D readout action remains `CONJECTURE`.

A further useful result follows for the symplectic graph.  If one temporarily duplicates the Cauchy variables only as an auxiliary representation and uses the oriented form

\[
\Omega_o=\Omega_+-\Omega_-^{own},
\]

then on the graph

\[
z_-^{own}=\mathcal R_n z_+
\]

with `R_n` anti-symplectic,

\[
\boxed{
\iota^*\Omega_o
=\Omega_+-\mathcal R_n^*\Omega_-
=2\Omega_+.
}
\]

Status: `PROVED_HERE`.

Thus even the doubled auxiliary representation contains one nondegenerate canonical pair after graph reduction, not two.

The leading Kerr spin sector therefore passes all of the following first-order checks simultaneously:

\[
\boxed{
\begin{array}{c}
\text{one Holst pair},\\
\text{one Lorentz/Gauss group},\\
K_-^{own}=-K_+^{own},\\
p_-^{par}=+p_+^{par},\\
J_-^{or}=+J_+^{or},\\
\text{no independent }\omega_-\text{ kinetic term}.
\end{array}}
\]

Status: `PROVED_HERE` in the leading common-spin/torsion-reduced/fixed-boundary patch.

This is **not** yet the full Born--Janus nonlinear Cartan action.  The genuinely hard next step is the mixed situation in which the odd mass/configuration readout and the even spin/normal sector coexist:

\[
\boxed{O(MJ)\text{ / equivalently the next mass--spin coupled first-order Cartan jet}.}
\]

There `e_- != e_+` already because of the mass-odd sector, while the spin charge remains even.  The common-connection shortcut is no longer available.  The zero-DOF compatibility connection must then be used, and its reduced presymplectic/Gauss/HDA contribution must be checked explicitly.

That is now the sharpest local Cartan/Holst falsifier.

---

## 1. Holst canonical variables and the normal reflection

On the torsion-reduced time-gauge Holst phase space,

\[
A_a{}^i=\Gamma_a{}^i[E]+\gamma K_a{}^i.
\]

The bulk symplectic form is

\[
\Omega_H
=\frac1{\kappa\gamma}\int_\Sigma
\delta A_a{}^i\wedge\delta E^a{}_i.
\]

Status: `KNOWN_THEOREM`.

Define

\[
A'_a{}^i=2\Gamma_a{}^i[E]-A_a{}^i.
\]

Then

\[
K'_a{}^i=-K_a{}^i.
\]

Applying the map twice gives `A''=A`, hence

\[
\boxed{\mathcal R_n^2=I.}
\]

Status: `PROVED_HERE`.

The standard triad identity gives

\[
\int_\Sigma E^a{}_i\,\delta\Gamma_a{}^i[E]
=\text{boundary variation}.
\]

Status: `KNOWN_THEOREM`.

Therefore in the bulk/fixed-boundary symplectic form,

\[
\int_\Sigma
\delta\Gamma_a{}^i\wedge\delta E^a{}_i=0.
\]

Thus

\[
\begin{aligned}
\mathcal R_n^*\Omega_H
&=\frac1{\kappa\gamma}\int
\delta(2\Gamma-A)\wedge\delta E\\
&=-\frac1{\kappa\gamma}\int
\delta A\wedge\delta E
\end{aligned}
\]

modulo the fixed boundary term. Hence

\[
\boxed{\mathcal R_n^*\Omega_H=-\Omega_H.}
\]

Status: `PROVED_HERE`.

---

## 2. Lorentz-covariant interpretation

Let `e_a^I` be the spatial coframe tangent to a hypersurface and `n^I` its internal unit normal.  Write the pullback of the torsion-free Lorentz connection as

\[
\omega_a^{IJ}
=\Gamma_a^{IJ}+2n^{[I}K_a^{J]}.
\]

Here `Gamma` is the connection preserving the spatial projector and triad, and `K_a^I` is tangent internally.

Status: `KNOWN_THEOREM` modulo sign convention.

Under

\[
n^I\to-n^I,
\]

the projector

\[
h^I{}_J=\delta^I{}_J+n^In_J
\]

is unchanged.  Therefore the spatial compatible part `Gamma` is unchanged, while

\[
K_a^I\to-K_a^I.
\]

The product `n^[I K^{J]}` is invariant, so

\[
\boxed{\omega_a^{IJ}\to\omega_a^{IJ}.}
\]

Status: `PROVED_HERE`.

This is the geometric reason that opposite own-sheet extrinsic curvatures do not imply two spacetime spin connections when the metric/coframe itself is common.

---

## 3. Gauss constraint

In time gauge,

\[
G_i=D_a^AE^a{}_i.
\]

Using `A=Gamma+gamma K` and `D^Gamma E=0`,

\[
G_i
=\gamma\epsilon_{ij}{}^kK_a{}^jE^a{}_k.
\]

Hence

\[
G_i(E,-K)=-G_i(E,K).
\]

Status: `PROVED_HERE`.

Therefore the Gauss constraint surface is invariant.

For torsion-free metric data, `K_ab` is symmetric, so `K_a{}^jE^a{}_k` is symmetric in internal spatial indices and the Gauss constraint vanishes.

Status: `KNOWN_THEOREM` / direct triad contraction.

No second Gauss constraint is generated.

---

## 4. Spatial and scalar constraints

In ADM-equivalent variables,

\[
D_a\propto D_b(K^b{}_a-K\delta^b_a),
\]

so `K -> -K` gives

\[
D_a\to-D_a.
\]

Status: `PROVED_HERE`.

The scalar constraint is

\[
C\propto\sqrt q(R+K^2-K_{ab}K^{ab}),
\]

so

\[
C\to C.
\]

Status: `PROVED_HERE`.

Thus the complete vacuum constraint **zero set** is preserved under normal reflection.

This is not the full Janus physical readout map: it is the normal-orientation factor used inside it.

---

## 5. Leading Kerr spin channel

The preceding ADM pass gave, in a common exterior stationary section,

\[
K^+_{ij}
=\frac{3G}{r^3}
[n_i(J\times n)_j+n_j(J\times n)_i],
\]

and

\[
K_-^{own}=-K_+^{own}.
\]

Status: previous `PROVED_HERE`.

The spatial metric/coframe `O(J)` correction can be moved into a common spatial-Diff vertical representative while the physical spin remains in shift/extrinsic curvature/asymptotic charge.

Status: previous `PROVED_HERE` on the exterior patch.

Hence the common coframe/connection argument of Section 2 applies directly at this order.

No independent `omega_-` is required.

---

## 6. Parent-oriented momentum

The own-sheet canonical symplectic orientation follows each sheet's own future.  The antichronous minus sheet has the opposite oriented hypersurface convention relative to the parent folded comparison.

Therefore

\[
\Theta_-^{par}=-\Theta_-^{own},
\qquad
\Omega_-^{par}=-\Omega_-^{own}.
\]

Status: previous `PROVED_HERE` orientation convention, geometrically equivalent to reversing the hypersurface orientation in the covariant symplectic current.

Since the own-normal momentum is odd under `K -> -K`, the parent-oriented comparison is even:

\[
\boxed{p_-^{par}=+p_+^{par}.}
\]

Status: `PROVED_HERE`.

---

## 7. No relative Lorentz group

Let the readout coframes transform equivariantly under the one parent Lorentz group:

\[
E_\sigma[\Lambda\cdot z]=\Lambda\cdot E_\sigma[z].
\]

Status: completion assumption already used in the project.

Then the parent Gauss generator acts simultaneously on both readouts.

The normal-reflection map changes only the normal-adapted decomposition of the same connection in the common-spin channel.  It does not furnish an independent local Lorentz parameter.

Status: `PROVED_HERE`.

For the generic non-common readout sector, the auxiliary compatibility pair `(B,varpi_-)` transforms covariantly under this same Lorentz group.  On its physical auxiliary surface `B=0` (or `B=O(lambda)` followed by `lambda=0` in the combined localizer block), its contribution to the reduced presymplectic form vanishes by the previously proved compatibility/Dirac analysis.

Status: previous `PROVED_HERE` under the regular auxiliary assumptions.

Thus no `Lorentz_+ x Lorentz_-` appears.

---

## 8. Strong scope control

### `PROVED_HERE`

1. `R_n:(E,K)->(E,-K)` is an involutive bulk anti-symplectic map of the torsion-reduced Holst phase space modulo fixed boundary terms.
2. In Ashtekar--Barbero variables it is `A->2Gamma[E]-A`.
3. The Gauss and spatial momentum constraints flip sign while the scalar constraint is even; the vacuum constraint zero set is preserved.
4. Opposite normal decompositions of a common coframe metric use the same Lorentz connection: `n->-n`, `K->-K`, `omega` unchanged.
5. The leading common Kerr spin channel therefore requires no independent `omega_-`.
6. Opposite sheet orientation converts the own-momentum sign reversal into the parent-oriented `p_-^par=+p_+^par` relation.
7. One parent Lorentz/Gauss group is sufficient in this channel.
8. The doubled auxiliary graph, if used, reduces to one nondegenerate symplectic pair.

### `KNOWN_THEOREM`

1. Canonical Holst/Ashtekar--Barbero symplectic structure on the torsion/time-gauge reduced phase space.
2. `A=Gamma+gamma K` and the triad `E delta Gamma` boundary identity.
3. Hypersurface connection decomposition and sign reversal of extrinsic curvature under normal reversal.
4. ADM-equivalent Gauss/Diff/scalar constraint formulas.

### `SOURCE_JANUS`

1. JSG grading `P^mu` odd and `J^{mu nu}` even remains the external charge benchmark; the Holst normal-reflection construction itself is ours, not Janus published.

### `REFUTED`

1. Opposite own-sheet Kerr extrinsic curvature requires an independent second Lorentz connection in the leading common spin channel.
2. `p_-^par=+p_+^par` means the own-normal geometric extrinsic curvatures are equal.
3. A separate minus Lorentz gauge group is required by the normal reversal.

### `CONJECTURE`

1. The zero-DOF compatibility connection continues to give a clean one-Gauss reduction in the mixed mass--spin nonlinear readout where `e_- != e_+`.
2. The complete source--target graph-master 4-form can realize this orientation bookkeeping off shell with the same reduced Holst symplectic potential.

### `OPEN`

1. Mixed odd-mass/even-spin Cartan jet, starting at the first order where `e_- != e_+` and the spin connection compatibility term is active.
2. Full Gauss + scalar Dirac bracket of the compatibility/localizer system in that mixed sector.
3. Boundary/corner contribution to the `E delta Gamma` identity and JSG charge readout.
4. BMS/radiating version.
5. Strong-field Kerr and all-order compatibility.

---

## 9. New P0

The leading spin channel itself no longer supplies a first-order obstruction.

The sharp next calculation is the **mixed mass--spin first-order Cartan compatibility test**:

\[
\boxed{
\text{odd mass/configuration readout}
\times
\text{even spin/normal sector}
}
\]

with

\[
e_-\neq e_+,
\]

so that the auxiliary torsion-free compatible connection is genuinely nontrivial.

One must compute its contribution to

\[
\Theta_{ext},\qquad G_{IJ},\qquad C,
\]

then eliminate the zero-DOF compatibility/localizer block and test whether

\[
\boxed{\iota^*\Omega_{ext}=\Omega_H}
\]

and one parent Gauss/scalar algebra survive.

A nonzero horizontal symplectic correction or an unavoidable independent Lorentz-connection momentum would be a genuine Cartan/Holst no-go for the current minimal completion.
