# Relative cosmological phase as a homogeneous soldering coordinate — what is and is not an extra degree of freedom

**Date:** 2026-09-11

## Executive result

The preceding smooth mixed-fluid pass showed that an autonomous two-endpoint homogeneous description carries a constant relative quadrature phase

\[
\Delta=\Theta_-(b)-\Theta_+(a).
\]

That fact looked like a possible one-parent predictivity problem.  This pass sharpens the diagnosis.

For the exactly solved radiation benchmark

\[
a^2=\tau^2+K,
\qquad
b^2=(\tau+\delta)^2-K,
\]

the relative phase is not an independent invisible quantity once the two physical endpoint readouts are known:

\[
\boxed{
\delta=\sqrt{b^2+K}-\sqrt{a^2-K}
}
\]

on the chosen expanding branches.

In the homogeneous inverse-coframe language define

\[
\boxed{
k:=a^{-1}-b^{-1}.}
\]

Whenever `a^{-1}-k` is nonzero,

\[
\boxed{
b=\frac1{a^{-1}-k}.}
\]

Consequently

\[
\boxed{
\delta
=
\sqrt{\frac1{(a^{-1}-k)^2}+K}
-
\sqrt{a^2-K}.
}
\]

Thus the radiation phase modulus is exactly encoded by the homogeneous inverse-coframe soldering separation once the plus endpoint and charge parameter are fixed.

This yields an important scope correction:

\[
\boxed{
\texttt{REFUTED as an automatic DOF inference: a free homogeneous phase parameter in the endpoint solution necessarily represents a second gravitational canonical degree of freedom.}
}
\]

It represents a second gravitational datum **only if** the soldering coordinate `k` can be varied independently while the one-parent canonical state `z` is held fixed.

The real P0-E problem is therefore not to abolish `delta` algebraically.  It is to construct or refute a single-valued graph

\[
\boxed{k=\kappa[z;M,R]}
\]

(or its full tensorial coframe analogue) with no new canonical pair.  If such a graph exists, then `delta` is automatically derived from `z`; if not, endpoint predictivity fails.

This connects the cosmological source-law problem directly back to the existing dynamic-soldering Hessian underdetermination: HDA and inverse-soldering do not select `kappa`, but they also do not require `kappa` to be dynamical.  A physical anchor/selector is still needed.

---

## Iteration 1 — Radiation branch data

Take the normalized expanding radiation solution

\[
a^2=\tau^2+K,
\qquad
b^2=(\tau+\delta)^2-K.
\]

**Status:** previous `PROVED_HERE` for the normalized radiation benchmark.

---

## Iteration 2 — Plus branch clock reconstruction

On the expanding branch with `tau>=0`,

\[
\boxed{\tau=\sqrt{a^2-K}.}
\]

**Status:** `PROVED_HERE` conditional on the branch choice and nonnegative radicand.

---

## Iteration 3 — Minus branch clock reconstruction

Likewise, on the chosen branch,

\[
\boxed{\tau+\delta=\sqrt{b^2+K}.}
\]

**Status:** `PROVED_HERE` conditional on the branch choice.

---

## Iteration 4 — Relative phase is an endpoint observable

Subtracting gives

\[
\boxed{
\delta=\sqrt{b^2+K}-\sqrt{a^2-K}.
}
\]

**Status:** `PROVED_HERE`.

Thus `delta` is recoverable from the simultaneous endpoint values `(a,b)` plus the radiation charge parameter `K`.

---

## Iteration 5 — Introduce the homogeneous inverse-coframe separation

For isotropic coframes

\[
e_+=aI,
\qquad e_-=bI,
\]

the inverse-coframe projective soldering coordinate is

\[
\boxed{k=a^{-1}-b^{-1}.}
\]

**Status:** previous `PROVED_HERE` specialization of `mathcal K=e_+^{-1}-e_-^{-1}`.

---

## Iteration 6 — Reconstruct the minus endpoint from `a,k`

From

\[
b^{-1}=a^{-1}-k,
\]

one obtains

