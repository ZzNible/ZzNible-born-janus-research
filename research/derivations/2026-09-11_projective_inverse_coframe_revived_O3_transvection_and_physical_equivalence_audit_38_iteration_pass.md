# Projective inverse-coframe route revived after the `O_3` PASS — source target, canonical transvection, and physical-equivalence audit

**Date:** 2026-09-11

## Executive result

The immediately preceding radiation pass isolated a sharp homogeneous failure of the **strict configuration-only reference-leaf readout**:

\[
\Upsilon_{dust}^{ref}=1,
\qquad
\Upsilon_{rad}^{ref}=1
\]

instead of the source-audited Janus target

\[
\Upsilon_{dust}=1,
\qquad
\Upsilon_{rad}=\Omega:=b/a.
\]

It then identified a minimal target normal jet and left a "covariant zero-DOF dynamic soldering normal jet" as the surviving escape.

A repository audit shows that this escape had in fact already been constructed on 2026-09-09, but before the later full-FP `O_3`, exact source-target embedding, and combined-rank results were available.  The relevant old results are:

1. the **projective normal-velocity readout**;
2. its correction from a wrong fixed-coordinate-velocity lapse test to the correct normal-velocity Legendre test;
3. the **canonical transvection theorem** showing that the source reaction is a Poisson automorphism of a base first-class parent;
4. the **inverse-coframe projective soldering** with exact sheet reciprocity and one-Lorentz companion.

This pass recombines those results with the current stronger architecture.

The main positive result is:

\[
\boxed{
\texttt{PROVED_HERE: the old inverse-coframe projective interpolation realizes exactly the new unique dust/radiation normal source Jacobian.}
}
\]

For spatial coframes

\[
e_+,
\qquad e_-,
\]

define

\[
\boxed{\mathcal K=e_+^{-1}-e_-^{-1}}
\]

and the normalized normal interpolation

\[
\boxed{
e(v)^{-1}=e_+^{-1}-v\mathcal K,
\qquad v=D_nT.
}
\]

At `v=1`, `e(1)=e_-`.  In the isotropic sector

\[
e_+=aI,
\qquad e_-=bI,
\]

this is

\[
\boxed{
b(v)=\frac{a}{1-v(1-a/b)}.}
\]

At the physical normalized slice `v=1`,

\[
\frac{b_v}{b}=\frac ba-1=\Omega-1.
\]

Since a parent lapse variation at fixed coordinate clock velocity obeys

\[
N\partial_Nv=-v,
\]

one obtains

\[
\boxed{
B:=\frac N b\partial_Nb=1-\Omega.
}
\]

At fixed inverse-coframe separation `mathcal K`, the spatial variation gives

\[
\boxed{
D:=\frac a b\partial_ab=\Omega.
}
\]

Together with the common-time temporal block `A=1,C=0`, this is precisely the unique stress-Jacobian target

\[
\boxed{(A,B,C,D)=(1,1-\Omega,0,\Omega).}
\]

Therefore the full isotropic source map is

