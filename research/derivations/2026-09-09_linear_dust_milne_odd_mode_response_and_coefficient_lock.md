# Linear dust Milne response, odd-mode split, and coefficient lock

**Date:** 2026-09-09

## Purpose

The preceding pass proved that the conserved FLRW family label `E` does not determine an ambient constraint-normal readout jet `partial_Pi g`: variation along the physical `E` family is tangent to the total constraint surface, and `G -> G + C A` leaves all on-shell histories unchanged while shifting the normal first jet.

The correct next question is therefore simpler and more physical:

> does the **normal-flat / reference-leaf one-parent architecture already have the right linear homogeneous response to the published Janus dust family around the common Milne branch?**

This note extracts the answer directly from the source-audited 2021 Janus matter-era equations.

The result is a clean linear PASS at the level of **mode structure and functional time dependence**:

1. the published dust equations linearized about `E=0`, `k=-1`, split into an **unforced common mode** and a **sourced odd relative mode**;
2. the two source coefficients have equal magnitude and opposite sign in the 2021 normalization;
3. the relative logarithmic response is exactly
   \[
   r(T)=e^{-T}\left[C_r-\frac{\gamma}{2}T\right];
   \]
4. this is precisely the representation content required by the one-parent linear deck `Dg_-=-Dg_+` on the physical homogeneous tangent;
5. no constraint-normal `partial_Pi g` jet is required to obtain this first-order charge response.

What remains open is the **absolute normalization map** between the published conserved energy `E` and the parent chain-rule source in the completion, and the nonlinear/finite-amplitude continuation.

---

## 1. Primary-source target and normalization

The 2021 Janus cosmology paper gives, in the dust/matter-dominated era, a generalized conserved energy and a pair of Friedmann first integrals with one common `G,c` normalization and opposite signs of the conserved energy in the two sectors.  Its acceleration equations likewise have equal-magnitude opposite source coefficients.

Status: `SOURCE_JANUS`.

The same paper fixes

\[
\boxed{k=-1}
\]

on the observationally relevant accelerating branch and states that the generalized conserved energy is negative.

Status: `SOURCE_JANUS`.

Write

\[
\boxed{E=-\varepsilon,\qquad \varepsilon>0,}
\]

and define

\[
\boxed{\gamma:=\frac{8\pi G}{3c^4}.}
\]

Status: definition in the 2021 normalization.

The expanding first-integral pair can then be written as

\[
\boxed{
\dot a
=c\sqrt{1-\frac{\gamma\varepsilon}{a}},
}
\]

\[
\boxed{
\dot b
=c\sqrt{1+\frac{\gamma\varepsilon}{b}},
}
\]

on the corresponding regular branch.

Status: `PROVED_HERE` from the source equations / equivalently from the source-audited acceleration equations already integrated in the fixed-`E` note.

The only fact used below is the equal-magnitude opposite coefficient `+/- gamma`.

---

## 2. Common Milne branch

At

\[
\boxed{\varepsilon=0}
\]

both first integrals reduce to

\[
\dot a=\dot b=c.
\]

Hence, after fixing the irrelevant additive origin of the common chronological marker,

\[
\boxed{a_0(\tau)=b_0(\tau)=x(\tau)=c\tau.}
\]

Status: `PROVED_HERE`.

This is the common `k=-1` Milne-type branch.

Define the logarithmic background clock

\[
\boxed{T:=\log\frac{x}{x_*}.}
\]

The arbitrary scale `x_*` only shifts `T`; below it may be set to one in the displayed dimensionless formulas.

Status: definition.

---

## 3. Linear scale-factor perturbations

Expand the two scale factors at fixed common chronological marker:

\[
\boxed{
a=x\left(1+\varepsilon y_+(T)\right)+O(\varepsilon^2),
}
\]

\[
\boxed{
b=x\left(1+\varepsilon y_-(T)\right)+O(\varepsilon^2).
}
\]

Status: definition of the first charge response.

Because

\[
\dot x=c,
\qquad
\frac{dT}{d\tau}=\frac c x,
\]

we have

\[
\boxed{
\dot a
=c\left[1+\varepsilon(y_++\partial_Ty_+)\right]+O(\varepsilon^2),
}
\]

and similarly for `b`.

Status: `PROVED_HERE`.

Expand the source square roots:

\[
\sqrt{1-\frac{\gamma\varepsilon}{a}}
=1-\frac{\gamma\varepsilon}{2x}+O(\varepsilon^2),
\]

\[
\sqrt{1+\frac{\gamma\varepsilon}{b}}
=1+\frac{\gamma\varepsilon}{2x}+O(\varepsilon^2).
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{
\partial_Ty_+ + y_+
=-\frac\gamma{2x},
}
\]

\[
\boxed{
\partial_Ty_- + y_-
=+\frac\gamma{2x}.
}
\]

Status: `PROVED_HERE`.

