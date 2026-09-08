# Zero-mode momentum escape, smoothing projector, and HDA leakage

**Date:** 2026-09-08

## Purpose

The reduced homogeneous reconstruction showed that one canonical pair is sufficient if the physical readouts may depend on the homogeneous momentum.  The immediate field-theory question is then:

> can that momentum dependence be confined to the homogeneous/global mode while keeping the successful configuration-only nonzero-mode construction intact?

This note separates three logically distinct facts.

1. A strictly local finite-jet operator cannot act only on the homogeneous mode.  A zero-mode-only dependence is necessarily global/nonlocal.
2. On a compact slice, the orthogonal projector onto constants is a finite-rank **smoothing** operator, hence a perfectly legitimate `Psi^{-infinity}` object.  Such an infrared/global correction does not alter the ultraviolet principal symbol.
3. A naive insertion of that global momentum into the local matter readout produces new lapse-average terms in the scalar-scalar bracket once inhomogeneous matter is allowed.  These terms vanish in exact minisuperspace but are generically not of the standard local HDA form.  Therefore the homogeneous momentum escape does not extend to the full field theory merely by replacing `P` with the spatial average of the ADM momentum; a compensating full reference-leaf/descriptor construction is required.

The conclusion is not a no-go for the one-parent program.  It identifies the exact price of the surviving homogeneous escape.

---

## 1. Compact zero-mode projector

Let `Sigma` be connected, compact and without boundary, with reference/instantaneous spatial volume

\[
V_q=\int_\Sigma\sqrt q\,d^3x.
\]

Define the scalar zero-mode projector

\[
\boxed{
(\Pi_0 f)(x)
:=\langle f\rangle_q
:=\frac1{V_q}\int_\Sigma\sqrt q\,f\,d^3y.
}
\]

Status: definition.

Its Schwartz kernel is

\[
\boxed{
K_0(x,y)=\frac{\sqrt{q(y)}}{V_q},
}
\]

which is smooth on `Sigma x Sigma`.

Status: `PROVED_HERE`.

Therefore

\[
\boxed{\Pi_0\in\Psi^{-\infty}}
\]

as a finite-rank smoothing operator.

Status: `KNOWN_THEOREM` / standard characterization of operators with smooth kernels.

Hence an exact homogeneous-mode extraction is nonlocal but microlocally invisible: every principal/homogeneous symbol of `Pi_0` vanishes.

Status: `KNOWN_THEOREM`.

---

## 2. Local finite-jet obstruction

Consider a linear local differential operator

\[
L=\sum_{|\alpha|\le m}a_\alpha(x)\partial^\alpha
\]

acting on a scalar canonical momentum perturbation.

Suppose `L f=0` for every smooth zero-mean Fourier/eigenmode in a local flat/periodic chart, while `L 1` is nonzero.

The polynomial symbol

\[
\sigma_L(x,k)=\sum_{|\alpha|\le m}a_\alpha(x)(ik)^\alpha
\]

then vanishes on every nonzero lattice momentum `k` in an unbounded set.  By polynomial uniqueness it vanishes identically, including at `k=0`.

Status: `PROVED_HERE` for the periodic/local constant-coefficient principal test; the corresponding finite-jet natural-operator statement follows mode-by-mode in the homogeneous benchmark.

Therefore

\[
\boxed{
\texttt{REFUTED: a nontrivial finite-order local momentum readout can be supported only on the exact homogeneous mode.}
}
\]

Status: `REFUTED` in the finite-jet/local differential class.

The escape from this no-go is precisely a global/smoothing object such as `Pi_0`, or a low-frequency pseudodifferential filter that leaks to nonzero modes.

---

## 3. Minimal field-theory form of the homogeneous momentum escape

Let `p=q_ij pi^ij` denote the trace momentum density and define a normalized global momentum coordinate schematically by

\[
\boxed{
P_0:=\Pi_0\!\left(\frac{p}{\sqrt q}\right).
}
\]

Status: construction; normalization can be replaced by the canonical homogeneous variable already derived in the CMC note.

A minimal physical readout extension has the form

\[
\boxed{
\alpha_\pm(x)
=C[\Pi_0 P](x)\pm X[q](x),
}
\]

where the common part depends on the deck-even global momentum and the relative part remains deck-odd/configuration-dominated.

Status: `CONJECTURE` as a field-theory completion ansatz.

If the common map is chosen so that

\[
\boxed{D_P C|_{vac}=0,}
\]

then the already-proved weak-field odd source tangent can remain unchanged at the symmetric vacuum even though `D_P C` becomes nonzero on a finite-amplitude cosmological background.

