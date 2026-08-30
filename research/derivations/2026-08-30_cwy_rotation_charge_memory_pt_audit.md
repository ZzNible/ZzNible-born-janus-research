# CWY improved rotation charge: PT/deck audit with nonzero memory

**Date:** 2026-08-30

This pass performs the explicit improved-charge test requested by the preceding boundary analysis. It uses the supertranslation-invariant angular momentum of Chen-Wang-Wang-Yau (CWY) and tests the first nontrivial radiative order with **nonzero displacement memory**.

Main result:

> For the rotation sector, the CWY improved angular-momentum flux has exactly the cross-time parity required by the JSG-even Lorentz charge through the first nonlinear radiative order. The correction term involving the electric shear potential is essential: it absorbs the soft-frame dependence and transforms with the correct endpoint-reversal sign even when the memory is nonzero.

This is a genuine positive result for the physical rotation charge. It does **not** yet prove the boost/center-of-mass part of `J^{mu nu}` under the full PT/deck map; that remains a separate calculation because the `I+` and `I-` boost representatives have more delicate sign conventions.

All statuses follow the project convention.

---

## 1. Primary-source definition

Let `Y^A` be a rotation Killing field on the unit sphere. Chen, Wang, Wang and Yau define

\[
\boxed{
J(u,Y)
=\int_{S^2}Y^A\left(
N_A
-\frac14 C_{AB}D_DC^{DB}
-cD_Am
\right)d\Omega,
}
\]

where the electric/magnetic decomposition of the Bondi shear is

\[
C_{AB}
=D_AD_Bc-\frac12q_{AB}\Delta c
+\frac12\left(
\epsilon_A{}^ED_ED_B\underline c
+\epsilon_B{}^ED_ED_A\underline c
\right),
\]

with the potentials taken in the `l>=2` subspace.

**Status:** `KNOWN_THEOREM` / primary-source definition.

Reference: P.-N. Chen, M.-T. Wang, Y.-K. Wang, S.-T. Yau, *Supertranslation invariance of angular momentum*, arXiv:2102.03235, Eqs. (3), (5).

The same source derives

\[
\boxed{
\begin{aligned}
\partial_u\widetilde J(u,Y)
=\frac14\int_{S^2}Y^A\big[&
C_{AB}D_DN^{BD}
-N_{AB}D_DC^{BD}\\
&-D_B(C^{BD}N_{DA})
\big]d\Omega,
\end{aligned}}
\]

for

\[
\widetilde J
=\int Y^A\left(N_A-\frac14C_{AB}D_DC^{DB}\right)d\Omega,
\]

and therefore the total improved flux is

\[
\boxed{
\Delta J(Y)
=\Delta\widetilde J(Y)
-\left[
\int_{S^2}Y^AcD_Am\,d\Omega
\right]_{u=-\infty}^{u=+\infty}.
}
\]

**Status:** `KNOWN_THEOREM`, CWY Eqs. (13), (14).

They prove that, with sufficiently decaying news, this total flux is invariant under proper (`l>=2`) supertranslations; ordinary `l<=1` translations generate only the usual Poincare origin term.

**Status:** `KNOWN_THEOREM`, CWY Theorem 1.

---

## 2. Perturbative domain and memory

Take a weak radiative solution

\[
C_{AB}=\epsilon C^{(1)}_{AB}+O(\epsilon^2),
\qquad
N_{AB}=\epsilon N^{(1)}_{AB}+O(\epsilon^2),
\]

\[
m=\epsilon m_1+\epsilon^2m_2+\cdots,
\qquad
c=\epsilon c_1+O(\epsilon^2).
\]

Assume the standard CWY decay

\[
N_{AB}=O(|u|^{-1-\varepsilon})
\]

so the endpoint limits exist.

Allow genuine displacement memory:

\[
\boxed{
\Delta C^{(1)}_{AB}
=C^{(1)}_{AB}(+\infty)-C^{(1)}_{AB}(-\infty)
\neq0.
}
\]

Equivalently the electric potential may have

\[
\Delta c_1\neq0.
\]

**Status:** setup / no zero-memory restriction.

At the first nontrivial radiative order the improved rotation flux is

\[
\boxed{
\begin{aligned}
\Delta J^{(2)}(Y)
={}&\frac14\int du\,d\Omega\,Y^A\big[
C^{(1)}_{AB}D_DN_{(1)}^{BD}
-N^{(1)}_{AB}D_DC_{(1)}^{BD}\\
&\hspace{35mm}
-D_B(C_{(1)}^{BD}N^{(1)}_{DA})
\big]\\
&-\left[
\int d\Omega\,Y^Ac_1D_Am_1
\right]_{-\infty}^{+\infty}.
\end{aligned}}
\]

**Status:** `PROVED_HERE` by expanding the `KNOWN_THEOREM` CWY formula.

---

## 3. Use an adapted soft frame without erasing memory

A time-independent proper supertranslation changes the electric vacuum/shear origin but leaves the total CWY flux invariant.

Therefore, for the purpose of calculating `Delta J`, one may choose a convenient representative in which the time-independent electric Goldstone origin is zero.

