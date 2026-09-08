# Homogeneous one-coordinate universality no-go and the global-charge-labelled escape

**Date:** 2026-09-08

## Purpose

The previous compact-CMC pass showed that the homogeneous scalar zero mode is not automatically excluded by the flat `Delta^{-1}` clock problem.  It also constructed an explicit homogeneous canonical pair

\[
(Q_0,P_0)
\]

inside the single ADM gravitational phase space and extended the local anti-symplectic grading

\[
j_0(Q_0,P_0)=(-Q_0,+P_0).
\]

The next question is harder and more directly tied to published Janus cosmology:

> can **one universal configuration-only homogeneous gravitational coordinate** reconstruct both published Janus FLRW scale factors at finite amplitude for the whole dust/radiation equation family?

The answer is negative under a precise and minimal set of assumptions.

The obstruction is not the old reciprocal-FLRW branch.  It is more general: the two published Friedmann equations carry the same conserved global energy `E` with **opposite source signs**.  A universal real configuration-only map `b=F(a)` cannot conjugate both equations for an open interval of `E`, because the coefficient of `E` would have to be simultaneously positive and negative after multiplication by the square `F'(a)^2`.

For each *fixed* `E`, however, a local orbit embedding exists.  Thus the precise escape is to allow the homogeneous readout/synchronization to be labelled by the conserved global Janus charge `E` (and by a synchronization constant), or to permit physical homogeneous momentum dependence.  The first escape is matter/global-charge dependent and therefore lies outside the current strict matter-independent readout class; the second leaves the configuration-only class.

This gives a clean no-go plus the minimal assumptions that must be relaxed.

---

## 1. Published Janus homogeneous input

The 2021 Janus cosmological paper uses two FLRW metrics with a common chronological marker and two independent scale factors `a` and `b`.  In the dust regime the generalized conservation law is

\[
\boxed{
E=\rho_+c_+^2a^3+\rho_-c_-^2b^3=\text{const}.}
\]

