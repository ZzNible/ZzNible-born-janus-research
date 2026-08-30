# Parametrized-clock autonomization of the dynamic cross-time deck

**Date:** 2026-08-30

This pass addresses a structural tension that has remained throughout the project.

- A fixed instantaneous anti-symplectic reflection on the ordinary gravitational phase space is too rigid; the hard nonlinear GR dynamics/five-graviton tests rule out the needed exact reversing symmetry in that form.
- The surviving construction instead uses an embedding/time-dependent family `R_t` or, covariantly, `R_i` over Cauchy embeddings.
- But a time-dependent sheet map can look external to the Hamiltonian system and therefore unsuitable as a fundamental completion.

The key result below is that this tension is not fundamental. A time-dependent anti-symplectic cross-time family can be converted into a **time-independent involution on a parametrized constrained phase space** by adding only a pure-gauge clock pair. The physical degree-of-freedom count is unchanged.

This gives a mathematically clean way to encode the embedding-dependent deck as part of one first-class constrained system, while preserving the no-go against a fixed reflection on the unparametrized physical phase space.

The finite-dimensional theorem is proved exactly. Its local coisotropic/Abelianized field-theory extension is also established. The fully geometric multi-fingered Cartan/HDA realization in GR remains a conjectural completion target.

All statuses use the project vocabulary.

---

## 1. Unparametrized cross-time family

Let `(P,Omega)` be a symplectic phase space and let the possibly explicitly time-dependent Hamiltonian be

\[
H_t:P\to\mathbb R.
\]

Use the project convention

\[
\boxed{\iota_{X_{H_t}}\Omega=dH_t.}
\]

Let

\[
J_t:P\to P
\]

be a smooth family such that each fixed-`t` map is anti-symplectic,

\[
\boxed{J_t^*\Omega=-\Omega,}
\]

and the cross-time involution condition is

\[
\boxed{J_{-t}\circ J_t=\mathrm{id}.}
\]

Assume the cross-time dynamics relation

\[
\boxed{
\partial_tJ_t
+DJ_t\,X_{H_t}
=-X_{H_{-t}}\circ J_t.
}
\]

**Status:** this is the already-established Born-Janus cross-time naturality equation, here taken as the hypothesis of the theorem.

---

## 2. Generator of the moving anti-symplectic family

Define the target-space velocity field

\[
Y_t
:=\partial_tJ_t\circ J_t^{-1}.
\]

Because `J_t` is anti-symplectic,

\[
(J_t)_*X_{H_t}
=-X_{H_t\circ J_t^{-1}}.
\]

**Status:** `PROVED_HERE` / standard anti-symplectic Hamiltonian pushforward identity.

Insert this in the cross-time equation. At `y=J_tz`,

\[
Y_t(y)
=-X_{H_{-t}}(y)
-(J_t)_*X_{H_t}(y),
\]

hence

\[
\boxed{
Y_t
=X_{K_t},
\qquad
K_t
:=H_t\circ J_t^{-1}-H_{-t}.
}
\]

**Status:** `PROVED_HERE`.

Thus the motion of the anti-symplectic family is itself Hamiltonian.

Pulling back its Hamiltonian one-form gives

\[
\boxed{
J_t^*(\iota_{Y_t}\Omega)
=d_z\Big(H_t-H_{-t}\circ J_t\Big).
}
\]

**Status:** `PROVED_HERE`.

This quantity will become the compensating clock-momentum shift.

---

## 3. Parametrize time

Extend the phase space by a clock pair `(t,p_t)`:

\[
\boxed{
\widetilde P=T^*\mathbb R\times P.
}
\]

Take

\[
\boxed{
\widetilde\Omega
=\Omega+dt\wedge dp_t.
}
\]

and the parametrized Hamiltonian constraint

\[
\boxed{
\mathcal C(t,p_t,z)
:=p_t+H_t(z)\approx0.
}
\]

**Status:** `KNOWN_THEOREM` / standard parametrization of a time-dependent Hamiltonian system.

Adding `(t,p_t)` adds two phase-space dimensions while the one new first-class constraint removes two. Therefore the physical degree-of-freedom count is unchanged.

**Status:** `KNOWN_THEOREM`.

---

