# Published Janus equations: FLRW nonredundancy and characteristic-cone no-go

**Date:** 2026-09-05

## Executive result

The previous note established a variational rank theorem: if two metric variations are constrained by one conjugacy relation, the restricted action yields one projected Euler equation, not two independent metric equations unless a separate redundancy theorem exists.

This note tests the only possible rescue:

\[
\boxed{\text{Could the two published Janus metric equations actually be functionally redundant?}}
\]

Two independent tests say **no** in the regular local interpretation.

### Result A — explicit FLRW witness

In the published JCM reduction, the two scale factors `a(t)` and `b(t)` satisfy distinct gravitational evolution equations. The generalized global energy `E` is shared, but no local relation `b=F(a)` is supplied by the field equations. At a fixed regular time, the value of `a` does not determine the value of `b`; the two first-order Friedmann equations determine their velocities separately from their respective current values.

Therefore the minus FLRW equation is not a differential consequence of the plus FLRW equation plus the single global-energy relation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

### Result B — characteristic-cone theorem

At field level, the principal symbol of the physical TT linearization of each Einstein operator is controlled by its own metric null cone:

\[
\boxed{\sigma_2(DG[g_\sigma])(k)|_{TT}\propto g_\sigma^{\alpha\beta}k_\alpha k_\beta.}
\]

If the minus equation were a **regular local differential consequence** of the plus equation on a one-state conjugacy manifold, with an invertible regular tangent map on physical TT directions, then their characteristic varieties would have to coincide.

For Lorentzian metrics in dimension at least three, equality of null cones implies conformal equivalence.

Hence regular local redundancy requires

\[
\boxed{g_-=\Omega^2 g_+}
\]

on the relevant background patch.

But the published Janus cosmological metrics are generically not conformal. In the 2021 common-chronological-marker form,

\[
 ds_+^2=-dx_0^2+a^2(x^0)\,\gamma_{ij}dx^idx^j,
\]

\[
 ds_-^2=-dx_0^2+b^2(x^0)\,\gamma_{ij}dx^idx^j,
\]

so conformality with the same unit time coefficient requires `a=b`. The published model explicitly evolves `a` and `b` differently.

Therefore:

\[
\boxed{
\texttt{REFUTED: the two published Janus Einstein-type equations are generically redundant through a regular local one-state conjugacy relation preserving the physical TT principal symbol.}
}
\]

This does not exclude a **nonlocal/history/Moller intertwiner** between the two equations. But such an intertwiner is additional structure not supplied by the 2015 constrained variation and, as already proved, it leaves the nonlinear off-shell second jet underdetermined unless another selector is added.

The combined conclusion is now sharp:

\[
\boxed{
\text{published two-equation JCM}
+\text{one gravitational state}
+\text{regular local conjugacy}
}
\]

cannot all be retained as stated on generic nonconformal backgrounds.

At least one element must change:

1. keep the two published equations and accept a genuinely two-metric gravitational configuration before an explicit DOF-reducing mechanism;
2. keep one gravitational state and replace the pair by one parent chain-rule equation, recovering published reduced equations only where they become consequences;
3. add a genuinely nonlocal/history redundancy operator and then supply an independent off-shell selector.

---

## 1. Source equations used

The 2021 Janus paper writes two coupled Einstein-type equations for metrics `g` and `h`:

\[
G[g]=\chi\left[T_+ + V\sqrt{h/g}\,(\text{pull-over})T_-\right],
\]

