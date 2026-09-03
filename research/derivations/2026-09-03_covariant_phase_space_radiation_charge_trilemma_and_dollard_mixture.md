# Covariant phase space radiation charge, exact anti-symplectic fold, charge trilemma, and Dollard dust+radiation mixture

**Date:** 2026-09-03

## Executive result

The previous zero-mode note identified the missing object as a reparametrization-covariant boundary charge. This pass constructs the corresponding reduced charge geometry in a canonical perfect-fluid minisuperspace benchmark and then asks whether it can be used as the fundamental metric readout.

The result is split.

1. **Positive:** for radiation, the exact signed FLRW charge is a genuine Dirac observable of the coupled gravity+fluid constrained system. Together with the relational fluid-clock phase it forms one reduced canonical pair. The sheet flip

\[
\boxed{D\mapsto-D}
\]

with the relational clock phase even is an exact anti-symplectic involution on the reduced coupled solution space.

2. **Correction:** the geometric Milne phase `c` is gauge. It is **not** the physical symplectic conjugate of `D`. The missing conjugate lives in the matter/relational clock sector. Thus the radiation zero-mode fold is not a nontrivial pure-gravity symplectic fold.

3. **Trilemma:** the exact radiation relation can use the charge in only three natural ways:

   - use the fluid momentum directly: exact but matter-dependent readout;
   - replace it by the local gravitational constraint expression: matter-independent and local, but this is exactly the `K`-dependent promotion already killed by the radiation Legendre test;
   - reconstruct it as an asymptotic geometric boundary charge: matter-independent and history-dependent, but its ambient off-shell derivative is not fixed by Hamilton-Jacobi/covariant phase space and yields a finite-rank/global source rather than the historical local Janus source.

4. **Positive:** a single generalized Dollard subtraction *can* cover a universe containing both a dust `1/a` tail and a radiation `1/a^2` tail. Dust determines the logarithmic modifier; radiation appears in the finite subleading coefficient. Therefore the statement “dust and radiation require completely unrelated boundary prescriptions” was too strong. What fails is only the **unmodified** Milne Moller prescription.

5. **No-go:** Hamilton-Jacobi/covariant phase space fixes the differential of a boundary charge only along tangent directions to the solution manifold. It does not fix the conormal/off-shell derivative required by the chain rule in an action. The ambiguity

\[
\widetilde D\to\widetilde D+A\,\mathcal E
\]

is invisible to covariant phase space but changes the variational source.

Thus the on-shell boundary charge is now under control. The unresolved mathematical problem is precisely the **normal/off-shell extension**, not the charge itself.

---

## 1. Canonical barotropic clock benchmark

Use the standard one-mode canonical structure

\[
\boxed{
S_w=\int dt\left[p_a\dot a+P\dot T-N\,C_w\right]
}
\]

with

\[
\boxed{
C_w
=-\frac{\kappa}{12a}p_a^2
+\frac{3a}{\kappa}
+P a^{-3w},
\qquad \kappa=8\pi G.
}
\]

This is used here as a **canonical perfect-fluid clock benchmark**, not as a claim about the fundamental Janus action.

Status: `KNOWN_THEOREM` as the standard deparametrized perfect-fluid minisuperspace structure; all consequences below are derived explicitly.

Hamilton's equations give

\[
\boxed{
p_a=-\frac{6a}{\kappa N}\dot a,}
\]

\[
\boxed{\dot P=0,}
\]

and

\[
\boxed{\dot T=N a^{-3w}.}
\]

The scalar constraint gives

\[
\boxed{
\left(\frac{\dot a}{N}\right)^2
=1+\frac{\kappa P}{3}a^{-1-3w}.
}
\]

Status: `PROVED_HERE`.

The extended phase space has dimension four and one first-class scalar constraint. After quotienting its gauge flow, the physical homogeneous gravity+fluid reduced phase space is two-dimensional: one canonical pair.

Status: `KNOWN_THEOREM` / `PROVED_HERE` application.

