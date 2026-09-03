# beta0=+4: dust late-acceleration no-go, conformal/JSG test, and minimal repair target

**Date:** 2026-09-03

**Scope.** This pass starts from the global reciprocal candidate

\[
 b=\frac{A_*^2}{a},\qquad
 N_-=-\frac ba N_+,
\]

obtained in `2026-09-03_global_milne_inversion_beta4_and_barotropic_duality.md`, and tries to falsify it before any 3+1 extension.

The result is mixed but sharp:

1. the `beta_0=+4` metric/lapse map survives as an exact **Milne/conformal zero-mode involution**;
2. it **cannot**, by itself with minimal matter, reproduce both the published Janus dust and radiation transports;
3. with conserved positive plus-dust and conserved negative-sector dust, its repulsive dust term decays too fast to generate a decelerating matter era followed by late acceleration;
4. the Milne reciprocal map is a conformal inversion, not the JSG `PT` map: translations are exchanged with special conformal generators rather than sent to minus themselves;
5. the minimal possible repair is therefore not another graviton or another metric, but a separately derived **matter/pull-over Jacobian** in the chain rule. The exact scalar required is identified below.

All important claims use the project status vocabulary.

---

## 1. Source benchmark: Janus dust and radiation do not use the same transport scalar

In the 2021 Janus radiative-era paper, compatibility gives

\[
\boxed{V=W=1}\qquad\text{for dust},
\]

while for radiation

\[
\boxed{V=\frac ba,\qquad W=\frac ab}.
\]

Status: `SOURCE_JANUS`.

Equivalently, for a constant barotropic index `w`, the already independently rederived FLRW transport is

\[
\boxed{V=\left(\frac ba\right)^{3w}}.
\]

Status: `PROVED_HERE` under the common-marker FLRW transport assumptions already recorded in the project.

This distinction is the datum the global completion must reproduce rather than reinterpret away.

---

## 2. Assumptions of the candidate tested here

Use units `c=1`. Let `a` be the plus scale factor and take the hyperbolic curvature normalization only for convenience; the acceleration result below is independent of the curvature constant.

The global reciprocal metric readout is

\[
\boxed{b=A_*^2/a},
\]

and the antichronous lapse ratio is

\[
\boxed{\ell:=\frac{|N_-|}{N_+}=\frac ba}.
\]

For a minus-sector barotrope with positive modulus `E_->0`,

\[
H_-^{\rm bare}=E_-b^{-3w},
\]

and the Janus relative sign in the parent reduced constraint gives

\[
U_-=-\mu\ell H_-^{\rm bare}.
\]

Status of the metric/lapse rule as a physical completion: `CONJECTURE`.

The algebraic consequences below: `PROVED_HERE`.

---

## 3. General power-lapse theorem: one EOS-independent slope cannot reproduce both Janus eras

First generalize the lapse magnitude to

\[
\ell=e^{g(x)},\qquad x:=\ln u_0,\qquad \frac ba=u_0^4.
\]

For a pure power law

\[
g(x)=\beta x,
\]

we have

\[
\ell=\left(\frac ba\right)^{\beta/4}.
\]

Using `b=A_*^2/a`,

\[
U_-=-\mu E_-\ell b^{-3w}
\propto -a^{3w-\beta/2}.
\]

Writing this as

\[
U_-\propto-a^{-3w_*}
\]

gives

\[
\boxed{w_*=\frac\beta6-w}.
\]

Status: `PROVED_HERE`.

To reproduce the **same EOS scaling** in the plus parent equation, one needs `w_*=w`, hence

\[
\boxed{\beta=12w}.
\]

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{w=0\;\Rightarrow\;\beta=0}\qquad\text{(dust)},
\]

whereas

\[
\boxed{w=\frac13\;\Rightarrow\;\beta=4}\qquad\text{(radiation)}.
\]

Thus the statement

> one universal EOS-independent metric/lapse power law can encode the whole Janus FLRW cross transport for both dust and radiation

