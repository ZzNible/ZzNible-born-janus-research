# Born pairing / anchor reduction and zero-DOF auxiliary trilemma

**Date:** 2026-08-31

This pass tests the next surviving structural idea after the failure of pure-metric horizontal connections and pure-gauge embedding labels:

\[
\boxed{
\text{canonical Born/deck pairing}
+\text{two physical anchors}
+\text{no second propagating graviton}.
}
\]

The aim is to determine whether the Born pairing itself supplies genuinely new nonlinear selection content, or whether it reduces to the inverse-soldering variable already analyzed.

The main results are:

1. an abstract nondegenerate pairing between the two Born polarizations plus two physical anchors reduces exactly to a physical cross-soldering `kappa`, and the induced minus metric is
   \[
   g_-=\kappa^*g_+^{-1};
   \]
2. modulo internal frame rotations, the metric content of `kappa` is exactly the same as the second metric / positive symmetric geometric-mean soldering; arbitrary `kappa` therefore has no more metric selection content than arbitrary dynamic `s`;
3. if `kappa` is a freely varied nonpropagating auxiliary that enters the minus matter metric, its algebraic equation forces the minus stress to vanish unless additional auxiliary terms are introduced;
4. a regular gravity-only algebraic potential makes `kappa` matter-dependent for generic independent matter states;
5. a regular second-class graph constraint can keep `kappa` matter-independent with zero physical DOF, but after reduction it is exactly a composite readout `F_X[q]` again. The Born pairing has then supplied a representation, not a selection law.

Hence a **Born pairing by itself is not the missing completion principle**. To remain viable, it must come with a nontrivial gauge-invariant relational law for the anchors/polarization that is neither fixed, pure gauge, nor arbitrary auxiliary.

All statuses follow the project vocabulary.

---

## 1. Abstract Born polarization data

Let `L_+` and `L_-` be rank-`d` vector bundles paired by a nondegenerate bilinear form

\[
\eta:L_+\times L_-\to\mathbb R.
\]

Equivalently,

\[
\boxed{
\eta^\flat:L_-\to L_+^*
}
\]

is a vector-bundle isomorphism.

Let `h_+` be a positive metric on `L_+`. The block-diagonal Born/generalized-metric compatibility

\[
\mathcal H\eta^{-1}\mathcal H=\eta
\]

with

\[
\mathcal H=\operatorname{diag}(h_+,h_-)
\]

implies

\[
\boxed{
h_-=(\eta^\flat)^*h_+^{-1}.}
\]

