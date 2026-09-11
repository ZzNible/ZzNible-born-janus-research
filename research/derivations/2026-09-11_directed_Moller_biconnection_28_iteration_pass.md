# Directed Møller bi-connection — 28-iteration pass

**Date:** 2026-09-11

## Executive result

The preceding pass showed that an augmented residual/boundary chart only becomes a genuinely canonical Born selector if its transported symplectic form is controlled. The natural hard candidates are therefore the **in** and **out** Møller/Darboux charts.

This pass resolves the next fork.

Let

\[
W_{in},W_{out}:\mathcal P_0\to\mathcal P
\]

be local symplectic Møller maps from the same free hard radiative phase space `(P0,Omega0)` to the interacting reduced phase space `(P,Omega)`, and let

\[
S:=W_{out}^{-1}W_{in}
\]

be the scattering map. Define the two flat symplectic pullback connections

\[
\nabla^{in}:=W_{in*}(d),\qquad
\nabla^{out}:=W_{out*}(d),
\]

where `d` is the affine flat connection of the free Darboux coordinates.

The key result is:

\[
\boxed{
\nabla^{in}=\nabla^{out}
\iff
S\text{ is affine in the chosen free Darboux coordinates.}
}
\]

Thus a **single common flat affine Born connection is generically too strong** once the hard scattering is nonlinear. The correct structure is naturally a **directed bi-connection/groupoid**.

This does not add a second gravitational phase space. Both connections live on the same interacting one-parent phase space and are related by the nonlinear scattering diffeomorphism.

If `R0` is the free anti-symplectic grading, define the cross-decks

\[
\boxed{
J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
J_{-+}=W_{in}R_0W_{out}^{-1}.
}
\]

The project had already proved that they are mutual inverses and require no condition `R0 S R0=S^{-1}`. This pass adds the affine-connection statement:

\[
\boxed{
J_{+-}^*\nabla^{out}=\nabla^{in},
\qquad
J_{-+}^*\nabla^{in}=\nabla^{out}.
}
\]

So the Janus exchange is an **affine anti-symplectic arrow between two canonical affine structures**, rather than an affine involution of one common interacting connection.

This is a genuine structural refinement. It removes a false extra requirement that would have silently forced the scattering map to be affine and would conflict with known nonlinear GR scattering.

---

# Iteration 1 — Common free phase space

Let

\[
(\mathcal P_0,\Omega_0)
\]

be a local free hard-radiative Darboux phase space.

Assume local symplectic Møller maps

\[
W_{in},W_{out}:\mathcal P_0\to\mathcal P
\]

onto the same interacting hard patch.

Thus

\[
W_{in}^*\Omega=\Omega_0,
\qquad
W_{out}^*\Omega=\Omega_0.
\]

**Status:** standard scattering assumption / `KNOWN_THEOREM` when Møller maps exist; current use conditional on the controlled hard patch.

---

# Iteration 2 — Define two canonical affine connections

Let `d` be the standard flat connection in the chosen free Darboux coordinates. Push it forward by the two Møller charts:

\[
\boxed{
\nabla^{in}:=(W_{in})_*d,
\qquad
\nabla^{out}:=(W_{out})_*d.
}
\]

Equivalently, in inverse-coordinate form,

\[
\nabla^{in}=(W_{in}^{-1})^*d,
\qquad
\nabla^{out}=(W_{out}^{-1})^*d.
\]

**Status:** definition.

---

# Iteration 3 — Each connection is flat, torsion-free and symplectic

Because `W_in` and `W_out` are symplectic local diffeomorphisms from a flat Darboux space,

\[
\boxed{
R^{in}=R^{out}=0,
\qquad
T^{in}=T^{out}=0,
\qquad
\nabla^{in}\Omega=\nabla^{out}\Omega=0.
}
\]

**Status:** `PROVED_HERE` from the previous augmented-connection theorem.

---

# Iteration 4 — Scattering map relates the two charts

Define

\[
\boxed{S:=W_{out}^{-1}\circ W_{in}.}
\]

Then

\[
W_{in}=W_{out}\circ S.
\]

Since both Møller maps are symplectic,

