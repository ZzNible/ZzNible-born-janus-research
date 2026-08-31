# Inverse-soldering normal transport: anti-cotangent dynamics and an iterability obstruction

**Date:** 2026-08-31

**Scope:** hard/local classical parent, one gravitational phase space, one parent Diff/Lorentz. This note continues `2026-08-31_inverse_soldering_anticotangent_dewitt_lapse.md` and tests the P0 question left there: whether inverse soldering can be promoted from a good single-slice readout to an embedding-dependent, multi-fingered normal family without adding a second gravitational degree of freedom.

The result is deliberately conditional and narrow.

> The fixed-s inverse-soldering map has an excellent first normal step: after the correct opposite-normal orientation is included, its entire dynamical defect is a pure configuration potential, hence the configuration evolution is exactly equivariant and only the momentum needs a reaction. However, if one insists that every member of the embedding family remain a **configuration-only** readout on an ordinary cotangent gravitational phase space, the first momentum reaction forces a base-space velocity whose next kinetic consistency condition is a conformal-Killing equation for the DeWitt supermetric. The curvature defect has a nonzero positive-order physical Hessian in an explicit TT hard channel, so this condition fails.

Thus the following restricted class is refuted:

\[
\boxed{
\text{fixed-s inverse soldering}
\;\longrightarrow\;
\text{smooth normal family of configuration-only anti-cotangent readouts}
}
\]

with only the parent gravitational pair, ordinary scalar lapse pull-over, and no additional reduced symplectic/Dirac structure.

This does **not** refute inverse soldering as a kinematic relation, stationary/boundary reconstruction, or ingredient of a more general differential soldering. It says that a successful local dynamical soldering must leave the strict configuration-only cotangent class: it must induce genuine momentum/extrinsic-curvature dependence, a nontrivial reduced symplectic structure, or a broader structural/relational implementation.

All statuses use the project vocabulary.

---

## 1. Starting point

On a Cauchy slice let

\[
\bar q=r_s(q)=s q^{-1}s,
\qquad
A=q^{-1}s,
\]

with `s=s^T` nondegenerate. At fixed `s`,

\[
\delta\bar q=-A^T(\delta q)A.
\]

The strict anti-cotangent lift is

\[
\boxed{
\bar\pi=A^{-1}\pi A^{-T},
}
\]

and satisfies

\[
R_s^*\Omega=-\Omega,
\qquad
R_s^2=1.
\]

The DeWitt numerator is exactly invariant and

\[
\mathcal T[\bar q,\bar\pi]=J_s^{-1}\mathcal T[q,\pi],
\qquad
J_s=\sqrt{\frac{\det\bar q}{\det q}}.
\]

**Status:** prior `PROVED_HERE`.

The previous note used

\[
\bar N=+J_sN
\]

to show equality of the **values** of the kinetic Hamiltonian terms.

That identity remains correct. For dynamical conjugacy by an anti-symplectic map, however, the orientation sign must be included separately.

---

## 2. Anti-symplectic flow conjugacy fixes the opposite-normal sign

Use the project convention

\[
\iota_{X_H}\Omega=dH.
\]

If `R` is anti-symplectic,

\[
R^*\Omega=-\Omega,
\]

then

\[
\boxed{
R_*X_H=X_{-H\circ R^{-1}}.
}
\]

**Status:** `PROVED_HERE` by pulling back the defining Hamiltonian equation.

Therefore, for the same geometric normal deformation to be represented on the opposite-oriented sheet, the kinetic part must satisfy the **anti-matching** relation, not equality of Hamiltonian values:

\[
\boxed{
N_-=-J_sN_+.
}
\]

**Status:** `PROVED_HERE` for the fixed-s inverse-soldering anti-cotangent lift.

This minus sign is a descriptor/normal-orientation sign. It is **not** a second wrong-sign Einstein-Hilbert kinetic term and must not be confused with the already-refuted two-spin-2 construction.

---

## 3. Exact anti-invariance defect is purely configurational

Take the ADM scalar in the convention

\[
H_G[N]
=\int_\Sigma N\left[
\mathcal T[q,\pi]
-\frac{\sqrt q}{2\kappa}R[q]
\right].
\]

With

\[
N_-=-J_sN,
\]

the kinetic pieces cancel exactly in

\[
H_G[N_-;\bar q,\bar\pi]\circ R_s+H_G[N;q,\pi].
\]

