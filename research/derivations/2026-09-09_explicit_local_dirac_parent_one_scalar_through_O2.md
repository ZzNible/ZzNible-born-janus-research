# Explicit local Dirac parent with one scalar through `O_2`

**Date:** 2026-09-09

## Executive result

The previous pass proved two facts that looked, at first sight, in tension:

1. the direct regular finite-jet one-pair readout is impossible because the gauge-even / physical-TT-odd split requires an elliptic projector;
2. the elliptic/pseudodifferential readout can be localized by auxiliary equations carrying no propagating data.

This note turns those facts into an explicit **canonical parent construction through the already-tested second order**.

The key move is to distinguish:

- the **local extended phase space**, where the elliptic dressing/common fields are independent auxiliary coordinates subject to local second-class constraints;
- the **Dirac-reduced phase space**, where those constraints are solved and the familiar pseudodifferential reference-leaf readout reappears.

Let `z` denote the single Holst gravitational state and the two independent matter sectors. Let `a^A` denote collectively the dressing/common auxiliary fields required by the fixed reference-leaf construction. Introduce canonical momenta `p_A` and impose

\[
\boxed{
p_A\approx0,
\qquad
\Theta_A(z,a):=\mathcal L_{AB}(z)a^B-\mathcal S_A(z)\approx0,
}
\]

where `mathcal L` is the local spatial elliptic FP/constraint operator. On the regular nonzero-mode patch, `mathcal L` is invertible.

Then `(p_A,Theta_A)` is a regular second-class pair. It removes **exactly** the auxiliary phase-space directions it added. The pullback of the extended symplectic form to the constraint graph is exactly the original one-pair symplectic form because `p_A=0` there.

If the local scalar is written before solving the elliptic equations as

\[
\boxed{
C_{loc}[N]
=C_H[N;z]
+C_+^m[N;g_+(z,a)]
+C_-^m[N;g_-(z,a)]
}
\]

(with the already-established descriptor/projective pieces included in the same local variables), then its Dirac reduction is precisely

\[
\boxed{
C_{red}[N]=C_{loc}[N]\big|_{a=a_*(z)},
\qquad
a_*(z)=\mathcal L^{-1}\mathcal S[z].
}
\]

The Dirac bracket automatically supplies the chain-rule response of `a_*(z)`. No hand-added cross-source is required.

By the standard symplectic reduction theorem,

\[
\boxed{
\{C_{loc}[N],C_{loc}[M]\}_D\big|_{\Theta=p=0}
=
\{C_{red}[N],C_{red}[M]\}_{red}.
}
\]

The project has already proved

\[
\boxed{\mathcal O_2^{ref}=0}
\]

for that reduced scalar in the fixed reference-leaf/configuration-only/canonical-KG class. Therefore:

\[
\boxed{
\texttt{PROVED_HERE: the local auxiliary Cartan/Holst parent has one scalar first-class constraint through }O_2\texttt{ under the Dirac bracket.}
}
\]

The auxiliary localization adds zero physical DOF, so the gravitational count remains two configuration-space DOF through the tested order.

This is stronger than merely saying that a nonlocal reduced formula can be written locally. It gives the first explicit **local canonical one-scalar parent architecture** in the project, albeit only on the regular perturbative/nonzero-mode patch and not yet as a manifestly four-dimensional local Lagrangian valid to all orders.

---

## 1. Extended one-pair phase space

Start from the single Holst/Cartan gravitational phase space after the standard simplicity/torsion reduction, denoted

\[
\Gamma_H.
\]

Status: `KNOWN_THEOREM` for the standard Holst canonical reduction.

Add the two independent matter phase spaces

\[
\Gamma_{m+}\times\Gamma_{m-}.
\]

Status: definition.

Let the fixed perturbative reference-leaf construction require a finite collection of auxiliary spatial fields

\[
\boxed{a^A(x)}
\]

at the tested order. These may include:

- the local FP dressing field replacing `mathcal M^{-1}Dchi`;
- the scalar/vector common correction replacing inverse constraint operators;
- any local projective/source-reaction auxiliary already shown to be canonical or second-class.

Status: packaging definition; no new physical field is asserted.

Introduce canonical momenta

\[
\boxed{p_A(x)}
\]

and the canonical auxiliary two-form

\[
\Omega_{aux}=\int d^3x\,\delta p_A\wedge\delta a^A.
\]

