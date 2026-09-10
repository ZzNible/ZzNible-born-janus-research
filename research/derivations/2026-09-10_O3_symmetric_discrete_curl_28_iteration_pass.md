# `O_3` symmetric discrete-curl integrability — 28-iteration pass

**Date:** 2026-09-10

## Executive result

The preceding pass reduced the cubic readout test to finite differences of one last-slot Fourier symbol.  This pass asks whether **total symmetry of a genuine third Fréchet derivative** gives a stronger, genuinely multidimensional obstruction.

It does.

Let the cubic physical readout jet be a translation-covariant symmetric trilinear map

\[
B_3(Q_1,Q_2,Q_3),
\]

with Fourier tensor symbol

\[
\mathfrak b(k_1,k_2,k_3),
\qquad
\mathfrak b\in\mathrm{Sym}^3(T_Q^*)\otimes T_{readout},
\]

under the appropriate polarization/index permutations.

The normal-normal HDA test only probes finite differences in the slot that is converted to a normal velocity.  But by repeating the same experiment with each of the three tangent slots as the normal-velocity slot, one obtains three finite-difference one-forms on the product momentum space.

For a single genuine `B_3`, these one-forms must be the partial finite differences of the **same symmetric potential symbol**. Therefore their mixed finite differences commute.

The sharp new condition is an exact discrete-curl identity.  Schematically, if

\[
\Delta_a^{(r)}\mathfrak b
:=\mathfrak b(\ldots,k_r+a,\ldots)-\mathfrak b(\ldots,k_r,\ldots),
\]

then

\[
\boxed{
\Delta_a^{(r)}\Delta_b^{(s)}\mathfrak b
=
\Delta_b^{(s)}\Delta_a^{(r)}\mathfrak b
}
\]

for every pair of slots `r,s`.

Translated into directly measurable cubic HDA residuals, this gives a **cross-slot plaquette test**.  A nonzero discrete curl cannot be repaired by any smooth symmetric configuration-only cubic readout, regardless of the ultralocal integration modulus.

This is stronger than the one-slot triangle condition because it tests whether the independently reconstructed slot potentials come from one common `S_3`-symmetric tensor.

A second result is that the one-slot additive ambiguity collapses substantially when total symmetry is imposed.  Independent constants in the three slot reconstructions are not independent physical moduli: they must be restrictions of one single totally symmetric component that is invisible to all lapse commutators.  Thus the genuine unresolved `O_3` modulus is not “one arbitrary constant per slot”, but a **common symmetric multiplication-type cubic tensor** plus gauge/boundary kernel pieces.

The local no-go ladder is now:

\[
\boxed{
\text{one-slot cocycle}
\to
\text{base-shift covariance}
\to
\text{cross-slot discrete curl}
\to
\text{Schwarz symmetry}
\to
\text{symbol-class / Diff / boundary tests}.
}
\]

---

# Iteration 1 — Three slot representations of one cubic jet

Let

\[
B_3(X_1,X_2,X_3)
\]

be the cubic physical readout jet at the reference point.

For plane waves with momenta `k_1,k_2,k_3`, define the symbol

\[
\boxed{
\mathfrak b_{123}:=
\mathfrak b(k_1,k_2,k_3)[A_1,A_2,A_3].
}
\]

A genuine third Fréchet derivative is symmetric:

\[
\boxed{
\mathfrak b(k_{\pi1},k_{\pi2},k_{\pi3})
=\mathsf P_\pi\mathfrak b(k_1,k_2,k_3)
}
\]

for every permutation `pi`, where `P_pi` permutes the tensor polarizations/indices as well as the momentum labels.

**Status:** `KNOWN_THEOREM` / Schwarz symmetry applied to the Fourier symbol.

---

# Iteration 2 — Slot-3 finite difference from the HDA commutator

When the third tangent is the physical momentum/normal-velocity slot, the preceding exact Fourier theorem gives

\[
R^{12|3}(n,m)
=
\mathfrak b(k_1,k_2,k_3+m)
-
\mathfrak b(k_1,k_2,k_3+n)
\]

up to the common tensor/source normalization.

Define

\[
\Delta_a^{(3)}\mathfrak b
:=
\mathfrak b(k_1,k_2,k_3+a)-\mathfrak b(k_1,k_2,k_3).
\]

Then

