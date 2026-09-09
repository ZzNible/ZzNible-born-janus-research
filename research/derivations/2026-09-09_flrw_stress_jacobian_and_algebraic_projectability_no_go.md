# FLRW stress-Jacobian theorem and algebraic/projectable radiation no-go

**Date:** 2026-09-09

## Purpose

The radiation benchmark has isolated a missing homogeneous source factor

\[
\Upsilon_{rad}=\frac ba
\]

beyond the four-volume ratio, while dust requires

\[
\Upsilon_{dust}=1.
\]

The previous pass proved that the current strict common-time direct-substitution scalar fails at `O(epsilon^2)` and that a harmless matter-variable pull-over cannot repair it.

This note asks a more precise question:

> Can the missing factor be produced by an **algebraic homogeneous gravitational metric readout** itself, through the ordinary chain-rule adjoint, while keeping one universal minus metric for both dust and radiation and preserving one parent lapse multiplier?

The answer is negative for the algebraic/projectable class.

The note first derives an exact 2x2 FLRW stress-Jacobian formula.  Simultaneous dust and radiation matching fixes four dimensionless Jacobian entries uniquely.  Those conditions require a nonzero lapse-to-spatial cross derivative whenever `a != b`.  But:

1. if the spatial readout is canonical/projectable and independent of the parent lapse multiplier, that cross derivative is zero;
2. even if one allows algebraic lapse dependence, exact lapse-linearity for independent dust and radiation charges forces the spatial readout to be lapse-independent;
3. if one nevertheless imposes the full dust+radiation Jacobian conditions on an open algebraic map, their integrability plus the common point `a=b` forces the trivial branch `a=b` locally.

Thus the missing Janus radiation factor cannot come from an ordinary algebraic zero-derivative metric pullback compatible with the current one-scalar canonical architecture.

The minimal surviving gravitational route is derivative/normal/extrinsic-curvature dependence with a **projectable degenerate Legendre structure**, or an equivalent first-order frame/soldering realization.  That route is not refuted here and is exactly where the next calculation should go.

---

## 1. Homogeneous metric readout

Write the parent/plus FLRW metric in an arbitrary homogeneous lapse as

\[
\boxed{
 ds_+^2=-N^2dt^2+a^2d\Sigma^2.
}
\]

Let the minus physical metric be an algebraic homogeneous readout

\[
\boxed{
 ds_-^2=-M(N,a)^2dt^2+b(N,a)^2d\Sigma^2.
}
\]

Status: definition of the algebraic minisuperspace class.

No time derivatives, extrinsic curvature, canonical momentum, matter fields or history data enter `M,b` in this section.

Status: scope assumption.

Let the minus matter stress on its own metric be an isotropic perfect fluid

\[
T^-{}^\mu{}_\nu=\operatorname{diag}(-\rho,p,p,p).
\]

Status: `KNOWN_THEOREM` / perfect-fluid FLRW form.

Any overall Janus orientation sign is kept outside the following formulas.  We first compute the magnitude/tensorial pullback of the own-sheet stress.

---

## 2. Exact on-shell matter variation

For a matter action minimally coupled to the minus metric,

\[
\delta S_m^-
=\frac12\int d^4x\sqrt{|g_-|}\,T_-^{\mu\nu}\delta g^-_{\mu\nu}
\]

on the matter equations of motion, up to the usual boundary terms.

Status: `KNOWN_THEOREM` / definition of the stress tensor.

For the FLRW metric,

\[
\delta g^-_{00}=-2M\delta M,
\qquad
\delta g^-_{ij}=2b\gamma_{ij}\delta b.
\]

A direct contraction gives, per unit comoving spatial volume,

\[
\boxed{
\delta S_m^-
=\int dt\left[
-b^3\rho\,\delta M
+3Mb^2p\,\delta b
\right].
}
\]

Status: `PROVED_HERE`.

Now use

\[
\delta M=M_N\delta N+M_a\delta a,
\qquad
\delta b=b_N\delta N+b_a\delta a.
\]

Define the parent-effective homogeneous source by

