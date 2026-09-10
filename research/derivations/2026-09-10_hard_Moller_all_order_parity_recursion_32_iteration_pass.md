# Hard Møller readout: all-order parity recursion — 32 iterations

**Date:** 2026-09-10

## Executive result

The cubic hard-Møller pass found an apparently special cancellation: the cubic residual vertex `E_3` drops out of the equation selecting the cubic deck coefficient `J_3`.  This pass proves that the cancellation is the first member of an **all-order parity rule**.

Let the hard reduced gravitational residual be

\[
\mathcal E(h)=\sum_{n\ge1}\frac1{n!}E_n(h^n),
\qquad E_1=D,
\]

with symmetric multilinear coefficients `E_n`, and let the hard odd source-target map be

\[
\mathscr J(h)=-h+\sum_{n\ge2}\frac1{n!}J_n(h^n).
\]

Impose the hard residual-intertwining condition

\[
\boxed{\mathcal E(\mathscr J h)=-\mathcal E(h).}
\]

At order `n`, the **new** deck coefficient `J_n` always enters linearly through

\[
\frac1{n!}D J_n.
\]

The highest residual vertex `E_n` enters the left side through `E_n((-h)^n)/n!`, and the right side through `-E_n(h^n)/n!`.  Therefore its net contribution to the matching equation is proportional to

\[
\boxed{(-1)^n+1.}
\]

Consequently:

\[
\boxed{
\begin{array}{ll}
n\text{ odd}: & E_n\text{ cancels completely from the equation selecting }J_n,\\
n\text{ even}:& E_n\text{ enters with factor }2.
\end{array}}
\]

This is `PROVED_HERE` as a formal Taylor theorem.

Thus the cubic cancellation was not accidental.  Every odd deck coefficient `J_{2r+1}` is selected entirely by **lower residual vertices and lower deck coefficients**; every even `J_{2r}` also receives a direct source from the new even residual vertex `E_{2r}`.

With a fixed hard Green/Møller inverse for `D`, this yields a formal recursive selector

\[
\boxed{J_n=-G\,\mathcal S_n(E_2,\ldots,E_n;J_2,\ldots,J_{n-1})}
\]

up to the sign convention encoded below, with fixed boundary conditions removing homogeneous hard modes.

This formal recursion does not imply convergence and does not turn the cross-Møller map into the stationary anti-symplectic involution already refuted by the five-graviton resonance test.  It is a **source-target scattering recursion**.

A further conceptual result follows: odd-order local ultralocal readout moduli left invisible by HDA are strongly constrained on the hard on-shell stratum without requiring the same-order odd GR vertex.  Their value is inherited recursively from lower interactions and boundary conditions.  This is precisely what happened at `J_3`.

---

# Iteration 1 — Formal residual expansion

Write

\[
\boxed{
\mathcal E(h)
=Dh+\frac1{2!}E_2(h,h)+\frac1{3!}E_3(h,h,h)+\cdots.}
\]

All `E_n` are understood as symmetric multilinear Taylor coefficients of the fixed hard reduced residual representative.

**Status:** definition.

---

# Iteration 2 — Formal deck expansion

Write

\[
\boxed{
\mathscr J(h)
=-h+\sum_{n\ge2}\frac1{n!}J_n(h^n).}
\]

**Status:** definition.

The leading `-I` is the hard odd grading already established.

---

# Iteration 3 — Intertwining equation

Impose

\[
\boxed{
\mathcal E(\mathscr J h)=-\mathcal E(h).}
\]

**Status:** previous `PROVED_HERE` on the hard reduced Møller/residual-intertwining patch.

---

# Iteration 4 — New `J_n` can only enter through the linear residual at order n

A term `J_n(h^n)` already has degree `n`.  Inserting it into `E_r` with `r>=2` raises total degree to at least `n+1`, because at least one additional argument contributes degree one.

Therefore at exact degree `n`, `J_n` enters only through

\[
\boxed{\frac1{n!}D J_n.}
\]

**Status:** `PROVED_HERE`.

This makes the recursion linear in the new coefficient.