**Status:** `PROVED_HERE` (same algebra as the project's inverse-soldering identity).

This statement is purely kinematic. It says that the metric on one polarization is dual to the metric on the other through the pairing. It does not yet say how either polarization is identified with a physical tangent bundle.

---

## 2. Physical anchors and exact cross-soldering reduction

Let

\[
\rho_+:L_+\to T\Sigma_+,
\qquad
\rho_-:L_-\to T\Sigma_-
\]

be invertible physical anchors/solderings.

The physical plus metric is

\[
\boxed{
g_+=(\rho_+^{-1})^*h_+.}
\]

Similarly,

\[
g_-=(\rho_-^{-1})^*h_-.
\]

Define the cross-bundle map

\[
\boxed{
\kappa
:=(\rho_+^{-1})^*\circ\eta^\flat\circ\rho_-^{-1}
:T\Sigma_-\to T^*\Sigma_+.
}
\]

Then

\[
\begin{aligned}
g_-
&=(\rho_-^{-1})^*(\eta^\flat)^*h_+^{-1}\\
&=\kappa^*(\rho_+^{-1})^{-*}h_+^{-1}\\
&=\kappa^*g_+^{-1}.
\end{aligned}
\]

Therefore

\[
\boxed{
g_-=\kappa^*g_+^{-1}.}
\]

**Status:** `PROVED_HERE`.

In a common local trivialization this is exactly

\[
\boxed{
g_-=\kappa^Tg_+^{-1}\kappa.}
\]

Thus the abstract Born pairing plus anchors is not a third type of metric relation: it is the coordinate-free origin of the inverse-soldering/cross-soldering formula already present in the project.

**Status:** `PROVED_HERE`.

---

## 3. Internal frame gauge and polar decomposition

Fix `g_+` and a positive `g_-`. Every invertible solution of

\[
g_-=\kappa^Tg_+^{-1}\kappa
\]

can be written as

\[
\boxed{
\kappa=g_+^{1/2}O\,g_-^{1/2},
\qquad O^TO=I,
}
\]

in orthonormalized local frames.

**Status:** `KNOWN_THEOREM` (polar decomposition) + `PROVED_HERE` application.

Equivalently, if the two tangent spaces are identified, there is a unique positive symmetric representative

\[
\boxed{
s=g_+\#g_-}
\]

satisfying

\[
\boxed{
g_-=s g_+^{-1}s.}
\]

All other `kappa` giving the same metric pair differ by an orthogonal/frame factor invisible to `g_-`.

**Status:** `PROVED_HERE`.

Therefore the **metric** information in the Born cross-anchor `kappa` is exactly the same information already contained in the second metric / positive soldering `s`; the extra orthogonal factor is frame data.

**Status:** `PROVED_HERE`.

Consequently,

\[
\boxed{
\text{arbitrary }\kappa
\Longleftrightarrow
\text{arbitrary second metric }g_-
+\text{frame choice}.
}
\]

An unrestricted dynamic Born pairing/anchor is therefore just as non-predictive as unrestricted dynamic soldering.

**Status:** `PROVED_HERE`.

---

## 4. Fixed structural pairing/anchors reduce to fixed inverse soldering

Suppose `eta`, `rho_+` and `rho_-` are fixed structural data, independent of the physical gravitational state.

Then `kappa` is fixed and

\[
g_-=\kappa^Tg_+^{-1}\kappa.
\]

At a common flat background `g_+=g_-=delta`, one has

\[
\kappa^T\kappa=I,
\]

so a constant frame rotation reduces locally to the representative

\[
\boxed{\kappa=I.}
\]

**Status:** `PROVED_HERE`.

For a conformal perturbation

\[
g_+=e^{2\phi}\delta,
\]

fixed orthogonal `kappa` gives

\[
g_-=e^{-2\phi}\delta.
\]

Therefore it has exactly the same curvature-potential defect as the fixed-soldering conformal benchmark already used in the project.

**Status:** `PROVED_HERE`.

Thus the structural fixed-anchor Born realization does not evade the existing fixed inverse-soldering normal-naturality no-go.

**Status:** `REFUTED` under the same fixed structural assumptions.

---

## 5. Free algebraic variation of the cross-soldering forces stress to vanish

Now treat `kappa` as a nonpropagating auxiliary variable with no time derivatives, and suppose the minus matter action is minimally coupled to

\[
g_-(q,\kappa)=\kappa^Tq^{-1}\kappa.
\]

For an arbitrary variation `delta kappa`,

\[
\boxed{
\delta g_-
=(\delta\kappa)^Tq^{-1}\kappa
+\kappa^Tq^{-1}\delta\kappa.
}
\]

**Status:** `PROVED_HERE`.

Because `q` and `kappa` are invertible, the linear map

\[
\delta\kappa\mapsto\delta g_-\in\operatorname{Sym}^2
\]

is surjective. For any symmetric `S`, one may take for example

\[
\boxed{
\delta\kappa
=\frac12 q\,\kappa^{-T}S.
}
\]

Then `delta g_-=S`.

**Status:** `PROVED_HERE`.

The matter variation is

\[
\delta_\kappa S_m^-
=\frac12\int\sqrt{|g_-|}\,T_-^{ij}\delta g^-_{ij}.
\]

If `kappa` is varied freely and there is no additional `kappa`-dependent term, the Euler-Lagrange equation must hold for every symmetric `delta g_-`; hence

\[
\boxed{T_-^{ij}=0.}
\]

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{
\text{freely varied nonpropagating Born cross-soldering with no auxiliary potential}
}
\]

is `REFUTED` for a sector intended to carry arbitrary independent matter.

---

## 6. Regular gravity-only algebraic potential makes the pairing matter-dependent

Add a gravity/structure-only algebraic term

\[
S_{aux}[q,\kappa]
\]

with no matter dependence and no `dot kappa`.

The `kappa` equation is schematically

\[
\boxed{
E_\kappa^{aux}[q,\kappa]
+(D_\kappa g_-)^\dagger\Pi_-=0,
}
\]

where `Pi_-` is the matter stress density.

Assume the auxiliary Hessian is regular so that the equation locally solves for `kappa` by the implicit-function theorem.

**Status:** theorem hypothesis + `KNOWN_THEOREM`.

Since `D_kappa g_-` is surjective onto metric variations, changing the independent minus matter stress changes the algebraic equation in a nontrivial direction. Generically,

\[
\boxed{
\kappa=\kappa[q,\Pi_-].
}
\]

**Status:** `PROVED_HERE` under regularity.

After eliminating `kappa`, the minus matter action is no longer minimal matter propagating in a metric determined independently of its own state. It becomes an effective self-interacting matter/gravity functional.

**Status:** `PROVED_HERE`.

This violates the current Born-Janus architecture assumption of two independent matter sectors following metrics reconstructed from the common gravitational/relational state rather than from their own instantaneous stress.

**Status:** `REFUTED` for the current architecture, under the regular-potential assumptions.

---

## 7. Canonical meaning of the regular algebraic case

Since `kappa` has no velocity, its canonical momentum satisfies primary constraints

\[
p_\kappa\approx0.
\]

The algebraic Euler-Lagrange equation gives secondary constraints

\[
E_\kappa\approx0.
\]

If the algebraic Hessian in the `kappa` directions is nonsingular, the pair `(p_kappa,E_kappa)` is second-class and removes all canonical `kappa` variables.

**Status:** `KNOWN_THEOREM` / standard Dirac-Bergmann analysis.

Thus “no propagating `kappa` DOF” is perfectly possible. But zero DOF alone does not solve the problem: the reduced solution is generically matter-dependent as in Section 6.

**Status:** `PROVED_HERE`.

---

## 8. Gravity-only graph constraint: the clean zero-DOF option

A clean way to keep the pairing matter-independent is to impose a regular graph constraint with multipliers,

\[
\boxed{
\chi:=\kappa-K[q,X]\approx0,
}
\]

where `X` denotes any allowed relational structure.

For example, at the Lagrangian level,

\[
S_{graph}=\int\Lambda:\bigl(\kappa-K[q,X]\bigr).
\]

Variation of `Lambda` fixes `kappa=K[q,X]`; variation of `kappa` determines `Lambda` and can absorb the matter stress contribution without making `kappa` matter-dependent.

**Status:** `PROVED_HERE`.

With a regular second-class implementation, the auxiliary pair carries no physical DOF.

**Status:** `KNOWN_THEOREM` / prior project reduction results.

But after reduction the physical metric is simply

\[
\boxed{
g_-=K[q,X]^Tq^{-1}K[q,X]
=:F_X[q].}
\]

**Status:** `PROVED_HERE`.

Therefore the graph-constrained Born pairing is **exactly equivalent to choosing the composite readout `F_X` directly**. The pairing variable has supplied a convenient first-order representation, not the missing selection principle.

**Status:** `PROVED_HERE`.

---

## 9. Consequences of the accumulated no-gos for `K[q,X]`

The graph law `K[q,X]` must now contain the real new content.

Several possibilities are already constrained:

### 9.1 `K` fixed/state-independent

Reduces to fixed inverse soldering / fixed cross-anchor.

\[
\boxed{\texttt{REFUTED}}
\]

under the existing generic normal-naturality benchmark.

### 9.2 `K[q]` pure metric, scale-free Euclidean around flat space

Reduces to the pure-metric configuration-only connection family ruled out by the exact quadratic Fourier certificate.

\[
\boxed{\texttt{REFUTED}}
\]

under those hypotheses.

### 9.3 `K[q,X]` with `X` only pure-gauge embedding labels

Unitary-gauge reduction returns the same pure-metric physical curvature class; pure gauge dressing cannot cancel a nonzero physical defect.

\[
\boxed{\texttt{REFUTED}}
\]

under the corresponding flat/scale-free hypotheses.

### 9.4 `K[q,X]` with genuine gauge-invariant relational `X`

Still open.

\[
\boxed{\texttt{CONJECTURE}}
\]

This is the first case in which the Born/deck structure would contain genuinely new selection data.

---

## 10. Born compatibility alone does not select the anchors

The algebraic Born identity

\[
\mathcal H\eta^{-1}\mathcal H=\eta
\]

fixes the metric on the dual polarization once `h_+` and the abstract pairing are given.

But the physical relation

\[
g_-=\kappa^*g_+^{-1}
\]

depends on the physical anchors through

\[
\kappa=(\rho_+^{-1})^*\eta^\flat\rho_-^{-1}.
\]

The Born identity by itself supplies no equation selecting `rho_-` relative to `rho_+`.

**Status:** `PROVED_HERE`.

Equivalently, Born compatibility is a **kinematic duality relation**, not yet a nonlinear Janus reconstruction law.

**Status:** `PROVED_HERE`.

This distinction is essential: calling the abstract `L_+`/`L_-` duality “the second metric prediction” would silently replace an unsolved anchor problem by notation.

---

## 11. Role of a Born symplectic form / polarization

A fuller Born structure may contain, in addition to `eta` and `H`, a compatible symplectic form `omega` or para-complex polarization `K_B=eta^{-1}omega`.

If this structure is fixed, it selects fixed polarizations/anchors and falls into the structural fixed case unless an additional state-dependent anchor law is supplied.

**Status:** `PROVED_HERE` as a structural reduction.

If `omega`/`K_B` is allowed to vary independently, its gauge-invariant components are additional configuration data. They must then be either:

- pure gauge;
- regular auxiliary and eliminated;
- or genuine extra physical/relational structure.

**Status:** `PROVED_HERE` as an exhaustive local classification of zero-velocity possibilities.

The first case cannot repair physical curvature by the pure-gauge dressing theorem. The second reduces to a graph/composite law or becomes matter-dependent. The third remains open but requires a fresh DOF/constraint analysis.

**Status:** accumulated `PROVED_HERE` / `CONJECTURE` split.

---

## 12. Main no-free-lunch theorem for the Born pairing

### Theorem

Within the current one-parent architecture, suppose a Born/deck pairing or relative anchor variable enters the minus physical metric but is required to introduce no propagating gravitational pair and the minus matter sector remains independent/minimally coupled to a metric reconstructed without dependence on its own stress.

Then locally one of the following must occur:

1. the pairing/anchor is fixed structural data, reducing to fixed inverse soldering;
2. it is pure gauge, in which case it cannot change a nonzero physical normal/HDA curvature class;
3. it is a regular unconstrained algebraic auxiliary, in which case its solution is generically matter-dependent (or, without an auxiliary potential, forces `T_-=0`);
4. it is removed by a gravity/relational graph constraint, in which case the reduced theory is exactly a composite readout `F_X[q]` and the real selection law is the graph `K[q,X]`;
5. it contains genuine gauge-invariant relational information not determined by the parent metric alone.

**Status:** `PROVED_HERE` under the stated regularity assumptions.

Cases 1--4 do not, by themselves, provide a new surviving completion principle. Case 5 is the remaining Born/deck route.

**Status:** `PROVED_HERE` / case-5 existence `CONJECTURE`.

---

## 13. New frontier: classify genuine invariant Born data

The question is no longer whether a Born pairing can *represent* two inverse/conjugate metric readouts. It can.

The sharp question is:

\[
\boxed{
\text{What gauge-invariant component of the Born/deck structure selects }K[q,X]
\text{ without becoming a new propagating gravitational field?}
}
\]

The next pass should classify the smallest candidates.

A useful first split is:

- **target/bundle tensor:** a fixed or constrained bilinear form on the abstract sheet/fiber bundle;
- **boundary charge datum:** Coulomb/ADM/Bondi information feeding the anchor law;
- **nonlocal spectral datum:** an elliptic/spectral structure defining a horizontal connection;
- **dynamical polarization auxiliary:** a variable para-complex/Born polarization removed by second-class constraints.

Each candidate must be tested against the already-established filters:

\[
D_PF_X=0,
\]

\[
P_{phys}\mathfrak E_N=0,
\]

\[
P_{phys}\widehat{\mathfrak F}_{N,M}=0,
\]

plus the canonical DOF count and two-matter independence.

**Status:** `CONJECTURE` as the next research frontier.
