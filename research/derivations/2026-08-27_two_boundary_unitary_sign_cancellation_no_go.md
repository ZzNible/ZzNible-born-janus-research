# Two-boundary unitary sign-cancellation no-go

Date: 2026-08-27

## 1. Purpose

The standard-QFT trilemma left one apparent escape hatch:

> put the plus and minus sectors on oppositely oriented boundary Hilbert spaces, each with positive own-future Hamiltonian, and avoid treating minus excitations as negative-energy kets of one common Hamiltonian.

This note constructs the minimal mathematically clean version of that idea and tests whether it can still reproduce the classical Born-Janus source sign

\[
\boxed{T_+-T_-}
\]

while keeping the Janus linear metric/readout relation

\[
\boxed{Dg_-=-Dg_+}
\]

and ordinary unitary/sesquilinear quantum mechanics on the two boundaries.

The answer is no for the minimal unitary two-boundary/channel realization. The bra/dual sign that removes the common negative-energy spectrum **cancels** the odd metric Jacobian sign, turning the gravitational source back into a sum.

This is a new no-go for the simplest two-boundary quantum rescue.

## 2. External quantum-mechanical benchmark

For ordinary Schwinger-Keldysh / closed-time-path evolution,

\[
Z[J_+,J_-]
=\mathrm{Tr}\big(U[J_+]\,\rho_0\,U[J_-]^\dagger\big),
\]

and the path-integral phase is schematically

\[
\boxed{S[\phi_+]-S[\phi_-]}
\]

with equal-source normalization

\[
\boxed{Z[J,J]=1}
\]

following from unitarity.

Status: `KNOWN_THEOREM` (Schwinger-Keldysh; standard unitarity identity).

The relative minus sign of the backward branch is not a negative-energy physical species; it is the complex-conjugate/bra evolution.

Status: `KNOWN_THEOREM`.

This is exactly the mechanism one would like to exploit to realize opposite folded energy signs without backward-energy kets.

## 3. Hilbert-Schmidt two-boundary process space

Let

\[
\mathcal H_+,
\qquad
\mathcal H_-
\]

be two positive-definite Hilbert spaces with self-adjoint own-future Hamiltonians

\[
H_+\ge0,
\qquad
H_-\ge0.
\]

Consider the Hilbert-Schmidt process space

\[
\boxed{
\mathcal K=\mathrm{HS}(\mathcal H_-,\mathcal H_+)
}
\]

with positive inner product

\[
\langle X,Y\rangle_{HS}
=\mathrm{Tr}(X^\dagger Y).
\]

Status: `KNOWN_THEOREM` / standard operator Hilbert space.

A covariant sesquilinear transition kernel transforms as

\[
\boxed{
X(t)=U_+(t)X(0)U_-^\dagger(t),
}
\]

where

\[
U_\sigma(t)=e^{-itH_\sigma}.
\]

Thus

\[
\boxed{
i\dot X=H_+X-XH_-.
}
\]

Status: `PROVED_HERE`.

The Hilbert-Schmidt norm is conserved:

\[
\frac{d}{dt}\mathrm{Tr}(X^\dagger X)=0.
\]

Status: `PROVED_HERE`.

Hence each boundary Hamiltonian can be positive while the **process generator** carries the signed left-right combination

\[
\boxed{\mathcal L_0=H_+^L-H_-^R.}
\]

The signed spectrum of `L_0` is a spectrum of a process/Liouville generator, not the energy spectrum of physical kets in either boundary Hilbert space.

Status: `PROVED_HERE`.

This is the cleanest finite-dimensional analogue of the desired "negative folded charge but positive own-future energy" idea.

## 4. Why the right-action minus sign is forced by sesquilinearity

Let a transition amplitude be

\[
\mathcal A(\psi_+,\psi_-)
=\langle\psi_+|X|\psi_-\rangle.
\]

Under physical unitary transformations

\[
|\psi_+\rangle\to U_+|\psi_+\rangle,
\qquad
|\psi_-\rangle\to U_-|\psi_-\rangle,
\]

covariance of the same amplitude requires

\[
\boxed{X\to U_+XU_-^\dagger.}
\]

Status: `PROVED_HERE`.

Therefore the right-boundary generator enters with a minus sign **because amplitudes are sesquilinear and probabilities are built from Hermitian inner products**.

This sign is not an optional convention if one wants the standard positive-probability channel interpretation.

## 5. Couple both boundary systems to one parent gravitational coordinate

Let `z` denote one parent gravitational variable. The two physical metric/readout variables are

\[
g_+=g_+[z],
\qquad
g_-=g_-[z].
\]

Let the boundary Hamiltonians depend on their own metric readouts:

\[
H_+=H_+[g_+[z]],
\qquad
H_-=H_-[g_-[z]].
\]

Define the stress/source operators by the linear response

\[
\delta H_+
=\langle T_+,\delta g_+\rangle,
\qquad
\delta H_-
=\langle T_-,\delta g_-\rangle.
\]

Status: `PROVED_HERE` as the definition of the Hamiltonian source operators.

