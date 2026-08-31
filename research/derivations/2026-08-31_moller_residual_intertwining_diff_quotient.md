# Moller residual intertwining on the Diff quotient: selection theorem and gauge-independent mixed kernel

**Date:** 2026-08-31

**Purpose.** The two preceding Moller notes established:

1. an exact two-sheet scattering-space deck
   \[
   \mathscr J_{+-}=W_A R_0 W_R^{-1},
   \qquad
   \mathscr J_{-+}=W_R R_0 W_A^{-1};
   \]
2. a same-sign composite-readout action with the linear source `T_+-T_-`;
3. an apparent off-shell ambiguity `Jhat -> Jhat + A E_G` if one specifies only the vacuum solution-space deck;
4. a first nonlinear mixed two-matter kernel built from the time-symmetric Green operator `G_S=(G_R+G_A)/2`.

This pass asks whether the off-shell ambiguity survives once the **defining Moller property itself**, not merely the on-shell scattering map, is imposed on the gauge-reduced history space.

The answer is substantially sharper than in the previous note.

> On the regular hard perturbative quotient, the cross-Moller deck satisfies an exact **Euler-residual anti-intertwining law**
>
> \[
> \boxed{
> \bar E\circ\bar{\mathscr J}_{+-}
> =\Gamma_E\circ\bar E,
> }
> \]
>
> where `Gamma_E=-I` on the reduced physical odd hard block. Together with the incoming/outgoing boundary prescription and uniqueness of the reduced hyperbolic boundary problem, this condition selects the off-shell Moller extension uniquely modulo gauge. The former `A E_G` ambiguity survives **Diff equivariance alone**, but it is excluded by residual intertwining plus the Moller support/boundary condition.

A second result is that quotient equivariance follows from naturality + uniqueness: it need not be imposed independently. Consequently the composite matter action is representative-independent after the minus matter field is co-dressed with the same Diff representative change, and its parent Noether/Bianchi identity follows formally.

Finally, for conserved hard external stresses the first mixed exchange kernel

\[
\langle j_+,G_S j_-\rangle
\]

is independent of the hyperbolic gauge representative because changes of the graviton Green operator are pure-gauge on the conserved source subspace.

This is the strongest classical pass obtained so far for the two-boundary branch. It still does **not** give an ordinary retarded one-slice Cauchy theory, and it does not yet include the BMS/Coulomb/soft sector.

All statuses use the project vocabulary.

---

## 1. Local gauge-reduced history space

Let `F` denote a neighborhood of asymptotically flat gravitational histories around the common Minkowski hard patch and let `G=Diff` denote the parent gauge group restricted to the admissible asymptotic class.

On a regular orbit-type patch, write

\[
\boxed{
\pi:\mathscr F\to\mathscr Q:=\mathscr F/\mathscr G.
}
\]

**Status:** `KNOWN_THEOREM` locally on a regular gauge quotient; singular orbit strata are excluded from the present patch.

The Einstein Euler-Lagrange operator is Diff natural:

\[
E(\varphi^*g)=\varphi^*E(g).
\]

**Status:** `KNOWN_THEOREM`.

After quotienting the gauge degeneracy, denote the reduced Euler map by

\[
\boxed{
\bar E:\mathscr Q\to\mathscr Y_{red}.
}
\]

Here `Y_red` is the reduced residual/source bundle. In a chosen hyperbolic gauge it is represented by the gauge-fixed Einstein operator; different regular gauges give different representatives of the same physical quotient construction on gauge-invariant observables.

**Status:** `KNOWN_THEOREM` under the standard hyperbolizability hypotheses of covariant phase-space / Peierls theory; full nonperturbative GR global existence is not asserted.

---

## 2. Free residual grading

On the reduced hard free field space, let

\[
R_0^2=I
\]

be the previously constructed hard Janus grading.

**Status:** prior `PROVED_HERE`.

Let `D` be the reduced free Euler operator. Define the induced residual grading `Gamma_E` by

\[
\boxed{
D R_0=\Gamma_E D.
}
\]

**Status:** definition.

On the physical odd hard metric block,

\[
R_0h=-h,
\]

so linearity gives

\[
\boxed{
\Gamma_E=-I.
}
\]

**Status:** `PROVED_HERE`.

