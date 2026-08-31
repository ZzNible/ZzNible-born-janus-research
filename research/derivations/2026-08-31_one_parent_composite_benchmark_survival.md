# One-parent composite readout after dropping the second vacuum Einstein equation

**Date:** 2026-08-31

This pass tests the minimal hypothesis change left by the 2PM two-matter no-go sequence:

> Keep **one** Einstein/Holst parent and **two** physical metric readouts, but stop requiring the minus readout to satisfy a second independent vacuum Einstein equation for generic parent states.

This is a genuine departure from the published Janus field-equation structure. It must therefore never be labelled `SOURCE_JANUS`. The purpose of the pass is to ask whether the strongest exact Janus benchmarks can nevertheless survive as **special solution submanifolds** of a one-parent composite-readout theory.

The answer is mixed:

- exact Schwarzschild `M -> -M` survives kinematically and exactly;
- exact Kerr `(M,a)->(-M,-a)` survives kinematically and exactly;
- the generic mixed-stress obstruction disappears identically if the **bulk** minus metric readout is configuration-only;
- the published FLRW two-scale-factor dynamics is not automatically reproduced. A selected homogeneous trajectory can always be encoded locally by a phase-space readout, but this is non-predictive; a universal same-time positive configuration map between the displayed opposite-acceleration ODE families does not exist in the unrestricted second-order class.

The resulting candidate is therefore narrower and cleaner:

\[
\boxed{
\text{ONE Einstein/Holst parent}
+\text{TWO composite metric readouts}
+\text{exact Janus stationary benchmarks as solution subsets}
}
\]

while cosmology must be re-derived rather than imported unchanged from the published bimetric equations.

All statuses follow the project vocabulary.

---

## 1. Published Janus statement being relaxed

The published Janus program uses two physical metrics and writes two gravitational equations with opposite/crossed source structure. In vacuum the primary-source audit found the pair

\[
S_+(g_+)=0,
\qquad
S_-(g_-)=0.
\]

**Status:** `SOURCE_JANUS`.

The recent cosmological source also describes two FLRW scale factors evolving with a common reference time. In the matter era it writes schematically

\[
a^2 a''=-\kappa_+ E,
\qquad
\bar a^2\bar a''=+\kappa_- E,
\]

with a common conservation/compatibility relation; the radiative version replaces the left factors by `a` and `bar a` respectively.

**Status:** `SOURCE_JANUS`.

The completion class tested below deliberately weakens the first statement:

\[
\boxed{
G[g_+]=0\ \text{or parent Einstein/Holst equation is fundamental,}
\qquad
G[g_-]=0\ \text{is not imposed generically.}
}
\]

**Status:** `CONJECTURE` as a new completion hypothesis.

---

## 2. New one-parent action target

Take one gravitational canonical state

\[
z\in\mathcal P_G
\]

and one first-order Einstein/Holst gravitational action

\[
S_G[z].
\]

Let the matter sectors remain independent and minimally coupled to their own readouts:

\[
\boxed{
S_{1P}
=S_G[z]
+S_m^+[g_+[z],\psi_+]
+S_m^-[g_-[z],\psi_-].
}
\]

**Status:** `CONJECTURE` as the target completion.

The parent gravitational equation is the single chain-rule equation

\[
\boxed{
\frac{\delta S_G}{\delta z}
+(Dg_+)^\dagger\Pi_+
+(Dg_-)^\dagger\Pi_-
=0.
}
\]

**Status:** `PROVED_HERE` by functional variation.

No additional Euler-Lagrange equation `delta S/dg_-=0` exists because `g_-` is not an independent variable.

**Status:** `PROVED_HERE`.

At the common weak-field background, if the physical source-relevant Jacobians satisfy

\[
Dg_-=-Dg_+
\]

on the odd block, the source remains

\[
\boxed{T_+-T_-}
\]

with same-sign matter actions.

**Status:** prior `PROVED_HERE`; the present weakening does not alter the linear chain-rule mechanism.

---

## 3. Configuration-only bulk readout removes the mixed-stress Poisson obstruction

Work in local reduced canonical variables `(Q,P)` for the hard bulk and pure-gauge embedding variables separately.

Suppose the physical bulk metric readouts depend on the gravitational **configuration** but not on its physical conjugate momentum:

\[
\boxed{
q_+=\mathcal E_+[Q;X],
\qquad
q_-=\mathcal E_-[Q;X],
}
\]

