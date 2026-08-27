# Process-matrix classification: what positivity + composition really force, and the minimal quantum escape

Date: 2026-08-27

## 1. Purpose

The preceding pass left a precise question:

> Does positivity + composition force every two-boundary quantum process back into either the ket-ket or ket-bra classes already ruled out?

The answer is:

- **yes**, for the minimal two-boundary setting with no extra input/output or memory factors and ordinary definite-causal composition;
- **yes**, for a pure deterministic one-input/one-output process: it is an isometry, and for equal dimensions a unitary channel, hence exactly the ket-bra class;
- **no as a completely general theorem**, because process matrices/indefinite-causal-order frameworks contain positive normalized processes more general than ordinary channels;
- however, those generalized processes necessarily enlarge the boundary structure beyond the two bare Hilbert spaces `H_+` and `H_-`, and ordinary globally composable channel/comb structure is no longer automatic.

Thus there is a sharp minimal no-go, but not yet a universal no-go for every operational quantum process theory.

## 2. External primary theorems used

### Choi

A linear map between finite matrix algebras is completely positive iff its Choi matrix is positive. A trace-preserving completely positive map is therefore represented by a positive Choi operator obeying the partial-trace normalization.

Status: `KNOWN_THEOREM` (M.-D. Choi, *Completely positive linear maps on complex matrices*, Linear Algebra Appl. 10 (1975) 285-290).

### Stinespring

Every completely positive map admits a dilation through a larger Hilbert space. For a quantum channel,

\[
\mathcal E(\rho)=\operatorname{Tr}_E[V\rho V^\dagger],
\qquad
V^\dagger V=I.
\]

Status: `KNOWN_THEOREM` (W. F. Stinespring, *Positive Functions on C*-Algebras*, Proc. AMS 6 (1955) 211-216).

### Quantum combs

Deterministic causally ordered quantum networks are represented by positive operators with recursive normalization conditions and compose by the link product. Admissible higher-order maps can be realized by sequences of memory channels.

Status: `KNOWN_THEOREM` (Chiribella-D'Ariano-Perinotti, PRA 80, 022339 (2009)).

### Process matrices

Positive normalized multipartite process matrices exist without a predefined global causal order and can generate correlations not obtainable from ordinary fixed-order circuits.

Status: `KNOWN_THEOREM` (Oreshkov-Costa-Brukner, Nat. Commun. 3, 1092 (2012)).

These theorems are used only to classify the quantum-process escape hatches; none is a Janus source.

## 3. Minimal boundary object with no input/output refinement

Suppose the only quantum boundary factors are

\[
\boxed{\mathcal H_+\otimes\mathcal H_-}
\]

and a deterministic process is required only to assign positive normalized probabilities to arbitrary boundary POVMs.

By the standard representation of positive normalized linear functionals on a finite-dimensional matrix algebra, such a process is represented by a density operator

\[
\boxed{\rho_W\ge0,\qquad\operatorname{Tr}\rho_W=1}
\]

on

\[
\mathcal H_+\otimes\mathcal H_-.
\]

Status: `KNOWN_THEOREM` / finite-dimensional Riesz-GNS representation.

Therefore a positive normalized two-boundary **state-like** process with no input/output distinction is simply a ket-ket density operator, pure or mixed.

Status: `PROVED_HERE`.

So the proposal

\[
W:\mathcal H_-\otimes\mathcal H_+\to\mathbb C
\]

is not a third deterministic process class merely by being called a "process-state":

- if it is an amplitude, `|W|^2` defines an effect/state-like object;
- if positivity and normalization are imposed directly as an operational probability functional, it is represented by a density matrix.

Status: `PROVED_HERE` in the finite-dimensional minimal setting.

Hence this branch reduces to the previous ket-ket analysis.

## 4. Minimal directed process is a quantum channel

If one boundary is an input and the other an output, a deterministic physically local process that remains positive when arbitrary ancillas are attached must be completely positive and trace preserving:

\[
\boxed{
\mathcal E:\mathcal B(\mathcal H_-)\to\mathcal B(\mathcal H_+),
\qquad\mathcal E\;\text{CPTP}.
}
\]

Status: `KNOWN_THEOREM` / standard quantum-channel axiomatics.

Its Choi operator satisfies

\[
\boxed{J_\mathcal E\ge0,}
\]

\[
\boxed{\operatorname{Tr}_+J_\mathcal E=I_-}
\]

up to Choi-transpose convention.

Status: `KNOWN_THEOREM`.

Thus the minimal positive composable directed two-boundary process is exactly the channel/ket-bra class already analyzed.

Status: `PROVED_HERE`.

## 5. Pure no-edge channel collapses to ket-bra unitary/isometry

Suppose the channel has rank-one Choi matrix,

\[
J_\mathcal E=|V\rangle\!\rangle\langle\!\langle V|.
\]

Then

\[
\boxed{\mathcal E(\rho)=V\rho V^\dagger}
\]

and trace preservation gives

\[
\boxed{V^\dagger V=I.}
\]

Status: `KNOWN_THEOREM` / immediate Choi-Kraus consequence.

So `V` is an isometry. If

\[
\dim\mathcal H_+=\dim\mathcal H_-,
\]

then `V` is unitary.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\text{pure deterministic two-boundary process + no environment}
\Rightarrow
\text{ket-bra unitary/isometry class}.
}
\]

