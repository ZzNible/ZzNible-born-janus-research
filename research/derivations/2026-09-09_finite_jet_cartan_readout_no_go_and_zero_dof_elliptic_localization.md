# Finite-jet Cartan readout no-go and zero-DOF elliptic localization

**Date:** 2026-09-09

## Executive result

The current Born--Janus candidate has survived the local second-order HDA, rank, TT kinetic, weak-source stability and reduced hyperbolicity tests, but its physical slice readout is spatially elliptic/pseudodifferential.  The next question is whether that nonlocality can come from a genuinely local one-pair Cartan/Holst parent.

This pass separates two issues which should not be conflated.

First, a **direct regular finite-jet local readout built only from the one Cartan/Holst gravitational pair cannot realize the required gauge-even / physical-TT-odd tangent** around the flat time-symmetric point.  The reason is elementary but strong: the required reflection contains the horizontal/TT projector, while every regular finite-jet linearization has a polynomial Fourier symbol.  A scaling argument forces its zero-derivative part to be simultaneously `+I` on the union of gauge tensors and `-I` on TT tensors, which is impossible.

Second, this does **not** imply fundamental nonlocality.  Every inverse elliptic operator appearing in the current reference-leaf construction can be localized by auxiliary fields with no time derivatives plus Lagrange multipliers.  Eliminating those fields reproduces the exact chain-rule variation of the nonlocal reduced action.  On a regular invertible elliptic patch the auxiliary sector carries **zero independent Cauchy data** and therefore introduces no second graviton or other propagating gravitational pair.

At the linear level the construction is explicit.  Let

\[
\mathcal M=D\chi\,R,
\qquad
\mathcal M y=D\chi\,h,
\]

where `R` is the parent gauge anchor and `chi` the fixed reference gauge.  Then

\[
\boxed{
Hh=h-Ry,
\qquad
\Gamma h:=h-2Hh=-h+2Ry.
}
\]

Under a parent gauge tangent

\[
h\mapsto h+R\epsilon,
\qquad
y\mapsto y+\epsilon,
\]

one has

\[
\boxed{\Gamma h\mapsto\Gamma h+R\epsilon.}
\]

Thus the desired Janus tangent is obtained from a **local differential system** before the auxiliary elliptic equation is solved.  The spatial nonlocality appears only after eliminating `y`.

The remaining obstruction is now precise.  A spatial elliptic operator requires a spatial normal/projector.  On Minkowski space no nonzero unit timelike vector can be constructed locally and Lorentz-naturally from the coframe/connection alone: the Lorentz stabilizer leaves only the zero vector invariant.  Therefore a manifestly four-dimensional local Lorentz/Diff-covariant realization must either use the normal/embedding as **gauge data** or introduce a **nonpropagating dressing/embedding auxiliary structure**.  An ordinary new dynamical clock/aether would be a different theory and is not forced or accepted by this result.

So the P0 is sharpened to:

\[
\boxed{
\text{construct a Diff/Lorentz-covariant zero-DOF dressing/localization sector, not a direct finite-jet }e_-[e,\omega].
}
\]

---

## 1. Controlled one-pair Cartan/Holst class

Work after the standard torsion/second-class reduction of first-order Holst gravity, on a regular canonical patch with one gravitational pair which may be represented as

\[
(E,K)
\]

or equivalently by the reduced Holst variables.

Status: `KNOWN_THEOREM` for the standard canonical reduction.

Consider a candidate minus spatial coframe/metric readout which is a regular finite-jet local functional

\[
\boxed{
F_-[E,K]
=F_-(E,K,\partial E,\partial K,\ldots,\partial^rE,\partial^rK)
}
\]

for some finite `r`, with no inverse differential operators and no normal derivatives beyond the canonical first-order data.

Status: definition of the direct local class to be tested.

Dependence through the torsionless spin connection `Gamma(E)` is included because `Gamma(E)` is itself a finite first spatial derivative of `E`.

Status: `PROVED_HERE` scope statement.

