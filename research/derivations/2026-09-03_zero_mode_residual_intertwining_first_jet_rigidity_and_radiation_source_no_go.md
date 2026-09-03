# Zero-mode residual intertwining, coisotropic first-jet rigidity, and radiation source no-go

**Date:** 2026-09-03

## Executive result

This note answers the question left open by the previous cosmological charge analysis:

> Does residual intertwining fix the off-shell `A E` ambiguity of the homogeneous radiation sheet map?

The answer has three layers.

1. **Residual intertwining alone does not fix the extension.** In the radiation metric variable `q=a^2`, the signed radiation charge is itself a homogeneous zero mode of the geometric Jacobi operator. Residual intertwining is blind to its parity until boundary data are supplied.

2. **Residual intertwining + anti-symplecticity + the same pointwise on-shell representative is much stronger.** For a regular first-class constraint surface, two anti-symplectic extensions with the same pointwise restriction have the same physical first jet modulo the characteristic/gauge direction. This is a coisotropic first-jet rigidity lemma proved below.

3. This rigidity does **not** rescue the historical local radiation source. It does the opposite. A convenient local canonical representative of the exact radiation fold is the already-tested `K`-dependent map

\[
\boxed{b=a\sqrt{2K^2-1}}.
\]

Its full Legendre source fails the Janus radiation condition. Because any other regular anti-symplectic local extension with the same pointwise deck has the same physical first jet modulo gauge, no such extension can repair that mismatch.

Thus, under the stated regularity/common-marker assumptions,

\[
\boxed{
\texttt{REFUTED: residual intertwining selects a different regular local anti-symplectic first jet that restores the exact historical Janus radiation source.}
}
\]

A genuinely history-dependent deck can still survive **on shell**, but if its source-visible derivative is required to equal the exact local Janus source on a source-rich off-shell space, the earlier locality theorem forces that derivative back to a local diagonal operator. The nonlocal tail can then only be source-null. Hence it cannot supply the missing radiation factor.

The clean surviving interpretation is increasingly:

\[
\boxed{
\text{exact radiation sheet fold as on-shell solution-space structure}
\quad +\quad
\text{derived one-parent nonlinear source, not historical local }V=b/a\text{ as a fundamental identity.}
}
\]

Status of the full completed theory: `CONJECTURE`.

---

## 1. Exact radiation geometry revisited

For the published open radiation branch, after choosing a common future phase `u=t-c`,

\[
\boxed{
q_+=a^2=u^2+D,
\qquad
q_-=b^2=u^2-D.
}
\]

Status: `PROVED_HERE` from the `SOURCE_JANUS` radiation Friedmann equations.

The average and relative metric variables are therefore

\[
\boxed{q_0=u^2,}
\]

\[
\boxed{R_q=D.}
\]

The time-origin direction is even,

\[
\delta_c q_+=\delta_c q_-=-2u\,\delta c,
\]

while the signed radiation-charge direction is odd,

\[
\delta_Dq_+=+\delta D,
\qquad
\delta_Dq_-=-\delta D.
\]

Status: `PROVED_HERE`.

---

## 2. Radiation geometric residual is blind to the charge

For either sign of `D`,

\[
q=u^2\pm D
\]

satisfies

\[
\boxed{\ddot q=2.}
\]

Define the geometric residual

\[
\boxed{E_q[q]:=\ddot q-2.}
\]

Its Jacobi operator is simply

\[
\boxed{L_q=\frac{d^2}{dt^2}.}
\]

Status: `PROVED_HERE`.

The kernel is

\[
\boxed{\ker L_q=\operatorname{span}\{1,t\}.}
\]

Status: `KNOWN_THEOREM` / elementary ODE.

The physical radiation variation is the constant mode

\[
\boxed{\delta_Dq=1\in\ker L_q,}
\]

while the time-origin gauge variation is the affine mode

\[
\boxed{\delta_cq=-2u\in\ker L_q.}
\]

Status: `PROVED_HERE`.

Therefore a pure geometric residual intertwining relation

\[
\boxed{E_q\circ J=\Gamma_E\circ E_q}
\]

