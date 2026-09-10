# `O_3` exact Fourier cocycle + section-witness elimination — 30-iteration pass

**Date:** 2026-09-10

## Executive result

This pass continues the corrected `Q_1Q_2P_3` cubic-readout test and makes two substantial advances.

First, the source-foliation term that had been left as a possible independent cubic obstruction is **not independent in the already-constructed nonlinear York–CMC section family**.  The project previously proved exact local section equivalence for compact-support changes of the source time label on a regular patch.  Therefore, for the canonical geometric section family already adopted,

\[
\boxed{\mathcal X_{section}^{(3)}=0}
\]

and in fact `P_H delta_tau E_sigma=0` to all orders **as a statement about the geometric family of gauge sections**.  What remains open is only whether the final coefficient-complete local 4D multiplier/Legendre representative realizes exactly that geometric section family off shell.

Second, the cubic lapse-commutator criterion admits an **exact finite-Fourier form**, stronger than the infinitesimal principal-symbol statement.  For plane-wave tangents

\[
Q_1=A_1e^{iq_1\cdot x},\qquad
Q_2=A_2e^{iq_2\cdot x},\qquad
V=\mathbb GP_3=V_3e^{ik\cdot x},
\]

and lapse waves

\[
N=e^{in\cdot x},\qquad M=e^{im\cdot x},
\]

let the translation-covariant cubic readout symbol be

\[
B_3(Q_1,Q_2,V)
=\mathfrak b(q_1,q_2;k)[A_1,A_2,V_3]
 e^{i(q_1+q_2+k)\cdot x}.
\]

Then the source-visible cubic contribution is **exactly**

\[
\boxed{
\mathcal R_{B_3}(n,m;k)
=\mathfrak b(q_1,q_2;k+m)-\mathfrak b(q_1,q_2;k+n)
}
\]

(up to the common tensor/source/normalization factors and the required tangent-slot symmetrization).

Therefore the actual known residual can be repaired by a configuration-only cubic readout only if, after the already-proved intrinsic/vertical/compatibility/section subtractions, its Fourier kernel is a **pairwise difference of one potential symbol**.

This gives an exact no-go test that does not require solving for `B_3` first:

\[
\boxed{
R(n,m;k)+R(m,\ell;k)+R(\ell,n;k)=0
}
\]

for every triple of lapse momenta on the tested orbit.

This is a finite-difference cocycle identity.  If it fails for one source-rich compact-support/nonzero-mode polarization, the present configuration-only one-parent class is `REFUTED` at `O_3`.

If it passes on a connected momentum domain, the non-ultralocal symbol can be reconstructed by choosing one reference lapse momentum `n_0`:

\[
\boxed{
\mathfrak b(k+n)-\mathfrak b(k+n_0)
=R(n_0,n;k).
}
\]

The undetermined additive term is exactly the previously discovered ultralocal/HDA-invisible modulus.

In the infinitesimal-lapse limit, if

\[
R(0,m;k)=m_a\,\mathcal B^a(k)+O(m^2),
\]

then

\[
\boxed{\mathcal B^a(k)=\partial_{k_a}\mathfrak b(k).}
\]

Hence a second cheap falsifier is the momentum-space curl condition

\[
\boxed{
\partial_{k_a}\mathcal B_b-
\partial_{k_b}\mathcal B_a=0.
}
\]

For an order-zero homogeneous cubic symbol, Euler homogeneity further gives

\[
\boxed{k_a\mathcal B^a=0,}
\]

so its leading repair vector must be tangent to the momentum sphere.

Finally, total symmetry of the genuine third Fréchet derivative imposes a **cross-slot reconstruction test**: potentials reconstructed independently from the `(Q_1,Q_2|P_3)`, `(Q_1,Q_3|P_2)` and `(Q_2,Q_3|P_1)` channels must be compatible, up to the same HDA-invisible multiplication moduli, with one `S_3`-symmetric trilinear tensor symbol.

Thus the immediate local P0 is now a finite set of sharp algebraic/symbol tests on the known residual, not a blind construction of `C_3`.

---

# Iteration 1 — Reconcile the section term with the nonlinear York–CMC theorem

The previous cubic note retained

\[
\mathcal X_{section}^{(3)}
:=P_H\delta_\tau\mathscr E|_{O_3}
\]

as an independent unknown.