Status: `PROVED_HERE` as a Taylor-order statement.

Thus the finite-amplitude homogeneous rank-two escape need not automatically spoil the previously proved vacuum source sign.

---

## 4. Ultraviolet principal symbol is unchanged by an exact zero-mode projector

Because

\[
\Pi_0\in\Psi^{-\infty},
\]

any finite composition of smooth multiplication operators, reference-leaf maps and `Pi_0` remains smoothing in the spatial variable unless differentiated by a separate positive-order operator.

Status: `KNOWN_THEOREM` in pseudodifferential calculus.

Therefore a readout correction whose physical momentum dependence enters only through `Pi_0 P` contributes no positive-order principal symbol to the TT/high-frequency evolution.

Hence

\[
\boxed{
\sigma_{prin}(\mathcal L_{BJ+0mode})
=\sigma_{prin}(\mathcal L_{BJ,config})
=\sigma_{prin}(\mathcal L_{GR})
}
\]

through the already-tested derivative order, provided the remaining coefficients are smooth and the zero-mode dependence is inserted only through smoothing maps.

Status: `PROVED_HERE` under the stated construction assumptions.

So the exact global-mode escape is compatible with the previous **UV** no-new-principal-symbol result.

It does not yet imply HDA closure.

---

## 5. Why minisuperspace hides the scalar-algebra problem

In exact homogeneous minisuperspace every lapse is represented by its constant mode.  A single scalar constraint satisfies

\[
\boxed{\{C,C\}=0}
\]

trivially.

Status: `KNOWN_THEOREM`.

Therefore no homogeneous reconstruction, however successful, tests the local refoliation bracket