cannot by itself distinguish the physical charge zero mode from the gauge zero mode or assign their Janus grading. Both disappear under the residual.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Boundary/symplectic data are essential.

This explicitly identifies why the hard-sector Moller uniqueness hypothesis does not automatically extend to the cosmological radiation zero mode: the homogeneous Jacobi operator has precisely the kernel that carries the sheet datum.

Status: `PROVED_HERE`.

---

## 3. Coupled canonical residual does see the signed charge

In the canonical radiation clock benchmark,

\[
C=P+H_G(q,p)\approx0,
\]

with

\[
\boxed{
H_G(q,p)=\frac{3}{\kappa}q\left(1-\frac{\kappa^2p^2}{9}\right),
}
\]

and

\[
\boxed{D=-\frac\kappa3P=H_G\frac\kappa3}
\]

on the constraint surface.

Status: `PROVED_HERE`.

The coupled residual therefore distinguishes the sign of the charge. But it does so because the fluid momentum `P` belongs to the coupled constrained system.

Thus the pure geometric residual loses the charge, while the coupled residual recovers it at the price of using the matter-clock phase space.

Status: `PROVED_HERE`.

---

## 4. Coisotropic normal form

Let `(M,Omega)` be a regular symplectic phase space with one first-class constraint

\[
\boxed{C=0}
\]

and regular constraint surface

\[
\boxed{\Sigma=C^{-1}(0).}
\]

For one constraint,

\[
(T\Sigma)^\Omega
=\operatorname{span}\{X_C\}
\]

is the characteristic/gauge line.

Status: `KNOWN_THEOREM`.

Locally one may choose coisotropic Darboux coordinates

\[
\boxed{(C,s;D,\tau)}
\]

so that, after an irrelevant constant rescaling of `(D,tau)`,

\[
\boxed{\Omega=dC\wedge ds+dD\wedge d\tau.}
\]

Status: `KNOWN_THEOREM`.

Here `s` parametrizes the gauge orbit and `(D,tau)` coordinatize the reduced physical radiation pair.

---

## 5. A canonical model of the desired fold

In these adapted coordinates define

\[
\boxed{
R_0(C,s,D,\tau)=(-C,s,-D,\tau).
}
\]

Then

\[
R_0^2=I,
\]

\[
R_0^*\Omega=-\Omega,
\]

and

\[
\boxed{C\circ R_0=-C.}
\]

Status: `PROVED_HERE`.

On the reduced surface it becomes precisely

\[
\boxed{(D,\tau)\mapsto(-D,\tau),}
\]

the exact radiation anti-symplectic fold derived previously.

Status: `PROVED_HERE`.

Thus a regular local anti-symplectic lift exists at least locally in adapted canonical coordinates.

This is a local normal-form statement, not yet a claim that its metric component reproduces the desired Janus source.

---

## 6. Residual intertwining alone still leaves a large family

Choose any smooth function

\[
f(D,\tau)
\]

which is odd under the reduced fold:

\[
\boxed{f(-D,\tau)=-f(D,\tau).}
\]

Define the Hamiltonian generator

\[
\boxed{G_f=C\,f(D,\tau).}
\]

Since `f` is independent of the gauge coordinate `s`,

\[
\boxed{\{C,G_f\}=0.}
\]

Hence its symplectic flow

\[
S_f:=\exp X_{G_f}
\]

preserves the constraint exactly.

Status: `PROVED_HERE`.

Moreover

\[
G_f\circ R_0=G_f
\]

because both `C` and `f` are odd. Since `R_0` is anti-symplectic,

\[
\boxed{R_0S_fR_0=S_f^{-1}.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{J_f:=S_fR_0}
\]

satisfies

\[
J_f^2=I,
\]

\[
J_f^*\Omega=-\Omega,
\]

and

\[
\boxed{C\circ J_f=-C.}
\]

Status: `PROVED_HERE`.

On `C=0`, the flow of `G_f` is

\[
X_{G_f}|_\Sigma=fX_C,
\]

i.e. a pure gauge displacement. Hence all `J_f` define the same **reduced** radiation deck, although they are different ambient extensions.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\texttt{REFUTED: residual intertwining + anti-symplecticity + same reduced deck uniquely fixes the ambient off-shell extension.}
}
\]

