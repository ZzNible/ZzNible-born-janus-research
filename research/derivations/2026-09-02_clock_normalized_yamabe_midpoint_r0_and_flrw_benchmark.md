# Clock-normalized Yamabe midpoint: exact r=0 branch and FLRW benchmark

**Date:** 2026-09-02

This pass follows the design criterion obtained from the mixed-KG Legendre no-go: the dangerous quantity is

\[
r:=K\partial_K\ln u.
\]

The previous CMC-vacuum Yamabe midpoint had `r=-1/2` and is therefore far outside the safe weak-field interval. The minimal repair is to make the spatial midpoint independent of `K` altogether while retaining its elliptic, conformal and involutive structure.

The construction below uses a preferred global/foliation clock `T` only to fix the constant conformal zero mode. It introduces no new local propagating field. The local conformal midpoint depends on `q` and the clock normalization, not on the canonical or geometric momentum.

All important statements use the project status vocabulary.

---

## 1. Normalized Yamabe midpoint independent of K

On a compact leaf (or compact quotient used as a clean mathematical model), define `u>0` and a constant `lambda_Y` by

\[
\boxed{
-8\Delta_q u+R[q]u=\lambda_Y u^5,
}
\]

with the normalization

\[
\boxed{
\int_\Sigma u^6\,dV_q=V_*(T).
}
\]

Here `V_*(T)>0` is a prescribed Diff-invariant global normalization associated with the preferred clock/foliation.

Status: construction `CONJECTURE`; existence of normalized constant-scalar-curvature representatives is `KNOWN_THEOREM` under the standard Yamabe hypotheses.

Define

\[
\boxed{\bar q=u^4q}
\]

and the reflected readout

\[
\boxed{q_-=u^8q.}
\]

Then `bar q` has constant scalar curvature `lambda_Y` and volume `V_*(T)`.

Status: `PROVED_HERE` from the conformal curvature formula.

For asymptotically-flat leaves, the natural analogue is the scalar-flat boundary-value problem

\[
-8\Delta_q u+R[q]u=0,
\qquad
u\to1
\]

on the chosen end, with the usual weighted-space hypotheses.

Status: `KNOWN_THEOREM` / candidate boundary prescription.

---

## 2. Exact involution

The metric `q_-` belongs to the same conformal class as `q`. Its normalized Yamabe representative with the same clock normalization is the same midpoint `bar q`, because

\[
(u^{-1})^4q_-=u^4q=\bar q.
\]

Therefore the conformal factor for the second application is `u^{-1}` and

\[
\boxed{\mathscr R_T^2=I.}
\]

Status: `PROVED_HERE` wherever the normalized Yamabe representative is unique in the selected branch.

Because the Yamabe equation and the volume/asymptotic normalization are spatially natural,

\[
\boxed{
\mathscr R_T(\varphi^*q)=\varphi^*\mathscr R_T(q)
}
\]

for spatial diffeomorphisms preserving the boundary/end data and clock leaf.

Status: `PROVED_HERE`.

---

## 3. Exact K-insensitivity

By construction,

\[
\boxed{D_Ku=0}
\]

at fixed `(q,T)`.

Hence

\[
\boxed{r=K\partial_K\ln u=0}
\]

identically.

Status: `PROVED_HERE`.

Therefore the mixed-KG Legendre-rank mechanism proved for the CMC-vacuum midpoint is absent: the minus matter Hamiltonian does not acquire gravitational trace-velocity dependence through `u`.

Status: `PROVED_HERE`.

The geometric mean curvature can consequently retain its standard ADM/canonical relation; the auxiliary-`K` repair introduced for the previous midpoint is not required by this source of coupling.

Status: `PROVED_HERE`.

---

## 4. Linear mixed grading

Let `q_0` already be the selected normalized Yamabe representative, so `u=1`.

The linearized Yamabe equation is elliptic. At fixed normalization its nonzero-mode part is schematically

\[
\boxed{
(-8\Delta_{q_0}-4R_0)\alpha
+\delta R[h]
-\delta\lambda_Y=0,
}
\]

where the global normalization determines the zero-mode/eigenvalue variation.

Status: `PROVED_HERE`.

For a TT perturbation on a constant-curvature midpoint,

\[
\delta R[h^{TT}]=0,
\qquad
\delta V[h^{TT}]=0,
\]

so

\[
\boxed{\alpha=0,\qquad D\mathscr R_T[h^{TT}]=h^{TT}.}
\]

Status: `PROVED_HERE`.

For a pure spatial gauge perturbation, the midpoint is carried by pullback, so the gauge direction is even modulo the same spatial Diff.

Status: `PROVED_HERE`.

For a conformal scalar perturbation at fixed clock normalization, the logarithmic displacement from the midpoint changes sign. In flat notation, if