With the dimensionless choice `x_*=1`, `x=e^T`, this becomes

\[
\boxed{
y_+'+y_+=-\frac\gamma2e^{-T},
}
\]

\[
\boxed{
y_-'+y_-=+\frac\gamma2e^{-T}.
}
\]

Status: `PROVED_HERE`.

---

## 4. Common/relative decomposition

Define

\[
\boxed{
s:=\frac{y_++y_-}{2},
\qquad
r:=\frac{y_+-y_-}{2}.}
\]

Status: definition.

Adding the two equations gives

\[
\boxed{s'+s=0.}
\]

Status: `PROVED_HERE`.

Subtracting gives

\[
\boxed{r'+r=-\frac\gamma2e^{-T}.}
\]

Status: `PROVED_HERE`.

Thus the first-order Janus dust source has **no forced common component**.

Status: `PROVED_HERE`.

The common solution is only

\[
\boxed{s(T)=C_s e^{-T},}
\]

which corresponds to an unforced homogeneous integration/synchronization mode in this linearized comparison.

Status: `PROVED_HERE` for the ODE; interpretation as gauge/boundary synchronization depends on the chosen common-marker gauge and is therefore `CONJECTURE` when stated globally.

The relative solution is

\[
\boxed{
r(T)
=e^{-T}\left[C_r-\frac\gamma2T\right].}
\]

Status: `PROVED_HERE`.

This is exactly the general formula from the previous note,

\[
r(T)=e^{-T}\left[C_0-\frac{\alpha+\beta}{4}T\right],
\]

with the source-imposed equality

\[
\boxed{\alpha=\beta=\gamma.}
\]

Status: `PROVED_HERE` in the 2021 source normalization.

---

## 5. Rank-one source vector

The forced source vector in `(y_+,y_-)` space is

\[
\boxed{
\frac\gamma2e^{-T}(-1,+1).
}
\]

Status: `PROVED_HERE`.

It lies entirely in the odd/relative line

\[
\boxed{\operatorname{span}(1,-1)}
\]

and has zero projection on the common line

\[
\boxed{\operatorname{span}(1,1)}.
\]

Status: `PROVED_HERE`.

Therefore the linearized published matter-era cosmology is, at this benchmark, already a **rank-one gravitational response** despite being written as two scale-factor equations.

Status: `PROVED_HERE` as a statement about the linearized source map, not about the full nonlinear bimetric theory.

This is the same rank-one pattern previously found in the Newtonian Janus response matrix.

Status: previous `PROVED_HERE`; the current result is an independent homogeneous realization.

---

## 6. Match to the one-parent linear deck

The Born--Janus one-parent architecture has, on a physical homogeneous tangent at the common point,

\[
\boxed{Dg_-|_{phys}=-Dg_+|_{phys}.}
\]

Status: previous `PROVED_HERE`.

After the common gauge-time direction is separated, this means that a linear physical scale perturbation is represented as

\[
\boxed{y_-^{phys}=-y_+^{phys}.}
\]

Status: `PROVED_HERE` as the homogeneous scalar specialization of the established odd tangent.

The source-audited Janus dust equations have exactly this forced decomposition: their common component is source-free and their source lies entirely in the relative odd channel.

Therefore

\[
\boxed{
\texttt{PROVED_HERE: the 2021 Janus dust source structure passes the linear one-parent odd-mode representation test around the common Milne branch.}
}
\]

This is a structural PASS, not yet a proof of the full parent dynamics.

---

## 7. Coefficient lock

A single odd physical readout has one linear normalization.  Consequently, once the same chronological-marker and scale normalization are fixed, the two physical sheet responses must have equal magnitudes and opposite signs at the common point.

Status: `PROVED_HERE` from `Dg_-=-Dg_+` for one odd tangent.

The 2021 source equations satisfy precisely this equality: both sectors use the same coefficient `gamma` with opposite signs.

Status: `SOURCE_JANUS` / `PROVED_HERE` comparison.

Hence the previously generic target parameters reduce to

\[
\boxed{\alpha=\beta.}
\]

Status: `PROVED_HERE` for the 2021 benchmark.

This is a useful **coefficient-lock benchmark** for later Janus formulations that write different apparent constants on the two sheets.  In a one-parent completion, any apparent inequality must be attributable to a declared change of units/time normalization/readout normalization; otherwise it would violate the single odd-mode normalization.

Status: `PROVED_HERE` as a necessary condition of the minimal one-parent linear architecture; whether later source conventions satisfy it after conversion is `OPEN`.

---

## 8. Absolute normalization is still open

The one-parent chain-rule source near the common point has the schematic form

\[
\boxed{J_{phys}^{(1)}\propto T_+-T_-.}
\]

Status: previous `PROVED_HERE`.

The published conserved scalar `E` is instead a particular global combination of signed matter energies.

Status: `SOURCE_JANUS`.

To identify the absolute coefficient

\[
\boxed{\gamma=\frac{8\pi G}{3c^4}}
\]

with the coefficient produced by the parent source, one must fix the precise canonical sign convention and normalization relating the minus-sector Hamiltonian density to the signed physical energy entering published `E`.

Status: `OPEN`.

Therefore this note proves the sign, rank, equal-magnitude lock and functional `T` dependence, but **not yet the absolute charge normalization**.

Status: scope statement / `PROVED_HERE`.

---

## 9. Constraint-normal jet is unnecessary at this order

The previous note proved that the FLRW charge family cannot determine an ambient `partial_Pi g` jet.

Status: previous `PROVED_HERE`.

The current calculation goes further: the actual first-order target response already lies entirely in the ordinary odd physical/tangential channel.

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\texttt{REFUTED: reproducing the first-order Janus dust response around the common Milne branch requires a nonzero constraint-normal metric jet.}
}
\]

