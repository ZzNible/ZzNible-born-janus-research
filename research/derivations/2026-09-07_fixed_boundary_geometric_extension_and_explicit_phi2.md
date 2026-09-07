# Fixed-boundary geometric extension and explicit second FP coefficient

**Date:** 2026-09-07

## Purpose

The current P0 problem was formulated as a relative second-order deformation question

\[
\delta_0 C_2=-\frac12[C_1,C_1]_{def},
\]

with `C_2` restricted to the geometric Born--Janus class.  This note sharpens that formulation in two ways.

First, the local Abelianized model is stronger than previously stated: **unrestricted formal first-class closure can extend arbitrary prescribed physical-slice coefficients order by order.**  The standard Poincare homotopy repair vanishes on the gauge slice, so it should not be compared directly to the physical geometric `C_2` coefficient.

Second, the exact full-FP descriptor map already derived on the normalized slice can be expanded explicitly through second order.  This gives a concrete `phi_2`, and for canonical Klein--Gordon matter the full metric Taylor coefficient at second order can also be written explicitly.  Hence a large part of `C_2^{geom}` is now fixed rather than schematic.

The remaining nontrivial P0 is a **fixed-boundary geometric extension problem** for the parent scalar density, with a stricter definition of the allowed geometric class.

---

## 1. Local Abelianized normal form

On a regular finite-dimensional first-class patch, use local canonical coordinates

\[
(T^A,P_A;Q^a,P_a)
\]

such that the reference constraints are

\[
\boxed{C_A^{(0)}=P_A.}
\]

Status: `KNOWN_THEOREM` under the usual local regularity hypotheses.

Consider deformed constraints

\[
\boxed{C_A=P_A+h_A(T,Q,P;\epsilon),}
\]

with no dependence of `h_A` on the gauge momenta `P_A`, and

\[
h_A=\sum_{n\ge1}\epsilon^n h_A^{(n)}.
\]

Strong Abelian closure is the Hamiltonian-connection flatness equation

\[
\boxed{
\partial_Ah_B-\partial_Bh_A
=\{h_A,h_B\}_{phys}.
}
\]

Status: `PROVED_HERE` by direct canonical calculation; this reproduces the preceding local-Abelianization note.

---

## 2. Stronger theorem: arbitrary slice jets admit unrestricted formal extensions

Assume the flatness equation has been solved through order `n-1`.  At order `n`, the unknown coefficient satisfies

\[
\boxed{d_T h^{(n)}=S^{(n)},}
\]

where `S^(n)` is built only from lower-order coefficients.

The Hamiltonian Jacobi identity gives the order-`n` Bianchi condition

\[
\boxed{d_T S^{(n)}=0.}
\]

Status: `PROVED_HERE` formally in this Abelianized model.

Let an **arbitrary** physical-slice coefficient be prescribed:

\[
\boxed{
\bar h_A^{(n)}(Q,P)
:=h_A^{(n)}(T=0,Q,P).
}
\]

On a star-shaped gauge-coordinate patch define the radial homotopy

\[
\boxed{
(KS)_A(T)
=\int_0^1 ds\,s\,T^B S_{BA}(sT).
}
\]

By the Poincare homotopy formula,

\[
 d_T(KS^{(n)})=S^{(n)}.
\]

Status: `KNOWN_THEOREM`.

Therefore

\[
\boxed{
 h_A^{(n)}(T,Q,P)
 =\bar h_A^{(n)}(Q,P)+(KS^{(n)})_A(T,Q,P)
}
\]

solves the order-`n` equation and obeys the prescribed boundary value because

\[
\boxed{(KS^{(n)})_A|_{T=0}=0.}
\]

Status: `PROVED_HERE`.

Hence, recursively,

\[
\boxed{
\text{unrestricted local formal first-class closure is surjective onto arbitrary prescribed slice jets.}
}
\]

Status: `PROVED_HERE` in the finite-dimensional regular Abelianized power-series model.

The corresponding statement for the full nonzero-mode ADM/HDA field theory requires functional-analytic control of elliptic inverses, zero modes, boundary conditions and local Abelianization.  Its direct field-theory extrapolation remains `CONJECTURE`.

---

## 3. Consequence for the old `C_2^{hom}` versus `C_2^{geom}` comparison

At second order, for a `T`-independent first coefficient,

\[
S_{AB}^{(2)}=\{h_A^{(1)},h_B^{(1)}\}_{phys},
\]

and the standard unrestricted repair is

