# FLRW off-shell lapse jet: dust+radiation matching forces a finite-rank singularity in the q-only reciprocal readout

**Date:** 2026-09-03

## Executive result

After the standard perfect-fluid current test ruled out a harmless matter-side origin for

\[
Z_w=\Omega^{3w-1},\qquad \Omega=b/a,
\]

we move the missing EOS dependence back into the gravitational chain rule.

A general **configuration/lapse-only** off-shell FLRW readout can indeed be tuned to reproduce both the published Janus dust and radiation source scalings at first derivative level. However, if its physical slice is kept equal to the reciprocal global map

\[
 b=A_*^2/a,\qquad L:=|N_-|=\Omega N_+,
\]

then the required first jet has Jacobian determinant

\[
\boxed{\det DF\big|_{N_+=1}=\Omega(1-2\Omega)}.
\]

It therefore loses rank at

\[
\boxed{\Omega=\frac12\quad\Longleftrightarrow\quad a=\sqrt2\,A_*}.
\]

An involution/diffeomorphic readout cannot have singular derivative. Thus the whole class

\[
\boxed{\text{reciprocal physical slice + q/lapse-only off-shell repair + exact dust+radiation matching}}
\]

is `REFUTED` globally across that point.

At the self-dual point `a=A_*`, however, the first jet is nonsingular and squares to the identity. The obstruction is finite-amplitude/global, not infinitesimal.

Allowing dependence on the already-existing global canonical momentum can enlarge the Jacobian and potentially remove the rank loss without adding a new DOF. That escape remains `CONJECTURE` and is the next test.

---

## 1. Setup

Work in FLRW minisuperspace with parent variables

\[
(N,a).
\]

Let the minus physical readout be an off-shell smooth map

\[
F:(N,a)\mapsto(L,B),
\]

where

\[
L:=|N_-|>0,
\qquad B:=b>0.
\]

On the physical gauge slice

\[
N=1,
\]

retain the reciprocal zero-mode geometry

\[
\boxed{B(1,a)=\frac{A_*^2}{a}},
\]

\[
\boxed{L(1,a)=\Omega:=\frac{B}{a}=\frac{A_*^2}{a^2}}.
\]

Status of this physical reciprocal branch: `CONJECTURE` as completion; its algebraic properties are prior `PROVED_HERE`.

We deliberately leave the **off-shell transverse lapse derivatives**

\[
L_N,\qquad B_N
\]

free. These are invisible if one only writes the gauge-fixed metric, but they enter the parent lapse variation and therefore the gravitational source chain rule.

This is exactly the freedom to test before introducing momentum/history dependence.

---

## 2. Minus barotropic matter Hamiltonian

For a conserved standard barotrope with constant `w`, write the gauge-independent own-sheet homogeneous Hamiltonian contribution

\[
\boxed{H_w^-=L E_w B^{-3w}},
\]

where `E_w>0` is the conserved comoving matter constant.

Status: `PROVED_HERE` for the homogeneous constant-w fluid under the standard perfect-fluid conservation law.

The parent scalar/lapse source produced by the minus matter is controlled by

\[
\frac{\partial H_w^-}{\partial N}
=E_w B^{-3w}\left(L_N-3wL\frac{B_N}{B}\right).
\]

Define dimensionless transverse slopes on the physical slice

\[
\boxed{\alpha:=\frac{N L_N}{L}},
\qquad
\boxed{\beta:=\frac{N B_N}{B}}.
\]

At `N=1`,

\[
\frac{\partial H_w^-}{\partial N}
=L E_wB^{-3w}(\alpha-3w\beta).
\]

Status: `PROVED_HERE`.

---

## 3. Matching condition to the Janus FLRW source

On the reciprocal physical slice,

\[
L=\Omega,\qquad B=b.
\]

The metric-only beta4 factor gives

\[
L B^{-3w}=\Omega b^{-3w}.
\]

The published/common-marker Janus scaling to be reproduced is proportional to

\[
a^{-3w}.
\]

Their ratio is

