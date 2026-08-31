# Exact inverse-soldering anti-cotangent lift, DeWitt kinetic matching, and the remaining potential defect

**Date:** 2026-08-31

This pass studies the cleanest configuration-only readout reopened by the one-parent weakening:

\[
q_-=s^Tq_+^{-1}s.
\]

The aim is not to restore a second Einstein equation. It is to determine exactly what this inverse-soldering map does to the canonical ADM variables, the DeWitt kinetic term, the lapse, the chain-rule matter source, and the one-parent Diff grading.

The main new result is unexpectedly strong:

> The fixed-s inverse-soldering map has a unique anti-cotangent lift. Under that lift the entire ADM DeWitt momentum numerator is exactly invariant, and the only mismatch in the kinetic scalar density is the determinant Jacobian. Choosing the minus lapse pull-over to be that same Jacobian makes the kinetic Hamiltonian exactly match. The remaining gravitational defect is purely configurational: a scalar-curvature potential defect.

This is useful because a purely configurational Hamiltonian defect generates only a momentum reaction at first order in embedding transport. It is therefore compatible with the new configuration-only bulk strategy much better than the old momentum-dependent common Einstein reconstruction.

However, a fixed external soldering is not yet acceptable as a fundamental one-Diff completion. Genuine Diff/Noether closure requires the soldering to be structural/pure-gauge or otherwise constrained without adding physical DOF. The multi-fingered curvature of that implementation remains open.

All statuses follow the project vocabulary.

---

## 1. Spatial inverse-soldering map

Let `q_ij` be a positive spatial metric on a Cauchy slice and let `s_ij` be a symmetric, nondegenerate covariant soldering/pairing on the same local bundle representation. Define

\[
\boxed{
\bar q:=r_s(q)=s\,q^{-1}s.
}
\]

For matrix notation in this note, transpose signs are suppressed because `s=s^T`; the tensorial formula is the previously established

\[
\bar q=s^Tq^{-1}s.
\]

Define

\[
\boxed{A:=q^{-1}s.}
\]

Then

\[
\boxed{\bar q=A^TqA.}
\]

**Status:** prior `PROVED_HERE`.

For a physical variation at fixed soldering,

\[
\boxed{\delta\bar q=-A^T(\delta q)A.}
\]

**Status:** prior `PROVED_HERE`.

If `s` is symmetric, the configuration map is an involution:

\[
\boxed{r_s\circ r_s=I.}
\]

Indeed

\[
\bar q^{-1}=s^{-1}qs^{-1}
\]

and therefore

\[
s\bar q^{-1}s=q.
\]

**Status:** `PROVED_HERE`.

---

## 2. Unique anti-cotangent momentum lift

Use the ADM canonical one-form

\[
\boxed{\Theta=\int_\Sigma \pi^{ij}\,\delta q_{ij},}
\]

where `pi^{ij}` is the usual contravariant momentum density of weight one.

**Status:** `KNOWN_THEOREM`.

We seek the anti-cotangent lift of `r_s`, i.e. a momentum map such that

\[
\boxed{R_s^*\Theta=-\Theta.}
\]

Since

\[
\delta\bar q=-A^T\delta q A,
\]

we require

\[
\bar\pi:\delta\bar q=-\pi:\delta q.
\]

This fixes

\[
\boxed{
\bar\pi=A^{-1}\pi A^{-T}.
}
\]

In indices,

\[
\boxed{
\bar\pi^{ij}
=(A^{-1})^i{}_a(A^{-1})^j{}_b\pi^{ab}.
}
\]

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{R_s^*\Omega=-\Omega,}
\qquad
\Omega=\delta\Theta.
\]

**Status:** `PROVED_HERE`.

Because on the second sheet

\[
\bar A:=\bar q^{-1}s=s^{-1}q=A^{-1},
\]

the momentum also returns after applying the map twice:

\[
\boxed{R_s^2=I.}
\]

**Status:** `PROVED_HERE`.

Thus fixed-s inverse soldering has an exact involutive anti-symplectic phase-space lift without introducing a second canonical pair.

**Status:** `PROVED_HERE`.

---

## 3. Exact invariance of the DeWitt momentum numerator

Define the trace

\[
\pi:=q_{ij}\pi^{ij}
\]

and the standard three-dimensional ADM DeWitt numerator

\[
\boxed{
\mathcal K(q,\pi)
:=\pi^{ij}\pi_{ij}-\frac12\pi^2.
}
\]

**Status:** `KNOWN_THEOREM`.

First,

\[
\begin{aligned}
\bar\pi
&:=\bar q_{ij}\bar\pi^{ij}\\
&=\operatorname{Tr}(\bar q\bar\pi)\\
&=\operatorname{Tr}(A^Tq\pi A^{-T})\\
&=\operatorname{Tr}(q\pi)\\
&=\pi.
\end{aligned}
\]