\[
\boxed{
R^{12|3}(n,m)
=
\Delta_m^{(3)}\mathfrak b
-
\Delta_n^{(3)}\mathfrak b.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 3 — Slot-2 and slot-1 experiments

Repeat the physical benchmark with the second tangent carrying the independent momentum component, and similarly for the first.

After the required tensor permutation back to the common `(1,2,3)` ordering,

\[
\boxed{
R^{13|2}(n,m)
=
\Delta_m^{(2)}\mathfrak b
-
\Delta_n^{(2)}\mathfrak b,
}
\]

\[
\boxed{
R^{23|1}(n,m)
=
\Delta_m^{(1)}\mathfrak b
-
\Delta_n^{(1)}\mathfrak b.
}
\]

**Status:** `PROVED_HERE` if the three tangent channels are evaluated with the same normalization and then permuted to one common tensor ordering.

This is the clean way to impose total symmetry: compare finite differences, not separately reconstructed potentials with arbitrary offsets.

---

# Iteration 4 — Mixed finite differences commute identically

For any function of independent momentum arguments,

\[
\Delta_a^{(r)}\Delta_b^{(s)}\mathfrak b
=
\Delta_b^{(s)}\Delta_a^{(r)}\mathfrak b
\]

because the two shifts act on different coordinates and commute.

Thus for `r!=s`,

\[
\boxed{
[\Delta_a^{(r)},\Delta_b^{(s)}]\mathfrak b=0.
}
\]

**Status:** `PROVED_HERE` algebraically.

This remains exact for finite momentum shifts; it is not a principal-symbol approximation.

---

# Iteration 5 — Define one-point slot increments

Choose a reference lapse shift `0` and define

\[
A_a^{(3)}:=R^{12|3}(0,a)
=\Delta_a^{(3)}\mathfrak b,
\]

\[
A_b^{(2)}:=R^{13|2}(0,b)
=\Delta_b^{(2)}\mathfrak b,
\]

after common tensor permutation.

Similarly define `A^(1)`.

**Status:** `PROVED_HERE`.

These are directly reconstructible from the residual if the one-slot cocycle already passes.

---

# Iteration 6 — Exact cross-slot plaquette identity

Shift the background momentum in slot 2 by `b` and recompute the slot-3 increment by `a`:

\[
A_a^{(3)}(k_2+b)-A_a^{(3)}(k_2)
=
\Delta_b^{(2)}\Delta_a^{(3)}\mathfrak b.
\]

Likewise

\[
A_b^{(2)}(k_3+a)-A_b^{(2)}(k_3)
=
\Delta_a^{(3)}\Delta_b^{(2)}\mathfrak b.
\]

By Iteration 4,

\[
\boxed{
A_a^{(3)}(k_2+b)-A_a^{(3)}(k_2)
=
A_b^{(2)}(k_3+a)-A_b^{(2)}(k_3)
}
\]

with the same common tensor ordering.

**Status:** `PROVED_HERE`.

This is the discrete plaquette/curl test.

---

# Iteration 7 — Define the discrete-curl obstruction

Define

\[
\boxed{
\mathfrak F_{23}(a,b)
:=
\Delta_b^{(2)}A_a^{(3)}
-
\Delta_a^{(3)}A_b^{(2)}.
}
\]

For every genuine common cubic potential,

\[
\boxed{\mathfrak F_{23}=0.}
\]

Similarly

\[
\boxed{\mathfrak F_{31}=0,
\qquad
\mathfrak F_{12}=0.}
\]

**Status:** `PROVED_HERE`.

A nonzero tensor component of any `F_rs` is an immediate no-go for one symmetric `B_3`.

---

# Iteration 8 — Why the ultralocal modulus cannot repair the curl

A last-slot-independent integration modulus drops out of `Delta^(3)`.  A second-slot-independent modulus drops out of `Delta^(2)`.

More generally, adding any momentum-independent multiplication tensor

\[
\mathfrak b\mapsto\mathfrak b+c(k_1,k_2,k_3)
\]

that is constant in the shifted slot does not change the corresponding slot increment.

Therefore the discrete curl is insensitive to the one-slot integration constants.

\[
\boxed{
\mathfrak F_{rs}\neq0
\quad\text{cannot be repaired by the HDA-invisible one-slot moduli.}
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Stronger statement after all three slots are included

Suppose all three slot increments vanish:

\[
\Delta^{(1)}\mathfrak b
=\Delta^{(2)}\mathfrak b
=\Delta^{(3)}\mathfrak b=0
\]

on a connected momentum domain.

Then `b` is independent of all three momenta on that domain.

Therefore the common HDA-invisible component after all slot tests is a multiplication-type tensor depending only on local background fields/polarizations, not on the hard momenta.

**Status:** `PROVED_HERE`.

This sharply reduces the apparent kernel.

---

# Iteration 10 — Common symmetric ultralocal modulus

Total symmetry now forces the remaining multiplication tensor to obey

\[
\boxed{c(A_1,A_2,A_3)=c(A_{\pi1},A_{\pi2},A_{\pi3})}
\]

for all permutations.

Thus the true unresolved HDA-invisible cubic modulus is one common element of

\[
\boxed{
\mathrm{Sym}^3(T_Q^*)\otimes T_{readout}
}
\]

at each spatial point/background, modulo gauge/boundary-null pieces.

**Status:** `PROVED_HERE`.

It is not three unrelated slot constants.

---

# Iteration 11 — One-slot triangle does not imply cross-slot consistency

It is possible algebraically to have three functions

\[
b^{12|3},
\quad b^{13|2},
\quad b^{23|1}
\]

such that each separately reproduces its one-slot residual and satisfies its own triangle identity, while no single common symmetric `b(k_1,k_2,k_3)` exists.

The obstruction is exactly a nonzero mixed discrete curl / slot mismatch.

**Status:** `PROVED_HERE` by elementary compatibility logic.

Hence the new plaquette test is genuinely stronger than the preceding pass.

---

# Iteration 12 — Infinitesimal mixed-curl limit

For small shifts `a,b`,

\[
A_a^{(3)}
=a_i\partial_{k_3^i}\mathfrak b+O(a^2),
\]

\[
A_b^{(2)}
=b_j\partial_{k_2^j}\mathfrak b+O(b^2).
\]

The discrete curl becomes

\[
\mathfrak F_{23}(a,b)
=a_i b_j
\left(
\partial_{k_2^j}\partial_{k_3^i}
-
\partial_{k_3^i}\partial_{k_2^j}
\right)\mathfrak b
+O(a^2b,ab^2).
\]

Thus the infinitesimal condition is simply equality of mixed momentum derivatives.

**Status:** `PROVED_HERE`.

---

# Iteration 13 — Tensor-valued nature of the curl test

The descriptor-blind KG polarization family spans the symmetric spatial source covectors while keeping the standard matter-dressed FP descriptor inputs fixed.

Therefore `F_rs=0` must hold before contraction with a special source direction: every source-visible tensor component can be isolated.

**Status:** previous/current `PROVED_HERE`.

This prevents an accidental scalar contraction from hiding a genuine cross-slot obstruction.

---

# Iteration 14 — Output momentum bookkeeping

Each residual pair `(n,m)` carries its own total Fourier output momentum.  The discrete-curl identities compare **stripped kernel coefficients**, after factoring out the corresponding momentum-conserving exponential/delta distribution.

One must not add raw spacetime plane waves with different output momenta as if they belonged to the same Fourier coefficient.

**Status:** `PROVED_HERE` as a bookkeeping correction/clarification.

The one-slot triangle and cross-slot plaquette tests are identities among the stripped translation-covariant kernels evaluated at different momentum labels, not sums of physically coincident Fourier modes.

---

# Iteration 15 — Fixed-total-output representation

If desired, rewrite the test at fixed total output momentum `K` by eliminating one lapse momentum.  For the slot-3 channel,

\[
K=k_1+k_2+k_3+n+m.
\]

Set

\[
m=K-k_1-k_2-k_3-n.
\]

Then the residual becomes a one-variable antisymmetric finite difference along the fixed-output slice.

**Status:** `PROVED_HERE`.

This provides an implementation route that never compares different output Fourier bins.

---

# Iteration 16 — Fixed-output cocycle has the same content

Substituting the fixed-output relation into

\[
R(n,m;k_3)=b(k_3+m)-b(k_3+n)
\]

still reconstructs differences of the same potential symbol at two nodes constrained by the fixed total momentum.

Thus the algebraic exactness criterion is unchanged; only the parameterization of the data differs.

**Status:** `PROVED_HERE`.

---

# Iteration 17 — Exchange symmetry of the two configuration slots

Before the full three-slot comparison, the slot-3 potential must already satisfy

\[
\boxed{
\mathfrak b(k_1,k_2,k_3)
=\mathsf P_{12}\mathfrak b(k_2,k_1,k_3).
}
\]

Therefore the residual increments obey the same exchange relation:

\[
\boxed{
A_a^{(3)}(k_1,k_2;k_3)
=\mathsf P_{12}A_a^{(3)}(k_2,k_1;k_3).
}
\]

**Status:** `PROVED_HERE`.

This is a cheaper symmetry test than the full cross-slot curl and should be checked first.

---

# Iteration 18 — Polarization-linearity test

Because `B_3` is trilinear, the stripped residual increment must be bilinear in the two configuration polarizations and linear in the normal-velocity polarization.

Thus for example

\[
A^{(3)}(A_1+A_1',A_2,V)
=A^{(3)}(A_1,A_2,V)+A^{(3)}(A_1',A_2,V).
\]

**Status:** `PROVED_HERE`.

Failure of polarization linearity signals contamination from lower-order nonlinear benchmark normalization, not an admissible cubic jet.

---

# Iteration 19 — Gauge-control slot identity

If `A_1` is replaced by a pure parent gauge polarization, exact equivariance fixes the corresponding third derivative in terms of lower jets and the target Lie action.

After the full FP/Noether companion terms are subtracted, the horizontal source-visible residual increment must vanish.

\[
\boxed{A_a^{(3)}(R\xi,A_2,V)_{horizontal}=0.}
\]

**Status:** `PROVED_HERE` as a Ward-control condition.

This must be tested before interpreting any discrete curl as a physical obstruction.

---

# Iteration 20 — Diff-equivariant symbol compatibility

For physical transverse/horizontal inputs, a common parent spatial rotation/translation acts simultaneously on momenta and tensor indices.

A valid cubic symbol is an intertwiner under this diagonal Euclidean little-group action at the flat reference point.

**Status:** `KNOWN_THEOREM` for translation/rotation covariance of a natural tensor operator, applied to the flat local symbol.

Thus the reconstructed potential cannot contain arbitrary fixed tensors not built from the available momenta, background metric/orientation structure and declared gauge-section data.

---

# Iteration 21 — Rotation-covariant decomposition reduces the unknown symbol

At flat background the tensor symbol can be expanded in a finite basis of tensors built from

\[
\delta_{ij},\quad
k_{1i},k_{2i},k_{3i}
\]

(and `epsilon_ijk` only if the chosen parity/orientation structure permits it), with scalar coefficient functions of rotational invariants.

**Status:** `KNOWN_THEOREM` / standard isotropic tensor decomposition.

Therefore the discrete-curl test can be projected onto finitely many tensor structures instead of treating every component independently.

**Status:** `PROVED_HERE` as a computational reduction.

---

# Iteration 22 — Parity under the deck does not alter total trilinear symmetry

The relative readout is odd under the folded deck.  Its third derivative on three odd configuration directions is allowed and transforms with the expected odd character.

This grading does not replace Schwarz symmetry: the cubic tensor must satisfy both the deck selection rule and total permutation symmetry.

**Status:** `PROVED_HERE`.

---

# Iteration 23 — Strong no-go criterion from one nonzero plaquette

Suppose all pure-gauge controls pass and the lower exact blocks have been subtracted. If for one horizontal source-rich polarization and one finite momentum plaquette

\[
\boxed{\mathfrak F_{rs}(a,b)\neq0,}
\]

then no single smooth symmetric translation-covariant configuration-only `B_3` can reproduce the residual on that patch.

No choice of ultralocal cubic modulus changes this conclusion.

**Status:** `PROVED_HERE`.

This is a precise local Layer-II no-go witness.

---

# Iteration 24 — PASS reconstruction if all discrete curls vanish

If the one-slot cocycles pass and all mixed discrete curls vanish on a simply connected sampled product-momentum patch, one may reconstruct a common potential by path-independent finite-difference integration from one basepoint.

**Status:** `PROVED_HERE` algebraically on the discrete/sampled patch.

Smooth continuation to a pseudodifferential symbol is an additional analytic requirement, not part of the discrete theorem.

---

# Iteration 25 — Path independence theorem

Choose a basepoint `(k_1^0,k_2^0,k_3^0)` and integrate slot increments along any lattice/path to `(k_1,k_2,k_3)`.

Vanishing plaquette curls imply that exchanging neighboring step order does not change the accumulated value.  On a simply connected lattice, any two paths are related by such plaquette exchanges.

Therefore the reconstructed symbol is path independent up to one global multiplication-type tensor at the basepoint.

**Status:** `PROVED_HERE`.

---

# Iteration 26 — Continuous analogue

In the smooth limit, the three slot increment fields define a tensor-valued one-form on product momentum space,

\[
\mathcal A
=\mathcal A^{(1)}\cdot dk_1
+\mathcal A^{(2)}\cdot dk_2
+\mathcal A^{(3)}\cdot dk_3.
\]

The mixed-curl conditions state

\[
\boxed{d\mathcal A=0.}
\]

On a simply connected local cone, Poincare's lemma gives

\[
\boxed{\mathcal A=d\mathfrak b.}
\]

**Status:** `KNOWN_THEOREM` + `PROVED_HERE` identification.

This is the continuous cohomological form of the cubic readout reconstruction problem.

---

# Iteration 27 — What the HDA can and cannot select

If the reconstruction succeeds, HDA determines the momentum-dependent/non-ultralocal part of the cubic symbol up to a common symmetric multiplication tensor and gauge/boundary-null pieces.

It cannot determine that final local modulus because every slot commutator kills it.

Thus

\[
\boxed{
O_3\text{ HDA is a selector of the derivative/pseudodifferential cubic structure, not of the full cubic readout.}
}
\]

**Status:** `PROVED_HERE`.

A separate physical benchmark is required for the remaining local modulus.

---

# Iteration 28 — Updated computational protocol

For the explicit `R_known^(3)` calculation, the cheapest decisive sequence is now:

1. verify pure-gauge Ward controls;
2. verify one-slot antisymmetry and finite triangle identities;
3. verify base-shift covariance;
4. verify `1<->2` exchange symmetry;
5. evaluate cross-slot plaquette curls `F_12,F_23,F_31`;
6. if all vanish, reconstruct the common potential by path-independent finite differences;
7. impose rotational/Diff symbol class and asymptotic order;
8. only then choose the common ultralocal modulus using an independent benchmark.

**Status:** `PROVED_HERE` as the sharpened falsification/reconstruction protocol.

---

## Status ledger

### `PROVED_HERE`

- The three normal-velocity slot experiments are finite differences of one common cubic symbol if a genuine symmetric `B_3` exists.
- Mixed finite differences commute exactly, giving cross-slot discrete-curl/plaquette identities.
- A nonzero cross-slot discrete curl is a no-go that cannot be repaired by one-slot ultralocal integration constants.
- When all three slot finite differences vanish, the common residual HDA-invisible symbol is momentum-independent on the connected tested domain.
- Total symmetry reduces the remaining modulus to one common symmetric multiplication-type cubic tensor, modulo gauge/boundary null pieces.
- Vanishing plaquette curls yield path-independent reconstruction on a simply connected sampled momentum lattice.
- In the smooth limit the reconstruction problem is a closed/exact tensor-valued one-form problem on product momentum space.
- Raw Fourier modes with different output momenta must not be added; all cocycle tests are on stripped translation-covariant kernel coefficients.

### `KNOWN_THEOREM`

- Schwarz symmetry of a genuine third Fréchet derivative.
- Commutativity of finite shifts in independent variables.
- Poincare lemma on a simply connected local momentum patch.
- Rotation-covariant tensor-symbol decomposition at flat background.

### `REFUTED`

- “Passing each one-slot triangle test is sufficient for existence of one symmetric cubic readout.”
- “The three slot integration constants are independent physical cubic moduli.”
- “A nonzero cross-slot curl can be removed by the HDA-invisible ultralocal modulus.”

### `CONJECTURE`

- The actual source-visible `R_known^(3)` passes the mixed discrete-curl tests after complete lower-block subtraction.
- The resulting common potential extends to a smooth order-zero pseudodifferential symbol in the allowed readout class.

### `OPEN`

- Explicit evaluation of the stripped `R_known^(3)` kernel from `C_1,C_2`.
- Cross-slot curl values for a concrete nonparallel source-rich benchmark.
- Selection of the remaining common ultralocal cubic modulus.
- Boundary/zero-mode extension.
