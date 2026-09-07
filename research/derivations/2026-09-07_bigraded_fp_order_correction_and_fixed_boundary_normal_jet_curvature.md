# Bigraded FP order correction and fixed-boundary normal-jet curvature

**Date:** 2026-09-07

## Purpose

This note corrects an order-bookkeeping mistake in the immediately preceding York-FP pass and sharpens the actual second-order Layer-II test.

The mistake was to use the same symbol `epsilon` for two logically independent expansions:

1. the **Janus/readout deformation order**, interpolating from the coincident reference readout to the reflected minus readout;
2. the **weak-field/state amplitude order**, e.g. powers of a TT momentum or a scalar/source perturbation.

That identification made the exact York term `2 N K_ij K^ij` look like a Janus second-order clock coefficient able to repair the oblique `-3/340` Janus-order witness.  It cannot do so on the normalized maximal slice.

The correct separation also shows that the previously proposed two-polarization `pp` Helmholtz curl is not, by itself, the next discriminating test inside the current configuration-only reduced-slice class.  The correct local object is instead the **first normal jet of the fixed-boundary strict geometric extension**, equivalently the order-two connection-curvature equation in local Abelianized gauge coordinates.

This note supersedes only the order interpretation and next-falsifier statements of `2026-09-07_matter_dressed_york_fp_operator_stress_polarization_and_forced_T2_momentum_term.md`.  Its exact York-FP formula and its `K^2` calculation remain valid.

---

## 1. Three independent gradings

Use

\[
\varepsilon
\]

for the Janus/readout deformation parameter:

\[
q_-^{(\varepsilon)}
=q+\varepsilon f_1+\varepsilon^2f_2+O(\varepsilon^3),
\]

\[
\Phi_\varepsilon
=\mathrm{id}+\varepsilon\phi_1+\varepsilon^2\phi_2+O(\varepsilon^3).
\]

Status: `PROVED_HERE` as the notation already fixed in the first- and second-deformation notes.

Independently introduce

- `alpha` for a hard TT phase-space amplitude, in particular
  \[
  K_{ij}=\alpha\,\Pi^{TT}_{ij}+O(\alpha^2,\alpha\beta,\ldots),
  \]
- `beta` for a scalar/source amplitude.

Thus a generic FP operator and clock must be expanded as

\[
\boxed{
\mathcal M(\varepsilon;\alpha,\beta)
=\sum_{r,m,n\ge0}
\varepsilon^r\alpha^m\beta^n\,
\mathcal M_{r;mn},
}
\]

\[
\boxed{
T(\varepsilon;\alpha,\beta)
=\sum_{r,m,n\ge0}
\varepsilon^r\alpha^m\beta^n\,
T_{r;mn}.
}
\]

Status: `PROVED_HERE` as the necessary multigraded bookkeeping for the independent deformations used in the project.

There is no canonical reason to collapse `(r,m,n)` to one total degree.  In particular, statements such as "this term enters `phi_3`" are not invariant bookkeeping statements unless an additional one-parameter scaling convention is explicitly imposed.

Status: `PROVED_HERE`.

---

## 2. Where the exact York `K^2` term actually lives

On the maximal/York constraint surface the already-derived exact operator is

\[
\boxed{
\mathcal M_Y[N]
=\sqrt q\left[
-2D^2N
+2NK_{ij}K^{ij}
+\frac12N(\rho+S)
\right].
}
\]

Status: `PROVED_HERE` in the declared ADM+canonical-KG normalization.

This formula belongs to the **reference parent FP operator** before any Janus deformation is turned on.  Hence the pure TT-momentum term is

\[
\boxed{
\mathcal M_{0;20}[N]
=2N\Pi^{TT}_{ij}\Pi_{TT}^{ij}
}
\]

at the flat maximal reference point.

Status: `PROVED_HERE`.

For the pure-TT-momentum sub-benchmark, where the linear-in-`alpha` York operator vanishes, the corresponding weak-field clock coefficient is

