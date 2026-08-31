# Two-boundary variational candidate and the off-shell Moller ambiguity

**Date:** 2026-08-31

**Purpose.** The preceding scattering-space note constructed an exact two-sheet involution on the hard scattering patch,

\[
\mathscr J_{+-}=W_{out}R_0W_{in}^{-1},
\qquad
\mathscr J_{-+}=W_{in}R_0W_{out}^{-1},
\]

without constraining the nontrivial GR scattering map. The remaining question is whether this solution-space deck can be promoted to a classical variational completion with two independent matter sectors and the Janus linear source sign.

The answer is partly positive and partly restrictive.

> If the cross-Moller deck admits a smooth off-shell extension `Jhat` to a neighborhood of the gravitational history/configuration space, then the same-sign composite-readout action
>
> \[
> S_{BJ}[g,\psi_+,\psi_-]
> =S_G[g]+S_m^+[g,\psi_+]+S_m^-[\widehat J[g],\psi_-]
> \]
>
> is a perfectly valid variational functional. Its gravitational equation is the exact chain-rule equation
>
> \[
> E_G+\Pi_++D\widehat J^\dagger\Pi_-=0,
> \]
>
> and at the common vacuum it gives `T_+-T_-`, not `T_++T_-`. Thus the old ket-bra/CTP sign no-go does **not** extend to this same-sign composite-readout class.

However:

> The on-shell scattering deck alone does not determine `D Jhat` in directions transverse to the vacuum solution manifold. Infinitely many off-shell extensions have the same vacuum Moller pairing and the same hard S-matrix but produce different matter backreaction once `E_G != 0`. Therefore the scattering construction is not yet a unique dynamical completion. The new P0 is to select or refute a Diff-equivariant off-shell Moller extension.

All statuses use the project vocabulary.

---

## 1. On-shell deck versus off-shell readout

The hard scattering construction gives a map on the vacuum/interacting solution manifold

\[
\boxed{
\mathscr J_{+-}:\mathcal S_G\to\mathcal S_G
}
\]

with inverse `J_-+`.

**Status:** prior `PROVED_HERE` on the assumed scattering patch.

A matter-coupled action, by contrast, must be varied in directions that are not tangent to the vacuum solution manifold. Therefore it needs an extension

\[
\boxed{
\widehat{\mathscr J}_{+-}:\mathcal U_G\to\mathcal U_G
}
\]

on a neighborhood `U_G` of gravitational histories/configurations such that

\[
\widehat{\mathscr J}_{+-}|_{\mathcal S_G}
=\mathscr J_{+-}.
\]

**Status:** `PROVED_HERE` as a necessary distinction for an ordinary variational functional.

No claim is made yet that such an extension is globally unique or Diff-equivariant.

---

## 2. Minimal same-sign variational candidate

Take one gravitational history variable `g` and two independent matter histories. Define

\[
\boxed{
S_{BJ}[g,\psi_+,\psi_-]
=S_G[g]
+S_m^+[g,\psi_+]
+S_m^-[g_-[g],\psi_-],
}
\]

with

\[
\boxed{
g_-[g]:=\tau^*\widehat{\mathscr J}_{+-}[g].}
\]

The base deck pullback `tau^*` may be suppressed in a folded chart.

**Status:** `CONJECTURE` as a Born-Janus action candidate, conditional on existence of `Jhat`.

There is only one independent gravitational field in this action.

**Status:** `PROVED_HERE`.

The two matter sectors remain independent variables and there is no explicit local term `S_cross[psi_+,psi_-]`.

**Status:** `PROVED_HERE`.

In vacuum the action reduces exactly to

\[
S_{BJ}|_{\psi_+=\psi_-=0}=S_G[g].
\]

Hence the vacuum kinetic spin-2 content is exactly that of the one parent GR action.

**Status:** `PROVED_HERE`.

---

## 3. Exact gravitational variation

Write the metric stress-density one-forms

\[
\Pi_+
:=\frac{\delta S_m^+}{\delta g},
\qquad
\Pi_-
:=\frac{\delta S_m^-}{\delta g_-}.
\]

Then

\[
\delta S_m^-
=\left\langle
\Pi_-,D\widehat{\mathscr J}_{+-}[\delta g]
\right\rangle.
\]

Therefore

\[
\boxed{
\frac{\delta S_{BJ}}{\delta g}
=E_G[g]
+\Pi_+
+(D\widehat{\mathscr J}_{+-})^\dagger\Pi_-.
}
\]

**Status:** `PROVED_HERE` exactly by the functional chain rule.

This is the nonlinear source law of the candidate. It should not be replaced by a hand-written `T_+-T_-` away from the common linear background.

