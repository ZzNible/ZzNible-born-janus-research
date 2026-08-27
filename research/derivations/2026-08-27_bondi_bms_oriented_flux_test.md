# Bondi/BMS oriented flux test: positive news norm, anti-symplectic fold, and nonlinear parity

Date: 2026-08-27

## 1. Purpose

The previous linear reduced phase-space pass showed that the Janus/JSG sign pattern can be reproduced by combining:

- an anti-symplectic PT/deck lift;
- a physical fiber oddness;
- opposite sheet orientation.

The next boundary test is whether the same structure is compatible with the Ashtekar-Streubel radiative phase space and Bondi mass/flux laws at null infinity.

The main result is positive but more subtle than the naive ansatz `M_-=-M_+`:

- the radiative norm remains positive;
- the future/past fold is anti-symplectic on the radiative phase space;
- the nonlinear Bondi constraint forces an alternating perturbative parity of the **geometric Bondi data**;
- an exact all-order odd identification of the Bondi mass aspect is incompatible with nonzero news flux;
- the JSG negative energy sign must therefore be understood as an oriented charge readout, not as a universal minus sign on every coefficient of the geometric Bondi mass aspect.

## 2. External GR facts used

Ashtekar-Streubel constructed the exact radiative phase space at null infinity and a weakly nondegenerate symplectic form on the gravitational radiative modes. The BMS action is Hamiltonian and its generators are radiative fluxes.

Status: `KNOWN_THEOREM` (Ashtekar-Streubel, Proc. R. Soc. A 376 (1981) 585-607).

In Bondi variables at future null infinity,

\[
N^+_{AB}=\partial_u C^+_{AB},
\]

and, up to convention-dependent normalization,

\[
\boxed{
\Omega_{\mathscr I^+}
\propto
\int_{\mathscr I^+}du\,d^2\Omega\;\delta N^{AB}\wedge\delta C_{AB}.
}
\]

Status: `KNOWN_THEOREM`.

The integrated future Bondi mass-loss law has the standard form

\[
\boxed{
\frac{dE^+_B}{du}=-\mathcal F^+(u),
\qquad
\mathcal F^+\ge0,
}
\]

with gravitational contribution proportional to

\[
\int_{S^2}N^+_{AB}N_+^{AB}d\Omega.
\]

Status: `KNOWN_THEOREM`.

Near past null infinity, in advanced Bondi time `v`, the corresponding mass-aspect equation has the opposite sign for the incoming positive flux:

\[
\boxed{
\frac{dE^-_B}{dv}=+\mathcal F^-(v),
\qquad
\mathcal F^-\ge0.
}
\]

Status: `KNOWN_THEOREM`.

The future/past BMS charges are antipodally matched near spatial infinity under appropriate regularity assumptions.

Status: `KNOWN_THEOREM` (e.g. Prabhu-Shehzad for supermomentum/Lorentz matching under their hypotheses).

## 3. PT maps future null infinity to past null infinity in a common orientation

Use ordinary Minkowski asymptotic coordinates

\[
u=t-r,
\qquad
v=t+r.
\]

Under spacetime inversion/PT

\[
(t,\mathbf x)\mapsto(-t,-\mathbf x),
\]

one has `r -> r`, and an outgoing point at `I+` with fixed `u` maps to a point at `I-` with

