# Separable two-matter 2PM no-go from stress polarization and principal symbol

**Date:** 2026-08-30

This pass strengthens `2026-08-30_two_matter_mixed_poisson_obstruction.md` by removing two avoidable loopholes from the previous argument:

1. the result no longer depends on the special conformal particular solution `c_ij=f delta_ij`;
2. the result is insensitive to arbitrary **gravity-only** lapse/shift descriptor reactions, because they can be eliminated by a stress-polarization argument at fixed matter energy/momentum densities.

The theorem is still conditional. It applies to a specific but important completion class:

- one standard reduced gravitational canonical pair;
- two independent matter sectors;
- a scalar generator separable in the two matter sectors, with no explicit `m_+ m_-` interaction;
- descriptor/pull-over coefficients depending on gravity/embedding variables but not on matter microstates;
- two physical metric readouts sharing a common 2PM correction;
- the 2PM physical readouts satisfy the vacuum Einstein scalar-constraint benchmark already imposed in this project;
- no additional matter-dependent Dirac-bracket deformation beyond the standard reduced canonical structure.

Within this class, the requirements of arbitrary independent matter HDA closure and the vacuum 2PM scalar constraint are incompatible.

This is the strongest classical no-go obtained so far against the **bare separable one-pair implementation**, but it is not yet a no-go against every possible one-phase-space completion. The surviving escapes are listed explicitly in Section 13.

All statuses follow the project vocabulary.

---

## 1. Canonical hard-bulk setup

Work locally on the reduced hard gravitational phase space with canonical fields

\[
\{Q_A(x),P_B(y)\}=\delta_{AB}\delta(x-y).
\]

The condensed index `A` denotes symmetric-tensor/polarization components after the already-understood gauge reduction.

Take the two spatial metric readouts through the first common nonlinear order:

\[
\boxed{
q_+=q_0+\epsilon Q+\epsilon^2 C_2[Q,P]+O(\epsilon^3),
}
\]

\[
\boxed{
q_-=q_0-\epsilon Q+\epsilon^2 C_2[Q,P]+O(\epsilon^3).
}
\]

**Status:** `CONJECTURE` as the completion ansatz; odd 1PM/common 2PM is prior `PROVED_HERE` on the tested branch.

Let

\[
A:=D_PC_2
\]

be the Fréchet derivative of the common configuration correction with respect to the physical gravitational momentum.

---

## 2. Induced equal-time readout brackets

To first order in the common correction,

\[
\boxed{
\Pi_{++}:=\{q_+,q_+\}_G=A^T-A,
}
\]

\[
\boxed{
\Pi_{--}:=\{q_-,q_-\}_G=A-A^T,
}
\]

and

\[
\boxed{
\Pi_{+-}:=\{q_+,q_-\}_G=A+A^T.
}
\]

Here transpose includes exchange of field indices and spatial arguments.

**Status:** `PROVED_HERE` by direct canonical expansion.

Thus the self-sheet induced bracket sees `Alt(A)` while the mixed sheet bracket sees `Sym(A)`.

---

## 3. General gravity-only descriptor reactions

Do **not** assume the simple clock-connection descriptor of the previous note.

Let the parent normal generator of matter sector `sigma` be the most general separable gravity-only pullback of its ADM matter constraints,

\[
\boxed{
C_\sigma[N]
=H_\sigma[\alpha_\sigma(z)N]
+D_\sigma[b_\sigma(z;N)],
}
\]

where

- `alpha_sigma` and `b_sigma` may be nonlocal functionals of the gravitational/embedding state;
- they are linear in the parent descriptor `N`;
- they contain no dependence on the matter microstate of either sector.

**Status:** definition of the theorem class.

The total scalar is assumed separable in matter:

\[
\boxed{
H_{tot}[N]
=H_G[N]+C_+[N]+C_-[N]+H_{gauge/emb}[N],
}
\]

with no explicit term depending jointly on `(m_+,m_-)`.

**Status:** assumption defining the separable class.

For minimally coupled scalar matter, the spatial-diffeomorphism density

\[
\mathcal D_i=\pi_\phi\partial_i\phi
\]

is metric-independent, while the gravitational variation of the scalar Hamiltonian is determined by the spatial stress.

**Status:** `KNOWN_THEOREM`.

---

## 4. Matter states with fixed constraint densities but variable spatial stress

For massless KG data at a point,

\[
\rho=\frac12(\Pi^2+|v|^2),
\qquad
j_i=\Pi v_i,
\qquad
v_i=\partial_i\phi.
\]

The spatial stress is

\[
S_{ij}=v_iv_j+\frac12\delta_{ij}(\Pi^2-|v|^2).
\]

**Status:** `KNOWN_THEOREM` / direct KG decomposition.

