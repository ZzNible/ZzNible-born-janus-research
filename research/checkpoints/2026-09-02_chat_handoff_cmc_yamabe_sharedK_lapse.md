# Born-Janus handoff checkpoint — CMC-Yamabe + shared-K lapse

**Date:** 2026-09-02

Purpose: allow an immediate continuation in a new ChatGPT discussion if the present discussion hits its context limit. This checkpoint is deliberately self-contained enough to identify the exact frontier, while the canonical ledgers remain the long-term source of truth.

## Repository

Canonical private repo:

`ZzNible/ZzNible-born-janus-research`

Before continuing in a new discussion, read in this order:

1. `STATUS.md`
2. `docs/claims_ledger.md`
3. `docs/no_go_ledger.md`
4. `docs/open_questions.md`
5. `docs/derivation_log.md`
6. `docs/architecture.md`
7. this checkpoint

Because several late results have been saved as derivation notes faster than the canonical ledgers have been batch-updated, also read the recent derivations listed below.

## Current research discipline

Every important claim must have exactly one status:

`PROVED_HERE`, `KNOWN_THEOREM`, `SOURCE_JANUS`, `NUMERICAL_EVIDENCE`, `CONJECTURE`, `REFUTED`.

Do not convert conjectures into results. Distinguish published Janus from our completion.

The current minimal architecture remains:

\[
\boxed{
\text{one gravitational phase space}
+\text{two composite physical metric readouts}
+\text{two independent matter sectors}
+\text{one spatial Diff group}
+\text{preferred physical foliation}
}
\]

The scalar Hamiltonian constraint is paired second-class with the foliation condition; the three spatial momentum constraints remain first-class. Local gravitational DOF count is 2 in the quadratic flat analysis.

## High-confidence surviving results

### 1. JSG grading is not a universal `-I`

Primary JSG source gives under PT:

\[
P^\mu\to-P^\mu,
\qquad
J^{\mu\nu}\to J^{\mu\nu}.
\]

Status: `SOURCE_JANUS`.

Therefore all older no-gos assuming every physical gravitational tangent is odd are scoped only to that stronger universal-antipode completion.

### 2. Preferred-foliation branch

A physical CMC/maximal foliation can convert the scalar Hamiltonian constraint into a second-class pair `(C_J,chi)` while leaving 2 local gravitational DOF.

Status: `PROVED_HERE` locally/quadratically.

Correct relative lapse parameterization of the parent scalar multiplier can preserve the scalar constraint, e.g. an affine pair `N_+=1+f(alpha)`, `N_-=1-f(alpha)` with `f' != 0`; `tanh alpha` is a positive-ratio example.

Status: `PROVED_HERE`.

### 3. Common TT / odd constrained scalar

Flat linear mixed grading leaves TT radiation common and reflects constrained scalar/Coulomb response. It reproduces the Newtonian opposite acceleration sign with one potential and no second graviton.

Status: `PROVED_HERE` at linear level.

The same-sign matter chain rule then gives TT source **sum**, not the full published Janus tensor difference. Therefore this is a new completion branch, not the exact published full-tensor field equation.

Status: `PROVED_HERE` / published full difference `SOURCE_JANUS`.

### 4. Momentum dependence

Generic explicit dependence of the metric readout on `pi_TT` is dangerous: the quadratic readout Hessian contracted with arbitrary KG stress can drive the TT kinetic coefficient negative. Global positivity for all canonical KG backgrounds forces the `TT x TT` momentum Hessian to vanish.

Status: `PROVED_HERE` under the global-stability requirement.

Mean curvature `K` is special because

\[
D_\pi K[\delta\pi^{TT}]=0.
\]

Thus a readout class

\[
q_-=\mathscr F[q,K;\mathfrak b]
\]

is exactly insensitive to TT momentum at fixed `q` and is the current minimal momentum-dependent class.

Status: safe-channel statement `PROVED_HERE`; existence of a full completion `CONJECTURE`.

### 5. FLRW reduced results

Separate dust and radiation one-DOF decks exist, but this is generic for regular 1-DOF Hamiltonians and is not strong evidence by itself.

Status: `PROVED_HERE` + `KNOWN_THEOREM`.