---

# Iteration 5 — New `E_n` uses only the leading deck at order n

Likewise, `E_n` is already n-linear.  At total degree `n`, every argument must use the degree-one part `-h` of `J(h)`.

Thus its contribution is

\[
\boxed{\frac{(-1)^n}{n!}E_n(h^n).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 6 — Right-hand highest-vertex term

The order-n contribution of the right side `-E(h)` is

\[
\boxed{-\frac1{n!}E_n(h^n).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Highest-vertex coefficient in the matching equation

Move the right side to the left.  The coefficient multiplying `E_n` is

\[
\boxed{(-1)^n+1.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Odd-order cancellation theorem

For `n=2r+1`,

\[
(-1)^n+1=0.
\]

Therefore

\[
\boxed{E_{2r+1}\text{ cancels from the equation determining }J_{2r+1}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Even-order direct-source theorem

For `n=2r`,

\[
(-1)^n+1=2.
\]

Therefore the order-`2r` equation contains

\[
\boxed{2E_{2r}}
\]

in the unnormalized numerator before factorial normalization.

**Status:** `PROVED_HERE`.

---

# Iteration 10 — General recursive form

Collect all degree-n terms built from lower residual vertices and lower deck coefficients into `K_n`.

Then

\[
\boxed{
D J_n
+\bigl[(-1)^n+1\bigr]E_n
+K_n(E_{<n},J_{<n})=0.
}
\]

**Status:** `PROVED_HERE` as formal degree counting.

Precise combinatorial coefficients inside `K_n` are Bell-polynomial/Faa-di-Bruno coefficients.

---

# Iteration 11 — Fixed Green solution

If the selected hard boundary problem gives an inverse `G` for `D` on the required nonhomogeneous source class, then

\[
\boxed{
J_n=-G\left(
[(-1)^n+1]E_n+K_n
\right)
}
\]

up to normalization conventions already included in the definitions of `E_n,J_n`.

**Status:** `PROVED_HERE` under the fixed hard inverse assumption.

---

# Iteration 12 — Homogeneous ambiguity

Without fixed boundary data, one may add

\[
H_n\in\ker D.
\]

**Status:** `KNOWN_THEOREM` for linear inhomogeneous equations.

The Møller prescription fixes this homogeneous freedom on the hard scattering patch by the chosen in/out boundary condition.

**Status:** previous/current `PROVED_HERE` under uniqueness of that boundary problem.

---

# Iteration 13 — Recover n=2

For `n=2`, the even theorem gives a direct `2E_2` source.  No lower nonlinear deck coefficient exists.

Hence

\[
\boxed{D J_2=-2E_2,}
\]

matching the previous cubic-Møller note where `E_2=B`.

**Status:** `PROVED_HERE` consistency check.

---

# Iteration 14 — Recover n=3

For `n=3`, `E_3` cancels.  The only nonlinear lower contribution comes from inserting `J_2` once into `E_2`, giving

\[
\boxed{D J_3=3E_2(h,J_2(h,h)),}
\]

with the established Taylor normalization.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 15 — n=4 qualitative structure

At quartic order, `E_4` enters directly with factor two.  Additional terms come from

- `E_2(h,J_3)`;
- `E_2(J_2,J_2)`;
- `E_3(h,h,J_2)`.

**Status:** `PROVED_HERE` by degree counting.

Thus `J_4` depends directly on the quartic residual vertex and lower recursion data.

---

# Iteration 16 — n=5 qualitative structure

At quintic order, `E_5` cancels from the equation for `J_5` by the odd theorem.

The source contains composites of `E_2,E_3,E_4` with `J_2,J_3,J_4`.

**Status:** `PROVED_HERE`.

This does **not** mean the physical five-graviton amplitude is absent; `E_5` still participates in the dynamics.  It means only that it cancels in this particular source-target odd residual-map coefficient equation.

---

# Iteration 17 — No contradiction with the five-wave stationary no-go

The previous hard no-go used a stationary anti-symplectic reversing symmetry acting on one hard phase space and the nonzero degree-five resonant normal form.

The Møller map instead relates different boundary data through in/out wave operators and need not commute with the fixed-time Hamiltonian flow as a stationary involution.

**Status:** previous/current `PROVED_HERE` distinction.

Therefore `E_5` cancellation in the Møller readout recursion does not evade or contradict the stationary five-wave no-go.

---

# Iteration 18 — Odd readout jets inherit lower dynamics

At every odd order, the highest odd residual vertex cancels.  Therefore the corresponding odd readout jet is built from lower-order dynamics and boundary inversion.

**Status:** `PROVED_HERE`.

This provides a recursive mechanism for nonzero `X_3,X_5,...` without postulating an affine logarithmic coordinate.

---

# Iteration 19 — Even readout jets see the new even vertex directly

At even order, new even residual information enters immediately.

**Status:** `PROVED_HERE`.

This is structurally compatible with the `(s,X)` split: even/common midpoint data can be sourced directly by new even nonlinear dynamics, while odd/relative data are recursively transported.

The identification is interpretive, not an equality of variables without gauge matching.

---

# Iteration 20 — Relation to all-order soldering nonpredictivity

Inverse-soldering/deck leaves every new `s_{2r}` and `X_{2r+1}` kinematically free.

The hard Møller recursion supplies one concrete dynamical/boundary selector on the hard on-shell stratum.

**Status:** `PROVED_HERE` synthesis.

Thus the two results are complementary: kinematics leaves freedom; scattering dynamics can fix it.

---

# Iteration 21 — On-shell hard uniqueness modulo gauge

Assuming the hard inverse `G` is unique under fixed Møller boundary data, each `J_n` is recursively fixed once lower coefficients are known.

**Status:** `PROVED_HERE` formally at each finite order under the inverse assumption.

This gives formal **on-shell hard predictivity** even though the local off-shell HDA extension can retain conormal ambiguity.

---

# Iteration 22 — Off-shell ambiguity persists at every order

Adding to an off-shell readout a functional proportional to the parent residual can leave its restriction to the solution space unchanged.

Status: previous `PROVED_HERE` conormal ambiguity.

Therefore the hard recursion does not uniquely determine the local off-shell `C_n/E_n` deformation needed for the parent HDA.

**Status:** `PROVED_HERE`.

---

# Iteration 23 — Overlap hierarchy at all orders

At each order `n`, an admissible local HDA jet `B_n^{HDA}` must restrict to the recursively selected hard `J_n^{Moller}` modulo gauge/conormal directions.

\[
\boxed{
B_n^{HDA}|_{hard,on-shell}\sim J_n^{Moller}.
}
\]

**Status:** `PROVED_HERE` as a necessary overlap condition.

---

# Iteration 24 — First possible failure modes

The overlap can fail because:

1. the local HDA geometric range has no solution;
2. its solutions exist but have the wrong hard boundary restriction;
3. the required hard restriction lies outside the allowed pseudodifferential/section class;
4. the boundary inverse itself ceases to exist/unique.

**Status:** `PROVED_HERE` exhaustive logical list for the formal finite-order comparison.

---

# Iteration 25 — Formal generating-function interpretation

The equation

\[
\mathcal E\circ\mathscr J=-\mathcal E
\]

makes `J` a nonlinear lift of the sign involution on residual space.

**Status:** `PROVED_HERE` as an abstract interpretation.

Where `E` is locally invertible after boundary/gauge fixing, one may formally write

\[
\boxed{
\mathscr J=\mathcal E^{-1}\circ(-I)\circ\mathcal E.
}
\]

**Status:** `PROVED_HERE` conditionally on local invertibility of the boundary/gauge-fixed residual map.

---

# Iteration 26 — Exact involution in the invertible residual chart

If the representation in Iteration 25 is valid on one fixed source-target residual chart,

\[
\mathscr J^2
=\mathcal E^{-1}(-I)(-I)\mathcal E=I.
\]

**Status:** `PROVED_HERE` conditionally.

This is a residual-space involution, not automatically a canonical/symplectic involution of the time-slice phase space.

---

# Iteration 27 — Why canonical no-go is avoided

Conjugating the sign in **residual/boundary data space** does not require the resulting map to preserve or reverse the instantaneous bulk symplectic form uniformly.

**Status:** `PROVED_HERE` conceptual distinction.

Hence the existence of a formal residual involution does not conflict with the stationary canonical five-wave obstruction.

---

# Iteration 28 — Formal all-order hard selector theorem

Assume:

- a smooth hard reduced residual map `E`;
- fixed gauge/boundary data making its linearization invertible at each recursive source;
- a local inverse or formal inverse near the reference solution.

Then

\[
\boxed{\mathscr J=\mathcal E^{-1}(-\mathcal E)}
\]

exists as a formal source-target involution, and its Taylor coefficients obey the parity recursion above.

**Status:** `PROVED_HERE` as a formal inverse-function statement under the assumptions.

Global scattering existence remains `CONJECTURE`.

---

# Iteration 29 — Predictive implication for the unique pure-TT cubic modulus

At cubic order the local `O(3)` ultralocal `TTT->T` sector has one coefficient.  The hard recursion fixes the on-shell cubic TT readout.  Therefore, after matching gauges and subtracting nonlocal/conormal parts, there is at most one scalar matching equation for that local pure-TT coefficient.

**Status:** `PROVED_HERE` dimension/recursion synthesis.

This is a tractable future calculation.

---

# Iteration 30 — Strong caution about invertibility

The residual operator `D` has gauge and homogeneous/radiative kernels before gauge/boundary fixing.  Therefore `E^{-1}` is never meant as a raw global inverse on all field configurations.

**Status:** `PROVED_HERE` scope discipline.

All inverse statements are reduced/gauge-fixed/boundary-conditioned.

---

# Iteration 31 — Strong-field/bifurcation issue

Even if the residual chart is invertible near Minkowski, it can fail at caustics, zero modes, resonances or strong-field branch points.

**Status:** `KNOWN_THEOREM` generic inverse-map limitation; Born–Janus occurrence `OPEN`.

This provides a second route to global branch structure independent of local HDA obstruction.

---

# Iteration 32 — Updated hard-layer status

The hard source-target layer is now formally much more constrained than the local inverse-soldering kinematics:

\[
\boxed{
\text{inverse-soldering: exact but nonpredictive}
\quad\Longrightarrow\quad
\text{hard residual/Moller recursion: formally predictive on fixed boundary stratum.}
}
\]

The unresolved problem is compatibility with one off-shell parent HDA/master readout and with soft/Coulomb boundary strata.

**Status:** `PROVED_HERE` as synthesis.

---

## Status ledger

### `PROVED_HERE`

- The new deck coefficient `J_n` enters the order-n residual-intertwining equation only through `D J_n`.
- The new residual vertex `E_n` enters with factor `(-1)^n+1`.
- All odd `E_{2r+1}` cancel from the equation selecting `J_{2r+1}`; even `E_{2r}` enter directly with factor two.
- Fixed hard boundary inversion recursively determines each finite-order `J_n` modulo gauge/homogeneous data.
- Conditional local invertibility gives the formal residual-space representation `J=E^{-1}(-E)` and hence a formal involution.
- This residual/source-target involution is not the stationary canonical involution already refuted in the hard five-wave analysis.

### `KNOWN_THEOREM`

- Taylor/Faa-di-Bruno degree counting.
- Linear inhomogeneous solution + homogeneous kernel.
- Local/formal inverse-function principle under reduced gauge/boundary invertibility.

### `REFUTED`

- “The cubic cancellation of the same-order residual vertex was accidental.”
- “A formal hard residual-space involution would automatically contradict the stationary five-wave canonical no-go.”

### `CONJECTURE`

- The recursive hard Møller selector exists globally on a useful nonlinear scattering domain and matches the local HDA-compatible readout order by order.

### `OPEN`

- Explicit quartic/quintic coefficient recursion beyond the parity theorem.
- Matching to soft/Coulomb/BMS strata.
- Strong-field loss of residual-chart invertibility.
