# Radiation source sign selects an odd scalar tangent and excludes the bare two-branch scalar completion

**Date:** 2026-09-06

## Purpose

The previous pass classified, under stated pointwise assumptions, the two DeWitt-conformal spatial metric involutions fixing a reference metric and acting as `-I` on the traceless shape tangent:

1. full inversion, shape odd and volume odd;
2. unimodular inversion, shape odd and volume even.

This pass asks which branch can reproduce the **linear Janus source sign simultaneously in the hard TT and source-rich scalar/radiation channels**.

The answer is sharp:

- the hard TT difference source fixes the global orientation factor;
- with that factor fixed, independent radiation pressure forces the source-visible scalar volume Jacobian to be odd;
- therefore the volume-even unimodular branch cannot be the complete scalar readout;
- combining this with the pointwise conformal classification and the healthy scalar benchmark excludes the entire **bare fixed-reference pointwise DeWitt-conformal class** as a complete scalar completion.

The surviving interpretation is that the DeWitt-conformal inversion is a hard physical-graviton deck, while the scalar/volume readout must be constraint/FP reconstructed from the same parent state.

---

## 1. Sign convention inherited from the oriented parent Hamiltonian

Let

\[
\eta=-1
\]

be the antichronous/opposite-normal sign at the symmetric background, and let

\[
\varepsilon_-=\pm1
\]

be the single orientation of the minus matter canonical block in the parent generator.

For a source-visible gravitational channel `A`, define the linear readout parity

\[
\boxed{
Dg_-|_A=\gamma_A Dg_+|_A,
\qquad \gamma_A=\pm1.
}
\]

The previously derived orientation-square theorem gives the relative sign of the minus matter contribution in that channel as

\[
\boxed{
s_A=\varepsilon_-\eta\gamma_A.}
\]

The Janus difference-source target is

\[
\boxed{s_A=-1.}
\]

Status: the sign-square identity is `PROVED_HERE` in the earlier orientation pass; the notation `s_A` is introduced here.

Define for brevity

\[
\boxed{\kappa:=\varepsilon_-\eta.}
\]

Then

\[
s_A=\kappa\gamma_A.
\]

---

## 2. Hard TT already fixes the global orientation factor

Both pointwise inversion branches have the hard traceless tangent

\[
\boxed{\gamma_{TT}=-1.}
\]

Demanding the Janus difference source in the hard TT channel gives

\[
\kappa\gamma_{TT}=-1.
\]

Hence

\[
\boxed{\kappa=+1.}
\]

Equivalently,

\[
\boxed{\varepsilon_-\eta=+1.}
\]

For the preferred antichronous choice `eta=-1`, this reproduces

\[
\boxed{\varepsilon_-=-1.}
\]

Status: `PROVED_HERE`.

This fixes the orientation factor once and for all; it cannot be chosen separately in the scalar and TT channels without making the matter symplectic/action orientation mode-dependent.

---

## 3. Radiation makes the scalar-volume sign source-visible

Consider a perfect-fluid matter sector on a spatial slice.  The spatial metric variation enters schematically as

\[
\delta S_m
=\frac12\int dt\,d^3x\,
N\sqrt q\,T^{ij}\delta q_{ij}
+\cdots.
\]

For an isotropic spatial-volume variation

\[
\delta q_{ij}=2\,\delta\rho\,q_{ij},
\]

we have

\[
T^{ij}q_{ij}=3p,
\]

so

\[
\boxed{
\delta S_m|_{vol}
=3\int N\sqrt q\,p\,\delta\rho
+\cdots.
}
\]

Status: `PROVED_HERE`.

For dust, `p=0`, so this channel is blind to the sign.  For radiation,

\[
p=\frac13\rho
\]

and it is source-rich.

Thus radiation is a cleaner sign selector than dust for the spatial scalar/volume Jacobian.

---

## 4. Scalar volume parity required by a difference source

Let

\[
\boxed{
\delta\rho_-=\gamma_V\,\delta\rho_+
}
\]

at the symmetric background, where `rho` is the logarithmic spatial-volume variable in

\[
q=e^{2\rho}\hat q,
\qquad \det\hat q=1.
\]

The relative minus pressure source in the parent volume variation is

\[
\kappa\gamma_V p_-.
\]

The desired difference combination is

\[
\boxed{p_+-p_-.}
\]

Since the hard TT sector already fixed

\[
\kappa=+1,
\]

radiation therefore requires

\[
\boxed{\gamma_V=-1.}
\]

Status: `PROVED_HERE` under the already adopted oriented-parent sign convention and the target of a difference source in the radiation scalar channel.

