# Operator-valued fiber grading and the `i0` selection rule

Date: 2026-08-27

## 1. Purpose

The corrected null-surface cross-check shows that the advanced/retarded pair alone reconstructs one GR geometry. Born-Janus therefore still needs a nontrivial fiber operation. This note asks what that fiber operation can be if it must simultaneously respect:

- one parent Diff/Lorentz gauge group;
- an odd physical Janus tangent at 1PM;
- the JSG asymptotic grading `P^mu` odd / `J^{mu nu}` even;
- the successful hard 2PM common TT principal-value reconstruction;
- the nonzero hard GR scattering amplitudes of the parent.

The answer is that the fiber character cannot be a single scalar `chi=+-1` acting on every tangent direction. It must be an **operator-valued involutive grading** on the reduced/readout space. Once that is done, the opposite `i0` prescriptions automatically select principal-value versus on-shell pieces according to the grading of the nonlinear source.

## 2. Scalar-character no-go

Let `Gamma_1` denote the linearized fiber action relating the two folded readouts.

A single parent Diff requires the two metric readouts to have the same tangent on a pure gauge perturbation:

\[
\boxed{
\Gamma_1\,\mathcal L_\xi \bar g
=+\mathcal L_\xi \bar g.
}
\]

Status: `PROVED_HERE` from the previously established one-Diff equivariance condition.

On a physical Janus-odd linear perturbation `h_phys`, the required folded source sign is

\[
\boxed{
\Gamma_1 h_{\rm phys}=-h_{\rm phys}.
}
\]

Status: `PROVED_HERE` as the defining 1PM completion requirement already used in the project.

If `Gamma_1=chi I` with a scalar `chi in {+1,-1}`, the first condition forces `chi=+1` while the second forces `chi=-1`.

Therefore

\[
\boxed{
\text{a single scalar fiber character on the full metric tangent is impossible.}
}
\]

Status: `REFUTED` for the scalar-character completion class.

This is the `i0`/fiber version of the earlier full-linear-antipode no-go.

## 3. Minimal operator grading

The minimal linear structure is an involution

\[
\boxed{\Gamma_1^2=I}
\]

with at least two eigenspaces:

\[
\mathcal V
=\mathcal V_{\rm even}\oplus\mathcal V_{\rm odd},
\]

\[
\Gamma_1|_{\mathcal V_{\rm even}}=+I,
\qquad
\Gamma_1|_{\mathcal V_{\rm odd}}=-I.
\]

Equivalently, if `P_odd` is a projector,

\[
\boxed{
\Gamma_1=I-2P_{\rm odd},
\qquad
P_{\rm odd}^2=P_{\rm odd}.
}
\]

Status: `PROVED_HERE` algebraically.

The one-Diff requirement is

\[
\boxed{
P_{\rm odd}(\mathcal L_\xi\bar g)=0.
}
\]

Thus all pure gauge directions lie in the `+1` block.

The physical Janus tangent lies in the `-1` block by construction.

## 4. Local-projector obstruction survives

The project already proved that there is no regular local Lorentz-covariant metric-only projector on the null cone which simultaneously removes gauge directions and retains the physical helicity block.

Therefore the operator `P_odd` above cannot generically be a local metric-only covariant tensor operator.

Status: `PROVED_HERE` by direct application of the earlier radiative-projector no-go.

The surviving realization classes are therefore reduced/asymptotic/solution-space, or require additional frame/clock/boundary structure.

Status: `PROVED_HERE` as the logical complement of the no-go.

This makes the current Moller/scattering-space route structurally natural: the gauge quotient is performed first, and the grading acts on physical/asymptotic data rather than pretending to be a local projector on raw metric components.

## 5. JSG asymptotic block

The Janus Symplectic Group source gives the asymptotic/coadjoint grading

\[
\boxed{P^\mu\ \text{odd},\qquad J^{\mu\nu}\ \text{even}.}
\]

