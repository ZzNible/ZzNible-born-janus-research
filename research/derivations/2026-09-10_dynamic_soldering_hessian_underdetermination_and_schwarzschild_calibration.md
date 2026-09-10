# Dynamic soldering Hessian: underdetermination theorem and Schwarzschild calibration

**Date:** 2026-09-10

## Executive result

This pass attacks the new P0 after separating the parent constraint embedding from the physical readout map.

The central result is that inverse-soldering plus deck involutivity does **not** determine the nonlinear common readout Hessian.  On a deck-odd physical direction, a dynamic symmetric soldering tensor carries an arbitrary even second jet, and this jet enters the common `O_2` readout directly.

Let the common point be a nondegenerate symmetric metric `G`, let the plus readout and dynamic soldering along a deck-odd curve be

\[
\boxed{
 g_+(\varepsilon)
 =G+\varepsilon H+\frac{\varepsilon^2}{2}B+O(\varepsilon^3),
}
\]

\[
\boxed{
 s(\varepsilon)
 =G+\frac{\varepsilon^2}{2}S+O(\varepsilon^3),
}
\]

where deck-evenness of `s` implies `Ds|_0=0` in that odd direction.  Define

\[
\boxed{
 g_-(\varepsilon)
 =s(\varepsilon)^T g_+(\varepsilon)^{-1}s(\varepsilon).
}
\]

If the deck condition is

\[
\boxed{g_-(\varepsilon)=g_+(-\varepsilon),}
\]

then direct expansion gives

\[
\boxed{
 B=H G^{-1}H+S.
}
\]

Status: `PROVED_HERE`.

Thus the universal exponential/inverse contribution `H G^{-1}H` is fixed, but the soldering Hessian `S=D^2s|_0` is not.

Moreover, for any fixed symmetric invertible `s`, the map

\[
F_s(g)=s^Tg^{-1}s
\]

is an involution:

\[
\boxed{F_s(F_s(g))=g.}
\]

Therefore involutivity does not constrain `S` beyond the required deck parity of the dynamic `s`.

Status: `PROVED_HERE`.

This produces a precise predictivity statement:

\[
\boxed{
\texttt{REFUTED: inverse-soldering + deck involutivity uniquely selects the common nonlinear readout Hessian.}
}
\]

Diff/Lorentz equivariance only requires `S` to be an equivariant symmetric bilinear reconstruction tensor.  The graph-master action and chain-rule variational source also exist for any such regular readout map and hence do not by themselves choose its numerical coefficients.

Status: `PROVED_HERE` at the kinematic/variational level; full canonical rank for arbitrary higher-jet representatives remains `OPEN`.

A second result is a useful exact calibration.  The Schwarzschild pair `M -> -M`, written in isotropic coordinates, admits an **exact dynamic inverse-soldering factorization**.  With

\[
u:=\frac{M}{2r},
\]

\[
 g_{tt}(M)=-\left(\frac{1-u}{1+u}\right)^2,
\qquad
 q_{ij}(M)=(1+u)^4\delta_{ij},
\]

and the minus member obtained by `u -> -u`, define

\[
\boxed{
 s_{tt}=-1,
\qquad
 s_{ij}=(1-u^2)^2\delta_{ij}.
}
\]

Then component by component

\[
\boxed{
 g(-M)=s^T g(M)^{-1}s
}
\]

exactly on the common isotropic chart.

Status: `PROVED_HERE` by direct substitution, using the standard Schwarzschild isotropic form (`KNOWN_THEOREM`).

The corresponding weak-field expansion is

\[
 g_{tt,\pm}
 =-1\pm 2\Phi-2\Phi^2+O(\Phi^3),
\]

\[
 q_{ij,\pm}
 =\left(1\pm2\Phi+\frac32\Phi^2\right)\delta_{ij}+O(\Phi^3),
\qquad
\Phi:=\frac{M}{r}.
\]

The fixed-midpoint exponential contribution alone gives the correct common `tt` coefficient but gives `2\Phi^2` rather than `3\Phi^2/2` in the spatial metric.  The dynamic soldering supplies exactly the missing term:

\[
\boxed{
 s_{tt}=-1,
\qquad
 s_{ij}=\left(1-\frac12\Phi^2+O(\Phi^4)\right)\delta_{ij}.
}
\]