The remaining family is at least gauge-related on shell.

---

## 7. The family really changes the ambient normal jet

Hamilton's equations generated by `G_f=Cf` include schematically

\[
\delta D=C\{D,f\},
\]

\[
\delta\tau=C\{\tau,f\},
\]

\[
\delta s=f+O(C).
\]

Therefore, although the physical variables `(D,tau)` are unchanged on `C=0`, their derivatives in the normal `C` direction depend on `f`.

Status: `PROVED_HERE`.

This is an explicit symplectic realization of the general statement that on-shell reduced data do not by themselves determine an ambient normal derivative.

However the associated on-shell displacement of the representative is a gauge shift in `s`. This distinction matters for the next lemma.

---

## 8. Coisotropic first-jet rigidity lemma

### Lemma

Let `J_1,J_2` be two anti-symplectic local diffeomorphisms such that

\[
J_i(\Sigma)=\Sigma,
\]

\[
C\circ J_i=-C,
\]

and suppose they agree **pointwise** on the constraint surface:

\[
\boxed{J_1|_\Sigma=J_2|_\Sigma.}
\]

Then their first derivatives induce the same map on the reduced physical quotient. More precisely, their difference on a transverse direction is characteristic/gauge.

Status: `PROVED_HERE`.

### Proof

Define

\[
\boxed{S:=J_2J_1^{-1}.}
\]

Because anti-symplectic composed with anti-symplectic is symplectic,

\[
S^*\Omega=\Omega.
\]

Because the two maps agree pointwise on `Sigma`,

\[
\boxed{S|_\Sigma=I.}
\]

Also

\[
C\circ S=C.
\]

Let `x in Sigma`. Since `S` is the identity on `Sigma`,

\[
DS_xw=w
\]

for every

\[
w\in T_x\Sigma.
\]

Let `n` be any transverse vector and define

\[
v:=DS_xn-n.
\]

From `C\circ S=C`,

\[
dC(v)=0,
\]

so

\[
v\in T_x\Sigma.
\]

For every `w in T_x Sigma`, symplecticity gives

\[
\Omega(v,w)
=\Omega(DSn,DSw)-\Omega(n,w)
=0.
\]

Hence

\[
v\in(T_x\Sigma)^\Omega.
\]

For a regular one-constraint surface,

\[
(T_x\Sigma)^\Omega
=\operatorname{span}\{X_C\}.
\]

Therefore

\[
\boxed{DS_xn-n\in\operatorname{span}\{X_C\}.}
\]

So the transverse first-jet ambiguity is pure gauge and disappears on the reduced quotient.

QED.

---

## 9. Consequence: pointwise boundary synchronization is stronger than quotient matching

The explicit family `J_f` in Section 6 agrees with `R_0` only modulo a gauge displacement on `Sigma`.

If the physical construction fixes a specific boundary/frame representative — for example a common synchronized chronological marker together with a fixed co-dressing prescription — then one should compare extensions with the **same pointwise restriction**, not merely the same quotient class.

Under that stronger condition, the first-jet rigidity lemma shows that the physical first derivative is unique modulo gauge.

Status: `PROVED_HERE`.

Thus the correct answer to the original question is:

\[
\boxed{
\begin{array}{ll}
\text{residual intertwining alone:} & \text{not unique},\\
\text{+ anti-symplecticity + same reduced deck:} & \text{still gauge-family ambiguity},\\
\text{+ same pointwise boundary representative:} & \text{physical first jet rigid modulo gauge}.
\end{array}
}
\]

Status: `PROVED_HERE` in the regular one-constraint setting.

---

## 10. Gauge ambiguity is Noether-trivial when the whole minus sector is co-dressed

If two first jets differ by a characteristic deformation generated by the scalar constraint, the induced change is a reparametrization/Diff gauge displacement.

When the metric and matter fields of the minus sector are transformed together by the same frame map, the corresponding action variation is Noether-trivial modulo boundary terms and/or a redefinition of the lapse multiplier.

Status: `KNOWN_THEOREM` / application of the previously established pure-frame co-dressing identity.