\[
\boxed{
 h_A^{(2),hom}
 =\frac12T^B S_{BA}^{(2)}.
}
\]

Therefore

\[
\boxed{h_A^{(2),hom}|_{T=0}=0.}
\]

Status: `PROVED_HERE`.

A nonzero physical second metric/readout coefficient on the gauge slice is thus **not supposed to equal** this homotopy term.  The homotopy term is an off-slice gauge-connection extension of whatever slice coefficient was prescribed.

Accordingly:

\[
\boxed{
\texttt{REFUTED: direct equality of the unrestricted homotopy repair with the physical geometric }C_2\texttt{ slice coefficient is a meaningful selector.}
}
\]

This does not refute the relative-cohomology idea itself.  It corrects its operational formulation.

---

## 4. Correct second-order problem: fixed-boundary geometric extension

Let

\[
r:\mathcal C\to\mathcal C|_{\mathcal S}
\]

be restriction to the normalized FP gauge slice `T=0`.

The physical geometry fixes a slice coefficient

\[
\boxed{c_{2,S}^{geom}}
\]

through the second metric/readout jet, own-sheet matter Taylor coefficient and the chosen physical reduced dynamics.

The genuine question is whether there exists an allowed geometric extension

\[
\boxed{C_2\in\mathcal C_{geom}}
\]

such that simultaneously

\[
\boxed{
r(C_2)=c_{2,S}^{geom},
\qquad
\delta_0C_2=S_2,
\qquad
S_2=-\frac12[C_1,C_1]_{def}.
}
\]

Status: `PROVED_HERE` as the correct fixed-boundary formulation of the restricted extension problem.

The unrestricted Abelianized theorem shows that the analogous problem in `C_unres` always has a formal local solution.  Predictivity therefore comes entirely from the restriction `C_2 in C_geom`.

---

## 5. The geometric class must be made operationally strict

The previous notation

\[
C_{2,G/FP}^{geom}
\]

was intentionally schematic.  If it is allowed to contain arbitrary scalar-density counterterms polynomial in FP clocks, then the unrestricted homotopy repair can simply be renamed `geometric`, and the relative test becomes empty.

Therefore define the stricter second-order class `C_geom^strict` by the following rules:

1. one existing parent gravitational canonical pair only;
2. the parent pure-gravity scalar is the selected ADM/Holst scalar through the tested order, modulo Gauss/Diff constraints and admissible canonical field redefinitions;
3. plus matter remains standard minimally coupled own-sheet matter;
4. minus matter is **exactly** the pullback
   \[
   \widehat C_-^m[\Phi_\epsilon(u);q_-^{(\epsilon)}]
   \]
   of standard own-sheet matter;
5. `f_1` is the already fixed gauge-even/physical-odd reflection jet;
6. `f_2` is fixed by the second fundamental form / coupled constraint manifold and is not an arbitrary counterterm;
7. off-slice dependence is generated only by the normalized FP coordinates `Y=M^{-1}\chi`, the equivariant extension and the geometric descriptor map `Phi`;
8. no additional independent clock polynomial or direct cross-matter scalar density may be inserted unless it is derived from 1--7;
9. no additional canonical pair.

Status: definition / proposed sharpened completion class.

A compact-support residual outside this class would have a clear interpretation: the minimal one-parent architecture with undeformed parent ADM/Holst gravity fails at second order, and the **minimal hypothesis to relax** would then be explicit rather than hidden in `C_{2,G/FP}^{geom}`.

---

## 6. Second-order expansion of the induced inverse metric and structure-function defect

Use the coefficient convention

\[
q_-^{(\epsilon)}
=q+\epsilon f_1+\epsilon^2f_2+O(\epsilon^3),
\]

\[
\lambda_\epsilon
=1+\epsilon\ell_1+\epsilon^2\ell_2+O(\epsilon^3),
\]

with **no factorials hidden** in `f_2,ell_2`.

Then

\[
\boxed{
(q_-^{(\epsilon)})^{-1}
=q^{-1}
-\epsilon q^{-1}f_1q^{-1}
+\epsilon^2
\left(
q^{-1}f_1q^{-1}f_1q^{-1}
-q^{-1}f_2q^{-1}
\right)
+O(\epsilon^3).
}
\]

Status: `PROVED_HERE` by matrix expansion.

Define

\[
\mathcal D_\epsilon^{ij}
:=\lambda_\epsilon^2(q_-^{(\epsilon)})^{ij}-q^{ij}
=\epsilon d_1^{ij}+\epsilon^2d_2^{ij}+O(\epsilon^3).
\]

