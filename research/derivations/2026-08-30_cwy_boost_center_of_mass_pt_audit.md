# CWY boost / center-of-mass charge: PT/deck audit with memory

**Date:** 2026-08-30

This pass closes the remaining finite Poincare/JSG Lorentz boundary benchmark at the first nonlinear radiative order, focusing on the boost / center-of-mass sector `J^{0i}`.

The calculation uses the Chen-Wang-Wang-Yau (CWY) center-of-mass charge and its exact flux/supertranslation theorems.

Main result:

> In each sheet's own-future Bondi description, the CWY boost/center-of-mass charge has **odd** intrinsic cross-sheet character through the first nonlinear radiative order, including nonzero displacement memory. Because the minus sheet's parent-oriented boost generator is the **negative** of its own-future boost generator, the parent/JSG charge acquires one further generator sign and is therefore **even**, exactly as required by the JSG grading.

This extra sign is **not** the previously refuted blanket orientation multiplier on all charges. It is the tensorial time-orientation conversion specific to generators carrying one time index. Spatial rotations are unchanged by that conversion.

The result is proved in the asymptotically flat, no-NUT/magnetic-pathology, CWY-decay regime and in the rest-frame domain in which the quoted CWY quasilocal identification is established. It is not an all-order boundary theorem.

All status labels follow the project convention.

---

## 1. Primary-source CWY center-of-mass charge

Let `X^k` be the `l=1` Cartesian harmonic on `S^2`. Chen-Keller-Wang-Wang-Yau write the classical center-of-mass charge as

\[
\boxed{
\widetilde C^k
=\int_{S^2}D^AX^k\left[
N_A-uD_Am
-\frac14C_{AB}D_DC^{DB}
-\frac1{16}D_A(C_{DE}C^{DE})
\right]d\Omega.
}
\]

**Status:** `KNOWN_THEOREM` / primary-source formula, arXiv:2102.03221 Eq. (1.3).

The CWY corrected charge is

\[
\boxed{
\begin{aligned}
C^k={}&\widetilde C^k
+\int_{S^2}D^AX^k\left[
-cD_Am+2\epsilon_{AB}(D^B\underline c)m
\right]d\Omega\\
&+\int_{S^2}\left[
3X^kcm
-\frac14X^kD_AF^{AB}D_DF^{D}{}_{B}
\right]d\Omega,
\end{aligned}}
\]

where `c` and `underline c` are the electric and magnetic shear potentials and

\[
F_{AB}[\underline c]
=\frac12\left(
\epsilon_A{}^DD_DD_B\underline c
+\epsilon_B{}^DD_DD_A\underline c
\right).
\]

**Status:** `KNOWN_THEOREM` / primary-source formula, arXiv:2102.03221 Eq. (1.5).

The authors identify these charges as limits of the CWY quasilocal center of mass under the zero-linear-momentum condition stated in their Eq. (1.4).

**Status:** `KNOWN_THEOREM` / scope condition.

---

## 2. Primary-source evolution and supertranslation facts

The classical flux law is

\[
\boxed{
\partial_u\widetilde C^k
=\frac14\int_{S^2}D^AX^k\left[
\frac u2D_A|N|^2
+C_{AB}D_DN^{BD}
-N_{AB}D_DC^{BD}
\right]d\Omega.
}
\]

**Status:** `KNOWN_THEOREM`, arXiv:2102.03221 Eq. (1.7).

For decaying news, CWY prove that the **total flux** of `C^k` is invariant under proper (`l>=2`) supertranslations and transforms under ordinary translations by

\[
\boxed{
(\Delta C_f^k-\Delta C^k)
=\alpha_0\Delta P^k+\alpha_k\Delta E.
}
\]

**Status:** `KNOWN_THEOREM`, arXiv:2102.03221 Theorem 5.5.

For vanishing news the CWY center of mass is constant, and its proper-supertranslation dependence disappears; ordinary translations give precisely the expected Poincare origin shift.

**Status:** `KNOWN_THEOREM`, arXiv:2102.03221 Lemma 6.1 and Theorem 6.2.

---

## 3. Own-future versus parent-oriented boosts

Let `t_-^{own}` be the minus sheet's own future time and `t_-^{par}` the parent comparison time. The antichronous relation is

\[
\boxed{
t_-^{own}=-t_-^{par}.}
\]

Spatial coordinates are not changed in this **orientation conversion** itself.

For a boost generator

