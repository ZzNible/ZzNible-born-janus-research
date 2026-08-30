# Linear Poincare-Cartan constraint grading and two-KG benchmark

**Date:** 2026-08-30

This pass performs the first explicit Poincare-Cartan benchmark requested after the embedding-groupoid reformulation. It also resolves a recurring sign/gauge tension at linear order.

The main result is that the one-Diff requirement and the Janus relative source are compatible if the linear sheet grading is **operator-valued**:

- pure gauge coordinates are fiber-even;
- their conjugate first-class constraints are fiber-odd;
- physical configuration variables are fiber-odd;
- their physical momenta are fiber-even.

For conserved matter stress, an even gauge block is invisible to the source pairing, so the same-sign matter action still produces the full relative source `T_+ - T_-` on the gauge quotient. In canonical York variables this becomes an explicitly anti-symplectic Poincare-Cartan map.

A simple factorized ADM prescription with one independent scalar sign is again ruled out: no constant coefficient can simultaneously give the correct energy-density and TT-stress Janus signs. This precisely explains why the earlier scalar-sign factorization was misleading.

All statuses use the project vocabulary.

---

## 1. Linear one-parent readout with an operator-valued grading

Let the background be Minkowski and let

\[
K:\xi_\mu\mapsto 2\partial_{(\mu}\xi_{\nu)}
\]

be the linearized Diff gauge map.

Choose, on a regular gauge-fixed/relational patch, a projector

\[
P_G
\]

whose image is the pure-gauge subspace `Im K`. Such a projector is necessarily nonlocal/gauge- or boundary-dependent in the radiative problem; this is consistent with the earlier locality no-go.

Define

\[
\boxed{\Gamma_1:=2P_G-I.}
\]

Then

\[
\boxed{\Gamma_1 K\xi=K\xi}
\]

on pure gauge directions, while on the chosen complement

\[
\boxed{\Gamma_1=-I.}
\]

**Status:** `PROVED_HERE`.

Take the linear physical readouts

\[
\boxed{
g_+=\eta+h,\qquad g_-=\eta+\Gamma_1h.}
\]

This is a nonlocal/reduced linear benchmark, not yet a fundamental local spacetime map.

---

## 2. One parent Diff is exact at linear order

Under the parent gauge transformation

\[
\delta_\xi h=K\xi,
\]

we obtain

\[
\delta_\xi g_+=K\xi,
\]

and

\[
\delta_\xi g_-=\Gamma_1K\xi=K\xi.
\]

Thus both readouts carry the same linearized Diff transformation.

\[
\boxed{
\text{one parent Diff} + \text{physical odd grading}
}
\]

is therefore compatible at the linear level once the grading is operator-valued rather than a scalar `-I`.

**Status:** `PROVED_HERE`.

This is the explicit linear realization of the earlier abstract gauge-even / physical-odd result.

---

## 3. Conserved stress does not see the even gauge block

Use the standard pairing

\[
\langle T,h\rangle
:=\frac12\int d^4x\,T^{\mu\nu}h_{\mu\nu}.
\]

The formal adjoint of the gauge map obeys, modulo boundary terms,

\[
K^\dagger T=-2\partial_\mu T^{\mu\nu}.
\]

For matter on shell,

\[
\partial_\mu T^{\mu\nu}=0,
\]

so

\[
\boxed{K^\dagger T=0.}
\]

**Status:** `KNOWN_THEOREM` for stress conservation / linearized Noether identity.

Write `P_G=KB` on the chosen patch. Then

\[
P_G^\dagger T=B^\dagger K^\dagger T=0.
\]

Hence

\[
\boxed{
\Gamma_1^\dagger T
=(2P_G^\dagger-I)T
=-T
}
\]

for every conserved stress tensor in the domain of the projector.

**Status:** `PROVED_HERE`.

This identity is the key linear source theorem.

---

## 4. Same-sign matter actions give the relative Janus source

Take

\[
S=S_{FP}[h]
+S_m[g_+,\psi_+]
+S_m[g_-,\psi_-]
\]

with the **same action sign** for the two independent matter sectors.

At linear order,

\[
\delta_h S_m
=\langle T_+,\delta h\rangle
+\langle T_-,\Gamma_1\delta h\rangle.
\]

Using Section 3,

