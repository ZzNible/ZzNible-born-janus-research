# FLRW zero-mode Green problem, exact radiation affine fold, and two-EOS no-go

**Date:** 2026-09-03

## Executive result

This pass constructs the homogeneous zero-mode analogue of the hard Moller response carefully enough to expose what is and is not universal.

The main results are:

1. Around the open Milne background, the constrained first-order Friedmann residual has a future-boundary inverse

\[
\boxed{
(G_0 f)(u)=-\frac12\int_u^\infty f(v)\,dv
}
\]

for short-range homogeneous sources.

2. For a signed constant-w source

\[
\dot a_\sigma^2=1+\sigma\varepsilon a_\sigma^{-n},
\qquad n=1+3w,
\]

ordinary Milne Moller data exist for `n>1` (`w>0`). Dust `n=1` is marginal long-range and produces a logarithmic phase; it needs a Dollard-type modified reference.

3. The radiation case `w=1/3`, `n=2` is exceptional. In the **physical spatial metric variable**

\[
q=a^2,
\]

the signed source disappears exactly from the second-order evolution:

\[
\boxed{\ddot q=2.}
\]

For the published Janus radiation branch, common future phase gives

\[
\boxed{
q_+=u^2+D,\qquad q_-=u^2-D.
}
\]

Thus the spatial metrics form an exact affine fold about Milne:

\[
\boxed{
q_\pm=q_0\pm D\gamma,
\qquad q_0=u^2\gamma.
}
\]

The time-origin/gauge direction is exactly even and the signed-energy direction exactly odd.

4. Radiation is unique among constant-w barotropes for which `q=a^2` has this source-independent evolution. More generally, a single EOS `n` can be source-linearized by a scalar reparametrization

\[
\boxed{Y_n\propto a^{1+n/2}=a^{3(1+w)/2},}
\]

but **no nonconstant scalar reparametrization `Y=f(a)` can eliminate simultaneously two distinct exponents**. In particular dust and radiation cannot share one local configuration coordinate in which sheet exchange is just a sign of the integration constant.

5. The scale-factor common correction is not the hard pure-gravity `G_SB` correction. At second order it contains a matter/source-response term

