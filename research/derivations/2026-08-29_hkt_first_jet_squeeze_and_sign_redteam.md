# Sign red-team, first-jet naturality no-go, and the HKT squeeze

**Date:** 2026-08-29

This pass deliberately red-teams the two immediately preceding notes. It finds one overstatement in `2026-08-29_sign_lock_and_symplectic_legendre_test.md`, then derives a cleaner locality no-go and uses the Hojman–Kuchař–Teitelboim result to narrow the scalar-constraint search.

## 1. Correction: do not multiply a scalar-descriptor sign by an independent full-readout sign

The covariant parent action has the schematic form

\[
S=S_G[z]+S_m^+[g_+[z],\psi_+]+S_m^-[g_-[z],\psi_-].
\]

Its gravitational source is obtained once, by the full chain rule,

\[
\boxed{
\delta_z S_m
=(Dg_+)^\dagger T_+ +(Dg_-)^\dagger T_-.
}
\]

The ADM lapse, shift and induced-metric readouts are components of the same map `g_sigma[z]`. Therefore a sign appearing in the derivative of a sector lapse/normal descriptor cannot in general be treated as an additional independent sign multiplying an already-assumed full relation `Dg_-=-Dg_+`.

The formula used in the previous sign-lock note,

\[
\mathcal J=L^\dagger(c_+T_+-c_-T_-),
\]

with `c_-` interpreted simultaneously as an independent scalar-generator sign while `Dg_-=-L` was already imposed, double-counts the readout sign unless a special factorized ADM readout has first been established.

**Status:** `REFUTED` for that general sign-factorization claim.

### Linear countercheck

Around Minkowski, for a fixed physical perturbation decomposition,

\[
g_+=\eta+h,\qquad g_-=\eta-h,
\]

one has directly

\[
\delta S_m
=\frac12\int h_{\mu\nu}
\left(T_+^{\mu\nu}-T_-^{\mu\nu}\right)
\]

at 1PM. Decomposing `h_{mu nu}` into lapse/shift/spatial pieces does not create a second independent minus sign; it only decomposes the single Jacobian `Dg_-=-Dg_+` in that gauge-fixed tangent.

**Status:** `PROVED_HERE`.

This does **not** mean that the exact nonlinear descriptor pull-over has `N_-=-N_+` on every direction. Gauge directions are even and the exact pull-over is state-dependent. It means only that sign bookkeeping must be done from the full readout Jacobian or from a fully specified ADM decomposition, never by multiplying two signs introduced from the same readout.

## 2. First-jet naturality theorem

Let `F[g]` be a local Diff-natural symmetric covariant 2-tensor constructed from a Lorentzian metric and at most its first derivatives:

\[
F_{\mu\nu}(p)=F_{\mu\nu}
\big(g(p),\partial g(p)\big).
\]

Assume no additional tensor, foliation, preferred vector, connection independent of `g`, or boundary datum is supplied.

Choose Riemann normal coordinates at any point `p`. Then

\[
g_{\mu\nu}(p)=\eta_{\mu\nu},\qquad
\partial_\alpha g_{\mu\nu}(p)=0.
\]

Therefore at that point

\[
F_{\mu\nu}(p)=f_{\mu\nu}(\eta).
\]

Naturality under the linear Lorentz transformations preserving `eta` requires `f(eta)` to be a Lorentz-invariant symmetric bilinear form. The only such rank-2 tensor is a scalar multiple of `eta`:

\[
F_{\mu\nu}(p)=c\,\eta_{\mu\nu}.
\]

Because `p` was arbitrary and `F` is natural,

\[
\boxed{F[g]=c\,g.}
\]

If a common background is fixed by the readout, `F[\bar g]=\bar g`, then `c=1`, hence

\[
\boxed{DF_{\bar g}=+I.}
\]

It cannot realize the Janus physical tangent `-I`.

**Status:** `PROVED_HERE`.

### Consequence for `K` dependence

Extrinsic curvature `K_ij` is not a first-jet spacetime-natural tensor of `g` alone: it requires a choice of hypersurface/normal. Thus any physical readout containing `K` necessarily uses extra foliation/embedding/relational structure, or is only a gauge-fixed representation of a more covariant nonlocal object.

**Status:** `PROVED_HERE`.

This is stronger than merely saying that a particular local `K` ansatz fails: **no metric-only spacetime-covariant first-jet completion exists at all**.

## 3. Relation to the earlier projector no-go

The project had already proved that a regular Lorentz-covariant metric-only projector on the null cone cannot annihilate all gauge directions while retaining the two radiative helicities (`BJ-C081/BJ-C082`). It also proved that the hard common TT reconstruction is generically pseudodifferential (`BJ-C058/BJ-C059`).

Combining those results with the first-jet theorem gives the following locality squeeze:

\[
\boxed{
\text{local 0/1-jet metric readout}\;\Rightarrow\;\text{trivial},
}
\]

while

\[
\boxed{
\text{physical radiative grading/common TT}\;\Rightarrow\;
\text{reference/gauge + inverse differential operator or boundary/history data}.
}
\]

