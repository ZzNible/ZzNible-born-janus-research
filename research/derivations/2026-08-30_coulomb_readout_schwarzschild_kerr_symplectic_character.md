# Physical Coulomb readout: Schwarzschild/Kerr parity, dynamic soldering, and boundary symplectic character

**Date:** 2026-08-30

This pass attacks the boundary question with the **actual non-isometric physical readout** rather than with an abstract orientation label. It gives three concrete results.

1. The exact pair of asymptotic Schwarzschild metrics with parameters `+M` and `-M` realizes the desired pattern directly: 1PM Coulomb terms are odd while the first nonlinear 2PM metric terms are common/even.
2. The same exact pair reproduces the previously derived **dynamic symmetric soldering** coefficient with no additional freedom.
3. Once the physical minus readout already has intrinsic charges `(-M,+J)`, the asymptotic charge-clock block is naturally **symplectic**, not anti-symplectic. Therefore a uniform anti-symplectic character cannot extend from the hard radiative block to the Coulomb/Poincare block when the physical metric itself carries the Janus sign.

This is consistent with the earlier BMS hard/soft split and further localizes where the one-phase-space completion must be graded.

All statuses follow the project vocabulary.

---

## 1. Conventions

Use signature

\[
(-,+,+,+)
\]

and geometrized mass `M` (`G=1` in formulas below). The comparison is made at the same large positive asymptotic isotropic radius `rho` unless stated otherwise.

The candidate physical sheet map in the stationary Coulomb benchmark is

\[
\boxed{M\mapsto-M}
\]

for Schwarzschild and

\[
\boxed{(M,a)\mapsto(-M,-a)}
\]

for Kerr, so that

\[
\boxed{J=Ma\mapsto J.}
\]

The Kerr parameter map is an already established project benchmark, not a claim that published Janus uniquely derives it.

---

## 2. Exact isotropic Schwarzschild pair

In isotropic radius `rho`, Schwarzschild is

\[
\boxed{
 ds^2
=-\left(\frac{1-x}{1+x}\right)^2dt^2
+(1+x)^4\delta_{ij}dx^idx^j,
\qquad
x:=\frac{M}{2\rho}.
}
\]

**Status:** `KNOWN_THEOREM`.

Define the two physical readouts by the same coordinate formula with `M` and `-M`:

\[
g_+(M):=g(M),
\qquad
g_-(M):=g(-M).
\]

Then

\[
 g_{+,tt}=-\left(\frac{1-x}{1+x}\right)^2,
\qquad
 g_{-,tt}=-\left(\frac{1+x}{1-x}\right)^2,
\]

and

\[
 q_{+,ij}=(1+x)^4\delta_{ij},
\qquad
 q_{-,ij}=(1-x)^4\delta_{ij}.
\]

**Status:** `PROVED_HERE` by substitution.

This is a genuinely non-isometric `+M/-M` pair; it is not the two-ended positive-mass Kruskal bridge discussed in the previous pass.

---

## 3. Explicit 1PM odd / 2PM common metric parity

Expand at large `rho`.

For the lapse/time component,

\[
\left(\frac{1-x}{1+x}\right)^2
=1-4x+8x^2+O(x^3),
\]

hence

\[
\boxed{
 g_{+,tt}
=-1+\frac{2M}{\rho}-\frac{2M^2}{\rho^2}+O(M^3/\rho^3),
}
\]

\[
\boxed{
 g_{-,tt}
=-1-\frac{2M}{\rho}-\frac{2M^2}{\rho^2}+O(M^3/\rho^3).
}
\]

For the spatial metric,

\[
(1\pm x)^4
=1\pm4x+6x^2+O(x^3),
\]

so

\[
\boxed{
 q_{\pm,ij}
=\left(
1\pm\frac{2M}{\rho}
+\frac{3M^2}{2\rho^2}
\right)\delta_{ij}
+O(M^3/\rho^3).
}
\]

Therefore

\[
\boxed{
\text{Coulomb 1PM metric response: odd}
}
\]

and