Higher normal derivatives such as `dot K` are not included; they would leave the one-pair first-order class and require a separate higher-derivative/Ostrogradsky audit.

---

## 2. Flat time-symmetric hard slice

Freeze a flat common point

\[
E=E_0,
\qquad
K=0,
\]

with constant coframe and vanishing curvature.

Take perturbations with

\[
\delta K=0.
\]

This includes both:

- spatial gauge perturbations of the flat time-symmetric slice;
- physical TT configuration perturbations with vanishing canonical momentum at that instant.

Status: `PROVED_HERE` as an admissible linear Cauchy subspace of the one-pair canonical theory.

The linearization of every regular finite-jet local readout on this subspace is a constant-coefficient differential operator

\[
\boxed{
\Gamma(\partial):\operatorname{Sym}^2\to\operatorname{Sym}^2
}
\]

on the symmetric spatial metric/coframe perturbation, modulo the already-controlled internal Lorentz antisymmetric block.

Status: `PROVED_HERE` by finite-jet linearization at a homogeneous background.

Its Fourier symbol is polynomial in the spatial wavevector:

\[
\boxed{
\Gamma(k)=\Gamma_0+\Gamma_1(k)+\cdots+\Gamma_r(k),
}
\]

with `Gamma_m(lambda k)=lambda^m Gamma_m(k)`.

Status: `PROVED_HERE`.

---

## 3. Required Janus tangent

For every nonzero hard wavevector `k`, the one-parent requirements are:

### Gauge-even

For a spatial Diff tangent

\[
g_{ij}=k_i\xi_j+k_j\xi_i,
\]

one must have

\[
\boxed{\Gamma(k)g=g.}
\]

Status: required consequence of one parent Diff / previous project condition.

### Physical-TT odd

For every TT tensor satisfying

\[
k^ih_{ij}^{TT}=0,
\qquad
\delta^{ij}h_{ij}^{TT}=0,
\]

one must have

\[
\boxed{\Gamma(k)h^{TT}=-h^{TT}.}
\]

Status: required Janus physical tangent in the current architecture.

The conditions are imposed on an open hard annulus of nonzero momenta, not at a single chosen frequency.

---

## 4. Polynomial scaling contradiction

Fix a direction `khat` and vary only the magnitude

\[
k=\lambda\hat k,
\qquad
\lambda>0.
\]

The gauge and TT subspaces depend only on `khat`, not on `lambda`.

For any normalized gauge tensor

\[
g_{\hat k,\xi}=\hat k_i\xi_j+\hat k_j\xi_i,
\]

arbitrary Fourier amplitude allows the requirement

\[
\Gamma(\lambda\hat k)g_{\hat k,\xi}=g_{\hat k,\xi}
\]

for every `lambda` in the hard interval.

Since the left side is polynomial in `lambda`, every positive-degree coefficient must annihilate that gauge tensor, and the constant part obeys

\[
\boxed{\Gamma_0 g_{\hat k,\xi}=g_{\hat k,\xi}.}
\]

Status: `PROVED_HERE`.

Now vary `khat` and `xi`.  The resulting gauge tensors span all symmetric tensors:

- choosing `khat=e_i`, `xi=e_i` gives the diagonal basis tensor `E_ii`;
- choosing `khat=e_i`, `xi=e_j`, `i!=j`, gives `E_ij+E_ji`.

Hence

\[
\boxed{\Gamma_0=I\quad\text{on }\operatorname{Sym}^2.}
\]

Status: `PROVED_HERE`.

But the TT requirement at the same fixed direction and all magnitudes gives similarly

\[
\boxed{\Gamma_0h^{TT}=-h^{TT}.}
\]

This contradicts `Gamma_0=I` for every nonzero TT tensor.

Therefore

\[
\boxed{
\texttt{REFUTED: a regular finite-jet direct one-pair spatial Cartan/Holst readout can be gauge-even and physical-TT-odd on an open hard momentum set.}
}
\]

Status: `REFUTED` under the stated one-pair finite-jet assumptions.

