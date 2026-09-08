# Reference-leaf anti-symplectic extension section

**Date:** 2026-09-08

## Purpose

The preceding pass proved that normalized FP-coordinate dependence by itself is not restrictive enough: in local Abelianized coordinates one has exactly `Y=T`, so arbitrary Poincare-homotopy repairs are already arbitrary smooth functions of the normalized FP coordinates.

The missing datum was identified as a closure-independent section

\[
\mathfrak s_{ext}:\mathcal C|_{\mathcal S}\to\mathcal C_{off}
\]

or an equivalently strict restriction of the off-slice ambiguity.

This note constructs a concrete local candidate using only structures already present in the surviving Born--Janus architecture:

1. the **known reference first-class parent** `C_0`;
2. a regular reference gauge slice and its fixed FP/boundary prescription;
3. a reduced anti-symplectic Janus deck on the physical slice;
4. equivariant transport along the **reference** gauge leaves, not along the unknown final deformed parent.

The construction is therefore closure-independent.  It provides an explicit local meaning for the missing section and turns the next second-order residual into a genuine falsifier for this concrete class.

It does **not** prove that the resulting deformed scalar closes.  It removes the remaining circularity in defining its off-slice readout and phase-space grading.

---

## 1. Affine ambiguity of gauge connections

Let

\[
R_0:\mathfrak g\to T\mathcal P
\]

be the gauge anchor of the known reference parent on a regular patch, and let

\[
Q:T\mathcal P\to\mathfrak g
\]

be a connection/right inverse on the vertical distribution:

\[
\boxed{Q R_0=I.}
\]

Define

\[
H:=I-R_0Q.
\]

Then

\[
HR_0=0,\qquad QH=0,\qquad H^2=H.
\]

Status: `PROVED_HERE` by direct algebra; this is the same FP splitting used previously.

Let `Q'` be a second right inverse,

\[
Q'R_0=I.
\]

Set

\[
A:=Q'-Q.
\]

Then

\[
\boxed{AR_0=0.}
\]

For any tangent `X`,

\[
X=HX+R_0QX,
\]

hence

\[
AX=AHX.
\]

Therefore

\[
\boxed{A=AH.}
\]

Conversely, any gauge-algebra-valued one-form `A` with `AR_0=0` gives another right inverse `Q'=Q+A`.

Status: `PROVED_HERE`.

Thus the set of local connections is affine over horizontal gauge-algebra-valued one-forms.  Adding equivariance restricts `A` to tensorial/equivariant horizontal one-forms but does not remove the affine freedom.

Status: `KNOWN_THEOREM` in principal-bundle language; the displayed local proof is `PROVED_HERE`.

This is the geometric version of the previous `Y=T` underdetermination.

---

## 2. Fix the connection from the known reference parent, not the unknown Born--Janus parent

Choose once and for all:

- the reference first-class system `C_0`;
- gauge conditions `chi_0`;
- boundary/zero-mode prescription for the inverse FP operator.

Define

\[
\mathcal M_0=D\chi_0\,R_0
\]

and, on a regular patch,

\[
\boxed{Q_0:=\mathcal M_0^{-1}D\chi_0,}
\qquad
\boxed{H_0:=I-R_0Q_0.}
\]

Status: `PROVED_HERE` as a construction on every regular reference FP patch.

The crucial point is logical:

\[
\boxed{
Q_0\text{ is fixed before }C_1,C_2,\ldots\text{ are adjusted for Born--Janus closure.}
}
\]

Status: definition / closure-independent choice.

This does not make `Q_0` globally canonical.  It makes the completion class mathematically definite.  A different pre-specified reference connection defines a different candidate class which can be compared later by atlas/gluing tests.

---

## 3. Local reference gauge-leaf trivialization

Because the reference constraints are first class and regular, their Hamiltonian vector fields span an involutive distribution on the reference constraint surface.

Status: `KNOWN_THEOREM` / first-class Hamiltonian gauge foliation plus Frobenius on the regular finite-dimensional model; field-theory use remains local/formal.

Choose the reference slice

\[
\mathcal S_0:\chi_0=0.
\]

Locally every nearby point can be written uniquely as

