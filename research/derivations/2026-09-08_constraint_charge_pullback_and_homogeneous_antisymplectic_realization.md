# Constraint-charge pullback and homogeneous anti-symplectic realization

**Date:** 2026-09-08

## Purpose

The preceding DOF audit corrected the homogeneous counting: the strictly isotropic ADM gravitational sector contains **one** canonical pair before the scalar constraint, not an independent clock pair plus an independent relative gravitational pair.

This note asks the next concrete question:

> can the full one-parameter Janus FLRW family nevertheless be encoded by a **single universal matter-independent readout on that same gravitational pair**, without adding a second gravitational pair?

The answer is yes at the homogeneous constrained-mechanics level, provided the readout is allowed to depend on the existing homogeneous gravitational momentum in a very specific way.

The key mechanism is a **constraint-charge pullback**.  The conserved Janus family label `E`, which made a universal configuration-only map impossible, is reconstructed on shell from the existing gravitational momentum through the parent scalar constraint.  The fixed-`E` orbit embedding `F_E(a)` can then be converted into a single phase-space function

\[
\boxed{b=B(a,p):=F_{\mathcal E_G(a,p)}(a).}
\]

This is a universal gravitational phase-space readout: it contains no new canonical pair and no explicit matter variable.  Along the scalar constraint surface, `\mathcal E_G(a,p)=E`, so it reduces exactly to the required `F_E`.

Under an additional PT-exchange hypothesis on the target sheet flows, the construction also admits a local involutive anti-symplectic sheet map.  This is a genuine constructive homogeneous PASS, but **not** yet a full Born--Janus completion: the required momentum dependence is a zero-mode/global construction, and its local Diff/HDA lift remains open.

---

## 1. Source target

For a regular autonomous Janus homogeneous branch write

\[
\boxed{\dot a=v_+(a;E),\qquad \dot b=v_-(b;E),}
\]

with one conserved global family label `E`.

Status: `SOURCE_JANUS` for the dust/radiation examples; autonomous notation is a rewrite.

For the dust equations audited previously,

\[
\boxed{
v_+(a;E)=c_+\sqrt{-k_+-\mu_+E/a},
\qquad
v_-(b;E)=c_-\sqrt{-k_-+\mu_-E/b},
}
\]

with `\mu_\pm>0`.

Status: `SOURCE_JANUS`.

For each fixed `E` and synchronization leaf, define the orbit embedding by

\[
\boxed{b=F_E(a)}
\]

satisfying

\[
\boxed{
\partial_aF_E(a)
=\sigma\frac{v_-(F_E(a);E)}{v_+(a;E)},
\qquad \sigma=\pm1.
}
\]

Status: previous `PROVED_HERE`.

The previous configuration-only universality theorem showed that `F_E` cannot be independent of `E` on an open dust/radiation family.

Status: previous `REFUTED` claim / `PROVED_HERE` theorem.

---

## 2. One parent gravitational pair and a charge estimator

Take one homogeneous gravitational canonical pair

\[
\boxed{(a,p),\qquad \{a,p\}=1.}
\]

Status: canonical chart choice.

Assume the parent homogeneous scalar constraint can be solved locally for the single Janus family charge as a gravitational phase-space function,

\[
\boxed{E=\mathcal E_G(a,p),}
\]

on the regular branch.

Status: assumption / local solvability condition.

This is exactly what happens in an ordinary one-pair Friedmann constraint: the gravitational momentum stores the integration constant fixed by the matter charge.

For example, in a convenient normalization,

\[
C_G(a,p)=-\frac{p^2}{12a}-3ka,
\qquad
C=C_G+\sigma_EE\approx0,
\]

implies

\[
\boxed{
E=\mathcal E_G(a,p)
=\frac1{\sigma_E}\left(\frac{p^2}{12a}+3ka\right).
}
\]

Status: `PROVED_HERE` for this minisuperspace normalization.

The exact numerical coefficient is convention-dependent and is not used below.

---

## 3. Universal constraint-charge pullback readout

Define

\[
\boxed{
B(a,p):=F_{\mathcal E_G(a,p)}(a).
}
\]

Status: construction.

`B` depends only on the existing gravitational phase-space state `(a,p)` and on fixed theory data entering the family `F_E`; no second gravitational pair is introduced.

Status: `PROVED_HERE`.

On the scalar constraint surface labelled by the conserved charge `E`,

