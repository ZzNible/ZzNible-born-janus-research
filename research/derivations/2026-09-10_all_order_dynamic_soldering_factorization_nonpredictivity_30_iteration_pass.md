# All-order dynamic soldering factorization: exact kinematics, no nonlinear selector — 30 iterations

**Date:** 2026-09-10

## Executive result

The project has repeatedly used inverse-soldering and exponential midpoint variables,

\[
g_-=s^Tg_+^{-1}s,
\qquad
g_\pm=s^{1/2}e^{\pm X}s^{1/2},
\]

while carefully refusing to treat the existence of `s` as a dynamical law.  This pass proves the strongest version of that caution.

On the cone of positive-definite spatial metrics, **every pair** `(g_+,g_-)` admits a unique positive symmetric geometric-mean soldering

\[
\boxed{
s=g_+\# g_-
:=g_+^{1/2}
\left(g_+^{-1/2}g_-g_+^{-1/2}\right)^{1/2}
g_+^{1/2}
}
\]

satisfying

\[
\boxed{g_-=s\,g_+^{-1}s.}
\]

With

\[
\boxed{A:=s^{-1/2}g_+s^{-1/2}>0,
\qquad X:=\log A,}
\]

one has exactly

\[
\boxed{
g_+=s^{1/2}e^Xs^{1/2},
\qquad
g_-=s^{1/2}e^{-X}s^{1/2}.}
\]

Conversely every positive `s` and symmetric self-adjoint logarithmic variable `X` define such a pair.  Thus `(g_+,g_-) <-> (s,X)` is an exact change of variables on the positive cone, not an equation of motion.

If the deck exchanges the two metrics, then the geometric mean is even and the logarithmic variable odd:

\[
\boxed{s\circ j=s,
\qquad X\circ j=-X.}
\]

For a deck-symmetric one-parameter branch this gives

\[
s(\epsilon)=s_0+\epsilon^2s_2/2!+\epsilon^4s_4/4!+\cdots,
\]

\[
X(\epsilon)=\epsilon X_1+\epsilon^3X_3/3!+\epsilon^5X_5/5!+\cdots.
\]

The decisive all-order result is a **triangular nonpredictivity theorem**: at every even order `2n`, the new midpoint coefficient `s_{2n}` enters the even/common metric jet with nonzero linear coefficient; at every odd order `2n+1`, the new logarithmic coefficient `X_{2n+1}` enters the odd/relative metric jet with nonzero linear coefficient.  Lower jets do not determine them.

Therefore

\[
\boxed{
\texttt{REFUTED: inverse-soldering + deck + positivity determine the nonlinear Born--Janus readout order by order.}
}
\]

This is an **all-order no-go for predictivity from kinematics alone**.  It does not refute the one-parent architecture.  Instead it proves that an additional dynamical/geometric selection law is mathematically unavoidable.

That selector may be supplied by HDA consistency, hard Møller boundary conditions, source response, or a nontrivial connection on the enlarged readout bundle — but not by the inverse-soldering identity itself.

---

# Iteration 1 — Positive metric cone

Work pointwise on the cone

\[
\mathrm{Sym}^+(n)
\]

of real positive-definite symmetric matrices, with `n=3` for the spatial Cauchy metric.

**Status:** setup.

---

# Iteration 2 — Define the geometric mean

For `g_+,g_->0`, define

\[
\boxed{
s=g_+^{1/2}(g_+^{-1/2}g_-g_+^{-1/2})^{1/2}g_+^{1/2}.}
\]

**Status:** `KNOWN_THEOREM` / standard geometric mean of positive matrices.

---

# Iteration 3 — Verify inverse-soldering exactly

Let

\[
Y=(g_+^{-1/2}g_-g_+^{-1/2})^{1/2}.
\]

Then `s=g_+^{1/2}Yg_+^{1/2}` and

\[
\begin{aligned}
s g_+^{-1}s
&=g_+^{1/2}Yg_+^{1/2}g_+^{-1}g_+^{1/2}Yg_+^{1/2}\\
&=g_+^{1/2}Y^2g_+^{1/2}\\
&=g_-.
\end{aligned}
\]