In the Hessian convention above,

\[
\boxed{
 S_{tt}=0,
\qquad
 S_{ij}=-\Phi_1^2\delta_{ij}
}
\]

when `Phi=epsilon Phi_1`.

Status: `PROVED_HERE`.

Hence Schwarzschild does not support a fixed soldering `s=G`; it instead provides a concrete nontrivial value of the dynamic even midpoint/soldering jet along the spherical mass direction.

Status: `PROVED_HERE` as a benchmark statement, not `SOURCE_JANUS`.

Finally, the JSG grading requires a multigraded version of the expansion.  If reduced coordinates split locally into deck-odd variables `u` and deck-even variables `v`,

\[
\boxed{J:(u,v)\mapsto(-u,+v),}
\]

then a midpoint/soldering and relative exponent obeying

\[
 s(-u,v)=s(u,v),
\qquad
 X(-u,v)=-X(u,v)
\]

have Taylor forms

\[
\boxed{
 s=G+S_v[v]+\frac12S_{uu}[u,u]+\frac12S_{vv}[v,v]+\cdots,
}
\]

\[
\boxed{
 X=X_u[u]+X_{uv}[u,v]+O(u^3,uv^2).
}
\]

Status: `PROVED_HERE` from the `Z_2` parity rules.

Therefore the often-used statement `Ds=0` is valid only along the deck-odd sector.  Deck-even physical data may enter the common midpoint already at first order.  This is exactly the type of structure required by the stored JSG/Kerr grading `P^mu` odd, `J^{mu nu}` even.

Status: `SOURCE_JANUS` for the JSG grading; `PROVED_HERE` for the Taylor consequence.

This gives a sharper research program:

- Schwarzschild fixes `S_{uu}` along the pure mass/spherical direction;
- linear gravitomagnetic Kerr data can calibrate `S_v` along the deck-even angular-momentum direction;
- mixed Kerr `M-J` terms can calibrate the combination of `X_{uv}` and `S_v X_u`;
- neither inverse-soldering nor involutivity alone can determine the remaining functional components.

The next calculation should therefore be the **graded Kerr calibration of the dynamic midpoint/exponent**, not another attempt to derive a unique `S` from the parent scalar constraint.

---

## 1. Second variation of dynamic inverse-soldering

Let

\[
F(g,s)=s^Tg^{-1}s.
\]

At the common point

\[
g=s=G=G^T,
\]

with `A=G^{-1}`, the first variation is

\[
\boxed{
DF[\delta g,\delta s]
=-\delta g+\delta s^T+\delta s.
}
\]

Status: `PROVED_HERE`.

On a deck-odd direction the midpoint is even, so

\[
\delta s=0.
\]

Therefore

\[
\boxed{\delta g_-=-\delta g_+.}
\]

Status: `PROVED_HERE` and consistent with the stored linear physical source sign.

For two odd tangent directions `H_1,H_2`, with `S_{12}:=D^2s[1,2]` symmetric as a covariant tensor,

