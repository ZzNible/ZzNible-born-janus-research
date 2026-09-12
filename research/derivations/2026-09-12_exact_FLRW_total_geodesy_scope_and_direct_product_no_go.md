# Exact FLRW radial non-affinity is NOT yet a total-geodesy no-go

**Date:** 2026-09-12

## Purpose and correction

OQ-063 asks whether a physical readout map can be totally geodesic for independently fixed parent/ambient connections.

A tempting shortcut is to use the exact radiation relation `b^2=a^2-2D`, note that the isotropic DeWitt radial coordinate is `r=a^(3/2)`, and test whether the map is affine in `r`.

That algebra is correct but the proposed inference is not: along a fixed-charge FLRW orbit the radial parameter is an evolution/gauge-history parameter, not automatically a tangent coordinate on the reduced physical phase space on which the Born/readout connection is defined.

This note records the calculation, then corrects its scope using the already-derived exact radiation symplectic reduction.
## 1. The tempting radial calculation

For an isotropic spatial metric `q=a^2 delta`, the stored exact DeWitt cone decomposition gives the affine radial coordinate

\[
\boxed{r=a^{3/2}}.
\]

The exact synchronized radiation endpoint relation is

\[
\boxed{b^2=a^2-2D}.
\]

Writing

\[
u=a^{3/2},\qquad v=b^{3/2},
\]

gives

\[
\boxed{v=J_D(u)=\left(u^{4/3}-2D\right)^{3/4}.}
\]
Direct differentiation yields

\[
J_D'(u)=u^{1/3}\left(u^{4/3}-2D\right)^{-1/4},
\]

\[
\boxed{J_D''(u)=-\frac{2D}{3}u^{-2/3}\left(u^{4/3}-2D\right)^{-5/4}.}
\]

Thus the endpoint relation is non-affine in the bare DeWitt radial coordinate whenever `D!=0`.

Status: `PROVED_HERE` as an algebraic statement.

If `u` were a coordinate on the physical source manifold and both source/target connections were the bare one-dimensional DeWitt connection, this would refute total geodesy. The next section shows why that identification is not justified in the actual constrained radiation model.
## 2. Exact reduced radiation phase space

The stored covariant-phase-space calculation for the same branch gives

\[
a=\sqrt{u^2+D},\qquad u=t-c,
\]

with `c` the coordinate-time-origin phase. The full gravity+fluid canonical two-form reduces exactly to

\[
\boxed{\Omega_{red}=-\frac3\kappa\,dD\wedge d\tau.}
\]

The `c` direction cancels from the reduced two-form and is gauge. The physical reduced pair is therefore `(D,tau)`, where `tau` is the fluid/relational-clock integration constant.

Status: prior `PROVED_HERE`, re-used here.

The exact sheet fold on this reduced space is simply

\[
\boxed{(D,\tau)\mapsto(-D,\tau),}
\]

which is an exact anti-symplectic involution.

Status: prior `PROVED_HERE`.
## 3. Scope correction

The nonlinear relation `b(a;D)` compares two metric values along a synchronized history. At fixed `D`, changing `a` changes the history parameter `u`; it does not move along an independent reduced physical coordinate of the covariant phase space.

Therefore

\[
\boxed{J_D''(u)\neq0}
\]

is **not** by itself the second fundamental form of the physical readout map on the reduced parent manifold.

Hence the inference

\[
\text{non-affine }b(a)\quad\Longrightarrow\quad\text{total-geodesy no-go}
\]

is invalid without first specifying a physical reduced connection and a relational section on which the readout is evaluated.

Status: `REFUTED` for that inference.
## 4. Relational radiation observable

For `D>0` choose the exact primitive already used in the symplectic reduction,

\[
T-\tau=\operatorname{arsinh}(u/\sqrt D).
\]

At a fixed physical clock reading `T=T_0`, set `theta:=T_0-\tau`. Then

\[
u=\sqrt D\sinh\theta,
\qquad
\boxed{a(D,\tau;T_0)=\sqrt D\cosh\theta.}
\]

The corresponding spatial DeWitt radial observable is

\[
\boxed{r_+(D,\tau;T_0)=D^{3/4}\cosh^{3/2}(T_0-\tau).}
\]

Status: `PROVED_HERE` on the regular `D>0` branch.

