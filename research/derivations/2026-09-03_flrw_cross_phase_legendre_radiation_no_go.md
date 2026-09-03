# FLRW cross-phase Legendre test: radiation no-go for a time-local one-parent readout

**Date:** 2026-09-03

## Executive result

The previously constructed synchronized FLRW cross-phase deck

\[
\Theta_-(b;E)-\Theta_+(a;E)=\Delta
\]

passes the kinematic data-count and local anti-symplectic tests, but it fails the next required test when treated as a **time-local** metric readout inside a one-parent variational action.

For a constant-w minus barotrope minimally coupled to a time-local readout

\[
b=B(a,K),\qquad K:=\dot a/N,
\]

the full Legendre transform gives a necessary parent scalar contribution

\[
C_- = E_- B^{-3w}\left(1+3wK\partial_K\ln B\right).
\]

Matching the published Janus FLRW source scaling requires

\[
\boxed{1+3wK\partial_K\ln B=(B/a)^{3w}.}
\]

Dust (`w=0`) is degenerate and does not test the spatial readout. Radiation (`w=1/3`) gives

\[
\boxed{1+K\partial_K\ln B=B/a.}
\]

Using the exact published radiation flows, the synchronized cross-phase readout violates this condition for every smooth synchronization choice `Delta(D)`, even allowing the synchronization to depend on the conserved radiation constant. Therefore the time-local synchronized radiation deck is `REFUTED` as a minimal one-parent variational completion reproducing the published Janus radiation branch.

The surviving minimal route is genuinely history/two-boundary dependent (Moller-like), or else one must abandon at least one of: exact published radiation dynamics, strict matter-independent metric readout, or the ordinary local one-parent action.

---

## 1. Source benchmark

The 2021 Janus radiative-era paper uses a common chronological marker for the two FLRW metrics. Its compatibility analysis gives

\[
V=W=1
\]

for dust and

\[
V=b/a,\qquad W=a/b
\]

for radiation.

Status: `SOURCE_JANUS`.

The constant-w interpolation already independently derived in this project is

\[
\boxed{V=(b/a)^{3w}.}
\]

Status: `PROVED_HERE` under the same FLRW/Bianchi assumptions.

For a conserved minus barotrope,

\[
\rho_-b^{3(1+w)}=E_-.
\]

Then the plus-sector cross density, multiplied by the plus spatial volume, scales as

\[
a^3V(b/a)^3\rho_- = V b^3\rho_- = E_-a^{-3w}.
\]

Hence the desired reduced parent cross Hamiltonian magnitude is

\[
\boxed{C_{-,\mathrm{Janus}}=E_-a^{-3w}.}
\]

Status: `PROVED_HERE` comparison with the source transport law.

Overall Janus coupling signs are irrelevant for the following equality because the same nonzero constant multiplies both sides.

---

## 2. Reparametrization-invariant time-local readout

Let the parent homogeneous metric be parametrized by lapse `N` and scale factor `a`, and define the geometric normal velocity

\[
\boxed{K:=\dot a/N.}
\]

Take a time-local, matter-independent spatial readout

\[
\boxed{b=B(a,K).}
\]

For the published common-marker benchmark, the physical minus lapse magnitude equals the common lapse. The possible more general local lapse factor is audited separately below.

Let the one-parent reduced Lagrangian be

\[
\boxed{
L=N\left[\mathcal L_G(a,K)-E_-B(a,K)^{-3w}\right].
}
\]

This is the minimal same-sign matter action after eliminating the homogeneous fluid variables in favor of their conserved energy modulus.

Status: candidate under test, not `SOURCE_JANUS`.

---

## 3. Exact Legendre reaction from K dependence

The canonical momentum is

\[
p_a=\frac{\partial L}{\partial\dot a}
=\partial_K\mathcal L_G
+3wE_-B^{-3w}\partial_K\ln B.
\]

Therefore

\[
\boxed{
p_a=p_a^{(G)}+
3wE_-B^{-3w}\partial_K\ln B.
}
\]

Status: `PROVED_HERE`.

This is the homogeneous version of the symplectic/Legendre reaction already found for general `K`-dependent readouts. It must not be dropped before forming the scalar constraint.

The canonical Hamiltonian is

\[
H=p_a\dot a-L=N C.
\]

Using `\dot a=NK`,

\[
C=Kp_a-\mathcal L_G+E_-B^{-3w}.
\]

Separating the pure gravitational Legendre transform

\[
C_G:=Kp_a^{(G)}-\mathcal L_G,
\]

one obtains exactly

