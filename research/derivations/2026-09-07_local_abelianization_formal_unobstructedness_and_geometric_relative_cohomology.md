# Local Abelianization, formal unobstructedness, and the geometric relative-cohomology problem

**Date:** 2026-09-07

## Purpose

The preceding pass constructed an explicit first deformation `C_1` and obtained a local first-order cocycle condition `delta_0 C_1=0` using the gauge-reflection readout and the full FP pull-over.

Before attempting a large second-order bracket calculation, this note asks a more adversarial question:

> Is second-order first-class closure itself sufficiently restrictive once arbitrary dependence on the existing FP/gauge coordinates is allowed?

The answer is **no**, locally and formally.

On a regular patch where the reference first-class constraints can be Abelianized, the deformation problem becomes the flatness equation for a Hamiltonian connection over the local gauge-coordinate space.  If arbitrary gauge-coordinate-dependent counterterms are permitted, the second-order obstruction is locally exact by the Poincare lemma, and the same mechanism extends recursively order by order under the usual formal regularity assumptions.

Therefore a brute-force proof that some unrestricted `C_2` exists would have little physical content.  The nontrivial Born--Janus question is a **relative** deformation problem:

\[
\boxed{
\text{first-class closure}
\quad\text{within the much smaller class of geometric readout/FP/minimal-matter deformations}.}
\]

This identifies the correct meaning of the next obstruction class and prevents arbitrary FP-clock counterterms from being mistaken for a predictive theory.

---

## 1. Local Abelianization of a regular first-class system

Consider first a finite-dimensional regular symplectic model with irreducible first-class constraints

\[
C_A^{(0)}\approx0,
\qquad A=1,\ldots,m.
\]

Under the standard local regularity hypotheses, one can choose local canonical coordinates

\[
\boxed{
(T^A,P_A;Q^a,P_a)
}
\]

such that the reference constraints are locally equivalent to

\[
\boxed{C_A^{(0)}=P_A.}
\]

Status: `KNOWN_THEOREM` (local Abelianization / canonical normal form for regular first-class constraints in finite-dimensional constrained Hamiltonian systems).

For field theory and the full ADM HDA, global/local-functional Abelianization has additional analytic and zero-mode subtleties.  The use below is therefore a **formal local model of the regular nonzero-mode gauge patch**, not a theorem about global GR superspace.

Status of direct field-theory extrapolation: `CONJECTURE` / formal guide.

---

## 2. Deformed scalar/gauge constraints as a Hamiltonian connection

Write a deformation in the Abelianized chart as

\[
\boxed{
C_A
=P_A+h_A(T,Q,P;\epsilon),
}
\]

with

\[
h_A
=\epsilon h_A^{(1)}
+\epsilon^2h_A^{(2)}
+\epsilon^3h_A^{(3)}+\cdots,
\]

and assume the `h_A` do not depend on the gauge momenta `P_A` in this normal form.

The canonical bracket gives

\[
\boxed{
\{C_A,C_B\}
=-\partial_A h_B
+\partial_B h_A
+\{h_A,h_B\}_{phys},
}
\]

where

\[
\{\ ,\ \}_{phys}
\]

is the Poisson bracket in the physical variables `(Q^a,P_a)`.

Status: `PROVED_HERE` by direct canonical calculation.

Thus Abelian first-class closure is the zero-curvature equation

\[
\boxed{
\partial_Ah_B-\partial_Bh_A
=\{h_A,h_B\}_{phys}.
}
\]

Equivalently, `h_A dT^A` is a Hamiltonian connection on the bundle of physical phase spaces over the local gauge-coordinate patch.

Status: `PROVED_HERE`.

---

## 3. First order is locally weak as a selector

At first order,

\[
\boxed{
\partial_Ah_B^{(1)}
-\partial_Bh_A^{(1)}=0.
}
\]

Status: `PROVED_HERE`.

Given arbitrary prescribed values

\[
\bar h_A^{(1)}(Q,P)
:=h_A^{(1)}(T=0,Q,P)
\]

on the gauge slice, the trivial extension

\[
\boxed{
h_A^{(1)}(T,Q,P)=\bar h_A^{(1)}(Q,P)}
\]

is closed in `T` and solves the first-order equation.

Status: `PROVED_HERE`.

Therefore:

\[
\boxed{
\text{an unrestricted local first-order cocycle PASS is not by itself a strong selector of the physical completion.}
}
\]