Status: `PROVED_HERE`.

The sign-cancellation no-go of the preceding pass then applies directly.

## 6. General mixed channel implies extra quantum memory/environment

For Kraus rank `r>1`, Stinespring gives

\[
\boxed{
\mathcal E(\rho)=\operatorname{Tr}_E[V\rho V^\dagger]
}
\]

with a nontrivial environment/memory Hilbert space `H_E` of dimension at least the Kraus rank in a minimal dilation.

Status: `KNOWN_THEOREM`.

Hence the first deterministic causal escape from the pure ket-bra class requires additional quantum memory/environment structure.

Status: `PROVED_HERE`.

This need not mean a second bulk graviton. But it **is** extra quantum boundary/process structure beyond the two independent matter Hilbert spaces of the minimal Born-Janus architecture.

Status: `PROVED_HERE` as a scope statement.

## 7. Covariant channel sign still has the ket-bra left-minus-right structure

Let a channel transform covariantly under independent boundary unitaries as

\[
\boxed{
\mathcal E_z
=\operatorname{Ad}_{U_+(z)}
\circ\mathcal E_0
\circ\operatorname{Ad}_{U_-^\dagger(z)}.
}
\]

This is the natural channel realization when the internal memory process `E_0` is fixed and the parent gravitational readout acts only through the physical boundary representations.

Status: `CONJECTURE` as the minimal Born-Janus channel ansatz; the covariance formula itself is standard.

On the Choi space,

\[
\boxed{
J_z
=(U_+\otimes\overline{U_-})
J_0
(U_+\otimes\overline{U_-})^\dagger.
}
\]

Status: `KNOWN_THEOREM` / Choi covariance.

For infinitesimal generators this gives

\[
\boxed{
G_{Choi}=H_+\otimes I-I\otimes H_-^T.
}
\]

Status: `PROVED_HERE`.

Therefore even a mixed CPTP channel with neutral, `z`-independent internal memory retains the same left-minus-right sign that produced the previous double-sign cancellation.

With

\[
Dg_-=-Dg_+,
\]

the boundary variation again turns the Janus source difference into a sum.

Status: `PROVED_HERE` under the covariance ansatz.

So **ordinary mixing/decoherence alone does not repair the sign**.

## 8. What an environment would have to do to repair the source

A nontrivial Stinespring environment could evade Section 7 only if the dilation itself has an additional parent-gravity dependence,

