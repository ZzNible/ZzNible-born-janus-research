# 2PM Poincare-Cartan parity and local coisotropic constraint lift

**Date:** 2026-08-30

This pass continues the explicit Poincare-Cartan benchmark and asks whether the first nonlinear mixed order introduces a new independent obstruction once the common `B_2`, state-dependent pull-over and Legendre correction are all present.

The answer is structurally stronger than expected:

1. for a cross-time involution, invariance of the matter Lagrangian fixes the parity of the Legendre momenta automatically;
2. an even common `B_2` therefore gives an anti-equivariant `theta_mix` without tuning;
3. if the gauge/descriptor action is intertwined by the sheet map, the corresponding moment maps are automatically odd;
4. near a regular first-class constraint surface, a local anti-symplectic extension of the reduced Janus fold through the gauge sector always exists in adapted coisotropic/Darboux coordinates.

Thus there is no new **local symplectic/constraint-parity** obstruction at the first nonlinear mixed order. The remaining obstruction is geometric: can this local canonical lift be realized by the desired Diff/HDA/Cartan readout with the correct physical metrics, boundary data and global gluing?

All statements use the project status vocabulary.

---

## 1. General cross-time Legendre-parity theorem

Let `q^A` be configuration variables with sheet parity

\[
\boxed{q^A(t)\mapsto s_A q^A(-t),\qquad s_A=\pm1.}
\]

Then their velocities transform as

\[
\boxed{\dot q^A(t)\mapsto -s_A\dot q^A(-t).}
\]

Assume a regular Lagrangian block is invariant under the cross-time map,

\[
L(q,\dot q)\mapsto L(q,\dot q).
\]

Define

\[
p_A:=\frac{\partial L}{\partial\dot q^A}.
\]

Differentiating the invariance relation with respect to the transformed velocity gives

\[
\boxed{p_A(t)\mapsto -s_A p_A(-t).}
\]

**Status:** `PROVED_HERE`.

Therefore each canonical term transforms as

\[
p_A\,\delta q^A
\mapsto
(-s_Ap_A)(s_A\delta q^A)
=-p_A\delta q^A.
\]

Hence the Poincare-Cartan symplectic potential satisfies

\[
\boxed{J^*\Theta=-\Theta}
\]

for every regular cross-time invariant Lagrangian block, up to the usual possible total-derivative/exact field-space term.

**Status:** `PROVED_HERE`.

This theorem unifies several previously separate sign rules.

---

## 2. Born-Janus parity table

Apply Section 1 to an adapted canonical chart.

### Physical gravitational coordinate

\[
Q\mapsto-Q
\quad\Rightarrow\quad
\dot Q\mapsto+\dot Q,
\quad
P\mapsto+P.
\]

### Gauge/embedding coordinate

\[
\chi\mapsto+\chi
\quad\Rightarrow\quad
\dot\chi\mapsto-\dot\chi,
\quad
C_\chi\mapsto-C_\chi.
\]

### Real KG field

\[
\phi\mapsto+\phi
\quad\Rightarrow\quad
\dot\phi\mapsto-\dot\phi,
\quad
\pi_\phi\mapsto-\pi_\phi.
\]

Thus

\[
\boxed{
(Q,P)\mapsto(-Q,+P),
\qquad
(\chi,C_\chi)\mapsto(+\chi,-C_\chi),
\qquad
(\phi,\pi)\mapsto(+\phi,-\pi).
}
\]

**Status:** `PROVED_HERE`.

This is exactly the physical-odd / gauge-even grading found independently in the previous linear benchmark.

---

## 3. First nonlinear matter expansion with a common even `B_2`

Work on a regular reference patch and suppress pure gauge lifts temporarily. Let

\[
E_+[z]
=\bar g+\epsilon h+\epsilon^2 C_2[z,z]+O(\epsilon^3),
\]

\[
E_-[z]
=\bar g-\epsilon h+\epsilon^2 C_2[z,z]+O(\epsilon^3).
\]

Assume the common correction is sheet-even at the reference embedding,