\[
\mathcal E_G(a,p)=E,
\]

hence

\[
\boxed{B(a,p)=F_E(a)=b.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: a global-charge-labelled fixed-}E\texttt{ orbit family can be converted locally into one universal matter-independent gravitational phase-space readout, provided the scalar constraint reconstructs }E\texttt{ from the existing gravitational pair.}
}
\]

This corrects the earlier statement that an `E`-labelled escape **necessarily** violates matter-independence of the metric reconstruction.

Thus

\[
\boxed{
\texttt{REFUTED: every }F_E\texttt{ realization must contain explicit matter dependence in the metric readout.}
}
\]

Status: `REFUTED` at the homogeneous constrained-mechanics level.

The price is phase-space/momentum dependence.

---

## 4. Exact target evolution with no second pair

Along a parent solution, `E` is conserved, so

\[
\frac{d}{dt}\mathcal E_G(a(t),p(t))=0
\]

on shell.

Status: assumption that `E` is the conserved scalar-constraint family label; `SOURCE_JANUS` for conservation and standard constrained dynamics for its pullback.

Therefore

\[
\dot b
=\frac{d}{dt}F_E(a)
=\partial_aF_E(a)\dot a.
\]

Status: `PROVED_HERE`.

If the parent plus readout obeys

\[
\dot a=v_+(a;E),
\]

then by the defining orbit equation,

\[
\boxed{
\dot b
=\sigma v_-(b;E).
}
\]

Status: `PROVED_HERE`.

Hence a **single** parent constrained gravitational pair reproduces both first-order target histories exactly on the chosen branch.

Status: `PROVED_HERE` at the homogeneous constrained-mechanics level.

The second history is a readout of the same state, not an independent Cauchy datum.

Status: `PROVED_HERE`.

---

## 5. Why momentum dependence is not optional for the open family

Let

\[
A:=\log a,
\qquad
B_\ell:=\log b,
\]

and define

\[
T=\frac12(A+B_\ell),
\qquad
R=\frac12(A-B_\ell).
\]

Then exactly

\[
\boxed{
\{T,R\}=-\frac12\{A,B_\ell\}.
}
\]

Status: `PROVED_HERE`.

If both readouts are globally configuration-only functions of the same single homogeneous coordinate, then

\[
\{A,B_\ell\}=0,
\]

so `(T,R)` cannot be local coordinates on the two-dimensional parent pair and a universal algebraic relation `b=F(a)` follows.

Status: `PROVED_HERE`.

That is precisely the class already excluded for an open Janus `E` family.

Status: previous `REFUTED` theorem.

For the charge-pullback readout,

\[
B(a,p)=F_{\mathcal E_G(a,p)}(a),
\]

we have

\[
\boxed{
\{a,b\}
=\partial_pB
=(\partial_EF_E)(a)\,\partial_p\mathcal E_G(a,p).
}
\]

Status: `PROVED_HERE`.

Therefore, wherever

\[
\partial_EF_E\neq0,
\qquad
\partial_p\mathcal E_G\neq0,
\]

the two readouts have nonzero phase-space Jacobian.

Status: `PROVED_HERE`.

Since an `E`-independent `F_E` on an open family was already excluded, `\partial_EF_E` cannot vanish identically over that family.

Status: `PROVED_HERE`.

Thus the very parameter dependence that obstructed the configuration-only construction supplies the phase-space rank needed by the one-pair construction.

Status: `PROVED_HERE`.

---

## 6. Interpretation in the project's FP language

The canonical architecture distinguishes:

1. physical horizontal momentum dependence of a reduced spatial readout, which is strongly constrained;
2. vertical/gauge momentum dependence generated by the full FP/reference-leaf extension, which is allowed and in fact required for equivariance.

Status: current architecture / previous `PROVED_HERE`.

The homogeneous isotropic gravitational pair is itself tied to the scalar gauge orbit before reduction.  Consequently the momentum dependence in

\[
B(a,p)=F_{\mathcal E_G(a,p)}(a)
\]

may be interpreted as a candidate **vertical zero-mode dependence**, not automatically as a new reduced physical momentum dependence.

Status: `CONJECTURE` until the construction is explicitly obtained from the reference-leaf FP extension.

This is the minimal compatibility hypothesis to test next.

---

## 7. Local sheet exchange from the readout map

Assume

