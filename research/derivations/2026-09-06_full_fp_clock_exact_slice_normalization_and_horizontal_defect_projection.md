# Full FP clock: exact slice normalization and horizontal HDA defect projection

**Date:** 2026-09-06

## Purpose

The previous pass found a mixed matter defect when the York clock was frozen to its vacuum form and showed that the first matter-dressed correction cancels that defect in a fixed-coefficient benchmark.

This pass sharpens that result in three ways:

1. it corrects the perturbative bookkeeping: matter-amplitude degree is useful to identify monomials but is not a filtration preserved by the Poisson bracket;
2. it replaces the order-by-order corrected clock by an exact gauge-slice Faddeev-Popov coordinate built from the full coupled FP operator;
3. it isolates the only genuinely dangerous closure defect: the component tangent to the gauge slice after all vertical/constraint-proportional pieces are projected out.

The first mixed `(+ matter bilinear) x (- matter bilinear)` obstruction of the time-symmetric configuration-readout benchmark has zero horizontal projection after the full FP clock is used.

---

## 1. Correction: amplitude degree is not a Poisson-order filtration

Suppose a canonical scalar field and its momentum are both scaled as

\[
(\phi,\pi_\phi)\mapsto \lambda(\phi,\pi_\phi).
\]

A quadratic Hamiltonian is `O(lambda^2)`, but the Poisson bracket of two quadratic functionals is again quadratic:

\[
\{O(\lambda^2),O(\lambda^2)\}=O(\lambda^2),
\]

because each functional derivative removes one power of the canonical variables.

Therefore statements such as “quartic in matter amplitudes” correctly describe the explicit monomial `(+ bilinear) x (- bilinear)` when the bracket acts only through gravitational variables, but they must **not** be treated as a universal perturbative order under arbitrary same-sector matter brackets.

Status: `PROVED_HERE`.

The explicit mixed kernel derived in the previous pass remains correct.  What is corrected is only the interpretation of amplitude degree as a globally preserved expansion order.

For mixed-sector diagnostics it is safer to use a **matter-bilinear bidegree** `(r,s)`, where `r` counts explicit plus-sector bilinears and `s` minus-sector bilinears, while checking separately whether a Poisson contraction acts in the plus matter sector, minus matter sector, or only in the gravitational parent variables.

---

## 2. Exact full Faddeev-Popov gauge coordinate

Let `C_A` denote the four candidate parent gauge generators (`A=0,i`) and choose four gauge-fixing functionals

\[
\chi^\alpha[z],
\qquad \alpha=0,i,
\]

that depend only on the parent gravitational canonical variables `z`, not directly on the matter variables.

Define the full coupled Faddeev-Popov operator

\[
\boxed{
\mathcal M^\alpha{}_A
:=\{\chi^\alpha,C_A\}.
}
\]

No first-class assumption is required for the following algebraic lemma.  Assume only that `M` is invertible on a local gauge patch with declared boundary conditions.

Define

\[
\boxed{
Y^A
:=(\mathcal M^{-1})^A{}_{\alpha}\,\chi^\alpha.
}
\]

Let the gauge slice be

\[
\mathcal S:\quad \chi^\alpha=0.
\]

Then immediately

\[
\boxed{Y^A|_{\mathcal S}=0.}
\]

Status: `PROVED_HERE`.

---

## 3. Exact normalization on the gauge slice

For a descriptor `epsilon^A`, write

\[
C[\epsilon]=C_A[\epsilon^A].
\]

Then

\[
\{Y^A,C[\epsilon]\}
=
(\mathcal M^{-1})^A{}_{\alpha}
\{\chi^\alpha,C[\epsilon]\}
+
\{(\mathcal M^{-1})^A{}_{\alpha},C[\epsilon]\}\chi^\alpha.
\]

On the gauge slice the second term vanishes.  The first is

\[
(\mathcal M^{-1})^A{}_{\alpha}
\mathcal M^\alpha{}_B\epsilon^B.
\]

Hence

\[
\boxed{
\{Y^A,C[\epsilon]\}|_{\mathcal S}=\epsilon^A.
}
\]

Status: `PROVED_HERE`.

This is exact on the slice and automatically includes all matter dependence present in the full coupled FP operator.

The scalar component

\[
\boxed{T:=Y^0}
\]

is therefore an exactly normalized normal gauge coordinate on the slice:

\[
\boxed{
\{T,C[N]\}|_{\mathcal S}=N
}
\]

for a pure parent lapse deformation, modulo the declared matrix convention for separating scalar/vector descriptors.

---

## 4. Direct matter derivative of the full clock vanishes on the slice

Because the gauge functions `chi` are assumed matter-independent,

\[
D_\psi\chi=0.
\]

Differentiate

\[
Y=\mathcal M^{-1}\chi
\]

with respect to either matter sector:

\[
D_\psi Y
=(D_\psi\mathcal M^{-1})\chi
+\mathcal M^{-1}D_\psi\chi.
\]

On `S`, both terms vanish.  Therefore

\[
\boxed{
D_{\psi_+}Y|_{\mathcal S}=0,
\qquad
D_{\psi_-}Y|_{\mathcal S}=0.
}
\]

In particular

\[
\boxed{
D_{\psi_\pm}T|_{\mathcal S}=0.
}
\]

Status: `PROVED_HERE`.

This is stronger than merely saying that the matter dependence is “vertical”.  The source-dressed FP correction changes the **normal derivative** of the gauge coordinate, but neither its value nor its direct matter differential on the gauge slice.

This substantially weakens the own-sheet-minimality concern for this specific construction.

---

## 5. Neumann expansion and recovery of the previous correction

Write

\[
\mathcal M=\mathcal M_0+\delta\mathcal M,
\]

where `M_0` is the vacuum gravitational FP operator.  Then

\[
\mathcal M^{-1}
=\mathcal M_0^{-1}
-\mathcal M_0^{-1}(\delta\mathcal M)\mathcal M_0^{-1}
+\cdots.
\]

Thus

\[
T=T_0+T_m+\cdots
\]

with

\[
\boxed{
T_0=\mathcal M_0^{-1}\chi_0,
\qquad
T_m=-\mathcal M_0^{-1}(\delta\mathcal M)T_0.
}
\]

Hence

\[
\boxed{T_m|_{\mathcal S}=0.}
\]

Moreover, on the slice,

\[
\{T_m,G[N]\}
=-\mathcal M_0^{-1}(\delta\mathcal M)N,
\]

while

\[
\{T_0,M_m[N]\}
=\mathcal M_0^{-1}
\{\chi_0,M_m[N]\}
=\mathcal M_0^{-1}(\delta\mathcal M)N.
\]

Therefore

\[
\boxed{
\{T_m,G[N]\}
=-\{T_0,M_m[N]\}
}
\]

on the gauge slice.

Status: `PROVED_HERE`.

So the cancellation found in the previous pass is not an ad hoc correction.  It is exactly the first term in the expansion of the full FP-normalized gauge coordinate.

---

## 6. Exact scalar HDA descriptor repair on the full coupled slice

Let

\[
D^{ij}:=q_-^{ij}-q_+^{ij}.
\]

Take the relative-normal descriptor map

\[
\boxed{
\Phi_z(N,V)
=
\left(
\eta N,
V^i+N D^{ij}\partial_jT
\right),
\qquad \eta=\pm1.
}
\]

On the gauge slice,

\[
T=0,
\qquad
\partial_iT=0,
\]

so its instantaneous value is simply

\[
\Phi_z(N,V)|_{\mathcal S}=(\eta N,V).
\]

For two pure-normal descriptors define

\[
w_j:=N\partial_jM-M\partial_jN.
\]

The intrinsic minus HDA gives

\[
q_-^{ij}w_j
\]

because `eta^2=1`.

The state derivative of the shift correction under the **full coupled scalar anchor** gives

\[
X_N\left(MD^{ij}\partial_jT\right)|_{\mathcal S}
=M D^{ij}\partial_j(X_NT),
\]

since all terms proportional to `partial T` vanish on `S`.  Exact FP normalization gives

\[
X_NT=N.
\]

Therefore

\[
X_Ns_M^i-X_Ms_N^i
=M D^{ij}\partial_jN
-ND^{ij}\partial_jM
=-D^{ij}w_j.
\]

Thus

\[
\boxed{
q_-^{ij}w_j-D^{ij}w_j
=q_+^{ij}w_j.
}
\]

Status: `PROVED_HERE`.

This is now an **exact gauge-slice descriptor statement with the full matter-dressed anchor**, not merely a vacuum or first-source-order result.