\[
V=V[z]
\]

not reducible to the two boundary representation factors.

Then

\[
\delta_z\mathcal E
\]

contains an extra internal contribution.

Status: `PROVED_HERE`.

To repair the sign cancellation, that internal contribution must supply precisely the missing relative source term.

Schematically,

\[
\boxed{
J_{int}^{grav}
\sim -2(Dg_+)^\dagger T_-^{R}
}
\]

at the linear Janus point, modulo conventions.

Status: `PROVED_HERE` as the required algebraic compensation, not as an existence result.

Such a term is not generated by positivity or Stinespring automatically. It is new dynamical/process structure.

Status: `PROVED_HERE`.

If it carries independent quantum state/memory data, the minimal no-extra-boundary-data architecture has been enlarged.

If it is constrained/nonpropagating, a separate derivation is required to show that it does not introduce new physical DOF.

Status: `CONJECTURE` for a possible repair.

## 9. Causal quantum combs do not provide a magic third class

Chiribella-D'Ariano-Perinotti show that causally ordered multi-slot deterministic networks can be represented as quantum combs and realized by sequences of memory channels.

Status: `KNOWN_THEOREM`.

Therefore adding more causal slots does not evade the basic conclusion for free: it replaces the single channel by a sequence of channels with quantum memories.

Status: `PROVED_HERE`.

If no additional memory systems are permitted, the comb collapses to an ordinary circuit built from the existing boundary/system Hilbert spaces.

Status: `PROVED_HERE` in the finite-dimensional minimal architecture.

Hence a definite-causal, associative-gluing quantum-comb completion of Born-Janus must either:

- inherit the ket-ket/ket-bra sign problem; or
- introduce nontrivial memory/edge structure that participates in the gravitational coupling.

Status: `PROVED_HERE` under the stated causal-comb assumptions.

## 10. Process matrices prevent a universal classification no-go

Oreshkov-Costa-Brukner introduced positive normalized process matrices for local laboratories with input and output Hilbert spaces, without assuming a predefined global causal order.

Status: `KNOWN_THEOREM`.

This means the statement

> positivity alone forces every quantum process to be an ordinary state or channel

is

\[
\boxed{\texttt{REFUTED}}
\]

as a universal statement.

General process matrices are a genuine third operational class.

However, they live on enlarged spaces such as

\[
\boxed{
\mathcal H_{A_I}\otimes\mathcal H_{A_O}
\otimes
\mathcal H_{B_I}\otimes\mathcal H_{B_O},
}
\]

rather than merely the two bare factors `H_+` and `H_-`.

Status: `KNOWN_THEOREM` / process-matrix architecture.

Thus they evade the minimal two-boundary classification by **adding boundary input/output structure**, not by finding a third positive object on the same two Hilbert factors.

Status: `PROVED_HERE`.

## 11. Why indefinite causal order is not yet a Born-Janus solution

A process matrix can yield locally quantum probabilities without a fixed global causal order, but this does not automatically provide:

- a Lorentz-covariant gravitational S matrix;
- a standard asymptotic spectral condition;
- an associative spacetime gluing law for arbitrary regions;
- the Born-Janus chain-rule source `T_+-T_-`;
- one and only one propagating graviton;
- a classical Einstein/Holst saddle.

Status: `PROVED_HERE` as a list of missing implications.

Therefore

\[
\boxed{
\text{process matrix / indefinite causal order solves Born-Janus}
}
\]

is `CONJECTURE`, not a result.

It is nevertheless a legitimate remaining research class because the present no-go does not cover it.

## 12. Strong minimal classification theorem for the project

Under the following assumptions:

**M1.** Only two quantum boundary Hilbert spaces `H_+`,`H_-` are present.

**M2.** Probabilities are standard positive normalized quantum probabilities.

**M3.** The process has either no directed input/output distinction or one ordinary input and one ordinary output.

