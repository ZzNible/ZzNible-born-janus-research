# Matter-dressed York FP operator, stress polarization, and forced `T2` momentum term

**Date:** 2026-09-07

## Purpose

The previous non-time-symmetric hard-TT benchmark showed that a meaningful horizontal second-order test must include the **full FP second jet**.  This note computes a concrete part of that jet for canonical Klein-Gordon matter in the same ADM normalization used in the project.

The main results are:

1. the maximal/York FP operator can be written explicitly on the constraint surface;
2. it depends on the matter combination `rho+S`, not only on the Hamiltonian/momentum source data `(rho,j)`;
3. a clean stress-polarized KG pair with the same `(rho,j)` but different `S` gives different normal FP operators on the same gravitational initial data;
4. the hard-TT first variation `M1` keeps the same numerator as in vacuum, while matter dresses the Green operator `M0^{-1}`;
5. the second FP operator contains a forced `2 N K_TT^2` term, hence the second clock coefficient contains a forced quadratic TT-momentum contribution.  This is precisely of the type that cannot be omitted in the non-time-symmetric `-3/340` benchmark.

No parent-scalar closure is claimed here.

---

## 1. Canonical normalization

Use the ADM scalar constraint

\[
C[N]=\int d^3x\,N\left[
\frac1{\sqrt q}\left(\pi^{ij}\pi_{ij}-\frac12p^2\right)
-\sqrt q\,R
+\mathcal H_{KG}
\right],
\]

with

\[
p=q_{ij}\pi^{ij},
\]

and one canonical KG sector

\[
\mathcal H_{KG}
=\frac{\pi_\phi^2}{2\sqrt q}
+\sqrt q\left(\frac12q^{ij}\partial_i\phi\partial_j\phi+V(\phi)\right).
\]

This is the normalization for which, in vacuum at `p=0` and around the flat time-symmetric point,

\[
X_Np=-2\Delta N+\frac12NR+\cdots,
\]

as used in the previous York-FP note.

Status: `KNOWN_THEOREM` for standard ADM+KG canonical evolution, with the stated normalization.

Define the KG normal momentum

\[
\Pi_\phi:=\frac{\pi_\phi}{\sqrt q},
\]

energy density

\[
\rho
=\frac12\Pi_\phi^2
+\frac12|\nabla\phi|^2
+V,
\]

and spatial stress trace

\[
S:=q^{ij}S_{ij}
=\frac32\Pi_\phi^2
-\frac12|\nabla\phi|^2
-3V.
\]

Therefore

\[
\boxed{\rho+S=2(\Pi_\phi^2-V).}
\]

Status: `PROVED_HERE` by direct contraction of the canonical scalar stress tensor.

---

## 2. Direct trace-momentum evolution

For the gravitational kinetic density

\[
\mathcal T_G
=\frac1{\sqrt q}\left(\pi^{ij}\pi_{ij}-\frac12p^2\right),
\]

its conformal weight under `q_ij -> e^{2 sigma} q_ij` at fixed contravariant `pi^{ij}` gives

\[
q_{ij}\frac{\delta\mathcal T_G}{\delta q_{ij}}
=\frac12\mathcal T_G,
\qquad
\pi^{ij}\frac{\delta\mathcal T_G}{\delta\pi^{ij}}
=2\mathcal T_G.
\]

Thus its contribution to `{p,C[N]}` is

\[
\boxed{\frac32N\mathcal T_G.}
\]

Status: `PROVED_HERE`.

The curvature term gives

\[
\boxed{
\{p,-\!\int N\sqrt qR\}
=\sqrt q\left(-2D^2N+\frac12NR\right).
}
\]

Status: `KNOWN_THEOREM` / standard conformal variation of the ADM curvature term.

For KG, direct metric variation at fixed canonical `(phi,pi_phi)` gives

\[
\boxed{
\{p,H_{KG}[N]\}
=N\left[
\frac{3\pi_\phi^2}{4\sqrt q}
-\sqrt q\left(\frac14|\nabla\phi|^2+\frac32V\right)
\right].
}
\]

Status: `PROVED_HERE`.