\[
\boxed{
\delta S_m^-
=\int dt\left[
-a^3\rho_X\,\delta N
+3Na^2p_X\,\delta a
\right].
}
\]

Status: definition of the pulled-over FLRW density and pressure before the global Janus orientation sign.

---

## 3. Dimensionless stress-Jacobian matrix

Introduce

\[
\boxed{
A:=\frac{N}{M}M_N,
\qquad
B:=\frac{N}{b}b_N,
\qquad
C:=\frac{a}{M}M_a,
\qquad
D:=\frac{a}{b}b_a,
}
\]

and the four-volume ratio

\[
\boxed{
J:=\frac{Mb^3}{Na^3}.
}
\]

Status: definitions.

Then coefficient matching gives the exact formulas

\[
\boxed{
\rho_X
=J\left(A\rho-3Bp\right),
}
\]

\[
\boxed{
p_X
=J\left(Dp-\frac{C}{3}\rho\right).
}
\]

Status: `PROVED_HERE` by direct substitution.

For a constant equation of state

\[
p=w\rho,
\]

this becomes

\[
\boxed{
\rho_X
=J\left(A-3wB\right)\rho,
}
\]

\[
\boxed{
p_X
=J\left(wD-\frac C3\right)\rho.
}
\]

Status: `PROVED_HERE`.

Thus a universal metric Jacobian can generate EOS dependence through temporal/spatial mixing even though the metric readout itself carries no EOS label.

Status: `PROVED_HERE`.

This is the precise homogeneous form of the idea that the adjoint chain rule can contract both density and pressure components.

---

## 4. Target source shape

After the determinant ratio has been factored out, the source-audited Janus homogeneous endpoints require

\[
\boxed{
\Upsilon_0=1
}
\]

for dust and

\[
\boxed{
\Upsilon_{1/3}=\Omega,
\qquad
\Omega:=\frac ba
}
\]

for radiation.

Status: dust/radiation endpoints `SOURCE_JANUS` after the source-audited dictionary; `Omega` definition.

Demand that the pulled-over source preserve the own-sheet perfect-fluid EOS shape,

\[
\boxed{
\rho_X=J\Upsilon_w\rho,
\qquad
p_X=w\rho_X.
}
\]

Status: Janus FLRW target class / restricted EOS-preserving cross-source ansatz.

The overall negative Janus orientation can multiply both equations afterwards and does not affect the Jacobian conditions below.

---

## 5. Dust fixes the temporal block

For dust `w=0`, the exact formulas give

\[
\rho_X=JA\rho,
\qquad
p_X=-\frac J3C\rho.
\]

Matching

\[
\rho_X=J\rho,
\qquad
p_X=0
\]

requires uniquely

\[
\boxed{A=1,
\qquad
C=0.}
\]

Status: `PROVED_HERE`.

Thus in any universal algebraic metric map reproducing the Janus dust source while keeping the cross dust pressureless, the temporal readout Jacobian is locally identity-like:

\[
M_N=M/N,
\qquad
M_a=0.
\]

Status: `PROVED_HERE`.

---

## 6. Radiation then fixes the lapse--space mixing

For radiation `w=1/3`, the source formulas are

\[
\rho_X=J(A-B)\rho,
\]

\[
p_X=\frac J3(D-C)\rho.
\]

Using the dust conditions `A=1`, `C=0`, matching

\[
\rho_X=J\Omega\rho,
\qquad
p_X=\frac13J\Omega\rho
\]

requires uniquely

\[
\boxed{
B=1-\Omega,
\qquad
D=\Omega.
}
\]

Status: `PROVED_HERE`.

Therefore the full simultaneous dust+radiation first-jet target is

\[
\boxed{
(A,B,C,D)
=\left(1,\,1-\Omega,\,0,\,\Omega\right).
}
\]

Status: `PROVED_HERE`.

The crucial component is

\[
\boxed{
B=\frac N b\frac{\partial b}{\partial N}
=1-\frac ba.
}
\]

Status: `PROVED_HERE`.

Thus whenever `a != b`, the algebraic source pullback would need the **minus spatial scale to respond to a parent lapse variation**.