\[
\boxed{
\text{first nonlinear 2PM metric response: common/even}.
}
\]

**Status:** `PROVED_HERE` in isotropic gauge.

This is an explicit stationary zero-mode realization of the same odd-1PM/common-2PM pattern previously obtained from the York/constraint and Bondi calculations.

---

## 4. The 2PM common term does not contaminate the ADM mass sign

The ADM energy of an asymptotically flat spatial metric is, in the standard convention,

\[
E_{ADM}
=\frac1{16\pi}
\lim_{\rho\to\infty}
\oint_{S_\rho}
(\partial_jq_{ij}-\partial_iq_{jj})n^i\,dS.
\]

**Status:** `KNOWN_THEOREM`.

Only the `1/rho` coefficient contributes to the limit. A `1/rho^2` common term has derivative `O(rho^{-3})`, whose sphere integral is `O(rho^{-1})` and vanishes.

Therefore the pair in Section 3 has

\[
\boxed{
E_{ADM}[q_+]=+M,
\qquad
E_{ADM}[q_-]=-M.
}
\]

while retaining the same `+3M^2/(2rho^2)` common spatial correction.

**Status:** `PROVED_HERE`.

Hence there is no conflict between

\[
\boxed{\text{intrinsic ADM charge odd}}
\]

and

\[
\boxed{\text{nonlinear local metric backreaction even at 2PM}}.
\]

This resolves the apparent tension between the common 2PM sector and a genuinely negative intrinsic Coulomb charge.

---

## 5. Exact temporal inverse relation

For the time component of the isotropic Schwarzschild pair,

\[
 g_{+,tt}g_{-,tt}=1.
\]

Since both components are negative,

\[
\boxed{
 g_{-,tt}=\big(g_{+,tt}\big)^{-1}
}
\]

as a scalar component in this diagonal coordinate representative.

**Status:** `PROVED_HERE`.

Thus the temporal block realizes a fixed unit-soldering inverse relation exactly in this benchmark.

The spatial block does not:

\[
q_-\neq q_+^{-1}.
\]

This is precisely where the dynamic soldering found earlier becomes necessary.

---

## 6. Exact dynamic spatial soldering for the `+M/-M` pair

For positive-definite spatial metrics the unique positive symmetric soldering is

\[
s=q_+\#q_-
\]

(the matrix geometric mean).

Because the two isotropic spatial metrics commute and are scalar multiples of the identity,

\[
\boxed{
 s_{ij}
=\sqrt{(1+x)^4(1-x)^4}\,\delta_{ij}
=(1-x^2)^2\delta_{ij}.
}
\]

**Status:** `PROVED_HERE`.

Its expansion is

\[
\boxed{
 s_{ij}
=\left(1-\frac{M^2}{2\rho^2}\right)\delta_{ij}
+O(M^4/\rho^4).
}
\]

There is no linear soldering correction.

Now write

\[
q_+=I+h+c+O(M^3),
\qquad
q_-=I-h+c+O(M^3),
\]

with

\[
 h_{ij}=\frac{2M}{\rho}\delta_{ij},
\qquad
 c_{ij}=\frac{3M^2}{2\rho^2}\delta_{ij}.
\]

Then

\[
\frac12(h^2)_{ij}
=\frac{2M^2}{\rho^2}\delta_{ij},
\]

so the previously derived dynamic-soldering law

\[
\boxed{\sigma=c-\frac12h^2}
\]

gives

\[
\boxed{
\sigma_{ij}
=-\frac{M^2}{2\rho^2}\delta_{ij},
}
\]

exactly matching the expansion of `(1-x^2)^2` above.

**Status:** `PROVED_HERE`.

This is the first exact Coulomb solution benchmark found for the dynamic-soldering formula.

It materially strengthens the interpretation that the 2PM soldering correction can be a reconstructed geometric quantity rather than a new field.

---

## 7. Schwarzschild curvature invariants display the same alternating nonlinear parity

Schwarzschild has vanishing Ricci tensor and Weyl curvature proportional linearly to `M` in an adapted frame. The standard quadratic invariant is