Hence

\[
\boxed{g_-=s g_+^{-1}s.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 4 — Uniqueness of positive symmetric solution

The matrix equation

\[
s g_+^{-1}s=g_-
\]

with `s>0` has the unique solution above.

**Status:** `KNOWN_THEOREM` / uniqueness of the positive matrix geometric mean.

Thus dynamic soldering exists uniquely **given the pair of metrics**.

---

# Iteration 5 — Why uniqueness of `s` does not mean prediction of `g_-`

The uniqueness statement runs from

\[
(g_+,g_-)\mapsto s,
\]

not from `g_+` alone to `g_-`.

For every admissible `g_-` there is a corresponding unique `s`.

Therefore the existence/uniqueness of `s` is not a law selecting the second readout.

**Status:** `PROVED_HERE`.

---

# Iteration 6 — Define symmetric logarithmic coordinate

Set

\[
\boxed{A=s^{-1/2}g_+s^{-1/2}.}
\]

Since `A>0`, its principal logarithm is real symmetric:

\[
\boxed{X=\log A.}
\]

**Status:** `KNOWN_THEOREM` on the positive cone.

---

# Iteration 7 — Recover `g_+`

By construction,

\[
A=e^X,
\]
so

\[
\boxed{g_+=s^{1/2}e^Xs^{1/2}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 8 — Recover `g_-`

Using inverse-soldering,

\[
g_-=s g_+^{-1}s.
\]

But

\[
g_+^{-1}=s^{-1/2}e^{-X}s^{-1/2},
\]

thus

\[
\boxed{g_-=s^{1/2}e^{-X}s^{1/2}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 9 — Converse

Conversely, choose any `s>0` and any real symmetric `X`.  Define

\[
g_\pm=s^{1/2}e^{\pm X}s^{1/2}.
\]

Both metrics are positive and obey inverse-soldering.

**Status:** `PROVED_HERE`.

Thus `(s,X)` parametrizes the entire positive pair space locally/globally on the cone.

---

# Iteration 10 — Exact change-of-variables theorem

On the positive cone,

\[
\boxed{
(g_+,g_-)
\longleftrightarrow
(s,X)
}
\]

is one-to-one with `s` the geometric mean and `X` the principal relative logarithm.

**Status:** `PROVED_HERE` from the standard matrix-mean/log theorems.

This is pure kinematics.

---

# Iteration 11 — Deck exchange

Let the deck exchange the two physical metrics:

\[
j:(g_+,g_-)\mapsto(g_-,g_+).
\]

The geometric mean is symmetric in its two arguments:

\[
g_+\# g_-=g_-\# g_+.
\]

Status: `KNOWN_THEOREM`.

Hence

\[
\boxed{s\circ j=s.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 12 — Deck action on `X`

Under exchange,

\[
s^{-1/2}g_-s^{-1/2}=e^{-X}.
\]

Therefore the principal logarithm gives

\[
\boxed{X\circ j=-X.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 13 — Even/odd Taylor expansions

For a deck-symmetric branch `j z(epsilon)=z(-epsilon)`, exact parity implies

\[
\boxed{s(-\epsilon)=s(\epsilon),}
\]

\[
\boxed{X(-\epsilon)=-X(\epsilon).}
\]

Therefore

\[
\boxed{
s=s_0+\sum_{n\ge1}\frac{\epsilon^{2n}}{(2n)!}s_{2n},
}
\]

\[
\boxed{
X=\sum_{n\ge0}\frac{\epsilon^{2n+1}}{(2n+1)!}X_{2n+1}.
}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 14 — Common/relative metric variables

Define

\[
C=\frac12(g_++g_-),
\qquad
R=\frac12(g_+-g_-).
\]

Then deck parity gives

\[
C(-\epsilon)=C(\epsilon),
\qquad
R(-\epsilon)=-R(\epsilon).
\]

**Status:** `PROVED_HERE`.

---

# Iteration 15 — Linear dependence of metric on a new even midpoint coefficient

Hold all lower coefficients fixed and vary only the new even coefficient `s_{2n}` by `delta s_{2n}`.

At order `epsilon^{2n}`, the variation of

\[
g_\pm=s^{1/2}e^{\pm X}s^{1/2}
\]

contains the Fréchet derivative of the square root at `s_0`, acting on `delta s_{2n}`, on the left and right of the zeroth-order exponential `I`.

At the common normalized point `s_0=I`, this reduces to

\[
\boxed{\delta g_{\pm,2n}=\delta s_{2n}+\text{terms fixed by lower jets}.}
\]

**Status:** `PROVED_HERE` at the normalized reference point; invertibility of the square-root derivative gives the same triangular statement at arbitrary positive `s_0`.

---

# Iteration 16 — New even coefficient enters common sector

Because `s_{2n}` has the same sign in both metrics,

\[
\boxed{\delta C_{2n}\propto\delta s_{2n},}
\]

while it cancels from the new odd/relative coefficient at that leading slot.

**Status:** `PROVED_HERE`.

Thus lower data cannot determine `s_{2n}` from parity/factorization alone.

---

# Iteration 17 — Linear dependence on a new odd logarithmic coefficient

Hold all lower jets fixed and vary only `X_{2n+1}`.

At order `epsilon^{2n+1}`, `e^{\pm X}` depends linearly on this new highest coefficient with signs `+/-` respectively.

At the normalized reference point,

\[
\boxed{\delta g_{\pm,2n+1}=\pm\delta X_{2n+1}+\text{lower-jet composites}.}
\]

**Status:** `PROVED_HERE`.

---

# Iteration 18 — New odd coefficient enters relative sector

Therefore

\[
\boxed{\delta R_{2n+1}\propto\delta X_{2n+1},}
\]

with nonzero linear coefficient.

**Status:** `PROVED_HERE`.

Again lower jets do not determine it.

---

# Iteration 19 — Triangular all-order structure

The map from Taylor coefficients

\[
\{s_2,s_4,\ldots;X_1,X_3,\ldots\}
\]

to metric jets

\[
\{C_2,C_4,\ldots;R_1,R_3,\ldots\}
\]

is triangular with invertible diagonal Fréchet maps on the positive reference point.

**Status:** `PROVED_HERE` locally/formally.

Hence every new parity-allowed `(s_{2n},X_{2n+1})` coefficient represents genuinely new reconstruction data until another condition selects it.

---

# Iteration 20 — Quadratic result recovered

At the normalized point,

\[
g_+=I+\epsilon H+\frac{\epsilon^2}{2}B+\cdots,
\qquad
s=I+\frac{\epsilon^2}{2}S+\cdots.
\]

The exact factorization yields

\[
\boxed{B=H^2+S,}
\]

recovering the previous second-order underdetermination.

**Status:** previous/current `PROVED_HERE`.

---

# Iteration 21 — Cubic result recovered

At cubic order the new odd coordinate `X_3` enters independently.  In the symmetric exponential convention,

\[
\boxed{C=H^3+X_3+\frac32(SH+HS).}
\]

**Status:** previous/current `PROVED_HERE`.

Thus inverse-soldering does not fix the cubic metric jet either.

---

# Iteration 22 — Higher orders cannot suddenly become predictive

By the triangular theorem, at every higher even order there is a new free midpoint coefficient and at every higher odd order a new free logarithmic coefficient.

Therefore no finite accumulation of the lower inverse-soldering identities can remove the new highest-order freedom.

**Status:** `PROVED_HERE`.

---

# Iteration 23 — Strong predictivity no-go

\[
\boxed{
\texttt{REFUTED: positivity + exact inverse-soldering + exact deck exchange are a complete nonlinear Born--Janus dynamics/selector.}
}
\]

They are an exact parametrization of arbitrary positive metric pairs.

**Status:** `REFUTED`.

---

# Iteration 24 — This does not add new DOF by itself

The coefficients `s_{2n},X_{2n+1}` need not be independent canonical variables.  They can be functionals reconstructed from the same parent state.

**Status:** `PROVED_HERE`.

Underdetermination of a reconstruction law is not the same as a second graviton.

---

# Iteration 25 — What HDA can do

The recent `O_3` work shows that parent HDA can constrain the non-ultralocal spatial dependence of `X_3/B_3` through lapse commutators and cocycle/curl conditions.

**Status:** previous `PROVED_HERE`.

Thus HDA supplies part of the missing selector, but not all multiplication-type coefficients.

---

# Iteration 26 — What hard Møller data can do

The hard residual-intertwining calculation gives a fixed-boundary on-shell cubic coefficient

\[
J_3=-6GB(h,GB(h,h)).
\]

Status: previous `PROVED_HERE` on the hard scattering patch.

Therefore hard boundary data can remove otherwise invisible cubic freedom on the hard solution stratum.

---

# Iteration 27 — What the enlarged Born/readout connection must do

A predictive all-order completion must provide a law determining each new `s_{2n}` and `X_{2n+1}` as functionals of the one parent state and allowed boundary/source-target data.

**Status:** `PROVED_HERE` necessity.

A universal metric-only ultralocal connection cannot do so, by the previous no-go.

---

# Iteration 28 — Exact geometric mean is still useful

Although nonpredictive, the `(s,X)` factorization has three important uses:

- it makes deck parity exact;
- it separates even/common from odd/relative reconstruction coordinates;
- it guarantees positivity/signature on the positive spatial metric cone while the exponential chart remains regular.

**Status:** `PROVED_HERE`.

Thus dynamic soldering remains a useful **kinematic language**, not a dynamical principle.

---

# Iteration 29 — Lorentzian caution

The global positive-matrix theorem applies directly to spatial positive metrics.  A Lorentzian spacetime analogue using matrix square roots/logarithms can encounter branch and causal-signature obstructions.

**Status:** `KNOWN_THEOREM` / scope caution.

Therefore the all-order bijection is claimed here for the positive Cauchy spatial metric sector, not arbitrary global Lorentzian pairs.

---

# Iteration 30 — Updated selector architecture

The nonlinear completion problem now has the exact decomposition

\[
\boxed{
\text{kinematics: }(g_+,g_-)\leftrightarrow(s,X)
}
\]

plus

\[
\boxed{
\text{dynamics/selection: restricted MC/HDA + source/boundary/Moller + additional readout geometry.}
}
\]

This separation should be maintained rigorously in all future notes.

**Status:** `PROVED_HERE` as synthesis.

---

## Status ledger

### `PROVED_HERE`

- Every positive spatial metric pair admits the exact unique geometric-mean inverse-soldering factorization.
- The exponential `(s,X)` representation is an exact one-to-one change of variables on the positive cone.
- Deck exchange makes `s` even and `X` odd exactly.
- The coefficient map is triangular: every even order introduces a new midpoint coefficient and every odd order a new relative logarithmic coefficient with nonzero linear effect on the corresponding metric jet.
- Dynamic soldering/exponential variables therefore do not select nonlinear readout jets by themselves.

### `KNOWN_THEOREM`

- Positive matrix geometric mean and uniqueness.
- Principal matrix logarithm on the positive cone.
- Smooth Fréchet derivatives of matrix square root/exponential/logarithm on the positive cone.

### `REFUTED`

- Exact inverse-soldering + positivity + deck exchange uniquely determine the all-order nonlinear readout.
- Dynamic soldering is by itself a nonlinear field equation/selection principle.

### `CONJECTURE`

- Restricted Maurer--Cartan/HDA plus hard/source/boundary data and an enlarged readout connection jointly select all remaining even/odd coefficients without new canonical pairs.

### `OPEN`

- Exact selector law for the infinite jet tower.
- Lorentzian/global branch structure.
- Convergence of the resulting formal reconstruction series.
