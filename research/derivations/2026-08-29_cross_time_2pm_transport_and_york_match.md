# Cross-time 2PM transport and York/Lichnerowicz match

**Date:** 2026-08-29

This pass computes the first nonlinear order at which the cross-time deck must depart from a stationary involution. The result is clean: the first nonstationary correction appears at quadratic order in the reduced state, is uniquely driven by the cubic GR Hamiltonian, and introduces no new Cauchy data once the midpoint sheet relation is fixed. Its scalar/common projection is exactly the York/Lichnerowicz correction already derived from the Hamiltonian constraint.

All status labels follow the project convention.

---

## 1. Reduced perturbative setup

Work in a regular reduced canonical chart around the common vacuum. Write

\[
H_G=H_2+H_3+H_4+\cdots,
\]

and denote

\[
L:=X_{H_2},\qquad N:=X_{H_3}.
\]

Let the midpoint sheet map be the linear anti-symplectic fold

\[
\boxed{R_0(Q,P)=(-Q,+P)}
\]

on the hard radiative block.

The previously established parity relations are

\[
H_2\circ R_0=H_2,
\qquad
H_3\circ R_0=-H_3.
\]

Because `R_0` is anti-symplectic, these imply

\[
\boxed{D R_0\,L=-L\circ R_0,}
\]

and

\[
\boxed{D R_0\,N=+N\circ R_0.}
\]

**Status:** `PROVED_HERE`, using the previously proved Hamiltonian parity rules.

---

## 2. Correct cross-time transport equation

The deck maps a state on `Sigma_t` to its partner on `Sigma_{-t}`. The covariance condition is therefore

\[
\boxed{
\partial_tR_t
+D R_t\,X_H
=-X_H\circ R_t.
}
\]

The minus sign on the right is the derivative of the target time label `-t`.

For exact GR flow `Phi_t`, the solution with midpoint value `R_0` is

\[
\boxed{
R_t=\Phi_{-t}\circ R_0\circ\Phi_{-t}.
}
\]

It obeys

\[
\boxed{R_{-t}R_t=I.}
\]

**Status:** `PROVED_HERE`.

This is distinct from the same-time conjugation `Phi_t R_0 Phi_{-t}`.

---

## 3. First nonlinear correction

Expand

\[
\boxed{R_t=R_0+F_2(t)+O(z^3),}
\]

where `F_2(t)` is homogeneous quadratic in the reduced perturbation `z` and

\[
F_2(0)=0.
\]

Substitute into the cross-time transport equation. The linear terms cancel because `R_0` reverses the quadratic GR flow. The quadratic terms give

\[
\boxed{
\partial_tF_2
+L\circ F_2
+D F_2\cdot L
=-2N\circ R_0.
}
\]

**Status:** `PROVED_HERE`.

This is the first genuinely nonstationary Born-Janus transport equation.

At the midpoint,

\[
\boxed{
\dot F_2(0)
=-2N\circ R_0.
}
\]

Therefore the cubic Einstein Hamiltonian forces the first departure from a stationary sheet reflection.

**Status:** `PROVED_HERE`.

---

## 4. Explicit finite-time solution

Let

\[
U_t=e^{tL}
\]

be the linear GR flow. Define the quadratic-map transport operator by

\[
(\mathcal U_tF)(z)
:=U_tF(U_tz).
\]

Then the homological transport equation integrates to

\[
\boxed{
F_2(t,z)
=-2U_{-t}
\int_0^t ds\;
U_s\,N\!\left(R_0U_{s-t}z\right).
}
\]

Equivalently, `F_2` is the Duhamel integral of the cubic GR source with the midpoint condition `F_2(0)=0`.

**Status:** `PROVED_HERE`.

No homogeneous quadratic datum is required once `R_0` is fixed. Adding a homogeneous solution would amount to changing the midpoint sheet map itself.

Thus

\[
\boxed{
\text{transport adds no new canonical/Cauchy pair.}
}
\]

**Status:** `PROVED_HERE`.

---

## 5. Relation to the previous pseudodifferential `1/D` solution

If one artificially asks for a stationary quadratic correction `F_2^stat`, then

\[
\partial_tF_2^{stat}=0
\]

and the transport equation becomes the homological equation

\[
\boxed{
L\circ F_2^{stat}
+D F_2^{stat}\cdot L
=-2N\circ R_0.
}
\]

In Fourier/eigenmode language, inversion of the homological operator produces the familiar denominator `D` and hence the nonlocal kernel schematically written earlier as

\[
F_2^{TT}\sim-\frac{S_2^{TT}}{D}.
\]

Therefore the previously derived pseudodifferential common-TT reconstruction is the stationary/nonresonant Green solution of the same equation whose initial-value version is the cross-time Duhamel transport.

**Status:** `PROVED_HERE` at the operator/homological level.

This unifies two apparently different parts of the project.

---

## 6. Resonances

For a resonant eigenmode of the homological operator, the stationary inverse `1/D` is singular. The time-dependent Duhamel solution instead develops the usual secular term proportional to `t` times the resonant source.

At quadratic/2PM order, however, the previous hard-radiative calculation found that the real nonzero three-wave resonant TT source vanishes.

Hence on the hard real radiative sector there is no nonzero 2PM secular TT obstruction.

**Status:** `PROVED_HERE` using the previously established vanishing of the real three-wave resonant TT source.

The remaining `D=0` sector is the DC/charge/memory/boundary block already isolated earlier.

---

## 7. Midpoint York/CMC reconstruction

At the midpoint CMC/maximal slice, choose reduced TT data

\[
(h^{TT},p^{TT}).
\]

