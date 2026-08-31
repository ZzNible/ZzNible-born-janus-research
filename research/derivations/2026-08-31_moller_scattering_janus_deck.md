# Moller/scattering-space Janus deck: exact two-sheet involution without constraining the S-matrix

**Date:** 2026-08-31

**Purpose.** The instantaneous same-slice completion classes have now been strongly constrained or refuted under the project assumptions. This note moves to the surviving relational/asymptotic class and asks whether the Janus sheet exchange can be defined on scattering/solution space rather than as a local function on one Cauchy slice.

The main result is constructive.

> On any hard scattering patch admitting symplectic incoming/outgoing Moller maps, a free anti-symplectic grading involution `R0` generates an exact pair of mutually inverse anti-symplectic sheet-exchange arrows
>
> \[
> \mathscr J_{+-}=W_{out}R_0W_{in}^{-1},
> \qquad
> \mathscr J_{-+}=W_{in}R_0W_{out}^{-1}.
> \]
>
> Their exchange on the two-sheet disjoint union squares to the identity for an arbitrary nontrivial scattering map. No condition such as `R0 S R0=S^{-1}` is required. Therefore nonzero GR scattering amplitudes, including the previously used five-graviton witness, are not killed. The asymptotic Poincare grading `P odd / J even` is inherited exactly when the Moller maps preserve the conserved charges.

A second result is that the previously conjectured `i0` even/odd selection is precisely the perturbative common/relative decomposition of the incoming/outgoing boundary prescriptions at 2PM and 3PM.

The construction is presently restricted to the hard/IR-controlled scattering sector. Coulomb charges, BMS soft modes, memory, global existence of Moller maps, and the variational/action problem remain open.

All statuses use the project vocabulary.

---

## 1. Scattering setup

Let

\[
(\mathcal P_{as},\Omega_0,\Phi_t^0)
\]

be a free asymptotic hard-radiative phase space and

\[
(\mathcal P_{sc},\Omega,\Phi_t)
\]

the interacting scattering phase space on a perturbative patch.

Assume incoming and outgoing Moller/wave maps

\[
\boxed{
W_{in},W_{out}:\mathcal P_{as}\to\mathcal P_{sc}
}
\]

are local bijections on the chosen scattering patch, are symplectic,

\[
W_{in/out}^*\Omega=\Omega_0,
\]

and intertwine the free and interacting flows,

\[
\boxed{
\Phi_t\circ W_{in/out}
=W_{in/out}\circ\Phi_t^0.
}
\]

**Status:** `KNOWN_THEOREM` for regular classical scattering wave operators; existence for full asymptotically flat GR including IR/soft sectors is **not** asserted here.

Define the classical scattering map

\[
\boxed{
S:=W_{out}^{-1}W_{in}.
}
\]

Then `S` is symplectic.

**Status:** `KNOWN_THEOREM` / direct composition.

---

## 2. Free Janus grading

Let

\[
\boxed{
R_0:\mathcal P_{as}\to\mathcal P_{as}
}
\]

be the already-used free hard-radiative grading with

\[
R_0^2=1,
\qquad
R_0^*\Omega_0=-\Omega_0,
\]

and

\[
\boxed{
R_0\Phi_t^0
=\Phi_{-t}^0R_0.
}
\]

**Status:** prior `PROVED_HERE` on the reduced hard block.

In the simple folded canonical chart this is represented by

\[
R_0(Q,P)=(-Q,+P)
\]

on the physical radiative block, while gauge, soft and charge blocks have their separately established grading rules.

**Status:** prior `PROVED_HERE`; this note does not extend the hard formula uniformly to BMS soft data.

---

## 3. Two cross-Moller sheet arrows

Define

\[
\boxed{
\mathscr J_{+-}
:=W_{out}R_0W_{in}^{-1},
}
\]

\[
\boxed{
\mathscr J_{-+}
:=W_{in}R_0W_{out}^{-1}.
}
\]

Interpret `J_+-` as the plus-to-minus sheet arrow and `J_-+` as the inverse arrow, with the opposite boundary prescription on the two sheets.

**Status:** `PROVED_HERE` as a definition.

Because the Moller maps are symplectic and `R0` is anti-symplectic,