This does **not** impose

\[
\Delta C=0.
\]

The final-minus-initial difference remains physical memory.

**Status:** `PROVED_HERE` as an application of CWY proper-supertranslation invariance to the choice of shear origin.

Important wording: this is a frame choice inside a supertranslation-equivalence statement for the CWY flux; it is not a claim that large BMS transformations are locally pure gauge.

---

## 4. First-order PT/deck data in the adapted frame

Use the previously established hard-radiative cross-time relation

\[
\boxed{
C^{(1)}_{-,AB}(v,\Omega)
=-\mathcal A^*C^{(1)}_{+,AB}(-v,\Omega),
}
\]

with

\[
\boxed{
N^{(1)}_{-,AB}(v,\Omega)
=+\mathcal A^*N^{(1)}_{+,AB}(-v,\Omega).
}
\]

**Status:** prior `PROVED_HERE` in the fixed-soft/hard radiative representative.

Because `c_1` is the linear electric potential of the shear,

\[
\boxed{
c_{1,-}(v,\Omega)
=-\mathcal A^*c_{1,+}(-v,\Omega).
}
\]

**Status:** `PROVED_HERE`.

At first order the Bondi mass aspect has the same odd Coulomb/radiative character,

\[
\boxed{
m_{1,-}(v,\Omega)
=-\mathcal A^*m_{1,+}(-v,\Omega).
}
\]

**Status:** prior `PROVED_HERE` from the linear Bondi/Coulomb analysis.

For the rotation generator, the antipodal map sends a fixed physical axial generator to the same rotation generator under the natural pushforward convention.

**Status:** `PROVED_HERE` / standard axial-vector parity.

---

## 5. Bulk CWY flux kernel is odd

Define

\[
\mathcal K_A[C,N]
:=
C_{AB}D_DN^{BD}
-N_{AB}D_DC^{BD}
-D_B(C^{BD}N_{DA}).
\]

Every term is bilinear with one factor `C` and one factor `N`.

Thus under

\[
C_-=-\mathcal A^*C_+\circ(-v),
\qquad
N_+=+\text{even under the fold},
\]

we obtain

\[
\boxed{
\mathcal K_A^-(v)
=-\mathcal A^*\mathcal K_A^+(-v).
}
\]

**Status:** `PROVED_HERE`.

Changing variables `u=-v` in the full history integral gives

\[
\boxed{
\Delta\widetilde J_-^{(2)}
=-\Delta\widetilde J_+^{(2)}.
}
\]

**Status:** `PROVED_HERE`.

This is exactly the flux parity required for an even charge observed on a reversed history.

---

## 6. The memory/reference term also has the required total-flux parity

Define the endpoint functional

\[
B(u):=\int_{S^2}Y^Ac_1D_Am_1\,d\Omega.
\]

Both `c_1` and `m_1` are odd under the physical cross-time fold. Therefore their product is pointwise even:

\[
\boxed{
B_-(v)=B_+(-v)
}
\]

(up to the antipodal pullback already absorbed in the matched rotation generator).

**Status:** `PROVED_HERE`.

But time reversal exchanges the endpoints. Hence

\[
\begin{aligned}
[B_-]_{v=-\infty}^{v=+\infty}
&=B_-(+\infty)-B_-(-\infty)\\
&=B_+(-\infty)-B_+(+\infty)\\
&=-[B_+]_{u=-\infty}^{u=+\infty}.
\end{aligned}
\]

Therefore

\[
\boxed{
\left[\int Y^Ac_{1,-}D_Am_{1,-}\right]_-^+
=-
\left[\int Y^Ac_{1,+}D_Am_{1,+}\right]_-^+.
}
\]

**Status:** `PROVED_HERE`.

This remains true when

\[
\Delta c_1\neq0,
\]

so nonzero displacement memory causes no obstruction at this order.

---

## 7. Main result: improved rotation flux has the JSG-even charge parity

Combining the bulk and endpoint pieces,

\[
\boxed{
\Delta J_-^{(2)}(Y)
=-\Delta J_+^{(2)}(Y).
}
\]

**Status:** `PROVED_HERE`.

For a charge that is **even** under the cross-time sheet relation,

\[
\boxed{
J_-(v,Y)=+J_+(-v,Y),
}
\]

the total change on the reversed history necessarily satisfies

\[
\Delta J_-= -\Delta J_+.
\]

Therefore the CWY improved angular momentum passes the first nonlinear radiative PT/deck test **with nonzero memory**.

**Status:** `PROVED_HERE` through the displayed `O(epsilon^2)` order.

This is a direct positive benchmark for the JSG rotation rule

\[
\boxed{J^{ij}\mapsto+J^{ij}.}
\]

The JSG grading itself remains `SOURCE_JANUS`.

---

## 8. Proper-supertranslation independence of the result

CWY Theorem 1 gives, for a pure `l>=2` supertranslation,

\[
\boxed{
\Delta J(\bar Y)=\Delta J(Y).
}
\]

**Status:** `KNOWN_THEOREM`.