Status: `REFUTED` as a necessity claim.

A normal-flat representative remains sufficient **at the level of mode structure and functional response**, provided the parent odd Einstein response is normalized to the published charge.

Status: `PROVED_HERE` conditionally on the normalization matching; full finite-amplitude statement remains `OPEN`.

---

## 10. Second-order warning

At first order in the conserved charge, the common mode is unforced:

\[
\boxed{s'+s=0.}
\]

Status: `PROVED_HERE`.

This does **not** imply that the nonlinear common sector vanishes.  The project has already proved that common `O(h^2)` metric corrections are generically forced by the nonlinear constraints, including composite/forced TT content.

Status: previous `PROVED_HERE`.

Hence the linear rank-one PASS is perfectly compatible with a nontrivial common second-order reconstruction.

Status: `PROVED_HERE`.

This is exactly the architecture sought:

\[
\boxed{
\text{odd relative source at first order}
+\text{forced common reconstruction at nonlinear order}
}
\]

without a second independent graviton.

Status: `CONJECTURE` as the full completion architecture; the two ingredients separately have been established in their tested regimes.

---

## 11. Revised immediate P0

The previous proposed P0 was to compute the full normal-flat/reference-leaf dust response from scratch.  The present source linearization shows that the first-order **functional response is already fixed and compatible** with the one-parent odd channel.

The sharper remaining test is now the absolute source normalization and then the first nonlinear correction.

### P0-A: canonical charge normalization

Derive, in one fixed ADM/Holst convention,

\[
\boxed{
E_{Janus}
\longleftrightarrow
\int_\Sigma\left(\mathcal H_+^m-\mathcal H_-^m\right)
}
\]

including the antichronous/orientation sign and the common-marker lapse normalization.

Status: `OPEN`.

The target is the coefficient

\[
\boxed{\gamma=\frac{8\pi G}{3c^4}}
\]

of the 2021 dust first integrals.

### P0-B: first nonlinear common response

At `O(E^2)`, compute the induced common logarithmic mode

\[
\boxed{s^{(2)}(T)}
\]

from the fixed reference-leaf second jet and compare it with the Taylor expansion of the exact published dust orbit.

Status: `OPEN`.

This is the first place where the nonlinear common reconstruction is genuinely tested by the homogeneous source, rather than by kinematics alone.

---

## Claim-status summary

- `SOURCE_JANUS`: the 2021 dust/matter-era JCM uses a common `G,c`, `k=-1`, a conserved global energy `E<0`, and equal-magnitude opposite source coefficients for the two scale-factor equations.
- `PROVED_HERE`: with `E=-epsilon`, the first integrals can be written `dot a=c sqrt(1-gamma epsilon/a)` and `dot b=c sqrt(1+gamma epsilon/b)` with `gamma=8 pi G/(3c^4)`.
- `PROVED_HERE`: about the common Milne branch, `y_+'+y_+=-(gamma/2)e^{-T}` and `y_-'+y_-=(gamma/2)e^{-T}`.
- `PROVED_HERE`: the common response is unforced, `s'+s=0`, while the relative response satisfies `r'+r=-(gamma/2)e^{-T}`.
- `PROVED_HERE`: `r=e^{-T}[C_r-(gamma/2)T]`.
- `PROVED_HERE`: the linearized dust source map is rank one and lies entirely in the odd `(1,-1)` channel.
- `PROVED_HERE`: this passes the one-parent linear odd-mode representation test around the common Milne branch.
- `PROVED_HERE`: the minimal one-parent linear architecture imposes an equal-magnitude coefficient lock between the two sheet responses; the 2021 JCM benchmark satisfies it.
- `OPEN`: absolute canonical identification of published `E` with the parent chain-rule source normalization, especially the signed minus-sector energy convention.
- `REFUTED`: a nonzero constraint-normal `partial_Pi g` jet is necessary to reproduce the first-order dust response.
- `OPEN`: compute the `O(E^2)` common homogeneous response from the fixed nonlinear reference-leaf readout and compare with the exact Janus dust orbit.
