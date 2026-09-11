# Smooth dust+radiation transition — projective charge collapse, mixed relational equation, and persistence of the relative phase modulus

**Date:** 2026-09-11

## Executive result

This pass starts from two ingredients whose status is already controlled:

1. **SOURCE_JANUS:** in the published homogeneous models, dust and radiation contribute with the expected `a^{-3}` and `a^{-4}` conservation powers, with the pure-radiation cross factor `V=b/a`, `W=a/b` and pure-dust `V=W=1`.
2. **PROVED_HERE:** the projective inverse-coframe source Jacobian gives, for an isotropic dust+radiation mixture,

\[
\frac{\rho_X}{J}=\rho_m+\Omega\rho_r,
\qquad
\frac{p_X}{J}=\Omega\frac{\rho_r}{3},
\qquad
\Omega=\frac ba,
\qquad
J=\left(\frac ba\right)^3.
\]

The first new result is a striking exact cancellation.  If the minus-sector own-sheet conserved charges are

\[
M_-:=\rho_{m,-}b^3,
\qquad
R_-:=\rho_{r,-}b^4,
\]

then the cross density entering the plus parent equation is

\[
J\left(\rho_{m,-}+\Omega\rho_{r,-}\right)
=rac{M_-}{a^3}+\frac{R_-}{a^4}.
\]

So the `b` dependence cancels completely.  Likewise, by sheet exchange, the reverse cross density becomes

\[
\frac{M_+}{b^3}+\frac{R_+}{b^4}.
\]

Therefore the smooth mixed-fluid projective completion does **not** require an era switch and does **not** produce an arbitrary mixed function of both scale factors in the homogeneous source.  It collapses to the same two conserved charge combinations evaluated on the receiving sheet.

In normalized open-FLRW notation this motivates the mixed first-integral benchmark

\[
\boxed{
\dot a^2=1-\frac{L}{a}-\frac{K}{a^2},
\qquad
\dot b^2=1+\frac{L}{b}+\frac{K}{b^2},
}
\]

where `L` is the signed dust charge scale and `K` the signed radiation charge scale.  This is **our completion benchmark**, not a published Janus mixed-era equation.  It has exactly the audited pure limits:

\[
K=0 \Rightarrow \text{dust form},
\qquad
L=0 \Rightarrow \text{radiation form}.
\]

The associated one-parent endpoint relation `b=B(a)` obeys