The two sheet configurations have linear data

\[
(h_+,p_+)=(+h^{TT},p^{TT}),
\]

\[
(h_-,p_-) =(-h^{TT},p^{TT})
\]

in the folded reduced chart.

Reconstruct the physical spatial metrics as

\[
q_\pm
=\delta\pm\epsilon h^{TT}
+\epsilon^2c+O(\epsilon^3).
\]

The 2PM vacuum Hamiltonian constraint on both sheets gives the same scalar equation

\[
\boxed{
R^{(1)}[c]
=p^{ij}_{TT}p^{TT}_{ij}
-R^{(2)}[h^{TT},h^{TT}].
}
\]

**Status:** `PROVED_HERE` (existing result re-used here).

---

## 8. Lichnerowicz equation gives the same common scalar

In CMC conformal variables,

\[
q_{ij}=\phi^4\tilde q_{ij},
\]

and on a maximal slice the vacuum Lichnerowicz equation is

\[
-8\tilde\Delta\phi
+\tilde R\phi
-\tilde A_{ij}\tilde A^{ij}\phi^{-7}
=0.
\]

Set

\[
\tilde q_\pm=\delta\pm\epsilon h^{TT},
\qquad
\tilde A_\pm=\epsilon p^{TT},
\]

and

\[
\phi_\pm=1+\epsilon^2\varphi_2+O(\epsilon^3).
\]

Because

\[
R^{(1)}[h^{TT}]=0,
\]

and both `R^(2)[h,h]` and `p_TT^2` are even under `h -> -h`, the same `varphi_2` solves both sheets. At order `epsilon^2`,

\[
\boxed{
-8\Delta\varphi_2
+R^{(2)}[h,h]
-p_{TT}^2
=0.
}
\]

For

\[
\boxed{c_{ij}=4\varphi_2\,\delta_{ij},}
\]

one has

\[
R^{(1)}[c]=-8\Delta\varphi_2,
\]

so exactly

\[
\boxed{
R^{(1)}[c]
=p_{TT}^2-R^{(2)}[h,h].
}
\]

**Status:** `PROVED_HERE`.

Thus the common scalar correction found earlier is precisely the York/Lichnerowicz reconstruction of the midpoint data; it is not an ad hoc Janus repair term.

---

## 9. How the transported correction enters the metric common sector

Let the reduced-to-metric reconstruction have expansion

\[
\mathscr E(z)
=\bar g+E_1z+\frac12E_2[z,z]+O(z^3).
\]

The folded minus readout uses

\[
R_tz=R_0z+F_2(t,z)+O(z^3).
\]

Therefore the quadratic common metric contains

\[
\boxed{
C_2(t)
=C_{2,\mathrm{embed}}(t)
+\frac12E_1F_2(t),
}
\]

where `C_{2,embed}` is the even Hessian/York part of the reconstruction.

At the midpoint,

\[
F_2(0)=0,
\]

so

\[
\boxed{C_2(0)=C_{2,\mathrm{York}}.}
\]

Away from the midpoint, the `E_1F_2/2` term is the deterministic dynamical common correction forced by the cubic GR flow.

**Status:** `PROVED_HERE` kinematically.

---

## 10. Constraint propagation proves consistency of the match

Both midpoint sheet datasets are chosen to satisfy the GR constraints through 2PM by the York/Lichnerowicz reconstruction. Each sheet is then propagated by the exact GR hypersurface-deformation flow used in the cross-time construction.

The ADM constraints propagate under Einstein evolution:

\[
\dot{\mathcal H}\approx0,
\qquad
\dot{\mathcal H}_i\approx0
\]

when the constraints hold initially.

**Status:** `KNOWN_THEOREM`.

Therefore the dynamically generated `F_2(t)` cannot require a second independent scalar correction to keep the two sheets on the constraint surface. Its scalar/longitudinal effect is fixed by the evolved York reconstruction, while any common TT piece is the forced radiative piece already controlled by the homological equation.

Hence

\[
\boxed{
\text{York midpoint data}
+\text{cross-time transport}
\Rightarrow
\text{2PM common sector with no new Cauchy datum.}
}
\]

**Status:** `PROVED_HERE` under the regular reduced/CMC and controlled-boundary assumptions.

---

## 11. What is and is not proved

### Proved here

1. the first nonstationary deck correction is quadratic and is sourced by `H_3`;
2. it is uniquely determined by the midpoint sheet map through a Duhamel equation;
3. the stationary pseudodifferential `1/D` reconstruction and the transported correction are two solutions of the same homological operator problem;
4. no hard real three-wave resonance obstructs the 2PM transport;
5. the scalar common 2PM at the midpoint is exactly the York/Lichnerowicz correction;
6. constraint propagation carries this correction consistently away from the midpoint without a new gravitational pair.

### Not proved

1. global existence/uniqueness of the CMC foliation;
2. unique derivation of the midpoint involution `R_0` from Born/JSG/soldering geometry;
3. control of the DC/charge/memory block;
4. full matter/CPT extension beyond the symmetric classical matter case;
5. nonlinear/global stability.

---

## 12. Strategic consequence

This closes the specific question posed at the end of the previous pass: **yes, the first nonlinear cross-time transport is compatible with the already-derived York common 2PM and introduces no new local gravitational Cauchy data.**

The next bottleneck is no longer 2PM transport. It is the **selection problem for `R_0` and the zero-mode/boundary sector**.

The highest-value next test is therefore to ask whether inverse soldering/Born geometry can determine the midpoint involution on the hard radiative quotient strongly enough to remove the functional arbitrariness identified earlier. If not, the model remains mathematically consistent but underdetermined.