is

\[
\boxed{\texttt{REFUTED}}.
\]

This is stronger than the previously noted dust mismatch for `beta_0=4`: it identifies the minimal conflicting assumption.

### Exact finite version

The desired same-EOS parent Hamiltonian scales as

\[
U_{\rm desired}\propto-a^{-3w}.
\]

Since `H_-^{bare}=E_-b^{-3w}`, the required lapse-only factor would have to be

\[
\ell_{\rm required}=\left(\frac ba\right)^{3w}.
\]

Thus dust requires `ell=1`, while radiation requires `ell=b/a`. No single matter-independent `ell(a,b)` can equal both at the same metric state.

Status: `PROVED_HERE`.

Hence the no-go does not rely on linearization at the self-dual point.

---

## 4. Two-dust Friedmann law for the beta0=+4 metric-only candidate

Now include conserved ordinary plus dust as well as minus dust.

Let

\[
U_+=\mu E_+,
\qquad E_+>0,
\]

and for `beta_0=4`, `w_-=0`,

\[
U_-=-\mu E_-\frac ba
=-\mu E_-\frac{A_*^2}{a^2}.
\]

Use the reduced gravitational constraint

\[
C=-\frac{p_a^2}{12a}-3ka+U_++U_-=0,
\]

where `k` is the FLRW curvature index in this normalization. With

\[
p_a=-6a\dot a
\]

for `N_+=1`, one obtains

\[
\boxed{
\dot a^2
=-k+\frac{A}{a}-\frac{D}{a^3},
}
\]

where

\[
\boxed{A:=\frac{\mu E_+}{3}>0,\qquad
D:=\frac{\mu E_-A_*^2}{3}>0.}
\]

Status: `PROVED_HERE` under the reduced candidate assumptions.

Differentiating on any non-turning segment and extending by continuity gives

\[
\boxed{
\ddot a
=-\frac{A}{2a^2}+\frac{3D}{2a^4}.
}
\]

Status: `PROVED_HERE`.

The acceleration changes sign only at

\[
\boxed{a_t^2=\frac{3D}{A}}.
\]

For increasing `a`:

\[
a<a_t\Rightarrow\ddot a>0,
\]

\[
a>a_t\Rightarrow\ddot a<0.
\]

Thus the only possible sign transition on an expanding branch is

\[
\boxed{\text{acceleration}\;\longrightarrow\;\text{deceleration}},
\]

never

\[
\boxed{\text{deceleration}\;\longrightarrow\;\text{late acceleration}}.
\]

Status: `PROVED_HERE`.

Consequently the claim

> the universal `beta_0=+4` metric-only reciprocal dust completion can reproduce a decelerating positive-matter era followed by negative-sector-driven late acceleration

is

\[
\boxed{\texttt{REFUTED}}.
\]

The reason is structural: the plus-dust attraction scales as `a^{-2}` in `ddot a`, whereas the reciprocal minus-dust repulsion scales as `a^{-4}` and therefore loses relative importance as the universe expands.

---

## 5. Adding radiation does not reverse the direction of the transition

Allow any net radiation coefficient `B` (positive or negative depending on the balance of plus and minus radiation). Then

\[
\boxed{
\dot a^2=-k+\frac Aa+\frac{B}{a^2}-\frac{D}{a^3}
}
\]

and

\[
\boxed{
\ddot a=-\frac{A}{2a^2}-\frac{B}{a^3}+\frac{3D}{2a^4}.
}
\]

The sign is controlled by

\[
F(a):=Aa^2+2Ba-3D,
\]

with

\[
\ddot a=-\frac{F(a)}{2a^4}.
\]

For `A>0,D>0`, the two roots satisfy

\[
a_+a_-=-\frac{3D}{A}<0.
\]

Therefore exactly one root is positive, independently of the sign of `B`. Since

\[
F(0)=-3D<0,
\qquad
F(a)\to+\infty
\quad(a\to\infty),
\]

the unique positive crossing is again

