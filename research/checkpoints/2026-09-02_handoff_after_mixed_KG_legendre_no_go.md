# Born–Janus checkpoint — post mixed-KG Legendre no-go

**Date:** 2026-09-02

This is the current restart point if the chat context is lost. Read this file first, then continue from `CURRENT FRONTIER` below. The canonical repository remains the source of truth.

## Current surviving architecture

- One gravitational phase space only.
- One parent spatial Diff group.
- Two physical metric readouts, not two independent Einstein metrics.
- Common TT/radiative graviton sector; scalar/Coulomb response reflected.
- Preferred foliation / scalar second-class pair remains the current local architecture.
- Explicit dependence of the spatial readout on `pi_TT` is excluded in the globally stable minimal branch; mean-curvature / scalar momentum channels remain the only plausible local momentum dependence.
- JSG charge grading remains `P^mu` odd, `J^{mu nu}` even; universal physical `-I` is abandoned.

## Major corrections in this chat segment

### 1. Separate minisuperspace decks are generic

An exact one-DOF dust or radiation reflection is locally easy in flow-box/Darboux coordinates. This does not validate a field completion.

The meaningful FLRW no-go is the two-era universality theorem: one regular matter-independent instantaneous `F(a,dot a)` cannot reproduce both published dust and internally consistent 2021 radiation flows near Milne.

### 2. CMC-Yamabe midpoint construction

A natural spatial scalar reflection was constructed:

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0,
\]

\[
q_-=u^8q.
\]

Locally where the elliptic midpoint is unique, this is spatial-Diff natural and an exact spatial involution. Linear grading: scalar odd, TT even, gauge even modulo Diff.

### 3. Reciprocal lapse candidate

The simple lapse midpoint

\[
N_-=-u^{-4}N
\]

gives the correct static weak-field lapse sign and avoids direct TT momentum dependence. However it is not an unconditional full spacetime involution, and its geometric CMC interpretation requires care.

### 4. Canonical trace K versus geometric mean curvature K

Once minus matter depends on `u[q,K]`, identifying `K` with the vacuum ADM trace momentum is inconsistent with simultaneously calling it the geometric mean curvature.

Correct geometric formulation introduces an auxiliary nonpropagating `K`:

\[
C_{ext}
=\frac13VK^2+3V^{1/3}-\Lambda VK-\mu M_-(V,K,\psi,p),
\]

with

\[
\dot V=-NVK,
\]

and

\[
\Lambda=\frac23K-\frac\mu V M_{-,K}.
\]

The auxiliary pair removes itself and keeps two gravitational DOF where the Legendre block is nondegenerate.

### 5. Simple reciprocal lapse rank loss

For `g(x)=-4x`, with `x=ln u`, the auxiliary Legendre block loses rank for ordinary potential-dominated canonical KG backgrounds at finite field strength. This refutes only the simple reciprocal-power candidate, not the entire lapse-midpoint class.

### 6. General lapse-midpoint class

Write

\[
N_-=-e^{g(x)}N,
\qquad x=\ln u,
\]

with

\[
g(-x)=-g(x),
\qquad g'(0)=-4.
\]

A pure-potential rank-loss zero can be avoided by nonlinear choices of `g`; an explicit diagnostic family is

\[
g_a'(x)=-14+10e^{-ax^2}.
\]

For this family the pure-potential Legendre factor has the exact form

\[
D_K^{(a)}(x)
=\frac23+
\frac{e^{4x}-1}{3}
\left[1-5e^{-ax^2}+ax\right].
\]

Numerical scans for `a=8,9,10,12,15,20` on `0<=x<=2` stayed positive. This is `NUMERICAL_EVIDENCE`, not a proof of global positivity.

### 7. Universal mixed-KG Legendre-rank no-go

This is the strongest new result.

For homogeneous canonical KG matter,

\[
T_A=e^{g-12x}A,
\qquad
T_C=e^{g+12x}C,
\]

and define `p=g'`. The corrected geometric scalar-constraint coefficients are

\[
d_A=5-\frac12p,
\qquad
d_C=-7-\frac12p.
\]

At the weak midpoint `p(0)=-4`:

\[
d_A(0)=7>0,
\qquad
d_C(0)=-5<0.
\]

Thus positive kinetic and potential KG energies enter the geometric scalar constraint with opposite signs near the midpoint.

The Legendre Hessian coefficients are