\[
\boxed{
\delta_h S_m
=\langle T_+-T_-,\delta h\rangle
}
\]

on matter shell, modulo controlled boundary terms.

Therefore the linear parent equation is

\[
\boxed{
\mathcal E_{FP}h
=\kappa\,(T_+-T_-)
}
\]

on the gauge quotient / conserved-source domain.

**Status:** `PROVED_HERE` for this linear nonlocal-projector benchmark.

### Important interpretation

The source difference does **not** require `Dg_-=-Dg_+` on gauge directions. Gauge-even directions are invisible because conserved stress annihilates them by Noether.

This resolves the apparent contradiction between

\[
\text{one Diff: gauge even}
\]

and

\[
\text{Janus: relative source}.
\]

---

## 5. Explicit TT + two-KG interaction

On a spatial TT patch,

\[
q_{\pm,ij}=\delta_{ij}\pm\kappa h^{TT}_{ij}+O(\kappa^2),
\]

and for a real KG field

\[
H_m[q;\phi,\pi]
=\frac12\int d^3x\left[
\frac{\pi^2}{\sqrt q}
+\sqrt q\left(q^{ij}\partial_i\phi\partial_j\phi+m^2\phi^2\right)
\right].
\]

Because `h^TT` is traceless, the first variation is

\[
\boxed{
V[h;\phi]
=-\frac12\int d^3x\,
 h^{ij}_{TT}\partial_i\phi\partial_j\phi.
}
\]

Hence

\[
\boxed{
H_{mat}
=H_0[m_+]+H_0[m_-]
+\kappa\big(V[h,m_+]-V[h,m_-]\big)
+O(\kappa^2).
}
\]

**Status:** `PROVED_HERE`.

The TT graviton therefore couples to the TT projection of the stress **difference**, with ordinary positive KG kinetic terms.

---

## 6. Matter-sector time-reversal exchange

For KG define

\[
\Theta_m(\phi,\pi)=(\phi,-\pi)
\]

and

\[
S_m(m_+,m_-)
=(\Theta_m m_-,\Theta_m m_+).
\]

Then

\[
S_m^*(\Omega_{m,+}+\Omega_{m,-})
=-(\Omega_{m,+}+\Omega_{m,-}),
\]

and the free KG Hamiltonian is invariant.

**Status:** prior `KNOWN_THEOREM` / `PROVED_HERE`.

On the TT gravitational block use

\[
R_{TT}(h^{TT},\pi^{TT})=(-h^{TT},+\pi^{TT}).
\]

The total linear sheet map is

\[
\boxed{J_{TT}=R_{TT}\times S_m.}
\]

Since `V` is linear in `h` and even under `pi_phi -> -pi_phi`,

\[
H_{mat}\circ J_{TT}=H_{mat}
\]

through the displayed mixed order.

**Status:** `PROVED_HERE`.

---

## 7. Poincare-Cartan form on the reduced TT benchmark

The canonical one-form is

\[
\Theta_{TT}
=\int d^3x\left[
\pi_{TT}^{ij}\,\delta h^{TT}_{ij}
+\pi_+\delta\phi_+
+\pi_-\delta\phi_-
\right].
\]

Under `J_TT`,

\[
\boxed{J_{TT}^*\Theta_{TT}=-\Theta_{TT}.}
\]

Thus

\[
\boxed{J_{TT}^*\Omega_{TT}=-\Omega_{TT}.}
\]

**Status:** `PROVED_HERE`.

On extended phase space with cross-time action

\[
\widetilde J:(t,x)\mapsto(-t,J_{TT}x),
\]

and Poincare-Cartan form

\[
\vartheta=\Theta_{TT}-H\,dt,
\]

Hamiltonian invariance gives

\[
\boxed{\widetilde J^*\vartheta=-\vartheta}
\]

through the linear gravity + first mixed KG order.

**Status:** `PROVED_HERE`.

So the first explicit hard matter Poincare-Cartan benchmark **passes**.

This is not yet the unreduced scalar-constraint theorem.

---

## 8. Linear York scalar constraint and gauge clock form a canonical pair

Now restore the scalar constraint sector of linearized ADM on nonzero spatial modes.

Define

\[
\boxed{
\mathcal C_s[h]
:=\partial_i\partial_jh^{ij}-\Delta h,
}
\]