This is the correct type of object on which a reduced-space connection can act. It is different from differentiating `b(a)` along a fixed-charge history.
## 5. Symplectic compatibility still leaves a connection modulus

Use reduced coordinates `x^1=D`, `x^2=tau` and write

\[
\Omega_{red}=c\,dD\wedge d\tau,
\qquad c=-3/\kappa\neq0.
\]

For a torsion-free symplectic connection, the lowered coefficients

\[
\Gamma_{ijk}:=\Omega_{k\ell}\Gamma^\ell{}_{ij}
\]

are totally symmetric. In two dimensions there are therefore four independent local coefficient functions:

\[
\Gamma_{111},\quad \Gamma_{112},\quad \Gamma_{122},\quad \Gamma_{222}.
\]

Status: `KNOWN_THEOREM` / standard symplectic-connection geometry.
If the target radial connection is the bare DeWitt one, total geodesy of a scalar radial readout `r(D,tau)` requires

\[
r_{ij}-\Gamma^k{}_{ij}r_k=0.
\]

Using `Gamma_{ijk}=Omega_{k\ell}Gamma^\ell{}_{ij}` this becomes

\[
\boxed{
\begin{aligned}
r_{DD}+c^{-1}\Gamma_{112}r_D-c^{-1}\Gamma_{111}r_\tau&=0,\\
r_{D\tau}+c^{-1}\Gamma_{122}r_D-c^{-1}\Gamma_{112}r_\tau&=0,\\
r_{\tau\tau}+c^{-1}\Gamma_{222}r_D-c^{-1}\Gamma_{122}r_\tau&=0.
\end{aligned}}
\]

There are three equations for four independent symplectic-connection functions. For a generic point with nonzero readout gradient, one local functional modulus remains.

Thus even after fixing `Omega_red` and the exact relational metric readout, total geodesy of that metric component alone does not select a unique reduced connection.

Status: `PROVED_HERE` by direct coefficient counting and the displayed equations.
## 6. Full-observable direct-product connection gives a genuine conditional no-go

The previous graded-Born rescue uses a **full observable embedding**, not the metric alone. In the present reduced homogeneous radiation model the analogous minimal map contains the physical pair itself, schematically

\[
\mathscr O_+(D,\tau;T_0)=\bigl(r_+(D,\tau;T_0),D,\tau\bigr).
\]

Assume the independently fixed ambient connection is the direct product of:

1. the bare DeWitt radial connection on `r`; and
2. the flat connection on the physical `(D,tau)` matter/relational coordinates.

Because the last two components of `O_+` are the identity, total geodesy forces the source connection coefficients in `(D,tau)` to vanish.

Status: `PROVED_HERE` for this declared direct-product connection.
But

\[
r_+(D,\tau;T_0)=D^{3/4}\cosh^{3/2}(T_0-\tau)
\]

has, for example,

\[
\boxed{\partial_D^2r_+=-\frac{3}{16}D^{-5/4}\cosh^{3/2}(T_0-\tau)\neq0.}
\]

Hence the radial component is not affine for that forced flat source connection.

Therefore

\[
\boxed{\texttt{REFUTED: the full-observable totally-geodesic selector with bare DeWitt radial }\oplus\texttt{ flat reduced-matter connection reproduces the exact radiation relational readout.}}
\]

This is a genuine reduced-space statement, unlike the invalid fixed-charge history shortcut of Section 3.

Status: `REFUTED` for the direct-product connection class.
## 7. Consequence

The homogeneous test now gives a clean fork.

- Metric-only radial non-affinity along the history is **not** an invariant no-go.
- The full reduced observable embedding **does** refute the simplest direct-product connection: bare DeWitt on the metric radial component plus flat connection on the reduced radiation pair.
- A surviving total-geodesy principle therefore requires an independently derived non-product/coupled observable connection whose matter/metric Christoffel terms compensate the nonlinear relational metric readout.

Such a connection must come from the upstream one-Holst + matter + source-target/Born geometry or independent boundary data. Choosing it after the readout is known would be the same transport tautology already excluded elsewhere.

This makes the next target sharper than the original OQ-063 mixed-curvature calculation: first derive the coupled reduced connection on the exact radiation sector, then test whether the full observable map is totally geodesic. Only a PASS there justifies carrying the same connection into the mixed TT--scalar curvature intertwiner.

Status: direct-product class `REFUTED`; coupled total-geodesy route `OPEN`.
