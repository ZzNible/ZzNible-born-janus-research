# Minimal Stinespring edge-qubit test: reversible scattering, flat-space unitarity, and the missing Janus sign

Date: 2026-08-27

## 1. Purpose

The preceding process-classification pass identified the least radical quantum escape hatch:

\[
\boxed{
\text{one parent graviton}
+\text{two matter boundary sectors}
+\text{one constrained edge/memory system}
}
\]

with no second bulk graviton.

This note tests the **smallest** realization of that idea:

- matter input and output Hilbert spaces `H_-`, `H_+`;
- one auxiliary edge qubit `E`;
- a smooth Stinespring isometry

\[
\boxed{V(z):\mathcal H_-\to\mathcal H_+\otimes\mathbb C^2,\qquad V(z)^\dagger V(z)=I;}
\]

- the edge is not observable asymptotically and is traced out;
- at flat parent background `z=0`, ordinary matter propagation is unitary/reversible;
- the edge is asked to repair the two-boundary sign cancellation and produce the classical parent source `J_+-J_-` while the physical readout remains odd, `Dg_-=-Dg_+`.

The result is a no-go for this conservative edge-memory rescue.

## 2. Standard theorem: a reversible channel has no hidden environment information

Let

\[
\mathcal E_0(\rho)=\operatorname{Tr}_E[V_0\rho V_0^\dagger]
\]

be the flat-background channel.

If `E_0` is reversible on **all** matter states by another CPTP map, then it is an isometric channel; for equal input/output dimensions it is unitary.

Status: `KNOWN_THEOREM` / standard reversible-channel consequence of Stinespring/Knill-Laflamme structure.

For a unitary channel `U_0 rho U_0^dagger`, any minimal Stinespring dilation factorizes:

\[
\boxed{V_0|\psi\rangle=U_0|\psi\rangle\otimes|e_0\rangle}
\]

up to an environment isometry independent of `|psi>`.

Status: `KNOWN_THEOREM` / uniqueness of minimal Stinespring dilation.

Therefore a hidden edge that is traced out but leaves flat matter scattering exactly unitary cannot already contain input-state-dependent information.

Status: `PROVED_HERE` application.

## 3. General smooth tangent of a qubit Stinespring isometry

Choose an edge basis `|0>,|1>` with

\[
V_0=U_0\otimes|0\rangle.
\]

After absorbing `U_0` into the output basis, take `U_0=I` without loss of local tangent information.

Write a smooth expansion

\[
\boxed{V(z)=V_0+zV_1+O(z^2).}
\]

For a qubit edge the most general tangent can be written

\[
\boxed{V_1=A\otimes|0\rangle+B\otimes|1\rangle}
\]

with operators `A,B` on the matter Hilbert space.

The isometry condition

\[
V(z)^\dagger V(z)=I
\]

gives at first order

\[
V_0^\dagger V_1+V_1^\dagger V_0=0,
\]

hence

\[
\boxed{A+A^\dagger=0.}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{A=-iK}
\]

for a Hermitian matter operator `K`, while `B` is unconstrained at first order by isometry.

## 4. The hidden-edge tangent is invisible in the reduced channel at first order

The reduced channel is

\[
\mathcal E_z(\rho)=\operatorname{Tr}_E[V(z)\rho V(z)^\dagger].
\]

Expanding to first order,

\[
\mathcal E_z(\rho)
=\rho+z(A\rho+\rho A^\dagger)+O(z^2).
\]

The `B` terms are proportional to `|1><0|` or `|0><1|` and vanish under the edge trace.

Therefore

\[
\boxed{
\frac{d\mathcal E_z}{dz}\Big|_{0}(\rho)
=-i[K,\rho].
}
\]

Status: `PROVED_HERE`.

This is the key tangent theorem:

> for a **smooth** Stinespring family whose `z=0` reduced channel is unitary, the entire first-order observable response is Hamiltonian on the matter system; the genuinely entangling edge tangent enters only at second order in the reduced channel.

Status: `PROVED_HERE`.

## 5. A genuinely hidden qubit cannot supply the missing linear source

The Janus sign problem to be repaired is linear in the parent gravitational perturbation. The ordinary two-boundary channel gives the wrong boundary response sign, and one needs an additional first-order term schematically

\[
\boxed{\Delta J^{(1)}=-2J_-^{(1)}}
\]

in the parent variation.

Status: prior `PROVED_HERE` as the algebraic compensation required.

But Section 4 shows that an edge tangent orthogonal to the flat environment state (`B`) has no first-order effect on the reduced matter channel.

Therefore a hidden edge qubit cannot repair the **linear** source through a genuinely environmental/entangling tangent.

