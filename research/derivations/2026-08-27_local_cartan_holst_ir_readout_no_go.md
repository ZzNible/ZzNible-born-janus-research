# Local finite-jet Cartan/Holst IR readout no-go

Date: 2026-08-27

## 1. Purpose

The current classical frontier is the construction of one parent scalar constraint in a first-order Cartan/Holst formulation with one gravitational phase space and two physical metric readouts. Before computing the full moment-map integrability form

\[
\alpha_N=\iota_{X_N^{diag}}\Omega_{BJ},
\]

we should first ask whether the simplest **local finite-jet first-order readout class** can even satisfy the required Janus infrared tangent.

The answer is no under a precise set of assumptions.

The obstruction is stronger than the old metric-only pointwise no-go because it also allows a Lorentz connection and arbitrary but finite covariant derivatives. The key is infrared scaling: on the torsionless graviton sector, every genuinely connection/curvature-dependent covariant correction carries positive powers of momentum and therefore vanishes relative to the algebraic metric term as `k -> 0`. It cannot change a `+1` tangent into the required `-1` tangent.

## 2. Assumptions

Let the parent variables be a tetrad and Lorentz connection

\[
(e^I{}_{\mu},\omega_\mu{}^{IJ}),
\]

with standard local Lorentz transformation law and no independent second tetrad kinetic sector.

Consider a candidate minus metric readout

\[
\boxed{
g^-_{\mu\nu}=F_{\mu\nu}[e,\omega]
}
\]

subject to:

**L1. Locality / finite jet.** `F` depends on finitely many spacetime derivatives of `e,omega` at the same point.

**L2. Analyticity around Minkowski.** `F` has a regular Taylor expansion around

\[
\bar e^I{}_{\mu}=\delta^I{}_{\mu},\qquad \bar\omega_\mu{}^{IJ}=0.
\]

**L3. Diff and local-Lorentz covariance.** `F` is a genuine symmetric spacetime 2-tensor and contains no fixed spacetime vector, foliation, reference tetrad or extra tensor field.

**L4. Same flat background.** At the symmetric vacuum,

\[
\boxed{F[\bar e,0]=\eta_{\mu\nu}.}
\]

**L5. Vacuum torsionless graviton sector.** The physical long-wavelength graviton tangent is evaluated on the vacuum Cartan/Holst constraint surface, where the connection is the torsionless spin connection of `e` to linear order.

**L6. Required Janus IR tangent.** On physical graviton directions,

\[
\boxed{Dg^-\cdot h=-h+o(1)\qquad(k\to0)}
\]

after the usual common-background identification/folding.

The theorem below concerns L1-L6 only.

## 3. Zero-jet covariant part

First ignore all derivatives.

A local Lorentz-invariant symmetric spacetime 2-tensor built algebraically from one nondegenerate tetrad and the invariant internal tensors `eta_IJ`, `epsilon_IJKL`, with no additional internal/spacetime tensor, reduces to a scalar multiple of the tetrad metric:

\[
F^{(0)}_{\mu\nu}=c\,g_{\mu\nu},
\qquad
g_{\mu\nu}=e^I{}_{\mu}\eta_{IJ}e^J{}_{\nu}.
\]

Status: prior `PROVED_HERE` / natural algebraic readout result.

The same-background condition L4 fixes

\[
\boxed{c=1.}
\]

Therefore the algebraic tangent is

\[
\boxed{DF^{(0)}\cdot h=+h.}
\]

Status: `PROVED_HERE`.

This is already the opposite of the Janus physical tangent required in L6.

## 4. A naked Lorentz connection cannot repair the algebraic tangent

The Lorentz connection transforms inhomogeneously,

\[
\omega\mapsto\Lambda\omega\Lambda^{-1}+\Lambda d\Lambda^{-1}.
\]

Therefore a locally Lorentz-covariant tensor cannot depend on a naked `omega` in an uncancelled way. Connection dependence must be organized into covariant quantities such as torsion, curvature and their covariant derivatives:

\[
T^I=De^I,
\qquad
R^{IJ}=d\omega^{IJ}+\omega^I{}_K\wedge\omega^{KJ},
\]

possibly together with contractions by `e`.

