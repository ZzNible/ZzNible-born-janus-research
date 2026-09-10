# Kerr mixed midpoint through York--CMC and full phase-space spin-tangent scope correction

**Date:** 2026-09-10

## Executive result

This pass does two things that must be kept logically separate.

First, it transports the leading common Kerr spin coefficient through the actual nonlinear relative York--CMC section used by the current one-parent construction.  On the regular fixed-boundary/nonzero-mode FP patch, the mixed `Ma` coefficient is invisible to the relative section equation at that order, and therefore it does **not** force a new relative compensator:

\[
\boxed{y_{Ma}=0.}
\]

Status: `PROVED_HERE`.

Second, it corrects the scope of the previous Kerr/JSG tangent statement.  The exact two-parameter Kerr solution submanifold has no independent `a` metric tangent at Minkowski because `g(0,a)=eta`; there the even charge `J=Ma` indeed appears as a mixed jet.  But the **full asymptotically flat canonical phase space** is larger than the exact Kerr submanifold.  Standard ADM angular momentum has a nonzero linear differential at Minkowski on suitable momentum/extrinsic-curvature perturbations.  Therefore, if the JSG-even Lorentz charge is smoothly identified with standard ADM angular momentum near the vacuum, the full deck tangent must possess a nontrivial `+1` component on which `dJ` can act.

Thus

\[
\boxed{
\text{Kerr submanifold: no independent linear }\partial_a g\text{ at }M=0,
}
\]

but

\[
\boxed{
\text{full canonical/asymptotic phase space: a JSG-even }J\text{ with }dJ\neq0
\Rightarrow \text{ some deck-even tangent component.}
}
\]

Status: `PROVED_HERE` under the explicit smooth-identification assumption `J_JSG = J_ADM` on the asymptotically flat charge patch.

This does **not** imply a second graviton, a second metric configuration tangent, or a new canonical pair.  The even component may live in the momentum/boundary/asymptotic grading of the same one-parent phase space.

This scope correction matters because the already-proved local `O_2` HDA theorem assumes physical spatial readouts are configuration-only on the reduced gravitational slice.  The York--CMC **section/localizer** block passes the leading spin transport test, but a full HDA/Dirac PASS for a momentum-sensitive angular-momentum readout is not yet established.

The new P0 is therefore the explicit one-pair Holst/ADM momentum-dependent spin-readout bracket.

---

## 1. Kerr bidegree data in the common Kerr--Schild section

Use

\[
\lambda:=M,
\qquad
\mu:=a.
\]

The preceding Kerr--Schild expansion gives

\[
\boxed{
\begin{aligned}
g_+(\lambda,\mu)
&=\eta+\lambda A+\lambda\mu B
+O(\lambda^2,\lambda\mu^2),\\
g_-(\lambda,\mu)
&=\eta-\lambda A+\lambda\mu B
+O(\lambda^2,\lambda\mu^2),
\end{aligned}
}
\]

where

\[
\boxed{
A_{\mu\nu}=\frac2R\ell_{0\mu}\ell_{0\nu},
}
\]

and

\[
\boxed{
B_{\mu\nu}
=\frac2R
(\ell_{0\mu}p_\nu+p_\mu\ell_{0\nu}).
}
\]

Here

\[
\ell_{0\mu}=(1,x/R,y/R,z/R),
\qquad
p_\mu=(0,y/R^2,-x/R^2,0)
\]

in the orientation convention of the preceding note.

Status: previous/current `PROVED_HERE` from the standard Kerr--Schild representation.

There is no pure `mu` metric tangent:

\[
\boxed{
\left.\partial_\mu g\right|_{\lambda=0}=0,
}
\]

because

\[
g(0,a)=\eta
\]

for the exact Kerr family.

Status: `PROVED_HERE` from the `KNOWN_THEOREM` Kerr--Schild form.

The deck acts on this Kerr solution family as

\[
(\lambda,\mu)\mapsto(-\lambda,-\mu),
\]

so the linear `lambda A` coefficient is odd and the mixed `lambda mu B` coefficient is even.

Status: `PROVED_HERE`.

---

## 2. General mixed common-section invisibility theorem

Let

\[
\chi(g_+,g_-,y)=0
\]

be a smooth relative gauge-section equation around a common fixed point

\[
(g_+,g_-,y)=(g_0,g_0,0),
\]