\[
h_{ij}=2\psi\delta_{ij},
\]

then

\[
-8\Delta\alpha-4\Delta\psi=0
\]

gives

\[
\alpha=-\frac12\psi,
\]

and hence

\[
\boxed{h^-_{ij}=-2\psi\delta_{ij}.}
\]

Status: `PROVED_HERE`.

Thus the local linear grading is the desired one:

\[
\boxed{
TT:+1,
\qquad
\text{constrained scalar}:-1,
\qquad
\text{spatial gauge}:+1.
}
\]

Status: `PROVED_HERE`.

---

## 5. Lapse readout and weak-field sign

Keep a general reciprocal lapse midpoint

\[
\boxed{
N_-=-\ell(u)N_+,
\qquad
\ell(u)\ell(u^{-1})=1.
}
\]

Write

\[
x=\ln u,
\qquad
\ell=e^{g(x)},
\qquad
g(-x)=-g(x).
\]

The static weak-field Janus benchmark fixes

\[
\boxed{g'(0)=-4.}
\]

Status: prior `PROVED_HERE`.

Because `u` is `q`-only, this lapse readout is also independent of the gravitational trace momentum.

Status: `PROVED_HERE`.

Hence the gravitational TT momentum Hessian and the trace Legendre map receive no direct matter-induced correction through `D_\pi u` or `D_\pi N_-`.

Status: `PROVED_HERE`.

---

## 6. Parent scalar constraint and local DOF count

For one common lapse multiplier `N`, the natural scalar constraint is

\[
\boxed{
\mathcal C_T
=\mathcal H_G
+\mathcal H_+^m[q]
-\ell(u)\,\mathcal H_-^m[u^8q].
}
\]

Status: candidate definition `CONJECTURE`.

`N` remains a single multiplier because `u[q,T]` is independent of `N`.

Status: `PROVED_HERE`.

The spatial momentum constraint remains the one additive generator of the common spatial Diff.

Status: `PROVED_HERE` under the Diff-equivariance above.

Pair the scalar constraint with one preferred-foliation condition, e.g. a regular geometric clock condition `chi approx 0`. The lapse-fixing operator has the GR second-order elliptic principal part; variations of `u[q,T]` contribute pseudodifferential terms of order at most zero after inversion of the Yamabe block.

Thus locally near a regular midpoint

\[
\boxed{
\{\chi,\mathcal C_T[N]\}
=-c\Delta N+\mathcal P_{\le0}N,
\qquad c\neq0.
}
\]

Status: `PROVED_HERE` at principal-symbol level.

Where this scalar block is invertible, the gravitational count remains

\[
\boxed{
\frac{12-6-2}{2}=2.
}
\]

Status: `PROVED_HERE` conditional on the scalar-block invertibility.

---

## 7. Canonical KG matter under the q-only midpoint

For a canonical KG sector define relative to the parent metric

\[
A=\frac{p_\phi^2}{2\sqrt q},
\qquad
B=\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi,
\qquad
C=\frac{\sqrt q}{2}m^2\phi^2.
\]

Under

\[
q_-=u^8q,
\]

the bare minus Hamiltonian pieces transform as

\[
A_- = u^{-12}A,
\qquad
B_-=u^4B,
\qquad
C_-=u^{12}C.
\]

Therefore the parent-weighted minus contribution is

\[
\boxed{
\mathcal M_-^{KG}
=e^{g(x)}
\left(
 u^{-12}A+u^4B+u^{12}C
\right).
}
\]

Status: `PROVED_HERE`.

Since `D_Ku=0`, no combination of positive `A` and `C` can generate the previous mixed-KG **trace Legendre** rank-loss mechanism.

Status: `PROVED_HERE`.

This does not yet prove complete scalar stability; it only removes the specific Legendre no-go.

---

## 8. TT principal-symbol stability

At a constant-curvature midpoint,

\[
D_qu[h^{TT}]=0.
\]

The first nontrivial Yamabe response to TT data occurs at quadratic order and has schematic form

\[
D_q^2u[h^{TT},h^{TT}]
\sim
L_Y^{-1}\big(\partial h^{TT}\partial h^{TT}\big).
\]

Under uniform high-frequency scaling, the second-order curvature source has order `+2` and the elliptic inverse has order `-2`; the net bilinear TT response is order zero.

Status: `PROVED_HERE` microlocally away from elliptic zero-mode singularities.

Hence matter coupling through the Yamabe readout cannot change the order-two principal spatial symbol of the TT wave operator. Together with the absence of `pi_TT` dependence, the principal TT kinetic/hyperbolic structure remains that of GR.

Status: `PROVED_HERE` at principal-symbol level.

Possible lower-order/tachyonic effects at strong matter remain open.

---

## 9. Hyperbolic FLRW reduction and the role of the clock zero mode

On a homogeneous hyperbolic leaf

\[
q=a^2\gamma^{(-1)},
\]

let the normalized Yamabe midpoint have prescribed/reference scale `A_*(T)`, so

\[
\bar q=A_*^2\gamma^{(-1)}.
\]

Then

\[
\boxed{u^4=\frac{A_*^2}{a^2}}
\]

and

\[
\boxed{b=\frac{A_*^2}{a}.}
\]

Status: `PROVED_HERE`.

Thus the homogeneous zero mode is reflected about the clock-normalized midpoint scale `A_*(T)`.

If the vacuum reference is Milne and the plus proper-time coordinate is chosen so that

\[
A_*(T)=T
\]

(up to a time-translation modulus), then the vacuum trajectory `a=A_*` has `u=1` and is a fixed point of the spatial reflection.

Status: `PROVED_HERE` under that clock normalization.

The function `A_*(T)` is a global/foliation datum, not a new local canonical field. Its physical selection is not currently supplied by the Janus primary equations.

Status: `CONJECTURE`.

---

## 10. Radiation benchmark: exact published Janus behavior is not recovered

Test only the **published plus radiation branch** near its Milne asymptote; this is a benchmark, not the derived cosmology of the new candidate.

Let

\[
A_*(T)=T,
\qquad
 a=T+\delta(T),
\qquad
\dot a^2=1-\frac{\kappa}{a^2}.
\]

With asymptotic synchronization `delta -> 0` as `T -> infinity`,

\[
\boxed{
\delta(T)=\frac{\kappa}{2T}+O(\kappa^2).
}
\]

Status: `PROVED_HERE`.

The spatial reflection gives

\[
b=\frac{T^2}{a}=T-\delta+O(\delta^2).
\]

Since

\[
x=\ln u=-\frac{\delta}{2T}+O(\delta^2)
\]

and `g'(0)=-4`, the minus lapse magnitude is

\[
|N_-|
=1+\frac{2\delta}{T}+O(\delta^2).
\]

Status: `PROVED_HERE`.

Using the minus proper time, the leading physical minus acceleration is

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=-\ddot\delta-\frac{2\dot\delta}{T}+\frac{2\delta}{T^2}
+O(\kappa^2)
=+\frac{\kappa}{T^3}+O(\kappa^2).
}
\]