\[
K_i=x_i\partial_t+t\partial_i,
\]

we therefore have

\[
\boxed{
K_{i,-}^{par}=-K_{i,-}^{own}.}
\]

Indeed `partial_{t_par}=-partial_{t_own}` and `t_par=-t_own`.

**Status:** `PROVED_HERE`.

By contrast a spatial rotation generator contains no time derivative/time coordinate and obeys

\[
\boxed{
J_{ij,-}^{par}=J_{ij,-}^{own}.}
\]

**Status:** `PROVED_HERE`.

This distinction is exactly what is needed to treat `J^{0i}` and `J^{ij}` differently without introducing a blanket sign on the full Lorentz block.

---

## 4. Sphere parity of the boost harmonic

Let `A:S^2->S^2` be the antipodal map and

\[
X^k(\Omega)=n^k.
\]

Then

\[
\boxed{A^*X^k=-X^k,}
\]

and, because `A` is an isometry,

\[
\boxed{A^*D_AX^k=-D_AX^k.}
\]

The antipodal map reverses the sphere orientation,

\[
\boxed{A^*\epsilon_{AB}=-\epsilon_{AB}.}
\]

**Status:** `KNOWN_THEOREM` / elementary sphere geometry.

These signs are essential in the magnetic shear correction.

---

## 5. Adapted soft frame with nonzero memory

As in the preceding rotation audit, use the CWY proper-supertranslation invariance of the **total flux** to choose a representative in which the time-independent electric Goldstone origin is zero on a paired asymptotic anchor.

This frame choice does **not** set the displacement memory to zero:

\[
\boxed{\Delta C_{AB}\neq0}
\]

is allowed.

**Status:** `PROVED_HERE` as an application of the CWY flux theorem.

In this representative, compare the two sheets using their own-future retarded parameters `u_+` and `u_-`, paired so that the deck has equal own-future parameter value after the antichronous base reversal.

At first radiative order the physical metric fold gives, after pulling the minus sphere back by `A`,

\[
\boxed{
A^*C_{-,AB}^{(1)}=-C_{+,AB}^{(1)},
\qquad
A^*N_{-,AB}^{(1)}=-N_{+,AB}^{(1)}.
}
\]

The second relation uses **own-future** news: differentiating the odd shear with respect to the paired own-future parameter preserves the minus sign. The folded advanced-time news used in earlier `I+ / I-` notes has the opposite derivative convention and should not be substituted here.

**Status:** `PROVED_HERE` as a convention conversion from the earlier cross-time relation.

For the first-order Coulomb mass aspect,

\[
\boxed{A^*m_{1,-}=-m_{1,+}.}
\]

**Status:** prior `PROVED_HERE`.

---

## 6. Electric/magnetic potential grading

Decompose the shear as

\[
C_{AB}=E_{AB}[c]+B_{AB}[\underline c],
\]

where the electric operator uses only the sphere metric/derivative while the magnetic operator contains one `epsilon_AB`.

From

\[
A^*C_-=-C_+
\]

and `A^*epsilon=-epsilon`, one obtains

\[
\boxed{
A^*c_-=-c_+,
\qquad
A^*\underline c_-=+\underline c_+.
}
\]

**Status:** `PROVED_HERE`.

Consequently

\[
\boxed{A^*F_{AB,-}=-F_{AB,+}.}
\]

**Status:** `PROVED_HERE`.

This electric/magnetic split is the same orientation effect already visible in the project's BMS hard/soft grading.

---

## 7. Classical center-of-mass flux is intrinsically odd

Pull the minus classical flux law back to the plus sphere.

The one-form inside the brackets is

\[
\mathcal Q_A
:=\frac u2D_A|N|^2
+C_{AB}D_DN^{BD}
-N_{AB}D_DC^{BD}.
\]

Under the own-future sheet relation:

- `u` is paired with the same own-future parameter value;
- `N -> -N`, hence `|N|^2` is even;
- `C -> -C` and `N -> -N`, hence both bilinears `C DN` and `N DC` are even.

Therefore

\[
\boxed{A^*\mathcal Q_{A,-}=+\mathcal Q_{A,+}.}
\]

**Status:** `PROVED_HERE` through the displayed nonlinear order.

But

\[
A^*D_AX_-^k=-D_AX_+^k.
\]

Hence

\[
\boxed{
\partial_u\widetilde C_-^k
=-\partial_u\widetilde C_+^k.
}
\]

**Status:** `PROVED_HERE`.