\[
\boxed{
\mathscr J_{+-}^*\Omega=-\Omega,
\qquad
\mathscr J_{-+}^*\Omega=-\Omega.
}
\]

**Status:** `PROVED_HERE`.

They reverse the interacting flow:

\[
\boxed{
\mathscr J_{+-}\Phi_t
=\Phi_{-t}\mathscr J_{+-},
}
\]

and similarly for `J_-+`.

**Status:** `PROVED_HERE` from the Moller intertwining and free reversing identity.

---

## 4. Exact sheet involution without a condition on the scattering map

Directly,

\[
\begin{aligned}
\mathscr J_{-+}\mathscr J_{+-}
&=W_{in}R_0W_{out}^{-1}W_{out}R_0W_{in}^{-1}\\
&=W_{in}R_0^2W_{in}^{-1}\\
&=I,
\end{aligned}
\]

and likewise

\[
\boxed{
\mathscr J_{+-}\mathscr J_{-+}=I.
}
\]

**Status:** `PROVED_HERE` exactly.

Therefore on the two-sheet disjoint union

\[
\mathcal P_+\sqcup\mathcal P_-
\]

the exchange map

\[
\boxed{
\mathbb J(z,+)
=(\mathscr J_{+-}z,-),
\qquad
\mathbb J(z,-)
=(\mathscr J_{-+}z,+)
}
\]

satisfies

\[
\boxed{\mathbb J^2=I.}
\]

**Status:** `PROVED_HERE`.

Crucially, no relation of the form

\[
R_0SR_0=S^{-1}
\]

or

\[
[R_0,S]=0
\]

has been assumed.

**Status:** `PROVED_HERE` as a logical fact about the construction.

Hence the sheet involution is compatible with an arbitrary nontrivial scattering map `S` on the patch.

---

## 5. Boundary representation of the same deck

For incoming asymptotic data `a`, the plus solution is

\[
\boxed{z_+(a)=W_{in}a.}
\]

Its Janus partner under the cross-Moller deck is

\[
\boxed{
z_-(a)
=\mathscr J_{+-}z_+(a)
=W_{out}R_0a.
}
\]

**Status:** `PROVED_HERE`.

Thus the relation is particularly simple at the two opposite asymptotic boundaries:

\[
\boxed{
a_-^{out}=R_0a_+^{in}.}
\]

The remaining asymptotic data follow dynamically:

\[
\boxed{
a_+^{out}=Sa_+^{in},}
\]

\[
\boxed{
a_-^{in}=S^{-1}R_0a_+^{in}.}
\]

**Status:** `PROVED_HERE`.

Equivalently, define boundary arrows

\[
\boxed{
J_{in\to out}=SR_0,
\qquad
J_{out\to in}=R_0S^{-1}.
}
\]

They are mutual inverses:

\[
\boxed{
J_{out\to in}J_{in\to out}=I.
}
\]

**Status:** `PROVED_HERE`.

This is the cleanest form of the candidate: Janus is an involution of the **two-boundary groupoid**, not a requirement that one local equal-time transformation act identically at both boundaries.

**Status:** `CONJECTURE` as physical Janus interpretation; algebraic statement is `PROVED_HERE`.

---

## 6. Why the five-graviton no-go does not apply

A one-sided self-map can also be defined,

\[
\boxed{
R_{in}^{int}
=W_{in}R_0W_{in}^{-1}.
}
\]

It is an exact anti-symplectic reversing involution on the scattering patch.

**Status:** `PROVED_HERE` under existence of `W_in`.

But its action on outgoing data is not generally `R0`. Since

\[
S=W_{out}^{-1}W_{in},
\]

the outgoing grading is

\[
\boxed{
R_{out}=SR_0S^{-1}.
}
\]

**Status:** `PROVED_HERE`.

Therefore

\[
R_{out}=R_0
\]

only if the scattering map commutes with the free grading.

**Status:** `PROVED_HERE`.

The previous hard five-graviton no-go excluded an exact stationary reversing symmetry obtained by a dressing that remains asymptotically the same `R0` on the hard sector in the required two-sided sense. The Moller construction is only asymptotically trivial relative to its chosen boundary; at the opposite boundary it is dressed by `S`.

