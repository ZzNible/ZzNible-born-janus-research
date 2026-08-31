# Parametrized embeddings do not rescue the instantaneous same-slice readout class

**Date:** 2026-08-31

**Purpose.** The previous zero-DOF auxiliary trilemma left one important loophole open: first-class parametrized embedding/Stueckelberg variables. These add canonical pairs but zero physical DOF, and unlike regular second-class auxiliaries they can carry nontrivial gauge/embedding information before quotienting.

This pass asks a narrower question than the full relational program:

> Can four first-class embedding pairs rescue an **instantaneous same-slice** Born-Janus readout `g_\pm=g_\pm[z,X]` while preserving one gravitational phase space, two independent matter sectors, and no direct cross-matter interaction?

The answer is negative under the assumptions below.

The key observation is simple but strong: after a regular embedding gauge fixing, the Dirac bracket of all observables independent of the embedding pairs is exactly their original bracket. Therefore pure-gauge embedding pairs can alter descriptor/frame bookkeeping but cannot provide a hidden reduced symplectic correction on the physical gravitational/matter variables. The previous configuration-only and momentum-dependent obstructions then apply unchanged to any instantaneous readout on the gauge-fixed slice.

This does **not** refute a genuinely path-/history-/solution-space-dependent deck. It isolates that relational dependence as the surviving role of embedding variables.

All statuses use the project vocabulary.

---

## 1. Parametrized extension

Let the unparametrized physical phase space be

\[
\mathcal P_0
=\mathcal P_G\times\mathcal P_{m,+}\times\mathcal P_{m,-}
\]

with symplectic form

\[
\Omega_0=\Omega_G+\Omega_++\Omega_-.
\]

Add four embedding fields and their canonical momenta,

\[
(X^\mu(x),P_\mu(x)),
\]

so that

\[
\boxed{
\Omega_{ext}
=\Omega_0
+\int_\Sigma\delta P_\mu\wedge\delta X^\mu.
}
\]

**Status:** `KNOWN_THEOREM` / standard parametrized field-theory setup.

Take four embedding constraints

\[
\boxed{
\mathcal C_\mu(x)
=P_\mu(x)+\mathcal H_\mu[z,m_+,m_-;X](x)
\approx0.
}
\]

The normal/tangential decomposition of these constraints gives the scalar/vector generators and their HDA representation.

**Status:** `KNOWN_THEOREM`.

Four first-class constraints remove the eight added embedding phase-space dimensions, so the parametrization adds zero physical local DOF.

**Status:** `KNOWN_THEOREM`.

---

## 2. First-class condition is the embedding-space curvature condition

In a coordinate basis on embedding space, ignoring only standard distributional notation, first-class closure requires

\[
\boxed{
\frac{\delta\mathcal H_\nu}{\delta X^\mu}
-\frac{\delta\mathcal H_\mu}{\delta X^\nu}
+\{\mathcal H_\mu,\mathcal H_\nu\}_0
\approx0.
}
\]

**Status:** `KNOWN_THEOREM` / parametrized-field-theory flatness condition.

After decomposing into lapse and shift, this is the HDA/Maurer-Cartan condition already derived in the project:

\[
\boxed{
\widehat{\mathfrak F}_{N,M}
=\delta_N\widehat K_M
-\delta_M\widehat K_N
+\{\widehat K_N,\widehat K_M\}
-\widehat K_\beta
}
\]

with

\[
\beta^i=q^{ij}(N\partial_jM-M\partial_jN).
\]

**Status:** prior `PROVED_HERE` / present identification.

Thus embedding variables do not remove the scalar-closure problem. They provide the natural geometric arena in which its curvature is expressed.

---

## 3. Gauge fixing the embeddings leaves the physical bracket unchanged

Choose a regular embedding gauge

\[
\boxed{
\chi^\mu(x):=X^\mu(x)-X_0^\mu(x)=0.
}
\]

The second-class set is `(C_mu,chi^mu)`.

On the gauge surface,

\[
\{\chi^\mu(x),\chi^\nu(y)\}=0,
\]

and

\[
\{\chi^\mu(x),\mathcal C_\nu(y)\}
=\delta^\mu_\nu\delta(x,y).
\]

The `C-C` block may contain the usual constraint/HDA structure, but the inverse Dirac matrix has vanishing `C-C` block in the slot relevant for clock-independent observables.

Let `F,G` depend only on the original variables `(z,m_+,m_-)`, not on `(X,P_X)`. Then

\[
\{F,\chi^\mu\}=0,
\qquad
\{\chi^\mu,G\}=0.
\]

Consequently the Dirac correction vanishes identically:

\[
\boxed{
\{F,G\}_{D,X=X_0}
=\{F,G\}_0.
}
\]

**Status:** `PROVED_HERE` by explicit block inversion of the gauge-fixing Dirac matrix.

