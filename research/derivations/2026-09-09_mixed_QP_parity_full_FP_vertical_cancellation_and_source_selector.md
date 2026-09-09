# Mixed `QP` parity, full-FP vertical cancellation, and a descriptor-blind source selector

**Date:** 2026-09-09

## Executive result

The immediately preceding Cayley pass proved that on the reduced deck-symmetric branch

\[
j(Q,P)=(-Q,+P),\qquad A\circ j=-A,
\]

there is no reduced second Janus coefficient

\[
A_2=0.
\]

A possible apparent contradiction remained: an odd functional of `(Q,P)` may still possess a nonzero mixed `QP` Hessian. This note resolves that point and separates two mathematically different objects that must not be conflated.

The main results are:

1. **Mixed parity theorem.** At a deck fixed point, an odd Cayley variable has
   \[
   D_PA=0,\qquad D^2_{QQ}A=0,\qquad D^2_{PP}A=0,
   \]
   but
   \[
   D^2_{QP}A
   \]
   is unrestricted by deck parity. Thus `A_2=0` and a nonzero mixed `QP` jet are perfectly compatible.

2. **Branch-order theorem.** Along a one-parameter deck-symmetric branch,
   \[
   Q(-\varepsilon)=-Q(\varepsilon),\qquad P(-\varepsilon)=P(\varepsilon),
   \]
   the even momentum displacement begins at `O(epsilon^2)`. Therefore a true mixed monomial `QP` first contributes at `O(epsilon^3)` along that branch. It cannot be an independent `A_2`.

3. **Multigrading warning.** The Janus relative parameter `epsilon` is independent of physical TT/source amplitudes. A mixed `QP` coefficient can therefore modify the *first Janus tangent as a function of an independently chosen even background momentum*. This is not a contradiction with item 2; it is a different expansion.

4. **Vertical versus horizontal theorem.** A mixed `q-p` jet generated solely by the full reference-leaf/Faddeev--Popov extension is vertical gauge transport. Exact equivariance gives
   \[
   D\mathscr E[R(\xi)]=K(\xi),
   \]
   and the differentiated Ward identity cancels the corresponding mixed physical/gauge second variation in the matter action. Hence the old raw `[J,N]V` momentum commutator, and its second-jet analogues, are not horizontal `O_2` obstructions.

5. **Configuration-only corollary.** If the *reduced physical slice readout* is configuration-only in reduced Darboux coordinates, then
   \[
   D^2_{QP}F_S=0.
   \]
   Every mixed `QP` term seen in the unreduced extension is then vertical FP transport. Consequently the previously proved fixed-reference-leaf local second-order PASS is fully compatible with Cayley parity; the `A_2=0` theorem does not reopen it.

6. **Horizontal survivor.** A nonzero
   \[
   D^2_{QP}F_S
   \]
   on the reduced physical slice is a genuinely new completion assumption. It is not removable by choosing another exact equivariant FP extension, because exact gauge transport leaves the reduced matter functional unchanged.

7. **Descriptor-blind KG polarization.** On a CMC/York reference patch, the matter dependence of the normal FP operator enters through the standard combination `rho+S` (and the spatial momentum through `j_i`). For canonical KG data with
   \[
   \Pi:=\pi_\phi/\sqrt q=0,
   \]
   fixed field value `phi` (hence fixed `V(phi)`), and arbitrary spatial gradient `v_i=\partial_i\phi`, one has
   \[
   j_i=0,\qquad \rho+S=-2V(\phi),
   \]
   independent of `v_i`, while the metric-response covectors span the full symmetric-tensor space as `v_i` varies. Thus one can polarize the source while keeping the matter-dressed FP descriptor data fixed.

8. **Strengthened cross-kernel selector.** For two independent own-sheet KG sectors in the above family, the mixed second difference of the scalar-scalar bracket removes gravity-only terms, one-sector terms, and the matter-dressed FP descriptor reaction. Closure then requires
   \[
   N\Pi_{+-}M-M\Pi_{+-}N=0
   \]
   on the full local symmetric-stress space, where
   \[
   \Pi_{+-}:=\{q_+,q_-\}_{red}.
   \]
   Hence the source-visible nonlocal part of `Pi_+-` is forbidden even after the standard matter-dressed full-FP completion.