## 4. Define the autonomous sheet involution

Define

\[
\boxed{
\widetilde J(t,p_t,z)
:=
\left(
-t,
\ p_t+H_t(z)-H_{-t}(J_tz),
\ J_tz
\right).
}
\]

This map depends only on the point of the **extended** phase space. There is no external evolution parameter in its definition.

**Status:** `PROVED_HERE` as the candidate construction.

---

## 5. Exact preservation of the parametrized scalar constraint

Evaluate the target constraint:

\[
\begin{aligned}
\mathcal C\big(\widetilde J(t,p_t,z)\big)
&=p_t+H_t(z)-H_{-t}(J_tz)
+H_{-t}(J_tz)\\
&=p_t+H_t(z).
\end{aligned}
\]

Therefore

\[
\boxed{
\mathcal C\circ\widetilde J=\mathcal C.
}
\]

**Status:** `PROVED_HERE` exactly.

So `widetilde J` maps the scalar-constraint surface to itself without requiring

\[
H_t\circ J_t=H_{-t}
\]

on the unparametrized phase space.

This is precisely how the construction avoids the fixed reversing-symmetry obstruction.

---

## 6. Exact anti-symplectic theorem

Let

\[
F(t,z):=J_tz.
\]

For a time-dependent family,

\[
F^*\Omega
=J_t^*\Omega
+dt\wedge J_t^*(\iota_{Y_t}\Omega).
\]

Using Section 2,

\[
\boxed{
F^*\Omega
=-\Omega
+dt\wedge d_z\Big(H_t-H_{-t}\circ J_t\Big).
}
\]

**Status:** `PROVED_HERE`.

Now let

\[
p_t'
=p_t+H_t-H_{-t}\circ J_t,
\qquad
t'=-t.
\]

Then

\[
\begin{aligned}
dt'\wedge dp_t'
&=-dt\wedge\left[
 dp_t+d_z(H_t-H_{-t}\circ J_t)
+\partial_t(\cdots)dt
\right]\\
&=-dt\wedge dp_t
-dt\wedge d_z(H_t-H_{-t}\circ J_t).
\end{aligned}
\]

Adding the two pieces gives

\[
\boxed{
\widetilde J^*\widetilde\Omega
=-\widetilde\Omega.
}
\]

**Status:** `PROVED_HERE` exactly.

Thus the time-dependent anti-symplectic family has become one ordinary anti-symplectic map on the parametrized phase space.

---

## 7. Exact involution

Apply `widetilde J` twice.

The clock returns because

\[
-t\mapsto t.
\]

The physical phase-space point returns because

\[
J_{-t}J_tz=z.
\]

For the clock momentum, after the first application

\[
p_t^{(1)}
=p_t+H_t(z)-H_{-t}(J_tz).
\]

The second adds

\[
H_{-t}(J_tz)-H_t(J_{-t}J_tz),
\]

so

\[
\boxed{p_t^{(2)}=p_t.}
\]

Hence

\[
\boxed{\widetilde J^2=\mathrm{id}.}
\]

**Status:** `PROVED_HERE` exactly.

---

## 8. Reversing the scalar gauge flow

Because `widetilde J` is anti-symplectic and preserves the constraint function,

\[
\mathcal C\circ\widetilde J=\mathcal C,
\]

its Hamiltonian vector field obeys

\[
\boxed{
\widetilde J_*X_{\mathcal C}
=-X_{\mathcal C}\circ\widetilde J.
}
\]

**Status:** `PROVED_HERE`.

Therefore the cross-time deck is a genuine reversing symmetry of the **parametrized first-class system**, even though no fixed reversing symmetry exists on the original physical phase space.

This is the central theorem of the pass.

---

## 9. Relation to the fixed-reflection no-go

If the family is actually time independent,

\[
J_t=J,
\]

then the cross-time equation forces the usual reversing-symmetry condition on the unparametrized dynamics.

In the autonomous case,

\[
H\circ J=H
\]

for an anti-symplectic reversing symmetry.

The project's hard nonlinear/five-graviton analysis already excludes the desired Janus reflection in that fixed form under the tested assumptions.

**Status:** prior `REFUTED` for the fixed instantaneous completion class.