Hence, before using the scalar constraint,

\[
\begin{aligned}
X_Np
={}&\sqrt q\left(-2D^2N+\frac12NR\right)
+\frac32N\mathcal T_G\\
&+N\left[
\frac{3\pi_\phi^2}{4\sqrt q}
-\sqrt q\left(\frac14|\nabla\phi|^2+\frac32V\right)
\right].
\end{aligned}
\]

Status: `PROVED_HERE`.

---

## 3. Exact maximal-slice FP operator on the constraint surface

On the York/maximal gauge

\[
\boxed{p=0,}
\]

we have

\[
\pi^{ij}=\sqrt q\,K^{ij},
\qquad
\mathcal T_G=\sqrt q\,K_{ij}K^{ij}.
\]

The scalar constraint gives

\[
\boxed{R=K_{ij}K^{ij}+\rho}
\]

for this normalization and `p=0`.

Substituting in the trace evolution and combining the KG terms yields

\[
\boxed{
\mathcal M[N]
:=X_Np\big|_{p=0,C=0}
=\sqrt q\left[
-2D^2N
+2N K_{ij}K^{ij}
+\frac12N(\rho+S)
\right].
}
\]

Equivalently, for canonical KG,

\[
\boxed{
\mathcal M[N]
=\sqrt q\left[
-2D^2N
+2N K_{ij}K^{ij}
+N(\Pi_\phi^2-V)
\right].
}
\]

Status: `PROVED_HERE`.

This is the matter-dressed York FP operator in the declared normalization.  With several minimally coupled canonical matter sectors, the last term adds sectorwise.

Status: `PROVED_HERE` for an additive collection of canonical KG sectors.

---

## 4. Stress polarization at fixed gravitational constraint data

The Hamiltonian and momentum constraints depend on matter initial data through

\[
(\rho,j_i),
\]

whereas the York FP operator contains `rho+S`.

Status: `PROVED_HERE` from the formula above and the standard ADM constraints.

Consider massless KG (`V=0`) locally and fix a positive energy density `rho_0`.  Compare two data sets:

### State A: purely normal kinetic

\[
\Pi_\phi^2=2\rho_0,
\qquad
\nabla_i\phi=0.
\]

Then

\[
j_i=0,
\qquad
S_A=3\rho_0,
\qquad
\frac12(\rho+S_A)=2\rho_0.
\]

### State B: purely spatial gradient

\[
\Pi_\phi=0,
\qquad
|\nabla\phi|^2=2\rho_0.
\]

Then

\[
j_i=0,
\qquad
S_B=-\rho_0,
\qquad
\frac12(\rho+S_B)=0.
\]

Thus both states have the same

\[
\boxed{(\rho,j_i)=(\rho_0,0),}
\]

so the same gravitational Hamiltonian/momentum constraint sources can be imposed on the same initial `(q,K)` data, but their York operators differ by

\[
\boxed{
(\mathcal M_A-\mathcal M_B)[N]
=2\sqrt q\,\rho_0N.
}
\]

Status: `PROVED_HERE` as a local stress-polarization witness.

This gives a sharper canonical realization of the earlier gravity-only-clock no-go:

\[
\boxed{
\texttt{REFUTED: a universal York/normal FP clock depending only on the gravitational constraint-source pair }(\rho,j)\texttt{ suffices for arbitrary KG data.}
}
\]

This does **not** refute the current full-FP architecture, because that architecture explicitly allows the FP operator to be dressed by the complete matter state.

---

## 5. Matter-dressed zeroth clock

On a regular FP patch,

\[
Y=\mathcal M^{-1}p.
\]

Hence on a general matter background

\[
\boxed{T_0=\mathcal M_0^{-1}p.}
\]

Status: `PROVED_HERE` from the FP definition.

At a flat/frozen-coefficient maximal point with `K=0` and constant

\[
U:=\frac12(\rho+S)=\Pi_\phi^2-V,
\]

we have

\[
\boxed{\mathcal M_0=-2\Delta+U.}
\]

Status: `PROVED_HERE` as the local frozen-coefficient symbol.

For a Fourier clock mode `p_ell e^{i ell.x}`,

