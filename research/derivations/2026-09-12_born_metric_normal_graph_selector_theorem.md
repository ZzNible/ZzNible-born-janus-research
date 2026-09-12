# Born-metric normal-graph selector theorem

**Date:** 2026-09-12

## Executive result

The current one-parent construction is coherent at the tested orders but not unique: at quadratic order the common readout jet is determined by the parent constraint geometry only modulo a tangential kernel,

\[
A\,\mathcal B_2=-J_2,\qquad
\mathcal B_2=\mathcal B_{2,N}+k_2,\qquad Ak_2=0.
\]

The project already proved that HDA closure, sheet involution, inverse-soldering and reduced Moller data do not by themselves select `k_2`.  This note identifies a precise additional geometric principle that *would* select it without introducing a new degree of freedom.

Let the reduced gravitational horizontal tangent space carry a nondegenerate pairing `G_B` and let the ambient metric/readout space carry a nondegenerate pairing `G_A`.  Assume the physical readout differential

\[
L:T_p\mathcal P_{grav}^{red}\to T_{\bar g}\mathcal A
\]

is an isometric immersion on the horizontal gravitational block,

\[
G_A(Lu,Lv)=G_B(u,v).
\]

If both sheet readouts have opposite first jets and a common even second jet,

\[
\mathscr E_\sigma(x)=\bar g+\sigma Lx+\frac12\mathcal B_2(x,x)+O(x^3),
\qquad \sigma=\pm1,
\]

and the readouts preserve the chosen pairing through first nonlinear order,

\[
\mathscr E_\sigma^*G_A=G_B+O(|x|^2),
\]

then the common covariant second jet is orthogonal to the tangent image:

\[
\boxed{P_{\operatorname{Ran}L}\mathcal B_2=0.}
\]

If the normal splitting used in the constraint solve is defined by the same pairing, so that

\[
(\ker A)^\perp=\overline{\operatorname{Ran}A^\dagger},
\]

then the constraint equation fixes the entire admissible common second jet:

\[
\boxed{\mathcal B_2
=-A^\dagger(AA^\dagger)^{-1}J_2,\qquad k_2=0.}
\]

Thus the previously merely mathematical minimum-norm/normal-graph representative becomes a *geometrically selected* representative if a Born/Souriau-compatible pairing is independently supplied and the physical readouts are required to be isometric immersions for it.

Status of the implication: `PROVED_HERE`.

Status of the Born--Janus identification of the required pairing/isometry principle: `CONJECTURE`.

This does not derive the selector from published Janus or JSG material.

---

## 1. Covariant second-jet setup

Let `(P,G_B)` be the relevant reduced gravitational horizontal manifold near a regular point `p`, and `(A,G_A)` the ambient configuration/readout manifold near the common metric `gbar`.

Let

\[
\mathscr E_\sigma:P\to A,
\qquad \sigma=\pm1,
\]

satisfy

\[
\mathscr E_+(p)=\mathscr E_-(p)=\bar g,
\]

and

\[
D\mathscr E_+|_p=L,\qquad
D\mathscr E_-|_p=-L.
\]

The opposite first jet is the established physical Janus grading.  The common even quadratic coefficient is the object currently denoted `B_2`.

Use normal coordinates for `G_B` at `p` and for `G_A` at `gbar`.  At the base point the Levi-Civita symbols vanish.  Then

\[
D^2\mathscr E_\sigma|_p=\mathcal B_2
\]

for the common even second jet in this coordinate gauge.

Status: `KNOWN_THEOREM` for normal coordinates plus the declared expansion.

---

## 2. First derivative of the isometry condition

Assume

\[
\mathscr E_\sigma^*G_A=G_B+O(|x|^2).
\]

At the base point this gives

\[
G_A(Lv,Lw)=G_B(v,w).
\]

Differentiate once in the direction `u`.  In the chosen normal coordinates all connection/metric first-derivative terms vanish at the base point, leaving

\[
0
=\sigma\Big(
G_A(\mathcal B_2(u,v),Lw)
+G_A(Lv,\mathcal B_2(u,w))
\Big).
\]

Hence, independently of the sheet sign,

\[
\boxed{
G_A(\mathcal B_2(u,v),Lw)
+G_A(Lv,\mathcal B_2(u,w))=0.
}
\]

Status: `PROVED_HERE`.

---

## 3. Symmetry forces the tangent projection to vanish

Define the trilinear form

\[
T(u,v,w):=G_A(\mathcal B_2(u,v),Lw).
\]

Because `B_2` is a Hessian,

\[
T(u,v,w)=T(v,u,w).
\]

The differentiated isometry condition gives

\[
T(u,v,w)=-T(u,w,v).
\]

Combining the two symmetries,

\[
\begin{aligned}
T(u,v,w)
&=T(v,u,w)\\
&=-T(v,w,u)\\
&=-T(w,v,u)\\
&=T(w,u,v)\\
&=T(u,w,v)\\
&=-T(u,v,w).
\end{aligned}
\]

Therefore

\[
\boxed{T(u,v,w)=0}
\]

for all horizontal `u,v,w`.

Since `G_A` is nondegenerate on the tangent image `Ran L`,

\[
\boxed{P_{\operatorname{Ran}L}\mathcal B_2(u,v)=0.}
\]

Status: `PROVED_HERE`.

This is the ordinary geometric fact that the covariant second derivative of an isometric immersion is its normal second fundamental form, specialized to the Born--Janus opposite-first-jet/common-even-jet structure.

---

## 4. Identification with the normal-graph solution

The one-parent constraint surface gives

