# Asymptotic PT + anti-cotangent grading recovers the full ADM/JSG charge pattern without momentum-dependent spatial metrics

**Date:** 2026-09-10

## Executive result

The immediately preceding Kerr pass correctly found that an even angular-momentum charge with nonzero differential on the **full asymptotically flat phase space** requires a nontrivial deck-even tangent component.  It then proposed, as the next P0, to test a genuinely momentum-dependent physical spatial readout

\[
q_\sigma=q_\sigma(Q,P).
\]

That proposed necessity is too strong.

The project already has the anti-cotangent lift of a configuration reflection.  At the flat physical tangent it gives

\[
\boxed{h_-=-h_+,\qquad p_-=+p_+}
\]

after folding the PT/deck labels to the same local chart.  Before that fold, the actual sheet map contains the spatial part of PT:

\[
\boxed{
D_1(h,p)=(-\mathcal P^*h,+\mathcal P^*p),
\qquad
\mathcal P:x\mapsto-x.
}
\]

Keeping this base parity when evaluating asymptotic charges gives, directly at linear ADM order,

\[
\boxed{
E_-=-E_+,
\qquad
P_i^-=-P_i^+,
\qquad
J_i^-=+J_i^+,
\qquad
K_i^-=+K_i^+.
}
\]

This is exactly the JSG grading

\[
P^\mu\mapsto-P^\mu,
\qquad
J^{\mu\nu}\mapsto+J^{\mu\nu}.
\]

Status: `PROVED_HERE` for the linear ADM charge functionals under the displayed PT + fiber map, using the standard ADM surface formulas and the `SOURCE_JANUS` JSG grading for comparison.

The required even tangent detected in the preceding pass is therefore already present: it is the existing momentum/extrinsic-curvature/asymptotic sector of the **same one parent pair**.  No momentum dependence of the physical spatial metric `q_-` is required.

More sharply:

\[
\boxed{
\texttt{REFUTED: JSG-even angular momentum with }dJ\neq0\texttt{ forces }D_Pq_-\neq0.
}
\]

This is important because genuine horizontal momentum dependence of `q_-` is precisely the channel that earlier mixed-matter HDA tests found dangerous.  The safer architecture survives:

\[
\boxed{
q_\sigma=q_\sigma(Q),
\qquad
p_-=-\bigl(DF^{-1}\bigr)^\dagger p_+,
\qquad
K_-=K_-[q,p;N_-,\beta_-],
}
\]

with the spin information carried by the reconstructed normal/shift/extrinsic-curvature and asymptotic charge sector.

This does not yet prove nonlinear preservation of the charge grading, global boundary regularity, or a complete 4D Kerr readout.  It does remove the need to reopen the already-dangerous `q(Q,P)` bulk class merely to accommodate `J`.

---

## 1. Input from the anti-cotangent lift

Let the physical configuration reflection be

\[
F:Q\mapsto F(Q),
\qquad
DF|_0=-I
\]

on the reduced physical configuration tangent.

Its canonical anti-cotangent lift is

\[
\boxed{
J_F(Q,P)
=
\left(
F(Q),
-\bigl(DF_Q^{-1}\bigr)^\dagger P
\right).
}
\]

The project previously proved

\[
J_F^*\Omega=-\Omega.
\]

Status: previous `PROVED_HERE`.

At the symmetric flat point,

\[
DF=-I,
\]

hence

\[
\boxed{(h,p)\mapsto(-h,+p).}
\]

Status: previous `PROVED_HERE`.

The PT/deck action also relabels the base/mode argument.  On a `t=0` asymptotic slice its spatial part is

\[
\mathcal P:x^i\mapsto-x^i.
\]

For rank-two spatial tensors at the linearized flat point,

\[
(\mathcal P^*h)_{ij}(x)=h_{ij}(-x),
\qquad
(\mathcal P^*p)^{ij}(x)=p^{ij}(-x)
\]

up to the standard density convention for `p`.

Therefore the **unfolded** first-jet sheet map is

\[
\boxed{
h^D_{ij}(x)=-h_{ij}(-x),
\qquad
p_D^{ij}(x)=+p^{ij}(-x).
}
\]

Status: `PROVED_HERE` by combining the previous anti-cotangent lift with the spatial PT pullback.

The distinction between the unfolded map and the locally folded statement `U -> I` is essential for asymptotic charges.

---

## 2. Linear ADM energy is odd

The linear ADM energy around flat space is, up to the standard convention,

\[
\boxed{
E[h]
=\frac{1}{16\pi G}
\lim_{R\to\infty}
\oint_{S_R}
\left(
\partial_jh_{ij}-\partial_ih_{jj}
\right)n^i\,dS.
}
\]

