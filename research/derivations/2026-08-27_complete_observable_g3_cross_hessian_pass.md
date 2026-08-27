# Complete-observable lift of the G3 readout: exact cancellation of the cross-Hessian channel

Date: 2026-08-27

## 1. Purpose

The previous pass proved two facts that at first looked in tension:

1. the reduced nonzero-radiative common graph

\[
K_2^A=\frac{\delta G_3}{\delta p_A}
\]

produces a genuine two-matter cross-Hessian residue

\[
\mathcal R_{G_{pp}}[N,M]
=2\iint [N(x)M(y)-M(x)N(y)]\,
\Pi_{+A}(x)G_{3,pp}^{AB}(x,y)\Pi_{-B}(y),
\]

if the vacuum readout is inserted naively into a strictly additive scalar generator;

2. on a normalized clock patch, an arbitrary clock-proportional counterterm can cancel this residue, but such a hand-built repair is not yet a geometric parent.

The present pass asks the decisive question:

> does the **standard gauge-unfixed / complete-observable extension of the reduced G3 readout itself** generate the needed compensation automatically?

For the isolated `TT x matter` cross-Hessian channel, the answer is yes, with the exact coefficient.

This is the first nontrivial positive matching between:

- the reduced Einstein normal-form graph `G3`;
- the matter-induced cross-readout bracket;
- the normalized York/Faddeev-Popov clock;
- the standard gauge-invariant extension of a gauge-slice observable.

It is still not the complete Born-Janus scalar constraint, because spatial Diff/Lorentz blocks, scalar/longitudinal gravitational reconstruction, self-sector terms, zero modes and a fully spacetime-covariant tensorial lift remain to be checked.

## 2. Primary external theorem: gauge-invariant extension / complete observables

Primary references:

- B. Dittrich, *Partial and Complete Observables for Hamiltonian Constrained Systems*, Class. Quant. Grav. 23 (2006) 6155, arXiv:gr-qc/0411013.
- J. M. Pons, D. C. Salisbury, K. A. Sundermeyer, *Gravitational observables, intrinsic coordinates, and canonical maps*, Mod. Phys. Lett. A 24 (2009) 725, arXiv:0902.0401.

Let `C_alpha` be first-class constraints and `chi^alpha` local gauge conditions/clocks with invertible Faddeev-Popov matrix

\[
M^\alpha{}_{\beta}
=\{\chi^\alpha,C_\beta\}.
\]

After replacing the constraints by the locally normalized basis

\[
\bar C_\alpha=(M^{-1})_\alpha{}^\beta C_\beta,
\]

one has on the gauge surface

\[
\{\chi^\alpha,\bar C_\beta\}
=\delta^\alpha{}_\beta.
\]

The first-order gauge-invariant extension of a gauge-slice function `f` is

\[
\boxed{
\mathcal I[f]
=f-\chi^\alpha\{f,\bar C_\alpha\}+O(\chi^2),
}
\]

up to the conventional sign associated with the definition of the gauge flow.

It coincides with `f` on `chi=0` and is weakly invariant through first order.

Status: `KNOWN_THEOREM`.

For the present normal-deformation benchmark we use one continuous clock label `T(x)` and an FP-normalized scalar generator such that

\[
\boxed{
\{T(x),\bar C[N]\}=N(x)
}
\]

on the regular nonzero-mode patch.

Status: prior `PROVED_HERE` for the York/FP benchmark, conditional on invertibility of the FP operator and excluding the global zero mode.

## 3. Reduced G3 readouts and matter responses

Work on the reduced nonzero-mode TT block with canonical variables

\[
(q^A(x),p_A(x)),
\qquad
\{q^A(x),p_B(y)\}=\delta^A{}_B\delta(x-y).
\]

The two spatial readouts through 2PM are

\[
\boxed{
Q_+^A=q^A+K_2^A,
\qquad
Q_-^A=-q^A+K_2^A,
}
\]