with

\[
\chi(g,g,0)=0
\]

for every diagonal common representative in the local family.

Let the relative FP operator be

\[
\boxed{
M_0:=D_y\chi|_0.
}
\]

Assume `M_0` is invertible on the declared fixed-boundary/nonzero-mode patch.

Suppose the readout pair has the mixed expansion

\[
\boxed{
\begin{aligned}
g_+&=g_0+\lambda A+\lambda\mu B+O(2,\lambda\mu^2),\\
g_-&=g_0-\lambda A+\lambda\mu B+O(2,\lambda\mu^2),
\end{aligned}
}
\]

with **no pure `mu` variation** at `lambda=0`.

By the implicit-function theorem there is a unique local section coordinate

\[
y(\lambda,\mu)
=\lambda y_{10}+\mu y_{01}+\lambda\mu y_{11}+\cdots.
\]

Status: `KNOWN_THEOREM` for the implicit-function step under invertibility of `M_0`.

At `lambda=0`, both readouts are exactly `g_0` independently of `mu`.  Since `y=0` is the unique nearby section solution,

\[
\boxed{y_{01}=0.}
\]

Status: `PROVED_HERE`.

Now expand the section equation at coefficient `lambda mu`.  The only possible contributions are

\[
M_0y_{11}
+
D_{(g_+,g_-)}\chi[(B,B)]
+
D^2\chi[(\text{lambda first jet}),(\text{pure mu first jet})].
\]

But the pure `mu` first jet vanishes, so the last term is zero.  If the section functional is diagonal-common blind at first order,

\[
\boxed{
D_{(g_+,g_-)}\chi[(B,B)]=0,
}
\]

then

\[
M_0y_{11}=0.
\]

Invertibility gives

\[
\boxed{y_{11}=0.}
\]

Status: `PROVED_HERE`.

Notice that a nonzero `y_{10}` does not modify the conclusion.  Terms involving `y_{10}` and the common `B` carry degree at least `lambda^2 mu`, not `lambda mu`.

Status: `PROVED_HERE` by bidegree counting.

Therefore:

\[
\boxed{
\text{a common mixed coefficient cannot source the relative section compensator at the same bidegree}
}
\]

provided there is no lower pure tangent in the second parameter and the relative section is blind to diagonal common variations.

Status: `PROVED_HERE`.

---

## 3. Direct application to the nonlinear York--CMC localizer

The current relative spatial section functional is

\[
\boxed{
W^i
=q_-^{jk}\left(
\Gamma[q_-]^i{}_{jk}-\Gamma[q_+]^i{}_{jk}
\right),
}
\]

\[
\boxed{
\chi_i^V=-\frac12q^+_{ij}W^j.
}
\]

At the diagonal fixed point

\[
q_-=q_+=\bar q,
\]

so

\[
W^i=0.
\]

Take a common first variation

\[
(\delta q_+,\delta q_-)=(b,b).
\]

Then

\[
\delta\left(
\Gamma[q_-]-\Gamma[q_+]
\right)=0.
\]

The variation of the prefactors `q_-^{-1}` and `q_+` multiplies the background connection difference, which is already zero.  Hence

\[
\boxed{
D\chi_i^V[(b,b)]=0.
}
\]

Status: `PROVED_HERE`.

For the scalar section functional

\[
\boxed{
\chi^S=-\frac12(K_- - K_+),
}
\]

a common variation of the full metric/ADM data produces the same first variation of the two mean curvatures at the common point:

\[
\delta K_- = \delta K_+.
\]

Therefore

\[
\boxed{
D\chi^S[(B,B)]=0.
}
\]

Status: `PROVED_HERE`.

The hypotheses of Section 2 are satisfied for the Kerr `Ma` coefficient on the regular York--CMC FP patch.  Thus

\[
\boxed{
y_{Ma}=0.}
\]

Status: `PROVED_HERE`.

Equivalently:

\[
\boxed{
\texttt{REFUTED: the leading common Kerr spin midpoint necessarily forces a nontrivial relative York--CMC compensator at }O(Ma).
}
\]

This is a **section/localizer statement**, not yet a theorem about the full momentum-dependent parent HDA.

---

## 4. Explicit spatial part of the common Kerr spin coefficient

For the stated `z`-axis convention define

\[
n_i=\frac{x_i}{R},
\qquad
p_i=\frac{A_{ij}x^j}{R^2},
\]