Status: `PROVED_HERE`.

The plus acceleration is also

\[
\ddot a=+\frac{\kappa}{T^3}+O(\kappa^2),
\]

whereas the published Janus 2021 minus radiation benchmark has the opposite sign.

Therefore

\[
\boxed{
\text{clock-normalized r=0 Yamabe midpoint}
+\text{static Janus lapse jet}
}
\]

does **not** reproduce the published opposite radiative acceleration, even at leading order around Milne.

Status: benchmark equivalence `REFUTED`.

This does not refute the candidate as a corrected completion, because its own parent scalar constraint need not generate the published plus radiation orbit used in this test.

---

## 11. Architectural meaning

The project now has a particularly clean fork.

### Local-safe route

Use the clock-normalized Yamabe midpoint:

\[
\boxed{
D_Ku=0,
\qquad
TT:+,
\qquad
scalar:-,
\qquad
\mathscr R_T^2=I.
}
\]

This removes the universal mixed-KG Legendre obstruction and preserves the local two-DOF/TT principal structure.

Status: listed local properties `PROVED_HERE` under the elliptic hypotheses.

The price is that exact published Janus FLRW dynamics must be abandoned and rederived from the parent constraint.

Status: `PROVED_HERE` as a benchmark consequence.

### Published-FLRW route

Retaining exact published dust/radiation conjugacy requires a momentum/era/global synchronization structure beyond this `r=0` local midpoint and remains subject to the previous two-era universality no-go.

Status: prior `REFUTED` for one regular EOS-independent instantaneous deck reproducing both published eras.

---

## 12. Current frontier

The next decisive calculation is no longer a Legendre-rank test. It is to derive the **actual homogeneous equations generated by**

\[
\mathcal C_T
=\mathcal H_G+\mathcal H_+^m
-e^{g(\ln u)}\mathcal H_-^m[u^8q]
\]

with

\[
u=u[q,T],\qquad D_Ku=0,
\]

and determine whether a simple odd `g` with `g'(0)=-4` produces:

1. a regular dust branch with opposite weak-field attraction/repulsion;
2. a stable pressure/radiation sector;
3. no scalar-rank failure for positive KG states;
4. a physically acceptable vacuum and clock normalization.

Existence of such a nonlinear completion is

\[
\boxed{\texttt{CONJECTURE}}.
\]