The first coefficient is the known result

\[
\boxed{
d_1
=2\ell_1q^{-1}-q^{-1}f_1q^{-1}.
}
\]

The second coefficient is

\[
\boxed{
\begin{aligned}
d_2={}&(\ell_1^2+2\ell_2)q^{-1}
-2\ell_1q^{-1}f_1q^{-1}\\
&+q^{-1}f_1q^{-1}f_1q^{-1}
-q^{-1}f_2q^{-1}.
\end{aligned}
}
\]

Status: `PROVED_HERE`.

---

## 7. Expansion of the normalized FP coordinate

Take a fixed family of gauge conditions `chi` and

\[
\mathcal M_\epsilon
=\mathcal M_0+\epsilon\mathcal M_1+\epsilon^2\mathcal M_2+O(\epsilon^3).
\]

The exact normalized FP coordinate is

\[
\boxed{Y_\epsilon=\mathcal M_\epsilon^{-1}\chi.}
\]

Write

\[
Y_\epsilon=Y_0+\epsilon Y_1+\epsilon^2Y_2+O(\epsilon^3).
\]

Then

\[
\boxed{Y_0=\mathcal M_0^{-1}\chi,}
\]

\[
\boxed{Y_1=-\mathcal M_0^{-1}\mathcal M_1Y_0,}
\]

and

\[
\boxed{
Y_2=
\left(
\mathcal M_0^{-1}\mathcal M_1\mathcal M_0^{-1}\mathcal M_1
-\mathcal M_0^{-1}\mathcal M_2
\right)Y_0.
}
\]

Status: `PROVED_HERE` by inverse-operator Taylor expansion on a regular FP patch.

Let

\[
T_r:=(Y_r)^0
\]

be the normal component.  Because `chi=0` on the gauge slice,

\[
\boxed{Y_r|_{\mathcal S}=0\quad\text{for all displayed }r.}
\]

Status: `PROVED_HERE`.

Note an important simplification: the second descriptor coefficient below requires `T_1`, but not `T_2`.  Therefore the first correction `M_1`, determined by the known first deformation, is sufficient for the FP-clock part of `phi_2`.

---

## 8. Explicit second descriptor coefficient `phi_2`

The exact pure-normal descriptor map established previously is

\[
\boxed{
\Phi_\epsilon(N,0)
=
\left(
\lambda_\epsilon N
+T_\epsilon\mathcal L_{\lambda,\epsilon}[N],
\;N\mathcal D_\epsilon^{ij}\partial_jT_\epsilon
\right),
}
\]

with

\[
\mathcal L_{\lambda,\epsilon}[N]
:=X_N^{(\epsilon)}\lambda_\epsilon\big|_{\mathcal S}.
\]

Expand

\[
X_N^{(\epsilon)}=X_N^{(0)}+\epsilon X_N^{(1)}+O(\epsilon^2)
\]

and

\[
\mathcal L_{\lambda,\epsilon}[N]
=\epsilon L_1[N]+\epsilon^2L_2[N]+O(\epsilon^3).
\]

Since `lambda_0=1` is constant,

\[
\boxed{L_1[N]=X_N^{(0)}\ell_1,}
\]

\[
\boxed{L_2[N]=X_N^{(0)}\ell_2+X_N^{(1)}\ell_1.}
\]

Status: `PROVED_HERE`.

Writing

\[
\Phi_\epsilon(u)
=u+\epsilon\phi_1[u]+\epsilon^2\phi_2[u]+O(\epsilon^3),
\]

one recovers

\[
\boxed{
\phi_1(N,0)
=
\left(
\ell_1N+T_0L_1[N],
\;Nd_1^{ij}\partial_jT_0
\right).
}
\]

The new second coefficient is

\[
\boxed{
\phi_2(N,0)
=
\left(
\ell_2N+T_0L_2[N]+T_1L_1[N],
\;N\bigl(d_2^{ij}\partial_jT_0+d_1^{ij}\partial_jT_1\bigr)
\right).
}
\]

Status: `PROVED_HERE` by Taylor expansion of the exact FP lapse+shift map.

This resolves the **existence/form** part of OQ-025 in the pure-normal descriptor sector.  Computing `M_1`, `ell_2` and `f_2` for a fully source-dressed benchmark remains necessary for a numerical/closed-form specialization.

---

## 9. Hard-TT specialization

On the flat hard-TT benchmark,

\[
\ell_1=0,
\qquad
f_1=-2h,
\qquad
\operatorname{tr}h=0.
\]

Then