This remains true when the first-class constraints have nontrivial `C-C` structure functions, provided the embedding gauge is regular.

**Status:** `PROVED_HERE`.

Hence:

\[
\boxed{
\text{pure-gauge parametrized embeddings add no hidden reduced Poisson correction}
}
\]

for the physical variables after an ordinary embedding gauge choice.

---

## 4. Consequence for two independent matter sectors

Before parametrization, the two matter phase spaces are canonical and independent:

\[
\{m_+,m_-\}_0=0.
\]

By Section 3,

\[
\boxed{
\{m_+,m_-\}_{D,X=X_0}=0,
}
\]

and their individual canonical brackets are unchanged.

**Status:** `PROVED_HERE`.

Likewise the equal-embedding gravitational bracket is the original reduced gravitational bracket.

Therefore any mixed scalar-bracket cancellation supplied by the embedding variables can only enter through the **Hamiltonian/descriptor/readout dependence**, not through a new equal-embedding physical symplectic tensor.

**Status:** `PROVED_HERE`.

This matters because the previous two-matter stress-polarization theorem already allowed arbitrary matter-independent gravity/embedding-dependent lapse and shift reactions. Such descriptor reactions therefore cannot evade that theorem merely by being written with explicit embedding variables.

**Status:** prior `PROVED_HERE` + present reduction.

---

## 5. Instantaneous readout class

Consider physical metric readouts

\[
\boxed{
q_\sigma
=\mathscr E_\sigma[z;X]
}
\]

defined from the fields on a single embedding, with no dependence on the path used to reach `X`, no retarded/advanced history, and no solution-space scattering data.

**Status:** definition of the instantaneous same-slice class.

Gauge fixing `X=X_0` produces ordinary phase-space readouts

\[
q_\sigma=\mathscr E_\sigma[z;X_0].
\]

Because the reduced physical bracket is unchanged, every equal-slice Poisson/HDA obstruction of this gauge-fixed readout is a physical obstruction of the parametrized presentation; it cannot be removed merely by undoing the gauge choice.

**Status:** `PROVED_HERE` by equivalence of regular gauge fixing.

---

## 6. Configuration-only branch remains refuted

Suppose on the physical hard block

\[
\frac{\delta q_-}{\delta P_G}=0
\]

at each fixed embedding.

Then the embedding family is exactly of the type tested in `2026-08-31_inverse_soldering_normal_transport_iterability.md`: a smooth normal family of configuration-covering anti-symplectic readouts.

That note proved that fixed-s inverse soldering develops a pure configuration curvature defect whose induced vertical momentum translation forces, at the next step, a base velocity

\[
v_N\sim\mathbb G_{DW}^{\sharp}d\mathcal D_s[N],
\]

and that the TT Hessian of `D_s` has a nonzero second-order physical symbol. Therefore the family cannot remain configuration-only while preserving the DeWitt kinetic principal form up to lapse rescaling.

**Status:** prior `PROVED_HERE`.

Adding pure-gauge embedding coordinates does not alter the gauge-fixed physical bracket or the TT Hessian.

Hence