with

\[
\boxed{
K_2^A(x)=\frac{\delta G_3}{\delta p_A(x)}.
}
\]

Status: prior `PROVED_HERE`.

Define the matter metric responses by

\[
\Pi_{\sigma A}(x)
:=\frac{\delta H_\sigma}{\delta Q_\sigma^A(x)}.
\]

At the leading odd readout,

\[
\frac{\delta H_+[N]}{\delta q^A(x)}
=N(x)\Pi_{+A}(x),
\]

\[
\frac{\delta H_-[N]}{\delta q^A(x)}
=-N(x)\Pi_{-A}(x).
\]

Status: `PROVED_HERE` by the chain rule.

## 4. Review: the naive cross-Hessian residue

Because

\[
\frac{\delta K_2^A(x)}{\delta p_B(y)}
=G_{3,pp}^{AB}(x,y),
\]

the mutual spatial-readout bracket is

\[
\boxed{
\{Q_+^A(x),Q_-^B(y)\}
=2G_{3,pp}^{AB}(x,y)
}
\]

at the first nontrivial order.

Status: prior `PROVED_HERE`.

Therefore the two-matter part of the naive scalar bracket contains

\[
\boxed{
\mathcal R_{0}[N,M]
=2X[N,M],
}
\]

where

\[
\boxed{
X[N,M]
:=\iint d^3x\,d^3y\,
[N(x)M(y)-M(x)N(y)]
\Pi_{+A}(x)G_{3,pp}^{AB}(x,y)\Pi_{-B}(y).
}
\]

Status: `PROVED_HERE`.

The strict-additive vacuum-readout sub-class is therefore still `REFUTED`.

## 5. Gauge-unfixed extension of the common readout

Apply the complete-observable formula to `K2` using the **full leading scalar generator**, not only the vacuum gravitational scalar.

On the TT block, the linear gravitational scalar acts trivially on the reduced TT variables at this order, so the relevant new piece is the matter part.

Status: `PROVED_HERE` in the linear flat York/TT benchmark.

The matter contribution to the gauge flow of `K2` is

\[
\begin{aligned}
\{K_2^A(z),H_+[\delta_x]+H_-[\delta_x]\}
&=-\frac{\delta K_2^A(z)}{\delta p_B(x)}
\left(\Pi_{+B}(x)-\Pi_{-B}(x)\right)\\
&=-G_{3,pp}^{AB}(z,x)
\left(\Pi_{+B}(x)-\Pi_{-B}(x)\right).
\end{aligned}
\]

Status: `PROVED_HERE`.

Hence the first gauge-unfixed extension is

\[
\boxed{
\widehat K_2^A(z)
=K_2^A(z)
+\int d^3x\,T(x)
G_{3,pp}^{AB}(z,x)
\left(\Pi_{+B}(x)-\Pi_{-B}(x)\right)
+O(T^2).
}
\]

Status: `PROVED_HERE`.

Call the clock-dependent piece `Delta_T K2`.

Crucially,

\[
\boxed{
\Delta_TK_2|_{T=0}=0,
}
\]

so the physical reduced vacuum readout on the chosen gauge slice is unchanged.

Status: `PROVED_HERE`.

The matter dependence of the off-shell representative is therefore **gauge completion**, not a new matter-dependent physical TT datum.

## 6. Induced correction to the matter scalar

Because `K2` is common to both readouts, its variation enters the sum of matter responses:

\[
\Delta C_m[M]
=\int d^3z\,M(z)
\left(\Pi_+(z)+\Pi_-(z)\right)_A
\Delta_TK_2^A(z).
\]

Status: `PROVED_HERE`.

Retain only terms bilinear in the two **independent** matter sectors. Using the symmetry of the Hessian,

\[
G_{3,pp}^{AB}(x,y)
=G_{3,pp}^{BA}(y,x),
\]

one obtains

