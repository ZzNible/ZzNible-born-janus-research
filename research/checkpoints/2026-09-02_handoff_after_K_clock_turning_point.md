# Born-Janus handoff — after K-clock turning-point analysis

**Date:** 2026-09-02

Use this file to resume the project if the chat context is lost. The canonical repository is `ZzNible/ZzNible-born-janus-research`.

## Current candidate

Preferred-foliation one-phase-space completion candidate:

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0,
\]

\[
\boxed{q_-=u^8q,\qquad N_-=-u^{-4}N,\qquad \beta_- = \beta.}
\]

`CONJECTURE` as a full theory.

The parent scalar constraint is

\[
\boxed{\mathcal C_B=\mathcal H_G+\mathcal H_+^m-u^{-4}\mathcal H_-^m[u^8q]\approx0.}
\]

One lapse `N` remains the unique scalar multiplier. Spatial Diff remains diagonal/first-class. Preferred scalar clock/foliation condition so far:

\[
\chi=K-\tau(t)\approx0.
\]

Near Minkowski, `(C_B,chi)` remains second-class and the grav DOF count is 2.

## Important proved properties

- The CMC-Yamabe midpoint reflection `q -> u^8q` is an exact involution where the elliptic midpoint is unique. `PROVED_HERE`.
- Linear grading: scalar/conformal mode odd; TT and spatial gauge even. `PROVED_HERE`.
- `u` depends on momentum only through trace/mean curvature `K`; hence `D_pi u[pi_TT]=0` and there is no direct TT kinetic Hessian correction from matter pressure. `PROVED_HERE`.
- Reciprocal lapse `N_-=-u^-4 N` gives the Newtonian opposite lapse sign at linear order and is regular at static `K=0`. `PROVED_HERE`.
- For homogeneous KG, the minus Hamiltonian becomes `u^-16 A + B + u^8 C`, with gradient term `B` exactly invariant. `PROVED_HERE`.
- The lapse-fixing operator keeps the GR elliptic principal symbol near vacuum. `PROVED_HERE`.

## FLRW / source caveats

- Separate dust/radiation exact minisuperspace decks are generic 1-DOF reflections and are not strong validation.
- No one regular instantaneous gravity-only `F(a,dot a)` reproduces both published Janus dust and 2021 radiation flows near Milne. `REFUTED`.
- The 2025 printed radiation equations are not algebraically equivalent to the internally consistent 2021 radiation equations with the same definitions. `REFUTED` for literal equivalence; typo diagnosis only `CONJECTURE`.
- Current reciprocal Born/Yamabe candidate is a **corrected completion**, not an exact reproduction of published Janus radiation.

## Homogeneous KG Dirac-rank result

For homogeneous hyperbolic CMC data define

\[
s=1-\frac{a^2K^2}{9},\quad 0<s<1.
\]

For minus-only positive-energy canonical KG backgrounds,

\[
\boxed{\mathcal G:=\{K,\mathcal C_B\}=\frac3{a^2}\left[1+\frac{s}{2}(3w_- -1)\right].}
\]

A zero occurs at

\[
\boxed{s_*=\frac2{1-3w_-}}
\]

inside `0<s<1` iff

\[
\boxed{w_-<-1/3.}
\]

Thus global use of `K` as the unique scalar clock fails on ordinary potential-dominated canonical KG backgrounds. This does **not** imply a TT ghost.

## Crucial correction from latest pass

At `mathcal G=0`, choose regular plus proper time `N=1`. Then for finite `a` and `s_*<1`:

\[
K^2=\frac{9(1-s_*)}{a^2},\qquad
u=u^4=\frac1{1-s_*},
\]

\[
N_-=-u^{-4}=-(1-s_*),\qquad
b=u^4a=\frac{a}{1-s_*}.
\]

All are finite and nonzero.

Therefore:

> `G=0` is not, by itself, a metric or curvature singularity.

`REFUTED` as an unconditional singularity claim.

Instead,

\[
\frac{dK}{d\tau_+}=\mathcal G,
\]

so at a nondegenerate root `K` has a turning point and ceases to be monotone. The divergence obtained when imposing `t=K` is the Jacobian singularity `d tau/dK ~ 1/G` of a bad clock coordinate.

`PROVED_HERE`.

Thus the exact result is:

\[
\boxed{\text{global use of }K\text{ as the unique preferred clock is REFUTED on these backgrounds.}}
\]

The spacetime readout candidate itself remains locally regular there.

## Current frontier

Determine whether the `G=0` surface is **purely a clock-section singularity** or hides a clock-independent dynamical pathology.

Minimal next test:

1. replace `K` locally by the homogeneous scale factor/volume as clock near the turning point, because
   \[
   da/d\tau_+=v,\qquad v^2=1-s_*>0;
   \]
   hence `a` is monotone there;
2. rewrite the reduced equations and both metric readouts using `a` as evolution parameter;
3. check whether all invariant responses remain finite;
4. if finite, generalize to field level: find a nearby transverse scalar clock/section and test whether the apparent `L_B^{-1}` susceptibility is section-dependent;
5. if a clock-independent invariant diverges, classify it as a genuine instability/no-go.

Do NOT yet call the KG rank-loss surface a physical singularity.

## Recent derivation commits, newest last

- `4bb68f59042748eae2d154c23fbd9c54d32e286d` — CMC-Yamabe midpoint scalar reflection and FLRW test
- `ceaf16e3cba3c178ac7671a1fd1550d2074b9365` — composite CMC lapse, JSG K parity, maximal-slice obstruction
- `67a0c8764dea56ff1cbc6090d6228f004230e494` — reciprocal lapse/Born spacetime readout candidate
- `4b9dba3b2bb6c1af6a462b31a96f3bfb85b76f7f` — local Dirac test of reciprocal Born candidate
- `41aa06e5d47174ea8591114986cbcdbb263d1a1b` — homogeneous KG scalar-rank loss
- `43e1b86da2a29d0b59ba2ededbec48df9747a80d` — K-clock turning point is not a metric singularity

## Resume instruction

In a new chat say:

> Reprends Born-Janus depuis `research/checkpoints/2026-09-02_handoff_after_K_clock_turning_point.md` dans le repo canonique, puis continue exactement au CURRENT FRONTIER. Ne réinterprète pas `G=0` comme une singularité physique avant le test avec un clock transverse.