Therefore the first-jet rigidity result is the physically relevant one: the regular pointwise-synchronized canonical extensions do not contain a hidden physical knob capable of changing the source while leaving the deck fixed.

Status: `PROVED_HERE` under Diff-equivariant co-dressing.

---

## 11. A concrete local representative of the radiation fold

On the radiation constraint surface,

\[
D=q\left(1-K^2\right),
\]

with

\[
q=a^2.
\]

The exact fold

\[
q_-=q_+-2D
\]

therefore has the local phase-space representative

\[
\boxed{
q_-=q(2K^2-1).
}
\]

Equivalently,

\[
\boxed{
b=a\sqrt{2K^2-1}.}
\]

Status: `PROVED_HERE`.

In the adapted coisotropic Darboux chart, this representative can be completed locally to an anti-symplectic lift of the reduced `(D,tau)->(-D,tau)` fold.

Status: `KNOWN_THEOREM` / `PROVED_HERE` local existence via the normal form.

---

## 12. The representative fails the exact historical radiation source

For a time-local composite scale-factor readout

\[
b=B(a,K)
\]

with a common physical lapse, the full Legendre transform derived earlier gives the necessary radiation source condition

\[
\boxed{
1+K\partial_K\ln B=\frac Ba.
}
\]

Status: `PROVED_HERE` from the previous FLRW Legendre calculation.

For

\[
B=a\sqrt{2K^2-1},
\]

\[
\boxed{
K\partial_K\ln B
=\frac{2K^2}{2K^2-1}.
}
\]

As `K->1` in the future Milne regime,

\[
1+K\partial_K\ln B\to3,
\]

while

\[
\frac Ba\to1.
\]

Therefore the necessary condition tends to

\[
\boxed{3=1,}
\]

a contradiction.

Status: `PROVED_HERE`.

Hence the local representative fails the historical radiation source factor.

Status:

\[
\boxed{\texttt{REFUTED}.}
\]

---

## 13. First-jet rigidity closes the regular local anti-symplectic rescue

Suppose another regular local anti-symplectic extension:

1. has the same radiation constraint surface;
2. induces the same exact pointwise on-shell fold;
3. uses the same synchronized boundary/frame representative;
4. preserves the same one-parent scalar gauge structure.

By the coisotropic first-jet rigidity lemma, its physical first jet on the reduced quotient is the same as that of the representative above, modulo gauge.

The radiation Legendre source condition depends precisely on that source-visible physical first jet after the full momentum reaction is included.

A pure characteristic/gauge modification cannot change the physical condition under Diff-equivariant co-dressing.

Therefore no member of this regular pointwise-synchronized local anti-symplectic class can turn the asymptotic `3` into the required `1`.

Status:

\[
\boxed{
\texttt{REFUTED: regular local anti-symplectic off-shell re-extension of the exact radiation fold repairs the historical local Janus radiation source.}
}
\]

This is stronger than the earlier statement that one particular local promotion fails.

---

## 14. What if the extension is genuinely history-dependent?

Let the derivative of a general history readout be

\[
\delta g_-(t)
=\int ds\,K(t,s)\delta z(s).
\]

Then the source adjoint is

\[
J(s)=\int dt\,K(t,s)^\dagger\Pi_-(t).
\]

The previous locality lemma established that if, for a dense/source-rich admissible matter space,

\[
J(s)=M(s)\Pi_-(s)
\]

is required to be an exact local multiplication operator for every source, then distributionally

\[
\boxed{
K(t,s)^\dagger=M(s)\delta(t-s)
}
\]

modulo an operator that annihilates all admissible sources.

Status: `PROVED_HERE` under the source-richness assumption.

Therefore a source-visible nonlocal history tail cannot be the origin of the exact local historical Janus radiation source.

If the nonlocal tail annihilates all admissible sources, it may still carry the on-shell deck/boundary information, but it cannot repair the source coefficient.

Status: `PROVED_HERE`.

Thus exact locality of the historical source forces the **source-visible first jet** back to a local diagonal class.

---

## 15. Combined radiation theorem

Under the assumptions:

1. one gravitational canonical phase space / one scalar gauge constraint;
2. one parent Diff/reparametrization symmetry;
3. two matter-independent physical metric readouts;
4. regular anti-symplectic radiation sheet exchange on the reduced physical sector;
5. fixed pointwise boundary/frame synchronization;
6. independent source-rich matter;
7. ordinary variational chain rule;
8. exact historical radiation cross-source required as a local pointwise operator;
9. any history nonlocality that is source-visible is regular enough for the locality-kernel argument;

then the exact boundary-matched radiation fold cannot be promoted to a fundamental source-generating readout reproducing the historical local Janus radiation factor within the tested class.

Proof:

- the on-shell radiation fold fixes the reduced physical deck;
- any regular local anti-symplectic pointwise extension has the same source-visible physical first jet modulo gauge;
- one representative of that first jet is the exact local `B=a sqrt(2K^2-1)` continuation;
- its full Legendre source violates the required radiation condition (`3->1` asymptotically);
- a genuinely nonlocal source-visible derivative cannot reproduce an exact local multiplication operator on a dense source space; its source-visible part must reduce to a local diagonal first jet;
- a source-null nonlocal tail cannot alter the coefficient.

Therefore contradiction.

Status:

\[
\boxed{\texttt{PROVED_HERE}}
\]

within the explicitly stated class.

---

## 16. Important scope limits

This theorem does **not** prove that:

- the published radiation FLRW solutions are mathematically inconsistent;
- a two-gravity/bigravity theory cannot realize them;
- a matter-dependent readout cannot realize them;
- a non-variational prescription cannot realize them;
- a singular/nonregular constrained theory cannot evade the argument;
- the on-shell radiation Janus fold is invalid.

Those stronger claims are not made.

The result is specifically about reconciling the exact local historical radiation source with the one-phase-space, matter-independent, regular variational completion program.

---

## 17. Consequence for the status of `V=b/a`

Within the one-phase-space completion program, the published radiation factor

\[
\boxed{V=b/a}
\]

should no longer be treated as a quantity that a surviving regular readout is expected to reproduce by clever off-shell extension.

That rescue class is now closed under the assumptions above.

The factor remains

\[
\boxed{\texttt{SOURCE_JANUS}}
\]

as part of the historical two-equation formulation.

Its status as a fundamental coefficient of a one-graviton completion is

\[
\boxed{\texttt{REFUTED}}
\]

within the theorem's class.

---

## 18. What survives positively

The following radiation structure remains exact and useful:

\[
\boxed{
q_\pm=(u^2\pm D)\gamma,
}
\]

\[
\boxed{
(D,\tau)\mapsto(-D,\tau),
}
\]

with an anti-symplectic reduced coupled fold.

Status: `PROVED_HERE` in the canonical radiation benchmark.

This is a strong candidate for the **on-shell sheet-exchange geometry** of a completed theory even though it cannot simultaneously serve as the fundamental source-generating local readout with historical `V=b/a`.

Status of the completion interpretation: `CONJECTURE`.

---

## 19. New architectural conclusion

The cleanest surviving split is now:

\[
\boxed{
\text{fundamental local one-parent dynamics}
\quad\neq\quad
\text{historical two local Janus Euler equations},
}
\]

while

\[
\boxed{
\text{on-shell sheet exchange}
\quad\text{may retain the exact Janus radiation fold.}
}
\]

The Moller/boundary structure should therefore be used to organize solution-space sheet exchange and boundary grading, not to force the historical local cross-source operator back into the parent action.

Status: `CONJECTURE` as the surviving completion architecture, supported by the no-go results.

---

## 20. Next decisive task

The research should now stop trying to rescue the exact radiation `V=b/a` inside the regular one-phase-space matter-independent class.

The next constructive question is instead:

> What one-parent nonlinear cosmological equations are forced by closure if we keep the exact linear Janus sign and the exact on-shell radiation fold, but allow the nonlinear source coefficient to differ from historical `V`?

A useful formulation is to parameterize the first allowed nonlinear homogeneous parent source by an unknown invariant coefficient/function, derive it from the one-parent constraint/HDA plus the boundary fold, and calculate the first observable deviation from the historical Janus FLRW evolution.

That deviation would be a direct falsifiable prediction of the completed theory rather than an imposed compatibility factor.