\[
\boxed{
\begin{aligned}
D^2g_-[1,2]
={}&-D^2g_+[1,2]\\
&+H_1G^{-1}H_2+H_2G^{-1}H_1
+2S_{12}.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

Deck equality of the even Hessians,

\[
D^2g_-=D^2g_+=:B_{12},
\]

gives

\[
\boxed{
B_{12}
=\frac12\left(
H_1G^{-1}H_2+H_2G^{-1}H_1
\right)+S_{12}.
}
\]

Status: `PROVED_HERE`.

For a single direction,

\[
\boxed{B(H,H)=HG^{-1}H+S(H,H).}
\]

This is the precise Hessian underdetermination theorem.

---

## 2. Exact involutivity does not fix the midpoint

For symmetric invertible `s`,

\[
F_s(g)=sg^{-1}s.
\]

Then

\[
F_s(g)^{-1}=s^{-1}gs^{-1}
\]

and hence

\[
\boxed{
F_s(F_s(g))
=s(s^{-1}gs^{-1})s
=g.
}
\]

Status: `PROVED_HERE`.

Thus every admissible symmetric midpoint defines a pointwise inverse involution.  If the same `s` is assigned to the two members of a deck pair, exact involutivity follows without fixing any Taylor coefficient of `s`.

Therefore

\[
\boxed{
\texttt{REFUTED: involutivity selects }D^2s.
}
\]

---

## 3. Equivalence with dynamic exponential language through `O_2`

Assume `X` is `G`-self-adjoint at the common point and write

\[
\boxed{
 g_\sigma=s\exp(\sigma X).
}
\]

On a pure deck-odd curve,

\[
X=\varepsilon X_1+O(\varepsilon^3),
\qquad
s=G+\frac{\varepsilon^2}{2}S+O(\varepsilon^4).
\]

With

\[
H=GX_1,
\]

expansion yields

\[
\boxed{
 g_\sigma
 =G+\sigma\varepsilon H
 +\frac{\varepsilon^2}{2}
 \left(HG^{-1}H+S\right)
 +O(\varepsilon^3).
}
\]

Status: `PROVED_HERE`.

Thus the dynamic exponential and inverse-soldering languages encode the same common Hessian decomposition through second order.

The fixed-midpoint ansatz corresponds to

\[
S=0,
\]

which is a **choice**, not a consequence of inverse-soldering.

Status: `PROVED_HERE`.

---

## 4. Diff/Lorentz equivariance does not by itself remove `S`

Suppose the dynamic soldering is reconstructed equivariantly from the same parent state and zero-DOF section data:

\[
\boxed{
 s[\varphi\cdot z]=\varphi^*s[z].
}
\]

Then

\[
F_{s[\varphi z]}(\varphi^*g)
=\varphi^*F_{s[z]}(g).
\]

Status: `PROVED_HERE` by naturality of inverse, transpose/pairing and pullback.

Therefore Diff equivariance constrains the tensorial form of `S` but does not set it to zero or uniquely determine its coefficients.

Status: `PROVED_HERE`.

On an isotropic background, even the ultralocal algebraic sector admits several independent equivariant quadratic tensors built from `H`, e.g. the symmetrized matrix square and trace contractions.  Derivative/elliptic section-dependent terms enlarge the class further.

Status: `PROVED_HERE` as an existence statement; no claim of a complete invariant-theory basis is needed here.

---

## 5. Variational chain rule also does not select `S`

For any regular equivariant pair of readout maps, the already-constructed reduced graph action is

\[
S_{red}
=S_H[z]
+S_m^+[g_+[z],\psi_+]
+S_m^-[g_-[z],\psi_-].
\]

Its parent source is

\[
\boxed{
(Dg_+)^\dagger T_+
+(Dg_-)^\dagger T_-.
}
\]

Status: previous `PROVED_HERE`.

On a deck-odd tangent, `Ds=0` and therefore at the common point

\[
Dg_-=-Dg_+,
\]

so the linear source is the desired signed difference independently of `S`.

Status: `PROVED_HERE`.

At nonlinear order, however, `S` enters `D^2g_sigma` and therefore enters the Hessian of the reduced matter action and physical geodesic/curvature predictions.

Status: `PROVED_HERE`.

Hence

\[
\boxed{
\text{same linear Janus limit}
\not\Rightarrow
\text{same nonlinear completion}.
}
\]

Status: `PROVED_HERE`.

---

## 6. Exact isotropic Schwarzschild calibration

Use standard Schwarzschild isotropic coordinates:

\[
\boxed{
 ds^2
 =-\left(\frac{1-u}{1+u}\right)^2dt^2
 +(1+u)^4\delta_{ij}dx^idx^j,
\qquad
u=\frac{M}{2r}.
}
\]

Status: `KNOWN_THEOREM`.

Define the partner by `M -> -M`, equivalently `u -> -u`.

For the time component,

\[
 g_{tt}(u)g_{tt}(-u)=1.
\]

Choosing the Lorentzian branch continuous from Minkowski gives

\[
\boxed{s_{tt}=-1.}
\]

For each spatial diagonal component,

\[
 g_{ii}(u)g_{ii}(-u)
=(1-u^2)^4.
\]

Hence choose

\[
\boxed{s_{ii}=(1-u^2)^2.}
\]

Then

\[
\frac{s_{tt}^2}{g_{tt}(u)}=g_{tt}(-u),
\qquad
\frac{s_{ii}^2}{g_{ii}(u)}=g_{ii}(-u).
\]

Therefore

\[
\boxed{
 g(-M)=s^Tg(M)^{-1}s
}
\]

exactly.

Status: `PROVED_HERE`.

This `s` is deck-even because it depends on `u^2` only.

---

## 7. Weak-field Hessian extracted from Schwarzschild

Let

\[
\Phi=\frac{M}{r}.
\]

The exact isotropic metric gives

\[
\boxed{
 g_{tt,\sigma}
 =-1+2\sigma\Phi-2\Phi^2+O(\Phi^3),
}
\]

\[
\boxed{
 q_{ij,\sigma}
 =\left(1+2\sigma\Phi+\frac32\Phi^2\right)\delta_{ij}
 +O(\Phi^3).
}
\]

Status: `PROVED_HERE` by Taylor expansion.

The linear odd tensor is

\[
H_{tt}=2\Phi_1,
\qquad
H_{ij}=2\Phi_1\delta_{ij}
\]

when `Phi=epsilon Phi_1`.

The universal fixed-midpoint exponential Hessian is

\[
HG^{-1}H.
\]

Its components are

\[
(HG^{-1}H)_{tt}=-4\Phi_1^2,
\]

\[
(HG^{-1}H)_{ij}=4\Phi_1^2\delta_{ij}.
\]

The exact Schwarzschild Hessian is

\[
B_{tt}=-4\Phi_1^2,
\qquad
B_{ij}=3\Phi_1^2\delta_{ij}.
\]

Therefore

\[
\boxed{
S=B-HG^{-1}H
}
\]

gives

\[
\boxed{
S_{tt}=0,
\qquad
S_{ij}=-\Phi_1^2\delta_{ij}.
}
\]

Status: `PROVED_HERE`.

Equivalently,

\[
\boxed{
 s_{ij}
 =\left(1-\frac12\Phi^2+O(\Phi^4)\right)\delta_{ij},
}
\]

which agrees with the exact formula `(1-u^2)^2` because `u=Phi/2`:

\[
(1-u^2)^2
=1-2u^2+u^4
=1-\frac12\Phi^2+O(\Phi^4).
\]

Status: `PROVED_HERE`.

So Schwarzschild fixes one nontrivial slice of the dynamic soldering Hessian.

---

## 8. Exact exponential factorization of the Schwarzschild pair

Because the Schwarzschild pair and `s` above commute componentwise, define

\[
\boxed{
X:=\log(s^{-1}g_+).
}
\]

Then

\[
\boxed{
 g_+=s e^X,
\qquad
 g_-=s e^{-X}.
}
\]

Status: `PROVED_HERE` on the common isotropic patch.

Writing

\[
L(u):=\log\frac{1+u}{1-u},
\]

one finds in mixed-index form

\[
\boxed{
X^\mu{}_\nu
=2L(u)\,\mathrm{diag}(-1,1,1,1)^\mu{}_\nu
}
\]

in the diagonal coordinate basis used here.

Status: `PROVED_HERE`.

Since `L(-u)=-L(u)`, the exponent is deck-odd while `s` is deck-even.

This is an exact realization of the dynamic midpoint/exponential language on the Schwarzschild benchmark.

---

## 9. JSG-compatible multigrading

The project must not identify the sheet operation with `-I` on all physical directions.  The stored JSG result assigns odd parity to `P^mu` and even parity to `J^{mu nu}`.

Status: `SOURCE_JANUS`.

Abstractly split local reduced coordinates into

\[
(u,v),
\]

with

\[
\boxed{J(u,v)=(-u,+v).}
\]

Let the dynamic midpoint and relative exponent satisfy

\[
\boxed{s(-u,v)=s(u,v),}
\]

\[
\boxed{X(-u,v)=-X(u,v).}
\]

Then parity alone implies

\[
D_us|_0=0,
\qquad
D_vX|_0=0,
\]

while

\[
D_vs|_0
\]

and

\[
D_uX|_0
\]

are allowed.

Status: `PROVED_HERE`.

Through total degree two,

\[
\boxed{
\begin{aligned}
s(u,v)
={}&G+S_v[v]
+\frac12S_{uu}[u,u]
+\frac12S_{vv}[v,v]
+O(3),\\
X(u,v)
={}&X_u[u]+X_{uv}[u,v]+O(3).
\end{aligned}
}
\]

No `S_u`, `S_{uv}`, `X_v` or `X_{uu}` terms are allowed by the deck grading.

Status: `PROVED_HERE`.

Expanding

\[
g_\sigma=s e^{\sigma X}
\]

gives the schematic second-order split

\[
\boxed{
\begin{aligned}
g_\sigma
={}&G
+S_v[v]
+\sigma GX_u[u]\\
&+\frac12S_{uu}[u,u]
+\frac12S_{vv}[v,v]
+\frac12G X_u[u]^2\\
&+\sigma\bigl(GX_{uv}[u,v]+S_v[v]X_u[u]\bigr)
+O(3).
\end{aligned}
}
\]

Status: `PROVED_HERE` modulo the standard self-adjointness/order convention needed to keep the covariant metric symmetric.

This formula identifies which geometric data different benchmarks can actually constrain.

---

## 10. What Schwarzschild and Kerr can select

### Pure mass / translational odd direction

Schwarzschild `M -> -M` probes a deck-odd direction.  It determines the contraction

\[
S_{uu}[u_M,u_M]
\]

along that spherical submanifold.

Status: `PROVED_HERE` in the isotropic benchmark above.

### Angular momentum / JSG-even direction

Because the JSG grading keeps angular momentum even, a linear gravitomagnetic Kerr perturbation belongs naturally to the common midpoint sector `S_v[v_J]`, rather than to the relative exponent `X_u`.

Status: `CONJECTURE` as the precise local identification of the JSG coadjoint grading with the metric readout coordinates; it is a high-priority benchmark, not yet promoted.

### Mixed mass-spin terms

Once the previous identification is checked, Kerr terms odd in `M` and linear/even in `J` would probe

\[
GX_{uv}[u_M,v_J]+S_v[v_J]X_u[u_M].
\]

Status: `CONJECTURE` until the explicit Kerr expansion is performed in a common gauge.

Thus Kerr is capable of constraining new graded jets that Schwarzschild cannot see.

---

## 11. No-uniqueness theorem for the current data

Within the current one-parent graph architecture, assume only:

1. one parent gravitational phase space;
2. a regular symmetric dynamic soldering `s` with no independent kinetic term;
3. deck parity `s` even, `X` odd on the odd sector;
4. Diff/Lorentz equivariance;
5. own-sheet matter coupled through the graph action;
6. no second homogeneous gravitational pair.

Then replacing

\[
S\mapsto S+K
\]

by any admissible equivariant even bilinear tensor `K` changes the nonlinear common physical readout while preserving items 1--6 at the purely kinematic/variational level.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\texttt{REFUTED: the current structural axioms uniquely determine the nonlinear Born--Janus readout.}
}
\]