Thus

\[
\boxed{
\Gamma_{ext}
=\Gamma_H\times\Gamma_{m+}\times\Gamma_{m-}\times T^*\mathcal A.
}
\]

Status: definition.

---

## 2. Local elliptic defining constraints

The reduced reference-leaf construction contains equations of the generic form

\[
\boxed{
\mathcal L_{AB}(z,\partial)a^B
=\mathcal S_A(z,\partial z;\psi_\pm),
}
\]

where `mathcal L` is a finite-order spatial differential operator.

Status: previous `PROVED_HERE` for the FP/common blocks through the tested order.

The nonlocality only appears after solving

\[
a^A_*(z)
=(\mathcal L^{-1})^{AB}\mathcal S_B.
\]

Status: `PROVED_HERE` on the fixed inverse/boundary patch.

Instead, on `Gamma_ext`, impose the local constraints

\[
\boxed{
\theta_{1A}:=p_A\approx0,
}
\]

and

\[
\boxed{
\theta_{2A}:=\Theta_A
:=\mathcal L_{AB}a^B-\mathcal S_A\approx0.
}
\]

Status: local parent definition.

No inverse operator appears in these constraints.

---

## 3. Second-class regularity

The principal auxiliary constraint bracket is

\[
\boxed{
\{p_A(x),\Theta_B(y)\}
=-\mathcal L_{BA}(y,x)
}
\]

up to the standard transpose/sign convention.

Status: `PROVED_HERE`.

The other blocks are lower-order or vanish on the simple graph when `Theta` is independent of `p`.

On the declared regular nonzero-mode patch, `mathcal L` is invertible with the fixed boundary prescription.

Status: prior `PROVED_HERE` / patch assumption.

Therefore the full matrix of brackets of `(p_A,Theta_A)` is invertible.

\[
\boxed{
(p_A,\Theta_A)\text{ is a regular second-class system.}
}
\]

Status: `PROVED_HERE`.

---

## 4. Exact auxiliary DOF count

Suppose there are `m` real auxiliary field components per spatial point.

The auxiliary extension adds

\[
2m
\]

phase-space dimensions.

The `2m` second-class constraints

\[
p_A=0,
\qquad
\Theta_A=0
\]

remove exactly `2m` phase-space dimensions.

Hence

\[
\boxed{
\dim\Gamma_{aux,phys}=0.
}
\]

Status: `PROVED_HERE`.

Therefore the localization contributes no new canonical pair and, in particular, no second TT spin-2 pair.

---

## 5. Pullback of the symplectic form

The second-class surface is the graph

\[
\boxed{
p_A=0,
\qquad
a^A=a_*^A(z).
}
\]

Pull back the extended symplectic form:

\[
\Omega_{ext}
=\Omega_{H+m}
+\int\delta p_A\wedge\delta a^A.
\]

On the graph,

\[
\delta p_A=0
\]

for tangent vectors to the reduced surface.

Therefore

\[
\boxed{
\iota^*\Omega_{ext}=\Omega_{H+m}.
}
\]

Status: `PROVED_HERE`.

Thus the elliptic graph introduces no hidden symplectic correction and no extra canonical momentum merely because `a_*(z)` depends nonlocally on `z`.

This is the canonical version of the rule used throughout the project: a forced common/readout coefficient is not a new DOF unless it has an independent homogeneous canonical datum.

---

## 6. Local scalar before reduction

Define the local scalar constraint on the extended phase space by using the auxiliary fields **without solving them**:

\[
\boxed{
C_{loc}[N]
=C_H[N;z]
+H_+^m[N;g_+(z,a)]
+\widehat H_-^m[N;g_-(z,a),\Phi(z,a)]
}
\]

plus whichever already-established local canonical transvection representative is used for the projective source reaction.

Status: definition of the local parent candidate.

Every occurrence of `mathcal L^{-1}` in the reduced readout has been replaced by the independent local field `a` plus the local constraint `Theta=0`.

Therefore `C_loc` is finite-jet local on the spatial slice through the tested perturbative order.

Status: `PROVED_HERE` under the locality of the previously identified `mathcal L,S` blocks.

There is only **one** lapse smearing `N` and one gravitational scalar generator.

Status: `PROVED_HERE` by construction.

---

## 7. Dirac reduction gives the original reference-leaf scalar

The reduced value of the auxiliary field is