\[
\boxed{
\Delta C_{\times}[M]
=\iint d^3x\,d^3y\,
[T(x)M(y)-M(x)T(y)]
\Pi_{+A}(x)G_{3,pp}^{AB}(x,y)\Pi_{-B}(y).
}
\]

Status: `PROVED_HERE`.

This term is not guessed. It is the cross-sector part of the standard gauge-unfixed extension of the **readout itself**.

## 7. Exact cancellation of the cross-Hessian residue

On the normalized clock slice,

\[
\{T(x),\bar C_G[N]\}=N(x),
\]

so

\[
\{\bar C_G[N],T(x)\}=-N(x).
\]

In the bracket with `Delta C_x[M]`, every term where the gravitational generator acts on `Pi_±` or `G_pp` remains proportional to `T` and therefore vanishes at `T=0` at this order.

Status: `PROVED_HERE`.

The only surviving term is the variation of the clock:

\[
\boxed{
\{\bar C_G[N],\Delta C_{\times}[M]\}|_{T=0}
=-X[N,M].
}
\]

Status: `PROVED_HERE`.

The full scalar-scalar bracket contains the antisymmetrized contribution

\[
\begin{aligned}
\mathcal R_{\rm ext}[N,M]
&=
\{\bar C_G[N],\Delta C_{\times}[M]\}
-\{\bar C_G[M],\Delta C_{\times}[N]\}\\
&=-X[N,M]-X[N,M]\\
&=\boxed{-2X[N,M]}.
\end{aligned}
\]

Status: `PROVED_HERE`.

Since the naive readout contribution is

\[
\mathcal R_0[N,M]=+2X[N,M],
\]

we obtain

\[
\boxed{
\mathcal R_0+\mathcal R_{\rm ext}=0.
}
\]

Status: `PROVED_HERE`.

This cancellation has the **exact factor of two** required by the mutual readout bracket.

## 8. Relation to the previously constructed clock counterterm

The previous pass showed that a hand-built term of the form

\[
C_{clk}[M]=\int T\,r_M
\]

could cancel the cross-Hessian residue.

The present result is stronger: the standard complete-observable extension produces

\[
\Delta C_{\times}[M]
=\iint[T(x)M(y)-M(x)T(y)]\Pi_+(x)G_{pp}(x,y)\Pi_-(y),
\]

whose scalar bracket gives exactly the same required cancellation.

Therefore the existence of a clock compensator in this channel is no longer merely an arbitrary gauge-patch possibility; it is generated by the canonical gauge-unfixing of the reduced `G3` readout.

Status: `PROVED_HERE` in the stated benchmark.

## 9. Why this does not introduce a second graviton or a physical cross force

No new canonical variable has been introduced. `Delta_TK2` is a functional of:

- the same parent gravitational TT pair;
- the existing matter variables through their stress responses;
- the existing gauge clock `T`.

Status: `PROVED_HERE`.

Moreover `Delta_TK2=0` on the gauge slice. Thus the reduced physical readout and its independent Cauchy data are unchanged.

Status: `PROVED_HERE`.

The corresponding cross-sector Hamiltonian term is gauge-completion data that vanishes in value on `T=0`; it is not equivalent to adding a nonzero fundamental covariant `S_cross[psi_+,psi_-]` to the matter action.

Status: `PROVED_HERE` at this perturbative gauge-slice order.

The existing direct-cross-force reciprocity no-go is therefore not violated.

## 10. Matter-dressed FP normalization does not spoil the leading cancellation

For a vacuum-normalized York clock one generally has

\[
\{T,C_{full}[N]\}=N+\chi_N^{m}.
\]

The correct local constraint basis is therefore obtained with the full FP inverse

\[
\bar C[N]=C[\mathcal M_T^{-1}N],
\qquad
\mathcal M_T:N\mapsto\{T,C[N]\}.
\]