\[
\boxed{
C_{abcd}C^{abcd}
=\frac{48M^2}{r^6}.
}
\]

**Status:** `KNOWN_THEOREM`.

It is invariant under

\[
M\mapsto-M.
\]

Thus the first scalar polynomial curvature invariant begins at second perturbative order and is **common/even**.

By contrast a cubic Weyl invariant is proportional to `M^3/r^9` and flips sign under `M->-M`.

**Status:** `KNOWN_THEOREM` for the Petrov-D Schwarzschild invariant structure; the parity conclusion is `PROVED_HERE`.

Hence the Coulomb sector has an invariant counterpart of

\[
\boxed{
1PM\ \text{odd},\qquad
2PM\ \text{even},\qquad
3PM\ \text{odd}
}
\]

without relying on coordinate coefficients.

---

## 8. Kerr Weyl scalar gives an exact non-isometric sign test

For Kerr, in the standard principal Newman-Penrose tetrad convention,

\[
\boxed{
\Psi_2(M,a)
=-\frac{M}{(r-ia\cos\theta)^3}.
}
\]

**Status:** `KNOWN_THEOREM`.

For real `M,a,r,theta`, under the project benchmark

\[
(M,a)\mapsto(-M,-a)
\]

one obtains

\[
\begin{aligned}
\Psi_2(-M,-a)
&=+\frac{M}{(r+ia\cos\theta)^3}\\
&=-\overline{\Psi_2(M,a)}.
\end{aligned}
\]

Therefore

\[
\boxed{
\Psi_2^-=-\overline{\Psi_2^+}.
}
\]

**Status:** `PROVED_HERE` (reconfirmation of the existing Kerr benchmark).

This is a curvature statement, not merely an orientation convention for a Hamiltonian charge.

---

## 9. Kerr asymptotic multipoles: mass-type odd, current-type even

The Geroch-Hansen multipoles of Kerr obey

\[
\boxed{
\mathcal P_\ell:=M_\ell+iS_\ell
=M(ia)^\ell.
}
\]

Reference: Hansen, *Multipole moments of stationary space-times*, J. Math. Phys. 15 (1974) 46.

**Status:** `KNOWN_THEOREM`.

Under `(M,a)->(-M,-a)`,

\[
\mathcal P_\ell
\mapsto
(-M)(-ia)^\ell
=(-1)^{\ell+1}\mathcal P_\ell.
\]

Thus

\[
\boxed{
\mathcal P_\ell^- =(-1)^{\ell+1}\mathcal P_\ell^+.
}
\]

**Status:** `PROVED_HERE`.

For Kerr's nonzero moments this means:

- mass monopole `M_0=M`: odd;
- current dipole `S_1=J`: even;
- mass quadrupole `M_2=-Ma^2`: odd;
- current octupole `S_3=-Ma^3`: even;
- and so on.

Therefore the physical stationary readout realizes an invariant extension of the JSG mass/spin pattern to the entire Kerr multipole tower.

**Status:** `PROVED_HERE` for Kerr; whether Janus requires this complete higher-multipole grading in general is `CONJECTURE`.

---

## 10. Kerr quadratic/cubic Weyl invariants

For a type-D vacuum field the standard complex scalar invariants are proportional to

\[
\mathcal I\propto\Psi_2^2,
\qquad
\mathcal J\propto\Psi_2^3
\]

(up to conventional numerical signs).

**Status:** `KNOWN_THEOREM`.

Since

\[
\Psi_2^-=-\overline{\Psi_2^+},
\]

we get

\[
\boxed{
\mathcal I^- =\overline{\mathcal I^+},
\qquad
\mathcal J^- =-\overline{\mathcal J^+}.
}
\]

**Status:** `PROVED_HERE`.

In particular, in the Schwarzschild limit `a=0`, `I` is even and `J` odd exactly as in Section 7.

For rotating Kerr, complex conjugation tracks the orientation-sensitive electric/magnetic Weyl split; the result is stronger than a scalar `(-1)^n` rule.