The remaining defect is

\[
\boxed{
\mathcal D_s[N;q]
:=
H_G[-J_sN;\bar q,\bar\pi]\circ R_s
+H_G[N;q,\pi]
}
\]

with

\[
\boxed{
\mathcal D_s[N;q]
=
\frac1{2\kappa}
\int_\Sigma N\sqrt q\,
\Big(J_s^2R[r_s(q)]-R[q]\Big).
}
\]

**Status:** `PROVED_HERE`.

Define again

\[
\mathcal V_s[q]
=J_s^2R[r_s(q)]-R[q].
\]

Then

\[
\boxed{
\mathcal D_s[N;q]
=\frac1{2\kappa}\int N\sqrt q\,\mathcal V_s[q].
}
\]

The sign differs from the value-matching defect in the previous note only because the present equation is the one appropriate to anti-symplectic dynamical conjugacy.

**Status:** `PROVED_HERE` / sign clarification.

---

## 4. First normal step is better than expected

Because

\[
\mathcal D_s[N]=\mathcal D_s[N;q]
\]

contains no momentum,

\[
\boxed{
X_{\mathcal D_s}q=0.
}
\]

**Status:** `PROVED_HERE`.

Thus the target minus normal flow and the push-forward of the plus normal flow differ, at the fixed-s point, only by a **vertical** momentum vector field.

Equivalently,

\[
\boxed{
P_{config}
\left(
X^-_{H_G[-J_sN]}\circ R_s
-DR_sX^+_{H_G[N]}
\right)=0.
}
\]

**Status:** `PROVED_HERE`.

This is stronger than merely saying that the kinetic numerators match: the spatial metric evolution itself is normally equivariant at this first step. The obstruction sits entirely in the extrinsic-curvature/momentum response.

---

## 5. General anti-symplectic map covering a configuration readout

Let `Q` be a local configuration manifold and consider its cotangent bundle with canonical one-form

\[
\Theta=p_A\,dq^A.
\]

Suppose an anti-symplectic map covers a configuration diffeomorphism `F`:

\[
R(q,p)=(F(q),P(q,p)),
\qquad
\pi_Q\circ R=F\circ\pi_Q.
\]

Comparing the `dp\wedge dq` block of

\[
R^*\Omega=-\Omega
\]

forces

\[
\frac{\partial P}{\partial p}=-(DF)^{-T}.
\]

Hence

\[
\boxed{
P=-(DF)^{-T}(p+\alpha(q)).
}
\]

for a one-form `alpha` on configuration space. The remaining `dq\wedge dq` equation is exactly

\[
\boxed{d\alpha=0.}
\]

Locally,

\[
\alpha=dS.
\]

**Status:** `KNOWN_THEOREM` / standard characterization of symplectic or anti-symplectic cotangent lifts, rederived here in local coordinates.

For inverse soldering, `DF` itself contains the minus congruence, so the strict case `alpha=0` reproduces

\[
\bar\pi=A^{-1}\pi A^{-T}.
\]

A key consequence is:

> if the physical metric readout remains configuration-only, the only extra freedom in its anti-symplectic phase-space lift is a closed momentum translation.

---

## 6. The unique first repair is a momentum translation

The right-logarithmic derivative of an embedding-dependent anti-symplectic family is symplectic and, locally, Hamiltonian. The embedding Maurer-Cartan note showed that its Hamiltonian is the normal anti-invariance defect, modulo controlled gauge/boundary pieces.

At the fixed-s point this defect is `D_s[N;q]`, hence its Hamiltonian vector field is vertical.

Therefore the first physical deformation of a configuration-covering family cannot move the base readout: it must be a momentum translation.

In the notation of Section 5,

\[
\boxed{
\dot\alpha_N\big|_0
=\pm d\mathcal D_s[N]
}
\]

where the overall sign depends only on whether the closed one-form is written on the source or target side of the anti-cotangent lift.

**Status:** `PROVED_HERE` modulo this harmless representation sign.

The physical statement is sign-independent:

\[
\boxed{
\dot F_N\big|_0=0,
\qquad
\dot\alpha_N\big|_0\neq0
\ \text{when }d\mathcal D_s[N]\neq0.
}
\]

No new canonical pair is required for this first repair.

---

## 7. Why the second repair moves the configuration base

Write the physical kinetic term schematically on a reduced hard block as