\[
\boxed{\{a,b\}\neq0.}
\]

Then

\[
\Phi:z\mapsto(a(z),b(z))
\]

is a local coordinate map on the two-dimensional gravitational pair.

Status: `KNOWN_THEOREM` / inverse function theorem in symplectic coordinates.

Let `S(a,b)=(b,a)` be the coordinate swap and define

\[
\boxed{
j:=\Phi^{-1}\circ S\circ\Phi.
}
\]

Status: construction.

Then automatically

\[
\boxed{j^2=I,}
\]

and

\[
\boxed{a\circ j=b,\qquad b\circ j=a.}
\]

Status: `PROVED_HERE`.

Thus the one-pair charge-pullback construction admits a local involutive **sheet-exchange diffeomorphism** whenever the readout Jacobian is nonzero.

Status: `PROVED_HERE`.

Anti-symplecticity is an additional condition, not automatic.

---

## 8. Exact anti-symplecticity test

Write

\[
\boxed{K(a,b):=\{a,b\}}
\]

in the local readout coordinates.

The symplectic form is proportional to

\[
\Omega=K(a,b)^{-1}\,db\wedge da
\]

up to the fixed orientation convention.

Status: `PROVED_HERE`.

Under the swap `S(a,b)=(b,a)`,

\[
S^*\Omega
=-K(b,a)^{-1}\,db\wedge da.
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
j^*\Omega=-\Omega
\quad\Longleftrightarrow\quad
K(b,a)=K(a,b).
}
\]

Status: `PROVED_HERE`.

Equivalently, in common/relative variables, this is the already derived condition that `{T,R}` be even under `R\to-R`.

Status: previous/current `PROVED_HERE`.

This is now a concrete homogeneous selector on the charge-pullback family.

---

## 9. PT-exchange condition on the target flows

Consider the stronger target symmetry

\[
\boxed{
v_-(x;E)=v_+(x;-E)
}
\]

after the appropriate exchange of sheet-labelled constants (`c_+\leftrightarrow c_-`, `k_+\leftrightarrow k_-`, `\mu_+\leftrightarrow\mu_-`).

Status: `PROVED_HERE` as an algebraic property of the displayed Janus dust pair **conditional on** treating `E` as odd under the sheet/PT exchange.

The identification of the cosmological conserved scalar `E` with a JSG/PT-odd energy charge is **not yet source-proved here**.

Status: `CONJECTURE`.

Let the synchronization function obey

\[
\boxed{\Delta\tau(-E)=-\Delta\tau(E).}
\]

Status: completion condition / `CONJECTURE` as a physical synchronization rule.

Then the target time-of-flight relation implies

\[
\boxed{
F_{-E}(F_E(a))=a.
}
\]

Status: `PROVED_HERE` under the PT-exchange and odd-synchronization assumptions.

Therefore in coordinates `(a,E)` the sheet map is