where `A_ij` is the constant antisymmetric matrix satisfying

\[
p=(y/R^2,-x/R^2,0).
\]

Since `A_ij=-A_ji`, direct differentiation gives

\[
\boxed{
\partial_i p_j+\partial_jp_i
=-\frac{2}{R^2}(x_ip_j+x_jp_i).
}
\]

Status: `PROVED_HERE` on the exterior patch `R>0`.

The spatial Kerr mixed coefficient is

\[
B_{ij}
=\frac2R(n_ip_j+p_in_j)
=\frac{2}{R^2}(x_ip_j+x_jp_i).
\]

Therefore

\[
\boxed{
B_{ij}=-(\partial_ip_j+\partial_jp_i).
}
\]

Status: `PROVED_HERE`.

Hence the common spatial `O(J)` coefficient satisfies

\[
\boxed{
J B_{ij}=\mathcal L_\xi\delta_{ij},
\qquad
\xi_i=-Jp_i,
}
\]

on `R>0`.

Status: `PROVED_HERE` locally in the common Kerr--Schild exterior chart.

This is a **common parent spatial-Diff vertical term** locally.  It should not be promoted to a global pure-gauge theorem because `p_i` is singular at the Kerr source/ring extension and its asymptotic/boundary behavior matters.

Status: `PROVED_HERE` as scope control.

The mixed time-space coefficient is

\[
\boxed{
B_{0i}=\frac{2}{R}p_i,
}
\]

so

\[
\boxed{
(g_{0i})_{spin}
=\frac{2J}{R}p_i
=-\frac{2(\mathbf J\times\mathbf x)_i}{R^3}
}
\]

in the stated orientation convention.

Status: previous/current `PROVED_HERE`.

A stationary **purely spatial** common gauge transformation does not remove this `g_0i` coefficient.  Therefore the physical spin information is not erased by the verticality of the spatial `B_ij`; it resides in the gravitomagnetic/shift/extrinsic-curvature/asymptotic sector.

Status: `PROVED_HERE` in the stationary linearized exterior decomposition.

Moreover

\[
\partial^i\left(\frac{(\mathbf J\times\mathbf x)_i}{R^3}\right)=0
\]

for `R>0`, so the stationary linear spin shift is transverse there.

Status: `PROVED_HERE` by direct differentiation.

---

## 5. Scope correction: an even charge and the full tangent space

Let `D` be a smooth involution with fixed point `z_0` and tangent action

\[
\Gamma:=DD|_{z_0},
\qquad
\Gamma^2=I.
\]

Let `J` be deck-even:

\[
J\circ D=J.
\]

Differentiating at `z_0` gives

\[
\boxed{dJ\circ\Gamma=dJ.}
\]

Status: previous/current `PROVED_HERE`.

Decompose the tangent space into eigenspaces

\[
T_{z_0}\mathcal P
=T_+\oplus T_-,
\qquad
\Gamma v_\pm=\pm v_\pm.
\]

For `v_-` one has

\[
dJ[v_-]
=dJ[\Gamma v_-]
=dJ[-v_-]
=-dJ[v_-],
\]

hence

\[
\boxed{dJ[T_-]=0.}
\]

Status: `PROVED_HERE`.

Therefore, if

\[
dJ_{z_0}\neq0,
\]

then necessarily

\[
\boxed{T_+\neq\{0\}.}
\]

Status: `PROVED_HERE`.

The preceding Kerr note used the fact that on the exact Kerr submanifold parameterized by `(M,a)`, `dJ=0` at the Minkowski endpoint because

\[
J=Ma.
\]

That is correct **on that singular two-parameter solution submanifold**.  It does not determine `dJ` on the full asymptotically flat canonical phase space.

Status: `PROVED_HERE` as a scope correction.

---

## 6. Standard ADM angular momentum has a nonzero linear differential at Minkowski

For asymptotically flat ADM initial data, the angular momentum associated with an asymptotic rotational Killing vector `phi^i` has the standard surface form

\[
\boxed{
J[\phi]
=\frac{1}{8\pi G}
\lim_{R\to\infty}
\oint_{S_R}
(K_{ij}-Kq_{ij})\,\phi^i n^j\,dS
}
\]

up to the conventional normalization/sign choice.

Status: `KNOWN_THEOREM` for the ADM angular-momentum charge on its standard asymptotically flat domain.