More importantly, **no single regular EOS-independent instantaneous**

\[
b=F(a,\dot a)
\]

intertwines both the published physical dust branch and the internally consistent 2021 radiation branch near Milne.

Status: `REFUTED` as a universal exact two-era deck.

The 2021 radiative field equations imply

\[
a^3\ddot a=\chi E/3,
\qquad
b^3\ddot b=-\chi E/3,
\]

while the 2025 preprint prints `a a'' = const` with the same radiative conserved `E`; literal equivalence is refuted. Likely missing `a^2` is only a conjectured typo.

### 6. Local-natural exact-dust obstruction

Exact dust reflection is easy in reduced flow-box variables, but a finite-jet, spatially natural, scale-free, `C^1` field readout through flat-slice Minkowski cannot reproduce the exact dust deck.

Status: `REFUTED` under these assumptions.

Even with a fixed length, the exact-dust FLRW jet has logarithmic behavior incompatible with a `C^1` finite-jet extension to `(R,K)=(0,0)`.

Status: `REFUTED` under local finite-jet assumptions.

This does **not** refute a spatially nonlocal/global synchronization-based readout.

## Current strongest constructive object: CMC-Yamabe midpoint reflection

Recent derivation:

`research/derivations/2026-09-02_cmc_yamabe_midpoint_scalar_reflection_and_flrw_test.md`

At fixed CMC scalar `K`, define the conformal midpoint `bar q=u^4 q` by

\[
-8\Delta_q u+R[q]u+\frac23K^2u^5=0,
\]

so that

\[
R[\bar q]= -\frac23K^2.
\]

Then define

\[
\boxed{\mathscr R_K(q)=u^8q.}
\]

Locally where the elliptic midpoint is unique:

- `R_K^2=I` exactly;
- it is spatial-Diff equivariant;
- TT and gauge tangents are even on a constant-curvature midpoint;
- constrained conformal scalar is odd;
- `D_pi R_K[pi_TT]=0` exactly because the momentum dependence is only through `K`;
- at flat `K=0`, the linear action agrees with the desired scalar reflection modulo spatial gauge.

Statuses: `PROVED_HERE` under elliptic uniqueness/function-space assumptions.

It does not exactly flip the nonlinear Hamiltonian residual; the scalar sign is exact only at tangent/leading forced order.

Status: `PROVED_HERE` for that limitation.

For time-symmetric vacuum `K=0`, scalar-flat data are fixed by this local reflection, so it does not by itself implement Schwarzschild `M -> -M`. Separate global Poincare-charge matching remains required.

Status: `PROVED_HERE`.

## FLRW of CMC-Yamabe midpoint

For hyperbolic FLRW plus data with `N_+=1`,

\[
q_+=a^2\gamma_{-1},
\qquad
K=-3\dot a/a,
\]

the midpoint equation gives

\[
u^4=1/\dot a^2,
\]

and hence

\[
\boxed{b=a/\dot a^2.}
\]

Status: `PROVED_HERE`.

With a common coordinate time this gives the **same**, not opposite, sign of acceleration for the dust/radiation physical plus branches. Therefore it does not reproduce the published Janus common-time cosmology.

Status: exact published common-time benchmark `REFUTED`.

## NEWEST RESULT: shared-K lapse flips the proper-time acceleration

Newest derivation:

`research/derivations/2026-09-02_cmc_shared_K_lapse_flip_in_flrw.md`

Let

\[
v=\dot a,
\qquad
v^2=1-s,
\qquad
s=\lambda a^{-n},
\qquad
n=1+3w>0.
\]

The CMC-Yamabe spatial readout is

\[
b=a/v^2=a/(1-s).
\]

If the two physical metric readouts share the **same physical mean curvature** `K`, then the minus lapse is fixed kinematically by

\[
-3\frac{\dot b}{N_-b}
=-3\frac{\dot a}{a},
\]

so

\[
\boxed{
N_-=rac{(\dot b/b)}{(\dot a/a)}=v\dot b
=\frac{1-(n+1)s}{1-s}.
}
\]

Status: `PROVED_HERE`.

Minus proper time satisfies

\[
d\tau_-=N_-dt.
\]