\[
A\mathcal B_2=-J_2.
\]

On the regular closed-range patch, using the same pairing to define the adjoint,

\[
\mathcal E=\overline{\operatorname{Ran}A^\dagger}\oplus\ker A.
\]

The general solution is

\[
\mathcal B_2
=-A^\dagger(AA^\dagger)^{-1}J_2+k_2,
\qquad k_2\in\ker A.
\]

If `Ran L` spans the relevant physical tangential gravitational block in `ker A`, the isometric-immersion theorem kills its tangential component.  On that block,

\[
\boxed{k_2=0.}
\]

Thus

\[
\boxed{
\mathcal B_2=\mathcal B_{2,N}
=-A^\dagger(AA^\dagger)^{-1}J_2.
}
\]

Status: `PROVED_HERE` conditional on the matching of the Born pairing with the constraint-adjoint pairing and on nondegeneracy/injectivity on the tested horizontal block.

Pure matter directions on which `L=0`, null directions of the pairing, zero modes and boundary/soft sectors are not selected by this theorem.

---

## 5. Relation to the TT/scalar collision

The previous project results showed that one universal bare coefficient is impossible:

\[
\mu_{TT}=1/2
\]

for the tested DeWitt TT isometry benchmark, while a healthy constrained scalar branch requires

\[
\mu_S>3/2.
\]

The present theorem does **not** reinstate a universal scalar `mu`.  Instead it explains why the correct second jet must be operator-valued:

- on genuine horizontal gravitational directions, the pairing/isometry principle removes arbitrary tangential common acceleration;
- on constrained scalar/mixed directions, the normal second fundamental form is supplied by the elliptic constraint solve and may have a different effective coefficient;
- the mixed TT--scalar normal block remains the already-forced pseudodifferential term.

Therefore the theorem is compatible with the nonempty operator-valued `O_2` intersection and does not require a second graviton.

Status: `PROVED_HERE` as compatibility of the previously established sectoral results with the displayed conditional selector.

---

## 6. Why JSG grading alone cannot select `k_2`

The JSG benchmark fixes the parity of charges, in particular the project-stored grading

\[
P^\mu\ \text{odd},\qquad J^{\mu\nu}\ \text{even}.
\]

But any two quadratic readouts that differ by

\[
\mathcal B_2\mapsto\mathcal B_2+k_2,
\qquad Ak_2=0,
\]

with `k_2` sheet-even and equivariant have the same opposite linear tangent and the same even/odd deck parity.  The project has already proved that the `O_2` HDA block remains closed for this class.

Hence charge grading/parity by itself cannot distinguish them.

\[
\boxed{
\texttt{REFUTED: JSG parity/grading alone uniquely selects the tangential common quadratic readout.}
}
\]

A metric, connection, variational extremality, boundary condition or another independent structure is required.

---

## 7. Born/Souriau route as a precise conjecture

A symplectic manifold equipped with a compatible complex or para-complex structure can define a bilinear form schematically of the type

\[
G_B(u,v)=\Omega(u,\mathcal Jv)
\]

when the relevant compatibility/nondegeneracy conditions hold.

Status: `KNOWN_THEOREM` in the appropriate symplectic/Kahler or para-Kahler setting; no claim that the Janus/JSG sources already provide such a structure on the gravitational reduced phase space.

This gives a precise Born--Janus conjecture:

\[
\boxed{
\texttt{CONJECTURE: the missing nonlinear selector is a compatible Born/Souriau field-space metric for which the two physical readouts are local isometric immersions on the hard gravitational horizontal block.}
}
\]

If true, the tangential modulus is removed geometrically rather than by an arbitrary minimum-norm convention.

If no independently motivated compatible pairing exists, the predictivity gap remains.

---

## 8. Falsifiers

The proposal is refuted on a tested block if any of the following occurs:

1. no nondegenerate compatible pairing exists on that reduced horizontal block;
2. the known physical readout fails the first nonlinear isometry equation;
3. the pairing-selected normal complement disagrees with the constraint-adjoint normal complement in a way that leaves a physical `k_2`;
4. the resulting normal graph fails Kerr/JSG/FLRW or the `O_3` HDA/Dirac tests;
5. enforcing the pairing requires a new propagating gravitational/scalar pair.

The strongest next calculation is therefore no longer to search over arbitrary `k_2`.  It is to construct the candidate compatible field-space pairing from the one-Holst symplectic structure plus the existing JSG/Born/complex data and test the first nonlinear isometry equation on the explicit TT and mixed TT--scalar witnesses.

---

## Status summary

- `PROVED_HERE`: an isometric-immersion condition with a nondegenerate common pairing forces the common covariant second jet to be normal to the physical tangent image.
- `PROVED_HERE`: when this normal splitting is the same one used by the constraint adjoint, the quadratic tangential modulus vanishes and the unique readout jet is the Moore--Penrose/normal-graph solution.
- `PROVED_HERE`: this conditional selector is compatible with an operator-valued second jet and does not require a universal `mu`.
- `REFUTED`: JSG parity/grading alone uniquely selects the quadratic tangential modulus.
- `KNOWN_THEOREM`: compatible symplectic complex/para-complex structures can define a bilinear metric in the standard Kahler/para-Kahler setting.
- `CONJECTURE`: the actual Born--Janus gravitational completion carries such a physically preferred compatible field-space pairing and makes the two readouts isometric immersions on the hard reduced gravitational block.
- `OPEN`: zero/soft/boundary sectors, matter-null directions, global existence of the pairing, `O_3+` compatibility, and QFT.