The parametrized construction does not contradict that result. It uses the extra **gauge clock coordinate** as an essential argument of the deck:

\[
\boxed{J_t\neq J\ \text{in general}.}
\]

Therefore

\[
\boxed{
\text{fixed phase-space reflection no-go}
\not\Rightarrow
\text{embedding-dependent parametrized deck no-go}.
}
\]

**Status:** `PROVED_HERE`.

---

## 10. No new physical degree of freedom

The extension

\[
(P,\Omega)
\longrightarrow
(T^*\mathbb R\times P,\widetilde\Omega)
\]

adds one canonical pair and one first-class constraint.

The physical phase-space dimension is unchanged:

\[
\boxed{
(\dim P+2)-2=\dim P.
}
\]

**Status:** `KNOWN_THEOREM` / `PROVED_HERE` count.

Thus the clock pair is a parametrization/gauge device, not a second graviton or new propagating scalar.

This is exactly the type of extra structure allowed by the project's current architecture: embedding/soldering data may organize the two readouts provided they do not supply an additional physical canonical pair.

---

## 11. Full matter sectors fit the same theorem

Let `z` now denote the entire unparametrized canonical state

\[
z=(z_G,m_+,m_-)
\]

with

\[
H_t(z)
=H_G+H_m^+[g_+(z_G),m_+]
+H_m^-[g_-(z_G),m_-]
\]

in the same-sign bulk convention.

Let `J_t` include

- the gravitational sheet map;
- exchange of `m_+` and `m_-`;
- the appropriate matter time-reversal operation.

If the full cross-time equation holds,

\[
\partial_tJ_t+DJ_tX_{H_t}
=-X_{H_{-t}}\circ J_t,
\]

then Sections 2--8 apply without modification.

**Status:** `PROVED_HERE` as a theorem for the full canonical phase space, conditional only on the cross-time equation and anti-symplecticity.

In particular, the clock-momentum shift automatically contains all nonlinear matter/readout contributions through

\[
\boxed{
H_t(z)-H_{-t}(J_tz).
}
\]

No separate sign prescription is needed.

---

## 12. Local multi-fingered extension after Abelianization

A generally covariant field theory has infinitely many embedding deformations rather than one clock.

Near a regular first-class point, the coisotropic/Darboux-Abelianization theorem gives local canonical coordinates

\[
(X^A,P_A;Q^I,P_I)
\]

such that the first-class constraint surface is locally represented by

\[
\boxed{P_A\approx0}
\]

or, after a parametrized rewriting,

\[
\boxed{\mathcal C_A=P_A+h_A(X;Q,P)\approx0.}
\]

**Status:** `KNOWN_THEOREM` locally; the spacetime-geometric meaning of the coordinates is not guaranteed by the theorem.

For any deck family `J_X` satisfying the multi-parameter analogue of the cross-time/naturality equations and the required integrability conditions, the one-clock construction applies componentwise in the Abelianized chart: the embedding momenta are shifted by the corresponding Hamiltonian defect so that

\[
\boxed{\mathcal C_A\circ\widetilde J=\mathcal C_A}
\]

and the extended map has the required anti-symplectic character.

**Status:** `PROVED_HERE` locally under Abelianization plus integrability of the deck family.

Because one embedding canonical pair is paired with one first-class constraint for each gauge direction, the physical local DOF count is again unchanged.

**Status:** `KNOWN_THEOREM` / `PROVED_HERE` count.

---

## 13. What is still missing for GR/Holst

The local Abelianized theorem is not yet the desired Cartan/HDA construction.

GR's geometric hypersurface-deformation algebra has state-dependent structure functions, and a generic coisotropic Darboux chart need not preserve the interpretation of `X^A` as spacetime embeddings or of the constraints as local normal/tangential deformations.

Therefore the following stronger statement remains open:

\[
\boxed{
\text{there exists a geometric Cartan/Holst embedding extension in which}
\widetilde J
\text{ is local/covariant enough and realizes the physical Janus readouts}.}
\]

**Status:** `CONJECTURE`.

The difference between formal local Abelianization and **geometric HDA realization** is now the precise remaining issue.

---

## 14. Embedding-groupoid form

The covariant replacement of the single clock is a family over Cauchy embeddings `i`:

\[
\mathscr R_i:\mathcal P_i\to\mathcal P_{\tau i}
\]

with

\[
\boxed{
\mathscr R_{\tau i}\mathscr R_i=I
}
\]

and naturality

\[
\boxed{
\mathscr R_jU_{j\leftarrow i}
=U_{\tau j\leftarrow\tau i}\mathscr R_i.
}
\]

**Status:** prior `CONJECTURE` as the Born-Janus global completion structure; the equations themselves are the correct categorical formulation of the desired deck naturality.

The one-clock theorem shows exactly what this structure means canonically in a one-parameter reduction: the apparent time dependence of `R_t` is absorbed into the gauge embedding coordinate and its conjugate constraint momentum.

**Status:** `PROVED_HERE`.

Thus the embedding-groupoid proposal is not merely verbal topology; it has a concrete constrained-Hamiltonian normal form.

---

## 15. New interpretation of the clock-momentum shift

The shift

\[
\boxed{
\Delta p_t
=H_t(z)-H_{-t}(J_tz)
}

has three simultaneous roles:

1. it cancels the `dt` cross term generated by the moving anti-symplectic family;
2. it preserves the scalar constraint exactly;
3. it makes the extended deck involutive.

**Status:** `PROVED_HERE`.

It is therefore not an arbitrary interaction term.

In a geometric multi-fingered formulation, the analogous embedding-momentum reaction should be the canonical counterpart of the previously found descriptor/frame reaction `Phi_sigma`.

**Status:** `CONJECTURE` as the GR/HDA interpretation.

This gives a concrete bridge between the project's two languages:

\[
\boxed{
\text{embedding-dependent pull-over}
\longleftrightarrow
\text{constraint-momentum reaction in parametrized phase space}.}
\]

---

## 16. Consequence for the scalar-constraint frontier

The old question

> “Can a time-dependent `R_t` be fundamental if the parent Hamiltonian requires one autonomous first-class scalar constraint?”

has a positive answer in the parametrized theorem:

\[
\boxed{\text{YES, without adding physical DOF}.}
\]

**Status:** `PROVED_HERE` for one-clock systems and locally Abelianized first-class systems.

Therefore **time/embedding dependence of the deck is no longer itself a no-go**.

The decisive GR question becomes narrower:

\[
\boxed{
\text{can the required parametrized deck be realized in a genuinely geometric HDA/Cartan chart,}
}
\]

with

- one Holst kinetic pair;
- physical coframe readouts with the established Janus grading;
- two independent matter sectors;
- no matter-dependent arbitrary choice of gravitational sheet map;
- and global/patching control beyond a Darboux neighborhood?

**Status:** `CONJECTURE / OPEN`.

---

## 17. New no-go criterion

The theorem also sharpens what would now count as a fatal obstruction.

A proof that **no geometric embedding variables / connection on the GR constraint bundle can realize the local parametrized involution while preserving the physical coframe readout and HDA naturality** would kill the surviving deck architecture even though abstract coisotropic coordinates exist.

Equivalently, the relevant obstruction is not

\[
\text{“R depends on time”}
\]

but

\[
\boxed{
\text{“the only clocks that autonomize R are non-geometric/non-Diff-equivariant or require new physical DOF.”}
}
\]

**Status:** `PROVED_HERE` as the sharpened falsifier.

---

## 18. Strategic conclusion

This pass converts a previously awkward ingredient into a standard constrained-Hamiltonian structure:

\[
\boxed{
\text{dynamic cross-time deck}
+\text{pure-gauge clock pair}
\Longrightarrow
\text{autonomous anti-symplectic involution preserving one scalar constraint}.}
\]

**Status:** `PROVED_HERE` exactly for the one-clock theorem.

The physical degree-of-freedom count is unchanged.

This materially strengthens the surviving architecture, while not solving the actual geometric selection problem.

The next decisive calculation should therefore be made in a **geometric multi-fingered first-order chart** rather than in an abstract Darboux chart: construct the infinitesimal embedding-momentum reaction for two local lapses `N,M` and test whether its curvature is exactly a Gauss/spatial-Diff term after the physical readout pull-over.

That is the closest current formulation of the scalar-scalar/HDA falsifier.