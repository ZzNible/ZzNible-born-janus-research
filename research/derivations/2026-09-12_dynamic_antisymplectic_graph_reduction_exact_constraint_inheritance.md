# Dynamic anti-symplectic graph reduction and exact constraint inheritance

**Date:** 2026-09-12

## Executive result

The old stationary anti-symplectic two-copy graph failed because preserving a fixed graph forced an exact reversing symmetry of the unparametrized GR flow. The already-proved parametrized-clock theorem removes that requirement: a time/embedding-dependent anti-symplectic family can be converted into one autonomous anti-symplectic involution on a pure-gauge extended phase space while preserving the scalar constraint.

This note proves the next step. If such an anti-symplectic involution `Jtilde` preserves the relevant parent constraint set, then its graph inside two **oriented** auxiliary copies is a symplectic second-class graph, removes exactly one copy, and the surviving diagonal constraint algebra is exactly the original one up to the trivial normalization induced by the doubled symplectic form.

Thus a dynamic/parametrized anti-symplectic graph is not subject to the old stationary reversing-symmetry no-go.

Status: theorem below `PROVED_HERE`; existence of the required full multi-fingered `Jtilde` for nonlinear 3+1 Born--Janus remains `OPEN`.## 1. Parametrized anti-symplectic parent

Let `(Ptilde,Omegatilde)` be a regular parametrized parent phase space carrying one first-class scalar constraint `Ctilde` (and possibly Gauss/Diff constraints).

Assume an involution

\[
\widetilde J:\widetilde P\to\widetilde P
\]

satisfies

\[
\boxed{\widetilde J^*\widetilde\Omega=-\widetilde\Omega,\qquad \widetilde J^2=I,}
\]

and preserves the scalar constraint function,

\[
\boxed{\widetilde C\circ\widetilde J=\widetilde C.}
\]

Status: the finite-dimensional/time-parametrized construction with these properties is previous `PROVED_HERE`; here these are the hypotheses of the graph theorem.## 2. Oriented doubled auxiliary representation

Take two auxiliary copies with oriented product symplectic form

\[
\boxed{\Omega_o=\widetilde\Omega_+-\widetilde\Omega_-.}
\]

Impose the graph relation

\[
\Gamma_{\widetilde J}=\{(z,\widetilde Jz)\}.
\]

Let `iota(z)=(z,Jtilde z)`. Then

\[
\begin{aligned}
\iota^*\Omega_o
&=\widetilde\Omega-\widetilde J^*\widetilde\Omega\\
&=2\widetilde\Omega.
\end{aligned}
\]

Hence

\[
\boxed{\iota^*\Omega_o=2\widetilde\Omega}
\]

is nondegenerate.

Status: `PROVED_HERE`.

Therefore `Gamma_Jtilde` is a symplectic submanifold. Any regular local constraint set defining this graph is second class, and its Dirac reduction removes exactly one auxiliary copy.

Status: `KNOWN_THEOREM` / symplectic-submanifold characterization of regular second-class constraints; application `PROVED_HERE`.## 3. Reduced bracket normalization

Because the reduced symplectic form on the graph is `2 Omegatilde`, the reduced Poisson tensor is one half the original one:

\[
\boxed{\{F,G\}_{red}=\frac12\{F,G\}_{\widetilde P}}
\]

for functions pulled back from one copy.

Status: `PROVED_HERE`.

Now define the diagonal scalar on the doubled system by

\[
\boxed{\widetilde C_{diag}=\widetilde C_++\widetilde C_-.}
\]

On the graph, constraint preservation by `Jtilde` gives

\[
\boxed{\iota^*\widetilde C_{diag}=2\widetilde C.}
\]

Hence

\[
\begin{aligned}
\{\iota^*C_{diag}[N],\iota^*C_{diag}[M]\}_{red}
&=\frac12\{2C[N],2C[M]\}\\
&=2\{C[N],C[M]\}.
\end{aligned}
\]