The two-boundary unitary/process generator is

\[
\boxed{
\mathcal L[z]
=H_+[g_+[z]]^L-H_-[g_-[z]]^R.
}
\]

Varying `z` gives

\[
\boxed{
\delta_z\mathcal L
=(Dg_+)^\dagger T_+^L
-(Dg_-)^\dagger T_-^R.
}
\]

Status: `PROVED_HERE`.

This is the operator version of the standard closed-time-path sign structure.

## 6. Janus odd readout causes a double-sign cancellation

At the linear Janus point the required physical readout relation is

\[
\boxed{Dg_-=-Dg_+.}
\]

Status: prior `PROVED_HERE` / defining completion requirement.

Substituting into the process variation gives

\[
\delta_z\mathcal L
=(Dg_+)^\dagger
\left(T_+^L+T_-^R\right).
\]

Hence

\[
\boxed{
\text{dual/bra orientation sign}
\times
\text{odd Janus readout sign}
=\text{source SUM}.
}
\]

Status: `PROVED_HERE`.

But the classical one-parent Born-Janus architecture requires the linear parent gravitational source

\[
\boxed{
(Dg_+)^\dagger T_+
+(Dg_-)^\dagger T_-
\propto T_+-T_-.
}
\]

Status: prior `PROVED_HERE`.

Therefore the minimal unitary two-boundary dualization changes the desired source sign.

## 7. Same result directly from a CTP action

Suppose the minus sector is treated as the conjugate/backward branch of a unitary process. The matter part of the contour phase is

\[
\boxed{
S_{m,CTP}
=S_m^+[g_+[z],\psi_+]
-S_m^-[g_-[z],\psi_-].
}
\]

Then

\[
\delta_zS_{m,CTP}
=(Dg_+)^\dagger\Pi_+
-(Dg_-)^\dagger\Pi_-.
\]

With

\[
Dg_-=-Dg_+,
\]

this becomes

\[
\boxed{
\delta_zS_{m,CTP}
=(Dg_+)^\dagger(\Pi_++\Pi_-).
}
\]

Status: `PROVED_HERE`.

Thus the sign cancellation is not an artifact of the finite-dimensional process notation. It is the standard forward-minus-backward structure of unitary real-time quantum mechanics.

## 8. Two minimal ways to recover the relative source both fail one desired property

To recover

\[
T_+-T_-
\]

inside the dual/channel generator, one may try either:

### Route A: make the readout even

Set

\[
Dg_-=+Dg_+.
\]

Then

\[
\delta_z\mathcal L
\propto T_+-T_-.
\]

But the two matter sectors then see the same linear metric perturbation rather than the Janus opposite physical tangent.

Status: `REFUTED` as a realization of the current Born-Janus metric/readout requirement.

### Route B: insert an extra intrinsic coupling sign

Keep

\[
Dg_-=-Dg_+
\]

but modify the minus Hamiltonian coupling by an additional sign so that its physical response to `g_-` is effectively `-T_-`.

This restores a relative source in the process generator, but it is exactly an additional species-dependent spin-2 coupling sign at fixed boundary momentum representation unless a new nonstandard structure explains it.

Under the standard S-matrix assumptions, that route is already `REFUTED` by Weinberg universality.

Therefore neither minimal repair preserves all of:

\[
\boxed{
\text{positive boundary quantum mechanics}
+\text{Janus odd metric readout}
+\text{relative parent source}
+\text{standard universal spin-2 coupling}.
}
\]

## 9. Ket-ket alternative has the complementary problem

There is another positive-definite construction:

\[
\mathcal H_{KK}=\mathcal H_+\otimes\mathcal H_-
\]

with ordinary total Hamiltonian

\[
H_{KK}=H_+[g_+[z]]\otimes I
+I\otimes H_-[g_-[z]].
\]

Both factors are ordinary kets and both own energies may be positive.

With the odd readout relation

\[
Dg_-=-Dg_+,
\]

one gets the desired source difference

\[
\boxed{
\delta_zH_{KK}
\propto T_+-T_-.
}
\]

Status: `PROVED_HERE`.

However the actual common translation generator is now the positive sum

\[
\boxed{P_{tot}=P_++P_-.}
\]

while the graviton soft coupling is weighted by the relative sign implied by the readout.

This is precisely the species-dependent soft-sign situation rejected by the Weinberg argument for generic mixed scattering.

Status: prior `REFUTED` under Weinberg assumptions.

Thus the two simplest positive-Hilbert realizations fail in complementary ways:

\[
\boxed{
\text{ket-ket: correct Janus source, wrong universal soft/charge structure;}
}
\]

\[
\boxed{
\text{ket-bra/dual: correct oriented charge structure, wrong Janus source sign.}
}
\]

Status: `PROVED_HERE`.

## 10. Quantum sign trilemma

The minimal assumptions are:

**A. Positive standard boundary quantum mechanics.** Each matter boundary has a positive-definite Hilbert space and standard sesquilinear amplitudes/unitary evolution.