Status: `KNOWN_THEOREM`.

Define

\[
A_i[h]
:=\partial_jh_{ij}-\partial_ih_{jj}.
\]

For

\[
h^D(x)=-h(-x),
\]

the two minus signs from the fiber reflection and the derivative of the parity pullback cancel:

\[
\boxed{A_i[h^D](x)=A_i[h](-x).}
\]

Set `y=-x` on the sphere.  Then

\[
n^i(x)=-n^i(y),
\qquad
dS_x=dS_y.
\]

Hence

\[
\boxed{E[h^D]=-E[h].}
\]

Status: `PROVED_HERE`.

Thus the energy component of `P^mu` is odd without making `q_-` depend on momentum.

---

## 3. Linear ADM momentum is odd although the canonical momentum field is fiber-even

Write

\[
\Pi_{ij}:=K_{ij}-K\delta_{ij}
\]

at the linearized flat point.  Equivalently one may use the canonically normalized ADM momentum density.

The linear ADM spatial momentum is

\[
\boxed{
P_i
=\frac{1}{8\pi G}
\lim_{R\to\infty}
\oint_{S_R}\Pi_{ij}n^j\,dS
}
\]

up to index/sign convention.

Status: `KNOWN_THEOREM`.

The anti-cotangent lift gives the same fiber sign to the linear momentum/extrinsic-curvature tensor:

\[
\Pi^D_{ij}(x)=+\Pi_{ij}(-x).
\]

Therefore, after `y=-x`, only the sphere normal changes sign:

\[
\boxed{P_i^D=-P_i.}
\]

Status: `PROVED_HERE`.

This is the key point:

\[
\boxed{
p\text{ fiber-even does not imply }P_i\text{ charge-even}.}
\]

The missing sign is supplied by the base PT/parity action on the asymptotic translation channel.

Status: `PROVED_HERE`.

---

## 4. ADM angular momentum is even

Let

\[
\phi_{(a)}^i(x)
=\epsilon^i{}_{aj}x^j
\]

be the asymptotic rotation field about axis `a`.

The ADM angular momentum is

\[
\boxed{
J_a
=\frac{1}{8\pi G}
\lim_{R\to\infty}
\oint_{S_R}
\Pi_{ij}\phi_{(a)}^i n^j\,dS.
}
\]

Status: `KNOWN_THEOREM` on the standard asymptotically flat parity domain.

Under `x=-y`,

\[
\phi_{(a)}^i(x)=-\phi_{(a)}^i(y),
\qquad
n^j(x)=-n^j(y),
\]

while

\[
\Pi^D_{ij}(x)=\Pi_{ij}(y).
\]

The two geometric minus signs cancel:

\[
\boxed{J_a^D=+J_a.}
\]

Status: `PROVED_HERE`.

Thus the nonzero differential `dJ` identified in the preceding Kerr pass acts on an already-existing **fiber-even momentum/asymptotic tangent**, exactly as required.

No new local canonical pair and no momentum-dependent spatial metric are implied.

Status: `PROVED_HERE`.

---

## 5. Boost / center-of-energy charge is even

At `t=0`, the linear ADM boost/center charge may be written schematically as

\[
\boxed{
K_a[h]
=\frac{1}{16\pi G}
\lim_{R\to\infty}
\oint_{S_R}
\left[
 x_a A_i[h]n^i
-
\left(h_{ai}n^i-h_{ii}n_a\right)
\right]dS
}
\]

up to the standard center-of-mass convention and admissible asymptotic parity assumptions.

Status: `KNOWN_THEOREM` for the linearized ADM boost/center functional in a fixed asymptotic affine frame.

For the transformed field,

\[
A_i[h^D](x)=A_i[h](y),
\qquad
h^D_{ij}(x)=-h_{ij}(y),
\]

with

\[
x_a=-y_a,
\qquad
n_x=-n_y.
\]

The first term has two geometric sign reversals `x_a` and `n^i`; the second has one field sign and one normal sign.  Both are invariant.

Therefore

\[
\boxed{K_a^D=+K_a.}
\]

Status: `PROVED_HERE`.

Combining Sections 2--5 gives

\[
\boxed{
(E,P_i,J_i,K_i)
\mapsto
(-E,-P_i,+J_i,+K_i).
}
\]

Status: `PROVED_HERE`.

This is exactly the component form of the JSG grading

\[
P^\mu\text{ odd},
\qquad
J^{\mu\nu}\text{ even}.
\]