Status: `PROVED_HERE` in the Abelianized local model.

This does **not** invalidate the previous explicit Born--Janus `C_1`: that construction is stronger because it also carries a specific geometric readout, source sign and FP interpretation.  It only corrects the amount of evidential weight one should assign to `delta_0 C_1=0` alone.

---

## 4. Second-order equation

Take the first-order coefficient `h_A^(1)` to be `T`-independent as above.

At second order the flatness equation becomes

\[
\boxed{
\partial_Ah_B^{(2)}
-\partial_Bh_A^{(2)}
=F_{AB}^{(2)},
}
\]

where

\[
\boxed{
F_{AB}^{(2)}
:=\{h_A^{(1)},h_B^{(1)}\}_{phys}.
}
\]

Status: `PROVED_HERE`.

Because `h_A^(1)` is independent of `T`, the two-form `F^(2)` is also independent of `T`, hence

\[
\boxed{d_TF^{(2)}=0.}
\]

Status: `PROVED_HERE`.

On a star-shaped/contractible local gauge-coordinate patch, the Poincare lemma therefore guarantees a solution.

Status: `KNOWN_THEOREM` (Poincare lemma).

---

## 5. Explicit second-order homotopy repair

For constant-in-`T` `F_AB^(2)`, one explicit solution is

\[
\boxed{
h_A^{(2)}
=\frac12T^B F_{BA}^{(2)}.}
\]

Indeed,

\[
\partial_A h_B^{(2)}
-\partial_B h_A^{(2)}
=F_{AB}^{(2)}.
\]

Status: `PROVED_HERE` by direct differentiation and antisymmetry of `F_AB`.

Therefore

\[
\boxed{
\text{every }T\text{-independent first-order slice deformation has a local second-order first-class repair if arbitrary gauge-coordinate dependence is allowed.}
}
\]

Status: `PROVED_HERE` in the finite-dimensional Abelianized model.

This is the key result of the pass.

---

## 6. General homotopy operator

For a closed `T`-space two-form

\[
S_{AB}(T,Q,P)dT^A\wedge dT^B/2,
\]

the standard radial homotopy on a star-shaped patch gives a one-form

\[
\boxed{
(KS)_A(T)
=\int_0^1 ds\,s\,T^B S_{BA}(sT).
}
\]

If

\[
d_TS=0,
\]

then

\[
\boxed{d_T(KS)=S}
\]

(up to the standard value-at-the-origin convention, which vanishes for a two-form).

Status: `KNOWN_THEOREM` / standard Poincare homotopy formula.

Thus any higher-order curvature source that is `d_T`-closed is locally removable by a gauge-coordinate-dependent coefficient.

---

## 7. Formal higher-order recursion

Write the flatness equation as

\[
\boxed{
F_{AB}[h]
:=\partial_Ah_B-\partial_Bh_A-\{h_A,h_B\}_{phys}=0.
}
\]

Suppose it is solved through order `epsilon^(n-1)`.  At order `n`, the unknown `h_A^(n)` enters linearly through

\[
\boxed{d_T h^{(n)}=S^{(n)},}
\]

where `S^(n)` is built from lower-order coefficients.

The Hamiltonian Jacobi identity implies the corresponding Bianchi identity for the connection curvature.  When all lower orders satisfy flatness, the order-`n` source obeys

\[
\boxed{d_TS^{(n)}=0.}
\]

Status: `PROVED_HERE` formally from the Jacobi/Bianchi identity for the Hamiltonian connection.

Therefore on a contractible gauge-coordinate patch

\[
\boxed{h^{(n)}=K S^{(n)}}
\]

provides a formal recursive solution.

Status: `PROVED_HERE` as a formal finite-dimensional power-series construction under the stated regularity assumptions.

For the full field-theoretic HDA, functional domains, locality, boundary modes and convergence are not controlled by this argument.

Status of unrestricted field-theory all-order completion: `CONJECTURE`, not promoted.

---

## 8. Interpretation: unrestricted first-class closure is too flexible

The homotopy repair uses the already existing gauge coordinates `T^A`; it introduces no new canonical pair.

Thus, if the only requirements were

- local formal first-class closure;
- no additional canonical pair;
- arbitrary dependence on gauge coordinates allowed;

then many apparent second-order obstructions could simply be absorbed into terms such as

\[
\boxed{
\frac12T^B\{h_B^{(1)},h_A^{(1)}\}_{phys}.
}
\]