Status: `SOURCE_JANUS` (Petit--d'Agostini--Debergh 2021, dust compatibility relation).

The corresponding first-order Friedmann equations are written in the paper, up to notation, as

\[
\boxed{
\dot a
=c_+\sqrt{-k_+ - \mu_+\frac{E}{a}},
\qquad
\dot b
=c_-\sqrt{-k_- + \mu_-\frac{E}{b}},
}
\]

where

\[
\mu_\pm>0
\]

collect the positive constants `8 pi G/(3 c_pm^4)` in the paper's convention.

Status: `SOURCE_JANUS`; the only property used below is the **opposite sign of the `E` terms**.

The paper also gives the corresponding acceleration equations with opposite source signs,

\[
\boxed{
\frac{\ddot a}{a}\propto-\frac{E}{a^3},
\qquad
\frac{\ddot b}{b}\propto+\frac{E}{b^3},
}
\]

with the precise `c_+`,`c_-` normalization fixed by the source convention.

Status: `SOURCE_JANUS`.

In the radiation regime the compatibility relation changes to

\[
\boxed{
E=\rho_{r,+}c_+^2a^4+\rho_{r,-}c_-^2b^4=\text{const},
}
\]

and the two Friedmann equations again contain opposite `E` signs.

Status: `SOURCE_JANUS`.

No statement in this note attributes the one-parent construction below to the published papers.

---

## 2. Strict homogeneous one-parent configuration-only ansatz

Assume one homogeneous reduced gravitational configuration variable

\[
\boxed{Q\in I\subset\mathbb R}
\]

and two positive physical scale-factor readouts

\[
\boxed{
a=A(Q),
\qquad
b=B(Q),
}
\]

with

\[
A'(Q)\ne0,
\qquad
B'(Q)\ne0
\]

on the local patch.

Status: construction / current strict homogeneous configuration-only class.

Then locally one can eliminate `Q` and write

\[
\boxed{b=F(a),\qquad F:=B\circ A^{-1}.}
\]

Status: `PROVED_HERE` by the inverse function theorem.

This is a purely kinematical statement.  It does not depend on the form of the parent Hamiltonian.

Therefore every trajectory of the one-coordinate construction obeys

\[
\boxed{
\dot b=F'(a)\dot a
}
\]

with respect to any common parent time parameter for which both readouts are evaluated.

Status: `PROVED_HERE`.

If the two own-sheet lapse factors differ by a real nonzero ratio `lambda(a)`, the squared relation becomes

\[
\boxed{
\left(\frac{db}{d\tau_-}\right)^2
=\frac{F'(a)^2}{\lambda(a)^2}
\left(\frac{da}{d\tau_+}\right)^2,
}
\]

so a real lapse reorientation cannot change the sign argument below because only `lambda^2` enters.

Status: `PROVED_HERE`.

---

## 3. Dust universality equation

Demand that the **same universal readout `F`**, independent of the matter/global integration constant `E`, reproduce the published dust Friedmann pair for an open interval of `E`.

Substituting the published equations into

\[
\dot b^2=F'(a)^2\dot a^2
\]

gives

\[
\boxed{
F'(a)^2c_+^2
\left(
-k_+-\mu_+\frac{E}{a}
\right)
=
 c_-^2
\left(
-k_-+\mu_-\frac{E}{F(a)}
\right).
}
\]

Status: `PROVED_HERE` from the ansatz plus the published dust equations.

Because `F` is assumed independent of `E`, equality on an open interval of `E` implies equality of the coefficients of `E`:

\[
\boxed{
-\frac{F'(a)^2c_+^2\mu_+}{a}
=
+\frac{c_-^2\mu_-}{F(a)}.
}
\]

Status: `PROVED_HERE`.

But on the physical scale-factor domain

\[
a>0,
\qquad
F(a)>0,
\qquad
c_\pm^2>0,
\qquad
\mu_\pm>0,
\qquad
F'(a)^2\ge0,
\]

the left-hand side is non-positive and the right-hand side is strictly positive whenever `F' != 0`.

Hence no real solution exists.

Therefore

\[
\boxed{
\texttt{REFUTED: a universal matter-independent configuration-only one-coordinate homogeneous readout reproduces the full published Janus dust Friedmann family for an open range of }E.
}
\]

Status: `REFUTED` / `PROVED_HERE` under the declared assumptions.

This no-go does **not** require equal curvatures, equal light speeds, reciprocal scale factors, or a particular parent gravitational kinetic term.

---

## 4. Real lapse/antichrony does not repair the universality sign

Allow a real nonzero relative descriptor/lapse factor

\[
\lambda(a,E?)
\]

between the two sheet times.

If `lambda` is universal and matter-independent, the squared compatibility condition is

\[
\frac{F'(a)^2}{\lambda(a)^2}c_+^2
\left(
-k_+-\mu_+\frac{E}{a}
\right)
=
 c_-^2
\left(
-k_-+\mu_-\frac{E}{F(a)}
\right).
\]

The coefficient of `E` still has opposite signs because

\[
\lambda^2>0.
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\texttt{REFUTED: a universal real lapse pull-over, including an antichronous sign, rescues the configuration-only one-coordinate dust family.}
}
\]

Status: `REFUTED` under matter-independent `lambda`.

A lapse factor that depends explicitly on `E` escapes this argument but is then a **global-charge/matter-dependent descriptor**, outside the present strict universal readout/descriptor class.

Status: scope statement.

---

## 5. Radiation universality no-go

The published radiation compatibility relation is

\[
E=\rho_{r,+}c_+^2a^4+\rho_{r,-}c_-^2b^4.
\]

Status: `SOURCE_JANUS`.

The corresponding first Friedmann equations have the schematic source structure

\[
\boxed{
\dot a^2+k_+
=+\alpha_+\frac{E}{a^2},
\qquad
\dot b^2+k_-
=-\alpha_-\frac{E}{b^2},
}
\]

or the same equations with both displayed signs reversed depending on the convention for the negative Einstein constant; the crucial invariant fact is that the `E` coefficients are opposite.

Status: `SOURCE_JANUS` for the equations; convention-independent sign opposition extracted from them.

For a universal `b=F(a)`, coefficient matching in `E` gives

\[
\boxed{
F'(a)^2\frac{\alpha_+}{a^2}
=-\frac{\alpha_-}{F(a)^2}
}

up to multiplication by positive lapse/light-speed squares.

Status: `PROVED_HERE`.

Again the two sides have opposite signs on the positive scale-factor domain.

Therefore

\[
\boxed{
\texttt{REFUTED: the same universal matter-independent configuration-only one-coordinate readout reproduces the full published radiation Friedmann family for an open range of }E.
}
\]

Status: `REFUTED` under the same assumptions.

Thus the obstruction is not peculiar to dust.

---

## 6. Generic solution-space mismatch even at fixed `E`

Fix one admissible value of `E` and choose definite square-root branches.  Write the published autonomous equations as

\[
\boxed{
\dot a=v_+(a;E),
\qquad
\dot b=v_-(b;E).
}

Status: `SOURCE_JANUS` rewritten in autonomous notation.

Define local time-of-flight functions

\[
\boxed{
\mathcal T_+(a;E)
:=\int^a\frac{d\alpha}{v_+(\alpha;E)},
\qquad
\mathcal T_-(b;E)
:=\int^b\frac{d\beta}{v_-(\beta;E)}.
}

Status: definition.

The general local solutions are

\[
\mathcal T_+(a;E)=t-\tau_+,
\qquad
\mathcal T_-(b;E)=t-\tau_-.
\]

Status: `PROVED_HERE` by quadrature.

Eliminating `t` gives the orbit relation

\[
\boxed{
\mathcal T_-(b;E)-\mathcal T_+(a;E)
=\Delta\tau,
\qquad
\Delta\tau:=\tau_+-\tau_-.
}
\]

Status: `PROVED_HERE`.

The common time translation shifts `tau_+` and `tau_-` equally, so the relative synchronization constant `Delta tau` is invariant under that common reparametrization.

Status: `PROVED_HERE`.

Therefore at fixed `E` the published pair contains a one-parameter family of trajectories in the `(a,b)` plane, labelled by `Delta tau`, unless an additional synchronization/boundary condition is imposed.

Status: `PROVED_HERE` for the autonomous equation family.

A fixed one-coordinate readout `b=F(a)` selects at most one such orbit.

Hence

\[
\boxed{
\texttt{REFUTED: a single fixed configuration-only embedding reproduces the entire fixed-}E\texttt{ solution family without an extra synchronization rule.}
}
\]

Status: `REFUTED` under the declared notion of reproducing the whole equation family.

This does **not** prevent reproducing one selected physical Janus cosmological history.

---

## 7. Fixed-`E` local orbit embedding exists

For one fixed `E` and one chosen synchronization leaf, the required embedding obeys the first-order ODE

\[
\boxed{
F_E'(a)
=\sigma\,
\frac{v_-(F_E(a);E)}{v_+(a;E)},
\qquad
\sigma=\pm1,
}
\]

where the sign includes the chosen time/orientation branch.

Status: `PROVED_HERE`.

On every region where the right-hand side is real, smooth and locally Lipschitz in `F_E`, the initial-value problem

\[
F_E(a_*)=b_*
\]

has a unique local solution.

Status: `KNOWN_THEOREM` (Picard--Lindelof) applied here.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: a one-coordinate configuration-only model can locally reproduce one selected published Janus homogeneous trajectory at one fixed }E.
}
\]

This is an existence statement for an **orbit embedding**, not yet a universal completion.

If the published acceleration equations are the compatibility derivatives of the first Friedmann equations and the conserved `E` relation on the chosen regime, they are automatically reproduced along the embedded orbit.

Status: `PROVED_HERE` conditional on the published compatibility relation used to derive them.

---

## 8. Why this fixed-`E` construction is not yet satisfactory

The published conserved quantity is

\[
E=E[\text{matter densities},a,b].
\]

Status: `SOURCE_JANUS`.

If the physical metric readout is promoted from

\[
F(a)
\]

to

\[
F_E(a),
\]

then its finite-amplitude form depends on a global matter/gravity conserved charge.

Status: `PROVED_HERE` as the direct meaning of the notation.

This violates the current strict principle that the two physical metrics are reconstructed from the **gravitational parent state alone** and that cross-sources arise by chain rule rather than by direct matter dependence of the readout.

Status: conflict with the declared project architecture.

Therefore the `E`-labelled orbit construction is classified as

\[
\boxed{\texttt{CONJECTURE / minimal global-charge escape, not part of the current strict class}.}
\]

It may nevertheless be worth testing because `E` is conserved and global, so it could act as a superselection/Casimir label rather than a new local field.

Status: `CONJECTURE`.

---

## 9. The anti-symplectic deck adds an involution constraint

In the strongest homogeneous version of the surviving architecture,

\[
\boxed{
a=A(Q),
\qquad
b=A(-Q).
}

Status: current local deck construction.

Where `A` is invertible, the induced relation

\[
F=A\circ(-I)\circ A^{-1}
\]

satisfies

\[
\boxed{F\circ F=I.}
\]

Status: `PROVED_HERE`.

At a deck fixed point `Q=0`,

\[
\boxed{F(a_*)=a_*,
\qquad
F'(a_*)=-1.}
\]

Status: `PROVED_HERE`.

Thus an exact finite-amplitude Janus orbit that is to be represented by the **same embedding with `Q -> -Q`** must lie on an involutive relation in scale-factor space.

Status: `PROVED_HERE` as a necessary condition.

The published Friedmann equations do not themselves impose such an algebraic involution; they provide the differential evolution plus the generalized conservation law.

Status: `SOURCE_JANUS` / `PROVED_HERE` comparison.

Therefore an involutive synchronization relation would be an **additional completion principle**, not something already contained in the published FLRW equations.

Status: `PROVED_HERE` as source/completion distinction.

---

## 10. Midpoint/relative variables make the freedom transparent

Write homogeneous logarithmic scale factors as

\[
\alpha_+:=\log a,
\qquad
\alpha_-:=\log b.
\]

Define

\[
\boxed{
Q:=\frac12(\alpha_+-\alpha_-),
\qquad
C:=\frac12(\alpha_++\alpha_-).
}

Status: definition.

Then

\[
\boxed{
a=e^{C+Q},
\qquad
b=e^{C-Q}.}
\]

The anti-symplectic exchange `Q -> -Q` is compatible with one configuration variable only if

\[
\boxed{C=C(Q)\text{ is even}.}
\]

Status: `PROVED_HERE`.

This is the homogeneous scalar analogue of the project's nonlinear language

\[
g_\pm=g_0e^{\pm X}.
\]

Status: `PROVED_HERE` as identification of variables.

The old exact reciprocal branch corresponds to constant `C`, whereas the current architecture allows nontrivial even `C(Q)`.

Thus

\[
\boxed{
\texttt{REFUTED: one homogeneous anti-symplectic coordinate implies exact reciprocal scale factors.}
}
\]

Status: previous/current `REFUTED`.

However the universality no-go above shows that allowing arbitrary even `C(Q)` is still insufficient to reproduce the **whole varying-`E` published equation family** without additional `E`/momentum dependence.

Status: `PROVED_HERE`.

---

## 11. Minimal escape hierarchy

The no-go identifies the assumptions that can be relaxed, in increasing structural cost.

### Escape A -- select one synchronization leaf

Impose a boundary/PT/midpoint condition that fixes

\[
\Delta\tau=\Delta\tau_*(E)
\]

and regard only that selected cosmological solution as physical.

Status: `CONJECTURE`.

This adds no local canonical pair but does not reproduce the full published equation family.

### Escape B -- global-charge-labelled embedding

Allow

\[
\boxed{a=A(Q;E),\qquad b=B(Q;E)}
\]

with `E` a conserved global superselection label.

Status: `CONJECTURE`.

This can reproduce a fixed-`E` orbit family after a synchronization prescription, but it violates strict matter-independent readout unless `E` is reinterpreted as a parent global charge/Casimir.

### Escape C -- physical homogeneous momentum dependence

Allow

\[
\boxed{a=A(Q,P),\qquad b=B(Q,P).}
\]

Then the map from one canonical pair to `(a,b)` can have rank two and the algebraic `b=F(a)` obstruction disappears.

Status: `PROVED_HERE` kinematically / `CONJECTURE` as a viable completion.

This is the **minimal local phase-space escape** that keeps one gravitational canonical pair but abandons the configuration-only physical readout assumption.  It must be retested for descriptor closure, geodesic interpretation, Hamiltonian stability and covariance.

### Escape D -- add a second gravitational pair

This trivially removes the rank-one readout obstruction.

Status: `PROVED_HERE` kinematically.

But it conflicts with the project's one-graviton architecture and risks reintroducing the second spin-2/ghost problem.  It is therefore not preferred.

---

## 12. Consequence for the current Born--Janus program

The local nonzero-mode reference-leaf construction has survived through second-order closure, rank, primary TT kinetic, principal-symbol and weak-source tests in its declared class.

Status: previous `PROVED_HERE`.

The homogeneous finite-amplitude test now reveals a **different kind of obstruction**:

\[
\boxed{
\text{one universal configuration-only homogeneous coordinate}
\not\Rightarrow
\text{full Janus two-scale-factor equation family}.}
\]

Status: `PROVED_HERE` / `REFUTED` for the universal strict class.

This does **not** refute the one-parent architecture itself.  It refutes the stronger assumption that the homogeneous physical readouts remain universal functions of a single configuration coordinate alone at finite amplitude while reproducing the full published Janus family for varying global energy.

Status: scope correction.

The minimal next test is therefore not to add another spin-2.  It is to test whether a controlled homogeneous phase-space or global-charge extension can be made compatible with the already successful local reference-leaf construction.

Status: research prioritization.

---

## 13. Next falsification target

Two branches should now be computed in parallel conceptually, while retaining strict status separation.

### Branch H1 -- global-charge/Casimir completion

Treat `E` as a conserved parent label and solve explicitly

\[
F_E'(a)=\sigma\frac{v_-(F_E(a);E)}{v_+(a;E)}
\]

for the published dust branch, then test whether the resulting family can be written in the anti-symplectic midpoint form

\[
\alpha_\pm=C_E(Q)\pm Q
\]

with `C_E` even and with a PT/JSG synchronization condition fixing the remaining integration constant.

Status: `OPEN`.

A failure of involutivity/even-midpoint compatibility would rule out the global-charge escape inside the exact deck class.

### Branch H2 -- homogeneous momentum-dependent readout

Allow

\[
\alpha_\pm=A_\pm(Q,P)
\]

only for the homogeneous/global mode and derive the modified one-dimensional descriptor/constraint algebra.  Then determine whether this phase-space dependence can be interpreted as a canonical change of homogeneous variables rather than a new metric degree of freedom.

Status: `OPEN`.

If it requires a genuinely independent second canonical pair, the one-parent program fails at finite-amplitude homogeneous Janus matching.  If it closes with the same pair, it is the strongest currently visible escape.

---

## Claim-status summary

- `SOURCE_JANUS`: dust compatibility gives one conserved global `E` and two first-order FLRW equations whose `E` source terms have opposite signs.
- `SOURCE_JANUS`: radiation compatibility likewise gives a conserved `E` with opposite source signs in the two Friedmann equations.
- `PROVED_HERE`: one universal configuration-only homogeneous coordinate implies a fixed algebraic relation `b=F(a)` and `dot b=F' dot a`.
- `REFUTED`: such a universal matter-independent real `F` reproduces the full published Janus dust Friedmann family on an open interval of `E`.
- `REFUTED`: a universal real lapse/antichronous pull-over repairs that sign obstruction.
- `REFUTED`: the same universal configuration-only class reproduces the full radiation family for an open interval of `E`.
- `PROVED_HERE`: at fixed `E`, the published two-scale-factor autonomous system has a relative synchronization constant `Delta tau`; one fixed embedding selects at most one synchronization leaf.
- `PROVED_HERE`: for fixed `E` and a chosen synchronization leaf, a local orbit embedding `F_E` exists wherever the velocity-ratio ODE is regular.
- `CONJECTURE`: `E` may be admitted as a global superselection/Casimir label of the readout without introducing a new local field.
- `PROVED_HERE`: the exact deck form `a=A(Q), b=A(-Q)` implies an involutive scale-factor relation `F^2=I`.
- `PROVED_HERE`: midpoint variables `alpha_pm=C(Q) +/- Q` show that the deck does not force exact reciprocal FLRW; only the common midpoint must be even.
- `PROVED_HERE`: allowing homogeneous physical momentum dependence `a,b=A(Q,P)` removes the rank-one algebraic obstruction kinematically while retaining one canonical pair.
- `OPEN`: global-charge-labelled involutive embedding for the published dust branch; homogeneous momentum-dependent closure; matching to published finite-amplitude Janus cosmology without adding a second gravitational pair.