This is not a fatal no-go for existence.  It is a **predictivity no-go** unless an additional selector is supplied.

Possible selectors are:

- exact benchmark geometry (Schwarzschild/Kerr);
- a stronger Born compatibility principle for the midpoint;
- JSG representation grading beyond parity alone;
- canonical/HDA conditions on the composed readout action that are stronger than bare Diff equivariance;
- a minimality principle such as a distinguished geometric mean, if it can be derived rather than chosen.

Status: research fork / `OPEN`.

---

## 12. Updated P0

The immediate next calculation is:

\[
\boxed{
\text{graded Kerr expansion }(M,J)\text{ on a common weak-field gauge}
\longrightarrow
(S_v,\;X_u,\;X_{uv})
}
\]

with explicit separation of:

- `SOURCE_JANUS`: `M -> -M`, `J -> J` grading where documented;
- `KNOWN_THEOREM`: standard Kerr weak-field expansion;
- `PROVED_HERE`: the inferred midpoint/exponent Taylor coefficients;
- `CONJECTURE`: any extrapolation from the Kerr submanifold to the full readout functional.

If Kerr plus Schwarzschild still leave functional freedom, the result should be reported as a precise finite-dimensional calibration of an otherwise infinite-dimensional midpoint modulus, not hidden as a unique completion.