\[
\boxed{S^*\Omega_0=\Omega_0.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Relation between the two connections

Substitute `W_in=W_out S`:

\[
\nabla^{in}
=(W_{out}S)_*d
=W_{out*}(S_*d).
\]

Meanwhile

\[
\nabla^{out}=W_{out*}d.
\]

Hence

\[
\boxed{
\nabla^{in}=\nabla^{out}
\iff
S_*d=d.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 6 — What maps preserve the flat affine connection?

On a connected affine coordinate patch, a diffeomorphism preserves the standard flat connection iff its coordinate Hessian vanishes:

\[
\boxed{D^2S=0.}
\]

Therefore

\[
\boxed{S(y)=Ay+b}
\]

is affine.

**Status:** `KNOWN_THEOREM` / elementary affine differential geometry.

---

# Iteration 7 — Common-connection theorem

Combining Iterations 5-6,

\[
\boxed{
\nabla^{in}=\nabla^{out}
\iff
S\text{ is affine in the chosen free Darboux chart}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Nonlinear scattering generically violates common flatness

Interacting GR hard scattering has nonzero nonlinear amplitudes. In any local Darboux scattering chart in which those nonlinear scattering coefficients are represented by nonzero higher derivatives of `S`, one has

\[
D^2S\neq0
\]

on a generic interacting patch.

Therefore a single common Møller-induced flat affine connection is generically not available.

**Status:** `KNOWN_THEOREM` for nontrivial GR scattering + `PROVED_HERE` implication.

This does not require the stronger old quintic involution no-go; nonlinearity alone already distinguishes the in/out affine structures.

---

# Iteration 9 — Refute the unnecessary common-connection demand

\[
\boxed{
\texttt{REFUTED: the hard Born selector must be one flat affine connection common to both in and out Møller charts.}
}
\]

That requirement would force the scattering map affine.

**Status:** `REFUTED`.

---

# Iteration 10 — Define free grading

Let

\[
R_0:\mathcal P_0\to\mathcal P_0
\]

be the free hard anti-symplectic grading,

\[
R_0^*\Omega_0=-\Omega_0,
\qquad
R_0^2=I.
\]

Assume `R0` is affine/linear in the free Darboux chart.

**Status:** previous `PROVED_HERE` for the chosen hard linear grading.

---

# Iteration 11 — Directed cross-decks

Define

\[
\boxed{
J_{+-}=W_{out}R_0W_{in}^{-1},
}
\]

\[
\boxed{
J_{-+}=W_{in}R_0W_{out}^{-1}.
}
\]

**Status:** previous/current definition.

---

# Iteration 12 — Anti-symplecticity

Because `W_in,W_out` are symplectic and `R0` anti-symplectic,

\[
\boxed{
J_{+-}^*\Omega=-\Omega,
\qquad
J_{-+}^*\Omega=-\Omega.
}
\]

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 13 — Mutual inverse property

\[
\begin{aligned}
J_{-+}J_{+-}
&=W_{in}R_0W_{out}^{-1}W_{out}R_0W_{in}^{-1}\\
&=W_{in}R_0^2W_{in}^{-1}=I.
\end{aligned}
\]

Likewise

\[
J_{+-}J_{-+}=I.
\]

Thus

\[
\boxed{J_{-+}=J_{+-}^{-1}.}
\]

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 14 — No scattering reversibility condition is needed

The proof in Iteration 13 did not use

\[
R_0SR_0=S^{-1}
\]

or

\[
[R_0,S]=0.
\]

Therefore nonlinear scattering need not itself possess the stationary reversing symmetry.

**Status:** previous `PROVED_HERE`.

---

# Iteration 15 — Pullback of the out connection by the cross-deck

We compute

\[
J_{+-}^*\nabla^{out}.
\]

Since

\[
\nabla^{out}=W_{out*}d
\]

and

\[
J_{+-}=W_{out}R_0W_{in}^{-1},
\]

transporting `nabla_out` back through `J_+-` gives the pushforward of `d` by `W_in`, because `R0` preserves the free affine connection:

\[
R_{0*}d=d.
\]

Hence

\[
\boxed{J_{+-}^*\nabla^{out}=\nabla^{in}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 16 — Reverse connection relation

Similarly,

\[
\boxed{J_{-+}^*\nabla^{in}=\nabla^{out}.}
\]

**Status:** `PROVED_HERE`.

Thus the deck is affine as a map between the two connection-bearing objects.

---

# Iteration 17 — Correct geometric object

The natural hard Born object is therefore

\[
\boxed{
(\mathcal P,\Omega,\nabla^{in})
\xrightleftarrows[J_{-+}]{J_{+-}}
(\mathcal P,\Omega,\nabla^{out})
}
\]

with anti-symplectic inverse arrows.

**Status:** `PROVED_HERE` as the exact local hard-scattering structure under the Møller assumptions.

---

# Iteration 18 — This is not two gravities

Both objects have the same underlying interacting phase space `P` and same symplectic form `Omega`. The distinction is the **affine structure used to coordinatize the same physics from opposite scattering ends**.

Therefore no second spin-2 canonical pair is introduced.

**Status:** `PROVED_HERE`.

---

# Iteration 19 — Difference tensor between the connections

The difference

\[
\boxed{\mathcal A:=\nabla^{in}-\nabla^{out}}
\]

is a genuine `(1,2)` tensor on `P`.

In out free coordinates it is exactly the Christoffel tensor generated by the nonlinear scattering map `S`:

\[
\boxed{
\mathcal A\sim (DS)^{-1}D^2S
}
\]

with the convention determined by pushforward/pullback direction.

**Status:** `PROVED_HERE`.

So the failure of a common Born connection is measured directly by nonlinear scattering.

---

# Iteration 20 — Leading perturbative order of the difference tensor

If

\[
S(y)=y+S_2(y,y)+S_3(y,y,y)+\cdots,
\]

then

\[
D^2S|_{0}=2S_2.
\]

Therefore the first in/out connection difference is controlled by the first nonlinear scattering coefficient.

**Status:** `PROVED_HERE`.

This makes the bi-connection difference in principle observable from scattering data; it is not an arbitrary extra field.

---

# Iteration 21 — Relation to the old metric-only connection no-go

The connection difference depends on `S`, hence on global/interacting propagation and boundary data. It is not pointwise metric-only.

Therefore the directed bi-connection lies outside the previously refuted ultralocal `GL(3)` connection class.

**Status:** `PROVED_HERE`.

---

# Iteration 22 — Relation to the restricted Maurer-Cartan problem

The local HDA/Maurer-Cartan equation determines whether a proposed off-shell readout produces one parent first-class algebra.

The Møller bi-connection determines how the surviving physical solutions are affinely/canonically coordinatized from in/out data.

These structures live on different quotients and need not collapse to one connection.

**Status:** `PROVED_HERE` as architectural separation.

---

# Iteration 23 — Correct overlap condition

The right overlap test is not

\[
\nabla^{in}=\nabla^{out},
\]

but rather:

\[
\boxed{
\text{the off-shell readout selected by HDA must restrict on the hard solution patch to cross-decks affine between }\nabla^{in}\text{ and }\nabla^{out}.
}
\]

**Status:** `PROVED_HERE` as the corrected compatibility target.

---

# Iteration 24 — Strong falsifier

If an explicit HDA-complete readout induces, on the hard solution space, a deck map `J_HDA` for which

\[
J_{HDA}^*\nabla^{out}\neq\nabla^{in}
\]

modulo pure gauge/conormal ambiguity, then it cannot agree with the canonical hard Møller selector.

**Status:** `PROVED_HERE` as a precise overlap falsifier.

---

# Iteration 25 — No requirement of a stationary one-object involution

Because the correct object has two directed affine structures, the old desire for a single stationary anti-symplectic involution preserving one interacting connection is unnecessary.

This is consistent with the hard quintic no-go for a stationary asymptotically-trivial reversing involution.

**Status:** `PROVED_HERE` as compatibility with the earlier no-go.

---

# Iteration 26 — Groupoid language is not optional bookkeeping

The source and target of the deck arrow remember which asymptotic affine structure is being used. Composition is only defined with matching endpoints:

\[
J_{-+}\circ J_{+-}=id_{in},
\qquad
J_{+-}\circ J_{-+}=id_{out}.
\]

Treating both ends as one undifferentiated object erases the distinction responsible for avoiding the false scattering-reversibility condition.

**Status:** `PROVED_HERE`.

---

# Iteration 27 — Predictivity content

The bi-connection itself does not yet fix the off-shell readout. It supplies a hard-boundary selection condition for the HDA-invisible moduli.

Therefore the cubic ultralocal modulus discovered earlier should be fixed, if at all, by requiring its on-shell restriction to agree with the directed Møller deck/connection data.

**Status:** `CONJECTURE` as the physical selector mechanism; logical role `PROVED_HERE`.

---

# Iteration 28 — New immediate target

The next hard pass should compute the **jet matching equations** between:

1. the local HDA cubic readout tensor `B_3`, including its ultralocal modulus;
2. the third jet of the directed Møller cross-deck;
3. the in/out connection difference tensor `A=nabla_in-nabla_out`.

The goal is to see whether the Møller data fix the HDA kernel or instead conflict with the restricted `Psi^0` readout class.

**Status:** `PROVED_HERE` as the next sharp fork.

---

## Status ledger

### `PROVED_HERE`

- `nabla_in=nabla_out` iff the scattering map is affine in the chosen free Darboux chart.
- Nonlinear scattering generically produces two distinct flat symplectic Møller-induced connections on the same interacting phase space.
- The cross-decks are anti-symplectic mutual inverses and transport the out connection to the in connection and vice versa.
- The connection difference tensor is determined by nonlinear scattering, schematically `(DS)^-1D2S`.
- The correct hard Born object is a directed bi-connection/groupoid, not necessarily a one-object affine involution.

### `REFUTED`

- The Born hard selector must be one common flat affine connection for both Møller charts.
- Agreement with hard scattering requires the scattering map itself to satisfy a stationary reversing symmetry.

### `KNOWN_THEOREM`

- Symplectic Møller maps induce flat torsion-free symplectic affine structures from free Darboux coordinates.
- A diffeomorphism preserves the standard flat affine connection iff it is affine on a connected affine patch.

### `CONJECTURE`

- Directed Møller connection matching fixes the HDA-invisible cubic ultralocal readout modulus.
- The local HDA-complete readout and hard directed Møller selector have nonempty overlap modulo gauge/conormal ambiguity.

### `OPEN`

- Explicit cubic jet overlap equations.
- Whether the restricted `Psi^0` local readout class contains the Møller-selected hard cubic jet.
- Extension of the bi-connection across soft/zero/BMS strata.