This result is independent of the nonlinear scalar common second jet.

---

## 5. Neutral-radiation witness

The sign selection can be seen without any detailed scalar equations.

Take a neutral symmetric radiation configuration

\[
p_+=p_-=p\neq0.
\]

For the desired difference source,

\[
p_+-p_-=0.
\]

With `kappa=+1`:

- if `gamma_V=-1`, the parent spatial-volume source cancels;
- if `gamma_V=+1`, it becomes
  \[
  \boxed{p_++p_-=2p\neq0.}
  \]

Thus a volume-even scalar readout leaves a spurious source on a neutral radiation background.

Status: `PROVED_HERE` as a source-rich witness.

This witness is invisible in pressureless dust and is therefore genuinely new information supplied by the radiation sector.

---

## 6. Consequence for the two pointwise DeWitt branches

The two classified branches have:

### Branch A — full inversion

\[
\gamma_{TT}=-1,
\qquad
\gamma_V=-1.
\]

Hence with `kappa=+1`:

\[
\boxed{s_{TT}=s_V=-1.}
\]

It passes the linear source-sign parity test in both hard and radiation-volume channels.

### Branch B — unimodular inversion

\[
\gamma_{TT}=-1,
\qquad
\gamma_V=+1.
\]

Hence with the same globally fixed `kappa=+1`:

\[
\boxed{s_{TT}=-1,
\qquad
s_V=+1.}
\]

It gives a TT difference source but a radiation-volume **sum** source.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: the bare volume-even unimodular inversion is the complete source-visible spatial readout for both TT and radiation scalar channels}
}
\]

under the one-orientation parent assumptions.

---

## 7. Changing the global matter orientation does not rescue Branch B

One might try to choose

\[
\kappa=-1
\]

so that Branch B gives a scalar-volume difference:

\[
\kappa\gamma_V=(-1)(+1)=-1.
\]

But then the hard TT sign becomes

\[
\kappa\gamma_{TT}=(-1)(-1)=+1,
\]

i.e. a sum source.

Thus no single global `kappa` can make both Branch-B channels odd:

\[
\boxed{
\nexists\,\kappa\in\{\pm1\}
\text{ such that }
\kappa\gamma_{TT}=\kappa\gamma_V=-1
}
\]

when

\[
(\gamma_{TT},\gamma_V)=(-1,+1).
\]

Status: `PROVED_HERE`.

The only escapes are to change a named assumption: make the scalar source arise from constraint/normal terms outside the bare spatial Branch-B Jacobian, abandon the target difference sign in that channel, or introduce a mode-dependent matter orientation, the latter being outside the present architecture.

---

## 8. Branch A passes the sign test but is not a complete scalar dynamics

Branch A has the correct linear parity in both shape and volume channels.

However two earlier results remain in force:

1. fixed homogeneous inverse-soldering with
   \[
   q_+=a^2\gamma,
   \qquad
   \bar q=\ell^2\gamma
   \]
   implies
   \[
   \boxed{a_-=\ell^2/a_+}
   \]
   and does not generically satisfy the published Janus opposite-acceleration FLRW equations (`NG-057`, `REFUTED`);
2. the strict symmetric second-order coefficient of exact inverse-soldering is
   \[
   \boxed{\mu=\frac12,}
   \]
   while the documented scalar Layer-I healthy region in the tested family is
   \[
   \boxed{\mu>\frac32.}
   \]

Therefore Branch A passes the source-sign parity test but fails as the complete **fixed-reference bare scalar completion** in the currently tested scalar family.

Status: `PROVED_HERE` synthesis of earlier `REFUTED` / `PROVED_HERE` results.

---

## 9. Direct FLRW exhaustion of the two fixed-reference pointwise branches

Let

\[
q_+=A^2\gamma,
\qquad
\bar q=L^2\gamma.
\]

### Branch A

\[
q_-=\bar q q_+^{-1}\bar q
=\frac{L^4}{A^2}\gamma,
\]

so

\[
\boxed{B=\frac{L^2}{A}.}
\]

This is precisely the fixed homogeneous inverse-soldering relation already excluded as a generic representation of the published Janus FLRW dynamics by `NG-057`.

### Branch B

The relative determinant is

\[
d=\frac{\det q_+}{\det\bar q}
=\frac{A^6}{L^6}.
\]

Therefore

\[
q_-^{uni}
=d^{2/3}\bar q q_+^{-1}\bar q
=\frac{A^4}{L^4}\frac{L^4}{A^2}\gamma
=A^2\gamma.
\]

Hence

\[
\boxed{B=A.}
\]