and the York clock

\[
\boxed{
\tau_Y:=-\frac12\Delta^{-1}\pi,
\qquad
\pi:=\delta_{ij}\pi^{ij}.
}
\]

Using

\[
\{h_{ij}(x),\pi^{kl}(y)\}
=\delta_{(i}^{k}\delta_{j)}^{l}\delta(x-y),
\]

one finds

\[
\boxed{
\{\mathcal C_s(x),\tau_Y(y)\}=\delta(x-y)
}
\]

on the nonzero-mode domain of `Delta^{-1}`.

**Status:** `PROVED_HERE`.

Equivalently, with

\[
P_Y:=-\mathcal C_s,
\]

`(tau_Y,P_Y)` is a canonical gauge/constraint pair up to the displayed convention.

---

## 9. Anti-symplectic parity of gauge clocks and constraints

The one-Diff requirement says the gauge **coordinate** should be sheet-even. Therefore take

\[
\boxed{\tau_Y\mapsto+\tau_Y.}
\]

Anti-symplecticity of the canonical pair then forces

\[
\boxed{P_Y\mapsto-P_Y,}
\]

or equivalently

\[
\boxed{\mathcal C_s\mapsto-\mathcal C_s.}
\]

**Status:** `PROVED_HERE`.

The same pattern applies to spatial gauge coordinates `X_i` and their conjugate linear momentum constraints:

\[
\boxed{
X_i\ \text{even},
\qquad
\mathcal C_i\ \text{odd}.
}
\]

**Status:** `PROVED_HERE` in the linear canonical decomposition.

### Key lesson

“Gauge directions are even” does **not** mean “constraint functions are even.” For an anti-symplectic sheet map they have opposite parity.

This is the canonical resolution of a sign confusion that recurred in the ADM discussion.

---

## 10. Anti-symplectic parity theorem for Hamiltonian vector fields

For an anti-symplectic map `J`,

\[
J_*X_F=-X_{F\circ J^{-1}}.
\]

Therefore:

- if `F` is `J`-even,
  \[
  F\circ J=+F,
  \]
  then
  \[
  \boxed{J_*X_F=-X_F;}
  \]
  the flow is reversed;

- if `F` is `J`-odd,
  \[
  F\circ J=-F,
  \]
  then
  \[
  \boxed{J_*X_F=+X_F;}
  \]
  the flow is preserved.

**Status:** `PROVED_HERE`.

This gives the desired Born-Janus split:

\[
\boxed{
\text{gauge moment maps/constraints: odd}
\Rightarrow
\text{same parent Diff flow},
}
\]

while

\[
\boxed{
\text{quadratic reduced Hamiltonian: even}
\Rightarrow
\text{opposite-time physical evolution}.
}
\]

This unifies one-Diff covariance and cross-time antichrony in one symplectic statement.

---

## 11. Linear scalar source can be odd without a negative-energy matter sector

The field-space source theorem of Section 4 implies that the linearized Einstein constraint component is sourced by the corresponding projection of

\[
T_+-T_-.
\]

Thus, in an adapted York chart, the total scalar constraint has the form

\[
\boxed{
\mathcal C_Y^{BJ}
=\mathcal C_s^G
-\kappa\big(\rho_+-\rho_-\big)
}
\]

up to the overall ADM sign convention.

**Status:** `PROVED_HERE` within the linear projector/readout benchmark.

Under the matter sheet exchange, `rho` is even under KG time reversal but the sectors swap, so

\[
\rho_+-\rho_-
\mapsto
-(\rho_+-\rho_-).
\]

Together with `C_s^G -> -C_s^G`,