\[
\boxed{z=G_0(y)\cdot s,\qquad s\in\mathcal S_0,}
\]

modulo the usual isotropy caveat.

Status: `KNOWN_THEOREM` locally under the regular slice hypothesis.

Let

\[
\pi_0(z)=s,
\qquad
y_0(z)=y
\]

be the corresponding local retraction and gauge coordinate.

On the slice,

\[
\boxed{D\pi_0=H_0,\qquad Dy_0=Q_0.}
\]

Status: `PROVED_HERE` from the defining horizontal/vertical splitting.

This pair `(pi_0,y_0)` is the closure-independent geometric datum needed to define an actual extension, rather than an arbitrary function of the normalized FP coordinate.

---

## 4. Equivariant reference-leaf extension of a slice readout

Let

\[
F_S:\mathcal S_0\to\mathcal Y
\]

be a physical slice readout, where `Y` carries the appropriate reference gauge action `rho_0`.

Define

\[
\boxed{
\mathfrak s_0(F_S)(z)
:=\rho_0\bigl(y_0(z),F_S(\pi_0(z))\bigr).
}
\]

Equivalently, if `z=G_0(y)·s`,

\[
\boxed{
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s).
}
\]

Status: construction.

It is a section of restriction:

\[
\boxed{
\mathfrak s_0(F_S)|_{\mathcal S_0}=F_S.
}
\]

Status: `PROVED_HERE`.

It is exactly equivariant under the **reference** gauge action:

\[
\boxed{
\mathfrak s_0(F_S)(G_0(a)\cdot z)
=G_0(a)\cdot\mathfrak s_0(F_S)(z)
}
\]

whenever the local product is defined.

Status: `PROVED_HERE` in the local trivialization.

Most importantly, `s_0` is fixed using `C_0,Q_0` and the slice readout.  It does not inspect the Born--Janus second-order closure source.

Status: `PROVED_HERE` as a no-circularity statement.

---

## 5. First jet: recovery of the existing full-FP differential

Differentiate the definition on the slice.  Let

\[
K_0:\mathfrak g\to T\mathcal Y
\]

be the infinitesimal target gauge action.  Then

\[
\boxed{
D\mathfrak s_0(F_S)
=DF_S\,H_0+K_0Q_0.
}
\]

Status: `PROVED_HERE` by the chain rule using `Dpi_0=H_0`, `Dy_0=Q_0`.

Thus the previously used formula

\[
D\mathscr E=DF_SH+KQ
\]

now has a non-circular interpretation: use the **reference** `H_0,Q_0`, fixed independently of the unknown deformed parent.

For a reference gauge tangent,

\[
\boxed{
D\mathfrak s_0(F_S)[R_0(\epsilon)]
=K_0(\epsilon).
}
\]

Status: `PROVED_HERE`.

For a horizontal tangent,

\[
\boxed{
D\mathfrak s_0(F_S)[X_H]
=DF_S[X_H].
}
\]

Status: `PROVED_HERE`.

---

## 6. Second jet is fixed, not an arbitrary homotopy term

Write the extension as the composition

\[
\mathscr E_*(z)=\rho_0(y_0(z),F_S(\pi_0(z))).
\]

At a point of the slice, the ordinary second-order chain rule gives

\[
\boxed{
\begin{aligned}
D^2\mathscr E_*[X,Y]
={}&D^2F_S[H_0X,H_0Y]
+DF_S[D^2\pi_0(X,Y)]\\
&+D_{\mathcal Y}K_{Q_0X}[DF_SH_0Y]
+D_{\mathcal Y}K_{Q_0Y}[DF_SH_0X]\\
&+K_{D^2y_0(X,Y)}
+D^2_{yy}\rho_0[Q_0X,Q_0Y].
\end{aligned}
}
\]

Status: `PROVED_HERE` by the second chain rule, with `D^2_{yy}rho_0` denoting the second derivative of the chosen local reference gauge action chart.

Every term is fixed by:

- the physical slice Hessian `D^2F_S`;
- the reference retraction `pi_0`;
- the reference gauge coordinate `y_0`;
- the reference target action `rho_0`.

There is no new arbitrary order-two function of `Y`.

Status: `PROVED_HERE`.