\[
G[h]=-\bar\chi\left[T_- + W\sqrt{g/h}\,(\text{pull-over})T_+\right].
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The same paper introduces two FLRW metrics with a common chronological coordinate and independent scale factors `a` and `b`.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

In its dust reduction the generalized energy relation is

\[
\boxed{\rho_+c_+^2a^3+\rho_-c_-^2b^3=E=\mathrm{const}.}
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

The reduced Friedmann-type equations include separate first-order equations of the schematic form

\[
\boxed{\dot a=F_+(a;E),\qquad \dot b=F_-(b;E),}
\]

with opposite source signs.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

---

## 2. FLRW local-initial-data test

Fix a regular time `t0` and a fixed allowed global energy `E`.

The plus Friedmann equation gives

\[
\dot a(t_0)=F_+(a_0;E)
\]

once

\[
a_0:=a(t_0)
\]

is chosen in its regular domain.

Likewise the minus Friedmann equation gives

\[
\dot b(t_0)=F_-(b_0;E)
\]

once

\[
b_0:=b(t_0)
\]

is chosen in its regular domain.

The shared number `E` does not impose

\[
b_0=F(a_0)
\]

for any published local function `F`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

by inspection of the reduced equations.

Therefore one may choose two nearby regular values `b_0` and `b_0+delta b_0` while keeping the same `a_0` and `E`; the plus equation and its local solution are unchanged, whereas the minus solution changes.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is enough to show that the minus reduced equation is not generated as a local differential consequence of the plus reduced equation plus the single global-energy relation.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

A later imposed synchronization of integration constants or boundary data can select a subfamily, but that is an **additional boundary condition**, not a local Euler-equation redundancy.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 3. Bianchi identities do not eliminate the second metric equation

For each metric separately,

\[
\boxed{\nabla^{(\sigma)}_\mu G^{(\sigma)\mu}{}_\nu=0}
\]

is an identity.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

In FLRW, this identity relates the two Friedmann components for a **given metric** to the corresponding continuity/source-balance equation. It does not turn the equation for `b` into the equation for `a`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus Bianchi reduces redundancy *within each Einstein system* but does not supply a cross-metric redundancy theorem.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The generalized global-energy relation likewise supplies one scalar source relation; it does not identify the two metric initial values.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 4. Field-level principal symbols

Consider a background solution `(g_+,g_-,psi_+,psi_-)` and linearize the two metric equations.

After standard gauge fixing, or equivalently after restriction to physical TT polarizations, the principal symbol of the linearized Einstein operator is

\[
\boxed{
\sigma_2(DG[g_\sigma])(x,k)|_{TT}
=-\frac12\,g_\sigma^{\alpha\beta}(x)k_\alpha k_\beta\,I_{TT}
}
\]

up to convention-dependent overall factors.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

The cross-source terms in the published equations are algebraic in the stress tensors, determinant ratios and pull-over maps at the level of the displayed JCM equations, so they do not alter the pure spin-2 second-derivative principal symbol unless an additional derivative-dependent pull-over dynamics is introduced.

Status:

\[
\boxed{\texttt{SOURCE_JANUS + PROVED_HERE}}
\]

for the displayed class.

Hence the physical characteristic set of the plus metric equation is

\[
\boxed{\mathcal N_+=\{k\neq0:g_+^{\alpha\beta}k_\alpha k_\beta=0\},}
\]

and similarly

\[
\boxed{\mathcal N_-=\{k\neq0:g_-^{\alpha\beta}k_\alpha k_\beta=0\}.}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

---

## 5. Regular local redundancy lemma

Assume there exists a regular local one-state conjugacy and a local differential identity making the minus equation a consequence of the plus equation plus gauge/matter identities.

On the physical TT quotient, write schematically

\[
\boxed{D\mathcal E_-\,J_1=\mathcal R\,D\mathcal E_+}
\tag{1}
\]

at principal order, where:

- `J_1` is the tangent map between the physical TT metric perturbations;
- `R` is the redundancy/intertwining differential operator;
- both principal symbols are regular and invertible on the physical TT fibre away from ordinary gauge degeneracies.

Status: hypothesis of regular local functional redundancy.

Taking principal symbols yields

\[
\boxed{
\sigma(D\mathcal E_-)(k)\,\sigma(J_1)(k)
=\sigma(\mathcal R)(k)\,\sigma(D\mathcal E_+)(k).
}
\tag{2}

If `sigma(J_1)` and `sigma(R)` are regular/invertible on the physical TT fibre, then a zero of the plus physical principal symbol is a zero of the minus physical principal symbol and conversely.

Therefore

\[
\boxed{\mathcal N_+=\mathcal N_-.}
\tag{3}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the characteristic-cone consequence of regular local redundancy.

---

## 6. Equality of Lorentzian null cones implies conformality

For two nondegenerate Lorentzian quadratic forms in dimension `n>=3`, equality of their null cones implies that they differ by a nonzero scalar factor.

Thus

\[
\boxed{\mathcal N_+=\mathcal N_-}
\]

implies locally

\[
\boxed{g_-=\Omega^2 g_+.}
\]

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

For two metrics with the same time orientation and ordinary Lorentzian signature, the physically relevant factor is positive on the patch.

Status: `KNOWN_THEOREM`.

---

## 7. Published FLRW metrics violate generic conformality

The 2021 JCM uses a common chronological coordinate and writes, schematically,

\[
\boxed{
ds_+^2=-dx_0^2+a^2(x^0)\gamma_{ij}dx^idx^j,
}
\]

\[
\boxed{
ds_-^2=-dx_0^2+b^2(x^0)\gamma_{ij}dx^idx^j.
}
\]

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

If

\[
g_-=\Omega^2 g_+,
\]

comparison of the time-time components gives

\[
\boxed{\Omega^2=1.}
\]

Then comparison of the spatial components requires

\[
\boxed{b^2=a^2.}
\]

For positive scale factors,

\[
\boxed{b=a.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

But the published equations evolve `a` and `b` differently, and their purpose is precisely to allow distinct metric sectors.

Status:

\[
\boxed{\texttt{SOURCE_JANUS}}.
\]

Therefore generic JCM FLRW backgrounds are not conformally related.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The later formulation with independent `c_+`,`c_-` is conformal only if

\[
\frac{c_-^2}{c_+^2}=\frac{b^2}{a^2},
\]

which is again an additional special relation not imposed generically by the published coupled equations.

Status: `PROVED_HERE`.

---

## 8. Characteristic-cone no-go

Combine Sections 5--7.

Regular local functional redundancy of the two physical spin-2 equations requires common characteristic cones.

Common characteristic cones require conformal metrics.

Generic published Janus cosmological backgrounds have distinct, nonconformal metrics.

Therefore:

\[
\boxed{
\texttt{REFUTED: generic published Janus two-metric field equations are related by a regular local one-state redundancy operator with invertible physical TT tangent.}
}
\]

Status:

\[
\boxed{\texttt{REFUTED}}.
\]

---

## 9. Matter and Bianchi cannot repair the principal-symbol mismatch

The Bianchi identities are differential identities associated with gauge degeneracy. After passage to physical TT directions, they do not change the spin-2 characteristic polynomial.

Status: `KNOWN_THEOREM`.

Independent minimally coupled matter equations have their own characteristic structures. They cannot turn `g_+`'s spin-2 null cone into `g_-`'s null cone without derivative mixing that modifies the gravitational principal system.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

under exact-minimal independent matter and the displayed algebraic cross-source assumptions.

Thus adding “plus Bianchi + both matter equations” does not remove the cone obstruction.

Status: `PROVED_HERE`.

---

## 10. The nonlocal escape

A nonlocal/history map can intertwine two hyperbolic operators with different instantaneous characteristic metrics through their solution spaces. Cross-Moller maps are an explicit project example.

Status: prior `PROVED_HERE` on tested radiative patches.

Such an intertwiner is not a regular finite-jet same-slice redundancy operator and therefore escapes Section 8.

Status: `PROVED_HERE`.

However:

1. it is additional completion structure not derived from the 2015 bivariation alone;
2. ordinary retarded single-history variation has the advanced-adjoint obstruction;
3. symmetric/two-boundary Green prescriptions remain possible;
4. the off-shell second normal jet is nonunique, so the healthy scalar coefficient `mu` is not selected.

Status: prior `PROVED_HERE` / `REFUTED` results.

Therefore nonlocality avoids the local redundancy no-go but does not restore a unique published two-equation derivation.

Status: `PROVED_HERE`.

---

## 11. Precise fork for a completion

The combined 2015 constrained-variation theorem and the present nonredundancy theorem leave three mathematically distinct choices.

### Route A — retain published pair as fundamental

Treat `g_+` and `g_-` as independently varied gravitational metrics at the fundamental level.

Then an explicit constraint/gauge mechanism must remove any unwanted relative spin-2 pair and must be checked through Hamiltonian DOF counting and stability.

Status: logical route; known naive two-EH implementations already `REFUTED`.

### Route B — one gravitational state

Use one parent state `z` and two readouts. The fundamental gravitational equation is the chain-rule projected equation

\[
\boxed{E_z+(Dg_+)^\dagger\Pi_++(Dg_-)^\dagger\Pi_-=0.}
\]

The historical Janus pair can then survive only as reduced consequences on special solution sectors, not as two independently derived Euler equations.

Status: current completion `CONJECTURE`; chain-rule structure `PROVED_HERE`.

### Route C — nonlocal redundancy

Use history/Moller/Peierls intertwiners to map one equation's solution space to the other.

This requires extra boundary/nonlocal structure and an independent selector of the off-shell extension.

Status: reduced patches `PASS`; full completion `CONJECTURE` and underdetermined.

---

## 12. Current verdict

The hoped-for rescue

> “the two published metric equations are really only one equation written twice on a conjugacy manifold”

fails in the regular local interpretation.

There is already an explicit reduced witness in FLRW, and the full physical principal symbols give a generic cone obstruction.

Therefore:

\[
\boxed{
\texttt{REFUTED: published two-equation Janus + one gravitational state + regular local redundancy, on generic nonconformal backgrounds.}
}
\]

This is currently the cleanest completion no-go in the project because it is anchored simultaneously in:

- the published 2015 constrained-variation idea;
- the published later two-FLRW dynamics;
- standard variational rank;
- standard hyperbolic characteristic geometry.

It does **not** refute the published Janus equations as a phenomenological coupled system. It refutes a specific stronger interpretation: that they are both independently obtained from one conjugate gravitational degree of freedom by an ordinary regular local variational construction.

---

## 13. Recommended research decision

Do not continue trying to prove local redundancy of the published pair.

The useful project endpoint is now close enough to formulate as a theorem package:

1. constrained bivariation gives one projected Euler equation;
2. the published two equations are not generically locally redundant;
3. regular local same-slice one-state readouts cannot realize gauge-even/TT-odd grading;
4. nonlocal reduced readouts can realize the grading without a second graviton on tested patches, but their off-shell second jet is underdetermined;
5. natural audited Janus/Souriau/Born selectors either do not fix that jet or select scalar-unstable representatives in the tested family.

The next productive step should therefore be **consolidation and theorem-audit**, not another rescue construction: try to break each of these five statements, identify the weakest assumption in each, and prepare a concise technical memorandum for Jean-Pierre Petit.