---

## 5. Why the connection does not evade the no-go

A readout may depend on the torsionless spatial connection

\[
\Gamma(E)
\]

or on the extrinsic-curvature variable `K`.

On the tested subspace

\[
\delta K=0,
\]

while

\[
\delta\Gamma(E)
\]

is a finite first-derivative operator on `delta E`.

Thus any finite-jet dependence on `(E,K,Gamma(E))` still linearizes to a polynomial symbol `Gamma(k)` and is covered by Section 4.

Status: `PROVED_HERE`.

A singular expression whose linearization effectively divides by curvature or by `k^2` is not regular at the flat point and lies outside the tested local class.

Status: `PROVED_HERE` scope condition.

Therefore simply moving from metric variables to first-order Cartan/Holst variables does **not** by itself remove the projector obstruction.

---

## 6. The required reflection is explicitly pseudodifferential

Let the reference gauge anchor and gauge condition be

\[
R,
\qquad
\chi,
\]

with regular FP operator

\[
\boxed{\mathcal M=D\chi\,R.}
\]

Define

\[
Q=\mathcal M^{-1}D\chi,
\qquad
H=I-RQ.
\]

Then

\[
HR=0.
\]

Status: previous `PROVED_HERE`.

The unique elementary reflection which is `+1` on the gauge image and `-1` on the chosen horizontal subspace is

\[
\boxed{
\Gamma_{ref}=I-2H=-I+2R\mathcal M^{-1}D\chi.
}
\]

Status: `PROVED_HERE` algebraically.

Indeed

\[
\Gamma_{ref}R=R,
\]

and for `Hh=h`,

\[
\Gamma_{ref}h=-h.
\]

Status: `PROVED_HERE`.

The inverse `mathcal M^{-1}` is precisely the nonlocal ingredient forced by the gauge/physical split.  In the flat spatial sectors it contains the familiar inverse Laplacian/Riesz projectors.

Status: previous `PROVED_HERE` / current identification.

Thus the finite-jet no-go is not mysterious: it is the statement that a differential polynomial cannot replace the required elliptic projector on an open momentum set.

---

## 7. Local differential localization of the reflection

Introduce an auxiliary gauge-descriptor field `y` and impose the **local differential equation**

\[
\boxed{
\mathcal M y=D\chi\,h.
}
\]

Do not solve it yet.

Define the local horizontal combination

\[
\boxed{h_H=h-Ry}
\]

and the local reflected field

\[
\boxed{
h_-:=h-2h_H=-h+2Ry.
}
\]

Status: definitions.

When `mathcal M` is inverted with the fixed boundary prescription,

\[
y=Qh,
\]

so

\[
\boxed{h_-=\Gamma_{ref}h.}
\]

Status: `PROVED_HERE`.

Before eliminating `y`, however, the system contains only the local differential operators `R,Dchi,mathcal M`.

Status: `PROVED_HERE`.

---

## 8. Exact linear gauge covariance of the localized system

Under a parent gauge transformation

\[
\boxed{h\mapsto h+R\epsilon,}
\]

define

\[
\boxed{y\mapsto y+\epsilon.}
\]

Then

\[
\begin{aligned}
\mathcal M(y+\epsilon)-D\chi(h+R\epsilon)
&=\mathcal My+\mathcal M\epsilon-D\chi h-D\chi R\epsilon\\
&=\mathcal My-D\chi h.
\end{aligned}
\]

Status: `PROVED_HERE`.

Furthermore

\[
\begin{aligned}
h_-'
&=-(h+R\epsilon)+2R(y+\epsilon)\\
&=h_-+R\epsilon.
\end{aligned}
\]

Therefore

\[
\boxed{
\texttt{PROVED_HERE: the localized Janus reflection transforms under the same parent gauge tangent as the plus readout.}
}
\]

This is the linear auxiliary/dressing realization of the project's gauge-even / physical-odd requirement.

---

## 9. General elliptic localization theorem for the nonlinear common readout