Therefore this construction supplies exactly the kind of closure-independent second jet that the previous predictivity theorem required.

---

## 7. Reduced anti-symplectic Janus deck

Now specialize to a local reduced Darboux chart on the physical slice,

\[
(Q^a,P_a),
\qquad
\Omega_{red}=dP_a\wedge dQ^a.
\]

Take the simplest hard Janus fold

\[
\boxed{
j(Q,P)=(-Q,+P).}
\]

Then

\[
\boxed{j^2=I,}
\]

and

\[
\boxed{j^*\Omega_{red}=-\Omega_{red}.}
\]

Status: `PROVED_HERE` by direct substitution.

Thus the reduced metric/configuration direction is odd while its conjugate momentum is even.  This is the correct anti-symplectic reversing grading for the local hard phase-space block and must not be confused with `-I` on the entire physical phase space.

Status: `PROVED_HERE`; consistent with the earlier reduced JSG bridge.

A more general reduced anti-symplectic involution may replace this normal form.  Its global existence remains `CONJECTURE`.

---

## 8. Full local anti-symplectic lift including gauge pairs

Use local Abelianized canonical coordinates for the reference constraints,

\[
(T^A,\Pi_A;Q^a,P_a),
\]

with

\[
\Omega=d\Pi_A\wedge dT^A+dP_a\wedge dQ^a,
\qquad
C_A^{(0)}=\Pi_A.
\]

Define

\[
\boxed{
\mathcal J_0(T,\Pi;Q,P)
=(T,-\Pi;-Q,+P).
}
\]

Then

\[
\boxed{\mathcal J_0^2=I}
\]

and

\[
\boxed{\mathcal J_0^*\Omega=-\Omega.}
\]

Status: `PROVED_HERE` by direct canonical calculation.

The reference constraint surface is preserved because

\[
\Pi_A=0\Longrightarrow -\Pi_A=0.
\]

Status: `PROVED_HERE`.

Moreover

\[
\boxed{C_A^{(0)}\circ\mathcal J_0=-C_A^{(0)}.}
\]

For an anti-symplectic map `J`,

\[
J_*X_H=-X_{H\circ J^{-1}}.
\]

Status: `PROVED_HERE` from `J^*Omega=-Omega`.

Therefore

\[
\boxed{
(\mathcal J_0)_*X_{C_A^{(0)}}
=X_{C_A^{(0)}}.
}
\]

Status: `PROVED_HERE`.

So the **gauge orbit tangent is even** although the gauge momentum is odd.  This is exactly the distinction required by the one-Diff architecture.

---

## 9. Gauge-even / physical-metric-odd tangent from one phase space

Let the plus physical metric on the reduced slice be

\[
\boxed{g_+|_{\mathcal S_0}=\mathcal E(Q).}
\]

Define the minus slice metric by the reduced deck,

\[
\boxed{g_-|_{\mathcal S_0}=\mathcal E(-Q).}
\]

Extend both with the same reference-leaf section `s_0`.

At a common fixed background `Q=0`,

\[
D_Qg_-=-D_Qg_+.
\]

Status: `PROVED_HERE` by differentiation.

On a reference pure-gauge tangent,

\[
Dg_-[R_0(\epsilon)]
=K_0(\epsilon)
=Dg_+[R_0(\epsilon)].
\]

Status: `PROVED_HERE`.

Thus the same construction gives simultaneously

\[
\boxed{
\text{physical metric tangent odd},
\qquad
\text{gauge tangent even}.
}
\]

Status: `PROVED_HERE` locally.

This reproduces the linear operator-valued grading that previously required

\[
\Gamma=I-2H_0
\]

on the spatial metric tangent, while clarifying that the **full phase-space** grading is anti-symplectic `Q odd / P even`, not a scalar `-I`.

---

## 10. Linear Janus source sign is recovered

For two own-sheet matter actions,

\[
S_m^+[g_+[z],\psi_+]
+S_m^-[g_-[z],\psi_-],
\]

the parent variation in a reduced physical metric direction `delta Q` contains

\[
\langle T_+,D_Qg_+\,\delta Q\rangle
+\langle T_-,D_Qg_-\,\delta Q\rangle.
\]