\[
\boxed{C_2(R_0z,R_0z)=C_2(z,z).}
\]

This is the perturbative common-sector condition already satisfied by the York scalar correction and the hard forced common reconstruction on the midpoint chart.

**Status:** prior `PROVED_HERE` on the tested hard/nonzero-mode sectors; full global `C_2` remains `CONJECTURE`.

Expand the two matter Lagrangians around `gbar`:

\[
L_m(E_+,m_+)
=L_0(m_+)
+\epsilon L_1[h;m_+]
+\epsilon^2\left(L_1[C_2;m_+]+\frac12L_2[h,h;m_+]\right)
+O(\epsilon^3),
\]

\[
L_m(E_-,m_-)
=L_0(m_-)
-\epsilon L_1[h;m_-]
+\epsilon^2\left(L_1[C_2;m_-]+\frac12L_2[h,h;m_-]\right)
+O(\epsilon^3).
\]

Therefore

\[
\boxed{
L_{m,+}+L_{m,-}
=L_0^++L_0^-
+\epsilon\big(L_1^+-L_1^-\big)
+\epsilon^2\left[
L_1[C_2;m_++m_-]
+\frac12(L_2^++L_2^-)[h,h]
\right]
+\cdots
}
\]

schematically.

Under

\[
h\mapsto-h,
\qquad
m_+\leftrightarrow\Theta m_-,
\]

with a time-reversal/CPT-invariant matter model, the order-`epsilon` difference maps to itself and the order-`epsilon^2` common/sum block maps to itself.

Hence

\[
\boxed{
L_{m,+}+L_{m,-}
\text{ is cross-time deck invariant through the displayed 2PM mixed order.}
}
\]

**Status:** `PROVED_HERE` under the stated even-`C_2` and matter-symmetry assumptions.

---

## 4. `theta_mix` parity is automatic, including velocity-dependent `C_2`

Suppose the common reconstruction depends on the gravitational velocity/extrinsic-curvature representative,

\[
C_2=C_2(Q,\dot Q,\chi,\dot\chi,\ldots).
\]

The order-2 matter block generates a Legendre correction

\[
\theta_{mix}
=A_Q\,\delta Q+A_\chi\,\delta\chi+\cdots.
\]

Because the full order-2 matter Lagrangian is deck invariant, Section 1 gives

\[
A_Q\mapsto+A_Q
\]

for `Q` odd, and

\[
A_\chi\mapsto-A_\chi
\]

for `chi` even.

Since

\[
\delta Q\mapsto-\delta Q,
\qquad
\delta\chi\mapsto+\delta\chi,
\]

both pieces obey

\[
\boxed{J^*\theta_{mix}=-\theta_{mix}}
\]

up to an exact field-space term if the Lagrangian changes by a total derivative.

Therefore

\[
\boxed{J^*\Omega_{mix}=-\Omega_{mix}.}
\]

**Status:** `PROVED_HERE`.

### Consequence

At this order `Omega_mix` is not an independent closure problem. If `C_2` belongs to a deck-invariant matter readout, its Legendre correction has exactly the parity required by the sheet map.

This strengthens the earlier Moser/Cartan conclusion.

---

## 5. The Legendre Hamiltonian correction has the correct parity

For a momentum shift

\[
P=p+A,
\]

the first correction is

\[
H_{mix}^{(1)}=-A_A\dot q^A.
\]

From Section 1,

\[
A_A\mapsto-s_AA_A,
\qquad
\dot q^A\mapsto-s_A\dot q^A.
\]

Hence

\[
\boxed{H_{mix}^{(1)}\mapsto+H_{mix}^{(1)}.}
\]

**Status:** `PROVED_HERE`.

For an anti-symplectic cross-time map, an even Hamiltonian block generates reversed physical flow, precisely as required.

Thus `theta_mix` and `H_mix` are not separately tunable signs; both are fixed by the same deck-invariant Legendre transform.

---

## 6. Moment-map anti-equivariance theorem

Let `J:(P,Omega)->(P',Omega')` be anti-symplectic,

\[
J^*\Omega'=-\Omega.
\]