**M4.** Composition/gluing is ordinary state/channel composition; no indefinite causal order, postselection, or extra memory/edge Hilbert space is used.

Then the process is necessarily either:

\[
\boxed{\rho\in\mathcal D(\mathcal H_+\otimes\mathcal H_-)}
\]

or

\[
\boxed{\mathcal E:\mathcal B(\mathcal H_-)\to\mathcal B(\mathcal H_+)\ \text{CPTP}.}
\]

Status: `PROVED_HERE` from the standard state/channel representation theorems.

The first is the ket-ket class; the second is the ket-bra/channel class.

Both have already failed one of the required Janus quantum sign conditions.

Therefore:

\[
\boxed{
\text{minimal two-boundary standard positive process completion}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under M1-M4.

## 13. Minimal hypothesis that must change

This gives a particularly useful answer to the project's stated objective: if a quantum Born-Janus completion exists, **at least one** of M1-M4 must be changed.

The smallest-looking changes are:

1. add constrained boundary/edge/memory structure;
2. enlarge each sheet to input/output laboratory spaces and use a more general process matrix;
3. abandon ordinary one-way state/channel composition in favor of a two-time/process formulation;
4. allow postselection/conditioning, with the corresponding normalization and causality costs.

All four are `CONJECTURE` as repair routes.

Changing the bulk gravitational kinetic sector is **not** forced by this no-go.

Status: `PROVED_HERE`.

## 14. Most conservative surviving candidate

The least radical surviving extension appears to be:

\[
\boxed{
\text{one parent graviton}
+\text{two matter boundary sectors}
+\text{one constrained quantum memory/edge system}
}
\]

where the memory is not an independent bulk field and has no independent propagating TT pair.

Status: `CONJECTURE`.

Its job would be very specific: provide the missing sign contribution in the process response while preserving complete positivity and composition.

This is analogous in spirit to the classical lesson that a reconstructed common correction may be necessary without constituting a second graviton.

But the analogy is only heuristic; a concrete quantum construction is still absent.

## 15. Immediate falsifier for the memory/edge route

The next finite-dimensional calculation should introduce the smallest possible Stinespring memory, a qubit `E`, and a one-parameter parent mediator `z`:

\[
V(z):\mathcal H_-\to\mathcal H_+\otimes\mathcal H_E,
\qquad V^\dagger V=I.
\]

Demand simultaneously:

1. complete positivity / trace preservation;
2. `Dg_-=-Dg_+` on the two physical matter boundaries;
3. effective parent response `J_+-J_-` after tracing `E`;
4. no independent asymptotic `E` excitation/readout;
5. composition of two such regions without growth of hidden memory state;
6. the memory carries no independent translation charge that would spoil the JSG/soft bookkeeping.

If these six conditions force the Stinespring memory either to decouple or to become a genuine independent quantum DOF, then the conservative edge-memory rescue is `REFUTED` and the only remaining quantum routes are genuinely nonstandard process-matrix/two-time frameworks.

## 16. Status summary

- Positive normalized undirected process on only `H_+ tensor H_-` = density operator / ket-ket: `PROVED_HERE`.
- Deterministic directed process `H_- -> H_+` = CPTP channel / ket-bra: `KNOWN_THEOREM` + `PROVED_HERE` application.
- Pure no-edge channel = isometry, unitary at equal dimensions: `KNOWN_THEOREM` + `PROVED_HERE` application.
- Mixed causal channel requires Stinespring environment/memory: `KNOWN_THEOREM`.
- Neutral `z`-independent memory does not cure the left-minus-right sign: `PROVED_HERE`.
- A repairing memory must carry a new internal gravitational response: `PROVED_HERE`.
- Positivity alone forcing all processes to state/channel: `REFUTED` universally because process matrices exist.
- Minimal standard two-boundary positive process completion under M1-M4: `REFUTED`.
- Constrained edge-memory or indefinite-causal process repair: `CONJECTURE`.