**Status:** `PROVED_HERE` as a scope comparison with the prior theorem.

Consequently a nonzero tree five-graviton amplitude does **not** have to vanish. It simply contributes to the nonlinear difference

\[
\boxed{R_{out}-R_0.}
\]

**Status:** `PROVED_HERE` structurally; the explicit previous `M5 != 0` benchmark remains prior `PROVED_HERE`.

This is the first construction in the project that simultaneously provides an exact sheet involution on the scattering patch and leaves the nontrivial GR S-matrix unconstrained.

---

## 7. Exact charge grading

Let `Q` be a conserved asymptotic charge whose free and interacting representatives are intertwined by both Moller maps:

\[
Q\circ W_{in}=Q_0,
\qquad
Q\circ W_{out}=Q_0.
\]

**Status:** `KNOWN_THEOREM` for a symmetry charge preserved by the scattering dynamics on the chosen patch.

Suppose

\[
Q_0\circ R_0=\epsilon_Q Q_0,
\qquad
\epsilon_Q=\pm1.
\]

Then

\[
\begin{aligned}
Q\circ\mathscr J_{+-}
&=Q_0R_0W_{in}^{-1}\\
&=\epsilon_QQ_0W_{in}^{-1}\\
&=\epsilon_QQ.
\end{aligned}
\]

Thus

\[
\boxed{Q\circ\mathscr J_{+-}=\epsilon_QQ.}
\]

**Status:** `PROVED_HERE`.

For the tested JSG/Poincare grading,

\[
\boxed{
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
}
\]

**Status:** `PROVED_HERE` conditionally on the hard/asymptotic Moller maps preserving the corresponding charges; the grading itself is prior `SOURCE_JANUS` / `PROVED_HERE` in the project.

The important point is that local outgoing radiative data may be transformed by the dressed operator `SR0S^-1` while the conserved charge grading remains exactly the simple JSG one.

**Status:** `PROVED_HERE`.

---

## 8. Linear Janus tangent is recovered

Assume the Moller maps are tangent to the identity at the vacuum,

\[
DW_{in}|_0=DW_{out}|_0=I.
\]

**Status:** `KNOWN_THEOREM` / standard perturbative normalization of wave operators.

Then

\[
\boxed{
D\mathscr J_{+-}|_0=R_0.
}
\]

**Status:** `PROVED_HERE`.

Hence on the physical radiative tangent

\[
\boxed{\delta q_-=-\delta q_+}
\]

after the usual fold, while the gauge block must still be treated through the one-Diff frame/deck construction.

**Status:** `PROVED_HERE` on the reduced physical hard block; gauge completion remains separate.

So the scattering construction preserves the required linear Janus source sign without postulating a second negative kinetic spin-2.

---

## 9. Common/relative reconstruction from opposite boundary prescriptions

The previous project notes introduced retarded/advanced own-time reconstruction as a possible nonlinear rule. The cross-Moller construction shows where that rule comes from.

At perturbative order `n`, let the already-constructed lower-order fields produce an effective source

\[
S_n
\]

with established folded grading

\[
S_n^- =\epsilon_n S_n^+,
\qquad
\epsilon_n=\pm1
\]

on the tested block.

Let

\[
h_n^+=G_RS_n,
\qquad
h_n^-=\epsilon_nG_AS_n,
\]

where the minus own-time retarded prescription folds to the advanced prescription on the plus orientation.

**Status:** prior `CONJECTURE` as full nonlinear completion rule; it is the perturbative Green representation naturally associated with the cross incoming/outgoing boundary construction.

Then

\[
\boxed{
C_n
=\frac12(G_R+\epsilon_nG_A)S_n,
}
\]

\[
\boxed{
R_n
=\frac12(G_R-\epsilon_nG_A)S_n.
}
\]

**Status:** `PROVED_HERE` algebraically.

---

## 10. 2PM: common principal-value sector is recovered

At 1PM the physical perturbation is odd. Therefore the quadratic Einstein source is even:

\[
\boxed{\epsilon_2=+1.}
\]

**Status:** prior `PROVED_HERE`.

Hence

\[
\boxed{
C_2=\frac12(G_R+G_A)S_2,
}
\]