\[
\boxed{
T_N(q,p)
=\frac12\langle p,\mathbb G_N(q)p\rangle,
}
\]

where `mathbb G_N` is the lapse-weighted inverse DeWitt supermetric. It is ultralocal in the spatial coordinates.

**Status:** `KNOWN_THEOREM`.

A small momentum translation

\[
p\mapsto p+\alpha
\]

produces

\[
T_N(q,p+\alpha)
=T_N(q,p)
+\langle p,\mathbb G_N\alpha\rangle
+O(\alpha^2).
\]

**Status:** `PROVED_HERE`.

Thus after the first vertical repair, the next normal defect contains a term linear in momentum. Its Hamiltonian vector field has a nonzero base component. Up to the already-fixed overall sign,

\[
\boxed{
v_N
\propto
\mathbb G_N^{\sharp}\,d\mathcal D_s[N].
}
\]

**Status:** `PROVED_HERE` at the first order in the induced momentum translation.

So an embedding-dependent soldering can continue to remain configuration-only only if its base map itself starts moving by this vector field.

---

## 8. Necessary DeWitt conformal-Killing condition

A Hamiltonian vector field generates a family that still covers a map of configuration space iff its Hamiltonian is at most affine in the momentum:

\[
K(q,p)=k(q)+\langle p,v(q)\rangle.
\]

**Status:** `PROVED_HERE` locally, since the base velocity is `-\partial K/\partial p` in the present symplectic convention.

When the base readout moves by `v_N`, the quadratic kinetic form changes by its configuration-space Lie derivative. A scalar change of the lapse pull-over can only rescale the same ultralocal DeWitt quadratic form. Spatial Diff/Gauss generators are at most linear in the physical momentum and cannot cancel a genuinely new `p^2` principal part.

Therefore a necessary condition for the next reaction Hamiltonian to remain affine in `p` is

\[
\boxed{
P_{phys}\left(
\mathcal L_{v_N}\mathbb G_{DW}
-\lambda_N\mathbb G_{DW}
\right)=0
}
\]

for some order-zero scalar multiplier `lambda_N` coming from the lapse weight.

**Status:** `PROVED_HERE` under the strict configuration-only cotangent-family assumptions.

This is a conformal-Killing equation on the physical DeWitt configuration metric.

If it fails, the required deck generator necessarily acquires a quadratic momentum term. Then its base velocity depends on the physical momentum and the sheet map is no longer a configuration-only readout.

---

## 9. Principal-symbol reduction of the condition

The DeWitt supermetric and the lapse multiplier are order-zero in spatial derivatives. Hence any positive spatial differential order in

\[
\mathcal L_{v_N}\mathbb G_{DW}
\]

comes from the Fréchet derivative `Dv_N`.

At principal order,

\[
v_N\propto\mathbb G_{DW}^{\sharp}d\mathcal D_s[N].
\]

Lowering the free configuration index with `mathbb G_DW`, the principal symbol of `Dv_N` is the principal symbol of the functional Hessian of `D_s`.

Because a functional Hessian is formally self-adjoint,

\[
\boxed{
\sigma_m\left(\mathcal L_{v_N}\mathbb G_{DW}\right)
\propto
-2\,\sigma_m\left(\operatorname{Hess}\mathcal D_s[N]\right)
}
\]

up to the fixed sign convention and a nonzero order-zero DeWitt factor.

**Status:** `PROVED_HERE` on the nondegenerate reduced physical block.

The lapse term

\[
\lambda_N\mathbb G_{DW}
\]

has differential order zero. Therefore:

\[
\boxed{
\sigma_m(\operatorname{Hess}\mathcal D_s[N])\neq0,
\quad m>0
\quad\Longrightarrow\quad
\text{strict configuration-only normal transport fails.}
}
\]

**Status:** `PROVED_HERE`.

It remains to show that the inverse-soldering curvature defect actually has such a physical Hessian rather than being a disguised boundary term.

---

## 10. Explicit TT hard witness

Work on a flat three-torus patch with coordinates `(x,y,z)` and take

\[
s=I,
\qquad
q=I+\epsilon h.
\]

Choose

\[
\boxed{
h_{ij}
=\operatorname{diag}
\big(F(z),-F(z)+G(x),-G(x)\big).
}
\]

Its trace is zero and

\[
\partial^ih_{ij}=0,
\]

so it is a genuine linear TT perturbation.

**Status:** `PROVED_HERE`.

For `s=I`,