Status: `PROVED_HERE`.

But the published Janus FLRW system has distinct scale factors `a,b` generically and is already known not to be a one-state local redundancy.

Thus:

\[
\boxed{
\texttt{REFUTED: a fixed-reference bare pointwise DeWitt-conformal inversion branch by itself reproduces the generic published Janus FLRW scalar sector.}
}
\]

Status: `REFUTED` under the fixed-reference same-slice assumptions.

---

## 10. Strong combined no-go for the current bare scalar class

Combine:

1. hard TT source difference fixes
   \[
   \kappa=+1;
   \]
2. source-rich radiation then forces
   \[
   \gamma_V=-1;
   \]
3. pointwise DeWitt-conformal classification with shape odd and volume odd selects Branch A, exact full inversion;
4. Branch A fixes the symmetric bare scalar quadratic coefficient
   \[
   \mu=\frac12;
   \]
5. the tested healthy scalar Layer-I family requires
   \[
   \mu>\frac32.
   \]

Therefore:

\[
\boxed{
\texttt{REFUTED: within the fixed-reference bare pointwise DeWitt-conformal anti-cotangent class, one can realize simultaneously}
}
\]

\[
\boxed{
\texttt{hard TT difference source + radiation scalar difference source + the documented healthy scalar second jet.}
}
\]

Status: `REFUTED` under the explicit class assumptions.

This is not a no-go for the full one-parent architecture, because the scalar gravitational sector is not an independent reduced graviton configuration direction.

---

## 11. Minimal hypothesis that must change

The minimal surviving change is now much clearer:

\[
\boxed{
\text{the pointwise DeWitt-conformal involution should act only on the physical hard graviton configuration fiber, not on the full constrained scalar metric output.}
}
\]

The scalar/volume metric components must instead be reconstructed by the Hamiltonian/gauge constraints and full FP connection from the same parent phase-space state and the two independent matter sectors.

Then it is possible, in principle, to have simultaneously:

\[
\boxed{
Dg_-|_{scalar}=-Dg_+|_{scalar}
}
\]

at first order for the source sign, while the even second jet is constraint-generated and can differ from the bare inverse-soldering value `mu=1/2`.

Status: `CONJECTURE` as the surviving completion mechanism.

No new canonical scalar gravitational pair is required by this statement.

---

## 12. Exact densitized-lapse identity for both inversion branches

The previous conformal-anchor pass found for Branch A

\[
N_-=-J_3N_+,
\qquad
J_3=\sqrt{\frac{\det q_-}{\det q_+}}.
\]

But by definition

\[
\sqrt{q_-}=J_3\sqrt{q_+}.
\]

Therefore

\[
\boxed{
\frac{N_-}{\sqrt{q_-}}
=-\frac{N_+}{\sqrt{q_+}}.
}
\]

For Branch B, `J_3=1` and `N_-=-N_+`, so exactly the same identity holds.

Define the signed densitized lapse

\[
\boxed{
\widetilde N:=\frac{N}{\sqrt q}.
}
\]

Then both pointwise inversion branches satisfy

\[
\boxed{
\widetilde N_-=-\widetilde N_+.
}
\]

Status: `PROVED_HERE`.

This is a more invariant and useful statement than opposite equality of ordinary lapses.

---

## 13. Why densitized lapse is important for the parent scalar constraint

The ADM scalar generator is normally

\[
H[N]=\int d^3x\,N\mathcal H,
\]

with `mathcal H` a density of weight one.

Writing

\[
N=\sqrt q\,\widetilde N
\]

gives

\[
\boxed{
H[\widetilde N]
=\int d^3x\,\widetilde N\,\widetilde{\mathcal H},
\qquad
\widetilde{\mathcal H}:=\sqrt q\,\mathcal H.
}
\]

The smearing `widetilde N` has density weight `-1`.

Status: `KNOWN_THEOREM` / standard ADM reparametrization of the scalar constraint.

The exact sheet relation

\[
\widetilde N_-=-\widetilde N_+
\]

therefore suggests that the antichronous parent scalar constraint should be formulated naturally in densitized-lapse variables.

Status: `CONJECTURE` as an architectural inference.

This is particularly compatible with the project's Cartan/Holst/Ashtekar-Barbero frontier, where densitized lapse formulations are standard.

---

## 14. HDA in densitized-lapse variables

For ordinary lapses,

\[
\{H[N],H[M]\}
=D\!\left[q^{ij}(N\partial_jM-M\partial_jN)\right].
\]

Set

\[
N=\sqrt q\,n,
\qquad
M=\sqrt q\,m.
\]

Then