\[
\boxed{
R_2=\frac12(G_R-G_A)S_2.
}
\]

**Status:** `PROVED_HERE`.

For a scalar homological denominator `D`, with

\[
K_\pm(D)=\frac1{D\pm i0},
\]

the Sokhotski-Plemelj identities give

\[
\boxed{
\frac12(K_++K_-)=\operatorname{PV}\frac1D,
}
\]

\[
\boxed{
\frac12(K_+-K_-)=-i\pi\delta(D).
}
\]

**Status:** `KNOWN_THEOREM`.

For the full Lorentzian wave operator the exact retarded/advanced prescription is `D +/- i0 k0`; the simplified `D +/- i0` formula applies after fixing the relevant frequency-sign/homological channel.

**Status:** `KNOWN_THEOREM` / convention clarification.

Thus the even 2PM common reconstruction is the principal-value/time-symmetric inverse, while the relative correction is purely on-shell.

**Status:** `PROVED_HERE` on the fixed frequency channel.

The previous explicit hard Einstein calculation showed that the real nonzero three-wave resonant TT source vanishes. Therefore the hard on-shell part of `R_2` vanishes on that tested channel, while the nonresonant PV common part survives.

**Status:** prior `PROVED_HERE` + present synthesis.

This reproduces exactly the previously found pattern

\[
\boxed{
\text{odd 1PM}\quad\to\quad\text{forced common even 2PM}
}
\]

without adding a second homogeneous graviton.

---

## 11. 3PM: the history/on-shell sector turns on

On the tested branch, the effective cubic source is odd:

\[
\boxed{\epsilon_3=-1.}
\]

**Status:** prior `PROVED_HERE` through 3PM.

Then

\[
\boxed{
C_3
=\frac12(G_R-G_A)S_3,
}
\]

\[
\boxed{
R_3
=\frac12(G_R+G_A)S_3.
}
\]

**Status:** `PROVED_HERE`.

Therefore the common block is now the causal/on-shell difference and the relative block the principal-value/time-symmetric part.

**Status:** `PROVED_HERE` on the same perturbative Green assumptions.

This is exactly the odd/even interchange previously recorded in the oriented-Green note.

The Moller construction therefore upgrades that pattern from a free-standing prescription to the natural boundary decomposition of incoming and outgoing wave maps.

**Status:** `PROVED_HERE` as structural identification; all-order extension remains `CONJECTURE`.

---

## 12. Operator-valued grading interpretation

The earlier simplified operator was

\[
\mathcal K_\Gamma
=\frac12(K_+I+K_-\Gamma),
\qquad
\Gamma^2=I.
\]

On an eigenblock `Gamma v=epsilon v`, it selects a half-sum or half-difference of the two boundary prescriptions.

The Moller construction identifies those two kernels with the infinitesimal incoming/outgoing wave-operator prescriptions.

**Status:** `PROVED_HERE` as the perturbative interpretation.

Thus the earlier result

\[
\Gamma=+1\Rightarrow \operatorname{PV}(1/D),
\qquad
\Gamma=-1\Rightarrow -i\pi\delta(D)
\]

is not an arbitrary analytic trick: it is the spectral decomposition of the two-boundary Moller pair.

**Status:** `PROVED_HERE` in the scalar denominator model.

The warning remains: the actual nonlinear grading is operator-valued and history-dependent. It must not be replaced by a global scalar `(-1)^n` without proof.

**Status:** prior `REFUTED` / `CONJECTURE` scope.

---

## 13. Symplectic character of the oriented two-boundary exchange

Each cross-sheet arrow is anti-symplectic with respect to the same-sign canonical forms on the individual scattering spaces.

Now consider the doubled oriented boundary phase space

\[
\mathcal P_\partial
=\mathcal P_{in}\times\mathcal P_{out}
\]

with the standard orientation-weighted form

\[
\boxed{
\Omega_\partial
=\Omega_{in}-\Omega_{out}.
}
\]

Define the exchange

\[
\mathbb J_\partial(a,b)
=(R_0S^{-1}b,SR_0a).
\]

Since both component arrows are anti-symplectic,

\[
\boxed{
\mathbb J_\partial^*\Omega_\partial
=\Omega_\partial.
}
\]

**Status:** `PROVED_HERE`.