\[
\bar q=q^{-1},
\qquad
J_s=(\det q)^{-1}.
\]

Expand

\[
\mathcal V_s[q]
=J_s^2R[q^{-1}]-R[q]
=\epsilon^2V_2+\epsilon^3V_3+O(\epsilon^4).
\]

A direct curvature expansion gives

\[
\boxed{
\begin{aligned}
V_3={}&
2F^2G_{xx}
+4FGF_{zz}
-4FGG_{xx}
-5F(G_x)^2\\
&-2G^2F_{zz}
+5G(F_z)^2.
\end{aligned}
}
\]

**Status:** `PROVED_HERE` by direct Christoffel/Ricci expansion.

For completeness the quadratic coefficient is

\[
\boxed{
\begin{aligned}
V_2={}&
-4FF_{zz}
+2FG_{xx}
+2GF_{zz}
-4GG_{xx}\\
&-4(F_z)^2-4(G_x)^2.
\end{aligned}
}
\]

**Status:** `PROVED_HERE`.

Because `tr h=0`,

\[
\sqrt q=1+O(\epsilon^2),
\]

so the cubic coefficient of the integrated defect `D_s` is exactly the integral of `N V_3`.

Now choose only nonzero Fourier modes

\[
F(z)=a\cos z,
\qquad
G(x)=b\cos x,
\qquad
N(x)=\cos x.
\]

On `x,z in [0,2pi]`, with spectator `y` length `L_y`, one obtains

\[
\boxed{
\int_{T^3}N V_3\,d^3x
=-L_y\pi^2a^2b.
}
\]

**Status:** `PROVED_HERE` by direct integration.

Thus for `a b !=0` the cubic curvature defect is nonzero on a TT hard-mode configuration. It is not a pure ADM/Bondi boundary term.

Moreover `V_3` contains gradient-squared terms such as

\[
5G(F_z)^2-5F(G_x)^2,
\]

so its second variation on this TT family contains a genuine second-order differential operator. In particular the `F-F` Hessian has a principal part proportional to

\[
\boxed{
-\partial_z\big(NG\,\partial_z\big)
}
\]

with a nonzero coefficient on the displayed witness.

Therefore

\[
\boxed{
P_{TT}\,\sigma_2\left(\operatorname{Hess}\mathcal D_s[N]\right)P_{TT}
eq0.
}
\]

**Status:** `PROVED_HERE`.

---

## 11. Main conditional no-go

### Theorem

Assume on a regular hard/local patch:

1. one ordinary reduced gravitational cotangent phase space with the standard nondegenerate DeWitt kinetic principal form;
2. the minus spatial readout starts from fixed-s inverse soldering;
3. every member of its embedding-dependent completion remains a configuration-only map `q_- = F_X[q_+]`;
4. its phase-space lift is anti-symplectic and introduces no extra physical pair, hence is an anti-cotangent lift plus a closed one-form;
5. normal descriptors are related by ordinary scalar lapse weight plus the standard shift/Gauss vertical action.

Then the fixed-s inverse-soldering readout cannot be integrated into a smooth normally equivariant family on a generic physical neighborhood.

**Proof.**

- The correct anti-symplectic normal orientation is `N_-=-J_sN`.
- The remaining normal anti-invariance defect is the configuration functional `D_s[N;q]`.
- Hence the first family reaction is purely a closed momentum translation.
- That translation forces the next base velocity `v_N proportional G_DW^sharp dD_s[N]`.
- Remaining configuration-only requires `v_N` to preserve the DeWitt kinetic quadratic form up to the scalar lapse weight.
- At positive differential order this requires the physical Hessian of `D_s[N]` to vanish.
- The explicit TT witness in Section 10 has a nonzero second-order physical Hessian.

Contradiction. `square`

Therefore the class is

\[
\boxed{\texttt{REFUTED}.}
\]

**Status:** `PROVED_HERE` for the theorem; the completion class itself is `REFUTED`.

---

## 12. What is and is not killed

The theorem does **not** refute

\[
q_-=s^Tq_+^{-1}s
\]

as a useful algebraic readout relation on one slice or on stationary/charge submanifolds. Its exact source Jacobian, odd/even gauge grading, involution and DeWitt kinetic identity remain valid.

**Status:** `PROVED_HERE` / scope statement.

It refutes only the attempt to obtain full normal evolution while staying forever inside

