# Covariant de Donder reflection and causal-variational dichotomy

**Date:** 2026-09-06

## Purpose

The spatial York/de Donder construction already showed that a local elliptic constrained parent can reduce to the nonlocal reflection

\[
\Gamma=2KQ-I
\]

without a second propagating graviton.  This pass asks whether the same idea can be made manifestly spacetime-covariant with a 4D de Donder splitting, and what price is paid.

The answer is sharp:

1. at the linearized covariant level the same reflection exists and is fully Diff-compatible;
2. the corresponding gauge-splitting operator is hyperbolic rather than elliptic;
3. a unique readout therefore requires a Green/boundary prescription or extra auxiliary initial data;
4. if a retarded Green operator is inserted into an ordinary single-copy action, the adjoint chain-rule source is advanced, so causal readout and ordinary variational backreaction do not coexist in the naive retarded construction.

This makes the canonical elliptic route substantially more attractive.

---

## 1. Covariant gauge generator and de Donder operator

Let `gbar` be a Lorentzian background and let `h_{mu nu}` be a metric perturbation.  Define

\[
(K\xi)_{\mu\nu}:=2\bar\nabla_{(\mu}\xi_{\nu)}
=\mathcal L_\xi\bar g_{\mu\nu}
\]

and the de Donder operator

\[
(Lh)_\mu
:=\bar\nabla^\nu h_{\mu\nu}
-\frac12\bar\nabla_\mu h,
\qquad
h:=\bar g^{\mu\nu}h_{\mu\nu}.
\]

Then, up to the declared curvature-sign convention,

\[
\boxed{
(LK\xi)_\mu
=\bar\square\xi_\mu
+\bar R_\mu{}^\nu\xi_\nu.
}
\]

Define the vector wave/Faddeev-Popov operator

\[
\boxed{
\mathcal M:=LK=\bar\square I+\operatorname{Ric}.
}
\]

Status: `KNOWN_THEOREM`.

On Minkowski this reduces to

\[
\mathcal M=\square I.
\]

For Lorentzian `gbar`, `M` is normally hyperbolic under the standard regularity assumptions.

---

## 2. Covariant reflection with a chosen Green operator

Choose a right inverse/Green operator `G` for `M` on a declared function space and boundary prescription:

\[
\mathcal M G=I.
\]

Define

\[
Q:=GL,
\qquad
P_V:=KQ,
\qquad
\boxed{\Gamma:=2P_V-I}.
\]

If `G M=I` also holds on the allowed gauge-parameter domain, then

\[
QK=I.
\]

Therefore

\[
\boxed{
\Gamma K\xi=K\xi,
}
\]

while for de Donder-horizontal perturbations

\[
Lh=0
\]

one has

\[
\boxed{
\Gamma h=-h.
}
\]

Moreover

\[
\Gamma^2=I.
\]

Status: `PROVED_HERE` conditional on the declared two-sided inverse domain; the abstract algebra is already Lean kernel-checked in `BornJanus/GaugeConnectionReflection.lean`.

Thus the desired Janus tangent grading is available in a manifestly 4D covariant linear language:

\[
\boxed{
\text{pure Diff tangent: }+1,
\qquad
\text{de Donder-horizontal physical tangent: }-1.
}
\]

---

## 3. Explicit local differential parent equations

Introduce an auxiliary symmetric tensor `c_{mu nu}` and vector `X_mu`.  Impose the local covariant equations

\[
\boxed{
\chi_{\mu\nu}:=c_{\mu\nu}+h_{\mu\nu}-2(KX)_{\mu\nu}=0,
}
\]

and

\[
\boxed{
\psi_\mu:=L_\mu(c-h)=0.
}
\]

The first gives

\[
c=2KX-h.
\]

Substitution into the second gives

\[
0=L(c-h)=2(LKX-Lh),
\]

hence

\[
\boxed{
\mathcal M X=Lh.
}
\]

With a chosen inverse `G`,

\[
X=GLh=Qh
\]

and therefore

\[
\boxed{
c=(2KQ-I)h=\Gamma h.
}
\]

Status: `PROVED_HERE`.

The equations are local and finite differential order before solving for `X`.

---

## 4. One diagonal linearized spacetime Diff

Assign

\[
\delta_\xi h=K\xi,
\qquad
\delta_\xi c=K\xi,
\qquad
\delta_\xi X=\xi.
\]

Then

\[
\delta_\xi\chi
=K\xi+K\xi-2K\xi=0,
\]

and

\[
\delta_\xi\psi
=L(K\xi-K\xi)=0.
\]

Therefore the local differential system is invariant under one diagonal linearized Diff.