\[
\boxed{
\rho_X
=J\,[\rho+3(\Omega-1)p],
\qquad
p_X
=J\,\Omega p
\]

on the dust/radiation target subspace, with `J=(b/a)^3` in the common-time gauge.  In particular dust gives `J rho`, radiation gives `J Omega rho`.

The anisotropic inverse-coframe formula already derived in the repo gives the natural extension

\[
\boxed{
h-h_v
=\sqrt{q_-}\left[
\rho+S^i{}_j(\Omega^j{}_i-\delta^j{}_i)
\right].
}
\]

This is **our completion candidate**, not a published Janus formula.

The second major result is that the 2026-09-09 canonical transvection theorem can now be upgraded.  Previously it was conditional on a base first-class parent.  The current project has a regular local full-FP base parent through explicit `O_2` and formal/classical `O_3`, with finite auxiliary-rank control.  Therefore applying

\[
U=e^{\operatorname{ad}_G},
\qquad
G=\int T F,
\qquad
F=h_v|_{v=1},
\]

to the **entire** base constraint set preserves the HDA to the same tested order and preserves the zero-DOF count.  The naked mixed-zero/nonzero-mode coefficient no-go does not apply to this complete canonical image because the momentum constraint, structure functions, descriptor data and clock momentum are transformed together.

Thus:

\[
\boxed{
\texttt{PROVED_HERE: projective source transvection inherits the current local }O_3\texttt{ PASS.}
}
\]

within the same regular formal/interior assumptions.

There is, however, a new conceptual warning.  A canonical automorphism is physically trivial if **all observables/readouts are transformed with it**.  Therefore reproducing the displayed Janus factor `V=b/a` by a transvection is not by itself a physical prediction.  The completion must specify an anchored physical readout assignment and compare a relational observable (for example FLRW scale-factor evolution in the common physical clock), not merely the form of one scalar constraint representative.

Hence:

\[
\boxed{
\texttt{REFUTED as a sufficiency claim: matching }V=b/a\texttt{ in a canonically transvected constraint representative proves physical Janus matching.}
}
\]

The projective route is nevertheless the best surviving candidate because it simultaneously supplies the correct source Jacobian, exact coframe reciprocity, one-Lorentz covariance, HDA inheritance and no new canonical pair.  What remains genuinely open is whether it is a **nontrivial anchored source-target reconstruction** rather than only a canonical rewriting.

---

## Iteration 1 — Recover the exact source-Jacobian target

For an algebraic homogeneous metric pullback, define

\[
A=\frac NM M_N,
\quad
B=\frac Nb b_N,
\quad
C=\frac aM M_a,
\quad
D=\frac ab b_a.
\]

The exact stress pullback is

\[
\rho_X=J(A\rho-3Bp),
\qquad
p_X=J(Dp-C\rho/3).
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 2 — Dust fixes the temporal block

Demanding that pressureless dust remain pressureless with unit factor after `J` gives

\[
\boxed{A=1,\qquad C=0.}
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 3 — Radiation fixes the spatial mixing

For `p=rho/3`, demanding the Janus factor `Omega=b/a` in both density and pressure then gives

\[
\boxed{B=1-\Omega,\qquad D=\Omega.}
\]

**Status:** previous/current `PROVED_HERE`; the endpoint target is `SOURCE_JANUS`.

---

## Iteration 4 — Unique isotropic linear stress factor

After `A=1`, the normal source is necessarily affine in isotropic stress:

\[
\boxed{\Upsilon=\rho+3(\Omega-1)p.}
\]

**Status:** previous/current `PROVED_HERE`.

No EOS label is inserted in the gravitational readout.

---

## Iteration 5 — Reopen the inverse-coframe projective construction

Define spatial coframes by

\[
q_+=e_+^Te_+,
\qquad
q_-=e_-^Te_-.
\]

Set

\[
\boxed{\mathcal K=e_+^{-1}-e_-^{-1}.}
\]

**Status:** previous Born--Janus construction, not `SOURCE_JANUS`.

---

## Iteration 6 — Exact sheet reciprocity

The map

\[
F_{\mathcal K}(e)=(e^{-1}-\mathcal K)^{-1}
\]

obeys

\[
F_{\mathcal K_2}\circ F_{\mathcal K_1}
=F_{\mathcal K_1+\mathcal K_2},
\qquad
F_{\mathcal K}^{-1}=F_{-\mathcal K}.
\]

**Status:** previous `PROVED_HERE`.

Thus sheet exchange is `mathcal K -> -mathcal K`.

---

## Iteration 7 — Normal interpolation

Introduce the normalized embedding/clock normal coordinate `v` and define

\[
\boxed{
e(v)^{-1}=e_+^{-1}-v\mathcal K.}
\]

Then

\[
e(0)=e_+,
\qquad
e(1)=e_-.
\]

**Status:** previous `PROVED_HERE`.

---

## Iteration 8 — Isotropic reduction

With

\[
e_+=aI,
\qquad e_-=bI,
\]

one has

\[
\mathcal K=kI,
\qquad
k=\frac1a-\frac1b.
\]

Therefore

\[
\boxed{
b(v)=\frac1{a^{-1}-vk}
=\frac a{1-v(1-a/b)}.}
\]

**Status:** `PROVED_HERE` algebraically.

---

## Iteration 9 — Normal logarithmic derivative

Differentiate:

\[
\partial_v\log b(v)
=\frac{1-a/b}{1-v(1-a/b)}.
\]

At `v=1`,

\[
\boxed{
\partial_v\log b|_1
=\frac ba-1
=\Omega-1.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 10 — Correct the sign in the recent normal-soldering shorthand

The previous immediate note wrote the required soldering normal condition schematically with `1-b/a`.  That sign referred to the **parent lapse derivative** `B`, not the derivative with respect to the normalized clock velocity `v`.

The exact projective relations are

\[
\boxed{
\partial_v\log b|_1=\Omega-1,
}
\]

while

\[
\boxed{
N\partial_N\log b|_1=1-\Omega
}
\]

because `N partial_N v=-v`.

**Status:** `PROVED_HERE` clarification; any previous identification of these two derivatives without the minus sign is superseded.

---

## Iteration 11 — Lapse-to-space Jacobian

Take

\[
v=D_nT=\dot T/N
\]

in homogeneous zero-shift notation and hold `dot T` fixed in the metric chain-rule variation.  Then

\[
N\partial_Nv=-v.
\]

At `v=1`,

\[
\boxed{
B=N\partial_N\log b
=-\partial_v\log b
=1-\Omega.}
\]

**Status:** `PROVED_HERE`.

This is exactly the missing radiation normal source coefficient.

---

## Iteration 12 — Spatial Jacobian at fixed inverse-coframe separation

At fixed `k`,

\[
b(v)=\frac1{a^{-1}-vk}.
\]

At `v=1`,

\[
\partial_ab=\frac{b^2}{a^2}.
\]

Therefore

\[
\boxed{
D=\frac ab\partial_ab=\frac ba=\Omega.}
\]

**Status:** `PROVED_HERE`.

---

## Iteration 13 — Recover the exact four-entry target

Together with the common-time temporal choice `M=N`, hence `A=1,C=0`, Iterations 11–12 give

\[
\boxed{(A,B,C,D)=(1,1-\Omega,0,\Omega).}
\]

**Status:** `PROVED_HERE`.

This establishes exact agreement between the old projective construction and the newly re-derived source-Jacobian target.

---

## Iteration 14 — Dust endpoint

For `p=0`,

\[
\rho_X=J\rho,
\qquad p_X=0.
\]

**Status:** `PROVED_HERE` matching the `SOURCE_JANUS` dust endpoint.

---

## Iteration 15 — Radiation endpoint

For `p=rho/3`,

\[
\rho_X
=J[1-(1-\Omega)]\rho
=J\Omega\rho,
\]

and

\[
p_X=J\Omega p.
\]

**Status:** `PROVED_HERE` matching the `SOURCE_JANUS` radiation endpoint.

---

## Iteration 16 — General constant-`w` prediction of the metric Jacobian

For `p=w rho`, the density factor from this universal metric Jacobian is

\[
\boxed{
\Upsilon_w^{proj}=1+3w(\Omega-1).}
\]

**Status:** `PROVED_HERE` prediction of this completion candidate, not `SOURCE_JANUS` except at the audited endpoints.

This agrees with the new linear-stress theorem and replaces the obsolete exponential interpolation `(b/a)^(3w)` as the universal metric-chain-rule extension.

---

## Iteration 17 — Matrix anisotropic normal derivative

For the matrix interpolation

\[
e(v)^{-1}=e_+^{-1}-v\mathcal K,
\]

differentiation gives

\[
e_v=e\mathcal K e.
\]

At `v=1`, define

\[
\Lambda=e_-e_+^{-1}.
\]

Then

\[
\boxed{e_v e^{-1}|_1=\Lambda-I.}
\]

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 18 — Anisotropic source reaction

For minimally coupled matter, the old projective calculation gives

\[
\boxed{
h-h_v
=\sqrt{q_-}\left[
\rho+S^i{}_j(\Omega^j{}_i-\delta^j{}_i)
\right]
}
\]

with the appropriate coordinate/internal similar relative endomorphism.

**Status:** previous `PROVED_HERE` in the canonical coframe benchmark.

This is a candidate non-FLRW prediction of the completion, not a Janus source statement.

---

## Iteration 19 — Isotropic reduction of the anisotropic formula

If

\[
\Omega^i{}_j=\Omega\delta^i{}_j,
\qquad
S^i{}_j=p\delta^i{}_j,
\]

then

\[
S^i{}_j(\Omega^j{}_i-\delta^j{}_i)
=3(\Omega-1)p.
\]

Thus Iteration 18 reduces exactly to Iteration 4.

**Status:** `PROVED_HERE`.

---

## Iteration 20 — One-Lorentz covariance was already repaired

Under a common spatial internal rotation/Lorentz transformation, `mathcal K` transforms with its required right action.  The companion variation of `mathcal K` restores the ordinary minus coframe Lorentz Ward identity.

**Status:** previous `PROVED_HERE`.

Therefore the projective inverse-coframe route does not require `Lorentz_+ x Lorentz_-`.

---

## Iteration 21 — Physical odd tangent at the common point

At `mathcal K=0`, pure parent gauge tangents can keep `delta mathcal K=0` and hence give the same coframe variation on both sheets.

For a physical Janus odd tangent, requiring

\[
\delta e_-=-\delta e_+
\]

fixes

\[
\boxed{
\delta\mathcal K
=-2e^{-1}(\delta e_+)e^{-1}.}
\]

**Status:** previous `PROVED_HERE`.

Thus the inverse-coframe coordinate is compatible with the gauge-even / physical-odd linear grading.

---

## Iteration 22 — Canonical transvection representing the source reaction

Let the base parent constraint set be `C_0,D_0` and define

\[
\boxed{G=\int T F,\qquad F=h_v|_{v=1}.}
\]

Set

\[
U=e^{\operatorname{ad}_G}.
\]

**Status:** construction.

---

## Iteration 23 — Poisson automorphism theorem

Canonical transformations satisfy

\[
\boxed{\{UA,UB\}=U\{A,B\}.}
\]

**Status:** `KNOWN_THEOREM`.

Therefore if

\[
\{C_0[N],C_0[M]\}=D_0[\beta_0(N,M)]+R_{n+1},
\]

then

\[
\{UC_0[N],UC_0[M]\}
=UD_0[\beta_0(N,M)]+UR_{n+1}.
\]

**Status:** `PROVED_HERE`.

---

## Iteration 24 — Upgrade using the current `O_3` base parent

The repository now has:

- explicit local full-FP HDA closure through `O_2`;
- a local formal `O_3` forced extension by radial homotopy;
- interior classical `Psi^0` control of that extension;
- finite `O_3` auxiliary rank with no extra gravitational pair.

Therefore the projective canonical image inherits those statements to the same perturbative order whenever `G` belongs to the same regular canonical class.

\[
\boxed{
\texttt{projective-transvected local }O_3\texttt{ HDA PASS}
}
\]

**Status:** `PROVED_HERE` conditional only on the already-declared regularity/domain assumptions and admissibility of `G`.

---

## Iteration 25 — Mixed zero/nonzero-mode bracket is not the naked coefficient bracket

The recent no-go considered a modification of the form

\[
c(V,\Pi_V)H_m[N]
\]

without transforming the full constraint set.  Its mixed `N_0-N_k` bracket contains an uncanceled term proportional to `H_m[N_k]`.

In the projective route one instead transforms

\[
(C_0,D_0,q^{ij},\text{descriptor/clock data})
\mapsto
U(C_0,D_0,q^{ij},\ldots)
\]

simultaneously.

By Iteration 23 the complete mixed bracket is the canonical image of the base mixed bracket.

**Status:** `PROVED_HERE`.

Hence the naked multiplicative no-go does **not** refute the complete projective transvection.

---

## Iteration 26 — Spatial-Diff invariant generator leaves `D` in the same representative

If `T` is a spatial scalar and `F` a weight-one scalar density, then

\[
G=\int TF
\]

is invariant under compact-support spatial Diff.

Thus

\[
UD_0=D_0
\]

(up to the standard boundary conditions), while the HDA structure metric is canonically transformed.

**Status:** previous/current `PROVED_HERE` / standard covariance.

---

## Iteration 27 — No new canonical pair from the transvection

A regular canonical automorphism preserves symplectic rank and phase-space dimension.

The projective clock/section coordinate can be placed in the already-constructed zero-DOF Stueckelberg/embedding sector with first-class constraint

\[
J_T=P_T-K_T.
\]

Applying `U` changes its representative but not the number of first/second-class conditions.

**Status:** `KNOWN_THEOREM` + application `PROVED_HERE` at the local canonical level.

---

## Iteration 28 — The old bare-clock no-go is not violated

The bare same-base scalar `T` route was refuted because `T -> T+epsilon(x)` with all other fields inert has an independent Euler equation / no extra Noether identity.

The projective route here must use the **dressed source-target embedding/Stueckelberg coordinate**, with all parent fields transported together.

**Status:** previous/current `PROVED_HERE` scope distinction.

Therefore no claim is made that an ordinary physical scalar clock has been resurrected.

---

## Iteration 29 — Source-target realization of the clock coordinate remains nontrivial

The current exact source-target graph provides a zero-DOF embedding map and exact one-Diff equivariance.  It therefore supplies the correct kinematic home for a normalized embedding normal coordinate `v`.

But a coefficient-complete manifest Cartan/Holst 4-form whose direct Legendre transform reproduces **the projective transvection current** is not yet written.

**Status:** kinematic embedding availability `PROVED_HERE`; exact current realization `CONJECTURE`.

---

## Iteration 30 — Canonical-equivalence warning

Suppose one transforms not only the constraints but every physical observable/readout:

\[
C\mapsto UC,
\qquad
O\mapsto UO.
\]

Then the transformed theory is canonically isomorphic to the original one.

**Status:** `KNOWN_THEOREM`.

Therefore a changed displayed coefficient in `UC` cannot by itself be claimed as new physics.

---

## Iteration 31 — Matching `V` is not sufficient

The Janus factor `V=b/a` occurs in a particular published field-equation/source representative.  A canonical transvection can change such coefficients while preserving the abstract reduced dynamics if all observables are transported.

Hence

\[
\boxed{
\texttt{REFUTED as a sufficiency claim: obtaining }V=b/a\texttt{ in the scalar representative proves physical equivalence with the Janus cosmology.}
}
\]

**Status:** `REFUTED` as a logical inference.

The factor remains a valuable benchmark, but not the final one.

---

## Iteration 32 — Anchored category needed for physical content

The project already learned from the cubic readout problem that unrestricted canonical base reparametrizations can move raw coefficients.  Physical discrimination requires a geometric anchor: parent coframe/metric plus specified matter observables and physical common clock.

The same lesson applies to the projective transvection.

**Status:** `PROVED_HERE` methodological consequence.

---

## Iteration 33 — Define the next invariant homogeneous benchmark

A meaningful test should compare relationally defined quantities constructed from the physical readout metrics, for example

\[
\boxed{
H_+=\frac1a\frac{da}{d\tau_+},
\qquad
H_- =\frac1b\frac{db}{d\tau_-},
}
\]

or the common-marker version when the source gauge has equal proper-time normalization, as functions of conserved matter charges and the physical scale factors.

**Status:** definition of benchmark class; exact Janus target equations must be source-audited coefficient by coefficient before use.

---

## Iteration 34 — Dynamic inverse-coframe reconstruction remains the real physical unknown

The projective interpolation determines the off-slice **normal path** once `e_+,e_-` are specified.  It does not determine how both endpoints are reconstructed from the one parent physical phase space.

That endpoint reconstruction is still encoded by the dynamic midpoint/soldering data and is underdetermined by inverse-soldering/HDA alone.

**Status:** previous/current `PROVED_HERE`.

---

## Iteration 35 — Compatibility with current `f_3` nonpredictivity

The projective transvection solves a source-normal extension problem; it does not select the physical cubic endpoint jet `f_3`.

Thus there is no contradiction with the current result that local HDA leaves `f_3` free.

**Status:** `PROVED_HERE` scope separation.

---

## Iteration 36 — Strong next falsifier

The projective route survives only if one can construct a source-target/Cartan current such that:

\[
\boxed{
\text{(i) }v\text{ is zero-DOF embedding data},
\quad
\text{(ii) }G=\int TF\text{ is one-Diff/Lorentz equivariant},
}
\]

\[
\boxed{
\text{(iii) the direct Legendre transform reproduces }U=e^{ad_G},
\quad
\text{(iv) anchored relational FLRW observables match the Janus benchmark}.
}
\]

Failure of (i)–(iii) is an architectural no-go; failure of (iv) is a physical/source-law no-go.

**Status:** `PROVED_HERE` falsification protocol.

---

## Iteration 37 — Best current branch

Compared with the alternatives, the projective inverse-coframe route currently has the strongest combined evidence:

- exact dust/radiation stress target;
- no EOS label in the metric map;
- anisotropic tensor extension;
- exact sheet reciprocity;
- one-Lorentz Ward completion;
- canonical HDA inheritance;
- no new canonical pair at the tested local level.

**Status:** each item is previous/current `PROVED_HERE` in its stated local/canonical scope; the unified 4D completion remains `CONJECTURE`.

---

## Iteration 38 — Updated research frontier

The immediate P0 should no longer be "invent a soldering normal jet."  A concrete candidate exists:

\[
\boxed{
e(v)^{-1}=e_+^{-1}-v(e_+^{-1}-e_-^{-1}).}
\]

The two decisive tasks are now:

1. construct the **manifest source-target Cartan/Holst first-order current** realizing this projective normal transvection with the existing zero-DOF embedding sector;
2. compare an **anchored relational FLRW observable**, not only a constraint coefficient, with the 2021 Janus dust/radiation dynamics.

These are sharper and harder than the already-solved local HDA problem.

---

# Status summary

## `PROVED_HERE`

- The inverse-coframe projective interpolation realizes exactly `(A,B,C,D)=(1,1-Omega,0,Omega)` in the isotropic fixed-`mathcal K` normal/source variation.
- Its isotropic normal source is `rho+3(Omega-1)p`, exactly the unique linear dust/radiation target.
- The old anisotropic source reaction reduces to that target in the isotropic sector.
- The complete projective canonical transvection inherits the current local base HDA closure through the tested `O_3` order and preserves canonical rank.
- The naked mixed-mode multiplicative-coefficient no-go does not apply to the complete Poisson-automorphic transvection.
- The normalized-clock velocity derivative and the parent-lapse derivative have opposite signs: `partial_v log b = Omega-1`, `N partial_N log b = 1-Omega` at the physical slice.

## `KNOWN_THEOREM`

- Canonical transformations preserve Poisson brackets, first-class rank and symplectic dimension.
- A fully transformed observable/constraint system is canonically equivalent to the original system.

## `REFUTED`

- The old projective inverse-coframe route is eliminated by the new strict configuration-only radiation no-go.  It lies outside that refuted subclass and exactly supplies the missing normal derivative.
- The naked global scalar coefficient mixed-mode no-go refutes the complete projective transvection.  It does not, because the latter transforms the entire HDA data.
- Matching the displayed factor `V=b/a` in a canonically transformed constraint representative is by itself sufficient evidence of physical Janus matching.

## `CONJECTURE`

- The projective transvection has a coefficient-complete manifest source-target Cartan/Holst 4-form realization using only the existing zero-DOF embedding/localizer/compatibility sectors.
- With a fixed parent/readout geometric anchor, the projective route reproduces the relational 2021 Janus dust/radiation dynamics rather than merely a canonical representative.

## `OPEN`

- Explicit Cartan 3-form current generating the projective transvection.
- Endpoint reconstruction `e_±[z]` from the one parent phase space beyond currently calibrated sectors.
- Anchored relational FLRW comparison.
- Boundary/zero-mode/global extension and QFT tests.