Status: `SOURCE_JANUS`.

Thus the fiber grading cannot be `-I` even on the asymptotic charge algebra. Its charge block must satisfy

\[
\boxed{
\Gamma_{\rm ch} P^\mu=-P^\mu,
\qquad
\Gamma_{\rm ch} J^{\mu\nu}=+J^{\mu\nu}.
}
\]

Status: `PROVED_HERE` as the linear operator representation of the source grading.

For Kerr this gives

\[
M\to-M,
\qquad
J\to J,
\qquad
a=J/M\to-a,
\]

which reproduces the project benchmark.

Status: `PROVED_HERE`.

Important: this charge grading does not by itself determine the full local radiative grading.

Status: `PROVED_HERE` / scope distinction.

## 6. Operator-valued `i0` pairing

Let

\[
K_+(x)=\frac1{x+i0},
\qquad
K_-(x)=\frac1{x-i0}
\]

be the paired future/past distributions in a common folded orientation.

Let `Gamma` act on a fiber/source space and commute with multiplication by the scalar distribution `K_+-`.

Define

\[
\boxed{
\mathcal K_\Gamma
:=\frac12\left(K_+ I+K_-\Gamma\right).
}
\]

If `v_epsilon` is a `Gamma` eigenvector,

\[
\Gamma v_\epsilon=\epsilon v_\epsilon,
\qquad \epsilon=\pm1,
\]

then Sokhotski-Plemelj gives

\[
\boxed{
\mathcal K_\Gamma v_{+}
=\operatorname{PV}\frac1x\,v_+,
}
\]

and

\[
\boxed{
\mathcal K_\Gamma v_-
=-i\pi\delta(x)\,v_-.
}
\]

Status: `PROVED_HERE` from the standard distribution identity.

Thus the same advanced/retarded pair yields an **off-shell principal-value response on the even fiber block** and an **on-shell causal response on the odd fiber block**.

## 7. Induced grading of nonlinear sources through 3PM

At 1PM take the physical radiative seed to be odd:

\[
\Gamma_1 h_1=-h_1.
\]

For a bilinear second-order Einstein source,

\[
S_2[h_1,h_1],
\]

bilinearity implies

\[
\boxed{
S_2[-h_1,-h_1]=+S_2[h_1,h_1].
}
\]

Status: `PROVED_HERE`.

Therefore the hard 2PM source lies in the induced even block. The operator-valued `i0` pairing selects

\[
\boxed{
\operatorname{PV}\frac1D
}
\]

rather than the causal delta part, exactly matching the previously proved common TT graph

\[
F_2^{TT}\sim S_2^{TT}/D
\]

away from the zero-mode corner.

Status: `PROVED_HERE` within the hard 2PM benchmark.

At cubic field order, before any higher-order causal feedback enters, the effective source consists schematically of

\[
S_3[h_1,h_1,h_1]
+2S_2[h_1,h_2].
\]

The hard 2PM field is even under the folded grading, while `h_1` is odd. Therefore both terms are odd:

\[
(-)^3=-,
\qquad
(-)(+)=-.
\]

Hence

\[
\boxed{
\Gamma_3 S_3^{\rm eff}=-S_3^{\rm eff}
}
\]

through this 3PM recursion.

Status: `PROVED_HERE` under the already established hard-2PM parity.

The same operator-valued `i0` pairing therefore selects the on-shell/casual distribution for the odd 3PM source block.

Status: `PROVED_HERE` as a distributional selection rule.

This recovers the earlier result that the first genuinely history-sensitive hard contribution can occur at cubic field order when a nonzero real on-shell source exists.

## 8. No unjustified all-order parity claim

It would be tempting to assert

\[
\Gamma_n=(-1)^n
\]

on the full physical source at every perturbative order.

That is not proved.

Once an odd-order causal/history-dependent field is present, higher-order sources depend on retarded/advanced lower-order histories which need not be related by a simple instantaneous sign. The relevant involution must then combine:

- the fiber grading;
- the deck/time-orientation reversal;
- the exchange `G_R <-> G_A`;
- nonlinear source equivariance.

Therefore

\[
\boxed{
\text{universal all-order scalar parity }(-1)^n
}
\]

is `CONJECTURE`, not `PROVED_HERE`.

The statements in Section 7 are only established through the 3PM recursion under the current assumptions.

## 9. Parent amplitudes are not cancelled by a readout grading

Let `A_n` denote an `n`-linear parent radiative scattering functional on physical asymptotic states. Suppose, only at the level of the linear readout of each external physical graviton,

\[
h_-^{\rm out}=-\tau^* h_+^{\rm out}.
\]

Then an all-minus readout of an `n`-point parent amplitude acquires the external-leg factor

\[
\boxed{A_n^- =(-1)^n\,\tau^*A_n^+}
\]

up to the orientation/crossing conventions.

Status: `PROVED_HERE` as multilinear algebra, conditional on the stated external-leg readout relation.

Therefore:

\[
A_4^- = +\tau^*A_4^+,
\]

while

\[
A_5^- = -\tau^*A_5^+.
\]

A sign change does **not** imply amplitude cancellation or vanishing.

Status: `PROVED_HERE`.

This is why a nontrivial fiber readout is not in conflict with the known nonzero four- and five-graviton amplitudes merely by assigning odd parity to the physical one-graviton readout.

The forbidden step would be to demand that the same grading be an exact stationary symmetry of the **parent Hamiltonian**. That stronger requirement was already `REFUTED` by the five-graviton normal-form obstruction.

## 10. Mixed-sheet external legs

If an `n`-linear parent observable is evaluated with `m` external physical readouts from the odd minus branch and `n-m` from the plus branch, the linear external-leg grading gives

\[
\boxed{
A_{n,m}=(-1)^m\,A_{n,0}
}

again modulo deck/crossing/orientation conventions.

Status: `PROVED_HERE` as multilinear algebra under the same assumption.

This is a concrete falsifiable signature of a pure readout grading, but it is not yet a prediction of full Born-Janus because mixed-sheet asymptotic scattering states and their observable normalization have not been constructed.

Status: `CONJECTURE` as physical interpretation.

## 11. Minimal surviving fiber object

The current mathematical target should therefore not be a scalar `chi`, but an operator

\[
\boxed{
\Gamma:
\mathcal S_{\rm red/asymp}\to\mathcal S_{\rm red/asymp},
\qquad
\Gamma^2=I,
}
\]

on reduced/asymptotic solution data, satisfying at least:

\[
\Gamma|_{\rm gauge}=+I,
\]

\[
\Gamma|_{\rm Janus\ physical\ tangent}=-I,
\]

\[
\Gamma P^\mu=-P^\mu,
\qquad
\Gamma J^{\mu\nu}=+J^{\mu\nu},
\]

and compatibility with the deck/time-reversal map.

Existence of such a globally consistent nonlinear grading compatible with the full Einstein source recursion is `CONJECTURE`.

Its linear block structure and the impossibility of replacing it by a single scalar character are `PROVED_HERE`.

## 12. Immediate next falsifier

The next useful test is no longer to guess a `chi=+-1`. It is to construct `Gamma_1` explicitly on the **linear reduced asymptotic phase space** around Minkowski:

1. quotient pure gauge directions;
2. identify the two helicity-2 radiative modes, Coulomb/translation charges, and Lorentz-charge sector;
3. impose the JSG charge grading and the Janus linear source sign;
4. check whether `Gamma_1` can be chosen symplectic or anti-symplectic on each block without contradicting the oriented parent symplectic form;
5. extend it to the second- and third-order source maps and verify the principal-value/on-shell selection derived above.

A failure already at the reduced symplectic level would kill the fiber-graded Green completion before any full Cartan/Holst construction.