The scalar-shift and shift-shift parts transform covariantly on the slice provided `T` is a spatial scalar and `D^{ij}` a spatial tensor, as assumed.

### Scope

This proves the descriptor/Lie-algebroid structure-function repair on the gauge slice.  It does not by itself prove that the candidate scalar generators are first-class.  A genuine scalar constraint can still possess a horizontal closure defect.

---

## 7. Horizontal projection of a constraint-algebra defect

This gives the correct next diagnostic.

Let a candidate constraint algebra have defect

\[
\mathcal R[u,v]
:=\{C[u],C[v]\}-C[[u,v]_{target}].
\]

On the constraint surface, define the descriptor

\[
\boxed{
\lambda^A[\mathcal R]
:=(\mathcal M^{-1})^A{}_{\alpha}
\{\chi^\alpha,\mathcal R\}.
}
\]

Define

\[
\boxed{
\mathcal R_H
:=\mathcal R-C[\lambda(\mathcal R)].
}
\]

Then

\[
\{\chi^\alpha,C[\lambda]\}
=\mathcal M^\alpha{}_A\lambda^A
+C_A\{\chi^\alpha,\lambda^A\}.
\]

On the constraint surface the second term vanishes, so

\[
\boxed{
\{\chi^\alpha,\mathcal R_H\}\approx0.
}
\]

Status: `PROVED_HERE`.

Therefore every algebra defect splits locally into:

\[
\boxed{
\text{vertical / constraint-proportional part}
+
\text{horizontal part }\mathcal R_H.
}
\]

A change of state-dependent gauge descriptor/FP connection can absorb the vertical part.  It cannot eliminate a genuinely nonzero horizontal part without changing the physical reduced dynamics/readout.

Thus

\[
\boxed{
\mathcal R_H
}
\]

is the correct falsification observable for the surviving one-HDA completion.

---

## 8. Revisit the previous mixed `Theta_+ D_-` defect

The vacuum-frozen clock produced the explicit mixed term

\[
\mathcal X_{+-}
\sim
\Theta_+\,\mathcal D_-.
\]

The first FP correction `T_m^+` gives a constraint correction whose gravitational bracket with `G` is exactly `-X_+-` in the fixed-coefficient benchmark.

The exact construction above explains this geometrically: `X_+-` was the vertical error obtained by using `M_0^{-1}` instead of the full `M^{-1}` in the normal gauge coordinate.

Hence for that isolated defect

\[
\boxed{
(\mathcal X_{+-})_H=0.
}
\]

Status: `PROVED_HERE` under the assumptions of the previous explicit benchmark.

---

## 9. First complete mixed-bilinear test on the time-symmetric configuration-readout slice

Now impose the restricted but nontrivial benchmark:

- `p=0` / time-symmetric gravitational slice;
- `q_+[z]` and `q_-[z]` are matter-independent and configuration-only **on the gauge slice**;
- plus matter defines the parent frame, so its instantaneous descriptor has no state-dependent shift;
- the two matter canonical sectors are independent;
- there is no direct fundamental cross-matter action;
- the only parent-momentum dependence in the mixed matter bracket at this order comes from the normal gauge-coordinate pull-over.

At matter-bilinear bidegree `(1,1)`:

1. the fixed-slice bracket of the two zero-shift matter Hamiltonians vanishes through the parent bracket because both are configuration-only in the parent gravitational variables on this witness;
2. their matter-sector brackets vanish mutually because the canonical sectors are independent;
3. the vacuum-clock mixed term is exactly `X_+-`;
4. the full FP clock adds exactly the vertical correction `-X_+-`;
5. direct matter Poisson brackets with the FP correction vanish on `S` because `D_{psi}T_m|_S=0` and the correction itself is proportional to the vanishing gauge coordinate;
6. gravitational brackets involving one additional matter-dressed FP coefficient carry an additional same-sector stress factor and lie beyond bidegree `(1,1)`.

Therefore

\[
\boxed{
\mathcal R_H^{(1,1)}=0
}
\]

for this time-symmetric configuration-readout benchmark.

Status: `PROVED_HERE` under the six hypotheses above.

This is the first genuine **mixed independent-matter backreaction PASS** of the one-HDA elliptic route beyond the linear source level.

It is not a proof of full nonlinear closure.

---

## 10. Canonical scalar check of the matter FP correction

For one canonical scalar on a spatial metric `q`,