At Minkowski,

\[
q_{ij}=\delta_{ij},
\qquad
K_{ij}=0.
\]

Differentiate the charge.  Variations of `q_ij`, `n^i`, and `dS` multiply the background momentum tensor and therefore vanish at first order.  The linear differential is

\[
\boxed{
\delta J[\phi]
=\frac{1}{8\pi G}
\lim_{R\to\infty}
\oint_{S_R}
(\delta K_{ij}-\delta K\,\delta_{ij})
\phi^i n^j\,dS.
}
\]

Status: `PROVED_HERE` from the standard ADM formula.

There exist asymptotically flat spin/momentum perturbations for which this surface integral is nonzero.  Therefore

\[
\boxed{dJ_{ADM}|_{Mink}\neq0}
\]

on the full canonical/asymptotic phase space.

Status: `KNOWN_THEOREM` in the standard ADM phase-space setting; the displayed first-variation statement is `PROVED_HERE`.

Assume now that the JSG Lorentz charge in the relevant asymptotic patch is smoothly identified with this ADM charge and obeys the Janus/JSG grading

\[
\boxed{J\circ D=J.}
\]

The grading itself is `SOURCE_JANUS`; the smooth identification with standard ADM angular momentum is an explicit completion assumption.

Combining with Section 5 gives

\[
\boxed{
T_+^{full}\neq\{0\}.
}
\]

Status: `PROVED_HERE` **conditional on the smooth `J_JSG=J_ADM` identification**.

Thus

\[
\boxed{
\texttt{REFUTED: a full asymptotically flat phase space with nonzero linear ADM angular momentum can have an entirely deck-odd tangent while }J\texttt{ is deck-even.}
}
\]

This is the correct scope correction to the previous phrase “an even charge does not require a separate `+1` tangent eigendirection.”  The safe replacement is:

\[
\boxed{
\text{an even charge need not define an independent metric-configuration tangent on a chosen solution submanifold,}
}
\]

but if its differential is nonzero on the **full** phase space, some full-phase-space even tangent component is mandatory.

Status: `PROVED_HERE`.

---

## 7. Why this does not create a second graviton

The decomposition

\[
T\mathcal P=T_+\oplus T_-
\]

is a grading of the **same parent phase space**.  A nontrivial `T_+` sector can occur in:

- canonical momentum/extrinsic-curvature directions;
- asymptotic/boundary charge directions;
- embedding/orientation data already carried by the parent quotient;
- a mixed grading between configuration and momentum variables.

It does not by itself imply a second independent pair

\[
(q^{(2)},p^{(2)}),
\]

nor a second Einstein--Hilbert/Holst kinetic term.

Status: `PROVED_HERE` as a logical distinction.

The current one-parent DOF count is therefore not contradicted by the necessary even spin tangent.

Status: `PROVED_HERE` at the level of DOF logic; realization in the final nonlinear readout remains `OPEN`.

---

## 8. York--CMC section/localizer PASS at `O(Ma)`

The preceding nonlinear localizer has regular FP operator

\[
M_{rel}\sim\operatorname{diag}(\Delta,-\Delta I_3)
\]

at the common flat fixed point, with no zero mode on the declared patch.

Status: previous `PROVED_HERE`.

Section 3 showed that the common mixed Kerr coefficient does not source the relative section coordinate at its first nonzero bidegree:

\[
\boxed{y_{Ma}=0.}
\]

Therefore no new section auxiliary datum is generated by the leading Kerr spin midpoint.

Status: `PROVED_HERE`.

The existing section-independence theorem says that changing between regular York--CMC/source-foliation sections changes the lifted readout only by a parent vertical displacement:

\[
P_H\,\delta_\tau\mathscr E_\sigma=0
\]

through the already-tested `O_2` patch.

Status: previous `PROVED_HERE` under the stated regular compact-support section assumptions.

Thus the **relative section/localizer block** passes the leading mixed Kerr transport test.

Status: `PROVED_HERE`.

---

## 9. Why this is not yet a full HDA/Dirac spin PASS

The established local second-order HDA theorem was proved in a restricted class whose crucial assumption is

\[
\boxed{
q_\sigma=q_\sigma(Q)
}
\]

for the physical spatial readouts on the reduced gravitational slice: no horizontal physical momentum dependence.