Let a gauge/deformation generator `X_u` be intertwined by the sheet map,

\[
\boxed{DJ\,X_u=X_{\alpha u}'\circ J,}
\]

where `alpha` is the deck/pull-over map on descriptors.

Suppose

\[
\iota_{X_u}\Omega=d\mu_u,
\qquad
\iota_{X_{\alpha u}'}\Omega'=d\mu_{\alpha u}'.
\]

Then

\[
\begin{aligned}
d(\mu_{\alpha u}'\circ J)
&=J^*\iota_{X_{\alpha u}'}\Omega'\\
&=\iota_{X_u}J^*\Omega'\\
&=-\iota_{X_u}\Omega\\
&=-d\mu_u.
\end{aligned}
\]

Therefore

\[
\boxed{
\mu_{\alpha u}'\circ J=-\mu_u+k_u
}
\]

with `k_u` constant on each connected phase-space patch.

If both moment maps vanish on the common reference solution, then

\[
\boxed{k_u=0.}
\]

**Status:** `PROVED_HERE`.

This is the invariant reason the scalar/diffeomorphism constraints are sheet-odd while their gauge flows are sheet-even.

---

## 7. The first nonlinear moment-map defect therefore vanishes once the two geometric inputs pass

Define

\[
\Delta\mu_u
:=
\mu_{\tau i}[\alpha_i u]\circ\mathscr J_i
+\mu_i[u].
\]

Sections 4 and 6 show that, on a patch where

1. the full corrected symplectic structure is anti-equivariant, and
2. the state-dependent descriptor/pull-over intertwines the deformation vector fields,

one has

\[
\boxed{d\Delta\mu_u=0.}
\]

With reference normalization,

\[
\boxed{\Delta\mu_u=0.}
\]

**Status:** `PROVED_HERE` conditionally on items 1-2.

On the hard 2PM York benchmark, item 2 was already verified at the first nontrivial order; Section 4 verifies the corresponding Legendre-parity requirement for any even common `C_2`.

Therefore the **Cartan/Legendre part of the first nonlinear mixed matter test passes** on that benchmark.

**Status:** `PROVED_HERE` for the benchmarked parity/integrability statement; this is not a proof of the full nonlinear HDA lift.

---

## 8. Two-deformation curvature contains no new independent Cartan term

If the moment maps obey

\[
\mu_{\alpha u}\circ J=-\mu_u
\]

and their parent gauge algebra is first class,

\[
\{\mu_u,\mu_v\}
=\mu_{[u,v]_{HDA}}+K_\partial,
\]

then applying `J` gives the same algebra on the paired embedding with the pulled-over descriptors.

Thus the curvature defect of the sheet transport can only come from

- failure of the descriptor map to be an HDA algebroid morphism;
- failure of the physical readout to realize the assumed anti-symplectic map;
- or boundary/soft terms.

There is no additional independent bulk term generated merely by the existence of `theta_mix`.

**Status:** `PROVED_HERE`.

This removes another false separation in the previous P0 checklist.

---

## 9. Local coisotropic/Darboux form of a regular first-class system

For a regular coisotropic first-class constraint surface, the coisotropic neighborhood/Darboux theorem gives locally adapted canonical coordinates. Formally in field theory, suppressing functional-analytic/global caveats, one may write

\[
\Omega
=\sum_a dC_a\wedge d\chi^a
+\sum_A dP_A\wedge dQ^A,
\]

with the first-class constraint surface

\[
\boxed{C_a=0.}
\]

Locally the constraints can be Abelianized in these adapted coordinates.

**Status:** `KNOWN_THEOREM` locally at regular points (coisotropic Darboux / local Abelianization); global field-theory realization is not claimed.

The variables `(Q^A,P_A)` coordinatize the reduced physical symplectic directions and `(chi^a,C_a)` the gauge/constraint directions.

---

## 10. Explicit local anti-symplectic lift of the reduced Janus fold

Define

\[
\boxed{
J_{loc}:
(\chi^a,C_a,Q^A,P_A)
\mapsto
(\chi^a,-C_a,-Q^A,+P_A).
}
\]

Then

\[
J_{loc}^*\Omega
=
-\sum_a dC_a\wedge d\chi^a
-\sum_A dP_A\wedge dQ^A
=-\Omega.
\]

Hence

\[
\boxed{J_{loc}^*\Omega=-\Omega.}
\]

Also

\[
\boxed{C_a=0\mapsto C_a=0}
\]

and

\[
C_a\circ J_{loc}=-C_a.
\]

The gauge vector fields satisfy

\[
X_{C_a}=\frac{\partial}{\partial\chi^a},
\]

so

\[
\boxed{(J_{loc})_*X_{C_a}=X_{C_a}.}
\]

**Status:** `PROVED_HERE`.

Therefore every regular local reduced anti-symplectic fold of the Born-Janus type admits an abstract local extension through the gauge sector with

\[
\boxed{
\text{gauge coordinate even},
\quad
\text{constraint odd},
\quad
\text{physical coordinate odd},
\quad
\text{physical momentum even}.
}
\]

**Status:** `PROVED_HERE` conditional on the local adapted-coordinate theorem.

---

## 11. What this does and does not solve

### Solved locally / abstractly

There is no local canonical obstruction to extending the reduced Born-Janus involution across a **regular first-class constraint surface** while preserving the same gauge orbits.

**Status:** `PROVED_HERE`.

This means the question

> “can an anti-symplectic physical fold coexist locally with one first-class gauge system?”

has answer

\[
\boxed{\text{yes, locally and abstractly}.}
\]

### Not solved

The coisotropic/Darboux theorem does **not** imply that the lifted constraints can be chosen as a local spacetime-covariant Cartan/Holst/ADM HDA with the desired two metric readouts.

It says nothing by itself about

- locality of the constraint densities;
- the HDA structure functions `q^{ij}`;
- Lorentz/Diff naturality of the physical readout;
- boundary/BMS charges;
- global existence of the adapted chart;
- or realistic CPT/JSG matter.

**Status:** `PROVED_HERE` as a scope limitation.

Thus it does not evade the HKT/first-jet no-go; it isolates exactly where that no-go can still bite.

---

## 12. Revised P0 obstruction

The project should no longer phrase P0 as merely

\[
\text{“does some scalar moment map exist locally?”}
\]

because at a regular coisotropic point an abstract local first-class lift can always be written in adapted coordinates, and the cross-time parity fixes the local Cartan signs.

The physically discriminating P0 is instead:

\[
\boxed{
\text{Can the local coisotropic lift be chosen so that}
}
\]

\[
\boxed{
\begin{array}{l}
\text{(i) the constraints realize the geometric HDA / Cartan-Holst algebra,}\\
\text{(ii) the two metric readouts are the required Diff/Lorentz-equivariant physical metrics,}\\
\text{(iii) the readout remains one-phase-space/nonlocal without a new canonical pair,}\\
\text{(iv) the boundary/JSG/BMS grading glues consistently?}
\end{array}
}
\]

**Status:** `CONJECTURE` as the remaining construction problem.

---

## 13. Strategic consequence

The first nonlinear mixed matter order does not produce a new independent `Omega_mix` or constraint-parity no-go. Once

\[
\boxed{
C_2\text{ even}
+\text{deck-invariant matter action}
+\text{descriptor intertwining}
}
\]

are satisfied, the Legendre parity and moment-map anti-equivariance follow.

The program should therefore stop treating

\[
\Omega_{mix},\quad H_{mix},\quad \Delta\mu
\]

as three separate knobs.

They are one Poincare-Cartan package.

The next genuinely discriminating calculation is geometric rather than purely symplectic: construct the local **HDA anchor/readout lift** of the adapted canonical map through the first nonlinear order and test whether the resulting structure functions are those of one parent spacetime metric modulo the already-derived pull-over, or whether a compact-support physical residue remains.

If that HDA-geometric lift fails, it is a true no-go for the minimal one-parent completion. If it succeeds, local classical closure is much closer to being established, with the remaining questions pushed to global/boundary and realistic matter sectors.