\[
\boxed{
\text{configuration-only base map}
+\text{ordinary anti-cotangent lift}
+\text{scalar lapse reaction}.
}
\]

A successful local soldering must therefore violate at least one of those assumptions.

---

## 13. Consequence for the old differential-soldering proposal

The earlier local candidate had the schematic auxiliary constraints

\[
p_s\approx0,
\qquad
\mathcal C_s\approx0.
\]

If `C_s` is regular, second-class with `p_s`, and solving it merely gives a spatially local or nonlocal **configuration** functional

\[
s=S[q],
\]

then eliminating `s` returns exactly to the refuted class above. Spatial nonlocality by itself does not help, because the obstruction is the positive-order Hessian of the normal reaction, not finite-jet locality.

**Status:** `PROVED_HERE` under the stated reduction hypothesis.

If instead

\[
s=S[q,\pi]
\]

or the auxiliary reduction changes the physical symplectic/Dirac geometry, the theorem no longer applies. That is the remaining local escape.

**Status:** scope statement / `CONJECTURE` as a completion route.

This sharpens the old DOF-counting question:

> eliminating all auxiliary `s` degrees of freedom is necessary, but no longer sufficient. The eliminated sector must also produce the correct normal phase-space connection.

---

## 14. Interaction with the two-matter HDA obstruction

Allowing the soldering/readout to acquire momentum dependence is not free.

For two independent minimally coupled matter sectors and a separable scalar generator with matter-independent descriptor reactions, the previously proved stress-polarization argument implies that the mixed metric Poisson operator must commute with arbitrary lapse multiplication. On the hard bulk this forces its physical part to be order-zero/ultralocal.

**Status:** prior `PROVED_HERE`.

The particular momentum dependence forced by continuing the configuration-only inverse-soldering family comes from the positive-order Hessian in Section 10. Its induced mixed metric bracket is therefore not generically order-zero.

**Status:** `PROVED_HERE` for this forced continuation.

Hence the **minimal forced** momentum-dependent continuation also exits the bare separable two-matter scalar class.

**Status:** `REFUTED` for that combined minimal class.

This does not exclude a more general local theory with readout-forced nonseparable gravitational-matter reaction terms or a genuinely modified Dirac structure. Such terms must arise from the parent action/constraints, not be inserted as direct matter-matter interactions by hand.

---

## 15. Updated local fork

The old fork

\[
\text{A. relational/nonlocal action}
\quad\text{vs}\quad
\text{B. local differential auxiliary soldering}
\]

is now narrower.

### B0 — configuration-only differential soldering

\[
p_s\approx0,
\quad
C_s[q,s]\approx0,
\quad
s=S[q]
\]

is `REFUTED` as a full normal completion of fixed-s inverse soldering under the theorem assumptions.

### B1 — genuine phase-space differential soldering

A surviving local candidate must instead make

\[
\boxed{
s=S[q,\pi]
\quad\text{and/or}\quad
\Omega_{red}\neq\Omega_{ADM}
}
\]

while still leaving exactly two gravitational local DOF and while closing the arbitrary two-matter scalar algebra.

**Status:** `CONJECTURE`.

### A — relational/embedding/nonlocal family

A readout/deck defined on reduced solution/embedding space rather than as an instantaneous configuration map is still open and is now comparatively more natural.

**Status:** `CONJECTURE`.

---

## 16. New P0

The next decisive local test is no longer the simple counting of `(p_s,C_s)`.

It is:

\[
\boxed{
\text{construct the minimal }K\text{-dependent / Dirac-reduced soldering}
\text{ and compute its full two-matter normal moment map.}
}
\]

Concretely:

1. choose the smallest auxiliary soldering ansatz whose elimination gives `s=S[E,K]` rather than `S[E]`;
2. verify the second-class rank and exact 2-DOF gravitational count;
3. derive the reduced symplectic form/Dirac bracket rather than assuming it;
4. derive `g_-[E,K]` and the geometric lapse/shift pull-over;
5. compute the mixed two-matter stress-polarized scalar bracket;
6. test whether all positive-order mixed readout brackets cancel through action-derived cross/reaction terms;
7. only then compute the raw Maurer-Cartan curvature

\[
P_{phys}\widehat{\mathfrak F}_{N,M}.
\]

If this fails, the remaining classical route is a genuinely relational/non-instantaneous structural deck rather than an auxiliary same-slice soldering.

**Status:** research program / `CONJECTURE`.