\[
\boxed{a_*(z)=\mathcal L^{-1}\mathcal S[z].}
\]

Hence

\[
\boxed{
C_{loc}[N]\big|_{p=0,\Theta=0}
=C_{red}[N]
}
\]

where `C_red` is exactly the fixed pseudodifferential/reference-leaf scalar already tested in the project.

Status: `PROVED_HERE` by substitution.

This statement includes the fixed boundary/zero-mode prescription; if that prescription is not fixed, the graph is not unique and the present theorem does not apply.

Status: scope condition.

---

## 8. Why the Dirac bracket automatically restores the chain rule

A possible concern is that `C_loc` is varied at fixed independent `a`, whereas the reduced theory contains

\[
a=a_*(z).
\]

The chain rule is not lost. It is encoded by the Dirac bracket.

This follows abstractly from symplectic reduction, but it is useful to display the elementary derivative identity.

Differentiate

\[
\mathcal L(z)a_*(z)-\mathcal S(z)=0.
\]

Then

\[
\boxed{
D a_*[\delta z]
=\mathcal L^{-1}
\left(
D\mathcal S[\delta z]
-(D\mathcal L[\delta z])a_*
\right).
}
\]

Status: `PROVED_HERE`.

For any local functional `F(z,a)`, its reduced derivative is

\[
\boxed{
D F_{red}[\delta z]
=D_zF[\delta z]
+D_aF\,D a_*[\delta z].
}
\]

Status: `PROVED_HERE`.

The inverse `mathcal L^{-1}` appearing here is exactly the inverse block of the second-class constraint matrix in the Dirac bracket.

Therefore the second term is precisely the Dirac-bracket correction.

\[
\boxed{
\{F,G\}_D\big|_{\theta=0}
=\{F_{red},G_{red}\}_{H+m}.
}
\]

Status: `KNOWN_THEOREM` / standard graph symplectic reduction, verified here by the displayed graph structure.

For `F=C_loc`, this is exactly the required gravitational chain-rule cross-source.

\[
\boxed{
\texttt{PROVED_HERE: localization does not replace the Born--Janus chain rule by a direct cross-matter vertex.}
}
\]

---

## 9. One scalar HDA through second order

The reduced reference-leaf calculation established

\[
\boxed{
\{C_{red}[N],C_{red}[M]\}_{red}
=D_{red}[\beta(N,M)]
+O(\varepsilon^3)
}
\]

in the declared class, equivalently

\[
\boxed{\mathcal O_2^{ref}=0.}
\]

Status: prior `PROVED_HERE`.

Using Section 8,

\[
\begin{aligned}
\{C_{loc}[N],C_{loc}[M]\}_D\big|_{\theta=0}
&=\{C_{red}[N],C_{red}[M]\}_{red}\\
&=D_{red}[\beta(N,M)]+O(\varepsilon^3).
\end{aligned}
\]

Therefore

\[
\boxed{
\{C_{loc}[N],C_{loc}[M]\}_D
=D_{loc}[\beta(N,M)]
+O(\varepsilon^3)
}
\]

modulo the second-class constraints and the same fixed boundary prescription.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the first explicit local one-scalar parent closure statement in the project.

Important scope:

- local regular nonzero-mode patch;
- through the already-tested second Janus order only;
- Dirac bracket with respect to the auxiliary elliptic constraints;
- configuration-only physical reduced readout class;
- canonical KG benchmark;
- no claim of global/all-orders closure.

---

## 10. Gauss and spatial Diff extension

Give each auxiliary field `a^A` the tensor/internal transformation law inherited from the quantity it localizes.

Define the extended spatial Diff generator by

\[
\boxed{
D_{ext}[\xi]
=D_{H+m}[\xi]
+\int d^3x\,p_A\,\mathcal L_\xi a^A.
}
\]

Status: standard canonical lift / `KNOWN_THEOREM`.

If the auxiliary field carries Lorentz/internal indices, add the corresponding canonical action to the Gauss generator.

Status: standard canonical lift.

Because `Theta_A` is built covariantly from the same FP/reference-leaf local equations,

\[
\boxed{
\{D_{ext}[\xi],\theta_I\}
\in\operatorname{span}(\theta)
}
\]

and analogously for Gauss.

Status: `PROVED_HERE` through the same perturbative equivariance assumptions used in the reference-leaf construction.

Thus Gauss and spatial Diff descend consistently through the second-class reduction.