Status: `SOURCE_JANUS` for the target grading; `PROVED_HERE` for its realization by the displayed linear ADM data map.

---

## 6. Why folding `U -> I` too early hides the charge grading

On local reduced mode labels the project often folds the PT/deck relabeling back to the same chart and writes simply

\[
\boxed{h_-=-h_+,\qquad p_-=+p_+.}
\]

This is correct for comparing the local canonical fibers.

But asymptotic Poincare charges are not pointwise fiber coordinates.  They contain explicit asymptotic generators:

- translation: constant vector / constant lapse;
- rotation: `phi ~ x`;
- boost: `N ~ x`;
- sphere normal: `n ~ x/r`.

The base parity `x -> -x` acts nontrivially on these structures.  Therefore one must retain the PT/base operator `U` until **after** extracting the charge.

Status: `PROVED_HERE` by the four explicit surface-integral calculations above.

Thus

\[
\boxed{
\texttt{REFUTED: the folded local signs }(h,p)\mapsto(-h,+p)
\texttt{ alone determine the ADM/JSG charge signs.}
}
\]

The full object is the triple already identified in the project:

\[
\boxed{
(\text{Cauchy anti-symplectic map},\ 
\text{PT/Poincare automorphism},\ 
\text{sheet orientation convention}).
}
\]

---

## 7. Relation to the older moment-map orientation theorem

An earlier project theorem showed that on the **reduced radiative symplectic phase space**, an anti-symplectic map implementing the PT Poincare automorphism sends the ordinary intrinsic moment map as

\[
\mu\circ D=-\alpha^*\mu.
\]

The opposite minus-sheet symplectic/time orientation then supplies one more sign and gives the JSG-oriented charges

\[
\mu_-^{or}=\alpha^*\mu_+.
\]

Status: previous `PROVED_HERE`.

There is no contradiction with Sections 2--5.

The linear ADM Coulomb/charge complement contains **boundary charge modes whose charges already have nonzero first differentials at Minkowski**.  The radiative Poincare moment maps are instead quadratic on the charge-free radiative variables and have vanishing first differential at the vacuum.

Status: `PROVED_HERE` as a distinction of phase-space sectors, using the previous ten-mode asymptotic charge decomposition.

Therefore:

\[
\boxed{
\text{linear boundary-charge grading}
\neq
\text{quadratic radiative moment-map transformation law}.
}
\]

Both require the base PT and the sheet-orientation bookkeeping, but they must not be conflated.

---

## 8. Location of the required even tangent

The previous pass proved the abstract lemma

\[
J\circ D=J,
\qquad
dJ\neq0
\quad\Longrightarrow\quad
T_+\neq0.
\]

Status: previous `PROVED_HERE`.

The present calculation identifies this `T_+` explicitly.

In the asymptotic charge decomposition previously used in the project, the six momentum-type modes split into three linear-momentum modes and three angular-momentum modes.  The field-level anti-cotangent sign is common, but the base PT acts differently on the associated asymptotic generators:

\[
\boxed{
P_i\text{ mode }\to -P_i,
\qquad
J_i\text{ mode }\to +J_i.
}
\]

Thus the J-even tangent is not a second local field direction.  It is an eigenspace of the **combined base/fiber action** inside the existing momentum/asymptotic sector.

Status: `PROVED_HERE`.

This sharpens the previous statement “the even component may live in the momentum/boundary/asymptotic grading” to an explicit realization.

---

## 9. Kerr regression

For stationary Kerr in the rest/centered frame,

\[
P_i=0,
\qquad
K_i=0,
\]

while

\[
E=M,
\qquad
J_i\neq0.
\]

The displayed charge map gives

\[
\boxed{M\mapsto-M,\qquad J_i\mapsto+J_i,}
\]

which is exactly the Kerr/JSG benchmark used in the current project.

Status: `PROVED_HERE` at the linear asymptotic charge level.

The preceding Kerr--Schild calculation additionally found that the common `O(J)` spatial metric coefficient is locally a common spatial-Diff vertical term on the exterior patch, while the physical spin survives in `g_0i`, shift/extrinsic curvature and the asymptotic charge.

Status: previous `PROVED_HERE`.

Together these results locate the leading spin channel exactly where the anti-cotangent construction allows momentum dependence: in the derived normal/extrinsic-curvature/asymptotic sector, not in a new horizontal `D_Pq_-`.

Status: `PROVED_HERE` as the combined architectural inference.

---

## 10. Consequence for the HDA program

The earlier independent-matter theorem proved that genuinely horizontal momentum dependence of the physical spatial metric readout can generate source-rich mixed Poisson kernels and is dangerous for scalar-scalar HDA closure.