Status: `PROVED_HERE`.

This is the spacetime-covariant analogue of the previous spatial auxiliary reflection.

---

## 5. Hyperbolic ambiguity: the local equations do not select a unique readout

Because `M` is hyperbolic, the equation

\[
\mathcal M X=Lh
\]

has the general solution

\[
\boxed{
X=G Lh+X_{hom},
\qquad
\mathcal M X_{hom}=0.
}
\]

Consequently

\[
\boxed{
c=\Gamma_G h+2KX_{hom}.
}
\]

Status: `PROVED_HERE`.

Thus the local covariant PDE system by itself does **not** define a unique map

\[
h\mapsto c.
\]

To turn it into a deterministic readout one must provide at least one of:

- a Green prescription (`retarded`, `advanced`, symmetric, etc.);
- Cauchy/boundary data for `X`;
- an additional constraint/gauge mechanism proving that the homogeneous sector carries no independent physical information.

Therefore the statement

\[
\boxed{
\text{“manifestly covariant local de Donder auxiliary automatically gives a unique zero-data composite readout”}
}
\]

is `REFUTED`.

This is deliberately weaker than claiming that every homogeneous `X_hom` is a new physical graviton.  Some or all of that sector could still be gauge in a more complete constrained parent; that requires a genuine Dirac count and is `OPEN`.

---

## 6. Green ambiguity disappears from the conserved linear source sign, but not from the relative readout

Let `T` be a conserved linear source covector, so that

\[
T\circ K=0.
\]

Then changing the Green solution by `X_hom` changes the minus perturbation by

\[
\delta c=2KX_{hom},
\]

and therefore

\[
T(\delta c)=2T(KX_{hom})=0.
\]

Hence the linear source-sign theorem

\[
T\circ\Gamma=-T
\]

is insensitive to the homogeneous ambiguity.

Status: `PROVED_HERE`.

However the **relative metric readout** is not uniquely fixed for a fixed plus representative `h`: two choices differ by a pure-Diff tensor in the minus metric only.  Since the parent gauge transformation is diagonal, this relative ambiguity still has to be fixed if one wants definite cross-sheet geodesics/observables.

Status: `PROVED_HERE` as a predictivity distinction.

---

## 7. Retarded versus advanced adjoint

Assume now that `M` is formally self-adjoint with respect to the chosen covariant pairing and that retarded/advanced Green operators exist.  Standard Green-operator duality gives

\[
\boxed{
G_{ret}^\dagger=G_{adv}.
}
\]

Status: `KNOWN_THEOREM`.

Take the retarded covariant splitting

\[
Q_{ret}=G_{ret}L,
\qquad
\Gamma_{ret}=2KQ_{ret}-I.
\]

Suppose the minus matter action is written as an ordinary single-copy functional

\[
S_m^-[g_-[g],\psi_-],
\]

with the retarded readout in its linearization.  Its variation with respect to the parent perturbation is

\[
\delta S_m^-
=\langle T_-,\Gamma_{ret}\delta h\rangle
=\langle \Gamma_{ret}^\dagger T_-,\delta h\rangle.
\]

But

\[
\Gamma_{ret}^\dagger
=2L^\dagger G_{adv}K^\dagger-I
\]

with the operator order dictated by adjunction.

Therefore the parent backreaction generated by a retarded readout contains the **advanced adjoint Green operator**.

Status: `PROVED_HERE` from the chain rule plus `G_ret^dagger=G_adv`.

In kernel notation the reason is elementary.  If

\[
F(x)=\int d^4y\,G_{ret}(x,y)J(y),
\]

then

\[
\frac{\delta}{\delta J(y)}\int d^4x\,T(x)F(x)
=\int d^4x\,T(x)G_{ret}(x,y),
\]

which is the advanced adjoint action on `T` when the wave operator is self-adjoint.

---

## 8. Causal-readout / ordinary-action tension

The previous result gives a precise trilemma for the naive covariant projector completion.

### Option A — retarded `G`

The readout `g_-(x)` depends only on parent history in the causal past, but an ordinary variational parent equation obtains an advanced adjoint source.

Therefore

\[
\boxed{
\texttt{REFUTED: naive retarded nonlocal readout + ordinary single-copy action automatically yields retarded parent backreaction.}
}
\]

### Option B — formally self-adjoint/symmetric Green kernel

Choosing a symmetric inverse avoids the retarded/advanced adjoint mismatch but makes the readout depend on both past and future boundary data.

This is variationally cleaner but temporally nonlocal/acausal as a Cauchy evolution rule.

### Option C — local auxiliary hyperbolic fields