---

## 11. Boundary charge-clock symplectic character of a physical negative-mass readout

Now include an asymptotic time embedding variable `tau` conjugate to the ADM energy. On one asymptotic end, use the standard canonical boundary one-form schematically as

\[
\boxed{
\Theta_E=-E\,\delta\tau
}
\]

(up to an overall convention fixed consistently on both sides).

**Status:** `KNOWN_THEOREM` in parametrized ADM boundary mechanics / Kuchar-type extensions.

For the **physical** `+M/-M` readout take

\[
\boxed{
E_-=-E_+,
\qquad
\tau_-=-\tau_+
}
\]

under cross-time/PT pairing.

Then

\[
\begin{aligned}
J^*\Theta_E^-
&=-(-E_+)\,\delta(-\tau_+)\\
&=-E_+\,\delta\tau_+\\
&=\Theta_E^+.
\end{aligned}
\]

Therefore

\[
\boxed{
J^*\Omega_E^- =+\Omega_E^+.
}
\]

**Status:** `PROVED_HERE`.

So the asymptotic mass/time pair of the genuine physical negative-mass readout is **symplectic**.

This is not an optional extra orientation sign: it follows because **both** the physical energy and its cross-time embedding coordinate are odd.

---

## 12. Angular momentum block is also symplectic for the Kerr readout

Let `varphi` be an asymptotic rotational frame angle conjugate to `J_z`, with boundary one-form schematically

\[
\Theta_J=J_z\,\delta\varphi.
\]

Under spatial parity/PT, the azimuthal origin may shift by a constant `pi`, but its variation is even:

\[
\delta\varphi_- =\delta\varphi_+.
\]

The Kerr physical readout has

\[
J_- =J_+.
\]

Therefore

\[
\boxed{J^*\Theta_J^-=\Theta_J^+}
\]

and

\[
\boxed{J^*\Omega_J^-=+\Omega_J^+.}
\]

**Status:** `PROVED_HERE` in the axisymmetric canonical boundary-pair benchmark.

Thus the finite Coulomb/Poincare charge block has symplectic character when the **metric readout itself** already realizes `(M,J)->(-M,+J)`.

---

## 13. Moment-map sign theorem fixes the same conclusion

Let the asymptotic Poincare generator automorphism be the JSG/PT one

\[
\alpha(P_\mu)=-P_\mu,
\qquad
\alpha(J_{\mu\nu})=+J_{\mu\nu}.
\]

Suppose a sheet map has symplectic character `epsilon` on a nondegenerate asymptotic block,

\[
J^*\Omega_- =\epsilon\Omega_+,
\qquad
\epsilon=\pm1.
\]

If it intertwines the symmetry vector fields by `alpha`, then the moment maps obey

\[
\boxed{
\mu_-\circ J=\epsilon\,\alpha^*\mu_+
}
\]

after vacuum normalization.

**Status:** `PROVED_HERE`.

To realize the **intrinsic physical Kerr charge law**

\[
P_-=-P_+,
\qquad
J_-=+J_+,
\]

one requires

\[
\boxed{\epsilon=+1.}
\]

**Status:** `PROVED_HERE`.

If `epsilon=-1`, one obtains the opposite grading `(P even, J odd)`, exactly as found in the earlier abstract red-team.

---

## 14. New finite-boundary no-go for a uniform intrinsic anti-symplectic sheet map

The compact-support hard radiative fold tested in the project has

\[
\boxed{J_{hard}^*\Omega_{hard}=-\Omega_{hard}.}
\]

The physical Coulomb/Kerr charge block derived above requires

\[
\boxed{J_{Coul}^*\Omega_{Coul}=+\Omega_{Coul}}
\]

if the metric itself carries `(-M,+J)`.

Therefore, in any extended phase-space formulation in which both blocks are nondegenerate canonical sectors,

\[
\boxed{
\text{one uniform intrinsic }J^*\Omega=-\Omega
\text{ on hard + Coulomb}
}
\]