\[
\boxed{b=(a^{-1}-k)^{-1}}
\]

where the denominator is nonzero.

**Status:** `PROVED_HERE`.

---

## Iteration 7 — Phase as a soldering function

Insert Iteration 6 into Iteration 4:

\[
\boxed{
\delta(a,k;K)
=
\sqrt{(a^{-1}-k)^{-2}+K}
-
\sqrt{a^2-K}.
}
\]

**Status:** `PROVED_HERE` on the declared branch/domain.

---

## Iteration 8 — No hidden independent scalar after endpoints are specified

For fixed `(a,K)` on a regular branch, specifying `k` fixes `b`, and hence fixes `delta`.

**Status:** `PROVED_HERE`.

Therefore `delta` is not additional to the endpoint separation.

---

## Iteration 9 — Conversely, phase fixes the endpoint

For fixed `(a,K)` and branch, `tau=sqrt(a^2-K)` and

\[
b^2=(\tau+\delta)^2-K.
\]

With positive-scale branch `b>0`, `delta` fixes `b`, hence fixes `k`.

**Status:** `PROVED_HERE` under positivity/branch assumptions.

Thus `delta` and `k` are alternative homogeneous coordinates for the same endpoint freedom.

---

## Iteration 10 — DOF criterion

A coordinate parameter is a new gravitational physical degree of freedom only if it contributes independent Cauchy data / a new canonical pair after constraints and gauge reduction.

**Status:** `KNOWN_THEOREM` / standard Hamiltonian criterion.

---

## Iteration 11 — Phase alone does not prove a second graviton

The existence of `delta` as an integration parameter of a two-output homogeneous solution therefore does not by itself prove an additional gravitational canonical pair.

**Status:** `PROVED_HERE` as an application of Iterations 8–10.

---

## Iteration 12 — Strong no-go criterion

A genuine failure occurs if there exist

\[
z,\ M,R
\]

fixed and two admissible endpoint graphs with

\[
k_1\ne k_2
\]

(or equivalently `delta_1 != delta_2`) satisfying every declared source-target/compatibility constraint.

Then the physical readout is multivalued at fixed parent state.

**Status:** `PROVED_HERE` falsification criterion.

---

## Iteration 13 — Strong positive criterion

A successful one-parent endpoint completion is a single-valued constrained graph

\[
\boxed{k=\kappa[z;M,R]}
\]

with vanishing auxiliary symplectic pullback and no independent momentum conjugate to `k`.

**Status:** `CONJECTURE` target construction; the zero-DOF graph criterion itself is `PROVED_HERE` from prior Dirac analyses.

---

## Iteration 14 — Existing graph machinery is structurally sufficient

The project already has a general finite graph mechanism

\[
\lambda\,(k-\kappa[z])
\]

(or the differential-form analogue) whose regular second-class elimination sets the multiplier to zero and contributes no auxiliary symplectic form, provided no auxiliary kinetic term is introduced.

**Status:** previous `PROVED_HERE` structurally.

This shows that making `k` a derived graph variable does not itself force a new pair.

---

## Iteration 15 — But the graph function is not selected yet

Inverse-soldering, positivity, deck parity, local HDA and full-FP closure do not uniquely determine `kappa`.

**Status:** previous `PROVED_HERE` / `REFUTED` uniqueness claims.

Thus merely writing the graph does not solve predictivity.

---

## Iteration 16 — Relation to dynamic-soldering Hessian underdetermination

The previous dynamic-soldering audit found that the nonlinear Hessian has the form

\[
B=HG^{-1}H+S
\]

with a free compatible piece `S`.

The homogeneous freedom in `kappa` is the cosmological shadow of this broader nonlinear readout underdetermination.

**Status:** `CONJECTURE` identification at the full tensor level; the separate underdetermination statements are `PROVED_HERE`.

---

## Iteration 17 — Source law narrows but does not select the endpoint graph

The projective source-law benchmark strongly favors inverse-coframe normal interpolation because it uniquely realizes the audited dust/radiation stress Jacobian in the tested isotropic linear-stress class.