At the common background,

\[
D_Qg_-=-D_Qg_+,
\]

so

\[
\boxed{
\delta_QS_m
\propto
\langle D_Qg_+\,\delta Q,T_+-T_-\rangle.
}
\]

Status: `PROVED_HERE` by chain rule.

No negative matter energy and no second spin-2 kinetic pair is introduced.

Status: `PROVED_HERE` for this local kinematic statement.

---

## 11. Nonlinear common jets remain forced rather than independent

Expand the physical metric embedding

\[
\mathcal E(Q)
=\bar g+LQ+\frac12\mathcal B_2(Q,Q)
+\frac16\mathcal B_3(Q,Q,Q)+\cdots.
\]

Then

\[
\boxed{
\begin{aligned}
g_+&=\bar g+LQ+\frac12\mathcal B_2(Q,Q)
+\frac16\mathcal B_3(Q,Q,Q)+\cdots,\\
g_-&=\bar g-LQ+\frac12\mathcal B_2(Q,Q)
-\frac16\mathcal B_3(Q,Q,Q)+\cdots.
\end{aligned}
}
\]

Status: `PROVED_HERE` by substitution `Q->-Q`.

Thus even embedding jets are common and odd jets relative, with no new independent canonical datum.

Status: `PROVED_HERE` perturbatively.

This is compatible with the already-derived common forced TT/scalar second fundamental form.

---

## 12. Descriptor pull-over is fixed by the same spacetime gauge vector

The reference-leaf construction uses **one** parent gauge displacement.  The plus and minus ADM lapse/shift descriptors are merely two decompositions of the same parent spacetime gauge vector relative to the two induced metrics/embeddings.

Therefore the minus descriptor map

\[
\Phi_*:u\mapsto u_-
\]

is not an arbitrary clock-dependent repair: once the two metric/embedding readouts and the reference gauge leaf are fixed, it is determined kinematically by decomposition of the same parent gauge vector.

Status: `PROVED_HERE` as a geometric definition; the explicit all-component nonlinear ADM formula remains `OPEN`.

The previously derived normalized pure-normal formula

\[
\Phi(N,0)
=\left(
\lambda N+T\mathcal L_\lambda[N],
N\mathcal D^{ij}\partial_jT
\right)
\]

is a local perturbative representative of this mechanism.

Status: previous `PROVED_HERE` in its declared FP chart.

---

## 13. Upgrade of the `-3/340` interpretation for this concrete section

The oblique raw witness

\[
\mathscr B(2)-\mathscr B(3)=-\frac3{340}
\]

was obtained by differentiating the physical slice Jacobian along a **reference ADM normal motion** while freezing the off-slice extension.

Status: previous `PROVED_HERE`.

For the reference-leaf section constructed here, exact reference equivariance holds by definition.  Hence differentiating

\[
D\mathscr E_*[R_0(N)]
=K_0(N)
\]

along the oblique horizontal state direction gives the full second-jet identity without assuming existence of the unknown final Born--Janus parent.

Status: `PROVED_HERE` for this candidate section.

Therefore the omitted reference-lift terms cancel the isolated raw readout-transport coefficient.  In the same normalization as the old diagnostic, their sum is

\[
\boxed{+\frac3{340}.}
\]

Status: `PROVED_HERE` **within the reference-leaf extension class and for the same isolated-channel normalization**.

This is stronger than the previous conditional statement: the cancellation now follows from a pre-specified extension based on the known `C_0`, not from assuming the final deformed parent already exists.

It still says nothing about the remaining Hamiltonian/constraint curvature of the deformed scalar.

---

## 14. Concrete candidate scalar class

With the off-slice readouts and descriptor map fixed by the reference-leaf construction, define the strict candidate parent scalar schematically by

\[
\boxed{
C_*[u]
=C_G[u]
+C_+^m[u;g_+]
+\widehat C_-^m[\Phi_*(u);g_-].
}
\]

Here

- `C_G` is the undeformed selected parent ADM/Holst gravity scalar through the tested order;
- `g_+` is the plus reference readout;
- `g_-` is the reduced-deck readout extended by `s_0`;
- `Phi_*` is the same-parent-vector descriptor pull-over;
- no direct cross-matter scalar and no extra canonical pair is added.