Status: `PROVED_HERE`.

The only first-order freedom is `K`, an ordinary Hermitian matter generator.

## 6. The only possible first-order repair is an extra matter-gravity Hamiltonian vertex

To supply the missing source, one must choose `K(z)` so that its linear gravitational derivative contributes

\[
\boxed{
\frac{dK}{dz}\sim -2T_-
}
\]

in the relevant parent/readout direction, modulo index/Jacobian conventions.

Status: `PROVED_HERE` as the required equality.

But this means the edge rescue has reduced at first order to adding an extra direct matter Hamiltonian coupling to the gravitational perturbation.

Status: `PROVED_HERE`.

It is therefore not a new hidden-edge mechanism. It is dynamically equivalent at the linear vertex level to modifying the minus matter-graviton coupling.

Status: `PROVED_HERE`.

Under the standard Lorentz-invariant massless spin-2 S-matrix assumptions, a species-dependent extra coupling chosen to flip the sign is already excluded by Weinberg universality.

Status: prior `REFUTED` under Weinberg's assumptions.

Thus the qubit edge does not evade the soft-spin-2 obstruction at linear order.

## 7. Explicit one-observable counterexample: an edge can encode a sign only by decohering matter

It is useful to see why the preceding theorem needs the flat-unitarity assumption.

Take a matter qubit and define

\[
V_{copy}|0\rangle=|0\rangle_+|0\rangle_E,
\qquad
V_{copy}|1\rangle=|1\rangle_+|1\rangle_E.
\]

Then for an edge operator `Z_E`,

\[
\boxed{V_{copy}^\dagger(I\otimes Z_E)V_{copy}=Z_- .}
\]

Status: `PROVED_HERE`.

So an edge can indeed carry a copy of a chosen matter observable and could algebraically generate a compensating sign.

But tracing out `E` gives

\[
\mathcal E_{copy}(\rho)
=|0\rangle\langle0|\rho|0\rangle\langle0|
+|1\rangle\langle1|\rho|1\rangle\langle1|,
\]

which is complete dephasing in the copied basis.

Status: `PROVED_HERE`.

Thus the information needed for a nontrivial edge-only source response is exactly the information whose leakage to the hidden edge destroys unitary matter coherence.

Status: `PROVED_HERE` in this explicit toy model.

## 8. General information-disturbance form

The toy example reflects a general principle.

If the reduced channel is unitary for all input states, the complementary channel to the environment is constant: the environment output is independent of the input state.

Status: `KNOWN_THEOREM` / complementary-channel form of reversible Stinespring dilation.

Hence no edge-only observable can have a nontrivial expectation value depending on an arbitrary matter stress operator while the system channel remains exactly unitary.

Status: `PROVED_HERE` application.

Conversely, if the environment learns enough about the matter state for an edge observable to reproduce a nontrivial operator family, the reduced matter channel is not unitary on the full state space.

Status: `PROVED_HERE` under exact reversibility assumptions.

This is the information-disturbance version of the edge-memory obstruction.

## 9. Reversible S-matrix composition sharpens the no-go

For an asymptotic scattering theory one wants reversible norm-preserving composition on the complete set of physical asymptotic matter states.

A CPTP map with a CPTP inverse on the full matrix algebra is unitary for equal input/output dimensions.

Status: `KNOWN_THEOREM`.

Therefore, if the edge is traced out after each region and the effective matter process remains exactly reversible, the edge must decouple from the information-bearing matter degrees of freedom.

Status: `PROVED_HERE`.

If instead the edge remains entangled and is traced out, the effective matter process is an open nonunitary channel.

Status: `PROVED_HERE`.

If the edge is kept rather than traced, it becomes part of the physical output state and hence an additional asymptotic/boundary quantum degree of freedom.

Status: `PROVED_HERE`.

Thus the conservative edge route has a three-way split:

\[
\boxed{
\text{edge decouples}\Rightarrow\text{cannot repair sign},
}
\]

\[
\boxed{
\text{edge traced after entangling}\Rightarrow\text{nonunitary/open matter scattering},
}
\]

\[
\boxed{
\text{edge retained}\Rightarrow\text{additional physical boundary DOF}.
}
\]

Status: `PROVED_HERE`.

## 10. Smoothness caveat

A dissipative channel may have a first-order derivative at `z=0` if one parameterizes Kraus amplitudes nonanalytically, for example with amplitudes proportional to `sqrt(z)`.

Status: `KNOWN_THEOREM` / elementary channel parametrization fact.

Such a Stinespring isometry is not differentiable in the gravitational perturbation parameter at the reference point.

The Born-Janus perturbative program assumes a regular Taylor/jet expansion of the metric/readout and matter response.

