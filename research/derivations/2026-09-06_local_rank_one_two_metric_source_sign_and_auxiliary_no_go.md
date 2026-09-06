# Local rank-one two-metric repair: source-sign and auxiliary no-go

**Date:** 2026-09-06

## Scope

This pass tests the apparently promising local repair suggested by the TT rank-one target

\[
K_{TT}=\lambda\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad \lambda>0,
\]

with one propagating relative helicity-2 combination and a nonpropagating common combination.

The question is deliberately narrow:

> Can a local quadratic two-metric parent around a common flat background, with one diagonal linearized Diff and ordinary minimal source coupling, realize one massless spin-2 sourced by `T_+-T_-` while the complementary common direction is auxiliary and carries no independent canonical pair?

Assumptions are stated explicitly below. This is **not** a universal no-go for arbitrary Cartan/Plebanski/reference-field/nonlocal constructions.

---

## 1. Common/relative variables and diagonal Diff

Let

\[
h_{\pm\mu\nu}=C_{\mu\nu}\pm R_{\mu\nu},
\]

so that

\[
C=\frac{h_++h_-}{2},\qquad R=\frac{h_+-h_-}{2}.
\]

Around a common Minkowski background, one parent diagonal Diff acts on both metric readouts in the same way:

\[
\delta_\xi h_{+\mu\nu}=2\partial_{(\mu}\xi_{\nu)},\qquad
\delta_\xi h_{-\mu\nu}=2\partial_{(\mu}\xi_{\nu)}.
\]

Therefore

\[
\boxed{\delta_\xi C_{\mu\nu}=2\partial_{(\mu}\xi_{\nu)},\qquad
\delta_\xi R_{\mu\nu}=0.}
\]

Status: `PROVED_HERE`.

This is the key structural fact.  The relative tensor is a genuine tensor under the diagonal gauge symmetry, while the common tensor carries the inhomogeneous metric-gauge variation.

---

## 2. Minimal source coupling fixes sum versus difference

The ordinary linearized minimal matter coupling is

\[
S_{src}^{(1)}=\frac12\langle h_+,T_+\rangle+\frac12\langle h_-,T_-\rangle.
\]

In common/relative variables,

\[
\boxed{
S_{src}^{(1)}
=\frac12\langle C,T_++T_-\rangle
+\frac12\langle R,T_+-T_-\rangle .
}
\]

Define

\[
J_C:=\frac12(T_++T_-),\qquad J_R:=\frac12(T_+-T_-).
\]

Then

\[
S_{src}^{(1)}=\langle C,J_C\rangle+\langle R,J_R\rangle.
\]

Status: `PROVED_HERE`.

Thus the desired Janus difference source is attached to the diagonal-Diff invariant relative tensor `R`, while the gauge-carrying common metric direction `C` is attached to the sum source.

---

## 3. The algebraic common-auxiliary idea is incompatible with diagonal Diff

Consider a derivative-free quadratic common term

\[
S_{C,0}=\frac12\int C\,\mathcal M\,C
\]

with a local momentum-independent operator `M`.

Gauge invariance requires, in Fourier space,

\[
\mathcal M\bigl(k_{(\mu}\xi_{\nu)}\bigr)=0
\]

for every `k` and `xi` (equivalently the adjoint Noether condition).

But the set of symmetric gauge strains

\[
k_{(\mu}\xi_{\nu)}
\]

as `k,xi` vary spans the full symmetric-tensor space: every basis element `e_\mu\odot e_\nu` is itself of this form.

Hence a momentum-independent linear operator annihilating all such strains must vanish:

\[
\boxed{\mathcal M=0.}
\]

Therefore no nondegenerate algebraic Hessian can make `C` a fully auxiliary field while preserving the one diagonal Diff, unless extra transforming fields/spurions participate in the cancellation.

Status: `PROVED_HERE`.

Immediate consequence:

\[
\boxed{
\text{naive } -\frac{M_C^2}{2}C^2 + C\cdot J_C
\text{ is not a one-Diff completion.}
}
\]

This corrects the oversimplified TT toy model where `C` was treated as a gauge-inert algebraic auxiliary.

---

## 4. General constant sheet-space mixing still gives the massless field the sum source

A possible response is to let the propagating massless field be a constant mixture

\[
q=C+\beta R
\]

rather than pure `R`.

Because `R` is diagonal-Diff invariant,

\[
\delta_\xi q=\delta_\xi C=2\partial_{(\mu}\xi_{\nu)}.
\]

So `q` can carry the single massless Fierz-Pauli gauge symmetry.

However

\[
C=q-\beta R,
\]

and the source coupling becomes

\[
S_{src}^{(1)}
=\langle q,J_C\rangle
+\langle R,J_R-\beta J_C\rangle.
\]

Therefore the propagating gauge field `q` is **always** sourced by