**Status:** `PROVED_HERE` as a scope statement.

---

## 4. Linear Janus source sign passes

Normalize the off-shell Moller extension so that at the common vacuum

\[
D W_{in}|_0=D W_{out}|_0=I.
\]

Then

\[
\boxed{
D\widehat{\mathscr J}_{+-}|_0=R_0.
}
\]

**Status:** prior `PROVED_HERE` for the on-shell tangent; here assumed for the chosen smooth extension.

On the source-relevant physical metric block,

\[
R_0^\dagger=-I.
\]

Therefore

\[
\boxed{
\delta_gS_{BJ}^{(1)}
=E_G^{(1)}
+\Pi_+^{(0)}
-\Pi_-^{(0)}.
}
\]

Equivalently, in the standard normalization,

\[
\boxed{
\mathcal E h
\propto
T_+-T_-.
}
\]

**Status:** `PROVED_HERE` under the tangent assumption.

The two matter kinetic actions have the same ordinary sign. No negative-kinetic matter sector is required.

**Status:** `PROVED_HERE`.

---

## 5. Why the previous ket-bra/CTP sign no-go does not apply

The previously refuted ket-bra/CTP construction had an explicit orientation sign between the two matter generators/actions, schematically

\[
\mathcal L_{CTP}
=H_+^L-H_-^R.
\]

Together with

\[
Dg_-=-Dg_+
\]

this produced

\[
T_++T_-.
\]

**Status:** prior `PROVED_HERE` / `REFUTED` class.

The present candidate instead uses

\[
\boxed{
S_m^+[g_+]
+S_m^-[g_-]
}
\]

with the same variational sign. The only minus on the physical linear block is the readout Jacobian itself.

Hence

\[
(+1)\times(Dg_-=-Dg_+)
\quad\Rightarrow\quad
T_+-T_-.
\]

**Status:** `PROVED_HERE`.

The orientation minus in the scattering boundary symplectic form

\[
\Omega_{in}-\Omega_{out}
\]

does not force an additional minus between the two independent bulk matter actions.

**Status:** `PROVED_HERE` as a structural distinction.

Therefore:

\[
\boxed{
\text{ordinary ket-bra/CTP sign no-go}
\not\Rightarrow
\text{no-go for same-sign composite Moller readouts}.
}
\]

**Status:** `PROVED_HERE`.

---

## 6. Independent matter equations remain ordinary

Variation with respect to the matter fields gives

\[
\boxed{
\frac{\delta S_m^+[g,\psi_+]}{\delta\psi_+}=0,
}
\]

\[
\boxed{
\frac{\delta S_m^-[g_-[g],\psi_-]}{\delta\psi_-}=0.
}
\]

**Status:** `PROVED_HERE`.

Thus each matter sector follows the Euler-Lagrange dynamics of its own physical metric readout. For minimally coupled point particles or geometric-optics matter this gives the corresponding `g_+` and `g_-` geodesics.

**Status:** `KNOWN_THEOREM` / direct minimal-coupling consequence.

No equation identifies `psi_+` with `psi_-`.

**Status:** `PROVED_HERE`.

---

## 7. Formal Diff/Noether closure if the off-shell deck is equivariant

Assume

\[
\boxed{
\widehat{\mathscr J}_{+-}[\varphi^*g]
=\varphi^*\widehat{\mathscr J}_{+-}[g]
}
\]

with the appropriate base-sheet deck transport, and transform both matter sectors by the same parent Diff pulled to their readouts.

**Status:** `CONJECTURE` as the required off-shell equivariance property.

Then each composite matter action is Diff invariant and the full action has one diagonal Diff.

**Status:** `PROVED_HERE` conditionally on equivariance.

Consequently the chain-rule source automatically obeys the parent Noether/Bianchi identity on shell of the two matter sectors.

**Status:** prior `PROVED_HERE` / applied here.

Thus the local HDA no-go sequence is not reintroduced merely by the nonlocality. The real problem is to construct an equivariant history-dependent map rather than postulate one.

---

## 8. Perturbative off-shell Moller extension in a fixed hyperbolic gauge

A concrete formal extension exists once a hyperbolic gauge and a free/interacting split are chosen.

Write the gauge-fixed vacuum Einstein equation schematically as

\[
\boxed{
D h+N_2[h,h]+N_3[h,h,h]+\cdots=0.
}
\]

Let `G_R` and `G_A` be retarded and advanced Green operators of `D` on the chosen hard patch.

Define formal retarded/advanced Moller maps recursively by

\[
\boxed{
W_R(a)
=a-G_RN[W_R(a)],
}
\]

