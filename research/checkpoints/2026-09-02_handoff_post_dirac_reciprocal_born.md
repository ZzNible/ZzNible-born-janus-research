# Born-Janus handoff checkpoint — post-Dirac reciprocal Born frontier

**Date:** 2026-09-02

This checkpoint supersedes earlier same-day handoffs for chat-resume purposes.

## Resume instruction

In a new chat, read this file first after the canonical repository headers (`STATUS.md`, claims/no-go/open_questions/derivation_log/architecture), then continue directly from **CURRENT FRONTIER** below. Do not rebuild the research history from scratch.

## Current strongest candidate

Preferred-foliation one-phase-space completion candidate:

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0,
\]

\[
\boxed{
q_-=u^8q_+,
\qquad
N_-=-u^{-4}N_+,
\qquad
\beta_-^i=\beta_+^i.
}
\]

`u` is the unique positive CMC-Yamabe midpoint factor in the chosen elliptically regular boundary class.

Overall candidate status: `CONJECTURE`.

## Established properties

- spatial readout exact involution: `PROVED_HERE`;
- full ADM readout exact involution because `u -> u^{-1}` on the minus side: `PROVED_HERE`;
- one diagonal spatial Diff: `PROVED_HERE`;
- linear scalar odd / TT even grading: `PROVED_HERE`;
- linear TT momentum odd: `PROVED_HERE`;
- determinant ratio `J=u^8`: `PROVED_HERE`;
- static Newtonian lapse sign `N_+=1+n -> |N_-|=1-n+O(n^2)`: `PROVED_HERE`;
- no explicit `pi_TT` dependence at any order because momentum enters `u` only through trace `K`: `PROVED_HERE`;
- exact nonlinear `K_-=-K` was dropped; it is obstructed on generic radiative maximal slices and underdetermines static maximal lapse;
- induced trace is
  \[
  K_-=u^4\left(-K+\frac{12}{N_+}\mathcal D_t\ln u\right).
  \]

## Born/exponential midpoint form

With

\[
\bar q=u^4q_+,
\qquad
\bar N=u^{-2}N_+,
\]

one has

\[
q_+=u^{-4}\bar q,
\quad q_-=u^4\bar q,
\]

\[
N_+=u^2\bar N,
\quad |N_-|=u^{-2}\bar N.
\]

Thus temporal and spatial logarithmic deviations reverse around one foliation-selected midpoint. Algebraic statement: `PROVED_HERE`; physical identification with Born/JSG: `CONJECTURE`.

## Cosmology status

Do not attempt to force exact published FLRW equations anymore.

For hyperbolic FLRW plus flow

\[
\dot a^2=1-s,
\quad s=\lambda a^{-n},
\quad n=1+3w,
\]

the candidate gives

\[
u^4=(1-s)^{-1},
\quad b=a/(1-s),
\quad N_-=-(1-s)N_+.
\]

With `N_+=1`,

\[
\frac{d^2b}{d\tau_-^2}
=
\frac{ns}{2a(1-s)^4}\left[(2n-3)+3(n+1)s\right].
\]

- dust `n=1`: opposite acceleration only for `s<1/6`; exact published dust is `REFUTED` for this candidate;
- radiation `n=2`: minus acceleration is positive for all `0<s<1`; published 2021 minus-radiation sign is `REFUTED` for this candidate.

More generally, any smooth lapse ratio `f(u)` calibrated to the static Newtonian sign has `f'(1)=-4` and therefore predicts leading acceleration

\[
\frac{d^2b}{d\tau_-^2}
=\frac{n(2n-3)}{2a}s+O(s^2),
\]

so the published radiation sign is impossible in the class `Yamabe spatial midpoint + smooth lapse depending only on u + static Newtonian calibration`. Status: `REFUTED`.

Interpretation: current candidate is a **corrected Janus completion candidate**, not a reproduction of all historical phenomenological FLRW prescriptions.

## Parent scalar constraint with matter

With ordinary positive matter Hamiltonians in each physical metric and the signed minus lapse, the parent scalar generator is

\[
H[N]=\int N\,\mathcal C_B,
\]

\[
\boxed{
\mathcal C_B
=\mathcal H_G
+\mathcal H_+^m
-u^{-4}\mathcal H_-^m[u^8q].
}
\]

There is **one and only one** parent lapse multiplier `N`. Since `u` is independent of `N`, variation of `N` gives one scalar constraint rather than solving for the lapse. Status: `PROVED_HERE`.

Spatial Diff remains first-class because `u` is a spatial scalar functional. Status: `PROVED_HERE`.

## Exact midpoint variation

\[
L_Y=-8\Delta_q+R[q]+\frac{10}{3}K^2u^4,
\]