Status: previous `PROVED_HERE` as the scope of that theorem.

But the nonzero linear ADM angular momentum differential is carried by the momentum/extrinsic-curvature asymptotic sector.  A completion that realizes the JSG-even spin grading on the full phase space may therefore require a genuinely momentum-sensitive readout or descriptor in the spin channel.

Status: `CONJECTURE` as a requirement on the final realization; the ADM charge sensitivity itself is established above.

Consequently one may **not** infer

\[
\text{York--CMC localizer PASS}
\quad\Longrightarrow\quad
\text{full momentum-sensitive HDA PASS}.
\]

Status: `PROVED_HERE` as a scope restriction.

The correct next calculation is the explicit parent bracket for a one-pair spin readout

\[
\mathscr E_\sigma(Q,P)
\]

whose asymptotic first variation reproduces the required `J` grading while its bulk scalar constraint remains a single first-class parent moment map.

The hard falsifier is:

\[
\boxed{
P_H\left(
\{C[N],C[M]\}-D[q^{ij}(N\partial_jM-M\partial_jN)]
\right)\neq0
}
\]

in the spin/momentum channel after full-FP return, admissible Gauss/Diff redefinitions, and the already-proved zero-DOF auxiliary eliminations.

If such a residual cannot be removed without adding a new physical canonical pair, the current one-parent completion fails in precisely this channel.

Status: `CONJECTURE` as the next no-go criterion; the mathematical form of the HDA residual is standard.

---

## 10. Claim-status summary

### `PROVED_HERE`

1. General mixed common-section invisibility theorem on a regular relative FP patch.
2. The nonlinear York--DeTurck and relative-CMC section functions annihilate a common diagonal first variation at the common fixed point.
3. The Kerr common mixed `Ma` coefficient therefore gives `y_Ma=0`.
4. The spatial Kerr--Schild `O(J)` coefficient is locally a common spatial-Diff vertical term on the exterior `R>0` patch.
5. The physical stationary spin information survives in the `g_0i` / shift / extrinsic-curvature / asymptotic sector.
6. A deck-even observable annihilates the deck-odd tangent eigenspace; if its differential is nonzero, a nontrivial deck-even full tangent component is necessary.
7. The standard ADM angular-momentum surface formula linearizes at Minkowski to the displayed `delta K` surface integral.
8. Conditional on smooth identification of JSG `J` with ADM `J`, the full asymptotically flat parent tangent has a nontrivial deck-even component.
9. This does not imply a second graviton or second canonical pair.
10. The relative York--CMC section/localizer block introduces no new auxiliary datum at the leading Kerr spin bidegree.

### `KNOWN_THEOREM`

1. Standard Kerr--Schild representation of Kerr.
2. Standard asymptotically flat ADM angular-momentum surface charge and its nontrivial spin perturbations.
3. Implicit-function theorem used on the regular FP patch.

### `SOURCE_JANUS`

1. JSG/PT coadjoint grading `P^mu` odd and `J^{mu nu}` even in the source convention already stored in the project.

### `REFUTED`

1. The leading common Kerr spin midpoint necessarily forces a nonzero relative York--CMC compensator at `O(Ma)`.
2. A full asymptotically flat phase space with nonzero linear ADM angular momentum can be entirely deck-odd while the same angular momentum is a smooth deck-even observable.
3. The previous broad wording that “JSG-even angular momentum does not require any `+1` tangent eigendirection” is valid on the full canonical phase space.  It is only valid for the degenerate exact Kerr `(M,a)` solution submanifold where `dJ=0` at Minkowski.

### `CONJECTURE`

1. The required full-phase-space even spin tangent can be realized inside the same one-parent Holst pair through a momentum/boundary-sensitive graded readout without violating the HDA.
2. The source--target/full-FP construction transports this momentum-sensitive spin grading without a horizontal Dirac defect.

### `OPEN`

1. Write an explicit one-pair Holst/ADM spin readout `E_sigma(Q,P)` with the required asymptotic `J` grading.
2. Compute the mixed momentum-dependent parent HDA bracket and its full-FP return.
3. Check the same channel against the reduced presymplectic form and verify no extra pair appears.
4. Extend from the leading `Ma` current dipole to the `Ma^2` quadrupole and `Ma^3` current octupole.
5. Treat zero modes, boundaries, BMS/corner charges and global Kerr source-section transport.