\[
\boxed{
\mathcal C_Y^{BJ}\circ J=-\mathcal C_Y^{BJ}.
}

**Status:** `PROVED_HERE`.

Therefore the scalar gauge flow is sheet-even by Section 10 even though the scalar constraint/source itself is sheet-odd.

No wrong-sign KG kinetic term has been introduced: the sign arises from the **readout grading and sector exchange**, not from assigning a negative local KG Hamiltonian.

---

## 12. Why a factorized scalar sign cannot be fundamental

Consider instead a factorized ADM ansatz in which the entire minus matter scalar generator is multiplied by an independent constant

\[
 c_-\in\{+1,-1\},
\]

while the physical spatial readout is already odd,

\[
q_-=q_0-h+\cdots.
\]

At the common background, variation of the parent lapse gives a minus-sector energy contribution proportional to

\[
c_-\rho_-.
\]

To obtain the Janus energy source `rho_+ - rho_-` one needs

\[
\boxed{c_-=-1.}
\]

But variation of the odd spatial readout gives an additional minus in the stress response. The minus-sector spatial stress contribution is therefore proportional to

\[
-c_-S_-^{ij}.
\]

To obtain the Janus spatial source `S_+^{ij}-S_-^{ij}` one instead needs

\[
\boxed{c_-=+1.}
\]

Contradiction.

Hence

\[
\boxed{
\text{constant factorized scalar sign}
+\text{independent odd spatial readout}
}
\]

cannot reproduce the same covariant Janus relative source in both normal and spatial projections.

**Status:** `REFUTED` for this factorized ADM class.

This is the precise form of the sign double-counting problem identified qualitatively in the HKT/sign red-team note.

---

## 13. Lapse/shift reaction alone cannot repair the wrong TT sign for arbitrary KG data

Suppose one nevertheless chooses the wrong factorized sign and attempts to repair the spatial source only by a matter-independent state-dependent lapse/shift descriptor reaction.

At a point, KG canonical data have

\[
\rho=\frac12\left(\pi^2+|\nabla\phi|^2+m^2\phi^2\right),
\qquad
j_i=\pi\partial_i\phi,
\]

while the anisotropic spatial stress contains

\[
S_{ij}^{TF}
=\left(\partial_i\phi\partial_j\phi\right)^{TF}.
\]

Take, for example,

\[
\pi=0,\qquad \phi=0
\]

at the point and two gradients `v_i,w_i` with

\[
|v|=|w|,
\qquad
v\not\parallel w.
\]

The two KG states have the same

\[
\rho=\frac12|v|^2,
\qquad j_i=0,
\]

but different anisotropic stresses

\[
(v_iv_j)^{TF}\neq(w_iw_j)^{TF}.
\]

Therefore no matter-independent correction built only from lapse/shift variations, whose matter coefficients are `rho` and `j_i`, can universally manufacture the missing TT stress sign for arbitrary KG states.

**Status:** `PROVED_HERE`.

Thus the repair must live in the **full metric/readout Jacobian**, not in an independent scalar-descriptor sign patched afterward.

---

## 14. What this pass actually establishes

### Passed

1. one Diff + operator-valued linear sheet grading;
2. full relative source for conserved stress despite gauge-even directions;
3. explicit TT + two-KG Poincare-Cartan anti-symplectic benchmark;
4. explicit York gauge-clock / scalar-constraint parity split;
5. same gauge flow from odd constraints and anti-symplecticity.

### Refuted

The factorized ADM prescription

\[
\boxed{
\text{one independent constant minus-sector scalar sign}
+\text{separately imposed odd metric readout}
}
\]

cannot be the fundamental all-component sign bookkeeping.

### Still open

The current linear construction uses a nonlocal gauge/complement projector `P_G`. The decisive nonlinear problem is to realize its analogue as a deck-equivariant relational readout over the embedding groupoid and to prove the full Poincare-Cartan naturality/curvature condition.

In particular, the linear scalar constraint above must be **derived** from the nonlinear readout/Legendre/pull-over construction, not inserted as an independent second constraint.

---

## 15. Next falsifier

The next useful calculation is now sharply specified.

Work in the York chart only as a computational representative, but use the embedding-groupoid condition as the invariant target. Expand the full moment map/readout to the first order at which

\[
B_2[z,z],\quad
\text{state-dependent descriptor reaction},\quad
\theta_{mix},\quad
\rho_+-\rho_-
\]

all coexist.

Then compute the deck anti-equivariance defect

\[
\boxed{
\Delta\mu_u
:=
\mu_{\tau i}[\alpha_i u]\circ\mathscr J_i
+\mu_i[u]
}
\]

and its two-deformation curvature.

A nonzero compact-support component on the physical quotient is the decisive classical no-go. If it vanishes modulo Diff/Gauss/boundary, the one-parent scalar generator survives one full nonlinear matter order.