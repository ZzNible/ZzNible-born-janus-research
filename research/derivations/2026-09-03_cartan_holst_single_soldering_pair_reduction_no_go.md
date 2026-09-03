# Minimal Cartan/Holst soldering pair: exact Dirac reduction and no-go

**Date:** 2026-09-03

## Executive result

This note tests the smallest local first-order repair still compatible with the one-gravitational-phase-space program: add one auxiliary soldering canonical pair to a Cartan/Holst parent, impose two regular second-class constraints, eliminate the pair exactly, and ask whether it can repair the parent scalar/HDA obstruction while preserving strictly independent matter sectors.

The answer is negative for the minimal regular classes.

1. A **holonomic** soldering pair

\[
\pi_s\approx0,\qquad s-S[z]\approx0
\]

is exactly inert on the parent gravitational Dirac bracket. It only substitutes `s=S[z]` into the readouts. It cannot repair any pre-existing scalar/HDA bracket obstruction.

2. The most general regular **graph-type symplectically active** one-pair extension

\[
\pi_s-A[z]\approx0,\qquad s-S[z]\approx0
\]

reduces the symplectic potential to

\[
\Theta_{red}=\Theta_H+A\,\delta S,
\]

so it changes the symplectic structure without adding physical DOF. However its Poisson correction is skew. Therefore it cannot cancel the symmetric nonlocal mixed-readout kernel already forced by the 2PM vacuum scalar constraint. The existing mixed two-matter/HDA no-go survives unchanged in its decisive symmetric part.

3. If instead `s` is left as an ordinary zero-velocity algebraic auxiliary whose secondary constraint is `partial_s C=0`, then strict matter-independence forces it out of the physical metric as soon as two independently variable equations of state are admitted. Dust plus radiation already imply

\[
\partial_s \ell=0,\qquad \partial_s B=0.
\]

4. Allowing the auxiliary equation to depend on matter makes the eliminated readout explicitly matter-dependent and generates Schur-complement matter self/cross interactions. That abandons the strict `g_\pm[z]` architecture and, generically, own-sheet minimal geodesic matter.

Thus the smallest regular Cartan/Holst zero-DOF soldering repair is closed under the assumptions tested.

The minimal assumption that must change is no longer merely “add one auxiliary”. One must instead abandon at least one of:

- strict matter-independent readouts;
- strictly additive independent matter scalar constraints;
- regular pure-gravity second-class reduction;
- or exact nonlinear/local Janus source matching.

---

## 1. First-order parent setup

After time gauge, the Holst/Ashtekar-Barbero gravitational phase space is described schematically by one canonical field pair `z=(E,K)` (or `(E,A)` with `K=(A-Gamma[E])/gamma`) plus Gauss, spatial Diff and scalar constraints.

Status: `KNOWN_THEOREM`.

For the present structural calculation, only the symplectic form matters. Write

\[
\boxed{\Omega_H}
\]

for the parent gravitational symplectic form and

\[
\boxed{\{\cdot,\cdot\}_H}
\]

for its Poisson bracket.

Add one auxiliary soldering canonical pair

\[
\boxed{(s,\pi_s)},
\qquad
\{s,\pi_s\}=1.
\]

In field theory `s=s(x)` may be a local scalar/tensor component; in the homogeneous reduction it is one scalar mode. The algebra below is pointwise/functional and does not depend on the isotropic normalization.

The extended symplectic potential is

\[
\boxed{\Theta_{ext}=\Theta_H+\pi_s\,\delta s.}
\]

---

## 2. Regular graph-type second-class pair

Consider the most general graph-type constraints affine in the auxiliary pair,

\[
\boxed{\phi_1=\pi_s-A[z]\approx0,}
\]

\[
\boxed{\phi_2=s-S[z]\approx0,}
\]

where `A[z]` and `S[z]` are pure-gravity functionals.

Status: candidate class under test.

Their constraint matrix is

\[
C_{AB}=\{\phi_A,\phi_B\},
\]

with

\[
\boxed{C_{12}=-\Delta,\qquad C_{21}=\Delta,}
\]

\[
\boxed{\Delta:=1-\{A,S\}_H.}
\]

Therefore the pair is regular second-class whenever

\[
\boxed{\Delta\neq0.}
\]

Status: `PROVED_HERE`.