Status: `KNOWN_THEOREM` / standard gauge-covariant construction principle.

Thus an independent connection does not provide a new zero-derivative Lorentz-covariant linear tensor capable of flipping the metric tangent.

## 5. Torsion cannot contribute a symmetric rank-2 term linearly on the vacuum graviton sector

Convert torsion to spacetime indices,

\[
T_{\rho\mu\nu}=e_{\rho I}T^I{}_{\mu\nu},
\qquad
T_{\rho\mu\nu}=-T_{\rho\nu\mu}.
\]

With only `eta` and `epsilon` available, one torsion tensor can be contracted to vector/pseudovector irreducible pieces, e.g.

\[
T_\mu=T^\nu{}_{\mu\nu},
\qquad
S^\mu\sim\epsilon^{\mu\nu\rho\sigma}T_{\nu\rho\sigma},
\]

but there is no nonzero Lorentz-covariant **symmetric rank-2 tensor linear in torsion** without an additional vector/tensor to supply the second free index.

Status: `PROVED_HERE` by index/representation counting.

More importantly, under L5 the physical vacuum graviton tangent is torsionless:

\[
\boxed{\delta T^I=0.}
\]

Hence every term linear in torsion vanishes on the physical graviton tangent even if an exotic contraction were introduced.

Status: `PROVED_HERE` under L5.

Quadratic torsion starts at second perturbative order and cannot modify the required linear IR character.

## 6. Curvature corrections are derivative-suppressed in the IR

On the torsionless linearized graviton sector,

\[
\delta\omega\sim\partial h,
\]

and therefore

\[
\boxed{\delta R\sim\partial^2h.}
\]

Any local symmetric 2-tensor linear in curvature is a linear combination of curvature contractions/duals and therefore has Fourier scaling

\[
\delta F_R(k)=O(k^2 h(k)).
\]

Status: `PROVED_HERE`.

Terms with additional covariant derivatives scale with still higher positive powers of `k`:

\[
\delta(D^nR)=O(k^{n+2}h).
\]

Status: `PROVED_HERE`.

A finite-jet analytic readout therefore has physical linear symbol of the form

\[
\boxed{
DF(k)=I+\sum_{r\ge1}^{r_{max}}\mathcal P_r(k),
}
\]

where every non-algebraic polynomial symbol satisfies

\[
\mathcal P_r(k)\to0\qquad(k\to0)
\]

on the torsionless graviton sector.

Hence

\[
\boxed{
\lim_{k\to0}DF(k)=+I.
}
\]

Status: `PROVED_HERE` under L1-L5.

This contradicts L6.

## 7. The no-go theorem

Under L1-L6,

\[
\boxed{
\text{no local analytic finite-jet Diff/Lorentz-covariant Cartan/Holst metric readout exists.}
}
\]

More explicitly,

\[
\boxed{
\lim_{k\to0}Dg^-(k)=+I
\neq
-I.
}
\]

Status: `PROVED_HERE`.

Therefore the completion class

> one tetrad/connection parent + second physical metric obtained as a local analytic finite-jet covariant functional of that same tetrad/connection, with no additional structure, and with Janus `-I` physical tangent in the infrared

is

\[
\boxed{\texttt{REFUTED}.}
\]

## 8. Why the constant choice `g_-=-g_+` is not an escape

One might try to choose the zero-jet coefficient `c=-1`.

Then the background is

\[
g^-_{\mu\nu}=-\eta_{\mu\nu},
\]

so L4 is abandoned.

Moreover a constant nonzero rescaling of a metric leaves its Levi-Civita connection unchanged:

\[
\Gamma[cg]=\Gamma[g].
\]

Status: `PROVED_HERE`.

Consequently `g_-=-g_+` by itself gives the same unparametrized geodesics/connection and does not generate the Janus Newtonian opposite acceleration mechanism.

Status: `PROVED_HERE`.

Thus the global sign is at most a signature/convention change, not the required nontrivial physical readout.

## 9. What is minimally required to evade the theorem

To change the zero-momentum physical character from `+1` to `-1`, at least one assumption must fail.

### 9.1 Nonlocal inverse derivatives

A derivative-built covariant quantity can acquire an `O(k^0)` action if accompanied by an inverse operator, for example schematically