where `X` denotes embedding/reference variables but not physical `P`.

**Status:** `CONJECTURE` as a candidate class.

For ordinary minimally coupled matter,

\[
H_\sigma=H_m[q_\sigma;\psi_\sigma,\pi_\sigma].
\]

Then in the gravitational physical bracket

\[
\frac{\delta H_\sigma}{\delta P}=0.
\]

Therefore

\[
\boxed{
\{H_+[N],H_-[M]\}_G=0
}
\]

identically.

**Status:** `PROVED_HERE`.

Likewise the gravity-induced self bracket of each matter Hamiltonian vanishes; its ordinary matter canonical bracket supplies the usual sector HDA term.

**Status:** `PROVED_HERE`.

Thus the `T_+T_-` anomaly proved in the momentum-dependent-common-readout class is absent:

\[
\boxed{
D_Pq_-=0
\quad\Longrightarrow\quad
\Pi_{+-}^{grav}=0.
}
\]

**Status:** `PROVED_HERE`.

This is the main reason dropping the second generic vacuum Einstein equation is structurally useful: the previous 2PM scalar condition no longer forces a `P^2` term into the minus physical metric readout.

---

## 4. What happens to the old configuration-only no-go

Earlier NG-026/NG-028 ruled out a **generic finite-local configuration-only** readout because the minus geometry was required to carry the common forced 2PM vacuum response, including pseudodifferential TT/momentum information.

**Status:** prior `REFUTED` for that stronger class.

The present class changes the hypothesis that generated the obstruction: the minus readout is no longer required to be a second generic vacuum Einstein solution.

Therefore NG-026 is **not reversed**. Its scope is narrower than the new class.

**Status:** `PROVED_HERE` as a logical scope statement.

A new obstacle remains: a nontrivial configuration-only map cannot be a local Diff-natural function of the metric alone with tangent `-I`.

**Status:** prior `PROVED_HERE` / NG-003.

Hence the candidate must still use relational/embedding/boundary structure:

\[
\boxed{
q_-=r_X[q_+]
}
\]

with `X` an embedding/soldering/reference datum carrying no new physical propagating pair.

**Status:** `CONJECTURE`.

---

## 5. Benchmark-submanifold lemma

Let `S` be a finite-dimensional invariant solution submanifold of the one-parent theory, parametrized by integration constants/charges `lambda`, and let

\[
g_+(\lambda)
\]

be the plus readout on `S`.

Suppose there is an involution of the parameter manifold

\[
\iota^2=1
\]

such that the desired benchmark partner is

\[
\boxed{
g_-(\lambda):=g_+(\iota\lambda).}
\]

Then the benchmark pair is reproduced with no independent minus Cauchy data.

**Status:** `PROVED_HERE` by construction.

If every `g_+(lambda)` and `g_+(iota lambda)` happens to be an exact GR vacuum solution inside that family, then both readouts satisfy the vacuum Einstein equation **on `S`**, even though only one equation is fundamental in the full theory.

**Status:** `PROVED_HERE`.

This distinction is crucial:

\[
\boxed{
G[g_-]=0\ \text{on a special benchmark family}
\not\Rightarrow
G[g_-]=0\ \text{as an independent field equation}.
}
\]

**Status:** `PROVED_HERE`.

On a gauge-fixed/reduced local slice, a smooth map defined on an embedded finite-dimensional submanifold admits local smooth extensions to a neighborhood under the usual tubular-neighborhood hypotheses.

**Status:** `KNOWN_THEOREM`.

Such an extension is highly nonunique and does not prove Diff/HDA equivariance.

**Status:** `PROVED_HERE` as a scope limitation.

Therefore exact highly symmetric benchmarks are necessary consistency checks but weak selectors of the full nonlinear theory.

---

## 6. Exact Schwarzschild survives

Take the exact Schwarzschild family

\[
g_S(M).
\]

Define

\[
\boxed{
\iota_S:M\mapsto-M.
}
\]

Then

\[
\boxed{
g_-(M)=g_S(-M)}
\]

is an exact vacuum Einstein metric wherever the Schwarzschild expression is regular as a local solution.

**Status:** `PROVED_HERE` / standard exact-solution substitution.

No second gravitational degree of freedom is introduced because `-M` is a function of the same parent charge `M`.

**Status:** `PROVED_HERE`.

In isotropic radius `rho`, with

\[
x=\frac{M}{2\rho},
\]

