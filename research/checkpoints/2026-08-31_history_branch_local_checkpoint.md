# Born-Janus local checkpoint — history branch

**Date:** 2026-08-31

This file is a safety checkpoint consolidating several research passes that were intentionally developed locally before a full canonical sync. It does **not** replace `STATUS.md` or the ledgers; those should be updated in one grouped pass after the current history/two-boundary line is either strengthened or closed.

All important statements carry project statuses.

---

## A. Spectral pure-metric connection

The most general regular translation-invariant, SO(3)-covariant pure-metric right-inverse connection around the flat common background, allowing an arbitrary radial spectral dependence, can be written

\[
\omega_i(h;k)=
\frac{k^jh_{ij}-\frac12 k_i h}{k^2}
+t(k^2)\frac{k_i}{k^4}
\left(k^jk^lh_{jl}-k^2h\right).
\]

`PROVED_HERE`.

The previous constant-`t` quadratic Fourier certificate can be repeated with independent values of `t` at the finitely many squared momenta appearing in the test. One polarization block forces the value at the largest output momentum to be `-5/2`; rescaling the whole Fourier configuration then forces

\[
\boxed{t(x)=-5/2\quad\forall x>0.}
\]

A second independent polarization block is inconsistent with this constant value (its residual is nonzero). Therefore an arbitrary radial spectral multiplier does not rescue the pure-metric configuration-only readout.

**Status:** `REFUTED` under the flat, regular, translation/SO(3)-covariant pseudodifferential assumptions.

Interpretation: adding a single length scale, radial elliptic filter, or replacing constant `t` by `t(-Delta/mu^2)` is not enough.

---

## B. Ultralocal momentum/K dependence

Consider a regular instantaneous phase-space readout near flat space,

\[
q_-=
\delta+\Gamma h+L(K)+\frac12B(h,h)+C(h,K)+D(K,K)+O(3).
\]

### B1. Linear `K` dependence

SO(3)-covariance gives

\[
L(K)=aK+b\,\operatorname{tr}(K)\delta.
\]

Arbitrary-lapse normal-equivariance around the flat background forces `b=0`; a TT-background / nonconstant-lapse test produces a nonzero transverse physical residue from the remaining `aK` term, forcing `a=0`.

\[
\boxed{D_KF|_0=0.}
\]

**Status:** `PROVED_HERE` under the stated ultralocal regularity assumptions.

### B2. Mixed `hK`

The general isotropic ultralocal bilinear has coefficients multiplying

`hK+Kh`, `tr(h)K`, `tr(K)h`, `tr(hK)delta`, `tr(h)tr(K)delta`.

A TT / Hessian-lapse finite tensor test forces all coefficients visible on the hard TT sector to vanish.

\[
\boxed{C(h^{TT},K^{TT})=0.}
\]

**Status:** `PROVED_HERE`.

### B3. Quadratic `KK`

The general isotropic bilinear is

\[
D(K,L)=d_1(KL+LK)+d_2[tr(K)L+tr(L)K]+d_3tr(KL)\delta+d_4tr(K)tr(L)\delta.
\]

Normal-equivariance forces the genuinely TT-active `d1` and `d3` structures to vanish. The surviving `d2` contribution on a TT/background-lapse test is equivalent to the already-allowed scalar lapse reaction; trace terms vanish on hard TT.

Thus no new hard-TT repair is supplied by regular ultralocal quadratic `K` dependence.

**Status:** `PROVED_HERE`.

### B4. Combination with the two-matter mixed bracket

For two independent minimal matter sectors, the mixed HDA condition implies the momentum derivative kernel must commute with arbitrary lapse multiplications. Under the regular operator assumptions used in the project, this forces the stress-visible part of `D_PF` to be multiplication/order-zero.

**Status:** prior `PROVED_HERE` / standard commutant fact.

Combining this with B1--B3 closes the simple instantaneous momentum-dependent rescue at quadratic hard order.

**Status:** `REFUTED` under the combined assumptions.

---

## C. Dynamically transported vacuum deck

For a parent vacuum Hamiltonian flow `Phi_t` and an anti-symplectic seed involution `R0`, define

\[
R_t=\Phi_tR_0\Phi_{-t}.
\]

Then exactly

\[
R_t^2=I,\qquad R_t^*\Omega=-\Omega,
\]

and

\[
R_tz(t)=\Phi_tR_0z_0.
\]

**Status:** `PROVED_HERE`.

The multi-fingered/embedding version is

\[
R_i=U_{\tau i\leftarrow\tau i_0}R_{i_0}U_{i_0\leftarrow i}
\]

with

\[
R_jU_{j\leftarrow i}=U_{\tau j\leftarrow\tau i}R_i.
\]

**Status:** `PROVED_HERE`, conditional on the parent transport/groupoid being defined.

This evades the earlier hard five-graviton no-go because it is not a stationary reversing symmetry.

However the construction does not select `R0`; choosing the seed real/Lagrangian structure remains additional input.

**Status:** `PROVED_HERE` for non-selection; Born-to-seed selection remains `CONJECTURE`.

---

## D. Matter projectability obstruction for transported deck

For a full phase space with independent matter,

\[
\mathcal P=\mathcal P_G\times\mathcal P_+\times\mathcal P_-,
\]