is impossible.

**Status:** `REFUTED` for that extended-phase-space class.

This is a finite Poincare/Coulomb analogue of the already-known BMS hard/soft canonical-sign split.

### Caveat

If asymptotic clocks/frames are held fixed and the Coulomb charges are treated as external labels/Casimirs rather than canonical boundary pairs, this particular symplectic-sign statement is not applicable. The physical charge transformation remains valid, but there is then no nondegenerate Coulomb `Omega` block on which to test `epsilon`.

**Status:** `PROVED_HERE` as a scope limitation.

---

## 15. The anti-symplectic-family theorem remains valid on its intended domain

The recent anti-symplectic-family/moment-map theorem was explicitly formulated for the compact-support bulk/reduced sector and excluded the problematic BMS soft block.

The present result adds the Coulomb/Poincare block to the list of sectors that must not be silently included in one uniform intrinsic anti-symplectic statement when the physical metric itself carries the JSG charge sign.

Therefore that theorem is **not refuted**; its domain must remain

\[
\boxed{
\text{compact-support hard bulk/reduced sector}
}
\]

unless a graded boundary extension is separately constructed.

**Status:** `PROVED_HERE`.

---

## 16. Exact Coulomb benchmark for the preferred dynamic-soldering route

The `+M/-M` isotropic Schwarzschild pair now simultaneously passes four independent requirements:

1. opposite 1PM Newtonian/Coulomb response;
2. common 2PM nonlinear metric response;
3. intrinsic ADM masses `+M/-M`;
4. dynamic spatial soldering
   \[
   s=q_+\#q_-
   \]
   with
   \[
   \sigma=c-\frac12h^2
   \]
   exactly at 2PM.

**Status:** `PROVED_HERE`.

This does not construct the generic dynamical readout, but it is a considerably stronger stationary benchmark than merely matching the sign of the Schwarzschild mass parameter.

---

## 17. What remains genuinely open

The stationary Coulomb block is now sign-consistent. The unresolved question is the **hard/Coulomb gluing under radiation**.

Bondi evolution couples the radiative news to the mass aspect through

\[
\partial_u m_B\sim -N_{AB}N^{AB}+\cdots.
\]

Therefore the hard anti-symplectic and Coulomb symplectic sectors are not dynamically independent beyond linear order.

The already-derived common 2PM Bondi mass correction is exactly the first place where this gluing appears.

The decisive next calculation is to formulate a **graded presymplectic/canonical relation** on the radiative-plus-Coulomb boundary data whose graph reproduces simultaneously

\[
\boxed{
\begin{array}{ll}
\text{hard shear coordinate:}&\text{odd / anti-symplectic},\\
\text{Coulomb charge-clock block:}&\text{JSG parity / symplectic},\\
\text{Bondi mass-loss constraint:}&\text{common even }N^2\text{ backreaction}.
\end{array}}
\]

If no such constraint-compatible canonical relation exists even perturbatively through the first news-squared order, the minimal physical-negative-mass readout route is obstructed at the boundary.

If it exists, the remaining classical problem is pushed back to the global Diff/HDA/Cartan lift rather than the charge signs themselves.

**Status:** `CONJECTURE` as the next construction problem.

---

## 18. Strategic conclusion

The Coulomb sign is no longer ambiguous on the preferred route:

\[
\boxed{
\text{the physical minus metric carries the }-M\text{ Coulomb sign intrinsically.}
}
\]

**Status:** `CONJECTURE` as the Born-Janus completion choice, strongly benchmarked by the exact Schwarzschild/Kerr families.

With that choice, the correct boundary bookkeeping is

\[
\boxed{
\text{do not multiply the same charge by a second blanket orientation minus.}
}
\]

**Status:** `PROVED_HERE`.

The exact Schwarzschild pair also gives the first closed-form validation of the dynamic-soldering coefficient derived perturbatively.

The remaining nontrivial boundary task is not the sign of `M`; it is the **graded hard/Coulomb symplectic gluing under nonlinear Bondi flux**.