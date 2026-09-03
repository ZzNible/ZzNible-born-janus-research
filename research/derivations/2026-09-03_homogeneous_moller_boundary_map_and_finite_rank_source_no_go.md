# Homogeneous Moller boundary map, radiation exact form, dust Dollard tail, and finite-rank source no-go

**Date:** 2026-09-03

## Executive result

This pass tests the last apparent escape from the local FLRW no-gos: replace the time-local readout by a genuine homogeneous boundary/Moller map.

The result is again split.

1. **On shell, the construction exists.** For the published radiation branch the future Milne wave operators are explicit and the boundary-matched cross map is

\[
\boxed{b^2=a^2-2D}
\]

on its future domain. This is the `Delta=0` member of the cross-phase family and its inverse is `a^2=b^2+2D`.

2. **Dust is long-range.** The published dust first integrals have a `1/a` tail. Relative to free Milne motion, the phase shift grows logarithmically; an ordinary Moller limit does not exist. A Dollard-type logarithmically modified reference is required.

3. **Most importantly, a pure boundary-data reconstruction cannot generate the local Janus source by action chain rule.** In the homogeneous sector the asymptotic/boundary data are finite dimensional. Therefore the Frechet derivative of a readout reconstructed only from those data is finite rank. Its adjoint produces a finite-rank nonlocal source. The published Janus cross-source is a nonzero pointwise multiplication operator on the matter stress history and hence has infinite rank. They cannot be equal on a source-rich off-shell test space.

Thus:

\[
\boxed{
\texttt{REFUTED: pure homogeneous boundary/Moller readout as the fundamental variational origin of the exact local Janus FLRW cross-source.}
}
\]

The Moller construction survives as an **on-shell relation between solution/scattering spaces**, not as the fundamental chain-rule reconstruction used inside the action.

This sharply separates two roles which had been conflated in earlier passes:

- fundamental readout in the parent action: must pass local chain-rule / scalar-constraint tests;
- Janus exchange/deck on physical solutions: may be history/boundary/Moller-like.

---

## 1. Janus source benchmark

The 2021 radiative-era paper gives, for dust, first integrals of the form

\[
\dot a
=c\sqrt{-k-\frac{8\pi G}{3c^4}\frac{E}{a}},
\]

\[
\dot b
=c\sqrt{-\bar k+\frac{8\pi G}{3c^4}\frac{E}{b}},
\]

with the observational branch taking `E<0` and asymptotically Milne/open behavior after the sign convention for `k,\bar k` is fixed.

Status: `SOURCE_JANUS`.

The 2021 paper also gives the radiation compatibility factors

\[
\boxed{V=b/a,\qquad W=a/b},
\]

and on the positive expanding branch

\[
\boxed{
\dot a^2=1-\frac{D}{a^2},
}
\]

with `D>0`, while the conjugate negative-sector branch has the opposite acceleration and corresponding first integral

\[
\boxed{
\dot b^2=1+\frac{D}{b^2}.
}
\]

Status: `SOURCE_JANUS` up to the positive normalization `D`.

The project has independently rederived the constant-w FLRW transport law

\[
\boxed{V=(b/a)^{3w}}
\]

from Bianchi/current transport.

Status: `PROVED_HERE` under the stated FLRW ansatz.

---

## 2. Exact radiation future wave operators

Set the time-unit normalization so the asymptotic Milne speed is one.

For the expanding plus radiation branch,

\[
\dot a=\sqrt{1-D/a^2}.
\]

Define

\[
\boxed{
\Theta_+(a;D)=\sqrt{a^2-D}.
}
\]

Then

\[
\frac{d\Theta_+}{da}
=\frac{a}{\sqrt{a^2-D}}
=\frac1{\dot a},
\]

so along the solution

\[
\Theta_+(a(t);D)=t-c_+.
\]

Status: `PROVED_HERE`.

For the expanding minus radiation branch,

\[
\dot b=\sqrt{1+D/b^2},
\]

and

\[
\boxed{
\Theta_-(b;D)=\sqrt{b^2+D}
}
\]

satisfies

\[
\Theta_-(b(t);D)=t-c_-.
\]

Status: `PROVED_HERE`.

Therefore the future Milne wave operators, written in the free phase coordinate `u`, are

\[
\boxed{
W_+^{out}(u;D)=\sqrt{u^2+D},
}
\]

\[
\boxed{
W_-^{out}(u;D)=\sqrt{u^2-D},
}
\]

on the domains where the square roots are real.