However that source law constrains the **normal extension between already chosen endpoints**, not the endpoint graph `e_-[z]` itself.

**Status:** `PROVED_HERE` scope distinction.

---

## Iteration 18 — HDA likewise does not select it

The full-FP `O_3` result shows that physical slice jets such as `f_3` remain homogeneous boundary data of the flat gauge connection.

Therefore local HDA cannot be reused as if it selected `kappa`.

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 19 — Candidate selectors remaining

The remaining admissible selector classes are:

- parent-metric/coframe geometric anchoring;
- directed Møller/Weyl data;
- a Born/JSG global condition;
- strong-field Kerr calibration shared with the cosmological graph;
- boundary/zero-mode matching.

**Status:** `CONJECTURE` candidate list.

---

## Iteration 20 — A useful homogeneous target equation

Instead of asking simply for `delta=0`, which is already incompatible with a common radiation point at `K>0`, ask for a covariant scalar condition

\[
\boxed{\Phi(z,k;M,R)=0}
\]

with

\[
\partial_k\Phi\ne0
\]

on the branch.  The implicit-function theorem then gives locally a unique `kappa[z;M,R]`.

**Status:** `KNOWN_THEOREM` + `CONJECTURE` application target.

---

## Iteration 21 — Why a Born-type condition is attractive

A Born/midpoint structure can naturally produce a scalar or endomorphism relation between the two induced coframes without introducing a new kinetic field.  If its homogeneous reduction has nonzero derivative in the `k` direction, it can act as the missing selector.

**Status:** `CONJECTURE`.

---

## Iteration 22 — What Lean can certify now

Lean can kernel-check the algebraic equivalence

\[
k=a^{-1}-b^{-1}
\Longleftrightarrow
b=(a^{-1}-k)^{-1}
\]

under nonzero denominators and the already-formalized radiation squared identities.

A full theorem involving square roots and branch inequalities is also formalizable but should be added only after the analytic domain is fixed precisely.

**Status:** formalization plan.

---

## Iteration 23 — No silent promotion

Nothing in this pass proves that Born geometry or JSG actually supplies the needed `Phi`.  That remains the central endpoint selection conjecture.

**Status:** `CONJECTURE`.

---

## Iteration 24 — Updated endpoint frontier

The endpoint problem is now reduced to a precise graph-selection question:

\[
\boxed{
\text{select a unique tensorial inverse-coframe separation }\mathcal K=\mathscr K[z]
}
\]

subject simultaneously to:

1. physical odd tangent / one-Diff-Lorentz equivariance;
2. projective normal source law;
3. no auxiliary kinetic pair;
4. anchored nonlinear observables (cosmology, Kerr/Weyl/Møller);
5. boundary/global consistency.

The homogeneous phase `delta` is then not an extra object; it is a derived coordinate of `mathcal K`.

---

# Ledger

## `PROVED_HERE`
- On the chosen radiation branch, `delta=sqrt(b^2+K)-sqrt(a^2-K)`.
- The homogeneous inverse-coframe separation `k=a^-1-b^-1` reconstructs `b` and therefore reconstructs `delta` at fixed `a,K`.
- A phase parameter in the two-output solution does not by itself imply a second gravitational canonical pair.
- The actual falsifier is multivalued endpoint readout at fixed one-parent state and matter charges.

## `KNOWN_THEOREM`
- Independent physical DOF are determined after Hamiltonian constraint/gauge reduction, not by counting solution labels before identifying their dependence.
- A regular scalar selector `Phi(z,k)=0` with nonzero `partial_k Phi` locally defines `k=kappa[z]` by the implicit-function theorem.

## `CONJECTURE`
- A Born/JSG/source-target geometric scalar or tensor equation supplies the required regular selector for the full inverse-coframe separation.
- The homogeneous phase freedom is the cosmological projection of the known nonlinear soldering/readout modulus.

## `REFUTED`
- The mere occurrence of the homogeneous relative phase `delta` proves the existence of a second gravitational canonical degree of freedom.