The same mechanism is not limited to the first projector.

Let an auxiliary readout coefficient `c[z]` be determined by a local spatial elliptic system

\[
\boxed{
\mathcal L[z]c=\mathcal S[z]
}
\]

with fixed boundary/zero-mode prescription and invertible `mathcal L` on the declared patch.

The reduced action has the schematic form

\[
\boxed{
S_{red}[z,\psi]
=S_0[z]+S_m[\mathcal F(z,c[z]),\psi].
}
\]

Status: setup matching the current common/FP reconstruction class.

Introduce independent fields `(c,lambda)` and the local action

\[
\boxed{
S_{loc}
=S_0[z]
+S_m[\mathcal F(z,c),\psi]
+\langle\lambda,\mathcal L[z]c-\mathcal S[z]\rangle.
}
\]

Status: candidate localization action.

Varying `lambda` gives

\[
\boxed{\mathcal Lc=\mathcal S.}
\]

Varying `c` gives

\[
\boxed{
\mathcal L^\dagger\lambda
=-\frac{\delta S_m}{\delta c}
}
\]

when `mathcal L` is independent of `c`; the regular implicit-function version is analogous if weak `c` dependence is retained.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\lambda
=-(\mathcal L^\dagger)^{-1}\frac{\delta S_m}{\delta c}.
}
\]

Status: `PROVED_HERE` on the invertible patch.

Now differentiate the defining equation:

\[
\mathcal L\,\delta c
=\delta\mathcal S-(\delta\mathcal L)c,
\]

so

\[
\boxed{
\delta c
=\mathcal L^{-1}[\delta\mathcal S-(\delta\mathcal L)c].
}
\]

The reduced chain-rule matter variation is

\[
\left\langle\frac{\delta S_m}{\delta c},\delta c\right\rangle
=\left\langle(\mathcal L^\dagger)^{-1}\frac{\delta S_m}{\delta c},
\delta\mathcal S-(\delta\mathcal L)c\right\rangle.
\]

Using the `lambda` equation, this equals

\[
\boxed{
\langle\lambda,(\delta\mathcal L)c-\delta\mathcal S\rangle,
}
\]

which is exactly the `z` variation of the local multiplier term on the auxiliary equations.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: eliminating }(c,\lambda)\texttt{ reproduces the exact reduced nonlocal chain-rule variation.}
}
\]

This is important for Born--Janus because the cross-source is not guessed after localization; it is the ordinary Euler--Lagrange chain rule of the local auxiliary system.

---

## 10. Auxiliary degree-of-freedom count

Assume `mathcal L` contains spatial derivatives only and no time derivative of `c` or `lambda`.

Then the auxiliary canonical momenta satisfy the primary constraints

\[
p_c\approx0,
\qquad
p_\lambda\approx0.
\]

Preservation gives

\[
\Theta_\lambda:=\mathcal Lc-\mathcal S\approx0,
\]

and

\[
\Theta_c:=\mathcal L^\dagger\lambda+J_c\approx0,
\qquad
J_c:=\frac{\delta H_m}{\delta c}.
\]

Status: `PROVED_HERE` in the regular Hamiltonian localization block.

The principal off-diagonal brackets contain

\[
\{p_c,\Theta_\lambda\}\sim\mathcal L,
\qquad
\{p_\lambda,\Theta_c\}\sim\mathcal L^\dagger.
\]

Since `mathcal L` is invertible on the declared domain, the full auxiliary constraint matrix is regular modulo the already-declared gauge/boundary blocks.

Status: `PROVED_HERE`.

Thus the auxiliary fields are fixed by constraints rather than by freely specifiable initial data.  Eliminating them returns exactly the original reduced system.

\[
\boxed{
\texttt{PROVED_HERE: the elliptic localization introduces zero independent propagating auxiliary DOF on the regular branch.}
}
\]

In particular it does not introduce a second TT canonical pair.

---

## 11. Application to the current `Psi^0` common sector

The current second-order common readout has the generic structure