\[
\boxed{J_C=\frac12(T_++T_-),}
\]

independently of the constant mixing parameter `beta`.

Status: `PROVED_HERE`.

Equivalent general form: for

\[
q=a h_+ + b h_-,\qquad s=h_+-h_-,\qquad a+b\neq0,
\]

one finds

\[
h_+=\frac{q+b s}{a+b},\qquad
h_-=\frac{q-a s}{a+b},
\]

so

\[
\boxed{
h_+T_+ + h_-T_-
=\frac{q}{a+b}(T_++T_-)
+\frac{s}{a+b}(bT_+-aT_-).
}
\]

Any constant local sheet-space combination that transforms inhomogeneously under the sole diagonal Diff therefore couples to the **sum** source.

This is a sharper obstruction than the TT-sign argument alone.

---

## 5. Why pure relative propagation does not solve the one-Diff problem locally

If the rank-one kinetic term is instead chosen directly on the relative field,

\[
S_{kin}\sim \frac12\langle R,\mathcal E R\rangle,
\]

with `E` the Fierz-Pauli/linearized-Einstein operator, then the desired difference source is obtained:

\[
S_{src,R}=\langle R,J_R\rangle.
\]

But the free Fierz-Pauli kinetic operator has its own gauge invariance

\[
\delta_\zeta R_{\mu\nu}=2\partial_{(\mu}\zeta_{\nu)}.
\]

This is **not** the parent diagonal Diff, because the latter leaves `R` invariant.

So the quadratic theory contains an accidental second massless-spin-2 gauge symmetry if `R` is treated as an independent local field.

Status of the linear statement: `PROVED_HERE`.

The nonlinear consequence is not promoted to a universal theorem here. Under the standard local Lorentz-invariant massless-spin-2 consistency assumptions, maintaining only the helicities `±2` requires the corresponding gauge redundancy to survive/deform; breaking it generically activates additional helicities/strong coupling. This is a `KNOWN_THEOREM`-level representation/consistent-deformation warning, but a complete classification including exotic second-class nonlinear degeneracies is not claimed here.

Therefore:

- preserving the accidental `R` gauge symmetry gives more than the intended single parent Diff;
- breaking it requires a new explicit nonlinear constraint mechanism and full Dirac count.

---

## 6. Two-derivative Lorentz-covariant common fixing reintroduces a common kinetic term

Could one keep `C` nondynamical using derivatives rather than an algebraic mass?

For a local Lorentz-covariant two-derivative quadratic symmetric-tensor operator with linearized Diff invariance, the physical TT symbol is proportional to the Lorentz scalar

\[
k^2=-\omega^2+|\mathbf k|^2
\]

(up to normalization; the standard representative is the linearized Einstein/Fierz-Pauli operator).

Hence a nonzero local Lorentz-covariant operator acting on `C_TT` contains both

\[
|\mathbf k|^2 C_{TT}^2
\]

and

\[
\omega^2 C_{TT}^2.
\]

So if it fixes the common TT by a second-order local covariant field equation, it also supplies a common TT velocity Hessian and therefore a common canonical pair.

If its TT coefficient is set to zero to avoid that pair, it cannot provide an elliptic spatial fixing of `C_TT` either.

Status: `PROVED_HERE` under the explicit assumptions `local + Lorentz/Poincare invariant + two derivatives + no extra reference field`.

Thus

\[
\boxed{
\text{purely elliptic common TT fixing is not a foliation-free Lorentz-covariant two-derivative mechanism.}
}
\]

---

## 7. A local-on-slice elliptic common sector does exist

If full refoliation covariance is temporarily relaxed to spatial Diff, the minimal local operator is available.

Let `G_3^{(1)}[C]` be the three-dimensional linearized Einstein tensor. Then

\[
S_C^{slice}
=\frac\alpha2\int dt\,d^3x\; C^{ij}G^{(1)}_{3\,ij}[C]
+\int dt\,d^3x\; C^{ij}J_{C\,ij}
\]

is invariant under linearized spatial diffeomorphisms

\[
\delta C_{ij}=2\partial_{(i}\xi_{j)}
\]

because

\[
\partial_iG_3^{(1)ij}=0.
\]

There is no `dot C` term.

On the TT block,

\[
G_3^{(1)}[C^{TT}]\propto-\Delta C^{TT},
\]

so, after a boundary prescription removes the harmonic kernel,

\[
\boxed{
C^{TT}\propto \Delta^{-1}J_C^{TT}.
}
\]

This gives exactly a **forced common TT with no homogeneous canonical pair** and generates the pseudodifferential `Delta^{-1}` only after solving a local constraint.

Status: `PROVED_HERE` as a spatial-TT benchmark.

This is important: the earlier inference

\[
\text{nonlocal reduced readout}\Rightarrow\text{nonlocal fundamental parent}
\]