So the same construction is:

- anti-symplectic as an arrow between individual boundary phase spaces;
- symplectic as an exchange of the oppositely oriented two-boundary phase space.

This is compatible with the project's repeated observation that bulk/fold symplectic character and boundary/orientation character need not be represented by one global sign.

**Status:** `PROVED_HERE`.

---

## 14. What this construction actually achieves

Under the scattering assumptions, the cross-Moller deck provides simultaneously:

1. one asymptotic gravitational phase space;
2. two solution/metric readouts obtained from one asymptotic datum;
3. exact two-sheet involutivity;
4. anti-symplectic reversing sheet arrows;
5. no second independent graviton data;
6. exact inherited `P odd / J even` charge grading;
7. compatibility with an arbitrary nontrivial `S`;
8. the previously observed 2PM/3PM `PV` versus on-shell `delta` pattern.

**Status:** `PROVED_HERE` under the existence/intertwining assumptions on the hard Moller maps.

This is the strongest constructive completion result obtained after the same-slice no-go sequence.

It is nevertheless a **solution-space/scattering construction**, not yet a covariant local action.

---

## 15. Remaining action/variation obstruction

The map `W_in` is defined through a past asymptotic condition and `W_out` through a future asymptotic condition. Consequently the physical readout pair

\[
\boxed{
g_+[a]=g[W_{in}a],
\qquad
g_-[a]=\tau^*g[W_{out}R_0a]
}
\]

is intrinsically two-boundary/history dependent.

**Status:** `PROVED_HERE` by construction.

Inserting such readouts naively into an ordinary one-history action does not automatically preserve the same incoming/outgoing prescription under variation; the previous retarded-adjoint theorem warns that one-sided causal kernels acquire the opposite adjoint prescription under the standard variational pairing.

**Status:** prior `PROVED_HERE`; applicability to the full nonlinear Moller map is `CONJECTURE` and must be checked.

Therefore this note does **not** claim an action completion.

The next decisive problem is to find a variational principle naturally defined on the oriented two-boundary scattering relation, or to prove that no such principle can reproduce the required classical chain-rule source without the previously found ket-bra/sign cancellation analogue.

**Status:** `CONJECTURE / OPEN`.

---

## 16. Hard/soft and stationary limitations

Ordinary Moller maps are subtle for massless long-range gravity because of Coulomb tails, infrared dressing, BMS charges and memory.

**Status:** `KNOWN_THEOREM` / standard limitation of naive asymptotic scattering.

This note therefore applies only to the hard/IR-controlled perturbative scattering patch.

The stationary Schwarzschild/Kerr charge sector is not contained in the simple radiative wave-operator construction. It must remain a separately graded boundary/Coulomb block and be glued to the hard scattering deck by asymptotic matching.

**Status:** prior project architecture + `CONJECTURE` for the gluing.

Likewise the BMS soft block has the previously established different canonical grading and cannot be assigned the hard anti-symplectic sign blindly.

**Status:** prior `PROVED_HERE` / `REFUTED` uniform grading.

---

## 17. New P0

The classical vacuum hard sector now has a serious relational candidate. The next falsifier is the **variational two-boundary problem**, not another same-slice auxiliary.

Construct a classical oriented boundary functional `I[a_in,b_out]` or generating functional for the scattering Lagrangian relation such that:

1. its stationary relation is the GR scattering map `b=Sa`;
2. the Janus boundary exchange is
   \[
   (a,b)\mapsto(R_0S^{-1}b,SR_0a);
   \]
3. the two metric readouts are `W_in a` and `W_out R0 a`;
4. varying two independent matter sectors through those readouts yields the desired linear source `T_+-T_-`, not the previously refuted `T_++T_-` sign;
5. no second propagating spin-2 or extra matter identification appears;
6. the oriented symplectic form and boundary terms are explicit;
7. hard five-graviton scattering remains nonzero;
8. only after this passes, attempt Coulomb/BMS and FLRW matching.

If every ordinary two-boundary variational principle again produces the wrong source sign, then the surviving Moller deck will remain a mathematically coherent **solution pairing** but not a dynamical Born-Janus completion with two independent matter sectors.

**Status:** research program / `CONJECTURE`.