\[
\boxed{
c=\mathcal L^{-1}\mathcal S_2[h,h;T_+,T_-]}
\]

with `mathcal L` a scalar/vector FP/constraint operator of order two and `mathcal S_2` of order two in the hard spatial variables.

Status: previous `PROVED_HERE` on the reference-leaf/nonparallel mixed benchmarks.

Therefore

\[
c\in\Psi^0.
\]

Status: previous `PROVED_HERE`.

Sections 9--10 show that every such inverse can be represented instead by a spatially local second-order auxiliary equation plus multiplier.

Hence

\[
\boxed{
\texttt{REFUTED: the observed }\Psi^0\texttt{ spatial nonlocality by itself proves that the fundamental parent action must be nonlocal.}
}
\]

The nonlocality may be entirely an artifact of eliminating constrained/gauge auxiliary variables, exactly as happens when solving ordinary elliptic constraints.

Status: `PROVED_HERE` as the localization consequence.

---

## 12. Dirac reduction preserves the already-proved local HDA PASS

Let `theta_A=0` denote the regular second-class auxiliary localization constraints and let `{.,.}_D` be their Dirac bracket.

On the reduced surface, every localized functional equals its original pseudodifferential reduced functional.

By the standard Dirac/symplectic reduction theorem,

\[
\boxed{
\{F_{loc},G_{loc}\}_D\big|_{\theta=0}
=\{F_{red},G_{red}\}_{red}.
}
\]

Status: `KNOWN_THEOREM` applied here.

Since the current reference-leaf constraints satisfy

\[
\boxed{\mathcal O_2^{ref}=0}
\]

through the tested order on the regular nonzero-mode patch, their localized representatives satisfy the same reduced HDA through that order under the induced Dirac bracket.

Status: `PROVED_HERE` conditional on the scope of the existing `O_2^{ref}` PASS.

Therefore localization does not reopen the already-closed second-order anomaly.

---

## 13. Nonlinear dressing interpretation of the reference-leaf extension

The linear auxiliary `y` has a direct nonlinear geometric meaning.

Write locally

\[
z=G(y)\cdot s,
\qquad
\chi(s)=0.
\]

Equivalently

\[
\boxed{
s=G(-y)\cdot z,}
\]

and determine `y` from

\[
\boxed{
\chi(G(-y)\cdot z)=0.
}
\]

Status: previous reference-leaf construction / current dressing interpretation.

At first order this equation is exactly

\[
\mathcal My=D\chi\,\delta z.
\]

Status: `PROVED_HERE`.

Under a parent gauge transformation `g`, let the dressing variable transform by group composition so that