---

## 7. Perturbative form of the required cross derivative

On the symmetric first-order Janus tangent,

\[
\log\frac ax=\varepsilon r+O(\varepsilon^2),
\qquad
\log\frac bx=-\varepsilon r+O(\varepsilon^2),
\]

so

\[
\Omega=1-2\varepsilon r+O(\varepsilon^2).
\]

Status: previous/current `PROVED_HERE`.

Therefore

\[
\boxed{
B=2\varepsilon r+O(\varepsilon^2).
}
\]

Status: `PROVED_HERE`.

The radiation density factor is

\[
A-B
=1-2\varepsilon r+O(\varepsilon^2),
\]

so

\[
\boxed{\upsilon_1=-2r,}
\]

exactly the split-sensitive target found in the previous pass.

Status: `PROVED_HERE`.

This identifies the missing coefficient geometrically: in an algebraic full-metric pullback it would have to be carried by a lapse-to-spatial Jacobian entry.

---

## 8. Immediate no-go for canonical/projectable spatial readouts

In the current strict canonical architecture the physical spatial readouts are phase-space functions,

\[
q_\pm=q_\pm[z],
\]

while the parent lapse is a multiplier/descriptor, not a physical canonical coordinate.

Status: defining property of the current one-parent canonical class.

Therefore an **algebraic** spatial readout has

\[
\boxed{b_N=0}
\]

at fixed canonical state, hence

\[
\boxed{B=0.}
\]

Status: `PROVED_HERE`.

But simultaneous Janus dust+radiation matching requires

\[
B=1-\Omega.
\]

Hence away from the common point `Omega=1`,

\[
\boxed{
\texttt{REFUTED: a lapse-independent algebraic/canonical spatial readout reproduces both the dust and radiation Janus cross-source tensors while preserving their EOS shape.}
}
\]

Status: `REFUTED` for the declared algebraic/projectable class.

This is stronger than the previous direct-substitution scalar mismatch because it applies directly to the full homogeneous stress Jacobian.

---

## 9. Exact lapse-affinity theorem for two independent EOS sectors

One might try to evade Section 8 by allowing the minus spatial metric itself to depend algebraically on the parent lapse:

\[
M=M(N,z),
\qquad
b=b(N,z).
\]

Now require that the parent still possess one arbitrary homogeneous lapse multiplier and one scalar constraint.

For a homogeneous constant-`w` own-sheet fluid with independent conserved charge `Q_w`, the standard matter Hamiltonian is

\[
\boxed{
H_w(N)=M(N,z)Q_w b(N,z)^{-3w}.
}
\]

Status: `KNOWN_THEOREM` / standard reduced barotropic Hamiltonian evaluated on the readout metric.

For the parent lapse to remain an arbitrary first-class multiplier, the Hamiltonian must be affine/homogeneous linear in `N` for arbitrary independent values of the matter charges.

Status: `KNOWN_THEOREM` / Dirac-ADM multiplier structure, under the regular one-scalar assumption.

Take two distinct equations of state `w_1 != w_2` with independent charges.  Linearity requires

\[
M b^{-3w_1}=N f_1(z),
\]

\[
M b^{-3w_2}=N f_2(z).
\]

Divide the equations:

\[
\boxed{
b^{-3(w_1-w_2)}=\frac{f_1(z)}{f_2(z)}.}
\]

The right-hand side is lapse-independent, hence

\[
\boxed{b_N=0.}
\]

Status: `PROVED_HERE`.

Substituting back then gives

\[
\boxed{M=Nf_0(z)}
\]

for some lapse-independent factor.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{PROVED_HERE: exact homogeneous lapse affinity for two independent distinct EOS components forbids an algebraic lapse-dependent spatial readout.}
}
\]

In particular dust plus radiation force

\[
B=0.
\]

Combining with the Janus radiation condition gives

\[
\boxed{\Omega=1.}
\]

Hence

\[
\boxed{
\texttt{REFUTED: algebraic lapse--spatial mixing can supply the nontrivial Janus radiation factor while retaining one affine parent lapse for independent dust and radiation sectors.}
}
\]