---

## 11. Gravitational DOF count

After the ordinary Holst simplicity/torsion reduction, the gravitational parent contains the standard one gravitational canonical pair.

Status: `KNOWN_THEOREM`.

The localization adds zero physical phase-space dimension by Section 4.

The first-class gauge content through the tested order is still one parent set:

- one Lorentz/Gauss group;
- one spatial Diff group;
- one scalar/refoliation generator.

Status: `PROVED_HERE` locally through `O_2` under the Dirac bracket.

Therefore the gravitational reduced phase-space count remains

\[
\boxed{4\text{ phase dimensions per point}}
\]

or

\[
\boxed{2\text{ gravitational configuration DOF per point}}
\]

through the tested regular perturbative order.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is not yet a theorem about global nonlinear rank.

---

## 12. Projective source transvection fits without changing the count

The projective normal source reaction was previously shown to be a canonical transvection

\[
U=e^{\operatorname{ad}_G}
\]

of the parent constraints.

Status: prior `PROVED_HERE`.

Canonical automorphisms preserve the Dirac classification provided the second-class set is transformed consistently.

Status: `KNOWN_THEOREM`.

Hence one may either:

- localize first and then apply the projective canonical transvection to the full constrained system; or
- apply the transvection to the reduced reference-leaf scalar and then localize the resulting elliptic coefficients.

The two are canonically equivalent on the regular perturbative patch.

Status: `PROVED_HERE` as composition of canonical transformation and regular Dirac reduction.

Therefore the successful dust/radiation/KG source projector does not force a second scalar or a second gravitational pair.

---

## 13. Observer/normal issue is now separated from the scalar closure issue

The previous pass proved that a spatial elliptic operator cannot select a unit timelike normal locally and Lorentz-naturally from the Minkowski coframe/connection alone.

Status: prior `PROVED_HERE` / corresponding direct route `REFUTED`.

That issue is **not** the same as the existence of the local canonical one-scalar parent proved here.

In canonical Holst form the embedding normal/lapse/shift are gauge data associated with the one HDA. The local auxiliary equations may therefore be written on each canonical slice without adding a physical observer field.

Status: `PROVED_HERE` as a canonical construction statement.

What remains open is whether this canonical local parent admits a manifestly four-dimensional local Cartan action with no external foliation structure.

\[
\boxed{
\text{canonical local parent through }O_2
\quad\not\Rightarrow\quad
\text{manifest 4D local action already constructed.}
}
\]

Status: `PROVED_HERE` as scope separation.

---

## 14. External primary reference: observer-field route

A known possible bridge between canonical and spacetime-covariant Cartan formulations is the local-observer formalism of Gielen and Wise.

They introduce an internal future-timelike observer field and a corresponding spacetime observer direction, splitting the coframe/connection into spatial and temporal parts while maintaining local Lorentz covariance; when the observer is normal to a foliation, the construction reduces to Hamiltonian/Ashtekar gravity.

Status: `KNOWN_THEOREM` / primary references:

- S. Gielen, D. K. Wise, *Spontaneously broken Lorentz symmetry for Hamiltonian gravity*, Phys. Rev. D 85, 104013 (2012), arXiv:1111.7195.
- S. Gielen, D. K. Wise, *Linking Covariant and Canonical General Relativity via Local Observers*, Gen. Rel. Grav. 44 (2012) 3103, arXiv:1206.0658.

This does **not** prove that the Born--Janus auxiliary readout is observer-independent. It supplies a known Lorentz-covariant language in which the remaining covariantization problem can be posed.

Status: `CONJECTURE` as the Born--Janus application.

---

## 15. New exact connection-change lemma

Let two regular gauge connections `Q` and `Q'` be right inverses of the same gauge anchor `R`:

\[
QR=Q'R=I.
\]

Then