Status: `PROVED_HERE` in the Abelianized model.

Hence:

\[
\boxed{
\texttt{REFUTED: unrestricted local first-class closure alone is a sufficiently predictive selector of the Born--Janus completion.}
}
\]

Status: `REFUTED` in the regular Abelianized class.

This is a predictivity obstruction, not a no-go against existence.

---

## 9. Why the unrestricted repair is not automatically acceptable for Born--Janus

The Born--Janus program imposes substantially more than first-class closure.

Allowed corrections must remain compatible with:

1. a metric/readout interpretation `g_+[z],g_-[z]`;
2. one parent Diff/Lorentz geometry;
3. two independent own-sheet minimal matter sectors;
4. chain-rule sources rather than arbitrary fundamental cross-matter terms;
5. no new homogeneous gravitational pair;
6. controlled spatial nonlocality and a coherent Cauchy problem;
7. the already-derived odd physical / even gauge grading;
8. eventually a covariant/classically stable and QFT-compatible interpretation.

A generic homotopy counterterm

\[
T^B\{h_B^{(1)},h_A^{(1)}\}_{phys}
\]

need not be the Taylor coefficient of any induced metric readout or descriptor pull-over.  It can also contain products of matter responses whose variation changes matter equations in a way not equivalent to own-sheet minimal coupling.

Status: `PROVED_HERE` as a logical distinction; whether the specific Born--Janus source does so is `OPEN` until computed.

---

## 10. Relative deformation complex

Let

\[
\mathcal C_{unres}
\]

denote the unrestricted local/formal space of gauge-coordinate-dependent constraint deformations.

Let

\[
\boxed{
\mathcal C_{geom}\subset\mathcal C_{unres}
}
\]

be the much smaller class generated by:

- Taylor coefficients of the physical metric readouts;
- their FP-equivariant off-slice extensions;
- the state-dependent geometric descriptor pull-over `Phi`;
- the existing parent gravitational variables;
- two own-sheet minimally coupled matter actions;
- no additional canonical pair.

Status: definition.

The physically meaningful obstruction is not the unrestricted cohomology class

\[
[ S^{(n)} ]_{unres},
\]

which is locally trivial in the Abelianized model.

It is the **relative class**

\[
\boxed{
[ S^{(n)} ]_{geom}
:=
S^{(n)}
\mod
\delta_0(\mathcal C_{geom}^{(n)}).
}
\]

Status: `PROVED_HERE` as the correct mathematical formulation of the restricted existence problem.

If this relative class is nonzero, arbitrary FP-clock terms may close the algebra formally but do not constitute an admissible Born--Janus completion.

---

## 11. Consequence for the explicit `C_1`

The previous construction

\[
C_1
=\langle D_q\widehat C_-^m,f_1\rangle
+\widehat C_-^m[\phi_1]
\]

remains useful because it belongs to `C_geom` and carries the desired linear Janus source sign.

Its status should however be read carefully:

