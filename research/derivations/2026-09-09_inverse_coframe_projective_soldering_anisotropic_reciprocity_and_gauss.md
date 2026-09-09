# Inverse-coframe projective soldering: anisotropic reciprocity, cotangent source map, and Lorentz/Gauss completion

**Date:** 2026-09-09

## Executive result

The previous pass produced a matrix projective interpolation

\[
q_-(v)=E(v)^Tq_+E(v),\qquad E(v)=(I-vY)^{-1},
\]

and an exact normal-source reaction.  The unresolved point was the **full anisotropic spatial source Jacobian and sheet reciprocity**.

The clean object is not the metric square root `Omega` by itself.  It is an **inverse-coframe translation**.

Let `e_+` and `e_-` be spatial coframes with

\[
q_+=e_+^Te_+ ,\qquad q_-=e_-^Te_- .
\]

Define the inverse-coframe difference

\[
\boxed{
\mathcal K:=e_+^{-1}-e_-^{-1}.
}
\]

Then

\[
\boxed{
e_-=(e_+^{-1}-\mathcal K)^{-1}.}
\]

This is a fractional/projective map with the exact group law

\[
\boxed{F_{\mathcal K_2}\circ F_{\mathcal K_1}=F_{\mathcal K_1+\mathcal K_2},
\qquad F_{\mathcal K}^{-1}=F_{-\mathcal K}.}
\]

Thus sheet exchange is exactly

\[
\boxed{e_+\leftrightarrow e_-,\qquad \mathcal K\mapsto-\mathcal K.}
\]

The old scalar FLRW projective relation is the isotropic reduction

\[
\boxed{\mathcal K=(1/a-1/b)I.}
\]

The matrix normal interpolation is simply

\[
\boxed{e_-^{-1}(v)=e_+^{-1}-v\mathcal K,}
\]

so the previously introduced matrix projective interpolation was not an arbitrary ansatz: it is a straight line in **inverse-coframe space**.

At fixed `mathcal K`, its exact spatial differential is

\[
\boxed{
\delta e_-
=e_-e_+^{-1}\,\delta e_+\,e_+^{-1}e_- .
}
\]

Hence the full coframe cotangent map is

\[
\boxed{
P_+^{\rm cross}
=(e_-e_+^{-1})^T P_- (e_+^{-1}e_-)^T,
}
\]

and the inverse sheet map gives the exact inverse cotangent transformation.  **Anisotropic reciprocity therefore PASSES at the coframe level.**

There is, however, a crucial gauge lesson.  `mathcal K` is not Lorentz inert.  Under one parent spatial Lorentz/rotation

\[
e_\pm\mapsto R e_\pm
\]

it transforms as

\[
\boxed{\mathcal K\mapsto \mathcal K R^{-1}.}
\]

If one freezes `mathcal K` while projecting immediately to metric variations, the induced symmetric-stress map is not reciprocal for anisotropic relative deformations.  A two-eigenvalue counterexample gives a product factor

\[
\frac{(\lambda_i+\lambda_j)^2}{4\lambda_i\lambda_j}\neq1.
\]

Thus the naive metric-only anisotropic completion is `REFUTED`.  The missing term is precisely the Lorentz/soldering companion variation of `mathcal K`.

The chain rule supplies it automatically.  Variation with respect to `mathcal K` gives

\[
\boxed{P_{\mathcal K}=e_-^T P_- e_-^T.}
\]

For a vertical parent Lorentz tangent

\[
\delta e_+=\lambda e_+,
\qquad
\delta\mathcal K=-\mathcal K\lambda,
\]

the reconstructed minus coframe satisfies

\[
\delta e_-=\lambda e_-.
\]

Therefore the total source contraction is exactly the ordinary minus-sector Lorentz Ward identity.  No second Lorentz group and no independent frame mode is required.

At the common point `mathcal K=0`, the two key tangent requirements coexist:

- pure gauge: `delta mathcal K=0`, hence `delta e_-=delta e_+`;
- physical Janus odd tangent: requiring `delta e_-=-delta e_+` fixes
  \[
  \boxed{
  \delta\mathcal K
  =-2e^{-1}(\delta e_+)e^{-1}.
  }
  \]

This is an explicit coframe version of the gauge-even / physical-odd reflection.

Finally define the inverse-coframe midpoint

\[
\boxed{
\mathfrak m:=\frac12(e_+^{-1}+e_-^{-1}).
}
\]

Then

\[
\boxed{
e_\pm^{-1}=\mathfrak m\pm\frac12\mathcal K,}
\]

with `mathfrak m` sheet-even and `mathcal K` sheet-odd.  Consequently

\[
\boxed{
e_\pm=(\mathfrak m\pm\mathcal K/2)^{-1}.}
\]

This is a particularly simple nonlinear language for the current Born--Janus architecture: the common nonlinear sector is carried by the even reconstructed midpoint, the relative sector by the odd inverse-soldering coordinate, and neither is a new field if both are functionals of the same parent state.

The remaining dynamical question is not this kinematics.  It is whether `mathfrak m[z]` and `mathcal K[z]` can be reconstructed from **one** gravitational phase space so that the unique parent scalar closes and no independent homogeneous data are hidden in `mathfrak m`.

---

## 1. Coframe conventions

Use a positive spatial slice and a single internal Euclidean metric for the spatial coframe block.  Let

\[
\boxed{q_+=e_+^Te_+,\qquad q_-=e_-^Te_-.}
\]

Status: definition.

This is a local Cartan/coframe representation of the spatial metrics.  The full spacetime Lorentzian extension remains to be constructed.

Status: `OPEN` for the full 3+1 Lorentzian object.

---

## 2. Inverse-coframe translation

Define

\[
\boxed{\mathcal K:=e_+^{-1}-e_-^{-1}.}
\]

Status: invented Born--Janus completion variable, not `SOURCE_JANUS`.

Then

\[
\boxed{e_-^{-1}=e_+^{-1}-\mathcal K}
\]

and therefore

\[
\boxed{e_-=F_{\mathcal K}(e_+):=(e_+^{-1}-\mathcal K)^{-1}.}
\]

Status: `PROVED_HERE` algebraically.

The regularity condition is invertibility of `e_+^{-1}-mathcal K`.

---

## 3. Exact projective group law

Apply two translations:

\[
\begin{aligned}
F_{\mathcal K_2}(F_{\mathcal K_1}(e))^{-1}
&=F_{\mathcal K_1}(e)^{-1}-\mathcal K_2\\
&=e^{-1}-\mathcal K_1-\mathcal K_2.
\end{aligned}
\]

Hence

\[
\boxed{
F_{\mathcal K_2}\circ F_{\mathcal K_1}
=F_{\mathcal K_1+\mathcal K_2}.}
\]

Status: `PROVED_HERE`.

Therefore

\[
\boxed{F_{\mathcal K}^{-1}=F_{-\mathcal K}.}
\]

Status: `PROVED_HERE`.

This gives exact sheet reciprocity at the coframe map level.

---

## 4. Sheet deck parity

Swapping the two coframes gives

\[
\mathcal K'=e_-^{-1}-e_+^{-1}=-\mathcal K.
\]

Thus

\[
\boxed{e_+\leftrightarrow e_-,\qquad \mathcal K\mapsto-\mathcal K.}
\]

Status: `PROVED_HERE`.

The inverse-coframe difference is therefore a natural sheet-odd variable.

---

## 5. Isotropic FLRW reduction

For

\[
e_+=aI,\qquad e_-=bI,
\]

one obtains

\[
\boxed{\mathcal K=(1/a-1/b)I.}
\]

Status: `PROVED_HERE`.

Solving for `b`,

\[
\boxed{
b=\frac{a}{1-a k},\qquad k:=1/a-1/b.}
\]

Status: `PROVED_HERE`.

This is exactly the scalar projective relation used in the successful dust/radiation/KG minisuperspace tests.

---