Status: `REFUTED` under the stated source-rich two-EOS assumptions.

---

## 10. Open-set integrability no-go for the exact algebraic target

There is an independent algebraic obstruction even before invoking canonical lapse affinity.

Assume the full four Jacobian conditions

\[
A=1,
\quad C=0,
\quad B=1-\Omega,
\quad D=\Omega
\]

hold on a connected open set of the algebraic `(N,a)` readout.

Status: hypothesis for the integrability test.

The first two equations integrate locally to

\[
\boxed{M=cN}
\]

with constant `c` on the connected patch.  Common normalization fixes `c=1`.

Status: `PROVED_HERE`.

For `b`, the remaining equations are

\[
\boxed{
N\partial_N\ln b=1-\Omega,
\qquad
 a\partial_a\ln b=\Omega,
\qquad
\Omega=b/a.
}
\]

Status: `PROVED_HERE` rewrite.

Therefore

\[
\partial_{\ln N}\ln\Omega=1-\Omega,
\]

\[
\partial_{\ln a}\ln\Omega=\Omega-1.
\]

Adding them gives

\[
\boxed{
(\partial_{\ln N}+\partial_{\ln a})\ln\Omega=0,
}
\]

so `Omega` depends only on the ratio `N/a`.

Status: `PROVED_HERE`.

Along

\[
t:=\ln(N/a),
\]

the remaining equation is

\[
\boxed{
\frac{d\ln\Omega}{dt}=1-\Omega.
}
\]

Status: `PROVED_HERE`.

This first-order ODE has the equilibrium solution

\[
\Omega=1.
\]

By local uniqueness for smooth ODEs, any solution satisfying

\[
\Omega(t_0)=1
\]

at a common point is identically

\[
\boxed{\Omega=1}
\]

on the connected characteristic interval.

Status: `KNOWN_THEOREM` for ODE uniqueness plus `PROVED_HERE` application.

Since the common Janus/Milne branch contains `a=b`, a smooth open-set algebraic map satisfying the exact dust+radiation stress target cannot depart from the common branch without violating at least one of the Jacobian conditions.

Therefore

\[
\boxed{
\texttt{REFUTED: a smooth zero-derivative two-metric map on an open neighborhood of the common branch realizes the exact simultaneous dust+radiation Janus stress pullback and a nontrivial }a\neq b\texttt{ branch.}
}
\]

Status: `REFUTED` for the declared open-set algebraic class.

This no-go is independent of the canonical lapse-affinity theorem of Section 9.

---

## 11. Why this does not yet refute derivative-dependent readouts

If the induced minus metric depends on normal velocity, extrinsic curvature, canonical momentum, a first-order frame variable or another derivative datum, then the adjoint chain rule contains derivative/integration-by-parts terms.

Schematic example:

\[
\boxed{
 g_-=F(g_+,K_+)
}
\]

gives

\[
\boxed{
(Dg_-)^\dagger T_-
=F_g^\dagger T_-
-D_t\left(F_{\dot g}^\dagger T_-\right)
+\cdots.
}
\]

Status: `KNOWN_THEOREM` / Euler-Lagrange adjoint of a derivative-dependent field redefinition.

The algebraic 2x2 Jacobian theorem above is then incomplete because time derivatives of the stress and of the reconstruction coefficients contribute.

Status: `PROVED_HERE` as a scope statement.

Moreover the previous Route-B projectability analysis showed that **local** normal-velocity dependence can preserve lapse projectability after the Legendre transform, whereas a bare spatially nonlocal velocity kernel generically does not unless it carries the required normal-weight redressing.

Status: previous `PROVED_HERE`.

Therefore derivative/normal dependence is the minimal gravitational escape not killed by this note.

---

## 12. Relation to the matter-minimality no-go

A previous Brown/Taub/Schutz analysis proved that an invertible matter-variable redefinition or a conserved-current relabeling cannot generate the missing EOS-dependent factor while leaving exact own-sheet matter dynamics unchanged.

Status: previous `PROVED_HERE` / `REFUTED` harmless matter-side route.