\[
\boxed{\ddot a>0\to\ddot a<0}
\]

as `a` increases.

Status: `PROVED_HERE`.

Thus adding the radiation term does not rescue late-onset acceleration while conserved positive dust remains present and the reciprocal minus-dust term has the `beta_0=4` scaling.

---

## 6. Independent check through the effective EOS duality

For `beta_0=4`, the duality derived previously is

\[
w_*=\frac23-w.
\]

Minus dust `w=0` is therefore seen by the plus reduced equation as a signed component with

\[
\boxed{w_*=\frac23}.
\]

Its effective density scales as

\[
\rho_{\rm eff,-}\propto-a^{-3(1+w_*)}= -a^{-5},
\]

hence

\[
\frac{\ddot a}{a}\propto+a^{-5}
\quad\Rightarrow\quad
\ddot a\propto+a^{-4},
\]

which agrees exactly with the direct differentiation above.

Status: `PROVED_HERE`.

This provides an independent scaling check of the dust no-go.

---

## 7. Why radiation was an accidental fixed point of the metric-only identification

Define

\[
\Omega:=\frac ba.
\]

The full-spacetime reciprocal candidate is

\[
g_-=\Omega^2g_+,
\]

so in four dimensions

\[
\boxed{
\sqrt{\frac{|g_-|}{|g_+|}}=\Omega^4.
}
\]

Status: `PROVED_HERE`.

For a minus perfect fluid with constant `w`,

\[
\rho_-\propto b^{-3(1+w)}.
\]

A bare full-volume transport therefore gives

\[
\Omega^4\rho_-
\propto
\boxed{\Omega^{1-3w}a^{-3(1+w)}}.
\]

Status: `PROVED_HERE`.

The unwanted extra factor is

\[
\boxed{\Omega^{1-3w}}.
\]

For radiation,

\[
w=\frac13\Rightarrow\Omega^{1-3w}=1,
\]

which explains why the `beta_0=4` Weyl/Milne readout reproduces the radiation scaling exactly.

For dust,

\[
w=0\Rightarrow\Omega^{1-3w}=\Omega,
\]

which is exactly the extra factor responsible for the mismatch.

Status: `PROVED_HERE`.

### Trace interpretation

In signature `(-,+,+,+)`, a perfect fluid has

\[
T^\mu{}_{\mu}=-\rho+3p=(-1+3w)\rho.
\]

Hence

\[
1-3w=-\frac{T^\mu{}_{\mu}}{\rho}.
\]

In the opposite signature the trace changes sign but the special role of `w=1/3` is unchanged.

Thus the exact success for radiation is tied to its trace-free character.

Status: `PROVED_HERE` as an algebraic observation.

---

## 8. Minimal repair target: separate metric lapse from matter/pull-over transport

The previous pass effectively identified the published Janus radiation scalar `V=b/a` with the reciprocal lapse ratio `ell=b/a`.

That identification is now seen to be accidental to the radiation fixed point.

The published/common-marker Janus transport wants

\[
V_w=\Omega^{3w},
\]

whereas the reciprocal metric readout contributes

\[
\ell=\Omega.
\]

Therefore the exact additional scalar required to recover the published FLRW EOS scaling is

\[
\boxed{
Z_w:=\frac{V_w}{\ell}=\Omega^{3w-1}.
}
\]

Status: `PROVED_HERE` as a necessary algebraic factor.

Special cases:

\[
\boxed{Z_{dust}=\Omega^{-1}=a/b},
\]

\[
\boxed{Z_{rad}=1}.
\]

Status: `PROVED_HERE`.

Equivalently,

\[
Z_w\,\Omega^4\rho_-
=\Omega^{3+3w}\rho_-
\propto a^{-3(1+w)},
\]

which is exactly the Janus common-marker cancellation of the minus scale factor.

Status: `PROVED_HERE`.

### What this does NOT prove

It does **not** prove that one is free to multiply the minus matter action by `Z_w`. Doing that naively could change the minus-sector matter equations and violate the requirement that each matter sector follow its own metric geodesics.