the spatial pair is

\[
q_+=(1+x)^4\delta,
\qquad
q_-=(1-x)^4\delta.
\]

The exact positive symmetric soldering previously found is

\[
\boxed{
s=(1-x^2)^2 I,}
\]

which gives

\[
\boxed{q_-=s^Tq_+^{-1}s.}
\]

**Status:** prior `PROVED_HERE`.

Thus exact Schwarzschild does not require a generic second Einstein equation. It only requires the composite readout to reduce to the charge reflection `M->-M` on the stationary spherical submanifold.

**Status:** `PROVED_HERE`.

The price is that `M` and the relational radius are boundary/global data; this is not a local metric-only natural map.

**Status:** prior no-go + present interpretation.

---

## 7. Exact Kerr survives

Take the exact Kerr family

\[
g_K(M,a),
\qquad J=Ma.
\]

Define

\[
\boxed{
\iota_K:(M,a)\mapsto(-M,-a).
}
\]

Then

\[
\boxed{J\mapsto J}
\]

and the partner metric `g_K(-M,-a)` is again an exact vacuum Kerr metric on the stationary axisymmetric family.

**Status:** `PROVED_HERE`.

The Geroch-Hansen moments obey the previously derived grading

\[
\boxed{
\mathcal P_l^-
=(-1)^{l+1}\mathcal P_l^+.
}
\]

**Status:** prior `PROVED_HERE`.

Hence mass monopole is odd while spin dipole is even, matching the tested JSG stationary grading.

**Status:** prior `PROVED_HERE`.

Again, no generic statement

\[
G[g_-[z]]=0
\]

for arbitrary radiative `z` is required.

**Status:** `PROVED_HERE` as the weakened architecture.

A boundary/multipole reconstruction is intrinsically nonlocal and belongs to the already graded Coulomb/boundary sector rather than the hard compact-support anti-symplectic block.

**Status:** `PROVED_HERE` as a structural classification.

---

## 8. Published FLRW equations are a stronger benchmark

The recent Janus cosmology source uses two FLRW metrics with scale factors `a` and `bar a` evolving in one common reference time and presents in the matter era equations of the form

\[
\boxed{
a^2 a''=-C_+,\qquad
\bar a^2\bar a''=+C_-,}
\]

with positive constants `C_+=kappa_+E`, `C_-=kappa_-E` in the branch of interest, together with a common energy compatibility relation.

**Status:** `SOURCE_JANUS`.

This is not automatically the same problem as mapping the finite-dimensional Schwarzschild/Kerr charge family. It describes an evolving pair of scale factors.

---

## 9. No universal same-time point map for the unrestricted acceleration systems

Ask whether a universal **configuration-only same-time point map**

\[
\boxed{\bar a=F(a)}
\]

can map **every** solution of

\[
a''=-\frac{C_+}{a^2}
\]

into a solution of

\[
\bar a''=+\frac{C_-}{\bar a^2}.
\]

This calculation treats the displayed second-order acceleration equations as the full local ODE family; extra Friedmann first-integral/branch restrictions are discussed below.

**Status:** scope definition.

Differentiate:

\[
\bar a''
=F''(a)(a')^2+F'(a)a''.
\]

The target equation requires

\[
F(a)^2\left[
F''(a)(a')^2
-\frac{C_+F'(a)}{a^2}
\right]
=C_-.
\]

For the equality to hold for arbitrary allowed initial velocity `a'` at fixed `a`, one must have

\[
\boxed{F''=0.}
\]

**Status:** `PROVED_HERE`.

Thus

\[
F(a)=\alpha a+\beta.
\]

Substitution for all `a` gives

\[
\boxed{\beta=0,\qquad -C_+\alpha^3=C_-.}
\]

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{
\alpha=-\left(\frac{C_-}{C_+}\right)^{1/3}<0.
}
\]

**Status:** `PROVED_HERE`.

In the symmetric-coupling case `C_+=C_-`,

\[
\boxed{\bar a=-a.}
\]

**Status:** `PROVED_HERE`.

But an FLRW metric depends on the spatial scale through `a^2`; the sign `a->-a` is invisible to the metric and is instead naturally an **oriented coframe** sign.

**Status:** `PROVED_HERE`.

Hence the unrestricted displayed opposite-acceleration systems do not admit a nontrivial positive universal metric point map `bar a=F(a)`.

**Status:** `PROVED_HERE` under the explicit unrestricted-ODE assumption.

This is not a full no-go against the published cosmological solution because additional Friedmann first integrals, curvature conditions, or a selected physical branch can reduce the allowed velocity at fixed `a`.

**Status:** scope limitation.

---

## 10. A selected FLRW trajectory is always easy to encode locally

Suppose a particular Janus cosmological solution provides a smooth curve

\[
t\mapsto(a(t),\dot a(t),\bar a(t),\dot{\bar a}(t)).
\]

If the projection onto the chosen parent phase coordinates `(a,dot a)` is locally injective along the curve, then locally

\[
\boxed{
(\bar a,\dot{\bar a})
=\mathcal R_{FLRW}(a,\dot a)
}
\]

on that trajectory.

**Status:** `PROVED_HERE` by the local inverse/graph theorem.

More generally, away from fixed points any two nonvanishing finite-dimensional vector fields are locally straightened by the flow-box theorem, so local phase-space conjugacies between symmetry-reduced evolution systems are abundant.

**Status:** `KNOWN_THEOREM`.

Therefore:

\[
\boxed{
\text{reproducing one FLRW history with a phase-space readout is not a strong test of the full theory.}
}
\]

**Status:** `PROVED_HERE` as a methodological consequence.

What matters is whether that readout extends to inhomogeneous configurations while preserving one parent Diff/HDA and two independent matter sectors.

---

## 11. Important consequence: stationary and cosmological benchmarks have different status

Schwarzschild and Kerr form exact stationary GR solution families labelled by asymptotic charges. The parameter reflections

\[
M\to-M,
\qquad
(M,a)\to(-M,-a)
\]

map those families to themselves.

**Status:** `PROVED_HERE`.

The published FLRW construction instead supplies a genuinely coupled evolving two-scale-factor system.

**Status:** `SOURCE_JANUS`.

Consequently a one-parent composite theory can preserve the stationary exact metrics as special readouts essentially for free, while reproducing the **full cosmological dynamics** requires an additional nontrivial law.

**Status:** `PROVED_HERE`.

This prevents a common logical mistake:

\[
\boxed{
\text{exact Schwarzschild/Kerr success}
\not\Rightarrow
\text{published Janus FLRW dynamics recovered}.}
\]

**Status:** `PROVED_HERE`.

---

## 12. Minimal bulk candidate reopened by the weaker hypothesis

The cleanest bulk candidate is now an embedding-dependent **configuration reflection**

\[
\boxed{
q_-=r_X[q_+],
}
\]

where

- `r_X` is involutive on the relevant fiber or paired with the deck involution;
- its linear physical tangent is the required Janus grading;
- pure gauge directions are transported by the same parent Diff;
- `r_X` contains no physical gravitational momentum dependence in the compact-support bulk;
- boundary/Coulomb charge blocks may be reconstructed separately with their already-established grading.

**Status:** `CONJECTURE`.

A useful local model on a reduced configuration chart is geodesic reflection about an embedding-dependent anchor `Q_*(X)`:

\[
\boxed{
r_X(Q)
=\operatorname{Exp}_{Q_*}
\left[-\operatorname{Exp}_{Q_*}^{-1}(Q)\right].}
\]

**Status:** `CONJECTURE` as a physical readout; local existence as a configuration-space reflection is standard differential geometry.

Unlike the earlier fixed phase-space anti-symplectic reflection, this map is **not required to be a reversing symmetry of the Einstein flow**.

**Status:** `PROVED_HERE` as the changed hypothesis.

Therefore the five-graviton stationary-symmetry no-go does not apply directly.

**Status:** `PROVED_HERE` as a scope statement.

---

## 13. Dynamic soldering remains useful, but with a different job

The inverse-soldering form

\[
\boxed{
q_-=s_X[q]^Tq_+^{-1}s_X[q]
}
\]

can be retained as a kinematic parameterization of the configuration reflection.

**Status:** prior `PROVED_HERE` for the algebraic identity once `s` is specified; `CONJECTURE` as the nonlinear readout law.

Previously `s` was partly forced by demanding that the minus geometry remain on a second Einstein constraint surface.

That forcing is now abandoned generically.

**Status:** `PROVED_HERE` as the changed completion hypothesis.

Instead, `s_X` must be selected by:

1. linear Janus source grading;
2. parent Diff/Lorentz equivariance;
3. exact stationary charge benchmarks;
4. HDA/normal-equivariance;
5. no new physical Cauchy pair.

**Status:** `CONJECTURE` as the new selection problem.

For Schwarzschild the exact benchmark fixes

\[
s=(1-x^2)^2I
\]

on that submanifold, giving a valuable boundary condition on the general functional `s_X[q]`.

**Status:** prior `PROVED_HERE`.

---

## 14. What has genuinely been gained

The strongest recent no-go had the chain

\[
\text{second vacuum Einstein readout}
\Rightarrow
D_PC_2\ \text{nonlocal}
\Rightarrow
\{q_+,q_-\}\ \text{nonlocal}
\Rightarrow
T_+T_-\ \text{HDA anomaly}.
\]

**Status:** prior `PROVED_HERE` under its assumptions.

The weakened one-parent architecture cuts the chain at its first arrow.

A configuration-only bulk readout can satisfy

\[
\boxed{D_Pq_-=0}
\]

and therefore avoids the stress-bilinear obstruction completely.

**Status:** `PROVED_HERE`.

This is not a proof of closure. It changes the decisive test from

\[
\text{“can two Einstein constraint surfaces be glued?”}
\]

to

\[
\boxed{
\text{“can one construct a relational configuration reflection that is normally Diff-equivariant?”}
}
\]

**Status:** `PROVED_HERE` as the new P0 reduction.

---

## 15. New decisive falsifier

For a candidate configuration readout `r_X`, compute directly

\[
\boxed{
\mathfrak E_{-,N}
=D r_X[X_N q]
-\mathcal L_{\rho_-(\Phi_-N)}r_X(q)
-\lambda_{-,N}\cdot r_X(q).
}
\]

**Status:** prior normal-equivariance criterion, specialized here.

Because `r_X` is configuration-only in the physical bulk, any remaining compact-support physical defect can no longer be blamed on the `P^2` common-vacuum reconstruction or the two-matter mixed Poisson kernel.

**Status:** `PROVED_HERE`.

Thus

\[
\boxed{
P_{phys}\mathfrak E_{-,N}\neq0
}
\]

is now an especially clean no-go for the weakened architecture.

**Status:** `PROVED_HERE`.

If it vanishes, the next test is the Maurer-Cartan curvature

\[
\boxed{
P_{phys}\widehat{\mathfrak F}_{N,M}=0.
}
\]

**Status:** prior `PROVED_HERE` as the HDA integrability criterion.

---

## 16. Relation to published Janus must remain explicit

The resulting model, if it closes, would have the following status:

- linear `T_+-T_-` response and two geodesic sectors: compatible with the Janus target;
- exact Schwarzschild/Kerr charge-reflected pairs: recoverable as benchmark subsets;
- one gravitational kinetic phase space and one parent Diff/Lorentz: new completion architecture;
- no generic second equation `G[g_-]=...`: **not the published Janus field-equation structure**;
- published FLRW two-scale-factor equations: must be re-derived or recovered as a selected sector, not assumed.

**Status:** `PROVED_HERE` as project classification.

This is the minimal hypothesis change currently known that escapes the regular 2PM two-matter no-go without adding matter-microstate-dependent gauge structure or direct cross-matter interactions.

**Status:** `PROVED_HERE` relative to the no-go classes tested so far; global existence remains `CONJECTURE`.

---

## 17. Next calculation

Do **not** return immediately to a momentum-dependent common Einstein reconstruction.

Instead construct the lowest nontrivial configuration-only relational reflection on a compact-support TT+scalar perturbation:

\[
\boxed{
q_-=q_* - H + C_{QQ}[H,H]+O(H^3),
}
\]

with

\[
D_Pq_-=0,
\]

and include the pure-gauge embedding/deck reaction separately.

Then test in order:

1. gauge-even / physical-odd linear grading;
2. chain-rule source `T_+-T_-`;
3. exact vanishing of mixed stress-bilinear Poisson terms;
4. normal-equivariance `mathfrak E_{-,N}=0` for two nonconstant compact-support lapses;
5. Maurer-Cartan curvature;
6. Schwarzschild boundary condition on the nonlinear soldering;
7. only afterwards ask how much of the published FLRW sector can be recovered.

If step 4 fails for every relational configuration reflection, the one-parent composite escape is closed. If it passes, we will have removed the strongest current classical obstruction by changing exactly one hypothesis: **the generic second vacuum Einstein equation for the minus readout**.