**B. Janus odd physical readout.** At the parent tangent,

\[
Dg_-=-Dg_+.
\]

**C. Classical Janus parent source.** The parent graviton couples linearly to

\[
T_+-T_-.
\]

**D. Universal massless spin-2 coupling / standard soft theorem.** No extra species-dependent `kappa` sign.

For an ordinary ket-ket tensor product, A+B+C hold but D fails for generic mixed scattering.

For the natural ket-bra/dual two-boundary channel, A+B+D can be maintained at the level of charge orientation, but C fails because the two signs cancel.

Hence no minimal standard Hilbert/channel realization satisfies A+B+C+D simultaneously.

Status: `PROVED_HERE` under the stated model classes and Weinberg assumptions.

## 11. What survives

The no-go does not logically exclude every possible quantum completion. It excludes the two most direct positive-probability implementations:

1. ordinary simultaneous ket sectors;
2. ordinary unitary ket-bra/two-boundary channel sectors.

The remaining possibility is a genuinely more general covariant **process-state / constrained amplitude** in which the two sheet actions enter neither as an ordinary tensor-product Hamiltonian nor simply as a conjugate CTP pair.

For example, a formal two-boundary amplitude could have a phase schematically

\[
\boxed{
\mathcal A
\sim
\int Dz\,D\psi_+D\psi_-\,
\exp i\left[
S_G[z]
+S_m^+[g_+[z],\psi_+]
+S_m^-[g_-[z],\psi_-]
\right],
}
\]

so that the classical saddle retains the chain-rule source

\[
T_+-T_-.
\]

Status: `PROVED_HERE` formally at stationary phase.

But such an object is **not** automatically a unitary channel or a standard in-in generating functional. Positive probabilities, factorization, optical theorem and boundary Hilbert interpretation would all have to be constructed separately.

Status: `CONJECTURE` as a quantum completion.

## 12. Why Schwinger-Keldysh is a cross-check, not the answer

The Schwinger-Keldysh formalism is useful because it proves that a backward branch can carry an opposite process generator without introducing negative-energy physical kets. It also naturally produces retarded response functions and satisfies

\[
Z[J,J]=1.
\]

Status: `KNOWN_THEOREM`.

However in standard SK the two branches are the ket and bra histories of the **same quantum system**, not two independent physical matter sectors.

Status: `KNOWN_THEOREM`.

Therefore identifying the Janus minus matter sector with the SK backward branch would sacrifice the classical requirement of two independent matter contents even before the sign-cancellation problem is considered.

Status: `PROVED_HERE` as a mismatch of model assumptions.

Hence

\[
\boxed{\text{Born-Janus minus matter} = \text{ordinary SK backward copy}}
\]

is `REFUTED` as an exact identification.

## 13. Relation to the oriented Green result

There is still a useful structural lesson from SK/CTP:

- a backward/conjugate branch naturally produces advanced/retarded adjoint kernels;
- the signed process generator is compatible with positive boundary Hilbert norms;
- no backward-energy physical ket is required.

Status: `KNOWN_THEOREM` / prior `PROVED_HERE` comparison.

But the classical Born-Janus odd readout already supplies one minus sign. Therefore the quantum boundary orientation must not be allowed to silently supply a **second copy of the same sign** if the classical source is to survive.

Status: `PROVED_HERE`.

This is the quantum counterpart of the project's general rule: distinguish base orientation, fiber/readout parity, and variational sign instead of multiplying them together informally.

## 14. Current strongest conclusion

Under the current architecture, the following three interpretations are now separated:

### Standard common-time Fock theory

`REFUTED` by the spectral/vacuum trilemma if minus states carry actual backward common energy; also `REFUTED` by Weinberg if one instead inserts a manual opposite coupling sign.

### Standard unitary two-boundary / ket-bra process

Avoids negative-energy physical kets, but with the Janus odd readout gives the wrong source sum.

Status: `REFUTED` as a direct quantization of the current classical source structure.

### General covariant two-boundary process-state

Can retain the classical stationary-phase source difference in principle, but unitarity/positivity/soft-factor realization is not known.

Status: `CONJECTURE`.

## 15. New quantum frontier

The next task is therefore not to search for another standard Fock or CTP reinterpretation. It is to test whether a **positive covariant process-state** can exist with the required chain-rule saddle.

A minimal finite-dimensional prototype should specify:

\[
W:\mathcal H_-\otimes\mathcal H_+\to\mathbb C
\]

or a positive process operator on boundary tensor factors, together with one parent mediator variable `z`, such that:

1. Born probabilities are nonnegative and normalized;
2. the stationary phase equation for `z` contains `J_+-J_-`;
3. no common Hamiltonian has both positive- and negative-energy physical kets;
4. the induced soft/translation Ward identity uses one conserved parent momentum;
5. composition/gluing of two process regions is associative and does not duplicate the graviton state space.

Existence of such a process is `CONJECTURE`.

A proof that positivity + composition forces the process back into either the ket-ket or ket-bra classes above would produce a near-final quantum no-go for the current Born-Janus completion program.