At fixed

\[
\rho=\rho_0>0,
\qquad
j_i=0,
\]

one may choose either

\[
\Pi^2=2\rho_0,\quad v=0,
\]

or

\[
\Pi=0,\quad |v|^2=2\rho_0,
\]

and in the second family vary the direction of `v`.

The corresponding stress differences span the trace direction and all tracefree symmetric directions locally.

Therefore the linear span of admissible stress differences at fixed `(rho,j)` is the full symmetric-tensor space.

**Status:** `PROVED_HERE` pointwise.

The same construction can be localized with smooth compact-support wave packets to the perturbative accuracy needed for the principal-symbol test.

**Status:** `PROVED_HERE` as a local benchmark construction.

---

## 5. Stress polarization removes arbitrary gravity-only descriptor reactions

For a fixed gravitational state, compare two plus-sector matter states `a,a'` with identical

\[
(\rho_+,j_+)
\]

but stress difference

\[
\Delta S_+=S_+^{a}-S_+^{a'},
\]

and independently two minus-sector states `b,b'` with identical

\[
(\rho_-,j_-)
\]

but difference `Delta S_-`.

Because the descriptor coefficients `alpha_sigma,b_sigma` depend only on the gravitational/embedding state, all terms in `d_z C_sigma` involving

- variation of `alpha_sigma` multiplied by the matter scalar density;
- variation of `b_sigma` multiplied by the matter momentum density;

are identical within each pair `a,a'` or `b,b'`.

**Status:** `PROVED_HERE`.

Take the **mixed second difference** of the scalar-scalar bracket,

\[
\Delta_+\Delta_-\{H_{tot}[N],H_{tot}[M]\}.
\]

Every term involving only one sector, gravity, or a gravity-only descriptor reaction cancels. The surviving contribution is exactly the cross variation of the metric-coupling stresses:

\[
\boxed{
\Delta_+\Delta_-\{H[N],H[M]\}
=
\left\langle
\Delta\mathcal E_+,
\big(N\Pi_{+-}M-M\Pi_{+-}N\big)
\Delta\mathcal E_-
\right\rangle.
}
\]

Here `Delta mathcal E_sigma` is proportional to `Delta S_sigma`.

**Status:** `PROVED_HERE`.

The target one-parent HDA right-hand side is a sum of gravitational and matter **momentum** constraints with a gravity-determined shift. Since `(rho,j)` were held fixed, its same mixed second difference vanishes.

**Status:** `PROVED_HERE`.

Therefore HDA closure for arbitrary independent matter states requires

\[
\boxed{
N\Pi_{+-}M-M\Pi_{+-}N=0
}
\]

on the full physical symmetric-stress subspace.

**Status:** `PROVED_HERE`.

This conclusion is independent of the detailed gravity-only lapse/shift pull-over.

---

## 6. Mixed bracket condition implies order-zero `Sym(A)`

Choose `M` to be a smooth plateau equal to one on the support of `N` and the stress variations. Then

\[
[N,\Pi_{+-}]=0
\]

for every smooth multiplication operator `N` on the local patch.

The commutant of all multiplication operators on local sections consists of order-zero multiplication operators (bundle endomorphisms at the same point), excluding boundary-distribution subtleties outside the compact-support patch.

**Status:** `KNOWN_THEOREM` / standard operator-algebra fact.

Hence

\[
\boxed{
\Pi_{+-}=A+A^T
\quad\text{is order-zero/ultralocal}
}
\]

on the tested physical stress space.

**Status:** `PROVED_HERE`.

---

## 7. Self-sector polarization implies order-zero `Alt(A)`

The same idea can be applied within one matter sector.

At fixed `(rho,j)`, the target matter momentum constraint is unchanged while the spatial stress varies over a full affine span.

The gravitational contribution to the self scalar bracket is quadratic in the stress through `Pi_{++}` (or `Pi_{--}`). Polarizing this quadratic functional over three/four stress choices with identical `(rho,j)` isolates the bilinear form

\[
\left\langle
\Delta\mathcal E_1,
(N\Pi_{++}M-M\Pi_{++}N)
\Delta\mathcal E_2
\right\rangle.
\]

**Status:** `PROVED_HERE` by ordinary quadratic polarization.

Closure for arbitrary such stress variations therefore gives

\[
\boxed{
N\Pi_{++}M-M\Pi_{++}N=0,
}
\]

and similarly for `Pi_--`.

Thus

\[
\boxed{
A^T-A
\quad\text{is order-zero/ultralocal}.
}
\]

**Status:** `PROVED_HERE`.

Combining Sections 6 and 7,

\[
\boxed{
A=D_PC_2
\quad\text{must itself be order-zero/ultralocal}
}
\]

on the physical momentum directions probed by the matter stress.

**Status:** `PROVED_HERE`.

---

## 8. Vacuum 2PM scalar constraint forces a non-order-zero momentum derivative

Now use the already established two-readout vacuum scalar benchmark around a time-symmetric flat background:

\[
q_\pm=\delta\pm\epsilon h+\epsilon^2c,
\qquad
p_-^{(1)}=p_+^{(1)}=p^{TT},
\]

with

\[
\boxed{
R^{(1)}[c]
=p^{ij}p_{ij}-R^{(2)}[h,h].
}
\]

**Status:** prior `PROVED_HERE`.

The linearized scalar-curvature operator is

\[
\boxed{
R^{(1)}[c]
=\partial_i\partial_jc^{ij}-\Delta c^i{}_i.
}
\]

**Status:** `KNOWN_THEOREM`.

Differentiate the 2PM constraint with respect to the physical momentum in an arbitrary compact-support direction `delta p`:

\[
\boxed{
R^{(1)}\big[A\,\delta p\big]
=2p^{ij}\delta p_{ij}.
}
\]

The right-hand side is a zeroth-order multiplication operator in `delta p`.

**Status:** `PROVED_HERE`.

---

## 9. Principal-symbol contradiction

Suppose, as forced by matter HDA closure, that `A` is order-zero:

\[
(A\delta p)_{ij}(x)
=A_{ij}{}^{kl}(x)\delta p_{kl}(x).
\]

Freeze the smooth coefficients at a point. The principal symbol of

\[
R^{(1)}\circ A
\]

at covector `k_i` is

\[
\boxed{
\sigma_2(R^{(1)}A)^{kl}(k)
=
\big(k_ik_j-k^2\delta_{ij}\big)A^{ij|kl}.
}
\]

For the operator to equal the zeroth-order map

\[
\delta p\mapsto2p:\delta p,
\]

its second-order principal symbol must vanish for every `k`:

\[
\boxed{
(k_ik_j-k^2\delta_{ij})A^{ij|kl}=0
\qquad\forall k,kl.
}
\]

**Status:** `PROVED_HERE`.

For each fixed input index pair `kl`, let `B_{ij}=A_{ij}{}^{kl}`. The identity

\[
k_i k_jB^{ij}=k^2\,\mathrm{tr}B
\]

for every `k` implies

\[
B=0.
\]

Proof: choose `k` successively along an eigenbasis of the symmetric part of `B`; every eigenvalue must equal the trace, so in three dimensions `lambda=3lambda`, hence `lambda=0`; the antisymmetric output part is irrelevant because `c_ij` is symmetric.

**Status:** `PROVED_HERE`.

Therefore

\[
\boxed{A=0.}
\]

But then

\[
R^{(1)}[A\delta p]=0
\]

cannot equal

\[
2p^{ij}\delta p_{ij}
\]

at a generic point with `p != 0`.

Contradiction.

Thus:

\[
\boxed{
\text{no order-zero }D_PC_2
\text{ can satisfy the 2PM vacuum scalar constraint for arbitrary TT momentum.}
}
\]

**Status:** `PROVED_HERE`.

This proof is independent of the choice of conformal/TT/longitudinal particular solution for `c`.

---

## 10. Main theorem

Combine Sections 5--9.

### Theorem

Under the assumptions of Section 1 and the separable gravity-only-descriptor class of Section 3, the following requirements are mutually inconsistent:

1. two independent matter sectors with arbitrary compact-support KG stress variations;
2. one standard reduced gravitational canonical pair;
3. no explicit cross-matter term in the scalar generator;
4. gravity/embedding-only descriptor pull-over;
5. common 2PM physical metric correction `C_2[Q,P]`;
6. the tested two-readout vacuum Einstein scalar constraint
   \[
   R^{(1)}[C_2]=P^2-R^{(2)}[Q,Q];
   \]
7. one-parent HDA closure for all matter states.

**Status:** `PROVED_HERE`.

Equivalently,

\[
\boxed{
\text{bare separable two-matter + one canonical gravity pair + 2PM Einstein readouts}
}
\]

is

\[
\boxed{\texttt{REFUTED}}
\]

within the stated class.

---

## 11. Why a general gravity-only pull-over does not save the theorem class

The crucial point is the stress-polarization construction.

A gravity-only lapse/shift reaction can generate terms involving the matter scalar density `rho`, momentum density `j_i`, and one spatial stress through phase-space differentiation.

However we compare matter states at fixed `(rho,j)` and take a **mixed second difference** between the two independent sectors. All such descriptor terms cancel, while the `Delta S_+ Pi_+- Delta S_-` term remains.

**Status:** `PROVED_HERE`.

Therefore the theorem does not depend on choosing `Phi=id`, on the simple clock-connection ansatz, or on ignoring state-dependent gravity-only descriptor reactions.

It fails only if the descriptor itself depends on the matter microstate in a way sensitive to `S_ij`, or if the scalar generator contains additional joint matter terms / a modified bracket.

---

## 12. First-order Holst interpretation

In the reduced Ashtekar-Barbero/Holst phase space, a readout algebraic in `(E,K)` with standard scalar matter leaves the fundamental gravitational symplectic form block-diagonal and standard, as established in the previous first-order pass.

**Status:** prior `PROVED_HERE` under its assumptions.

Therefore merely rewriting the same separable construction in first-order variables does not remove the theorem: after reduction to the physical canonical hard modes one again obtains one symplectic pair and the induced readout kernels above.

**Status:** `PROVED_HERE` as coordinate/canonical invariance of the argument.

A genuinely new first-order rescue must therefore change at least one assumption, for example by producing

- additional second-class constraints whose **Dirac bracket** changes the reduced matter-gravity Poisson structure;
- non-separable constraint-proportional matter terms;
- auxiliary nonpropagating variables that alter the canonical realization;
- or a different nonlinear readout that does not obey the tested individual vacuum Einstein scalar relation.

**Status:** `PROVED_HERE` as the logical escape classification; existence of such rescues is `CONJECTURE`.

---

## 13. Minimal hypotheses that can be changed

The theorem is intentionally diagnostic. To escape it, at least one of the following must change.

### Escape A — Matter-dependent descriptor / embedding map

Allow `Phi_sigma` to depend on spatial stress or other matter microstate data.

**Status:** `CONJECTURE`.

Cost: weakens the current geometric readout interpretation because the same gravitational Cauchy geometry no longer determines the sheet pull-over.

### Escape B — Non-separable scalar generator

Add an explicit joint term

\[
H_{cross}[m_+,m_-;z].
\]

**Status:** `CONJECTURE`.

Cost: generically changes the separate matter equations/geodesic principle. Constraint-proportional or otherwise dynamically trivial cross terms remain worth testing.

### Escape C — Matter-dependent reduced Dirac structure

Introduce auxiliary first-order variables/second-class constraints such that after elimination

\[
\{q_+,q_-\}_D
\]

has the required ultralocal property even though the naive Poisson kernel does not.

**Status:** `CONJECTURE`.

Cost: must prove no new propagating pair and preserve independent matter brackets/positivity.

### Escape D — Relax individual Einstein-vacuum readout constraints

Do not require both physical readouts to satisfy the standard vacuum scalar relation used in Section 8; instead only the parent constraint is fundamental and the second readout obeys a modified reconstructed equation.

**Status:** `CONJECTURE`.

Cost: this departs from the published Janus vacuum pair `S_+(g_+)=S_-(g_-)=0` and must be stated explicitly as a new completion rather than `SOURCE_JANUS`.

### Escape E — Add nonpropagating geometric auxiliaries

A soldering/embedding auxiliary with algebraic or pure-gauge constraints may modify the reduced bracket/generator while adding no physical DOF.

**Status:** `CONJECTURE`.

This is currently the least destructive remaining route if it can be realized explicitly.

---

## 14. Consequence for the research strategy

The old P0 question was

\[
\text{“can we find the right common }C_2\text{?”}
\]

The theorem shows that in the separable class this is the wrong question. No choice of `C_2` can simultaneously satisfy the matter-HDA ultralocality condition and the vacuum scalar momentum source.

The next useful problem is therefore categorical:

\[
\boxed{
\text{Can a nonpropagating first-order auxiliary/Dirac reduction alter the mixed readout bracket without coupling the two matter dynamics directly?}
}
\]

If the answer is no, the one-phase-space completion compatible with the published two vacuum Einstein equations is in severe trouble.

If the answer is yes, the auxiliary structure is no longer optional: its required Dirac-bracket correction is essentially fixed by the kernel that must cancel `D_PC_2`.

---

## 15. Verdict

The following completion class is now **REFUTED**:

\[
\boxed{
\begin{array}{c}
\text{one standard reduced gravity pair}\\
+\text{two separable minimally coupled matter sectors}\\
+\text{gravity-only descriptor pull-over}\\
+\text{common momentum-dependent 2PM readout}\\
+\text{both tested vacuum Einstein scalar readout constraints}
\end{array}
}
\]

**Status:** `REFUTED` under the theorem assumptions.

The smallest surviving modification to investigate is an **auxiliary, nonpropagating first-order soldering/embedding sector whose second-class reduction changes the mixed readout Dirac bracket while leaving exactly one gravitational physical phase space**.

That is the next falsifiable branch.