\[
\boxed{d_1^{ij}=2h^{ij},}
\]

and

\[
\boxed{
d_2^{ij}
=2\ell_2\delta^{ij}
+4h^i{}_kh^{kj}
-f_2^{ij}.
}
\]

Moreover

\[
L_1=0,
\qquad
L_2[N]=X_N^{(0)}\ell_2,
\]

so

\[
\boxed{
\phi_2(N,0)
=
\left(
\ell_2N+T_0X_N^{(0)}\ell_2,
\;N\left[d_2^{ij}\partial_jT_0+2h^{ij}\partial_jT_1\right]
\right).
}
\]

Status: `PROVED_HERE` on this benchmark.

At the same flat linear level,

\[
T_0=-\frac12\Delta^{-1}p
\]

in the previously fixed York/FP convention.

---

## 10. Explicit second metric Taylor coefficient for canonical KG matter

For one canonical scalar sector on flat space,

\[
H_m[N;q]
=\int d^3x\,N\left[
\frac{\pi^2}{2\sqrt q}
+\frac{\sqrt q}{2}q^{ij}\partial_i\phi\partial_j\phi
+\sqrt q\,V(\phi)
\right].
\]

Status: `KNOWN_THEOREM`.

Set in the hard-TT specialization

\[
q_\epsilon
=\delta-2\epsilon h+\epsilon^2f_2+O(\epsilon^3),
\qquad \operatorname{tr}h=0,
\]

and define

\[
f_2:=\delta^{ij}(f_2)_{ij},
\qquad
h^2:=h_{ij}h^{ij},
\qquad
(h^2)^{ij}:=h^i{}_kh^{kj}.
\]

The coefficient of `epsilon^2` in the **metric part** of `H_m` is

\[
\boxed{
\begin{aligned}
H_{2,m}^{metric}[N]
=\int d^3x\,N\Bigg\{&
\frac{\pi^2}{2}\left(-\frac12f_2+h^2\right)\\
&+\frac12\left[
\left(\frac12f_2-h^2\right)\delta^{ij}
+4(h^2)^{ij}
-f_2^{ij}
\right]\partial_i\phi\partial_j\phi\\
&+\left(\frac12f_2-h^2\right)V(\phi)
\Bigg\}.
\end{aligned}
}
\]

Status: `PROVED_HERE` by direct determinant/inverse-metric expansion.

This is exactly the hard-TT specialization of

\[
\frac12\langle D_q^2H_m[N][f_1,f_1]\rangle
+\langle D_qH_m[N],f_2\rangle.
\]

For canonical scalar matter the spatial momentum generator is metric-independent,

\[
D_m[v]=\int d^3x\,v^i\pi\partial_i\phi
\]

(up to the fixed sign convention).  Therefore the hard-TT cross term

\[
\langle D_q\widehat C_-^m[\phi_1],f_1\rangle
\]

vanishes in this specialization because `phi_1` is a pure shift.

Status: `PROVED_HERE`.

Thus the oriented minus-sector second coefficient can be written explicitly as

\[
\boxed{
C_{2,-}^{KG}[N]
=
H_{2,m}^{metric}[N]
+H_{0,m}[\ell_2N+T_0X_N^{(0)}\ell_2]
+D_{0,m}\!\left[
N\left(d_2^{ij}\partial_jT_0+2h^{ij}\partial_jT_1\right)
\right]
}
\]

with the already selected overall orientation convention understood.

Status: `PROVED_HERE` in the hard-TT/flat canonical-KG benchmark, conditional on the geometric coefficients `f_2,ell_2,M_1` supplied by the full coupled construction.

No new matter interaction and no new gravitational canonical pair have been introduced.

---

## 11. Descriptor-sector second-order obstruction is already geometrically exact

The exact normalized-slice descriptor calculation previously proved, for arbitrary smooth `lambda` and `q_pm`,

\[
[\Phi(N,0),\Phi(M,0)]_{-,field}
=\Phi\left(0,q_+^{ij}w_j\right)
\]

with

\[
w_j=N\partial_jM-M\partial_jN.
\]

Status: previous `PROVED_HERE`.

Taylor expanding this **exact** identity shows that every perturbative descriptor coefficient, including the second-order source built from `phi_1`, is canceled by the geometrically generated `phi_2` above.

Hence

\[
\boxed{
[S_2^{descriptor}]_{geom}=0
}
\]

for the pure-normal normalized-slice descriptor sector, conditional on the existence of the smooth regular FP family.

Status: `PROVED_HERE`.

