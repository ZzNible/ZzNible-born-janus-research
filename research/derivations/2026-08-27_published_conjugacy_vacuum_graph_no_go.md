# Published conjugacy vs one-phase-space graph — vacuum no-go

Date: 2026-08-27

## Source-faithful starting point

In the 2007 Janus/CITV formulation, the authors write

\[
S_+(g_+)=\chi(T_+-T_-),
\]

\[
S_-(g_-)=\chi(T_--T_+),
\]

and motivate this by a stated conjugacy relation

\[
S_+(g_+)=-S_-(g_-),
\]

followed by the claim that the two metrics are not independent and that knowing `g_+` allows `g_-` to be deduced.

Status of the equations/claim as statements in the source: `SOURCE_JANUS`.

The 2025 Petit–d'Agostini comparison again presents Janus as a genuinely bimetric theory with two Einstein tensors and opposite Einstein constants/cross-interaction terms. It does not provide a canonical one-phase-space constraint identifying the radiative Cauchy data of the two metrics.

Status: `SOURCE_JANUS` for what the paper writes; absence of a one-phase-space graph is a source audit statement, not a claim that no unpublished construction exists.

## Vacuum degeneracy

Set both matter sectors to zero in the 2007 system. Then

\[
S_+(g_+)=0,
\qquad
S_-(g_-)=0.
\]

The stated conjugacy equation

\[
S_+(g_+)=-S_-(g_-)
\]

reduces to `0=0`. It imposes no relation between the vacuum Cauchy data of `g_+` and `g_-`.

Linearize around Minkowski:

\[
g_\pm=\eta+h_\pm.
\]

Then

\[
G^{(1)}[h_+]=0,
\qquad
G^{(1)}[h_-]=0.
\]

An explicit counterexample to uniqueness is

\[
h_+=0,
\qquad
h_-^{TT}=\epsilon\,e^{TT}\cos(k\cdot x),
\qquad
k^2=0.
\]

This satisfies the linear vacuum equations and the Einstein-tensor conjugacy relation, while `h_-` contains an arbitrary physical TT gravitational wave not determined by `h_+`.

Therefore:

\[
\boxed{
S_+(g_+)=-S_-(g_-)
\text{ does not by itself make the metrics non-independent.}
}
\]

Status: `PROVED_HERE`.

The PDE relation determines Einstein tensors, not the full metric Cauchy data. Its kernel contains the full homogeneous vacuum spin-2 sector (plus gauge).

## Hyperbolic-graph obstruction

Trying to use

\[
\mathcal C_{\mu\nu}=G_{\mu\nu}[g_-]+G_{\mu\nu}[g_+]=0
\]

as the differential constraint defining an auxiliary `g_-` does not produce a second-class graph. At linear order its principal part is hyperbolic. Solving for `h_-` gives

\[
h_-=-h_+ + h_{\rm hom}+\text{gauge},
\]

where `h_hom` is an arbitrary vacuum solution carrying two TT polarizations.

To remove `h_hom` one must supply extra initial/boundary conditions or a Green-function prescription. That is extra information not contained in the Einstein-tensor relation itself.

Status: `PROVED_HERE`.

## Structural trilemma

For a second metric satisfying an Einstein-type hyperbolic equation, a one-graviton completion must choose one of:

1. keep its independent homogeneous TT data — then there is a second graviton;
2. remove homogeneous data by a time-boundary/Green-function prescription — then the readout is history/nonlocal in time, and the ordinary single-history variational retarded/advanced-adjoint obstruction applies under the assumptions already recorded in the project;
3. impose additional phase-space graph constraints identifying the second metric's physical Cauchy data with functionals of the first phase space.

Under the current project assumptions, option 3 is the preferred route.

Status: `PROVED_HERE` as a logical trilemma under the stated assumptions.

## Minimal physical graph at 1PM

After gauge reduction, each massless metric has two TT configuration modes and their two conjugate momenta. Two independent metrics therefore have eight physical TT phase-space dimensions per spatial point. One graviton requires four.

In the oriented two-sheet convention

\[
\Omega_{\rm tot}=\Omega_+-\Omega_-,
\]

so

\[
\{h_+^A,p_{+B}\}=\delta^A{}_B,
\qquad
\{h_-^A,p_{-B}\}=-\delta^A{}_B,
\qquad A=1,2.
\]

The linear Janus graph can be written

\[
\chi_h^A=h_-^A+h_+^A\approx0,
\]

\[
\chi_p^A=p_-^A-p_+^A\approx0.
\]

Then

\[
\{\chi_h^A(x),\chi_p^B(y)\}
=-2\delta^{AB}\delta(x-y),
\]

with the other TT graph brackets vanishing. Hence the four physical graph constraints are second-class and remove exactly the second TT pair.

Status: `PROVED_HERE` in the linear reduced TT benchmark and stated orientation convention.

The momentum sign changes if the sheet-normal/orientation convention is changed; the invariant statement is that the graph is anti-symplectic relative to the chosen sheet orientations.

## Relation to the existing nonlinear work

The project already found that a nonlinear anti-symplectic graph can be deformed at 2PM on the hard radiative sector, locally represented by a cubic canonical generator `G3`. The five-graviton no-go excludes promoting that graph to an exact stationary reversing symmetry of the full Einstein dynamics, but it does not exclude using it as a kinematic second-class Cauchy-data relation.

Therefore the role of the old `G3` result should be kept narrow:

- it is relevant to nonlinear graph integrability;
- it is not a proof of scalar-constraint closure;
- it is not a stationary antichrony symmetry.

## Consequence for the parent architecture

A one-phase-space completion should not retain a second independent Einstein-Hilbert kinetic sector and then hope that `G_+=-G_-` removes its radiative data. Instead, the minimal interpretation is:

\[
S_{\rm parent}=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-],
\]

with a second-class Cauchy graph

\[
z_- = \mathscr J[z_+]
\]

used only as an auxiliary/readout packaging if a doubled description is convenient.

The published second Einstein equation, if it is to be reproduced, must emerge as a projection/consequence of the single parent dynamics plus the readout graph; it cannot be treated simultaneously as an independent hyperbolic kinetic equation without reintroducing a second homogeneous spin-2 sector.

Status: `CONJECTURE` for existence of such a full parent; `PROVED_HERE` for the obstruction to using the Einstein-tensor conjugacy equation alone as the graph.

## Next falsifier

Construct the nonlinear Cauchy graph `J` far enough to test

\[
\{H_{BJ}[N],H_{BJ}[M]\}_D
= D_{BJ}[\beta]+G_{BJ}[\Lambda]
\]

with two independent matter sectors and the state-dependent normal/frame pull-over. Failure by a nonconstraint residual is the decisive classical no-go.