\[
\Box^{-1}R_{\mu\nu},
\qquad
\Delta^{-1}R_{ij},
\]

or a TT/York projector.

Such operators are nonlocal and require a Green/boundary prescription.

Status: `PROVED_HERE` as Fourier scaling.

### 9.2 Additional nonzero background structure

A second tetrad, soldering tensor, clock/frame field or boundary normal can provide an algebraic involution at `k=0`.

Status: `PROVED_HERE` as the logical way to evade the invariant-tensor counting.

Whether it introduces independent physical DOF depends on its constraints/reconstruction and remains `CONJECTURE` for the surviving candidates.

### 9.3 Nonanalytic local response

A symbol nonanalytic at `k=0`, e.g. involving ratios of derivatives, can also evade the polynomial finite-jet argument. Such a structure is effectively singular/nonlocal in the IR and lies outside L1-L2.

Status: `PROVED_HERE` as a scope statement.

## 10. Consequence for the scalar-constraint program

This theorem changes the immediate Cartan/Holst target.

There is no reason to spend effort computing

\[
\alpha_N=\iota_{X_N}\Omega
\]

for a strictly local finite-jet second metric readout satisfying L1-L5: that class already fails at the kinematic/IR gate.

Status: `PROVED_HERE`.

The parent kinetic variables may remain local standard Cartan/Holst, but the **physical minus readout** must belong to one of the nonlocal/relational/boundary classes.

Therefore the classical survivor is more specifically

\[
\boxed{
\text{local one-pair Cartan/Holst parent}
+\text{nonlocal/relational two-metric readout}.
}
\]

Status: `CONJECTURE` as the completion architecture; necessity of leaving the finite-jet class is `PROVED_HERE`.

## 11. Relation to the York-clock route

The project already contains exactly the kind of nonlocality required by Section 9:

\[
T=-\kappa\Delta^{-1}\pi,
\]

and the dressed momentum

\[
\Pi_T^{ij}
=\pi^{ij}
-\frac{\sqrt q}{2\kappa}
\left(D^iD^j\widetilde T-q^{ij}D^2\widetilde T\right).
\]

The inverse Laplacian carries a nontrivial `k^0` projector in Fourier space and therefore is not constrained by the present finite-jet IR theorem.

Status: `PROVED_HERE`.

This does **not** prove the York/clock readout closes the scalar constraint. It proves that the York/boundary/pseudodifferential class is the correct place to perform the `delta alpha_N` test.

## 12. Compact-support version of the argument

The Fourier statement can be reformulated without plane waves. Take a smooth TT wave packet `h_L(x)` of characteristic scale `L` and compact support enlarged with `L`, normalized so that `||h_L||` stays finite as `L->infinity`.

For any fixed finite-order local differential operator `D_r` of positive derivative order `r`,

\[
\frac{\|D_r h_L\|}{\|h_L\|}=O(L^{-r}).
\]

Status: `PROVED_HERE` by rescaling.

Thus every finite-derivative covariant correction disappears relative to the algebraic `+h_L` term for sufficiently long-wavelength compact-support packets:

\[
\frac{\|DF[h_L]-h_L\|}{\|h_L\|}\to0.
\]

It cannot approach `-h_L`.

Status: `PROVED_HERE`.

Therefore the no-go is not an artifact of using exact Fourier plane waves or boundary-noncompact configurations.

## 13. New classical priority

The next decisive calculation should now be done directly in the **pseudodifferential York/clock-dressed reduced class**, not in a local Cartan ansatz:

1. choose the simplest off-shell `Q_±[q,Pi_T]` whose physical tangent is odd;
2. derive its matter-induced symplectic potential `Theta_mix` before solving the scalar constraint;
3. compute `Omega_mix=delta Theta_mix`;
4. include the state-dependent normal/frame pull-over;
5. form `alpha_N=i_{X_N^diag}Omega_BJ`;
6. test `delta alpha_N` on long-wavelength compact-support TT + independent scalar-matter packets.

If a physical nonzero residue remains, the surviving instantaneous pseudodifferential readout class is refuted. If it closes, we will have the first nontrivial scalar-moment-map PASS beyond pure kinematics.