The extended gravitational dimension is increased by two canonical dimensions and the two second-class constraints remove exactly two dimensions. Hence no physical gravitational DOF is added.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

---

## 3. Exact reduced symplectic form

Pull the extended symplectic potential back to the second-class surface:

\[
\pi_s=A[z],\qquad s=S[z].
\]

Then

\[
\boxed{\Theta_{red}=\Theta_H+A\,\delta S.}
\]

Hence, up to the global sign convention for `Omega=\pm\delta\Theta`,

\[
\boxed{\Omega_{red}=\Omega_H+\delta A\wedge\delta S.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the exact first-order meaning of a symplectically active zero-DOF soldering pair.

For functionals `F[z],G[z]`, the exact Dirac bracket is

\[
\boxed{
\{F,G\}_D
=\{F,G\}_H
+\frac{
\{F,S\}_H\{A,G\}_H
-\{F,A\}_H\{S,G\}_H
}{\Delta}.
}
\]

Status: `PROVED_HERE`.

---

## 4. Holonomic soldering is exactly inert

The smallest apparently natural choice is

\[
\boxed{A=0,}
\]

that is

\[
\pi_s\approx0,\qquad s-S[z]\approx0.
\]

Then

\[
\Delta=1,
\]

\[
\boxed{\Theta_{red}=\Theta_H,}
\]

\[
\boxed{\Omega_{red}=\Omega_H,}
\]

and therefore

\[
\boxed{\{F,G\}_D=\{F,G\}_H}
\]

for every pure-gravity functional `F,G`.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus a holonomic second-class soldering variable does **nothing** to the parent scalar/HDA bracket. It merely replaces

\[
s\mapsto S[z]
\]

inside the metric readouts.

Consequently:

\[
\boxed{
\texttt{REFUTED: a single holonomic zero-DOF soldering pair can repair a pre-existing scalar/HDA obstruction by Dirac-bracket reaction.}
}
\]

It has no such reaction.

---

## 5. Homogeneous interpretation

In one isotropic gravitational canonical pair `(q,p)`, every regular two-form is locally

\[
\Omega_{red}=f(q,p)\,dq\wedge dp,
\qquad f\neq0.
\]

Therefore the active one-pair correction `delta A wedge delta S` changes only the local symplectic density and is locally Darboux-canonicalizable.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

This does not make it physically empty in a fixed readout chart, but it shows that homogeneous minisuperspace by itself cannot establish a new gravitational DOF or a new independent soldering datum.

A homogeneous scalar constraint has no nontrivial spatial HDA self-bracket test, so a minisuperspace PASS cannot prove 3+1 closure.

Status: `PROVED_HERE` as a limitation of the reduction.

---

## 6. Why the active one-pair correction cannot cure the known 3+1 mixed obstruction

The project has already established, for the one-parent two-matter scalar problem, that the generic 2PM common readout requires a momentum-dependent nonlocal kernel. In the notation

\[
q_\pm=q_0\pm Q+C_2[Q,P]+\cdots,
\]

with

\[
\mathcal A:=D_PC_2,
\]

the mixed readout Poisson kernel contains the symmetric combination

\[
\boxed{\operatorname{Sym}\Pi_{+-}^{(1)}=E\mathcal A^*+\mathcal A E^*.}
\]

Status: `PROVED_HERE` from the previous 2PM scalar/HDA analysis.

The vacuum scalar relation forces `D_PC_2` to contain the inverse-differential response needed to solve

\[
R^{(1)}[C_2]=P^2-R^{(2)}[Q,Q].
\]

Hence the relevant symmetric part is generically nonzero and nonlocal.

Status: `PROVED_HERE` from the previous principal-symbol calculation.

Now add the present pure-gravity one-pair auxiliary. Its reduced symplectic correction is

\[
\boxed{\delta\Omega=\delta A\wedge\delta S,}
\]

which is skew by construction. The induced first correction to the Poisson tensor is likewise skew-adjoint.

Therefore its contribution to the symmetric part of the cross-readout bracket vanishes at the order where the previous obstruction was isolated:

\[
\boxed{
\delta\big(\operatorname{Sym}\Pi_{+-}^{(1)}\big)=0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the active one-pair graph auxiliary is an explicit realization of the general regular pure-gravity auxiliary theorem already obtained in the project: it cannot cancel the symmetric nonlocal mixed-stress kernel.

Therefore

\[
\boxed{
\texttt{REFUTED: one regular pure-gravity symplectically active soldering pair repairs the known mixed two-matter scalar/HDA obstruction while preserving strict additivity and matter independence.}
}
\]

---

## 7. Alternative: ordinary algebraic auxiliary with no imposed graph constraint

There is another logically distinct use of a zero-velocity soldering variable.

Take

\[
\pi_s\approx0
\]

as the primary constraint and let preservation generate

\[
\boxed{\chi_s=\partial_s C\approx0.}
\]

Suppose the minus physical FLRW readout is

\[
N_-=N\,\ell(z,s),
\qquad
b=B(z,s),
\]

and a conserved homogeneous constant-w matter component has reduced scalar contribution

\[
\boxed{C_w^-=E_w\,\ell(z,s)\,B(z,s)^{-3w}.}
\]

Status: standard homogeneous perfect-fluid reduction under the stated readout.

Then the matter contribution to the secondary soldering equation is

\[
\boxed{
\partial_s C_w^-
=E_w\ell B^{-3w}
\left(
\partial_s\ln\ell
-3w\partial_s\ln B
\right).
}
\]

Status: `PROVED_HERE`.

---

## 8. Two-EOS matter-independence theorem

Demand that the soldering equation remain **pure gravity**, so that the physical readout is `g_-[z]` rather than `g_-[z,psi]`, for arbitrary independently variable amplitudes of two matter components with distinct equations of state `w_1\neq w_2`.

Because their amplitudes are independent, each coefficient must vanish separately:

\[
\partial_s\ln\ell
-3w_1\partial_s\ln B=0,
\]

\[
\partial_s\ln\ell
-3w_2\partial_s\ln B=0.
\]

Subtracting,

\[
3(w_2-w_1)\partial_s\ln B=0.
\]

Hence

\[
\boxed{\partial_s B=0,}
\]

and then

\[
\boxed{\partial_s\ell=0.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

For the actual Janus benchmark, dust and radiation already suffice:

\[
w_d=0,\qquad w_r=\frac13.
\]

Dust gives `partial_s ell=0`; radiation then gives `partial_s B=0`.

Therefore:

\[
\boxed{
\texttt{REFUTED: an unconstrained algebraic soldering variable can both remain matter-independent and nontrivially control the physical FLRW metric when dust and radiation are independently admissible.}
}
\]

This theorem does not use the reciprocal ansatz and does not depend on the detailed Janus dust/radiation ODEs.

---

## 9. If the auxiliary is allowed to depend on matter

Drop strict matter independence and solve

\[
\partial_s C(z,s,\psi_+,\psi_-)=0
\]

for

\[
s=s_*(z,\psi_+,\psi_-).
\]

Assume a regular Hessian

\[
C_{ss}\neq0.
\]

The reduced scalar is

\[
C_{red}(z,\psi_+,\psi_-)
=C(z,s_*(z,\psi_+,\psi_-),\psi_+,\psi_-).
\]

By the envelope theorem, first derivatives contain the direct partial derivative because `C_s=0`. But second derivatives contain the Schur complement

\[
\boxed{
C_{red,XY}
=C_{XY}-C_{Xs}C_{ss}^{-1}C_{sY}.
}
\]

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

For two independently variable matter amplitudes `E_1,E_2` entering as

\[
C=C_0(z,s)+E_1F_1(z,s)+E_2F_2(z,s),
\]

one obtains

\[
\boxed{
\frac{\partial^2C_{red}}{\partial E_1\partial E_2}
=-F_{1,s}\,C_{ss}^{-1}\,F_{2,s}.
}
\]

Unless one coupling derivative vanishes, eliminating `s` generates a direct effective interaction between the matter components.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

For a single matter component,

\[
\boxed{
\frac{\partial^2C_{red}}{\partial E^2}
=-F_s^2C_{ss}^{-1},
}
\]

so an originally linear ideal-fluid energy term becomes nonlinear after elimination whenever the auxiliary actually responds to that matter.

Status: `PROVED_HERE`.

Thus matter-dependent auxiliary elimination abandons the strict independent-minimal-matter architecture rather than repairing it for free.

---

## 10. Matter-dependent momentum constraint is no escape

One might keep the graph condition `s=S[z]` pure gravity but use a matter-dependent momentum constraint

\[
\pi_s-A[z,\psi_+,\psi_-]\approx0.
\]

On the reduced surface,

\[
\Theta_{red}=\Theta_H+A[z,\psi_+,\psi_-]\,\delta S[z].
\]

Therefore the symplectic form contains matter-gravity mixed pieces

\[
\boxed{
\delta_\psi A\wedge\delta S.
}
\]

These induce nonzero matter-gravity and generically cross-matter Dirac brackets.

Status: `PROVED_HERE`.

So the price is again explicit non-minimal matter symplectic coupling.

---

## 11. Constraint-count result

For the pure-gravity regular graph pair, the extended gravitational canonical dimension changes as

\[
2n\to2n+2\to2n
\]

after the two second-class constraints.

Thus the auxiliary pair does not create a second graviton.

Status: `PROVED_HERE`.

If the parent Gauss, spatial Diff and scalar constraints remain first-class under the reduced Dirac bracket, the physical gravitational DOF count is unchanged.

Status: `KNOWN_THEOREM` / conditional.

But the present calculation shows that the smallest regular auxiliary pair does not supply the missing scalar/HDA repair under the strict matter-independent additive architecture.

---

## 12. Precise no-go

Under the assumptions:

1. one Cartan/Holst gravitational phase space;
2. two independent minimal matter sectors;
3. physical metric readouts depend only on gravitational variables after reduction;
4. the auxiliary soldering sector is regular, pure gravity and carries no physical DOF;
5. the parent matter scalar is additive before reduction;
6. the previously established 2PM vacuum common response and mixed-stress HDA test are retained;

then a single regular second-class soldering pair cannot repair the parent scalar constraint closure.

Proof split:

- holonomic pair: Dirac bracket is exactly unchanged;
- symplectically active pure-gravity graph pair: only skew Poisson reaction is added, leaving the decisive symmetric mixed kernel unchanged;
- unconstrained algebraic auxiliary: two independent EOS force it out of the metric if its equation is matter-independent;
- matter-dependent auxiliary: induces explicit effective matter interactions / matter-dependent readouts.

Therefore:

\[
\boxed{
\texttt{REFUTED: minimal regular one-pair Cartan/Holst zero-DOF soldering repair under the strict Born-Janus one-phase-space matter-independent architecture.}
}
\]

---

## 13. What assumption must now change

Adding more of the **same kind** of regular pure-gravity auxiliary is not motivated: the previous general auxiliary theorem already shows that a regular pure-gravity Dirac correction cannot cancel the symmetric nonlocal mixed kernel at the decisive order.

The remaining local exits are qualitatively different:

### A. Matter-dependent auxiliary/readout

Mathematically possible in principle, but it introduces Schur-complement self/cross interactions and abandons strict independent minimal matter/geodesic sectors.

Status: available only after changing a core assumption.

### B. Non-additive parent matter scalar

Introduce an explicit mixed gravitationally mediated primitive or a common matter constraint. This changes the architecture and must be tested against own-sheet matter equations.

Status: open but no longer the minimal chain-rule program.

### C. Singular/nonregular constraint conversion

Let the auxiliary constraint matrix become degenerate so that an additional gauge symmetry/constraint can emerge. This is not a regular second-class elimination and requires a fresh DOF and stability analysis.

Status: `CONJECTURE`, high risk.

### D. Modify exact nonlinear/local Janus source law

Retain the robust linear source difference and one-graviton structure, but do not demand the historical nonlinear FLRW cross-source factors as exact fundamental equations.

Status: increasingly favored by the accumulated no-go results, but still a theory-choice `CONJECTURE`.

---

## 14. Current frontier

The project should not next add a second arbitrary soldering field.

The cleanest falsification target is now the assumption that the exact published nonlinear source factors must be fundamental while preserving all of:

\[
\boxed{
\text{one phase space}
+\text{strictly independent minimal matter}
+\text{local regular first-order parent}
+\text{exact Janus nonlinear cross-source law}.
}
\]

The next pass should derive a compact theorem that combines:

- the chain-rule source structure;
- the two-EOS auxiliary theorem above;
- the 2PM symmetric mixed-bracket obstruction;
- and the published dust/radiation factors;

and identify the **minimal historical Janus assumption** that must be relaxed while preserving the linear `T_+-T_-` phenomenology and the JSG/Kerr grading.