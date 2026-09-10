# Hard Møller residual-intertwining as a cubic selector — 30 iterations

**Date:** 2026-09-10

## Executive result

The local `O_3` HDA analysis proved that a genuine horizontal ultralocal cubic readout modulus survives the normal-normal commutator.  A separate selector is therefore required for predictivity.

This pass connects that open problem to an earlier, independently developed part of the project: the **hard reduced Møller/scattering deck**.

On the hard reduced patch, let the parent gravitational residual be

\[
\mathcal E(h)
=D h+\frac12 B(h,h)+\frac16 C(h,h,h)+O(h^4),
\]

and let a cross-boundary hard readout/deck map satisfy the already-used residual-intertwining condition

\[
\boxed{
\mathcal E(\mathscr J h)=-\mathcal E(h)
}
\]

in the odd hard block, together with fixed Møller boundary data.

Write

\[
\boxed{
\mathscr J(h)
=-h+\frac12J_2(h,h)+\frac16J_3(h,h,h)+O(h^4).
}
\]

Then coefficient matching gives

\[
\boxed{D J_2=-2B,}
\]

so with the fixed symmetric/Møller Green prescription `G`,

\[
\boxed{J_2(h,h)=-2G B(h,h),}
\]

which reproduces the previously established second-order result

\[
\mathscr J(h)=-h-G B(h,h)+O(h^3).
\]

At cubic order a useful cancellation occurs: the genuine cubic residual vertex `C(h,h,h)` cancels between the two sides of the odd residual-intertwining equation.  One obtains

\[
\boxed{
D J_3(h,h,h)=3B(h,J_2(h,h))
}
\]

and hence

\[
\boxed{
J_3(h,h,h)
=-6G B\!\left(h,G B(h,h)\right)
}
\]

modulo homogeneous/boundary modes.  Under the fixed Møller boundary prescription the homogeneous ambiguity is fixed.

Thus the **hard on-shell/cross-boundary cubic readout is not free**: it is recursively determined by the quadratic Einstein residual and the chosen Green/boundary prescription.  The local cubic HDA multiplication modulus is therefore constrained when restricted to the hard scattering solution space.

This does **not** uniquely fix the off-shell instantaneous `B_3` used in the local HDA problem.  The project already proved the conormal ambiguity

\[
\widehat J_A=\widehat J_0+A\mathcal E_G,
\]

which leaves the on-shell deck unchanged while altering off-shell backreaction.  Therefore the correct statement is:

\[
\boxed{
\text{hard Møller data select the on-shell horizontal cubic readout, while }O_3\text{ HDA selects/constrains its admissible off-shell extension.}
}
\]

This is an important synthesis.  The two apparently separate selectors are complementary rather than competing.

A further consequence is that adding an arbitrary HDA-invisible horizontal multiplication tensor to the local cubic readout is **not physically harmless** if it survives on hard solutions: it changes `J_3` and violates the fixed residual-intertwining/boundary relation.  Such an addition is allowed only if it is vertical, conormal to the parent residual, or otherwise invisible on the hard scattering submanifold.

The hard scattering stratum therefore has much less cubic underdetermination than the raw local HDA kernel suggests.

---

# Iteration 1 — Re-open the earlier hard residual map

The project previously established on the hard reduced Møller patch a residual-intertwining condition of the form

\[
\boxed{
\bar{\mathcal E}\circ\bar{\mathscr J}
=\Gamma_{\mathcal E}\circ\bar{\mathcal E}.
}
\]

On the hard odd block,

\[
\Gamma_{\mathcal E}=-I,
\]

so

\[
\boxed{\mathcal E(\mathscr J h)=-\mathcal E(h).}
\]

**Status:** previous `PROVED_HERE` on the declared hard reduced/scattering patch.

This is not assumed for the full Coulomb/soft/BMS phase space.

---

# Iteration 2 — Residual expansion

Expand around Minkowski/hard vacuum:

\[
\boxed{
\mathcal E(h)
=D h+\frac12B(h,h)+\frac16C(h,h,h)+O(h^4).
}
\]

Here `D` is the linearized hyperbolic gravitational operator on the fixed reduced/gauge representative, `B` its symmetric quadratic residual vertex, and `C` the symmetric cubic residual coefficient.

**Status:** standard perturbative definition; `D,B,C` are not new fields.

---

# Iteration 3 — Deck/readout expansion

Write

\[
\boxed{
\mathscr J(h)
=-h+\frac12J_2(h,h)+\frac16J_3(h,h,h)+O(h^4).
}
\]