\[
\boxed{
c_2=G_0\left(S'_0r_1-\frac12B_0(r_1,r_1)\right).
}
\]

For radiation the matter-response term changes both the sign and magnitude relative to the naive hard-vacuum substitution. Therefore direct transplantation of the hard formula to FLRW is `REFUTED`.

6. The beautiful on-shell radiation fold does **not** determine the nonlinear Hamiltonian cross-source. The source requires the derivative of an off-shell readout, especially its lapse/constraint jet. Any two off-shell extensions that agree on the Moller solution graph but differ by a term proportional to the parent residual have the same on-shell geometry and different chain-rule sources.

Thus the current frontier is no longer the on-shell FLRW map: that part is explicit in radiation. The missing datum is the **off-shell, reparametrization-covariant extension of the zero-mode boundary charge/readout**.

---

## 1. Source-faithful radiation benchmark

The 2021 Janus paper writes the two FLRW metrics with a common chronological marker and, in the radiation era, obtains

\[
\boxed{V=b/a,\qquad W=a/b.}
\]

Status: `SOURCE_JANUS`.

With negative global energy and the open branch, its plus equation gives

\[
\boxed{
\dot a^2=1-\frac{D}{a^2},
\qquad D:=\frac{|\chi E|}{3}>0,
}
\]

and positive acceleration

\[
\boxed{
\ddot a=\frac{D}{a^3}>0.
}
\]

Status: `SOURCE_JANUS` after the positive normalization `D`.

The minus equations give the conjugate expanding first integral

\[
\boxed{
\dot b^2=1+\frac{D}{b^2},
}
\]

and

\[
\boxed{
\ddot b=-\frac{D}{b^3}<0.
}
\]

Status: `PROVED_HERE` directly from the published minus Friedmann equations with the same `D` normalization.

---

## 2. Generic signed open-FLRW benchmark

To separate the geometry from Janus-specific historical source factors, consider the standard signed constant-w homogeneous first integral

\[
\boxed{
\dot a_\sigma^2
=1+\sigma\varepsilon a_\sigma^{-n},
\qquad
n=1+3w,
\qquad \sigma=\pm1.
}
\]

This is the ordinary open-FLRW scaling for a conserved constant-w source with a signed amplitude. It is a **benchmark model derived here**, not a claim that every published Janus era is exactly in this normalization.

Status: `PROVED_HERE` from the standard conservation law `rho\propto a^{-3(1+w)}` and the open Friedmann scaling.

For radiation `n=2`, choosing `sigma=-1` reproduces the published plus branch above and `sigma=+1` the conjugate minus branch.

Status: `PROVED_HERE`.

---

## 3. Constrained zero-mode Green operator around Milne

Let

\[
\boxed{u=t-c}
\]

be the expanding Milne coordinate and

\[
\boxed{a_0(u)=u.}
\]

Define the source-free homogeneous residual

\[
\boxed{\mathcal E_0[a]=\dot a^2-1.}
\]

At the Milne solution,

\[
D\mathcal E_0|_{a_0}[\eta]
=2\dot\eta.
\]

Status: `PROVED_HERE`.

On functions satisfying a future zero-boundary condition, the inverse is

\[
\boxed{
(G_0f)(u)
=-\frac12\int_u^\infty f(v)\,dv.
}
\]

Indeed

\[
2\frac{d}{du}G_0f=f.
\]

Status: `PROVED_HERE` on the domain for which the integral converges.

This is the homogeneous constrained analogue of a selected Green inverse. It is first order because the Friedmann constraint is first order.

---

## 4. Short-range criterion and the dust boundary obstruction

For the signed constant-w benchmark, the linear source on Milne behaves as

\[
S_0(u)=u^{-n}.
\]

The future-boundary inverse exists as an ordinary finite Milne phase shift iff

\[
\int^\infty u^{-n}du
\]

converges, i.e.

\[
\boxed{n>1\iff w>0.}
\]

Status: `PROVED_HERE`.

For dust,

\[
n=1,
\]

and the integral diverges logarithmically:

\[
\int^\infty \frac{du}{u}\sim\ln u.
\]

Therefore an ordinary Milne Moller intercept does not exist for the dust tail.

Status: `PROVED_HERE`.

A logarithmically modified/Dollard-type reference is required.

Status: `KNOWN_THEOREM` for the scattering terminology; `PROVED_HERE` for the logarithmic modifier requirement in this ODE.

Thus one and the same **unmodified** Milne boundary prescription cannot cover both dust and radiation.

Status: `PROVED_HERE`.

---

## 5. Perturbative zero-mode wave operators for `n>1`

Write

\[
\boxed{
a_\sigma(u)
=u+\sigma\varepsilon r_n(u)
+\varepsilon^2c_n(u)
+O(\varepsilon^3).
}
\]

Substituting into

\[
\dot a_\sigma^2
=1+\sigma\varepsilon a_\sigma^{-n}
\]

gives at first order

\[
\boxed{2r_n'=u^{-n}.}
\]

With `r_n(\infty)=0`,

\[
\boxed{
r_n(u)
=-\frac{1}{2(n-1)}u^{1-n}.
}
\]

Status: `PROVED_HERE`.

At second order,

\[
\boxed{
2c_n'+(r_n')^2
=r_n\frac{d}{du}u^{-n}.
}
\]

Therefore

\[
\boxed{
c_n(u)
=-\frac{n+1}{8(n-1)(2n-1)}u^{1-2n}.
}
\]

Status: `PROVED_HERE`.

The relative scale-factor perturbation is

\[
R_a=\frac{a_+-a_-}{2}=\varepsilon r_n+O(\varepsilon^3),
\]

while the common scale-factor shift is

\[
C_a=\frac{a_++a_-}{2}-u
=\varepsilon^2c_n+O(\varepsilon^4).
\]

Eliminating `varepsilon` gives

\[
\boxed{
C_a
=-\frac{n^2-1}{2(2n-1)}\frac{R_a^2}{u}
+O(R_a^4).
}
\]

Status: `PROVED_HERE`.

---

## 6. Radiation exact solution and check of the expansion

For `n=2`, the equations integrate exactly.

For `sigma=+1`,

\[
\sqrt{a_+^2+D}=u,
\]

hence

\[
\boxed{a_+^2=u^2-D.}
\]

For `sigma=-1`,

\[
\sqrt{a_-^2-D}=u,
\]

hence

\[
\boxed{a_-^2=u^2+D.}
\]

Status: `PROVED_HERE`.

Relabeling the sectors to the published Janus convention, in which the positive sector has `dot a^2=1-D/a^2`, gives

\[
\boxed{
a^2=u^2+D,\qquad b^2=u^2-D.}
\]

Status: `PROVED_HERE` from the published radiation first integrals.

Expanding the square roots,

\[
a=u+\frac{D}{2u}-\frac{D^2}{8u^3}+O(D^3),
\]

\[
b=u-\frac{D}{2u}-\frac{D^2}{8u^3}+O(D^3),
\]

which reproduces the `n=2` general formulas.

Status: `PROVED_HERE`.

---

## 7. Exact affine fold in the physical spatial metric

The physical FLRW spatial metrics are

\[
q_+=a^2\gamma,
\qquad
q_-=b^2\gamma.
\]

For the boundary-matched radiation branch,

\[
\boxed{
q_+=(u^2+D)\gamma,
\qquad
q_-=(u^2-D)\gamma.
}
\]

Therefore

\[
\boxed{
q_0:=\frac{q_++q_-}{2}=u^2\gamma
}
\]

**exactly**, not merely perturbatively.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

And

\[
\boxed{
R_q:=\frac{q_+-q_-}{2}=D\gamma.
}
\]

Thus

\[
\boxed{
q_\pm=q_0\pm R_q
}
\]

is an exact affine fold on this radiation solution family.

Status: `PROVED_HERE`.

This means that the nonzero common correction seen in the **scale factor** `a` is a nonlinear coordinate artifact of taking a square root; it is absent in the physical spatial metric component `q=a^2\gamma`.

Status: `PROVED_HERE`.

This is an important correction to any attempt to interpret the scale-factor common term directly as the metric common `2PM` field.

---

## 8. Exact gauge-even / physical-odd grading in radiation

The boundary-matched radiation family is labelled by

\[
(c,D).
\]

At fixed coordinate time,

\[
u=t-c.
\]

A variation of the time-origin parameter gives

\[
\delta_c q_+
=\delta_c q_-
=-2u\,\delta c\,\gamma.
\]

Therefore the phase/time-origin direction is **even** between the two sheets.

Status: `PROVED_HERE`.

A variation of the signed radiation charge gives

\[
\delta_Dq_+=+\delta D\,\gamma,
\]

\[
\delta_Dq_-=-\delta D\,\gamma.
\]

Therefore the physical signed-energy direction is **odd**.

Status: `PROVED_HERE`.

Hence the published radiation solution family provides an exact homogeneous realization of the grading required earlier in the project:

\[
\boxed{
\text{gauge/time-origin even},
\qquad
\text{physical signed-source direction odd}.
}
\]

Status: `PROVED_HERE` on this solution family.

This is a benchmark, not yet a fundamental off-shell readout.

---

## 9. Why radiation is unique for the metric variable `q=a^2`

For the generic signed constant-w equation

\[
\dot a^2=1+\sigma D a^{-n},
\qquad n=1+3w,
\]

differentiation gives

\[
\boxed{
\ddot a
=-\sigma\frac n2 D a^{-n-1}.
}
\]

Let

\[
q=a^2.
\]

Then

\[
\ddot q
=2\dot a^2+2a\ddot a
\]

so

\[
\boxed{
\ddot q
=2+\sigma(2-n)D a^{-n}
=2+\sigma(1-3w)D a^{-1-3w}.
}
\]

Status: `PROVED_HERE`.

Therefore the signed source disappears from the physical spatial metric scale iff

\[
\boxed{1-3w=0,}
\]

i.e.

\[
\boxed{w=\frac13.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Radiation is the unique constant-w barotrope for which `q=a^2` obeys the source-independent equation

\[
\boxed{\ddot q=2.}
\]

This is the homogeneous metric counterpart of the special conformal/self-dual role of radiation found in earlier passes.

---

## 10. General single-EOS source-linearizing coordinate

Let

\[
Y=f(a).
\]

Then

\[
\ddot Y
=f''(a)\dot a^2+f'(a)\ddot a.
\]

Using the signed constant-w equations,

\[
\ddot Y
=f''(a)
+\sigma D a^{-n-1}
\left[
a f''(a)-\frac n2f'(a)
\right].
\]

Status: `PROVED_HERE`.

The signed source disappears exactly iff

\[
\boxed{
a f''-\frac n2f'=0.}
\]

The nonconstant solutions are

\[
\boxed{
f(a)=c_0+c_1a^{1+n/2}}
\]

or, with `n=1+3w`,

\[
\boxed{
Y_w\propto a^{\frac32(1+w)}.
}
\]

Status: `PROVED_HERE`.

For radiation,

\[
Y_{1/3}\propto a^2,
\]

which is precisely the spatial metric scale.

For dust,

\[
Y_0\propto a^{3/2},
\]

which is not a metric component.

Status: `PROVED_HERE`.

---

## 11. Two-EOS local reparametrization no-go

Suppose a single nonconstant local scalar reparametrization

\[
Y=f(a)
\]

is required to remove the signed source dependence for two distinct barotropic exponents `n_1\neq n_2`.

Then

\[
a f''-\frac{n_1}{2}f'=0,
\]

and

\[
a f''-\frac{n_2}{2}f'=0.
\]

Subtracting gives

\[
\boxed{
(n_1-n_2)f'=0.
}
\]

Since `n_1\neq n_2`,

\[
\boxed{f'=0.}
\]

Thus only a constant reparametrization exists.

Therefore:

\[
\boxed{
\texttt{REFUTED: one nontrivial local configuration coordinate can make sheet exchange a pure signed integration-constant flip for both dust and radiation.}
}
\]

This is exact within the signed open-FLRW benchmark.

For dust `n_1=1` and radiation `n_2=2`, the contradiction is immediate.

Status: `PROVED_HERE`.

This no-go does **not** exclude a phase-space or history-dependent map.

---

## 12. Matter response is essential in the zero-mode common correction

The hard-vacuum Moller formula involved the pure gravitational quadratic vertex. In the homogeneous sourced problem this is insufficient.

Write

\[
\mathcal E_0[a]=\dot a^2-1,
\]

and

\[
\mathcal E_0[a_\sigma]
=\sigma\varepsilon S[a_\sigma].
\]

Expand

\[
a_\sigma=a_0+\sigma\varepsilon r_1+\varepsilon^2c_2+\cdots.
\]

Let

\[
D_0:=D\mathcal E_0|_{a_0},
\]

and let `B_0` be its quadratic Hessian, so here

\[
D_0r=2\dot r,
\]

\[
\frac12B_0(r,r)=\dot r^2.
\]

Status: `PROVED_HERE`.

The first two orders are

\[
\boxed{D_0r_1=S_0,}
\]

and

\[
\boxed{
D_0c_2
=S'_0r_1-\frac12B_0(r_1,r_1).
}
\]

Therefore

\[
\boxed{
c_2
=G_0\left(S'_0r_1-\frac12B_0(r_1,r_1)\right).
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

The first term is the matter/source-response contribution. The second is the pure gravitational nonlinear residual.

---

## 13. Radiation sign check: naive hard transplant fails

For radiation,

\[
S_0=u^{-2},
\]

\[
r_1=-\frac1{2u},
\]

\[
r_1'=\frac1{2u^2}.
\]

Then

\[
S'_0r_1
=(-2u^{-3})\left(-\frac1{2u}\right)
=u^{-4},
\]

while

\[
\frac12B_0(r_1,r_1)
=(r_1')^2
=\frac1{4u^4}.
\]

Hence

\[
D_0c_2
=\frac{3}{4u^4},
\]

and

\[
\boxed{
c_2=-\frac1{8u^3}.}
\]

Status: `PROVED_HERE`, agreeing with the exact radiation solution.

If one incorrectly drops the matter-response term and imports only the pure-gravity piece, one gets instead

\[
\boxed{
c_{2,\mathrm{vac-only}}=+\frac1{24u^3}.}
\]

Status: `PROVED_HERE`.

Thus the naive hard-vacuum substitution gets **both the sign and the magnitude wrong**.

Therefore:

\[
\boxed{
\texttt{REFUTED: the hard }-G_SB\texttt{ formula can be transplanted unchanged to the FLRW zero mode.}
}
\]

The homogeneous constrained sector requires the full matter-response/Ward completion.

---

## 14. The radiation metric cancellation is the full response, not the vacuum response

For the scale factor, the full second-order common term is

\[
c_2=-\frac1{8u^3}.
\]

But the spatial metric scale is

\[
q=a^2.
\]

Its quadratic common correction is

\[
\delta q_{common}^{(2)}
=r_1^2+2u c_2.
\]

For radiation,

\[
\frac1{4u^2}
+2u\left(-\frac1{8u^3}\right)
=0.
\]

Therefore

\[
\boxed{
\delta q_{common}^{(2)}=0.
}
\]

Status: `PROVED_HERE`.

This is exactly the perturbative form of the affine metric identity

\[
q_++q_-=2u^2\gamma.
\]

The cancellation uses both gravitational nonlinearity and matter response.

---

## 15. General metric common correction and radiation uniqueness

For the generic `n>1` perturbative solution,

\[
q_\sigma=a_\sigma^2
=u^2+2\sigma\varepsilon u r_n
+\varepsilon^2(r_n^2+2u c_n)+\cdots.
\]

The common quadratic spatial-metric coefficient is

\[
\boxed{
r_n^2+2u c_n
=
\frac{n(2-n)}{4(n-1)^2(2n-1)}u^{2-2n}.
}
\]

Status: `PROVED_HERE`.

It vanishes at

\[
\boxed{n=2}
\]

and, outside the singular/degenerate `n=0` corner, only there.

Thus the radiation cancellation is not generic.

Status: `PROVED_HERE`.

---

## 16. Pure-vacuum homogeneous scattering space is trivial modulo gauge

For open vacuum FLRW,

\[
\dot a^2=1,
\qquad
\ddot a=0.
\]

The expanding solutions are

\[
\boxed{a=t-c.}
\]

After fixing the expanding orientation and quotienting the time-origin shift, there is no nontrivial homogeneous pure-gravity physical datum.

Status: `PROVED_HERE`.

Therefore the nontrivial radiation parameter `D` is not a homogeneous vacuum graviton datum. It is a constrained charge fixed by the coupled matter/gravity solution.

Status: `PROVED_HERE`.

Consequently, a nontrivial cosmological sheet map must be defined on the **coupled constrained solution space** or via a gravitational boundary charge that equals the matter charge on shell. It cannot arise from a nontrivial pure-vacuum homogeneous Moller block, because that block is absent.

Status: `PROVED_HERE`.

---

## 17. Boundary charge versus naive local phase-space continuation

On the published plus radiation branch,

\[
D=a^2(1-K^2),
\qquad K=\dot a
\]

on shell.

The exact boundary relation

\[
b^2=a^2-2D
\]

can therefore be rewritten on shell as

\[
\boxed{
b=a\sqrt{2K^2-1}.}
\]

Status: `PROVED_HERE`.

But promoting this identity to a time-local phase-space readout `B(a,K)` is exactly the continuation already tested in the Legendre radiation calculation, where it fails the necessary scalar-source condition.

Status: `REFUTED` for the local promotion.

Therefore a surviving zero-mode Moller completion must **not** identify its off-shell boundary charge with the naive local expression

\[
D[a,K]=a^2(1-K^2)
\]

away from the solution graph.

Status: `PROVED_HERE` as a consequence of the previous no-go.

The charge must remain a genuinely boundary/history functional off shell, or the historical source target must be changed.

---

## 18. On-shell geometry does not determine the scalar source

Let

\[
\mathscr J_0[z]
\]

be any off-shell extension of the zero-mode boundary readout that reproduces the same physical Moller map on the parent solution surface

\[
\mathcal E[z]=0.
\]

For any covariant operator/functional `A[z]` of the appropriate tensor type, define

\[
\boxed{
\mathscr J_A[z]
=\mathscr J_0[z]+A[z]\,\mathcal E[z].
}
\]

Then on shell

\[
\boxed{
\mathscr J_A=\mathscr J_0.
}
\]

Status: `PROVED_HERE`.

But its derivative on shell is

\[
\boxed{
D\mathscr J_A
=D\mathscr J_0+A\,D\mathcal E.
}
\]

Status: `PROVED_HERE`.

Therefore the chain-rule matter source

\[
(D\mathscr J_A)^\dagger\Pi_-
\]

changes although the entire on-shell FLRW geometry is unchanged.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Thus the boundary-matched radiation relation

\[
q_\pm=(u^2\pm D)\gamma
\]

by itself does **not** predict the nonlinear Hamiltonian cross-source coefficient or the published factor `V=b/a`.

Status: `PROVED_HERE`.

An additional off-shell selection principle is mathematically necessary.

---

## 19. Lapse-jet form of the same ambiguity

In homogeneous canonical language, let the minus readout have lapse `L(N,z)` and scale factor `B(N,z)`. A conserved constant-w matter term is

\[
\boxed{H_w^-=L\,E_wB^{-3w}.}
\]

Then the parent lapse source is

\[
\boxed{
\partial_NH_w^-
=E_wB^{-3w}
\left[
L_N-3wL\frac{B_N}{B}
\right].
}
\]

Status: `PROVED_HERE`.

The on-shell Moller map fixes

\[
L|_{phys}=1,
\qquad
B|_{phys}=b(t),
\]

but does not by itself fix the off-shell derivatives

\[
L_N|_{phys},
\qquad
B_N|_{phys}.
\]

Status: `PROVED_HERE`.

Those are exactly the data entering the scalar source above.

Hence an apparent match of an on-shell scale-factor relation to `V=b/a` is not yet a derivation of the Janus source law.

Status: `PROVED_HERE`.

---

## 20. What is genuinely gained

The zero-mode analysis is not a failure. It gives a sharp positive benchmark:

\[
\boxed{
\text{published radiation FLRW}
\Longrightarrow
q_\pm=q_0\pm D\gamma
}
\]

with exact gauge-even / physical-odd grading.

Status: `PROVED_HERE`.

This is the cleanest explicit homogeneous realization found so far of the abstract fiber-grading requirement.

But it also identifies the missing mathematical object:

\[
\boxed{
\text{a reparametrization-covariant off-shell extension of the boundary charge/readout}
}
\]

whose derivative, not merely its on-shell value, must be fixed.

Status: `PROVED_HERE` as the next requirement.

---

## 21. New no-go and surviving escape

The following statement is now `REFUTED`:

\[
\boxed{
\text{one EOS-independent local configuration variable }Y=f(a)
\text{ provides a universal dust+radiation zero-mode sheet reflection.}
}
\]

The proof is the two-EOS differential system of Section 11.

The following remains open:

\[
\boxed{
\text{one history/boundary functional charge and readout works across the dust-radiation transition.}
}
\]

Status: `CONJECTURE`.

It must incorporate a Dollard-type long-range dressing in the dust regime and reduce to the exact affine radiation fold in the radiation regime without becoming explicitly matter-species dependent at the fundamental level.

---

## 22. Next decisive calculation

The next calculation should not guess another algebraic `b(a)` or `b(a,K)`.

It should construct a homogeneous covariant-phase-space / Hamilton-Jacobi boundary charge

\[
\boxed{\mathcal D[z]}
\]

such that:

1. on the radiation solution space, `mathcal D=D` and
   \[
   q_\pm=(u^2\pm\mathcal D)\gamma;
   \]
2. on the dust solution space, `mathcal D` is defined with the necessary logarithmic/Dollard subtraction;
3. `mathcal D` is invariant under reparametrizations/time-origin gauge;
4. its off-shell first variation is specified by a variational principle rather than by arbitrary `A\mathcal E` additions;
5. the induced lapse/scalar source is then compared with the historical dust/radiation factors.

Only after such an off-shell boundary charge is fixed is a comparison with `V=1` or `V=b/a` predictive.