9. **Conditional strengthened no-go.** If the common second-order physical metric readout contains a nonlocal momentum-quadratic piece
   \[
   C_{PP}(P,P),
   \]
   the prior quadratic-kernel symmetry lemma implies that this nonlocality cannot hide entirely in a skew-adjoint part of `D_PC_2`. Therefore the old separable two-matter `P^2` no-go survives the standard CMC/York matter-dressed FP extension. A projective canonical transvection cannot repair it because the HDA residual transforms covariantly under canonical transformations.

This does **not** prove that the current one-parent Cayley completion fails. The present architecture no longer requires every induced sheet to obey an autonomous vacuum Einstein scalar equation. The strengthened no-go applies only if the selected physical common solver really contains the forbidden horizontal nonlocal `P^2` term. The remaining second-order target is therefore sharply reduced to the genuinely horizontal mixed-`QP` / source-invisible or ultralocal sector of the fixed common solver.

---

## 1. Deck eigenspace decomposition

At a fixed point `z_0` of

\[
j(Q,P)=(-Q,+P),
\]

write

\[
J:=Dj|_{z_0}.
\]

The tangent space splits as

\[
T_{z_0}\mathcal P=E_-\oplus E_+,
\]

with

\[
J|_{E_-}=-I,\qquad J|_{E_+}=+I.
\]

In the straightened reduced Darboux chart, the `Q` directions are deck-odd and the `P` directions deck-even.

Status: prior/current `PROVED_HERE`.

Let the Cayley relative functional satisfy

\[
\boxed{A\circ j=-A.}
\]

Status: prior `PROVED_HERE`.

Differentiating once gives

\[
\boxed{DA\circ J=-DA.}
\]

Therefore

\[
\boxed{DA[k_+]=0\quad \forall k_+\in E_+.}
\]

In particular,

\[
\boxed{D_PA|_{z_0}=0.}
\]

Status: `PROVED_HERE`.

Differentiating twice gives

\[
\boxed{D^2A[Jh,Jk]=-D^2A[h,k].}
\]

Status: prior/current `PROVED_HERE`.

For two odd tangents,

\[
D^2A[-h_-,-k_-]=-D^2A[h_-,k_-],
\]

hence

\[
\boxed{D^2A[E_-,E_-]=0.}
\]

For two even tangents,

\[
D^2A[h_+,k_+]=-D^2A[h_+,k_+],
\]

hence

\[
\boxed{D^2A[E_+,E_+]=0.}
\]

But for one odd and one even tangent,

\[
D^2A[-h_-,k_+]=-D^2A[h_-,k_+]
\]

is an identity and imposes no vanishing.

Therefore