\[
\boxed{
T_0(\ell)=\frac{p_\ell}{2|\ell|^2+U}e^{i\ell\cdot x}.
}
\]

Status: `PROVED_HERE` on this local symbol benchmark.

For the stress-polarized massless pair above,

\[
U_A=2\rho_0,
\qquad
U_B=0,
\]

so even though `(rho,j)` agree, the FP Green functions differ.

Status: `PROVED_HERE`.

---

## 6. Hard-TT first FP variation with matter dressing

Take a TT metric perturbation `h_ij` at a time-symmetric maximal point.  At fixed canonical KG data,

\[
\delta_h\sqrt q=0
\]

because `tr h=0`, and

\[
\delta_h(\Pi_\phi^2-V)=0
\]

because `Pi_phi^2=pi_phi^2/q` changes only through the determinant at first order.

Status: `PROVED_HERE`.

On the flat TT symbol benchmark, transversality also removes the contracted connection variation, giving exactly

\[
\boxed{
\mathcal M_1[N]=2h^{ij}\partial_i\partial_jN.
}
\]

Status: `PROVED_HERE`.

Thus matter does **not** alter the TT numerator at this order; it dresses the inverse operator.  The FP expansion

\[
Y_1=-\mathcal M_0^{-1}\mathcal M_1Y_0
\]

gives

\[
\boxed{
T_1
=-\mathcal M_0^{-1}
\left[2h^{ij}\partial_i\partial_jT_0\right].
}
\]

Status: `PROVED_HERE`.

For

\[
h_{ij}=T_{ij}e^{ikz},
\qquad
T_0(\ell)e^{i\ell\cdot x},
\qquad
Q:=T_{AB}\ell_A\ell_B,
\qquad
P:=k\hat z+\ell,
\]

and constant `U`,

\[
\boxed{
T_1(k,\ell)
=\frac{2Q}{2|P|^2+U}\,T_0(\ell)e^{iP\cdot x}
=\frac{Q}{|P|^2+U/2}\,T_0(\ell)e^{iP\cdot x}.
}
\]

Status: `PROVED_HERE` on the frozen-coefficient Fourier benchmark.

Vacuum `U=0` reduces to the previously obtained

\[
T_1=\frac{Q}{|P|^2}T_0.
\]

Status: `PROVED_HERE` as a consistency check.

For the stress-polarized pair,

\[
\boxed{
T_{1,A}
=\frac{Q}{|P|^2+\rho_0}T_{0,A},
\qquad
T_{1,B}
=\frac{Q}{|P|^2}T_{0,B}.
}
\]

Status: `PROVED_HERE`.

---

## 7. Forced second FP term from TT momentum

The crucial non-time-symmetric ingredient is already visible directly in the exact maximal-slice operator:

\[
\mathcal M[N]\supset2\sqrt q\,N K_{ij}K^{ij}.
\]

Take

\[
K_{ij}=\epsilon k_{ij}^{TT}+O(\epsilon^2),
\]

with no trace momentum.  Then, in the no-factorial expansion

\[
\mathcal M
=\mathcal M_0+\epsilon\mathcal M_1+\epsilon^2\mathcal M_2+\cdots,
\]

the TT-momentum contribution to the second coefficient is

\[
\boxed{
\mathcal M_{2,K^2}[N]
=2N\,k_{ij}^{TT}k_{TT}^{ij}
}
\]

at the flat reference point.

Status: `PROVED_HERE`.

Since

\[
Y_2
=\left(
\mathcal M_0^{-1}\mathcal M_1\mathcal M_0^{-1}\mathcal M_1
-\mathcal M_0^{-1}\mathcal M_2
\right)Y_0,
\]

the forced TT-momentum part of the second clock coefficient is

\[
\boxed{
T_{2,K^2}
=-\mathcal M_0^{-1}
\left[2k_{ij}^{TT}k_{TT}^{ij}\,T_0\right].
}
\]

Status: `PROVED_HERE`.

At the flat maximal point `p=0`, `pi_TT^{ij}=k_TT^{ij}` in the present normalization, so equivalently