Status: `CONJECTURE` as a concrete Born--Janus completion candidate class.

Unlike the previous `C_geom^strict` wording, this class has no arbitrary `Y`-dependent counterterm slot.  The off-slice coefficients are generated by the fixed reference section.

Status: `PROVED_HERE` as a property of the definition.

---

## 15. Genuine second-order residual for the reference section

Expand

\[
C_*=C_0+\varepsilon C_1^{ref}
+\varepsilon^2C_2^{ref}+\cdots
\]

using the already fixed Janus/readout deformation bookkeeping.

Because the extension section is fixed independently of closure, the order-two residual

\[
\boxed{
\mathcal O_2^{ref}[N,M]
:=P_H\Big(
\{C_1^{ref}[N],C_1^{ref}[M]\}
+\{C_0[N],C_2^{ref}[M]\}
+\{C_2^{ref}[N],C_0[M]\}
-\Delta D_2^{ref}[N,M]
\Big)
}
\]

is now a genuine selector.

Status: `PROVED_HERE` as the corrected non-circular falsification object for this explicit class; its value is `OPEN`.

If a compact-support source-rich benchmark gives

\[
\boxed{\mathcal O_2^{ref}\neq0}
\]

modulo Gauss/Diff, boundary terms and admissible canonical redefinitions, then

\[
\boxed{
\texttt{REFUTED: the reference-leaf one-parent completion with undeformed parent ADM/Holst scalar through second order.}
}
\]

Status: conditional falsification criterion.

If

\[
\mathcal O_2^{ref}=0,
\]

then the project obtains its first non-circular second-order local parent-scalar PASS for an explicitly defined off-slice completion class.

Status: conditional research logic.

---

## 16. This does not revive the strong DeWitt-anchor subclass

The construction above uses a reference gauge connection to select representatives/off-slice transport.  It does **not** impose

\[
DF\,\mathbb G\,DF^\dagger=-\lambda\mathbb G_-
\]

nor require the minus readout to obey an autonomous minus ADM kinetic law.

Status: `PROVED_HERE` by inspection of the construction.

Therefore the earlier scope correction remains intact:

\[
\boxed{
\texttt{REFUTED: DeWitt kinetic isometry is universally required by this reference-leaf completion.}
}
\]

A Singer--DeWitt/mechanical connection derived from a chosen field-space supermetric is one possible **connection-selection principle**, not a dynamical equality between the two sheet kinetic terms.

Status: `CONJECTURE` as a possible refinement of `Q_0`.

---

## 17. Connection selection remains non-unique but is now explicit

The affine theorem of Section 1 means that `Q_0` is not selected by the gauge foliation alone.

A more geometric sub-class may choose `Q_0` by orthogonality with respect to a pre-specified field-space supermetric `G_*`:

\[
\boxed{
Q_{G_*}
=(R_0^\dagger G_*R_0)^{-1}R_0^\dagger G_*,
}
\]

whenever the vertical Gram operator is invertible with fixed boundary conditions.

Then

\[
Q_{G_*}R_0=I,
\qquad
R_0^\dagger G_*H_{G_*}=0.
\]

Status: `PROVED_HERE` by direct operator algebra; the use of such orthogonal field-space connections is `KNOWN_THEOREM` in gauge-bundle geometry.

For spatial Diff this is the Singer--DeWitt/mechanical-connection pattern and is naturally elliptic/nonlocal.  For the full ADM normal sector one still needs a phase-space gauge condition such as the already studied local York/FP clock; a pure configuration-space supermetric does not by itself solve refoliation.

Status: `PROVED_HERE` as a scope distinction; construction of the full hybrid global connection is `OPEN`.

This avoids reopening NG-060: a pure spatial metric connection is not being claimed to solve the entire normal-equivariance problem.  It is only a candidate way to select the **spatial part** of the reference connection, with the normal part supplied by the coupled reference FP gauge.

---

## 18. External geometry cross-check

Field-space connection formalisms in gauge theory treat the space of connections as an affine space and use field-space supermetrics to define orthogonal/Singer--DeWitt horizontal distributions.  They also emphasize that such connections are generally nonlocal and that in gravity the field dependence makes their curvature nontrivial.