There is therefore no independent homogeneous graviton pair in addition to the fluid/gravity relational pair.

---

## 2. Radiation signed charge

Set

\[
w=\frac13.
\]

Define the signed charge

\[
\boxed{D:=-\frac{\kappa P}{3}.}
\]

Then the constraint is

\[
\boxed{
K^2=1-\frac{D}{a^2},
\qquad K:=\frac{\dot a}{N}.
}
\]

Status: `PROVED_HERE`.

In proper-time gauge `N=1`, define

\[
q=a^2.
\]

Then

\[
\boxed{\frac{\dot q^2}{4}=q-D.}
\]

The expanding solutions are

\[
\boxed{
q(t)=(t-c)^2+D.
}
\]

Status: `PROVED_HERE`.

For the opposite sign of the fluid momentum, `D\to-D`, the conjugate solution is

\[
\boxed{
q_-(t)=(t-c)^2-D.
}
\]

This is exactly the affine radiation fold already identified from the published Janus branch after matching the sign normalization.

Status: `PROVED_HERE`.

---

## 3. The geometric phase `c` is gauge

The parameter `c` shifts under a translation of the coordinate-time origin. In the pure homogeneous geometry it is therefore a gauge/time-origin parameter.

Status: `PROVED_HERE`.

This matters because a previous heuristic identification of `(D,c)` as a physical symplectic pair was too quick.

The physical conjugate of `D` must be found from the full gravity+fluid symplectic form.

---

## 4. Exact reduced symplectic form for radiation

For the branch

\[
a=\sqrt{u^2+D},
\qquad u:=t-c,
\]

we have

\[
\boxed{p_a=-\frac{6u}{\kappa}.}
\]

Status: `PROVED_HERE`.

The fluid equation is

\[
\dot T=\frac1a,
\]

hence

\[
\boxed{
T=F(u,D)+\tau,
\qquad \partial_uF=\frac1{\sqrt{u^2+D}},
}
\]

where `tau` is an integration constant. For `D>0` one may choose

\[
F=\operatorname{arsinh}(u/\sqrt D),
\]

but the explicit primitive is not needed for the symplectic calculation.

Status: `PROVED_HERE`.

The canonical symplectic form is

\[
\boxed{
\Omega=dp_a\wedge da+dP\wedge dT.
}
\]

At fixed coordinate time,

\[
du=-dc,
\]

\[
da=-\frac ua\,dc+\frac1{2a}dD,
\]

\[
dp_a=\frac6\kappa dc,
\]

and

\[
dP=-\frac3\kappa dD.
\]

Therefore

\[
dp_a\wedge da
=\frac3{\kappa a}\,dc\wedge dD.
\]

Also

\[
dT=-\frac1a dc+F_DdD+d\tau,
\]

so

\[
dP\wedge dT
=-\frac3{\kappa a}dc\wedge dD
-\frac3\kappa dD\wedge d\tau.
\]

The gauge-phase pieces cancel exactly:

\[
\boxed{
\Omega_{red}
=-\frac3\kappa dD\wedge d\tau.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus `c` drops out and the physical reduced pair is `(D,tau)`.

---

## 5. Exact anti-symplectic homogeneous sheet fold

Consider the reduced map

\[
\boxed{
\mathscr R_{rad}:(D,\tau)\mapsto(-D,\tau).
}
\]

Then

\[
\mathscr R_{rad}^2=I,
\]

and

\[
\mathscr R_{rad}^*\Omega_{red}
=+\frac3\kappa dD\wedge d\tau
=-\Omega_{red}.
\]

Therefore

\[
\boxed{
\mathscr R_{rad}\text{ is an exact anti-symplectic involution}
}
\]

on this reduced coupled radiation model.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This gives an exact homogeneous analogue of the desired Janus reversing character without a second gravitational pair.

But it is crucial that the reduced pair is **gravity+matter relational**, not a pure-gravity homogeneous phase space.

Status: `PROVED_HERE`.

---

## 6. Relation to the earlier gauge-even / physical-odd result

The metric family satisfies

\[
q=(t-c)^2+D.
\]

Thus

\[
\delta_cq=-2(t-c)\delta c
\]

is the gauge/time-origin direction, while

\[
\delta_Dq=\delta D
\]

is the signed-source direction.

The exact symplectic calculation shows why this split was geometrically meaningful but not itself a pure-gravity canonical split: the gauge parameter `c` is removed, while the conjugate physical phase is the relational fluid-clock constant `tau`.

Status: `PROVED_HERE`.

---

## 7. The radiation charge trilemma

The exact two-sheet geometry can be written

\[
\boxed{
q_-=q_+-2D.
}
\]

How can a one-parent completion interpret `D`?

There are three natural choices.

### 7.1 Use the matter momentum

Since

\[
D=-\frac\kappa3P,
\]

one can define

\[
q_-=q_++\frac{2\kappa}{3}P.
\]

This is exact on the benchmark and can be defined off shell in the extended canonical system.

But the physical metric then depends explicitly on a matter canonical momentum.

Therefore it violates the strict architecture

\[
\boxed{g_\pm=g_\pm[z_{grav}]}
\]

with matter-independent readouts.

Status:

\[
\boxed{\texttt{REFUTED under strict matter-independence}.}
\]

It remains a mathematically available route if that assumption is relaxed.

### 7.2 Use the local gravitational constraint expression

From

\[
\frac{\dot q^2}{4}=q-D,
\]

one has on shell

\[
\boxed{
D_G[q,K_q]
=q-\frac{K_q^2}{4},
\qquad K_q:=\frac{\dot q}{N}.
}
\]

Promoting this to the readout gives

\[
q_-=q-2D_G
=-q+\frac{K_q^2}{2}.
\]

Since `q=a^2` and `K_q=2aK_a`, this is

\[
\boxed{
q_-=a^2(2K_a^2-1),
}
\]

or

\[
b=a\sqrt{2K_a^2-1}.
\]

This is exactly the time-local `K`-dependent promotion tested in the radiation Legendre calculation.

Status: `PROVED_HERE`.

That promotion fails the necessary scalar-source condition after the full Legendre transform.

Status:

\[
\boxed{\texttt{REFUTED}.}
\]

### 7.3 Use an asymptotic gravitational boundary charge

Define `D_partial[q]` from the asymptotic coefficient of the geometric history, so that on the physical radiation solutions

\[
D_\partial[q]=D.
\]

Then

\[
q_-[q](t)=q(t)-2D_\partial[q]
\]

is matter-independent but history-dependent.

Its derivative is

\[
\boxed{
Dq_-[\delta q]
=\delta q-2\,dD_\partial[\delta q].
}
\]

Since `D_partial` is a scalar global charge, the correction is finite-rank/global on the homogeneous history space.

Status: `PROVED_HERE`.

It cannot equal the historical local Janus multiplication operator on a source-rich off-shell test space.

Status: `PROVED_HERE` from the earlier finite-rank source theorem.

Thus the exact radiation fold produces the trilemma

\[
\boxed{
\begin{array}{c}
\text{matter charge: exact but matter-dependent}\[2mm]
\text{local gravity charge: matter-independent but Legendre-fails}\[2mm]
\text{boundary gravity charge: matter-independent but nonlocal/off-shell ambiguous}
\end{array}}
\]

Status: `PROVED_HERE`.

---

## 8. Covariant phase space fixes only tangent variations

Let the ambient history space be `X` and let the solution manifold be

\[
\boxed{\mathrm{Sol}=\{z\in X:\mathcal E[z]=0\}.}
\]

Assume it is regular in the patch under study.

Let

\[
D:\mathrm{Sol}\to\mathbb R
\]

be a covariant-phase-space/Hamilton-Jacobi charge.

Its differential

\[
dD
\]

is well defined on tangent vectors

\[
\delta z\in T_z\mathrm{Sol},
\qquad
D\mathcal E_z[\delta z]=0.
\]

Status: `KNOWN_THEOREM` / definition of covariant phase space.

Choose any ambient extension `Dtilde_0[z]`. For any functional/operator `A[z]`, define

\[
\boxed{
\widetilde D_A[z]
=\widetilde D_0[z]+A[z]\mathcal E[z].
}
\]

Then on shell

\[
\widetilde D_A=\widetilde D_0=D.
\]

Also, for tangent linearized solutions,

\[
D\widetilde D_A[\delta z]
=D\widetilde D_0[\delta z],
\]

because

\[
D\mathcal E[\delta z]=0.
\]

Thus all these extensions define the **same covariant-phase-space charge and the same tangent differential**.

Status: `PROVED_HERE`.

But for a generic off-shell variation,

\[
\boxed{
D\widetilde D_A
=D\widetilde D_0+A\,D\mathcal E
}
\]

on the solution surface.

Status: `PROVED_HERE`.

Therefore Hamilton-Jacobi/covariant phase space cannot by itself fix the normal/conormal derivative of the charge.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

This is the precise mathematical content of the off-shell ambiguity.

---

## 9. Why this matters for the action

If the minus matter action uses a history readout depending on the charge,

\[
S_m^-[g_-[D_\partial[z]],\psi_-],
\]

then the parent Euler equation contains

\[
\boxed{
(Dg_-)^\dagger\Pi_-.
}
\]

This requires the derivative on arbitrary ambient variations, not only tangent solutions.

Hence the covariant-phase-space charge alone is insufficient to define the variational source.

Status: `PROVED_HERE`.

A separate **off-shell selection principle** is unavoidable.

---

## 10. Boundary generating functions do not solve the bulk-source problem

On a reduced canonical pair `(D,tau)`, a boundary synchronization shift

\[
\tau\mapsto\tau+\Delta(D)
\]

is generated locally by a function `F(D)` satisfying

\[
\boxed{F'(D)=\Delta(D)}
\]

up to sign convention.

Status: `KNOWN_THEOREM` / canonical generating-function fact.

Adding such a generating function as a pure endpoint term changes the boundary canonical relation but does not change the bulk Euler-Lagrange equations under the corresponding fixed-boundary variational problem.

Status: `KNOWN_THEOREM`.

Therefore a boundary phase/generating function can select synchronization but cannot by itself manufacture the desired bulk cross-source.

Status: `PROVED_HERE` application.

---

## 11. Dust+radiation mixture: one generalized Dollard prescription does exist

Consider a signed open-FLRW asymptotic equation

\[
\boxed{
\dot a^2
=1+\frac{A}{a}+\frac{B}{a^2}+O(a^{-3}).
}
\]

Here `A` and `B` are signed asymptotic coefficients. This is a general homogeneous benchmark for simultaneous dust and radiation tails.

Status: `PROVED_HERE` from the standard falloffs.

Then

\[
\frac{dt}{da}
=\left(1+\frac A a+\frac B{a^2}\right)^{-1/2}
\]

has expansion

\[
\boxed{
\frac{dt}{da}
=1-\frac A{2a}
+\frac{3A^2/8-B/2}{a^2}
+O(a^{-3}).
}
\]

Status: `PROVED_HERE`.

Integrating,

\[
\boxed{
t
=a-\frac A2\ln a
-\frac{3A^2/8-B/2}{a}
+c+O(a^{-2}).
}

Status: `PROVED_HERE`.

Therefore the generalized Dollard phase

\[
\boxed{
c_\partial
:=\lim_{a\to\infty}
\left(t-a+\frac A2\ln a\right)
}
\]

exists even in the presence of the radiation coefficient `B`.

Status: `PROVED_HERE`.

The dust coefficient controls the long-range logarithm. Radiation contributes only to the finite/subleading asymptotic coefficient.

Thus:

\[
\boxed{
\texttt{REFUTED: dust and radiation necessarily require unrelated asymptotic boundary prescriptions.}
}
\]

The correct statement is:

\[
\boxed{
\text{ordinary Milne Moller fails for dust, but one Dollard-renormalized prescription can include both dust and radiation.}
}
\]

Status: `PROVED_HERE` at the asymptotic ODE level.

---

## 12. Radiation charge is also encoded in the subleading boundary geometry

After `A` and `c_partial` are fixed, define

\[
C_1
:=\lim_{a\to\infty}
a\left[
 t-a+\frac A2\ln a-c_\partial
\right].
\]

From the expansion above,

\[
\boxed{
C_1=\frac B2-\frac{3A^2}{8}.
}
\]

Hence

\[
\boxed{
B=2C_1+\frac{3A^2}{4}.
}
\]

Status: `PROVED_HERE`.

So the asymptotic geometry can encode both the dust and radiation Friedmann coefficients without explicitly naming the matter species.

This is a useful positive result for a boundary reconstruction.

Status: `PROVED_HERE`.

It does not remove the off-shell derivative ambiguity.

---

## 13. Geometry boundary data are not the full reduced symplectic data for a multi-fluid system

A geometry history with dust+radiation tails can carry several conserved asymptotic coefficients such as `(A,B,c_partial)`.

But a full two-fluid canonical system has matter clock phases conjugate to the independent conserved fluid momenta.

Therefore the projection from the full reduced solution space to geometry boundary coefficients is generically presymplectic/non-injective: geometry alone does not contain all conjugate matter phases.

Status: `PROVED_HERE` by reduced DOF counting in the canonical multi-fluid benchmark.

This is not a problem for using geometry as an on-shell observable, but it prevents identifying the geometry boundary labels with the full physical canonical phase space.

---

## 14. Relation to the neutral-pair result

The hard one-parent calculation found

\[
\boxed{
\text{background response}\sim\Pi_+-\Pi_-,
}
\]

while the first nonlinear propagation/readout correction contains

\[
\boxed{
\Pi_++\Pi_-.
}
\]

Status: `PROVED_HERE` from the previous hard Moller derivation.

Therefore a boundary charge that records only a signed homogeneous background coefficient cannot by itself encode all nonlinear information carried by two independently variable matter sectors.

Status: `PROVED_HERE` as an information-count statement in the source-rich two-sector setting.

This is another reason the boundary charge should be regarded as part of the **on-shell deck data**, not as the sole microscopic source-generating variable.

---

## 15. Architectural implication

The strongest positive statement now available for cosmology is:

\[
\boxed{
\text{a homogeneous Janus-like signed-energy fold exists exactly on the reduced coupled gravity+fluid solution space.}
}
\]

For radiation it is explicitly anti-symplectic when the signed charge is odd and its relational fluid-clock phase is even.

Status: `PROVED_HERE` in the canonical radiation benchmark.

But the strongest negative statement is:

\[
\boxed{
\text{the same charge cannot simultaneously be}
\begin{cases}
\text{pure gravity},\\
\text{time-local},\\
\text{matter-independent},\\
\text{and the exact source-generating Janus readout.}
\end{cases}
}
\]

Status: `PROVED_HERE` for the radiation trilemma under the tested routes.

---

## 16. New frontier

The charge itself is no longer mysterious. What remains is the off-shell selection problem.

The next rigorous options are:

1. extend the **residual intertwining** principle used successfully on the hard Moller quotient to the homogeneous constrained gravity+fluid residual, and test whether it fixes the `A\mathcal E` ambiguity;
2. construct a genuinely nonlocal two-boundary effective action directly, with a self-adjoint kernel, rather than trying to derive it from the on-shell charge alone;
3. relax strict matter independence and test the canonical edge-charge lift `D=-\kappa P/3` as a zero-DOF/global coupling, including whether the added constraint modifies own-sheet matter motion.

The first option is the least invasive and should be tested next.