a gravity-only transported deck requires projectability of the full flow onto a matter-independent gravitational map.

At the common background the linear matter source enters the momentum block and is compatible with the `(q odd, p even)` grading, so no 1PM contradiction occurs.

**Status:** `PROVED_HERE`.

At the first mixed order `h T`, a minimal KG source gives a contradiction. Writing the flat KG stress source as

\[
S_0^{ij}=a\delta^{ij}-\frac12v^iv^j,
\]

and testing the most general isotropic linear operator `A_h` that could intertwine the metric variation of the source, three KG configurations force mutually incompatible coefficients.

Therefore no universal gravity-only `A_h` exists for arbitrary KG matter states.

**Status:** `REFUTED` for a simply transported vacuum deck kept matter-independent at `O(hT)`.

---

## E. Genuine history readout vs instantaneous HDA

If

\[
g_-(t)=\mathscr F[z|_{\mathcal I_t}]
\]

depends genuinely on a portion of history not reconstructible from the instantaneous state `z(t)`, then `g_-(t)` and the associated matter Hamiltonian are not functions on the original instantaneous GR/Holst phase space.

Therefore the ordinary single-surface Hamiltonian bracket/HDA is not defined on that original state space.

**Status:** `PROVED_HERE`.

Thus

\[
\boxed{\text{genuine temporal memory}+\text{ordinary instantaneous HDA on the old phase space}}
\]

is `REFUTED`.

Possible exits: enlarge the memory state, factor the history through the instantaneous state, or move to a history/two-boundary formulation.

---

## F. Oriented advanced/retarded chain-rule toy mechanism

After folding the opposite time orientation to the parent description, a minus readout retarded in its own time appears advanced in the parent coordinate. For a linear history kernel `G_A`, the variational adjoint satisfies

\[
G_A^\dagger=G_R.
\]

Therefore an advanced folded minus readout can contribute a retarded term to the parent gravitational equation through the chain-rule adjoint.

**Status:** `PROVED_HERE` at the operator/toy level.

Same-sign matter actions plus the odd linear metric tangent still give

\[
T_+-T_-
\]

at 1PM.

**Status:** prior `PROVED_HERE`.

A nonlinear history readout beginning at quadratic order adds no new pole to the linear graviton propagator.

**Status:** `PROVED_HERE`.

A resonant forced history solution can exist with a secular term and no new homogeneous amplitude; therefore the stationary hard resonance no-go does not automatically refute a causal history reconstruction.

**Status:** `PROVED_HERE` in the forced linear toy model; extension to full GR remains `CONJECTURE`.

---

## G. Current issue discovered after the history toy pass

The causal toy argument by itself is insufficient to establish a **common one-surface Cauchy theory**.

If the folded minus readout is genuinely advanced,

\[
\frac{\delta g_-(t)}{\delta z(s)}\neq0
\quad\text{for some }s>t,
\]

then the minus matter equation at parent time `t` depends on future parent gravitational data. In its own reversed time orientation this is causal, but the plus and minus sectors cannot both be evolved forward from one common parent-time Cauchy surface using only instantaneous data.

**Status:** `PROVED_HERE` as a failure of a common Markov/Cauchy vector field.

This does **not** yet refute a two-boundary problem in which plus data are specified at one temporal end and minus data at the opposite end.

---

## H. Positive weak-coupling two-boundary toy theorem

Consider a finite interval and the first-order mixed-orientation system

\[
\dot u=Au+\epsilon Bv,
\]

\[
-\dot v=Cv+\epsilon Du,
\]

with boundary data

\[
u(0)=u_0,\qquad v(T)=v_T.
\]

It is equivalent to the integral equations

\[
 u(t)=e^{At}u_0+\epsilon\int_0^t e^{A(t-s)}Bv(s)ds,
\]

\[
 v(t)=e^{C(T-t)}v_T+\epsilon\int_t^T e^{C(s-t)}Du(s)ds.
\]

For bounded propagators on the interval and sufficiently small `|epsilon|`, the combined integral map is a contraction in the sup norm. Hence the mixed two-boundary problem has a unique solution with no extra homogeneous data beyond `(u0,vT)`.

**Status:** `PROVED_HERE` by Banach fixed-point theorem under the bounded/small-coupling assumptions.

This shows that opposite arrows do not by themselves make a coupled classical boundary-value problem mathematically incoherent.

It is **not** yet a proof for nonlinear GR, constraints, or an infinite interval.

Full Born-Janus two-boundary extension: `CONJECTURE`.

---

## I. Immediate next falsifiers

Before promoting the history/two-boundary branch, test:

1. whether the real quadratic Einstein advanced/retarded reconstruction can be written without a fixed-background gauge artifact;
2. whether the folded direct relation between the two *full physical metric histories* is necessarily time-symmetric when both are required to be vacuum Einstein solutions;
3. whether a one-parent local GR action plus an advanced minus readout produces a well-posed mixed two-boundary variational problem once the independent minus matter response is included;
4. constraint/gauge counting on a finite spacetime slab: one parent Diff, no second graviton, boundary data count, and possible corner modes;
5. only after 1--4, revisit Schwarzschild/Kerr and FLRW in the history formulation.

QFT remains paused.