\[
\boxed{
W_A(a)
=a-G_AN[W_A(a)].
}
\]

**Status:** `PROVED_HERE` as a formal perturbative definition on a fixed gauge/Green patch; convergence/global existence is `CONJECTURE`.

Applying `D` gives

\[
\boxed{
E(W_R(a))=Da,
\qquad
E(W_A(a))=Da
}
\]

with the sign convention absorbed in `N`.

**Status:** `PROVED_HERE` by substitution.

Thus free solutions map to interacting vacuum solutions, while arbitrary off-shell residuals are transported rather than discarded.

This provides a natural, though gauge-dependent, candidate extension

\[
\boxed{
\widehat{\mathscr J}_{+-}
=W_A R_0 W_R^{-1}.
}
\]

**Status:** `CONJECTURE` as the preferred off-shell deck; formal existence order by order follows from perturbative invertibility.

---

## 9. The 2PM common PV reconstruction follows directly

Expand

\[
W_R=I+r_2+O(3),
\qquad
W_A=I+a_2+O(3),
\]

where

\[
r_2=-G_RN_2,
\qquad
a_2=-G_AN_2.
\]

**Status:** `PROVED_HERE` from Section 8.

Then

\[
W_R^{-1}=I-r_2+O(3).
\]

On the physical odd linear block, quadratic Einstein forcing is even under `R0`. Therefore

\[
\boxed{
\widehat{\mathscr J}_{+-}(h)
=R_0h
+R_0(-r_2[h,h])
+a_2[R_0h,R_0h]
+O(3).
}
\]

In the folded configuration representative `R0 h=-h`, the quadratic output is

\[
\boxed{
\widehat{\mathscr J}_{+-}(h)
=-h-(G_R+G_A)N_2[h,h]+O(3)
}
\]

up to the project normalization/sign convention for `N_2`.

**Status:** `PROVED_HERE`.

Thus the common quadratic piece of the plus readout `g_+=h+...` and minus readout is proportional to

\[
\boxed{
\frac12(G_R+G_A)N_2,
}
\]

namely the time-symmetric/principal-value inverse found independently in the 2PM normal-form analysis.

**Status:** `PROVED_HERE` structurally; normalization follows the chosen Einstein equation convention.

This is a nontrivial consistency check of the off-shell Moller candidate.

---

## 10. No second vacuum Einstein equation is fundamental, but both readouts are vacuum solutions on the scattering shell

The action contains only the parent Euler-Lagrange equation obtained by varying `g`.

**Status:** `PROVED_HERE`.

In the vacuum scattering sector, however, if `g` is a vacuum solution written as

\[
g=W_Ra
\]

with free asymptotic solution `a`, then

\[
\widehat{\mathscr J}_{+-}g
=W_AR_0a
\]

is also a vacuum GR solution.

**Status:** `PROVED_HERE` from the Moller construction.

Therefore