\[
\frac{a^{-3w}}{\Omega b^{-3w}}
=\Omega^{3w-1}
=:Z_w.
\]

Thus exact matching requires

\[
\boxed{\alpha-3w\beta=\Omega^{3w-1}}.
\]

Status: `PROVED_HERE`.

This equation is the gravitational-chain-rule version of the factor `Z_w`; no change of the matter action is required.

---

## 4. Dust and radiation uniquely fix the transverse first jet

### Dust

For

\[
w=0,
\]

the matching condition gives

\[
\boxed{\alpha=\Omega^{-1}}.
\]

### Radiation

For

\[
w=\frac13,
\]

we obtain

\[
\boxed{\alpha-\beta=1}.
\]

Therefore

\[
\boxed{\beta=\Omega^{-1}-1}.
\]

Status: `PROVED_HERE`.

So at first-jet level, contrary to the metric-only beta4 candidate, there **is** an EOS-independent gravitational off-shell readout that can reproduce both dust and radiation: the same pair `(alpha,beta)` works because the EOS dependence comes from the stress/Hamiltonian itself through the coefficient `3w`.

This is an important correction:

> `beta0=4` failed only when the gauge-fixed lapse ratio was incorrectly treated as the complete off-shell chain-rule information.

Status: `PROVED_HERE`.

---

## 5. Explicit first derivatives on the physical slice

Since `N=1` and `L=Omega`,

\[
L_N=\alpha L
=\Omega^{-1}\Omega
=1.
\]

Thus

\[
\boxed{L_N=1}.
\]

Also

\[
B_N=\beta B
=(\Omega^{-1}-1)b
=a-b.
\]

Hence

\[
\boxed{B_N=a-b}.
\]

The tangential derivatives along the physical slice are fixed by

\[
B=A_*^2/a,
\qquad L=A_*^2/a^2,
\]

so

\[
\boxed{B_a=-\frac ba=-\Omega},
\]

\[
\boxed{L_a=-\frac{2\Omega}{a}}.
\]

Status: `PROVED_HERE`.

Therefore the full `(N,a)` first jet on the physical slice is

\[
\boxed{
DF=
\begin{pmatrix}
1 & -2\Omega/a\\[1mm]
a-b & -\Omega
\end{pmatrix}.
}
\]

---

## 6. Rank determinant

The determinant is

\[
\det DF
=-\Omega
+\frac{2\Omega}{a}(a-b).
\]

Since

\[
\frac ba=\Omega,
\]

this becomes

\[
\boxed{
\det DF
=\Omega(1-2\Omega).
}
\]

Status: `PROVED_HERE`.

Thus

\[
\boxed{\det DF=0\iff\Omega=\frac12}.
\]

Using

\[
\Omega=\frac{A_*^2}{a^2},
\]

we find

\[
\boxed{a=\sqrt2\,A_*}.
\]

Status: `PROVED_HERE`.

---

## 7. Why this is a genuine obstruction for an involutive readout

If `F` is a smooth involution,

\[
F\circ F=I,
\]

then differentiating gives

\[
\boxed{DF_{F(x)}\,DF_x=I}.
\]

Therefore `DF_x` is invertible everywhere in the domain of the involution.

Status: `KNOWN_THEOREM` / elementary differential calculus.

But the dust+radiation-matched q/lapse-only first jet has

\[
\det DF=0
\]

at `Omega=1/2`.

Hence no smooth involutive q/lapse-only extension having the specified reciprocal physical slice can satisfy the required dust+radiation matching across a domain containing that point.

Status:

\[
\boxed{\texttt{PROVED_HERE}}.
\]

Equivalently, the claim

> a globally regular q/lapse-only off-shell completion of the reciprocal FLRW readout can reproduce simultaneously the published Janus dust and radiation chain-rule factors

is

\[
\boxed{\texttt{REFUTED}}
\]

for any connected physical domain crossing `a=sqrt(2)A_*`.

---

## 8. The obstruction is not infinitesimal at the self-dual point

At

\[
a=A_*,\qquad b=A_*,\qquad \Omega=1,
\]

the first jet becomes