\[
\boxed{D^2A[E_-,E_+]\ \text{is allowed by parity}.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

In the straightened chart this is precisely the mixed `QP` Hessian.

---

## 2. Local Taylor normal form of an odd Cayley variable

Near the fixed point, deck parity implies that every monomial in `A(Q,P)` contains an odd number of `Q` factors.

Thus schematically

\[
\boxed{
A(Q,P)=L(P_0)Q+B_{QP}(Q,\delta P)
+\frac1{3!}B_{QQQ}(Q,Q,Q)
+\frac12B_{QPP}(Q,\delta P,\delta P)+\cdots .
}
\]

There is no pure `P`, `QQ`, or `PP` term.

Status: `PROVED_HERE` by the parity identity.

The coefficient `B_QP` is therefore not an `A_2`; it is the first derivative of the odd tangent operator with respect to an even phase-space direction.

Status: `PROVED_HERE` distinction.

---

## 3. Why the mixed jet first appears at cubic branch order

Let

\[
z(-\varepsilon)=jz(\varepsilon).
\]

Then

\[
Q(\varepsilon)=\varepsilon Q_1+\varepsilon^3Q_3+\cdots,
\]

while

\[
P(\varepsilon)=P_0+\varepsilon^2P_2+\varepsilon^4P_4+\cdots.
\]

Status: `PROVED_HERE` by odd/even parity.

Substituting into the local Taylor form,

\[
B_{QP}(Q(\varepsilon),P(\varepsilon)-P_0)
=\varepsilon^3 B_{QP}(Q_1,P_2)+O(\varepsilon^5).
\]

Therefore

\[
\boxed{\text{the genuine mixed `QP` Hessian cannot contribute to }A_2.}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Equivalently, using the coefficient convention `z=z_0+epsilon z_1+epsilon^2z_2+...`,

\[
A_2=DA[z_2]+\frac12D^2A[z_1,z_1]=0,
\]

because `z_2` is even and `z_1` odd.

Status: `PROVED_HERE`.

---

## 4. Independent Janus order versus physical phase-space amplitude

The previous section concerns a **single deck-symmetric epsilon branch**.

The project deliberately keeps Janus relative order independent from TT/source amplitudes. Therefore one may instead consider a two-parameter family

\[
Q=\alpha Q_1,
\qquad
P=P_0+\eta P_1,
\]

with `eta` an independent even phase-space amplitude.

Then

\[
A=\alpha L(P_0)Q_1
+\alpha\eta B_{QP}(Q_1,P_1)+\cdots.
\]

Thus a mixed `QP` jet can change the first Janus tangent **as a function of an independently chosen even background momentum**.

Status: `PROVED_HERE`.

This is not an `epsilon^2` relative coefficient and therefore does not reopen the `A_2=0` parity theorem.

Status: `PROVED_HERE` distinction.

---

## 5. Reduced physical mixed jet versus FP vertical mixed jet

Let `S` be the regular reference gauge slice and

\[
F_S:S\to \text{physical sheet metric/coframe}
\]

the reduced physical readout.

Let

\[
Q_{FP}=\mathcal M^{-1}D\chi,
\qquad
H=I-RQ_{FP}
\]

be the full FP connection and horizontal projector.

The previously established first-order equivariant extension has

\[
\boxed{D\mathscr E=DF_S H+KQ_{FP}.}
\]

Status: prior `PROVED_HERE`.

For a pure parent gauge tangent,

\[
\boxed{D\mathscr E[R(\xi)]=K(\xi).}
\]

Status: prior `PROVED_HERE`.

Thus the momentum dependence contained in `KQ_FP` is vertical:

\[
\boxed{D_P\mathscr E|_{FP}\subset \operatorname{Im}K.}
\]

Status: prior `PROVED_HERE`.

A mixed Hessian of the full unreduced readout can therefore have two conceptually different origins:

\[
\boxed{
D^2\mathscr E_{QP}
=
D^2F_S{}_{QP}
+\bigl(D^2\mathscr E_{QP}\bigr)_{vertical/FP}.
}
\]

The first term is a genuine reduced physical mixed jet. The second is gauge transport.

Status: `PROVED_HERE` as the horizontal/vertical decomposition on the regular patch.

---

## 6. Differentiated equivariance fixes the vertical mixed jet

Differentiate

\[
D\mathscr E[R(\xi)]=K(\xi)
\]

along a horizontal physical tangent `h`.

One obtains schematically

\[
\boxed{
D^2\mathscr E[h,R(\xi)]
+D\mathscr E[(DR[h])\xi]
=(DK[h])\xi,
}
\]

with the usual extra vertical term when the descriptor itself is state dependent.

Status: `PROVED_HERE` by differentiating the exact equivariance identity.

This identity is the geometric completion of the previously isolated raw `[J,N]V` commutator.

For a generally covariant matter action pulled back through the same exact equivariant extension, the Ward identity gives

\[
R(\xi)\widehat S_m=0.
\]

Differentiating yields

\[
\boxed{
D^2\widehat S_m[h,R(\xi)]
=-D\widehat S_m[(DR[h])\xi].
}
\]

Status: prior/current `PROVED_HERE`.

Hence the full mixed physical/gauge second variation cancels. The apparent horizontal piece obtained by differentiating a frozen nonlocal slice Jacobian is accompanied by the fixed target-gauge/source-covector terms required by Noether.

Therefore

\[
\boxed{
\texttt{REFUTED: a mixed `QP` jet generated only by exact FP/reference-leaf gauge transport is a physical `O_2` obstruction.}
}
\]

This includes the old raw `[J,N]V` / `3/340` diagnostic in its stated frozen-extension interpretation.

---

## 7. Configuration-only physical slice: the mixed-jet issue is already closed

If

\[
\boxed{F_S=F_S(Q)}
\]

in reduced Darboux coordinates, then

\[
D_PF_S=0
\]

and therefore

\[
\boxed{D^2_{QP}F_S=0.}
\]

Status: `PROVED_HERE`.

Thus every unreduced mixed `QP` coefficient is vertical FP transport and cancels as in Section 6.

Consequently the Cayley parity theorem is fully compatible with the earlier fixed-reference-leaf second-order theorem:

\[
\boxed{
\mathcal O_2^{Cay}=0
}
\]

**within the already-declared regular local nonzero-mode/configuration-only reference-leaf class, with the same common/readout jets and boundary prescription used in that theorem.**

Status:

\[
\boxed{\texttt{PROVED_HERE by reduction to the prior fixed-reference-leaf PASS}.}
\]

This is not a new universal second-order PASS. It closes only the apparent `A_2` versus mixed-`QP` loophole inside the previous theorem class.

---

## 8. The only genuinely new mixed-jet problem is horizontal

If instead

\[
\boxed{D^2_{QP}F_S\neq0,}
\]

then the completion has left the configuration-only physical-slice class.

Status: `PROVED_HERE` scope statement.

Changing the exact equivariant reference connection cannot alter this reduced physical jet while keeping the same slice functional: the pulled-back reduced matter action is independent of the gauge coordinate.

Status: prior `PROVED_HERE` / Noether reference-leaf theorem.

Therefore a horizontal `QP` jet must be tested directly in the reduced scalar bracket. It cannot be renamed a gauge-lift term.

Status: `PROVED_HERE`.

---

## 9. KG family invisible to the standard matter-dressed CMC/York FP data

Use canonical KG variables on a fixed spatial metric:

\[
\Pi:=\frac{\pi_\phi}{\sqrt q},
\qquad
v_i:=\partial_i\phi.
\]

The standard decomposition is

\[
\rho=\frac12\Pi^2+\frac12v^2+V,
\]

\[
j_i=\Pi v_i,
\]

\[
S_{ij}=v_iv_j+q_{ij}\left(\frac12\Pi^2-\frac12v^2-V\right).
\]

Status: `KNOWN_THEOREM`.

Taking the trace gives

\[
S=\frac32\Pi^2-\frac12v^2-3V,
\]

hence

\[
\boxed{\rho+S=2(\Pi^2-V).}
\]

Status: `PROVED_HERE` by direct algebra.

On the standard CMC/York FP patch the normal matter dressing uses this combination (with convention-dependent overall coefficients), while the spatial matter momentum enters through `j_i`.

Status: prior `KNOWN_THEOREM` / project CMC-York FP formula.

Now choose

\[
\boxed{\Pi=0}
\]

and fix the field value `phi` at the test point, so `V(phi)` is fixed, while varying `v_i` freely through local smooth jets.

Then

\[
\boxed{j_i=0,\qquad \rho+S=-2V(\phi)}
\]

for the entire family.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Therefore the standard matter-dressed CMC/York FP coefficients are unchanged across this stress-polarization family at fixed gravitational state.

Status: `PROVED_HERE` in this declared FP class.

---

## 10. The metric-response covectors span all symmetric tensors

For `Pi=0` the gradient part of the KG scalar Hamiltonian is

\[
H_{grad}[N]=\frac12\int N\sqrt q\,q^{ij}v_iv_j.
\]

Its metric variation is

\[
\delta H_{grad}[N]
=\int N\sqrt q\left(
\frac14v^2q^{ij}-\frac12v^iv^j
\right)\delta q_{ij}.
\]

Status: `PROVED_HERE` by direct variation.

Define at a locally orthonormal point

\[
\boxed{B(v):=\frac14|v|^2I-\frac12vv^T.}
\]

The potential contribution is the same for every member of the family because `phi` is fixed, so it cancels in differences.

Status: `PROVED_HERE`.

Let `e_a` be an orthonormal basis. Then

\[
\sum_aB(e_a)=\frac14I,
\]

\[
B(e_a)-B(e_b)=-\frac12(E_{aa}-E_{bb}),
\]

and for `a!=b`,

\[
B(e_a+e_b)-B(e_a)-B(e_b)
=-\frac12(E_{ab}+E_{ba}).
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{\operatorname{span}\{B(v):v\in\mathbb R^3\}=\operatorname{Sym}^2(\mathbb R^3).}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the key source-rich selector: the matter-dressed FP data stay fixed while the metric-response covector explores the full local symmetric-tensor space.

---

## 11. Mixed two-sheet bracket after full-FP stress polarization

Let

\[
\Pi_{+-}:=\{q_+,q_-\}_{red}
\]

be the reduced physical gravitational Poisson kernel of the two sheet metric readouts.

Status: definition.

Use independently the KG family of Sections 9--10 in the plus and minus sectors.

Take a mixed finite difference `Delta_+ Delta_-` of the scalar-scalar bracket between two plus states and two minus states, all sharing the same fixed `phi_sigma`, `Pi_sigma=0`, and gravitational state but different gradients.

Because:

- the two matter canonical sectors are independent;
- all pure-gravity terms involve neither matter choice;
- all one-sector terms disappear under the mixed second difference;
- the standard matter-dressed FP descriptor data `(rho+S,j_i)` are identical within each family;
- the target parent spatial momentum constraint has `j_i=0` for every member;
- the physical readouts depend only on the gravitational state;

only the cross metric-response bracket survives.

Status: `PROVED_HERE` by functional polarization under the stated assumptions.

Thus

\[
\boxed{
\Delta_+\Delta_-\{C[N],C[M]\}
=
\left\langle
\Delta\mathcal E_+,
\left(N\Pi_{+-}M-M\Pi_{+-}N\right)
\Delta\mathcal E_-
\right\rangle.
}
\]

Status: `PROVED_HERE`.

The same mixed difference of the one-parent HDA right-hand side vanishes.

Since the two stress differences span the full local symmetric-tensor spaces independently,

\[
\boxed{
N\Pi_{+-}M-M\Pi_{+-}N=0
}
\]

on the tested compact-support symmetric-stress domain.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Choose `M` as a smooth plateau equal to one on the support. Then

\[
[N,\Pi_{+-}]=0
\]

for every smooth multiplication operator `N` there.

By the standard local commutant theorem, the source-visible part of `Pi_+-` must be an order-zero multiplication operator.

Status: `KNOWN_THEOREM` for the commutant statement; application here `PROVED_HERE`.

Therefore

\[
\boxed{
\operatorname{Nonlocal}_{source}\Pi_{+-}=0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This strengthens the older gravity-only-descriptor polarization theorem: the standard CMC/York matter dressing does not reopen the nonlocal cross-kernel escape.

---

## 12. Consequence for a common momentum-dependent second readout jet

Use the perturbative physical metric form

\[
q_\pm=q_0\pm EQ+C_2[Q,P]+\cdots
\]

with `E` the regular local linear graviton embedding.

Status: prior project setup.

Let

\[
A_P:=D_PC_2.
\]

At the first nonlinear order, the prior regular reduced-bracket calculation gives

\[
\boxed{
\operatorname{Sym}\Pi_{+-}^{(1)}
=EA_P^*+A_PE^*.
}
\]

Status: prior `PROVED_HERE`.

Section 11 therefore forces

\[
\boxed{
\operatorname{Nonlocal}\left(EA_P^*+A_PE^*\right)=0
}
\]

on the source-visible physical stress space.

Status: `PROVED_HERE`.

For a momentum-quadratic common term

\[
C_{PP}(P,P)=\frac12\mathcal B(P,P),
\qquad
\mathcal B(u,v)=\mathcal B(v,u),
\]

the previous quadratic-kernel symmetry lemma proves that a nonlocal `mathcal B` cannot hide entirely in a skew-adjoint `A_P` after the source-visible symmetric cross part is removed.

Status: prior `PROVED_HERE`.

Hence

\[
\boxed{
\texttt{REFUTED in the declared CMC/York full-FP separable class:}
\quad
\text{a source-visible nonlocal quadratic-}P\text{ common readout can be repaired solely by matter-dressed FP transport.}
}
\]

A canonical projective transvection does not change this conclusion because the complete HDA residual is mapped by a Poisson automorphism:

\[
\mathscr R' =U\mathscr R.
\]

Status: prior/current `PROVED_HERE`.

---

## 13. Scope: this does not reinstate the obsolete two-Einstein-sheet assumption

An older benchmark additionally imposed

\[
R^{(1)}[C_{PP}(P,P)]=P:P
\]

from autonomous sheet-Einstein scalar constraints and thereby forced an inverse-differential `P^2` common correction.

Status: prior `PROVED_HERE` **inside that older strong benchmark subclass**.

The current one-parent program does not assume that each induced metric possesses an autonomous Einstein scalar constraint. Therefore one must not silently import the old `P^2` requirement into the present Cayley completion.

Status:

\[
\boxed{\texttt{PROVED_HERE scope correction}.}
\]

Consequently the correct present conclusion is conditional:

- if the fixed current common solver is configuration-only on the reduced slice, the existing local `O_2` reference-leaf PASS survives;
- if it contains a source-visible nonlocal horizontal quadratic-`P` term, the strengthened full-FP selector above excludes it in the declared CMC/York separable class;
- if it contains a genuinely horizontal mixed `QP` term, only its nonlocal source-visible symmetric cross component is excluded by Section 11; a source-invisible/skew or ultralocal component still requires the explicit `O_2^Cay` test.

Status: `PROVED_HERE` trichotomy under the declared classes.

---

## 14. Sharpened current `O_2` target

The previous broad target was the full source-rich nonparallel TT--scalar/KG value of

\[
\mathcal O_2^{Cay}.
\]

The present note removes two fake/closed sectors from that target:

1. vertical FP/reference-leaf mixed `QP` jets: canceled by exact equivariance/Noether;
2. source-visible nonlocal quadratic-`P` common jets: excluded by the descriptor-blind KG polarization theorem in the stated CMC/York class.

Therefore the genuinely new unresolved horizontal block is

\[
\boxed{
\mathcal O_{2,QP}^{hor}
\equiv
\mathcal O_2^{Cay}
\big|_{D^2_{QP}F_S,\,source\text{-}invisible/ultralocal\ survivor}.
}
\]

Status: definition of the sharpened P0 target.

A compact-support witness with

\[
\boxed{\mathcal O_{2,QP}^{hor}\neq0}
\]

would be a Layer-II no-go for the remaining mixed-jet completion class.

Status: `CONJECTURE` / next falsifier.

If instead the actual fixed common solver has no horizontal `P` dependence, then the project should stop recomputing `O_2` in this channel and move to the already identified next classical tests: functional-analytic constraint rank, reduced Hamiltonian/Schur-complement boundedness, and hyperbolicity.

Status: `PROVED_HERE` research-order consequence conditional on that solver property.

---

## 15. Status ledger for this pass

- `PROVED_HERE`: odd deck parity allows `D^2_QP A` but forces `D_PA=D^2_QQ A=D^2_PP A=0` at the fixed point.
- `PROVED_HERE`: along a deck-symmetric epsilon branch, a genuine `QP` term first enters at cubic relative order and cannot be `A_2`.
- `PROVED_HERE`: the mixed jet generated only by exact full-FP/reference-leaf transport is vertical and cancels in the pulled-back generally covariant matter action.
- `REFUTED`: the old frozen `[J,N]V` / `3/340` commutator can be resurrected as the missing Cayley `QP` obstruction.
- `PROVED_HERE`: in the reduced configuration-only reference-leaf class, the Cayley `A_2` theorem leaves the previous local second-order PASS intact.
- `PROVED_HERE`: canonical KG data with `Pi=0`, fixed `phi`, and variable spatial gradient keep `(rho+S,j)` fixed while spanning the full symmetric metric-response space.
- `PROVED_HERE`: this polarization forces the source-visible reduced cross-readout Poisson kernel to be order-zero even with the standard matter-dressed CMC/York FP descriptor.
- `REFUTED` in the declared subclass: a source-visible nonlocal quadratic-`P` common readout is rescued purely by matter-dressed FP transport.
- `PROVED_HERE` scope correction: the present one-parent program does not automatically require the older autonomous-sheet `P^2` common solve.
- `OPEN`: the genuinely horizontal mixed `QP` source-invisible/ultralocal survivor and its explicit `O_2^Cay` value.