But the earlier nonlinear York–CMC source-localizer pass proved that the geometric section functions are natural under common source Diff:

\[
\chi_A[f^*g_+,f^*g_-;f^*\tau]
=f^*\chi_A[g_+,g_-;\tau].
\]

For two regular compact-support section labels related by `tau'=f^*tau`, co-transport of the embedding/readouts gives

\[
\boxed{P_H\delta_\tau\mathscr E_\sigma=0.}
\]

Status: previous `PROVED_HERE` for the geometric section family.

Therefore

\[
\boxed{\mathcal X_{section}^{(3)}=0}
\]

in that canonical section family.

**Status:** `PROVED_HERE` by scope reconciliation with the earlier nonlinear theorem.

---

# Iteration 2 — Important remaining scope caveat

The previous theorem concerns the **geometric family of sections**.  It does not by itself prove that every proposed coefficient-complete local 4D multiplier action has exactly the same Legendre–Dirac reduction off shell.

Thus distinguish:

\[
\boxed{
\mathcal X_{section,geom}^{(3)}=0
}
\]

from

\[
\boxed{
\mathcal X_{section,4D-local}^{(3)}\stackrel{?}=0.
}
\]

The former is `PROVED_HERE`; the latter remains part of the full 4D-representative `CONJECTURE`.

For the present **canonical O3 obstruction calculation**, the geometric section family is the declared completion class, so no extra `X_section` term should be left in the residual.

**Status:** `PROVED_HERE` as scope control.

---

# Iteration 3 — Reduced cubic equation after section elimination

The source-visible cubic equation sharpens from

\[
\mathcal A_3[B_3]+\mathcal X_{section}^{(3)}=-R_{known}^{(3)}
\]

to

\[
\boxed{
\mathcal A_3[B_3]=-R_{known}^{(3)}
}
\]

in the canonical geometric section class.

All other previously removed blocks remain removed:

- intrinsic own-sheet KG by exact matter HDA;
- fixed-descriptor cross-sheet brackets by canonical independence/configuration-only readouts;
- compatibility by exact auxiliary elimination;
- embedding by Maurer–Cartan;
- pure FP/clock momentum jets by exact equivariance/Noether.

**Status:** `PROVED_HERE` in the declared local class.

---

# Iteration 4 — Plane-wave setup

Choose nonzero-mode physical tangents

\[
Q_1=A_1e^{iq_1\cdot x},
\qquad
Q_2=A_2e^{iq_2\cdot x},
\]

and a physical normal-velocity tangent

\[
V:=\mathbb GP_3=V_3e^{ik\cdot x}.
\]

Choose lapse waves

\[
N=e^{in\cdot x},
\qquad
M=e^{im\cdot x}.
\]

Work away from the unresolved total-zero/boundary corner so all elliptic symbols are defined by the fixed prescription.

**Status:** definition of the benchmark.

---

# Iteration 5 — Translation-covariant cubic symbol

For the source-visible part of a translation-covariant trilinear cubic readout, define

\[
\boxed{
B_3(Q_1,Q_2,V)
=\mathfrak b(q_1,q_2;k)[A_1,A_2,V_3]
 e^{i(q_1+q_2+k)\cdot x}.
}
\]

The object `mathfrak b` is tensor-valued and linear in each polarization; indices are suppressed only to expose the momentum structure.

Total symmetry of `B_3` will be imposed later.

**Status:** definition.

---

# Iteration 6 — Exact action of lapse multiplication before `L`

Define

\[
L_{Q_1,Q_2}(V):=B_3(Q_1,Q_2,V).
\]

Then

\[
MV=e^{im\cdot x}V_3e^{ik\cdot x}
=V_3e^{i(k+m)\cdot x}.
\]

Therefore