**Status:** `PROVED_HERE` from the listed results.

Thus the spatial York/TT projector is useful as a reduced chart and as a diagnostic of the required nonlocality, but it must not be promoted to a fundamental spacetime metric map by itself.

## 4. Hojman–Kuchař–Teitelboim constraint on what may be modified

Hojman, Kuchař and Teitelboim showed that, under their geometrodynamical assumptions — in particular a canonical spatial metric and momentum, the hypersurface-deformation algebra, the standard reshuffling action of spatial diffeomorphisms, ultralocality of the normal action on the configuration variable, reversibility/path-independence assumptions — the canonical gravitational generators are the ADM/Einstein ones (up to the standard allowed constants/conventions).

Primary reference:

S. A. Hojman, K. Kuchař, C. Teitelboim, *Geometrodynamics Regained*, Annals of Physics **96** (1976) 88–135, DOI `10.1016/0003-4916(76)90112-3`.

**Status:** `KNOWN_THEOREM`.

The theorem must not be overstated: it does not directly rule out every matter-dependent or nonlocal canonical theory, and it does not by itself analyze the Born–Janus two-readout construction.

## 5. Application to the current Born–Janus architecture

The preferred architecture already keeps one ordinary gravitational phase space and one parent Diff/HDA. Therefore the HKT result points in a useful direction:

\[
\boxed{
\text{do not search for an arbitrary new local pure-gravity scalar density.}
}
\]

Under the HKT assumptions, the pure-gravity parent constraint is canonically the GR one. The nontrivial Born–Janus content must instead live in

\[
\boxed{
\text{readout reconstruction}
+\text{descriptor pull-over}
+\text{matter chain rule}
+\text{Legendre/canonical reaction}
+\text{boundary/nonlocal structure}.
}
\]

**Status:** `PROVED_HERE` as a consequence of `KNOWN_THEOREM` plus the chosen one-phase-space assumptions.

This substantially narrows OQ-001: the unknown scalar constraint should be viewed as the **transported/corrected ADM moment map**, not as a second or unrelated gravitational Hamiltonian.

## 6. Conditional local no-go

Assume simultaneously:

1. one gravitational metric phase space with no extra physical field;
2. one standard parent HDA/Diff;
3. a second physical metric readout that is spacetime Diff-natural and local in the metric first jet;
4. a common background at which the physical Janus tangent requires `Dg_-=-Dg_+` on a nonzero physical block.

Then assumptions 3–4 contradict the first-jet naturality theorem, because the only such readout is `g_-=c g_+` and a common background fixes `c=1`.

Therefore this class is impossible.

**Status:** `REFUTED` for the stated class.

The minimal hypotheses available to relax are now explicit:

- allow spatial/spacetime nonlocality or boundary/history dependence;
- add nonpropagating relational/embedding structure;
- or abandon the one-metric HKT representation (which would reopen extra-DOF/ghost problems already encountered).

Given the rest of the project, the first option remains the minimal surviving route.

## 7. Revised interpretation of the Moser result

The previous Moser pass remains valid in its proper domain:

\[
\Omega_{BJ}=\Omega_0+\delta\theta_{mix}
\]

can be locally canonicalized when regular/nondegenerate, and first-class algebras transport under the symplectomorphism.

But Moser canonicalization does **not** turn a foliation-dependent or non-natural readout into a spacetime-natural one. Symplectic equivalence and Diff-natural reconstruction are independent requirements.

**Status:** `PROVED_HERE`.

Hence the actual obstruction is better written as a conjunction:

\[
\boxed{
\text{(i) symplectic/HDA compatibility}
\quad+\quad
\text{(ii) existence of a nontrivial equivariant readout}.
}
\]

The first is locally transportable; the second is where the locality no-go bites.

## 8. Most economical surviving target

The strongest surviving target is therefore not a local `K` polynomial. It is a **phase-space/boundary relational readout** whose gauge-fixed representation may contain York/TT inverses but whose full definition is equivariant.

A schematic target is

\[
\boxed{
\widehat g_\pm[z]
=C[z]\pm R[z],
}
\]

with

\[
DR|_{0,phys}=L,\qquad
D C|_{0,phys}=0,
\]

and with `C_2` split as

\[
C_2=C_{constraint}+C_{TT}+C_{soft/charge}.
\]

The first two blocks already have formal hard-mode constructions; the last requires boundary data. The full spacetime readout is then obtained by the geometric frame/deck lift rather than by declaring the spatial projector itself fundamental.

**Status:** `CONJECTURE` as the nonlinear completion target; the necessity of leaving the local first-jet class is `PROVED_HERE`.

## 9. Next falsifier

Do not spend another pass tuning local `K` tensors. The next discriminating calculation should test whether the **nonlocal quotient/boundary readout** can satisfy the normal HDA morphism beyond the already-passed first York/TT order.

Concretely, at the next order compute the curvature/commutator of the relational connection under two normal deformations and ask whether the residual is exactly a diagonal spatial Diff plus the known forced common `B_2`, or whether a compact-support physical TT residue remains.

A nonzero physical residue would be a sharp no-go for the current minimal nonlocal route.