\[
\delta u
=-L_Y^{-1}\left(D_q\mathcal Y[\delta q]+\frac43Ku^5\delta K\right).
\]

Therefore

\[
D_Ku|_{K=0}=0.
\]

For every pure TT momentum variation at fixed `q`, `delta K=0`, hence

\[
D_\pi u[\delta\pi_{TT}]=0.
\]

Status: `PROVED_HERE`.

## No direct TT kinetic ghost from matter

For

\[
\mathcal M_-=u^{-4}\mathcal H_-^m[u^8q],
\]

pure TT momentum variations satisfy

\[
D_\pi\mathcal M_-[\delta\pi_{TT}]=0,
\qquad
D_\pi^2\mathcal M_-[\delta\pi_{TT},\delta\pi_{TT}]=0.
\]

Thus the direct TT momentum Hessian is exactly the GR one at fixed configuration/matter variables. Status: `PROVED_HERE`.

This removes the earlier arbitrary-pressure `B[pi_TT,pi_TT]` instability mechanism.

## Explicit canonical KG law

For

\[
A=\frac{p_\phi^2}{2\sqrt q},
\quad
B=\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi,
\quad
C=\frac{\sqrt q}{2}m^2\phi^2,
\]

the minus contribution becomes

\[
\boxed{
\mathcal M_-^{KG}=u^{-16}A+B+u^8C.
}
\]

The spatial-gradient part `B` is exactly invariant under the combined spatial/lapse readout. Status: `PROVED_HERE`.

## Scalar Dirac pair and DOF

Use physical foliation

\[
\chi=K-\tau(t)\approx0.
\]

The scalar pair is `(C_B,chi)`.

The GR bracket has principal part `-Delta`. The new `D_qu` reaction contains `L_Y^{-1}D_qY`; since `D_qY` is order <=2 and `L_Y^{-1}` order -2, this is pseudodifferential order <=0. The `K` reaction is also lower order.

Hence

\[
\{\chi,C_B[N]\}
=-c\Delta N+\mathcal P_{\le0}N,
\quad c\neq0.
\]

Principal ellipticity is preserved. At Minkowski it reduces to `-Delta`; by perturbative/Fredholm stability it remains invertible for sufficiently small gravity+matter data in the chosen weighted AF class.

Status: `PROVED_HERE` locally under elliptic-small-data assumptions.

Therefore:

- 3 momentum constraints first-class;
- `(C_B,chi)` one second-class scalar pair;
- gravitational DOF count
  \[
  (12-6-2)/2=2.
  \]

Status: `PROVED_HERE` locally.

At leading quadratic order the TT Dirac brackets remain the GR ones because TT variables commute with the linear CMC condition. Status: `PROVED_HERE`.

## Important things NOT proved

Still open / `CONJECTURE`:

- global invertibility of the scalar Dirac operator for large pressure backgrounds;
- global reduced-Hamiltonian positivity;
- absence of nonlinear scalar/gradient instabilities;
- nonlinear TT/scalar mixing beyond leading York order;
- global existence/uniqueness of the Yamabe midpoint on all topologies/ends;
- full evolution consistency on large data;
- QFT vacuum/unitarity/soft-graviton consistency.

## CURRENT FRONTIER — resume here

The next highest-value calculation is **not another FLRW fit**.

Take a canonical KG background and compute explicitly the lower-order scalar Dirac correction generated by

\[
\boxed{\mathcal M_-^{KG}=u^{-16}A+B+u^8C.}
\]

Target questions:

1. On homogeneous/maximal and weakly inhomogeneous backgrounds, compute the modification of
   \[
   \{K,C_B[N]\}
   \]
   beyond the `-Delta N` principal part.
2. Determine whether positive-energy KG data can drive the scalar Dirac operator through a zero eigenvalue (loss of foliation/constraint rank).
3. Solve the constrained scalar response and inspect the reduced quadratic Hamiltonian for indirect negative TT or gradient terms.
4. If local positivity survives, compute the first nonlinear TT-scalar interaction induced by `D_qu` and compare its sign/structure with the GR cubic vertex and with JSG grading.
5. Only after this classical stability test should QFT be reopened.

Latest derivation commit before this checkpoint:

- `research/derivations/2026-09-02_parent_dirac_test_for_reciprocal_born_readout.md` — commit `4b9dba3b2bb6c1af6a462b31a96f3bfb85b76f7f`
- reciprocal Born lapse derivation — commit `67a0c8764dea56ff1cbc6090d6228f004230e494`
- exact-K composite lapse/no-go — commit `ceaf16e3cba3c178ac7671a1fd1550d2074b9365`

If the canonical ledgers have not yet been updated with these results, trust these timestamped derivation files for the newest frontier, then batch-sync the ledgers after the next significant stability pass.