\[
\boxed{
\{H[N],H[M]\}
=D[q^{ij}(N\partial_jM-M\partial_jN)].
}

Status: `KNOWN_THEOREM` for the parent ADM HDA.

The first nontrivial test of a global momentum readout is therefore a **mixed homogeneous/inhomogeneous** lapse benchmark.

---

## 6. Abstract global-momentum matter block

To isolate the effect, fix one global canonical gravitational pair `(Q_0,P_0)` together with local matter fields.  Let the gravity part seen by the homogeneous pair be

\[
\boxed{
H_G[N]=\bar N\,C_G(Q_0,P_0),
\qquad
\bar N:=\frac1V\int_\Sigma N\,d^3x,
}
\]

and let a local matter density depend on the global momentum through the physical readout,

\[
\boxed{
H_m[N]=\int_\Sigma N(x)\,h_m(x;Q_0,P_0,\psi,\pi_\psi)\,d^3x.
}
\]

Status: explicit mixed-mode toy capturing the exact zero-mode dependence.

Define

\[
A:=\partial_{Q_0}C_G,
\qquad
B:=\partial_{P_0}C_G,
\]

and local matter response functions

\[
a(x):=\partial_{Q_0}h_m(x),
\qquad
b(x):=\partial_{P_0}h_m(x).
\]

Status: definition.

Then

\[
\partial_{Q_0}H[N]
=\bar N A+\int N a,
\]

\[
\partial_{P_0}H[N]
=\bar N B+\int N b.
\]

Status: `PROVED_HERE`.

---

## 7. Exact rank-one lapse-average defect

The contribution of the global gravitational pair to the scalar-scalar bracket is

\[
\{H[N],H[M]\}_{0}
=\partial_{Q_0}H[N]\partial_{P_0}H[M]
-\partial_{P_0}H[N]\partial_{Q_0}H[M].
\]

Expanding gives

\[
\boxed{
\begin{aligned}
\mathcal K_0[N,M]
={}&A\left[\bar N\int M b-\bar M\int N b\right]\\
&+B\left[\bar M\int N a-\bar N\int M a\right]\\
&+\left(\int N a\right)\left(\int M b\right)
-\left(\int N b\right)\left(\int M a\right).
\end{aligned}
}
\]

Status: `PROVED_HERE` by exact expansion.

This is a finite-rank/nonlocal antisymmetric bilinear in the lapse functions.

On an exactly homogeneous matter state,

\[
a(x)=a_0,
\qquad
b(x)=b_0,
\]

all three lines cancel identically.

Status: `PROVED_HERE`.

Thus minisuperspace sees no defect, exactly as expected.

---

## 8. Generic inhomogeneous perturbation makes the defect visible

Let

\[
a(x)=a_0+\delta a(x),
\qquad
b(x)=b_0+\delta b(x),
\]

with at least one nonconstant perturbation.

Take

\[
N=1,
\qquad
\bar M=0.
\]

Then the defect reduces at first order in the inhomogeneity to

\[
\boxed{
\mathcal K_0[1,M]
=A\int M\,\delta b
-B\int M\,\delta a
+V\left[a_0\int M\,\delta b-b_0\int M\,\delta a\right]
+O(\delta^2),
}
\]

up to the chosen normalization of `bar N`.

Status: `PROVED_HERE`.

For generic independent inhomogeneous response profiles `delta a,delta b`, one can choose a zero-mean lapse `M` such that this expression is nonzero.

Status: `PROVED_HERE` unless the displayed coefficient profile vanishes identically.

The standard HDA right-hand side for `N=1` is a spatial-diffeomorphism generator with shift

\[
\boxed{v^i=q^{ij}\partial_jM.}
\]

Status: `KNOWN_THEOREM`.

By contrast `K_0[1,M]` contains the zeroth-order lapse functional

\[
\int M(x)S(x)d^3x
\]

for a generic scalar profile `S`, with no derivative on `M`.

Such a functional cannot equal the standard local Diff generator for arbitrary matter data unless `S` is itself in the special divergence/constraint image required after integration by parts.

Status: `PROVED_HERE` as a functional-independence statement.

Therefore

\[
\boxed{
\texttt{REFUTED: a naive zero-mode momentum-dependent readout inserted without additional descriptor/lift terms automatically preserves the local HDA away from exact homogeneity.}
}
\]

Status: `REFUTED` in the explicit mixed-mode toy.

This is **not** yet a no-go for the full reference-leaf class because the omitted inhomogeneous gravity, FP lift and descriptor pull-over may provide compensating terms of exactly the same finite-rank degree.

---

## 9. Required compensator class

The defect in Section 7 has the general structure

\[
\boxed{
\bar N\,L[M]-\bar M\,L[N]
+L_1[N]L_2[M]-L_2[N]L_1[M],
}
\]

where the `L_i` are global linear lapse functionals determined by the matter/readout response.

Status: `PROVED_HERE`.

A viable full-field extension must therefore generate compensators in the same finite-rank lapse-bilinear class from at least one of:

- the state dependence of the zero-mode projector itself;
- the full reference FP/retraction second jet;
- a global part of the descriptor pull-over `Phi(N)`;
- the inhomogeneous gravitational modes coupled to the same global momentum coordinate.

Status: `PROVED_HERE` as exhaustion of the missing ingredients relative to the toy truncation; actual cancellation is `OPEN`.

The existing reference-leaf philosophy is capable in principle of producing nonlocal descriptor terms, but they are now fixed by equivariance/geometry rather than freely tunable.

Status: previous architecture + `OPEN` cancellation test.

---

## 10. Smooth infrared leakage as an alternative

Instead of an exact projector, introduce a covariant low-frequency smoothing operator such as

\[
\boxed{
S_{\ell,r}:=(1-\ell^2\Delta_q)^{-r},
\qquad r>0,
}
\]

on a compact positive elliptic patch.

Status: construction.

Then

\[
S_{\ell,r}\in\Psi^{-2r}
\]

and

\[
S_{\ell,r}(k)\sim (1+\ell^2|k|^2)^{-r}.
\]

Status: `KNOWN_THEOREM` / elliptic functional calculus.

This retains strong homogeneous/IR momentum dependence while suppressing it at high frequency.

Hence for `r>0` the correction remains lower order and does not alter the GR principal symbol.

Status: `PROVED_HERE` by order counting.

Unlike `Pi_0`, however, it leaks physical momentum dependence to nonzero modes.  Therefore all earlier configuration-only reduced-slice theorems must be scope-corrected and retested in this enlarged class.

Status: `PROVED_HERE`.

The advantage is that the lapse algebra no longer splits into a singular exact constant/nonconstant projector sector; the disadvantage is genuine low-frequency momentum dependence of local physical readouts.

Status: research comparison.

---

## 11. Local linear source-sign compatibility

A finite-amplitude common momentum readout need not spoil the vacuum Janus source sign if its Taylor expansion starts beyond first order around the symmetric vacuum.

For example choose a common IR variable `P_IR` and

\[
\boxed{
C(P_{IR})=c_2P_{IR}^2+c_3P_{IR}^3+\cdots,
}
\]

so that

\[
\boxed{C'(0)=0.}
\]

Status: construction.

Then at the vacuum common point the metric tangent in the physical momentum direction remains zero, while the relative configuration tangent remains odd:

\[
Dg_-|_{Q}=-Dg_+|_{Q}.
\]

Status: `PROVED_HERE`.

At finite cosmological `P_IR != 0`, the Jacobian can acquire rank two through `C'(P_IR) != 0`.

Status: `PROVED_HERE`.

Thus

\[
\boxed{
\texttt{REFUTED: finite-amplitude homogeneous momentum dependence necessarily destroys the previously proved linear vacuum source difference.}
}
\]

Status: `REFUTED` by explicit Taylor construction.

---

## 12. What the reduced exact-flow theorem really established

The one-pair time-of-flight construction proves:

\[
\boxed{
\text{no local minisuperspace symplectic obstruction}
}
\]

once phase-space readouts are allowed.

Status: previous/current `PROVED_HERE`.

The present note proves that this result cannot simply be lifted to the field theory by replacing the homogeneous momentum `P` with `Pi_0 p` and leaving everything else unchanged.

Status: `PROVED_HERE` / `REFUTED` for the naive lift.

Therefore the true question is now field-theoretic and HDA-sensitive again, exactly where the project originally intended to end up.

---

## 13. Revised frontier

Three homogeneous-momentum branches now exist.

### M0 -- configuration-only

Status: `REFUTED` for finite-amplitude dust matching.

### M1 -- exact global zero-mode momentum dependence

Use `Pi_0 p` in the common readout.

- reduced homogeneous matching: `PROVED_HERE` possible;
- ultraviolet principal symbol: `PROVED_HERE` unchanged;
- naive local-HDA lift: `REFUTED`;
- full reference-leaf compensated closure: `OPEN`.

### M2 -- smooth IR pseudodifferential momentum dependence

Use `S_{ell,r}p`.

- reduced rank-two escape: `PROVED_HERE` kinematically;
- UV principal symbol: `PROVED_HERE` unchanged for `r>0`;
- nonzero-mode closure/rank/stability: `OPEN` and must be recomputed.

No second gravitational pair is required by either branch.

Status: `PROVED_HERE` as a statement of current necessity.

---

## 14. Next falsification target

The cleanest next calculation is **M1 with the full reference-leaf machinery** because it changes the fewest previously successful nonzero-mode results.

Take the exact zero-mode projector and compute, to first order in one inhomogeneous matter/source mode and first order in the homogeneous momentum-readout coupling,

\[
\boxed{
\mathcal O_{0\times k}[N,M]
}

for one constant lapse and one nonzero Fourier lapse.

Include all of:

1. variation of `Pi_0` through the metric volume form;
2. vertical `KQ` part of the reference-leaf extension;
3. full state-dependent descriptor pull-over;
4. inhomogeneous gravity contribution;
5. the explicit rank-one matter term isolated in Section 7.

Status: `OPEN`.

If the fixed geometric compensators do not cancel the rank-one lapse-average defect, then

\[
\boxed{
\text{exact zero-mode-only momentum escape is REFUTED in the strict one-HDA reference-leaf class.}
}
\]

If they do cancel, the homogeneous finite-amplitude Janus escape survives while leaving the ultraviolet/nonzero-mode principal structure almost untouched.

This is now a sharper field-theory test than further minisuperspace fitting.

---

## Claim-status summary

- `KNOWN_THEOREM`: the compact projector onto constants has a smooth finite-rank kernel and belongs to `Psi^-infinity`.
- `REFUTED`: a nontrivial finite-order local differential readout can act only on the exact homogeneous mode.
- `PROVED_HERE`: exact zero-mode momentum dependence is global/nonlocal but microlocally smoothing and does not alter the UV principal symbol.
- `PROVED_HERE`: a common momentum readout whose first derivative vanishes at the symmetric vacuum can preserve the previously proved linear `T_+-T_-` source tangent while becoming rank-two at finite cosmological momentum.
- `PROVED_HERE`: the explicit mixed homogeneous/inhomogeneous toy bracket contains finite-rank lapse-average terms that vanish in exact minisuperspace but are generically nonzero for inhomogeneous matter.
- `REFUTED`: naively inserting the global momentum readout with no extra descriptor/lift terms automatically preserves the local HDA.
- `OPEN`: cancellation of that defect by the fixed full reference-leaf/FP/descriptor extension.
- `KNOWN_THEOREM`: covariant infrared resolvents `(1-ell^2 Delta)^-r` are negative-order pseudodifferential operators.
- `PROVED_HERE`: smooth IR leakage can preserve the GR principal symbol while requiring a fresh low-frequency closure/stability analysis.
- `OPEN`: the mixed zero-mode/nonzero-mode scalar-algebra benchmark `O_{0 x k}` in the strict one-parent field theory.