Then

\[
\boxed{\frac{db}{d\tau_-}=1/v}
\]

and

\[
\boxed{
\frac{d^2b}{d\tau_-^2}
=-\frac{ns}{2a[1-(n+1)s]}.
}
\]

Therefore on the future-oriented domain

\[
0<s<1/(n+1),
\]

one has

\[
\boxed{\ddot a>0,\qquad d^2b/d\tau_-^2<0.}
\]

Status: `PROVED_HERE` at reduced FLRW level.

This is a major constructive point: one **universal** spatial readout plus the **same physical K** gives opposite physical acceleration signs for dust and radiation without an EOS-dependent metric map. The EOS enters only via the plus evolution `n`.

It does NOT reproduce published Janus equations with one common chronological marker; it is a corrected completion with different physical lapses/readout proper times.

Status: `PROVED_HERE` scope distinction.

The minus lapse vanishes at

\[
s=1/(n+1),
\]

(dust `1/2`, radiation `1/3`), so this construction is currently only a local/late-time branch. Whether the zero is a JSG orientation transition or a fatal global obstruction is open.

Status: zero `PROVED_HERE`; interpretation `CONJECTURE`.

## Exact current frontier

Do **not** spend the next pass constructing another reduced FLRW deck.

The next decisive calculation is full 3+1 CMC lapse preservation with the composite minus readout. Start from the standard CMC evolution equation schematically

\[
\dot K
=-D^2N
+N\left(K_{ij}K^{ij}+4\pi G(\rho+S)\right)
+\beta^iD_iK
\]

(with signs checked against project convention).

Need determine whether one parent scalar/foliation system yields both:

1. the plus lapse-fixing equation;
2. the composite minus lapse whose FLRW reduction is
   \[
   N_-/N_+=H_b/H_a,
   \]

**without** imposing a second independent lapse equation or adding a scalar mode.

Specific tasks:

- derive `D_q R_K` and `D_K R_K` from the elliptic midpoint equation, including the adjoint operator;
- derive the time derivative `dot q_- = D_qR_K[dot q]+D_KR_K[dot K]`;
- reconstruct `N_-` from the ADM decomposition of `dot q_-` and test whether it is unique modulo the one common spatial shift;
- check preservation of the scalar second-class pair `(C_J,chi)`;
- test whether pressure matter introduces a dangerous denominator/kinetic sign before the FLRW lapse zero;
- verify the linear Minkowski limit `N_- = N_+ + O(h)` with the desired scalar lapse sign;
- only if this passes, revisit stationary Schwarzschild/Kerr global charge matching.

## Recent commits to read if needed

- `6a35ae963e424f1c7d9ab857f36f0d8c51aef077` — 10-charge York/JSG matching
- `c39bdb308cd0940b5318f6dbb41fab615daa5a37` — radiative source audit + FLRW deck
- `2083533872ee5038e2f30142000e791db4d625db` — 3+1→FLRW reduction/universality obstruction
- `a26d23b71f5e1f07b30cbafab57391f213af6c24` — two-era universal-readout no-go
- `486d5435f897b89e5f5e2eb191c1789ff252f128` — phase-space chain rule + dust regularity
- `3076ba7d76b60827ebe143b7baa6c144ee9ac63f` — quadratic jet / K safe channel
- `bf0c40c58381cfd255ac1bb2401bc4ac694fbf26` — exact dust regularity/scale analysis
- `f67322c2d32bbf2d00b008ce5c91e7cd39100388` — local-natural no-go / minisuperspace genericity
- `4bb68f59042748eae2d154c23fbd9c54d32e286d` — CMC-Yamabe midpoint scalar reflection
- `a8f5c755c050ada41b8adff3747b7cfb4143796c` — shared-K lapse / proper-time acceleration flip

## Canonical ledgers

The canonical STATUS/claims/no-go/open-questions/derivation-log files have **not yet been fully batch-updated** with all of the September 1-2 results. The derivation files and this checkpoint are therefore authoritative for the most recent frontier until that batch sync is done.

A future new chat should first read the canonical ledgers, then this checkpoint, then the two newest derivations. It should not reconstruct the entire history from conversation memory.