Keep `X` local and dynamical/constrained rather than eliminating it by a Green operator.  Then locality can be maintained, but the homogeneous sector must be removed or classified by an explicit Hamiltonian/Dirac analysis.

It is not currently proved whether this can be done with no new physical pair.

Status: `OPEN`.

### Option D — in-in / doubled causal variational formalism

Schwinger-Keldysh / closed-time-path methods can generate causal effective equations from a variational construction, but they enlarge the formalism and are not the ordinary single-copy classical action currently sought.

Status: `KNOWN_THEOREM` context; not pursued at P0.

---

## 9. Why the canonical elliptic route avoids this particular problem

In the spatial/CMC construction the inverse operator used to define the gauge connection is elliptic on each Cauchy slice, e.g.

\[
\Delta^{-1}
\]

or a CMC lapse/spatial-harmonic Faddeev-Popov inverse.

With fixed spatial boundary conditions, this creates spatial nonlocality but does **not** require future Cauchy data.  The inverse is instantaneous on the slice.

Therefore the canonical route can in principle have

\[
\boxed{
\text{one local constrained parent}
+\text{elliptic second-class reduction}
+\text{spatially nonlocal reduced readout}
}
\]

without the retarded/advanced variational problem above.

Status: `PROVED_HERE` as a structural comparison; full scalar closure remains open.

This provides a concrete reason to prefer the ADM/Cartan elliptic route over a manifestly covariant hyperbolic projector as the next research target.

---

## 10. Relation to the previous HDA result

The previous derivation identified the minus descriptor pull-over as the decomposition of the same spacetime vector with respect to the two metric normals:

\[
\Phi_{(a,b)}(N,V)
=\left(a^{-1}N,V-a^{-1}Nb\right).
\]

The covariant de Donder construction confirms that, at the tangent level, there is no contradiction between

\[
Dg_-|_{gauge}=+Dg_+
\]

and

\[
Dg_-|_{physical}=-Dg_+.
\]

The remaining difficulty is not linear Diff equivariance.  It is selecting a **predictive, causal, zero-extra-DOF nonlinear connection/readout** compatible with the scalar constraint.

This narrows the P0 problem further.

---

## 11. Updated falsification tree

The simplest covariant de Donder localization now branches as follows:

\[
\boxed{
\begin{array}{c}
\text{covariant local PDE reflection}\\
\downarrow\\
\mathcal M X=Lh\\
\end{array}
}
\]

with:

1. eliminate `X` by retarded `G`  -> causal readout but advanced adjoint in ordinary action;
2. eliminate `X` by symmetric `G` -> variational but time-nonlocal readout;
3. retain local `X` -> homogeneous sector requires full constraint/DOF proof;
4. use canonical elliptic gauge connection -> loses manifest spacetime locality after reduction but avoids temporal Green ambiguity.

The project should therefore prioritize branch 4 before reopening branch 3.

---

## Claim-status summary

- `KNOWN_THEOREM`: de Donder Faddeev-Popov operator is `M=box I + Ric` up to curvature-sign convention.
- `PROVED_HERE`: `Q=G L`, `Gamma=2KQ-I` is gauge-even and de-Donder-horizontal-odd when the chosen inverse satisfies `QK=I`.
- `PROVED_HERE`: local covariant equations `c+h-2KX=0`, `L(c-h)=0` reduce to `M X=Lh` and then to `c=Gamma h` after a Green prescription.
- `PROVED_HERE`: these local equations possess one diagonal linearized Diff with `delta X=xi`.
- `PROVED_HERE`: hyperbolicity leaves homogeneous `X_hom` data, so the local PDE system alone does not define a unique readout.
- `REFUTED`: manifestly covariant local de Donder auxiliary automatically defines a unique zero-data composite map.
- `PROVED_HERE`: conserved-source sign is insensitive to the homogeneous pure-gauge ambiguity at linear level.
- `KNOWN_THEOREM`: for formally self-adjoint normally hyperbolic `M`, `G_ret^dagger=G_adv`.
- `PROVED_HERE`: chain-rule variation of a retarded nonlocal readout in an ordinary single-copy action uses the advanced adjoint Green operator in the parent source.
- `REFUTED`: naive retarded readout + ordinary single-copy action automatically gives retarded parent backreaction.
- `PROVED_HERE`: an elliptic same-slice inverse avoids this specific future-data/advanced-adjoint issue while retaining spatial nonlocality after reduction.
- `CONJECTURE`: a CMC + spatial-harmonic elliptic parent gauge connection can complete the nonlinear scalar/HDA sector with no extra gravitational pair.