Hence the calculation in the adapted zero-Goldstone-origin frame is not tied to that chosen soft origin: its **total-flux statement** survives in any properly supertranslated Bondi frame satisfying the CWY hypotheses.

**Status:** `PROVED_HERE`.

The previously found raw-`N_A` soft-hard obstruction is therefore repaired at the level of the improved physical rotation flux without introducing any new soft field.

**Status:** `PROVED_HERE` through the tested order.

---

## 9. Ordinary translations are compatible with the same sheet grading

CWY show that under an ordinary spatial translation `alpha_i`,

\[
\Delta J^k
\mapsto
\Delta J^k
+\alpha_i\epsilon^{ik}{}_j\Delta P^j.
\]

**Status:** `KNOWN_THEOREM`.

Under PT/JSG,

\[
\alpha_i\mapsto-\alpha_i,
\qquad
\Delta P^j\mapsto-\Delta P^j
\]

for the corresponding paired translation data, so

\[
\alpha\times\Delta P
\]

is even.

Therefore the ordinary-origin dependence is compatible with

\[
J\ \text{even},\qquad P\ \text{odd}.
\]

**Status:** `PROVED_HERE`.

---

## 10. Endpoint anchor propagates the even relation through the tested perturbative history

At the displayed order the improved charge derivative has the required cross-time relation

\[
\boxed{
\partial_vJ_-^{(2)}(v)
=-\partial_uJ_+^{(2)}(-v).
}
\]

**Status:** `PROVED_HERE` in the adapted representative.

Consequently

\[
F(v):=J_-^{(2)}(v)-J_+^{(2)}(-v)
\]

obeys

\[
\boxed{\partial_vF=0.}
\]

If the charge is matched evenly on one nonradiative anchor cut -- for example by the stationary Kerr benchmark -- then

\[
F=0
\]

throughout the connected interval at this perturbative order.

Thus

\[
\boxed{
J_-^{(2)}(v)=J_+^{(2)}(-v)
}
\]

is propagated by the improved flux law once one physical stationary anchor is fixed.

**Status:** `PROVED_HERE` conditionally on the anchor relation and through `O(epsilon^2)`.

For arbitrary radiative Bondi frames, the pointwise cut charge still requires a specified frame/reference prescription; CWY's theorem used here is strongest for total fluxes and nonradiative endpoint charges.

**Status:** scope limitation / `PROVED_HERE`.

---

## 11. Why the raw-aspect no-go was useful rather than damaging

The preceding pass proved that the raw Bondi angular-momentum aspect cannot obey a universal even rule because the soft-hard term

\[
\mathcal B_A(C^{soft},N)
\]

is generically nonzero.

**Status:** prior `REFUTED` for `N_A`-even.

CWY's charge adds precisely the kind of reference/shear correction that standard GR requires to eliminate proper-supertranslation ambiguity.

The present calculation shows that this correction also has the right PT/deck endpoint parity at the first nonlinear memory-sensitive order.

Therefore the physically meaningful statement is

\[
\boxed{
J^{ij}_{phys}\ \text{even}
}

rather than

\[
\boxed{
N_A\ \text{even componentwise}.
}

**Status:** `PROVED_HERE` through the tested order.

---

## 12. What has and has not been closed

### Rotation block

The following package passes through first nonlinear radiative order with nonzero memory:

\[
\boxed{
\begin{array}{l}
\text{physical Coulomb momentum: odd},\\
\text{hard radiative shear: odd},\\
\text{news: even after time reversal},\\
\text{soft-frame dependence: removed by CWY improved flux},\\
\text{physical rotation charge: even},\\
\text{rotation flux on reversed history: odd}.
\end{array}}
\]

**Status:** `PROVED_HERE` under the stated asymptotic/perturbative assumptions.

### Boost/center-of-mass block

CWY also give a supertranslation-invariant center-of-mass definition, but its explicit formula contains

\[
-2u\int X m,
\]

additional electric/magnetic shear terms, and the representation of a boost BMS field differs between future and past null infinity.

A naive sign count without fixing those `I+ / I-` conventions can double-count the cross-time sign.

Therefore the full

\[
\boxed{J^{0i}\ \text{even}}
\]

radiative PT/deck audit remains

\[
\boxed{\texttt{CONJECTURE / OPEN}.}
\]

This is deliberately not upgraded from the Poincare algebra argument alone.

---

## 13. Boundary verdict after this pass

There is now **no finite-boundary obstruction in the rotation sector through the first nonlinear memory-sensitive order**.

**Status:** `PROVED_HERE` for the tested class.

The surviving boundary issues are:

1. boost/center-of-mass `J^{0i}` with explicit `I+ / I-` conventions;
2. magnetic/NUT-like asymptotics;
3. all-order nonlinear hard/soft gluing;
4. global covariant phase-space interpretation of the graded hard/soft/Coulomb blocks.

None of these currently forces a second gravitational canonical pair.

The dominant bulk frontier remains the physical geometric HDA/Cartan lift, but one more explicit boost audit would be desirable before calling the finite Poincare/JSG boundary block complete.