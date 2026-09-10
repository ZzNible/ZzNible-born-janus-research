# Born/readout connection: ultralocal classification and metric-only no-go — 30 iterations

**Date:** 2026-09-10

## Executive result

The `O_3` analysis has separated **consistency** from **predictivity**.  HDA can constrain the non-ultralocal cubic readout, but a genuine horizontal multiplication-type cubic modulus survives.  The simplest affine logarithmic rule `X_3=0` has already failed exact Schwarzschild regressions in fixed representatives.

This pass attacks the natural next idea: replace the flat affine rule by a **local geometric connection on the space of positive spatial metrics** and define the Born/readout curves as its geodesics.

The result is a useful no-go.

At one spatial point, the tangent space to the positive metric cone is `Sym(3)`.  A pointwise `GL(3)`-equivariant torsion-free affine connection whose Christoffel map is bilinear in two metric variations has, at a background metric `g`, the general four-parameter algebraic form

\[
\boxed{
\begin{aligned}
\Gamma_g(A,B)
={}&a\,(Ag^{-1}B+Bg^{-1}A)\\
&+b\,[\operatorname{tr}(g^{-1}A)B+\operatorname{tr}(g^{-1}B)A]\\
&+c\,\operatorname{tr}(g^{-1}Ag^{-1}B)g\\
&+d\,\operatorname{tr}(g^{-1}A)\operatorname{tr}(g^{-1}B)g .
\end{aligned}}
\]

For constant coefficients `a,b,c,d`, this is the complete ultralocal isotropic bilinear class at the flat point; equivalently `Sym(3)=1+5` and `Sym^2(Sym(3))` contains two scalar and two traceless-symmetric output channels.

Status: `PROVED_HERE` within the stated smooth algebraic `GL(3)`-equivariant bilinear class, using standard `O(3)` representation decomposition.

If a readout path `g(epsilon)` is a geodesic of such a connection, then its second Taylor coefficient is

\[
\boxed{B=-\Gamma_{g_0}(H,H).}
\]

Therefore `B` is a **pointwise algebraic quadratic function of the first tangent `H` only**.

But the project has already established that the physically required second readout/common correction is generically not of this form: on the regular nonzero-mode one-parent branch its constrained/forced components can be elliptic/pseudodifferential and depend on boundary/zero-mode prescription and on source/state data; common TT can be forced without a new homogeneous pair.  Moreover inverse-soldering itself leaves the even midpoint `S` undetermined.

Thus:

\[
\boxed{
\texttt{REFUTED: a universal ultralocal metric-only affine connection on }\mathrm{Met}^+
\texttt{ can be the complete Born/readout selector.}
}
\]

This is stronger than the earlier `X_3=0` refutation.  It excludes the entire four-parameter pointwise isotropic affine-connection family as a **complete** selector, not merely one flat connection.

The minimal modification is now clear:

\[
\boxed{
\text{the selector connection must live on the reduced/source-target readout bundle and depend on extra relational/nonlocal data,}
}
\]

for example the FP/York horizontal projector, dynamic soldering/midpoint, boundary prescription, or other nonpropagating source-target structure.  It must not be a connection on the metric cone alone.

The pass also derives benchmark constraints on the four ultralocal coefficients.  Requiring an affine Kerr–Schild rank-one metric ray to be geodesic imposes

\[
\boxed{a+b=0,
\qquad c+d=0.}
\]

Requiring the isotropic Schwarzschild spatial conformal ray to have its observed second jet gives

\[
\boxed{-4a-6c=-\frac34}
\]

in the normalization where the initial conformal tangent is `H=hI`.  These conditions still leave a family, confirming that a few exact solution curves do not uniquely determine the connection even before the nonlocal no-go is applied.

---

# Iteration 1 — Define the proposed selector class

At each spatial point let

\[
\mathcal P=\mathrm{Sym}^+(3)
\]

be the cone of positive definite spatial metrics.

A pointwise affine connection assigns a symmetric bilinear Christoffel map