## 6. Normal interpolation is affine in inverse-coframe space

Define

\[
\boxed{e(v)^{-1}=e_+^{-1}-v\mathcal K.}
\]

Then

\[
\boxed{e(0)=e_+,\qquad e(1)=e_-.}
\]

Status: `PROVED_HERE`.

Equivalently,

\[
e(v)=e_+\left(I-v\mathcal K e_+\right)^{-1}.
\]

Define

\[
Y:=\mathcal K e_+.
\]

Then

\[
\boxed{e(v)=e_+(I-vY)^{-1}.}
\]

Status: `PROVED_HERE`.

Consequently

\[
q(v)=(I-vY)^{-T}q_+(I-vY)^{-1},
\]

which is the matrix projective interpolation derived in the previous pass.

Status: `PROVED_HERE` identification.

---

## 7. Exact normal logarithmic derivative

Differentiate

\[
e(v)^{-1}=e_+^{-1}-v\mathcal K.
\]

Then

\[
\boxed{e_v=e\mathcal K e.}
\]

Status: `PROVED_HERE`.

The internal logarithmic derivative is

\[
\boxed{e_v e^{-1}=e\mathcal K.}
\]

At `v=1`,

\[
e_-\mathcal K
=e_-e_+^{-1}-I.
\]

Define the internal relative endomorphism

\[
\boxed{\Lambda:=e_-e_+^{-1}.}
\]

Then

\[
\boxed{e_v e^{-1}|_{v=1}=\Lambda-I.}
\]

Status: `PROVED_HERE`.

The coordinate relative endomorphism

\[
\Omega:=e_+^{-1}e_-
\]

is similar to `Lambda`; they have the same eigenvalues and determinant.

Status: `PROVED_HERE`.

---

## 8. Exact spatial differential at fixed inverse-soldering coordinate

Differentiate

\[
e_-^{-1}=e_+^{-1}-\mathcal K
\]

with `delta mathcal K=0`:

\[
\delta e_-^{-1}
=-e_+^{-1}(\delta e_+)e_+^{-1}.
\]

Using

\[
\delta e_-=-e_-\delta(e_-^{-1})e_-,
\]

one obtains

\[
\boxed{
\delta e_-
=e_-e_+^{-1}(\delta e_+)e_+^{-1}e_-.
}
\]

Status: `PROVED_HERE`.

With

\[
\Lambda=e_-e_+^{-1},\qquad \Omega=e_+^{-1}e_-,
\]

this is

\[
\boxed{\delta e_-=\Lambda\,\delta e_+\,\Omega.}
\]

Status: `PROVED_HERE`.

---

## 9. Exact coframe cotangent source map

Let `P_-` be a covector conjugate to the minus coframe under the Frobenius pairing

\[
\langle P,\delta e\rangle=\operatorname{tr}(P^T\delta e).
\]

Status: definition.

Using

\[
\delta e_-=\Lambda\delta e_+\Omega,
\]

one finds

\[
\langle P_-,\delta e_-\rangle
=\langle \Lambda^TP_-\Omega^T,\delta e_+\rangle.
\]

Therefore