Status: `PROVED_HERE`.## 4. Exact inheritance of a constraint algebra

Suppose the one-copy parent obeys

\[
\{C[N],C[M]\}=D[\beta(N,M)]
\]

and `Jtilde` preserves the full constraint ideal, including the corresponding Diff/Gauss representatives. Define `D_diag=D_++D_-` with the same oriented convention.

Then on the graph

\[
\boxed{\iota^*D_{diag}[\beta]=2D[\beta].}
\]

Combining this with Section 3 gives

\[
\boxed{
\{\iota^*C_{diag}[N],\iota^*C_{diag}[M]\}_{red}
=\iota^*D_{diag}[\beta(N,M)].
}
\]

The same factor-of-two cancellation works for the `D-C`, `D-D` and Gauss brackets.

Status: `PROVED_HERE` conditionally on preservation of the full one-copy constraint ideal by `Jtilde`.

Thus the dynamic graph reduction does not merely preserve DOF count; it inherits the parent first-class algebra exactly.## 5. Why the old stationary graph no-go is avoided

For a fixed unparametrized graph `z_- = J z_+`, tangency of two ordinary Hamiltonian flows forced

\[
H_-\circ J=H_+
\]

and therefore a stationary reversing symmetry. That was the old obstruction.

The parametrized theorem instead enlarges by a pure-gauge clock pair and shifts the clock momentum so that

\[
\widetilde C\circ\widetilde J=\widetilde C
\]

holds even when the unparametrized Hamiltonian does **not** satisfy a fixed reversing-symmetry identity.

Therefore

\[
\boxed{\texttt{REFUTED: every preserved anti-symplectic second-class graph is equivalent to a stationary reversing symmetry of the unparametrized parent.}}
\]

The refutation applies to the dynamic/parametrized graph class; the original stationary theorem remains correct in its stated class.

Status: `PROVED_HERE` by comparison of hypotheses.## 6. Application to the current Born--Janus branch

The exact homogeneous dust+radiation endpoint deck and the linear hard-TT cross-Moller family supply a dynamic reduced anti-symplectic family on the tested cosmological stratum.

The one-clock parametrization theorem proves that any one-parameter cross-time member can be autonomized with zero new physical DOF. The multi-fingered extension requires the already-derived Maurer--Cartan/HDA integrability condition; this is satisfied automatically only after a genuine smooth natural deck family has been constructed.

Therefore the present theorem gives:

\[
\boxed{\texttt{PASS: exact homogeneous scalar-constraint inheritance in the parametrized dynamic-graph representation.}}
\]

and, for 3+1,

\[
\boxed{\texttt{CONDITIONAL PASS: full HDA inheritance once the multi-fingered deck preserves the full constraint ideal.}}
\]

The remaining non-circular 3+1 test is the raw Maurer--Cartan curvature of the candidate endpoint/readout family.

Status: `PROVED_HERE` for the homogeneous parametrized statement; 3+1 existence remains `OPEN`.## 7. Claim-status summary

- `PROVED_HERE`: the graph of an anti-symplectic involution is a symplectic submanifold of the oriented product `Omega_+ - Omega_-`, with reduced form `2 Omega`.
- `PROVED_HERE`: regular graph constraints are second class and remove exactly one auxiliary copy.
- `PROVED_HERE`: if the involution preserves the parent constraint ideal, the diagonal constraints inherit the exact original algebra after Dirac reduction; the factor of two cancels between symplectic form and diagonal constraints.
- `REFUTED`: the old stationary reversing-symmetry theorem applies unchanged to dynamic/parametrized anti-symplectic graphs.
- `PROVED_HERE`: the current exact homogeneous deck admits this parametrized graph realization without a second physical gravitational pair.
- `OPEN`: construct the full nonlinear multi-fingered deck and verify its raw Maurer--Cartan curvature has no physical compact-support component.