Status: `PROVED_HERE`.

Their asymptotics are

\[
W_+^{out}(u)=u+\frac{D}{2u}+O(u^{-3}),
\]

\[
W_-^{out}(u)=u-\frac{D}{2u}+O(u^{-3}).
\]

Hence both have a standard finite Milne intercept at future infinity.

Status: `PROVED_HERE`.

---

## 3. Boundary-matched radiation cross map

Match the same future Milne phase `u` on the two sectors. Equivalently set

\[
c_+=c_-
\]

or

\[
\Delta=0
\]

in the cross-phase notation of the preceding derivation.

Then

\[
\boxed{
\mathscr J_{+-}^{out}
=W_-^{out}\circ(W_+^{out})^{-1}
}
\]

gives

\[
\sqrt{b^2+D}=\sqrt{a^2-D}.
\]

Therefore

\[
\boxed{b^2=a^2-2D.}
\]

Status: `PROVED_HERE`.

The inverse is

\[
\boxed{a^2=b^2+2D,}
\]

hence

\[
\boxed{
\mathscr J_{-+}^{out}\circ\mathscr J_{+-}^{out}=I
}
\]

on the common future domain.

Status: `PROVED_HERE`.

A PT/time-orientation action can additionally reverse the oriented free momentum; because the scale factors are positive amplitudes, that orientation information is not visible in the algebraic relation `b^2=a^2-2D` itself.

Status: `CONJECTURE` as the precise JSG identification.

---

## 4. This does not evade the previous Legendre no-go

On the plus radiation shell,

\[
D=a^2(1-K^2),
\qquad K=\dot a.
\]

Thus the boundary-matched amplitude can be rewritten on shell as

\[
\boxed{
B(a,K)=a\sqrt{2K^2-1}.
}
\]

Status: `PROVED_HERE`.

Then

\[
K\partial_K\ln B
=\frac{2K^2}{2K^2-1}.
\]

As `a\to\infty`, `K\to1`, so

\[
K\partial_K\ln B\to2,
\]

while

\[
B/a\to1.
\]

Therefore the necessary radiation Legendre condition

\[
1+K\partial_K\ln B=B/a
\]

again tends to

\[
3=1.
\]

Status: `PROVED_HERE`.

So the exact future-Moller synchronization does not save the construction if it is reinserted as a time-local composite readout in the action.

Status: `REFUTED` for that promotion.

---

## 5. Dust is a long-range scattering problem

Normalize the observational dust branch with `E<0` as

\[
\boxed{
\dot a=\sqrt{1+A/a},
}
\]

\[
\boxed{
\dot b=\sqrt{1-A/b},
}
\]

with `A>0`, on the corresponding monotone domains.

Status: `SOURCE_JANUS` after rewriting the source equation with a positive parameter `A` and Milne asymptotic normalization.

The plus phase integral is exact:

\[
\Theta_+(a;A)
=\int^a\frac{d\alpha}{\sqrt{1+A/\alpha}}
\]

\[
\boxed{
\Theta_+(a;A)
=\sqrt{a(a+A)}
-A\,\operatorname{arsinh}\sqrt{a/A}
+\text{const}.
}
\]

Status: `PROVED_HERE`.

For large `a`,

\[
\boxed{
\Theta_+(a;A)
=a-\frac A2\ln a+C_+(A)+O(a^{-1}).
}
\]

Status: `PROVED_HERE`.

The minus phase integral is

\[
\Theta_-(b;A)
=\int^b\frac{d\beta}{\sqrt{1-A/\beta}},
\]

with exact primitive

\[
\boxed{
\Theta_-(b;A)
=\sqrt{b(b-A)}
+A\,\operatorname{arcosh}\sqrt{b/A}
+\text{const},
}
\]

and asymptotic

\[
\boxed{
\Theta_-(b;A)
=b+\frac A2\ln b+C_-(A)+O(b^{-1}).
}
\]

Status: `PROVED_HERE`.

Hence the physical histories satisfy asymptotically

\[
\boxed{
a(t)=t+\frac A2\ln t+O(1),}
\]

\[
\boxed{
b(t)=t-\frac A2\ln t+O(1).}
\]

Status: `PROVED_HERE`.

---

## 6. Ordinary Milne Moller limit fails for dust

For a standard Moller comparison with free Milne motion `q_0(t)=t+c`, one asks that the difference between interacting and free trajectories approach a finite asymptotic translation.

But here

\[
a(t)-t\sim\frac A2\ln t,
\]