\[
\boxed{
\text{parametrized embeddings}
+\text{instantaneous configuration-only inverse soldering}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under the previous normal-iterability assumptions.

**Status:** `PROVED_HERE` by reduction to the prior theorem.

---

## 7. Momentum/K-dependent instantaneous branch remains refuted in the separable matter class

The normal-transport analysis forces the local continuation to acquire momentum/extrinsic-curvature dependence if the configuration-only obstruction is avoided:

\[
q_-=q_-[Q,P;X].
\]

At fixed `X=X_0`, define

\[
A_-=D_Pq_-.
\]

The forced continuation contains a symmetric positive-order TT principal symbol controlled by the Hessian of the inverse-soldering curvature defect.

**Status:** prior `PROVED_HERE`.

For two independent minimally coupled matter sectors and a scalar generator separable in matter, the stress-polarization theorem gives the necessary equal-slice condition

\[
\boxed{
N\Pi_{+-}M-M\Pi_{+-}N=0
}
\]

for arbitrary local lapse profiles and arbitrary independent stress variations at fixed matter `(rho,j)`.

**Status:** prior `PROVED_HERE`.

On a compact-support hard patch this requires the physical mixed readout bracket to be order-zero/ultralocal.

**Status:** prior `PROVED_HERE`.

Section 3 shows that the first-class embedding pairs do not deform this equal-slice bracket after gauge fixing. The forced positive-order symmetric contribution therefore survives unchanged.

Hence

\[
\boxed{
\text{parametrized embeddings}
+\text{instantaneous forced }K\text{-dependent inverse soldering}
+\text{separable independent matter}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

under the regularity assumptions of the stress-polarization theorem.

**Status:** `PROVED_HERE`.

---

## 8. State-dependent soldering `s[z,X]` does not create a third instantaneous case

Let

\[
q_-=s[z,X]^Tq_+^{-1}s[z,X].
\]

At fixed embedding gauge `X=X_0`, the soldering is simply a phase-space functional

\[
s=s[z].
\]

If it depends only on the gravitational configuration, it belongs to Section 6.

If it depends on physical momentum/extrinsic curvature, it belongs to Section 7.

If it depends on matter microstate, then the readout itself is explicitly matter-dependent and exits the current two-independent-matter geometric-readout architecture; the zero-DOF auxiliary trilemma already showed that a regular matter-dependent repair necessarily induces symplectic mixing or direct reduced interaction unless an exceptional constraint-trivial identity is proved.

**Status:** `PROVED_HERE` as an exhaustive instantaneous classification under the current variables.

Therefore explicit `X` dependence by itself does not open a new same-slice physical class.

---

## 9. Pure Stueckelbergization of a background soldering is only a presentation change

A common proposal is

\[
s_X=X^*s_0
\]

for a fixed structural tensor `s_0` on a reference manifold.

This can restore manifest covariance in the same sense as a Stueckelbergization of a background structure.

**Status:** `KNOWN_THEOREM` / standard parametrization mechanism.

But in the embedding gauge `X=X_0`, one recovers a fixed background soldering on the slice. No new physical bracket or state-dependent reaction is generated.

**Status:** `PROVED_HERE`.

Therefore pure Stueckelbergization can solve a spurionic-covariance bookkeeping problem but cannot by itself solve the physical normal-transport and two-matter HDA obstructions already found for the fixed/background readout.

**Status:** `PROVED_HERE`.

---

## 10. Main theorem

### Theorem — pure-gauge embeddings do not rescue instantaneous same-slice inverse-soldering completion

Assume:

1. one ordinary gravitational physical phase space;
2. two independent canonical matter sectors;
3. four parametrized embedding pairs with four regular first-class constraints, adding zero physical DOF;
4. an embedding gauge in which the physical variables are independent of `(X,P_X)`;
5. physical metric readouts depending only on the instantaneous fields at the chosen embedding;
6. no direct nonseparable `m_+m_-` Hamiltonian interaction;
7. descriptor/pull-over reactions may depend arbitrarily on gravity and embedding variables but not on the independent matter microstates.

Then the parametrized embedding extension cannot rescue the local inverse-soldering continuation:

- if the gauge-fixed minus readout is configuration-only, the normal-iterability obstruction applies;
- if it is momentum/K-dependent in the way forced by normal transport, the two-matter stress-polarization obstruction applies;
- the embedding pairs do not modify the equal-embedding reduced bracket of the physical variables.

Therefore this completion class is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `PROVED_HERE` under assumptions 1--7.

---

## 11. What survives: embedding dependence must be genuinely relational

The theorem leaves a qualitatively different possibility:

\[
\boxed{
q_-[z;X,\gamma]
}
\]

where `gamma` is the path/history in embedding or solution space used to relate the two readouts, rather than merely the endpoint embedding coordinate `X`.

Equivalent formulations include:

- a Moller/wave-operator map defined by asymptotic data;
- a parallel transport on solution space with nontrivial boundary conditions;
- retarded/advanced own-time reconstruction on the two sheets;
- a two-boundary scattering relation.

**Status:** `CONJECTURE` as surviving architecture classes.

Such constructions cannot be reduced to an ordinary equal-time function `q_-(z,X_0)` without losing the information that distinguishes them from the refuted instantaneous class.

**Status:** `PROVED_HERE` as the defining distinction.

This explains why the project repeatedly encountered Green functions, BMS hard/soft grading, `i0` prescriptions, and Moller/scattering language: those are not optional decorations if the same-slice route is exhausted.

**Status:** synthesis / `CONJECTURE` physically.

---

## 12. Updated P0

The next constructive test should now move explicitly to asymptotic/solution space.

Let `Omega_in` and `Omega_out` denote local classical Moller maps between a free asymptotic hard-radiative phase space and the interacting one, whenever such maps exist on the chosen perturbative patch. Let `S=Omega_out^{-1}Omega_in` be the classical scattering symplectomorphism.

Construct an asymptotic Janus involution from the linear hard grading `R_0` and `S`, rather than demanding a stationary equal-time involution of the interacting Hamiltonian.

Required tests:

1. involution;
2. symplectic/anti-symplectic character;
3. `P^mu` odd, `J^{mu nu}` even;
4. compatibility with nonzero five-graviton scattering rather than cancellation of it;
5. relation to the previous `i0` even/odd Green selection;
6. whether a corresponding pair of metric readouts can be inserted into an action without reintroducing the retarded/advanced variational-adjoint problem;
7. only after that, include the two independent matter sectors.

**Status:** research program / `CONJECTURE`.