\[
\boxed{
L_{Q_1,Q_2}(MV)
=\mathfrak b(q_1,q_2;k+m)[A_1,A_2,V_3]
 e^{i(q_1+q_2+k+m)\cdot x}.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 7 — Exact commutator with one lapse wave

Multiplying the unshifted output by `M` gives

\[
ML_{Q_1,Q_2}(V)
=\mathfrak b(q_1,q_2;k)[A_1,A_2,V_3]
 e^{i(q_1+q_2+k+m)\cdot x}.
\]

Hence

\[
\boxed{
[L_{Q_1,Q_2},M]V
=\left[
\mathfrak b(q_1,q_2;k+m)
-\mathfrak b(q_1,q_2;k)
\right]
[A_1,A_2,V_3]
 e^{i(q_1+q_2+k+m)\cdot x}.
}
\]

This is exact for the plane-wave coefficient; no small-`m` expansion has been used.

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Exact antisymmetrized two-lapse kernel

Now multiply the first commutator by `N`, and subtract the term with `N` and `M` exchanged.  Both outputs have total momentum

\[
q_1+q_2+k+n+m.
\]

The unshifted `b(k)` terms cancel.  Therefore

\[
\boxed{
\mathcal R_{B_3}(n,m;k)
=\mathfrak b(q_1,q_2;k+m)
-\mathfrak b(q_1,q_2;k+n).
}
\]

**Status:** `PROVED_HERE`.

This is the exact Fourier version of the lapse-commutator theorem.

---

# Iteration 9 — Antisymmetry is automatic

The exact kernel satisfies

\[
\boxed{
\mathcal R_{B_3}(m,n;k)
=-\mathcal R_{B_3}(n,m;k)
}
\]

and

\[
\boxed{
\mathcal R_{B_3}(n,n;k)=0.
}
\]

**Status:** `PROVED_HERE`.

These are necessary but not sufficient conditions for an arbitrary residual to come from one cubic symbol.

---

# Iteration 10 — Finite triangle/cocycle identity

Take any third lapse momentum `ell`. Then

\[
\begin{aligned}
&\mathcal R(n,m;k)
+\mathcal R(m,\ell;k)
+\mathcal R(\ell,n;k)\\
&=[b(k+m)-b(k+n)]
+[b(k+\ell)-b(k+m)]
+[b(k+n)-b(k+\ell)]\\
&=0.
\end{aligned}
\]

Thus every repairable residual obeys

\[
\boxed{
\mathcal R(n,m;k)
+\mathcal R(m,\ell;k)
+\mathcal R(\ell,n;k)=0.
}
\]

**Status:** `PROVED_HERE`.

This is stronger than ordinary antisymmetry.

---

# Iteration 11 — Interpretation as exactness on a pair groupoid

For fixed `q_1,q_2,k`, define the one-point potential

\[
b_n:=\mathfrak b(q_1,q_2;k+n).
\]

Then

\[
\boxed{R(n,m)=b_m-b_n.}
\]

Thus `R` is an exact 1-coboundary on the pair groupoid of lapse momenta.  The triangle identity is precisely the corresponding closedness condition.

**Status:** `PROVED_HERE` as algebraic reformulation.

No physical groupoid claim beyond this momentum-label complex is intended.

---

# Iteration 12 — Triangle identity is sufficient on a connected tested set

Assume an antisymmetric tensor-valued residual `R(n,m;k)` obeys the triangle identity for all `n,m,ell` in one connected tested momentum set.

Choose a reference momentum `n_0` and define

\[
\boxed{
b_n:=c+R(n_0,n;k),}
\]

where `c` is arbitrary.

Using the triangle identity with `(n_0,n,m)` gives

\[
R(n,m;k)=R(n_0,m;k)-R(n_0,n;k)=b_m-b_n.
\]

Therefore the triangle condition is **necessary and sufficient** for existence of a potential `b_n` on that fixed orbit.

**Status:** `PROVED_HERE`.

Tensor symmetry and smooth pseudodifferential representability are additional conditions treated below.

---

# Iteration 13 — The arbitrary constant is the ultralocal modulus

The reconstruction in Iteration 12 determines `b_n` only up to

\[
b_n\mapsto b_n+c
\]

independent of the shifted last-slot momentum.

Such a term commutes with lapse multiplication and was previously identified as the ultralocal/HDA-invisible part of the cubic readout.

Therefore

\[
\boxed{
\text{finite-difference integration constant}
=\text{the cubic ultralocal modulus.}
}
\]

**Status:** `PROVED_HERE`.

This gives a cohomological interpretation of the kernel found in the previous pass.

---

# Iteration 14 — Exact reconstruction formula

Returning to the original symbol notation, if the cocycle test passes then

\[
\boxed{
\mathfrak b(q_1,q_2;k+n)
=\mathfrak b(q_1,q_2;k+n_0)
+R(n_0,n;k).
}
\]

Thus one does not need an elliptic inversion to reconstruct the last-slot momentum dependence: it is obtained directly by integrating the finite differences supplied by the residual.

**Status:** `PROVED_HERE` on the connected tested momentum orbit.

---

# Iteration 15 — Base-momentum covariance test

The same symbol point may be represented after a common translation of the base momentum and lapse labels. From

\[
R(n,m;k)=b(k+m)-b(k+n)
\]

one gets exactly

\[
\boxed{
R(n+r,m+r;k)=R(n,m;k+r).
}
\]

**Status:** `PROVED_HERE`.

This is an independent consistency check when the benchmark samples several physical momentum `k` values as well as lapse momenta.

Failure means the residual cannot be represented by one translation-covariant last-slot symbol, even if isolated triangle tests at fixed `k` happened to pass.

---

# Iteration 16 — Infinitesimal limit

Set `n=0` and expand for small `m`:

\[
R(0,m;k)
=b(k+m)-b(k)
=m_a\partial_{k_a}b(k)+O(m^2).
\]

Define

\[
\boxed{\mathcal B_a(k):=
\partial_{m_a}R(0,m;k)|_{m=0}.}
\]

Then

\[
\boxed{\mathcal B_a=\partial_{k_a}b.}
\]

**Status:** `PROVED_HERE`.

This recovers the previous pseudodifferential principal-symbol formula as the infinitesimal shadow of the exact finite-difference theorem.

---

# Iteration 17 — Momentum-space curl falsifier

Since mixed derivatives commute for a smooth symbol,

\[
\partial_{k_a}\partial_{k_b}b
=\partial_{k_b}\partial_{k_a}b.
\]

Therefore the vector/tensor coefficient reconstructed from the infinitesimal lapse response must satisfy

\[
\boxed{
\partial_{k_a}\mathcal B_b
-\partial_{k_b}\mathcal B_a=0.
}
\]

**Status:** `PROVED_HERE`.

This is a cheap local-symbol no-go test: a nonzero momentum-space curl rules out any smooth scalar potential symbol `b` in the last slot.

---

# Iteration 18 — Order-zero radial transversality

If the leading cubic pseudodifferential symbol is homogeneous of degree zero in the last-slot high-frequency momentum,

\[
b(\lambda k)=b(k),
\]

Euler's theorem gives

\[
k_a\partial_{k_a}b=0.
\]

Thus

\[
\boxed{k_a\mathcal B^a=0.}
\]

**Status:** `KNOWN_THEOREM` (Euler homogeneity) + current `PROVED_HERE` application.

So an order-zero cubic readout can only generate a leading commutator vector tangent to the momentum sphere.

---

# Iteration 19 — Symbol-order discriminator

More generally, if

\[
b(\lambda k)\sim\lambda^s b_s(k)
\]

at leading order, then

\[
k_a\mathcal B^a=s\,b_s.
\]

The commutator has symbol order `s-1`.

Therefore the measured order and radial contraction of the residual determine the possible order `s` of a repairing cubic operator before solving for it.

**Status:** `PROVED_HERE` from standard symbol calculus.

---

# Iteration 20 — Exact boundedness test for order-zero symbols

For a classical order-zero symbol that remains bounded on the tested high-frequency cone,

\[
|b(k)|\le C,
\]

the exact finite difference obeys

\[
\boxed{|R(n,m;k)|\le2C}
\]

uniformly in the lapse shifts as long as all shifted momenta remain in the same symbol patch.

**Status:** `PROVED_HERE`.

Thus an isolated source-visible residual that grows without bound in the lapse-wave momentum cannot be repaired **solely** by a bounded order-zero cubic symbol in that patch.  Lower-order/descriptor pieces must first be subtracted before using this test.

---

# Iteration 21 — Total symmetry of a genuine `B_3`

A genuine third Fréchet derivative of a smooth metric readout is totally symmetric in its three tangent arguments.

For translation-invariant plane waves this means, including the appropriate tensor-slot permutations,

\[
\boxed{
\mathfrak b(q_1,q_2;k)
=\mathfrak b(q_2,q_1;k)
=\mathfrak b(q_1,k;q_2)
=\cdots
}
\]

where the notation indicates which momentum/polarization occupies which tangent slot.

**Status:** `KNOWN_THEOREM` / Schwarz symmetry, applied here.

The exact finite-difference reconstruction must therefore be compatible across all three choices of the momentum/normal-velocity slot.

---

# Iteration 22 — Three independent slot reconstructions

From the polarized residual one may reconstruct, separately,

\[
b^{12|3}(q_1,q_2;k_3),
\]

\[
b^{13|2}(q_1,q_3;k_2),
\]

and

\[
b^{23|1}(q_2,q_3;k_1).
\]

Each is determined by its own lapse finite differences only up to an additive last-slot-independent modulus.

**Status:** `PROVED_HERE`.

A valid cubic readout exists only if those three reconstructed potentials can be completed by such moduli to one totally symmetric trilinear tensor.

---

# Iteration 23 — Cross-slot obstruction

Define the pairwise mismatch after reconstructing the non-ultralocal parts,

\[
\Delta_{12|3\leftrightarrow13|2}
:=b^{12|3}-\mathsf P_{23}b^{13|2},
\]

where `P_23` denotes the required polarization/index permutation.

If `Delta` depends nontrivially on the slot momentum that an allowed ultralocal modulus is independent of, it cannot be removed by the integration constants.

Therefore

\[
\boxed{
\text{momentum-dependent cross-slot mismatch}
\Rightarrow
\text{no symmetric }B_3.
}
\]

**Status:** `PROVED_HERE` as a necessary symmetry/integrability condition.

This is a stronger falsifier than testing one `Q_1Q_2P_3` channel alone.

---

# Iteration 24 — Source polarization makes these tensor tests physical

The descriptor-blind KG family previously proved that, at fixed FP descriptor inputs,

\[
j_i=0,
\qquad
\rho+S=-2V(\phi)
\]

can be held fixed while the spatial stress covector spans `Sym^2` through variation of `v_i=partial_i phi`.

Therefore the triangle, curl, radial and cross-slot tests can be applied to the **tensor kernel itself**, not merely to one contracted scalar projection.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 25 — Pure-gauge slot must not be used as an independent physical datum

If one tangent slot is a parent pure-gauge direction, exact equivariance fixes the corresponding higher jet by differentiated Lie transport and lower readout jets.

Thus such a slot is not an independent component of the physical cubic tensor.

The decisive benchmark should therefore use horizontal physical `Q_1,Q_2,P_3` after the full FP projection; gauge directions are reserved as Ward-identity controls.

**Status:** `PROVED_HERE` from exact equivariance.

---

# Iteration 26 — Ward-identity control channel

For a gauge tangent `R xi`, the full cubic source response obtained by differentiating

\[
D\mathscr E[R\xi]=K(\xi)
\]

twice must be exactly the corresponding differentiated target Lie action plus vertical companions.

Contracting with conserved matter stress makes the complete gauge contribution Noether-trivial.

Therefore a numerical/symbol implementation of the `O_3` residual should first verify that every pure-gauge slot gives zero horizontal source-visible remainder.

**Status:** `PROVED_HERE` as a mandatory control test.

A failure here diagnoses incomplete FP/Noether bookkeeping, not a physical Born–Janus no-go.

---

# Iteration 27 — Exact finite-difference test is stronger than principal-symbol curl

The curl condition only tests the infinitesimal-lapse derivative of the residual.  A residual can satisfy zero curl at one point yet fail to be a finite difference of one global symbol on a larger momentum patch.

The triangle identity tests the exact finite differences directly.

Therefore the correct order of testing is:

1. exact antisymmetry/triangle/base-shift identities;
2. cross-slot symmetry;
3. only then local curl/homogeneity for symbol class and order.

**Status:** `PROVED_HERE` as logical ordering.

---

# Iteration 28 — Necessary-and-sufficient statement on one slot orbit

Fix physical `q_1,q_2,k` and the tensor polarizations.  On a connected set of lapse momenta, there exists a tensor-valued potential `b(k+n)` satisfying

\[
R(n,m;k)=b(k+m)-b(k+n)
\]

**if and only if** `R` is antisymmetric and obeys the triangle identity.

**Status:** `PROVED_HERE`.

This is an exact algebraic theorem for the one-slot momentum orbit.  It does not yet guarantee pseudodifferential smoothness, total `S_3` symmetry, Diff equivariance, or the correct boundary behavior.

---

# Iteration 29 — Sharpened no-go ladder

The `O_3` test can now fail at four increasingly strong levels:

1. **pair-groupoid cocycle failure:** triangle identity fails;
2. **translation/base consistency failure:** common-shift identity fails;
3. **cross-slot/Schwarz failure:** reconstructed slot potentials cannot form one symmetric `B_3`;
4. **symbol-class failure:** required potential violates the allowed pseudodifferential order, regularity, gauge or boundary class.

Any one failure is sufficient to refute the current cubic configuration-only completion class on the tested patch.

**Status:** `PROVED_HERE` as exhaustive hierarchy for the isolated source-visible cubic operator.

---

# Iteration 30 — New immediate computational target

The next explicit calculation no longer needs to guess `B_3`.

Compute the known source-visible polarized kernel

\[
\boxed{
R_{known}^{vis}(q_1,q_2,k;n,m)
}
\]

from

\[
S_3=-[C_1,C_2]_{def}
\]

after the already-proved subtractions, using three or more independent lapse wavevectors.

Before any reconstruction, evaluate

\[
\boxed{
\mathfrak C(n,m,\ell;k)
:=R(n,m;k)+R(m,\ell;k)+R(\ell,n;k).
}
\]

If

\[
\mathfrak C\neq0
\]

for one horizontal source-rich tensor polarization, the configuration-only one-parent completion is `REFUTED` at `O_3`.

If

\[
\mathfrak C=0
\]

through the independent tensor channels, reconstruct `b` by finite differences and then perform the cross-slot and symbol-class tests.

**Status:** `PROVED_HERE` as the new sharp computational protocol.

---

## Status ledger for this pass

### `PROVED_HERE`

1. In the already-constructed nonlinear geometric York–CMC section family, compact-support regular section changes are purely parent-gauge, so `X_section^(3)=0` in the canonical `O_3` problem.
2. The exact plane-wave cubic readout contribution is `R(n,m;k)=b(k+m)-b(k+n)`.
3. Every repairable one-slot residual obeys the finite triangle/cocycle identity.
4. Antisymmetry + triangle are sufficient to reconstruct a one-slot potential on a connected tested momentum set.
5. The reconstruction constant is exactly the HDA-invisible ultralocal modulus.
6. The base-shift identity `R(n+r,m+r;k)=R(n,m;k+r)` is necessary for one translation-covariant symbol.
7. The infinitesimal lapse coefficient is a momentum gradient; its momentum-space curl must vanish.
8. For order-zero homogeneous symbols the leading gradient is radial-transverse, `k_a B^a=0`.
9. Total symmetry of `B_3` produces an independent cross-slot reconstruction condition.
10. Descriptor-blind KG polarization makes the tests tensor-valued and source-complete.
11. Pure-gauge slots are Ward-identity controls rather than independent physical probes.

### `KNOWN_THEOREM`

1. Schwarz symmetry of smooth third Fréchet derivatives.
2. Euler homogeneity theorem.
3. Standard pseudodifferential symbol-order reduction under commutator with multiplication.

### `REFUTED`

1. “The cubic source-foliation witness remains an independent unknown inside the already-proved geometric York–CMC section family.”  It vanishes there; only exact realization by the final 4D multiplier action remains open.
2. “One must solve directly for `B_3` before obtaining a sharp `O_3` falsifier.”  The exact finite triangle test is prior and decisive.
3. “Zero infinitesimal momentum-space curl is by itself sufficient for a valid cubic readout.”  Finite cocycle, cross-slot and symbol-class tests remain.

### `CONJECTURE`

1. The actual `R_known^(3)` passes the finite triangle and cross-slot tests on the regular source-rich nonzero-mode patch.
2. The reconstructed symbol belongs to the same allowed elliptic/pseudodifferential class as the lower-order reduced readout.
3. The final local 4D multiplier/Legendre representative realizes exactly the geometric York–CMC section family, not merely its first two jets.

### `OPEN`

1. Explicit evaluation of `R_known^(3)` from `C_1,C_2` on the corrected `Q_1Q_2P_3` Fourier benchmark.
2. Exact triangle/cross-slot result for that residual.
3. Reconstruction and regularity of `B_3` if the cocycle passes.
4. Boundary/zero-mode extension.

---

## Updated local P0

The immediate local P0 is now:

\[
\boxed{
\text{compute }R_{known}^{vis}(q_1,q_2,k;n,m)
\text{ and test the exact lapse-momentum cocycle before solving for }B_3.
}
\]

This is substantially sharper and cheaper than the previous open-ended cubic-HDA calculation.