\[
\boxed{
T_{0;20}
=-\mathcal M_{0;00}^{-1}
\left[
\mathcal M_{0;20}T_{0;00}
\right]
=-\mathcal M_{0;00}^{-1}
\left[
2\Pi_{TT}^2T_{0;00}
\right].
}
\]

Status: `PROVED_HERE` by the inverse-operator Taylor expansion in `alpha`.

Therefore the object called `T_{2,Pi^2}` in the immediately preceding note is, in the present unambiguous notation,

\[
\boxed{T_{0;20},}
\]

not a Janus second-order coefficient `T_{2;00}`.

Status: `PROVED_HERE`.

Accordingly:

\[
\boxed{
\texttt{REFUTED: the York }K^2\texttt{ clock term is itself a Janus-order-two }T_2\texttt{ coefficient.}
}
\]

---

## 3. Normalized-slice vanishing is stronger than the previous derivative argument

The normalized York/FP coordinate is

\[
T=\mathcal M^{-1}p.
\]

On the gauge slice

\[
p=0,
\]

so exactly

\[
\boxed{T|_{\mathcal S}=0}
\]

for every regular value of the TT momentum and matter state.

Status: `PROVED_HERE` from the FP definition.

Therefore, at fixed `p=0`,

\[
\boxed{
D_{\Pi^{TT}}T\big|_{\mathcal S}=0.
}
\]

Status: `PROVED_HERE`.

In particular the apparently linear functional derivative

\[
D_{\Pi}T_{0;20}
\sim
-\mathcal M_{0;00}^{-1}
[4\Pi^{TT}:D\Pi^{TT}\,T_{0;00}]
\]

vanishes on the normalized slice because

\[
T_{0;00}\propto p=0.
\]

Status: `PROVED_HERE`.

The derivative with respect to the trace clock momentum `p` does contain the even `Pi_TT^2` correction through `M^{-1}`, but that starts at `alpha^2` and is not a term linear in the TT momentum.

Status: `PROVED_HERE`.

Thus:

\[
\boxed{
\texttt{REFUTED: the reference York }K^2\texttt{ term can cancel a normalized-slice witness linear in }\Pi_{TT}\texttt{ merely through }D_{\Pi}T.
}
\]

---

## 4. York TT-momentum parity theorem

At fixed `(q, matter)` on the maximal slice, the gravitational momentum enters the exact displayed York operator through

\[
K_{ij}K^{ij}.
\]

Hence under

\[
K^{TT}_{ij}\mapsto-K^{TT}_{ij}
\]

with all other displayed data fixed,

\[
\boxed{
\mathcal M_Y[K^{TT}]
=\mathcal M_Y[-K^{TT}].
}
\]

Status: `PROVED_HERE` for the exact maximal York operator displayed above.

On every regular FP patch its inverse has the same parity,

\[
\boxed{
\mathcal M_Y^{-1}[K^{TT}]
=\mathcal M_Y^{-1}[-K^{TT}].
}
\]

Status: `PROVED_HERE`.

Therefore the scalar York clock has no term odd in the TT momentum at fixed trace clock variable `p`:

\[
\boxed{
T[K^{TT};p]
=T[-K^{TT};p].
}
\]

Status: `PROVED_HERE` under the stated maximal-slice assumptions.

For the hard-TT configuration-only first Janus deformation, the previously derived

\[
\mathcal M_1[N]=2h^{ij}\partial_i\partial_jN
\]

contains no TT momentum.  Consequently the scalar-clock pieces entering `phi_2` do not generate a term linear in `Pi_TT` on the normalized maximal hard-TT benchmark.

Status: `PROVED_HERE` in this declared hard-TT/configuration-only sub-class.

This does not claim that every nonmaximal or momentum-dependent gauge has the same parity.

---

## 5. The oblique `-3/340` witness has a different multidegree

For the nonparallel TT--scalar common readout kernel, write