\[
G(y')=gG(y).
\]

Then

\[
G(-y')\,gz=G(-y)z=s.
\]

Thus the dressed slice representative is gauge invariant while the reconstructed sheet readout

\[
\boxed{
F_-(z)=G(y)\cdot F_S(j s)
}
\]

transforms equivariantly under the **same** parent gauge group.

Status: `PROVED_HERE` as local group geometry wherever the decomposition exists.

Expanding the finite gauge action through any fixed perturbative order gives a finite number of Lie derivatives and therefore a finite-jet local expression in `(z,y)` at that order.

Status: `PROVED_HERE` perturbatively.

This supplies the natural interpretation of the auxiliary field: it is a **dressing/embedding gauge coordinate**, not a second graviton.

---

## 14. Why manifest 4D covariance still needs one more structure

A spatial elliptic operator requires a spatial projector.  In four-dimensional notation this is built from a unit timelike normal,

\[
\boxed{h^{\mu\nu}=g^{\mu\nu}+n^\mu n^\nu.}
\]

Could `n^mu` be constructed locally and naturally from only the regular coframe/connection at Minkowski space?

At the Minkowski background all curvature/torsion jets used by a regular natural construction vanish.  Any candidate local vector therefore reduces to a Lorentz-natural vector built from the Minkowski metric/coframe alone.

But the Lorentz stabilizer of the Minkowski metric has no nonzero invariant vector.

Hence

\[
\boxed{
n^\mu=0
}
\]

is the only Lorentz-natural vector at the background, contradicting the requirement that `n` be unit timelike.

Status: `PROVED_HERE` by Lorentz isotropy at the flat point.

Therefore

\[
\boxed{
\texttt{REFUTED: a manifestly Lorentz-covariant spatial elliptic localization can select its timelike normal locally from }(e,\omega)\texttt{ alone on the flat common background.}
}
\]

Using a fixed tetrad time leg without a compensating field would merely hide a Lorentz breaking in time gauge.

Status: `PROVED_HERE` scope statement.

---

## 15. Minimal surviving covariantization options

The previous section does **not** require a new propagating clock or aether.

The remaining possibilities are:

1. **canonical embedding-normal route:** use the ordinary hypersurface normal/lapse-shift as gauge/embedding data of the one parent HDA.  The parent can be local canonically even though the reduced gauge-fixed readout is spatially nonlocal;
2. **zero-DOF dressing route:** introduce a Lorentz/Diff-covariant auxiliary normal/embedding/dressing variable whose equations are constraints and which carries no independent Cauchy data;
3. accept a fundamentally nonlocal parent interaction;
4. introduce a genuine dynamical preferred-foliation field, which changes the physical theory and must undergo a new DOF/stability audit.

Status: `PROVED_HERE` as exhaustion relative to the finite-jet no-go plus elliptic localization theorem.

Within the current Born--Janus discipline, options 1--2 are the minimal survivors.  Option 3 is not forced, and option 4 is disfavored unless 1--2 fail.

---

## 16. Sharpened P0

The old P0 could be phrased too vaguely as "find a local Cartan/Holst parent for the pseudodifferential readout".

The precise question is now:

\[
\boxed{
\begin{array}{c}
\text{Can the reference-leaf elliptic dressing be represented by a local}\
\text{Diff/Lorentz-covariant auxiliary embedding sector with zero physical DOF,}\
\text{whose Dirac reduction reproduces the one-pair Cayley/inverse-frame readouts?}
\end{array}
}
\]

Status: `OPEN`.

A negative answer would be a genuine localization/covariantization no-go and would identify the minimal assumption that must change.

A positive answer would mean that the current spatial nonlocality is only reduced/gauge nonlocality and would produce the first explicit local parent architecture compatible with all tests passed so far.

---

## 17. Status ledger for this pass

- `REFUTED`: regular finite-jet direct one-pair Cartan/Holst readout can be simultaneously gauge-even and physical-TT-odd on an open hard momentum set.
- `PROVED_HERE`: the required linear reflection is `Gamma_ref=I-2H=-I+2R M^{-1}Dchi`.
- `PROVED_HERE`: introducing `y` with local equation `M y=Dchi h` localizes the reflection and gives exact linear gauge covariance under `h->h+R epsilon`, `y->y+epsilon`.
- `PROVED_HERE`: a local multiplier action for any regular elliptic readout equation reproduces the exact reduced chain-rule source after eliminating the auxiliaries.
- `PROVED_HERE`: the regular spatial elliptic auxiliary sector carries zero independent propagating DOF and no second TT pair.
- `REFUTED`: the current `Psi^0` reduced readout alone proves fundamental action nonlocality.
- `PROVED_HERE`: Dirac reduction of the localized auxiliary system inherits the already-established second-order HDA PASS.
- `PROVED_HERE`: no regular local Lorentz-natural timelike unit vector can be constructed from the Minkowski coframe/connection alone.
- `REFUTED`: manifestly Lorentz-covariant spatial elliptic localization can select a preferred normal from `(e,omega)` alone on the flat common background.
- `CONJECTURE`: the reference-leaf auxiliary can be promoted to a fully local Diff/Lorentz dressing/embedding sector at all orders.
- `OPEN`: explicit zero-DOF covariant dressing/embedding parent, global zero/boundary modes, all-orders HDA, strong-field and QFT tests.