Hence

\[
\boxed{\operatorname{tr}_{\bar q}\bar\pi=\operatorname{tr}_q\pi.}
\]

**Status:** `PROVED_HERE`.

Similarly,

\[
\operatorname{Tr}
\left[(\bar q\bar\pi)^2\right]
=
\operatorname{Tr}\left[(q\pi)^2\right].
\]

Therefore

\[
\boxed{
\bar\pi^{ij}\bar\pi_{ij}-\frac12\bar\pi^2
=
\pi^{ij}\pi_{ij}-\frac12\pi^2.
}
\]

**Status:** `PROVED_HERE` exactly.

The same congruence argument works in spatial dimension `d` with the DeWitt trace coefficient `1/(d-1)`.

**Status:** `PROVED_HERE`.

---

## 4. Determinant Jacobian and exact kinetic-density scaling

The determinant obeys

\[
\boxed{
\det\bar q
=\frac{(\det s)^2}{\det q}.
}
\]

Define

\[
\boxed{
J_s
:=\sqrt{\frac{\det\bar q}{\det q}}
=\frac{|\det s|}{\det q}.
}
\]

**Status:** `PROVED_HERE`.

Thus

\[
\sqrt{\bar q}=J_s\sqrt q.
\]

The ADM kinetic scalar density is

\[
\boxed{
\mathcal T[q,\pi]
=\frac{2\kappa}{\sqrt q}
\left(\pi^{ij}\pi_{ij}-\frac12\pi^2\right).
}
\]

**Status:** `KNOWN_THEOREM` in the present convention.

Using Section 3,

\[
\boxed{
\mathcal T[\bar q,\bar\pi]
=\frac1{J_s}\mathcal T[q,\pi].
}
\]

**Status:** `PROVED_HERE` exactly.

Consequently the lapse pull-over

\[
\boxed{
\bar N=J_sN
}
\]

makes the kinetic Hamiltonian terms exactly equal:

\[
\boxed{
\bar N\,\mathcal T[\bar q,\bar\pi]
=N\,\mathcal T[q,\pi].
}
\]

**Status:** `PROVED_HERE`.

This is a nontrivial exact bridge between the inverse-soldering determinant Jacobian and the normal/lapse descriptor.

---

## 5. The curvature potential does not match automatically

The vacuum ADM scalar is

\[
\boxed{
\mathcal H_G
=\mathcal T
-\frac{\sqrt q}{2\kappa}R[q]
}
\]

in the current sign convention.

**Status:** `KNOWN_THEOREM`.

With the kinetic-matching lapse `bar N=J_sN`, the minus curvature contribution pulled back by `R_s` is

\[
-\frac1{2\kappa}
\bar N\sqrt{\bar q}\,R[\bar q]
=
-\frac1{2\kappa}
N\sqrt q\,J_s^2R[\bar q].
\]

Therefore

\[
\boxed{
H_G[\bar N;\bar q,\bar\pi]\circ R_s
-H_G[N;q,\pi]
=-\frac1{2\kappa}
\int N\sqrt q
\left(J_s^2R[\bar q]-R[q]\right).
}
\]

**Status:** `PROVED_HERE`.

Define the exact configuration potential defect

\[
\boxed{
\mathcal V_s[q]
:=J_s^2R[r_s(q)]-R[q].
}
\]

Then the full failure of fixed-s inverse soldering to be a GR reversing symmetry, after exact kinetic matching, is **purely configurational**:

\[
\boxed{
\Delta H_s[N]
=-\frac1{2\kappa}\int N\sqrt q\,\mathcal V_s[q].
}
\]

**Status:** `PROVED_HERE`.

This recovers the earlier conclusion that fixed inverse soldering is not a generic second-vacuum-Einstein completion, but now isolates the failure into one exact potential functional.

**Status:** `PROVED_HERE` / consistency with prior `REFUTED` class.

---

## 6. Why the pure-potential defect is structurally useful

Because

\[
\Delta H_s[N]=\Delta H_s[N;q]
\]

contains no canonical momentum, its Hamiltonian vector field satisfies

\[
\boxed{
X_{\Delta H_s}q=0.
}
\]

**Status:** `PROVED_HERE`.

It changes only the conjugate momentum:

\[
\boxed{
X_{\Delta H_s}\pi
=+\frac{\delta\Delta H_s}{\delta q}
}
\]

up to the project's Hamiltonian-sign convention.

**Status:** `PROVED_HERE`.

In the one-clock autonomization theorem, the motion of a nonstationary anti-symplectic family is generated precisely by its Hamiltonian defect.

**Status:** prior `PROVED_HERE`.

Therefore the inverse-soldering candidate has a special property:

\[
\boxed{
\text{its first embedding reaction after kinetic matching is vertical in }T^*\mathrm{Met}(\Sigma).
}
\]

**Status:** `PROVED_HERE` conditionally on using the defect as the family generator.

This does **not** prove full multi-fingered closure. After the induced momentum translation develops, later transport can force additional base motion, and the Maurer-Cartan curvature still has to be checked.

**Status:** `CONJECTURE / OPEN` for full embedding transport.

---

## 7. Exact chain-rule matter source

The same inverse-soldering Jacobian gives a clean exact source law.

In spacetime notation let

\[
g_-=s^Tg_+^{-1}s,
\qquad
A=g_+^{-1}s,
\qquad
J=\sqrt{\frac{|g_-|}{|g_+|}}.
\]

For a physical variation with `delta s=0`,

\[
\delta g_-=-A^T\delta g_+A.
\]

The minus matter variation is

\[
\delta S_m^-
=\frac12\int\sqrt{|g_-|}\,
T_-^{\mu\nu}\delta g^-_{\mu\nu}.
\]

Hence

\[
\boxed{
\delta S_m^-
=-\frac12\int\sqrt{|g_+|}\,
J\,(A T_- A^T)^{\alpha\beta}
\delta g^+_{\alpha\beta}.
}
\]

**Status:** `PROVED_HERE`.

With a standard plus matter sector, the exact source seen by a variation of the parent metric on this fixed-s physical block is therefore

\[
\boxed{
T_{\rm eff}
=T_+
-J\,A T_-A^T.
}
\]

**Status:** `PROVED_HERE` under the fixed-s physical variation assumption.

At a common background

\[
s=g_0,
\qquad A=I,
\qquad J=1,
\]

this reduces to

\[
\boxed{T_{\rm eff}^{(1)}=T_+-T_-.}
\]

**Status:** `PROVED_HERE`.

This formula is a completion result derived here. It must not be labelled as a published Janus pull-over until compared equation-by-equation with the primary sources.

**Status:** scope classification.

---

## 8. Physical odd / gauge even grading from the same soldering

The map

\[
F(q,s)=s^Tq^{-1}s
\]

is natural under simultaneous pullback:

\[
\boxed{
F(\varphi^*q,\varphi^*s)
=\varphi^*F(q,s).
}
\]

**Status:** `PROVED_HERE`.

Therefore an infinitesimal parent spatial Diff gives

\[
\boxed{
D_qF[\mathcal L_\xi q]
+D_sF[\mathcal L_\xi s]
=\mathcal L_\xi\bar q.
}
\]

**Status:** `PROVED_HERE`.

By contrast, a horizontal/physical variation that holds the structural soldering fixed gives

\[
\boxed{
D_qF[\delta q]
=-A^T\delta q A.
}
\]

**Status:** prior `PROVED_HERE`.

At the common fixed point `q=s`, this becomes

\[
\boxed{
\text{physical tangent}:\ \delta\bar q=-\delta q,
\qquad
\text{gauge tangent}:\ \delta_\xi\bar q=\mathcal L_\xi\bar q.
}
\]

**Status:** `PROVED_HERE`.

Thus inverse soldering naturally realizes the project's required distinction between physical-odd and one-Diff/gauge-even directions, provided the soldering co-transforms on the gauge fiber while remaining fixed under the chosen physical horizontal variation.

**Status:** `PROVED_HERE` as a kinematic statement; existence of a globally consistent horizontal/gauge split is `CONJECTURE`.

---

## 9. External spurion is not enough

The previous section does **not** mean that one may simply insert a fixed spacetime tensor `s_{mu nu}(x)` into the action and declare full Diff gauge invariance.

If `s` is external and not varied, simultaneous tensor transformation gives only spurionic covariance. Noether's identity for the dynamical fields acquires the unfulfilled `s`-variation term.

**Status:** `KNOWN_THEOREM` / standard background-field Noether statement.

Therefore a fundamental one-Diff completion needs one of the following:

1. `s` is part of a structural doubled/Born bundle pairing rather than an external same-bundle spacetime field;
2. `s` is carried by parametrized embedding/Stueckelberg variables whose added canonical pairs are pure gauge and matched by first-class constraints;
3. `s` is an auxiliary constrained variable and a complete Dirac analysis proves that no new physical DOF survive.

**Status:** `PROVED_HERE` as an exhaustive local implementation trilemma under the present assumptions; existence of options 1--3 is `CONJECTURE`.

The recent no-go against **regular pure-gravity second-class auxiliaries** concerned the stronger class that also imposed a second generic vacuum Einstein readout equation. It does not by itself exclude an auxiliary soldering in the weakened one-parent/configuration-readout architecture.

**Status:** `PROVED_HERE` as a scope statement.

---

