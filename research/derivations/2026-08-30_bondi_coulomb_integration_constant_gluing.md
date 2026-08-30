# Bondi/Coulomb gluing: odd integration constant, even flux backreaction

**Date:** 2026-08-30

This pass addresses the apparent clash between:

- the physical stationary Coulomb readout `M -> -M`;
- the hard radiative fold with positive news norm;
- the Bondi equation, whose `N^2` term forces a common/even 2PM mass correction;
- and the JSG-inspired desire for an odd Coulomb/Poincare charge label.

The key resolution is that the **instantaneous Bondi mass on a cut is not the same object as the Coulomb integration constant/ADM-type total charge**. The former contains accumulated hard flux and therefore has mixed perturbative parity. The latter can remain sheet-odd.

This makes the nonlinear hard/Coulomb gluing much more precise and removes a false contradiction. It does not yet construct the full boundary symplectic relation.

All status labels follow the project vocabulary.

---

## 1. Future and past Bondi balance laws

Suppress angular divergence/soft terms initially and work with the sphere-integrated translation charge. At future null infinity,

\[
\boxed{
\frac{dE_+}{du}=-\mathcal F_+(u),
\qquad
\mathcal F_+\ge0.
}
\]

At past null infinity, in advanced time `v`,

\[
\boxed{
\frac{dE_-}{dv}=+\mathcal F_-(v),
\qquad
\mathcal F_-\ge0.
}
\]

For the gravitational contribution,

\[
\mathcal F\propto\int_{S^2}N_{AB}N^{AB}d\Omega.
\]

**Status:** `KNOWN_THEOREM` (Bondi-Sachs mass-loss/gain law, with convention-dependent overall normalization).

Under the hard PT/deck fold previously derived,

\[
\boxed{
v=-u,
\qquad
\mathcal F_-(v)=\mathcal F_+(-v).
}
\]

**Status:** prior `PROVED_HERE`.

---

## 2. Define the Coulomb integration constants

Choose paired reference cuts

\[
v_*=-u_*.
\]

Define

\[
\boxed{
\mathcal M_+
:=E_+(u)+\int_{u_*}^{u}\mathcal F_+(s)\,ds.
}
\]

Then

\[
\frac{d\mathcal M_+}{du}=0.
\]

Similarly define on `I-`

\[
\boxed{
\mathcal M_-
:=E_-(v)-\int_{v_*}^{v}\mathcal F_-(s)\,ds.
}
\]

and

\[
\frac{d\mathcal M_-}{dv}=0.
\]

**Status:** `PROVED_HERE` directly from the Bondi balance laws.

These constants are the integrated Coulomb/total-energy data associated with the chosen reference cuts. Under the standard matching hypotheses they are the null-infinity representatives of the corresponding conserved ADM-type energy data, modulo the angular/soft refinements suppressed here.

**Status:** `KNOWN_THEOREM` in asymptotically flat GR at the level of total-energy balance; the exact full BMS/Wald-Zoupas identification is not asserted here.

---

## 3. Impose the Janus sign only on the independent Coulomb datum

Take as the stationary/zero-mode sheet condition

\[
\boxed{
\mathcal M_-=-\mathcal M_+.
}
\]

**Status:** `CONJECTURE` as the Born-Janus Coulomb completion choice; it is exactly realized by the stationary Schwarzschild `+M/-M` benchmark.

Solving the balance laws gives

\[
E_+(u)
=\mathcal M_+
-\int_{u_*}^{u}\mathcal F_+(s)\,ds,
\]

and

\[
E_-(v)
=\mathcal M_-
+\int_{v_*}^{v}\mathcal F_-(s)\,ds.
\]

Use `v_*=-u_*`, `F_-(s)=F_+(-s)` and `M_-=-M_+`. Then

\[
\boxed{
E_-(v)
=-\mathcal M_+
-\int_{u_*}^{-v}\mathcal F_+(s)\,ds.
}
\]

while

\[
\boxed{
E_+(-v)
=+\mathcal M_+
-\int_{u_*}^{-v}\mathcal F_+(s)\,ds.
}
\]

**Status:** `PROVED_HERE`.

Therefore the Coulomb integration constant is odd, but the accumulated radiative energy is common/even.

---

## 4. Perturbative parity follows immediately

Let the stationary Coulomb perturbation begin at order `epsilon`,

\[
\mathcal M_+=\epsilon M_1+O(\epsilon^3),
\]

and the gravitational flux begin quadratically,

\[
\mathcal F_+=\epsilon^2\mathcal F_2+O(\epsilon^3).
\]

Then

\[
E_+(u)
=+\epsilon M_1
-\epsilon^2 I_2(u)+O(\epsilon^3),
\]