\[
\boxed{
j:(a,E)\mapsto(F_E(a),-E),
}

and is involutive.

Status: `PROVED_HERE` under the same assumptions.

This realizes the desired charge grading without a second gravitational pair.

---

## 10. Anti-symplecticity from PT-exchanged time of flight

Choose the normalization of the parent one-pair constraint so that on shell

\[
\boxed{\{a,\mathcal E_G\}=v_+(a;E).}
\]

Status: admissible local constraint/lapse normalization; `KNOWN_THEOREM` that a regular one-dimensional constrained flow can be rescaled locally.

The implicit orbit equation is

\[
\mathcal T_-(b;E)-\mathcal T_+(a;E)=\Delta\tau(E).
\]

Differentiation with respect to `E` gives

\[
\boxed{
\partial_EF_E(a)
=v_-(b;E)
\left[
\Delta\tau'(E)
+\partial_E\mathcal T_+(a;E)
-\partial_E\mathcal T_-(b;E)
\right].
}
\]

Status: `PROVED_HERE`.

Hence

\[
\boxed{
K(a,b)=\{a,b\}
=v_+(a;E)v_-(b;E)
\left[
\Delta\tau'(E)
+\partial_E\mathcal T_+(a;E)
-\partial_E\mathcal T_-(b;E)
\right].
}
\]

Status: `PROVED_HERE`.

Under

\[
v_-(x;E)=v_+(x;-E),
\]

and

\[
\mathcal T_-(x;E)=\mathcal T_+(x;-E)
\]

with compatible integration constants, while `\Delta\tau` is odd and therefore `\Delta\tau'` even, the right-hand side is invariant under

\[
(a,b,E)\mapsto(b,a,-E).
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{K(b,a)=K(a,b)}
\]

and consequently

\[
\boxed{j^*\Omega=-\Omega.}
\]

Status: `PROVED_HERE` under the PT-exchange, charge-oddness, synchronization and regularity assumptions.

This provides a local exact anti-symplectic one-pair realization of the homogeneous target family.

Status: `PROVED_HERE` conditionally.

---

## 11. What this actually solves

The construction proves that the following combination is **not** a homogeneous no-go:

\[
\boxed{
\text{one gravitational pair}
+\text{open }E\text{ family}
+\text{two FLRW readouts}
+\text{local sheet involution}.
}
\]

Status: `PROVED_HERE` at constrained-mechanics level.

With the PT-exchange assumptions, even exact anti-symplecticity can be achieved locally.

Status: conditional `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: reproducing an open Janus FLRW family necessarily requires a second homogeneous gravitational canonical pair.}
}
\]

Status: `REFUTED`.

The earlier universal configuration-only no-go remains fully valid; the escape is specifically the existing momentum/charge direction of the one constrained pair.

Status: scope preservation.

---

## 12. What remains open and dangerous

The charge-pullback readout is generally momentum-dependent and global/zero-mode in character.

Status: `PROVED_HERE` from its construction.

The full field-theory architecture allows momentum dependence only in a tightly controlled vertical FP/reference-leaf sense.  It is not yet shown that

\[
B(a,p)=F_{\mathcal E_G(a,p)}(a)
\]

is the homogeneous truncation of the already fixed reference-leaf geometric extension.

Status: `OPEN`.

Nor is it shown that a full local or quasilocal field-theory analogue of `\mathcal E_G` exists without introducing forbidden matter dependence or violating HDA locality.

Status: `OPEN`.

In a generic inhomogeneous spacetime, the cosmological global charge `E` is not replaced automatically by a local scalar function of gravitational canonical data.

Status: `PROVED_HERE` as a scope limitation.

Therefore the next decisive test is **not** another arbitrary minisuperspace fit.  It is:

\[
\boxed{
\text{Does the reference-leaf/full-FP extension generate exactly the required zero-mode charge-pullback momentum dependence?}
}
\]

Status: `OPEN`.

If yes, the finite-amplitude homogeneous Janus branch fits naturally inside the existing one-parent architecture.

Status: `CONJECTURE`.

If no, then the minimal surviving escape is a genuinely global charge-labelled reconstruction/section, which must be justified as a superselection/boundary structure rather than a local field.

Status: `CONJECTURE`.

---

## Claim-status summary

- `PROVED_HERE`: if the scalar constraint reconstructs the conserved family label as `E=E_G(a,p)`, then `B(a,p)=F_{E_G(a,p)}(a)` is one universal gravitational phase-space readout reproducing all fixed-`E` orbit embeddings.
- `REFUTED`: every `F_E` construction necessarily requires explicit matter dependence in the metric readout.
- `PROVED_HERE`: along the constraint flow the charge-pullback readout reproduces the target minus evolution with no second gravitational Cauchy datum.
- `PROVED_HERE`: `{a,b}=(partial_E F_E)(partial_p E_G)` in the canonical `(a,p)` chart.
- `PROVED_HERE`: the `E` dependence that defeated universal configuration-only embedding generically supplies nonzero phase-space rank.
- `PROVED_HERE`: nonzero `{a,b}` gives a local involutive sheet-exchange map by conjugating coordinate swap.
- `PROVED_HERE`: that sheet map is anti-symplectic iff `K(a,b)={a,b}` is symmetric under sheet swap.
- `CONJECTURE`: the Janus cosmological `E` is the appropriate PT/JSG-odd charge.
- `PROVED_HERE` conditional on PT exchange and odd synchronization: `j(a,E)=(F_E(a),-E)` is involutive.
- `PROVED_HERE` conditional on the same assumptions and regular normalization: the sheet map is anti-symplectic.
- `REFUTED`: an open Janus FLRW family necessarily requires a second homogeneous gravitational canonical pair.
- `OPEN`: derive the charge-pullback readout from the fixed reference-leaf/full-FP extension rather than inserting it by minisuperspace design.