\[
\mathscr B(k,\ell)
=\frac{L^2}{4[(k+Z)^2+L^2]}
\frac{2k^2+kZ+2(L^2+Z^2)}{L^2+Z^2},
\]

with

\[
\ell=(L,0,Z).
\]

The raw frozen-extension normal commutator found previously is

\[
\boxed{
\mathcal K_{raw}
=2P\Psi_\ell N_aM_b
\left[
\mathscr B(k+a,\ell)-\mathscr B(k+b,\ell)
\right].
}
\]

Status: `PROVED_HERE` in the previous oblique benchmark.

For

\[
(L,Z,k,a,b)=(1,1,1,1,2),
\]

one has

\[
\mathscr B(2)=\frac7{40},
\qquad
\mathscr B(3)=\frac{25}{136},
\]

so

\[
\boxed{
\mathscr B(2)-\mathscr B(3)
=-\frac3{340}.
}
\]

Status: `PROVED_HERE` by exact rational arithmetic.

This term is linear in the TT normal velocity/momentum amplitude and linear in the scalar/source amplitude.  When it originates from the Janus second readout jet `f_2`, its multidegree is

\[
\boxed{
\varepsilon^2\alpha\beta.
}
\]

Status: `PROVED_HERE` under the declared grading convention.

By contrast the York `K^2` correction is

\[
\boxed{
\varepsilon^0\alpha^2
}
\]

inside the reference FP clock.  Multiplying it by a Janus-order-two coefficient does not turn its state degree into `alpha beta`.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: }T_{0;20}\texttt{ is the missing same-degree compensator of the }-3/340\texttt{ witness.}
}
\]

---

## 6. What actually cancels the raw readout-transport term

Let

\[
\mathscr E:z\mapsto g_-[z]
\]

be a smooth full phase-space readout and let `R_N` be a parent gauge vector generated by a normal descriptor.  Full equivariance means

\[
\boxed{
D\mathscr E_z\,R_N(z)
=K_{\Phi_z(N)}(\mathscr E(z)),
}
\]

where `K` denotes the gauge action on the minus metric and `Phi_z` is the state-dependent descriptor pull-over.

Status: `PROVED_HERE` as the infinitesimal form of the equivariance condition used throughout the FP construction.

Differentiate this identity along an arbitrary state-space tangent `X`.  The ordinary chain rule gives