Therefore these non-smooth channel families lie outside the current perturbative completion class.

Status: `PROVED_HERE` as a scope restriction.

If nonanalytic quantum response in the weak gravitational field is allowed, that is a new hypothesis and must be studied separately.

Status: `CONJECTURE` as an escape route.

## 11. A finite edge cannot encode the full local stress algebra without becoming large

The previous counterexample encoded one commuting qubit observable. A field-theory gravitational source is instead the operator-valued distribution

\[
T_{\mu\nu}(x)
\]

with a large noncommutative operator algebra.

For a Stinespring isometry `V`, edge-only observables induce compressed matter operators

\[
\boxed{
\Phi^*(A_E)=V^\dagger(I\otimes A_E)V.
}
\]

The linear span of operators obtainable from an edge of dimension `d_E` has dimension at most `d_E^2`.

Status: `PROVED_HERE` by linear algebra.

Therefore a qubit edge can generate at most a four-dimensional operator system by edge-only observables.

Status: `PROVED_HERE`.

It cannot represent the full independent local stress-tensor operator family of a QFT.

Status: `PROVED_HERE` for the finite-dimensional edge model versus an infinite-dimensional local operator family.

A boundary memory capable of universally reproducing all required local stress responses must therefore scale to a much larger operator algebra, approaching a genuine independent boundary quantum system rather than a single constrained qubit.

Status: `PROVED_HERE` as an algebraic lower-bound statement; the precise continuum completion is open.

## 12. No-extra-translation-charge condition

Suppose the edge is retained as a physical quantum subsystem but is required to carry no independent translation charge.

If it nevertheless stores persistent state-dependent information about matter stress observables, then different edge states are physically distinguishable while degenerate under the full translation generator.

This is not algebraically impossible.

Status: `PROVED_HERE` / degeneracy is allowed.

However composition of multiple regions then propagates a hidden quantum memory label. The process state space is enlarged even if the edge Hamiltonian is zero.

Status: `PROVED_HERE`.

Therefore "zero translation charge" does not make a persistent edge cease to be an independent quantum DOF.

Status: `PROVED_HERE`.

## 13. Minimal edge-memory rescue is refuted

Collect the desired conservative conditions:

**E1.** smooth weak-field dependence on the parent gravitational variable;

**E2.** flat-background matter scattering is unitary/reversible;

**E3.** the edge is not an independent asymptotic output and is traced/hidden;

**E4.** no extra species-dependent linear spin-2 coupling beyond the metric readouts;

**E5.** the Janus odd readout `Dg_-=-Dg_+` is retained;

**E6.** the effective linear parent source is `J_+-J_-`.

Sections 3-9 show that E1-E6 cannot all hold.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\text{single hidden Stinespring edge qubit as a conservative sign repair}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under E1-E6.

The argument extends to any finite hidden environment if the flat reduced channel is exactly unitary: the first-order reduced tangent is system-Hamiltonian, while genuinely environmental information is invisible at first order and/or causes nonunitarity.

Status: `PROVED_HERE`.

## 14. Minimal hypothesis that must now change

If the quantum Born-Janus program is to survive, at least one of the following must be accepted:

1. **physical boundary edge DOF:** retain a genuine additional boundary quantum system rather than trace it out;
2. **open/nonunitary matter dynamics:** allow effective decoherence after tracing the edge;
3. **nonanalytic weak-field quantum response:** abandon the smooth perturbative jet assumption;
4. **nonstandard process theory:** use a process-matrix/two-time framework not reducible to an ordinary reversible channel;
5. **modify the classical sign architecture:** change either the odd readout or the exact relative source requirement.

Options 1-4 are `CONJECTURE` as possible repair classes. Option 5 would alter the current Born-Janus completion target itself.

## 15. Strategic conclusion

The quantum situation is now substantially sharper than at the start of the QFT pass.

The following are separately refuted under standard assumptions:

- common-time Fock space with actual backward-energy minus kets;
- positive-energy ket-ket sectors with a manual opposite spin-2 coupling;
- ordinary ket-bra/CTP two-boundary quantization of the current odd-readout source;
- minimal state/channel process completion on only `H_+`,`H_-`;
- a hidden finite Stinespring edge that is smooth, nonphysical asymptotically, and preserves unitary matter scattering while repairing the linear source.

The least radical surviving quantum architecture therefore **already requires genuine additional boundary quantum structure or a nonstandard process theory**.

This does not refute the classical one-graviton/two-readout program. It does show that its quantum completion, if any, cannot be a straightforward quantization of the classical architecture without adding a new boundary ingredient.

Status: `PROVED_HERE` as the current no-go frontier.