\[
\boxed{
DF_*=
\begin{pmatrix}
1&-2/A_*\\
0&-1
\end{pmatrix}.
}
\]

Its determinant is

\[
\det DF_*=-1,
\]

and directly

\[
\boxed{DF_*^2=I}.
\]

Status: `PROVED_HERE`.

So the candidate passes the **linearized involution test at the fixed point**. The failure appears only at finite displacement when `Omega` reaches `1/2`.

This is a useful distinction:

\[
\boxed{\text{local first-order PASS}\quad/\quad\text{finite-amplitude global FAIL}.}
\]

---

## 9. Log-coordinate independent check

Define

\[
u:=\ln N,
\qquad v:=\ln(a/A_*).
\]

On the physical slice `u=0`,

\[
u' := \ln L=-2v,
\qquad
v':=\ln(B/A_*)=-v.
\]

The required transverse derivatives are

\[
\frac{\partial u'}{\partial u}=\alpha=e^{2v},
\]

\[
\frac{\partial v'}{\partial u}=\beta=e^{2v}-1.
\]

Thus

\[
\boxed{
D F_{log}|_{u=0}
=
\begin{pmatrix}
e^{2v}&-2\\
e^{2v}-1&-1
\end{pmatrix}.
}
\]

Its determinant is

\[
\boxed{e^{2v}-2}.
\]

It vanishes at

\[
e^{2v}=2
\iff
v=\frac12\ln2
\iff
a=\sqrt2 A_*.
\]

Status: `PROVED_HERE`.

This independently verifies the rank-loss location and shows it is not an artifact of dimensional coordinates.

---

## 10. Relation to previous same-slice no-go results

This rank singularity is structurally consistent with the earlier project result that configuration-only / lapse-midpoint classes fail once full matter and Hamiltonian integrability are imposed.

However this note is logically independent and much simpler:

- it uses only homogeneous FLRW;
- it does not require the full HDA;
- it does not require 2PM TT analysis;
- it follows directly from exact dust+radiation source matching plus reciprocal physical geometry.

Status: `PROVED_HERE` as an independent homogeneous falsifier.

It therefore gives a clean reason not to reopen the q-only global branch.

---

## 11. Minimal escape: use the already-existing global canonical momentum

The determinant calculation only concerns the 2D map

\[
(N,a)\to(L,B).
\]

A full canonical readout may instead depend on the existing homogeneous momentum

\[
p_a,
\]

or an equivalent York/global-volume momentum:

\[
\boxed{F:(N,a,p_a)\mapsto(L,B,P_-)}.
\]

Then a vanishing `(N,a)` minor does **not** imply the full Jacobian is singular; mixing with `p_a` can restore full rank.

Status: `PROVED_HERE` as linear algebra possibility.

No new canonical pair is needed because `p_a` already belongs to the one parent gravitational phase space.

Status: `PROVED_HERE` for DOF counting.

Whether a smooth involutive/anti-symplectic momentum-dependent extension satisfying:

1. reciprocal physical slice;
2. dust+radiation chain-rule matching;
3. correct kinetic/canonical sign;
4. one parent scalar constraint;

actually exists is

\[
\boxed{\texttt{CONJECTURE}}.
\]

---

## 12. Next exact problem

Work in the extended homogeneous phase space with canonical pair

\[
(q,p)=(\ln(a/A_*),p_q)
\]

and lapse `N` as multiplier.

Construct the most general local first jet of an anti-symplectic involution/readout around the reciprocal branch, allowing

\[
L=L(N,q,p),\qquad
q_-=Q(N,q,p),\qquad
p_-=P(N,q,p).
\]

Impose successively:

1. physical reciprocal branch `q_-=-q` and `L=e^{-2q}N` on the chosen gauge/constraint surface;
2. dust and radiation lapse-source matching;
3. anti-symplecticity on `(q,p)`;
4. involution;
5. preservation/intertwining of the homogeneous parent constraint.

The target is to see whether momentum mixing removes the finite-rank singularity or merely moves it into a Dirac/Legendre degeneracy.

This is now the sharp P0 global scalar test.