\[
\boxed{
\begin{aligned}
D^2\mathscr E_z[X,R_N]
+D\mathscr E_z[D_XR_N]
={}&(D_{\mathscr E}K)_{\Phi(N)}[D\mathscr E\,X]\\
&+K_{D_X\Phi(N)}.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

This is the precise second-jet identity that a frozen slice Jacobian omits.  The raw `-3/340` term is one component of the first term on the left when the pseudodifferential physical-slice Jacobian is differentiated along a normal motion.  The remaining terms are fixed by

- the variation of the parent gauge vector / FP projector;
- the vertical `KQ` part of the readout extension;
- the variation of the state-dependent descriptor `Phi`;
- the ordinary gauge action on the output metric.

Status: `PROVED_HERE` as a decomposition of the displayed differentiated equivariance identity.

For the normalized rational witness, if a smooth full equivariant extension exists on the tested regular patch, the complete gauge-transport curvature must vanish after subtracting the required tangential HDA transport.  Hence, in the same normalization, the total omitted complement to the isolated raw coefficient is

\[
\boxed{+\frac3{340}.}
\]

Status: `PROVED_HERE` **conditionally on the existence of the smooth full equivariant extension and on using the same isolated-channel decomposition as the raw witness**.

The important correction is that this complement is a mixed **state-space FP/equivariance second jet of the same `alpha beta` degree**, not the reference York `K^2` coefficient `T_{0;20}`.

Status: `PROVED_HERE` under the same hypotheses and grading.

Thus the `-3/340` number remains useful as an implementation/unit test of the full FP lift, but not as an independent existence obstruction once full equivariance is assumed.

Status: `REFUTED` for the claim that the isolated raw number is by itself a Layer-II no-go.

---

## 7. `phi_2` uses `T_1`, not `T_2`

The exact second descriptor coefficient already obtained is

\[
\boxed{
\phi_2(N,0)
=\left(
\ell_2N+T_0L_2[N]+T_1L_1[N],
\;N[d_2^{ij}\partial_jT_0+d_1^{ij}\partial_jT_1]
\right).
}
\]

Status: `PROVED_HERE` in the fixed-boundary FP expansion.

For hard TT,

\[
\ell_1=0,
\qquad d_1^{ij}=2h^{ij},
\]

so

\[
\boxed{
\phi_2(N,0)
=\left(
\ell_2N+T_0X_N^{(0)}\ell_2,
\;N[d_2^{ij}\partial_jT_0+2h^{ij}\partial_jT_1]
\right).
}
\]

Status: `PROVED_HERE`.

No `T_2` occurs.  Therefore the preceding attempt to use a quantity labelled `T_2` as a direct `phi_2` repair was doubly misleading: it confused the weak-field and Janus gradings, and `phi_2` does not contain the Janus clock coefficient `T_2` anyway.

Status: `PROVED_HERE`.

---

## 8. Explicit first normal jet of the hard-TT `phi_2` shift

On the normalized slice,

\[
T_0=T_1=0.
\]

The FP normalization gives

\[
\boxed{R_0[M]T_0=M.}
\]

Status: `PROVED_HERE`.

Since

\[
T_1=-\mathcal M_0^{-1}\mathcal M_1T_0,
\]

differentiation along `R_0[M]` and evaluation on the slice kills all terms still multiplied by `T_0`, leaving

\[
\boxed{
R_0[M]T_1
=-\mathcal M_0^{-1}\mathcal M_1[M].
}
\]

Status: `PROVED_HERE`.

On the flat hard-TT benchmark,

\[
\mathcal M_0=-2\Delta,
\qquad
\mathcal M_1[M]=2h^{kl}\partial_k\partial_lM,
\]

therefore

\[
\boxed{
R_0[M]T_1
=\Delta^{-1}
\left(h^{kl}\partial_k\partial_lM\right).
}
\]

Status: `PROVED_HERE`.

Consequently the pure-normal first normal jet of the hard-TT second-order shift descriptor is

\[
\boxed{
\left.R_0[M]\phi_{2,shift}^{\,i}[N]\right|_{\mathcal S}
=N\left[
 d_2^{ij}\partial_jM
+2h^{ij}\partial_j\Delta^{-1}
 \left(h^{kl}\partial_k\partial_lM\right)
\right],
}
\]

before adding the separate `R_1 phi_1` contribution required by the complete order-two state-dependent algebroid expansion.

Status: `PROVED_HERE` for the displayed `R_0 phi_2` piece.

This is a genuine Janus-order-two normal-jet formula.  It is the type of datum that belongs in the fixed-boundary extension test.

---

## 9. Scope correction to the two-polarization `pp` Helmholtz proposal

On the preferred reduced configuration-only physical slice, write Darboux coordinates

\[
(Q^a,P_a)
\]

and assume the strict second slice coefficient has no horizontal gravitational momentum dependence:

\[
\boxed{
\frac{\delta C_{2,S}^{geom}}{\delta P_a}=0.
}
\]

Status: assumption defining the current configuration-only reduced-slice sub-class.

Then its horizontal configuration velocity is identically

\[
\boxed{
A_2^a
:=\{Q^a,C_{2,S}^{geom}\}_{red}
=\frac{\delta C_{2,S}^{geom}}{\delta P_a}
=0.
}
\]

Status: `PROVED_HERE`.

Hence for any two TT momentum directions, including `+` and `x`,

\[
\boxed{
\frac{\delta A_+}{\delta P_\times}
-\frac{\delta A_\times}{\delta P_+}
=0.
}
\]

Status: `PROVED_HERE` in this configuration-only slice class.

Therefore:

\[
\boxed{
\texttt{REFUTED: merely adding a second TT momentum polarization makes the slice }pp\texttt{ Helmholtz curl an independent discriminating P0 test in the current configuration-only class.}
}
\]

A `pp` Helmholtz curl becomes useful only if the geometry first forces a **horizontal** momentum-dependent configuration velocity not representable by the allowed slice coefficient.  In that event the forced momentum dependence is already part of the off-slice lift obstruction, and the `pp` curl is a diagnostic projection of that obstruction rather than the primary object.

Status: `PROVED_HERE` as the logical implication within the declared class.

---

## 10. Correct local selector: fixed-boundary first-normal-jet curvature

Return to the regular local Abelianized constraint chart

\[
C_A^{(0)}=P_A,
\qquad
C_A=P_A+\varepsilon h_A^{(1)}+\varepsilon^2h_A^{(2)}+O(\varepsilon^3).
\]

The already-derived strong flatness equation is

\[
\partial_Ah_B-\partial_Bh_A
=\{h_A,h_B\}_{phys}.
\]

Status: `PROVED_HERE` in the finite-dimensional regular Abelianized model.

At Janus order two,

\[
\boxed{
\partial_Ah_B^{(2)}-\partial_Bh_A^{(2)}
=F_{AB}^{(2)},
\qquad
F_{AB}^{(2)}
:=\{h_A^{(1)},h_B^{(1)}\}_{phys}.
}
\]

Status: `PROVED_HERE`.

The physical geometry fixes the boundary value

\[
\boxed{
h_A^{(2)}|_{T=0}
=\bar h_A^{(2),geom}.
}
\]

The strict FP/geometric extension also predicts its first normal derivatives

\[
\boxed{
N_{AB}^{geom}
:=\left.\partial_Ah_B^{(2),geom}\right|_{T=0}.
}
\]

Status: definition.

Define the fixed-boundary order-two normal-jet curvature residual

\[
\boxed{
\Omega_{AB}^{(2),geom}
:=N_{AB}^{geom}-N_{BA}^{geom}
-F_{AB}^{(2)}\big|_{T=0}.
}
\]

Status: definition.

Then any strict geometric second-order extension solving the parent flatness equation must satisfy

\[
\boxed{
\Omega_{AB}^{(2),geom}=0.
}
\]

Status: `PROVED_HERE` in the regular finite-dimensional Abelianized model by restriction of the order-two flatness equation to the fixed boundary `T=0`.

Conversely, unrestricted homotopy can alter the off-slice normal jet to enforce this equation locally, which is why the test is predictive only after `N_AB` is fixed by the strict FP/readout geometry.

Status: `PROVED_HERE` in the same model.

Under a regular change of local gauge coordinates the connection curvature is a two-form, so its vanishing/nonvanishing is coordinate-covariant.  Extending this statement with full functional-analytic control to the ADM/HDA field theory remains open.

Status: `KNOWN_THEOREM` for ordinary finite-dimensional connection curvature; field-theory application is `CONJECTURE`.

---

## 11. Known and unknown pieces of the order-two normal jet

Within the present strict configuration-only/minimal-matter program:

- the intrinsic own-sheet matter HDA contribution is `delta_0`-exact modulo spatial Diff;
- cross-sheet reduced intrinsic matter brackets vanish;
- the normalized pure-normal descriptor mismatch is repaired structurally by the exact `phi_2` expansion;
- the isolated frozen `-3/340` readout transport term is canceled by the mandatory full FP-equivariance second jet if that smooth extension exists;
- the reference York `K^2` term is an even weak-field correction and is not the missing linear-momentum compensator.

Statuses: the first two are previous `PROVED_HERE`; the descriptor statement is previous/current `PROVED_HERE` on the normalized regular patch; the `-3/340` cancellation is `PROVED_HERE` conditional on full smooth equivariance; the final order statement is current `PROVED_HERE`.

After removing those mandatory pieces, the genuinely open local block is the strict gravity/phase first normal jet:

\[
\boxed{
\Omega_{NM}^{(2),gravity/phase,strict}
\stackrel{?}{=}0.
}
\]

Status: `CONJECTURE` as the current target equation; its value is `OPEN`.

A compact-support benchmark with

\[
\Omega_{NM}^{(2),gravity/phase,strict}\neq0
\]

would be a genuine local Layer-II no-go for the current strict one-parent completion class.

Status: `PROVED_HERE` as the falsification criterion in the regular Abelianized model; realizing the field-theory benchmark is `OPEN`.

A vanishing result would be a second-order local PASS only.  It would not establish global existence, absence of Gribov/isotropy obstructions, strong-field regularity, classical stability, or QFT consistency.

Status: `PROVED_HERE` as scope control.

---

## 12. What was corrected

The corrected bookkeeping is

\[
\boxed{
\text{Janus order }\varepsilon
\quad\perp\quad
\text{TT amplitude }\alpha
\quad\perp\quad
\text{source amplitude }\beta.
}
\]

The exact York term

\[
2NK_{ij}K^{ij}
\]

survives unchanged, but belongs to `M_{0;20}` in the pure-TT weak-field sector.  It is not the missing compensator of the Janus-order-two oblique `alpha beta` transport witness.

The raw `-3/340` witness is instead a check on the mixed FP/equivariant second jet.  The next genuinely selective local problem is to compute the **strict first normal jet** `N_AB^geom` and compare its antisymmetrization with the curvature source `{h_A^(1),h_B^(1)}_phys`.

No result in this note proves or refutes the existence of the full Born--Janus parent scalar.

---

## Claim-status summary

- `PROVED_HERE`: Janus/readout order and weak-field/source order must be tracked independently in the present calculations.
- `PROVED_HERE`: the York `2NK^2` term is `M_{0;20}` in the pure-TT state expansion, not a Janus `M_2` term.
- `REFUTED`: identifying the corresponding weak-field clock coefficient with the Janus `T_2` coefficient.
- `PROVED_HERE`: on the normalized maximal slice, `T=M^{-1}p=0` and `D_{Pi_TT}T=0` at fixed `p=0`.
- `PROVED_HERE`: the exact maximal York operator is even under `K_TT -> -K_TT`.
- `REFUTED`: the York `K^2` clock correction supplies the same-degree linear-TT-momentum compensator of the `-3/340` witness.
- `PROVED_HERE`: the exact rational oblique coefficient remains `-3/340`.
- `PROVED_HERE`: differentiated full equivariance gives the displayed second-jet identity; conditional on a smooth full equivariant extension, the omitted complement of the isolated normalized raw coefficient is `+3/340`.
- `PROVED_HERE`: `phi_2` contains `T_0,T_1` but not `T_2`.
- `PROVED_HERE`: `R_0[M]T_1=-M_0^{-1}M_1[M]`, and on flat hard TT this equals `Delta^{-1}(h^{ij} partial_i partial_j M)`.
- `PROVED_HERE`: in the reduced configuration-only slice class, the gravitational `pp` Helmholtz curl of `C_{2,S}^{geom}` vanishes identically.
- `REFUTED`: two TT polarizations alone make that slice `pp` curl the next independent P0 discriminator.
- `PROVED_HERE`: in a regular finite-dimensional Abelianized chart the correct fixed-boundary first-normal-jet residual is `Omega_AB=N_AB-N_BA-{h_A^(1),h_B^(1)}_phys|_S`, and second-order closure requires it to vanish.
- `CONJECTURE`: the corresponding full ADM/HDA functional-analytic normal-jet test is the correct field-theory continuation.
- `OPEN`: compute the remaining strict gravity/phase block `Omega_NM^(2),gravity/phase,strict` on compact-support source-rich data.