Status: prior `PROVED_HERE` / standard FP normalization.

At the `O(epsilon mu^2)` cross-Hessian order, the matter correction in `M_T^{-1}` changes the matter-generated `Delta_TK2` only at higher matter order, while the linear gravitational scalar acts trivially on the reduced TT block.

Therefore the exact `+2X-2X` cancellation above survives at the displayed order after full FP normalization.

Status: `PROVED_HERE` by perturbative order counting under the regular-patch assumptions.

## 11. What has actually passed

The result is stronger than a gauge-slice counterterm test, but weaker than full parent closure.

The following channel has passed:

\[
\boxed{
\text{vacuum }G_3
+\text{two independent matter sectors}
+\text{standard first-order gauge-unfixed normal extension}
}
\]

for the isolated nonzero-mode `TT x matter` cross-Hessian obstruction at first nontrivial order.

Status: `PROVED_HERE`.

Call this the **G3 complete-observable cross-Hessian PASS**.

It is the first time the exact compensating term is obtained from a standard geometric/canonical extension principle rather than chosen after seeing the anomaly.

## 12. What has not passed

The following remain open.

### 12.1 Full spacetime tensor equivariance

A complete observable is an intrinsic-coordinate/gauge-invariant representative. The Born-Janus physical readouts ultimately need a spacetime-covariant/equivariant interpretation before gauge fixing.

Equivalence of the present intrinsic-coordinate lift to one Diff/Lorentz-equivariant pair of metric/coframe readouts is `CONJECTURE`.

### 12.2 Spatial Diff and Lorentz/Gauss clocks

The present calculation isolates the normal scalar channel. The spatial and Lorentz blocks must be added using the full FP matrix `M^alpha_beta`.

Status: `OPEN`.

### 12.3 Scalar/longitudinal gravitational common reconstruction

Only the nonzero TT common graph `G3` was used. The constrained scalar/longitudinal common fields and their source terms must be lifted simultaneously.

Status: `OPEN`.

### 12.4 Self-sector matter terms

The gauge-unfixed readout also generates `Pi_+ G_pp Pi_+` and `Pi_- G_pp Pi_-` pieces. These belong to the ordinary single-sector constraint completion and were not tested here.

Status: `OPEN`.

### 12.5 Zero/soft/charge sector

The York FP inverse excludes the exact global zero mode. ADM/Bondi charges and BMS soft data require the separate boundary treatment already identified in the project.

Status: `OPEN`.

## 13. New interpretation of the fixed-point program

The previous apparent circularity

\[
C\to\varpi[C]\to g_\pm[C]\to C'[C]
\]

is perturbatively productive rather than immediately pathological.

At the first cross-Hessian matter order:

1. the reduced vacuum dynamics fixes `G3`;
2. the known leading matter scalar fixes the matter part of the gauge flow of `G3`;
3. the known FP clock lifts `G3` off the gauge slice;
4. that lift automatically cancels the cross-Hessian term generated by the reduced readout.

Status: `PROVED_HERE` in this channel.

Thus one complete perturbative feedback loop closes without adding a new physical field.

## 14. Next falsifier

The next calculation should test whether this success survives the **full first-order FP matrix** rather than the scalar clock alone.

Construct clocks

\[
\chi^\alpha=(T,X^i,\chi^{IJ}_{Lorentz})
\]

and normalized constraints

\[
\bar C_\alpha=(M^{-1})_\alpha{}^\beta C_\beta.
\]

Then lift the combined readout

\[
(Q_\pm,P_\pm)_{red}
\]

by

\[
\mathcal I[f]
=f-\chi^\alpha\{f,\bar C_\alpha\}+O(\chi^2),
\]

and evaluate all `O(epsilon mu^2)` bulk residues, including the self-sector terms.

A physical residue outside Diff/Gauss/Lorentz after this **standard** lift would be a substantially stronger no-go than any gauge-slice anomaly found so far.