\[
\boxed{v'=-u.}
\]

Status: `PROVED_HERE`.

The sphere point is simultaneously sent by the antipodal map `A:S^2->S^2`.

Therefore the correct common-orientation boundary comparison is

\[
\boxed{
\mathscr I^+_+\xrightarrow{PT/deck}\mathscr I^-_{\rm folded},
\qquad v=-u,
}
\]

not an `I+ -> I+` identification using the same retarded coordinate.

Status: `PROVED_HERE`.

This removes an ambiguity in the previous shorthand `u_-=-u_+`: the sign depends on whether the minus future is represented intrinsically or folded onto the plus-oriented base.

## 4. Linear radiative fold

Let the first-order physical fiber tangent be Janus-odd. On the folded past null infinity define

\[
\boxed{
D^{(1)}_{AB}(v,\Omega)
=-\mathcal A^*C^{(1)}_{AB}(-v,\Omega).
}
\]

Here `D_AB` is the advanced-Bondi shear on `I-`.

Then its incoming news is

\[
M^{(1)}_{AB}:=\partial_vD^{(1)}_{AB}
=+\mathcal A^*N^{(1)}_{AB}(-v).
\]

Status: `PROVED_HERE`.

Thus on the common folded base:

\[
\boxed{C_1\ \text{odd},\qquad N_1\ \text{even after the }u\leftrightarrow-v\text{ derivative flip}.}
\]

This is the null-infinity counterpart of the Cauchy relation

\[
Q_-=-Q_+,
\qquad
P_-=+P_+.
\]

Status: `PROVED_HERE`.

## 5. Ashtekar-Streubel anti-symplectic test

Use the same intrinsic sign convention for the radiative symplectic form on the outgoing and incoming data spaces:

\[
\Omega_+
\propto
\int du\;\delta N\wedge\delta C,
\]

\[
\Omega_-
\propto
\int dv\;\delta M\wedge\delta D.
\]

Insert

\[
D(v)=-\mathcal A^*C(-v),
\qquad
M(v)=+\mathcal A^*N(-v).
\]

The antipodal map preserves the sphere metric and measure. Changing variable `v=-u` gives

\[
\boxed{
\mathcal J_{\mathscr I}^*\Omega_-=-\Omega_+.
}
\]

Status: `PROVED_HERE`.

Therefore the PT/deck + odd-fiber map is anti-symplectic on the linear radiative phase space at null infinity, exactly as in the reduced Cauchy calculation.

For the scattering-oriented combination

\[
\Omega_{scatt}=\Omega_+-\Omega_-,
\]

restriction to the graph gives

\[
\boxed{
\Omega_{scatt}|_{graph}=2\Omega_+.
}
\]

Status: `PROVED_HERE`.

Hence the null-boundary graph again carries one radiative symplectic pair, not two.

## 6. Positive radiative norm

Because

\[
M^{(1)}_{AB}(v)
=\mathcal A^*N^{(1)}_{AB}(-v),
\]

one has pointwise

\[
M^{(1)}_{AB}M_{(1)}^{AB}
=\mathcal A^*(N^{(1)}_{AB}N_{(1)}^{AB}).
\]

Therefore

\[
\boxed{
\mathcal F^-_2(v)=\mathcal F^+_2(-v)\ge0.
}
\]

Status: `PROVED_HERE`.

Thus the Janus folded sign on the linear metric does **not** force a negative news norm or a negative gravitational-wave flux density.

## 7. Local Bondi constraint and the failure of a universal odd mass-aspect map

Suppress matter for the moment and write the standard Bondi constraints schematically as

\[
\partial_um^+
=a\,D_AD_BN_+^{AB}
-b\,N^+_{AB}N_+^{AB},
\qquad b>0,
\]

at `I+`, and

\[
\partial_vm^-
=a\,D_AD_BM_-^{AB}
+b\,M^-_{AB}M_-^{AB}
\]

at `I-`.

Status: `KNOWN_THEOREM` up to conventional values of `a,b`.

Suppose one tries the exact all-order odd rule

\[
D(v)=-\mathcal A^*C(-v),
\qquad
m^-(v)=-\mathcal A^*m^+(-v).
\]

Then

\[
M(v)=+\mathcal A^*N(-v).
\]

The transformed future equation gives a quadratic term `-b N^2`, while the past equation requires `+b N^2`.

Therefore, for nonzero news,

\[
\boxed{
D=-\mathcal A^*C\circ(-v),
\quad
m^-=-\mathcal A^*m^+\circ(-v)
}
\]

cannot be an exact solution map of the ordinary Bondi vacuum equations.

Status: `REFUTED` for the universal all-order odd geometric mass-aspect map.

This is a genuine boundary version of the project's repeated warning that the linear Janus sign cannot be promoted blindly to every nonlinear component.

## 8. Perturbative parity through 3PM

Expand

\[
C=\sum_{n\ge1}\epsilon^nC_n,
\qquad
m=\sum_{n\ge1}\epsilon^nm_n,
\]

and define the folded parity ansatz

\[
\boxed{
D_n(v)=(-1)^n\mathcal A^*C_n(-v),
}
\]

\[
\boxed{
m^-_n(v)=(-1)^n\mathcal A^*m^+_n(-v).}
\]

Then

\[
\boxed{
M_n(v)=-(-1)^n\mathcal A^*N_n(-v).}
\]

Status: `PROVED_HERE`.

### Order 1

The future constraint is

\[
\partial_um_1^+=aD_AD_BN_1^{AB}.
\]

The folded rules give

\[
D_1=-\mathcal A^*C_1,
\quad
M_1=+\mathcal A^*N_1,
\quad
m_1^-=-\mathcal A^*m_1^+,
\]

and the past constraint is satisfied identically.

Status: `PROVED_HERE`.

### Order 2

The future equation contains

\[
\partial_um_2^+
=aD_AD_BN_2^{AB}
-bN_{1AB}N_1^{AB}.
\]

The rules give

\[
D_2=+\mathcal A^*C_2,
\quad
M_2=-\mathcal A^*N_2,
\quad
m_2^-=+\mathcal A^*m_2^+.
\]

Then

\[
\partial_vm_2^-
=aD_AD_BM_2^{AB}
+bM_{1AB}M_1^{AB}
\]

is exactly the transformed future equation.

Status: `PROVED_HERE`.

Thus the positive news-square term **forces the second-order Bondi mass/shear correction to be even**, consistent with the previously derived hard 2PM common parity.

### Order 3

At cubic order the flux term contains the cross product

\[
N_1\cdot N_2.
\]

Since

\[
M_1=+\mathcal A^*N_1,
\qquad
M_2=-\mathcal A^*N_2,
\]

the incoming cubic flux cross term acquires a minus sign. Together with

\[
M_3=+\mathcal A^*N_3,
\qquad
m_3^-=-\mathcal A^*m_3^+,
\]

the past Bondi constraint again matches the transformed future equation.

Status: `PROVED_HERE`.

Therefore the alternating metric parity

\[
\boxed{(-1)^n}
\]

is compatible with the Bondi mass constraint through 3PM.

An all-order proof for the full Bondi-Sachs hierarchy is `CONJECTURE`.

## 9. Own-future versus folded time

On the folded base, the minus future null infinity is represented by the plus-oriented `I-` coordinate `v`.

The intrinsic future-directed parameter of the antichronous minus sheet is

\[
\boxed{u_-:=-v.}
\]

Status: `PROVED_HERE` as an orientation convention.

The incoming positive-flux balance

\[
\frac{dE_B^-}{dv}=+\mathcal F^-
\]

then becomes

\[
\boxed{
\frac{dE_B^-}{du_-}=-\mathcal F^-.
}
\]

Status: `PROVED_HERE`.

Hence each sheet, when described with its **own future-directed null time**, obeys the ordinary positive-norm Bondi mass-loss law.

This is the null-boundary analogue of the earlier quadratic result

\[
\text{negative folded }P^0\neq\text{negative own-future kinetic energy}.
\]

## 10. Geometric Bondi mass aspect versus oriented Janus charge

The previous sections show that the geometric Bondi coefficients cannot all simply carry the JSG sign `-1`. Nonlinear positive flux forces even common pieces already at second order.

Therefore one must distinguish:

\[
\boxed{
\text{geometric Bondi mass aspect }m_B[g_\sigma]
}
\]

from

\[
\boxed{
\text{oriented/JSG energy-momentum charge readout }P^\mu_\sigma.
}
\]

Status: `PROVED_HERE` as a necessary distinction under the current assumptions.

The finite-dimensional reduced moment-map calculation already showed that opposite sheet orientation adds an extra minus sign to the oriented charge readout. The boundary calculation now shows why that distinction is not optional: identifying `P^0_-=-P^0_+` with a universal coefficientwise rule `m^-_B=-m^+_B` is incompatible with nonzero Bondi news.

Status: `PROVED_HERE`.

A full nonlinear formula expressing the JSG charge in terms of the Bondi/Wald-Zoupas charge on the two sheets remains `CONJECTURE`.

## 11. Memory parity

At first radiative order,

\[
D_1(v)=-\mathcal A^*C_1(-v).
\]

Define displacement-memory jumps

\[
\Delta C_1=C_1(+\infty)-C_1(-\infty),
\]

\[
\Delta D_1=D_1(+\infty)-D_1(-\infty).
\]

Then

\[
\boxed{
\Delta D_1=+\mathcal A^*\Delta C_1.
}
\]

Status: `PROVED_HERE`.

Thus the linear shear is odd under the folded pointwise readout, while the integrated memory is even because time reversal exchanges the endpoints.

This is another explicit example where charge/soft/boundary grading differs from instantaneous bulk-field grading.

## 12. BMS matching

Standard asymptotically flat GR admits, under appropriate regularity conditions at spatial infinity, an antipodal identification of the future and past BMS algebras and matching of their charges near `i0`.

Status: `KNOWN_THEOREM` under the hypotheses of the matching theorems.

The Born-Janus fold can use the same antipodal base map, but its physical charge readout additionally contains the fiber/orientation grading developed in the previous passes.

Status: `CONJECTURE` as a full nonlinear BMS realization.

At least on the finite Poincare translation/Lorentz subalgebra, the oriented moment-map construction already gives the JSG grading without spoiling the algebra.

Status: `PROVED_HERE` from the preceding derivation.

The full supertranslation/superrotation/soft sector is not yet closed.

## 13. Soft-sector caveat

The original Ashtekar-Streubel radiative phase space does not by itself contain every soft boundary mode used in modern BMS treatments; extended phase spaces add boundary shear/soft-news conjugate data subject to constraints.

Status: `KNOWN_THEOREM` in the modern extended radiative-phase-space literature.

Therefore the present anti-symplectic and positive-flux test is decisive for the hard radiative sector but is **not** yet a proof of soft/BMS consistency.

## 14. What passed and what failed

The following pass:

\[
\boxed{\text{positive news norm on both orientations}}
\]

`PROVED_HERE`;

\[
\boxed{\text{anti-symplectic future/past radiative fold}}
\]

`PROVED_HERE`;

\[
\boxed{\text{one radiative phase-space pair on the graph}}
\]

`PROVED_HERE`;

\[
\boxed{\text{Bondi constraint compatible with odd/even/odd metric parity through 3PM}}
\]

`PROVED_HERE`;

\[
\boxed{\text{ordinary own-future mass loss with positive flux on both sheets}}
\]

`PROVED_HERE`.

The following fails:

\[
\boxed{m_B^-=-\mathcal A^*m_B^+\circ(-v)\ \text{exactly at all nonlinear orders}}
\]

for nonzero news.

Status: `REFUTED`.

## 15. Strategic consequence

This boundary test does **not** kill the oriented fiber/Green route. Instead it strengthens a recurring structural lesson:

\[
\boxed{
\text{linear Janus oddness lives on the physical tangent, not on every nonlinear geometric coefficient.}
}
\]

The nonlinear Bondi equations themselves generate the required common/even pieces while preserving a positive radiative norm.

The remaining sharp boundary problem is now the **soft charge algebra**:

1. construct the extended radiative phase space including memory/zero modes;
2. lift the PT/deck + fiber map to those boundary modes;
3. compute the supertranslation moment map with the oriented sheet sign;
4. test whether the soft theorem/BMS Ward identity is preserved rather than sign-reversed incorrectly;
5. only then move to superrotations/angular momentum.

A failure of the supertranslation moment-map algebra would be a genuine soft-graviton no-go for this completion class.