So the intrinsic own-future boost/center-of-mass flux is odd.

---

## 8. Every CWY correction term has the same intrinsic odd character

Define the CWY correction functional

\[
\mathcal R^k[C,m]
:=C^k-\widetilde C^k.
\]

We now check its four displayed structures.

### 8.1 Electric `c Dm` term

Under pullback,

\[
(-c_-D_Am_-)
\mapsto
-(-c_+)(-D_Am_+)
=-c_+D_Am_+,
\]

so the bracket is even, while `D X` is odd. Thus the integral is odd.

**Status:** `PROVED_HERE`.

### 8.2 Magnetic `epsilon D underline c m` term

Using

\[
A^*\epsilon_-=-\epsilon_+,
\quad
A^*\underline c_-=+\underline c_+,
\quad
A^*m_-=-m_+,
\]

the one-form

\[
2\epsilon_{AB}(D^B\underline c)m
\]

is even after pullback. Multiplication by the odd `D X` makes the integral odd.

**Status:** `PROVED_HERE`.

### 8.3 `X c m` term

Here

\[
A^*(c_-m_-)=(-c_+)(-m_+)=c_+m_+,
\]

while `A^*X_-=-X_+`. Therefore

\[
\int3Xcm
\]

is odd.

**Status:** `PROVED_HERE`.

### 8.4 Magnetic quadratic `X (D F)^2` term

Since

\[
A^*F_-=-F_+,
\]

the quadratic scalar `(D F)^2` is even, while `X` is odd. Hence this term is odd.

**Status:** `PROVED_HERE`.

Combining all pieces,

\[
\boxed{
A^*\mathcal R_-^k=-\mathcal R_+^k
}
\]

through the first nontrivial order in which the CWY corrections contribute.

**Status:** `PROVED_HERE`.

---

## 9. Nonzero memory causes no obstruction

The CWY total center-of-mass flux contains endpoint values of the electric/magnetic shear potentials and mass aspect. The parity checks in Section 8 are **pointwise endpoint statements** and do not assume that the final shear equals the initial shear.

Thus