\[
N\partial_jM-M\partial_jN
=q\,(n\partial_jm-m\partial_jn),
\]

because the derivatives of `sqrt q` cancel in the antisymmetrization.

Hence

\[
\boxed{
\{H[n],H[m]\}
=D\!\left[q\,q^{ij}(n\partial_jm-m\partial_jn)\right].
}
\]

Status: `PROVED_HERE` as a rewriting of the standard HDA.

Thus the relevant structure function becomes the densitized inverse metric

\[
\boxed{q\,q^{ij}.}
\]

The inversion branches do not automatically make this structure function equal across sheets; the previously derived state-dependent shift/FP correction remains necessary for generic inhomogeneous configurations.

Therefore the densitized-lapse observation is a simplification, not a premature HDA closure claim.

---

## 15. Revised architectural split

The current most economical interpretation is now:

### Physical gravitational configuration fiber

Use the exact traceless/shape inversion geometry, naturally represented by the unimodular symmetric-space deck

\[
\hat q\mapsto\hat q^{-1},
\]

with anti-cotangent lift and no extra canonical pair.

### Constrained scalar/volume output

Do **not** extend the volume-even Branch-B parity as the physical source-visible scalar readout.

Instead solve the parent Hamiltonian/gauge constraints so that the induced scalar metric outputs satisfy the required odd first derivative and healthy even common second jet.

### Normal/descriptor sector

Use the full FP connection, with the signed densitized lapse as the natural sheet descriptor candidate:

\[
\widetilde N_-=-\widetilde N_+.
\]

Status: `CONJECTURE` as the full architecture; the exclusions motivating the split are `PROVED_HERE` / `REFUTED` above.

---

## 16. Next falsifier

The next decisive calculation is no longer a comparison of the two bare pointwise branches.  That class is now too rigid.

The correct next test is:

1. choose a regular parent scalar gauge (local CMC/spatial-harmonic patch is sufficient as a chart, not as a universal structure);
2. solve the linearized scalar Hamiltonian and gauge constraints with **two independent radiation sectors**;
3. construct the induced scalar readout Jacobians `Dg_+`, `Dg_-` on the constraint surface;
4. verify whether the source-visible scalar tangent is genuinely odd while no scalar gravitational canonical pair appears;
5. compute the first even constrained second jet and test whether its effective coefficient lies in the healthy region without violating horizontal HDA closure.

A failure at step 4 would be a direct one-parent no-go for the current constrained-scalar rescue.  A pass at step 4 followed by failure at step 5 would isolate the obstruction specifically to nonlinear scalar stability/closure.

---

## Claim-status summary

- `PROVED_HERE`: the hard TT difference-source target fixes the global orientation product `kappa=epsilon_- eta=+1` because `gamma_TT=-1`.
- `PROVED_HERE`: source-rich radiation pressure then requires the scalar spatial-volume tangent `gamma_V=-1` to obtain a difference rather than a sum source.
- `PROVED_HERE`: neutral radiation is an explicit witness; a volume-even readout leaves a nonzero `2p` parent spatial source.
- `REFUTED`: the bare volume-even unimodular inversion can serve as the complete source-visible spatial readout for both hard TT and radiation scalar channels under one global matter orientation.
- `PROVED_HERE`: changing the single global matter orientation to fix Branch B's scalar sign necessarily ruins the hard TT source sign.
- `PROVED_HERE`: Branch A has the correct linear source parity but fixed-reference full inversion is already excluded as generic published FLRW dynamics and fixes `mu=1/2` in the current scalar family.
- `REFUTED`: the two fixed-reference pointwise DeWitt-conformal inversion branches by themselves reproduce generic published Janus FLRW scalar dynamics; Branch A is reciprocal and Branch B gives equal scale factors.
- `REFUTED`: within the fixed-reference bare pointwise DeWitt-conformal anti-cotangent class, hard TT difference source + radiation scalar difference source + the documented healthy scalar second jet cannot all be realized.
- `CONJECTURE`: the minimal surviving route is to restrict the pointwise DeWitt inversion to the physical hard graviton fiber and reconstruct scalar/volume outputs through the Hamiltonian/gauge constraints and full FP connection.
- `PROVED_HERE`: both inversion branches satisfy the exact signed densitized-lapse relation `N_-/sqrt(q_-)=-N_+/sqrt(q_+)`.
- `PROVED_HERE`: in densitized-lapse variables the HDA scalar-scalar structure function is `q q^{ij}`.
- `CONJECTURE`: the natural parent scalar descriptor for the antichronous branch is the signed densitized lapse, with state-dependent spatial shift supplied by the full FP connection.