\[
b(t)-t\sim-\frac A2\ln t.
\]

Both diverge logarithmically.

Therefore a standard wave operator relative to unmodified free Milne translation does not have a finite asymptotic position/intercept.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

A logarithmically modified reference trajectory is required, exactly as in long-range scattering constructions of Dollard type.

Status: `KNOWN_THEOREM` for the scattering analogy; `PROVED_HERE` for the required logarithmic modifier in this dust ODE.

This is not a pathology by itself. It means only that the homogeneous boundary language is era-sensitive: dust is long-range while radiation is short-range relative to Milne.

---

## 7. Pure boundary reconstruction has finite-rank derivative

Now test whether the boundary/Moller construction can be the **fundamental variational readout** producing the Janus source.

Let the parent homogeneous history be `z(t)` in a Banach/Frechet history space `X`.

Suppose the minus history is reconstructed only from a finite set of asymptotic/boundary data

\[
\alpha^A[z],\qquad A=1,\ldots,m,
\]

such as energy, asymptotic phase, branch orientation and a finite number of global charges:

\[
\boxed{
\mathcal E_-[z](t)=B_-(t;\alpha^1[z],\ldots,\alpha^m[z]).
}
\]

This is exactly the structure of a homogeneous Moller reconstruction: the interacting history is regenerated from its finite-dimensional scattering/boundary labels.

Status: assumption under test.

Its Frechet derivative is

\[
(D\mathcal E_-)_z\,\delta z
=\sum_{A=1}^m
\partial_A B_-(t;\alpha[z])\,
D\alpha^A_z[\delta z].
\]

Therefore

\[
\boxed{
\operatorname{Ran}(D\mathcal E_-)_z
\subset
\operatorname{span}\{\partial_1B_-,\ldots,\partial_mB_-\}.
}
\]

Hence