\[
\boxed{
G[g_-]=0
}

holds on the vacuum scattering submanifold as a reconstruction property, even though it is not an independent Euler-Lagrange equation.

**Status:** `PROVED_HERE`.

This is precisely the distinction previously identified in the Schwarzschild/Kerr benchmark-submanifold lemma, now realized on a radiative scattering manifold.

---

## 11. Critical obstruction: on-shell deck does not determine matter backreaction

Let `S_G` denote the vacuum gravitational solution manifold

\[
E_G[g]=0.
\]

Suppose two smooth extensions

\[
\widehat J_1,
\widehat J_2
\]

agree on that manifold:

\[
\boxed{
\widehat J_1|_{\mathcal S_G}
=\widehat J_2|_{\mathcal S_G}
=\mathscr J_{+-}.
}
\]

Then they agree on all tangent variations `delta g` satisfying the linearized vacuum equation, but need not agree on transverse/off-shell variations.

**Status:** `PROVED_HERE` by differential geometry of maps agreeing on a submanifold.

An explicit family of ambiguities is

\[
\boxed{
\widehat J_A[g]
=\widehat J_0[g]
+A[g]E_G[g],
}
\]

where `A[g]` is any regular operator with the required tensor type.

On vacuum solutions,

\[
\widehat J_A[g]=\widehat J_0[g].
\]

**Status:** `PROVED_HERE`.

At a vacuum solution,

\[
\boxed{
D\widehat J_A
=D\widehat J_0
+A\,D E_G
}
\]

because the term `(DA)E_G` vanishes there.

**Status:** `PROVED_HERE`.

For a tangent vacuum perturbation,

\[
DE_G[\delta g]=0,
\]

so the two extensions have the same scattering tangent.

**Status:** `PROVED_HERE`.

For a generic off-shell variation, they differ.

---

## 12. Matter sees precisely the off-shell ambiguity

The minus matter contribution to the parent equation is

\[
(D\widehat J)^\dagger\Pi_-.
\]

Under the ambiguity of Section 11,

\[
\boxed{
(D\widehat J_A)^\dagger\Pi_-
=(D\widehat J_0)^\dagger\Pi_-
+(DE_G)^\dagger A^\dagger\Pi_-.
}
\]

**Status:** `PROVED_HERE`.

The extra term vanishes neither for generic independent matter stress nor merely because the vacuum scattering maps agree.

**Status:** `PROVED_HERE`.

Once matter is present, the parent equation has

\[
E_G\sim T
\]

rather than `E_G=0`, so two extensions that are indistinguishable in vacuum can predict different nonlinear cross-sources/readout geometries.

**Status:** `PROVED_HERE`.

Therefore:

\[
\boxed{
\text{vacuum scattering deck + vacuum S-matrix}
\text{ do not uniquely determine the matter-coupled completion.}
}
\]

**Status:** `PROVED_HERE`.

This is the new central underdetermination.

---

## 13. Is the ambiguity only a field redefinition?

Terms proportional to the vacuum Euler-Lagrange operator often correspond perturbatively to field redefinitions and can leave the pure vacuum S-matrix unchanged.

**Status:** `KNOWN_THEOREM` / equivalence-theorem logic.

Here, however, the plus physical metric has been anchored as

\[
g_+=g.
\]

Changing

\[
g_-\to g_-+A E_G
\]

while holding `g_+=g` fixed changes the minus physical geometry when matter sources make `E_G` nonzero.

**Status:** `PROVED_HERE`.

Thus the ambiguity is not automatically physically trivial inside the two-readout theory. A simultaneous redefinition of the parent/plus metric might relate some choices, but then the physical identification of the plus readout changes as well.

**Status:** `CONJECTURE` / requires an equivalence analysis for each extension.

Therefore the off-shell ambiguity must be quotiented only by explicitly proved readout-preserving field redefinitions, not dismissed wholesale.

---

## 14. What has actually passed

The following statements now pass on the hard perturbative branch:

- one gravitational action/field only: `PROVED_HERE`;
- two independent same-sign matter actions: `PROVED_HERE`;
- exact composite variational chain rule: `PROVED_HERE`;
- linear source `T_+-T_-`: `PROVED_HERE` conditional on `DJhat|0=R0`;
- no ket-bra sign cancellation: `PROVED_HERE`;
- vacuum GR unchanged: `PROVED_HERE`;
- both readouts map vacuum scattering solutions to vacuum GR solutions: `PROVED_HERE` for the formal Moller extension;
- 2PM common retarded+advanced/PV structure: `PROVED_HERE`;
- no second independent spin-2 datum: `PROVED_HERE` on the scattering branch;
- full off-shell Diff equivariance: `CONJECTURE`;
- uniqueness of the matter-coupled extension: **false without extra structure**, `PROVED_HERE`;
- global hard+soft+Coulomb completion: `CONJECTURE`;
- nonperturbative stability/Cauchy interpretation of the time-nonlocal action: `CONJECTURE / OPEN`.

---

## 15. New P0: a selection principle for the off-shell deck

The next problem is no longer whether a variational action can have the correct linear Janus sign. It can.

The decisive question is:

\[
\boxed{
\text{What selects }\widehat{\mathscr J}_{+-}
\text{ away from the vacuum solution manifold?}
}
\]

The preferred candidate is the formal retarded/advanced Moller extension of Section 8. It must now pass four tests:

1. **Gauge/Diff equivariance.** Construct the map on a reduced/BRST/relational history space so the answer is not a gauge-fixing artifact.
2. **Helmholtz/variation.** Verify the resulting nonlocal matter backreaction is exactly variational and does not require an extra adjoint field. The composite action guarantees formal variationality, but gauge fixing/boundary terms must be explicit.
3. **No new homogeneous data.** Show that the integrodifferential Euler-Lagrange equation, with the Moller boundary prescription included as part of the definition, carries only the original two gravitational radiative DOF on the perturbative branch.
4. **Matter benchmark.** Compute the first nonlinear two-KG mixed term and check whether the old instantaneous stress-polarization obstruction is replaced by a consistent two-boundary kernel rather than a direct `psi_+psi_-` interaction.

If the formal Moller extension is Diff-equivariant and passes the nonlinear two-matter benchmark, this becomes the first serious action-level Born-Janus completion candidate found in the project.

If it fails, the scattering deck remains a coherent vacuum solution pairing but not a unique matter-coupled theory.

**Status:** research program / `CONJECTURE`.