\[
\boxed{
T_{2,\Pi^2}
=-\mathcal M_0^{-1}
\left[2\Pi_{TT}^{ij}\Pi^{TT}_{ij}\,T_0\right].
}
\]

Status: `PROVED_HERE`.

This dependence is **vertical FP clock dependence**, not a new horizontal physical momentum dependence of the spatial readout and not a new canonical pair.

Status: `PROVED_HERE` within the current architecture definitions.

---

## 8. Why this matters for the oblique `-3/340` witness

The raw oblique benchmark found previously is linear in the TT momentum amplitude because the undeformed normal flow gives

\[
\delta_Nh^{TT}\propto N\Pi_{TT}.
\]

The forced clock term above is quadratic in `Pi_TT`, but its functional derivative is linear:

\[
\boxed{
\delta_{\Pi}T_{2,\Pi^2}
\supset
-\mathcal M_0^{-1}
\left[4\Pi_{TT}^{ij}\,\delta\Pi^{TT}_{ij}\,T_0\right]
}
\]

(up to the additional variation of `M0` if the background itself is changed).

Status: `PROVED_HERE`.

Therefore this second-FP term contributes at exactly the amplitude order needed to participate in the non-time-symmetric horizontal bracket.  Any calculation that retains the raw `-3/340` frequency-shift term while omitting `T_{2,Pi^2}` is incomplete.

Status: `PROVED_HERE` as an order-counting statement.

It is **not** yet proved that this term alone cancels the raw witness.

---

## 9. Conditional transport-curvature identity

There is a further scope correction.  Suppose a smooth full FP-equivariant readout/descriptor pair actually exists on a regular patch,

\[
(\mathscr E,\Phi),
\]

and the parent normal vector fields `X_N,X_M` are already defined there.  Then the elementary Lie-bracket identity gives

\[
\boxed{
X_NX_M\mathscr E-X_MX_N\mathscr E
=D\mathscr E\,[X_N,X_M].
}
\]

Status: `KNOWN_THEOREM` for smooth maps/vector fields.

For an actual HDA parent flow, `[X_N,X_M]` is the corresponding tangential gauge flow, with the state-dependent descriptor/algebroid terms included.  Hence the **complete** readout-transport curvature vanishes after subtracting that tangential transport.

Status: `PROVED_HERE` conditional on the existence of the smooth equivariant parent flow/readout pair being tested.

Therefore the raw `-3/340` term is necessarily only one component of a decomposition.  If one assumes from the start a full smooth equivariant extension realizing the same readout, the omitted connection/projector/momentum/descriptor pieces must sum to the opposite coefficient in this transport-curvature identity.

For the normalized witness of the previous note:

\[
\boxed{
\frac{\mathcal K_{comp}}{2P\Psi N_aM_b}=+\frac3{340}
}
\]

is forced **conditionally** if `K_comp` denotes the totality of omitted pieces needed to complete the exact equivariant transport identity.

Status: `PROVED_HERE` as a conditional bookkeeping identity, not as an explicit term-by-term FP calculation.

Consequently:

\[
\boxed{
\texttt{REFUTED: the complete transport curvature of an already-assumed smooth FP-equivariant readout is an independent selector for existence of the parent scalar.}
}
\]

It is kinematic once that equivariant extension and parent flow are assumed.  The nontrivial question is whether such a flow is generated by the **strict one-parent scalar constraint** and closes with the required HDA without forbidden counterterms.

---

## 10. Revised local falsifier: Hamiltonian/Helmholtz compatibility of the forced phase-space lift

Let a required second-order parent phase-space vector field correction be derived geometrically **before** assuming a scalar generator,

\[
Y_{2,req}[N].
\]

On a regular reduced symplectic patch `(P_red,Omega_red)`, a necessary local Hamiltonian condition is

\[
\boxed{
\mathfrak H_2[N]
:=d_{red}\left(\iota_{Y_{2,req}[N]}\Omega_{red}\right)=0.
}
\]

Status: `KNOWN_THEOREM` (a Hamiltonian vector field is symplectic; locally on a contractible finite-dimensional symplectic patch, closedness is also sufficient).  Full field-theory functional-analytic sufficiency is not promoted here.