\[
\boxed{
\operatorname{rank}(D\mathcal E_-)_z\le m.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Its adjoint has the same finite-rank bound.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

Explicitly, for a minus matter stress covector/history `\Pi_-(t)`,

\[
\boxed{
(D\mathcal E_-)^\dagger\Pi_-
=\sum_A
(D\alpha^A)^\dagger
\left[
\int dt\;\partial_A B_-(t)\Pi_-(t)
\right].
}
\]

Thus the parent cross-source depends on finitely many **global integrals** of the minus stress history.

Status: `PROVED_HERE`.

---

## 8. Published Janus FLRW source is an infinite-rank local operator

In the published FLRW equations, the cross source at a time `t` is local in the matter stress at the same time. Schematically,

\[
\boxed{
\Pi_-(t)
\mapsto
M[a(t),b(t)]\,\Pi_-(t),
}
\]

where `M` contains the determinant/pull-over factors and, for a constant-w fluid, the additional factor

\[
V=(b/a)^{3w}.
\]

Status: `SOURCE_JANUS` for the local source form and dust/radiation factors; `PROVED_HERE` for the constant-w interpolation.

On an infinite-dimensional test-function space of off-shell homogeneous matter stress histories, a multiplication operator by a coefficient `M(t)` that is nonzero on an interval has infinite rank.

Status:

\[
\boxed{\texttt{KNOWN_THEOREM}}.
\]

Therefore a finite-rank boundary adjoint cannot equal the nonzero Janus local multiplication operator on a source-rich off-shell matter space.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

---

## 9. Finite-rank boundary-source no-go

Assume simultaneously:

1. one fundamental homogeneous gravitational history/phase space;
2. independent minus matter whose off-shell stress histories span an infinite-dimensional source test space;
3. the minus metric history is reconstructed solely from finitely many gravitational asymptotic/boundary labels;
4. matter enters through an ordinary action and the parent source is obtained by the chain rule `(D\mathcal E_-)^\dagger\Pi_-`;
5. the target is the exact local Janus FLRW cross-source for arbitrary admissible matter histories.

Then conditions 3-4 imply a finite-rank cross-source operator, while condition 5 requires an infinite-rank nonzero multiplication operator.

Contradiction.

Therefore:

\[
\boxed{
\texttt{REFUTED: pure finite-dimensional homogeneous boundary/Moller reconstruction as the fundamental variational origin of the exact local Janus FLRW source.}
}
\]

This is a functional-analytic obstruction, not a sign-convention issue.

---

## 10. Stronger locality lemma

Let a general history readout have derivative kernel

\[
\delta g_-(t)
=\int ds\;K_z(t,s)\,\delta z(s).
\]

Then the chain-rule source is

\[
J_z(s)
=\int dt\;K_z(t,s)^\dagger\Pi_-(t).
\]

Suppose the exact target for every source in a dense source space is pointwise:

\[
\boxed{
J_z(s)=M_z(s)\Pi_-(s).
}
\]

Then equality of the two operators on that dense source space implies distributionally

\[
\boxed{
K_z(t,s)^\dagger
=M_z(s)\delta(t-s)
}
\]

modulo an operator that annihilates the entire admissible source space.

Status: `PROVED_HERE` under the stated source-richness/density assumption.

Therefore a genuinely nonlocal history tail cannot be responsible for the exact local Janus cross-source unless it is invisible to all admissible matter stresses. If it is invisible, it does not provide the desired source mechanism.

Status: `PROVED_HERE` under the same assumption.

This is the more general reason why replacing local reconstruction by boundary nonlocality does not automatically evade the chain-rule problem.

---

## 11. What the Moller map can still legitimately do

The no-go above does **not** kill the Moller construction as an on-shell map of physical solutions.

Once a fundamental parent dynamics has been defined, one may derive wave operators and define an exchange map on its solution/scattering space:

\[
\boxed{
\mathscr J_{+-}^{on-shell}
=W_-R_0W_+^{-1}.
}
\]

Such a map need not be inserted into the action and need not generate the stress source by chain rule.

Status: `PROVED_HERE` as a logical distinction; existence in the full nonlinear Born-Janus theory remains `CONJECTURE`.

This resolves an important conceptual confusion from the preceding search:

\[
\boxed{
\text{Moller/deck map}
\neq
\text{fundamental metric reconstruction in the action}.
}
\]

They can coincide in simple toy models, but they need not and, in the tested Janus FLRW branch, they cannot play both roles simultaneously.

Status: `PROVED_HERE` for the tested branch.

---

## 12. Architectural consequence

The most economical surviving organization is now:

\[
\boxed{
\text{local one-parent gravitational dynamics}
+\text{local chain-rule matter readouts}
+\text{on-shell cross-boundary/Moller sheet exchange}.
}
\]

Status: `CONJECTURE` as a full completion.

In this organization:

- the fundamental local readouts must satisfy Diff/Lorentz, Bianchi, scalar-constraint and Legendre tests;
- the Moller map is derived only after solving the dynamics and is allowed to be history dependent;
- the hard five-graviton obstruction forbids identifying sheet exchange with one exact stationary same-space reversing involution;
- the homogeneous finite-rank theorem forbids using finite boundary data as the source-generating readout.

The two no-gos are therefore compatible rather than contradictory.

---

## 13. Minimal assumption that must change if exact 2021 FLRW is insisted upon

Within the one-phase-space program, exact local recovery of the published 2021 FLRW equations cannot be obtained merely by moving the reconstruction from `B(a,K)` to a finite-dimensional boundary/Moller map.

At least one of the following must change:

- the fundamental readout must contain additional local zero-DOF structure (for example a second-class soldering/auxiliary variable), while remaining one gravitational phase space;
- the exact published Janus cross-source law must acquire genuine nonlocal/history terms;
- the matter variational architecture must differ from ordinary independent minimal sectors plus chain rule;
- or one must restore an additional independent gravitational datum, abandoning the minimal one-phase-space objective.

Status: `PROVED_HERE` as exhaustion of the assumptions of the no-go; which option nature/theory selects is `CONJECTURE`.

The first option is the only one that preserves the current project line without modifying the published local phenomenology by hand.

Status: `CONJECTURE` as recommendation.

---

## 14. Return to the real frontier

The history detour has now done its job: it explains how a Janus sheet exchange can exist on solution space without being a stationary local antipode, but it cannot manufacture the local source law.

The next hard problem therefore returns to the earlier frontier:

\[
\boxed{
\text{one local parent scalar Hamiltonian constraint}
+\text{one gravitational phase space}
+\text{local zero-DOF soldering/readout structure}.
}
\]

The clean next calculation is to formulate the smallest Cartan/Holst homogeneous reduction with one second-class soldering variable, derive its full primary/secondary constraint matrix, eliminate the auxiliary exactly, and ask whether the reduced scalar source can reproduce both

\[
V_{dust}=1
\]

and

\[
V_{rad}=b/a
\]

without an independent second gravitational pair.

If this fails, the resulting obstruction will identify the minimal local assumption that must be changed in the published Janus source architecture.