On gauge/soft/charge blocks the grading need not be the same scalar sign; those blocks remain outside the present hard reduced theorem.

**Status:** scope statement.

---

## 3. Off-shell Moller maps transport the Euler residual

Let the retarded and advanced Moller maps satisfy

\[
\boxed{
\bar E(W_R a)=Da,
\qquad
\bar E(W_A a)=Da,
}
\]

with respectively incoming and outgoing asymptotic identity conditions.

**Status:** prior `PROVED_HERE` as a formal perturbative definition in a fixed hyperbolic gauge; here promoted to the reduced quotient notation conditionally on existence of the quotient maps.

This is stronger than their on-shell property. If `Da=0`, it says they map free solutions to interacting vacuum solutions. If `Da != 0`, they transport the free off-shell residual rather than discarding it.

**Status:** `PROVED_HERE`.

Assume local invertibility on the hard perturbative patch.

**Status:** `CONJECTURE` globally / `PROVED_HERE` formally order by order near the identity.

---

## 4. Exact Euler-residual anti-intertwining of the cross deck

Define on the quotient

\[
\boxed{
\bar{\mathscr J}_{+-}
:=W_A R_0 W_R^{-1}.
}

Take arbitrary `q` in the Moller patch and write

\[
q=W_R a.
\]

Then

\[
\begin{aligned}
\bar E(\bar{\mathscr J}_{+-}q)
&=\bar E(W_A R_0 a)\\
&=D R_0a\\
&=\Gamma_E Da\\
&=\Gamma_E\bar E(W_Ra).
\end{aligned}
\]

Therefore

\[
\boxed{
\bar E\circ\bar{\mathscr J}_{+-}
=\Gamma_E\circ\bar E.
}
\]

**Status:** `PROVED_HERE` exactly under the Moller assumptions.

Similarly,

\[
\boxed{
\bar E\circ\bar{\mathscr J}_{-+}
=\Gamma_E\circ\bar E.
}
\]

**Status:** `PROVED_HERE`.

On the physical odd hard block:

\[
\boxed{
\bar E(\bar{\mathscr J}_{+-}q)
=-\bar E(q).
}
\]

**Status:** `PROVED_HERE`.

This is **not** a stationary symmetry of the Einstein action or Hamiltonian. It is a nonlocal two-boundary conjugation of the Euler residual.

**Status:** `PROVED_HERE` as a structural distinction.

It therefore does not contradict the previous five-graviton no-go against a stationary asymptotically identical reversing symmetry.

**Status:** `PROVED_HERE` by scope comparison.

---

## 5. Explicit 2PM verification

Use the reduced hard expansion from the preceding note,

\[
\boxed{
E(h)=Dh+\frac12B(h,h)+O(h^3),
}

and

\[
\boxed{
\widehat J(h)
=-h-G_SB(h,h)+O(h^3),
}
\]

with

\[
DG_S=I
\]

on the selected nonzero-mode hard Green patch.

**Status:** prior `PROVED_HERE`.

Then

\[
\begin{aligned}
E(\widehat J h)
&=D\left[-h-G_SB(h,h)\right]
+\frac12B(-h,-h)+O(h^3)\\
&=-Dh-B(h,h)+\frac12B(h,h)+O(h^3)\\
&=-Dh-\frac12B(h,h)+O(h^3).
\end{aligned}
\]

Therefore

\[
\boxed{
E(\widehat J h)=-E(h)+O(h^3).
}
\]

**Status:** `PROVED_HERE` by explicit 2PM calculation.

This check fixes the factor that previously appeared as the common principal-value reconstruction and shows that it is precisely what is required by off-shell residual anti-intertwining.

**Status:** `PROVED_HERE`.

---

## 6. Differentiated residual identity

Differentiate

\[
\bar E(\bar J q)=\Gamma_E\bar E(q)
\]

in an arbitrary reduced tangent direction `k`:

\[
\boxed{
D\bar E_{\bar Jq}\circ D\bar J_q[k]
=\Gamma_E\,D\bar E_q[k].
}
\]

**Status:** `PROVED_HERE`.

Denote the reduced Jacobi/Hessian operators by

\[
P_q:=D\bar E_q.
\]

Then

\[
\boxed{
P_{\bar Jq}\,D\bar J_q
=\Gamma_E P_q.
}
\]

**Status:** `PROVED_HERE`.

On the physical odd hard block,

\[
\boxed{
P_{\bar Jq}\,D\bar J_q=-P_q.
}
\]

**Status:** `PROVED_HERE`.

Because `P_q` is the second variation of the reduced action, it is formally self-adjoint on the controlled hard boundary patch. Taking adjoints gives

\[
\boxed{
(D\bar J_q)^\dagger P_{\bar Jq}
=P_q\Gamma_E^\dagger.
}
\]

For `Gamma_E=-I`,

\[
\boxed{
(D\bar J_q)^\dagger P_{\bar Jq}=-P_q.
}
\]

**Status:** `PROVED_HERE`.

This is an exact nonlinear Helmholtz-type consistency relation tying the readout Jacobian to the two gravitational Hessians.

---

## 7. Why Diff equivariance alone does not remove the old off-shell ambiguity

The preceding note observed that if one specifies only the vacuum solution-space deck, then

\[
\widehat J_A[g]
=\widehat J_0[g]+A[g]E[g]
\]

agrees with `J_0` whenever `E[g]=0`.

**Status:** prior `PROVED_HERE`.

Suppose `A` is itself a natural/reduced operator under the admissible Diff action. Then `A E` is also equivariant. Hence the requirement

\[
\widehat J[\varphi^*g]
=\varphi^*\widehat J[g]
\]

by itself does not force `A=0`.

**Status:** `PROVED_HERE`.

On the reduced hard patch an explicit family is obtained by taking, for example,

\[
\boxed{
A=c\,G_S
}
\]

on the physical residual block, with arbitrary constant `c`, modulo the already-fixed tensor identifications and Green zero-mode prescription. `G_S` is natural with respect to the admissible symmetries of the chosen asymptotic hyperbolic patch.

**Status:** `PROVED_HERE` within the reduced hard fixed-boundary structure; no global background-free statement is made.

Therefore the proposition

\[
\boxed{
\text{``Diff equivariance alone uniquely selects the off-shell deck''}
}

is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `REFUTED`.

The selection principle must contain more than covariance.

---

## 8. Moller uniqueness theorem removes the horizontal `A E` ambiguity

### Theorem — residual intertwining + cross-boundary data uniquely select the reduced deck

Assume on a regular hard perturbative quotient patch:

1. `bar E` defines a locally unique gauge-reduced hyperbolic boundary problem for the chosen incoming/outgoing Moller data;
2. `Gamma_E` is fixed;
3. the plus-to-minus cross-boundary condition is fixed, e.g.
   \[
   a_-^{out}=R_0a_+^{in};
   \]
4. two regular maps `J_1,J_2` obey
   \[
   \bar E(J_i q)=\Gamma_E\bar E(q)
   \]
   for every `q` in the patch and have the same prescribed target boundary data.

Then

\[
\boxed{J_1=J_2}
\]

on the quotient patch.

**Proof.** For fixed `q`, both outputs solve the same reduced nonlinear equation

\[
\bar E(y)=\Gamma_E\bar E(q)
\]

with the same boundary data. By local uniqueness of the reduced boundary problem, their quotient classes coincide. Since this holds for every `q`, the maps coincide. `square`

**Status:** `PROVED_HERE` conditional only on assumption 1, which is the standard local uniqueness hypothesis of the selected Moller patch.

Consequently an ambiguity

\[
J_A=J_0+A E
\]

can survive inside the Moller class only if `A E` is a zero-boundary homogeneous gauge variation.

**Status:** `PROVED_HERE`.

After quotienting pure gauge, this is trivial.

**Status:** `PROVED_HERE`.

Thus the previous off-shell underdetermination is sharpened to:

\[
\boxed{
\begin{aligned}
&\text{on-shell scattering deck alone: underdetermined;}\\
&\text{Diff equivariance alone: still underdetermined;}\\
&\text{Moller residual intertwining + boundary support: unique modulo gauge.}
\end{aligned}
}
\]

**Status:** `PROVED_HERE` on the hard perturbative quotient under local Moller uniqueness.

---

## 9. Perturbative uniqueness without invoking full nonlinear PDE theory

The same conclusion can be proved order by order.

Let two retarded Moller maps have expansions

\[
W_R^{(1)}=I+\sum_{n\ge2}w_n,
\qquad
W_R^{(2)}=I+\sum_{n\ge2}\tilde w_n
\]

and satisfy the same residual equation and incoming identity.

Suppose they agree through order `n-1`. At order `n`, their difference

\[
\delta w_n:=\tilde w_n-w_n
\]

satisfies the homogeneous free equation

\[
\boxed{D\,\delta w_n=0}
\]

with zero incoming data.

**Status:** `PROVED_HERE` by subtracting the order-`n` Moller equations.

Uniqueness of the free hyperbolic Cauchy/scattering problem gives

\[
\boxed{\delta w_n=0}
\]

modulo the free gauge kernel already quotiented.

**Status:** `KNOWN_THEOREM` / direct application of linear hyperbolic uniqueness.

Induction gives formal uniqueness to all perturbative orders on the hard patch.

**Status:** `PROVED_HERE`.

The same argument applies to `W_A`, hence to the cross deck.

---

## 10. Equivariance follows from naturality and uniqueness

Let `Phi` denote an admissible parent Diff/deck transformation on the quotient patch and let `Phi_E` be its induced action on residuals. Assume

\[
\boxed{
\bar E(\Phi q)=\Phi_E\bar E(q),
}
\]

\[
\boxed{
\Gamma_E\Phi_E=\Phi_E\Gamma_E,
}
\]

and that the cross-boundary prescription transforms naturally.

**Status:** `KNOWN_THEOREM` for Euler naturality plus a completion assumption for compatibility of the hard boundary grading.

Consider the two outputs

\[
J(\Phi q),
\qquad
\Phi J(q).
\]

The first obeys

\[
\bar E(J(\Phi q))
=\Gamma_E\Phi_E\bar E(q).
\]

The second obeys

\[
\bar E(\Phi J(q))
=\Phi_E\Gamma_E\bar E(q).
\]

These are equal by the commutation assumption, and the two outputs carry the same transformed cross-boundary data.

By the uniqueness theorem,

\[
\boxed{
J(\Phi q)=\Phi J(q)
}
\]

on the quotient.

**Status:** `PROVED_HERE` under the displayed naturality/boundary assumptions.

Therefore Diff equivariance is not an independent tuning condition once the reduced Moller boundary problem is well defined and unique.

**Status:** `PROVED_HERE` conditionally on existence of that quotient problem.

This is the central answer to the previous P0.

---

## 11. Gauge-fixed representatives versus the quotient deck

A hyperbolic gauge is still needed to compute explicit Green kernels such as `G_R`, `G_A`, and `G_S`. Let two regular gauges provide representatives

\[
J^{(\chi)},
\qquad
J^{(\chi')}.
\]

If both solve the same reduced Moller problem, the uniqueness theorem implies

\[
\boxed{
\pi(J^{(\chi)}g)
=\pi(J^{(\chi')}g).
}
\]

**Status:** `PROVED_HERE` conditionally on correct gauge reduction.

Hence the two representatives differ only by a field-dependent gauge transformation on the regular patch:

\[
\boxed{
J^{(\chi')}g
=\varphi[g]^*J^{(\chi)}g.
}
\]

**Status:** `KNOWN_THEOREM` locally for two representatives of the same regular Diff orbit.

This does not mean the metric components of the readout are gauge-independent. The physical object is the quotient class plus the co-dressed matter field.

---

## 12. A quotient-valued metric readout is sufficient for the matter action

Suppose the minus readout is specified only as a Diff orbit

\[
\boxed{[g_-]=\bar J([g_+]).}
\]

Choose any local representative `g_-` and a minus matter representative `psi_-` in the associated bundle over that orbit.

Under a change of section,

\[
g_-\to\varphi^*g_-,
\qquad
\psi_-\to\varphi^*\psi_-.
\]

For a standard minimally coupled matter action,

\[
\boxed{
S_m^-[\varphi^*g_-,\varphi^*\psi_-]
=S_m^-[g_-,\psi_-].
}
\]

**Status:** `KNOWN_THEOREM` / Diff invariance of minimal matter coupling.

Therefore the composite minus matter functional depends only on the quotient readout and the associated matter section, not on the arbitrary hyperbolic gauge representative.

**Status:** `PROVED_HERE`.

This is the history-space counterpart of the earlier `metric + matter co-dressing` theorem.

---

## 13. Parent Noether/Bianchi identity on the quotient

Consider

\[
\boxed{
S_{BJ}
=S_G[g]
+S_m^+[g,\psi_+]
+S_m^-[J[g],\psi_-].
}
\]

Assume the quotient Moller deck is equivariant as in Section 10 and lift an admissible parent Diff to both matter sectors by the appropriate deck/frame transport.

Then

\[
\boxed{\delta_\xi S_{BJ}=0.}
\]

**Status:** `PROVED_HERE` conditionally on the quotient construction.

Writing the Euler derivatives schematically as

\[
\mathcal E_g,
\qquad
\mathcal E_+,
\qquad
\mathcal E_-,
\]

Noether's second theorem gives

\[
\boxed{
\langle\mathcal E_g,\mathcal L_\xi g\rangle
+\langle\mathcal E_+,\mathcal L_\xi\psi_+\rangle
+\langle\mathcal E_-,\mathcal L_{\tau_*\xi}\psi_-\rangle
=0
}
\]

modulo the controlled boundary term.

**Status:** `KNOWN_THEOREM` applied to the present composite action.

On both matter shells,

\[
\mathcal E_+=\mathcal E_-=0,
\]

the parent gravitational chain-rule equation automatically satisfies the corresponding Bianchi/Noether identity.

**Status:** `PROVED_HERE` conditionally on equivariance.

Therefore the explicit KG seagull terms found in the preceding note are not arbitrary counterterms: in a correct representative calculation they must assemble with matter-field response into this exact Ward identity.

**Status:** `PROVED_HERE` structurally.

An explicit component calculation remains a useful check, not a missing logical ingredient for the formal Noether theorem.

---

## 14. Gauge independence of the first mixed conserved-source kernel

At quadratic matter order the previous note obtained

\[
\boxed{
S_{eff,+-}^{(2)}
=\langle j_+,G_Sj_-\rangle.
}
\]

Consider two regular hyperbolic graviton gauges whose symmetric Green representatives differ on the physical source domain by a pure-gauge operator:

\[
\boxed{
G_S'-G_S=K\Lambda+\Lambda^\dagger K^\dagger,
}
\]

where `K` is the linearized gauge generator.

**Status:** `KNOWN_THEOREM` / standard form of gauge-fixing dependence on the gauge-invariant source subspace; precise `Lambda` is gauge-choice dependent.

For linearized gravity,

\[
(K\xi)_{\mu\nu}=2\partial_{(\mu}\xi_{\nu)}.
\]

Its formal adjoint annihilates a conserved symmetric source:

\[
\boxed{
K^\dagger j=0
\quad\Longleftrightarrow\quad
\partial_\mu j^{\mu\nu}=0
}
\]

up to conventional factors.

**Status:** `KNOWN_THEOREM` / integration by parts.

Therefore, for conserved `j_+` and `j_-`,

\[
\begin{aligned}
\Delta S_{eff,+-}^{(2)}
&=\langle j_+,(G_S'-G_S)j_-\rangle\\
&=0.
\end{aligned}
\]

Hence

\[
\boxed{
\langle j_+,G_Sj_-\rangle
}
\]

is independent of the hyperbolic gauge representative on the conserved hard source subspace.

**Status:** `PROVED_HERE`.

For a free KG solution on Minkowski,

\[
\partial_\mu T^{\mu\nu}=0.
\]

**Status:** `KNOWN_THEOREM`.

Thus the quadratic `+/-` KG exchange kernel passes this gauge-representative test when the zeroth-order KG fields are on shell.

**Status:** `PROVED_HERE`.

---

## 15. Full nonlinear KG Ward structure

At higher order the naive flat conservation equation is replaced by the matter Noether identity

\[
\boxed{
\nabla_\mu T^{\mu\nu}
=\mathcal E_\phi\,\nabla^\nu\phi
}
\]

up to the conventional normalization/sign of `E_phi`.

**Status:** `KNOWN_THEOREM` for minimally coupled scalar matter.

Therefore on the KG equation of motion,

\[
\boxed{\nabla_\mu T^{\mu\nu}=0.}
\]

**Status:** `KNOWN_THEOREM`.

Expanding this identity generates the relations between:

- the metric Hessian/seagull `U_sigma`;
- the first gravitational correction to the KG field;
- the connection variation acting on the zeroth-order stress.

**Status:** `PROVED_HERE` as the perturbative expansion of the exact Noether identity.

Consequently testing `U_sigma` alone while freezing the matter field would not be a complete nonlinear Ward test. The correct benchmark must include the induced KG response as well.

**Status:** `PROVED_HERE`.

This corrects the scope of the preceding note's proposed component test.

---

## 16. Paired reconstructed Einstein residuals

On the physical hard quotient define

\[
g_+=g,
\qquad
g_-=J[g].
\]

The Moller residual theorem gives

\[
\boxed{
\bar E[g_-]=-\bar E[g_+].
}
\]

**Status:** `PROVED_HERE` on the odd hard residual block.

This looks superficially like a pair of opposite gravitational equations, but only one equation is fundamental: variation of the parent variable `g_+`.

**Status:** `PROVED_HERE`.

The minus equation is a reconstruction identity following from the chosen off-shell Moller deck, not an independent Euler-Lagrange equation and not a second spin-2 system.

**Status:** `PROVED_HERE`.

This relation is a **Born-Janus completion result derived here**. It must not be labelled `SOURCE_JANUS` without a separate equation-by-equation comparison to the primary Janus corpus.

**Status:** scope statement.

---

## 17. What the Moller axiom does and does not solve

The following chain is now established on the regular hard perturbative quotient:

\[
\boxed{
\text{cross boundary grading}
+\text{Euler residual transport}
+\text{hyperbolic uniqueness}
\Rightarrow
\text{unique off-shell deck modulo Diff}.
}
\]

**Status:** `PROVED_HERE` under the Moller existence/uniqueness assumptions.

This closes the earlier `A E_G` ambiguity **inside the Moller class**.

**Status:** `PROVED_HERE`.

It does **not** show that the Moller class itself is forced by the published Janus model.

**Status:** `PROVED_HERE` as a source distinction.

Nor does it show that the resulting history action has a standard retarded Cauchy formulation. The previous note showed that an ordinary real variation selects `G_S`, hence a two-boundary/time-symmetric kernel.

**Status:** prior `PROVED_HERE`.

The construction is therefore currently best described as

\[
\boxed{
\text{a formally selected, Diff-quotiented, two-boundary classical completion candidate}
}
\]

rather than a completed local initial-value theory.

**Status:** `CONJECTURE` as overall physical interpretation.

---

## 18. New hard theorem / remaining frontier

### Hard theorem established here

Under the assumptions:

1. regular reduced hard Diff quotient;
2. formal retarded/advanced Moller maps exist and are locally invertible;
3. their reduced boundary problems are unique;
4. the free grading induces a fixed residual grading `Gamma_E`;
5. the boundary grading is natural under the admissible parent Diff;

then:

- the cross deck satisfies exact residual intertwining;
- it is unique modulo gauge;
- its quotient Diff equivariance follows from uniqueness;
- the same-sign composite matter action is representative-independent;
- its parent Noether/Bianchi identity follows;
- the first conserved-source mixed `G_S` kernel is gauge-representative independent.

**Status:** `PROVED_HERE` under assumptions 1--5.

### What remains genuinely open

The next frontier is no longer the bare off-shell `A E_G` ambiguity. It is:

1. **existence on full GR history space:** construct the quotient Moller maps beyond the formal hard perturbative patch;
2. **soft/Coulomb/BMS gluing:** extend `Gamma_E` and the boundary problem through memory and charge zero modes, where the hard/soft grading is already known not to be uniform;
3. **two-boundary well-posedness:** prove existence/uniqueness of the nonlinear mixed gravity+two-KG boundary problem with exactly the GR hard DOF;
4. **causal interpretation:** decide whether a one-sided retarded reformulation exists without new physical variables, or accept the theory as intrinsically two-boundary;
5. **stationary sector:** define the analogue of the Moller residual deck for Schwarzschild/Kerr/Coulomb data and recover the tested `(M,a)->(-M,-a)` benchmark;
6. **published-Janus comparison:** determine whether the resulting reconstructed pair can reproduce the published Janus source equations in the regimes where those equations are explicitly defined.

**Status:** research program / `CONJECTURE`.