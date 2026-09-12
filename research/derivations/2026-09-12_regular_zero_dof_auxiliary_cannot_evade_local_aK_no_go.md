# Regular zero-DOF auxiliary cannot evade the local homogeneous `(a,K)` no-go

**Date:** 2026-09-12

## Executive result

The previous homogeneous source theorem refuted every smooth gravity-only instantaneous readout

\[
M=N\,m(a,K),\qquad b=B(a,K)
\]

that simultaneously reproduces the common Milne family, Janus dust weight, Janus radiation weight, and the odd physical tangent. A tempting escape was to add one nonpropagating Cartan/soldering variable `s`.

On a regular zero-DOF patch this does **not** escape the theorem.

If `s` is removed by a regular algebraic/elliptic homogeneous constraint

\[
\mathcal F(a,K,s)=0,\qquad \mathcal F_s\neq0,
\]

then the implicit-function theorem gives `s=S(a,K)`. The reduced readouts are simply

\[
\widetilde m(a,K):=m(a,K,S(a,K)),\qquad
\widetilde B(a,K):=B(a,K,S(a,K)),
\]

which lie exactly in the already-refuted `(a,K)` class.

Therefore a regular locally eliminable gravity-only zero-DOF auxiliary supplies no new homogeneous transverse direction. Status: `PROVED_HERE`.## 1. Reduction theorem

Assume the homogeneous gravitational sector contains only the usual one canonical pair and that `(a,K)` is a regular local chart for it on the expanding Milne branch (`K!=0`). Add an auxiliary `s` with no independent Cauchy data and a regular second-class constraint `F(a,K,s)=0`.

By the implicit-function theorem,

\[
\boxed{s=S(a,K)}
\]

locally.

Any physical lapse/scale readout

\[
M=N\,m(a,K,s),\qquad b=B(a,K,s)
\]

therefore reduces to

\[
M=N\,\widetilde m(a,K),\qquad b=\widetilde B(a,K).
\]

Status: `PROVED_HERE`.

The canonical graph-pair theorem independently shows that adding and eliminating a regular pair `(p_s,s-S[z])` does not change Poisson brackets among the true parent variables. Thus no hidden new homogeneous direction is created by the auxiliary packaging. Status: previous `PROVED_HERE` applied here.## 2. Immediate inheritance of the old no-go

The reduced functions `m_tilde,B_tilde` satisfy exactly the hypotheses of the stored local `(a,K)` theorem. Therefore dust matching implies

\[
K\,\partial_K\log\widetilde m=0,
\]

radiation matching at the common Milne point implies

\[
K\,\partial_K\log\widetilde B=0,
\]

and since `\widetilde B(a,K_0(a))=a` along the whole common Milne curve with `K_0!=0`, one obtains

\[
\partial_K\widetilde B=0,\qquad \partial_a\widetilde B=1.
\]

Hence every infinitesimal homogeneous tangent obeys

\[
\boxed{\delta b=+\delta a,}
\]

contradicting the required Janus odd tangent `delta b=-delta a`.

Status: `PROVED_HERE` by reduction to the previous theorem.## 3. Consequence for minimal Cartan/Holst auxiliaries

A regular homogeneous Cartan/Holst auxiliary direction that is fully removed by the standard torsion/simplicity/compatibility second-class system and carries no independent homogeneous datum is, after reduction, a function of the same one gravitational pair.

Therefore merely naming that direction `connection`, `soldering`, `normal frame` or `localizer` does not evade the homogeneous theorem if its reduced dependence is local and instantaneous.

Thus

\[
\boxed{\texttt{REFUTED: adding a regular locally eliminable gravity-only zero-DOF first-order auxiliary is by itself the missing transverse direction required by the Janus dust/radiation benchmark.}}
\]

Status: `REFUTED` under the one-pair/local/regular hypotheses.

This is stronger than the previous configuration-only soldering no-go: it covers arbitrary regular auxiliary dependence that collapses to the same local `(a,K)` pair after Dirac reduction.## 4. Minimal exits that genuinely remain

To escape, at least one hypothesis of the reduction theorem must fail:

1. **nonlocal/history/boundary reconstruction:** `s` is not an instantaneous function of `(a,K)`;
2. **global/IR functional:** the readout uses a smoothing/global mode whose field-theory extension is not a finite-jet local function;
3. **matter-dressed constrained reconstruction:** `s=S(a,K,psi_+,psi_-)`, weakening gravity-only ambient reconstruction while keeping physical own-sheet equations to be re-audited;
4. **singular/nonregular reduction:** `F_s=0` at the relevant branch, which changes constraint rank and is dangerous;
5. **extra physical homogeneous datum:** adds a genuine pair and leaves the minimal architecture;
6. abandon exact simultaneous dust/radiation source matching.

Among these, the least destructive to the one-gravity phase-space program is a **nonlocal/global constraint-normal reconstruction fixed by boundary/reference data**, because it can carry zero new Cauchy data while not reducing to an instantaneous `(a,K)` function.

Status: exhaustive logical classification relative to the stated hypotheses `PROVED_HERE`; viability of each exit is `OPEN`/`CONJECTURE`.

## Claim-status summary

- `PROVED_HERE`: any regular local zero-DOF auxiliary eliminated as `s=S(a,K)` reduces to the already-refuted two-variable readout class.
- `REFUTED`: a regular locally eliminable gravity-only Cartan/soldering auxiliary by itself evades the homogeneous dust/radiation/odd-tangent no-go.
- `CONJECTURE`: the minimal surviving one-pair route must be nonlocal/global/history-dependent or matter-dressed rather than a regular instantaneous local auxiliary.