\[
\Gamma_g:\mathrm{Sym}(3)\times\mathrm{Sym}(3)\to\mathrm{Sym}(3).
\]

Torsion-free means

\[
\boxed{\Gamma_g(A,B)=\Gamma_g(B,A).}
\]

**Status:** `KNOWN_THEOREM` / definition in coordinates on the open cone.

---

# Iteration 2 — Natural congruence covariance

Demand pointwise frame covariance under

\[
g\mapsto R^TgR,
\qquad
A\mapsto R^TAR,
\qquad
B\mapsto R^TBR,
\]

for invertible `R`.

Then

\[
\boxed{
\Gamma_{R^TgR}(R^TAR,R^TBR)
=R^T\Gamma_g(A,B)R.
}
\]

**Status:** definition of the ultralocal `GL(3)`-equivariant class.

---

# Iteration 3 — Reduce classification to the identity metric

Every positive `g` can be written

\[
g=R^TIR
\]

locally.  Therefore congruence covariance determines the full connection from its value at `I`.

At `I`, the stabilizer is `O(3)`, so `Gamma_I` must be an `O(3)`-equivariant symmetric bilinear map

\[
\mathrm{Sym}(3)\times\mathrm{Sym}(3)\to\mathrm{Sym}(3).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Representation decomposition

Under `O(3)`,

\[
\boxed{
\mathrm{Sym}(3)=\mathbf 1\oplus\mathbf 5
}
\]

(trace scalar plus traceless symmetric spin-2 representation).

Status: `KNOWN_THEOREM`.

For the symmetric tensor square,

\[
\mathrm{Sym}^2(\mathbf1\oplus\mathbf5)
=\mathrm{Sym}^2\mathbf1
\oplus(\mathbf1\otimes\mathbf5)
\oplus\mathrm{Sym}^2\mathbf5.
\]

In three dimensions,

\[
\mathrm{Sym}^2\mathbf5
=\mathbf1\oplus\mathbf5\oplus\mathbf9.
\]

Status: `KNOWN_THEOREM` / standard `SO(3)` angular-momentum decomposition; the even tensor representations extend to the present `O(3)` setting.

---

# Iteration 5 — Dimension of the invariant Christoffel family

The output contains only `1+5`.  In the symmetric input product, the scalar representation occurs twice and the traceless-symmetric representation occurs twice.

Therefore the space of equivariant symmetric bilinear maps to `Sym(3)` is four dimensional.

\[
\boxed{\dim\mathrm{Hom}_{O(3)}(\mathrm{Sym}^2\mathrm{Sym}(3),\mathrm{Sym}(3))=4.}
\]

**Status:** `PROVED_HERE` from the representation decomposition.

---

# Iteration 6 — Explicit four-map basis

A convenient basis at `g=I` is

\[
AB+BA,
\]

\[
(\operatorname{tr}A)B+(\operatorname{tr}B)A,
\]

\[
\operatorname{tr}(AB)I,
\]

\[
(\operatorname{tr}A)(\operatorname{tr}B)I.
\]

They are linearly independent as equivariant bilinear maps.

**Status:** `PROVED_HERE` by evaluating on trace/traceless test matrices.

---

# Iteration 7 — Covariantize the basis

Replacing `I` by `g` and raising one index with `g^-1` gives

\[
\boxed{
\begin{aligned}
\Gamma_g(A,B)
={}&a(Ag^{-1}B+Bg^{-1}A)\\
&+b[\mathrm{tr}(g^{-1}A)B+\mathrm{tr}(g^{-1}B)A]\\
&+c\,\mathrm{tr}(g^{-1}Ag^{-1}B)g\\
&+d\,\mathrm{tr}(g^{-1}A)\mathrm{tr}(g^{-1}B)g.
\end{aligned}}
\]

**Status:** `PROVED_HERE` as the general constant-coefficient member of the classified ultralocal equivariant bilinear family.

---

# Iteration 8 — Geodesic equation

A curve `g(epsilon)` is a geodesic when

\[
\boxed{
g''+\Gamma_g(g',g')=0.}
\]

Status: `KNOWN_THEOREM` in local coordinates on the open metric cone.

At `epsilon=0`, write

\[
g=g_0+\epsilon H+\frac{\epsilon^2}{2}B+\cdots.
\]

Then

\[
\boxed{B=-\Gamma_{g_0}(H,H).}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Explicit second jet at flat background

At `g_0=I`,

\[
\boxed{
B=
-2aH^2
-2b(\mathrm{tr}H)H
-c\,\mathrm{tr}(H^2)I
-d(\mathrm{tr}H)^2I.
}
\]

**Status:** `PROVED_HERE`.

Thus a universal connection in this class predicts a fixed ultralocal quadratic map `H->B`.

---

# Iteration 10 — No source or boundary dependence is available

The right-hand side in Iteration 9 depends only on the pointwise metric tangent `H(x)` and four constants.

It contains no elliptic inverse, no boundary prescription, no independent source data, and no information about the parent momentum/normal history.

**Status:** `PROVED_HERE` by inspection of the class definition.

---

# Iteration 11 — Compare with the already-proved 2PM structure

The project has established that the common/second readout correction can contain forced scalar/longitudinal and TT pieces reconstructed from the one parent state, with elliptic/pseudodifferential dependence and fixed boundary/zero-mode prescription.

Status: previous `PROVED_HERE`.

In particular, the second readout jet is not universally a pointwise function of the first metric tangent alone.

**Status:** `PROVED_HERE` consequence of those explicit nonlocal second-order examples.

---

# Iteration 12 — Metric-cone connection no-go

Suppose the complete Born/readout selector were a universal member of the ultralocal connection class above.

Then for two parent states/benchmarks sharing the same local first tangent `H(x_0)` but requiring different nonlocal/boundary-determined second corrections at `x_0`, Iteration 9 would assign the same `B(x_0)` to both.

Contradiction.

Therefore

\[
\boxed{
\texttt{REFUTED: a universal ultralocal metric-only affine connection in the classified class is the complete nonlinear readout selector.}
}
\]

**Status:** `REFUTED`.

---

# Iteration 13 — Relation to the older metric-only natural no-go

The project previously proved that a local Diff-natural metric-only map cannot realize the required linear `DF=-I` physical tangent while fixing gauge directions.

The present no-go is different: even **after** one grants the physical reduced tangent and asks only for a nonlinear geodesic selector on the reduced metric cone, a universal pointwise connection cannot reproduce the required nonlocal/state-dependent second jets.

**Status:** `PROVED_HERE` distinction.

---

# Iteration 14 — Kerr–Schild rank-one constraint

Use a rank-one symmetric tangent

\[
H=hP,
\qquad P^2=P,
\qquad \mathrm{tr}P=1.
\]

Then

\[
H^2=h^2P,
\quad \mathrm{tr}H=h,
\quad \mathrm{tr}(H^2)=h^2.
\]

Thus

\[
\Gamma_I(H,H)
=h^2[(2a+2b)P+(c+d)I].
\]

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Affine Kerr–Schild geodesic conditions

An exactly affine metric ray has `B=0`.  Requiring every amplitude along this rank-one Kerr–Schild-type direction to be geodesic gives

\[
\boxed{a+b=0,
\qquad c+d=0.}
\]

**Status:** `PROVED_HERE` within the ultralocal connection ansatz.

This is a benchmark constraint, not a claim that the full Schwarzschild source-target trajectory should be a geodesic of this class.

---

# Iteration 16 — Conformal tangent

Take

\[
H=hI.
\]

Then in three dimensions

\[
H^2=h^2I,
\quad\mathrm{tr}H=3h,
\quad\mathrm{tr}(H^2)=3h^2.
\]

Therefore

\[
\boxed{
\Gamma_I(H,H)
=(2a+6b+3c+9d)h^2I.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 17 — Isotropic Schwarzschild second-jet constraint

For isotropic Schwarzschild spatial metric,

\[
H=4a_rI,
\qquad B=12a_r^2I
\]

with `a_r=G/(2r)`.

Thus

\[
B=\frac34H^2
\]

on the conformal scalar line.

The geodesic equation requires

\[
\Gamma_I(H,H)=-\frac34h^2I.
\]

Hence

\[
\boxed{2a+6b+3c+9d=-\frac34.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 18 — Combine the two benchmark constraints

Using

\[
b=-a,
\qquad d=-c,
\]

from the affine rank-one condition, the conformal equation becomes

\[
2a-6a+3c-9c=-\frac34.
\]

Therefore

\[
\boxed{-4a-6c=-\frac34.}
\]

**Status:** `PROVED_HERE`.

This leaves one free linear combination even after all three equations are imposed on the four coefficients.

---

# Iteration 19 — Exact solution curves do not uniquely fix the ultralocal connection

The two simple Schwarzschild-inspired tangent classes constrain but do not uniquely determine `(a,b,c,d)`.

**Status:** `PROVED_HERE`.

Therefore even before confronting the nonlocal second-jet structure, benchmark fitting alone leaves a family of ultralocal connections.

---

# Iteration 20 — Cubic geodesic jet depends on connection derivatives

Differentiate the geodesic equation once:

\[
g'''+D\Gamma_g[g'](g',g')+2\Gamma_g(g'',g')=0.
\]

At the base point,

\[
\boxed{
C=-D\Gamma[H](H,H)-2\Gamma(B,H).
}
\]

with `B=-Gamma(H,H)`.

**Status:** `PROVED_HERE`.

Thus a connection selector automatically predicts `C` once its state dependence is fixed.

---

# Iteration 21 — Why adding arbitrary `g`-dependence is not enough conceptually

One may allow the four scalar coefficients to depend smoothly on invariants of `g`.  But at a single metric point there are no nontrivial scalar invariants of a positive metric alone under full `GL(3)` congruence: every positive metric lies in the same orbit.

Therefore a truly pointwise `GL(3)`-natural metric-only connection cannot acquire source/state-dependent scalar coefficient functions from `g` alone.

**Status:** `PROVED_HERE` from transitivity of the `GL(3)` action on `Sym^+(3)`.

Extra dependence requires additional structure.

---

# Iteration 22 — Minimal extra structures already available in the project

The surviving architecture already contains nonpropagating relational structures capable of supplying that extra dependence:

\[
Q_{FP}=M^{-1}D\chi,
\qquad H=I-RQ_{FP},
\]

source-target embedding data, dynamic soldering/midpoint `s`, and fixed boundary/zero-mode prescriptions.

**Status:** previous `PROVED_HERE` constructions / completion data.

Therefore the no-go points toward structures already present rather than forcing a new propagating field.

---

# Iteration 23 — Connection must live over more than `Met`

The natural object is not

\[
\nabla^{Born}\text{ on }\mathrm{Met}^+
\]

alone, but something like

\[
\boxed{
\nabla^{readout}\text{ on a bundle over the reduced/source-target parent state }z,
}
\]

whose coefficients may depend on the horizontal projector, soldering and boundary prescription while remaining functions of the same one-parent state.

**Status:** `CONJECTURE` as the next construction class; necessity of extra structure follows from the no-go.

---

# Iteration 24 — No new canonical pair is implied by a state-dependent connection

A readout connection coefficient that is an algebraic/pseudodifferential functional of the existing parent state and fixed boundary prescription is reconstruction data.  It adds no canonical pair unless promoted to an independent variable with its own kinetic term/homogeneous data.

**Status:** `PROVED_HERE` by the project’s repeated DOF criterion.

Thus escaping the metric-only connection no-go does not by itself threaten the one-graviton architecture.

---

# Iteration 25 — HDA constrains this enlarged connection

The derivative/pseudodifferential part of the connection-generated cubic jet is not arbitrary: the preceding `O_3` commutator/cocycle tests constrain it through the parent scalar algebra.

Therefore a viable enlarged Born connection must reproduce the reconstructed `Psi^0` principal/subprincipal symbol whenever the `O_3` consistency test passes.

**Status:** `PROVED_HERE` as a compatibility requirement.

---

# Iteration 26 — Ultrlocal horizontal part remains its extra datum

The HDA-invisible multiplication component of the connection remains unconstrained by the normal-normal cubic commutator, except for gauge quotient and external invariant/source benchmarks.

**Status:** previous/current `PROVED_HERE`.

Hence the enlarged connection must contain a genuine additional geometric rule for that component.

---

# Iteration 27 — Possible role of dynamic soldering

Inverse-soldering gives

\[
g_-=s^Tg_+^{-1}s
\]

and at quadratic order

\[
B=Hg_0^{-1}H+S.
\]

Thus the even soldering/midpoint jet `S` already supplies exactly the kind of extra state-dependent tensor not available to a metric-only connection.

**Status:** previous `PROVED_HERE`.

A connection whose Christoffel map depends on `s` or its horizontal derivatives is therefore structurally capable of evading the present no-go.

Existence/uniqueness: `CONJECTURE`.

---

# Iteration 28 — Possible role of the FP projector

The physical/gauge grading requires the nonlocal horizontal projector `H_FP`.  Its field derivatives naturally produce multilinear pseudodifferential tensors.

Therefore a candidate readout connection built from `(g,s,H_FP)` can in principle have both:

- a pointwise/soldering component controlling multiplication moduli;
- a pseudodifferential projector component constrained by HDA.

**Status:** `CONJECTURE` as a structurally compatible ansatz class.

---

# Iteration 29 — Strong no-go statement

Within the class of universal pointwise `GL(3)`-equivariant torsion-free affine connections constructed from the metric alone,

\[
\boxed{
\text{no connection can reproduce the full Born–Janus nonlinear readout geometry already required at }O_2.
}
\]

Reason: every such geodesic second jet is the fixed algebraic function in Iteration 9, whereas the required readout contains independent/nonlocal/state/boundary-sensitive reconstructed components.

**Status:** `REFUTED` for this entire selector class.

---

# Iteration 30 — Updated predictivity frontier

The next viable Born/readout selector must use at least one ingredient beyond the metric cone itself:

\[
\boxed{
\text{dynamic soldering/midpoint, FP-horizontal connection, source-target embedding/boundary data, or equivalent nonlocal relational structure.}
}
\]

The mathematically economical next ansatz is a **connection on the one-parent readout bundle** with coefficients built from `s` and the FP horizontal projector, not a new independent field.

Its nonlocal component is to be fixed/tested by the `O_3` HDA cocycle; its multiplication component must be fixed by an additional invariant/source condition.

**Status:** `CONJECTURE` as the next constructive route, following the proved no-go.

---

## Status ledger

### `PROVED_HERE`

- The constant-coefficient pointwise `GL(3)`-equivariant symmetric bilinear Christoffel class is four dimensional and can be represented by the displayed `(a,b,c,d)` formula.
- Its geodesic second jet is a universal ultralocal algebraic quadratic function of the first tangent.
- Affine rank-one and isotropic conformal Schwarzschild-inspired rays impose the displayed linear constraints but do not uniquely determine the connection.
- Full `GL(3)` transitivity prevents a metric-only pointwise natural connection from acquiring nontrivial state/source scalar dependence from `g` itself.
- Escaping the no-go by using functionals of the existing parent state does not require a new canonical pair.

### `KNOWN_THEOREM`

- `Sym(3)=1+5` under `O(3)` and the stated symmetric-product representation decomposition.
- Standard affine geodesic equation.

### `REFUTED`

- A universal ultralocal metric-only `GL(3)`-equivariant affine connection can be the complete nonlinear Born/readout selector.
- A small set of exact Schwarzschild coordinate curves uniquely determines such an ultralocal connection.

### `CONJECTURE`

- A connection on the enlarged one-parent readout bundle, depending on dynamic soldering and FP-horizontal/boundary data but carrying no independent kinetic pair, can supply the missing predictive selector.

### `OPEN`

- Explicit formula for that enlarged connection.
- Whether HDA + soldering + invariant benchmark fix it uniquely.
- Full Diff/Lorentz covariance of the resulting 4D connection.