This means the second-order falsifier should not be sought in the pure descriptor algebra; it must involve the parent scalar Hamiltonian density / symplectic lift beyond the exact kinematic pull-over.

---

## 12. Reduced matter sector is also already exact

The previous matter-HDA theorem established that for configuration-only physical readouts and two independent own-sheet minimally coupled matter sectors,

\[
[\{H_1,H_1\}]_H=0
\]

modulo spatial Diff, with the required second coefficient supplied by the ordinary Taylor expansion of the own-sheet matter Hamiltonian.

Status: previous `PROVED_HERE`.

Section 10 now gives that second coefficient explicitly for the hard-TT canonical-KG benchmark.

Therefore both of the following pieces of the second-order problem are already controlled:

\[
\boxed{
S_2^{intrinsic\ matter}\in\delta_0(C_{geom}^{strict}),
\qquad
S_2^{descriptor}\in\delta_0(C_{geom}^{strict}).
}
\]

Status: `PROVED_HERE` in their declared classes.

---

## 13. The narrowed P0 residual

Define `C_2^{strict}` by the rules of Section 5, using the explicit matter/descriptor terms above and the geometrically fixed `f_2`.

The remaining second-order object is

\[
\boxed{
\mathcal R_2^{strict}[N,M]
:=P_H\Big(
\{C_1[N],C_1[M]\}
+\{C_0[N],C_2^{strict}[M]\}
+\{C_2^{strict}[N],C_0[M]\}
-\Delta D_2[N,M]
\Big),
}
\]

where `Delta D_2` denotes the second-order spatial/structure-function representative already fixed by the readout/descriptor expansion.

The intrinsic matter and pure descriptor contributions to this residual vanish by Sections 11--12.  Thus any nonzero compact-support remainder must come from the **gravity--FP / off-slice parent scalar sector** rather than from the exact own-sheet matter algebra or from the kinematic descriptor pull-over.

Status: `PROVED_HERE` as a decomposition statement relative to `C_geom^strict`; actual value of `R_2^strict` is `OPEN`.

This is a substantially smaller target than the earlier raw `-[C_1,C_1]/2` calculation.

---

## 14. Minimal falsification / minimal repair logic

If one finds source-rich compact-support data with

\[
\boxed{\mathcal R_2^{strict}\neq0,}
\]

and the remainder cannot be written as Gauss/Diff, an admissible canonical field redefinition, or an FP-equivariant extension term generated by Sections 5--8, then

\[
\boxed{
\texttt{REFUTED: the strict one-parent completion with undeformed parent ADM/Holst gravity through second order.}
}
\]

The minimal hypothesis to relax would then be explicit: allow a specific deformation of the parent gravitational scalar density built from the **existing** canonical pair, and test whether that deformation preserves constraint rank, two gravitational DOF and stability.

Status: conditional falsification criterion / `CONJECTURE` until the residual is computed.

If instead

\[
\mathcal R_2^{strict}=0,
\]

then we obtain the first genuine second-order parent-scalar PASS of the project and should proceed immediately to constraint-rank/DOF and Hamiltonian boundedness checks before any QFT claim.

---

## Claim-status summary

- `PROVED_HERE`: unrestricted formal flat-connection closure in the regular finite-dimensional Abelianized model extends arbitrary prescribed slice jets order by order.
- `PROVED_HERE`: the standard homotopy repair vanishes on the normalized gauge slice.
- `REFUTED`: direct equality of `C_2^{hom}` with a nonzero physical geometric slice coefficient is a meaningful selector.
- `PROVED_HERE`: the second inverse-metric/structure-function coefficient `d_2` displayed above.
- `PROVED_HERE`: the normalized FP inverse expansion `Y_0,Y_1,Y_2` displayed above.
- `PROVED_HERE`: the pure-normal second descriptor coefficient `phi_2` displayed above.
- `PROVED_HERE`: the hard-TT canonical-KG second metric Taylor coefficient displayed above.
- `PROVED_HERE`: the pure-normal descriptor contribution to the second-order relative obstruction is geometrically exact on the normalized slice, conditional on a smooth regular FP family.
- `PROVED_HERE`: together with the previous matter-HDA theorem, the remaining second-order target is restricted to the gravity--FP/off-slice parent-scalar residual `R_2^strict` in the declared strict class.
- `CONJECTURE`: the arbitrary-slice-extension theorem extends without further obstruction to the full ADM/HDA field-theory patch.
- `OPEN`: compute `R_2^strict` on a source-rich nonparallel TT--scalar benchmark.