Status: previous `PROVED_HERE` / conditional no-go in its stated class.

The present result removes the reason to enter that dangerous class merely to reproduce the JSG spin grading.

The preferred split remains

\[
\boxed{
q_\sigma=q_\sigma(Q)
}
\]

for the physical spatial metrics on the reduced slice, with

\[
\boxed{
p_-=-\bigl(DF^{-1}\bigr)^\dagger p_+}
\]

and

\[
\boxed{
K_\sigma
=\frac{N}{N_\sigma}DF_\sigma[K]
+\frac{1}{2N_\sigma}\mathcal L_{\beta-\beta_\sigma}q_\sigma
}
\]

for the derived own-sheet extrinsic curvature.

Status: previous/current `PROVED_HERE` on the torsion-reduced canonical branch.

Therefore the existing local `O_2` HDA PASS for configuration-only physical spatial readouts is **not invalidated by the JSG-even spin tangent**.

Status: `PROVED_HERE` as a scope inference: the hypothesis `D_Pq_\sigma=0` can be retained while accommodating the linear asymptotic charge grading.

This is not a new proof of the entire O2 theorem; it shows that the new Kerr/JSG information does not force us outside its assumptions.

---

## 11. Corrected P0

The immediately preceding proposed P0

\[
\text{“construct a momentum-dependent physical spatial spin readout }q_\sigma(Q,P)\text{ and test its HDA”}
\]

is no longer the minimal next step.

\[
\boxed{
\texttt{REFUTED as a necessary next step.}
}
\]

The sharper next tests are instead:

1. keep `q_sigma(Q)` configuration-only and write the explicit asymptotic anti-cotangent/normal readout for the six `(P_i,J_i)` momentum modes;
2. verify that the composite `K_-` chain rule reproduces the Kerr `O(J)` current-dipole coefficient in one common source/ADM section;
3. check preservation of
   \[
   (E,P,J,K)_-=(-E,-P,+J,+K)_+
   \]
   under the one-parent Hamiltonian evolution, including the boundary generator and opposite sheet orientation;
4. only if this fails for a **horizontal** reason reopen `q(Q,P)` or add another minimal structure.

The next genuine falsifier is therefore a boundary/normal-evolution one, not a bulk mixed-matter Poisson problem that need not be introduced.

---

## 12. Claim-status summary

### `PROVED_HERE`

- The unfolded linear sheet map is `h^D=-P^*h`, `p^D=+P^*p` when the anti-cotangent fiber grading is combined with spatial PT.
- Standard linear ADM energy transforms oddly.
- Standard linear ADM spatial momentum transforms oddly despite fiber-even canonical momentum.
- Standard ADM angular momentum transforms evenly.
- Standard linear boost/center charge transforms evenly.
- The combined linear ADM charge pattern is `(-E,-P,+J,+K)`.
- The nontrivial even tangent required by `dJ != 0` is explicitly realized inside the existing momentum/asymptotic sector.
- Folding the base PT operator away before charge extraction loses essential grading information.
- The JSG-even spin tangent does not force momentum dependence of the physical spatial metric.
- The existing configuration-only O2 HDA theorem can retain its `D_P q_sigma=0` hypothesis while accommodating this asymptotic spin grading.

### `KNOWN_THEOREM`

- Standard linear ADM surface formulas for energy, linear momentum, angular momentum and boost/center charge under the usual asymptotic falloff/parity conditions.
- Canonical anti-cotangent lift construction as already specialized/proved in the project.

### `SOURCE_JANUS`

- JSG/PT charge grading `P^mu` odd and `J^{mu nu}` even.

### `REFUTED`

- `dJ != 0` and JSG-even angular momentum force `D_P q_- != 0`.
- The folded local field signs `h -> -h`, `p -> +p` by themselves determine the asymptotic charge grading.
- A momentum-dependent physical spatial spin readout is the necessary immediate P0 merely because Kerr has `J -> J`.

### `CONJECTURE`

- The nonlinear one-parent normal/descriptor/anti-cotangent reconstruction preserves the full JSG Poincare grading beyond the linear asymptotic charge order.
- The same construction reproduces the complete Kerr current multipole tower without horizontal momentum dependence in `q_-`.

### `OPEN`

- Explicit nonlinear preservation of the charge relation under the one-parent Hamiltonian including boundary terms.
- Exact common-section reconstruction of Kerr `K_-`/shift from the one parent pair.
- Zero-mode/BMS/corner treatment of the base PT and orientation map.
- Strong-field and all-order extension.