\[
E_-(v)
=-\epsilon M_1
-\epsilon^2 I_2(-v)+O(\epsilon^3),
\]

where

\[
I_2(u):=\int_{u_*}^{u}\mathcal F_2(s)ds.
\]

Thus

\[
\boxed{
1PM\ \text{Coulomb mass}:\ \text{odd},
}
\]

\[
\boxed{
2PM\ \text{radiative mass correction}:\ \text{common/even}.
}
\]

**Status:** `PROVED_HERE`.

This reproduces exactly the parity obtained independently from the local Bondi constraint and from the exact isotropic Schwarzschild `+M/-M` metric expansion.

---

## 5. The earlier apparent contradiction is removed

The following two statements can therefore hold simultaneously:

\[
\boxed{
\mathcal M_-=-\mathcal M_+
}
\]

for the independent Coulomb/ADM-type datum, and

\[
\boxed{
E_-^{(2)}(v)=+E_+^{(2)}(-v)
}
\]

for the flux-generated instantaneous Bondi correction.

**Status:** `PROVED_HERE`.

Hence the Bondi `N^2` term does **not** force the independent Coulomb zero mode itself to become even. It only forces the composite cut-dependent mass response to contain an even piece.

This distinction is the boundary analogue of the project's central rule:

> forced/composite common response is not a new independent canonical datum.

**Status:** `PROVED_HERE` as an application of the established distinction.

---

## 6. Stationary limit recovers the exact negative-mass benchmark

If

\[
\mathcal F_+=\mathcal F_-=0,
\]

then

\[
E_+=\mathcal M_+,
\qquad
E_-=\mathcal M_-.
\]

Thus

\[
\boxed{
E_-=-E_+
}
\]

in the stationary sector.

**Status:** `PROVED_HERE`.

This is exactly the `+M/-M` Schwarzschild/Kerr Coulomb benchmark. Radiation does not invalidate the stationary sign; it adds a deterministic even backreaction.

---

## 7. Why the full Bondi mass aspect must not be identified with a single JSG-odd variable

Suppose instead one demands

\[
E_-(v)=-E_+(-v)
\]

for every radiative solution and every cut. Differentiating gives

\[
\frac{dE_-}{dv}
=\frac{dE_+}{du}\bigg|_{u=-v}
=-\mathcal F_+(-v),
\]

whereas the past Bondi law requires

\[
\frac{dE_-}{dv}=+\mathcal F_- (v)=+\mathcal F_+(-v).
\]

Thus for nonzero flux the universal odd cut-by-cut law is impossible.

**Status:** prior `REFUTED`, rederived here.

The mathematically consistent odd object is the flux-subtracted integration constant `Mcal`, not the full instantaneous Bondi energy `E(u)`.

**Status:** `PROVED_HERE` within the integrated translation sector.

---

## 8. Relation to ADM energy

For an isolated asymptotically flat system under the standard no-incoming/outgoing and matching assumptions, the ADM energy equals a Bondi energy on a cut plus the appropriately accumulated radiative flux between that cut and spatial/timelike infinity.

Schematically,

\[
\boxed{
E_{ADM}=E_B(u)+E_{rad}(<u)
}
\]

or the corresponding future-completion formula depending on the chosen reference cut.

**Status:** `KNOWN_THEOREM` as global energy balance in asymptotically flat GR.

Therefore identifying the Janus-odd Coulomb datum with an ADM-type conserved charge, while allowing the instantaneous Bondi mass to acquire a common flux contribution, is structurally natural.

**Status:** `PROVED_HERE` as a consistency statement; the exact two-sheet matching convention remains part of the completion problem.

---

## 9. Positive own-future energy and negative parent charge: the clean sign bookkeeping

A separate sign issue concerns the future generator, not the metric coefficient.

Let `T` be a parent-oriented asymptotic time translation. For a physical minus readout with intrinsic parent-oriented charge

\[
Q_-[T]=-M,
\]

an antichronous sheet has own-future generator

\[
\boxed{
T_-^{own}=-T.
}
\]

Because Hamiltonian charges are linear in the asymptotic generator,

\[
\boxed{
Q_-[T_-^{own}]
=-Q_-[T]
=+M.
}
\]

**Status:** `PROVED_HERE`.

Thus a physical `-M` parent-oriented Coulomb metric can coexist with a positive own-future Hamiltonian value **without multiplying the same parent charge by a second independent blanket sign**.

This refines the preceding boundary sign-lock note.

The three operations must be kept distinct:

1. sign encoded in the physical metric/readout;
2. automorphism acting on the comparison generator;
3. reversal from the parent time generator to the sheet's own-future generator.

**Status:** `PROVED_HERE`.

---