The only acceptable constructive use is to derive `Z_w` from an existing zero-DOF structure, for example:

- the pull-over/current-density chain rule;
- a Taub/current 3-form transport;
- a Weyl weight of matter variables;
- or another Diff-equivariant matter reconstruction already implicit in the Janus variation.

The statement

> `Z_w` is dynamically generated by such a chain rule without new DOF and without changing own-sector matter motion

has status

\[
\boxed{\texttt{CONJECTURE}}.
\]

This is now the highest-value constructive test of the global branch.

---

## 9. Global Milne inversion as a conformal transformation

On the timelike Minkowski cone, write

\[
x^2=\eta_{\mu\nu}x^\mu x^\nu<0.
\]

The reciprocal Milne map `t\mapsto A_*^2/t` is represented by

\[
\boxed{
I_{A_*}:x^\mu\mapsto
-\frac{A_*^2x^\mu}{x^2}.
}
\]

For `x^\mu=t n^\mu`, `n^2=-1`, this gives

\[
I_{A_*}(x)^\mu=\frac{A_*^2}{t}n^\mu.
\]

It is an involutive conformal inversion.

Status: `PROVED_HERE`.

Let the conformal generators be

\[
P_\mu=\partial_\mu,
\]

\[
D=x^\alpha\partial_\alpha,
\]

\[
K_\mu=(2x_\mu x^\alpha-x^2\delta_\mu^{\alpha})\partial_\alpha,
\]

\[
M_{\mu\nu}=x_\mu\partial_\nu-x_\nu\partial_\mu.
\]

Directly differentiating `I_{A_*}` gives

\[
\boxed{I_{A_*\,*}P_\mu=A_*^{-2}K_\mu},
\]

and, because `I_{A_*}^2=1`,

\[
\boxed{I_{A_*\,*}K_\mu=A_*^2P_\mu}.
\]

Also

\[
\boxed{I_{A_*\,*}D=-D},
\]

\[
\boxed{I_{A_*\,*}M_{\mu\nu}=+M_{\mu\nu}}.
\]

Status: `PROVED_HERE` (up to the conventional overall sign chosen in the definition of `K_\mu`; the exchange `P\leftrightarrow K` is convention independent).

---

## 10. JSG grading test: direct identification fails

The Janus Symplectic Group coadjoint action gives, for the `PT` component,

\[
\boxed{P^\mu\mapsto-P^\mu},
\]

while the Lorentz moment matrix is even under the combined `PT`; equivalently its angular-momentum/passsage block has the even grading already recorded in the project.

Status: `SOURCE_JANUS`.

The global reciprocal Milne inversion instead gives

\[
P_\mu\mapsto A_*^{-2}K_\mu,
\]

not `-P_\mu`.

Therefore the statement

> the global `beta_0=4` Milne reciprocal inversion is itself the JSG `PT` transformation on the Poincare generators

is

\[
\boxed{\texttt{REFUTED}}.
\]

This conclusion is insensitive to sign conventions for `K_\mu`: translations are exchanged with special conformal transformations rather than preserved as the translation subspace.

The map does nevertheless have the conformal grading

\[
\boxed{D\;\text{odd},\qquad M_{\mu\nu}\;\text{even}}.
\]

Status: `PROVED_HERE`.

A possible interpretation is that the homogeneous logarithmic-scale mode is naturally tied to the conformal dilation generator, while the hard/local JSG grading remains realized by the separate asymptotic PT/deck structure already established in the project.

Status of that interpretation: `CONJECTURE`.

A nontrivial gluing between the hard Poincare/PT block and the global conformal zero mode is therefore still required.

---

## 11. The reciprocal map is not an infinity-to-infinity scattering deck

For the Milne radial parameter,

\[
t\to\infty\quad\Rightarrow\quad t'=\frac{A_*^2}{t}\to0.
\]