## 10. FLRW specialization of fixed physical soldering

Take homogeneous isotropic spatial metrics on the same constant-curvature reference tensor `gamma`:

\[
q_+=a^2\gamma,
\qquad
s=\ell^2\gamma
\]

with `ell` fixed on the physical variation.

Then

\[
\boxed{
q_-=\frac{\ell^4}{a^2}\gamma,
\qquad
\bar a=\frac{\ell^2}{a}.
}
\]

**Status:** `PROVED_HERE`.

The spatial determinant Jacobian is

\[
\boxed{
J_s=\left(\frac{\bar a}{a}\right)^3
=\frac{\ell^6}{a^6}.
}
\]

**Status:** `PROVED_HERE`.

Now compare with the displayed published matter-era Janus acceleration systems

\[
a''=-\frac{C_+}{a^2},
\qquad
\bar a''=+\frac{C_-}{\bar a^2}.
\]

**Status:** `SOURCE_JANUS` for the displayed reduced equations.

For `bar a=ell^2/a`,

\[
\boxed{
\bar a''
=-\frac{\ell^2}{a^2}a''
+\frac{2\ell^2}{a^3}(a')^2.
}
\]

Substituting the plus equation gives

\[
\boxed{
\bar a^2\bar a''
=\ell^6\left(
\frac{C_+}{a^6}
+\frac{2(a')^2}{a^5}
\right),
}
\]

which is not a positive constant `C_-` for a generic plus solution.

**Status:** `PROVED_HERE`.

Therefore a **fixed homogeneous soldering** does not reproduce the full published Janus FLRW opposite-acceleration dynamics.

**Status:** `REFUTED` for this restricted fixed-s FLRW implementation.

To reproduce a chosen pair `(a,bar a)` one would need

\[
\boxed{\ell^2\ \longrightarrow\ \sigma(t)=a(t)\bar a(t).}
\]

**Status:** `PROVED_HERE` algebraically.

But then the soldering carries nontrivial state/embedding information and its status must be derived, not postulated.

**Status:** `PROVED_HERE` as the resulting design requirement.

---

## 11. Stationary Coulomb block and hard bulk need not use the same notion of fixed soldering

The exact Schwarzschild benchmark previously gave on the spatial isotropic slice

\[
\boxed{
s_{Schw}=(1-x^2)^2I,
\qquad x=\frac{M}{2\rho}.}
\]

**Status:** prior `PROVED_HERE`.

This soldering depends on the Coulomb charge `M` and therefore is not `delta s=0` under arbitrary charge variations.

**Status:** `PROVED_HERE`.

This does not automatically invalidate the hard-bulk fixed-s source calculation because the project already found that the hard radiative block and the Coulomb/boundary canonical block have different symplectic/JSG grading.

**Status:** prior `PROVED_HERE` for the graded-block distinction; its implementation with separate soldering rules is `CONJECTURE`.

A plausible architecture is therefore:

\[
\boxed{
\text{hard compact-support structural soldering}
\oplus
\text{boundary/Coulomb charge-dependent reconstruction}.
}
\]

**Status:** `CONJECTURE`.

It must eventually be glued by a single Diff-equivariant asymptotic matching condition.

---

## 12. New P0 after this pass

Inverse soldering now satisfies an unusually large fraction of the weakened one-parent requirements:

- configuration-only physical bulk readout: `PROVED_HERE` by construction;
- exact physical odd tangent at the common point: `PROVED_HERE`;
- gauge-even one-Diff tangent when `s` co-transforms: `PROVED_HERE`;
- exact chain-rule minus source with determinant pull-over: `PROVED_HERE`;
- anti-symplectic involutive cotangent lift: `PROVED_HERE`;
- exact DeWitt kinetic numerator invariance: `PROVED_HERE`;
- exact kinetic lapse reaction `N_- = J_s N_+`: `PROVED_HERE`;
- remaining fixed-map GR mismatch isolated to a pure configuration potential defect: `PROVED_HERE`;
- generic second vacuum Einstein equation: **not imposed** in the new branch;
- full Diff/Noether status of `s`: `CONJECTURE`;
- multi-fingered normal-equivariance / Maurer-Cartan flatness: `CONJECTURE`;
- published FLRW dynamics for fixed homogeneous `s`: `REFUTED`.

The next decisive calculation is therefore no longer the algebraic inverse map. It is the **soldering-origin and normal-transport problem**:

\[
\boxed{
\text{Can }s\text{ be realized as structural/pure-gauge data so that}
\mathfrak E_{-,N}=0
\text{ and }
P_{phys}\widehat{\mathfrak F}_{N,M}=0
?}
\]

If yes, inverse soldering becomes a serious one-parent nonlinear candidate. If no, the weakened configuration-only branch is strongly constrained or closed.