The present result removes the simplest algebraic **gravity-side** route as well.

Thus the surviving minimal box is now substantially narrower:

\[
\boxed{
\text{derivative/normal/first-order gravitational reconstruction}
+\text{ projectable Legendre structure}
+\text{ own-sheet minimal matter}.
}
\]

Status: `CONJECTURE` as the preferred remaining completion route.

---

## 13. Minimal hypothesis that must change

The current strict class cannot keep all of the following simultaneously:

1. one universal algebraic minus metric for all matter species;
2. common-time unit lapse magnitude on the physical FLRW branch;
3. independent minimally coupled dust and radiation;
4. exact Janus dust and radiation cross-source weights;
5. one affine parent lapse / first-class scalar constraint;
6. nontrivial `a != b` cosmological branch.

Status: `PROVED_HERE` by Sections 8--10.

At least one assumption must change.

The least disruptive changes, in project-preference order, are:

- allow **derivative/normal/extrinsic-curvature** dependence in the gravitational readout and perform the full Legendre transform;
- realize the same structure in first-order Cartan/Holst variables with nonpropagating frame/soldering data;
- if necessary, allow a fixed nontrivial constraint-normal extension principle and then recompute HDA/rank;
- only as a less preferred option, relax exact own-sheet matter minimality or use species-dependent metric couplings.

Status: first two `CONJECTURE` completion routes; logical alternatives `PROVED_HERE`.

---

## 14. New P0 calculation

The next calculation should no longer test another algebraic `M(N,a),b(N,a)` ansatz.

Instead take the smallest **local normal-velocity** minisuperspace readout

\[
\boxed{
M=N\,\mathcal M(a,K),
\qquad
b=\mathcal B(a,K),
\qquad
K:=\frac{\dot a}{N a}
}
\]

or the equivalent first-order canonical/Holst representation.

Requirements:

1. physical common-time branch `M=N` on shell;
2. physical `b` equals the Janus minus scale readout;
3. the Euler-Lagrange adjoint supplies the missing radiation coefficient `upsilon_1=-2r`;
4. the Legendre transform remains affine in the arbitrary parent lapse;
5. the gravitational Hessian/rank remains the one-parent rank;
6. dust remains unchanged at the same order;
7. no matter EOS parameter is inserted into the gravitational map.

Status: `OPEN`.

A failure already in this smallest derivative-dependent local class would move the project substantially closer to a genuine homogeneous no-go for the one-parent matter-minimal completion.

---

## Claim-status summary

- `KNOWN_THEOREM`: on-shell metric variation of a minimally coupled matter action is `1/2 integral sqrt(g) T^{mu nu} delta g_mu nu`.
- `PROVED_HERE`: an algebraic FLRW metric map has pulled-over source `rho_X=J(A rho-3B p)`, `p_X=J(Dp-C rho/3)`.
- `PROVED_HERE`: simultaneous Janus dust and radiation EOS-preserving matching fixes `(A,B,C,D)=(1,1-Omega,0,Omega)`.
- `PROVED_HERE`: the required first radiation lapse--space cross coefficient is `B=2 epsilon r+...`, equivalent to `upsilon_1=-2r`.
- `REFUTED`: a lapse-independent algebraic/canonical spatial readout produces both Janus dust and radiation source tensors away from `Omega=1`.
- `PROVED_HERE`: exact lapse affinity for two independent distinct EOS sectors forces any algebraic spatial readout to be lapse-independent.
- `REFUTED`: algebraic lapse--spatial mixing repairs the Janus radiation factor while preserving one affine parent lapse for independent dust+radiation.
- `REFUTED`: a smooth zero-derivative metric map on an open neighborhood of the common branch satisfies the exact simultaneous dust+radiation stress target and has a nontrivial `a != b` branch.
- `OPEN`: local derivative/normal/extrinsic-curvature readout with projectable Legendre transform.
- `CONJECTURE`: the minimal viable completion, if it exists, lies in that derivative/first-order gravitational reconstruction rather than algebraic metric pullback or harmless matter relabeling.