\[
\boxed{
C=C_G
+E_-B^{-3w}
\left(1+3wK\partial_K\ln B\right).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the correct quantity to compare with the published FLRW source scaling.

---

## 4. Necessary barotropic matching equation

Require the time-local composite action to reproduce

\[
C_{-,\mathrm{Janus}}=E_-a^{-3w}.
\]

For `E_-\neq0`, comparison with the exact Legendre result gives

\[
B^{-3w}
\left(1+3wK\partial_K\ln B\right)
=a^{-3w}.
\]

Hence the necessary condition

\[
\boxed{
1+3wK\partial_K\ln B
=\left(\frac Ba\right)^{3w}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This condition already includes the full first Legendre correction caused by the `K` dependence.

---

## 5. Dust is a degenerate test

For dust,

\[
w=0,
\]

so

\[
B^{-3w}=1
\]

and the matching equation reduces to

\[
\boxed{1=1.}
\]

Status: `PROVED_HERE`.

Thus the homogeneous dust Hamiltonian is blind to the spatial readout `B(a,K)`: pressure is zero and the reduced dust energy does not depend on `b`.

Consequently a dust PASS cannot establish the viability of a `K`-dependent metric readout.

Status: `PROVED_HERE`.

This explains why the first decisive homogeneous Legendre test must use radiation or another nonzero-pressure matter sector.

---

## 6. Radiation matching equation

For radiation,

\[
w=\frac13,
\]

so the necessary condition becomes

\[
\boxed{
1+K\partial_K\ln B=\frac Ba.
}
\]

Status: `PROVED_HERE`.

We now test the synchronized cross-phase readout constructed directly from the published Janus radiation flows.

---

## 7. Exact published radiation phase relation

Use the sign-normalized expanding radiation branch with

\[
\boxed{\dot a^2=1-\frac D{a^2}},
\qquad
\boxed{\dot b^2=1+\frac D{b^2}},
\qquad D>0.
\]

These are a normalization of the internally consistent 2021 Janus first integrals on the branch with plus acceleration and opposite minus acceleration.

Status: equations `SOURCE_JANUS` up to the explicit positive constant normalization `D`.

Taking the positive expanding roots,

\[
\dot a=\frac{\sqrt{a^2-D}}a,
\qquad
\dot b=\frac{\sqrt{b^2+D}}b.
\]

Therefore

\[
\frac d{dt}\sqrt{a^2-D}=1,
\qquad
\frac d{dt}\sqrt{b^2+D}=1.
\]

Hence every synchronized solution patch satisfies exactly

\[
\boxed{
\sqrt{b^2+D}-\sqrt{a^2-D}=\Delta(D).
}
\]

Status: `PROVED_HERE`.

We deliberately allow `Delta` to be an arbitrary smooth function of the conserved radiation constant `D`. This is more permissive than fixing one universal synchronization constant across all energies.

Define

\[
\boxed{S:=\sqrt{a^2-D}.}
\]

Then

\[
\boxed{B^2=(S+\Delta(D))^2-D.}
\]

On the plus physical state,

\[
K=\dot a=\sqrt{1-D/a^2},
\]

so

\[
\boxed{S=aK,\qquad D=a^2(1-K^2).}
\]

---

## 8. Exact K derivative of the synchronized readout

At fixed `a`, differentiate

\[
B^2=(S+\Delta(D))^2-D,
\]

with

\[
S=aK,
\qquad
\partial_KD=-2a^2K=-2aS.
\]

Writing

\[
\Delta'(D):=\frac{d\Delta}{dD},
\]

one obtains

\[
\boxed{
K\partial_K\ln B
=\frac{S^2}{B^2}
\left[
2+\frac\Delta S
-2(S+\Delta)\Delta'(D)
\right].
}
\]

Status: `PROVED_HERE`.

Therefore the radiation Legendre condition requires

\[
\boxed{
1+
\frac{S^2}{B^2}
\left[
2+\frac\Delta S
-2(S+\Delta)\Delta'
\right]
=\frac Ba.
}
\]

---

## 9. Asymptotic contradiction for every smooth Delta(D)

Fix any finite `D>0` and move along the expanding published radiation branch to

\[
a\to\infty.
\]

Then

\[
S=\sqrt{a^2-D}\to\infty,
\]

and for finite smooth `\Delta(D)`,

\[
B^2=(S+\Delta)^2-D,
\]

so

\[
\boxed{B/a\to1},
\qquad
\boxed{S^2/B^2\to1}.
\]

### Case 1: Delta'(D) is nonzero

The bracket contains

\[
-2(S+\Delta)\Delta'(D),
\]

which grows linearly in `S`. Therefore the left-hand side diverges while

\[
B/a\to1.
\]

Contradiction.

Hence a necessary condition is

\[
\boxed{\Delta'(D)=0.}
\]

### Case 2: Delta'(D)=0

Then

\[
K\partial_K\ln B
\to2,
\]

so the left-hand side of the radiation condition tends to

\[
\boxed{1+2=3},
\]

whereas the right-hand side tends to

\[
\boxed{1}.
\]

Again a contradiction.

Therefore there exists no finite smooth synchronization function `Delta(D)` satisfying the exact radiation Legendre matching equation on the asymptotic expanding branch.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 10. Main no-go statement

The claim

> the synchronized published-radiation cross-phase relation can be promoted to a matter-independent **time-local** readout `b=B(a,K)` inside an ordinary one-parent same-sign minimal action, while reproducing the published Janus radiation source scaling after the full Legendre transform

is

\[
\boxed{\texttt{REFUTED}}.
\]

The obstruction holds even when the relative synchronization is allowed to be an arbitrary smooth function of the conserved radiation parameter.

This is stronger than a kinematic mismatch: it arises directly in the Legendre-transformed parent scalar constraint.

---

## 11. Audit of a hidden local lapse factor

One might try to repair the mismatch with a time-local lapse readout

\[
L_-=N\,\ell(a,K)
\]

instead of the published common-lapse value.

The reduced matter term is then

\[
-N\ell E_-B^{-3w}.
\]

Repeating the Legendre transform gives

\[
\boxed{
C_-=E_-\ell B^{-3w}
\left[
1-K\partial_K\ln\ell
+3wK\partial_K\ln B
\right].
}
\]

Status: `PROVED_HERE`.

However, the published FLRW benchmark uses the same chronological marker and equal unit lapse magnitudes. Therefore on every physical radiation solution,

\[
\ell(a,K_{phys})=1.
\]

At fixed `a`, varying the independent radiation data changes `K_{phys}` through an open interval on every regular scalar-constraint patch. Hence

\[
\boxed{\ell_K=0}
\]

on the physical open region.

Status: `PROVED_HERE` by the same physical-state saturation argument used previously.

Thus a hidden **time-local** lapse derivative cannot repair the radiation contradiction while preserving the published common-lapse benchmark for arbitrary radiation data.

---

## 12. Relation to previous Born-Janus no-go results

The result has the same structural origin as earlier failures of instantaneous `K`-dependent repairs:

- a physical `K`-dependent readout changes the canonical momentum;
- the Legendre reaction is not optional;
- once included, the parent scalar source differs from the naive substituted matter Hamiltonian;
- pressure/stress sectors expose the mismatch that dust alone cannot see.

Status: `PROVED_HERE` as structural comparison.

The present FLRW calculation is especially useful because it reaches the conclusion in a finite-dimensional homogeneous model without invoking the full HDA or mixed-KG bracket machinery.

---

## 13. What survives

This no-go does **not** refute:

1. the hard cross-Moller/history construction;
2. a genuinely time-nonlocal/two-boundary homogeneous readout;
3. a boundary process in which the variation of `b` is an integral kernel rather than a local derivative `B_K`;
4. a completion that does not reproduce the historical 2021 radiation equations exactly.

The first three remain `CONJECTURE` as global completions, with the hard perturbative Moller properties already `PROVED_HERE` on their stated patch.

What is now refuted is the intermediate rescue attempt

\[
\boxed{
\text{published FLRW cross-phase deck}
+\text{time-local }B(a,K)
+\text{ordinary one-parent minimal action}.
}
\]

---

## 14. Current architecture implication

The homogeneous and hard sectors now point in the same direction:

\[
\boxed{
\text{ONE gravitational phase space}
+\text{TWO history/cross-boundary readouts}
+\text{boundary synchronization}
}
\]

rather than either

\[
\text{same-slice algebraic reciprocity}
\]

or

\[
\text{time-local }K\text{-dependent cross-phase reconstruction}.
\]

Status: architecture `CONJECTURE`; exclusion of the tested time-local subclasses `REFUTED`.

---

## 15. Next decisive calculation

The next minimal test is no longer another local FLRW ansatz.

Construct the homogeneous analogue of the Moller readout directly as a boundary map:

\[
\boxed{
\mathscr J_{+-}^{\mathrm{hom}}
=W_-\,R_0\,W_+^{-1}
}
\]

on the one-dimensional reduced cosmological scattering/boundary space, with the two Janus FLRW branches used only as target on-shell histories.

Then derive its variation as a boundary Green/response operator and test whether the effective scalar source reproduces the dust and radiation Janus factors without a local `B_K` Legendre term.

If that also fails, exact recovery of the published FLRW equations within the one-phase-space minimal program will be strongly disfavored and the remaining option will be to document the minimal historical Janus assumption that must change.