\[
\boxed{
\Delta c\neq0
}

and the associated displacement memory are allowed.

Because the corrected charge functional is intrinsically odd at each paired nonradiative endpoint,

\[
\boxed{
\Delta C_-^{own,k}
=-\Delta C_+^{own,k}.
}

**Status:** `PROVED_HERE` through the tested nonlinear order, with nonzero memory.

The CWY proper-supertranslation theorem makes this total-flux result independent of the chosen `l>=2` soft-origin representative under its decay hypotheses.

**Status:** `KNOWN_THEOREM` + `PROVED_HERE` application.

---

## 10. Stationary anchor: intrinsic own-future boost is odd

Take a nonradiative rest-frame isolated source with positive own-future energy `E_own` and center position `x_CM^i`. The intrinsic boost charge at the zero-time cut is schematically

\[
\boxed{
K_{own}^i=-E_{own}x_{CM}^i
}
\]

(up to the declared Lorentz-generator sign convention).

**Status:** `KNOWN_THEOREM` / Poincare mechanics.

Under the antichronous/PT sheet pairing,

\[
E_{own,-}=E_{own,+}
\]

for the own-future Hamiltonian value in the current orientation bookkeeping, while

\[
x_{CM,-}^i=-x_{CM,+}^i.
\]

Therefore

\[
\boxed{
K_{own,-}^i=-K_{own,+}^i.
}

**Status:** `PROVED_HERE` under the current own-future convention.

This supplies the nonradiative anchor required by the odd flux law.

For the exact Kerr/Schwarzschild benchmark in the centered frame the boost charge vanishes, so the relation is trivially satisfied; an ordinary spatial translation supplies the nonzero check.

---

## 11. Parent/JSG boost is even

The physical JSG comparison uses the parent-oriented Lorentz generator. From Section 3,

\[
K_{-,par}^i=-K_{-,own}^i.
\]

Hamiltonian/asymptotic charges are linear in the symmetry generator, hence

\[
Q_-^{par}[K_{par}]
=-Q_-^{own}[K_{own}].
\]

Using the intrinsic odd sheet relation,

\[
Q_-^{own}[K_{own}]
=-Q_+^{own}[K_{own}],
\]

we get

\[
\boxed{
Q_-^{par}[K_{par}]
=+Q_+^{par}[K_{par}].
}
\]

Therefore

\[
\boxed{
J_-^{0i}=+J_+^{0i}
}

through the tested boundary order.

**Status:** `PROVED_HERE` under the stated asymptotic/rest-frame/orientation assumptions.

This is exactly the `SOURCE_JANUS` JSG Lorentz grading for boosts.

---

## 12. Why this is not the old forbidden double sign

The project previously refuted

\[
\text{intrinsic physical }(-M,+J)
+\text{one independent overall minus on every boundary charge}.
\]

That package would send `(M,J)` to the wrong `( +M,-J )` grading.

The present boost conversion is different.

It is the tensorial relation between **own-future and parent-oriented symmetry generators**:

\[
P^0_{par}\sim- P^0_{own},
\qquad
J^{0i}_{par}\sim- J^{0i}_{own},
\qquad
J^{ij}_{par}=J^{ij}_{own},
\]

with the spatial translation part treated together with the PT spatial inversion.

**Status:** `PROVED_HERE` as generator bookkeeping.

There is no scalar character multiplying all charges. The sign is fixed by the number/type of time indices and by the PT automorphism.

Therefore the previous double-counting no-go remains intact.

**Status:** `PROVED_HERE`.

---

## 13. Ordinary translation covariance is compatible with the result

CWY Theorem 5.5 gives

\[
\Delta C_f^k-\Delta C^k
=\alpha_0\Delta P^k+\alpha_k\Delta E.
\]

Under PT, the ordinary translation parameters form a four-vector and are odd, while the Poincare four-momentum carries the JSG odd grading.

Hence the orbital/origin correction has the Lorentz-even character required for the parent `J^{0i}` block, exactly as in

\[
J^{\mu\nu}\to J^{\mu\nu}+a^\mu P^\nu-a^\nu P^\mu.
\]

**Status:** `PROVED_HERE` as compatibility with the `KNOWN_THEOREM` CWY transformation law and `SOURCE_JANUS` grading.

Proper `l>=2` supertranslations do not change the total CWY center-of-mass flux under the hypotheses of Theorem 5.5.

**Status:** `KNOWN_THEOREM`.

---

## 14. Finite Poincare/JSG boundary block: status after the audit

Within the tested asymptotically flat, non-NUT, decaying-news, rest-frame perturbative class:

\[
\boxed{
P^\mu_-=-P^\mu_+
}
\]

is the established physical/JSG target, with mass/Coulomb and radiative balance checks already passed.

For rotations,

\[
\boxed{
J^{ij}_-=+J^{ij}_+
}
\]

passed the CWY improved-charge audit through first nonlinear order with nonzero memory.

For boosts,

\[
\boxed{
J^{0i}_-=+J^{0i}_+
}
\]

now passes the corresponding CWY center-of-mass audit through the same order once own-future versus parent-oriented boost generators are distinguished.

**Status:** `PROVED_HERE` for these benchmarks; `SOURCE_JANUS` for the target JSG grading.

Therefore the finite Poincare/JSG **boundary sign block is no longer a leading obstruction at 2PM / first memory-sensitive order**.

**Status:** `PROVED_HERE` for the tested class.

---

## 15. What remains open at the boundary

The result does **not** prove a global boundary completion. Remaining open sectors include:

1. all-order nonlinear hard/soft/Coulomb gluing;
2. NUT / magnetic-parity asymptotics outside the regular branch;
3. general moving-frame extension beyond the rest-frame hypotheses of the quoted CWY quasilocal identification;
4. full covariant phase-space realization of the graded hard/soft/Coulomb relation;
5. super-Lorentz charges beyond the finite Poincare subgroup.

**Status:** `CONJECTURE / OPEN`.

None currently supplies a local second spin-2 degree of freedom or a proved fatal obstruction to the one-phase-space architecture.

---

## 16. Strategic conclusion

The sequence of explicit boundary red-teams now supports the following limited statement:

\[
\boxed{
\text{finite Poincare/JSG charge grading is consistent through the first nonlinear radiative/memory-sensitive order}
}
\]

for the stated asymptotically flat branch.

**Status:** `PROVED_HERE`.

This is **not** a proof of Janus or of the full nonlinear boundary theory.

The highest-value unresolved classical problem therefore returns to the bulk:

\[
\boxed{
\text{construct the physical geometric HDA/Cartan lift of the one parent scalar constraint}
}
\]

without assuming the desired first-class flow in advance, and test its compact-support refoliation curvature.

That is again the primary falsifier.