\[
\boxed{
\delta_0C_1=0
}

is a genuine necessary PASS in the declared geometric FP class, but first-order closure by itself is not surprising once arbitrary local gauge-coordinate extensions are possible.

Status: `PROVED_HERE` scope correction.

The discriminating test starts when the next required coefficient is restricted to the geometric class.

---

## 12. Second-order geometric ansatz versus unrestricted homotopy repair

The previously proposed geometric second-order ansatz is

\[
\boxed{
\begin{aligned}
C_2^{geom}[u]
={}&\frac12\langle D_q^2\widehat C_-^m[u][f_1,f_1]\rangle
+\langle D_q\widehat C_-^m[u],f_2\rangle\\
&+\langle D_q\widehat C_-^m[\phi_1u],f_1\rangle
+\widehat C_-^m[\phi_2u]
+C_{2,G/FP}^{geom}[u].
\end{aligned}
}
\]

Here `f_2` is constrained by the second fundamental form of the gravitational constraint manifold and `phi_2` by the geometric FP descriptor map.

By contrast the unrestricted Abelianized repair is schematically

\[
\boxed{
C_{2,A}^{hom}
=\frac12T^B\{C_{1,B},C_{1,A}\}_{phys}.
}
\]

The decisive question is therefore

\[
\boxed{
C_2^{hom}
\stackrel{?}{\sim}
C_2^{geom}
\quad\text{mod vertical/spatial constraints and allowed field redefinitions}.}
\]

Status: `OPEN`.

If yes on a source-rich benchmark, second order passes geometrically.

If no, the discrepancy is the desired relative no-go.

---

## 13. Matter-minimality test for the homotopy term

A useful immediate discriminator is variation with respect to the independent matter fields.

Let the unrestricted repair contain a term quadratic in first-order source responses,

\[
C_2^{hom}\supset T\,\mathcal S_1[\psi_+]\mathcal S_1[\psi_-]
\]

or any analogous direct mixed source product.

Then varying with respect to `psi_+` gives a term proportional to the minus-sector source response.  Unless this term is exactly reproduced by variation of an induced metric readout `g_+[z]` through the parent gravitational variables, it changes the plus matter equation by a fundamental cross-matter interaction.

Therefore:

\[
\boxed{
\text{a homotopy repair that is not representable as readout/descriptor chain rule fails exact own-sheet matter minimality.}
}
\]

Status: `PROVED_HERE` as a necessary condition, extending the earlier direct-cross-action obstruction.

This gives a concrete way to test whether unrestricted formal closure lies inside `C_geom`.

---

## 14. New P0 target

The next calculation should not ask merely whether some `C_2` exists.

It should compute on the simplest source-rich nonparallel TT--scalar benchmark:

\[
\boxed{
S_2:=-\frac12[C_1,C_1]_{def},
}

then construct two candidates:

1. the unrestricted local Abelianized homotopy solution `C_2^hom`;
2. the geometric solution space `C_2^geom` generated by the already-derived common second fundamental form, FP `phi_2`, and allowed gravity-only/vertical pieces.

Then compare their matter variations and horizontal physical kernels.

The falsifier is

\[
\boxed{
S_2\notin\delta_0(\mathcal C_{geom}^{(2)}).
}
\]

This is now a meaningful no-go even though

\[
S_2\in\delta_0(\mathcal C_{unres}^{(2)})
\]

locally/formally.

Status: `CONJECTURE` / next computation.

---

## 15. Architectural consequence

Repeated FP repairs have not shown that the theory is complete.  They have shown something subtler:

\[
\boxed{
\text{gauge-coordinate freedom is powerful enough to remove many algebraic defects unless the admissible geometric class is fixed in advance.}
}
\]

Status: `PROVED_HERE` in the regular local Abelianized model.

Therefore the project must resist the temptation to accept every successful algebraic repair.  A repair counts only if it is derived from the same one-parent geometric readout/minimal-matter architecture and does not introduce arbitrary clock-dependent interactions.

---

## Claim-status summary

- `KNOWN_THEOREM`: regular irreducible finite-dimensional first-class constraints admit a local Abelianized canonical normal form under standard hypotheses.
- `PROVED_HERE`: in that chart, constraints `P_A+h_A` close Abelianly iff `partial_A h_B-partial_B h_A={h_A,h_B}_phys`.
- `PROVED_HERE`: any prescribed first-order slice coefficient has a `T`-independent first-order closed extension.
- `PROVED_HERE`: the second-order source is `F_AB^(2)={h_A^(1),h_B^(1)}_phys` for a `T`-independent first-order extension.
- `PROVED_HERE`: `h_A^(2)=T^B F_BA^(2)/2` is an explicit local second-order repair.
- `KNOWN_THEOREM`: the Poincare homotopy operator solves `d_T k=S` for closed forms on a star-shaped patch.
- `PROVED_HERE`: the Hamiltonian Jacobi identity gives the formal Bianchi condition needed for recursive higher-order homotopy repair once lower orders close.
- `PROVED_HERE`: unrestricted local/formal first-class closure is therefore too flexible to be a predictive selector in the Abelianized finite-dimensional class.
- `REFUTED`: unrestricted local first-class closure alone is a sufficiently predictive criterion for the Born--Janus completion.
- `CONJECTURE`: the same formal unobstructedness applies to the regular nonzero-mode field-theory patch absent locality/boundary restrictions; no global ADM theorem is claimed.
- `PROVED_HERE`: the physically meaningful obstruction is relative to the restricted geometric class `C_geom` of readout/FP/minimal-matter deformations.
- `PROVED_HERE`: a generic homotopy repair that cannot be represented by readout/descriptor chain rule violates exact own-sheet matter minimality if it produces direct mixed matter variation.
- `OPEN`: determine whether the explicit Born--Janus second-order source lies in `delta_0(C_geom^(2))`.