\[
\boxed{
P_+^{\rm cross}=\Lambda^TP_-\Omega^T.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

For the inverse sheet map `F_-mathcal K`, the tangent is the inverse linear operator

\[
\delta e_+=\Lambda^{-1}\delta e_-\Omega^{-1},
\]

so its cotangent map is the exact inverse.

Therefore

\[
\boxed{\texttt{PROVED_HERE: anisotropic sheet reciprocity holds exactly at the full coframe/cotangent level}.}
\]

---

## 10. Variation with respect to the inverse-soldering coordinate

At fixed `e_+`,

\[
\delta e_-^{-1}=-\delta\mathcal K,
\]

so

\[
\boxed{\delta e_-=e_-\delta\mathcal K\,e_-.}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
P_{\mathcal K}=e_-^TP_-e_-^T.
}
\]

Status: `PROVED_HERE`.

If `mathcal K` is reconstructed from the existing parent state, this is a chain-rule source channel, not a new canonical pair.

Status: `PROVED_HERE` conditionally on `mathcal K=mathcal K[z]`.

If `mathcal K` is instead promoted to an independent unconstrained coframe-valued field, it introduces new canonical data and is outside the current architecture.

Status: `PROVED_HERE` DOF warning.

---

## 11. One-parent Lorentz covariance

Under a single parent spatial Lorentz/rotation transformation

\[
\boxed{e_\pm\mapsto R e_\pm,}
\]

the inverse coframes transform as

\[
e_\pm^{-1}\mapsto e_\pm^{-1}R^{-1}.
\]

Hence

\[
\boxed{\mathcal K\mapsto\mathcal K R^{-1}.}
\]

Status: `PROVED_HERE`.

Infinitesimally, for antisymmetric `lambda`,

\[
\boxed{\delta_\lambda e_+=\lambda e_+,
\qquad
\delta_\lambda\mathcal K=-\mathcal K\lambda.}
\]

Status: `PROVED_HERE`.

Substituting into the chain-rule differential gives

\[
\boxed{\delta_\lambda e_-=\lambda e_-.}
\]

Status: `PROVED_HERE`.

Thus one diagonal Lorentz group acts consistently on both readouts.

---

## 12. Gauss/Ward identity with the soldering companion

For minimally coupled metric matter, the coframe source annihilates a pure local Lorentz rotation:

\[
\boxed{\langle P_-,\lambda e_-\rangle=0.}
\]

Status: `KNOWN_THEOREM` / local Lorentz Ward identity in coframe variables.

Because the reconstructed vertical tangent is

\[
(\delta e_+,\delta\mathcal K)
=(\lambda e_+,-\mathcal K\lambda),
\]

the full chain-rule contraction satisfies

\[
\boxed{
\langle P_+^{cross},\lambda e_+\rangle
+\langle P_{\mathcal K},-\mathcal K\lambda\rangle
=\langle P_-,\lambda e_-\rangle
=0.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

Therefore the inverse-coframe projective map is compatible with **one parent Lorentz/Gauss symmetry** provided `mathcal K` is transported equivariantly.

---

## 13. Common-point gauge-even / physical-odd tangent

At the common point

\[
\mathcal K=0,\qquad e_+=e_-=e.
\]

For a vertical Lorentz tangent, covariance gives

\[
\delta_\lambda\mathcal K=0,
\]

and therefore

\[
\boxed{\delta_\lambda e_-=\delta_\lambda e_+.}
\]

Status: `PROVED_HERE`.

Now impose the Janus physical odd tangent

\[
\delta e_-=-\delta e_+
\]

on a physical horizontal direction.  The full differential at `mathcal K=0` is

\[
\delta e_-=\delta e_+ + e\,\delta\mathcal K\,e.
\]

Hence

\[
\boxed{
\delta\mathcal K
=-2e^{-1}(\delta e_+)e^{-1}.
}
\]

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

This is the explicit first-jet condition on the reconstructed inverse-soldering coordinate that simultaneously gives gauge-even and physical-odd behavior.

---

## 14. Fixed `mathcal K` cannot be the full Janus dynamics

If `mathcal K` were state-independent in a neighborhood of the common point, then

\[
\delta\mathcal K=0
\]

for every physical tangent and the common-point differential would give

\[
\delta e_-=\delta e_+,
\]

not the Janus odd tangent.

Therefore

\[
\boxed{
\texttt{REFUTED: a state-independent inverse-coframe translation }\mathcal K\texttt{ supplies the Janus physical tangent.}
}
\]

This is the coframe/projective version of the earlier fixed-soldering obstruction.

---

## 15. Inverse-coframe midpoint decomposition

Define

\[
\boxed{
\mathfrak m:=\frac12(e_+^{-1}+e_-^{-1}),
\qquad
\mathcal K:=e_+^{-1}-e_-^{-1}.
}
\]

Then exactly

\[
\boxed{
e_+^{-1}=\mathfrak m+\frac12\mathcal K,
\qquad
e_-^{-1}=\mathfrak m-\frac12\mathcal K.}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{
e_+=(\mathfrak m+\mathcal K/2)^{-1},
\qquad
e_-=(\mathfrak m-\mathcal K/2)^{-1}.}
\]

Status: `PROVED_HERE`.

Under sheet exchange,

\[
\boxed{\mathfrak m\mapsto\mathfrak m,
\qquad\mathcal K\mapsto-\mathcal K.}
\]

Status: `PROVED_HERE`.

This gives an exact nonlinear even/odd decomposition in **inverse-frame coordinates**.

---

## 16. Perturbative common/relative expansion

Around a common background with

\[
\mathfrak m=\bar e^{-1}+\delta\mathfrak m,
\qquad
\mathcal K=O(\varepsilon),
\]

if `delta mathfrak m` starts at even order, then

\[
\begin{aligned}
e_+
&=\bar e
-\bar e\left(\delta\mathfrak m+\frac12\mathcal K\right)\bar e
+\bar e\left(\delta\mathfrak m+\frac12\mathcal K\right)
\bar e\left(\delta\mathfrak m+\frac12\mathcal K\right)\bar e+\cdots,\\
e_-
&=\bar e
-\bar e\left(\delta\mathfrak m-\frac12\mathcal K\right)\bar e
+\bar e\left(\delta\mathfrak m-\frac12\mathcal K\right)
\bar e\left(\delta\mathfrak m-\frac12\mathcal K\right)\bar e+\cdots.
\end{aligned}
\]

Status: `PROVED_HERE`.

The linear `mathcal K` term is relative/odd, while the quadratic `mathcal K^2` term is common/even.

Status: `PROVED_HERE`.

A dynamic even correction `delta mathfrak m` can absorb the additional forced common geometry required by the parent constraints; the midpoint must not be frozen as a universal state-independent background.

Status: `CONJECTURE` as the completion mechanism; fixed-midpoint sufficiency remains refuted by the earlier fixed-soldering/constraint tests.

---

## 17. Source split in midpoint/relative inverse-frame coordinates

Let `P_+` and `P_-` be the two coframe source covectors.  Using

\[
\delta e_+
=-e_+\left(\delta\mathfrak m+\frac12\delta\mathcal K\right)e_+,
\]

\[
\delta e_-
=-e_-\left(\delta\mathfrak m-\frac12\delta\mathcal K\right)e_-,
\]

one obtains

\[
\boxed{
P_{\mathfrak m}
=-e_+^TP_+e_+^T-e_-^TP_-e_-^T,
}
\]

and

\[
\boxed{
P_{\mathcal K}
=-\frac12e_+^TP_+e_+^T
+\frac12e_-^TP_-e_-^T.
}
\]

Status: `PROVED_HERE`.

At the common point `e_+=e_-=e`,

\[
\boxed{
P_{\mathfrak m}
=-e^T(P_++P_-)e^T,
}
\]

\[
\boxed{
P_{\mathcal K}
=\frac12e^T(P_--P_+)e^T.
}
\]

Status: `PROVED_HERE`.

Thus the even inverse-midpoint is sourced by the **sum**, while the odd inverse-soldering coordinate is sourced by the **difference**.

This is the exact nonlinear coframe counterpart of the desired linear Janus source grading.

Status:

\[
\boxed{\texttt{PROVED_HERE}.}
\]

---

## 18. Anisotropic normal source in internal-frame form

For minimally coupled matter define the symmetric internal spatial stress matrix `tau_-` by the ordinary coframe variation

\[
\delta h_-=-\sqrt{q_-}\,\operatorname{tr}(\tau_-\,\delta e_- e_-^{-1}).
\]

Status: `KNOWN_THEOREM` / coframe rewriting of the metric stress variation.

For the inverse-coframe normal interpolation,

\[
\delta_v e_- e_-^{-1}=\Lambda-I.
\]

Therefore

\[
\boxed{
h_v
=-\sqrt{q_-}\,\operatorname{tr}[\tau_-(\Lambda-I)].}
\]

Status: `PROVED_HERE`.

The original gravitational normal source after the adapted-clock Legendre reaction is

\[
\boxed{
h-h_v
=\sqrt{q_-}\left(
\rho_-+\operatorname{tr}[\tau_-(\Lambda-I)]
\right).}
\]

Status: `PROVED_HERE`.

For `Lambda=omega I`, this reduces to

\[
\sqrt q[\rho+(\omega-1)S],
\]

recovering the exact isotropic projector result.

Status: `PROVED_HERE` consistency check.

---

## 19. Why a naive metric-only anisotropic reciprocal map fails

Choose a local polar gauge where the relative internal endomorphism is positive diagonal,

\[
\Lambda=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3),
\qquad \lambda_i>0.
\]

For symmetric frame strain `H`, the fixed-`mathcal K` metric tangent contains the Sylvester map

\[
\boxed{
\mathscr L_\Lambda(H)
:=\operatorname{sym}(\Lambda H)
=\frac12(\Lambda H+H\Lambda).
}
\]

Status: `PROVED_HERE` in the polar gauge.

On an off-diagonal component `H_ij`,

\[
\boxed{
(\mathscr L_\Lambda H)_{ij}
=\frac{\lambda_i+\lambda_j}{2}H_{ij}.}
\]

Status: `PROVED_HERE`.

If one naively declares the inverse sheet map on symmetric metric tensors to be the same formula with `Lambda^-1`, the round trip multiplies `H_ij` by

\[
\boxed{
\frac{\lambda_i+\lambda_j}{2}
\frac{\lambda_i^{-1}+\lambda_j^{-1}}{2}
=\frac{(\lambda_i+\lambda_j)^2}{4\lambda_i\lambda_j}.}
\]

For `lambda_i != lambda_j`, this is strictly larger than one.

Therefore

\[
\boxed{
\texttt{REFUTED: the anisotropic coframe projective map descends to a reciprocal metric-only map by simply replacing }\Lambda\texttt{ with }\Lambda^{-1}\texttt{ in the symmetrized stress/strain formula.}
}
\]

The correct inverse on symmetric strains is `mathscr L_Lambda^{-1}`, not `mathscr L_{Lambda^-1}`.

Status: `PROVED_HERE`.

The discrepancy is the compensating internal rotation/polar-gauge change that is lost when the Lorentz/soldering companion is discarded.

Status: `PROVED_HERE` geometrically on the regular polar patch.

---

## 20. Consequence: the first-order Cartan/Holst language is not optional for anisotropy

At the coframe level:

- the map is exactly reciprocal;
- the cotangent map is exactly invertible;
- the diagonal Lorentz Ward identity closes once `delta mathcal K` is included.

Status: `PROVED_HERE`.

At the metric-only anisotropic quotient, the naive projective map loses this information.

Status: `PROVED_HERE`.

Therefore the current route strongly favors a **first-order coframe/soldering implementation** of the projective normal extension rather than a metric-only formula for the anisotropic sector.

Status:

\[
\boxed{\texttt{CONJECTURE}.}
\]

This does not introduce a second Lorentz group: the construction uses one diagonal parent Lorentz action.

Status: `PROVED_HERE`.

---

## 21. DOF condition

The variables

\[
\mathfrak m,\mathcal K
\]

must not be interpreted as two independent gravitational coframes.

Status: project requirement.

The admissible architecture is

\[
\boxed{
\mathfrak m=\mathfrak m[z],
\qquad
\mathcal K=\mathcal K[z]
}
\]

for the same one-parent state `z`.

Status: `CONJECTURE` for existence of a full reconstruction.

Then the two physical coframes

\[
e_\pm[z]=(\mathfrak m[z]\pm\mathcal K[z]/2)^{-1}
\]

add no canonical pair by themselves.

Status: `PROVED_HERE` conditionally on functional reconstruction.

If either `mathfrak m` or `mathcal K` is given independent homogeneous/Cauchy data, the one-graviton program has failed.

Status: `PROVED_HERE` DOF criterion.

---

## 22. Relation to inverse-soldering

For any two nondegenerate coframes define

\[
\boxed{s:=e_+^Te_-.}
\]

Then

\[
\boxed{q_-=s^Tq_+^{-1}s.}
\]

Status: `PROVED_HERE`.

Therefore the inverse-coframe projective construction is compatible with the earlier inverse-soldering identity; it supplies a concrete parameterization of a **dynamic** soldering rather than a fixed one.

Status: `PROVED_HERE`.

This parameterization is our construction, not a published Janus formula.

---

## 23. Revised frontier

The full anisotropic source problem is now split cleanly into two parts.

### Passed kinematics

- exact reciprocal coframe projective map;
- exact reciprocal cotangent map;
- one-parent Lorentz covariance;
- Gauss/Ward cancellation with the soldering companion;
- isotropic dust/radiation/KG reduction;
- explicit gauge-even / physical-odd first jet at the common point.

Status: `PROVED_HERE` in the declared local coframe class.

### Still open dynamics

1. Construct `mathcal K[z]` and the even midpoint `mathfrak m[z]` from one Cartan/Holst phase space without a new pair.
2. Make the spatially pseudodifferential hard-TT reconstruction compatible with this inverse-coframe parameterization.
3. Construct the **base** first-class scalar parent before the canonical source transvection.
4. Check the full 3+1 Lorentz + Diff + scalar constraint algebra, including boundary/zero modes.
5. Prove that the even midpoint carries no independent homogeneous data.
6. Only then test Hamiltonian boundedness/stability.

Status: `OPEN`.

The most useful next falsifier is now the **one-pair reconstruction test**: in a regular Cartan/Holst Darboux patch, can an odd reconstructed `mathcal K[z]` obey the common-point first jet

\[
D\mathcal K[h_{phys}]
=-2e^{-1}h_e e^{-1},
\qquad
D\mathcal K[h_{gauge}]=0\ \text{mod the required Lorentz covariance},
\]

while the even midpoint `mathfrak m[z]` supplies the forced common 2PM geometry and neither introduces a new independent pair?

A failure would be a precise no-go against the newly isolated projective-soldering route.  A PASS would give a concrete first-order variable set in which to attack the unique scalar parent.

---

## Claim-status summary

- `PROVED_HERE`: `mathcal K=e_+^-1-e_-^-1` gives an exact inverse-coframe translation with additive composition law.
- `PROVED_HERE`: sheet exchange is `mathcal K -> -mathcal K` and the coframe map is exactly reciprocal.
- `PROVED_HERE`: the FLRW scalar projective relation is the isotropic reduction of this translation.
- `PROVED_HERE`: the full coframe tangent and cotangent maps are explicit and exactly invertible.
- `PROVED_HERE`: `mathcal K` transforms covariantly under one parent Lorentz group and its chain-rule source restores the Gauss/Ward identity.
- `PROVED_HERE`: at the common point, gauge tangents are even and the Janus physical odd tangent fixes `delta mathcal K=-2e^-1 delta e e^-1`.
- `REFUTED`: a state-independent `mathcal K` supplies the Janus physical tangent.
- `PROVED_HERE`: inverse-coframe midpoint/relative variables give `e_pm^-1=mathfrak m +/- mathcal K/2`; midpoint source is sum, relative source is difference at the common point.
- `PROVED_HERE`: the exact normal source reaction is `sqrt(q_-)[rho+tr(tau_-(Lambda-I))]`.
- `REFUTED`: the anisotropic reciprocal map is captured by the naive metric-only replacement `Lambda -> Lambda^-1` in the symmetrized strain/stress law.
- `CONJECTURE`: a first-order Cartan/Holst implementation with reconstructed `mathfrak m[z],mathcal K[z]` is the minimal anisotropic completion language.
- `OPEN`: one-pair reconstruction, base scalar closure, pseudodifferential hard sector, global/boundary issues, stability.