\[
H_\phi[N]
=\int d^3x\,N
\left[
\frac{\pi_\phi^2}{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi
+\sqrt q\,V(\phi)
\right].
\]

Define

\[
\Theta_\phi
:=q_{ab}\frac{\delta H_\phi[1]}{\delta q_{ab}}.
\]

A conformal variation gives

\[
\boxed{
\Theta_\phi
=-\frac{3}{4}\frac{\pi_\phi^2}{\sqrt q}
+\frac14\sqrt q\,q^{ij}\partial_i\phi\partial_j\phi
+\frac32\sqrt q\,V(\phi).
}
\]

At vanishing gravitational momentum and with the convention

\[
\{q_{ij}(x),p^{kl}(y)\}
=\delta_{(i}^k\delta_{j)}^l\delta(x,y),
\]

one has

\[
\boxed{
\{p,H_\phi[N]\}
=-N\Theta_\phi,
}
\]

where `p=q_ij p^{ij}`.

Status: `PROVED_HERE`.

Thus a CMC/York scalar FP block genuinely acquires a local matter-stress contribution.  Source dressing of the lapse/normal gauge connection is not optional once matter backreacts.

For the minus sector in the Born-Janus completion the precise parent coefficient must still be derived with the full readout chain rule; the formula above is the own-metric canonical scalar benchmark, not a claim about the final Janus coefficient.

---

## 11. What remains genuinely dangerous

The mixed `(1,1)` witness no longer provides a no-go.  The next possible physical obstruction must come from at least one of:

- nonzero gravitational momentum / genuinely phase-space-dependent physical metric readouts;
- the next mixed bidegrees such as `(2,1)` or `(1,2)`;
- state dependence of the spatial harmonic block and its curvature;
- nonlinear dependence of `D^{ij}` and the relative lapse `a[z]`;
- scalar-vector mixing away from the normalized gauge slice;
- a horizontal component of the full scalar-scalar algebra defect that survives the FP projection.

The computational target should therefore be

\[
\boxed{
\mathcal R_H
=
\mathcal R-C[\mathcal M^{-1}\{\chi,\mathcal R\}]
}
\]

rather than the raw bracket defect `R`.

This avoids mistaking correctable gauge-connection curvature/normalization terms for physical failures.

---

## Updated verdict

The previous result

\[
\boxed{
\texttt{vacuum-frozen York connection: REFUTED at finite mixed backreaction}
}
\]

stands.

But the stronger candidate now has a nontrivial additional PASS:

\[
\boxed{
\texttt{full coupled FP-normalized clock: PASS for the mixed (1,1) horizontal defect on the time-symmetric configuration-readout benchmark.}
}
\]

The scalar/Hamiltonian completion remains `CONJECTURE` until a non-time-symmetric and higher-bidegree horizontal-defect calculation closes.

---

## Claim-status summary

- `PROVED_HERE`: matter-amplitude degree is not generally preserved by same-sector Poisson brackets; prior “quartic” language is monomial degree, not a universal perturbative filtration.
- `PROVED_HERE`: for matter-independent gauge functions and invertible full FP matrix, `Y=M^{-1}chi` vanishes on the gauge slice and satisfies `{Y,C[epsilon]}=epsilon` exactly there.
- `PROVED_HERE`: `D_{psi_±}Y=0` on the gauge slice despite matter dependence of the full FP matrix.
- `PROVED_HERE`: the first perturbative source dressing `T_m=-M0^{-1}(delta M)T0` reproduces the previously derived clock-correction equation.
- `PROVED_HERE`: using the full coupled FP-normalized clock makes the scalar descriptor HDA structure-function repair exact on the normalized gauge slice.
- `PROVED_HERE`: any candidate closure defect admits a local vertical/horizontal split using the invertible FP matrix; the horizontal residual is annihilated by the gauge-fixing differential on the constraint surface.
- `PROVED_HERE`: the previously found `Theta_+ D_-` mixed defect has zero horizontal projection after the full FP correction in the fixed-coefficient benchmark.
- `PROVED_HERE`: the full mixed matter-bilinear `(1,1)` horizontal defect vanishes on the stated time-symmetric configuration-readout benchmark.
- `PROVED_HERE`: canonical scalar matter contributes a local stress-dependent term to the CMC/York FP scalar operator.
- `CONJECTURE`: the horizontal defect continues to vanish for non-time-symmetric phase-space readouts and at the next mixed bidegrees.