## 10. Hard/Coulomb phase-space decomposition

At null infinity the instantaneous Coulomb variable is constrained by the hard radiative data through the Bondi equation. It is therefore useful to split

\[
\boxed{
E_B(u)=\mathcal M+E_{flux}[C,N;u]
}
\]

with

\[
E_{flux}[u]
=-\int_{u_*}^{u}\mathcal F[C,N](s)ds.
\]

The second term is a deterministic functional of the hard radiative history once the reference cut and Coulomb integration constant are fixed.

**Status:** `PROVED_HERE` for the integrated translation sector.

Therefore the common 2PM mass correction generated by `N^2` is a **composite/forced Coulomb response**, not a new independent boundary canonical pair.

**Status:** `PROVED_HERE`.

This is directly analogous to the forced common TT block in the bulk.

---

## 11. What happens to the apparent symplectic-sign mismatch

The hard radiative map satisfies on the tested Ashtekar-Streubel block

\[
J_{hard}^*\Omega_{hard}=-\Omega_{hard}.
\]

**Status:** prior `PROVED_HERE`.

If one artificially extends the phase space by an independent asymptotic clock pair `(tau,Mcal)`, then the physical Coulomb rule

\[
\tau\mapsto-\tau,
\qquad
\mathcal M\mapsto-\mathcal M
\]

makes that extended canonical block symplectic:

\[
J_{Coul}^*\Omega_{Coul}=+\Omega_{Coul}.
\]

**Status:** prior `PROVED_HERE`.

Hence an extended direct-product boundary phase space has no single uniform `+/-` symplectic character.

**Status:** prior `REFUTED` for a uniform character.

However, in the minimal fixed-frame formulation the Coulomb integration constant need not be introduced as a new independent clock pair. It can remain a boundary charge/label on the same one-gravity solution space, while `E_flux` is a composite functional of the hard data.

Then the mixed sign is **not a new local DOF obstruction**; it is a statement about the transformation of boundary observables under the readout relation.

**Status:** `PROVED_HERE` as a scope distinction. Whether the fully extended boundary solution space admits a natural graded canonical relation remains `CONJECTURE`.

---

## 12. A minimal graded boundary relation through 2PM

On the integrated translation sector, the required relation can now be stated without inventing a new field:

\[
\boxed{
\begin{aligned}
C_-^{(1)}(v)&=-\mathcal A^*C_+^{(1)}(-v),\\
N_-^{(1)}(v)&=+\mathcal A^*N_+^{(1)}(-v),\\
\mathcal M_-^{(1)}&=-\mathcal M_+^{(1)},\\
E_{flux,-}^{(2)}(v)&=+E_{flux,+}^{(2)}(-v).
\end{aligned}}
\]

**Status:** `PROVED_HERE` under the established hard fold and Bondi balance laws.

This relation preserves positive news norm, the negative stationary Coulomb sign, and the forced common 2PM Bondi backreaction simultaneously.

No additional homogeneous boundary function is needed once `Mcal_-=-Mcal_+` and the paired reference cuts are fixed.

**Status:** `PROVED_HERE` for the integrated translation benchmark.

---

## 13. New falsifier for the boundary completion

The next nontrivial obstruction is no longer the integrated mass balance itself; that sector passes through 2PM.

The next boundary test must restore the full angle dependence and soft terms:

\[
\partial_um_B
=\frac14D_AD_BN^{AB}
-\frac18N_{AB}N^{AB}
-4\pi T_{uu}
\]

(up to convention).

The question is whether one can decompose the full mass aspect as

\[
\boxed{
m_B(u,\Omega)
=\mathcal M(\Omega)
+m_{hard/soft}[C,N;u,\Omega]
}
\]

such that

1. the Coulomb integration data have the required sheet grading;
2. the hard/soft functional has the parity forced by the Bondi hierarchy;
3. supertranslation covariance is preserved;
4. no new independent soft function is introduced merely to repair the deck.

**Status:** `CONJECTURE`.

A failure of this decomposition modulo the already-known BMS affine-origin equivalence would be a genuine boundary no-go.

---

## 14. Strategic conclusion

The first hard/Coulomb nonlinear gluing test **passes** at the sphere-integrated translation level.

The coherent picture is

\[
\boxed{
\text{odd independent Coulomb/ADM datum}
+\text{even forced }N^2\text{ Bondi correction}.
}
\]

**Status:** `PROVED_HERE` for the integrated 2PM benchmark.

Thus the common radiative mass term is not evidence against the physical `-M` route; it is the boundary analogue of the common forced nonlinear reconstruction already seen throughout the bulk.

The remaining boundary frontier is the **angle-dependent BMS/soft Coulomb decomposition**, not the total mass balance.