\[
\boxed{
(B')^2
\left(1-\frac{L}{a}-\frac{K}{a^2}\right)
=
1+\frac{L}{B}+\frac{K}{B^2}.
}
\]

The second new result is negative but precise: **smooth dust+radiation coexistence does not by itself remove the radiation relative-origin modulus.**  Because both first integrals are autonomous, define branch quadratures

\[
\Theta_+(a)=\int^a\frac{dx}{\sqrt{1-L/x-K/x^2}},
\]

\[
\Theta_-(b)=\int^b\frac{dy}{\sqrt{1+L/y+K/y^2}}.
\]

Along any common-time expanding solution,

\[
\frac{d}{dt}\Theta_+(a(t))=1,
\qquad
\frac{d}{dt}\Theta_-(b(t))=1,
\]

hence

\[
\boxed{
\Delta:=\Theta_-(b)-\Theta_+(a)=\text{constant}.
}
\]

Thus the mixed system still carries a **relative phase/origin constant** at the level of the two endpoint trajectories.  A smooth source law alone does not fix it.

This is a genuine predictivity warning for a one-parent completion:

\[
\boxed{
\texttt{REFUTED: smooth dust+radiation interpolation alone uniquely fixes the endpoint modulus.}
}
\]

But it is not yet a second-graviton no-go.  `Delta` may still be fixed by a global deck/Born/source-target boundary condition, or be a derived function of the one parent state rather than an independent Cauchy datum.

The correct next question is therefore sharper:

\[
\boxed{
\text{Can the one-parent geometric anchor impose }\Delta=\Delta[z]\text{ without introducing a new canonical pair?}
}
\]

---

## Iteration 1 — Published homogeneous conservation powers

For dust, the Janus corpus uses conserved combinations proportional to

\[
\rho_m a^3,
\qquad
\bar\rho_m b^3.
\]

For radiation, it uses

\[
\rho_r a^4,
\qquad
\bar\rho_r b^4.
\]

**Status:** `SOURCE_JANUS` for the pure-era formulas.

---

## Iteration 2 — Published pure-era cross coefficients

The 2021 radiative construction gives

\[
V=W=1\quad\text{for dust},
\]

and

\[
V=\frac ba,
\qquad
W=\frac ab
\quad\text{for radiation}.
\]

**Status:** `SOURCE_JANUS`.

---

## Iteration 3 — Projective mixed source law

The inverse-coframe projective metric Jacobian gives

\[
\rho_X/J=\rho+3(\Omega-1)p.
\]

With

\[
\rho=\rho_m+\rho_r,
\qquad p=\rho_r/3,
\]

this becomes

\[
\boxed{\rho_X/J=\rho_m+\Omega\rho_r.}
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 4 — Define own-sheet matter charges

For the minus sector define

\[
M_-:=\rho_{m,-}b^3,
\qquad
R_-:=\rho_{r,-}b^4.
\]

Then

\[
\rho_{m,-}=\frac{M_-}{b^3},
\qquad
\rho_{r,-}=\frac{R_-}{b^4}.
\]

**Status:** `PROVED_HERE` definitions using the pure-component conservation powers.

---

## Iteration 5 — Exact dust cross collapse

The projective four-volume ratio is

\[
J=(b/a)^3.
\]

Therefore

\[
J\rho_{m,-}
=\left(\frac ba\right)^3\frac{M_-}{b^3}
=\frac{M_-}{a^3}.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 6 — Exact radiation cross collapse

For radiation,

\[
J\Omega\rho_{r,-}
=\left(\frac ba\right)^3\left(\frac ba\right)\frac{R_-}{b^4}
=\frac{R_-}{a^4}.
\]

**Status:** `PROVED_HERE`.

This is the algebraic reason the published `V=b/a` factor is structurally special.

---

## Iteration 7 — Full mixed cross density

Adding Iterations 5–6 gives

\[
\boxed{
J(\rho_{m,-}+\Omega\rho_{r,-})
=\frac{M_-}{a^3}+\frac{R_-}{a^4}.
}
\]

**Status:** `PROVED_HERE`.

No residual `b` dependence remains.

---

## Iteration 8 — Reverse-sheet collapse

By sheet exchange, with plus charges

\[
M_+=\rho_{m,+}a^3,
\qquad
R_+=\rho_{r,+}a^4,
\]

the reverse projective source is

\[
\boxed{
J^{-1}(\rho_{m,+}+\Omega^{-1}\rho_{r,+})
=\frac{M_+}{b^3}+\frac{R_+}{b^4}.
}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 9 — Signed global charge combinations

After including the one-parent Janus orientation/sign convention, the receiving plus equation depends on a signed dust combination `M` and signed radiation combination `R`, each divided by the corresponding receiving scale power.

**Status:** `PROVED_HERE` structurally; the exact normalization constants depend on the convention for `chi,c` and are not fixed in this note.

---

## Iteration 10 — No mixed `a,b` source function is required

The source terms can be written in the receiving plus equation as

\[
\frac{M}{a^3}+\frac{R}{a^4},
\]

and in the minus equation as

\[
\frac{M}{b^3}+\frac{R}{b^4}
\]

with the opposite gravitational sign dictated by the branch convention.

**Status:** `PROVED_HERE` at the homogeneous projective source level.

---

## Iteration 11 — Candidate mixed first integrals

Fix the open-FLRW normalization used in the pure benchmark and absorb coupling constants into two parameters `L,K`.  The unique simplest first-integral interpolation compatible with the pure source powers is

\[
\boxed{
\dot a^2=1-L/a-K/a^2,
\qquad
\dot b^2=1+L/b+K/b^2.
}
\]

**Status:** `CONJECTURE` as the coefficient-complete mixed Born--Janus homogeneous evolution until directly derived from the final master action.

Its source-power structure is `PROVED_HERE`.

---

## Iteration 12 — Pure dust limit

At `K=0`,

\[
\dot a^2=1-L/a,
\qquad
\dot b^2=1+L/b.
\]

**Status:** `PROVED_HERE` reduction, matching the structural form of the audited pure-dust Janus first integrals after normalization.

---

## Iteration 13 — Pure radiation limit

At `L=0`,

\[
\dot a^2=1-K/a^2,
\qquad
\dot b^2=1+K/b^2.
\]

**Status:** `PROVED_HERE` reduction, exactly the current normalized radiation benchmark.

---

## Iteration 14 — Mixed accelerations

Differentiating on a nonturning branch gives

\[
\ddot a=\frac{L}{2a^2}+\frac{K}{a^3},
\]

\[
\ddot b=-\frac{L}{2b^2}-\frac{K}{b^3}.
\]

**Status:** `PROVED_HERE` for the candidate first integrals.

---

## Iteration 15 — Relational endpoint equation

If `b=B(a)` along a common-time one-parent trajectory, then

\[
\dot b=B'(a)\dot a.
\]

Hence

\[
\boxed{
(B')^2(1-L/a-K/a^2)
=1+L/B+K/B^2.
}
\]

**Status:** `PROVED_HERE` conditional on Iteration 11.

---

## Iteration 16 — Local endpoint representability

Where the radicands are positive and nonzero, the first-order equation can be solved locally for

\[
B'=\pm\sqrt{\frac{1+L/B+K/B^2}{1-L/a-K/a^2}}.
\]

Standard local ODE theory gives a local solution through each regular boundary value.

**Status:** `KNOWN_THEOREM` + application `PROVED_HERE`.

Therefore smooth coexistence does not by itself force a second homogeneous canonical pair.

---

## Iteration 17 — Define plus branch time quadrature

On the expanding plus branch define

\[
\Theta_+(a)
:=\int^{a}\frac{dx}{\sqrt{1-L/x-K/x^2}}.
\]

**Status:** definition on a regular interval.

---

## Iteration 18 — Plus quadrature advances with common time

Since

\[
\dot a=+\sqrt{1-L/a-K/a^2},
\]

the chain rule gives

\[
\boxed{\frac d{dt}\Theta_+(a(t))=1.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 19 — Define minus branch time quadrature

On the expanding minus branch define

\[
\Theta_-(b)
:=\int^{b}\frac{dy}{\sqrt{1+L/y+K/y^2}}.
\]

**Status:** definition on a regular interval.

---

## Iteration 20 — Minus quadrature advances with common time

Similarly,

\[
\boxed{\frac d{dt}\Theta_-(b(t))=1.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 21 — Relative phase invariant

Subtracting Iterations 18 and 20,

\[
\frac d{dt}[\Theta_-(b)-\Theta_+(a)]=0.
\]

Therefore

\[
\boxed{\Delta=\Theta_-(b)-\Theta_+(a)=\mathrm{const}.}
\]

**Status:** `PROVED_HERE` for the candidate autonomous mixed first-integral system.

---

## Iteration 22 — Radiation modulus is recovered as a limit

At `L=0`, the quadratures reduce to the already-solved radiation branches

\[
a^2=\tau^2+K,
\qquad
b^2=(\tau+\delta)^2-K,
\]

and `Delta` is the generalized form of the previous relative-origin modulus `delta`.

**Status:** `PROVED_HERE` conceptually; equality of normalization of `Delta` and `delta` depends on the lower integration limits chosen in the quadratures.

---

## Iteration 23 — Smooth transition does not select the phase

The functions `Theta_±` change continuously as both `L` and `K` are present, but the difference `Delta` remains an integration constant.

Thus the smooth coexistence interval does not automatically remove the relative phase.

**Status:** `PROVED_HERE` for the candidate autonomous system.

---

## Iteration 24 — Precise predictivity no-go for source continuity alone

\[
\boxed{
\texttt{REFUTED: smooth dust+radiation source interpolation plus local homogeneous evolution uniquely fixes the endpoint phase.}
}
\]

The minimal missing input is one global/anchored boundary condition relating the two endpoint clocks/branches.

---

## Iteration 25 — This is not yet a second-graviton no-go

A constant `Delta` in a two-output description does not by itself imply a second canonical degree of freedom.  It becomes a forbidden extra gravitational datum only if it can be independently varied while holding the one-parent physical state fixed.

**Status:** `PROVED_HERE` as a DOF distinction.

---

## Iteration 26 — Required one-parent condition

A valid completion must satisfy one of the following:

1. `Delta` is fixed once and for all by the theory/branch;
2. `Delta=Delta[z]` is a derived functional of the one parent state;
3. a global deck/Born/source-target boundary condition fixes it.

What is forbidden is an independent new canonical pair whose coordinate is `Delta`.

**Status:** `PROVED_HERE` architectural requirement.

---

## Iteration 27 — JSG alone still does not fix `Delta`

The currently audited JSG grading constrains discrete transformation properties of charges and generators, but does not supply a scalar cosmological boundary equation for this phase.

**Status:** `PROVED_HERE` relative to the audited JSG corpus; stronger statement `OPEN`.

---

## Iteration 28 — Born/inverse-coframe anchoring is the natural next target

The projective normal interpolation already has an additive inverse-coframe separation `mathcal K`.  A promising selector would relate the homogeneous invariant part of `mathcal K` to `Delta` and then impose a deck/midpoint boundary condition.

**Status:** `CONJECTURE`.

---

## Iteration 29 — Strong falsifier

If two one-parent states with identical parent canonical data `z` and identical matter charges `(M,R)` can support different `Delta` while respecting all source-target graph constraints, then the endpoint map is not a function of the one-parent state.

That would be a true predictivity failure of the declared architecture.

**Status:** `PROVED_HERE` falsification criterion.

---

## Iteration 30 — Strong positive result required

Conversely, deriving

\[
\boxed{\Delta=\mathfrak D[z;M,R]}
\]

from the same source-target Cartan/Holst graph, with no additional canonical pair, would close the homogeneous endpoint ambiguity.

**Status:** `CONJECTURE` target theorem.

---

## Iteration 31 — Lean-ready algebraic core

The following statements are suitable for kernel checking without pretending to formalize the field theory:

- exact projective mixed cross-source collapse;
- pure dust/radiation limits of the mixed first-integral ansatz;
- relational mixed endpoint identity;
- simple algebraic acceleration identities after multiplying away denominators.

**Status:** formalization target.

---

## Iteration 32 — Updated frontier

The radiation-to-dust transition has now taught us two opposite things:

1. **positive:** the projective source Jacobian is much more coherent than an era-switch rule, because conserved dust/radiation charges collapse exactly onto the receiving scale powers;
2. **negative:** this smoothness does not select the remaining relative endpoint phase.

The next P0-E task is therefore not another local source interpolation.  It is to determine whether the source-target/Born/deck geometry fixes the invariant `Delta` without enlarging the gravitational phase space.

---

# Ledger

## `SOURCE_JANUS`
- Pure dust conservation power `rho a^3` and pure radiation power `rho_r a^4`.
- Pure dust `V=W=1` and pure radiation `V=b/a`, `W=a/b` in the audited 2021 construction.

## `PROVED_HERE`
- Projective mixed cross density collapses exactly to `M_-/a^3 + R_-/a^4` in the plus equation and the sheet-exchanged analogue in the minus equation.
- No explicit era switch is needed for the homogeneous source interpolation.
- The mixed relational endpoint equation follows from the candidate first integrals.
- Any autonomous mixed first-integral system of the displayed form retains a constant relative branch phase `Delta`.
- Source continuity alone therefore does not select the endpoint phase.

## `CONJECTURE`
- The coefficient-complete mixed homogeneous first integrals are exactly `dot a^2=1-L/a-K/a^2`, `dot b^2=1+L/b+K/b^2` after normalization.
- The source-target/Born/deck geometry fixes `Delta` as a functional of the one-parent state without a new canonical pair.

## `REFUTED`
- Smooth dust+radiation interpolation alone uniquely fixes the radiation endpoint modulus/relative phase.