Status: `KNOWN_THEOREM` / literature cross-check, not an imported Born--Janus result.

Useful references:

- H. Gomes and A. Riello, *The observer's ghost: notes on a field space connection*, JHEP 05 (2017) 017, arXiv:1608.08226.
- H. Gomes, F. Hopfmuller and A. Riello, *A unified geometric framework for boundary charges and dressings: Non-Abelian theory and matter*, Nucl. Phys. B 941 (2019) 249--315, arXiv:1808.02074.

These references support the general connection geometry only.  The anti-symplectic Born--Janus lift and the closure test above are our construction.

---

## 19. Revised P0 after this pass

### P0-A -- local extension section

A concrete closure-independent local section now exists:

\[
\boxed{
\mathfrak s_0(F_S)(G_0(y)\cdot s)
=G_0(y)\cdot F_S(s),
}
\]

combined with the reduced anti-symplectic deck and the gauge-pair lift.

Status: `PROVED_HERE` locally under the regular reference slice assumptions.

Global uniqueness / Gribov / isotropy / atlas gluing remain `OPEN`.

### P0-B -- genuine Hamiltonian closure test

Compute

\[
\boxed{\mathcal O_2^{ref}}
\]

for the smallest source-rich compact-support benchmark that is not kinematically blind.

The raw readout-transport `-3/340` channel is already canceled inside this fixed section and must not be counted again.

The remaining target is the gravity/phase-space contribution of the explicitly induced `C_2^{ref}` together with the known matter and descriptor pieces.

Status: `OPEN`.

A useful next representation is the local Abelianized reference chart: express `C_1^{ref}` and `C_2^{ref}` there and compute the curvature of the induced Hamiltonian connection **without adding the Poincare homotopy repair**.  That directly tests whether the geometric reference section happens to be flat to Janus order two.

Status: `OPEN` / next calculation.

---

## Claim-status summary

- `PROVED_HERE`: two right inverses of the same regular gauge anchor differ by a horizontal gauge-algebra-valued one-form; connection choice is affine.
- `PROVED_HERE`: fixing `C_0`, `chi_0` and the boundary inverse defines a closure-independent reference connection `Q_0=M_0^{-1}Dchi_0`.
- `KNOWN_THEOREM`: a regular first-class reference distribution admits local gauge leaves and a local slice trivialization.
- `PROVED_HERE`: equivariant transport along the reference leaves defines a genuine section of the restriction map.
- `PROVED_HERE`: its first differential is `DF_SH_0+K_0Q_0`.
- `PROVED_HERE`: its second differential is fixed by the displayed second-chain-rule formula and contains no arbitrary order-two `Y` function.
- `PROVED_HERE`: the reduced map `(Q,P)->(-Q,+P)` is anti-symplectic and involutive.
- `PROVED_HERE`: the full local lift `(T,Pi;Q,P)->(T,-Pi;-Q,+P)` is anti-symplectic, involutive, preserves the reference constraint surface and fixes the reference gauge-orbit tangents.
- `PROVED_HERE`: the resulting metric tangent is physical-odd and gauge-even, yielding `T_+-T_-` by chain rule at the common background.
- `PROVED_HERE`: even metric-embedding jets remain common and odd jets relative without new canonical data.
- `PROVED_HERE`: within this reference-leaf extension class, the omitted complement of the isolated oblique `-3/340` raw transport coefficient is fixed and equals `+3/340` in the same normalization.
- `CONJECTURE`: `C_* = C_G + C_+^m + C_-^m[g_-,Phi_*]` with this fixed extension is a viable one-parent Born--Janus scalar candidate.
- `PROVED_HERE`: its second-order residual `O_2^ref` is a non-circular falsifier because no closure-dependent homotopy term is allowed.
- `CONJECTURE`: a Singer--DeWitt/mechanical spatial connection plus coupled reference York/FP normal connection is a promising geometric refinement of `Q_0`, not a revival of the strong DeWitt kinetic anchor.
- `OPEN`: compute `O_2^ref` explicitly on compact-support source-rich data and determine whether the fixed reference section is flat at Janus order two.