\[
\boxed{Q'-Q=A,\qquad AR=0.}
\]

Status: prior `PROVED_HERE`.

The corresponding horizontal projectors are

\[
H=I-RQ,
\qquad
H'=I-RQ'=H-RA.
\]

Hence the Janus reflections

\[
\Gamma=I-2H,
\qquad
\Gamma'=I-2H'
\]

satisfy

\[
\boxed{
\Gamma'-\Gamma=2RA.
}
\]

Status: `PROVED_HERE`.

Therefore changing the regular reference connection changes the linear reflected readout only by a **vertical parent gauge tangent**.

\[
\boxed{
(\Gamma'-\Gamma)h\in\operatorname{Im}R.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is important for the observer-field route: at linear order, changing the regular slice/observer connection does not change the reduced physical Janus tangent; it only changes its gauge representative.

It does not yet prove all-order observer independence.

---

## 16. Nonlinear section-change version

Let `s_1` and `s_2` be two local sections of the same regular parent gauge bundle over the same reduced patch.

For every reduced point there is a local gauge element `g(x)` such that

\[
\boxed{s_2(x)=g(x)\cdot s_1(x).}
\]

Status: `KNOWN_THEOREM` for local sections of a principal bundle / local gauge orbit chart.

Let the same reduced physical deck/readout `F_S` be lifted equivariantly from either section. Then

\[
\boxed{
F^{(2)}(x)=g(x)\cdot F^{(1)}(x).
}
\]

Status: `PROVED_HERE` from equivariance.

Thus, so long as the **same reduced physical readout** is used, changing the reference section changes only the gauge representative.

This is the nonlinear local geometric reason an observer/slice variable can be a dressing choice rather than a new physical field.

Important caveat: choosing a different reduced `F_S`, not merely a different section/lift, is a different completion and is not gauge.

---

## 17. What has actually been achieved

The project can now separate three increasingly strong statements.

### A. Reduced pseudodifferential completion through `O_2`

\[
\boxed{\texttt{PROVED_HERE}.}
\]

### B. Local canonical auxiliary/Dirac parent through `O_2`

\[
\boxed{\texttt{PROVED_HERE}.}
\]

It has:

- one Holst gravitational pair;
- one scalar first-class generator under the Dirac bracket;
- one Gauss/Lorentz and one spatial Diff group;
- two independent own-sheet matter sectors;
- zero propagating auxiliary localization DOF;
- exact reduction to the previously tested reference-leaf scalar.

### C. Manifestly four-dimensional local covariant action, all orders

\[
\boxed{\texttt{OPEN}.}
\]

This requires a spacetime-covariant realization of the slice/observer/dressing structure, proof of its split/observer independence, global zero/boundary treatment and all-order HDA/rank control.

---

## 18. Sharpened P0

The P0 is no longer simply "does a local one-scalar parent exist at all?" through the tested order.

A local canonical one now exists by explicit Dirac localization.

The sharper question is:

\[
\boxed{
\begin{array}{c}
\text{Can this local canonical Dirac parent be promoted to a manifestly 4D}\
\text{Cartan/Holst action with the same single Diff/Lorentz gauge content,}\
\text{without turning the observer/dressing structure into a physical mode?}
\end{array}
}
\]

Status: `OPEN`.

A negative answer would be a **covariantization no-go**, not a second-order HDA no-go.

A positive answer would give the first genuine local one-pair Born--Janus parent architecture beyond reduced formulas.

---

## 19. Status ledger for this pass

- `PROVED_HERE`: local elliptic inverse fields can be promoted to canonical auxiliary coordinates with constraints `p_A=0`, `L_AB a^B-S_A=0`.
- `PROVED_HERE`: on an invertible nonzero-mode patch these constraints are regular second-class and add zero physical DOF.
- `PROVED_HERE`: the pullback symplectic form is exactly the original one-pair gravitational+matter form because `p_A=0` on the graph.
- `PROVED_HERE`: the Dirac bracket reproduces the chain-rule derivative of the pseudodifferential reduced readout.
- `PROVED_HERE`: the local scalar Dirac-reduces exactly to the fixed reference-leaf scalar.
- `PROVED_HERE`: because `O_2^ref=0` for that reduced scalar, the localized parent has one scalar first-class constraint through `O_2` under the Dirac bracket.
- `PROVED_HERE`: the gravitational count remains two configuration DOF through the tested local order.
- `PROVED_HERE`: changing regular gauge connection changes the linear reflection only by a vertical gauge tangent, `Gamma'-Gamma=2RA`.
- `PROVED_HERE`: two local reference sections lifting the same reduced readout give gauge-related nonlinear representatives.
- `KNOWN_THEOREM`: local-observer Cartan formulations provide a Lorentz-covariant bridge between spacetime and Hamiltonian splits.
- `OPEN`: manifest 4D local action, all-order observer/split independence, global rank/zero/boundary modes, strong-field and QFT consistency.