\[
Q_A=\frac14(p^2-22p+p'+120),
\]

\[
Q_C=\frac14(p^2+26p+p'+168).
\]

The key combination is

\[
S:=Q_Cd_A-Q_Ad_C
=-3(p^2+4p-p'-140).
\]

At the midpoint, oddness gives `p'(0)=g''(0)=0`, hence

\[
S(0)=420>0.
\]

For sufficiently small positive `x`, `d_A>0`, `d_C<0`, `S>0`. Parametrize positive KG states by

\[
z=r_A/r_C.
\]

The scalar constraint admits

\[
0\le z<z_{max}:=-d_C/d_A,
\]

and as `z->z_max^-`, both positive matter amplitudes diverge while their scalar-constraint contributions nearly cancel.

Along this constrained family the auxiliary Legendre factor tends to `-infinity`, while at pure potential it is positive for `x` sufficiently close to zero. Therefore by continuity there is a finite positive-energy mixed KG state with

\[
D_K=0.
\]

Hence:

\[
\boxed{
\text{uniform geometric auxiliary-K Legendre rank for all positive KG states}
=\texttt{REFUTED}
}
\]

for **every** regular matter-independent lapse-midpoint `g` satisfying the required weak-field jet.

This does not refute the small-geometry + small-matter perturbative theory. The bad states can require large matter amplitudes while the geometry remains close to the midpoint.

### 8. Midpoint K-sensitivity criterion

The mixed-KG no-go identifies the deeper culprit: the spatial midpoint's sensitivity to geometric `K`.

Define

\[
r:=K\partial_K\ln u.
\]

For a general midpoint, weak-field KG coefficients become

\[
d_A=-16r-1,
\qquad
d_C=8r-1
\]

because `g'(0)=-4`.

To eliminate the kinetic/potential opposite-sign cancellation mechanism, a necessary local condition is

\[
d_Ad_C\ge0,
\]

which gives

\[
\boxed{-\frac1{16}\le r\le\frac18.}
\]

The distinguished safest point is

\[
\boxed{r=0,}
\]

for which

\[
d_A=d_C=-1.
\]

The current vacuum CMC-Yamabe midpoint has

\[
r=-\frac12,
\]

far outside this safe interval.

Crucially, the linear Janus scalar reflection fixes `D_q u`, not `D_K u`. Therefore `r=0` at weak field is compatible with the required linear scalar sign.

## Current interpretation

The simple vacuum target

\[
R[\bar q]+\frac23K^2=0
\]

is mathematically natural but too K-sensitive for a universal gravity-only readout coupled to arbitrary canonical KG matter in the geometric auxiliary-K formulation.

The current best route is **not** to tune the lapse function `g` further. The stronger target is to modify the spatial/Born midpoint equation itself so that:

\[
K\partial_K\ln u=0+O(\text{higher order})
\]

near weak field while preserving the linear scalar reflection.

## Current frontier

Construct the minimal elliptic deformation

\[
\boxed{\mathcal Y_B[q,K,u]=0}
\]

of the Yamabe midpoint satisfying all of:

1. spatial-Diff naturality;
2. ellipticity and local uniqueness;
3. `D_q u` gives the already proved Janus scalar reflection;
4. weak-field K-sensitivity
   \[
   K\partial_K\ln u\in[-1/16,1/8],
   \]
   preferably zero;
5. no explicit `pi_TT` dependence;
6. two local gravitational DOF after auxiliary/Dirac reduction;
7. no mixed-KG Legendre cancellation for arbitrary positive canonical KG states, at least locally in geometry;
8. compatible static lapse sign and asymptotic charge matching;
9. then test FLRW pressure dynamics.

### First construction to test

Try a midpoint whose K-dependence is **higher order / saturated** rather than the exact vacuum `K^2` target. For example, do not assume a final form yet; derive the allowed scalar invariants and require that the derivative with respect to K vanishes at flat weak field while the derivative with respect to scalar curvature remains the one needed for reflection.

Avoid introducing a new propagating scalar. Any extra scalar quantity must be algebraic/elliptic/auxiliary and its Dirac count must be explicit.

## Latest relevant derivation files

- `research/derivations/2026-09-02_geometric_K_auxiliary_formulation_and_legendre_rank_loss.md`
- `research/derivations/2026-09-02_general_lapse_midpoint_function_and_rank_avoidance_family.md`
- `research/derivations/2026-09-02_universal_mixed_KG_legendre_rank_no_go.md`
- `research/derivations/2026-09-02_midpoint_K_sensitivity_design_criterion.md`

## Exact restart instruction

In a new chat say:

> Reprends Born-Janus depuis `research/checkpoints/2026-09-02_handoff_after_mixed_KG_legendre_no_go.md` dans le repo canonique. Continue exactement au CURRENT FRONTIER. Utilise la formulation avec K géométrique auxiliaire, pas le raccourci canonical-K. Ne tente plus de sauver le midpoint CMC-Yamabe `Rbar=-(2/3)K^2` en optimisant seulement le lapse `g`: le mixed-KG no-go est universel pour cette sous-branche. Cherche d'abord un midpoint elliptique Born à faible sensibilité K, idéalement `K d_K ln u=0` au weak field.