is too strong. A local constrained parent can generate a nonlocal reduced readout after solving elliptic constraints.

But the benchmark is not yet a Born-Janus completion because its full scalar/vector/lapse sector and refoliation/HDA closure have not been constructed.

---

## 8. Source-sign theorem for the local rank-one repair

Combining Sections 1--6 gives the main result of this pass.

### Assumptions

A1. Common flat background.

A2. Two local symmetric metric perturbations `h_+`, `h_-`.

A3. One diagonal linearized Diff acting identically on both metrics.

A4. Ordinary minimal linear source coupling `h_+T_+ + h_-T_-` with independent sources.

A5. One local Lorentz-covariant massless spin-2 kinetic direction obtained by a momentum-independent sheet-space mixing.

A6. The complementary direction is to be eliminated without an independent propagating spin-2 pair by an algebraic or ordinary local two-derivative mechanism, with no extra reference field/gauge structure.

### Conclusion

Under A1--A6, the single gauge-carrying massless spin-2 direction couples to the **sum** `T_++T_-`, not to the Janus difference `T_+-T_-`.

Choosing the pure relative direction to recover the difference source introduces an independent Fierz-Pauli gauge symmetry at quadratic order, while a nondegenerate algebraic common auxiliary is forbidden by the diagonal Diff and a Lorentz-covariant two-derivative common fixing reintroduces a common kinetic TT pair.

Therefore:

\[
\boxed{
\texttt{REFUTED: simple local constant-mixing rank-one two-metric repair under A1--A6.}
}
\]

This does **not** refute the one-parent architecture. It shows why the one-parent map must distinguish gauge and physical directions nontrivially.

---

## 9. Connection to the earlier gauge-grading theorem

The desired linear readout behavior is

\[
\delta g_- = +\delta g_+
\]

on pure diagonal gauge directions, but

\[
\delta g_- = -\delta g_+
\]

on the physical TT tangent.

No constant sheet-space matrix can do both.

The required linear operator is schematically

\[
\Gamma_1=+1\quad\text{on gauge},\qquad
\Gamma_1=-1\quad\text{on physical TT}.
\]

A projector realization has the form

\[
\Gamma_1=2P_{gauge}-I
\]

or its reduced equivalent.

The previous regular finite-jet same-slice theorem already shows that a regular local finite-jet realization cannot have the required zero-momentum behavior. The present source-sign calculation adds a complementary statement:

\[
\boxed{
\text{constant local gauge-carrying mixing}\Rightarrow\text{sum source}.}
\]

To obtain the difference source with one Diff, the readout must therefore be operator-valued/polarization-dependent, involving at least one of:

- inverse spatial operators / pseudodifferential projection;
- history or boundary data;
- reference/clock/soldering structure;
- first-order connection variables whose constraints generate the needed reduced projector.

---

## 10. Minimal route still open

The most economical local escape left by this pass is not the naive algebraic common mode. It is:

\[
\boxed{
\text{local constrained parent}
\;\longrightarrow\;
\text{elliptic/Dirac reduction}
\;\longrightarrow\;
\text{nonlocal operator-valued two-readout map}.
}
\]

A spatial Einstein-operator common constraint shows that this mechanism is possible in principle on a slice.

The decisive P0 question becomes:

> Can a first-order Cartan/Holst or ADM parent with one genuine Diff/HDA generate the required elliptic projector and rank-one physical TT response after constraint reduction, without an extra propagating spin-2 and while preserving exact own-sheet matter minimality?

A clean failure of the scalar/Hamiltonian bracket for this class would be a stronger no-go than the previous constant-mixing TT argument.

---

## Claim-status summary

- `PROVED_HERE`: diagonal Diff acts on `C` and leaves `R` tensorial/invariant at the common background.
- `PROVED_HERE`: minimal source coupling gives common=sum and relative=difference.
- `PROVED_HERE`: a momentum-independent algebraic common Hessian preserving diagonal Diff vanishes; no invertible algebraic common auxiliary in the two-metric-only class.
- `PROVED_HERE`: any constant gauge-carrying massless field `q=C+beta R` is sourced by the sum.
- `PROVED_HERE`: pure relative Fierz-Pauli propagation carries an accidental gauge symmetry distinct from diagonal Diff at quadratic order.
- `PROVED_HERE` under stated assumptions: nonzero Lorentz-covariant two-derivative common TT fixing also gives a common TT kinetic term.
- `PROVED_HERE`: a spatial-Diff elliptic common benchmark `C G_3 C` yields `C_TT~Delta^{-1}J_C^TT` with no common canonical pair after boundary fixing.
- `REFUTED`: simple local constant-mixing rank-one two-metric repair under A1--A6.
- `OPEN`: full one-HDA/Cartan-Holist constrained realization of the elliptic reduced projector.