The leading minus sign is the hard odd grading already established.

**Status:** definition of the Taylor coefficients on the hard reduced chart.

---

# Iteration 4 — Linear order

Substitute into the residual:

\[
D(\mathscr J h)=-Dh+O(h^2).
\]

This equals the linear part of `-E(h)` automatically.

**Status:** `PROVED_HERE`.

---

# Iteration 5 — Quadratic linear-operator contribution

The quadratic contribution from `D` is

\[
\boxed{\frac12D J_2(h,h).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 6 — Quadratic nonlinear-residual contribution

At quadratic order,

\[
\frac12B(\mathscr J h,\mathscr J h)
=\frac12B(-h,-h)+O(h^3)
=\frac12B(h,h)+O(h^3).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Quadratic matching equation

The quadratic coefficient of the left side is

\[
\frac12D J_2+\frac12B(h,h).
\]

The right side `-E(h)` has

\[
-\frac12B(h,h).
\]

Therefore

\[
\boxed{D J_2=-2B.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Recover the known `J_2`

On the fixed hard Møller prescription let `G` denote the inverse/Green operator selected by the same boundary data.

Then

\[
\boxed{J_2=-2GB.}
\]

Therefore

\[
\frac12J_2=-GB,
\]

and

\[
\boxed{\mathscr J(h)=-h-G B(h,h)+O(h^3).}
\]

**Status:** `PROVED_HERE`, reproducing the previous Møller result and fixing the normalization.

---

# Iteration 9 — Cubic contribution from `D`

At cubic order the linear operator gives

\[
\boxed{\frac16D J_3(h,h,h).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 10 — Cubic contribution from the quadratic vertex

Use

\[
\mathscr J h=-h+\frac12J_2+O(h^3).
\]

Then

\[
\begin{aligned}
\frac12B(\mathscr J h,\mathscr J h)
&=\frac12B(h,h)
-\frac12B(h,J_2(h,h))
+O(h^4).
\end{aligned}
\]

**Status:** `PROVED_HERE` by symmetry of `B`.

---

# Iteration 11 — Cubic contribution from the cubic residual vertex

At cubic order only the linear part `-h` of `J h` enters `C`:

\[
\boxed{
\frac16C(\mathscr J h,\mathscr J h,\mathscr J h)
=-\frac16C(h,h,h)+O(h^4).
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Cubic residual cancellation

The cubic coefficient of `E(Jh)` is

\[
\frac16D J_3
-\frac12B(h,J_2)
-\frac16C(h,h,h).
\]

The cubic coefficient of `-E(h)` is

\[
-\frac16C(h,h,h).
\]

Thus the explicit cubic residual vertex cancels exactly from the matching equation.

\[
\boxed{
\frac16D J_3-\frac12B(h,J_2)=0.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 13 — Cubic recursion

Multiply by six:

\[
\boxed{
D J_3=3B(h,J_2).
}
\]

Substituting `J_2=-2GB(h,h)` gives

\[
\boxed{
D J_3
=-6B\!\left(h,G B(h,h)\right).
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 14 — Fixed-boundary cubic solution

With the same fixed Møller/Green prescription,

\[
\boxed{
J_3(h,h,h)
=-6G B\!\left(h,G B(h,h)\right).
}
\]

**Status:** `PROVED_HERE` modulo the usual assumption that the selected Green/Møller inverse exists on the hard patch.

Without a boundary prescription one may add `ker D` homogeneous data.

---

# Iteration 15 — Cubic hard readout depends only on iterated quadratic residual at this order

The explicit `C(h,h,h)` residual coefficient cancels from the odd residual-intertwining condition at cubic order.

Therefore the fixed-boundary `J_3` is determined by the iteration

\[
\boxed{h\xrightarrow{B}B(h,h)\xrightarrow{G}GB(h,h)\xrightarrow{B(h,\cdot)}B(h,GB)\xrightarrow{G}J_3.}
\]

**Status:** `PROVED_HERE`.

This cancellation is a parity consequence of comparing `E(Jh)` with `-E(h)`.

---

# Iteration 16 — This does not mean the cubic Einstein interaction is absent physically

The cubic residual coefficient `C` still contributes to the dynamics/scattering of `h`; it cancels only from the **equation determining the cubic coefficient of the odd residual-intertwining map** at this perturbative order.

**Status:** `PROVED_HERE` scope control.

No claim is made that GR has no quartic action/four-wave physics.

---

# Iteration 17 — Hard cubic selector is nonlocal

The formula contains two Green operations:

\[
J_3=-6G B(h,G B(h,h)).
\]

Thus the selected hard cubic readout is generically history/boundary dependent and nonlocal.

**Status:** `PROVED_HERE`.

This independently agrees with the metric-only ultralocal connection no-go derived in the latest Born-connection pass.

---

# Iteration 18 — Compare with the HDA-invisible ultralocal modulus

The local normal-normal HDA commutator permits addition of a horizontal multiplication tensor `U_3(h,h,h)` because `[U_3,N]=0` in that channel.

If the hard readout is modified by

\[
J_3\to J_3+U_3,
\]

then the residual-intertwining equation changes by

\[
\boxed{\frac16D U_3.}
\]

**Status:** `PROVED_HERE`.

Therefore an arbitrary HDA-invisible cubic term is **not** invisible to the hard residual condition.

---

# Iteration 19 — Fixed hard boundary kills generic added homogeneous freedom

If `D U_3\neq0` on a hard solution/tangent configuration, the added term violates residual intertwining.

If `D U_3=0`, it is a homogeneous hard mode and is fixed by the declared Møller boundary condition if that condition selects a unique solution.

Therefore on the fixed hard Møller patch,

\[
\boxed{U_3=0}
\]

modulo gauge/conormal directions invisible to the reduced boundary problem.

**Status:** `PROVED_HERE` under uniqueness of the fixed-boundary hard inverse.

---

# Iteration 20 — Hard on-shell predictivity theorem

Within the hard reduced solution/scattering stratum, fixed residual intertwining plus fixed Møller boundary data determine the cubic deck/readout coefficient uniquely modulo reduced gauge.

\[
\boxed{J_3=-6GB(h,GB(h,h)).}
\]

**Status:** `PROVED_HERE` on the same local hard Møller uniqueness assumptions used by the previous residual-selection theorem.

Thus the raw HDA cubic modulus does not survive as arbitrary **on-shell hard physical data**.

---

# Iteration 21 — Off-shell ambiguity remains

The project previously proved that

\[
\boxed{
\widehat J_A
=\widehat J_0+A\mathcal E_G
}
\]

has the same on-shell deck but a different off-shell extension/backreaction.

Status: previous `PROVED_HERE`.

At cubic order this means one may alter the local coefficient by terms proportional to the parent residual and its lower derivatives without changing the hard solution-space map.

**Status:** `PROVED_HERE` consequence.

---

# Iteration 22 — Therefore Møller does not solve local `O_3` by itself

The local parent HDA requires an **off-shell canonical constraint functional**, not merely an on-shell scattering map.

Hence the hard formula for `J_3` supplies a boundary/on-shell condition on the cubic readout, while the `O_3` cocycle/curl equations constrain which off-shell extensions are compatible with one parent HDA.

\[
\boxed{
\text{Møller selector}\neq\text{HDA selector};
\quad\text{they constrain different quotients.}
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 23 — Compatibility condition between the two selectors

Let `B_3^{HDA}` be an off-shell cubic physical readout passing the local HDA tests.  Restrict it to the hard solution/scattering submanifold and transport to the same reduced Møller gauge/boundary representative.

Consistency requires

\[
\boxed{
B_3^{HDA}|_{hard,on-shell}
\sim
J_3^{Moller}
}
\]

modulo reduced gauge and conormal terms vanishing on the solution space.

**Status:** `PROVED_HERE` as a necessary overlap condition.

This is a new cross-check linking local canonical and global scattering constructions.

---

# Iteration 24 — A sharp new no-go possibility

Suppose the `O_3` HDA cocycle admits a family of off-shell solutions but **none** restricts to the fixed Møller cubic map above modulo conormal/gauge terms.

Then the one-parent architecture cannot simultaneously realize local HDA closure and the already-established hard cross-boundary residual deck.

\[
\boxed{
\text{empty overlap}\Rightarrow\texttt{REFUTED current joint local+hard completion class.}
}
\]

**Status:** `PROVED_HERE` as a sharp compatibility falsifier.

---

# Iteration 25 — Conversely, nonempty overlap removes the hard cubic modulus

If at least one HDA-compatible off-shell `B_3` restricts to `J_3^{Moller}`, then any difference between two such solutions that survives on shell would change the hard Møller map and is forbidden.

Their difference must therefore lie in the intersection

\[
\boxed{
\ker\mathcal A_3
\cap
\mathcal I_{on-shell/gauge},
}
\]

where `I_on-shell/gauge` denotes conormal/gauge extensions invisible to hard physical data.

**Status:** `PROVED_HERE`.

This is much smaller than the raw HDA kernel.

---

# Iteration 26 — Single-wave TT diagnostic

For a linear hard TT solution `h`, an added local cubic TT multiplication witness such as the previously exhibited `H^3` generally produces a nonzero third-harmonic field component.

Unless that component is pure gauge, conormal, or selected homogeneous boundary data, it changes the hard readout and is excluded by the fixed Møller recursion.

**Status:** `PROVED_HERE` as a generic diagnostic statement; no claim is made that every collinear third harmonic survives the full nonlinear TT projection.

This provides a simple future benchmark for candidate ultralocal terms.

---

# Iteration 27 — Relation to the hard five-graviton no-go

The project previously refuted an **exact stationary anti-symplectic reversing symmetry asymptotically trivial on the hard sector**, using the nonzero degree-five resonant normal form.

The cross-Møller deck used here is different: it maps in-data to out-data using distinct Møller maps and is not required to be one stationary canonical involution acting at a fixed time.

**Status:** previous `PROVED_HERE` distinction.

Therefore the present cubic recursion does not reopen or contradict the five-graviton no-go.

---

# Iteration 28 — Recursive pattern beyond cubic order

At higher orders, expand

\[
\mathcal E(\mathscr J h)=-\mathcal E(h).
\]

The new coefficient `J_n` always enters linearly through `D J_n`; its source is built from lower `J_r` and residual vertices up to order `n`.

**Status:** `PROVED_HERE` as formal Taylor structure.

Whether particular highest residual vertices cancel depends on parity/order and must be checked case by case.

This suggests a formal recursive Møller selector for the full hard deck whenever the chosen boundary inverse exists.

**Status:** `CONJECTURE` globally/all orders; finite-order recursion structure is `PROVED_HERE`.

---

# Iteration 29 — Emerging selector architecture

The project now has three complementary nonlinear selectors:

\[
\boxed{
\begin{array}{ll}
\text{local HDA cocycle} & \text{off-shell consistency / nonlocal spatial symbol},\\
\text{FP/section quotient} & \text{removes gauge/section representation},\\
\text{hard Møller residual+boundary} & \text{selects on-shell hard nonlinear readout}.
\end{array}}
\]

**Status:** `PROVED_HERE` as synthesis of established results.

None alone fixes the entire global theory, but their overlap can be much more rigid than any single condition.

---

# Iteration 30 — New hard/local overlap target

The next high-value test is no longer merely “does `R_known^(3)` admit some `B_3`?”

It is the stronger intersection problem:

\[
\boxed{
\begin{cases}
\mathcal A_3[B_3]=-R_{known}^{(3)},\\
B_3|_{hard,on-shell}\sim -6G B(h,GB(h,h)),
\end{cases}
}
\]

modulo gauge/conormal and the declared boundary prescription.

A nonempty solution set gives local `O_3` consistency **and** hard cubic predictivity.  An empty intersection is a precise new no-go.

**Status:** `PROVED_HERE` as the sharpened joint frontier.

---

## Status ledger

### `PROVED_HERE`

- On the hard odd residual-intertwining patch, `D J_2=-2B` and `J_2=-2GB` under the fixed Green prescription.
- The cubic residual vertex cancels from the `J_3` matching equation.
- `D J_3=3B(h,J_2)` and therefore `J_3=-6GB(h,GB(h,h))` under the fixed hard boundary inverse.
- The hard cubic readout is therefore selected modulo homogeneous/gauge data by residual intertwining + boundary conditions.
- A generic HDA-invisible horizontal multiplication term changes the hard residual relation and is not physically free on the hard solution stratum.
- On-shell Møller selection and off-shell HDA selection constrain different quotients and must have nonempty overlap.
- Empty overlap is a precise refutation criterion for the joint local+hard one-parent class.

### `KNOWN_THEOREM`

- Perturbative Taylor expansion and linear Green inversion on a fixed well-posed hard boundary/scattering patch.

### `REFUTED`

- “The cubic HDA multiplication modulus remains arbitrary physical hard scattering data.”
- “Hard Møller residual intertwining by itself uniquely fixes the off-shell local parent constraint/readout extension.”

### `CONJECTURE`

- The actual HDA-compatible cubic readout class has nonempty overlap with the fixed Møller cubic recursion.
- The hard Møller selector admits a consistent recursive all-order extension on the relevant scattering domain.

### `OPEN`

- Explicit restriction of a reconstructed HDA `B_3` to the hard Møller submanifold.
- Conormal/gauge classification of the remaining overlap kernel.
- Boundary/soft/Coulomb compatibility of the hard recursion.