In canonical reduced coordinates `(q^a,p_a)`, write

\[
Y=A^a\frac{\partial}{\partial q^a}
+B_a\frac{\partial}{\partial p_a}.
\]

Then

\[
\iota_Y\Omega=A^a dp_a-B_a dq^a,
\]

and the functional Helmholtz conditions include

\[
\boxed{
\frac{\delta A^a(x)}{\delta p_b(y)}
=\frac{\delta A^b(y)}{\delta p_a(x)},
}
\]

\[
\boxed{
\frac{\delta B_a(x)}{\delta q^b(y)}
=\frac{\delta B_b(y)}{\delta q^a(x)},
}
\]

\[
\boxed{
\frac{\delta A^a(x)}{\delta q^b(y)}
+\frac{\delta B_b(y)}{\delta p_a(x)}=0,
}
\]

with the usual distributional adjoints and boundary conditions.

Status: `KNOWN_THEOREM` in the formal canonical variational calculus.

The first equation is particularly useful because it tests the momentum-curl of the required configuration velocity without knowing `B`.

---

## 11. One-mode blindness of the simplest Helmholtz test

A single reduced TT momentum amplitude `P` is one-dimensional.  Its antisymmetric momentum-curl is therefore identically zero:

\[
\boxed{
\partial_P A_P-\partial_P A_P=0.
}
\]

Status: `PROVED_HERE`.

Hence:

\[
\boxed{
\texttt{REFUTED: a single TT canonical momentum direction can falsify Hamiltonianity through the pure }pp\texttt{ Helmholtz curl.}
}
\]

The minimal robust `pp` Helmholtz benchmark requires at least **two independent physical TT momentum directions**.

Status: `PROVED_HERE`.

A convenient source-rich choice uses a wavevector along `z` and the two TT polarizations

\[
e^+_{ij}=\operatorname{diag}(1,-1,0),
\qquad
(e^\times)_{xy}=(e^\times)_{yx}=1,
\]

with independent amplitudes `P_+,P_x`.  For an oblique scalar/source wavevector

\[
\ell=(L_x,L_y,Z),
\]

the stress contractions are

\[
\boxed{Q_+=L_x^2-L_y^2,\qquad Q_\times=2L_xL_y.}
\]

Status: `PROVED_HERE`.

Choosing for example

\[
\boxed{\ell=(1,2,1)}
\]

gives

\[
\boxed{Q_+=-3,\qquad Q_\times=4,}
\]

so neither polarization is accidentally invisible.

Status: `PROVED_HERE`.

The next genuine local falsifier is therefore the compact-support/wave-packet analogue of

\[
\boxed{
\mathfrak H^{pp}_{+\times}
=
\frac{\delta A_+}{\delta P_\times}
-
\frac{\delta A_\times}{\delta P_+}.
}
\]

A nonzero horizontal value after full FP/constraint projection would be a direct local no-go for a strict Hamiltonian parent lift.

Status: `CONJECTURE` as the proposed next discriminating benchmark; the necessity of vanishing for a Hamiltonian lift is `KNOWN_THEOREM`.

---

## 12. Net conclusion

This pass changes the P0 in two ways.

First, the matter-dressed normal FP operator is now explicit:

\[
\boxed{
\mathcal M[N]
=\sqrt q\left[-2D^2N+2NK_{ij}K^{ij}+\frac12N(\rho+S)\right].
}
\]

It supplies an explicit forced second clock term

\[
\boxed{
T_{2,\Pi^2}
=-\mathcal M_0^{-1}
[2\Pi_{TT}^2T_0],
}
\]

which must be included in non-time-symmetric closure tests.

Second, once a **full equivariant** readout extension is assumed, its transport-curvature cancellation is kinematic.  The genuinely discriminating question is shifted to whether the geometrically required phase-space lift is realizable by the strict parent Hamiltonian constraint.  The smallest clean local necessary test is a two-direction TT momentum Helmholtz curl, with matter/source geometry chosen so that both TT polarizations are visible.

No result here proves or refutes the existence of the Born-Janus parent scalar itself.