Thus the reciprocal inversion exchanges the asymptotic large-scale end with the cone tip/self-dual side rather than mapping future infinity to an opposite asymptotic infinity.

Status: `PROVED_HERE`.

This is a second independent reason not to identify it with the hard Moller/PT scattering deck.

---

## 12. Can symmetry fix A_*? No, not by itself

Define the reciprocal reflection on positive scale factors

\[
R_A(a)=\frac{A^2}{a}.
\]

Let a dilation be

\[
S_c(a)=ca.
\]

Then

\[
\boxed{S_cR_AS_c^{-1}=R_{cA}}.
\]

Status: `PROVED_HERE`.

Therefore all positive values of `A_*` are conjugate under scale dilations. The conformal/Milne symmetry alone selects the **form** of the inversion but not its dimensionful radius.

The statement

> scale-free Milne/conformal reciprocity by itself fixes a unique physical `A_*`

is

\[
\boxed{\texttt{REFUTED}}.
\]

A dimensionful datum is required.

The previously found sharp radiation-to-dust matching condition

\[
E_R=E_MA_*
\]

can be used to select

\[
A_*=E_R/E_M,
\]

but then the scale is fixed by matter/boundary data, not predicted by the reciprocal symmetry.

Status: `PROVED_HERE` under the sharp-transition assumptions; physical selection principle `CONJECTURE`.

---

## 13. Minimal-assumption diagnosis

The `beta_0=+4` result should not be discarded wholesale. What is refuted is the stronger package

\[
\boxed{
\text{reciprocal metric/lapse alone}
+\text{minimal barotropic matter}
+\text{one universal EOS-independent transport}
}
\]

as a completion reproducing both published dust and radiation and the desired late-time dust acceleration.

Status: `REFUTED`.

The surviving pieces are:

1. `b=A_*^2/a` is an exact global spatial involution — `PROVED_HERE`;
2. `N_-=-(b/a)N_+` gives exact Milne-to-Milne conformal inversion — `PROVED_HERE`;
3. radiation is the trace-free fixed point and is reproduced exactly — `PROVED_HERE`;
4. direct JSG/PT identification of this global inversion fails — `REFUTED`;
5. a separate zero-DOF matter/pull-over chain-rule factor `Z_w` could in principle repair the EOS mismatch — `CONJECTURE`.

Thus the **minimal hypothesis to modify** is not the one-phase-space principle and not the absence of a second graviton. It is the identification

\[
\boxed{\text{all cross transport} \equiv \text{metric lapse/volume readout}.}
\]

The next construction should instead test the factorization

\[
\boxed{
\text{cross chain rule}
=\text{metric reciprocal Jacobian}\times\text{matter pull-over Jacobian}
}
\]

with

\[
\boxed{Z_w=\left(\frac ba\right)^{3w-1}}
\]

on FLRW, derived rather than inserted.

---

## 14. Immediate next tests

### P0-A — derive or kill Z_w from a genuine matter chain rule

Use a concrete perfect-fluid/Taub or conserved-current action on the minus sheet, the reciprocal metric map, and the parent variation. Determine whether the pull-over of the matter variables generates

\[
Z_w=\Omega^{3w-1}
\]

without changing the own-sheet Euler/geodesic equations and without adding a canonical pair.

A failure is a clean no-go for the global reciprocal branch as a Janus completion.

### P0-B — mixed dust+radiation consistency

If `Z_w` exists separately for each matter sector, verify that a mixture

\[
T=T_{dust}+T_{rad}
\]

is transported linearly with the two weights and that Bianchi closes without making the gravitational readout depend on the decomposition of `T` in a nonlocal or ambiguous way.

### P0-C — hard/global gluing

Keep the already established hard/asymptotic PT/Moller grading separate. Construct a phase-space decomposition in which the global scalar inversion acts on the finite-dimensional zero mode while hard radiative modes use the PT/deck map, and test the full symplectic form including boundary terms.

Do not attempt the full inhomogeneous 3+1 scalar readout before P0-A and P0-B pass.
